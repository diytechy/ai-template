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
    the block         `component_context_block(root, wi, srs, spec_text)`: the
                      gatherer reads the working tree's rows (the carrier),
                      forms (the effective-contract reader) and header
                      declarations (the header census), derives, and renders
                      through `render_block`, within `COMPONENT_CONTEXT_BOUND`
                      characters; an input it cannot read makes the block one
                      line naming it, which alone refuses no brief

It reads the requirement tree, the interface reach and the placement relation
through the kernel's one home of each (`kitlib.spine.llrs_under`,
`interface_reach`, `llr_placement`, `unplaced_llrs`), so the context and the
checks cannot disagree about which rows sit where. The block states facts and
tells its reader to do nothing; it carries rows, component headers and
contract bodies already in the repository, and nothing else.

Stdlib only, Python 3.11+, Windows/POSIX.

Component: CMP-008
Requests: IF-110, IF-316, IF-337
"""

import sys
from collections import namedtuple
from pathlib import Path

try:
    import arch_inputs
    import contract_home
    import spine_carrier
    from kitlib import registry as _kitregistry
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import arch_inputs
    import contract_home
    import spine_carrier
    from kitlib import registry as _kitregistry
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


def _unplaced(rows, cited, below, reach, ifs, cmps):
    """The cited requirements reaching no interface a live component owns,
    neither themselves nor through a design row below them, in cited order;
    then the design rows below them the placement relation places at no live
    component. The kernel's placement is the base, its placements at an owner
    naming no component row dropped (that owner is listed unknown), so the
    count differs from the strict check's only where an owner has no row."""
    placement = _kitspine.llr_placement(rows.tcs, rows.ifs, rows.llrs)
    live = {lid: [c for c in found if c in cmps] for lid, found in placement.items()}
    loose = set(_kitspine.unplaced_llrs(below, {k: v for k, v in live.items() if v}))
    tree = _kitspine.llr_tree(rows.llrs).below
    placed = {
        rid
        for iid, (found, _cases) in reach.items()
        if _kitspine.seam_owner(ifs.get(iid) or {}) in cmps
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
        _unplaced(rows, reqs, below, reach, ifs, cmps),
        list(dict.fromkeys(unknown)),
    )


def _order_key(cid):
    """A component id's place by its number (`CMP-9` before `CMP-10`)."""
    return (_kitspine.id_number(cid), cid)


# --- the block: the gatherer and its renderers (LLR-638, LLR-639) -------------

# The block's own bound, in characters (`len`, line feeds counted). No other
# part of a brief carrying it is cut.
COMPONENT_CONTEXT_BOUND = 12000
# The room kept for the one closing line when the composed block still passes
# the bound and its lines are cut; counted inside the bound.
_CLOSING_ROOM = 160
# How many identifiers one unplaced or unknown line carries.
_IDS_A_LINE = 10
UNPLACED_LABEL = "Unplaced (no placement interface)"
UNKNOWN_LABEL = "Unknown (no live row)"
# The opening line of a work item whose context was derived from nothing: no
# identifier it cites names a live requirement or interface row.
_CITES_NEITHER = (
    "{} cites no live requirement and no live interface, so it has no "
    "component context."
)
# The five tiers the derivation reads, in `SpineRows` order.
_REGISTRIES = (
    ("docs/requirements/system-requirements.toml", "SR-ID"),
    (arch_inputs.LLR_CSV, "LLR-ID"),
    (arch_inputs.TC_CSV, "TC-ID"),
    (arch_inputs.IF_CSV, "IF-ID"),
    (arch_inputs.CMP_CSV, "CMP-ID"),
)


def _opening(wi, ctx, by_requirements):
    """The block's first line: what it was derived from, saying, with no
    component reached, that they reach none; or, derived from nothing, that
    the work item cites no live requirement and no live interface."""
    if not ctx.components and not ctx.cited:
        return _CITES_NEITHER.format(wi)
    source = (
        "its requirements"
        if by_requirements
        else "the interfaces its specification cites"
    )
    head = "Component context of {}, derived from {} {}:".format(
        wi, source, ", ".join(ctx.cited)
    )
    return head if ctx.components else head + " they reach no component."


def _interface_lines(i):
    """One reached interface: its line, then its form's lines below it."""
    where = "no form" if i.form is None else "form read from " + (i.home or "its row")
    head = "  {} ({}), {}; constrained or observed by: {}".format(
        i.id, i.channel or "no channel", where, ", ".join(i.rows) or "no row"
    )
    return [head] + ["    " + line for line in (i.form or "").split("\n") if line]


def _whole(c, by_requirements):
    """A component's whole entry, as lines."""
    held = (
        "holds {} of the work item's requirements".format(c.held)
        if by_requirements
        else "owns {} of the cited interfaces".format(len(c.interfaces))
    )
    ancestry = (
        "ancestors, nearest first: " + ", ".join(c.ancestors)
        if c.ancestors
        else "ancestors: none"
    )
    lines = ["{} {}: {}; {}".format(c.id, c.name, held, ancestry)]
    for i in c.interfaces:
        lines += _interface_lines(i)
    files = ", ".join(c.files) or "none"
    return lines + ["  Files ({}): {}".format(len(c.files), files)]


