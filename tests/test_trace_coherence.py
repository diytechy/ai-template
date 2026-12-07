"""The checker's cross-row coherence rules, and the two typed bags around them
(WI-483 slice 4, program shape item 5 — the engine splits).

`trace.analyze` was 553 lines at C901 complexity 50: the join rules, the carrier
sweeps, the delivery filter, the status criterion and the assembly of a 37-field
result, in one function, with `Registries` and `Findings` as EMPTY classes
populated as attribute bags. This file guards what the split bought:

  * the rules are reachable and testable on their own, one tier at a time,
    without loading a registry off disk;
  * the emission ORDER the report and the console compare is a property of the
    composer rather than of where an `append` happened to sit;
  * `Registries` is frozen and total, so no field springs into existence at a
    call site (the two `getattr(reg, ..., [])` defensive reads that shape used
    to force are gone) and nothing downstream may mutate what LOADING produced;
  * `Findings` is the mutable half, and its list defaults are PER INSTANCE — the
    classic dataclass trap, and the one that would silently make two analyses
    share a findings list;
  * `AnalysisFlags` is the engine's config, so a non-CLI caller no longer forges
    an `argparse.Namespace` to pass four booleans;
  * `coherence.py` imports no sibling of `scripts/`, which is what keeps the
    join rules below the module that composes them.

The BEHAVIOUR of every rule here is unchanged and is already covered end to end
by `tests/test_trace.py` and `tests/test_trace_rules.py`; the split was proven
byte-identical by a before/after compare of the console, `test/report.md` and
the gap census. These tests are about the boundary, not about re-asserting the
rules through a second door.

Implements: TC-225
"""

import ast
import dataclasses
import pathlib

import pytest
from conftest import SCRIPTS, load_script

pytestmark = pytest.mark.smoke


@pytest.fixture(scope="module")
def coherence():
    return load_script("coherence")


@pytest.fixture(scope="module")
def trace():
    return load_script("trace")


def _sr(sid, **cells):
    row = {"SR-ID": sid, "Status": "Accepted", "VerificationMethod": "Test"}
    row.update(cells)
    return row


# --- the rules, one tier at a time -------------------------------------------


def test_the_orphan_rules_emit_sr_then_llr_then_tc_then_sn(coherence):
    """Implements: TC-197"""
    # The order is what the report and the console compare, so it is a
    # property of the composer and not of where an append happened to sit.
    srs = [_sr("SR-001", **{"SN-Refs": "SN-001"})]
    llrs = [{"LLR-ID": "LLR-001", "SR-Refs": "", "Status": "Accepted"}]
    tcs = [{"TC-ID": "TC-001", "Verifies": "", "Status": "Accepted"}]
    orphans, ids = coherence.spine_orphan_findings(
        srs, llrs, tcs, [], {"SR-001"}, {"LLR-001"}, {"SN-001", "SN-002"}, set()
    )
    kinds = [f.split()[0] for f in orphans]
    assert kinds == sorted(kinds, key=["SR", "LLR", "TC", "SN"].index)
    # Every finding contributed its at-fault id, and nothing else did.
    assert ids == {"SR-001", "LLR-001", "TC-001", "SN-002"}


def test_a_drafted_row_stands_the_child_rules_down_but_not_its_sn_link(coherence):
    """Implements: TC-197"""
    drafted = _sr("SR-002", Status="Drafted")
    orphans, _ = coherence.spine_orphan_findings(
        [drafted], [], [], [], {"SR-002"}, set(), {"SN-001"}, set()
    )
    assert orphans[0] == "SR SR-002 links no SN (every SR needs >=1 SN-Ref)"
    assert not [f for f in orphans if f.startswith("SR SR-002 has no")]


