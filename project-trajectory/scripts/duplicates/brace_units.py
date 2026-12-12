"""The duplicate finder's unit recognition for the brace languages (WI-1153):
which brace block is a function's body, and what the function is called.

One forward pass over the lexed tokens, the brackets matched first (an
unbalanced bracket raises `ReadError`). At each token a recognizer may claim
a later `{` as the body of a FUNCTION or a CONTAINER (a class, struct,
interface, record, object, impl or trait body); every other block is a plain
statement block or, in JS, an object literal named by its binding. The
recognizers, by `Grammar`:

  * a function keyword (`function`, `fn`, `fun`, `func`) and its name: Go's
    receiver names the method's type and its `[T any]` parameters are
    skipped; Kotlin's receiver type (`fun Foo.bar`) and generics are skipped;
    a JS `function` with no name takes the name it is bound to;
  * a keywordless declaration (Java, C#, C/C++): a name and its parameter
    list, with a type-like token before it (a name that is not a control
    word, `>`, `]`, `*`, `&` or `?`), or directly in a class body, or
    qualified (C++ `Foo::Bar`, `Foo::~Foo`, `operator==`, a qualifier's
    template arguments `Foo<T>::Bar` skipped); an annotation's name
    (`@Name(...)`) is never one, nor (by the C family's `not_names`) a GCC
    or MSVC attribute's; generic methods'
    `<...>` skipped;
  * JS/TS method shorthand, directly in a class body or an object literal;
  * a JS/TS arrow function with a block body bound to a name (`const f =`, a
    class field, an object member), typed and defaulted parameters and a
    return type included; an unbound arrow is not a unit.

After the parameter list a TRAILER is scanned to the body: return types,
`throws`, `where` clauses and C# expression bodies (which stop it), a C++ or
C# initializer list (`: a(x), b{y}` — a brace after a name initializes, the
next brace is the body). In JS/TS a trailer is only a type annotation, and a
called name or a comma ends it, so a statement written without a semicolon
does not lend its body to the declaration before it. A token inside a
template's interpolation is never recognized.

Implements: SR-182, LLR-673

Component: CMP-007
"""

from dataclasses import dataclass, field

from duplicates.units import ReadError

_OPEN = {"(": ")", "[": "]", "{": "}"}
_CLOSE = {v: k for k, v in _OPEN.items()}
_MEMBER_OPS = frozenset((".", "?.", "->"))
_TYPE_OPS = frozenset((">", "]", "*", "&", "&&", "?"))
_OBJECT_PREV = frozenset(
    ("=", "(", "[", ",", ":", "?", "return", "||", "&&", "??", "!", "yield")
)
_GENERIC_OPS = frozenset(
    (",", ".", "?", "[", "]", ":", "=", "|", "&", "*", "::", "<", ">", "(", ")", "=>")
)
_TRAILER_CAP = 300


@dataclass(frozen=True)
class Grammar:
    """How one family declares functions and containers."""

    fn_keywords: frozenset = frozenset()
    containers: frozenset = frozenset()
    not_names: frozenset = frozenset()
    not_type_prev: frozenset = frozenset()
    decl_stops: frozenset = frozenset()
    stops: frozenset = frozenset((";", "=", "=>", ")", "]", "}"))
    keywordless: bool = False
    shorthand: bool = False
    init_lists: bool = False
    qualified: bool = False
    go: bool = False
    kotlin: bool = False
    rust: bool = False
    struct_returns: bool = False


@dataclass
class Decl:
    """A claimed brace block: a unit's body, a container's, or neither."""

    kind: str
    name: str = ""
    start: int = 0
    body: int = 0
    prefix: tuple = ()
    params: tuple = (0, 0)
    name_at: int = -1
    owner: str = ""


@dataclass
class Found:
    """One recognized function with the claimed blocks around it."""

    decl: Decl
    outer: list = field(default_factory=list)


