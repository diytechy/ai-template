"""TC-204 — the direct test on SR-163 ("Every shipped file maps to a stakeholder
outcome"), owned by WI-543 under OI-72's ruling (docs/log.md 2026-08-31).

SR-163 is mechanism-first: the shipped-file inventory (`bootstrap.MAPPING`) may
carry a requirement reference as a tolerant third element, and a checker
(`gen_arch_map.mapping_purpose_findings`) runs the four finding classes over it
under a declared warn-vs-gate policy. This module proves the CHECKER catches
each of the four classes on a planted scaffold — remove a file, plant a bogus
reference, leave a bare pair, and add a stale exclusion — so the test claims
exactly what it exercises. Its pass over the independently enumerated REAL
DELIVERY UNIVERSE is the standing every-file-maps evidence.
"""

import pytest
from conftest import ROOT, SCRIPTS, load_script

pytestmark = pytest.mark.smoke

bootstrap = load_script("bootstrap")
gen_arch_map = load_script("gen_arch_map")


# ── a tiny synthetic spine the resolver can be graded against, no I/O ──
SR_BY_ID = {
    "SR-900": {"SR-ID": "SR-900", "SN-Refs": "SN-900"},  # resolves to a live need
    "SR-901": {"SR-ID": "SR-901", "SN-Refs": "SN-404"},  # cites a dead need
}
SN_IDS = {"SN-900"}


def _findings_by_class(findings):
    out = {}
    for cls, dst, detail in findings:
        out.setdefault(cls, []).append(dst)
    return out


# ── the tolerant cell ──


def test_mapping_entries_reads_pairs_and_triples_tolerantly():
    """Implements: TC-718"""
    entries = bootstrap.mapping_entries()
    # every row normalizes to source, destination, reference and file class; a
    # bare pair yields ref None.
    assert all(len(e) == 4 for e in entries)
    refs = [e.ref for e in entries]
    assert None in refs, "a bare pair must survive as ref=None (no flag day)"
    assert any(ref is not None for ref in refs), "the burn-down has begun"


def test_mapping_entries_matches_the_raw_mapping_rows():
    """Implements: TC-718"""
    # The reader adds no rows and drops none — it only normalizes arity.
    assert len(bootstrap.mapping_entries()) == len(bootstrap.MAPPING)
    for (src, dst, ref, file_class), row in zip(
        bootstrap.mapping_entries(), bootstrap.MAPPING
    ):
        assert (src, dst) == (row[0], row[1])
        assert ref == (row[2] if len(row) > 2 else None)
        assert file_class == (row[3] if len(row) > 3 else None)


# ── the boundary class and the Trust ruling (WI-1028) ──

manifest = load_script("bootstrap_manifest", SCRIPTS / "kitlib")


def test_an_entry_reads_with_its_boundary_class_and_the_set_is_its_destinations():
    """Implements: TC-718"""
    rows = [
        ("a.template", "docs/a"),
        ("b.template", "docs/b", "SR-900"),
        ("c.template", "docs/c.toml", None, "boundary"),
        ("d.template", "d.cmd", "SR-900", "boundary"),
    ]
    entries, findings = manifest.parse_mapping(rows)
    assert findings == []
    assert [(e.dst, e.ref, e.file_class) for e in entries] == [
        ("docs/a", None, None),
        ("docs/b", "SR-900", None),
        ("docs/c.toml", None, "boundary"),
        ("d.cmd", "SR-900", "boundary"),
    ]
    assert manifest.boundary_destinations(rows) == frozenset({"docs/c.toml", "d.cmd"})
    assert manifest.boundary_sources(rows) == frozenset({"c.template", "d.template"})


