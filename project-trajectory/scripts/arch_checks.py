#!/usr/bin/env python3
"""Checks A and C: evidence for judging the architecture, never a gate.

Check A, the value-domain check, reads each live interface's effective form
through the effective-contract reader (`contract_home.effective_contracts`)
and each live design row's `Dimensions` cell through the permutation parser
(`kitlib.spine.parse_dimensions`), and reports three closed classes of
finding (`DOMAIN_CLASSES`): a label repeated in one enumeration, case
folded; a catch-all label (`CATCHALL_LABELS`) with no declared behaviour;
and a cluster of two or more booleans standing in for one domain. Any other
shape of domain is not judged. When a half has no input (live design rows
and no dimensions cell, live interfaces and no form) it says so in a notice
rather than reading as a clean pass. The traceability check prints both,
warn-only, and the dashboard renders them.

Check C, the dependency matrix per component, groups the inventoried source
modules by their files' `Component:` headers, takes each component's internal
import edges as its module matrix, and scores it: propagation cost, the hubs
excluded at a threshold of degree, the clusters left, and whether the
component is a candidate for decomposition. Interface rows add the
component-level edges (a `file` row's consumers and requestors, every row's
requestors, each on its owner), from which cross-component cycles are read.
Every endpoint it cannot place at a module (an unresolved import, a module in
no component, an endpoint no file has taken with a role tag, a contract home
that is not a source module) is named, never assumed away. A suggestion on
the dashboard only.

The architecture audit's mechanical half (`audit.py`) reads all three of this
module's reports into its findings bundle: the two checks and the
architecture rules `trajectory_arch` composes.

Component: CMP-006

Contracts: IF-333 — the interface seam this module declares (process.md §8;
row of record in docs/requirements/interfaces.toml).

Contract IF-333: request: a repository root, or interface and design rows
    already read with the interfaces check's setting; answer: the value-domain
    findings, each naming its class, its row and the labels it read, with a
    notice for each half that had no input; for each live software component,
    its modules, its internal import edges, its propagation cost, its excluded
    hubs, its clusters, whether it is a decomposition candidate and why, and
    the endpoints it could not place; the component-level edges by kind, the
    cross-component cycles and the modules in no component; and the
    architecture rules' findings, each as a report line

`domain_check`, `dependency_matrices` and `architecture_findings` are the
three readers; `console_lines`, `report_lines` and `matrix_lines` render
them. Nothing here writes a file.
"""

import math
import re
import sys
from collections import namedtuple
from pathlib import Path

try:
    import spine_carrier
    from kitlib import spine as _kitspine
except ImportError:  # pragma: no cover - in-process fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import spine_carrier
    from kitlib import spine as _kitspine

import arch_inputs
import contract_home
import gen_arch_map
import role_home
import trajectory_arch

# --- Check A: the value domains ------------------------------------------------

DOMAIN_CLASSES = ("duplicate-label", "undeclared-catchall", "boolean-cluster")
# The catch-all labels, compared case folded: a domain that ends in one of
# these and states nothing about it hides the cases it was meant to name.
CATCHALL_LABELS = frozenset({"unknown", "other", "misc", "else", "default"})
# Two booleans on one row or clause are the smallest cluster (rubric B1).
BOOLEAN_MIN = 2

LLR_CSV = arch_inputs.LLR_CSV
IF_CSV = arch_inputs.IF_CSV


class DomainFinding(namedtuple("DomainFinding", "cls row text")):
    """One Check A finding: its class, its row id and what it read."""

    __slots__ = ()

    def __str__(self):
        return "domain check ({}): {} {}".format(self.cls, self.row, self.text)


DomainCheck = namedtuple("DomainCheck", "findings notices")

# An enumeration's spellings in a form. A braced list needs a comma, so a
# single `{placeholder}` is not one; a pipe list needs two tokens.
_BRACE_RE = re.compile(r"(?:set)?\{([^{}]*,[^{}]*)\}")
_PIPE_RE = re.compile(r"(?<![\w|-])\w[\w-]*(?:\|\w[\w-]*)+(?![\w|-])")
_LABEL_RE = re.compile(r"^[\w.-]+$")
_CODE_RE = re.compile(r"^(\d+)\b")
_BOOL_DECL_RE = re.compile(
    r"\bbool(?:ean)?\b|\b(?:true|yes)\s*(?:[|/,]|\bor\b)\s*(?:false|no)\b",
    re.IGNORECASE,
)
_WHETHER_RE = re.compile(r"\bwhether\b", re.IGNORECASE)


