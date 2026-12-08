"""The landing's one shared reader: the declared landing suite, the landing
record bound to the tree it ran on, the escape log, and the comparison of the
working tree with the staged tree the record names.

A landing runs the unfiltered suite once, on the exact tree that lands, before
the landing commit. Four things carry that run, and each has one home here so
that the landing step, the merge slot and a hand landing cannot read them two
ways:

THE SETTING. `docs/process.toml` `[required-checks] landing` names a check
suite, and `docs/stack.ini` `[check-suites]` gives its shell line, as the
commit suite's two halves do. `read_landing_suite` answers one of three
states. ABSENT (no file, no table, or no key: a project whose policy file
predates the setting) leaves every landing route as it was: the merge slot
runs the full gate, the hook says nothing, and the landing step itself
refuses, naming the key to declare. DECLARED answers the suite's name and
line. Anything else is INVALID and refuses before anything runs, naming the
file, the key and the cause: a policy or stack file that does not parse, a
table that is not one, a value that is not a suite's name, or a name the
stack file does not give a non-empty line.

THE RECORD. One untracked file per worktree, `kit-landing-record.toml` under
the worktree's own git directory, so a parallel lane never reads another's.
The landing step writes it only after a green run on a tree that did not move
(`write_record`, all or nothing), and deletes any earlier one before the run
starts (`clear_record`), so a red, interrupted or unfinished run leaves none.
`verify_record` is the one reader every consumer calls: it accepts a record
holding every field, exit status zero and the tree being landed, and refuses
an absent, unreadable, malformed, non-zero or other-tree record naming the
cause, never raising. `trailer_line` is the `Landing-Checks:` line a landing
commit carries: a record of the run, never read as a gate.

THE BYTES THE SUITE RUNS ON. The record names the staged tree, but the suite
runs on the working tree, so the landing step compares the two before the run
and again after it (`worktree_diff`). git's own comparison of working tree and
index normalizes line endings first, and so reads a working copy that differs
from its staged blob by line endings alone as unchanged; this one holds each
tracked file's working bytes, read without filters, to the bytes git's
checkout writes for its staged entry under the repository's attributes and
checkout settings. A file whose working bytes hash to its staged blob and
that no attribute or setting can convert on checkout is equal as it stands
(`might_convert`, which answers "might" whenever it is unsure); every other
file is checked out by git itself into a scratch directory, in one call, and
compared byte for byte. A file that cannot be read, or that git cannot check
out, is reported by name, never read as unchanged; every change git's own
comparison reports (a mode, a submodule, an unmerged path) still counts; an
untracked file is never looked at, since the staged tree holds none.

THE ESCAPE LOG. One untracked append-only file for the whole repository,
`kit-landing-escapes.toml` under the common git directory, so it survives the
reset a refused landing makes and every worktree reads the same count. Each
`[[escape]]` entry is a red landing test outside the landing-time selection
and the canary set (`append_escape`); `read_escapes` counts them.

Component: CMP-007
Requests: IF-315

Contracts: IF-330, IF-331, IF-332 - the seams this module declares (process.md
§8; rows of record in docs/requirements/interfaces.toml).

Contract IF-330: the landing record: one untracked TOML file in a worktree's own
    version-control directory, holding the work item, the staged tree's object
    identity, the landing suite's name, the run's summary line, its exit status
    of zero, the escape log's location and the time it was written

`write_record` writes it, its keys the ones `FIELDS` names, and `verify_record`
is its one reader; the landing step fills it after a green run.

Contract IF-331: the escape log: one untracked append-only TOML file in the
    repository's shared version-control directory, one entry per red landing
    with escapes, each holding the work item, the suite, the time, the failing
    tests, the escaped tests, the changed paths, the selected test files, the
    widening reason or an empty one, and the canary list's entries

`append_escape` adds one `[[escape]]` entry, its keys the ones `ESCAPE_FIELDS`
names, and `read_escapes` reads them; the landing step classifies the escapes.
What an escape is is LLR-617's.

Contract IF-332: request: a worktree root, with an expected tree object identity
    for a verification; answer: the landing setting's state, absent, declared
    with the suite's name and shell line, or refused naming the file, the key
    and the cause; the staged tree's identity, or no identity when git cannot
    write the tree; the verdict on the worktree's landing record, accepted with
    the record or refused naming the cause; for an accepted record, the trailer
    line its landing commit carries; or, for a check run's output, the lines
    reporting a skipped step, none when the output reports none

`read_landing_suite`, `staged_tree`, `verify_record`, `trailer_line` and
`skip_lines`: the calls the merge slot makes. What the setting refuses is
LLR-614's, and what the record and its reader do is LLR-615's and LLR-616's.
"""

