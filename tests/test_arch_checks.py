"""Checks A and C: the value-domain advisories and the per-component
dependency matrix (WI-1030).

Check A reads each live interface's effective form and each live design row's
dimensions cell, and reports three closed classes: a duplicate label in one
enumeration, a catch-all label with no declared behaviour, and a cluster of
two or more booleans. Check C groups the source modules by their component
headers into one dependency matrix per component, scores it, suggests the
under-decomposed ones, and names every endpoint it cannot place. Both are
advisory: nothing here changes an exit code. Each test is tagged with the case
it is evidence for.
"""

import argparse

from conftest import load_script
from traj_fixtures import gen, html_of, make_repo

checks = load_script("arch_checks")
trace = load_script("trace")


# --- Check A over rows in hand -----------------------------------------------


def _if(iid, data, owner="CMP-001"):
    return {"IF-ID": iid, "Owner": owner, "Channel": "file", "Data": data}


def _llr(rid, dims="", ood="", constrains=""):
    return {
        "LLR-ID": rid,
        "Dimensions": dims,
        "OutOfDomain": ood,
        "Constrains": constrains,
    }


def _domain(ifs=(), llrs=(), interfaces_check=True):
    return checks.domain_check(
        None, list(ifs), list(llrs), interfaces_check=interfaces_check
    )


def _classes(result):
    return sorted((f.cls, f.row) for f in result.findings)


def test_a_duplicate_label_is_reported_in_each_enumeration_shape():
    """Implements: TC-747"""
    forms = {
        "IF-001": "mode: off · ask · Off",
        "IF-002": "the kind, one of {fast, slow, FAST}",
        "IF-003": "the kind, one of set{fast, slow, fast}",
        "IF-004": "the phase: plan|build|Plan",
        "IF-005": "run: 0 passed · 1 failed · 1 refused",
    }
    result = _domain([_if(i, d) for i, d in forms.items()])
    assert _classes(result) == [("duplicate-label", i) for i in sorted(forms)]
    clean = _domain(
        [
            _if("IF-011", "mode: off · ask · deny"),
            _if("IF-012", "one of {fast, slow}"),
            _if("IF-013", "plan|build|land"),
            _if("IF-014", "run: 0 passed · 1 failed"),
        ]
    )
    assert clean.findings == []


def test_a_duplicate_label_in_a_dimensions_set_is_reported():
    """Implements: TC-747"""
    result = _domain(
        llrs=[
            _llr("LLR-001", "mode=set{a, B, b}"),
            _llr("LLR-002", "mode=set{a, b}"),
        ]
    )
    assert _classes(result) == [("duplicate-label", "LLR-001")]


def test_each_catch_all_label_with_no_declared_behaviour_is_reported():
    """Implements: TC-747"""
    for label in ("unknown", "other", "misc", "else", "default", "Other"):
        result = _domain([_if("IF-001", "kind: alpha · beta · " + label)])
        assert _classes(result) == [("undeclared-catchall", "IF-001")], label
        for form in ("one of {alpha, %s}", "the kind alpha|%s"):
            result = _domain([_if("IF-001", form % label)])
            assert _classes(result) == [("undeclared-catchall", "IF-001")], form
        result = _domain(llrs=[_llr("LLR-001", "kind=set{a, " + label + "}")])
        assert _classes(result) == [("undeclared-catchall", "LLR-001")], label


def test_a_catch_all_with_a_declared_behaviour_is_not_reported():
    """Implements: TC-747"""
    inline = _domain(
        [_if("IF-001", "kind: alpha · beta · other; other: the run stops")]
    )
    assert inline.findings == []
    for clause in ("other (the run stops)", "other — the run stops"):
        form = "kind: alpha · beta · other; " + clause
        assert _domain([_if("IF-001", form)]).findings == [], clause
    constrained = _domain(
        [_if("IF-001", "kind: alpha · beta · other")],
        [_llr("LLR-001", ood="Any other kind stops the run.", constrains="IF-001")],
    )
    assert constrained.findings == []
    on_the_row = _domain(
        llrs=[_llr("LLR-001", "kind=set{a, other}", ood="Other kinds stop.")]
    )
    assert on_the_row.findings == []