def match_brackets(toks):
    """`{index: partner}` for every bracket; raises `ReadError` when they do
    not balance."""
    stack, match = [], {}
    for i, tok in enumerate(toks):
        if tok.kind != "op":
            continue
        if tok.text in _OPEN:
            stack.append(i)
        elif tok.text in _CLOSE:
            if not stack or toks[stack[-1]].text != _CLOSE[tok.text]:
                raise ReadError("unbalanced {} (line {})".format(tok.text, tok.line))
            j = stack.pop()
            match[i], match[j] = j, i
    if stack:
        tok = toks[stack[-1]]
        raise ReadError("unbalanced {} (line {})".format(tok.text, tok.line))
    return match


# --- small readings -----------------------------------------------------------


def _text(toks, i):
    return toks[i].text if 0 <= i < len(toks) else ""


def _is_name(toks, i):
    return 0 <= i < len(toks) and toks[i].kind == "name"


def _generic_step(tok, braces):
    """The change a token inside `<...>` makes to the brace depth, or None
    when it cannot stand in a type argument list. An object type (TypeScript
    `<T extends { id: number; }>`) is allowed, its `;` only inside braces."""
    text = tok.text
    if tok.kind != "op" or text in _GENERIC_OPS:
        return 0
    if text in "{}":
        return 1 if text == "{" else -1
    return 0 if text == ";" and braces else None


def skip_generics(toks, j):
    """The index after a `<...>` starting at `j`, or None when what follows
    `<` is not a type argument list."""
    depth, braces, limit = 0, 0, min(len(toks), j + 100)
    while j < limit:
        step = _generic_step(toks[j], braces)
        if step is None or braces + step < 0:
            return None
        braces += step
        depth += (toks[j].text == "<") - (toks[j].text == ">")
        j += 1
        if depth <= 0 and not braces:
            return j
    return None


def _generic_open(toks, k):
    """The index of the `<` matching the `>` at `k`, or None."""
    depth = 0
    while k >= 0:
        depth += (toks[k].text == ">") - (toks[k].text == "<")
        if depth == 0:
            return k
        k -= 1
    return None


# --- the trailer --------------------------------------------------------------


def _stops_at_name(toks, j, g):
    if toks[j].text in g.decl_stops:
        return True
    return g.shorthand and _text(toks, j + 1) == "("


def _skips(toks, j, match, g):
    """The index a trailer scan resumes at, when the token at `j` is a group
    it steps over; else None."""
    text = toks[j].text
    if text in ("(", "["):
        return match[j] + 1
    if text == "{" and g.go and _text(toks, j - 1) in ("interface", "struct"):
        return match[j] + 1
    return None


def body_after(toks, j, match, g):
    """The index of the body's `{` after a header ending before `j`, or None
    when the declaration has no body."""
    limit = min(len(toks), j + _TRAILER_CAP)
    while j < limit:
        tok = toks[j]
        resume = _skips(toks, j, match, g) if tok.kind == "op" else None
        if resume is not None:
            j = resume
            continue
        if tok.kind == "op" and tok.text == "{":
            return j
        if tok.kind == "op" and tok.text in g.stops:
            return None
        if tok.kind == "name" and _stops_at_name(toks, j, g):
            return None
        j += 1
    return None


def _after_init_list(toks, j, match):
    """The body's `{` after a C++/C# initializer list starting at `j`."""
    limit = min(len(toks), j + _TRAILER_CAP)
    while j < limit:
        text = toks[j].text
        if (
            text == "("
            or text == "{"
            and (_is_name(toks, j - 1) or _text(toks, j - 1) == ">")
        ):
            j = match[j] + 1
        elif text == "{":
            return j
        elif text in (";", "=", "}"):
            return None
        else:
            j += 1
    return None


