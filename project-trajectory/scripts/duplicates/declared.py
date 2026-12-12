"""The duplicate finder's two declared files (WI-1152), read and validated.

Both are TOML, optional, under the root's `docs/`:

  * `docs/duplicates-rules.toml` — an optional `exclude` list of globs and a
    `[[rule]]` array; each rule has `id`, `concern`, `owner` globs, `allowed`
    (`{glob, reason}` tables), optional `scope` globs, `fingerprints` (regular
    expressions) and a `reason`.
  * `docs/duplicates-reviewed.toml` — a `[[entry]]` array; each entry has
    `id`, `mode` (identical, similar or behavior), `members` (two or more), a
    `reason`, and exactly one of a `digests` table (each member to its body
    digest) and `fork = true`.

A missing file reads as empty and is named once. A file that fails to parse,
or whose root has the wrong shape, is one problem and reads as empty. Each
rule or entry is validated alone: a malformed one is one problem, naming it,
and is skipped; an id repeats whether or not the table first holding it was
valid. A second entry with an earlier one's mode and member set is a problem
naming both, and only the earlier applies. Nothing here raises on a file's
content.

Implements: SR-182, LLR-714, LLR-715, LLR-678

Component: CMP-007
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

from kitlib.config import read_toml_text

RULES_FILE = "docs/duplicates-rules.toml"
REVIEWED_FILE = "docs/duplicates-reviewed.toml"
ENTRY_MODES = ("identical", "similar", "behavior")


@dataclass
class Declared:
    """What one declared file yielded: its valid items and its problems."""

    items: list = field(default_factory=list)
    exclude: list = field(default_factory=list)
    problems: list = field(default_factory=list)
    absent: str = ""
    raw_ids: list = field(default_factory=list)


@dataclass
class Rule:
    id: str
    concern: str
    owner: list
    allowed: list
    scope: list
    fingerprints: list
    reason: str


@dataclass
class Entry:
    id: str
    mode: str
    members: list
    reason: str
    digests: dict
    fork: bool


def _text(value):
    return isinstance(value, str) and value.strip() != ""


def _strings(value):
    return isinstance(value, list) and all(isinstance(v, str) for v in value)


def _load(root, rel, key):
    """`(table list or None, Declared)` for one file's `[[key]]` array."""
    out = Declared()
    path = Path(root) / rel
    if not path.is_file():
        out.absent = "no {} at {}, read as empty".format(
            "rules file" if key == "rule" else "reviewed file", rel
        )
        return None, out
    try:
        data = read_toml_text(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as exc:
        out.problems.append("{}: cannot be read ({}), read as empty".format(rel, exc))
        return None, out
    if data is None:
        out.problems.append("{}: does not parse as TOML, read as empty".format(rel))
        return None, out
    tables = data.get(key, [])
    shape_ok = isinstance(tables, list) and all(isinstance(t, dict) for t in tables)
    if not shape_ok or not _strings(data.get("exclude", [])):
        out.problems.append(
            "{}: its root is not the declared shape ([[{}]] tables{}), read as "
            "empty".format(rel, key, ", an exclude list" if key == "rule" else "")
        )
        return None, out
    out.exclude = list(data.get("exclude", [])) if key == "rule" else []
    out.raw_ids = [t.get("id") for t in tables if isinstance(t.get("id"), str)]
    return tables, out


def _id_problems(table, seen):
    """The table's id problems; every id is remembered, a malformed table's
    too, so a later table repeating it is caught."""
    rid = table.get("id")
    if not _text(rid):
        return ["no id"]
    if rid in seen:
        return ["a repeated id"]
    seen.add(rid)
    return []


# --- rules --------------------------------------------------------------------


def _allowed_problems(allowed):
    if not isinstance(allowed, list):
        return ["allowed is not a list"]
    bad = [
        a
        for a in allowed
        if not (isinstance(a, dict) and _text(a.get("glob")) and _text(a.get("reason")))
    ]
    return ["an allowed glob without its glob or reason"] if bad else []


def _regex_problems(patterns):
    problems = []
    for pattern in patterns:
        try:
            re.compile(pattern)
        except re.error as exc:
            problems.append(
                "fingerprint {!r} is not a regular expression ({})".format(pattern, exc)
            )
    return problems


def _rule_problems(table, seen):
    problems = _id_problems(table, seen)
    problems += [
        k + " is missing or empty"
        for k in ("concern", "reason")
        if not _text(table.get(k))
    ]
    problems += [
        k + " is not a list of globs"
        for k in ("owner", "scope")
        if not _strings(table.get(k, []))
    ]
    problems += _allowed_problems(table.get("allowed", []))
    fingerprints = table.get("fingerprints", [])
    if not _strings(fingerprints):
        return problems + ["fingerprints is not a list of strings"]
    return problems + _regex_problems(fingerprints)


def load_rules(root):
    """The rules file as a `Declared` whose items are `Rule`s."""
    tables, out = _load(root, RULES_FILE, "rule")
    seen = set()
    for table in tables or []:
        problems = _rule_problems(table, seen)
        label = table.get("id") if _text(table.get("id")) else "a rule"
        if problems:
            out.problems.append(
                "{}: {}: {}".format(RULES_FILE, label, "; ".join(problems))
            )
            continue
        out.items.append(
            Rule(
                id=table["id"],
                concern=table["concern"],
                owner=list(table.get("owner", [])),
                allowed=[(a["glob"], a["reason"]) for a in table.get("allowed", [])],
                scope=list(table.get("scope", [])),
                fingerprints=[
                    re.compile(p, re.MULTILINE) for p in table.get("fingerprints", [])
                ],
                reason=table["reason"],
            )
        )
    return out


# --- reviewed entries ---------------------------------------------------------


def _mark_problems(table, members):
    has_digests, fork = "digests" in table, table.get("fork")
    if fork is not None and fork is not True:
        return ["fork is set but not to true"]
    if has_digests and fork:
        return ["both a fork mark and digests"]
    if not has_digests and not fork:
        return ["neither digests nor a fork mark"]
    digests = table.get("digests")
    if fork:
        return []
    if not isinstance(digests, dict) or not all(
        isinstance(v, str) for v in digests.values()
    ):
        return ["digests is not a table of strings"]
    if set(digests) != set(members or []):
        return ["digests do not name exactly the members"]
    return []


def _entry_problems(table, seen):
    problems = _id_problems(table, seen)
    mode = table.get("mode")
    if mode == "rule":
        problems.append(
            "a rule finding is answered by an allowed glob in the rules file"
        )
    elif mode == "redefinition":
        problems.append("a redefinition is answered by removing the earlier definition")
    elif mode not in ENTRY_MODES:
        problems.append("mode is not one of " + ", ".join(ENTRY_MODES))
    members = table.get("members")
    ok = _strings(members) and len(set(members)) >= 2 and all(_text(m) for m in members)
    if not ok:
        problems.append("members is not a list of two or more distinct members")
    if not _text(table.get("reason")):
        problems.append("reason is missing or empty")
    return problems + _mark_problems(table, members if ok else [])


def _same_members(table, first):
    """The id of an earlier valid entry of this mode naming the same
    members, or None; remembers this one's set otherwise."""
    key = (table["mode"], frozenset(table["members"]))
    if key in first:
        return first[key]
    first[key] = table["id"]
    return None


def load_reviewed(root):
    """The reviewed file as a `Declared` whose items are `Entry`s. A second
    entry naming an earlier one's mode and members is one problem naming
    both, and only the earlier applies."""
    tables, out = _load(root, REVIEWED_FILE, "entry")
    seen, first = set(), {}
    for table in tables or []:
        problems = _entry_problems(table, seen)
        label = table.get("id") if _text(table.get("id")) else "an entry"
        earlier = None if problems else _same_members(table, first)
        if earlier:
            problems = [
                "names the same {} members as {}, which alone applies".format(
                    table["mode"], earlier
                )
            ]
        if problems:
            out.problems.append(
                "{}: {}: {}".format(REVIEWED_FILE, label, "; ".join(problems))
            )
            continue
        out.items.append(
            Entry(
                id=table["id"],
                mode=table["mode"],
                members=list(table["members"]),
                reason=table["reason"],
                digests=dict(table.get("digests") or {}),
                fork=table.get("fork") is True,
            )
        )
    return out
