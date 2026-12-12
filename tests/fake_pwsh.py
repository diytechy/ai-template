"""A TEST-ONLY STUB standing in for `pwsh` running `ps_helper.ps1` (WI-1153).

THIS IS NOT POWERSHELL'S PARSER. It tokenizes the small PowerShell sources of
`test_duplicates_shell_ps.py` with regular expressions and writes output in
the shape `duplicates/ps_helper.ps1` documents, so the Python side of the
PowerShell reader (the one `pwsh` run, the cache, the units built from the
helper's output) is tested on a machine without `pwsh`. The checks against
the real helper and real `pwsh` are the parametrized cases that skip with
"pwsh not installed"; they are owed to a machine with `pwsh`.

Run as `python fake_pwsh.py <the arguments ps_reader gives pwsh>`; it reads
`-ListPath` and writes `-OutPath`. The environment steers it for the tests:

  * `FAKE_PWSH_MODE=fail`    — exit 3, writing nothing;
  * `FAKE_PWSH_MODE=garbage` — write output that is not JSON;
  * `FAKE_PWSH_LOG=<file>`   — append one line per run, to count the runs.

Unbalanced braces in a file are its one parse error.

The complexity census's fields (WI-1157) are filled without parsing: `lines`
as Python splits the decoded text, `top` by
extent nesting, `sloc` as the lines of the function's extent that a token
other than a comment or newline touches, and `cognitive` from the first
`# cognitive: N` comment inside the function (0 without one). A test source
for the census writes there the score the real helper gives it, so one
expectation holds through the stub and through real `pwsh`.
"""

import json
import os
import re
import sys

_COGNITIVE = re.compile(r"#\s*cognitive:\s*(\d+)")

KEYWORDS = {
    "function": "Function",
    "filter": "Filter",
    "param": "Param",
    "if": "If",
    "else": "Else",
    "elseif": "ElseIf",
    "foreach": "Foreach",
    "for": "For",
    "while": "While",
    "return": "Return",
    "in": "In",
}
OPERATORS = {
    "eq",
    "ne",
    "gt",
    "lt",
    "ge",
    "le",
    "and",
    "or",
    "not",
    "like",
    "match",
    "f",
    "join",
    "split",
    "replace",
    "contains",
    "in",
    "is",
}
COMMAND_AFTER = {"", "\n", ";", "{", "|", "(", "$(", "=", "return", "@("}
_VAR = re.compile(r"\$(?:\{(?P<b>[^}]*)\}|(?P<n>[A-Za-z_][\w]*(?::[A-Za-z_]\w*)?|_))")
_WORD = re.compile(r"[A-Za-z_][\w-]*")
_NUM = re.compile(r"\d+(?:\.\d+)?")
_OPS = (
    "$(",
    "@(",
    "::",
    "+=",
    "-=",
    "++",
    "--",
    "(",
    ")",
    "{",
    "}",
    "[",
    "]",
    "=",
    "+",
    "-",
    "*",
    "/",
    ".",
    ",",
    ";",
    "|",
    "!",
    ">",
    "<",
    "%",
)