def _trailer_body(toks, j, match, g):
    if g.init_lists and _text(toks, j) == ":":
        return _after_init_list(toks, j + 1, match)
    if g.shorthand and _text(toks, j) not in (":", "{"):
        return None
    return body_after(toks, j, match, g)


# --- function keywords --------------------------------------------------------


def _named_header(toks, j):
    """`(name index, "(" index, owner)` after `function`/`fn`, or None."""
    if _text(toks, j) == "*":
        j += 1
    if not _is_name(toks, j):
        return None
    name_at, j = j, j + 1
    if _text(toks, j) == "<":
        j = skip_generics(toks, j)
    return (name_at, j, "") if j is not None and _text(toks, j) == "(" else None


def _go_receiver(toks, j, match):
    inner = toks[j + 1 : match[j]]
    cut = next((k for k, t in enumerate(inner) if t.text == "["), len(inner))
    names = [t.text for t in inner[:cut] if t.kind == "name"]
    return names[-1] if names else ""


def _go_header(toks, i, match):
    j, owner = i + 1, ""
    if _text(toks, j) == "(":
        owner = _go_receiver(toks, j, match)
        j = match[j] + 1
    if not _is_name(toks, j):
        return None
    name_at, j = j, j + 1
    if _text(toks, j) == "[":
        j = match[j] + 1
    return (name_at, j, owner) if _text(toks, j) == "(" else None


def _kotlin_header(toks, i, match):
    j, limit = i + 1, min(len(toks), i + 40)
    while j < limit and _text(toks, j) != "(":
        if _text(toks, j) == "<":
            j = skip_generics(toks, j)
            if j is None:
                return None
        elif _is_name(toks, j) or _text(toks, j) in (".", "?"):
            j += 1
        else:
            return None
    if j >= limit or not _is_name(toks, j - 1):
        return None
    return j - 1, j, ""


def _binding_name(toks, k):
    """The name an anonymous function is bound to: `name =` or `name:`."""
    if _text(toks, k) not in ("=", ":") or k < 1:
        return ""
    tok = toks[k - 1]
    if tok.kind == "name":
        return tok.text
    if tok.kind == "str" and len(tok.text) > 1:
        return tok.text[1:-1]
    return ""


def _anonymous_function(toks, i, match, g):
    j = i + 2 if _text(toks, i + 1) == "*" else i + 1
    if _text(toks, j) != "(":
        return None
    k = i - 1 if _text(toks, i - 1) != "async" else i - 2
    name = _binding_name(toks, k)
    body = body_after(toks, match[j] + 1, match, g) if name else None
    if body is None:
        return None
    return Decl("unit", name, start=i, body=body, params=(j, match[j]))


def _keyword_fn(toks, i, match, g):
    if g.go:
        located = _go_header(toks, i, match)
    elif g.kotlin:
        located = _kotlin_header(toks, i, match)
    else:
        located = _named_header(toks, i + 1)
    if located is None:
        return _anonymous_function(toks, i, match, g) if g.shorthand else None
    name_at, open_, owner = located
    body = body_after(toks, match[open_] + 1, match, g)
    if body is None:
        return None
    return Decl(
        "unit",
        toks[name_at].text,
        start=i,
        body=body,
        params=(open_, match[open_]),
        name_at=name_at,
        owner=owner,
    )


# --- containers ---------------------------------------------------------------


def _impl_name(toks, j):
    """Rust: the type an `impl` block is for (`impl X`, `impl T for X`)."""
    first, after_for, seen_for = "", "", False
    if _text(toks, j) == "<":
        j = skip_generics(toks, j) or j + 1
    while j < len(toks) and toks[j].text not in ("{", "where", ";"):
        tok = toks[j]
        if tok.text == "for":
            seen_for = True
        elif tok.kind == "name" and tok.text not in ("dyn", "unsafe", "impl"):
            first = first or tok.text
            if seen_for and not after_for:
                after_for = tok.text
        j += 1
    return after_for or first


