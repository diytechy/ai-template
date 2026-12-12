"""The duplicate finder's shell reader (WI-1153): every function of a `.sh`
or `.bash` file as a unit.

A lexer plus brace matching, as for the brace languages:

  * words split at blanks and the operators `; & | ( ) < >`; a backslash
    escapes one character and joins a line to the next;
  * a `#` starting a word comments out the rest of its line;
  * single quotes, double quotes (whose `$` forms are read inside them),
    `$'...'`, backticks, `$name`, `${...}`, `$(...)` and `$((...))`, the
    last two lexed as nested commands;
  * a HEREDOC (`<<WORD`, `<<-WORD`, the word quoted or not; `<<<` is a
    here-string, not a heredoc): its body, the lines after the operator's
    line up to the one that is the word (tabs stripped first for `<<-`), is
    one string, since it is another program's text; a body with no closing
    line runs to the end of the file, as bash reads it;
  * the first word of a command is the command it calls, or a keyword, or
    `{` / `}`; a leading `name=` is an assignment, and `for`'s and
    `select`'s word is a variable;
  * a `case` clause's patterns (after `in` or a clause's `;;`, `;&` or
    `;;&`, up to `)`) are text, never commands, and a substitution inside a
    declaring builtin's argument (`local x=$(cmd)`) reads its own command.

A FUNCTION is `name () { ... }`, `function name { ... }` or
`function name () { ... }`; one inside another's body is `Outer.Inner`.
Its SCOPE (`units.Unit.scope`) is the compound commands around it, each
branch of an `if` (`then`, `elif`, `else`) or a `case` (each clause) its
own, a `do ... done` body, a `{ ... }` group or body, a `( ... )` subshell
or a `$( ... )` substitution, and a definition after `&&`, `||` or `|` a
scope of its own; two definitions of one name are one redefinition only
within one scope. A
variable whose name starts with a lowercase letter or `_` is a likely local.
A newline is a command separator, so layout is ignored but two commands
never read as one. An unterminated quote or substitution, or unbalanced
braces, raises `ReadError`.

Implements: SR-182, LLR-671, LLR-675

Component: CMP-007
"""

import itertools
import re

from duplicates.brace_lex import blank_spans
from duplicates.token_units import Span, TextLexer, Tok, build_unit, split_lines
from duplicates.units import Reader, ReadError

FAMILY = "shell"
EXTENSIONS = (".sh", ".bash")

_OPS = (
    ";;&",
    "<<<",
    "<<-",
    "&&",
    "||",
    ";;",
    ";&",
    "|&",
    "<<",
    ">>",
    "<&",
    ">&",
    "<>",
    "&>",
    ";",
    "&",
    "|",
    "(",
    ")",
    "<",
    ">",
)
_OP_CHARS = frozenset(";&|()<>")
_KEYWORDS = frozenset(
    [
        "if",
        "then",
        "else",
        "elif",
        "fi",
        "for",
        "while",
        "until",
        "do",
        "done",
        "case",
        "esac",
        "in",
        "function",
        "select",
        "time",
        "!",
        "[[",
        "]]",
    ]
)
_CMD_AFTER_OPS = frozenset(
    (";", "&&", "||", "|", "&", "|&", "(", ")", ";;", ";&", ";;&", "\n", "$(")
)
_CMD_AFTER_KW = frozenset(
    ("then", "do", "else", "elif", "if", "while", "until", "!", "time")
)
_REDIRECTS = frozenset(("<", ">", ">>", "<&", ">&", "<>", "&>", "<<<"))
_SEPARATORS = frozenset(
    (";", "{", "(", "$(", "&&", "||", "|", "then", "do", "else", "in")
)
_ASSIGN = re.compile(r"([A-Za-z_]\w*)(?:\[[^\]]*\])?\+?=")
_VAR = re.compile(r"[#!]?([A-Za-z_]\w*)")
_SPECIAL_VARS = frozenset("0123456789@#?$!-*")
_DECLARING = frozenset(("local", "declare", "export", "readonly", "typeset", "read"))
_IDENT = re.compile(r"[A-Za-z_]\w*$")
_ARITH = re.compile(r"\$?(?P<name>[A-Za-z_]\w*)|(?P<num>\d\w*)|[^\s\w$]+")


