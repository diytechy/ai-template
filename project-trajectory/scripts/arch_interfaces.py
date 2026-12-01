#!/usr/bin/env python3
"""Interface-registry rules: seam connectivity and contract bodies.

Two rules over `docs/requirements/interfaces.toml` and the `Contracts:`
declarations in the source tree: connectivity coverage
(`interface_findings`, warn-first) and the armed definition gate
(`contract_body_findings`). Their inputs come from `arch_inputs`;
``trajectory_arch`` re-exports them for ``check_trajectory``. Whether an
interface reaches a test case is the traceability check's interface coverage
(`coherence.interface_coverage`, WI-1024), which retired the direct
interface-to-test-case check and its allowlist that lived here (OI-43).

Component: CMP-006

The rule surface ``trajectory_arch`` re-exports: each rule takes a repository
root and returns finding strings, `[]` when `[checks] interfaces_check =
false` or its input is vacuous: `interface_findings`,
`contract_body_findings` and `unchecked_contract_rows`.
`contract_homes(root)` gives the one file stating each interface's body, for
the interface-form gate's reach, and `realized_interfaces(root)` the
interfaces whose one body sits in a file of the component answering for them,
for a design row's discharge. The caller decides each finding's severity,
and the module performs no writes.
"""

import ast
import sys
from pathlib import Path

try:
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from kitlib import spine as _kitspine

from arch_inputs import (
    IF_CSV,
    _arch_scan_profile,
    _norm_module,
    _rel_to,
    arch_inventory,
    component_headers,
    load_seams,
    read_interfaces_check_enabled,
)

try:
    import gen_arch_map
except ImportError:
    try:  # pragma: no cover - in-process fallback
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import gen_arch_map
    except ImportError:
        gen_arch_map = None


def _contracts_grammar_findings(root):
    """Marker-grammar findings over the declared scan root, or `[]` where the
    tree cannot be read.

    Degrades to silence on a missing `gen_arch_map`, files-mode or an absent
    scan root, exactly as `arch_inventory` does — a detector that crashed in a
    scaffold would be removed from the floor, which is the same outcome as not
    having it."""
    if gen_arch_map is None or not hasattr(gen_arch_map, "contracts_grammar_findings"):
        return []
    src, mode = _arch_scan_profile(root)
    if mode == "files":
        return []
    src_dir = root / src.strip().replace("\\", "/").rstrip("/")
    if not src_dir.is_dir():
        return []
    found = []
    for path in sorted(src_dir.rglob("*.py")):
        if "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
            tree = ast.parse(text)
        except (OSError, UnicodeDecodeError, SyntaxError):
            continue
        found.extend(
            gen_arch_map.contracts_grammar_findings(path.name, tree, text.splitlines())
        )
    # The header files — non-Python scripts, registries, config, hooks — read
    # through the same grammar (OI-67 slice 2), so a lossy marker is named too.
    # One that will not read or parse is the reference's "could not read"
    # entry (`gen_arch_map.scan_contracts`), as a module above is.
    if hasattr(gen_arch_map, "file_grammar_findings"):
        for label, path in _header_files(root):
            try:
                found.extend(gen_arch_map.file_grammar_findings(label, path))
            except (OSError, UnicodeDecodeError, SyntaxError):
                continue
    return found


def _header_files(root):
    """`gen_arch_map.header_files` over the declared surface: the non-Python
    files under the source root and the files `[arch-map] headers` lists; `[]`
    when the generator is absent or predates the declared surface."""
    if gen_arch_map is None or not hasattr(gen_arch_map, "header_files"):
        return []
    src, _mode = _arch_scan_profile(root)
    return gen_arch_map.header_files(
        root, [root / src.strip().replace("\\", "/").rstrip("/")]
    )


def _header_declarations(root, out):
    """`{label: {IF ids}}` declared by the header files; a header the grammar
    refuses is reported into `out` and read as declaring nothing."""
    declared = {}
    for label, path in _header_files(root):
        try:
            ids, _bodies = gen_arch_map.file_contracts(path)
        except gen_arch_map.ContractsGrammarError as exc:
            out.append("{}: {}".format(label, exc))
            continue
        except (OSError, UnicodeDecodeError, SyntaxError):
            continue  # the reference's own "could not read" list
        if ids:
            declared[label] = set(ids)
    return declared