import hashlib
import json
import os
import re
import tempfile
import tomllib
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple

from kitlib import config as kconfig
from kitlib import git as kgit
from kitlib import observation as kobservation

POLICY = "docs/process.toml"
DECLARATION = "docs/stack.ini"
TABLE, KEY = "required-checks", "landing"
SUITES = "check-suites"
RECORD_NAME = "kit-landing-record.toml"
ESCAPES_NAME = "kit-landing-escapes.toml"
TRAILER = "Landing-Checks:"
# The record's fields, each with the type it must hold.
FIELDS = {
    "work_item": str,
    "tree": str,
    "suite": str,
    "summary": str,
    "exit_status": int,
    "escape_log": str,
    "recorded_at": str,
}
ESCAPE_FIELDS = (
    "work_item",
    "suite",
    "recorded_at",
    "failing_tests",
    "escapes",
    "changed_paths",
    "selection_files",
    "selection_widen",
    "canary_nodes",
)
_TREE = re.compile(r"\A(?:[0-9a-f]{40}|[0-9a-f]{64})\Z")
_MEANS = "the name of the check suite a landing must pass"


class LandingSuite(NamedTuple):
    """The landing setting's state: `absent`, `declared` (with the suite's
    name and shell line) or `invalid` (with the refusal naming the file, the
    key and the cause)."""

    status: str
    suite: str = ""
    command: str = ""
    refusal: str = ""


def _at(path, section, key, cause, means):
    return "{} [{}] {} - {} (declare {})".format(path, section, key, cause, means)


def _policy_name(root):
    """`(status, name or refusal)` from the policy file's landing key."""
    path = Path(root) / POLICY
    if not path.is_file():
        return "absent", ""
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        why = "the file does not parse ({})".format(exc)
        return "invalid", _at(POLICY, TABLE, KEY, why, _MEANS)
    table = data.get(TABLE)
    if table is None or (isinstance(table, dict) and KEY not in table):
        return "absent", ""
    if not isinstance(table, dict):
        return "invalid", _at(POLICY, TABLE, KEY, "the table is not a table", _MEANS)
    name = table[KEY]
    if not isinstance(name, str) or not name.strip():
        return "invalid", _at(
            POLICY, TABLE, KEY, "the value is not a suite's name", _MEANS
        )
    return "declared", name.strip()


def read_landing_suite(root):
    """The landing setting of the project at `root`, as a `LandingSuite`.

    Implements: SR-252, LLR-614
    """
    status, name = _policy_name(root)
    if status != "declared":
        return LandingSuite(status, refusal=name)
    means = "the shell line of the check suite {} [{}] {} names".format(
        POLICY, TABLE, KEY
    )
    try:
        profile = kconfig.read_stack_ini(Path(root) / DECLARATION)
    except kconfig.StackIniError as exc:
        why = "the file does not parse ({})".format(exc)
        return LandingSuite(
            "invalid", name, refusal=_at(DECLARATION, SUITES, name, why, means)
        )
    if profile is None:
        why = "the file is absent"
    elif not profile.has_section(SUITES):
        why = "the section is absent"
    elif not profile.has_option(SUITES, name):
        why = "the key is absent"
    elif not profile.get(SUITES, name).strip():
        why = "the value is empty"
    else:
        return LandingSuite("declared", name, profile.get(SUITES, name).strip())
    return LandingSuite(
        "invalid", name, refusal=_at(DECLARATION, SUITES, name, why, means)
    )


_SKIP = re.compile(r"\s*SKIP\s")


