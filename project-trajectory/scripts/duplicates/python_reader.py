"""The duplicate finder's Python reader (WI-1152): every function, method and
nested function of a `.py` or `.pyw` file as a unit.

For each unit it computes what the modes read:

  * the IDENTICAL KEY: the parameters and body, docstrings dropped (the
    unit's and its nested functions' and classes'), annotations and type
    comments dropped (an annotated assignment read as a plain one), and
    locals renamed in order of first use: parameters, assigned names, loop
    and comprehension targets, `except` and `match` captures (a mapping
    pattern's `**rest` included) and `import ... as` aliases. A name declared
    `global` or `nonlocal` is not a local. Comments never reach the AST.
  * the TOKEN STREAM: the tokens from the `def` keyword to the unit's end,
    decorators, its docstring, comments and layout out; a local becomes `$v`,
    a function's own name (the name after `def`) `$f`, a string `$s` and a
    number `$n`.
  * the BEHAVIOUR FEATURES, typed so two kinds never collide: `call:` each
    called name, `kw:` each keyword argument passed, `param:` each own
    parameter, `const:` each constant but the docstring, `attr:` each
    attribute read; counted.
  * the DIRECT CALLS a wrapper pair is judged by: `f()`, resolved through
    the file's `from ... import` names (`units.py` states the contract), and
    `self.f()` / `cls.f()`, resolved to the class holding the caller; a call
    through any other receiver (`json.load`) is not one.

Docstrings of the scopes nested in a unit add neither code lines nor
features. Lines are counted as the parser counts them: CRLF and a lone CR
are newlines, a form feed or a Unicode line separator is not. A file too
deeply nested to normalize raises `ReadError`.

Implements: SR-182, LLR-709, LLR-710, LLR-711, LLR-712

Component: CMP-007
"""

import ast
import bisect
import hashlib
import io
import tokenize
from collections import Counter

from duplicates.units import Reader, ReadError, Unit

FAMILY = "python"
EXTENSIONS = (".py", ".pyw")

_FUNCS = (ast.FunctionDef, ast.AsyncFunctionDef)
_SCOPES = _FUNCS + (ast.ClassDef,)
# Match statements exist from Python 3.10; older interpreters have no such node.
_MATCH_NAMED = tuple(
    getattr(ast, name) for name in ("MatchAs", "MatchStar") if hasattr(ast, name)
)
_MATCH_MAPPING = getattr(ast, "MatchMapping", ())
_SKIPPED_TOKENS = {
    tokenize.COMMENT,
    tokenize.NL,
    tokenize.NEWLINE,
    tokenize.INDENT,
    tokenize.DEDENT,
    tokenize.ENCODING,
    tokenize.ENDMARKER,
}
_FSTRING_START = getattr(tokenize, "FSTRING_START", None)
_FSTRING_END = getattr(tokenize, "FSTRING_END", None)


def _docstring_node(node):
    """The docstring statement of a module, class or function, or None. The
    leading-docstring test is the stdlib's (`ast.get_docstring`), the one
    `check_stubs` reads too (WI-821)."""
    if not isinstance(node, (ast.Module,) + _SCOPES):
        return None
    if ast.get_docstring(node, clean=False) is None:
        return None
    return node.body[0]


# --- locals -------------------------------------------------------------------


def _bound_names(node):
    """The names one node binds, as the effort doc lists them."""
    if isinstance(node, ast.arg):
        return [node.arg]
    if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
        return [node.id]
    if isinstance(node, ast.ExceptHandler) and node.name:
        return [node.name]
    if _MATCH_NAMED and isinstance(node, _MATCH_NAMED) and node.name:
        return [node.name]
    if _MATCH_MAPPING and isinstance(node, _MATCH_MAPPING) and node.rest:
        return [node.rest]
    if isinstance(node, ast.alias) and node.asname:
        return [node.asname]
    return []


# The one field of each node kind that holds a name a local rename applies to.
_NAME_FIELD = {
    "Name": "id",
    "arg": "arg",
    "alias": "asname",
    "ExceptHandler": "name",
    "MatchAs": "name",
    "MatchStar": "name",
    "MatchMapping": "rest",
}
_DROPPED_FIELDS = {"annotation", "returns", "type_comment", "ctx"}


class _Renamer:
    """Locals renamed in order of first use, others kept."""

    def __init__(self, local):
        self.local = local
        self.renamed = {}

    def __call__(self, name):
        if name is None or name not in self.local:
            return name
        return self.renamed.setdefault(name, "_v{}".format(len(self.renamed)))


def _norm(node, rename):
    """The normalized dump of `node`: docstrings, annotations and type
    comments out, an annotated assignment read as a plain one, locals
    renamed. Built as text, so the tree is never copied or changed."""
    if isinstance(node, list):
        return "[" + ",".join(_norm(n, rename) for n in node) + "]"
    if not isinstance(node, ast.AST):
        return repr(node)
    if isinstance(node, ast.AnnAssign):
        if node.value is None:
            return ""
        return (
            "Assign("
            + _norm([node.target], rename)
            + ","
            + _norm(node.value, rename)
            + ")"
        )
    kind = type(node).__name__
    parts = [
        _norm(_field(node, kind, name, rename), rename)
        for name in node._fields
        if name not in _DROPPED_FIELDS
    ]
    return kind + "(" + ",".join(parts) + ")"