def _ends_container_header(toks, j, g):
    """True when the token at `j` shows the header is not a container's."""
    tok = toks[j]
    if tok.kind == "op":
        return tok.text in (";", "=", ")", "}")
    if tok.kind != "name":
        return False
    if tok.text in g.decl_stops:
        return True
    return g.struct_returns and _text(toks, j + 1) == "("


def _container_body(toks, j, match, g):
    limit = min(len(toks), j + _TRAILER_CAP)
    while j < limit:
        tok = toks[j]
        if tok.text in ("(", "[") and tok.kind == "op":
            j = match[j] + 1
            continue
        if tok.kind == "op" and tok.text == "{":
            return j
        if _ends_container_header(toks, j, g):
            return None
        j += 1
    return None


def _container(toks, i, match, g):
    j = i + 1
    if toks[i].text == "enum" and _text(toks, j) in ("class", "struct"):
        j += 1
    if g.rust and toks[i].text == "impl":
        name = _impl_name(toks, j)
    elif _is_name(toks, j) and toks[j].text not in g.containers:
        name, j = toks[j].text, j + 1
    else:
        name = ""
    body = _container_body(toks, j, match, g)
    return None if body is None else Decl("container", name, body=body)


# --- keywordless declarations and method shorthand ----------------------------


def _operator_name(toks, i):
    j = i + 1
    if _text(toks, j) == "(" and _text(toks, j + 1) == ")":
        return "operator()", j + 2
    parts = []
    while j < len(toks) and toks[j].text != "(" and len(parts) < 4:
        parts.append(toks[j].text)
        j += 1
    return "operator" + "".join(parts), j


def _decl_name(toks, i):
    """`(name, "(" index)` for a declaration named at `i`, or None."""
    if toks[i].text == "operator":
        name, j = _operator_name(toks, i)
    else:
        name, j = toks[i].text, i + 1
        if _text(toks, j) == "<":
            j = skip_generics(toks, j)
    if j is None or _text(toks, j) != "(":
        return None
    return ("~" + name if _text(toks, i - 1) == "~" else name), j


def _qualifier_name(toks, k):
    """The index of the qualifier name ending at `k`, its template arguments
    (`Foo<T>`) skipped, or None."""
    if _text(toks, k) == ">":
        opened = _generic_open(toks, k)
        k = -1 if opened is None else opened - 1
    return k if _is_name(toks, k) else None


def _qualifier(toks, i, g):
    """C++: `(("Foo",), first index)` for `Foo::Bar` or `Foo<T>::Bar` named
    at `i`."""
    first = i - 1 if _text(toks, i - 1) == "~" else i
    parts = []
    while g.qualified and _text(toks, first - 1) == "::":
        k = _qualifier_name(toks, first - 2)
        if k is None:
            break
        parts.insert(0, toks[k].text)
        first = k
    return tuple(parts), first


def _typeish(toks, k, g):
    tok = toks[k] if k >= 0 else None
    if tok is None:
        return False
    if tok.kind == "name":
        return tok.text not in g.not_type_prev
    return tok.kind == "op" and tok.text in _TYPE_OPS


def _declared(toks, i, g, enclosing, prefix, first):
    if g.shorthand:
        return enclosing in ("container", "object")
    return bool(prefix) or enclosing == "container" or _typeish(toks, first - 1, g)


def _declaration(toks, i, match, g, enclosing):
    if toks[i].text in g.not_names or _text(toks, i - 1) == "@":
        return None
    named = _decl_name(toks, i)
    if named is None:
        return None
    name, open_ = named
    prefix, first = _qualifier(toks, i, g)
    if not _declared(toks, i, g, enclosing, prefix, first):
        return None
    body = _trailer_body(toks, match[open_] + 1, match, g)
    if body is None:
        return None
    return Decl(
        "unit",
        name,
        start=first,
        body=body,
        prefix=prefix,
        params=(open_, match[open_]),
        name_at=i,
    )