def _live(rows, key):
    return [r for r in rows if r.get(key) and not _kitspine.is_example(r[key])]


def _enumerations(clause):
    """`[(labels, codes, (start, end))]`: each enumeration one `;`-clause of a
    form writes, its labels in order. `codes` marks a middle-dot list whose
    every item opens with an integer, its labels being those integers."""
    out = []
    for m in _BRACE_RE.finditer(clause):
        labels = [v.strip() for v in m.group(1).split(",") if v.strip()]
        if all(_LABEL_RE.match(v) for v in labels):
            out.append((labels, False, m.span()))
    for m in _PIPE_RE.finditer(clause):
        out.append((m.group().split("|"), False, m.span()))
    items = [s.strip() for s in clause.split("·")]
    if len(items) >= 2:
        items[0] = items[0].rsplit(":", 1)[-1].strip()
        if all(_LABEL_RE.match(s) for s in items):
            out.append((items, False, (0, len(clause))))
        elif all(_CODE_RE.match(s) for s in items):
            out.append(
                ([_CODE_RE.match(s).group(1) for s in items], True, (0, len(clause)))
            )
    return out


def _repeated(labels):
    seen, out = set(), []
    for label in labels:
        key = label.casefold()
        if key in seen and key not in out:
            out.append(key)
        seen.add(key)
    return out


def _declares(label, text):
    """Whether `text` states a behaviour for `label`: `label: ...`,
    `label — ...` or `label (...)`."""
    pattern = r"\b{}\b\s*(?::|—|\()".format(re.escape(label))
    return re.search(pattern, text, re.IGNORECASE) is not None


def _duplicate(row, where, labels):
    """The duplicate-label finding for one enumeration, or []."""
    dup = _repeated(labels)
    if not dup:
        return []
    text = "{} repeats {} in one enumeration ({})".format(
        where, ", ".join(repr(d) for d in dup), " · ".join(labels)
    )
    return [DomainFinding("duplicate-label", row, text)]


def _catchalls(row, where, labels, declared):
    """The undeclared-catchall findings for one enumeration's labels;
    `declared(label)` says whether a behaviour is declared for one."""
    return [
        DomainFinding(
            "undeclared-catchall",
            row,
            "{}'s catch-all {!r} declares no behaviour".format(where, label),
        )
        for label in labels
        if label.casefold() in CATCHALL_LABELS and not declared(label)
    ]


def _clause_findings(iid, clauses, i, out_of_domain):
    """Check A's label classes over one `;`-clause of a form."""
    clause, out = clauses[i], []
    for labels, codes, (start, end) in _enumerations(clause):
        out += _duplicate(iid, "form", labels)
        if codes:
            continue
        rest = " ".join(clauses[:i] + [clause[:start], clause[end:]] + clauses[i + 1 :])
        out += _catchalls(
            iid, "form", labels, lambda x: out_of_domain or _declares(x, rest)
        )
    return out


def _form_findings(iid, form, out_of_domain):
    """Check A over one interface's form; `out_of_domain` is whether a live
    design row constraining it carries an out-of-domain cell."""
    clauses = form.split(";")
    out = []
    for i in range(len(clauses)):
        out += _clause_findings(iid, clauses, i, out_of_domain)
    return out + _boolean_findings(iid, form, clauses)


def _cluster(row, count, what):
    return [DomainFinding("boolean-cluster", row, what)] if count >= BOOLEAN_MIN else []


def _boolean_findings(iid, form, clauses):
    declared = _BOOL_DECL_RE.findall(form)
    out = _cluster(
        iid,
        len(declared),
        "form declares {} booleans ({})".format(len(declared), "; ".join(declared)),
    )
    for clause in clauses:
        count = len(_WHETHER_RE.findall(clause))
        what = "form clause carries {} 'whether' switches: {}".format(
            count, clause.strip()
        )
        out += _cluster(iid, count, what)
    return out