def _local(name):
    first = name[:1]
    return first == "_" or first.islower()


class _Lexer(TextLexer):
    """One pass over one shell file."""

    def __init__(self, text):
        super().__init__(text)
        self.heredocs = []
        self.cmd_pos, self.expect_var, self.after_function = True, False, False
        self.declaring = False
        self.heredoc_next = ""
        self.cases, self.case_wait_in, self.in_pattern = 0, False, False

    def step(self):
        ch = self.s[self.i]
        if ch in " \t\r":
            self.i += 1
        elif ch == "\\" and self.s.startswith("\n", self.i + 1):
            self.i += 2
        elif ch == "\n":
            self._newline()
        elif ch == "#":
            end = self.s.find("\n", self.i)
            end = self.n if end < 0 else end
            self.comments.append((self.i, end))
            self.i = end
        elif ch in _OP_CHARS:
            self._op()
        else:
            self._word()

    # --- operators and heredocs -------------------------------------------------

    def _op(self):
        op = next(o for o in _OPS if self.s.startswith(o, self.i))
        self.emit("op", self.i, self.i + len(op))
        self.i += len(op)
        if op in ("<<", "<<-"):
            self.heredoc_next = op
        if op == ")" and self.in_pattern:
            self.in_pattern = False
        elif op in (";;", ";&", ";;&") and self.cases:
            self.in_pattern = True
        if op in _CMD_AFTER_OPS:
            self.cmd_pos, self.declaring = True, False
        elif op in _REDIRECTS or op in ("<<", "<<-"):
            self.cmd_pos = False

    def _newline(self):
        self.emit("op", self.i, self.i + 1)
        self.i += 1
        self.cmd_pos, self.declaring = True, False
        pending, self.heredocs = self.heredocs, []
        for delim, strip in pending:
            self._heredoc_body(delim, strip)

    def _heredoc_body(self, delim, strip):
        start = pos = self.i
        while pos < self.n:
            end = self.s.find("\n", pos)
            end = self.n if end < 0 else end
            line = self.s[pos:end]
            if (line.lstrip("\t") if strip else line) == delim:
                self.emit("str", start, pos)
                self.i = min(end + 1, self.n)
                return
            pos = end + 1
        self.emit("str", start, self.n)
        self.i = self.n

    def _delimiter(self):
        start = self.i
        while self.i < self.n and not self.s[self.i].isspace():
            if self.s[self.i] in _OP_CHARS:
                break
            self.i += 1
        raw = self.s[start : self.i]
        word = raw.replace("'", "").replace('"', "").replace("\\", "")
        self.heredocs.append((word, self.heredoc_next == "<<-"))
        self.heredoc_next = ""
        self.emit("str", start, self.i)

    # --- words ------------------------------------------------------------------

    def _word(self):
        if self.heredoc_next:
            self._delimiter()
            return
        at_cmd, first = self.cmd_pos, len(self.out)
        assigned = (at_cmd or self.declaring) and self._assignment()
        self._pieces()
        self._settle(self.out[first:], at_cmd, assigned)

    def _assignment(self):
        m = _ASSIGN.match(self.s, self.i)
        if not m:
            return False
        name = m.group(1)
        self.emit("var", self.i, self.i + len(name), local=_local(name))
        self.emit("op", m.end() - 1, m.end())
        self.i = m.end()
        return True

    def _pieces(self):
        handlers = {
            "'": self._single,
            '"': self._double,
            "$": self._dollar,
            "`": self._backtick,
        }
        lit = self.i
        while self.i < self.n:
            ch = self.s[self.i]
            if ch.isspace() or ch in _OP_CHARS:
                break
            handler = handlers.get(ch)
            if handler is None:
                self.i += 2 if ch == "\\" else 1
                continue
            self._literal(lit)
            handler()
            lit = self.i
        self._literal(lit)

    def _literal(self, start):
        if self.i > start:
            self.emit("str", start, min(self.i, self.n))

    def _case_word(self, word, text):
        """True when the word is `case`'s `in`, a pattern or the `esac`
        ending a pattern list, each settled here."""
        if self.case_wait_in and text == "in":
            word.kind, self.case_wait_in, self.in_pattern = "kw", False, True
        elif not self.in_pattern:
            return False
        elif text == "esac":
            word.kind, self.in_pattern = "kw", False
            self.cases = max(0, self.cases - 1)
        self.cmd_pos = False
        return True

    def _expected_word(self, word, text):
        """True when the word is one a word before it announced: a declared
        variable, a `for` or `select` variable, or a function's name."""
        if self.declaring and _IDENT.match(text):
            word.kind, word.local = "var", _local(text)
        elif self.expect_var:
            word.kind, word.local = "var", _local(text)
            self.expect_var, self.cmd_pos = False, False
        elif self.after_function:
            word.kind, word.role = "name", "call"
            self.after_function, self.cmd_pos = False, True
        else:
            return False
        return True

    def _settle(self, pieces, at_cmd, assigned):
        """Give the word just read its role and move the command position."""
        word = pieces[0] if len(pieces) == 1 and pieces[0].kind == "str" else None
        if word is not None and word.text[:1] in "'\"$`":
            word = None
        text = word.text if word is not None else None
        if (self.in_pattern or self.case_wait_in) and self._case_word(word, text):
            return
        if word is not None and self._expected_word(word, text):
            return
        if assigned:
            self.cmd_pos = self.cmd_pos and not self.declaring
            return
        self.cmd_pos = False
        if at_cmd and word is not None:
            self._command_word(word, text)

    def _command_word(self, word, text):
        if text in ("{", "}"):
            word.kind = "op"
            self.cmd_pos = True
        elif text in _KEYWORDS:
            word.kind = "kw"
            self.cmd_pos = text in _CMD_AFTER_KW
            self.expect_var = text in ("for", "select")
            self.after_function = text == "function"
            self._case_keyword(text)
        else:
            word.kind, word.role = "name", "call"
            self.declaring = text in _DECLARING

    def _case_keyword(self, text):
        if text == "case":
            self.cases, self.case_wait_in = self.cases + 1, True
        elif text == "esac":
            self.cases, self.in_pattern = max(0, self.cases - 1), False

    # --- quotes and substitutions -----------------------------------------------

    def _single(self):
        end = self.s.find("'", self.i + 1)
        if end < 0:
            self.fail("single quote")
        self.emit("str", self.i, end + 1)
        self.i = end + 1

    def _backtick(self):
        j = self.i + 1
        while j < self.n and self.s[j] != "`":
            j += 2 if self.s[j] == "\\" else 1
        if j >= self.n:
            self.fail("backtick")
        self.emit("str", self.i, j + 1)
        self.i = j + 1

    def _double(self):
        piece, self.i = self.i, self.i + 1
        while self.i < self.n:
            ch = self.s[self.i]
            if ch == "\\":
                self.i += 2
            elif ch == '"':
                self.i += 1
                self.emit("str", piece, self.i)
                return
            elif ch in "$`":
                self.emit("str", piece, self.i)
                (self._dollar if ch == "$" else self._backtick)()
                piece = self.i
            else:
                self.i += 1
        self.fail("double quote")

    def _dollar(self):
        nxt = self.s[self.i + 1 : self.i + 2]
        if self.s.startswith("((", self.i + 1):
            self._arithmetic()
        elif nxt == "(":
            self._substitution()
        elif nxt == "{":
            self._braced()
        elif nxt == "'":
            self.i += 1
            self._ansi()
        else:
            self._plain_var()

    def _plain_var(self):
        m = _VAR.match(self.s, self.i + 1)
        if m and not m.group(0).startswith(("#", "!")):
            name = m.group(1)
            self.emit("var", self.i, m.end(), text=name, local=_local(name), norm=name)
            self.i = m.end()
            return
        special = self.s[self.i + 1 : self.i + 2] in _SPECIAL_VARS
        end = min(self.i + (2 if special else 1), self.n)
        self.emit("name" if special else "str", self.i, end)
        self.i = end

    def _braced(self):
        depth, j = 0, self.i + 1
        while j < self.n:
            depth += (self.s[j] == "{") - (self.s[j] == "}")
            if depth == 0:
                break
            j += 1
        if j >= self.n:
            self.fail("${")
        inner = self.s[self.i + 2 : j]
        m = _VAR.match(inner)
        if m:
            name = m.group(1)
            self.emit("var", self.i, j + 1, text=name, local=_local(name), norm=name)
            rest = inner[: m.start(1)] + inner[m.end() :]
            if rest:
                self.emit("str", self.i, j + 1, text=rest)
        else:
            self.emit("name", self.i, j + 1)
        self.i = j + 1

    def _ansi(self):
        j = self.i + 1
        while j < self.n and self.s[j] != "'":
            j += 2 if self.s[j] == "\\" else 1
        if j >= self.n:
            self.fail("$'")
        self.emit("str", self.i - 1, j + 1)
        self.i = j + 1

    def _arithmetic(self):
        """`$((...))`: each name in it a variable, each number a number."""
        depth, j = 0, self.i + 1
        while j < self.n:
            depth += (self.s[j] == "(") - (self.s[j] == ")")
            j += 1
            if depth == 0:
                break
        if depth:
            self.fail("$((")
        self.emit("op", self.i, self.i + 3)
        for m in _ARITH.finditer(self.s, self.i + 3, j - 2):
            name = m.group("name")
            kind = "var" if name else ("num" if m.group("num") else "op")
            extra = {"local": _local(name), "norm": name} if name else {}
            self.emit(kind, m.start(), m.end(), text=name or None, **extra)
        self.emit("op", j - 2, j)
        self.i = j

    def _substitution(self):
        self.emit("op", self.i, self.i + 2)
        self.i += 2
        saved = self.cmd_pos, self.expect_var, self.after_function, self.declaring
        self.cmd_pos, self.declaring, depth = True, False, 0
        while self.i < self.n:
            if self.s[self.i] == ")" and depth == 0:
                self.emit("op", self.i, self.i + 1)
                self.i += 1
                self.cmd_pos, self.expect_var, self.after_function = saved[:3]
                self.declaring = saved[3]
                return
            before = len(self.out)
            self.step()
            for tok in self.out[before:]:
                if tok.kind == "op":
                    depth += (tok.text in ("(", "$(")) - (tok.text == ")")
        self.fail("$(")