def _summary(c):
    """A component's one line past the bound: its id, its name and its counts
    of reached interfaces and files."""
    return "{} {}: summarized past the bound; reached interfaces: {}; files: {}".format(
        c.id, c.name, len(c.interfaces), len(c.files)
    )


def _id_lines(label, ids):
    """`ids` under `label`, `_IDS_A_LINE` to a line, each line repeating it."""
    return [
        "{}: {}".format(label, ", ".join(ids[n : n + _IDS_A_LINE]))
        for n in range(0, len(ids), _IDS_A_LINE)
    ]


def _span(lines):
    """The characters `lines` take in the block, a line feed after each."""
    return sum(len(line) + 1 for line in lines)


def _bounded(lines, bound):
    """`lines` joined; when that passes `bound`, its lines kept in order while
    they and one closing line fit, the closing line counting the lines left
    out. A block within the bound is never cut."""
    text = "\n".join(lines)
    if len(text) <= bound:
        return text
    kept, used = [], 0
    for line in lines:
        if used + len(line) + 1 + _CLOSING_ROOM > bound:
            break
        kept.append(line)
        used += len(line) + 1
    closing = "({} of the block's lines left out past the {:,}-character bound)".format(
        len(lines) - len(kept), bound
    )
    return "\n".join(kept + [closing])


def render_block(wi, ctx, by_requirements, bound=COMPONENT_CONTEXT_BOUND):
    """The component-context block of `wi` over its `ComponentContext`, at
    most `bound` characters: the opening line, the components in the
    derivation's order, each whole while the block with every later component
    on one line and the two lists after them stays within the bound, and from
    the first that would pass it every component on its one line; then the
    unplaced and unknown lists. Plain facts, telling the reader to do nothing.

    Implements: SR-254, LLR-638
    """
    tail = _id_lines(UNPLACED_LABEL, ctx.unplaced) + _id_lines(
        UNKNOWN_LABEL, ctx.unknown
    )
    lines = [_opening(wi, ctx, by_requirements)]
    summaries = [_summary(c) for c in ctx.components]
    used, later = _span(lines), _span(summaries) + _span(tail)
    for n, c in enumerate(ctx.components):
        whole = _whole(c, by_requirements)
        later -= len(summaries[n]) + 1
        if used + _span(whole) + later - 1 <= bound:
            lines += whole
            used += _span(whole)
            continue
        lines += summaries[n:]
        break
    return _bounded(lines + tail, bound)


class _Unread(Exception):
    """An input of the block could not be read; the text names it."""


def _one_line(root, exc):
    """`exc`'s text on one line, the repository root taken off its paths."""
    text = " ".join(str(exc).split()) or type(exc).__name__
    for prefix in {str(Path(root)), str(Path(root).resolve())}:
        text = text.replace(prefix + "\\", "").replace(prefix + "/", "")
    return text


def _step(root, what, fn, *args):
    """`fn(*args)`, or `_Unread` naming `what` and the cause: a carrier that
    refuses a registry exits, so an exit is caught beside an exception."""
    try:
        return fn(*args)
    except (Exception, SystemExit) as exc:
        raise _Unread(
            "{} could not be read ({})".format(what, _one_line(root, exc))
        ) from exc


def _gather(root):
    """`(rows, forms, declared)` from the working tree `root`: the five tiers'
    rows through the carrier, each interface's form and home through the
    effective-contract reader, and each file's component declaration through
    the header census. An absent registry reads as no rows."""
    root = Path(root)
    rows = SpineRows(
        *(
            _step(root, rel, spine_carrier.load, root / rel, col)
            for rel, col in _REGISTRIES
        )
    )
    forms = _step(root, "the contract bodies", contract_home.effective_contracts, root)
    headers = _step(root, "the component headers", arch_inputs.component_headers, root)
    return rows, forms, headers[0]


def component_context_block(root, wi, srs=(), spec_text=None):
    """THE BLOCK a brief carries: the component context of `wi` in the
    working tree `root`, derived from its cited requirements `srs`, or, when
    it cites none, from the interface identifiers its spec text `spec_text`
    cites, rendered within `COMPONENT_CONTEXT_BOUND` characters. When a
    registry, the contract bodies or the component headers cannot be read,
    the block is one line naming what could not be read: it informs and
    authorizes nothing, so it alone stops no brief from rendering (the
    worker and single-plan briefs render; the dual-plan planner's round
    refuses an unreadable requirement or interface registry on its own).

    Implements: SR-254, LLR-638, LLR-639

    Contract:
      Inputs:  root: a repository root; wi: the work item's id; srs: its
               cited requirement ids; spec_text: its spec's text, or None
      Outputs: str — the block, no trailing line feed
    """
    srs = [s for s in srs if s]
    try:
        rows, forms, declared = _gather(root)
    except _Unread as exc:
        return "The component context of {} could not be derived: {}.".format(wi, exc)
    tokens = () if srs else _kitregistry.spec_interface_tokens(spec_text or "")
    ctx = component_context(rows, srs, tokens, forms, declared)
    return render_block(wi, ctx, bool(srs))