def _field(node, kind, name, rename):
    """One field's value as the normalized dump reads it."""
    value = getattr(node, name, None)
    if name == "body" and isinstance(node, _SCOPES):
        return _body(node)
    if _NAME_FIELD.get(kind) == name:
        return rename(value)
    return value


def _body(fn):
    return fn.body[1:] if _docstring_node(fn) is not None else fn.body


def identical_key(fn, local):
    """The digest every member of an identical class shares."""
    rename = _Renamer(local)
    dumped = type(fn).__name__ + "|" + _norm(fn.args, rename) + "|"
    dumped += _norm(_body(fn), rename)
    return hashlib.sha256(dumped.encode("utf-8", "surrogateescape")).hexdigest()


# --- tokens -------------------------------------------------------------------


class FileTokens:
    """A file's significant tokens, with their starts for a bisected span."""

    def __init__(self, text):
        try:
            self.tokens = [
                tok
                for tok in tokenize.generate_tokens(io.StringIO(text).readline)
                if tok.type not in _SKIPPED_TOKENS
            ]
        except (tokenize.TokenError, SyntaxError):
            self.tokens = []
        self.starts = [tok.start for tok in self.tokens]

    def span(self, fn):
        """The tokens from the unit's `def` (or `async`) to its last line."""
        lo = bisect.bisect_left(self.starts, (fn.lineno, fn.col_offset))
        hi = bisect.bisect_left(self.starts, (fn.end_lineno + 1, 0))
        return self.tokens[lo:hi]


def _abstract(tok, prev, local):
    if tok.type == tokenize.STRING:
        return "$s"
    if tok.type == tokenize.NUMBER:
        return "$n"
    if tok.type == tokenize.NAME and prev != "." and tok.string in local:
        return "$v"
    return tok.string


def _fstrings_folded(span):
    """The span with each f-string (Python 3.12+ tokenizes its parts) as one
    `None` marker, so it reads as one string."""
    depth = 0
    for tok in span:
        if _FSTRING_START is None or tok.type not in (_FSTRING_START, _FSTRING_END):
            if not depth:
                yield tok
        elif tok.type == _FSTRING_START:
            depth += 1
            if depth == 1:
                yield None
        else:
            depth -= 1


def token_stream(span, fn, local):
    """The unit's abstracted token stream."""
    doc = _docstring_node(fn)
    doc_start = (doc.lineno, doc.col_offset) if doc is not None else None
    out, prev = [], ""
    for tok in _fstrings_folded(span):
        if tok is None:
            out.append("$s")
            prev = "$s"
        elif tok.start != doc_start:
            out.append("$f" if prev == "def" else _abstract(tok, prev, local))
            prev = tok.string
    return out


# --- one walk: locals, code lines, features and calls -------------------------


def _own_params(fn):
    a = fn.args
    params = list(getattr(a, "posonlyargs", [])) + a.args + a.kwonlyargs
    params += [p for p in (a.vararg, a.kwarg) if p is not None]
    return ["param:" + p.arg for p in params]


def _called(func):
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return None


def _call_facts(node, features, calls):
    name = _called(node.func)
    if name:
        features.append("call:" + name)
    features.extend("kw:" + k.arg for k in node.keywords if k.arg)
    func = node.func
    if isinstance(func, ast.Name):
        calls.add(("name", func.id))
    elif isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
        if func.value.id in ("self", "cls"):
            calls.add(("self", func.attr))


def _imported_names(tree, rel):
    """`{local name: (imported name, origin)}` for every `from ... import`
    in the file, the origin as `units.Unit.calls` states it."""
    package = rel.split("/")[:-1]
    names = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom):
            continue
        module = (node.module or "").replace(".", "/")
        if node.level:
            base = package[: max(len(package) - node.level + 1, 0)]
            origin = "/" + "/".join(base + ([module] if module else []))
        else:
            origin = module
        for alias in node.names:
            names[alias.asname or alias.name] = (alias.name, origin)
    return names


def _resolved(calls, imports, owner):
    """The unit's raw calls with each bare name resolved to its origin and
    each `self.`/`cls.` call to the class holding the caller."""
    out = set()
    for kind, name in calls:
        if kind == "self":
            out.add(("self", name, owner))
        else:
            out.add(("name",) + imports.get(name, (name, "")))
    return frozenset(out)


_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def _walk_code(stmt):
    """Every node under `stmt` but the docstrings of the scopes in it."""
    stack = [stmt]
    while stack:
        node = stack.pop()
        yield node
        doc = _docstring_node(node)
        stack.extend(c for c in ast.iter_child_nodes(node) if c is not doc)