# --- functions ----------------------------------------------------------------


def _skip_newlines(toks, j):
    while j < len(toks) and toks[j].kind == "op" and toks[j].text == "\n":
        j += 1
    return j


def _is_op(toks, j, text):
    return j < len(toks) and toks[j].kind == "op" and toks[j].text == text


def _function_at(toks, i):
    """`(start, name index, body index)` of a function defined at `i`."""
    tok = toks[i]
    if tok.kind == "kw" and tok.text == "function":
        name_at, j = i + 1, i + 2
    elif tok.role == "call" and _is_op(toks, i + 1, "("):
        name_at, j = i, i + 1
    else:
        return None
    if name_at >= len(toks) or toks[name_at].kind != "name":
        return None
    if _is_op(toks, j, "(") and _is_op(toks, j + 1, ")"):
        j += 2
    elif tok.kind != "kw":
        return None
    j = _skip_newlines(toks, j)
    return (i, name_at, j) if _is_op(toks, j, "{") else None


def _braces(toks):
    stack, match = [], {}
    for i, tok in enumerate(toks):
        if tok.kind != "op" or tok.text not in "{}":
            continue
        if tok.text == "{":
            stack.append(i)
        elif not stack:
            raise ReadError("unbalanced }} (line {})".format(tok.line))
        else:
            j = stack.pop()
            match[i], match[j] = j, i
    if stack:
        raise ReadError("unbalanced {{ (line {})".format(toks[stack[-1]].line))
    return match


