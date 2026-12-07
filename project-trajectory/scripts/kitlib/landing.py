"""The landing's one shared reader: the declared landing suite, the landing
record bound to the tree it ran on, and the escape log.

A landing runs the unfiltered suite once, on the exact tree that lands, before
the landing commit. Three things carry that run, and each has one home here so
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

THE ESCAPE LOG. One untracked append-only file for the whole repository,
`kit-landing-escapes.toml` under the common git directory, so it survives the
reset a refused landing makes and every worktree reads the same count. Each
`[[escape]]` entry is a red landing test outside the landing-time selection
and the canary set (`append_escape`); `read_escapes` counts them.

Component: CMP-007
Requests: IF-315
"""

import json
import re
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
