"""THE HELD STATUS — which status cells a delta moves, and whether the dial
holds them (SR-208, SR-210).

Moved here whole from `acceptance_record.py`, unchanged, so that module stays
under the size ratchet while this judgement grows. It reads the acceptance
record's two-tree spine walk (`_spine_revs`, `_spine_row_sides`), its
acceptance-act registries, its empty-tree reader and its one `git, or None`
alias; the import runs one way, and nothing in `acceptance_record` imports this
module.

Stdlib only.

Component: CMP-006
Requests: IF-287

Contracts: IF-196 — the interface seam this module declares
(process.md §8; rows of record in docs/requirements/interfaces.toml).

Contract IF-196: request: a repository root with a base tree, a head tree or
    none for the index, and optionally the registry paths to read; or a root
    with a merge's parents; or a root alone; or a root with one commit; or a
    dial with status moves; or a dial with a registry; or two sides' live and
    copy rows by registry and id column, with which registries are held; or a
    root with base trees, a head tree or none for the index, and a dial; or a
    root with one commit, for its claims; or a root with a base, a head, a dial
    and the registry paths; answer: each status move as its registry, its row
    id and the values before and after, an absent side empty; the merge
    result's own moves; the moves of the commit in progress; one commit's moves
    against its first parent; one line per held move; the refusal joining them,
    or none; whether the dial holds the registry; each acceptance claim keyed
    by row, registry and id column, of kind a or b; one line per held claim;
    one line per held claim of that commit; or the marked arm's refusal, or
    none; with the held tiers and the carriers the rule reads, live and under
    the record

IF-196 is `staged_status_moves(root, base, head, paths)` (over
`HELD_STATUS_REGISTRIES`, the needs file narrowed by `STATUS_TABLES`),
`merge_status_moves(root, parents)`, `pending_status_moves(root)`,
`committed_status_moves(root, rev)`, `held_status_lines(dial, moves)`,
`held_status_refusal(dial, moves)`, `HELD_TIERS`, `registry_held(dial,
registry)`, `held_claims(after, before, held)`, `held_acceptance_lines(root,
bases, head, dial)`, `commit_held_acceptance_lines(root, rev)` (the rider of
the merge slot's lane-commit walk), `marked_refusal(root, base, head, dial,
paths)` and `HELD_PATHS`. The history check's moves are LLR-249's; the refusal
and the held-rung rule LLR-246's. Each held claim's line names the tree, the
row, its rung and the dial.

An unreadable delta currently reads as no status move: the status-move
readings answer no move when git cannot read the delta. In the marked arm
such a commit is refused only by the claim half's listing line, which lists
the same diff against the same base; nothing ties the two reads together.
"""

import functools
import hashlib
import json
import os
import tempfile
import time
import tomllib
from pathlib import Path

try:
    import acceptance_record
    import spine_carrier
    from kitlib import authority as _kitauthority
    from kitlib import git as _kitgit
    from kitlib import sitting as _kitsitting
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import acceptance_record
    import spine_carrier
    from kitlib import authority as _kitauthority
    from kitlib import git as _kitgit
    from kitlib import sitting as _kitsitting
    from kitlib import spine as _kitspine

# The kit's one `git, or None` read, as the acceptance record aliases it.
_git = acceptance_record._git


# The acceptance level names the rungs an operator still accepts, and the acceptance
# act (`acceptance_record`) is already refused for the SPINE. The off-spine
# registries carry status cells of their own that no automated path was stopped from changing,
# so a declared hold on their rung was a claim rather than a control. The two
# readers below make it a control: the same two-tree comparison as the spine
# walk, read over the status cell of every row of every off-spine registry, and
# the judgement of the result against a dial. The loop's writers and the
# pre-commit step refuse on it outside a lane (`marked_refusal`, below); the
# history check reports on it (`check_trajectory.loop_held_status_findings`).
#
# THE UNIVERSE IS DECLARED, separately from the rung map, and that separation
# is load-bearing: a registry here that the map does not name is HELD (an
# unmapped status is one nobody has released), which a universe derived FROM
# the map could never express. The frame carries three tiers in one file and
# the assumptions registry two, so the reader walks every table of the file
# rather than one tier by id column. The off-spine registries are TOML only
# (each was converted, or born, under that carrier), and the example `-000`
# rows are never statuses anyone accepted.
#
# THE NEEDS FILE IS SHARED: it carries the stakeholder list (off-spine, so
# here) beside the needs (a spine tier, walked by the spine half of
# `committed_status_moves` through `ACCEPTANCE_ACT_CSVS`). `STATUS_TABLES` narrows
# its read to the stakeholder table, so each tier is read by exactly one walk
# and no need is reported twice; both tiers are judged at the needs rung
# (`kitlib.authority.rung_for`).
NEEDS_REGISTRY = "docs/requirements/stakeholder-needs.toml"
HELD_STATUS_REGISTRIES = (
    "docs/requirements/external.toml",
    "docs/requirements/interfaces.toml",
    "docs/requirements/components.toml",
    "docs/requirements/assumptions.toml",
    NEEDS_REGISTRY,
)
STATUS_TABLES = {NEEDS_REGISTRY: (spine_carrier.OFFSPINE_TABLE["STK-ID"],)}