def _node_facts(node, facts):
    """Fold one node into `facts` (features, calls, code lines)."""
    features, calls, lines = facts
    if hasattr(node, "lineno"):
        lines.add(node.lineno)
        if not isinstance(node, _SCOPES):
            # A nested scope's own statements add its lines; its end line can
            # be its docstring's, which counts no code line.
            lines.add(getattr(node, "end_lineno", node.lineno))
    if isinstance(node, ast.Call):
        _call_facts(node, features, calls)
    elif isinstance(node, ast.Constant):
        features.append("const:" + repr(node.value))
    elif isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Load):
        features.append("attr:" + node.attr)


class Facts:
    """What one walk of a unit yields: its locals, its code lines, its
    counted behaviour features and its direct calls."""

    def __init__(self, fn):
        names, declared = set(), set()
        for node in ast.walk(fn.args):
            names.update(_bound_names(node))
        features, calls, lines = list(_own_params(fn)), set(), set()
        for stmt in _body(fn):
            for node in _walk_code(stmt):
                names.update(_bound_names(node))
                if isinstance(node, (ast.Global, ast.Nonlocal)):
                    declared.update(node.names)
                _node_facts(node, (features, calls, lines))
        self.local = names - declared
        self.code_lines = len(lines)
        self.features = dict(Counter(features))
        self.calls = frozenset(calls)


# --- the reader ---------------------------------------------------------------


def _source_digest(lines, fn):
    text = "\n".join(lines[fn.lineno - 1 : fn.end_lineno])
    return hashlib.sha256(text.encode("utf-8", "surrogateescape")).hexdigest()[:16]


def _walk_defs(node, prefix, in_class, owner=""):
    """`(qualname, function node, is_method, owner)` for every function under
    `node`, in source order; `owner` is the qualified name of the nearest
    class holding it, "" for none."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, _FUNCS):
            qual = prefix + child.name
            yield qual, child, in_class, owner
            yield from _walk_defs(child, qual + ".", False, owner)
        elif isinstance(child, ast.ClassDef):
            qual = prefix + child.name
            yield from _walk_defs(child, qual + ".", True, qual)
        else:
            yield from _walk_defs(child, prefix, in_class, owner)


def _newlines(text):
    """`text` with CRLF and a lone CR read as LF, as the parser reads them."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _parse(text, rel):
    try:
        return ast.parse(text, filename=rel)
    except (SyntaxError, ValueError) as exc:
        raise ReadError("does not parse ({})".format(exc.__class__.__name__)) from exc
    except RecursionError as exc:
        raise ReadError("too deeply nested to read (RecursionError)") from exc


def read(rel, text):
    """Every unit of one Python file."""
    text = _newlines(text)
    tree = _parse(text, rel)
    try:
        return _units(rel, text, tree)
    except RecursionError as exc:
        raise ReadError("too deeply nested to read (RecursionError)") from exc


def _units(rel, text, tree):
    tokens = FileTokens(text)
    lines = text.split("\n")
    imports = _imported_names(tree, rel)
    units = []
    for qual, fn, is_method, owner in _walk_defs(tree, "", False):
        facts = Facts(fn)
        units.append(
            Unit(
                path=rel,
                qualname=qual,
                family=FAMILY,
                line=fn.lineno,
                end_line=fn.end_lineno,
                code_lines=facts.code_lines,
                digest=_source_digest(lines, fn),
                key=identical_key(fn, facts.local),
                tokens=token_stream(tokens.span(fn), fn, facts.local),
                features=facts.features,
                calls=_resolved(facts.calls, imports, owner),
                is_method=is_method,
            )
        )
    return units


# --- the rule scan's blanking -------------------------------------------------


def _docstring_starts(tree):
    starts = set()
    for node in [tree] + [n for n in ast.walk(tree) if isinstance(n, _SCOPES)]:
        doc = _docstring_node(node)
        if doc is not None:
            starts.add((doc.lineno, doc.col_offset))
    return starts


def _blank_span(lines, start, end):
    (srow, scol), (erow, ecol) = start, end
    for row in range(srow, erow + 1):
        line = lines[row - 1]
        lo = scol if row == srow else 0
        hi = ecol if row == erow else len(line)
        lines[row - 1] = line[:lo] + " " * (hi - lo) + line[hi:]


def blank(text):
    """`text` with its comments and docstrings blanked to spaces, every line
    kept; raises `ReadError` when it does not parse."""
    text = _newlines(text)
    tree = _parse(text, "<rule scan>")
    docs = _docstring_starts(tree)
    lines = text.split("\n")
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.type == tokenize.COMMENT or (
            tok.type == tokenize.STRING and tok.start in docs
        ):
            _blank_span(lines, tok.start, tok.end)
    return "\n".join(lines)


class _PythonReader(Reader):
    family = FAMILY
    extensions = EXTENSIONS

    def is_test(self, rel):
        """The default, and pytest's `conftest.py`."""
        return super().is_test(rel) or rel.rsplit("/", 1)[-1] == "conftest.py"

    @staticmethod
    def read(rel, text):
        return read(rel, text)

    @staticmethod
    def blank(text):
        return blank(text)


READER = _PythonReader()
