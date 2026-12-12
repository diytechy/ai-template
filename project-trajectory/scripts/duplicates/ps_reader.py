"""The duplicate finder's PowerShell reader (WI-1153).

PowerShell is read with PowerShell's own parser, through `pwsh`, once per
run: `prepare` lists every `.ps1` and `.psm1` file of the run whose cached
result is missing or stale, runs `ps_helper.ps1` over the list in ONE `pwsh`
process, and keeps each file's result; `read` then builds the file's units
from its result in Python, through `token_units`.

THE HELPER'S OUTPUT, its JSON shape, is stated once, in `ps_helper.ps1`'s
header: per listed path, its parse errors, its tokens (an expandable
string's nested tokens following it) and its function definitions, each
function's extent running from its `function` keyword.

From that, the reader names a nested function by its outer (`Outer.Inner`,
by extent nesting), gives each function the brace block around it as its
scope, so definitions in two branches of an `if` or in a child script block
are not one redefinition, and classifies each token: a variable that is neither
automatic (`$_`, `$args`, `$PSItem`, a `*Preference` variable, ...) nor
scope- or drive-qualified (`$script:x`, `$env:PATH`) is a LIKELY LOCAL,
compared case-insensitively; a command name is a call (written as the file
defines it, when it does); a `-Parameter` is a named argument; a member name
is an attribute, or a call when `(` follows; an expandable string keeps its
literal text only, its nested tokens counted on their own. Names, keywords
and operators compare case-insensitively.

THE CACHE: `<system temp>/kit-duplicates/<hash of the root path>/powershell.json`,
each file's result keyed on its modification time (ns) and size as they
were before the run (so a file edited during it is stale next time), the
whole cache keyed on the helper's digest. A corrupt or unwritable cache is ignored;
it is disposable at any time. A cached result is read without `pwsh`. The
temporary folder may be shared, so a cache file another user owns (where the
platform has user ids) is ignored too, and the cache is written to a file
beside it and moved into place, so a concurrent run (the finder and the
census under `check.py --jobs 0`) never reads half of one.

NOT READ, never a silent pass: `pwsh` absent, a failing run (a non-zero exit,
a timeout, no readable output) or a file whose parse has errors raises
`NotRead` for that file ("PowerShell not read (...)"), which the finder
reports as a notice and skips. `not_read` is that rule's one statement.

THE COMPLEXITY CENSUS (WI-1157) reads the same results: `check_complexity`
calls `read_results` and `not_read` and takes each function's `top`,
`cognitive` and `sloc`, and each file's `lines`, which the helper computes
in the same parse. One cache serves both.

Implements: SR-182, LLR-676, LLR-647

Component: CMP-007
"""

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from duplicates import ps_scan
from duplicates.token_units import Span, Tok, build_unit, split_lines
from duplicates.units import NotRead, Reader

FAMILY = "powershell"
EXTENSIONS = (".ps1", ".psm1")
HELPER = Path(__file__).with_name("ps_helper.ps1")
TIMEOUT = 600
PWSH_ARGS = ("-NoLogo", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass")

_DROPPED = frozenset(("Comment", "NewLine", "LineContinuation", "EndOfInput"))
_STRINGS = frozenset(
    ("StringLiteral", "StringExpandable", "HereStringLiteral", "HereStringExpandable")
)
_VARIABLES = frozenset(("Variable", "SplattedVariable"))
AUTOMATIC = frozenset(
    [
        "_",
        "psitem",
        "args",
        "input",
        "this",
        "true",
        "false",
        "null",
        "psboundparameters",
        "myinvocation",
        "psscriptroot",
        "pscommandpath",
        "pscmdlet",
        "error",
        "lastexitcode",
        "matches",
        "host",
        "home",
        "pwd",
        "psversiontable",
        "executioncontext",
        "foreach",
        "switch",
        "iswindows",
        "islinux",
        "ismacos",
        "iscoreclr",
        "pshome",
        "pid",
        "profile",
        "shellid",
        "stacktrace",
        "sender",
        "event",
        "eventargs",
        "eventsubscriber",
        "psculture",
        "psuiculture",
        "psdebugcontext",
        "psitem",
        "nestedpromptlevel",
        "consolefilename",
        "psedition",
    ]
)


def find_pwsh():
    """The command line that runs `pwsh`, or None when it is not installed."""
    found = shutil.which("pwsh")
    return [found] if found else None


def helper_digest():
    return hashlib.sha256(HELPER.read_bytes()).hexdigest()


def cache_path(root):
    tag = hashlib.sha256(str(Path(root).resolve()).encode("utf-8")).hexdigest()[:16]
    return Path(tempfile.gettempdir()) / "kit-duplicates" / tag / "powershell.json"


def _stamp(root, rel):
    info = os.stat(Path(root) / rel)
    return [info.st_mtime_ns, info.st_size]


def _foreign(path):
    """True when another user owns `path`, on a platform with user ids."""
    getuid = getattr(os, "getuid", None)
    return getuid is not None and path.stat().st_uid != getuid()


def load_cache(root):
    """`{rel: {"stamp", "result"}}` from the cache, empty when it is absent,
    corrupt, owned by another user or written by another helper."""
    path = cache_path(root)
    try:
        if _foreign(path):
            return {}
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict) or data.get("helper") != helper_digest():
        return {}
    files = data.get("files")
    return files if isinstance(files, dict) else {}