def _status_cells(text, tables=None):
    """`{row id: status}` of a registry text (of its `tables` only, when named),
    the `-000` example rows dropped (never statuses anyone accepted), or None
    when it does not parse: `{}` is a registry with no status rows, None one
    that cannot be read, and the two are opposite claims."""
    cells = spine_carrier.status_cells(text, tables)
    if cells is None:
        return None
    return {rid: status for rid, status in cells.items() if not rid.endswith("-000")}


def _status_delta(path, before_text, after_text):
    """The status moves one registry makes between two sides: a changed cell,
    and a row added or removed WITH a status. A side that does not parse is
    ONE move naming the registry, never an empty delta: a delta nobody can read
    is not a delta that moved nothing."""
    tables = STATUS_TABLES.get(path)
    before = {} if before_text is None else _status_cells(before_text, tables)
    after = {} if after_text is None else _status_cells(after_text, tables)
    if before is None or after is None:
        return [{"registry": path, "id": "(unparseable)", "before": "", "after": ""}]
    return [
        {
            "registry": path,
            "id": rid,
            "before": before.get(rid, ""),
            "after": after.get(rid, ""),
        }
        for rid in sorted(set(before) | set(after))
        if before.get(rid) != after.get(rid)
    ]


def _offspine_status_moves(root, base, head, watched):
    """Every status move in `watched` between the two sides `_spine_revs` names
    (`head=None` is the index)."""
    revs = acceptance_record._spine_revs(root, base, head, touches=watched)
    if revs is None:
        return []
    changed, old, new = revs
    moves = []
    for path in watched:
        if path in changed:
            moves += _status_delta(
                path, _git(root, ["show", old + path]), _git(root, ["show", new + path])
            )
    return moves


def staged_status_moves(root, base="HEAD", head=None, paths=None):
    """Every change to a status cell of an off-spine registry between two trees,
    or between `base` and the index when `head` is None — rows added or removed
    with a status included, as `{"registry", "id", "before", "after"}` (an
    absent side is ""). `head` may be a commit or a TREE: a plumbing writer asks
    about the tree it is about to commit, before any commit names it. `paths`,
    when given, narrows the registries to those among them (a path-scoped
    commit takes nothing else). `[]` when git cannot answer.

    Implements: SR-208, LLR-246
    """
    watched = list(HELD_STATUS_REGISTRIES)
    if paths is not None:
        named = {str(p).replace("\\", "/").strip() for p in paths}
        watched = [p for p in watched if p in named]
    return _offspine_status_moves(root, base, head, watched) if watched else []


def merge_status_moves(root, parents):
    """The status moves a STAGED MERGE RESULT makes of its own: each move of the
    index against the first of `parents` whose new value also differs from
    every other parent's. A status the merged side already carried was judged
    in the commit that made it and arrives with it; a value NEITHER side
    carried - a conflict resolution, a hand edit mid-merge - was written by
    this commit, and is judged here. `[]` when git cannot answer.

    Implements: SR-208, LLR-246
    """
    own = None
    for parent in parents:
        moves = staged_status_moves(root, parent)
        keys = {(m["registry"], m["id"]) for m in moves}
        own = (
            moves
            if own is None
            else [m for m in own if (m["registry"], m["id"]) in keys]
        )
    return own or []


def pending_status_moves(root):
    """The status moves the commit being made in `root` makes of its OWN: the
    index against HEAD, or, while a merge is in progress, `merge_status_moves`
    against HEAD and MERGE_HEAD. Read through git alone. An octopus merge's
    further heads are not read, so a status only they carried reads as the
    merge's own: the held direction.

    Implements: SR-208, LLR-246
    """
    merging = _git(root, ["rev-parse", "-q", "--verify", "MERGE_HEAD"])
    if merging and merging.strip():
        return merge_status_moves(root, ["HEAD", merging.strip()])
    return staged_status_moves(root)