def skip_lines(output):
    """The lines of a check run's `output` that report a skipped step (the
    gate harness's `SKIP` lines), in order. Every landing route refuses a run
    that carries one, whatever its exit status: a skip is never evidence.

    Implements: SR-252, LLR-615
    """
    return [line for line in output.splitlines() if _SKIP.match(line)]


def skip_refusal(output):
    """The refusal for a run whose `output` reports a skipped step, or None."""
    skips = skip_lines(output)
    if not skips:
        return None
    return "the suite reported SKIP - a skip is a refusal here:\n" + "\n".join(skips)


def absent_refusal():
    """The landing step's refusal when the setting is absent: it never runs an
    undeclared suite."""
    return _at(POLICY, TABLE, KEY, "the key is absent", _MEANS)


# --- The record -----------------------------------------------------------------
def _git_path(root, *args):
    out = kgit.git_out(root, ["rev-parse", *args])
    if not out or not out.strip():
        return None
    path = Path(out.strip())
    return path if path.is_absolute() else Path(root) / path


def record_path(root):
    """The landing record's path under the worktree's own git directory, or
    None when git cannot name it."""
    return _git_path(root, "--git-path", RECORD_NAME)


def escape_log_path(root):
    """The escape log's path under the repository's common git directory, or
    None when git cannot name it."""
    common = _git_path(root, "--git-common-dir")
    return None if common is None else common / ESCAPES_NAME


def staged_tree(root):
    """The object id of the tree the index holds, or None (an unmerged index,
    or no git)."""
    out = kgit.git_out(root, ["write-tree"])
    return out.strip() if out and out.strip() else None


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _toml_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(_toml_value(v) for v in value) + "]"
    return json.dumps(str(value), ensure_ascii=False)


def render(fields):
    """`fields` as TOML key lines, in their order."""
    return "".join("{} = {}\n".format(k, _toml_value(v)) for k, v in fields.items())


def clear_record(root):
    """Delete the worktree's landing record; None, or why it could not be.

    Implements: SR-252, LLR-615
    """
    path = record_path(root)
    if path is None:
        return "git cannot name the landing record's path"
    try:
        path.unlink(missing_ok=True)
    except OSError as exc:
        return "the landing record at {} cannot be removed ({})".format(path, exc)
    return None


def write_record(root, record):
    """Write `record` (every field of FIELDS) as the worktree's landing record,
    all or nothing. Answers the path.

    Implements: SR-252, LLR-615
    """
    path = record_path(root)
    if path is None:
        raise OSError("git cannot name the landing record's path")
    kobservation.write_atomic(path, render({k: record[k] for k in FIELDS}))
    return path


class Verdict(NamedTuple):
    """The shared reader's answer: accepted with the record, or refused with
    the cause."""

    ok: bool
    record: object = None
    refusal: str = ""


def _malformed(data):
    for field, kind in FIELDS.items():
        value = data.get(field)
        if not isinstance(value, kind) or isinstance(value, bool):
            return "{} is absent or not a {}".format(field, kind.__name__)
        if kind is str and field != "summary" and not value.strip():
            return "{} is empty".format(field)
    if not _TREE.match(data["tree"]):
        return "tree {!r} is not a tree object id".format(data["tree"])
    return None


def verify_record(root, tree):
    """The one reader of the landing record: is it a green run on `tree`?
    Never raises; a refusal names the record's path and the cause.

    Implements: SR-252, LLR-616
    """
    path = record_path(root)
    if path is None:
        return Verdict(ok=False, refusal="git cannot name the landing record's path")
    if not path.is_file():
        return Verdict(
            ok=False,
            refusal="no landing record at {}: run the landing step on the staged "
            "tree".format(path),
        )
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeError) as exc:
        return Verdict(
            ok=False,
            refusal="the landing record at {} is unreadable ({})".format(path, exc),
        )
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        return Verdict(
            ok=False,
            refusal="the landing record at {} is malformed ({})".format(path, exc),
        )
    why = _malformed(data)
    if why:
        return Verdict(
            ok=False,
            refusal="the landing record at {} is malformed: {}".format(path, why),
        )
    if data["exit_status"] != 0:
        return Verdict(
            ok=False,
            refusal="the landing record at {} is not green (exit status {})".format(
                path, data["exit_status"]
            ),
        )
    if data["tree"] != tree:
        return Verdict(
            ok=False,
            refusal="the landing record at {} names tree {}, not the tree being "
            "landed, {}: the tree moved after the landing run".format(
                path, data["tree"], tree
            ),
        )
    return Verdict(ok=True, record=data)


