#!/usr/bin/env python3
"""WHO CONSUMES OR REQUESTS AN INTERFACE: the role tags in code (WI-1026,
variant F's sixth row; the review-churn plan's pointer rules, revisions 35
and 36).

An interface row's owner stays authored. Each LOCAL endpoint on its consumers
or requestors side, a component id other than the owner's, is authored on the
row until a file whose `Component:` header declares that component cites the
interface with a role tag in the same header, a line reading `Consumes:` or
`Requests:` and a comma-separated list of interface ids
(`gen_arch_map.role_tag_declarations`). From then on that endpoint is
generated from the tags, each endpoint on its own. An `external:` endpoint,
one naming the owner's own component, and the owner stay authored. This
module is the one home of that rule:

    the reader        `role_tags(root)`: the scan surface's tags, malformed
                      tag lines and valid component declarations;
                      `effective_sides(row, cited)`: each endpoint of a row's
                      two sides with the files that generate it, none for an
                      authored one
    the findings      `role_findings(root, rows)`: the five faults a tag can
                      carry, strict, and one warning per local endpoint no
                      file has taken yet
    the hand-over     `judge_roles(base, head)` over two `RoleTree`s
                      (`role_tree` reads one from a git tree's texts), whose
                      lines (`role_line`) ride the contract hand-over's commit
                      step and merge-slot rider (`contract_home._judged`)

No command rewrites a side from the tags: the row is checked against them, and
an authored edit that drops a generated endpoint is refused (the coordinator's
answer D2). Under the process settings' interfaces-check opt-out, with no scan
surface, or with no interface registry, nothing here is judged; the
cross-component rule reads the same tags for its cover at the importing file
(`arch_seams`).

Component: CMP-006
"""

import sys
from collections import namedtuple
from pathlib import Path, PurePosixPath

try:
    import spine_carrier
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import spine_carrier
    from kitlib import spine as _kitspine

import arch_interfaces
import gen_arch_map
from arch_inputs import (
    CMP_ID_RE,
    IF_CSV,
    _component_scope,
    component_headers,
    read_interfaces_check_enabled,
)

ROLES = ("consumers", "requestors")
KEYWORD = {"consumers": "Consumes", "requestors": "Requests"}
EXTERNAL = "external:"

# The surface's tags: `tags` {path: {role: frozenset of IF ids}} for each file
# citing at least one, `problems` [(path, line)] for each malformed tag line,
# `components` {path: CMP id} for each valid live declaration.
RoleScan = namedtuple("RoleScan", "tags problems components")
# One endpoint of a row's side: `files` the citing files (empty: authored on
# the row), `named` whether the row's side names it.
Endpoint = namedtuple("Endpoint", "component files named")
# One tree's side of the hand-over: `rows` {IF id: row}, `cited` the
# `endpoints` of its tags, `components` {path: CMP id or None} for each file on
# its scan surface.
RoleTree = namedtuple("RoleTree", "rows cited components")


def role_tags(root):
    """THE SURFACE READER: a `RoleScan` over the declared scan surface (each
    file under the source root of a type with a `Component:` carrier and each
    declared header file), or None where there is none (files mode, an absent
    source root).

    Implements: SR-159, LLR-585
    """
    root = Path(root)
    if arch_interfaces._no_surface_reason(root):
        return None
    tags, problems = {}, []
    for rel, path in sorted(_component_scope(root)[0].items()):
        found, bad = gen_arch_map.file_role_tags(path)
        problems.extend((rel, line) for line in bad)
        if any(found.values()):
            tags[rel] = found
    return RoleScan(tags, problems, component_headers(root)[0])


def endpoints(tags, components):
    """`{(IF id, role, CMP id): (path, ...)}`: the files citing each endpoint,
    a file counting only under the component its valid declaration names.

    Implements: SR-157, LLR-587
    """
    out = {}
    for rel, found in sorted(tags.items()):
        cid = components.get(rel)
        for role in ROLES if cid else ():
            for iid in sorted(found[role]):
                out.setdefault((iid, role, cid), []).append(rel)
    return {key: tuple(rels) for key, rels in out.items()}


def _side(row, role):
    """The endpoints a row's `role` side names, in cell order."""
    cell = row.get("Consumers" if role == "consumers" else "Requestors")
    return _kitspine.seam_endpoints(cell)


def _local(endpoint, owner):
    """Whether an endpoint can be generated from a tag: a component id other
    than the owner's."""
    return not endpoint.startswith(EXTERNAL) and endpoint != owner