def interface_findings(root):
    """Architecture-connectivity coverage warns (S5/WI-056; process.md §8), all
    warn-first — the caller prints them and they never change the exit code, at
    any gate. Returns the warn strings ([] when opted out or vacuous). A row
    names components, so connectivity is judged per component
    (`_component_connectivity`); the marker grammar and a `Contracts:` id
    naming no row are reported beside it. Whether an interface reaches a test
    case is not this rule's: the uncited-seam count it carried retired with the
    direct interface-to-test-case check (WI-1024), the traceability check's
    interface coverage replacing it.

    Ruled opt-out, default-on: fires even with an empty/absent `interfaces.csv`
    (a multi-module arch-map with no declared seams reads "connectivity
    undeclared"); silenced only by `[checks] interfaces_check = false` or a ≤1-module
    inventory (nothing to connect).

    Implements: SR-159, LLR-042
    """
    if not read_interfaces_check_enabled(root):
        return []
    inventory, declared_contracts, _imports = arch_inventory(root)
    if len(inventory) <= 1:
        return []  # nothing to connect (or no arch-map yet) — vacuous
    ifs = load_seams(root)
    out = []
    if not ifs:
        return [
            "connectivity undeclared: the {}-module architecture declares no "
            "interfaces — add IF-### rows to {}, or set docs/process.toml "
            "[checks] interfaces_check = false".format(len(inventory), IF_CSV)
        ]

    out.extend(_component_connectivity(root, inventory, ifs))

    # Marker-grammar honesty (OI-66): the `Contracts:` marker must OPEN its line
    # and parse as an id list, which is what stops prose that DENIES a
    # declaration from making one. Tightening a shipped grammar may not lose an
    # adopter's seams in silence, so both lossy forms — a marker-shaped line
    # whose id list will not parse, and a `Contracts:` carrying ids mid-line —
    # are reported by name. Warn-first: on this repo the count is zero, and on
    # an upgrading repo it is the migration list.
    out.extend(_contracts_grammar_findings(root))

    # Docstring citation: a `Contracts: IF-###` a script or header declares must
    # exist in the registry. Where a row's body sits, and that there is one, is
    # the definition gate's (`contract_body_findings`).
    registry_ids = {r["id"] for r in ifs}
    file_declared = _header_declarations(root, out)
    for module, ids in sorted(declared_contracts.items()):
        for iid in sorted(ids - registry_ids):
            out.append(
                "module {!r} docstring declares Contracts: {} but no such IF-### "
                "row exists".format(module, iid)
            )
    for owner, ids in sorted(file_declared.items()):
        for iid in sorted(ids - registry_ids):
            out.append(
                "{!r} header declares Contracts: {} but no such IF-### row "
                "exists".format(owner, iid)
            )
    return out


def _component_connectivity(root, inventory, ifs):
    """The connectivity warns over components: each component holding an
    inventory module by its header that no row names, that owns no row (no
    Provides) or that is on no row's far side (no Consumes). The `source` and
    `sink` valves (a FIRST word in Notes) mark the owner and the far side
    deliberate, so neither breeds a boilerplate opposite-facing row.

    Implements: SR-159, LLR-042
    """
    members = _component_members(root, inventory)
    named, provides, consumes = _seam_roles(ifs)
    out = []
    for cid in sorted(members):
        if cid not in named:
            out.append(
                "connectivity undeclared: component {!r} holds {} inventory "
                "module(s) and no IF-### row names it".format(cid, members[cid])
            )
            continue
        if cid not in consumes:
            out.append(
                "component {!r} declares no Consumes seam (mark it `source` in its "
                "IF row Notes if it deliberately consumes nothing)".format(cid)
            )
        if cid not in provides:
            out.append(
                "component {!r} declares no Provides seam (mark it `sink` in its IF "
                "row Notes if it deliberately provides nothing)".format(cid)
            )
    return out


def _component_members(root, inventory):
    """`{CMP id: number of inventory modules}` by the modules' headers."""
    declared = component_headers(root)[0]
    mod_cmps = _kitspine.module_components(
        {path: cid for path, cid in declared.items() if path.endswith(".py")}
    )
    members = {}
    for module in inventory:
        for cid in mod_cmps.get(_norm_module(module), ()):
            members[cid] = members.get(cid, 0) + 1
    return members


def _seam_roles(ifs):
    """`(named, provides, consumes)` endpoint sets over the rows: every
    endpoint a row names; each owner, and each far side marked `sink`; each
    far side, and each owner marked `source`."""
    named, provides, consumes = set(), set(), set()
    for r in ifs:
        named.update([r["owner"]] + r["far"])
        provides.add(r["owner"])
        consumes.update(r["far"])
        marker = r["notes"].split()
        first = marker[0].rstrip(":;,.") if marker else ""
        valve = {"source": (consumes, [r["owner"]]), "sink": (provides, r["far"])}
        if first in valve:
            valve[first][0].update(valve[first][1])
    return named, provides, consumes