def trailer_line(record):
    """The `Landing-Checks:` line a landing commit carries for `record`.

    Implements: SR-252, LLR-615, LLR-616
    """
    summary = " ".join(str(record["summary"]).split())
    return "{} {} {} {}".format(
        TRAILER, record["tree"], record["suite"], summary
    ).rstrip()


# --- The bytes the suite runs on ------------------------------------------------
# The attributes that let git's checkout write other bytes than a blob's own
# whatever the line-ending rules say: a filter, the `$Id$` expansion, a
# re-encoding, and the line-ending attribute git kept from before `text`.
_REWRITING = ("filter", "ident", "working-tree-encoding", "crlf")
_ATTRIBUTES = ("text", "eol", *_REWRITING)
_ABSENT = ("unspecified", "unset")
_TEXT = ("set", "auto", "unspecified")
_REGULAR = ("100644", "100755")
_CHUNK = 1 << 16


class TreeDiff(NamedTuple):
    """The working tree against the staged tree: the tracked paths whose bytes
    differ from the bytes their staged entries check out to (line endings
    included), the tracked paths that cannot be read or compared, each sorted,
    and why git could not compare at all ("" when it could)."""

    differing: tuple = ()
    unreadable: tuple = ()
    error: str = ""

    @property
    def ok(self):
        return not (self.differing or self.unreadable or self.error)


def checkout_settings(root):
    """`(autocrlf, core_eol)`: the two settings git's checkout reads for line
    endings, as git reads them (`core.autocrlf` canonical, `"false"` when
    unset; `core.eol` lower-cased, `""` when unset), each None when git cannot
    answer, which `might_convert` reads as "might".

    Implements: SR-252, LLR-615
    """
    autocrlf = kgit.git_out(
        root,
        ["config", "--type=bool-or-str", "--default=false", "--get", "core.autocrlf"],
    )
    core_eol = kgit.git_out(root, ["config", "--default=", "--get", "core.eol"])
    return tuple(None if v is None else v.strip().lower() for v in (autocrlf, core_eol))


def path_attributes(root, paths):
    """`({path: {attribute: value}}, why)`: the attributes the checkout reads
    for each of `paths`, as git's attribute check reports them, or `(None,
    why)` when git cannot say.

    Implements: SR-252, LLR-615
    """
    found = {}
    if not paths:
        return found, None
    names = b"".join(_path_bytes(p) + b"\0" for p in paths)
    out = kgit.git_bytes(root, ["check-attr", "-z", "--stdin", *_ATTRIBUTES], names)
    if out is None:
        return None, "git cannot read the attributes of the tracked files"
    fields = out.decode("utf-8", "surrogateescape").split("\0")
    for at in range(0, len(fields) - 2, 3):
        path, name, value = fields[at : at + 3]
        found.setdefault(path, {})[name] = value
    return found, None


def _crlf_eol(core_eol):
    """Whether text with no `eol` attribute checks out CRLF by `core.eol`
    alone: git's native ending (CRLF on Windows) unless it names one."""
    if core_eol is None:
        return True
    if core_eol in ("lf", "crlf"):
        return core_eol == "crlf"
    return os.name == "nt"


def might_convert(attrs, autocrlf, core_eol):
    """Whether git's checkout of a blob under `attrs` (as `path_attributes`
    reports them), with `checkout_settings`' two values, can write other bytes
    than the blob's own. Whatever it is unsure of answers True, which costs
    only a checkout by git itself; a False must hold for every blob, so each
    branch here is held against git's own checkout by a test. git's checkout
    never turns CRLF into LF: it converts only towards CRLF, or by filter,
    `$Id$` expansion or re-encoding.

    Implements: SR-252, LLR-615
    """
    if any(attrs.get(name, "unspecified") not in _ABSENT for name in _REWRITING):
        return True
    text, eol = attrs.get("text", "unspecified"), attrs.get("eol", "unspecified")
    if text == "unset":
        return False
    if eol == "lf":
        return False
    if eol != "unspecified" or text not in _TEXT:
        return True
    if autocrlf == "input":
        return False
    if autocrlf != "false":
        return True
    if text == "unspecified":
        return False
    return _crlf_eol(core_eol)


