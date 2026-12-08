#!/usr/bin/env python3
"""A WORK ITEM'S COMPONENT CONTEXT, derived from the rows (WI-1029, variant
F's ninth row; the review-churn plan's pointer rules, "Derived, never
authored").

A work item carries no interface cell. Which parts of the system its work
touches is already held by the rows and the code: its requirements lead down
the requirement tree to their design rows, each requirement and design row
reaches the interfaces it constrains or is observed at (a test case verifying
it names the interface), each interface has an owner, each component its
ancestors through its parent cells, and each file declares its component in
its header. This module derives that context at each render, so it cannot
drift from the architecture it reads:

    the derivation    `component_context(rows, srs, tokens, forms, declared)`:
                      pure, over the five tiers' rows (`SpineRows`), the work
                      item's cited requirements or, when it cites none, the
                      interface identifiers its specification's context and
                      done-when sections cite (`kitlib.registry.
                      spec_interface_tokens`), each interface's form and home
                      (`{IF id: Contract}`) and each file's component
                      declaration (`{path: CMP id}`); it answers a
                      `ComponentContext`
    the ancestry      `component_ancestors(cid, cmps, unknown)`: a component's
                      parent chain, nearest first, each once

It reads the requirement tree, the interface reach and the placement relation
through the kernel's one home of each (`kitlib.spine.llrs_under`,
`interface_reach`, `llr_placement`, `unplaced_llrs`), so the context and the
checks cannot disagree about which rows sit where.

Stdlib only, Python 3.11+, Windows/POSIX.

Component: CMP-008
"""

import sys
from collections import namedtuple
from pathlib import Path

try:
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from kitlib import spine as _kitspine

# The five tiers' row lists, as the carrier reads them (example rows may be
# present; nothing here reads them).
SpineRows = namedtuple("SpineRows", "srs llrs tcs ifs cmps")
# One reached interface: its channel, its form and the file it was read from
# (None: its row), and every row constraining it or observed at it.
ContextInterface = namedtuple("ContextInterface", "id channel form home rows")
# One reached component: its name, its ancestors nearest first, how many of the
# work item's requirements it holds, its reached interfaces in id order and the
# files whose headers declare it.
ContextComponent = namedtuple(
    "ContextComponent", "id name ancestors held interfaces files"
)
# The whole context: the live identifiers it was derived from, the components
# in their order, the unplaced requirements and the unknown identifiers.
ComponentContext = namedtuple("ComponentContext", "cited components unplaced unknown")

_refs = _kitspine.refs


def _rid(row, col):
    return str(row.get(col) or "").strip()


def _live(rows, col):
    """`{id: row}` over `rows`, example rows and rows with no id left out."""
    out = {}
    for row in rows:
        rid = _rid(row, col)
        if rid and not _kitspine.is_example(rid):
            out.setdefault(rid, row)
    return out


def component_ancestors(cid, cmps, unknown):
    """`cid`'s ancestors up its parent cells, nearest first, each once, never
    `cid` itself, so a cycle stops at its first repeat; a parent naming no row
    of `cmps` is appended to `unknown` and followed no further.

    Implements: SR-254, LLR-635
    """
    out, frontier = [], _refs((cmps.get(cid) or {}).get("PartOf"))
    while frontier:
        step = []
        for pid in frontier:
            if pid == cid or pid in out or pid in unknown:
                continue
            if pid not in cmps:
                unknown.append(pid)
                continue
            out.append(pid)
            step += _refs(cmps[pid].get("PartOf"))
        frontier = step
    return out


def _requirements(rows, srs, ifs, unknown):
    """`(cited, below)`: the cited requirement ids naming a live row, in order
    and each once, and the design rows below them in the requirement tree.
    A cited id naming no row, and each interface a cited requirement's or a
    design row's constrains cell names with no row, joins `unknown`."""
    live = _live(rows.srs, "SR-ID")
    named = list(dict.fromkeys(s.strip() for s in srs if s.strip()))
    cited = [s for s in named if s in live]
    unknown += [s for s in named if s not in live]
    below = _kitspine.llrs_under(cited, rows.llrs)
    for row in [live[s] for s in cited] + below:
        unknown += [i for i in _refs(row.get("Constrains")) if i not in ifs]
    return cited, below


def _owned(wanted, ifs, cmps, unknown):
    """`{CMP id: [IF ids]}`: each reached interface under its owner, in id
    order. An external party's interface reaches no component; an owner
    naming no row joins `unknown` and its interface reaches nothing."""
    out = {}
    for iid in sorted(wanted, key=_kitspine.id_number):
        owner = _kitspine.seam_owner(ifs[iid])
        if not owner.startswith("CMP-"):
            continue
        if owner not in cmps:
            unknown.append(owner)
            continue
        out.setdefault(owner, []).append(iid)
    return out