def test_two_booleans_are_a_cluster_and_one_is_not():
    """Implements: TC-747"""
    two = _domain(llrs=[_llr("LLR-001", "a=bool; b=bool; n=range[0..3]")])
    assert _classes(two) == [("boolean-cluster", "LLR-001")]
    one = _domain(llrs=[_llr("LLR-001", "a=bool; n=range[0..3]")])
    assert one.findings == []
    tokens = _domain([_if("IF-001", "fast, true|false; quiet, yes/no")])
    assert _classes(tokens) == [("boolean-cluster", "IF-001")]
    words = _domain([_if("IF-001", "fast, a bool; quiet, a boolean")])
    assert _classes(words) == [("boolean-cluster", "IF-001")]
    for single in (
        "fast, a bool",
        "fast, a boolean",
        "fast, true or false",
        "quiet, set{yes, no}",
    ):
        assert _domain([_if("IF-001", single)]).findings == [], single


def test_two_whether_predicates_in_one_clause_are_a_cluster():
    """Implements: TC-747"""
    two = "request: a root, whether it is clean, whether it is staged; answer: x"
    assert _classes(_domain([_if("IF-001", two)])) == [("boolean-cluster", "IF-001")]
    apart = "request: a root, whether it is clean; answer: whether it ran"
    assert _domain([_if("IF-001", apart)]).findings == []
    one = "request: a root and whether it is clean; answer: x"
    assert _domain([_if("IF-001", one)]).findings == []


def test_a_shape_outside_the_three_classes_is_not_judged():
    """Implements: TC-747"""
    result = _domain(
        [
            _if("IF-001", "request: a repository root; answer: the findings"),
            _if("IF-002", "the form {py}, one placeholder"),
            _if("IF-003", "a list {IF id: Contract(form, home)} of homes"),
        ],
        [_llr("LLR-001", "n=range[0..9]; mode=set{a, b}"), _llr("LLR-002", "bad")],
    )
    assert result.findings == []


def test_zero_dimensions_input_is_a_notice_and_the_forms_are_still_judged():
    """Implements: TC-747"""
    result = _domain([_if("IF-001", "mode: a · a")], [_llr("LLR-001"), _llr("LLR-002")])
    assert _classes(result) == [("duplicate-label", "IF-001")]
    assert len(result.notices) == 1
    assert "0 of 2 live design row(s) declare a dimensions cell" in result.notices[0]
    assert "1 interface form(s)" in result.notices[0]
    fed = _domain([_if("IF-001", "mode: a · b")], [_llr("LLR-001", "a=bool")])
    assert fed.notices == []


def test_interfaces_with_no_form_are_a_notice():
    """Implements: TC-747"""
    result = _domain([_if("IF-001", ""), _if("IF-002", "")])
    assert any("0 of 2 live interface(s)" in n for n in result.notices)


def test_the_interfaces_check_opt_out_leaves_the_dimensions_half():
    """Implements: TC-747"""
    result = _domain(
        [_if("IF-001", "mode: a · a")],
        [_llr("LLR-001", "a=bool; b=bool")],
        interfaces_check=False,
    )
    assert _classes(result) == [("boolean-cluster", "LLR-001")]
    assert result.notices == []


# --- Check A over a tree: the effective form ----------------------------------


def _write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _component_rows(*cids):
    return "".join(
        '[component.{0}]\nname = "{0}"\ncategory = "software"\nstatus = "Drafted"\n\n'.format(
            cid
        )
        for cid in cids
    )


def _if_row(iid, owner, data, channel="file", side="consumers", far=()):
    far_cell = "".join(', "{}"'.format(f) for f in far)[2:]
    side_line = "{} = [{}]\n".format(side, far_cell) if far else ""
    return (
        '[interface.{}]\nowner = "{}"\nchannel = "{}"\n{}'
        'data = """{}"""\nversion = "v1"\nstatus = "Drafted"\n\n'.format(
            iid, owner, channel, side_line, data
        )
    )