def _path_bytes(path):
    return path.encode("utf-8", "surrogateescape")


def _blob_id(path, size):
    """The object id, `size` hex digits long, of the bytes at `path` as they
    are, read without filters; OSError when they cannot be read whole."""
    digest = hashlib.sha256() if size == 64 else hashlib.sha1(usedforsecurity=False)
    with open(path, "rb") as handle:
        length = os.fstat(handle.fileno()).st_size
        digest.update(b"blob %d\0" % length)
        read = 0
        for chunk in iter(lambda: handle.read(_CHUNK), b""):
            digest.update(chunk)
            read += len(chunk)
    if read != length:
        raise OSError("{} changed while it was read".format(path))
    return digest.hexdigest()


def _index_entries(listing):
    """`(mode, object id, stage, path)` of each entry the index listing names."""
    for line in listing.split(b"\0"):
        if line:
            meta, _tab, path = line.partition(b"\t")
            mode, oid, stage = meta.decode("ascii").split()
            yield mode, oid, stage, path.decode("utf-8", "surrogateescape")


def _working_state(root, mode, oid, stage, path):
    """What the working copy of one index entry shows: `equal` (the staged
    blob's own bytes), `unequal`, `differing` (absent), `unreadable`, or `git`:
    an unmerged path, a link or a submodule, which git's own comparison
    reports and which no line-ending conversion touches."""
    if stage != "0" or mode not in _REGULAR:
        return "git"
    try:
        same = _blob_id(os.path.join(root, path), len(oid)) == oid
    except (FileNotFoundError, NotADirectoryError):
        return "differing"
    except OSError:
        return "unreadable"
    return "equal" if same else "unequal"


def _same_bytes(working, expected):
    """Whether two files hold the same bytes, read in chunks."""
    if os.path.getsize(working) != os.path.getsize(expected):
        return False
    with open(working, "rb") as left, open(expected, "rb") as right:
        while True:
            chunk = left.read(_CHUNK)
            if chunk != right.read(_CHUNK):
                return False
            if not chunk:
                return True


def _check_out(root, paths, scratch):
    """Write each of `paths` into `scratch` as git's checkout writes its staged
    entry, in one call; when that call fails, each path alone, since git stops
    at the first file it cannot write and the rest would go unwritten. A file
    left unwritten cannot be compared."""
    args = ["checkout-index", "--force", "--prefix=" + scratch + "/", "-z", "--stdin"]

    def wrote(names):
        stdin = b"".join(_path_bytes(p) + b"\0" for p in names)
        return kgit.git_bytes(root, args, stdin) is not None

    if not wrote(paths):
        for path in paths:
            wrote([path])


def _compare_checkouts(root, paths):
    """`(differing, unreadable)` of `paths`, each held to what git's checkout
    of its staged entry writes."""
    differing, unreadable = set(), set()
    if not paths:
        return differing, unreadable
    with tempfile.TemporaryDirectory(prefix="kit-landing-") as scratch:
        scratch = Path(scratch).as_posix()
        _check_out(root, paths, scratch)
        for path in paths:
            try:
                same = _same_bytes(
                    os.path.join(root, path), os.path.join(scratch, path)
                )
            except OSError:
                unreadable.add(path)
                continue
            if not same:
                differing.add(path)
    return differing, unreadable


def _converting(root, paths):
    """`(paths, why)`: those of `paths` whose checkout might convert."""
    found, why = path_attributes(root, paths)
    if found is None:
        return [], why
    autocrlf, core_eol = checkout_settings(root)
    return [
        p for p in paths if might_convert(found.get(p, {}), autocrlf, core_eol)
    ], None


