"""The duplicate finder's readers for the brace languages (WI-1153): JS/TS,
C#, Java, Kotlin, Go, Rust and C/C++, one reader per family, the js family's
two (`JS` reads JSX, `TS` the `.ts` files, where `<T>x` is a type assertion).

Each reader lexes a file (`brace_lex`), recognizes its functions
(`brace_units`), classifies every name once and builds each unit through
`token_units`. A name is:

  * a keyword, kept as written, when it is in the family's keyword set
    (reserved words and primitive types);
  * a member read or call when `.`, `?.` or `->` comes before it, a call
    through the own instance when that member's receiver is `this` or
    `self`;
  * a call when `(` comes after it (or `!`, for a Rust macro);
  * a namespace head when `::` comes after it;
  * else a LIKELY LOCAL when it starts with a lowercase letter or `_` —
    NiCad's blind renaming, limited to likely locals.

Comments are blanked for the rule scan with the same lexer, every line kept.

Implements: SR-182, LLR-671, LLR-674

Component: CMP-007
"""

from duplicates import brace_lex, brace_units
from duplicates.brace_lex import Options
from duplicates.brace_units import Grammar
from duplicates.token_units import Span, build_unit, split_lines
from duplicates.units import Reader


def _words(text):
    return frozenset(text.split())


_CONTROL = _words(
    "if else for while do switch case default break continue return try catch "
    "finally throw new delete typeof sizeof goto"
)
_NOT_TYPE_PREV = _words(
    "return new else throw case await yield in is as typeof sizeof delete goto "
    "and or not do co_return co_await co_yield throws"
)

_JS_KEYWORDS = _words(
    "break case catch class const continue debugger default delete do else "
    "export extends finally for function if import in instanceof let new return "
    "super switch this throw try typeof var void while with yield async await of "
    "static true false null undefined interface type enum implements namespace "
    "module declare abstract public private protected readonly as is keyof infer "
    "never unknown any number string boolean symbol bigint object override "
    "satisfies get set from"
)
_JAVA_KEYWORDS = _words(
    "abstract assert boolean break byte case catch char class const continue "
    "default do double else enum extends final finally float for goto if "
    "implements import instanceof int interface long native new package private "
    "protected public return short static strictfp super switch synchronized "
    "this throw throws transient try void volatile while var record yield "
    "sealed permits true false null"
)
_CSHARP_KEYWORDS = _words(
    "abstract as base bool break byte case catch char checked class const "
    "continue decimal default delegate do double else enum event explicit "
    "extern false finally fixed float for foreach goto if implicit in int "
    "interface internal is lock long namespace new null object operator out "
    "override params private protected public readonly ref return sbyte sealed "
    "short sizeof stackalloc static string struct switch this throw true try "
    "typeof uint ulong unchecked unsafe ushort using virtual void volatile "
    "while var async await dynamic get set value where yield record init "
    "nameof when nint nuint"
)
_KOTLIN_KEYWORDS = _words(
    "as break class continue do else false for fun if in interface is null "
    "object package return super this throw true try typealias typeof val var "
    "when while by catch constructor finally get import init set where "
    "abstract annotation companion const data enum external final infix "
    "inline inner internal lateinit open operator out override private "
    "protected public reified sealed suspend tailrec vararg it"
)
_GO_KEYWORDS = _words(
    "break case chan const continue default defer else fallthrough for func go "
    "goto if import interface map package range return select struct switch "
    "type var bool byte complex64 complex128 error float32 float64 int int8 "
    "int16 int32 int64 rune string uint uint8 uint16 uint32 uint64 uintptr "
    "true false nil iota any"
)
_RUST_KEYWORDS = _words(
    "as async await break const continue crate dyn else enum extern false fn "
    "for if impl in let loop match mod move mut pub ref return self Self static "
    "struct super trait true type unsafe use where while i8 i16 i32 i64 i128 "
    "isize u8 u16 u32 u64 u128 usize f32 f64 bool char str"
)
_C_KEYWORDS = _words(
    "auto break case char const continue default do double else enum extern "
    "float for goto if inline int long register restrict return short signed "
    "sizeof static struct switch typedef union unsigned void volatile while "
    "bool class namespace template typename this public private protected "
    "virtual override final new delete operator friend using try catch throw "
    "nullptr true false constexpr noexcept explicit mutable static_cast "
    "dynamic_cast reinterpret_cast const_cast decltype size_t ssize_t int8_t "
    "int16_t int32_t int64_t uint8_t uint16_t uint32_t uint64_t wchar_t NULL"
)


