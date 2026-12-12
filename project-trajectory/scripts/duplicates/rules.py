"""The duplicate finder's rule mode and code map (WI-1152).

Each rule names a concern, the globs that OWN it, the globs ALLOWED to hold
it (each with its reason), optional file-SCOPE globs and regex FINGERPRINTS.
The rule mode reads each file a reader claims, with its comments and
docstrings blanked first, and reports every fingerprint found in a file in
the rule's scope that is neither an owner nor allowed, with its line. A
full-tree run also reports an owner glob that matches no file in the tree. A
rule with no fingerprint records an owner for the code map only.

The CODE MAP is the ownership table: each rule's concern, owners, allowed
globs and its open overlaps (its fingerprint findings in this run).

Implements: SR-182, LLR-715

Component: CMP-007
"""

from duplicates.modes import Finding
from duplicates.readers import reader_for
from duplicates.scope import matches


def _allowed_globs(rule):
    return [glob for glob, _reason in rule.allowed]


def _reads(rule, rel):
    if rule.scope and not matches(rel, rule.scope):
        return False
    return not matches(rel, rule.owner + _allowed_globs(rule))


def _line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def _file_hits(rule, rel, blanked):
    lines = set()
    for pattern in rule.fingerprints:
        lines.update(_line_of(blanked, m.start()) for m in pattern.finditer(blanked))
    return [
        Finding(
            mode="rule",
            members=[rel],
            rule=rule.id,
            concern=rule.concern,
            line=line,
            test=reader_for(rel).is_test(rel),
            paths=[rel],
        )
        for line in sorted(lines)
    ]


def scan(rules, blanked_files):
    """The fingerprint findings over `{rel: blanked text}`."""
    found = []
    for rule in rules:
        for rel in sorted(blanked_files):
            if rule.fingerprints and _reads(rule, rel):
                found += _file_hits(rule, rel, blanked_files[rel])
    return found


def unmatched_owners(rules, files):
    """A finding for each owner glob matching no file of the tree."""
    found = []
    for rule in rules:
        for glob in rule.owner:
            if not any(matches(rel, [glob]) for rel in files):
                found.append(
                    Finding(
                        mode="rule",
                        members=[glob],
                        rule=rule.id,
                        concern=rule.concern,
                        note="owner glob matches no file",
                    )
                )
    return found


def code_map(rules, findings, files):
    """One row per rule: its concern, owners, allowed globs and open
    overlaps."""
    rows = []
    for rule in rules:
        hits = [f for f in findings if f.rule == rule.id and f.line is not None]
        rows.append(
            {
                "id": rule.id,
                "concern": rule.concern,
                "owner": list(rule.owner),
                "owned_files": sum(1 for rel in files if matches(rel, rule.owner)),
                "allowed": _allowed_globs(rule),
                "open": len(hits),
            }
        )
    return rows
