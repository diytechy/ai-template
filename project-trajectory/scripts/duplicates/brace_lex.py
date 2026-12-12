"""The duplicate finder's lexer for the brace languages (WI-1153): JS/TS, C#,
Java, Kotlin, Go, Rust and C/C++, one table of options per family.

It yields the significant tokens (`token_units.Tok`, kind `name`, `str`,
`num` or `op`), comments and layout out, each with its first and last line.
What it reads, by option:

  * `//` line comments and `/* */` block comments, nested where the family
    nests them (Rust, Kotlin); C, C++ and C# preprocessor lines (a `#` first
    on its line, through its `\\` continuations);
  * double- and single-quoted strings (a single quote is a char literal
    outside JS; in Rust it is a char only when it closes after one character
    or one escape, else it starts a lifetime, read as a name);
  * JS regex literals, where a `/` cannot be division (after an operator, a
    keyword such as `return`, or nothing), classes `[...]` included, and a
    `/` with no closing `/` on its line read as division;
  * interpolated strings, whose expressions are lexed as tokens between the
    string's pieces and the markers `${` and `}$`, nested to any depth: JS
    template literals (`${...}`), Kotlin strings and raw strings (`${...}`),
    C# `$"..."` (`{...}`, `{{` an escaped brace); a token inside one carries
    its nesting depth;
  * raw and verbatim strings: Rust `r"..."`, `r#"..."#` and their byte forms,
    C++ `R"delim(...)delim"`, C# `@"..."` (a doubled quote escapes) and
    `\"\"\"` raw strings, Java and Kotlin text blocks, Go raw backtick strings;
  * C++14 digit separators, a quote between two digits (`1'000`), as part
    of the number;
  * JSX (`.js`, `.jsx`, `.mjs`, `.cjs` and `.tsx`): a `<` where an operand
    can start (where a `/` would open a regex) and a name or `>` follows
    opens an element or fragment, read to its closing tag: its tag and
    attribute names as words, its attribute strings and its text (layout
    collapsed) as strings, so a quote or `//` in it is text, and each
    `{...}` as nested code between the markers `${` and `}$`. An element
    that does not close is no element: the `<` is read again as an
    operator, so a TypeScript generic arrow (`<T,>(x) =>`) is unchanged.

An unterminated string, comment or interpolation raises `ReadError`.

Implements: SR-182, LLR-672

Component: CMP-007
"""

import re
from dataclasses import dataclass

from duplicates.token_units import TextLexer
from duplicates.units import ReadError


@dataclass(frozen=True)
class Options:
    """What one family's source can hold."""

    regex: bool = False
    template: bool = False
    go_raw: bool = False
    kotlin_strings: bool = False
    text_blocks: bool = False
    csharp_strings: bool = False
    rust: bool = False
    cpp_raw: bool = False
    preprocessor: bool = False
    nested_comments: bool = False
    dollar_ident: bool = False
    multiline_strings: bool = False
    digit_quotes: bool = False
    jsx: bool = False


_OPS = sorted(
    (
        ">>>=",
        "<<=",
        "...",
        "===",
        "!==",
        "**=",
        "&&=",
        "||=",
        "??=",
        "->",
        "=>",
        "::",
        "?.",
        "??",
        "==",
        "!=",
        "<=",
        ">=",
        "&&",
        "||",
        "++",
        "--",
        "+=",
        "-=",
        "*=",
        "/=",
        "%=",
        "&=",
        "|=",
        "^=",
        "<<",
        "**",
        "..",
        ":=",
        "<-",
    ),
    key=len,
    reverse=True,
)
_NUMBER_BODY = r"(?:\.\d|\d)(?:[\w]|\.(?![.\w]*\()(?!\.){})*(?:(?<=[eEpP])[+-]\w+)?"
_NUMBER = re.compile(_NUMBER_BODY.format(""))
# C++14 digit separators: a quote between two digits (`1'000`, `0xFF'FF`).
_NUMBER_QUOTED = re.compile(_NUMBER_BODY.format("|(?<=[0-9A-Fa-f])'(?=[0-9A-Fa-f])"))
_IDENT = re.compile(r"[^\W\d]\w*")
_IDENT_DOLLAR = re.compile(r"(?:[^\W\d]|\$)(?:\w|\$)*")
_JSX_NAME = re.compile(r"[A-Za-z_$][\w$.:-]*")
_JSX_ATTR = re.compile(r"[A-Za-z_$][\w$:-]*")
_JSX_CLOSE = re.compile(r"</\s*([\w$.:-]*)\s*>")
_RUST_RAW = re.compile(r'b?r(#*)"')
_CSHARP_QUOTE = re.compile(r'(\$@|@\$|@|\$)?("""|")')
_CPP_RAW = re.compile(r'(?:u8|u|U|L)?R"([^()\\\s]{0,16})\(')
_REGEX_AFTER = frozenset(
    (
        "return",
        "typeof",
        "instanceof",
        "in",
        "of",
        "new",
        "delete",
        "void",
        "throw",
        "case",
        "do",
        "else",
        "yield",
        "await",
    )
)
_DIVISION_AFTER_OPS = frozenset((")", "]", "++", "--"))


