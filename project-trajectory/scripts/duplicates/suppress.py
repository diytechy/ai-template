"""The duplicate finder's reviewed file, applied (WI-1152).

An entry suppresses the finding of its mode whose members are exactly the
entry's. A digest entry pins each member's body digest: an edit to any
member's body changes its digest and RE-OPENS the finding, which is reported
naming the entry and the member. A fork entry (`fork = true`) never
re-opens. A finding whose members strictly contain an entry's is reported
and names the entry it GREW past. An entry no finding matched is STALE; the
caller lists stale entries only on a full-tree run and only for the modes
that ran. `--skip-tests` drops test findings after this step, so an entry
that suppressed one is matched, not stale. `emit` writes a ready entry for
each open finding: for a re-opened one, the entry it re-opened, same id and
reason, with fresh digests, to file in that entry's place; for any other, a
new entry numbered after the file's highest id. A rule finding and a
redefinition (WI-1153) are never suppressed and never emitted.

Implements: SR-182, LLR-714, LLR-678

Component: CMP-007
"""

import json
import re

PLACEHOLDER_REASON = "state why these copies stay separate"
# Reports the reviewed file never answers: a rule finding is answered by an
# allowed glob, a redefinition by removing the earlier definition.
UNSUPPRESSED = ("rule", "redefinition")


def _changed(entry, digests):
    return [m for m in entry.members if entry.digests.get(m) != digests.get(m)]


def _judge(finding, entries, digests, matched):
    """True when `finding` is suppressed; notes a re-open or a growth."""
    mset = frozenset(finding.members)
    for entry in entries:
        if entry.mode != finding.mode or frozenset(entry.members) != mset:
            continue
        matched.add(entry.id)
        changed = [] if entry.fork else _changed(entry, digests)
        if not changed:
            return True
        finding.note = "re-opens {}: {} changed".format(entry.id, ", ".join(changed))
        finding.reopens = entry
        return False
    grown = [
        e.id for e in entries if e.mode == finding.mode and frozenset(e.members) < mset
    ]
    if grown:
        matched.update(grown)
        finding.note = "grew past " + ", ".join(grown)
    return False


def apply(findings, entries, digests):
    """`(open findings, matched entry ids)`; `digests` maps each member to its
    current body digest."""
    matched, open_findings = set(), []
    for finding in findings:
        if finding.mode in UNSUPPRESSED or not _judge(
            finding, entries, digests, matched
        ):
            open_findings.append(finding)
    return open_findings, matched


def stale(entries, matched, modes):
    """The ids of entries of the modes that ran which matched no finding."""
    return [e.id for e in entries if e.mode in modes and e.id not in matched]


def _next_number(raw_ids):
    numbers = [
        int(m.group(1)) for m in map(re.compile(r"DUP-(\d+)$").match, raw_ids) if m
    ]
    return max(numbers, default=0) + 1


def _toml_string(text):
    return json.dumps(text, ensure_ascii=False)


def _entry_text(finding, digests, entry_id, reason):
    pins = ", ".join(
        "{} = {}".format(_toml_string(m), _toml_string(digests.get(m, "")))
        for m in finding.members
    )
    return (
        "[[entry]]\n"
        "id = {}\n"
        "mode = {}\n"
        "members = [{}]\n"
        "reason = {}\n"
        "digests = {{ {} }}\n".format(
            _toml_string(entry_id),
            _toml_string(finding.mode),
            ", ".join(_toml_string(m) for m in finding.members),
            _toml_string(reason),
            pins,
        )
    )


def emit(findings, digests, raw_ids):
    """A ready `[[entry]]` for each open pair-mode finding, as TOML text: a
    re-opened finding's entry keeps its id and reason, marked as replacing
    it; any other is numbered after the file's highest id."""
    number = _next_number(raw_ids)
    blocks = []
    for finding in findings:
        if finding.mode in UNSUPPRESSED:
            continue
        entry = finding.reopens
        if entry is not None:
            head = "# replaces the entry {} re-opened: file it in that entry's place\n".format(
                entry.id
            )
            blocks.append(head + _entry_text(finding, digests, entry.id, entry.reason))
            continue
        blocks.append(
            _entry_text(finding, digests, "DUP-{}".format(number), PLACEHOLDER_REASON)
        )
        number += 1
    return "\n".join(blocks)
