"""The duplicate finder's exact weighted-Jaccard self-join (WI-1152), the one
pair search both the similar and the behaviour modes run.

Each record is a `{feature: weight}` vector with positive weights; a pair's
score is the weighted Jaccard, the sum of the smaller weights over the sum of
the larger ones. With a weight of each 5-token shingle's count it is the
multiset Jaccard the similar mode asks for; with `log((n + 1) / df)` times the
count it is the behaviour mode's.

All-Pairs prefix filtering, exact (no sampling). Features are ordered rarest
first. A record's PREFIX is its shortest leading run of features whose
remaining weight is below `threshold` times its total. If two records share
no feature in the first one's prefix, the shared weight is at most that
remainder, so their score is below the threshold: every pair at or above it
shares a prefix feature, and each record is probed only against the records
holding one. The size filter adds that the score is at most the smaller
total over the larger. Every candidate is then scored exactly. A small
relative epsilon guards float rounding: the prefix is cut only when the
remainder is below the bound by more than it, and a pair is kept at
`threshold - EPSILON` or above.

Implements: SR-182, LLR-711, LLR-712

Component: CMP-007
"""

from collections import defaultdict

EPSILON = 1e-9


def score(a, b):
    """The weighted Jaccard of two vectors."""
    if len(b) < len(a):
        a, b = b, a
    common = sum(min(w, b[f]) for f, w in a.items() if f in b)
    union = sum(a.values()) + sum(b.values()) - common
    return common / union if union > 0 else 0.0


def _prefix(vector, order, threshold):
    total = sum(vector.values())
    remaining = total
    prefix = []
    for feature in sorted(vector, key=order.__getitem__):
        prefix.append(feature)
        remaining -= vector[feature]
        if remaining < (threshold - EPSILON) * total:
            break
    return prefix


def _order(vectors):
    df = defaultdict(int)
    for vector in vectors:
        for feature in vector:
            df[feature] += 1
    ranked = sorted(df, key=lambda f: (df[f], repr(f)))
    return {feature: rank for rank, feature in enumerate(ranked)}


def _sizes_fit(small, large, threshold):
    return small >= (threshold - EPSILON) * large


def _holders(vectors):
    holders = defaultdict(list)
    for index, vector in enumerate(vectors):
        for feature in vector:
            holders[feature].append(index)
    return holders


def _candidates(i, prefix, holders):
    """The later records holding a feature of record `i`'s prefix."""
    found = set()
    for feature in prefix:
        found.update(j for j in holders[feature] if j > i)
    return sorted(found)


def self_join(vectors, threshold):
    """`[(i, j, score)]`, `i < j`, for every pair of `vectors` whose weighted
    Jaccard is at least `threshold`."""
    order, holders = _order(vectors), _holders(vectors)
    sizes = [sum(v.values()) for v in vectors]
    found = []
    for i, vector in enumerate(vectors):
        for j in _candidates(i, _prefix(vector, order, threshold), holders):
            if not _sizes_fit(*sorted((sizes[i], sizes[j])), threshold):
                continue
            value = score(vector, vectors[j])
            if value >= threshold - EPSILON:
                found.append((i, j, value))
    return found