def held_status_lines(dial, moves):
    """One line per move whose registry's rung `dial` holds for an operator, naming
    the registry, the row, the move and the rung — THE judgement both the
    refusal below and the history check read, so the two cannot disagree about
    which move is held.

    A registry the rung map does not name is HELD whatever the dial says:
    nobody has ruled which rung governs it, and the only safe answer to that is
    the operator's (the `agent_common.operator_accepts` fail-safe, applied to a
    delta instead of an intent)."""
    lines = []
    for move in moves:
        rung = _kitauthority.rung_for(move["registry"])
        if rung is None or _kitauthority.holds_under(dial, rung):
            lines.append(
                "{} {} {} -> {} (rung {})".format(
                    spine_carrier.stem(move["registry"]).rsplit("/", 1)[-1],
                    move["id"],
                    move["before"] or "(absent)",
                    move["after"] or "(removed)",
                    rung or "unmapped, so held",
                )
            )
    return lines


def held_status_refusal(dial, moves):
    """The refusal naming every move `held_status_lines` holds, or None.

    Implements: SR-208, LLR-246
    """
    held = held_status_lines(dial, moves)
    if not held:
        return None
    return (
        "the loop may not change a status the acceptance level holds for an operator "
        "(operator_accepts_through = {}): {} - a held status moves only in a "
        "person's own reviewed commit".format(dial, "; ".join(held))
    )


def committed_status_moves(root, rev):
    """Every status move `rev` made against its FIRST parent — or against the
    empty tree when it has none — across the spine registries and the off-spine
    ones, in `staged_status_moves`' shape. A merge commit's first-parent delta
    is the merged work's, which is why the history check skips merges and
    visits the merged commits instead.

    Implements: SR-210, LLR-249
    """
    parent = _git(root, ["rev-parse", "--verify", "--quiet", rev + "^1"])
    base = (
        parent.strip()
        if parent and parent.strip()
        else acceptance_record._empty_tree(root)
    )
    if base is None:
        return []
    moves = _offspine_status_moves(root, base, rev, list(HELD_STATUS_REGISTRIES))
    return moves + _spine_status_moves(
        root, base, rev, acceptance_record.ACCEPTANCE_ACT_CSVS
    )


# --- THE HELD-RUNG RULE: what lands from a lane is judged by state -------------
# A held-rung spine row's acceptance lands from a lane only as a CLARITY
# re-acceptance bound to the text its verdict judged. Every lane commit is
# judged against each of its parents by the merge slot's lane-commit walk
# (`commit_held_acceptance_lines`, a rider of `text_then_act.LANE_COMMIT_RIDERS`),
# whoever built the lane; the pre-commit `held-status` step judges a squash
# landing by its lane commits, and a commit made under the loop marker outside
# a claimed lane by `marked_refusal`. An unmarked plain trunk commit is not
# judged: the ruled residual, left to review.
#
# THE HELD SET is every tier of the snapshotted registries, declared here and
# pinned equal to `baseline_snapshot.SNAPSHOT_TIERS` by the tests, beside the
# off-spine universe above. A registry the rung map does not name is held.
#
# A CLAIM is read off two trees (`held_claims`): the row's live `Status` moved
# into acceptance, a row born accepted included (a), or its acceptance-record copy
# claims acceptance and entered the copy, or moved in an accepted cell or in
# `Status`, or the copy retired a row it held accepted (b). A claim counts only
# when it is one against EVERY parent, so a refresh merge bringing in trunk's
# own acceptances claims nothing. A Drafted sibling a whole-registry copy carries,
# a demotion, a move below acceptance, a traced-only copy move, a released rung
# and an example row are not claims.
#
# THE ONE EXCEPTION is a (b) claim whose live row is unchanged and accepting on
# both sides and equal to its copy at the commit, ruled CLARITY by an accepted
# amendment verdict committed in the commit's tree whose binding records the
# row's accepted-text digest, equal to the row's at the commit. A missing
# exception refuses the row; it never stops the walk.
HELD_TIERS = (
    ("docs/requirements/system-requirements.toml", "SR-ID"),
    ("docs/requirements/low-level-requirements.toml", "LLR-ID"),
    ("docs/test/test-cases.toml", "TC-ID"),
    ("docs/requirements/interfaces.toml", "IF-ID"),
    ("docs/requirements/components.toml", "CMP-ID"),
    ("docs/requirements/external.toml", "EXT-ID"),
    ("docs/requirements/external.toml", "B-ID"),
    ("docs/requirements/external.toml", "REL-ID"),
    ("docs/requirements/assumptions.toml", "DA-ID"),
    ("docs/requirements/assumptions.toml", "SUR-ID"),
    ("docs/requirements/stakeholder-needs.toml", "SN-ID"),
    ("docs/requirements/stakeholder-needs.toml", "STK-ID"),
)
_RECORD = acceptance_record.SNAPSHOT_DIR + "/"
# Every carrier the rule reads: each held tier's live carriers and their copies
# under the acceptance record. A squash is admitted only when the index holds
# these byte-equal to the squashed tip's.
HELD_PATHS = tuple(
    dict.fromkeys(
        under + cand
        for rel, col in HELD_TIERS
        for cand in acceptance_record._tier_carriers(rel, col)
        for under in ("", _RECORD)
    )
)
# Where a binding beside a recorded verdict is looked for.
_REVIEWS = "docs/reviews"
# The spine tiers whose status moves the narrowed marker arm reads beside the
# off-spine walk: the need, requirement, design and test tiers.
MARKED_SPINE = acceptance_record.PARENT_FIRST_CSVS
HELD_REMEDY = (
    "a held-rung row's acceptance lands from a lane only as a CLARITY "
    "re-acceptance whose recorded verdict binds the row's accepted text and "
    "adjudicated links; "
    "leave the acceptance to the operator, or re-sit the row and take the act "
    "from that verdict"
)