def _dimension_segments(spec):
    """`[(name, rhs)]` for each dimension of a cell the grammar parses, or
    None when it refuses the cell (the traceability check's own finding)."""
    try:
        _kitspine.parse_dimensions(spec)
    except ValueError:
        return None
    out = []
    for seg in (s.strip() for s in spec.split(";")):
        if seg and not seg.startswith("@"):
            name, rhs = (p.strip() for p in seg.split("=", 1))
            out.append((name, rhs))
    return out


def _dimensions_findings(row):
    """Check A over one design row's dimensions cell, or [] when it has none
    or the grammar refuses it."""
    rid = row["LLR-ID"]
    segments = _dimension_segments((row.get("Dimensions") or "").strip()) or []
    declared = bool((row.get("OutOfDomain") or "").strip())
    out = []
    for name, rhs in segments:
        if rhs.startswith("set{"):
            labels = [v.strip() for v in rhs[4:-1].split(",") if v.strip()]
            where = "dimension " + name
            out += _duplicate(rid, where, labels)
            out += _catchalls(rid, where, labels, lambda _label: declared)
    bools = [name for name, rhs in segments if rhs == "bool"]
    what = "declares {} boolean dimensions ({})".format(len(bools), ", ".join(bools))
    return out + _cluster(rid, len(bools), what)


def _declared_out_of_domain(llrs):
    """The interfaces a live design row constraining them states an
    out-of-domain cell for."""
    return {
        iid
        for r in llrs
        if (r.get("OutOfDomain") or "").strip()
        for iid in _kitspine.refs(r.get("Constrains"))
    }


def _judged(forms, interfaces_check):
    if not interfaces_check:
        return "the interface forms are not judged under the opt-out"
    if forms:
        return "{} interface form(s) were judged alone".format(len(forms))
    return "no interface form was judged either"


def _notices(ifs, llrs, forms, interfaces_check):
    out = []
    if llrs and not any((r.get("Dimensions") or "").strip() for r in llrs):
        out.append(
            "domain check: 0 of {} live design row(s) declare a dimensions cell, "
            "so the dimensions half had no input; {}".format(
                len(llrs), _judged(forms, interfaces_check)
            )
        )
    if interfaces_check and ifs and not forms:
        out.append(
            "domain check: 0 of {} live interface(s) have a form, so the forms "
            "half had no input".format(len(ifs))
        )
    return out


def _rows(root, ifs, llrs):
    """The live interface and design rows, read from `root` where not in hand."""
    if ifs is None:
        ifs = spine_carrier.load(root / IF_CSV, "IF-ID") if root else []
    if llrs is None:
        llrs = spine_carrier.load(root / LLR_CSV, "LLR-ID") if root else []
    return _live(ifs, "IF-ID"), _live(llrs, "LLR-ID")


def _forms(root, ifs, contracts):
    """`{IF id: form}` for each live interface with a form, read through the
    effective-contract reader (the rows' own cells with no root)."""
    if contracts is None:
        contracts = (
            contract_home.effective_contracts(root)
            if root
            else _kitspine.effective_forms(ifs, None)
        )
    live = {r["IF-ID"] for r in ifs}
    return {
        iid: _kitspine.normal_form(c.form)
        for iid, c in contracts.items()
        if iid in live and c.form
    }


def domain_check(root, ifs=None, llrs=None, interfaces_check=None, contracts=None):
    """CHECK A: a `DomainCheck(findings, notices)`. `root` is a repository
    root, or None for rows in hand; `ifs` and `llrs` default to its live
    interface and design rows, `interfaces_check` to its opt-out setting
    (on with no root), and `contracts` to the effective-contract reader's
    answer (each row's own `Data` cell with no root). Under the opt-out the
    forms are not judged and the dimensions still are.

    Implements: SR-253, LLR-627
    """
    root = Path(root) if root is not None else None
    ifs, llrs = _rows(root, ifs, llrs)
    if interfaces_check is None:
        interfaces_check = (
            arch_inputs.read_interfaces_check_enabled(root) if root else True
        )
    forms = _forms(root, ifs, contracts) if interfaces_check else {}
    covered = _declared_out_of_domain(llrs)
    findings = []
    for iid in sorted(forms, key=_kitspine.id_number):
        findings += _form_findings(iid, forms[iid], iid in covered)
    for row in sorted(llrs, key=lambda r: _kitspine.id_number(r["LLR-ID"])):
        findings += _dimensions_findings(row)
    return DomainCheck(findings, _notices(ifs, llrs, forms, interfaces_check))