def _replace(path, text):
    """Write `text` to a new file beside `path`, then move it over `path`;
    the new file is removed when either step fails."""
    handle, temp = tempfile.mkstemp(dir=path.parent, prefix=".powershell-")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as out:
            out.write(text)
        os.replace(temp, path)
    except OSError:
        os.unlink(temp)
        raise


def save_cache(root, files):
    path = cache_path(root)
    payload = {"helper": helper_digest(), "files": files}
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        _replace(path, json.dumps(payload))
    except OSError:
        pass


class _Failed(Exception):
    """The `pwsh` run produced nothing usable; the message says why."""


def _invoke(command, paths, work):
    listing, out = work / "files.txt", work / "out.json"
    listing.write_text("\n".join(paths) + "\n", encoding="utf-8")
    argv = list(command) + list(PWSH_ARGS)
    argv += ["-File", str(HELPER), "-ListPath", str(listing), "-OutPath", str(out)]
    try:
        done = subprocess.run(argv, capture_output=True, timeout=TIMEOUT, check=False)
    except subprocess.TimeoutExpired:
        raise _Failed("pwsh timed out") from None
    except OSError as exc:
        raise _Failed("pwsh did not start: " + exc.__class__.__name__) from None
    if done.returncode != 0:
        raise _Failed("pwsh exited {}".format(done.returncode))
    try:
        files = json.loads(out.read_text(encoding="utf-8-sig"))["files"]
    except (OSError, ValueError, KeyError, TypeError):
        raise _Failed("pwsh wrote no readable output") from None
    return files


def run_helper(root, rels):
    """`{rel: result}` for `rels`, from one `pwsh` run; raises `_Failed`."""
    command = find_pwsh()
    if command is None:
        raise _Failed("pwsh not found")
    paths = {str((Path(root) / rel).resolve()): rel for rel in rels}
    with tempfile.TemporaryDirectory(prefix="kit-duplicates-") as work:
        files = _invoke(command, list(paths), Path(work))
    if not isinstance(files, dict):
        raise _Failed("pwsh wrote no readable output")
    results = {paths[p]: r for p, r in files.items() if p in paths}
    if len(results) != len(rels):
        raise _Failed("pwsh wrote no readable output")
    return results


def read_results(root, rels):
    """`(results, failed)` for the listed files: each file's helper result
    (`{rel: result}`), from the cache when fresh and the rest from one `pwsh`
    run, and why the run failed for each file it could not read
    (`{rel: reason}`). The complexity census (WI-1157) reads its PowerShell
    metrics through this too, so the two share one cache."""
    cache = load_cache(root)
    fresh, stale, failed = {}, {}, {}
    for rel in rels:
        entry = cache.get(rel)
        stamp = _stamp(root, rel)
        if isinstance(entry, dict) and entry.get("stamp") == stamp:
            fresh[rel] = entry
        else:
            stale[rel] = stamp
    if stale:
        try:
            for rel, result in run_helper(root, list(stale)).items():
                fresh[rel] = {"stamp": stale[rel], "result": result}
        except _Failed as exc:
            failed = {rel: str(exc) for rel in stale}
        save_cache(root, {**cache, **fresh})
    return {rel: entry["result"] for rel, entry in fresh.items()}, failed


def not_read(rel, results, failed):
    """Why `rel` is not read, as the notice words it, or None when its result
    is usable: the run failed for it, it has no result, or its parse has
    errors."""
    if rel in failed:
        return "PowerShell not read ({})".format(failed[rel])
    result = results.get(rel)
    if not isinstance(result, dict):
        return "PowerShell not read (not prepared)"
    errors = result.get("errors") or []
    if errors:
        return "PowerShell not read (parse error: {})".format(errors[0])
    return None


# --- units from one file's result --------------------------------------------


def _qualnames(functions):
    """Each function's qualified name, its outers by extent nesting."""
    names, stack = [], []
    for fn in functions:
        while stack and stack[-1]["end"] <= fn["start"]:
            stack.pop()
        names.append(".".join([s["name"] for s in stack] + [fn["name"]]))
        stack.append(fn)
    return names


def _scopes(raws, functions):
    """Each function's scope (`units.Unit.scope`): the start offset of the
    innermost brace block around its `function` keyword (an `if` or `else`
    branch, a script block, a function body), `()` at the top level."""
    pairs, open_ = [], []
    for raw in raws:
        if raw[0] in _STRINGS or raw[0] in _VARIABLES:
            continue
        if raw[1] in ("{", "@{"):
            open_.append(raw[2])
        elif raw[1] == "}" and open_:
            pairs.append((open_.pop(), raw[3]))
    found = []
    for fn in functions:
        around = [lo for lo, hi in pairs if lo < fn["start"] < hi]
        found.append((max(around),) if around else ())
    return found