def registry_held(dial, registry):
    """Does `dial` hold the rung `registry`'s status cells are accepted into?
    A registry the rung map does not name is held whatever the dial says.

    Implements: SR-208, LLR-246
    """
    rung = _kitauthority.rung_for(registry)
    return rung is None or _kitauthority.holds_under(dial, rung)


def _accepts(row):
    return row is not None and _kitspine.claims_acceptance(row)


def _copy_claim(registry, id_col, rid, copy_after, copy_before):
    """Is row `rid`'s copy movement a (b) claim: the copy claims acceptance and
    the row entered it, or moved in an accepted cell or in `Status`; or the
    copy held it accepted and holds it no more."""
    now, was = copy_after.get(rid), copy_before.get(rid)
    if now is None:
        return _accepts(was)
    if not _accepts(now):
        return False
    if was is None or (now.get("Status") or "") != (was.get("Status") or ""):
        return True
    cells = acceptance_record.split_changed_cells(registry, id_col, was, now)
    return bool(cells["accepted"])


def held_claims(after, before, held):
    """`{(row id, registry, id column): "a" | "b"}`: every acceptance claim one
    side `after` makes against one side `before`, on a registry `held(registry)`
    holds. Each side maps `(registry, id column)` to `(live rows, copy rows)`.
    (a) is a live move into acceptance, a row born accepted included; (b) a copy
    movement `_copy_claim` reads as one. Example `-000` rows are skipped.

    Implements: SR-208, LLR-246
    """
    out = {}
    for key in set(after) | set(before):
        registry, id_col = key
        if not held(registry):
            continue
        live_a, copy_a = after.get(key, ({}, {}))
        live_b, copy_b = before.get(key, ({}, {}))
        for rid in set(live_a) | set(copy_a) | set(copy_b):
            if str(rid).endswith("-000"):
                continue
            if _accepts(live_a.get(rid)) and not _accepts(live_b.get(rid)):
                out[(rid, registry, id_col)] = "a"
            elif _copy_claim(registry, id_col, rid, copy_a, copy_b):
                out[(rid, registry, id_col)] = "b"
    return out


def _side(root, prefix):
    """`({(registry, id column): (live rows, copy rows)}, failures)` of every
    held tier in the tree `prefix`, each read from the first carrier the tree
    lists (an absent one is no rows); one `"<path> cannot be read"` or
    `"<path> does not parse"` failure per carrier that fails."""
    side, failures = {}, []
    for rel, col in HELD_TIERS:
        pair = []
        for under in ("", _RECORD):
            rows = {}
            reads = acceptance_record._tier_reads(root, prefix, rel, col, under)
            for path, found, failure in reads:
                if failure:
                    failures.append("{} {}".format(path, failure))
                rows = found or {}
                break
            pair.append(rows)
        side[(rel, col)] = tuple(pair)
    return side, failures


def _bound_clarity(root, rev, rid, digest):
    """True when an accepted amendment verdict committed in the tree `rev`
    (None: the index) rules row `rid` CLARITY and its binding records `digest`
    for it; False when none does; None when git cannot search the tree. The
    candidates are the bindings under `docs/reviews/` that name the row."""
    found = _kitgit.grep_files(root, rev, rid + "=", _REVIEWS)
    if found is None:
        return None
    for path in found:
        if not path.endswith(_kitsitting.REQUESTED_SUFFIX):
            continue
        verdict = path[: -len(_kitsitting.REQUESTED_SUFFIX)]
        part = (_kitsitting.recorded_at(root, rev, verdict) or {}).get("amendment")
        if not part or part[3].get(rid) != "CLARITY":
            continue
        identities, _why = _kitsitting.recorded_identities(root, rev, verdict)
        if identities and identities.get(rid) == digest:
            return True
    return False