class BraceReader(Reader):
    """One brace-language family's reader."""

    def __init__(self, family, extensions, options, grammar, keywords, **traits):
        self.family = family
        self.extensions = extensions
        self.options = options
        self.grammar = grammar
        self.keywords = keywords
        self.self_names = traits.get("self_names", frozenset(("this",)))
        self.bare_self = traits.get("bare_self", False)
        self.test_marks = traits.get("test_marks", ())

    def is_test(self, rel):
        """The default, and the family's own test-file marks."""
        name = rel.rsplit("/", 1)[-1]
        if any(mark in name for mark in self.test_marks):
            return True
        return super().is_test(rel) or "/__tests__/" in "/" + rel

    def _member_role(self, toks, i, called):
        """A name reached through `.`, `?.` or `->`: an attribute, a call
        through the own instance, or a call through another receiver."""
        if not called:
            return "member"
        receiver = toks[i - 2].text if i >= 2 else ""
        return "self_call" if receiver in self.self_names else "member_call"

    def _classify(self, toks, i):
        tok = toks[i]
        if tok.text in self.keywords:
            tok.kind = "kw"
            return
        prev = toks[i - 1].text if i else ""
        nxt = toks[i + 1].text if i + 1 < len(toks) else ""
        if prev in (".", "?.", "->"):
            tok.role = self._member_role(toks, i, nxt == "(")
        elif nxt == "(" or (nxt == "!" and self.family == "rust"):
            tok.role = "call"
        elif nxt != "::":
            first = tok.text[:1]
            tok.local = first == "_" or first.islower()

    def read(self, rel, text):
        text = "\n".join(split_lines(text))
        toks = brace_lex.lex(text, self.options)
        match = brace_units.match_brackets(toks)
        found = brace_units.scan(toks, match, self.grammar)
        for i, tok in enumerate(toks):
            if tok.kind == "name":
                self._classify(toks, i)
        for item in found:
            if item.decl.name_at >= 0:
                toks[item.decl.name_at].role = "def"
                toks[item.decl.name_at].local = False
        lines = text.split("\n")
        return [build_unit(self._span(rel, toks, match, item), lines) for item in found]

    def _span(self, rel, toks, match, item):
        decl = item.decl
        end = match[decl.body]
        open_, close = decl.params
        inside = [toks[open_]] if open_ == close else toks[open_ + 1 : close]
        qualname, is_method, owner = brace_units.qualify(item)
        return Span(
            path=rel,
            family=self.family,
            qualname=qualname,
            toks=toks[decl.start : end + 1],
            body_lo=decl.body - decl.start + 1,
            body_hi=end - decl.start,
            line=toks[decl.start].line,
            end_line=toks[end].last_line,
            params=[t.text for t in inside if t.local],
            is_method=is_method,
            owner=owner,
            bare_self=self.bare_self,
        )

    def blank(self, text):
        return brace_lex.blank("\n".join(split_lines(text)), self.options)


def _grammar(**kw):
    """A family's grammar; its declaration stops are its containers, its
    function keywords and `decl_stops`, unless `decl_stops_exact` names them."""
    containers = kw.pop("containers", frozenset())
    fn_keywords = kw.pop("fn_keywords", frozenset())
    extra_not = kw.pop("not_names", frozenset())
    stops = kw.pop("decl_stops", frozenset())
    exact = kw.pop("decl_stops_exact", None)
    return Grammar(
        fn_keywords=fn_keywords,
        containers=containers,
        not_names=_CONTROL | extra_not,
        not_type_prev=_NOT_TYPE_PREV,
        decl_stops=(containers | fn_keywords | stops) if exact is None else exact,
        **kw,
    )