def _repo(tmp_path, ifs="", modules=(), components=("CMP-001",), llrs=""):
    """A tree with a source root `src`, its components, interface rows and
    design rows, and `modules` [(name, docstring lines, imports)]."""
    _write(tmp_path, "docs/stack.ini", "[paths]\nsrc = src\n")
    req = "docs/requirements/"
    _write(tmp_path, req + "components.toml", _component_rows(*components))
    _write(tmp_path, req + "interfaces.toml", ifs)
    _write(tmp_path, req + "low-level-requirements.toml", llrs)
    for name, doc, imports in modules:
        body = '"""{}\n"""\n'.format("\n\n".join(doc))
        body += "".join("import {}\n".format(i) for i in imports)
        _write(
            tmp_path, "src/{}.py".format(name), body + "\n\ndef run():\n    return 0\n"
        )
    return tmp_path


def test_a_form_is_read_from_its_contract_home_not_the_stale_cell(tmp_path):
    """Implements: TC-747"""
    root = _repo(
        tmp_path,
        _if_row("IF-001", "CMP-001", "mode: off · ask · deny")
        + _if_row("IF-002", "CMP-001", "mode: off · off"),
        [
            (
                "owner",
                [
                    "The owner.",
                    "Component: CMP-001",
                    "Contracts: IF-001",
                    "Contract IF-001: mode: off · ask · Off",
                ],
                [],
            )
        ],
    )
    result = checks.domain_check(root)
    # IF-001's body states the duplicate its cell does not; IF-002 has no
    # body, so its row's cell is its form.
    assert _classes(result) == [
        ("duplicate-label", "IF-001"),
        ("duplicate-label", "IF-002"),
    ]


# --- Check A in the traceability check's output --------------------------------


def _trace_args(**over):
    args = argparse.Namespace(
        strict=True,
        strict_integrity=False,
        require_verified=False,
        no_placeholders=False,
        strict_schema=False,
        phase="",
    )
    for key, value in over.items():
        setattr(args, key, value)
    return args


def test_the_traceability_check_prints_the_advisories_and_still_passes(
    tmp_path, capsys
):
    """Implements: TC-747"""
    root = _repo(
        tmp_path,
        _if_row("IF-001", "CMP-001", "mode: off · ask · off"),
        llrs='[design.LLR-001]\nsr_refs = ["SR-001"]\ntitle = "t"\ndetail = "d"\n'
        'status = "Drafted"\nphase = 1\n',
    )
    reg = trace.load_registries(root / "docs")
    args = _trace_args()
    findings = trace.analyze(reg, args)
    assert findings.domain.findings and findings.domain.notices
    out = root / "report.md"
    trace.render_console(reg, findings, args, out, None)
    printed = capsys.readouterr().out
    assert "WARNING (advisory): domain check (duplicate-label): IF-001" in printed
    assert "WARNING (advisory): domain check: 0 of 1 live design row(s)" in printed
    assert " domain-advisories=1" in printed
    # The strict exit code reads none of it: a bag holding only check A's
    # findings and notices passes the strict run.
    alone = trace.Findings(domain=findings.domain)
    assert trace.exit_code(alone, args) == 0
    report = trace.render_report(reg, findings, args, [])
    assert "## Value-domain advisories (warn-only)" in report
    assert "domain check (duplicate-label): IF-001" in report


# --- Check C ------------------------------------------------------------------


def _mod(name, component, imports=(), extra=()):
    doc = ["Module {}.".format(name)]
    if component:
        doc.append("Component: " + component)
    return (name, doc + list(extra), list(imports))


def _matrix(report, cid):
    return next(m for m in report.components if m.component == cid)


def test_a_component_matrix_holds_its_internal_imports(tmp_path):
    """Implements: TC-748"""
    root = _repo(
        tmp_path,
        modules=[
            _mod("a1", "CMP-001", ["a2"]),
            _mod("a2", "CMP-001", ["a3"]),
            _mod("a3", "CMP-001"),
        ],
    )
    report = checks.dependency_matrices(root)
    m = _matrix(report, "CMP-001")
    assert m.modules == ("src/a1", "src/a2", "src/a3")
    assert m.edges == (("src/a1", "src/a2"), ("src/a2", "src/a3"))
    # a1 reaches a2 and a3, a2 reaches a3: three of six ordered pairs.
    assert m.propagation == 0.5
    assert not m.candidate and not m.vacuous


def test_a_one_module_component_is_vacuous(tmp_path):
    """Implements: TC-748"""
    root = _repo(
        tmp_path,
        modules=[_mod("a1", "CMP-001"), _mod("b1", "CMP-002"), _mod("b2", "CMP-002")],
        components=("CMP-001", "CMP-002"),
    )
    report = checks.dependency_matrices(root)
    assert _matrix(report, "CMP-001").vacuous
    assert not _matrix(report, "CMP-001").candidate
    assert not _matrix(report, "CMP-002").vacuous