def _excepted(root, head, key, after, befores):
    """`(True, None)` when the (b) claim `key` is a CLARITY re-acceptance
    bound to the row's text at `head`; `(False, None)` when it is not; and
    `(False, line)` when git cannot search for its verdict."""
    rid, registry, id_col = key
    live, copy = after[(registry, id_col)]
    row = live.get(rid)
    if not _accepts(row) or copy.get(rid) != row:
        return False, None
    for before in befores:
        was = before.get((registry, id_col), ({}, {}))[0].get(rid)
        if not _accepts(was) or (was.get("Status") or "") != row.get("Status"):
            return False, None
    digest = acceptance_record.accepted_text_digest(registry, id_col, row)
    bound = _bound_clarity(root, head, rid, digest)
    if bound is None:
        return False, "git cannot search {} for the verdict binding {}".format(
            _REVIEWS, rid
        )
    return bound, None


def _touched(root, bases, head):
    """`(touched, line)`: whether the tree `head` (None: the index) changes a
    held carrier against any of `bases`, or a line when git cannot list it."""
    side = [head] if head else ["--cached"]
    touched = False
    for base in bases:
        args = ["diff", "--name-only", "--no-renames", base, *side, "--"]
        names = _kitgit.git_paths(root, args + list(HELD_PATHS))
        if names is None:
            return False, "git cannot list what it changes against {}".format(base[:10])
        touched = touched or bool(names)
    return touched, None


def _claims_against(root, bases, head, dial):
    """`(claims, after, befores, lines)`: the held claims the tree `head`
    (None: the index) makes against EVERY base, its own side, each base's
    side, and the refusal lines for a list git cannot produce or a carrier of
    the head side that cannot be read or does not parse. A base side that
    fails reads as no rows, so every acceptance-claiming row of the head side
    counts as a claim."""
    touched, line = _touched(root, bases, head)
    if line or not touched:
        return {}, {}, [], [line] if line else []
    after, failures = _side(root, ":" if head is None else head + ":")
    if failures:
        return (
            {},
            after,
            [],
            [f + ", so its held acceptance claims are unknown" for f in failures],
        )
    claims, befores = _every_base(root, bases, after, dial)
    return claims, after, befores, []


def _every_base(root, bases, after, dial):
    """`(claims, befores)`: the held claims the side `after` makes against
    every base, kept only when made against each, and each base's side; a
    base side that fails reads as no rows."""
    held = functools.partial(registry_held, dial)
    claims, befores = None, []
    for base in bases:
        before, failed = _side(root, base + ":")
        before = {} if failed else before
        befores.append(before)
        found = held_claims(after, before, held)
        claims = (
            found if claims is None else {k: v for k, v in claims.items() if k in found}
        )
    return claims or {}, befores


def _claim_line(key, kind, dial):
    rid, registry, _id_col = key
    rung = _kitauthority.rung_for(registry) or "unmapped, so held"
    what = (
        "its Status moved into acceptance"
        if kind == "a"
        else "its acceptance record copy moved"
    )
    return "{} {} claims acceptance on a held rung ({}; operator_accepts_through = {}): {}".format(
        spine_carrier.stem(registry).rsplit("/", 1)[-1], rid, rung, dial, what
    )


def held_acceptance_lines(root, bases, head, dial):
    """THE LANE RULE over one tree: the refusal lines for every held acceptance
    claim the tree `head` (None: the index) makes against every tree of
    `bases`, judged under `dial`, each naming the tree, the row, its rung and
    the dial and carrying `HELD_REMEDY`, a (b) claim the one exception admits
    excepted; or one line per carrier that cannot be read or does not parse,
    naming it. `[]` when the tree touches no held carrier.

    Implements: SR-208, LLR-246
    """
    tree = "the index" if head is None else "commit " + head[:10]
    claims, after, befores, lines = _claims_against(root, bases, head, dial)
    for key, kind in sorted(claims.items()):
        excepted, line = (False, None)
        if kind == "b":
            excepted, line = _excepted(root, head, key, after, befores)
        if not excepted:
            lines.append(
                line or "{} - {}".format(_claim_line(key, kind, dial), HELD_REMEDY)
            )
    return ["{}: {}".format(tree, line) for line in lines]


def commit_held_acceptance_lines(root, rev):
    """The lane rule for one lane commit, the rider the merge slot's
    lane-commit walk runs: `held_acceptance_lines` against every parent of its
    commit object (`acceptance_record._commit_parents`, so an unreadable
    parent is a line), under the dial committed at HEAD, which is trunk at
    the slot and at a squash landing. A root commit is not judged.

    Implements: SR-208, LLR-246
    """
    parents, unread = acceptance_record._commit_parents(
        root, rev, "it makes a held acceptance claim"
    )
    if unread or not parents:
        return unread
    return held_acceptance_lines(
        root, parents, rev, _kitauthority.dial_at(root, "HEAD")
    )