class Tokenizer:
    def __init__(self, text):
        self.text = text
        self.out = []
        self.prev = ""

    def line(self, offset):
        return self.text.count("\n", 0, offset) + 1

    def emit(self, kind, start, end, flags="None", var=""):
        text = self.text[start:end]
        self.out.append(
            [
                kind,
                text,
                start,
                end,
                self.line(start),
                self.line(max(start, end - 1)),
                flags,
                var,
            ]
        )
        if kind != "Comment":
            self.prev = "\n" if kind == "NewLine" else text.lower()

    def run(self, start=0, stop=None, closing=None):
        """Tokens from `start`; when `closing` is ")" stops at the matching
        parenthesis and returns its offset."""
        i, depth = start, 0
        stop = len(self.text) if stop is None else stop
        while i < stop:
            ch = self.text[i]
            if closing and ch == ")" and depth == 0:
                return i
            if closing and ch == "(":
                depth += 1
            if closing and ch == ")":
                depth -= 1
            i = self.step(i)
        return i

    def step(self, i):
        t = self.text
        ch = t[i]
        if ch in " \t\r":
            return i + 1
        if ch == "\n":
            self.emit("NewLine", i, i + 1)
            return i + 1
        if t.startswith("<#", i):
            end = t.index("#>", i) + 2
            self.emit("Comment", i, end)
            return end
        if ch == "#":
            end = t.find("\n", i)
            end = len(t) if end < 0 else end
            self.emit("Comment", i, end)
            return end
        if t.startswith('@"', i) or t.startswith("@'", i):
            return self.here(i)
        if ch == "'":
            end = i + 1
            while True:
                end = t.index("'", end)
                if not t.startswith("''", end):
                    break
                end += 2
            self.emit("StringLiteral", i, end + 1)
            return end + 1
        if ch == '"':
            return self.expandable(i)
        return self.plain(i)

    def plain(self, i):
        for handler in (self.variable, self.dashed, self.number, self.name, self.op):
            end = handler(i)
            if end is not None:
                return end
        self.emit("Generic", i, i + 1)
        return i + 1

    def variable(self, i):
        t = self.text
        m = _VAR.match(t, i)
        if m and not t.startswith("$(", i):
            self.emit("Variable", i, m.end(), var=m.group("b") or m.group("n"))
            return m.end()
        if t[i] == "@" and _WORD.match(t, i + 1):
            end = _WORD.match(t, i + 1).end()
            self.emit("SplattedVariable", i, end, var=t[i + 1 : end])
            return end
        return None

    def dashed(self, i):
        t = self.text
        if t[i] != "-" or not _WORD.match(t, i + 1) or self.prev in (")", "]"):
            return None
        end = _WORD.match(t, i + 1).end()
        word = t[i + 1 : end].lower()
        if word in OPERATORS:
            self.emit("I" + word.capitalize(), i, end, "BinaryOperator")
        else:
            self.emit("Parameter", i, end)
        return end

    def number(self, i):
        m = _NUM.match(self.text, i)
        if not m:
            return None
        self.emit("Number", i, m.end())
        return m.end()

    def name(self, i):
        m = _WORD.match(self.text, i)
        return self.word(i, m.end()) if m else None

    def op(self, i):
        for op in _OPS:
            if self.text.startswith(op, i):
                self.emit("Op", i, i + len(op))
                if op != "$(":
                    return i + len(op)
                close = self.run(i + 2, closing=")")
                self.emit("RParen", close, close + 1)
                return close + 1
        return None

    def word(self, i, end):
        word = self.text[i:end].lower()
        if self.prev in ("function", "filter"):
            self.emit("Generic", i, end)
        elif word in KEYWORDS:
            self.emit(KEYWORDS[word], i, end, "Keyword")
        elif self.prev == ".":
            self.emit("Identifier", i, end, "MemberName")
        elif self.prev in COMMAND_AFTER:
            self.emit("Generic", i, end, "CommandName")
        else:
            self.emit("Generic", i, end)
        return end

    def nested(self, lo, hi):
        """The variables and subexpressions inside an expandable string."""
        t, i = self.text, lo
        while i < hi:
            if t[i] == "`":
                i += 2
            elif t.startswith("$(", i):
                self.emit("Op", i, i + 2)
                close = self.run(i + 2, closing=")")
                self.emit("RParen", close, close + 1)
                i = close + 1
            elif _VAR.match(t, i):
                m = _VAR.match(t, i)
                self.emit("Variable", i, m.end(), var=m.group("b") or m.group("n"))
                i = m.end()
            else:
                i += 1

    def expandable(self, i, kind="StringExpandable", body=None, end=None):
        t = self.text
        if end is None:
            j = i + 1
            while t[j] != '"':
                j = (
                    self.subexpr_end(j)
                    if t.startswith("$(", j)
                    else j + (2 if t[j] == "`" else 1)
                )
            end, body = j + 1, (i + 1, j)
        self.emit(kind, i, end)
        self.nested(*body)
        return end

    def subexpr_end(self, j):
        depth, j = 0, j + 2
        while True:
            if self.text[j] == ")" and depth == 0:
                return j + 1
            depth += {"(": 1, ")": -1}.get(self.text[j], 0)
            j += 1

    def here(self, i):
        quote = self.text[i + 1]
        close = re.compile("(?m)^" + re.escape(quote) + "@").search(self.text, i + 3)
        end = close.end()
        if quote == "'":
            self.emit("HereStringLiteral", i, end)
            return end
        return self.expandable(i, "HereStringExpandable", (i + 2, close.start()), end)


