"""One duplicate-finder unit from a classified token span (WI-1153).

The lexer-based readers (the brace languages, shell) and the PowerShell
reader classify each token of a file once, then hand each function's span to
`build_unit`, which computes what the modes read, the way the Python reader
computes it from the AST:

  * the IDENTICAL KEY: every token of the span in order, comments and layout
    already out, the own name as `$f`, each likely local renamed in order of
    first use (`$v0`, `$v1`, ...), every other token kept with its kind, so a
    changed constant or operator is another function;
  * the TOKEN STREAM: a likely local as `$v`, a string `$s`, a number `$n`,
    the own name `$f`, every other token as written;
  * the BEHAVIOUR FEATURES: `call:` each called name, `attr:` each member
    read, `const:` each literal, `kw:` each named argument, `param:` each own
    parameter; counted;
  * the DIRECT CALLS a wrapper pair is judged by: a bare-name call as
    `("name", name, "")` (these readers resolve no imports, so a wrapper is
    judged within one file), a call through the own instance as
    `("self", name, owner)`, and, where the reader asks for it (a language
    whose bare call inside a class reaches the class's own method), a bare
    call inside a class as both;
  * the CODE LINES: the distinct lines on which a token strictly inside the
    body's braces starts or ends.

`TextLexer` is the lexers' shared walk: the text, the cursor, the tokens and
comments found, line numbers by offset, and `step` called to the end.

Implements: SR-182, LLR-671

Component: CMP-007
"""

import bisect
import hashlib
import re
from collections import Counter
from dataclasses import dataclass, field

from duplicates.units import ReadError, Unit

_CALL_ROLES = ("call", "member_call", "self_call")
_NEWLINE = re.compile("\n")
_LITERALS = ("str", "num")


@dataclass
class Tok:
    """One significant token: its kind (`name`, `var`, `str`, `num`, `op` or
    `kw`), its text, its first and last lines, and what the reader decided."""

    kind: str
    text: str
    line: int
    end_line: int = 0
    local: bool = False
    role: str = ""
    norm: str = ""
    nest: int = 0

    @property
    def last_line(self):
        return self.end_line or self.line


@dataclass
class Span:
    """One function's tokens, from its header's first token to its body's
    closing brace, with what the unit record needs beside them."""

    path: str
    family: str
    qualname: str
    toks: list
    body_lo: int
    body_hi: int
    line: int
    end_line: int
    params: list = field(default_factory=list)
    is_method: bool = False
    owner: str = ""
    bare_self: bool = False
    scope: tuple = ()


def _key_text(tok, renamed):
    if tok.role == "def":
        return "$f"
    if tok.local:
        name = tok.norm or tok.text
        return renamed.setdefault(name, "$v{}".format(len(renamed)))
    return tok.kind + ":" + tok.text


def _stream_text(tok):
    if tok.role == "def":
        return "$f"
    if tok.local:
        return "$v"
    if tok.kind == "str":
        return "$s"
    if tok.kind == "num":
        return "$n"
    return tok.text


def _feature(tok):
    if tok.role in _CALL_ROLES:
        return "call:" + tok.text
    if tok.role == "member":
        return "attr:" + tok.text
    if tok.role == "kwarg":
        return "kw:" + tok.text
    if tok.kind in _LITERALS:
        return "const:" + tok.text
    return None


def _call(tok, span):
    """The direct calls one token makes, as `units.Unit.calls` states them."""
    if tok.role == "self_call" and span.owner:
        return [("self", tok.text, span.owner)]
    if tok.role != "call":
        return []
    calls = [("name", tok.text, "")]
    if span.bare_self and span.owner:
        calls.append(("self", tok.text, span.owner))
    return calls


def _digest(lines, first, last):
    text = "\n".join(lines[first - 1 : last])
    return hashlib.sha256(text.encode("utf-8", "surrogateescape")).hexdigest()[:16]


def build_unit(span, lines):
    """The `Unit` of one span; `lines` are the file's lines, LF-split."""
    renamed, key, stream, features = {}, [], [], []
    calls, code = set(), set()
    for index, tok in enumerate(span.toks):
        key.append(_key_text(tok, renamed))
        stream.append(_stream_text(tok))
        feature = _feature(tok)
        if feature:
            features.append(feature)
        calls.update(_call(tok, span))
        if span.body_lo <= index < span.body_hi:
            code.update((tok.line, tok.last_line))
    features += ["param:" + p for p in span.params]
    joined = "\x1f".join(key)
    return Unit(
        path=span.path,
        qualname=span.qualname,
        family=span.family,
        line=span.line,
        end_line=span.end_line,
        code_lines=len(code),
        digest=_digest(lines, span.line, span.end_line),
        key=hashlib.sha256(joined.encode("utf-8", "surrogateescape")).hexdigest(),
        tokens=stream,
        features=dict(Counter(features)),
        calls=frozenset(calls),
        is_method=span.is_method,
        scope=span.scope,
    )


class TextLexer:
    """The walk the brace and shell lexers share; a subclass gives `step`,
    which consumes at least one character per call."""

    def __init__(self, text):
        self.s, self.n, self.i = text, len(text), 0
        self.out, self.comments = [], []
        self.starts = [0] + [m.end() for m in _NEWLINE.finditer(text)]

    def line_of(self, offset):
        return bisect.bisect_right(self.starts, offset)

    def emit(self, kind, start, end, text=None, **extra):
        tok = Tok(
            kind=kind,
            text=self.s[start:end] if text is None else text,
            line=self.line_of(start),
            end_line=self.line_of(max(start, end - 1)),
            **extra,
        )
        self.out.append(tok)
        return tok

    def fail(self, what):
        raise ReadError("{} not closed (line {})".format(what, self.line_of(self.i)))

    def step(self):
        raise NotImplementedError

    def run(self):
        while self.i < self.n:
            self.step()
        return self.out


def split_lines(text):
    """`text` with CRLF and a lone CR read as LF, split on LF."""
    return text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