def _glued(hub_degree):
    """Two pairs a1->a2 and b1->b2 joined through h: a2->h and h->b1, and,
    at degree three, b2->h too. Five modules: the hub threshold is three."""
    mods = [
        _mod("a1", "CMP-001", ["a2"]),
        _mod("a2", "CMP-001", ["h"]),
        _mod("h", "CMP-001", ["b1"]),
        _mod("b1", "CMP-001", ["b2"]),
        _mod("b2", "CMP-001", ["h"] if hub_degree == 3 else []),
    ]
    return mods


def test_a_hub_at_the_threshold_is_excluded_and_its_clusters_separate(tmp_path):
    """Implements: TC-748"""
    report = checks.dependency_matrices(_repo(tmp_path, modules=_glued(3)))
    m = _matrix(report, "CMP-001")
    assert checks.hub_threshold(5) == 3
    assert m.hubs == ("src/h",)
    assert m.clusters == (("src/a1", "src/a2"), ("src/b1", "src/b2"))
    assert m.candidate and m.why == "separable clusters"


def test_a_module_one_degree_below_the_threshold_is_kept(tmp_path):
    """Implements: TC-748"""
    report = checks.dependency_matrices(_repo(tmp_path, modules=_glued(2)))
    m = _matrix(report, "CMP-001")
    assert m.hubs == ()
    assert len(m.clusters) == 1 and not m.candidate


def test_the_hub_threshold_is_three_or_a_fifth_rounded_up():
    """Implements: TC-748"""
    assert [checks.hub_threshold(n) for n in (2, 15, 16, 20, 21, 56)] == [
        3,
        3,
        4,
        4,
        5,
        12,
    ]


def _chain(count, prefix="m", extra=()):
    """`count` modules m0 -> m1 -> ... in one component, then `extra`."""
    names = ["{}{}".format(prefix, i) for i in range(count)]
    mods = [
        _mod(n, "CMP-001", [names[i + 1]] if i + 1 < count else [])
        for i, n in enumerate(names)
    ]
    return mods + list(extra)


def test_an_oversized_coupled_core_is_a_candidate_and_ten_modules_are_not(tmp_path):
    """Implements: TC-748"""
    big = checks.dependency_matrices(_repo(tmp_path / "eleven", modules=_chain(11)))
    m = _matrix(big, "CMP-001")
    assert len(m.modules) == 11 and m.propagation == 0.5
    assert m.candidate and m.why == "oversized coupled core"
    ten = checks.dependency_matrices(_repo(tmp_path / "ten", modules=_chain(10)))
    assert not _matrix(ten, "CMP-001").candidate


def test_a_coupling_of_one_fifth_is_the_boundary(tmp_path):
    """Implements: TC-748"""
    # A chain of seven reaches 21 ordered pairs; z -> m6 adds one: 22 of 110
    # is exactly one fifth. Without that edge z is an isolate: 21 of 110.
    isolates = [_mod("i{}".format(i), "CMP-001") for i in range(3)]
    at = _chain(7, extra=[_mod("z", "CMP-001", ["m6"])] + isolates)
    m = _matrix(
        checks.dependency_matrices(_repo(tmp_path / "at", modules=at)), "CMP-001"
    )
    assert m.propagation == 0.2 and m.candidate
    below = _chain(7, extra=[_mod("z", "CMP-001")] + isolates)
    root = _repo(tmp_path / "below", modules=below)
    m = _matrix(checks.dependency_matrices(root), "CMP-001")
    assert m.propagation < 0.2 and not m.candidate


def test_candidates_rank_first_by_coupling_times_size(tmp_path):
    """Implements: TC-748"""
    mods = [
        _mod("a1", "CMP-001", ["a2"]),
        _mod("a2", "CMP-001"),
        _mod("b1", "CMP-001", ["b2"]),
        _mod("b2", "CMP-001"),
    ]
    mods += [_mod("c{}".format(i), "CMP-002") for i in range(2)]
    chain = [
        _mod("d{}".format(i), "CMP-003", ["d{}".format(i + 1)] if i < 10 else [])
        for i in range(11)
    ]
    root = _repo(
        tmp_path, modules=mods + chain, components=("CMP-001", "CMP-002", "CMP-003")
    )
    order = [m.component for m in checks.dependency_matrices(root).components]
    # CMP-003 (0.5 x 11) ranks above CMP-001 (two clusters, 2 of 12 pairs),
    # and the clean CMP-002 comes after both.
    assert order == ["CMP-003", "CMP-001", "CMP-002"]