def _spine_status_moves(root, base, head, registries):
    """Every `Status` move of the spine rows in `registries` between `base`
    and `head` (None: the index), in `staged_status_moves`' shape: the one
    spine status walk the history check and the marker arm share.

    Implements: SR-208, SR-210, LLR-246, LLR-249
    """
    moves = []
    for registry, _id_col, before, after, _csv in acceptance_record._spine_row_sides(
        root, base, head, registries
    ):
        for rid in sorted(set(before) | set(after)):
            was = ((before.get(rid) or {}).get("Status") or "").strip()
            now = ((after.get(rid) or {}).get("Status") or "").strip()
            if was != now:
                moves.append(
                    {"registry": registry, "id": rid, "before": was, "after": now}
                )
    return moves


def _named(paths):
    return None if paths is None else {str(p).replace("\\", "/").strip() for p in paths}


def _own_moves(root, bases, head, paths):
    """The status moves `head` makes against every base, off-spine and on the
    marker arm's spine tiers, narrowed to `paths` when given: each move of the
    first base whose row also moved against every other base."""
    named, own = _named(paths), None
    for base in bases:
        moves = staged_status_moves(root, base, head, paths)
        spine = _spine_status_moves(root, base, head, MARKED_SPINE)
        moves += [m for m in spine if named is None or m["registry"] in named]
        keys = {(m["registry"], m["id"]) for m in moves}
        own = (
            moves
            if own is None
            else [m for m in own if (m["registry"], m["id"]) in keys]
        )
    return own or []


def _commit_bases(root, base, head):
    """The trees the commit being judged is compared with: `base`, and, for
    the index against HEAD while a merge is in progress, MERGE_HEAD too."""
    if head is not None or base != "HEAD":
        return [base]
    merging = (_git(root, ["rev-parse", "-q", "--verify", "MERGE_HEAD"]) or "").strip()
    return ["HEAD"] + ([merging] if merging else [])


def marked_refusal(root, base, head, dial, paths=None):
    """THE NARROWED MARKER ARM: the refusal for a commit made under the loop
    marker outside a claimed lane (the caller tests both) that moves a held
    status or makes a held acceptance claim, or None. The tree `head` (None: the
    index, judged against HEAD and MERGE_HEAD during a merge) is judged
    against `base` under `dial`: every status move of the off-spine registries
    and of the need, requirement, design and test tiers whose rung the dial
    holds (`held_status_lines`), and every held copy claim (b) of
    `held_claims`, with no exception; a live move into acceptance is already a
    status move. `paths` narrows both to the registries a path-scoped commit
    takes.

    Implements: SR-208, LLR-246
    """
    bases = _commit_bases(root, base, head)
    lines = held_status_lines(dial, _own_moves(root, bases, head, paths))
    claims, _after, _befores, failures = _claims_against(root, bases, head, dial)
    named = _named(paths)
    for key, kind in sorted(claims.items()):
        carriers = acceptance_record._tier_carriers(key[1], key[2])
        if kind == "b" and (
            named is None or any(c in named or _RECORD + c in named for c in carriers)
        ):
            lines.append(_claim_line(key, kind, dial))
    lines += failures
    if not lines:
        return None
    return (
        "the loop may not change a status or claim an acceptance the acceptance "
        "level holds for an operator (operator_accepts_through = {}): {} - a held "
        "status moves only in a person's own reviewed commit, and a held "
        "acceptance lands from a lane only as a CLARITY re-acceptance bound to "
        "its judged text".format(dial, "; ".join(lines))
    )