def test_an_unknown_class_is_a_finding_and_the_entry_is_not_a_boundary_file():
    """Implements: TC-718"""
    rows = [
        ("a.template", "docs/a", None, "code"),
        ("b.template", "docs/b", None, "Boundary"),
        ("c.template", "docs/c", None, ""),
        ("d.template", "docs/d", None, 7),
        ("e.template", "docs/e", None, None),
    ]
    entries, findings = manifest.parse_mapping(rows)
    assert [e.dst for e in entries] == [
        "docs/a",
        "docs/b",
        "docs/c",
        "docs/d",
        "docs/e",
    ]
    assert all(e.file_class is None for e in entries)
    assert [(cls, where) for cls, where, _detail in findings] == [
        ("malformed_entry", "docs/a"),
        ("malformed_entry", "docs/b"),
        ("malformed_entry", "docs/c"),
        ("malformed_entry", "docs/d"),
    ]
    assert manifest.boundary_destinations(rows) == frozenset()
    assert manifest.manifest_findings(rows) == findings


def test_a_malformed_entry_is_a_finding_and_is_left_out():
    """Implements: TC-718"""
    rows = [
        ("only-one",),
        ("a", "b", None, "boundary", "extra"),
        "not-a-tuple",
        ("", "docs/x"),
        ("x.template", 5),
        ("y.template", "docs/y", 12),
        ("w.template", "docs/w", "not an id", "boundary"),
        ("z.template", "docs/z", None, "boundary"),
        ("v.template", "docs/v", "SR-404", "boundary"),
    ]
    entries, findings = manifest.parse_mapping(rows)
    # A reference that is an id but resolves to nothing is the checker's
    # warn-class unresolved reference, never a malformed entry.
    assert [e.dst for e in entries] == ["docs/z", "docs/v"]
    assert [where for _cls, where, _detail in findings] == [
        "entry 1",
        "entry 2",
        "entry 3",
        "entry 4",
        "entry 5",
        "entry 6",
        "entry 7",
    ]
    assert {cls for cls, _w, _d in findings} == {"malformed_entry"}
    assert manifest.boundary_destinations(rows) == frozenset({"docs/z", "docs/v"})


def test_the_checker_gates_a_malformed_entry():
    """Implements: TC-718"""
    policy = gen_arch_map.MAPPING_FINDING_POLICY
    assert policy["malformed_entry"] == "gate"
    planted = [("malformed_entry", "entry 3", "is not a tuple")]
    findings = gen_arch_map.mapping_purpose_findings(
        [("clean.tmpl", "docs/clean", "SR-900", "boundary")],
        present=lambda _dst: True,
        sr_by_id=SR_BY_ID,
        sn_ids=SN_IDS,
        manifest_findings=planted,
    )
    assert findings == planted
    lines, ok = gen_arch_map.mapping_purpose_report(findings)
    assert not ok
    assert "mapping purpose: malformed_entry — 1 finding(s) [GATE]" in lines
    assert "mapping purpose: GATE malformed_entry — entry 3 (is not a tuple)" in lines


# Every registry, template, configuration file and launcher the kit ships is a
# boundary file; the scripts, their package, the shell implementation scripts
# and the commit hooks are code. The duplicate finder's PowerShell helper
# (WI-1153) is part of its package, so code too.
_CODE_SHELL = {
    "scripts/setup.sh",
    "scripts/setup.ps1",
    "scripts/check.sh",
    "scripts/check.ps1",
    "scripts/duplicates/ps_helper.ps1",
}


def test_every_registry_template_configuration_and_launcher_entry_is_a_boundary_file():
    """Implements: TC-718"""
    assert manifest.manifest_findings() == []
    for e in manifest.mapping_entries():
        code = (
            e.dst.endswith(".py")
            or e.dst.startswith(".githooks/")
            or e.dst in _CODE_SHELL
        )
        assert e.file_class == (None if code else "boundary"), e
    boundary = manifest.boundary_destinations()
    for dst in (
        "docs/requirements/low-level-requirements.toml",
        "docs/test/test-cases.toml",
        "docs/stack.ini",
        "docs/process.toml",
        "docs/stage",
        "prompts/spine-questions.md",
        "run.cmd",
        "agent-resume.sh",
        "scripts/onboard.cmd",
        "scripts/dev-setup.ps1",
        ".github/workflows/check.yml",
    ):
        assert dst in boundary, dst
    assert "scripts/trace.py" not in boundary
    assert ".githooks/pre-commit" not in boundary


