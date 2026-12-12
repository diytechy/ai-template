"""The duplicate finder's pair modes and their filters (WI-1152).

  * identical: units whose identical keys match, one finding per class;
  * similar: the multiset Jaccard of 5-token shingles at 0.85 or above, units
    of fewer than 30 tokens skipped;
  * behaviour: the weighted Jaccard of the behaviour features at 0.6 or
    above, sharing at least two, both units holding at least four.

A looser mode never repeats a pair a stricter one reported, and a nested
pair (one unit inside the other) or a wrapper pair (one calls the other
directly, the call resolved as `units.Unit.calls` states) is skipped. Units compare only within one family and only when
their bodies reach the code-line floor.

And one report that is not a pair (WI-1153):

  * redefinition: in a PowerShell or shell file, two or more units with one
    qualified name (PowerShell's compared case-insensitively) in one scope
    (`units.Unit.scope`: the same block, so the same branch of every
    enclosing conditional), whatever their size, are one finding naming
    every definition's line: only the later definition runs. A nested
    function is qualified by its outer, so same-named inner functions of two
    outers are not one name; definitions in two branches of one conditional
    are alternatives, not a redefinition.

Implements: SR-182, LLR-710, LLR-711, LLR-712, LLR-713, LLR-678

Component: CMP-007
"""

import math
from collections import Counter, defaultdict
from dataclasses import dataclass, field

from duplicates.join import self_join

PAIR_MODES = ("identical", "similar", "behavior")
SIMILAR_THRESHOLD = 0.85
SHINGLE = 5
MIN_TOKENS = 30
BEHAVIOR_THRESHOLD = 0.6
MIN_FEATURES = 4
MIN_SHARED = 2


@dataclass
class Finding:
    """One reported duplication: a class or pair of units, or a rule hit."""

    mode: str
    members: list
    score: float = 1.0
    test: bool = False
    note: str = ""
    rule: str = ""
    concern: str = ""
    line: object = None
    paths: list = field(default_factory=list)
    reopens: object = None

    def as_dict(self):
        return {
            "mode": self.mode,
            "members": self.members,
            "score": round(self.score, 4),
            "test": self.test,
            "note": self.note,
            "rule": self.rule,
            "concern": self.concern,
            "line": self.line,
        }


def _finding(mode, units, value):
    ordered = sorted(units, key=lambda u: u.member)
    return Finding(
        mode=mode,
        members=[u.member for u in ordered],
        score=value,
        test=all(u.test for u in ordered),
        paths=sorted({u.path for u in ordered}),
    )


def by_family(units):
    families = defaultdict(list)
    for unit in units:
        if unit.compared:
            families[unit.family].append(unit)
    return families


def identical_classes(units):
    """Each class of two or more compared units sharing an identical key."""
    classes = defaultdict(list)
    for unit in units:
        if unit.compared:
            classes[(unit.family, unit.key)].append(unit)
    return [c for c in classes.values() if len(c) > 1]


def identical(units):
    """One finding per identical class."""
    return [_finding("identical", c, 1.0) for c in identical_classes(units)]


def shingles(tokens):
    return dict(
        Counter(
            tuple(tokens[i : i + SHINGLE]) for i in range(len(tokens) - SHINGLE + 1)
        )
    )


def similar_pairs(units):
    """`(a, b, score)` for every similar pair in one family."""
    pool = [u for u in units if len(u.tokens) >= MIN_TOKENS]
    vectors = [shingles(u.tokens) for u in pool]
    return [(pool[i], pool[j], s) for i, j, s in self_join(vectors, SIMILAR_THRESHOLD)]


def behavior_pairs(units):
    """`(a, b, score)` for every behaviour pair in one family."""
    df = Counter(f for u in units for f in u.features)
    n = len(units)
    pool = [u for u in units if len(u.features) >= MIN_FEATURES]
    vectors = [
        {f: math.log((n + 1) / df[f]) * c for f, c in u.features.items()} for u in pool
    ]
    vectors = [{f: w for f, w in v.items() if w > 0} for v in vectors]
    pairs = []
    for i, j, value in self_join(vectors, BEHAVIOR_THRESHOLD):
        shared = set(pool[i].features) & set(pool[j].features)
        if len(shared) >= MIN_SHARED:
            pairs.append((pool[i], pool[j], value))
    return pairs


def nested(a, b):
    if a.path != b.path:
        return False
    return b.qualname.startswith(a.qualname + ".") or a.qualname.startswith(
        b.qualname + "."
    )


def _module_of(path):
    """A path's module as `/`-separated parts, `__init__` naming its folder."""
    stem = path.lstrip("/").rsplit(".", 1)[0]
    return stem.removesuffix("/__init__")


def _from_module(origin, path):
    """True when an import origin (`units.Unit.calls`) names `path`'s module:
    exactly when anchored, else as a whole-segment suffix."""
    module = _module_of(path)
    if origin.startswith("/"):
        return origin[1:] == module
    return ("/" + module).endswith("/" + origin)


def _calls(caller, callee):
    """True when `caller` calls `callee` directly: a method through the
    caller's own class receiver, in one file; a function by bare name, defined
    in the caller's file or imported from the callee's module."""
    if callee.is_method:
        owner = callee.qualname.rsplit(".", 1)[0]
        return (
            caller.path == callee.path and ("self", callee.name, owner) in caller.calls
        )
    for kind, name, origin in caller.calls:
        if kind != "name" or name != callee.name:
            continue
        if (origin == "" and caller.path == callee.path) or (
            origin and _from_module(origin, callee.path)
        ):
            return True
    return False


def wrapper(a, b):
    return _calls(a, b) or _calls(b, a)


def _pair_findings(mode, pairs, seen):
    found = []
    for a, b, value in pairs:
        key = frozenset((a.member, b.member))
        if key in seen or nested(a, b) or wrapper(a, b):
            continue
        seen.add(key)
        found.append(_finding(mode, (a, b), value))
    return found


def _class_pairs(finding):
    members = finding.members
    return {frozenset((x, y)) for i, x in enumerate(members) for y in members[i + 1 :]}


PAIR_SEARCH = {"similar": similar_pairs, "behavior": behavior_pairs}

# The families whose later definition of a name replaces the earlier one at
# run time, each with how it compares two names.
REDEFINED = {"powershell": str.casefold, "shell": str}


def redefinitions(units):
    """One finding per qualified name defined twice or more in one scope
    of one PowerShell or shell file."""
    groups = defaultdict(list)
    for unit in units:
        fold = REDEFINED.get(unit.family)
        if fold is not None:
            groups[(unit.path, unit.scope, fold(unit.qualname))].append(unit)
    found = []
    for group in groups.values():
        if len(group) < 2:
            continue
        group.sort(key=lambda u: u.line)
        finding = _finding("redefinition", group, 1.0)
        lines = ", ".join(str(u.line) for u in group)
        finding.note = "defined at lines {}; only the later definition runs".format(
            lines
        )
        found.append(finding)
    return found


def find(units, modes):
    """The pair modes' findings over `units`, stricter modes first."""
    findings, seen = [], set()
    if "identical" in modes:
        for finding in identical(units):
            findings.append(finding)
            seen |= _class_pairs(finding)
    for mode in ("similar", "behavior"):
        if mode not in modes:
            continue
        for family in by_family(units).values():
            findings += _pair_findings(mode, PAIR_SEARCH[mode](family), seen)
    if "redefinition" in modes:
        findings += redefinitions(units)
    return findings