_JS_GRAMMAR = _grammar(
    containers=_words("class interface"),
    fn_keywords=_words("function"),
    not_names=_words("function with await yield import super"),
    decl_stops=_words("const let var return"),
    stops=frozenset((";", "=", "=>", ")", "]", "}", ",")),
    shorthand=True,
)
# JS and TS are one family; JSX is read where it may stand, not in `.ts`
# files, whose `<T>x` is a type assertion.
JS = BraceReader(
    "js",
    (".js", ".mjs", ".cjs", ".jsx", ".tsx"),
    Options(regex=True, template=True, dollar_ident=True, jsx=True),
    _JS_GRAMMAR,
    _JS_KEYWORDS,
    test_marks=(".test.", ".spec."),
)
TS = BraceReader(
    "js",
    (".ts", ".mts", ".cts"),
    Options(regex=True, template=True, dollar_ident=True),
    _JS_GRAMMAR,
    _JS_KEYWORDS,
    test_marks=(".test.", ".spec."),
)
CSHARP = BraceReader(
    "csharp",
    (".cs",),
    Options(csharp_strings=True, preprocessor=True),
    _grammar(
        containers=_words("class struct interface record enum"),
        not_names=_words(
            "foreach using lock fixed checked unchecked nameof when stackalloc base this"
        ),
        decl_stops_exact=frozenset(),
        keywordless=True,
        init_lists=True,
    ),
    _CSHARP_KEYWORDS,
    bare_self=True,
    test_marks=("Tests.cs", "Test.cs"),
)
JAVA = BraceReader(
    "java",
    (".java",),
    Options(text_blocks=True, dollar_ident=True),
    _grammar(
        containers=_words("class interface enum record"),
        not_names=_words("synchronized super this assert"),
        keywordless=True,
    ),
    _JAVA_KEYWORDS,
    bare_self=True,
    test_marks=("Test.java", "Tests.java"),
)
KOTLIN = BraceReader(
    "kotlin",
    (".kt", ".kts"),
    Options(kotlin_strings=True, nested_comments=True, dollar_ident=True),
    _grammar(
        containers=_words("class interface object"),
        fn_keywords=_words("fun"),
        decl_stops=_words("val var"),
        kotlin=True,
    ),
    _KOTLIN_KEYWORDS,
    bare_self=True,
    test_marks=("Test.kt", "Tests.kt"),
)
GO = BraceReader(
    "go",
    (".go",),
    Options(go_raw=True),
    _grammar(
        fn_keywords=_words("func"),
        decl_stops_exact=_words("type var const import"),
        go=True,
    ),
    _GO_KEYWORDS,
    self_names=frozenset(),
)
RUST = BraceReader(
    "rust",
    (".rs",),
    Options(rust=True, nested_comments=True, multiline_strings=True),
    _grammar(
        containers=_words("impl trait"),
        fn_keywords=_words("fn"),
        decl_stops_exact=_words("fn struct enum mod use static"),
        stops=frozenset((";", "=>", ")", "]", "}")),
        rust=True,
    ),
    _RUST_KEYWORDS,
    self_names=frozenset(("self",)),
)
C_CPP = BraceReader(
    "c",
    (".c", ".h", ".cc", ".cpp", ".cxx", ".hpp"),
    Options(cpp_raw=True, preprocessor=True, digit_quotes=True),
    _grammar(
        containers=_words("class struct union"),
        not_names=_words(
            "constexpr alignas alignof decltype noexcept static_assert requires "
            "static_cast dynamic_cast reinterpret_cast const_cast defined "
            "__attribute__ __declspec"
        ),
        keywordless=True,
        init_lists=True,
        qualified=True,
        struct_returns=True,
    ),
    _C_KEYWORDS,
    bare_self=True,
)

READERS = (JS, TS, CSHARP, JAVA, KOTLIN, GO, RUST, C_CPP)