def test_the_copy_pass_reads_the_inventory_through_its_reader(tmp_path, monkeypatch):
    """Implements: TC-718"""
    # The scaffolder's copy pass is a consumer of the same reader: a malformed
    # entry is left out rather than crashing the pass, and an entry with an
    # unknown class still ships (the class decides naming, not delivery).
    plan = bootstrap.ScaffoldPlan(
        stack="python",
        omit=frozenset(),
        agent_choice="none",
        agents=[],
        domain="any",
        skills=[],
        gate_policy="attended",
        push_policy="operator",
        privacy_check="false",
        force=False,
        dry_run=True,
    )
    monkeypatch.setattr(
        bootstrap._kitmanifest,
        "MAPPING",
        [
            ("AGENTS.template.md", "AGENTS.md", None, "boundary"),
            ("broken",),
            ("GLOSSARY.md", "docs/planted-glossary.md", None, "Boundary"),
        ],
    )
    outcome = bootstrap.copy_kit_files(tmp_path, plan)
    assert {"AGENTS.md", "docs/planted-glossary.md"} <= set(outcome.created)
    assert "docs/process.md" not in outcome.created
    assert outcome.missing == []


# ── the resolver, the SR-163 join in one direction ──


def test_resolve_reference_accepts_a_live_join():
    assert (
        gen_arch_map.resolve_requirement_reference("SR-900", SR_BY_ID, SN_IDS) is None
    )


def test_resolve_reference_rejects_a_missing_sr():
    reason = gen_arch_map.resolve_requirement_reference("SR-404", SR_BY_ID, SN_IDS)
    assert reason and "no live system specification" in reason


def test_resolve_reference_rejects_an_sr_with_no_live_need():
    reason = gen_arch_map.resolve_requirement_reference("SR-901", SR_BY_ID, SN_IDS)
    assert reason and "no live stakeholder need" in reason


def test_resolve_reference_rejects_an_empty_reference():
    assert gen_arch_map.resolve_requirement_reference("", SR_BY_ID, SN_IDS)


# ── the checker catches each of the four classes, on a planted scaffold ──


def _plant_scaffold():
    """One synthetic inventory carrying exactly one defect of each class, plus a
    clean control row, and the environment facts to grade them against."""
    entries = [
        ("clean.tmpl", "docs/clean", "SR-900"),  # control: mapped + present
        ("bare.tmpl", "docs/bare", None),  # UNMAPPED FILE (bare pair)
        ("bogus.tmpl", "docs/bogus", "SR-404"),  # UNRESOLVED REFERENCE
        ("gone.tmpl", "docs/gone", "SR-900"),  # MISSING FILE (dest absent)
    ]
    present_set = {"docs/clean", "docs/bare", "docs/bogus", "docs/present-exclusion"}
    absences = {
        "docs/present-exclusion": "backfilled; the exclusion is now STALE",
        "docs/legit-absence": "genuinely not shipped here",
        "docs/live-claim": "LIFECYCLE: present only while work is claimed",
    }
    # docs/live-claim is present AND lifecycle-marked — the bite: not stale.
    present_set.add("docs/live-claim")
    findings = gen_arch_map.mapping_purpose_findings(
        entries,
        present=lambda dst: dst in present_set,
        sr_by_id=SR_BY_ID,
        sn_ids=SN_IDS,
        declared_absences=absences,
    )
    return _findings_by_class(findings)


def test_checker_catches_unmapped_file():
    """Implements: TC-204"""
    assert "docs/bare" in _plant_scaffold().get("unmapped_file", [])


def test_checker_catches_unresolved_reference():
    """Implements: TC-204"""
    assert "docs/bogus" in _plant_scaffold().get("unresolved_reference", [])


def test_checker_catches_missing_file():
    """Implements: TC-204"""
    assert "docs/gone" in _plant_scaffold().get("missing_file", [])