def effective_sides(row, cited):
    """THE EFFECTIVE SIDES of one interface row: `{role: [Endpoint]}`, each
    endpoint the side names, then each one tags cite that it does not. A named
    local endpoint some file cites is generated from those files; an untaken
    local one, an `external:` one and one naming the owner's component are
    authored (no files).

    Implements: SR-157, LLR-587
    """
    iid, owner = (row.get("IF-ID") or "").strip(), _kitspine.seam_owner(row)
    out = {}
    for role in ROLES:
        named = _side(row, role)
        eps = [
            Endpoint(e, cited.get((iid, role, e), ()) if _local(e, owner) else (), True)
            for e in named
        ]
        eps += [
            Endpoint(cid, files, False)
            for (i, r, cid), files in sorted(cited.items())
            if i == iid and r == role and _local(cid, owner) and cid not in named
        ]
        out[role] = eps
    return out


# --- the findings (LLR-586, LLR-588) -------------------------------------------


def _live_rows(rows):
    return {
        (r.get("IF-ID") or "").strip(): r
        for r in rows
        if not _kitspine.is_example((r.get("IF-ID") or "").strip())
    }


def _file_findings(rel, found, cid, live):
    """The faults one file's parsed tags carry, `cid` its valid component."""
    if cid is None:
        ids = ", ".join(sorted(found["consumers"] | found["requestors"]))
        return [
            "{}: cites {} with role tags but declares no valid component; a file "
            "taking an interface declares `Component: CMP-NNN` in its header".format(
                rel, ids
            )
        ]
    out = []
    for role in ROLES:
        tag = "{} {} ({})".format(rel, KEYWORD[role], cid)
        for iid in sorted(found[role]):
            row = live.get(iid)
            if row is None:
                out.append("{}: {} names no live row of {}".format(tag, iid, IF_CSV))
            elif _kitspine.seam_owner(row) == cid:
                out.append(
                    "{}: {} is owned by {}, the file's own component; a file "
                    "does not role-cite an interface its component owns".format(
                        tag, iid, cid
                    )
                )
            elif cid not in _side(row, role):
                out.append(
                    "{}: {}'s {} do not name {}; add it to the row's {} first, or "
                    "drop the tag".format(tag, iid, role, cid, role)
                )
    return out


def role_findings(root, rows=None):
    """`(findings, warnings)` over the working tree. The findings are the five
    faults a role tag can carry, each naming its file: a tag line that does
    not parse; tags in a file with no valid live component; a tag naming no
    live row (an example id included); a tag citing an interface the file's
    own component owns; and a tag whose row's matching side does not name the
    file's component. The warnings name each local endpoint of a live row no
    file has taken yet. `rows` are the interface rows in hand, the registry's
    by default. With no tree (`root` None), under the interfaces-check
    opt-out, with no scan surface or with no interface registry, both are
    empty.

    Implements: SR-157, LLR-586, SR-159, LLR-588
    """
    if root is None or not read_interfaces_check_enabled(Path(root)):
        return [], []
    root = Path(root)
    if spine_carrier.resolve(root / IF_CSV) is None:
        return [], []
    scan = role_tags(root)
    if scan is None:
        return [], []
    if rows is None:
        rows = spine_carrier.load(root / IF_CSV, "IF-ID")
    live = _live_rows(rows)
    findings = [
        "{}: `{}` is not a role tag; a role tag reads `Consumes: IF-NNN[, "
        "IF-NNN ...]` or `Requests: IF-NNN[, IF-NNN ...]`".format(rel, line)
        for rel, line in scan.problems
    ]
    for rel, found in sorted(scan.tags.items()):
        findings += _file_findings(rel, found, scan.components.get(rel), live)
    cited = endpoints(scan.tags, scan.components)
    warnings = [
        "IF {} {} names {}, which no file of {} has taken with a `{}` tag yet; "
        "it stays authored on the row until one does".format(
            iid, role, ep.component, ep.component, KEYWORD[role]
        )
        for iid, row in sorted(live.items())
        for role, eps in effective_sides(row, cited).items()
        for ep in eps
        if ep.named and not ep.files and _local(ep.component, _kitspine.seam_owner(row))
    ]
    return findings, warnings


# --- the hand-over over two trees (LLR-587) -------------------------------------


def role_tree(rows, cmp_ids, texts):
    """A `RoleTree` from one git tree: its interface rows `{IF id: row}`, its
    live component ids (None: a registry that could not be read, where every
    exact declaration counts), and `{path: text}` for each file on its scan
    surface, each file's component and tags read through the carrier its type
    uses.

    Implements: SR-157, LLR-587
    """
    tags, components = {}, {}
    for path, text in texts.items():
        suffix = PurePosixPath(path).suffix
        cid, _problem = gen_arch_map.text_component(text, suffix)
        components[path] = cid if cmp_ids is None or cid in cmp_ids else None
        found, _bad = gen_arch_map.text_role_tags(text, suffix)
        if any(found.values()):
            tags[path] = found
    return RoleTree(rows, endpoints(tags, components), components)