def _extents(nested, start):
    """The string-relative extents its nested tokens cover, a subexpression
    `$(...)` read as one extent from its `$(` to its closing parenthesis."""
    extents, depth = [], 0
    for inner in sorted(nested, key=lambda r: r[2]):
        lo, hi = inner[2] - start, inner[3] - start
        if depth and extents:
            extents[-1] = (extents[-1][0], max(extents[-1][1], hi))
        else:
            extents.append((lo, hi))
        depth += inner[1].endswith("(") - (inner[1] == ")")
        depth = max(depth, 0)
    return extents


def _cut(raw, nested):
    """An expandable string's literal text: its nested tokens' text cut out."""
    text, pieces, at = raw[1], [], 0
    for lo, hi in _extents(nested, raw[2]):
        if lo >= at:
            pieces.append(text[at:lo])
        at = max(at, hi)
    return "".join(pieces) + text[at:]


def _variable(raw):
    name = raw[7].lower()
    local = ":" not in name and name not in AUTOMATIC
    local = local and not name.endswith("preference")
    return Tok("var", "$" + name, raw[4], raw[5], local=local, norm=name)


def _named(raw, following, defined):
    kind, text, flags = raw[0], raw[1].lower(), raw[6]
    if "Keyword" in flags:
        return Tok("kw", text, raw[4], raw[5])
    if "CommandName" in flags:
        return Tok("name", defined.get(text, text), raw[4], raw[5], role="call")
    if "MemberName" in flags:
        role = "member_call" if following == "(" else "member"
        return Tok("name", text, raw[4], raw[5], role=role)
    if kind in ("Identifier", "Generic"):
        return Tok("name", text, raw[4], raw[5])
    return Tok("op", text, raw[4], raw[5])


def _classify(raw, following, nested, defined):
    kind = raw[0]
    if kind in _VARIABLES:
        return _variable(raw)
    if kind == "Parameter":
        return Tok("name", raw[1].lower(), raw[4], raw[5], role="kwarg")
    if kind == "Number":
        return Tok("num", raw[1].lower(), raw[4], raw[5])
    if kind in _STRINGS:
        return Tok("str", _cut(raw, nested), raw[4], raw[5])
    return _named(raw, following, defined)


def tokens(raws, defined):
    """`[(start, end, Tok)]` of the significant tokens, in order."""
    kept = [r for r in raws if r[0] not in _DROPPED]
    out = []
    for index, raw in enumerate(kept):
        nested = []
        if raw[0] in _STRINGS:
            for inner in kept[index + 1 :]:
                if inner[2] < raw[2] or inner[3] > raw[3]:
                    break
                nested.append(inner)
        following = kept[index + 1][1] if index + 1 < len(kept) else ""
        out.append((raw[2], raw[3], _classify(raw, following, nested, defined)))
    return out


def _span(rel, toks, fn, qualname, scope):
    held = [(s, t) for s, e, t in toks if s >= fn["start"] and e <= fn["end"]]
    starts, inside = [s for s, _ in held], [t for _, t in held]
    if len(inside) > 1:
        inside[1].role = "def"
    body_lo = next(
        (i for i, s in enumerate(starts) if s > fn["body_start"]), len(inside)
    )
    params = [p.lower() for p in fn.get("params") or []]
    return Span(
        path=rel,
        family=FAMILY,
        qualname=qualname,
        toks=inside,
        body_lo=body_lo,
        body_hi=max(len(inside) - 1, body_lo),
        line=fn["line"],
        end_line=fn["end_line"],
        params=params,
        scope=scope,
    )


def units_of(rel, text, result):
    """The units of one file from the helper's result for it."""
    functions = sorted(result.get("functions") or [], key=lambda f: f["start"])
    defined = {f["name"].lower(): f["name"] for f in functions}
    lines = split_lines(text)
    raws = result.get("tokens") or []
    toks = tokens(raws, defined)
    spans = [
        _span(rel, toks, fn, qualname, scope)
        for fn, qualname, scope in zip(
            functions, _qualnames(functions), _scopes(raws, functions)
        )
    ]
    return [build_unit(span, lines) for span in spans]


# --- the reader ---------------------------------------------------------------


class PowerShellReader(Reader):
    family = FAMILY
    extensions = EXTENSIONS

    def __init__(self):
        self._results = {}
        self._failed = {}

    def prepare(self, root, rels):
        """Read every listed file's result, through `read_results`."""
        self._results, self._failed = read_results(root, rels)

    def read(self, rel, text):
        why = not_read(rel, self._results, self._failed)
        if why:
            raise NotRead(why)
        return units_of(rel, text, self._results[rel])

    def blank(self, text):
        return ps_scan.blank(text)

    def is_test(self, rel):
        """A Pester file (`*.Tests.ps1`) is a test too."""
        return rel.lower().endswith(".tests.ps1") or super().is_test(rel)


READER = PowerShellReader()