# --- THE KEPT JUDGEMENTS: the history check's per-commit answers (WI-1112) -----
# The history check (`check_trajectory.loop_held_status_findings`) judges every
# loop commit the checked-out history reaches. A commit's judgement, the dial
# its own tree declares and the held lines of its moves against its first
# parent, depends only on that commit, that parent and the code that judges
# them, none of which a later run can change. So it is computed once and kept
# in ONE untracked file in the repository's common git directory, which every
# linked worktree shares (the operator's ruling, WI-1112 S3), keyed by the
# commit, its first parent and a digest of the judging code.
#
# THE FILE CARRIES NO AUTHORITY. The advisory never moves the exit code, and
# every state of the file reads as a fresh judgement would: absent, unreadable,
# corrupt or partly written, an entry under another digest or another first
# parent, a malformed entry, a write that fails or loses a race to another
# writer. A kept answer is read only under its exact key, and only for a
# commit the run's own history listing names, so a commit the history no
# longer reaches is never reported. A hand-edited file is outside the promise.
#
# A JUDGEMENT THAT MET A FAILED GIT READ IS NEVER KEPT. A read git could not
# answer reads today as an absent side (no move, or a spurious one); keeping
# that would make a transient fault permanent. So a judgement runs under the
# git layer's failed-read log, and is kept only when every failed read was an
# answer: a parent the commit does not have, or a path its tree does not hold.
# A tainted judgement is reported exactly as today and judged afresh next run.
#
# WHILE OBJECT REPLACEMENTS COULD APPLY, NOTHING IS KEPT (review round 1). A
# replacement ref or a grafts file changes what a judgement reads without
# changing its key, so a kept answer could hide what a fresh judgement would
# report. One check a run: a ref under the replace namespace (git's own
# `GIT_REPLACE_REF_BASE`, `refs/replace/` unset) or a grafts file (the common
# directory's `info/grafts`, or any `GIT_GRAFT_FILE`) turns the file off for
# the run, read and write, and every loop commit is judged afresh, as before
# the file existed. `GIT_NO_REPLACE_OBJECTS` disables the refs for git, so
# they are not looked for then; a grafts file still turns the file off. Each
# variable is read from this process's environment, the one every git read
# of the judgement inherits.
#
# THE DIGEST covers every kit module the judgement's import closure holds
# (`JUDGING_SOURCES`, a hand list a test derives the closure against and
# fails, naming the module, when one is missing), the kit version stamp and
# the file's own layout version. Line endings are normalized, so one code on
# two checkouts is one digest. Up to `HISTORY_CACHE_DIGESTS` digests are kept,
# newest last, so worktrees on two versions of the judging code do not evict
# each other on every run.
HISTORY_CACHE_NAME = "kit-held-status-cache.json"
HISTORY_CACHE_VERSION = 1
HISTORY_CACHE_DIGESTS = 4
POLICY_REL = "docs/process.toml"
KIT_VERSION_REL = "docs/kit-version"
JUDGING_SOURCES = (
    "acceptance_record.py",
    "held_status.py",
    "kitlib/__init__.py",
    "kitlib/authority.py",
    "kitlib/config.py",
    "kitlib/decisions.py",
    "kitlib/done_when.py",
    "kitlib/evidence.py",
    "kitlib/git.py",
    "kitlib/ladder.py",
    "kitlib/observation.py",
    "kitlib/registry.py",
    "kitlib/sitting.py",
    "kitlib/spine.py",
    "kitlib/stage.py",
    "kitlib/station.py",
    "kitlib/verdict.py",
    "record_rows.py",
    "spine_carrier.py",
)
_HERE = Path(__file__).resolve().parent


def commit_dial(root, rev):
    """The dial `rev`'s OWN policy file declares, read pure: a missing file, a
    missing dial or a legacy value is the most-held rung, and nothing prints -
    one line per visited commit would bury the report it rides.

    Implements: SR-210, LLR-249
    """
    text = _git(root, ["show", "{}:{}".format(rev, POLICY_REL)])
    try:
        policy = tomllib.loads(text) if text else {}
    except tomllib.TOMLDecodeError:
        policy = {}
    return _kitauthority.dial_from_config(policy)


def loop_commit_judgement(root, rev):
    """`(dial, held lines)` of one loop commit: the dial its own tree declares,
    and `held_status_lines` of its moves against its first parent.

    Implements: SR-210, LLR-249
    """
    dial = commit_dial(root, rev)
    return dial, held_status_lines(dial, committed_status_moves(root, rev))


def history_cache_path(root):
    """The kept judgements' file in the common git directory of `root`, or
    None when git cannot name that directory (off git: nothing is kept)."""
    common = (_git(root, ["rev-parse", "--git-common-dir"]) or "").strip()
    if not common:
        return None
    return (Path(root) / common).resolve() / HISTORY_CACHE_NAME


def _framed(label, data):
    data = data.replace(b"\r\n", b"\n")
    return "{}\0{}\0".format(label, len(data)).encode("utf-8") + data


def judging_digest(root, scripts=_HERE):
    """The digest of the code that judges a loop commit: every module of
    `JUDGING_SOURCES` under `scripts`, the kit version stamp under `root`
    (or its absence) and the file's layout version; None when a source cannot
    be read, so nothing is read or kept."""
    digest = hashlib.sha256("version={}\n".format(HISTORY_CACHE_VERSION).encode())
    stamp = Path(root) / KIT_VERSION_REL
    try:
        for rel in sorted(JUDGING_SOURCES):
            digest.update(_framed(rel, (Path(scripts) / rel).read_bytes()))
        kit = stamp.read_bytes() if stamp.is_file() else b"(absent)"
    except OSError:
        return None
    digest.update(_framed(KIT_VERSION_REL, kit))
    return "sha256:" + digest.hexdigest()