def worktree_diff(root):
    """The working tree against the staged tree, as a `TreeDiff`: each tracked
    file whose working bytes differ from what git's checkout writes for its
    staged entry, line endings included, with every change git's own
    comparison reports; each one that cannot be read or checked out; and why
    git could not compare at all. Untracked files are never read.

    Implements: SR-252, LLR-615
    """
    listing = kgit.git_bytes(root, ["ls-files", "-z", "--stage"])
    if listing is None:
        return TreeDiff(error="git cannot list the index")
    states = {}
    for mode, oid, stage, path in _index_entries(listing):
        states.setdefault(_working_state(root, mode, oid, stage, path), set()).add(path)
    differing = states.get("differing", set())
    unreadable = states.get("unreadable", set())
    reported = kgit.git_paths(root, ["diff", "--name-only"])
    if reported is None:
        why = "git's own comparison of the worktree with the index failed"
        return _tree_diff(differing, unreadable, why)
    differing |= set(reported)
    equal = sorted(states.get("equal", set()) - differing)
    converting, why = _converting(root, equal)
    unequal = sorted(states.get("unequal", set()) - differing) + converting
    changed, blocked = _compare_checkouts(root, unequal)
    return _tree_diff(differing | changed, unreadable | blocked, why or "")


def _tree_diff(differing, unreadable, error):
    return TreeDiff(tuple(sorted(differing)), tuple(sorted(unreadable)), error)


# --- The escape log -------------------------------------------------------------
def read_escapes(root):
    """`(entries, problem)`: the escape log's entries, `[]` when it is absent,
    with the problem when it cannot be read.

    Implements: SR-252, LLR-617
    """
    path = escape_log_path(root)
    if path is None:
        return [], "git cannot name the escape log's path"
    if not path.is_file():
        return [], None
    try:
        data = tomllib.loads(path.read_bytes().decode("utf-8"))
    except (OSError, UnicodeError, tomllib.TOMLDecodeError) as exc:
        return [], "the escape log at {} cannot be read ({})".format(path, exc)
    entries = data.get("escape", [])
    return (entries if isinstance(entries, list) else []), None


def append_escape(root, entry):
    """Append `entry` (every field of ESCAPE_FIELDS) to the escape log as one
    `[[escape]]` table, the whole file replaced at once. Answers the path.

    Implements: SR-252, LLR-617
    """
    path = escape_log_path(root)
    if path is None:
        raise OSError("git cannot name the escape log's path")
    old = path.read_bytes().decode("utf-8", "replace") if path.is_file() else ""
    if old and not old.endswith("\n"):
        old += "\n"
    block = "[[escape]]\n" + render({k: entry[k] for k in ESCAPE_FIELDS})
    kobservation.write_atomic(path, old + ("\n" if old else "") + block)
    return path


# --- A landing commit in progress ----------------------------------------------
def merge_in_progress(root):
    """Whether the checkout is making a merge or a squash commit: git holds
    MERGE_HEAD or SQUASH_MSG."""
    for name in ("MERGE_HEAD", "SQUASH_MSG"):
        path = _git_path(root, "--git-path", name)
        if path is not None and path.is_file():
            return True
    return False


def declared_trunk(root):
    """The trunk `docs/process.toml` `[policies] trunk` names, or None."""
    try:
        data = tomllib.loads((Path(root) / POLICY).read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
        return None
    policies = data.get("policies")
    name = policies.get("trunk") if isinstance(policies, dict) else None
    return name.strip() if isinstance(name, str) and name.strip() else None


def current_branch(root):
    out = kgit.git_out(root, ["symbolic-ref", "--short", "-q", "HEAD"])
    return out.strip() if out else None


def landing_commit_refusal(root):
    """The hook's report for a commit in progress: None unless it is a landing
    commit (a merge or squash on the declared trunk) with the landing setting
    declared, and then None when the record verifies against the staged tree,
    else the cause.

    Implements: SR-252, LLR-618
    """
    if not merge_in_progress(root):
        return None
    trunk = declared_trunk(root)
    if trunk is None or current_branch(root) != trunk:
        return None
    if read_landing_suite(root).status != "declared":
        return None
    tree = staged_tree(root)
    if tree is None:
        return "git cannot write the staged tree"
    verdict = verify_record(root, tree)
    return None if verdict.ok else verdict.refusal