def live_component_ids(rows):
    """The live component ids among a component registry's `{id: row}`."""
    return {cid for cid in rows if CMP_ID_RE.match(cid) and not cid.endswith("-000")}


def _by_interface(cited):
    out = {}
    for (iid, role, cid), files in cited.items():
        out.setdefault(iid, {})[(role, cid)] = files
    return out


def _state(named0, cites0, named1, cites1):
    """The refused state of one endpoint over (parent, commit), or None."""
    if named1 and not cites1 and named0 and cites0:
        return "role-lost-citation"
    if cites1 and not named1:
        return "role-stale" if named0 and cites0 else "role-unnamed"
    return None


def judge_roles(base, head):
    """`[(IF id, role, CMP id, state, files)]` for each local endpoint, of an
    interface whose row or citing files differ between the two trees, whose
    transition is refused: a generated endpoint's last citation lost while the
    commit's row still names it (`role-lost-citation`, `files` each parent-side
    citing file with what took its citation away); an endpoint the commit's
    tags cite that its row stopped naming (`role-stale`) or never named
    (`role-unnamed`), `files` the commit's citing files. An interface the
    commit's tree has no row for is judged only for an endpoint its parent's
    row named.

    Implements: SR-157, LLR-587
    """
    c0, c1 = _by_interface(base.cited), _by_interface(head.cited)
    out = []
    for iid in sorted(set(base.rows) | set(head.rows) | set(c0) | set(c1)):
        sides = (
            base.rows.get(iid),
            head.rows.get(iid),
            c0.get(iid, {}),
            c1.get(iid, {}),
        )
        if sides[0] != sides[1] or sides[2] != sides[3]:
            out += [(iid,) + found for found in _judged_interface(head, *sides)]
    return out


def _judged_interface(head, r0, r1, e0, e1):
    """`judge_roles` for one changed interface: `(role, CMP id, state,
    files)` per refused endpoint."""
    owners = {_kitspine.seam_owner(r) for r in (r0, r1) if r is not None}
    out = []
    for role in ROLES:
        n0, n1 = _named(r0, role), _named(r1, role)
        for cid in _judged_components(role, n0, n1, set(e0) | set(e1), owners, r1):
            before = (cid in n0, e0.get((role, cid), ()))
            after = (cid in n1, e1.get((role, cid), ()))
            out += _refusal(head, role, cid, before, after)
    return out


def _named(row, role):
    """The endpoints a row's side names, none for a row the tree lacks."""
    return set(_side(row, role)) if row is not None else set()


def _judged_components(role, n0, n1, keys, owners, r1):
    """The local components one side of a changed interface is judged for:
    each its rows name or its tags cite on that side, the owners' excepted;
    for a row the commit retires, only those its parent's row named."""
    cids = n0 | n1 | {c for r, c in keys if r == role}
    return sorted(
        c
        for c in cids
        if _local(c, "") and c not in owners and (r1 is not None or c in n0)
    )


def _refusal(head, role, cid, before, after):
    """`[(role, CMP id, state, files)]` for one endpoint's refused transition,
    `before` and `after` each `(named, citing files)`; `[]` when it passes."""
    state = _state(before[0], before[1], after[0], after[1])
    if state == "role-lost-citation":
        return [(role, cid, state, _lost(head, cid, before[1]))]
    return [(role, cid, state, after[1])] if state else []


def _lost(head, cid, files):
    """Each parent-side citing file with what took its citation away."""
    out = []
    for rel in files:
        if rel not in head.components:
            why = "file removed"
        elif head.components[rel] != cid:
            why = "component changed"
        else:
            why = "tag deleted"
        out.append("{} ({})".format(rel, why))
    return tuple(out)


def role_line(label, iid, role, cid, state, files):
    """One role hand-over refusal: its tree, the interface, the side and
    component, the state, the files and the remedy.

    Implements: SR-157, LLR-587
    """
    head = "{}: {} ({} {}, {})".format(label, iid, role, cid, state)
    keyword, files = KEYWORD[role], ", ".join(files)
    if state == "role-lost-citation":
        return (
            "{}: its last `{}` citation is gone, {}, while {}'s {} still name {}; "
            "remove {} from them in this commit, or give the tag to another file "
            "of {}".format(head, keyword, files, iid, role, cid, cid, cid)
        )
    if state == "role-stale":
        return (
            "{}: {} is generated from the `{}` tag in {}, and this commit drops it "
            "from {}'s {}; keep {} there, or remove the tag in this commit".format(
                head, cid, keyword, files, iid, role, cid
            )
        )
    return (
        "{}: {} cite {} with a `{}` tag, and {}'s {} do not name {}; add {} to "
        "them, or drop the tag".format(head, files, iid, keyword, iid, role, cid, cid)
    )