# --- the armed definition gate (OI-67 slice 6) --------------------------------


def _declaration_sites(root):
    """`({path: (label, ids, bodies, component)}, problems)` — every file on
    the scan surface that declares a seam, read through the one harvester the
    interface reference uses (`gen_arch_map.scan_contracts`): the modules under
    the declared scan root and the header files (`_header_files`), each keyed
    by its repository path, with the component its `Component:` header declares
    (`component_headers`; None for a file with no valid declaration).
    `problems` is `[(label, message)]` for every header the contract GRAMMAR
    refused, so a refusal is reported rather than read as "declares nothing"
    and never DISARMS the gate (adversarial review 2026-08-29, F1); a refused
    source is absent from the sites. A source the scan could not READ is the
    reference's own "could not read" list, not a problem here. `(None,
    problems)` when there is no surface to read — files-mode, an absent scan
    root, no generator beside this script (`_no_surface_reason`)."""
    if _no_surface_reason(root):
        return None, []
    src, _mode = _arch_scan_profile(root)
    src_dir = root / src.strip().replace("\\", "/").rstrip("/")
    headers = dict(_header_files(root))
    refused = []
    records, _unreadable = gen_arch_map.scan_contracts(
        [src_dir], sorted(headers.items()), grammar_errors=refused
    )
    declared = component_headers(root)[0]
    sites = {}
    for label, _summary, ids, bodies in records:
        path = headers.get(label) or src_dir.parent / (label + ".py")
        rel = _rel_to(root, path)
        sites[rel] = (label, set(ids), dict(bodies), declared.get(rel))
    return sites, refused


def _no_surface_reason(root):
    """Why `_declaration_sites` has no surface to read, or None when it has
    one: files-mode, an absent scan root, or no generator beside this
    script."""
    if gen_arch_map is None or not hasattr(gen_arch_map, "scan_contracts"):
        return "gen_arch_map.py is not beside this script"
    src, mode = _arch_scan_profile(root)
    if mode == "files":
        return "[arch-map] mode = files reads no source headers"
    if not (root / src.strip().replace("\\", "/").rstrip("/")).is_dir():
        return "the scan root {!r} is absent".format(src.strip())
    return None


def unchecked_contract_rows(root):
    """One line naming how many IF rows the armed definition gate
    (`contract_body_findings`) passed without judging, and why; `[]` when it
    judged them all or the gate is opted out. Every row, where there is no
    surface to read; otherwise each `external:`-owned row whose far side names
    no component a body's file could declare. Warn-only: it changes no
    verdict, it only stops a vacuous pass reading as a checked one."""
    if not read_interfaces_check_enabled(root):
        return []
    rows = load_seams(root)
    why = _no_surface_reason(root)
    if why is None:
        why = "external-owned, and no component on the far side to state them"
        rows = [
            r
            for r in rows
            if r["owner"].startswith("external:")
            and all(e.startswith("external:") for e in r["far"])
        ]
    if not rows:
        return []
    return ["contract bodies not checked for {} IF row(s): {}".format(len(rows), why)]