def _open_brace(i, match, toks, pending, stack, found):
    claim = pending.pop(i, None)
    if claim is not None:
        found.append(claim + (match[i], [n for n in stack if n]))
    stack.append(toks[claim[1]].text if claim else "")


def functions(toks):
    """`(start, name index, body index, body end, outer names)` for every
    function, in source order."""
    match = _braces(toks)
    pending, stack, found = {}, [], []
    for i, tok in enumerate(toks):
        brace = tok.text if tok.kind == "op" else ""
        if brace == "{":
            _open_brace(i, match, toks, pending, stack, found)
        elif brace == "}":
            stack.pop()
        else:
            claim = _function_at(toks, i)
            if claim is not None:
                pending[claim[2]] = claim
    return found


# --- scopes -------------------------------------------------------------------

_FRAME_OPEN = {"if": "if", "case": "case", "do": "do", "{": "{", "(": "(", "$(": "("}
_FRAME_BRANCH = {"elif": "if", "else": "if", ";;": "case", ";&": "case", ";;&": "case"}
_FRAME_CLOSE = {"fi": "if", "esac": "case", "done": "do", "}": "{", ")": "("}
_LIST_OPS = frozenset(("&&", "||", "|", "|&"))


def _close(frames, kind, fresh=None):
    """Close the innermost frame of `kind` (a `)` only the innermost frame,
    so a `case` pattern's `)` closes nothing); reopen it as a new branch
    when `fresh` is given."""
    if kind == "(":
        at = len(frames) - 1 if frames and frames[-1][0] == "(" else -1
    else:
        kinds = [k for k, _ in frames]
        at = len(kinds) - 1 - kinds[::-1].index(kind) if kind in kinds else -1
    if at < 0:
        return
    del frames[at:]
    if fresh is not None:
        frames.append((kind, next(fresh)))