def test_off_spine_backlinks_resolve_against_ids_only(coherence):
    """Implements: TC-197"""
    # A design row names no file (WI-1023), so a budget's Refs resolve against
    # requirement and design-row ids alone, and a file path is unknown.
    targets = {"SR-001", "LLR-001"}
    assert (
        coherence.budget_backlink_findings(
            [{"PB-ID": "PB-001", "Refs": "SR-001; LLR-001"}], targets
        )
        == []
    )
    assert coherence.budget_backlink_findings(
        [{"PB-ID": "PB-004", "Refs": "scripts/thing.py"}], targets
    ) == ["PB PB-004 references unknown scripts/thing.py"]
    assert coherence.budget_backlink_findings(
        [{"PB-ID": "PB-002", "Refs": ""}], targets
    )
    assert coherence.budget_backlink_findings(
        [{"PB-ID": "PB-003", "Refs": "SR-999"}], targets
    )
    assert coherence.delegation_findings(
        [{"REPO-ID": "REPO-001", "DelegatedSRs": "SR-999"}], {"SR-001"}
    )


def test_each_join_reports_its_own_finding(coherence):
    """Implements: TC-197"""
    srs = [_sr("SR-001", **{"SN-Refs": "SN-001"})]
    llrs = [{"LLR-ID": "LLR-001", "SR-Refs": "", "Status": "Accepted"}]
    tcs = [
        {"TC-ID": "TC-001", "Verifies": "IF-001", "Status": "Accepted"},
        {"TC-ID": "TC-002", "Verifies": "SR-001; SR-404", "Status": "Accepted"},
    ]
    orphans, _ids = coherence.spine_orphan_findings(
        srs,
        llrs,
        tcs,
        [{"IF-ID": "IF-001"}],
        {"SR-001"},
        {"LLR-001"},
        {"SN-001", "SN-002"},
        set(),
    )
    for line in (
        "SR SR-001 has no LLR",
        "LLR LLR-001 has no SR parent",
        "LLR LLR-001 has no test (TC)",
        "TC TC-001 cites only seam id(s)",
        "TC TC-002 references unknown SR-404",
        "SN SN-002 has no SR",
    ):
        assert any(o.startswith(line) for o in orphans), (line, orphans)
    # A seam id beside a spine id supplements it: no seam-only finding.
    assert not [o for o in orphans if o.startswith("TC TC-002 cites only")]
    cmps = [{"CMP-ID": "CMP-001", "PartOf": "CMP-404", "SupersededBy": "CMP-405"}]
    assert coherence.component_membership_findings(
        cmps,
        [{"IF-ID": "IF-001", "Component": "CMP-406"}],
        [],
        [{"ASSET-ID": "ASSET-001", "Component": "CMP-407"}],
    ) == [
        "CMP CMP-001 PartOf references unknown CMP-404",
        "CMP CMP-001 SupersededBy references unknown CMP-405",
        "IF IF-001 Component tag references unknown CMP-406",
        "ASSET ASSET-001 Component tag references unknown CMP-407",
    ]


def test_component_membership_is_checked_from_the_primitive_side(coherence):
    """Implements: TC-197"""
    cmps = [{"CMP-ID": "CMP-001", "PartOf": "", "SupersededBy": ""}]
    assert coherence.component_membership_findings(cmps, [], [], []) == []
    bad = coherence.component_membership_findings(
        cmps, [], [{"PART-ID": "PART-001", "Component": "CMP-404"}], []
    )
    assert bad == ["PART PART-001 Component tag references unknown CMP-404"]
    # An empty component registry disarms the membership half entirely (a
    # project that declares no components tags nothing).
    assert (
        coherence.component_membership_findings(
            [], [], [{"PART-ID": "PART-001", "Component": "CMP-404"}], []
        )
        == []
    )


def test_the_knowledge_ref_resolves_only_the_pack_prefix(tmp_path, coherence):
    """Implements: TC-197"""
    (tmp_path / "knowledge").mkdir()
    (tmp_path / "knowledge" / "real.md").write_text("pack", encoding="utf-8")
    rows = [
        {"CMP-ID": "CMP-001", "Knowledge": "docs/knowledge/real"},
        {"CMP-ID": "CMP-002", "Knowledge": "https://example.test/thing"},
        {"CMP-ID": "CMP-003", "Knowledge": "docs/knowledge/missing"},
    ]
    out = coherence.knowledge_pack_advisories(rows, tmp_path)
    assert len(out) == 1 and "CMP-003" in out[0]
    # Containment: a traversal ref never resolves outside the pack root.
    escape = coherence.knowledge_pack_advisories(
        [{"CMP-ID": "CMP-004", "Knowledge": "docs/knowledge/../../etc/passwd"}],
        tmp_path,
    )
    assert len(escape) == 1