def _closing(flat, k):
    """The index of the `}` matching the `{` at `k`, or None."""
    depth = 0
    for j in range(k, len(flat)):
        depth += {"{": 1, "}": -1}.get(flat[j][1], 0)
        if depth == 0:
            return j
    return None


def _function(flat, index):
    """`(function record, None)` for the function keyword at `index`, or
    `(None, parse error)` when its body is not closed."""
    tok, name = flat[index], flat[index + 1]
    params, k = [], index + 2
    if flat[k][1] == "(":
        k, params = _params(flat, k)
    while flat[k][1] != "{":
        k += 1
    j = _closing(flat, k)
    if j is None:
        return None, "{}: Missing closing '}}'".format(flat[k][4])
    body = [t for t in flat[k:j] if t[0] != "NewLine"]
    if len(body) > 2 and body[1][1].lower() == "param":
        params += _params(flat, flat.index(body[2]))[1]
    close = flat[j]
    record = {
        "name": name[1],
        "start": tok[2],
        "end": close[3],
        "line": tok[4],
        "end_line": close[4],
        "params": params,
        "body_start": flat[k][2],
        "body_end": close[3],
    }
    return record, None


def functions(text, tokens):
    found, errors = [], []
    flat = [t for t in tokens if t[0] != "Comment"]
    for index, tok in enumerate(flat):
        if tok[0] in ("Function", "Filter"):
            record, error = _function(flat, index)
            found += [record] if record else []
            errors += [error] if error else []
    for record in found:
        _census_fields(record, found, text, tokens)
    return found, errors


def _census_fields(record, found, text, tokens):
    """The census's `top`, `sloc` and `cognitive`, as the docstring says."""
    lo, hi = record["start"], record["end"]
    record["top"] = not any(
        other["start"] < lo and hi <= other["end"] for other in found
    )
    code = {
        n
        for t in tokens
        if t[0] not in ("Comment", "NewLine", "EndOfInput") and lo <= t[2] < hi
        for n in range(t[4], t[5] + 1)
    }
    record["sloc"] = len(code)
    marker = _COGNITIVE.search(text, lo, hi)
    record["cognitive"] = int(marker.group(1)) if marker else 0


def _params(flat, k):
    depth, names = 0, []
    for j in range(k, len(flat)):
        depth += {"(": 1, ")": -1}.get(flat[j][1], 0)
        if flat[j][0] == "Variable" and depth == 1 and flat[j - 1][1] != "=":
            names.append(flat[j][7])
        if depth == 0:
            return j + 1, names
    return len(flat), names


def read_file(path):
    with open(path, encoding="utf-8-sig") as handle:
        text = handle.read().replace("\r\n", "\n")
    tok = Tokenizer(text)
    tok.run()
    tokens = tok.out + [
        [
            "EndOfInput",
            "",
            len(text),
            len(text),
            tok.line(len(text)),
            tok.line(len(text)),
            "None",
            "",
        ]
    ]
    fns, errors = functions(text, tokens)
    if text.count("{") != text.count("}") and not errors:
        errors.append("1: Missing closing '}'")
    lines = len(text.splitlines())
    return {"lines": lines, "errors": errors, "tokens": tokens, "functions": fns}


def main(argv):
    args = dict(zip(argv[::2], argv[1::2]))
    log = os.environ.get("FAKE_PWSH_LOG")
    if log:
        with open(log, "a", encoding="utf-8") as handle:
            handle.write("run\n")
    mode = os.environ.get("FAKE_PWSH_MODE", "")
    if mode == "fail":
        return 3
    with open(args["-ListPath"], encoding="utf-8") as handle:
        paths = [p for p in handle.read().splitlines() if p]
    with open(args["-OutPath"], "w", encoding="utf-8") as handle:
        if mode == "garbage":
            handle.write("not json")
        else:
            json.dump({"files": {p: read_file(p) for p in paths}}, handle)
    return 0


if __name__ == "__main__":
    flags = [
        a for a in sys.argv[1:] if a not in ("-NoLogo", "-NoProfile", "-NonInteractive")
    ]
    if "-ExecutionPolicy" in flags:
        at = flags.index("-ExecutionPolicy")
        del flags[at : at + 2]
    if "-File" in flags:
        at = flags.index("-File")
        del flags[at : at + 2]
    sys.exit(main(flags))