def test_checker_catches_stale_entry():
    """Implements: TC-204"""
    assert "docs/present-exclusion" in _plant_scaffold().get("stale_entry", [])


def test_checker_clears_the_control_row():
    # The mapped-and-present row raises nothing — no false positive.
    for cls, dsts in _plant_scaffold().items():
        assert "docs/clean" not in dsts, "control row wrongly flagged {}".format(cls)


def test_stale_arm_exempts_the_lifecycle_marker():
    """Implements: TC-204"""
    # A present, LIFECYCLE-marked exclusion is a legal state, never stale;
    # a legitimately-absent exclusion never fires either.
    stale = _plant_scaffold().get("stale_entry", [])
    assert "docs/live-claim" not in stale
    assert "docs/legit-absence" not in stale


# ── the declared warn-vs-gate policy ──


def test_policy_is_warn_first_for_the_reference_classes():
    """Implements: TC-204"""
    policy = gen_arch_map.MAPPING_FINDING_POLICY
    assert policy["unmapped_file"] == "warn"
    assert policy["unresolved_reference"] == "warn"
    assert policy["missing_file"] == "gate"
    assert policy["stale_entry"] == "gate"


def test_report_gates_only_on_gate_classed_findings():
    # A warn-only inventory passes; one gate-class finding fails it.
    warn_only = [
        ("unmapped_file", "docs/a", "x"),
        ("unresolved_reference", "docs/b", "y"),
    ]
    _lines, ok = gen_arch_map.mapping_purpose_report(warn_only)
    assert ok
    gated = warn_only + [("missing_file", "docs/c", "z")]
    _lines, ok = gen_arch_map.mapping_purpose_report(gated)
    assert not ok


def test_generated_output_inherits_its_generator_mapping():
    """Implements: TC-204"""
    delivery = (
        {"generator.tmpl"},
        {},
        (),
        (("generator.tmpl", "docs/generated"),),
    )
    findings = gen_arch_map.mapping_purpose_findings(
        [("generator.tmpl", "scripts/generator", "SR-900")],
        present=lambda _dst: True,
        sr_by_id=SR_BY_ID,
        sn_ids=SN_IDS,
        delivery=delivery,
    )
    assert not [f for f in findings if f[1] == "docs/generated"]


# ── the standing evidence: checker over the REAL delivery universe, every run ──


def _real_mapping_findings():
    # Drive the ONE delivered path — the same `mapping_purpose_over_repo` the
    # `--mapping-purpose` CLI mode runs — so the standing evidence and the shipped
    # command grade the real inventory through identical code, not two copies.
    return gen_arch_map.mapping_purpose_over_repo(ROOT)


def test_real_mapping_has_no_gate_class_findings():
    """Implements: TC-204"""
    # The every-file-maps standing evidence: over the physical package, MAPPING,
    # conditional/generated deliveries and exclusions, no gate finding survives.
    # Unmapped entries remain warn-only — the burn-down, not a failure.
    findings = _real_mapping_findings()
    gate = [
        (cls, dst, detail)
        for cls, dst, detail in findings
        if gen_arch_map.MAPPING_FINDING_POLICY.get(cls) == "gate"
    ]
    assert not gate, "SR-163 gate-class finding(s) over the real MAPPING: {}".format(
        gate
    )


def test_every_filled_reference_resolves():
    """Implements: TC-204"""
    # Each reference the burn-down has filled must resolve SR -> live need;
    # an unresolved one is the class the checker exists to surface.
    sr_by_id, sn_ids = gen_arch_map.load_spine_index(ROOT)
    unresolved = []
    for _src, dst, ref, _cls in bootstrap.mapping_entries():
        if ref is None:
            continue
        reason = gen_arch_map.resolve_requirement_reference(ref, sr_by_id, sn_ids)
        if reason:
            unresolved.append((dst, ref, reason))
    assert not unresolved, "filled reference(s) do not resolve: {}".format(unresolved)


