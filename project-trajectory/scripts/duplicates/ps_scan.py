"""The duplicate finder's PowerShell comment scanner, in Python (WI-1153).

The rule mode blanks comments before it looks for fingerprints, and for a
PowerShell file (`.ps1`, `.psm1`, and the `.psd1` data file) this scanner
does it, so the rule scan needs no `pwsh`. It reads:

  * `#` comments, where `#` starts a token (first on its line, or after a
    blank or one of `; ( ) { } | & , = [ ]`), and `<# ... #>` block comments;
  * single-quoted strings (a doubled quote escapes), double-quoted strings
    (a backtick escapes; a doubled quote escapes; a `$(...)` subexpression
    inside is code, read to its closing parenthesis, comments and strings
    included);
  * here-strings, `@"` or `@'` ending its line, closed by a line that starts
    with `"@` or `'@` — the empty one, whose closing line follows the opening
    line directly, included;
  * a backtick escapes the next character outside strings.

An unterminated comment, string, here-string or subexpression raises
`ReadError`.

Implements: SR-182, LLR-677

Component: CMP-007
"""

import re

from duplicates.brace_lex import blank_spans
from duplicates.token_units import split_lines
from duplicates.units import ReadError

_TOKEN_START = frozenset(" \t\r\n;(){}|&,=[]")
_HERE_OPEN = re.compile(r"@([\"'])[ \t]*\n")
_HERE_CLOSE = {'"': re.compile(r'(?m)^"@'), "'": re.compile(r"(?m)^'@")}


def _fail(what, s, i):
    raise ReadError("{} not closed (line {})".format(what, s.count("\n", 0, i) + 1))


def _here_end(s, m):
    found = _HERE_CLOSE[m.group(1)].search(s, m.end())
    if found is None:
        _fail("here-string", s, m.start())
    return found.end()


def _single_end(s, i):
    j = i + 1
    while True:
        k = s.find("'", j)
        if k < 0:
            _fail("string", s, i)
        if not s.startswith("''", k):
            return k + 1
        j = k + 2


def _double_end(s, i, spans):
    j = i + 1
    while j < len(s):
        if s[j] == "`" or s.startswith('""', j):
            j += 2
        elif s[j] == '"':
            return j + 1
        elif s.startswith("$(", j):
            j = _subexpression_end(s, j + 2, spans)
        else:
            j += 1
    return _fail("string", s, i)


def _subexpression_end(s, j, spans):
    start, depth = j, 0
    while j < len(s):
        ch = s[j]
        if ch == ")" and not depth:
            return j + 1
        if ch in "()":
            depth += 1 if ch == "(" else -1
            j += 1
        else:
            j = _step(s, j, spans)
    return _fail("subexpression", s, start)


def _comment(s, i, spans):
    if s.startswith("<#", i):
        end = s.find("#>", i + 2)
        if end < 0:
            _fail("block comment", s, i)
        spans.append((i, end + 2))
        return end + 2
    end = s.find("\n", i)
    end = len(s) if end < 0 else end
    spans.append((i, end))
    return end


def _step(s, i, spans):
    """The offset after the construct starting at `i`, its comments noted."""
    m = _HERE_OPEN.match(s, i)
    if m:
        return _here_end(s, m)
    ch = s[i]
    if s.startswith("<#", i) or (ch == "#" and (i == 0 or s[i - 1] in _TOKEN_START)):
        return _comment(s, i, spans)
    if ch == "'":
        return _single_end(s, i)
    if ch == '"':
        return _double_end(s, i, spans)
    return i + (2 if ch == "`" else 1)


def comment_spans(text):
    """The `(start, end)` of every comment in `text` (LF line ends)."""
    spans, i = [], 0
    while i < len(text):
        i = _step(text, i, spans)
    return spans


def blank(text):
    """`text` with its comments blanked, every line kept; raises
    `ReadError` when a construct is not closed."""
    text = "\n".join(split_lines(text))
    return blank_spans(text, comment_spans(text))