def contract_body_findings(root):
    """THE ARMED DEFINITION GATE: one body per interface, in a file of the
    right component (variant F, revision 35). Returns finding strings; the
    caller prints them WARN plain and promotes them to ERROR under `--strict`,
    the `component_findings` idiom, under the `[checks] interfaces_check`
    opt-out.

    THE SURFACE is the shipped scripts under `[paths] src` and the files
    `docs/stack.ini` `[arch-map] headers` lists (configuration files, registry
    headers); nothing else is read, so a body quoted in a review record, a
    plan, the approval snapshot or an example document is never a second one.

    FOUR SHAPES. (1) Uniqueness: at most one file states each `Contract
    IF-###:` body. Zero is valid — the row's `data` cell is the contract's home
    until code states it — and two or more is one finding naming every file.
    (2) Where a body exists, its file's `Component:` header names the row's
    owner; for an `external:`-owned row it names a component the row lists
    among its consumers or requestors, since the external party's header is not
    ours to write and that file holds OUR READING of the surface. (3) A file
    whose `Contracts:` marker declares an id it states no body for. (4) A
    source whose header the contract GRAMMAR refuses: its declared rows count
    as unstated, the refusal named once per source.

    Vacuous where there is no surface (files-mode, an absent scan root); an
    unreadable source is the reference's own list, not a finding here.

    Implements: SR-159, LLR-398
    """
    if not read_interfaces_check_enabled(root):
        return []
    sites, refused = _declaration_sites(root)
    if sites is None:
        return []
    out = [
        "{!r} declares seams but its header is refused by the contract "
        "grammar: {} — its declared rows count as unstated".format(label, msg)
        for label, msg in refused
    ]
    for rel, (_label, ids, bodies, _cid) in sorted(sites.items()):
        for iid in sorted(ids - set(bodies)):
            out.append(
                "IF {} is declared by {!r} but states no `Contract {}:` body "
                "there — a declaration with no definition".format(iid, rel, iid)
            )
    stating = _stating(sites)
    paths = {iid: [rel for rel, _cid in files] for iid, files in stating.items()}
    out.extend(_uniqueness_findings(paths))
    rows = {r["id"]: r for r in load_seams(root)}
    for iid, files in sorted(stating.items()):
        if len(files) == 1 and iid in rows:
            out.extend(_external_body_findings(rows[iid], *files[0]))
    return out


def _uniqueness_findings(stating):
    """The uniqueness arm of `contract_body_findings`: `stating` is `{IF id:
    [repository paths stating its body]}`; one finding per id two or more
    files state.

    Implements: SR-159, LLR-398
    """
    return [
        "IF {} is stated by {} files ({}) — at most one file states an "
        "interface's `Contract {}:` body; a second copy is a second definition "
        "waiting to disagree".format(iid, len(rels), ", ".join(rels), iid)
        for iid, rels in sorted(stating.items())
        if len(rels) > 1
    ]


def _external_body_findings(row, rel, component):
    """The header arm of `contract_body_findings` for one row and the one file
    `rel` stating its body, whose header declares `component` (None for no
    valid declaration): a local owner must be that component; an
    `external:`-owned row's component must be on its far side.

    Implements: SR-159, LLR-398
    """
    owner, iid = row["owner"], row["id"]
    shown = component or "no component"
    if not owner.startswith("external:"):
        if component == owner:
            return []
        return [
            "IF {} is owned by {}, but its body sits in {!r}, whose header "
            "declares {} — the body's file belongs to the owner".format(
                iid, owner, rel, shown
            )
        ]
    if component in {e for e in row["far"] if not e.startswith("external:")}:
        return []
    return [
        "IF {} is owned by {!r}; its body sits in {!r}, whose header declares {}, "
        "which the row lists among neither its consumers nor its requestors — "
        "our reading of an external surface is stated by a file of a component "
        "that faces it".format(iid, owner, rel, shown)
    ]


def _stating(sites):
    """`{IF id: [(repository path, component)]}`: each file on the surface
    stating an interface's body, with the component its header declares. The
    one stating map the definition gate, `contract_homes` and
    `realized_interfaces` read."""
    stating = {}
    for rel, (_label, _ids, bodies, cid) in sorted(sites.items()):
        for iid in bodies:
            stating.setdefault(iid, []).append((rel, cid))
    return stating


def contract_homes(root):
    """`{IF id: repository path}`: the one file stating each interface's body,
    for every id exactly one file on the surface states; None with no surface
    (`files` mode, an absent scan root). The interface-form gate reaches a
    requirement through it (`assumption_rules.if_reached_srs`).

    Implements: SR-212, LLR-244
    """
    sites, _refused = _declaration_sites(root)
    if sites is None:
        return None
    return {
        iid: files[0][0] for iid, files in _stating(sites).items() if len(files) == 1
    }


def realized_interfaces(root):
    """The ids of the interface rows whose contract is realized: exactly one
    file on the scan surface states the body, and its `Component:` header names
    the row's owner or, for an `external:`-owned row, a component on its far
    side (the definition gate's own header rule, `_external_body_findings`).
    None where realization is not judged: no surface (`files` mode, an absent
    scan root) or the `[checks] interfaces_check` opt-out.

    Implements: SR-248, LLR-408
    """
    if not read_interfaces_check_enabled(root):
        return None
    sites, _refused = _declaration_sites(root)
    if sites is None:
        return None
    stating = _stating(sites)
    return frozenset(
        row["id"]
        for row in load_seams(root)
        if len(stating.get(row["id"], ())) == 1
        and not _external_body_findings(row, *stating[row["id"]][0])
    )