def _cache_digests(path):
    """The file's `{digest: {key: entry}}` table, or `{}` for every state that
    is not a readable file of this layout."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
        return {}
    if not isinstance(data, dict) or data.get("version") != HISTORY_CACHE_VERSION:
        return {}
    digests = data.get("digests")
    return digests if isinstance(digests, dict) else {}


def _kept_entry(value):
    """`(dial, held lines)` of one well-formed entry, else None."""
    if not isinstance(value, dict):
        return None
    dial, held = value.get("dial"), value.get("held")
    if not isinstance(dial, str) or not isinstance(held, list):
        return None
    if not all(isinstance(line, str) for line in held):
        return None
    return dial, list(held)


def _kept(digests, digest):
    """`{key: (dial, held lines)}` of the well-formed entries under `digest`."""
    bucket = digests.get(digest)
    if not isinstance(bucket, dict):
        return {}
    found = {key: _kept_entry(value) for key, value in bucket.items()}
    return {key: entry for key, entry in found.items() if entry is not None}


def _replace(tmp, path):
    """Move `tmp` over `path` atomically, retrying a replace the platform
    refuses for a moment (a reader holding the file on Windows)."""
    for attempt in range(3):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if attempt == 2:
                raise
            time.sleep(0.02 * (attempt + 1))


def _keep(path, digest, fresh):
    """Merge `fresh` (`{key: (dial, held lines)}`) under `digest` into the file
    as it is NOW, through a unique temporary file in its directory and an
    atomic replace, the newest `HISTORY_CACHE_DIGESTS` digests kept. Never
    raises and leaves no temporary file: a write that fails keeps nothing,
    and a write that loses a race costs the other writer a judgement."""
    tmp = None
    try:
        digests = _cache_digests(path)
        bucket = {
            key: {"dial": dial, "held": held}
            for key, (dial, held) in _kept(digests, digest).items()
        }
        bucket.update(
            {key: {"dial": dial, "held": held} for key, (dial, held) in fresh.items()}
        )
        digests.pop(digest, None)
        digests[digest] = bucket
        kept = dict(list(digests.items())[-HISTORY_CACHE_DIGESTS:])
        text = json.dumps(
            {"version": HISTORY_CACHE_VERSION, "digests": kept}, separators=(",", ":")
        )
        handle, tmp = tempfile.mkstemp(
            prefix="." + path.name + ".", suffix=".tmp", dir=path.parent
        )
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as out:
            out.write(text)
        _replace(tmp, path)
        tmp = None
    except (OSError, ValueError):
        pass
    finally:
        if tmp is not None:
            try:
                os.unlink(tmp)
            except OSError:
                pass


def _answered(root, args, parent):
    """Is a failed git read of a judgement an ANSWER rather than a failure: the
    first-parent read of a commit with none (`parent` empty), or a blob read
    of a path the named tree does not list?"""
    if args[:3] == ["rev-parse", "--verify", "--quiet"] and args[-1].endswith("^1"):
        return not parent
    if len(args) == 2 and args[0] == "show" and ":" in args[1]:
        rev, _colon, path = args[1].partition(":")
        listed = (
            _git(root, ["ls-tree", "--name-only", rev, "--", path]) if rev else None
        )
        return listed is not None and not listed.strip()
    return False


def _judged(root, rev, parent):
    """`((dial, held lines), clean)`: the commit judged afresh, and whether
    every git read the judgement made was answered."""
    with _kitgit.failed_reads() as failed:
        judged = loop_commit_judgement(root, rev)
    return judged, all(_answered(root, args, parent) for args in failed)


def _replacements_could_apply(root, common):
    """Could an object replacement apply to the git reads of `root`, whose
    common git directory is `common`: a grafts file, or, unless git is told
    to ignore them, a ref under the replace namespace (also when git cannot
    list it)?"""
    if os.environ.get("GIT_GRAFT_FILE") is not None:
        return True
    if (common / "info" / "grafts").exists():
        return True
    if os.environ.get("GIT_NO_REPLACE_OBJECTS") is not None:
        return False
    base = os.environ.get("GIT_REPLACE_REF_BASE") or "refs/replace/"
    listed = _git(root, ["for-each-ref", "--count=1", "--format=%(refname)", base])
    return listed is None or bool(listed.strip())


def kept_loop_judgements(root, commits):
    """`[(dial, held lines)]`, one per `(commit, first parent)` of `commits`
    (`""` for none), in order: each read from the kept judgements under its
    exact commit, first parent and judging digest, else judged afresh
    (`loop_commit_judgement`) and, when every read it made was answered,
    kept. Every state of the file answers as a fresh judgement would, and
    while an object replacement could apply nothing is read or kept.

    Implements: SR-210, LLR-249
    """
    if not commits:
        return []
    path = history_cache_path(root)
    if path is not None and _replacements_could_apply(root, path.parent):
        path = None
    digest = judging_digest(root) if path is not None else None
    kept = _kept(_cache_digests(path), digest) if digest else {}
    fresh, out = {}, []
    for rev, parent in commits:
        key = "{}:{}".format(rev, parent)
        judged = kept.get(key)
        if judged is None:
            judged, clean = _judged(root, rev, parent)
            if clean:
                fresh[key] = judged
        out.append(judged)
    if fresh and digest:
        _keep(path, digest, fresh)
    return out