def _move(frames, text, fresh):
    if text in _FRAME_OPEN:
        frames.append((_FRAME_OPEN[text], next(fresh)))
    elif text in _FRAME_BRANCH:
        _close(frames, _FRAME_BRANCH[text], fresh)
    elif text in _FRAME_CLOSE:
        _close(frames, _FRAME_CLOSE[text])


def scopes(toks, starts):
    """`{index: scope}` for each definition starting at an index in
    `starts`: the ids of the frames around it, one more when an `&&`, `||`
    or `|` comes just before it. An arithmetic expansion opens no frame."""
    frames, fresh, found, arith = [], itertools.count(1), {}, False
    for i, tok in enumerate(toks):
        text = tok.text if tok.kind in ("op", "kw") else ""
        if text == "$((":
            arith = True
        if arith:
            arith = text != "))"
            continue
        if i in starts:
            scope = tuple(ident for _, ident in frames)
            listed = i and toks[i - 1].kind == "op" and toks[i - 1].text in _LIST_OPS
            found[i] = scope + ((next(fresh),) if listed else ())
        _move(frames, text, fresh)
    return found


def _significant(toks):
    """The span's tokens with each newline read as a separator, dropped where
    one already stands."""
    out = []
    for tok in toks:
        if tok.kind == "op" and tok.text == "\n":
            if not out or out[-1].text in _SEPARATORS:
                continue
            tok = Tok("op", ";", tok.line)
        out.append(tok)
    return out


def _span(rel, toks, item, scope):
    start, name_at, body, end, outer = item
    kept = _significant(toks[start : end + 1])
    open_at = next(k for k, t in enumerate(kept) if t is toks[body])
    return Span(
        path=rel,
        family=FAMILY,
        qualname=".".join(outer + [toks[name_at].text]),
        toks=kept,
        body_lo=open_at + 1,
        body_hi=len(kept) - 1,
        line=toks[start].line,
        end_line=toks[end].last_line,
        scope=scope,
    )


def read(rel, text):
    """Every function of one shell file."""
    text = "\n".join(split_lines(text))
    toks = _Lexer(text).run()
    found = functions(toks)
    for item in found:
        toks[item[1]].role = "def"
    lines = text.split("\n")
    scope = scopes(toks, {item[0] for item in found})
    return [build_unit(_span(rel, toks, item, scope[item[0]]), lines) for item in found]


def blank(text):
    """`text` with its comments blanked, every line kept."""
    text = "\n".join(split_lines(text))
    lexer = _Lexer(text)
    lexer.run()
    return blank_spans(text, lexer.comments)


class _ShellReader(Reader):
    family = FAMILY
    extensions = EXTENSIONS

    @staticmethod
    def read(rel, text):
        return read(rel, text)

    @staticmethod
    def blank(text):
        return blank(text)


READER = _ShellReader()