def test_a_cross_component_cycle_is_reported(tmp_path):
    """Implements: TC-748"""
    root = _repo(
        tmp_path,
        modules=[
            _mod("a1", "CMP-001", ["b1"]),
            _mod("b1", "CMP-002", ["a1"]),
            _mod("c1", "CMP-003", ["a1"]),
        ],
        components=("CMP-001", "CMP-002", "CMP-003"),
    )
    report = checks.dependency_matrices(root)
    assert report.cycles == (("CMP-001", "CMP-002"),)
    assert report.edges[("CMP-001", "CMP-002")] == {"import": 1}
    assert report.edges[("CMP-002", "CMP-001")] == {"import": 1}


def test_interface_file_and_requestor_edges_join_the_component_matrix(tmp_path):
    """Implements: TC-748"""
    ifs = _if_row("IF-001", "CMP-001", "the file", far=["CMP-002"])
    ifs += _if_row(
        "IF-002",
        "CMP-001",
        "request: a; answer: b",
        channel="call",
        side="requestors",
        far=["CMP-002"],
    )
    root = _repo(
        tmp_path,
        ifs,
        [
            _mod(
                "a1",
                "CMP-001",
                extra=[
                    "Contracts: IF-001, IF-002",
                    "Contract IF-001: the file",
                    "Contract IF-002: request: a; answer: b",
                ],
            ),
            _mod("b1", "CMP-002", extra=["Consumes: IF-001", "Requests: IF-002"]),
        ],
        components=("CMP-001", "CMP-002"),
    )
    report = checks.dependency_matrices(root)
    assert report.edges == {("CMP-002", "CMP-001"): {"file": 1, "requestor": 1}}
    assert report.missing == ()
    assert all(not m.missing for m in report.components)


def test_every_missing_endpoint_is_named(tmp_path):
    """Implements: TC-748"""
    ifs = _if_row("IF-001", "CMP-001", "the untaken file", far=["CMP-002"])
    ifs += _if_row("IF-002", "CMP-001", "a row with no body", far=["CMP-003"])
    ifs += _if_row("IF-003", "CMP-001", "its own reader", far=["CMP-001"])
    root = _repo(
        tmp_path,
        ifs,
        [
            _mod("a1", "CMP-001", ["ghost_helpers"]),
            _mod("a2", "CMP-001", ["loose"]),
            _mod("loose", None),
            _mod("b1", "CMP-002"),
            _mod("c1", "CMP-003", extra=["Consumes: IF-002"]),
        ],
        components=("CMP-001", "CMP-002", "CMP-003"),
    )
    # Two modules share the stem `ghost_helpers`: the import names neither.
    twin = '"""Twin.\n\nComponent: CMP-001\n"""\n'
    _write(root, "src/one/ghost_helpers.py", twin)
    _write(root, "src/two/ghost_helpers.py", twin)
    report = checks.dependency_matrices(root)
    owner = _matrix(report, "CMP-001")
    text = "\n".join(owner.missing + report.missing)
    assert "unresolved import: src/a1 imports ghost_helpers" in text
    assert "unclassified module: src/loose" in text
    assert "untaken endpoint: IF-001 consumers CMP-002" in text
    assert "non-module home: IF-002" in text
    assert "untaken endpoint: IF-003 consumers CMP-001, the owner's own" in text