# --- arrow functions ----------------------------------------------------------


def _arrow_params_end(toks, i, match):
    """The index of an arrow's last parameter token: the `)` closing its
    list, or its one bare parameter."""
    j = i - 1
    if _is_name(toks, j) and _text(toks, j - 1) != ":":
        return j
    k, limit = j, max(0, i - _TRAILER_CAP)
    while k > limit:
        text = toks[k].text
        if text == ":" and _text(toks, k - 1) == ")":
            return k - 1
        if text in (")", "]", "}") and toks[k].kind == "op":
            k = match[k] - 1
            continue
        if text in ("=", ";", ",", "(", "{", "["):
            break
        k -= 1
    return j if _text(toks, j) == ")" else None


def _arrow(toks, i, match):
    if _text(toks, i + 1) != "{":
        return None
    close = _arrow_params_end(toks, i, match)
    if close is None:
        return None
    open_ = match[close] if toks[close].text == ")" else close
    start, k = open_, open_ - 1
    if _text(toks, k) == ">":
        opened = _generic_open(toks, k)
        if opened is None:
            return None
        start, k = opened, opened - 1
    if _text(toks, k) == "async":
        start, k = k, k - 1
    name = _binding_name(toks, k)
    if not name:
        return None
    return Decl("unit", name, start=start, body=i + 1, params=(open_, close))


# --- the pass -----------------------------------------------------------------


def _recognize(toks, i, match, g, enclosing):
    tok = toks[i]
    if tok.kind == "op":
        return _arrow(toks, i, match) if g.shorthand and tok.text == "=>" else None
    if tok.kind != "name" or _text(toks, i - 1) in _MEMBER_OPS:
        return None
    if tok.text in g.containers:
        return _container(toks, i, match, g)
    if tok.text in g.fn_keywords:
        return _keyword_fn(toks, i, match, g)
    if g.keywordless or g.shorthand:
        return _declaration(toks, i, match, g, enclosing)
    return None


def _plain_block(toks, i, g):
    prev = _text(toks, i - 1)
    if g.shorthand and prev in _OBJECT_PREV:
        name = toks[i - 2].text if prev in ("=", ":") and _is_name(toks, i - 2) else ""
        return Decl("object", name)
    return Decl("statement")


def _open_block(toks, i, g, pending, stack, found):
    decl = pending.pop(i, None) or _plain_block(toks, i, g)
    if decl.kind == "unit":
        found.append(Found(decl, list(stack)))
    stack.append(decl)


def _note_header(toks, i, match, g, pending, stack):
    enclosing = stack[-1].kind if stack else "top"
    decl = _recognize(toks, i, match, g, enclosing)
    if decl is not None and decl.body not in pending:
        pending[decl.body] = decl


def scan(toks, match, g):
    """Every recognized function, in source order, with the claimed blocks
    enclosing it, outermost first."""
    pending, stack, found = {}, [], []
    for i, tok in enumerate(toks):
        brace = tok.text if tok.kind == "op" else ""
        if brace == "{":
            _open_block(toks, i, g, pending, stack, found)
        elif brace == "}":
            stack.pop()
        elif not tok.nest:
            _note_header(toks, i, match, g, pending, stack)
    return found


def qualify(found):
    """`(qualified name, is_method, owner)` of one recognized function."""
    decl, outer = found.decl, found.outer
    named = [d for d in outer if d.kind in ("unit", "container", "object")]
    parts = [d.name for d in named if d.name] + list(decl.prefix)
    if decl.owner:
        parts.append(decl.owner)
    qualname = ".".join(parts + [decl.name])
    inner = named[-1] if named else None
    in_class = inner is not None and inner.kind == "container" and bool(inner.name)
    is_method = bool(decl.prefix or decl.owner) or in_class
    owner = qualname.rsplit(".", 1)[0] if is_method else ""
    return qualname, is_method, owner