def test_burndown_has_begun_and_the_baseline_is_measurable():
    # The reference cell is a burn-down: some rows are filled, most remain, and
    # the remaining count is exactly the unmapped-warning tally.
    entries = bootstrap.mapping_entries()
    filled = [e for e in entries if e[2] is not None]
    assert filled, "no reference has been filled — the burn-down has not begun"
    mapped_destinations = {e.dst for e in entries}
    unmapped = [
        dst
        for cls, dst, _d in _real_mapping_findings()
        if cls == "unmapped_file" and dst in mapped_destinations
    ]
    assert len(unmapped) == len(entries) - len(filled)


def test_delivery_census_classifies_every_physical_package_source():
    """Implements: TC-204"""
    sources, exclusions, conditional, _generated = bootstrap.delivery_inventory()
    classified = {e.src for e in bootstrap.mapping_entries()}
    classified.update(exclusions)
    classified.update(src for src, _dst in conditional)
    assert sources == classified


def test_the_delivery_census_walks_the_package_tree_and_not_the_inventory(
    monkeypatch,
):
    """The independent universe is the package tree itself: emptying the
    inventory leaves the census's sources unchanged.

    Implements: TC-204
    """
    from kitlib import bootstrap_manifest

    sources = bootstrap.delivery_inventory()[0]
    assert "scripts/trace.py" in sources
    monkeypatch.setattr(bootstrap_manifest, "MAPPING", [])
    assert bootstrap.mapping_entries() == []
    assert bootstrap.delivery_inventory()[0] == sources


def test_the_delivery_census_excludes_bytecode_caches(tmp_path, monkeypatch):
    """Over a planted kit tree, the census's sources are its physical files
    without the bytecode caches: a file of any suffix inside a cache
    directory, and a compiled file outside one, are both left out.

    Implements: TC-204
    """
    for rel in (
        "scripts/tool.py",
        "scripts/__pycache__/sentinel.py",
        "__pycache__/tool.cpython-311.pyc",
        "scripts/loose.pyc",
    ):
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")
    monkeypatch.setattr(bootstrap, "KIT", tmp_path)
    assert bootstrap.delivery_inventory()[0] == {"scripts/tool.py"}


def test_the_census_reasons_each_exclusion_and_names_each_outputs_generator():
    """Every exclusion carries its reason, a this-repo skill's files with that
    scope as the reason; each kit-scope skill materializes once per agent's
    skills directory; and each generated output a fresh scaffold writes names
    the generator source it inherits its reference from.

    Implements: TC-204
    """
    sources, exclusions, conditional, generated = bootstrap.delivery_inventory()
    assert exclusions and all(reason.strip() for reason in exclusions.values())
    scoped = sorted(
        s for s, r in exclusions.items() if r.startswith("scope: this-repo")
    )
    assert scoped and all(s.startswith("skills/") for s in scoped)
    assert "skills/coordinator-cycle/SKILL.md" in scoped
    for spec in bootstrap.AGENTS.values():
        if spec.get("hooks_src"):
            assert (spec["hooks_src"], spec["hooks_dst"]) in conditional
    kit_skill = "skills/antidote/SKILL.md"
    assert sorted(dst for src, dst in conditional if src == kit_skill) == sorted(
        "{}/antidote/SKILL.md".format(spec["skills_dir"])
        for spec in bootstrap.AGENTS.values()
    )
    assert (
        "knowledge/web-rendering.md",
        "docs/knowledge/web-rendering.md",
    ) in conditional
    for pair in (
        ("LICENSE", "docs/kit-license"),
        ("scripts/bootstrap.py", "docs/kit-version"),
        ("scripts/trace.py", "docs/test/report.md"),
        ("scripts/gen_open_items.py", "docs/open-items.html"),
    ):
        assert pair in generated, pair
    kept = {dst for src, dst in generated if src == "scripts/bootstrap.py"}
    assert set(bootstrap.GITKEEP_DIRS) <= kept
    assert all(src in sources for src, _dst in generated)