def _entry(cid, iids, cmps, ctx):
    """One reached component's `ContextComponent`."""
    reach, forms, mine = ctx["reach"], ctx["forms"], ctx["mine"]
    held = {r for iid in iids for r in reach[iid][0]} & mine
    interfaces = [
        ContextInterface(
            iid,
            _rid(ctx["ifs"][iid], "Channel"),
            getattr(forms.get(iid), "form", None),
            getattr(forms.get(iid), "home", None),
            list(reach[iid][0]),
        )
        for iid in iids
    ]
    return ContextComponent(
        cid,
        _rid(cmps.get(cid) or {}, "Name"),
        component_ancestors(cid, cmps, ctx["unknown"]),
        len(held),
        interfaces,
        ctx["files"].get(cid, []),
    )


def _unplaced(rows, cited, below, reach, ifs):
    """The cited requirements reaching no interface a component owns, neither
    themselves nor through a design row below them, in cited order; then the
    design rows below them the placement relation places nowhere."""
    placement = _kitspine.llr_placement(rows.tcs, rows.ifs, rows.llrs)
    loose = set(_kitspine.unplaced_llrs(below, placement))
    tree = _kitspine.llr_tree(rows.llrs).below
    placed = {
        rid
        for iid, (found, _cases) in reach.items()
        if _kitspine.seam_owner(ifs.get(iid) or {}).startswith("CMP-")
        for rid in found
    }
    srs = [
        s
        for s in cited
        if s not in placed and all(lid in loose for lid in tree.get(s, ()))
    ]
    return srs + [_rid(r, "LLR-ID") for r in below if _rid(r, "LLR-ID") in loose]


def component_context(rows, srs=(), tokens=(), forms=None, declared=None):
    """THE DERIVATION: the `ComponentContext` of a work item citing the
    requirements `srs`, or, when it cites none, the interface identifiers
    `tokens` its specification cites (read only then).

    Requirement mode reaches each live interface a cited requirement naming a
    live row, or a design row below one in the requirement tree, constrains or
    is observed at; token mode reaches each token naming a live interface. A
    reached interface's owner is reached when it names a live component; an
    external party's interface reaches no component. Each component carries
    its name, its ancestors, each reached interface it owns in id order with
    its channel, its form and home from `forms` (`{IF id: Contract}`) and
    every row constraining it or observed at it, how many of the work item's
    requirements it holds and the sorted files `declared` (`{path: CMP id}`)
    maps to it. The components come most-held first, then by more reached
    interfaces, then by component number. Example rows are not read.

    Implements: SR-254, LLR-635, LLR-636, LLR-637

    Contract:
      Inputs:  rows: SpineRows; srs: the cited requirement ids; tokens: the
               specification's interface identifiers; forms: {IF id:
               Contract}; declared: {repository path: CMP id}
      Outputs: ComponentContext — cited, components, unplaced, unknown
    """
    ifs, cmps = _live(rows.ifs, "IF-ID"), _live(rows.cmps, "CMP-ID")
    reach = _kitspine.interface_reach(rows.ifs, rows.srs, rows.llrs, rows.tcs)
    unknown, reqs, below = [], [], []
    if srs:
        reqs, below = _requirements(rows, srs, ifs, unknown)
        cited, mine = reqs, set(reqs) | {_rid(r, "LLR-ID") for r in below}
        wanted = [i for i in reach if mine & set(reach[i][0])]
    else:
        named = list(dict.fromkeys(tokens))
        unknown += [t for t in named if t not in ifs]
        cited, mine = [t for t in named if t in ifs], set()
        wanted = list(cited)
    files = {}
    for path, cid in sorted((declared or {}).items()):
        files.setdefault(cid, []).append(path)
    ctx = dict(
        reach=reach, forms=forms or {}, ifs=ifs, mine=mine, files=files, unknown=unknown
    )
    owned = _owned(wanted, ifs, cmps, unknown)
    entries = [_entry(c, owned[c], cmps, ctx) for c in sorted(owned, key=_order_key)]
    entries.sort(key=lambda c: (-c.held, -len(c.interfaces), _order_key(c.id)))
    return ComponentContext(
        cited,
        entries,
        _unplaced(rows, reqs, below, reach, ifs),
        list(dict.fromkeys(unknown)),
    )


def _order_key(cid):
    """A component id's place by its number (`CMP-9` before `CMP-10`)."""
    return (_kitspine.id_number(cid), cid)