class _Lexer(TextLexer):
    """One pass over one file's text."""

    def __init__(self, text, opts):
        super().__init__(text)
        self.o = opts
        self.nest = 0
        self.ident = _IDENT_DOLLAR if opts.dollar_ident else _IDENT
        self.number = _NUMBER_QUOTED if opts.digit_quotes else _NUMBER
        self.handlers = self._handlers()

    def _handlers(self):
        o = self.o
        chosen = [self._comment]
        chosen += [self._preprocessor] if o.preprocessor else []
        chosen += [self._rust_raw, self._rust_quote] if o.rust else []
        chosen += [self._cpp_raw] if o.cpp_raw else []
        chosen += [self._csharp] if o.csharp_strings else []
        chosen += [self._text_block] if (o.text_blocks or o.kotlin_strings) else []
        chosen += [self._template] if o.template else []
        chosen += [self._go_raw] if o.go_raw else []
        chosen += [self._regex] if o.regex else []
        chosen += [self._jsx] if o.jsx else []
        return chosen + [self._string, self._number, self._name]

    # --- the frame ------------------------------------------------------------

    def emit(self, kind, start, end, text=None, **extra):
        return super().emit(kind, start, end, text, nest=self.nest, **extra)

    def step(self):
        if self.s[self.i].isspace():
            self.i += 1
            return
        for handler in self.handlers:
            if handler():
                return
        self._op()

    def at(self, text):
        return self.s.startswith(text, self.i)

    # --- comments ---------------------------------------------------------------

    def _comment(self):
        start = self.i
        if self.at("//"):
            end = self.s.find("\n", self.i)
            self.i = self.n if end < 0 else end
        elif self.at("/*"):
            self.i = self._block_end(self.i + 2)
        else:
            return False
        self.comments.append((start, self.i))
        return True

    def _block_end(self, j):
        depth = 1
        while j < self.n:
            if self.s.startswith("*/", j):
                depth -= 1
                j += 2
                if not depth:
                    return j
            elif self.o.nested_comments and self.s.startswith("/*", j):
                depth += 1
                j += 2
            else:
                j += 1
        return self.fail("block comment")

    def _preprocessor(self):
        if self.s[self.i] != "#":
            return False
        line_start = self.starts[self.line_of(self.i) - 1]
        if self.s[line_start : self.i].strip():
            return False
        j = self.i
        while True:
            end = self.s.find("\n", j)
            if end < 0:
                self.i = self.n
                return True
            if not self.s[j:end].rstrip("\r").endswith("\\"):
                self.i = end
                return True
            j = end + 1

    # --- strings ----------------------------------------------------------------

    def quoted(
        self, body, close, escape="\\", doubled=False, interp="", multiline=False
    ):
        """Read a string from `body` (just after its opening) to `close`;
        emit its pieces, lexing each interpolation; return the end offset."""
        piece, j = self.i, body
        while j < self.n:
            if escape and self.s[j] == escape:
                j += 2
            elif doubled and self.s.startswith(close * 2, j):
                j += 2 * len(close)
            elif self.s.startswith(close, j):
                self.emit("str", piece, j + len(close))
                return j + len(close)
            elif interp and self.s.startswith(interp, j):
                j = self._interpolation(piece, j, interp)
                piece = j
            elif self.s[j] == "\n" and not multiline:
                break
            else:
                j += 1
        self.i = piece
        return self.fail("string")

    def _interpolation(self, piece, j, opener):
        if opener == "{" and self.s.startswith("{{", j):
            return j + 2
        self.emit("str", piece, j)
        return self._nested_code(j, len(opener))

    def _nested_code(self, j, width):
        """Lex the code after the opener at `j` (`width` long) to its closing
        `}` as tokens one level deeper, between the markers `${` and `}$`;
        return the offset after the `}`."""
        self.emit("op", j, j + width, "${")
        self.i = j + width
        self.nest += 1
        depth = 0
        while self.i < self.n:
            ch = self.s[self.i]
            if ch == "}" and not depth:
                self.nest -= 1
                self.emit("op", self.i, self.i + 1, "}$")
                return self.i + 1
            depth += (ch == "{") - (ch == "}")
            self.step()
        return self.fail("interpolation")

    def _string(self):
        ch = self.s[self.i]
        if ch not in "\"'":
            return False
        multiline = self.o.multiline_strings and ch == '"'
        interp = "${" if self.o.kotlin_strings and ch == '"' else ""
        self.i = self.quoted(self.i + 1, ch, interp=interp, multiline=multiline)
        return True

    def _template(self):
        if self.s[self.i] != "`":
            return False
        self.i = self.quoted(self.i + 1, "`", interp="${", multiline=True)
        return True

    def _go_raw(self):
        if self.s[self.i] != "`":
            return False
        self.i = self.quoted(self.i + 1, "`", escape="", multiline=True)
        return True

    def _text_block(self):
        if not self.at('"""'):
            return False
        escape = "" if self.o.kotlin_strings else "\\"
        interp = "${" if self.o.kotlin_strings else ""
        self.i = self.quoted(
            self.i + 3, '"""', escape=escape, interp=interp, multiline=True
        )
        return True

    def _csharp(self):
        m = _CSHARP_QUOTE.match(self.s, self.i)
        if not m or not m.group(1) and m.group(2) == '"':
            return False
        prefix, quote = m.group(1) or "", m.group(2)
        verbatim = "@" in prefix or quote == '"""'
        self.i = self.quoted(
            m.end(),
            quote,
            escape="" if verbatim else "\\",
            doubled="@" in prefix,
            interp="{" if "$" in prefix else "",
            multiline=verbatim,
        )
        return True

    def _rust_raw(self):
        m = _RUST_RAW.match(self.s, self.i)
        if not m:
            return False
        self.i = self.quoted(m.end(), '"' + m.group(1), escape="", multiline=True)
        return True

    def _rust_quote(self):
        """A Rust char literal (`'a'`, `'\\n'`, `b'a'`) or a lifetime (`'a`)."""
        start = self.i + (1 if self.at("b'") else 0)
        if self.s[start] != "'":
            return False
        body = start + 1
        if body < self.n and self.s[body] == "\\":
            self.i = self.quoted(body, "'")
            return True
        if body + 1 < self.n and self.s[body + 1] == "'":
            self.emit("str", self.i, body + 2)
            self.i = body + 2
            return True
        m = _IDENT.match(self.s, body)
        end = m.end() if m else body
        self.emit("name", self.i, end)
        self.i = end
        return True

    def _cpp_raw(self):
        m = _CPP_RAW.match(self.s, self.i)
        if not m:
            return False
        self.i = self.quoted(m.end(), ")" + m.group(1) + '"', escape="", multiline=True)
        return True

    # --- regex literals ---------------------------------------------------------

    def _regex_allowed(self):
        prev = self.out[-1] if self.out else None
        if prev is None:
            return True
        if prev.kind == "name":
            return prev.text in _REGEX_AFTER
        if prev.kind in ("str", "num"):
            return False
        return prev.text not in _DIVISION_AFTER_OPS

    def _regex(self):
        if self.s[self.i] != "/" or not self._regex_allowed():
            return False
        end = self._regex_end(self.i + 1)
        if end is None:
            return False
        m = _IDENT.match(self.s, end)
        end = m.end() if m else end
        self.emit("str", self.i, end)
        self.i = end
        return True

    def _regex_end(self, j):
        in_class = False
        while j < self.n:
            ch = self.s[j]
            if ch == "\\":
                j += 2
                continue
            if ch == "\n":
                return None
            if ch == "/" and not in_class:
                return j + 1
            in_class = (in_class or ch == "[") and ch != "]"
            j += 1
        return None

    # --- JSX ------------------------------------------------------------------

    def _jsx(self):
        """A JSX element at an operand's start; when it does not close, no
        element, and the `<` is left for the operator reading."""
        nxt = self.s[self.i + 1 : self.i + 2]
        if self.s[self.i] != "<" or not (nxt == ">" or _JSX_NAME.match(nxt)):
            return False
        if not self._regex_allowed():
            return False
        mark = (self.i, len(self.out), len(self.comments), self.nest)
        try:
            self.i = self._element(self.i)
        except ReadError:
            self.i, self.nest = mark[0], mark[3]
            del self.out[mark[1] :], self.comments[mark[2] :]
            return False
        return True

    def _jsx_fail(self, j):
        self.i = j
        self.fail("JSX element")

    def _space(self, j):
        while j < self.n and self.s[j].isspace():
            j += 1
        return j

    def _element(self, j):
        """Read the element or fragment whose `<` is at `j`; return its end."""
        m = _JSX_NAME.match(self.s, j + 1)
        name, end = (m.group(0), m.end()) if m else ("", j + 1)
        self.emit("kw", j, end)
        end, closed = self._jsx_attributes(end)
        return end if closed else self._jsx_children(end, name)

    def _jsx_attributes(self, j):
        """`(end, self-closed)` after a tag's attributes and its `>` or `/>`."""
        first = True
        while True:
            j = self._space(j)
            for end, closed in (("/>", True), (">", False)):
                if self.s.startswith(end, j):
                    self.emit("kw", j, j + len(end))
                    return j + len(end), closed
            if self.s.startswith("{", j):
                j = self._nested_code(j, 1)
                continue
            m = _JSX_ATTR.match(self.s, j)
            if not m or (first and m.group(0) == "extends"):
                self._jsx_fail(j)
            self.emit("kw", j, m.end())
            j, first = self._space(m.end()), False
            if self.s.startswith("=", j):
                j = self._jsx_value(self._space(j + 1))

    def _jsx_value(self, j):
        quote = self.s[j : j + 1]
        if quote and quote in "\"'":
            end = self.s.find(quote, j + 1)
            if end < 0:
                self._jsx_fail(j)
            self.emit("str", j, end + 1)
            return end + 1
        if quote == "{":
            return self._nested_code(j, 1)
        if quote == "<":
            return self._element(j)
        return self._jsx_fail(j)

    def _jsx_children(self, j, name):
        """Read an element's children and its closing tag; return its end."""
        while j < self.n:
            if self.s.startswith("</", j):
                m = _JSX_CLOSE.match(self.s, j)
                if not m or m.group(1) != name:
                    self._jsx_fail(j)
                self.emit("kw", j, m.end())
                return m.end()
            if self.s[j] == "<":
                j = self._element(j)
            elif self.s[j] == "{":
                j = self._nested_code(j, 1)
            else:
                j = self._jsx_text(j)
        return self._jsx_fail(j)

    def _jsx_text(self, j):
        ends = [k for k in (self.s.find("<", j), self.s.find("{", j)) if k >= 0]
        end = min(ends) if ends else self.n
        raw = self.s[j:end]
        words = " ".join(raw.split())
        if words:
            lo = j + len(raw) - len(raw.lstrip())
            self.emit("str", lo, j + len(raw.rstrip()), text=words)
        return end

    # --- the rest ---------------------------------------------------------------

    def _number(self):
        m = self.number.match(self.s, self.i)
        if not m or not (self.s[self.i].isdigit() or self.s[self.i] == "."):
            return False
        self.emit("num", self.i, m.end())
        self.i = m.end()
        return True

    def _name(self):
        if self.o.kotlin_strings and self.s[self.i] == "`":
            end = self.s.find("`", self.i + 1)
            if end < 0:
                self.fail("quoted name")
            self.emit("name", self.i + 1, end)
            self.i = end + 1
            return True
        m = self.ident.match(self.s, self.i)
        if not m:
            return False
        self.emit("name", self.i, m.end())
        self.i = m.end()
        return True

    def _op(self):
        for op in _OPS:
            if self.at(op):
                break
        else:
            op = self.s[self.i]
        self.emit("op", self.i, self.i + len(op))
        self.i += len(op)


def lex(text, opts):
    """The significant tokens of `text`; raises `ReadError` on an
    unterminated string, comment or interpolation."""
    return _Lexer(text, opts).run()


def blank_spans(text, spans):
    """`text` with every character of each `(start, end)` span but a newline
    made a space, so every line keeps its number."""
    chars = list(text)
    for start, end in spans:
        for k in range(start, end):
            if chars[k] != "\n":
                chars[k] = " "
    return "".join(chars)


def blank(text, opts):
    """`text` with its comments blanked, every line kept; raises `ReadError`
    as `lex` does."""
    lexer = _Lexer(text, opts)
    lexer.run()
    return blank_spans(text, lexer.comments)