def test_only_in_tree_imports_are_read_and_the_unresolved_ones_named(tmp_path):
    """Implements: TC-748"""
    root = _repo(
        tmp_path,
        modules=[
            _mod(
                "a1",
                "CMP-001",
                ["a2", "pkg.absent", "twin", "json", "os.path", "requests"],
            ),
            _mod("a2", "CMP-001"),
        ],
    )
    head = '"""{}.\n\nComponent: CMP-001\n"""\n'
    # `pkg` is a scanned package with no module `absent`; two modules share
    # the stem `twin`; `from .. import a1` climbs past the top of the tree.
    _write(root, "src/pkg/b1.py", head.format("B1"))
    _write(root, "src/one/twin.py", head.format("Twin"))
    _write(root, "src/two/twin.py", head.format("Twin"))
    _write(
        root,
        "src/a3.py",
        head.format("A3")
        + "\nfrom collections import OrderedDict\nfrom .. import a1\n",
    )
    report = checks.dependency_matrices(root)
    m = _matrix(report, "CMP-001")
    assert m.edges == (("src/a1", "src/a2"),)
    assert m.missing == (
        "unresolved import: src/a1 imports pkg.absent",
        "unresolved import: src/a1 imports twin",
        "unresolved import: src/a3 imports ..a1",
    )
    assert report.edges == {} and report.missing == ()
    block = _suggest().arch_suggestions_block(root)
    for line in m.missing:
        assert line in block, line


def test_the_matrices_never_change_the_strict_checks(tmp_path):
    """Implements: TC-748"""
    root = _repo(tmp_path, modules=_glued(3))
    lines = checks.matrix_lines(checks.dependency_matrices(root))
    assert any("CMP-001" in line and "candidate" in line for line in lines)
    reg = trace.load_registries(root / "docs")
    args = _trace_args()
    assert trace.exit_code(trace.analyze(reg, args), args) == 0


# --- the dashboard: the How-SW tab's advisory section ------------------------------


def _suggest():
    """The dashboard's suggestion view, imported the way the facade imports
    it (a module of the rendering package)."""
    from rendering import traj_arch_suggest

    return traj_arch_suggest


def test_the_suggestion_section_shows_both_checks_as_advice(tmp_path):
    """Implements: TC-747, TC-748"""
    root = _repo(
        tmp_path,
        _if_row("IF-001", "CMP-001", "mode: off · ask · off", far=["CMP-002"]),
        modules=_glued(3) + [_mod("b9", "CMP-002")],
        components=("CMP-001", "CMP-002"),
        llrs='[design.LLR-001]\nsr_refs = ["SR-001"]\ntitle = "t"\ndetail = "d"\n'
        'status = "Drafted"\nphase = 1\n',
    )
    block = _suggest().arch_suggestions_block(root)
    assert "<h2>Architecture suggestions (advisory)</h2>" in block
    assert "never a gate" in block
    assert "docs/rubrics/architecture-decomposition.md" in block
    assert "Value domains (check A): 1 finding(s)" in block
    assert "duplicate-label 1, undeclared-catchall 0, boolean-cluster 0" in block
    assert "domain check (duplicate-label): IF-001" in block
    assert "0 of 1 live design row(s) declare a dimensions cell" in block
    assert "Component dependency matrices (check C): 1 candidate(s)" in block
    assert "CMP-001 — 5 modules, propagation cost" in block
    assert "candidate: separable clusters" in block
    assert "Hubs excluded: src/h" in block
    assert "Cluster 1: src/a1, src/a2" in block
    # The grid: row a1 imports column a2.
    assert "1 .x...\n2 ....x\n3 ...x.\n4 ....x\n5 ..x..\n\n1 src/a1" in block
    assert "untaken endpoint: IF-001 consumers CMP-002" in block
    assert "CMP-002: 1 module(s), vacuous" in block