def console_lines(check):
    """Check A's lines as the traceability check prints them, each a warning;
    none for no answer.

    Implements: SR-253, LLR-627
    """
    if check is None:
        return []
    return [str(f) for f in check.findings] + list(check.notices)


def summary_count(check):
    """The traceability summary line's count of check A's findings, or "".

    Implements: SR-253, LLR-627
    """
    if check is None or not check.findings:
        return ""
    return " domain-advisories={}".format(len(check.findings))


def report_lines(check):
    """Check A's section of the traceability report.

    Implements: SR-253, LLR-627
    """
    lines = ["", "## Value-domain advisories (warn-only)", ""]
    if check is None or not (check.findings or check.notices):
        return lines + ["None. No form or dimensions cell falls in the three classes."]
    return lines + ["- {}".format(x) for x in console_lines(check)]


# --- Check C: the dependency matrix per component ------------------------------

HUB_FLOOR = 3
# A hub's degree is at least a fifth of its component's modules, rounded up.
HUB_DIVISOR = 5
# Two clusters left once the hubs are out: a separable component.
CLUSTERS_MIN = 2
# Propagation cost at or above one fifth, in a component past the top view's
# bound: an oversized coupled core.
COUPLING_DIVISOR = 5

ComponentMatrix = namedtuple(
    "ComponentMatrix",
    "component modules edges propagation hubs clusters candidate why missing vacuous",
)
MatrixReport = namedtuple("MatrixReport", "components edges cycles missing")
# A component of fewer than two modules: no matrix to judge.
_VACUOUS = {"candidate": False, "why": "", "vacuous": True}

UNRESOLVED, UNCLASSIFIED, UNTAKEN, NON_MODULE = (
    "unresolved import",
    "unclassified module",
    "untaken endpoint",
    "non-module home",
)


def hub_threshold(count):
    """The degree at which a module of a `count`-module component is a hub:
    at least three, and at least a fifth of `count` rounded up.

    Implements: SR-253, LLR-628
    """
    return max(HUB_FLOOR, math.ceil(count / HUB_DIVISOR))


def _reachable(succ, start):
    """The nodes a directed path from `start` reaches in `succ`."""
    seen, todo = set(), [start]
    while todo:
        for nxt in succ.get(todo.pop(), ()):
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return seen


def _reach(modules, edges):
    """The ordered pairs of distinct modules a directed path joins."""
    succ = {m: set() for m in modules}
    for a, b in edges:
        succ[a].add(b)
    return sum(len(_reachable(succ, m) - {m}) for m in modules)


def _clusters(modules, edges, hubs):
    """The weakly connected groups of the modules left once `hubs` are out,
    those of two or more, each sorted."""
    adj = {m: set() for m in modules if m not in hubs}
    for a, b in edges:
        if a in adj and b in adj:
            adj[a].add(b)
            adj[b].add(a)
    groups = {tuple(sorted(_reachable(adj, m) | {m})) for m in adj}
    return tuple(sorted(g for g in groups if len(g) >= 2))


def _why(n, pairs, clusters):
    """Why a component of `n` modules is a decomposition candidate, or ""."""
    if len(clusters) >= CLUSTERS_MIN:
        return "separable clusters"
    if n > trajectory_arch.TOP_VIEW_MAX and pairs * COUPLING_DIVISOR >= n * (n - 1):
        return "oversized coupled core"
    return ""


def _score(cid, modules, edges, missing):
    modules, edges = tuple(sorted(modules)), tuple(sorted(edges))
    n = len(modules)
    if n < 2:
        return ComponentMatrix(
            cid, modules, edges, 0.0, (), (), missing=missing, **_VACUOUS
        )
    pairs = _reach(modules, edges)
    degree = {m: 0 for m in modules}
    for a, b in edges:
        degree[a] += 1
        degree[b] += 1
    hubs = tuple(m for m in modules if degree[m] >= hub_threshold(n))
    clusters = _clusters(modules, edges, set(hubs))
    why = _why(n, pairs, clusters)
    cost = pairs / (n * (n - 1))
    return ComponentMatrix(
        cid, modules, edges, cost, hubs, clusters, bool(why), why, missing, n < 2
    )


