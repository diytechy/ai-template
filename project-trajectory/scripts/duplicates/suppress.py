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
each open finding.

Implements: SR-182, LLR-714

Component: CMP-007
"""

import json
import re

PLACEHOLDER_REASON = "state why these copies stay separate"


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
        return False
    grown = [
        e.id
        for e in entries
        if e.mode == finding.mode and frozenset(e.members) < mset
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
        if finding.mode == "rule" or not _judge(finding, entries, digests, matched):
            open_findings.append(finding)
    return open_findings, matched


def stale(entries, matched, modes):
    """The ids of entries of the modes that ran which matched no finding."""
    return [e.id for e in entries if e.mode in modes and e.id not in matched]


def _next_number(raw_ids):
    numbers = [int(m.group(1)) for m in map(re.compile(r"DUP-(\d+)$").match, raw_ids) if m]
    return max(numbers, default=0) + 1


def _toml_string(text):
    return json.dumps(text, ensure_ascii=False)


def emit(findings, digests, raw_ids):
    """A ready `[[entry]]` for each open pair-mode finding, as TOML text."""
    number = _next_number(raw_ids)
    blocks = []
    for finding in findings:
        if finding.mode == "rule":
            continue
        pins = ", ".join(
            "{} = {}".format(_toml_string(m), _toml_string(digests.get(m, "")))
            for m in finding.members
        )
        blocks.append(
            "[[entry]]\n"
            'id = "DUP-{}"\n'
            "mode = {}\n"
            "members = [{}]\n"
            "reason = {}\n"
            "digests = {{ {} }}\n".format(
                number,
                _toml_string(finding.mode),
                ", ".join(_toml_string(m) for m in finding.members),
                _toml_string(PLACEHOLDER_REASON),
                pins,
            )
        )
        number += 1
    return "\n".join(blocks)