def test_the_phase_scope_always_covers_the_foundation_phase(coherence):
    """Implements: TC-197"""
    srs = [_sr("SR-001", Phase="1"), _sr("SR-002", Phase="5")]
    scope = coherence.PhaseScope.of(srs, "5")
    assert scope.covers(srs[0]), "the minimum phase is in scope for every filter"
    assert scope.covers(srs[1])
    assert not scope.covers(_sr("SR-003", Phase="3"))
    # A blank Phase is downstream-compat and always in scope; no filter covers all.
    assert scope.covers(_sr("SR-004", Phase=""))
    assert coherence.PhaseScope.of(srs, "").covers(_sr("SR-005", Phase="3"))


def test_the_status_criterion_defers_out_of_phase_and_stands_down_for_drafted(
    coherence,
):
    """Implements: TC-197"""
    srs = [
        _sr("SR-001", Status="Implemented", Phase="1"),
        _sr("SR-002", Status="Drafted", Phase="1"),
        _sr("SR-003", Status="Implemented", Phase="7"),
    ]
    findings, deferred = coherence.status_criterion_findings(
        srs, coherence.PhaseScope.of(srs, "1")
    )
    assert len(findings) == 1 and "SR-001" in findings[0]
    assert len(deferred) == 1 and "SR-003" in deferred[0]


# --- the typed bags ----------------------------------------------------------


def test_registries_is_frozen_and_total(trace):
    """Implements: TC-197"""
    reg = trace.load_registries(pathlib.Path("docs"))
    assert dataclasses.is_dataclass(reg)
    with pytest.raises(dataclasses.FrozenInstanceError):
        reg.srs = []
    # TOTAL: the loader fills every declared field, so no reader needs a
    # `getattr(reg, name, default)` to survive a bag that was never populated.
    for f in dataclasses.fields(reg):
        assert getattr(reg, f.name) is not None or f.name == "sn_md"