def _membership(root, names):
    """`({module: component}, modules, unclassified)` over the inventory."""
    cmp_ids = {
        c["id"]
        for c in arch_inputs.load_cmps(
            spine_carrier.load(root / arch_inputs.CMP_CSV, "CMP-ID")
        )
    }
    declared = arch_inputs.component_headers(root)[0]
    raw = _kitspine.module_components(
        {p: c for p, c in declared.items() if p.endswith(".py")}
    )
    modules = {_kitspine.norm_module(m) for m in names} - {""}
    owner, unclassified = {}, []
    for m in sorted(modules):
        tags = raw.get(m, set()) & cmp_ids
        if len(tags) == 1:
            owner[m] = next(iter(tags))
        else:
            unclassified.append(m)
    return owner, modules, unclassified


def _import_edges(root, names, imports, owner, modules):
    """`(internal, crossing, unresolved)`: the import edges inside one
    component as `{component: {(a, b)}}`, the crossing ones as component
    pairs, and `[(component or None, line)]` for each unresolved import."""
    src, _mode = arch_inputs._arch_scan_profile(root)
    scan_dir = root / src.strip().replace("\\", "/").rstrip("/")
    packages = {
        _kitspine.norm_module(p) for p in gen_arch_map.package_paths([scan_dir])
    }
    internal, crossing, unresolved = {}, [], []
    for importer in sorted(imports):
        a = _kitspine.norm_module(importer)
        for token in sorted(imports[importer]):
            b = gen_arch_map.resolve_import(token, a, modules, packages)
            if b is None:
                line = "{}: {} imports {}".format(UNRESOLVED, a, token)
                unresolved.append((owner.get(a), line))
            elif b != a and a in owner and b in owner:
                if owner[a] == owner[b]:
                    internal.setdefault(owner[a], set()).add((a, b))
                else:
                    crossing.append((owner[a], owner[b]))
    return internal, crossing, unresolved


def _row_edges(row, cited, home, live_cmps):
    """`(edges, lines)` for one live interface row: its component-level edges
    and the line for each endpoint no module can carry, each once."""
    iid, owner = row["IF-ID"], _kitspine.seam_owner(row)
    channel = (row.get("Channel") or "").strip()
    roles = ("consumers", "requestors") if channel == "file" else ("requestors",)
    kind = "file" if channel == "file" else "requestor"
    sides = role_home.effective_sides(row, cited)
    local = [
        (role, ep)
        for role in roles
        for ep in sides[role]
        if ep.component in live_cmps and owner in live_cmps
    ]
    edges = [
        (ep.component, owner, kind) for _role, ep in local if ep.component != owner
    ]
    lines = [_unplaced(iid, role, ep, owner, home) for role, ep in local]
    return edges, list(dict.fromkeys(line for line in lines if line))


def _interface_edges(root, live_cmps):
    """`(edges, missing)`: `[(from, to, kind)]` for each local endpoint of a
    live interface row on another component (a `file` row's consumers and
    requestors, `file`; any other row's requestors, `requestor`), and
    `[(owner, line)]` for each endpoint no module can carry."""
    rows = spine_carrier.load(root / IF_CSV, "IF-ID", keep_examples=False)
    contracts = contract_home.effective_contracts(root)
    scan = role_home.role_tags(root)
    cited = role_home.endpoints(scan.tags, scan.components) if scan else {}
    edges, missing = [], []
    for row in rows:
        home = (contracts.get(row["IF-ID"]) or _kitspine.Contract(None, None)).home
        found, lines = _row_edges(row, cited, home, live_cmps)
        edges += found
        missing += [(_kitspine.seam_owner(row), line) for line in lines]
    return edges, missing


def _unplaced(iid, role, ep, owner, home):
    """The line naming why one endpoint of an interface cannot be placed at
    a module, or ""."""
    if ep.component == owner:
        return (
            "{}: {} {} {}, the owner's own component, which no role tag can "
            "place".format(UNTAKEN, iid, role, ep.component)
        )
    if not ep.files:
        return "{}: {} {} {}, which no file has taken with a role tag".format(
            UNTAKEN, iid, role, ep.component
        )
    if not (home or "").endswith(".py"):
        return "{}: {} is stated by {}, not by a source module".format(
            NON_MODULE, iid, home or "its row alone"
        )
    return ""