def test_the_section_renders_a_row_per_component_then_the_edges_and_cycles(
    tmp_path,
):
    """Implements: TC-748"""
    root = _repo(
        tmp_path,
        modules=[
            _mod("a1", "CMP-001", ["a2", "b1"]),
            _mod("a2", "CMP-001"),
            _mod("b1", "CMP-002", ["a2"]),
            _mod("c1", "CMP-003", ["a1"]),
            _mod("loose", None),
        ],
        components=("CMP-001", "CMP-002", "CMP-003"),
    )
    block = _suggest().arch_suggestions_block(root)
    table = (
        "<table><tr><th>Component</th><th>Modules</th><th>Import edges</th>"
        "<th>Propagation cost</th><th>Clusters</th><th>Candidate</th>"
        "<th>Endpoints not placed</th></tr>"
    )
    rows = (
        "<tr><td>CMP-001</td><td>2</td><td>1</td><td>0.50</td><td>1</td>"
        "<td></td><td>0</td></tr>"
        "<tr><td>CMP-002</td><td>1</td><td>0</td><td></td><td>0</td>"
        "<td></td><td>0</td></tr>"
        "<tr><td>CMP-003</td><td>1</td><td>0</td><td></td><td>0</td>"
        "<td></td><td>0</td></tr>"
    )
    assert table + rows + "</table>" in block
    # The summary rows, then each component's body, the two vacuous ones
    # included, then the component-level edges, the cycle and the module in no
    # component, in that order, each rendered once.
    marks = [
        table,
        "CMP-001 — 2 modules, propagation cost 0.50",
        "<li>CMP-002: 1 module(s), vacuous</li>",
        "<li>CMP-003: 1 module(s), vacuous</li>",
        "edge CMP-001 -&gt; CMP-002: import 1",
        "edge CMP-002 -&gt; CMP-001: import 1",
        "edge CMP-003 -&gt; CMP-001: import 1",
        "cycle: CMP-001 &lt;-&gt; CMP-002",
        "unclassified module: src/loose",
    ]
    for mark in marks:
        assert block.count(mark) == 1, mark
    at = [block.index(mark) for mark in marks]
    assert at == sorted(at)


def test_an_unresolved_import_alone_keeps_the_section(tmp_path):
    """Implements: TC-748"""
    root = _repo(
        tmp_path,
        modules=[_mod("a1", "CMP-001", ["pkg.absent"])],
        components=("CMP-001", "CMP-002"),
    )
    _write(root, "src/pkg/b1.py", '"""B1.\n\nComponent: CMP-002\n"""\n')
    report = checks.dependency_matrices(root)
    assert all(m.vacuous for m in report.components) and report.missing == ()
    block = _suggest().arch_suggestions_block(root)
    assert "CMP-001: 1 module(s), vacuous" in block
    assert "unresolved import: src/a1 imports pkg.absent" in block


def test_nothing_to_suggest_renders_nothing(tmp_path):
    """Implements: TC-747, TC-748"""
    root = _repo(tmp_path, modules=[_mod("a1", "CMP-001")])
    assert _suggest().arch_suggestions_block(root) == ""


def test_the_dashboard_carries_the_section_on_its_architecture_tab(tmp_path):
    """Implements: TC-747, TC-748"""
    make_repo(tmp_path)
    _write(tmp_path, "docs/stack.ini", "[paths]\nsrc = src\n")
    _write(
        tmp_path,
        "docs/requirements/components.toml",
        _component_rows("CMP-001"),
    )
    for name, doc, imports in _glued(3):
        body = '"""{}\n"""\n'.format("\n\n".join(doc))
        body += "".join("import {}\n".format(i) for i in imports)
        _write(
            tmp_path, "src/{}.py".format(name), body + "\n\ndef run():\n    return 0\n"
        )
    proc = gen(tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    page = html_of(tmp_path)
    panel = page[page.index('id="sw"') :]
    panel = panel[: panel.index("</section>")]
    assert "<h2>Architecture suggestions (advisory)</h2>" in panel
    assert "candidate: separable clusters" in panel


def test_a_vacuous_owner_still_names_its_unplaced_endpoints(tmp_path):
    """Implements: TC-748"""
    root = _repo(
        tmp_path / "owner",
        _if_row("IF-001", "CMP-001", "the untaken file", far=["CMP-002"]),
        modules=[_mod("a1", "CMP-001"), _mod("b1", "CMP-002")],
        components=("CMP-001", "CMP-002"),
    )
    report = checks.dependency_matrices(root)
    owner = _matrix(report, "CMP-001")
    assert owner.vacuous and owner.missing
    lines = checks.matrix_lines(report)
    assert (
        "  untaken endpoint: IF-001 consumers CMP-002, which no file has taken"
        " with a role tag" in lines
    )
    block = _suggest().arch_suggestions_block(root)
    assert "CMP-001: 1 module(s), vacuous" in block
    assert "untaken endpoint: IF-001 consumers CMP-002" in block
    stray = _repo(
        tmp_path / "stray",
        modules=[_mod("a1", "CMP-001"), _mod("loose", None)],
    )
    block = _suggest().arch_suggestions_block(stray)
    assert "unclassified module: src/loose" in block