def test_the_loader_is_the_only_construction_site_of_registries():
    """Implements: TC-197"""
    # A frozen record is only a guarantee while the loader is the one place
    # that fills it; a second construction site is a second schema.
    sites = []
    for path in sorted(pathlib.Path(SCRIPTS).rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = node.func
                name = getattr(fn, "id", None) or getattr(fn, "attr", None)
                if name == "Registries":
                    sites.append("{}:{}".format(path.name, node.lineno))
    assert len(sites) == 1, "Registries is constructed at " + "; ".join(sites)


def test_findings_list_defaults_are_per_instance(trace):
    """Implements: TC-197"""
    # The dataclass trap this bag would otherwise walk into: two analyses
    # sharing one findings list. `field(default_factory=list)`, not `= []`.
    a, b = trace.Findings(), trace.Findings()
    a.watermark_advisories.append("x")
    assert b.watermark_advisories == []
    assert a.orphan_ids is not b.orphan_ids


def test_the_two_post_analyze_fields_are_declared_not_conjured(trace):
    """Implements: TC-197"""
    # `watermark_advisories` and `snapshot_findings` are filled AFTER analyze
    # returns, because their rules read the filesystem and git. That is real
    # mutable runtime state and it is DECLARED, so a reader of the class knows
    # the fields exist before some later line invents them.
    names = {f.name for f in dataclasses.fields(trace.Findings)}
    assert {"watermark_advisories", "snapshot_findings"} <= names


def test_analysis_flags_takes_a_record_or_a_namespace(trace):
    """Implements: TC-197"""
    import argparse

    ns = argparse.Namespace(
        phase="2", require_verified=True, no_placeholders=False, strict_schema=True
    )
    flags = trace.AnalysisFlags.of(ns)
    assert (flags.phase, flags.require_verified, flags.strict_schema) == (
        "2",
        True,
        True,
    )
    assert trace.AnalysisFlags.of(flags) is flags, "of() is idempotent"
    assert dataclasses.is_dataclass(flags) and not flags.no_placeholders


def test_no_caller_forges_an_argparse_namespace_for_the_engine():
    """Implements: TC-197"""
    # The reason AnalysisFlags exists: census.gap_census imported argparse to
    # build a four-field Namespace, because the CLI namespace WAS the config
    # type. A future caller reaching for the same trick should fail here.
    tree = ast.parse(pathlib.Path(SCRIPTS, "census.py").read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            assert not any(a.name == "argparse" for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert node.module != "argparse"
    assert "AnalysisFlags" in pathlib.Path(SCRIPTS, "census.py").read_text(
        encoding="utf-8"
    )


# --- the boundary ------------------------------------------------------------


def test_the_coherence_rules_import_no_sibling_of_scripts():
    """Implements: TC-197"""
    # What keeps the join rules BELOW the engine that composes them. kitlib is
    # allowed (it is the shipped row vocabulary); a sibling is not.
    tree = ast.parse(pathlib.Path(SCRIPTS, "coherence.py").read_text(encoding="utf-8"))
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            imported.add(node.module.split(".")[0])
    siblings = {p.stem for p in pathlib.Path(SCRIPTS).glob("*.py")} - {"coherence"}
    assert not (imported & siblings), "coherence.py reached for " + str(
        imported & siblings
    )


# The calls that read the filesystem, by the name called.
_FS_READS = frozenset(
    {
        "open",
        "is_file",
        "is_dir",
        "exists",
        "read_text",
        "read_bytes",
        "glob",
        "rglob",
        "iterdir",
        "stat",
        "walk",
        "listdir",
        "scandir",
    }
)


def _module_functions(tree):
    """The module's functions and its classes' methods."""
    defs = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    classes = [c for c in tree.body if isinstance(c, ast.ClassDef)]
    return defs + [m for c in classes for m in c.body if isinstance(m, ast.FunctionDef)]


def _called_name(call):
    func = call.func
    return func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)


def _reads_the_filesystem(fn):
    calls = (n for n in ast.walk(fn) if isinstance(n, ast.Call))
    return any(_called_name(c) in _FS_READS for c in calls)


def test_the_knowledge_ref_is_the_rules_one_filesystem_read():
    """Implements: TC-197"""
    tree = ast.parse((SCRIPTS / "coherence.py").read_text(encoding="utf-8"))
    where = {fn.name for fn in _module_functions(tree) if _reads_the_filesystem(fn)}
    assert where == {"knowledge_pack_advisories"}, where


def test_trace_re_exports_every_moved_name(trace, coherence):
    """Implements: TC-197"""
    # The move cost no caller a line: trace.py still answers to each name, and
    # to the SAME object rather than to a re-implementation.
    for name in (
        "spine_orphan_findings",
        "budget_backlink_findings",
        "delegation_findings",
        "component_membership_findings",
        "knowledge_pack_advisories",
        "status_criterion_findings",
        "PhaseScope",
        "_repo_id",
    ):
        moved = getattr(trace, name)
        # Identity is not the test: `load_script` loads each module fresh, so
        # the two fixtures hold different objects for the same source. What
        # matters is that trace answers to the name and that the definition
        # lives in coherence.py, not in a re-implementation up here.
        assert moved is not None, name
        assert getattr(moved, "__module__", "coherence") == "coherence", name


def test_analyze_is_a_composer_and_stays_one():
    """Implements: TC-197"""
    # The regression this slice exists to prevent: rules accreting back into
    # the engine. `analyze` is measured, not described — if it grows past the
    # composer it now is, that is the 553-line function coming back.
    tree = ast.parse(pathlib.Path(SCRIPTS, "trace.py").read_text(encoding="utf-8"))
    fn = next(
        n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "analyze"
    )
    span = fn.end_lineno - fn.lineno + 1
    assert span <= 240, "analyze is {} lines (was 553; composer budget 240)".format(
        span
    )
    # And no nested def: C901 charges one to its enclosing function, which is
    # exactly how this engine's number got to 50.
    assert not [
        n for n in ast.walk(fn) if isinstance(n, ast.FunctionDef) and n is not fn
    ]


# --- TC-225: a test case evidencing assumptions (SR-197, LLR-229) -------------
# A test case may name, in `Assumption-Refs`, the domain assumptions it
# evidences, in place of or beside the requirements and design rows in
# `Verifies`. The citation rule reads both cells; the schema rule requires
# `Verifies` only on a case that names no assumption.


def _tc(tid, verifies="", assumptions=None, **cells):
    row = {
        "TC-ID": tid,
        "Verifies": verifies,
        "Level": "Unit",
        "Method": "Call it.",
        "Tier": "Smoke",
        "Expected": "It answers.",
        "Automated": "Yes",
        "Evidence": "tests/test_it.py",
        "Status": "Accepted",
    }
    if assumptions is not None:
        row["Assumption-Refs"] = assumptions
    row.update(cells)
    return row


def test_a_case_naming_only_assumptions_is_valid_and_not_an_orphan(coherence):
    tcs = [_tc("TC-001", assumptions="DA-001")]
    assert coherence.tc_citation_findings(tcs, {"SR-001"}, [], {"DA-001"}) == []
    orphans, ids = coherence.spine_orphan_findings(
        [_sr("SR-001")],
        [],
        tcs + [_tc("TC-002", "SR-001")],
        [],
        {"SR-001"},
        set(),
        set(),
        set(),
        da_ids={"DA-001"},
    )
    assert not [f for f in orphans if "TC-001" in f], orphans
    assert "TC-001" not in ids


@pytest.mark.parametrize("empty", [None, "", "  "])
def test_a_case_naming_nothing_is_reported_verifying_nothing(coherence, empty):
    tcs = [_tc("TC-003", "", assumptions=empty)]
    assert coherence.tc_citation_findings(tcs, {"SR-001"}, [], {"DA-001"}) == [
        ("TC-003", "TC TC-003 verifies nothing")
    ]


def test_a_case_naming_an_undeclared_assumption_fails_naming_the_case(coherence):
    tcs = [_tc("TC-004", "SR-001", assumptions="DA-001;DA-009")]
    out = coherence.tc_citation_findings(tcs, {"SR-001"}, [], {"DA-001"})
    assert len(out) == 1, out
    tid, finding = out[0]
    assert tid == "TC-004"
    assert "TC-004" in finding and "DA-009" in finding and "DA-001" not in finding
    # With no assumptions registry at all, every citation is undeclared.
    assert coherence.tc_citation_findings(tcs, {"SR-001"}, [], set())


def test_the_schema_rule_requires_verifies_only_without_assumption_refs(trace):
    neither = _tc("TC-005", "")
    alone = _tc("TC-006", "", assumptions="DA-001")
    assert "Verifies" not in trace.REQUIRED_FIELDS["TC"]
    assert trace._tc_verifies_required(neither)
    assert not trace._tc_verifies_required(alone)
    assert trace.schema_findings("TC", [neither]) == [
        "TC TC-005 has empty required field Verifies"
    ]
    assert trace.schema_findings("TC", [alone]) == []
    # A case naming both is held to nothing extra.
    assert trace.schema_findings("TC", [_tc("TC-007", "SR-001", "DA-001")]) == []


def test_the_verifies_rule_is_a_conditional_rule_beside_the_evidence_rule(trace):
    """Both conditional rules of the schema check judge one case: naming no
    assumption, an automated case citing no evidence and naming nothing owes
    both cells; naming an assumption, it owes its evidence alone."""
    bare = _tc("TC-008", "", Evidence="")
    findings = trace.schema_findings("TC", [bare])
    assert findings[0] == "TC TC-008 has empty required field Verifies", findings
    assert len(findings) == 2 and "cites no Evidence" in findings[1], findings
    evidencing = _tc("TC-009", "", "DA-001", Evidence="")
    findings = trace.schema_findings("TC", [evidencing])
    assert len(findings) == 1 and "cites no Evidence" in findings[0], findings


def test_the_template_example_case_carries_the_assumption_reference():
    import tomllib

    from conftest import KIT

    spine = load_script("spine_carrier")
    migrate = load_script("migrate_carrier")
    template = tomllib.loads(
        (KIT / "registries" / "test-cases.template.toml").read_text(encoding="utf-8")
    )
    assert "assumption_refs" in template["test"]["TC-000"]
    assert "assumption_refs" in spine.REGISTRY_KEYS["TC-ID"]
    assert spine.SPINE_COLUMN["assumption_refs"] == "Assumption-Refs"
    assert "Assumption-Refs" in migrate.REF_COLS