def _cycles(graph):
    """The groups of two or more components each reaching every other,
    sorted."""
    nodes = sorted(set(graph) | {b for bs in graph.values() for b in bs})
    reach = {v: _reachable(graph, v) for v in nodes}
    groups = {
        tuple(w for w in nodes if w == v or (w in reach[v] and v in reach[w]))
        for v in nodes
    }
    return tuple(sorted(g for g in groups if len(g) >= 2))


def _rank(matrix):
    if not matrix.candidate:
        return (1, 0.0, 0, 0, matrix.component)
    n = len(matrix.modules)
    return (0, -matrix.propagation * n, -len(matrix.clusters), -n, matrix.component)


def dependency_matrices(root):
    """CHECK C: a `MatrixReport` for the tree at `root`: each live software
    component's `ComponentMatrix`, candidates first by propagation cost times
    size, then clusters, then size; the component-level edges as `{(from,
    to): {kind: count}}`; the cross-component cycles; and the modules in no
    component. A suggestion: no rule reads it to pass or fail.

    Implements: SR-253, LLR-628
    """
    root = Path(root)
    rows = arch_inputs.load_cmps(
        spine_carrier.load(root / arch_inputs.CMP_CSV, "CMP-ID")
    )
    software = [c["id"] for c in rows if c["category"].lower() == "software"]
    names, _contracts, imports = arch_inputs.arch_inventory(root)
    owner, modules, unclassified = _membership(root, names)
    internal, crossing, unresolved = _import_edges(root, names, imports, owner, modules)
    if_edges, if_missing = _interface_edges(root, {c["id"] for c in rows})
    edges = {}
    for a, b, kind in [(a, b, "import") for a, b in crossing] + if_edges:
        edges.setdefault((a, b), {}).setdefault(kind, 0)
        edges[(a, b)][kind] += 1
    graph = {}
    for a, b in edges:
        graph.setdefault(a, set()).add(b)
    missing = {}
    for cid, line in unresolved + if_missing:
        missing.setdefault(cid, []).append(line)
    matrices = [
        _score(
            cid,
            [m for m, c in owner.items() if c == cid],
            internal.get(cid, ()),
            tuple(missing.get(cid, ())),
        )
        for cid in software
    ]
    stray = tuple(missing.get(None, ())) + tuple(
        "{}: {}".format(UNCLASSIFIED, m) for m in unclassified
    )
    return MatrixReport(
        tuple(sorted(matrices, key=_rank)), edges, _cycles(graph), stray
    )


def matrix_lines(report):
    """Check C as report lines: one per component, then its missing
    endpoints, then the cycles and the modules in no component.

    Implements: SR-253, LLR-628
    """
    lines = []
    for m in report.components:
        if m.vacuous:
            lines.append(
                "{}: {} module(s), vacuous".format(m.component, len(m.modules))
            )
            lines += ["  " + x for x in m.missing]
            continue
        lines.append(
            "{}: {} modules, {} import edges, propagation cost {:.2f}, hubs {}, "
            "{} cluster(s){}".format(
                m.component,
                len(m.modules),
                len(m.edges),
                m.propagation,
                ", ".join(m.hubs) or "none",
                len(m.clusters),
                ", candidate: " + m.why if m.candidate else "",
            )
        )
        lines += ["  " + x for x in m.missing]
    for (a, b), kinds in sorted(report.edges.items()):
        lines.append(
            "edge {} -> {}: {}".format(
                a, b, ", ".join("{} {}".format(k, n) for k, n in sorted(kinds.items()))
            )
        )
    lines += ["cycle: " + " <-> ".join(c) for c in report.cycles]
    lines += list(report.missing)
    return lines


# --- the architecture rules, for the audit's bundle ----------------------------


def architecture_findings(root):
    """The architecture rules `trajectory_arch` composes, run over `root`:
    interface connectivity, the contract bodies and their stale cells, the
    component coverage and the spec citations, each a line, in one scan.

    Implements: SR-253, LLR-630
    """
    root = Path(root)
    with arch_inputs.inventory_scope():
        return (
            trajectory_arch.interface_findings(root)
            + trajectory_arch.unchecked_contract_rows(root)
            + trajectory_arch.contract_body_findings(root)
            + contract_home.stale_summary(root)
            + trajectory_arch.component_findings(root)
            + trajectory_arch.spec_interface_findings(root)
        )
