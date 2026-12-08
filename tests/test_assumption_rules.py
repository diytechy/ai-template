"""The assumption tier's rules, called on in-memory rows (TC-219, TC-220,
TC-221, TC-224, TC-228, TC-233, and the pure rules behind TC-235 and TC-238).

`assumption_rules.py` is a pure join module beside `frame_rules.py`: it reads
no file, so every rule here is driven with plain row dicts in the carrier's
column names. The checker-level contract (which pipe each finding rides, the
exit code, the watermark, the scaffold's blank form) is pinned separately in
`tests/test_assumptions_registry.py`, which drives `trace.py` over scaffolds.

A domain assumption is a claim about the world a requirement's argument relies
on (SR-191), a surrogate is a stand-in for an outside party in tests (SR-192),
each requirement cites its assumptions or records why it needs none (SR-193)
and declares its form (SR-194), and an assumption nothing cites or nothing
could falsify is reported (SR-196). An assumption carries no evidence level
(operator ruling 2026-10-02): one shown false is listed with everything relying on
it (SR-201), and the release gate reads its standing (SR-206).

The tier's two reach rules ride here too, on the same in-memory rows: an
assumption lands where each stakeholder it serves is, directly or through a
party that mediates for it (SR-195, TC-223), and a need met in operation has a
requirement or an assumption reaching an operation crossing (SR-188, TC-214).
The one frame rule they need, a recorded mediation resolving, is
`frame_rules.mediation_findings`, called here beside them. Which pipe those
three join is pinned here too, by calling `trace.analyze` in-process on an
empty registry: no scaffold, no subprocess.

Implements: TC-214, TC-219, TC-220, TC-221, TC-223, TC-224, TC-228, TC-233, TC-238, TC-246
"""

import ast
import copy
import dataclasses
import datetime
import re
import tomllib

import pytest

from conftest import KIT, SCRIPTS, load_script

pytestmark = pytest.mark.smoke

CARRIER = load_script("spine_carrier")
MIGRATE = load_script("migrate_carrier")
ACCEPTANCE = load_script("acceptance_record")
import kitlib.spine as SPINE  # noqa: E402  (after the load above puts scripts/ on the path)


@pytest.fixture(scope="module")
def rules():
    """The module under test, loaded once. A fixture rather than a module-level
    load, so a missing module fails every case on its own line."""
    return load_script("assumption_rules")


# --- the frame and the rows the cases share ----------------------------------

EXTS = [{"EXT-ID": "EXT-001"}, {"EXT-ID": "EXT-002"}]
BIFS = [
    {"B-ID": "B-01", "Entity": "EXT-001"},
    {"B-ID": "B-02", "Entity": "EXT-002"},
]


def _da(did="DA-001", **cells):
    row = {
        "DA-ID": did,
        "EffectAt": "B-01",
        "Assumption": "A reviewer reads the brief before accepting.",
        "HoldsWhen": "The brief is short enough to read in one sitting.",
        "Obstacle": "The brief grows past what one sitting reads.",
        "Falsifier": "An acceptance recorded before the brief was opened.",
        "Status": "Drafted",
        "Standing": "active",
    }
    row.update(cells)
    return row


def _sur(sid="SUR-001", **cells):
    row = {
        "SUR-ID": sid,
        "Name": "Scripted reviewer",
        "Emulates": "EXT-001",
        "Description": "A model run reading the brief in place of a person.",
        "Status": "Drafted",
    }
    row.update(cells)
    return row


def _sr(sid, **cells):
    row = {"SR-ID": sid, "SN-Refs": "SN-001"}
    row.update(cells)
    return row


def _named(lines, *needles):
    return [line for line in lines if all(n in line for n in needles)]


# --- TC-219: surrogate_findings (SR-192, LLR-221) ------------------------------


def test_a_surrogate_emulating_a_declared_entity_passes(rules):
    das = [_da(RealizedBy="SUR-001")]
    assert rules.surrogate_findings([_sur()], das, EXTS, BIFS) == ([], [])


@pytest.mark.parametrize("party", ["EXT-009", "CMP-001", "IF-001"])
def test_an_undeclared_or_non_entity_party_fails_naming_the_surrogate(rules, party):
    """Only a declared entity resolves in `Emulates`: an unknown entity id and
    a component or interface id fail alike."""
    das = [_da(RealizedBy="SUR-001")]
    failures, _advisories = rules.surrogate_findings(
        [_sur(Emulates=party)], das, EXTS, BIFS
    )
    assert _named(failures, "SUR-001", party), failures


def test_an_empty_emulates_list_fails_naming_the_surrogate(rules):
    das = [_da(RealizedBy="SUR-001")]
    for empty in ("", "  "):
        failures, _advisories = rules.surrogate_findings(
            [_sur(Emulates=empty)], das, EXTS, BIFS
        )
        assert _named(failures, "SUR-001", "Emulates"), failures


@pytest.mark.parametrize("cell", ["Name", "Description", "Status"])
def test_a_surrogate_missing_a_required_cell_fails_naming_it(rules, cell):
    row = _sur()
    del row[cell]
    failures, _advisories = rules.surrogate_findings(
        [row], [_da(RealizedBy="SUR-001")], EXTS, BIFS
    )
    assert _named(failures, "SUR-001", cell), failures


def test_the_surrogate_required_cells_are_the_stated_four(rules):
    assert rules.SUR_REQUIRED == ("Name", "Emulates", "Description", "Status")


def test_a_fidelity_assumption_naming_an_undeclared_surrogate_fails_naming_it(rules):
    failures, _advisories = rules.surrogate_findings(
        [_sur()], [_da(RealizedBy="SUR-009")], EXTS, BIFS
    )
    assert _named(failures, "DA-001", "SUR-009"), failures


def test_a_fidelity_assumption_landing_off_its_surrogates_parties_fails(rules):
    """DA-001 lands on B-02, a crossing of EXT-002, while its surrogate emulates
    EXT-001 only: the stand-in answers for a party the assumption never
    reaches."""
    failures, _advisories = rules.surrogate_findings(
        [_sur()], [_da(EffectAt="B-02", RealizedBy="SUR-001")], EXTS, BIFS
    )
    assert _named(failures, "DA-001", "SUR-001"), failures
    assert all(f.startswith("assumption DA-001 ") for f in failures), failures


def test_a_fidelity_assumption_landing_on_an_emulated_partys_crossing_passes(rules):
    both = _sur(Emulates="EXT-001;EXT-002")
    das = [_da(EffectAt="B-02", RealizedBy="SUR-001")]
    assert rules.surrogate_findings([both], das, EXTS, BIFS) == ([], [])


def test_a_fidelity_assumption_with_one_emulated_landing_among_several_passes(rules):
    """It fails only when NONE of its landing crossings belongs to an emulated
    party: B-01 is EXT-001's, which SUR-001 emulates, so landing on B-02 as
    well does not make it fail."""
    das = [_da(EffectAt="B-01;B-02", RealizedBy="SUR-001")]
    assert rules.surrogate_findings([_sur()], das, EXTS, BIFS) == ([], [])


def test_a_fidelity_assumption_names_exactly_one_surrogate(rules):
    surs = [_sur(), _sur("SUR-002")]
    failures, _advisories = rules.surrogate_findings(
        surs, [_da(RealizedBy="SUR-001;SUR-002")], EXTS, BIFS
    )
    assert _named(failures, "DA-001", "SUR-001", "SUR-002"), failures


def test_a_surrogate_no_assumption_names_is_one_advisory(rules):
    surs = [_sur(), _sur("SUR-002")]
    failures, advisories = rules.surrogate_findings(
        surs, [_da(RealizedBy="SUR-001")], EXTS, BIFS
    )
    assert failures == []
    assert len(advisories) == 1 and "SUR-002" in advisories[0], advisories


def test_a_surrogate_status_outside_the_vocabulary_fails_the_integrity_floor(rules):
    """The failure is the surrogate rule's, and the tier composes every
    surrogate failure into the always-on integrity class, not the frame class
    `--strict` alone reads."""
    surs = [_sur(Status="Bananas")]
    das = [_da(RealizedBy="SUR-001")]
    failures, _advisories = rules.surrogate_findings(surs, das, EXTS, BIFS)
    assert _named(failures, "SUR-001", "Bananas"), failures
    frame, integrity, _advisories = rules.assumption_tier_findings(
        [], das, surs, EXTS, BIFS
    )
    assert _named(integrity, "SUR-001", "Bananas"), integrity
    assert not _named(frame, "SUR-001"), frame


# --- TC-220: classification and citations (SR-193, LLR-222, LLR-223) ----------

DAS = [_da("DA-001"), _da("DA-002")]


def test_each_requirement_is_classified_by_its_citations_and_its_waiver(rules):
    srs = [
        _sr("SR-001", **{"DA-Refs": "DA-001;DA-002"}),
        _sr("SR-002", Coincident="The requirement's output is the outcome."),
        _sr("SR-003"),
        _sr("SR-004", **{"DA-Refs": "DA-001", "Coincident": "Both, by mistake."}),
    ]
    assert rules.classify_srs(srs, DAS) == {
        "SR-001": "bridged",
        "SR-002": "coincident",
        "SR-003": "unclassified",
        "SR-004": "both",
    }
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert failures == []
    assert not _named(advisories, "SR-001") and not _named(advisories, "SR-002")
    assert len(_named(advisories, "SR-003")) == 1, advisories
    assert len(_named(advisories, "SR-004")) == 1, advisories
    assert _named(advisories, "SR-004", "contradict", "keep the one that is true")
    assert len(advisories) == 2, advisories


def test_unclassified_advisory_explains_every_missing_classification(rules):
    _failures, advisories = rules.sr_classification_advisories([_sr("SR-001")], DAS)
    message = advisories[0]
    assert "cites no assumption in DA-Refs" in message
    assert "names no sibling requirement in Delivered-With" in message
    assert "records no Coincident waiver" in message
    assert "why its own specification alone delivers its needs" in message


def test_a_requirement_naming_declared_siblings_with_a_shared_need_is_joint(rules):
    srs = [
        _sr(
            "SR-001",
            **{"SN-Refs": "SN-001", "Delivered-With": "SR-002;SR-003"},
        ),
        _sr("SR-002", **{"SN-Refs": "SN-001"}),
        _sr("SR-003", **{"SN-Refs": "SN-001;SN-002"}),
    ]
    assert "joint" in rules.SR_CLASSES
    assert rules.classify_srs(srs, DAS)["SR-001"] == "joint"
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert not _named(failures, "SR-001"), failures
    assert not _named(advisories, "SR-001"), advisories


def test_a_joint_requirement_may_also_cite_its_own_assumptions(rules):
    srs = [
        _sr(
            "SR-001",
            **{
                "SN-Refs": "SN-001",
                "DA-Refs": "DA-001",
                "Delivered-With": "SR-002",
            },
        ),
        _sr("SR-002", **{"SN-Refs": "SN-001", "DA-Refs": "DA-002"}),
    ]
    assert rules.classify_srs(srs, DAS)["SR-001"] == "joint"
    # Joint delivery does not inherit a sibling's assumptions: the one
    # derivation still reads only each requirement's direct citations.
    assert rules.da_citing_srs(srs) == {
        "DA-001": ["SR-001"],
        "DA-002": ["SR-002"],
    }


def test_a_joint_requirement_with_a_coincident_waiver_is_reported(rules):
    srs = [
        _sr(
            "SR-001",
            **{
                "SN-Refs": "SN-001",
                "Delivered-With": "SR-002",
                "Coincident": "Its own specification delivers the need.",
            },
        ),
        _sr("SR-002", **{"SN-Refs": "SN-001"}),
    ]
    assert rules.classify_srs(srs, DAS)["SR-001"] == "joint"
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert not _named(failures, "SR-001"), failures
    assert len(_named(advisories, "SR-001", "Coincident")) == 1, advisories
    assert _named(advisories, "SR-001", "contradicts", "keep the one that is true")


def test_a_joint_requirement_naming_an_undeclared_sibling_fails(rules):
    srs = [
        _sr(
            "SR-001",
            **{"SN-Refs": "SN-001", "Delivered-With": "SR-009"},
        )
    ]
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert len(_named(failures, "SR-001", "SR-009")) == 1, failures
    assert "SR-001" not in rules.classify_srs(srs, DAS)
    assert advisories == []


def test_a_joint_requirement_and_sibling_with_no_shared_need_are_reported(rules):
    srs = [
        _sr(
            "SR-001",
            **{"SN-Refs": "SN-001", "Delivered-With": "SR-002"},
        ),
        _sr("SR-002", **{"SN-Refs": "SN-002"}),
    ]
    assert rules.classify_srs(srs, DAS)["SR-001"] == "unclassified"
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert failures == []
    assert len(_named(advisories, "SR-001", "SR-002", "need")) == 1, advisories


def test_one_shared_sibling_makes_a_mixed_sibling_list_joint(rules):
    srs = [
        _sr(
            "SR-001",
            **{"SN-Refs": "SN-001", "Delivered-With": "SR-002;SR-003"},
        ),
        _sr("SR-002", **{"SN-Refs": "SN-001"}),
        _sr("SR-003", **{"SN-Refs": "SN-002"}),
    ]
    assert rules.classify_srs(srs, DAS)["SR-001"] == "joint"
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert failures == []
    assert len(_named(advisories, "SR-001", "SR-003", "need")) == 1, advisories


@pytest.mark.parametrize("empty", ["", "   "])
def test_an_empty_or_whitespace_citation_counts_as_absent(rules, empty):
    srs = [_sr("SR-001", **{"DA-Refs": empty})]
    assert rules.classify_srs(srs, DAS) == {"SR-001": "unclassified"}
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert failures == [] and len(_named(advisories, "SR-001")) == 1, advisories


@pytest.mark.parametrize("empty", ["", "   "])
def test_an_empty_or_whitespace_joint_list_counts_as_absent(rules, empty):
    srs = [_sr("SR-001", **{"Delivered-With": empty})]
    assert rules.classify_srs(srs, DAS) == {"SR-001": "unclassified"}
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert failures == [] and len(_named(advisories, "SR-001")) == 1, advisories


def test_a_citation_naming_an_undeclared_assumption_fails_naming_the_requirement(
    rules,
):
    srs = [_sr("SR-001", **{"DA-Refs": "DA-001;DA-009"})]
    failures, advisories = rules.sr_classification_advisories(srs, DAS)
    assert _named(failures, "SR-001", "DA-009"), failures
    assert "SR-001" not in rules.classify_srs(srs, DAS)
    assert advisories == []


def test_an_assumptions_needs_are_derived_from_the_requirements_citing_it(rules):
    srs = [
        _sr("SR-001", **{"SN-Refs": "SN-001", "DA-Refs": "DA-001"}),
        _sr("SR-002", **{"SN-Refs": "SN-002;SN-003", "DA-Refs": "DA-001;DA-002"}),
        _sr("SR-003", **{"SN-Refs": "SN-004"}),
    ]
    before = copy.deepcopy(srs)
    citing = rules.da_citing_srs(srs)
    assert citing == {"DA-001": ["SR-001", "SR-002"], "DA-002": ["SR-002"]}
    by_id = {r["SR-ID"]: r for r in srs}
    served = {
        did: {sn for sid in sids for sn in SPINE.refs(by_id[sid]["SN-Refs"])}
        for did, sids in citing.items()
    }
    assert served == {
        "DA-001": {"SN-001", "SN-002", "SN-003"},
        "DA-002": {"SN-002", "SN-003"},
    }
    # The need link stays on the requirement: nothing is rewritten, and the
    # assumption's schema has no cell a need could be recorded in.
    assert srs == before
    assert not {"sn_refs", "needs"} & set(SPINE.OFFSPINE_KEYS["DA-ID"])


def test_the_citing_map_keeps_row_order_names_each_row_once_and_skips_the_example(
    rules,
):
    """The one derivation of an assumption's citing requirements: in row
    order, a requirement citing an assumption twice listed once, the
    template's example requirement contributing nothing, and a requirement
    citing no assumption appearing nowhere."""
    srs = [
        _sr("SR-000", **{"DA-Refs": "DA-001"}),
        _sr("SR-002", **{"DA-Refs": "DA-001;DA-001"}),
        _sr("SR-003"),
        _sr("SR-001", **{"DA-Refs": "DA-002;DA-001"}),
    ]
    assert rules.da_citing_srs(srs) == {
        "DA-001": ["SR-002", "SR-001"],
        "DA-002": ["SR-001"],
    }


def test_no_assumptions_registry_makes_every_call_vacuous(rules):
    srs = [_sr("SR-001"), _sr("SR-002", **{"DA-Refs": "DA-009"})]
    assert rules.classify_srs(srs, []) == {}
    assert rules.sr_classification_advisories(srs, []) == ([], [])
    assert rules.uncited_assumption_advisories([], srs) == []
    assert rules.assumption_tier_findings(srs, [], [], EXTS, BIFS) == ([], [], [])


def test_the_template_example_requirement_carries_both_new_keys():
    template = tomllib.loads(
        (KIT / "registries" / "system-requirements.template.toml").read_text(
            encoding="utf-8"
        )
    )
    example = template["requirement"]["SR-000"]
    assert {"da_refs", "coincident", "delivered_with"} <= set(example), sorted(example)
    for key in ("da_refs", "coincident", "delivered_with", "form"):
        assert key in SPINE.SPINE_TIER_KEYS["SR-ID"], key


def test_the_requirements_citation_keys_map_to_their_columns_and_list_cells():
    """Citations and siblings are id lists, the waiver free text; the waiver's
    one key is the interface tier's too, read through the same column."""
    assert CARRIER.SPINE_COLUMN["da_refs"] == "DA-Refs"
    assert CARRIER.SPINE_COLUMN["delivered_with"] == "Delivered-With"
    assert CARRIER.SPINE_COLUMN["coincident"] == "Coincident"
    assert {"DA-Refs", "Delivered-With"} <= MIGRATE.REF_COLS
    assert "Coincident" not in MIGRATE.REF_COLS
    assert "coincident" in SPINE.OFFSPINE_KEYS["IF-ID"]
    columns = [k for k, v in CARRIER.REGISTRY_COLUMN.items() if v == "Coincident"]
    assert columns == ["coincident"], columns


def test_the_joint_delivery_argument_is_accepted_content_and_citations_traced():
    """Changing Delivered-With or the waiver re-opens the requirement's
    acceptance; changing its assumption citations does not."""
    rel = "docs/requirements/system-requirements.toml"
    assert {"Delivered-With", "Coincident"} <= ACCEPTANCE.SPINE_ACCEPTED_CELLS[rel]
    assert "DA-Refs" in ACCEPTANCE.SPINE_TRACED_CELLS[rel]
    assert ACCEPTANCE.spine_cell_class(rel, "Delivered-With") == "accepted"
    assert ACCEPTANCE.spine_cell_class(rel, "DA-Refs") == "traced"


# --- TC-221: the form cell (SR-194, LLR-224) -----------------------------------


def test_the_three_forms_are_declared_once_in_the_schema_module():
    assert SPINE.FORM_VALUES == ("interface", "assumption", "cross-cutting")


@pytest.mark.parametrize("form", ["interface", "assumption", "cross-cutting"])
def test_each_of_the_three_forms_passes(rules, form):
    assert rules.sr_form_findings([_sr("SR-001", Form=form)]) == ([], [])


def test_a_requirement_with_no_form_is_one_advisory_naming_it(rules):
    failures, advisories = rules.sr_form_findings([_sr("SR-001")])
    assert failures == []
    assert len(advisories) == 1 and "SR-001" in advisories[0], advisories


def test_a_form_outside_the_three_fails_the_integrity_class_naming_the_row(rules):
    srs = [_sr("SR-001", Form="behavioural")]
    failures, advisories = rules.sr_form_findings(srs)
    assert _named(failures, "SR-001", "behavioural"), failures
    assert advisories == []
    frame, integrity, _advisories = rules.assumption_tier_findings(
        srs, DAS, [], EXTS, BIFS
    )
    assert _named(integrity, "SR-001", "behavioural"), integrity
    assert not _named(frame, "behavioural"), frame


def test_with_no_assumptions_registry_no_form_is_asked_for(rules):
    """The rule itself asks every requirement; the TIER asks only once the
    registry holds a real assumption row, so the vacuity lives where the tier
    is composed. The template's `-000` example is no adoption."""
    srs = [_sr("SR-001"), _sr("SR-002", Form="behavioural")]
    failures, advisories = rules.sr_form_findings(srs)
    assert _named(failures, "SR-002") and _named(advisories, "SR-001")
    for das in ([], [_da("DA-000")]):
        assert rules.assumption_tier_findings(srs, das, [], EXTS, BIFS) == (
            [],
            [],
            [],
        ), das
    _frame, integrity, advisories = rules.assumption_tier_findings(
        srs, DAS, [], EXTS, BIFS
    )
    assert _named(integrity, "SR-002", "behavioural"), integrity
    assert _named(advisories, "SR-001", "Form"), advisories


def test_the_form_key_is_the_form_column_and_ships_on_the_example_requirement():
    """The carrier reads `form` as `Form` and the converter writes it back, and
    the template's example requirement carries it so the blank form shows it."""
    assert CARRIER.SPINE_COLUMN["form"] == "Form"
    assert MIGRATE.KEY["Form"] == "form"
    template = tomllib.loads(
        (KIT / "registries" / "system-requirements.template.toml").read_text(
            encoding="utf-8"
        )
    )
    assert template["requirement"]["SR-000"].get("form") in SPINE.FORM_VALUES


def test_the_checker_routes_a_bad_form_to_the_floor_and_the_rest_to_the_warn_pipe(
    trace, tmp_path
):
    """Composed by the traceability check: a form outside the three is a
    failure in the always-on integrity class and in no other list; a missing
    form, an uncited assumption and one with no falsifier each ride the warn
    pipe alone."""
    blank = _da("DA-002")
    del blank["Falsifier"]
    srs = [
        _sr("SR-001", Form="behavioural", **{"DA-Refs": "DA-001"}),
        _sr("SR-002", **{"DA-Refs": "DA-001"}),
    ]
    findings = _analyzed(
        trace, tmp_path, srs=srs, das=[_da("DA-001"), blank], exts=EXTS, bifs=BIFS
    )
    bad = _named(findings.integrity, "SR-001", "behavioural")
    assert len(bad) == 1, findings.integrity
    assert _pipes_holding(findings, bad[0]) == ["integrity"]
    warn = findings.interface_advisories
    for needles in (("SR-002", "Form"), ("DA-002", "cite"), ("DA-002", "falsif")):
        lines = _named(warn, *needles)
        assert len(lines) == 1, (needles, warn)
        assert _pipes_holding(findings, lines[0]) == ["interface_advisories"]


# --- TC-224: uncited and falsifier-less assumptions (SR-196, LLR-228) ----------


@pytest.mark.parametrize("status", ["Drafted", "Accepted"])
def test_an_assumption_no_requirement_cites_is_reported_once(rules, status):
    das = [_da("DA-001", Status=status), _da("DA-002", Status=status)]
    srs = [_sr("SR-001", **{"DA-Refs": "DA-001"})]
    advisories = rules.uncited_assumption_advisories(das, srs)
    assert len(advisories) == 1 and "DA-002" in advisories[0], advisories


@pytest.mark.parametrize("status", ["Drafted", "Accepted"])
def test_an_assumption_with_no_falsifier_is_reported_once(rules, status):
    blank = _da("DA-002", Status=status)
    del blank["Falsifier"]
    das = [_da("DA-001", Status=status), blank, _da("DA-003", Falsifier="  ")]
    advisories = rules.no_falsifier_advisories(das)
    assert len(advisories) == 2, advisories
    assert _named(advisories, "DA-002") and _named(advisories, "DA-003")


@pytest.mark.parametrize("status", ["Drafted", "Accepted"])
def test_a_cited_assumption_with_a_falsifier_produces_nothing(rules, status):
    das = [_da("DA-001", Status=status)]
    srs = [_sr("SR-001", **{"DA-Refs": "DA-001"})]
    assert rules.uncited_assumption_advisories(das, srs) == []
    assert rules.no_falsifier_advisories(das) == []


def test_neither_report_moves_the_strict_exit(rules):
    """Both reports ride the warn pipe: the tier routes them to its advisories,
    never to the frame or integrity class a strict exit reads."""
    blank = _da("DA-001")
    del blank["Falsifier"]
    frame, integrity, advisories = rules.assumption_tier_findings(
        [_sr("SR-001", Form="interface", Coincident="Its output is the outcome.")],
        [blank],
        [],
        EXTS,
        BIFS,
    )
    assert frame == [] and integrity == [], (frame, integrity)
    assert _named(advisories, "DA-001", "cite"), advisories
    assert _named(advisories, "DA-001", "falsif"), advisories


# --- the tier's applies-when (SR-191) ------------------------------------------


def test_with_no_crossing_declared_the_whole_tier_is_vacuous(rules):
    """Implements: TC-217"""
    broken = _da(EffectAt="B-09", Status="Bananas", RealizedBy="SUR-009")
    srs = [_sr("SR-001", **{"DA-Refs": "DA-404"}, Form="behavioural")]
    assert rules.assumption_row_findings([broken], []) == []
    assert rules.assumption_tier_findings(
        srs, [broken], [_sur(Emulates="EXT-404")], [], []
    ) == ([], [], [])


def test_the_example_rows_are_inert(rules):
    example = _da("DA-000", EffectAt="B-000", Status="Bananas")
    assert rules.assumption_row_findings([example], BIFS) == []
    sur = _sur("SUR-000", Emulates="EXT-000", Status="Bananas")
    assert rules.surrogate_findings([sur], [example], EXTS, BIFS) == ([], [])


def test_with_no_crossing_declared_an_assumption_with_no_falsifier_reports_nothing(
    rules,
):
    """The falsifier rule is one the tier composes beside the assumption row
    rule: beside a declared crossing an assumption declaring no falsifier is
    one advisory, and with no crossing declared the same row reports nothing.

    Implements: TC-217
    """
    bare = _da("DA-001")
    del bare["Falsifier"]
    srs = [_sr("SR-001", Form="interface", **{"DA-Refs": "DA-001"})]
    _frame, _integrity, framed = rules.assumption_tier_findings(
        srs, [bare], [], EXTS, BIFS
    )
    assert _named(framed, "DA-001", "Falsifier"), framed
    assert rules.assumption_tier_findings(srs, [bare], [], EXTS, []) == ([], [], [])


def test_no_rule_of_the_tier_judges_a_template_example_row(rules):
    """Beside a real, cited assumption, so the tier is adopted and every rule
    runs, the template's example requirement, assumption and surrogate are
    never judged: a form outside the three, an undeclared citation, a missing
    falsifier, a status outside the vocabulary and an undeclared party raise
    nothing naming them.

    Implements: TC-217
    """
    example = _da("DA-000", EffectAt="B-000", Status="Bananas")
    del example["Falsifier"]
    srs = [
        _sr("SR-001", Form="interface", **{"DA-Refs": "DA-001"}),
        _sr("SR-000", Form="behavioural", **{"DA-Refs": "DA-404"}),
    ]
    surs = [_sur("SUR-000", Emulates="EXT-000", Status="Bananas")]
    frame, integrity, advisories = rules.assumption_tier_findings(
        srs, [_da("DA-001"), example], surs, EXTS, BIFS
    )
    lines = frame + integrity + advisories
    assert not [line for line in lines if "-000" in line], lines


# --- the reach frame the TC-223 and TC-214 cases share -------------------------
# EXT-001 is an operator's session with an operation crossing of its own; EXT-002
# the delivered package, crossed by the delivery system alone; EXT-003 an
# operator with no crossing of their own, reached only through EXT-004, a
# session that carries their writes and shows them the system's verdicts.

REACH_EXTS = [
    {"EXT-ID": "EXT-001"},
    {"EXT-ID": "EXT-002"},
    {"EXT-ID": "EXT-003"},
    {"EXT-ID": "EXT-004", "Mediates": "EXT-003"},
]
REACH_BIFS = [
    {"B-ID": "B-01", "Entity": "EXT-001", "System": "operation"},
    {"B-ID": "B-04", "Entity": "EXT-004", "System": "operation"},
    {"B-ID": "B-05", "Entity": "EXT-002", "System": "delivery"},
]


def _stk(sid, party=None, status="Accepted"):
    row = {
        "STK-ID": sid,
        "Name": "Stakeholder " + sid,
        "Description": "Owns an outcome of the system in use.",
        "Status": status,
    }
    if party is not None:
        row["Party"] = party
    return row


def _need(nid, *stakeholders):
    """A need as `spine_carrier.load_needs` hands it over: lower-case keys, its
    id under `id` and a list cell `;`-joined."""
    return {"id": nid, "stakeholder_refs": ";".join(stakeholders)}


REACH_STKS = [
    _stk("STK-01", "EXT-001"),
    _stk("STK-02", "EXT-003"),
    _stk("STK-03"),
]
REACH_NEEDS = [
    _need("SN-001", "STK-01"),
    _need("SN-002", "STK-02"),
    _need("SN-003", "STK-03"),
]


@pytest.fixture(scope="module")
def frame_rules():
    return load_script("frame_rules")


def _reach(rules, das, srs, stks=REACH_STKS, surs=()):
    return rules.assumption_reach_advisories(
        das, srs, REACH_NEEDS, stks, REACH_EXTS, REACH_BIFS, list(surs)
    )


def _citing(sid, needs, das="DA-001", **cells):
    row = {"SR-ID": sid, "SN-Refs": needs, "DA-Refs": das}
    row.update(cells)
    return row


# --- TC-223: mediation_findings (SR-195, LLR-226) ------------------------------


def test_a_mediation_naming_a_declared_other_entity_passes(frame_rules):
    assert frame_rules.mediation_findings(REACH_EXTS) == []


@pytest.mark.parametrize("empty", ["", "   "])
def test_an_empty_mediation_is_no_mediation(frame_rules, empty):
    exts = REACH_EXTS[:3] + [{"EXT-ID": "EXT-004", "Mediates": empty}]
    assert frame_rules.mediation_findings(exts) == []


def test_a_mediation_naming_an_undeclared_entity_fails_naming_both(frame_rules):
    exts = REACH_EXTS[:3] + [{"EXT-ID": "EXT-004", "Mediates": "EXT-009"}]
    failures = frame_rules.mediation_findings(exts)
    assert len(failures) == 1 and _named(failures, "EXT-004", "EXT-009"), failures


def test_a_mediation_naming_the_entity_itself_fails_naming_it(frame_rules):
    exts = REACH_EXTS[:3] + [{"EXT-ID": "EXT-004", "Mediates": "EXT-004"}]
    failures = frame_rules.mediation_findings(exts)
    assert len(failures) == 1 and _named(failures, "EXT-004", "itself"), failures


def test_the_example_entitys_mediation_is_inert(frame_rules):
    exts = REACH_EXTS + [{"EXT-ID": "EXT-000", "Mediates": "EXT-404"}]
    assert frame_rules.mediation_findings(exts) == []


def test_the_entity_tier_ships_its_mediates_cell():
    """One entity id, carried as `mediates` and read as `Mediates`, and shipped
    on the template's example entity so the blank form shows it."""
    assert "mediates" in SPINE.OFFSPINE_KEYS["EXT-ID"]
    assert CARRIER.REGISTRY_COLUMN["mediates"] == "Mediates"
    template = tomllib.loads(
        (KIT / "registries" / "external.template.toml").read_text(encoding="utf-8")
    )
    assert "mediates" in template["entity"]["EXT-000"], sorted(
        template["entity"]["EXT-000"]
    )


def test_a_mediation_holds_one_entity_id(frame_rules):
    """The cell is one id, carried as text rather than as a list: two ids in it
    name no entity, and the mediation fails naming the row."""
    assert "Mediates" not in MIGRATE.REF_COLS
    exts = REACH_EXTS[:3] + [{"EXT-ID": "EXT-004", "Mediates": "EXT-001;EXT-002"}]
    failures = frame_rules.mediation_findings(exts)
    assert len(failures) == 1 and _named(failures, "EXT-004"), failures


def test_a_mediation_is_accepted_content_of_the_entity_row():
    """Like the frame's other cells, moving it re-opens the entity's acceptance:
    the frame registry declares no traced cell."""
    rel = "docs/requirements/external.toml"
    assert ACCEPTANCE.traced_cells(rel) == frozenset()
    assert ACCEPTANCE.spine_cell_class(rel, "Mediates") == "accepted"


def _column_reads(path, columns):
    """`{(module, top-level function or None)}` for each string constant in
    `path` that is one of `columns`."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    rel = path.relative_to(SCRIPTS).as_posix()
    out = set()
    for owner in tree.body:
        name = getattr(owner, "name", None)
        for node in ast.walk(owner):
            if isinstance(node, ast.Constant) and node.value in columns:
                out.add((rel, name))
    return out


def test_a_mediation_is_read_by_its_own_rule_and_the_reach_check_alone():
    """It grants no authority and moves no sign-off: outside the schema's key
    declaration and the carrier's two name maps, the cell is named by the rule
    judging it and by the reach check's party map, and by nothing else."""
    reads = set()
    for path in sorted(SCRIPTS.rglob("*.py")):
        reads |= _column_reads(path, {"Mediates", "mediates"})
    assert reads == {
        ("kitlib/spine.py", None),
        ("spine_carrier.py", None),
        ("migrate_carrier.py", None),
        ("frame_rules.py", "mediation_findings"),
        ("assumption_rules.py", "reaching_parties"),
    }, sorted(reads, key=str)


# --- TC-223: reaching_parties and the reach check (SR-195, LLR-227) ------------


def test_reaching_parties_holds_each_needs_parties_and_their_mediators(rules):
    """A need reaches its accepted stakeholders' parties and every entity whose
    `Mediates` names one of them; a need whose stakeholders declare no party
    reaches nobody."""
    assert rules.reaching_parties(REACH_NEEDS, REACH_STKS, REACH_EXTS) == {
        "SN-001": {"EXT-001"},
        "SN-002": {"EXT-003", "EXT-004"},
        "SN-003": set(),
    }


@pytest.mark.parametrize("status", ["Accepted", "Founded"])
def test_landing_on_the_served_needs_stakeholders_party_passes(rules, status):
    """`Founded` reads above `Accepted` on the one ladder, so an agreed
    stakeholder at either rung is read."""
    stks = [_stk("STK-01", "EXT-001", status)] + REACH_STKS[1:]
    das = [_da("DA-001", EffectAt="B-01")]
    assert _reach(rules, das, [_citing("SR-001", "SN-001")], stks) == []


def test_landing_on_a_party_that_mediates_for_it_passes(rules):
    """SN-002's stakeholder is EXT-003, which has no crossing of its own; B-04
    belongs to EXT-004, which mediates for it."""
    das = [_da("DA-001", EffectAt="B-04")]
    assert _reach(rules, das, [_citing("SR-001", "SN-002")]) == []


def test_a_served_need_no_landing_reaches_is_reported_naming_it(rules):
    """DA-001 serves SN-001 and SN-002 and lands on B-01 alone, which reaches
    only the first: the second need is named, and B-01 is not."""
    das = [_da("DA-001", EffectAt="B-01")]
    advisories = _reach(rules, das, [_citing("SR-001", "SN-001;SN-002")])
    assert len(advisories) == 1 and _named(advisories, "DA-001", "SN-002"), advisories
    assert not _named(advisories, "SN-001") and not _named(advisories, "B-01")


def test_a_landing_crossing_reaching_no_served_need_is_reported_naming_it(rules):
    """B-01 reaches SN-001 and B-04 reaches SN-002; B-05 reaches neither."""
    das = [_da("DA-001", EffectAt="B-01;B-04;B-05")]
    advisories = _reach(rules, das, [_citing("SR-001", "SN-001;SN-002")])
    assert len(advisories) == 1 and _named(advisories, "DA-001", "B-05"), advisories


def test_the_served_needs_are_derived_and_never_recorded(rules):
    """Needs served through two citing requirements are judged together, and
    no row handed in is written to."""
    das = [_da("DA-001", EffectAt="B-01")]
    srs = [_citing("SR-001", "SN-001"), _citing("SR-002", "SN-002")]
    before = copy.deepcopy((das, srs, REACH_NEEDS, REACH_STKS, REACH_EXTS))
    advisories = _reach(rules, das, srs)
    assert len(advisories) == 1 and _named(advisories, "DA-001", "SN-002"), advisories
    assert (das, srs, REACH_NEEDS, REACH_STKS, REACH_EXTS) == before


def test_a_fidelity_assumption_on_an_emulated_partys_crossing_passes(rules):
    """Judged against its surrogate's emulated parties instead of the needs':
    B-05 reaches none of SN-001's parties, but EXT-002 is the party its
    surrogate stands in for."""
    das = [_da("DA-001", EffectAt="B-05", RealizedBy="SUR-001")]
    surs = [_sur(Emulates="EXT-002")]
    assert _reach(rules, das, [_citing("SR-001", "SN-001")], surs=surs) == []


def test_a_fidelity_assumption_landing_elsewhere_is_reported(rules):
    """B-01 would reach SN-001's own party, and it does not count: a stand-in's
    fidelity is a claim about the party it answers for."""
    das = [_da("DA-001", EffectAt="B-01", RealizedBy="SUR-001")]
    surs = [_sur(Emulates="EXT-002")]
    advisories = _reach(rules, das, [_citing("SR-001", "SN-001")], surs=surs)
    # Exactly two: the served need no landing reaches, and the idle landing.
    unreached, idle = _named(advisories, "SN-001"), _named(advisories, "B-01")
    assert len(advisories) == 2, advisories
    assert len(unreached) == 1 and len(idle) == 1, advisories
    assert unreached != idle, advisories
    assert all(line.startswith("assumption DA-001 ") for line in advisories)


@pytest.mark.parametrize("named", ["SUR-009", "SUR-001;SUR-002"])
def test_a_fidelity_assumption_whose_surrogate_does_not_resolve_is_not_judged(
    rules, named
):
    """An undeclared surrogate, or two where a fidelity assumption states the
    match of exactly one, is `surrogate_findings`' reference failure. Reach is
    not judged on top of it: there is no emulated party to judge against. B-04
    is EXT-004's, which no surrogate here emulates, so any judgement at all
    would report it."""
    das = [_da("DA-001", EffectAt="B-04", RealizedBy=named)]
    surs = [_sur(Emulates="EXT-002"), _sur("SUR-002", Emulates="EXT-002")]
    srs = [_citing("SR-001", "SN-001")]
    assert _reach(rules, das, srs, surs=surs) == []
    failures, _advisories = rules.surrogate_findings(surs, das, REACH_EXTS, REACH_BIFS)
    assert _named(failures, "DA-001"), failures


def test_a_served_need_with_no_party_bearing_stakeholder_is_unreachable(rules):
    das = [_da("DA-001", EffectAt="B-01")]
    advisories = _reach(rules, das, [_citing("SR-001", "SN-003")])
    assert _named(advisories, "DA-001", "SN-003", "unreachable"), advisories


def test_a_drafted_stakeholders_party_is_not_read(rules):
    """With STK-01 in draft, SN-001 has no agreed party, so the landing that
    would reach it reaches nobody."""
    stks = [_stk("STK-01", "EXT-001", "Drafted")] + REACH_STKS[1:]
    assert rules.reaching_parties(REACH_NEEDS, stks, REACH_EXTS)["SN-001"] == set()
    das = [_da("DA-001", EffectAt="B-01")]
    advisories = _reach(rules, das, [_citing("SR-001", "SN-001")], stks)
    assert _named(advisories, "DA-001", "SN-001", "unreachable"), advisories


def test_with_no_agreed_stakeholder_the_reach_lines_fold_into_one_count(rules):
    """Every stakeholder still in draft: no need has a party, so each line
    would restate that one fact. One line carries the count and what to do,
    and one agreed stakeholder brings the per-row lines back."""
    drafted = [_stk(s["STK-ID"], s.get("Party"), "Drafted") for s in REACH_STKS]
    das = [_da("DA-001", EffectAt="B-01"), _da("DA-002", EffectAt="B-04")]
    srs = [
        _citing("SR-001", "SN-001;SN-002"),
        _citing("SR-002", "SN-003", das="DA-002"),
    ]
    gaps = rules.reach_gaps(das, srs, REACH_NEEDS, drafted, REACH_EXTS, REACH_BIFS, [])
    count = sum(len(lines) for lines in gaps.values())
    folded = _reach(rules, das, srs, drafted)
    assert len(folded) == 1, folded
    assert folded[0].startswith("{} stakeholder-reach".format(count)), folded
    assert "accept the stakeholders" in folded[0], folded
    assert len(_reach(rules, das, srs)) > 1


def test_the_reach_lines_wait_for_a_stakeholder_agreed_with_a_party(rules):
    """Agreed is Accepted or Founded, WITH a party: a Founded stakeholder with a
    party lets the lines through unchanged, while an Accepted one with none
    leaves them folded into the one counted line."""
    lines = ["assumption DA-001 serves need SN-001, which is unreachable"]
    founded = [_stk("STK-01", "EXT-001", "Founded")]
    assert rules.held_until_agreed(lines, founded, "reach line(s)") == lines
    partyless = [_stk("STK-01", None, "Accepted")]
    folded = rules.held_until_agreed(lines, partyless, "reach line(s)")
    assert len(folded) == 1 and folded[0].startswith("1 reach line(s)"), folded


def test_an_uncited_assumption_is_not_judged(rules):
    das = [_da("DA-001", EffectAt="B-05"), _da("DA-002", EffectAt="B-05")]
    srs = [_citing("SR-001", "SN-001", das="", **{"Boundary-Refs": "B-01"})]
    assert _reach(rules, das, srs) == []


def test_the_reach_check_is_silent_with_no_crossing_declared(rules):
    """Implements: TC-217"""
    das = [_da("DA-001", EffectAt="B-05")]
    srs = [_citing("SR-001", "SN-001;SN-003")]
    assert (
        rules.assumption_reach_advisories(
            das, srs, REACH_NEEDS, REACH_STKS, REACH_EXTS, [], []
        )
        == []
    )


# --- TC-214: need_frame_gap_advisories (SR-188, LLR-214) -----------------------


def _gap(rules, srs, das, stks=REACH_STKS, bifs=REACH_BIFS, needs=REACH_NEEDS):
    return rules.need_frame_gap_advisories(needs, stks, srs, bifs, das)


# SN-001's one requirement names the delivery crossing and cites an assumption
# landing there too: nothing that answers the need reaches an operation crossing.
GAP_SRS = [_citing("SR-001", "SN-001", **{"Boundary-Refs": "B-05"})]
GAP_DAS = [_da("DA-001", EffectAt="B-05")]


def test_a_need_met_in_operation_with_no_operation_crossing_is_reported(rules):
    advisories = _gap(rules, GAP_SRS, GAP_DAS)
    assert len(advisories) == 1 and _named(advisories, "SN-001", "STK-01"), advisories


def test_the_gap_is_reported_once_per_need(rules):
    stks = REACH_STKS + [_stk("STK-04", "EXT-001")]
    needs = [_need("SN-001", "STK-01", "STK-04")]
    advisories = _gap(rules, GAP_SRS, GAP_DAS, stks, needs=needs)
    assert len(advisories) == 1, advisories
    assert _named(advisories, "SN-001", "STK-01", "STK-04"), advisories


def test_a_requirement_on_an_operation_crossing_clears_the_gap(rules):
    srs = GAP_SRS + [
        _citing("SR-002", "SN-001", das="", **{"Boundary-Refs": "B-01"}),
    ]
    assert _gap(rules, srs, GAP_DAS) == []


def test_an_assumption_landing_on_an_operation_crossing_clears_the_gap(rules):
    assert _gap(rules, GAP_SRS, [_da("DA-001", EffectAt="B-01")]) == []


def test_a_need_reached_only_through_a_mediator_is_out_of_scope(rules):
    """SN-002's stakeholder is EXT-003, which has no operation crossing of its
    own; EXT-004 mediates for it and has one, and that does not bring the need
    into scope."""
    srs = [_citing("SR-001", "SN-002", **{"Boundary-Refs": "B-05"})]
    assert _gap(rules, srs, GAP_DAS, needs=[REACH_NEEDS[1]]) == []


def test_a_drafted_stakeholder_is_not_read(rules):
    stks = [_stk("STK-01", "EXT-001", "Drafted")] + REACH_STKS[1:]
    assert _gap(rules, GAP_SRS, GAP_DAS, stks) == []


def test_a_founded_stakeholder_is_read_as_an_accepted_one(rules):
    """`Founded` reads above `Accepted` on the one ladder: an agreed
    stakeholder at that rung brings its need into scope too."""
    stks = [_stk("STK-01", "EXT-001", "Founded")] + REACH_STKS[1:]
    advisories = _gap(rules, GAP_SRS, GAP_DAS, stks)
    assert len(advisories) == 1 and _named(advisories, "SN-001", "STK-01"), advisories


def test_a_stakeholder_with_no_party_produces_nothing(rules):
    srs = [_citing("SR-001", "SN-003", **{"Boundary-Refs": "B-05"})]
    assert _gap(rules, srs, GAP_DAS, needs=[REACH_NEEDS[2]]) == []


def test_each_vacuous_input_produces_nothing(rules):
    """No frame, no stakeholder list, and a frame whose crossings declare no
    system value."""
    unplaced = [{k: v for k, v in b.items() if k != "System"} for b in REACH_BIFS]
    assert _gap(rules, GAP_SRS, GAP_DAS, bifs=[]) == []
    assert _gap(rules, GAP_SRS, GAP_DAS, stks=[]) == []
    assert _gap(rules, GAP_SRS, GAP_DAS, bifs=unplaced) == []


def test_the_need_frame_gap_rules_module_reads_no_file():
    """The gap advisory's module joins the rows it is handed: no call in it
    opens, stats or lists a file, so the checker's reads are its only input."""
    from test_trace_coherence import _FS_READS, _called_name

    tree = ast.parse((SCRIPTS / "assumption_rules.py").read_text(encoding="utf-8"))
    calls = (n for n in ast.walk(tree) if isinstance(n, ast.Call))
    assert sorted({_called_name(c) for c in calls} & _FS_READS) == []


# --- the composition: which pipe each report rides -----------------------------
# The rules above return lists; which class a list joins is `trace.analyze`'s
# decision, and it is the one that makes a report warn or fail. LLR-214 names
# the checker as the composer of the gap advisory into the warn pipe, and the
# reach check rides beside it, so both are pinned THROUGH `analyze`: in-process,
# on an empty registry loaded from a blank directory with the frame, the
# stakeholder, the need, the requirement and the assumption substituted in.


@pytest.fixture(scope="module")
def trace():
    return load_script("trace")


def _analyzed(trace, tmp_path, **rows):
    """`trace.analyze` over an empty registry carrying only `rows`."""
    empty = trace.load_registries(tmp_path / "docs")
    return trace.analyze(dataclasses.replace(empty, **rows), trace.AnalysisFlags())


def _pipes_holding(findings, line):
    """The name of every list-valued `Findings` field holding `line`."""
    return sorted(
        f.name
        for f in dataclasses.fields(findings)
        if isinstance(getattr(findings, f.name), list)
        and line in getattr(findings, f.name)
    )


def test_both_reach_reports_ride_the_warn_pipe_alone(trace, tmp_path):
    """SN-001's one requirement names the delivery crossing and cites DA-001,
    which lands there too: the reach check names DA-001 against SN-001, and the
    gap advisory names SN-001. Each line is in the warn pipe and in no other
    list, so neither can join a failure set without this test reddening."""
    findings = _analyzed(
        trace,
        tmp_path,
        srs=GAP_SRS,
        exts=REACH_EXTS,
        bifs=REACH_BIFS,
        stks=REACH_STKS,
        sn_needs=[REACH_NEEDS[0]],
        das=GAP_DAS,
    )
    reach = _named(findings.interface_advisories, "assumption DA-001", "SN-001")
    gap = _named(findings.interface_advisories, "need SN-001", "met in operation")
    assert reach and gap, findings.interface_advisories
    for line in reach + gap:
        assert _pipes_holding(findings, line) == ["interface_advisories"], line


def test_a_bad_mediation_joins_the_frame_class(trace, tmp_path):
    """The frame class is what `--strict` fails on: a mediation naming an
    undeclared entity lands there, and not in the warn pipe."""
    exts = REACH_EXTS[:3] + [{"EXT-ID": "EXT-004", "Mediates": "EXT-009"}]
    findings = _analyzed(trace, tmp_path, exts=exts, bifs=REACH_BIFS)
    lines = _named(findings.frame_backlink_findings, "EXT-004", "EXT-009")
    assert len(lines) == 1, findings.frame_backlink_findings
    assert _pipes_holding(findings, lines[0]) == ["frame_backlink_findings"]


def test_a_malformed_observation_declaration_joins_the_integrity_floor(trace, tmp_path):
    """A lifetime under the floor is a failure in the always-on integrity class
    and in no other list; an omitted lifetime is an advisory on the warn pipe
    alone. Composed with no frame declared: the declaration applies whatever
    the frame declares."""
    omitted = _obs("TC-002")
    del omitted["MaxAge"]
    findings = _analyzed(trace, tmp_path, tcs=[_obs("TC-001", MaxAge="6"), omitted])
    bad = _named(findings.integrity, "TC TC-001", "MaxAge")
    assert len(bad) == 1, findings.integrity
    assert _pipes_holding(findings, bad[0]) == ["integrity"], bad[0]
    gap = _named(findings.interface_advisories, "TC TC-002", "MaxAge")
    assert len(gap) == 1, findings.interface_advisories
    assert _pipes_holding(findings, gap[0]) == ["interface_advisories"], gap[0]


# --- TC-228: the observation test case's declaration (SR-198, LLR-232, LLR-233)
# A test case recorded as not automated is a judgment the harness cannot rerun.
# It declares the inputs its judgment reads and how long its result holds, and,
# where it evidences an assumption, how it samples. Omissions are advisories;
# malformed values fail the integrity floor naming the row.


def _obs(tid="TC-001", **cells):
    """A complete observation case verifying a requirement: every omission
    advisory is satisfied, so a case below changes one cell at a time."""
    row = {
        "TC-ID": tid,
        "Verifies": "SR-001",
        "Automated": "No",
        "Inputs": "docs/test/report.md;SR-001",
        "MaxAge": "30",
    }
    row.update(cells)
    return {k: v for k, v in row.items() if v is not None}


def _sampled(tid="TC-001", **cells):
    """A complete observation case evidencing an assumption, sampled."""
    base = {"Assumption-Refs": "DA-001", "Sampling": "sampled"}
    base.update(cells)
    return _obs(tid, **base)


DECLARATION_CELLS = ("Inputs", "MaxAge", "Sampling", "SampleSize", "AcceptanceRule")


def test_the_one_marker_is_the_automated_cell(rules):
    assert rules.is_observation_tc({"TC-ID": "TC-001", "Automated": "No"})
    assert not rules.is_observation_tc({"TC-ID": "TC-001", "Automated": "Yes"})


def test_the_vocabulary_and_the_floor_are_declared_in_the_schema_module():
    assert SPINE.SAMPLING_VALUES == ("sampled", "monitored")
    assert SPINE.MAX_AGE_FLOOR_DAYS == 7


def test_a_complete_observation_case_produces_nothing(rules):
    assert rules.observation_tc_findings([_obs(), _sampled("TC-002")]) == ([], [])


@pytest.mark.parametrize(
    "row, cell",
    [
        (_obs(Inputs=None), "Inputs"),
        (_obs(MaxAge=None), "MaxAge"),
        (_sampled(Sampling=None), "Sampling"),
    ],
)
def test_each_omission_is_one_advisory_naming_the_row(rules, row, cell):
    failures, advisories = rules.observation_tc_findings([row])
    assert failures == []
    assert len(advisories) == 1, advisories
    assert "TC-001" in advisories[0] and cell in advisories[0]


def test_a_case_citing_no_assumption_is_not_asked_for_a_sampling_policy(rules):
    assert rules.observation_tc_findings([_obs(Sampling=None)]) == ([], [])


@pytest.mark.parametrize(
    "max_age, fails", [("6", True), ("7", False), ("7.5", True), ("seven", True)]
)
def test_the_lifetime_is_a_whole_number_of_days_at_least_seven(rules, max_age, fails):
    failures, advisories = rules.observation_tc_findings([_obs(MaxAge=max_age)])
    assert advisories == []
    assert bool(failures) is fails, failures
    if fails:
        assert len(failures) == 1 and "TC-001" in failures[0]
        assert "MaxAge" in failures[0]


@pytest.mark.parametrize(
    "name",
    [
        "/etc/passwd",
        "//server/share/x.txt",
        "C:/Windows/win.ini",
        r"c:\Windows\win.ini",
        r"\\server\share\x.txt",
        "../outside.txt",
        "docs/../../outside.txt",
        r"..\outside.txt",
        r"docs\..\..\outside.txt",
    ],
)
def test_an_input_outside_the_repository_fails_naming_the_row_and_input(rules, name):
    """A declared input is read inside the repository only, in either path
    style: the digest a result carries, and the one a checkpoint compares it
    with, are of committed bytes, never of a file the commit does not hold."""
    assert rules.input_escape(name)
    failures, advisories = rules.observation_tc_findings(
        [_obs(Inputs="src/a.txt;" + name)]
    )
    assert advisories == []
    assert len(failures) == 1, failures
    assert "TC-001" in failures[0] and name in failures[0]


@pytest.mark.parametrize(
    "name",
    [
        "src/a.txt",
        r"docs\m.md",
        "SR-001",
        "a..b/c.txt",
        "./src/a.txt",
        "docs/../src/a.txt",
        r"docs\..\src\a.txt",
    ],
)
def test_an_input_inside_the_repository_passes(rules, name):
    """A `..` that stays inside once the path is normalized is not an escape:
    `docs/../src/a.txt` names `src/a.txt`."""
    assert rules.input_escape(name) is None
    assert rules.observation_tc_findings([_obs(Inputs=name)]) == ([], [])


def test_an_inside_input_is_read_as_the_repository_relative_path_it_names(rules):
    """The one spelling every reader resolves a declared input by: forward
    slashes, inner climbs resolved, and no path at all for an escaping one."""
    assert rules.input_path("docs/../src/a.txt") == "src/a.txt"
    assert rules.input_path(r"docs\..\src\a.txt") == "src/a.txt"
    assert rules.input_path("./src/a.txt") == "src/a.txt"
    assert rules.input_path(r"docs\m.md") == "docs/m.md"
    for escaping in ("/etc/passwd", r"C:\x.txt", "../a.txt", r"docs\..\..\a.txt"):
        assert rules.input_path(escaping) is None, escaping


@pytest.mark.parametrize("name", ["SR-184", "LLR-233", "TC-055", "SN-043", "DA-001"])
def test_a_registry_row_id_is_a_legal_declared_input(rules, name):
    """TC-276: an input may name a registry row by its id rather than a file,
    the row's cells being what the judgment reads. An id is inside the
    repository by construction, so it is never judged as an escaping path,
    alone or beside a path entry.

    Implements: TC-276
    """
    assert rules.input_escape(name) is None
    assert rules.observation_tc_findings([_obs(Inputs=name)]) == ([], [])
    assert rules.observation_tc_findings(
        [_obs(Inputs="docs/test/inspection-procedures.md;" + name)]
    ) == ([], [])


@pytest.mark.parametrize("policy", ["sampled", "monitored"])
def test_both_sampling_policies_pass(rules, policy):
    assert rules.observation_tc_findings([_sampled(Sampling=policy)]) == ([], [])


def test_a_policy_outside_the_pair_fails_naming_the_row(rules):
    failures, _ = rules.observation_tc_findings([_sampled(Sampling="random")])
    assert len(failures) == 1 and "TC-001" in failures[0]
    assert "Sampling" in failures[0]


@pytest.mark.parametrize("size", ["0", "2.5", "five"])
def test_a_sample_size_that_is_not_a_whole_number_of_at_least_one_fails(rules, size):
    row = _sampled(SampleSize=size, AcceptanceRule="Every sampled reader passes.")
    failures, _ = rules.observation_tc_findings([row])
    assert len(failures) == 1 and "TC-001" in failures[0], failures
    assert "SampleSize" in failures[0]
    assert not rules.sampling_model_declared(row)


# THE CARRIER RULE decides what "empty" means here: an absent key IS an empty
# cell (kitlib/spine.py). The TOML carrier refuses an explicit `""` at load and
# the migration drops empty cells, so an empty acceptance rule is an ABSENT one,
# judged by the pairing rule; only a whitespace-only rule was written and says
# nothing, and that is the rule's own failure.


def test_an_empty_rule_beside_a_size_is_a_size_without_a_rule(rules):
    # Empty is absent (the carrier rule), so the size stands alone.
    row = _sampled(SampleSize="5", AcceptanceRule="")
    failures, _ = rules.observation_tc_findings([row])
    assert failures == [
        "TC TC-001 declares SampleSize without AcceptanceRule — a sampling "
        "model is both cells or neither"
    ]
    assert not rules.sampling_model_declared(row)


@pytest.mark.parametrize("size", ["5", None])
def test_a_whitespace_only_rule_fails_as_empty_with_or_without_a_size(rules, size):
    # Whitespace is not an empty cell under the carrier rule: it was written, and
    # it says nothing, so it fails as the rule's own finding either way.
    row = _sampled(SampleSize=size, AcceptanceRule="   ")
    failures, _ = rules.observation_tc_findings([row])
    expected = [
        "TC TC-001 AcceptanceRule is empty — a sampling model states what a "
        "passing sample is"
    ]
    if size is None:
        # The written rule stands alone, so the pairing rule names it too.
        expected.append(
            "TC TC-001 declares AcceptanceRule without SampleSize — a sampling "
            "model is both cells or neither"
        )
    assert failures == expected
    assert not rules.sampling_model_declared(row)


def test_an_empty_rule_alone_is_valid_and_declares_no_model(rules):
    # Empty is absent (the carrier rule): a sampled case with neither model cell
    # is the valid state, and a legacy carrier's empty column must not make the
    # optional sampling model mandatory.
    row = _sampled(AcceptanceRule="")
    assert rules.observation_tc_findings([row]) == ([], [])
    assert not rules.sampling_model_declared(row)


def test_a_size_without_a_rule_and_a_rule_without_a_size_fail(rules):
    size_only = _sampled("TC-001", SampleSize="5")
    rule_only = _sampled("TC-002", AcceptanceRule="Every sampled reader passes.")
    failures, _ = rules.observation_tc_findings([size_only, rule_only])
    assert len(failures) == 2, failures
    assert "TC-001" in failures[0] and "TC-002" in failures[1]


def test_a_sampled_case_with_no_model_is_valid_but_not_model_declared(rules):
    row = _sampled()
    assert rules.observation_tc_findings([row]) == ([], [])
    assert not rules.sampling_model_declared(row)


def test_a_sampled_case_with_a_size_and_a_rule_is_model_declared(rules):
    row = _sampled(SampleSize="5", AcceptanceRule="Four of five readers pass.")
    assert rules.observation_tc_findings([row]) == ([], [])
    assert rules.sampling_model_declared(row)
    # The model belongs to a SAMPLED result: a monitored case carrying the same
    # two cells has declared no sampling model.
    monitored = dict(row, Sampling="monitored")
    assert not rules.sampling_model_declared(monitored)


@pytest.mark.parametrize("cell", DECLARATION_CELLS)
def test_an_automated_case_carrying_a_declaration_cell_is_an_advisory(rules, cell):
    value = {"MaxAge": "30", "SampleSize": "5", "Sampling": "sampled"}.get(cell, "x")
    row = {"TC-ID": "TC-001", "Verifies": "SR-001", "Automated": "Yes", cell: value}
    failures, advisories = rules.observation_tc_findings([row])
    assert failures == []
    assert len(advisories) == 1 and "TC-001" in advisories[0], advisories
    assert cell in advisories[0]


def test_the_example_case_is_never_judged(rules):
    assert rules.observation_tc_findings([_obs("TC-000", MaxAge="1")]) == ([], [])


def test_the_template_example_case_ships_every_declaration_key():
    template = tomllib.loads(
        (KIT / "registries" / "test-cases.template.toml").read_text(encoding="utf-8")
    )
    example = template["test"]["TC-000"]
    keys = ("inputs", "max_age", "sampling", "sample_size", "acceptance_rule")
    for key in keys:
        assert key in example, sorted(example)
        assert key in SPINE.SPINE_TIER_KEYS["TC-ID"], key
    columns = {CARRIER.SPINE_COLUMN[k] for k in keys}
    assert columns == set(DECLARATION_CELLS)


def test_the_declaration_cells_are_a_list_and_two_whole_numbers():
    """Inputs reads as a list of references, the lifetime and the sample size
    as whole numbers, and the sampling policy and the acceptance rule as text:
    the carrier's conversion types each cell by its column."""
    assert MIGRATE.cell_to_value("Inputs", "docs/a.md;SR-001") == [
        "docs/a.md",
        "SR-001",
    ]
    assert MIGRATE.cell_to_value("MaxAge", "30") == 30
    assert MIGRATE.cell_to_value("SampleSize", "5") == 5
    assert MIGRATE.cell_to_value("Sampling", "sampled") == "sampled"
    rule = "at most one of 5 fails"
    assert MIGRATE.cell_to_value("AcceptanceRule", rule) == rule


def test_the_carrier_refuses_a_sampling_model_written_as_a_nested_table(tmp_path):
    """Why the sampling model is two flat cells: a row cell written as a table
    is refused when the registry is read, so a nested model could not load.
    The cell is a declared one, so the nested-table rule alone refuses it."""
    path = tmp_path / "test-cases.toml"
    path.write_text(
        '[test.TC-001]\nverifies = ["SR-001"]\nstatus = "Drafted"\n\n'
        "[test.TC-001.sample_size]\ncount = 5\n",
        encoding="utf-8",
    )
    with pytest.raises(SystemExit) as refused:
        CARRIER.load(path, "TC-ID")
    assert "TC-001.sample_size is a TABLE" in str(refused.value)


def test_only_the_automated_cell_marks_an_observation_case(rules):
    """The level and verification-method cells are not read: an automated case
    at the inspection level is no observation, and a unit-level case recorded
    as not automated is one."""
    assert not rules.is_observation_tc(
        {
            "TC-ID": "TC-001",
            "Automated": "Yes",
            "Level": "Inspection",
            "VerificationMethod": "Inspection",
        }
    )
    assert rules.is_observation_tc(
        {
            "TC-ID": "TC-001",
            "Automated": "No",
            "Level": "Unit",
            "VerificationMethod": "Test",
        }
    )


# --- an assumption's obstacle perspectives (SR-214; TC-246) --------------------
# `ObstacleHats` records which declared perspective raised the obstacle, a list
# kept apart from `Hat-Refs` (attribution). It resolves against the roster's
# names, which the checker reads and hands in; with no roster it is handed an
# empty set, and every name is then undeclared.

ROSTER = {"SECURITY", "UNATTENDED-OPS"}


def test_an_assumption_naming_declared_perspectives_passes(rules):
    das = [_da("DA-001", ObstacleHats="SECURITY;UNATTENDED-OPS")]
    assert rules.obstacle_hat_findings(das, ROSTER) == []


def test_an_undeclared_perspective_fails_naming_the_assumption_and_the_name(rules):
    das = [
        _da("DA-001", ObstacleHats="SECURITY;SECRUITY"),
        _da("DA-002", ObstacleHats="UNATTENDED-OPS"),
    ]
    failures = rules.obstacle_hat_findings(das, ROSTER)
    assert len(failures) == 1, failures
    assert _named(failures, "DA-001", "SECRUITY", "ObstacleHats"), failures


@pytest.mark.parametrize("cell", [None, "", "  ", " ; "])
def test_an_empty_cell_reads_as_not_recorded_and_produces_nothing(rules, cell):
    row = _da("DA-001")
    if cell is not None:
        row["ObstacleHats"] = cell
    assert rules.obstacle_hat_findings([row], ROSTER) == []


def test_with_no_roster_every_named_perspective_is_undeclared(rules):
    das = [_da("DA-001", ObstacleHats="SECURITY;MAINTAINER")]
    failures = rules.obstacle_hat_findings(das, set())
    assert len(failures) == 2, failures
    assert _named(failures, "DA-001", "SECURITY"), failures
    assert _named(failures, "DA-001", "MAINTAINER"), failures


@pytest.mark.parametrize("cell", [None, "", "  "])
def test_with_no_roster_an_empty_cell_still_produces_nothing(rules, cell):
    row = _da("DA-001")
    if cell is not None:
        row["ObstacleHats"] = cell
    assert rules.obstacle_hat_findings([row], set()) == []


def test_the_example_row_is_never_judged_for_its_perspectives(rules):
    example = _da("DA-000", ObstacleHats="NO-SUCH-HAT")
    assert rules.obstacle_hat_findings([example], set()) == []


def test_the_obstacle_rule_reads_its_own_cell_and_never_the_attribution_cell(rules):
    """An undeclared perspective in the attribution cell is not an obstacle
    perspective, and a declared one there excuses no undeclared obstacle
    perspective."""
    attributed = [_da("DA-001", **{"Hat-Refs": "NO-SUCH-HAT"})]
    assert rules.obstacle_hat_findings(attributed, ROSTER) == []
    both = [_da("DA-001", ObstacleHats="NO-SUCH-HAT", **{"Hat-Refs": "SECURITY"})]
    failures = rules.obstacle_hat_findings(both, ROSTER)
    assert len(failures) == 1 and _named(failures, "DA-001", "NO-SUCH-HAT"), failures


def test_declaration_bridging_and_obstacle_rules_run_with_or_without_a_crossing(
    trace, tmp_path
):
    """None of the three waits for the frame: with no crossing declared, as
    beside one, a malformed observation declaration joins the always-on
    integrity class, a boundary interface naming an undeclared assumption the
    interface class and one with neither cell the warn pipe, and an obstacle
    perspective the roster lacks the dangling-hat class.

    Implements: TC-244
    """
    ifs = [
        {"IF-ID": "IF-001", "InterfaceFromExternal": "B-01", "BridgedBy": "DA-404"},
        {"IF-ID": "IF-002", "InterfaceToExternal": "B-01"},
    ]
    das = [_da("DA-001", ObstacleHats="NO-SUCH-HAT")]
    tcs = [_obs("TC-001", MaxAge="6")]
    for bifs in ([], BIFS):
        found = _analyzed(
            trace, tmp_path, ifs=ifs, das=das, tcs=tcs, exts=EXTS, bifs=bifs
        )
        assert _named(found.integrity, "TC TC-001", "MaxAge"), (bifs, found.integrity)
        assert _named(found.interface_backlink_findings, "IF-001", "DA-404"), (
            bifs,
            found.interface_backlink_findings,
        )
        assert _named(found.interface_advisories, "IF-002", "BridgedBy"), (
            bifs,
            found.interface_advisories,
        )
        assert _named(found.hat_dangling, "DA-001", "NO-SUCH-HAT"), (
            bifs,
            found.hat_dangling,
        )


# --- no evidence ladder (operator ruling 2026-10-02, WI-771) ----------------------
# An assumption carries its status, its standing and its falsifier, and nothing
# else about whether it holds: a passed observation proves nothing beyond its
# sample, so no result raises an assumption to a level and no rule asks for
# current evidence. The one evidence-shaped signal is falsification, a failing
# observation, which the worklist below reports (TC-233); recording the
# assumption false stays a person's act on its `Standing`.

NOW = datetime.datetime(2026, 9, 15, 12, 0, 0, tzinfo=datetime.timezone.utc)
DIGEST = "sha256:" + "11" * 32


def _record(tid="TC-001", **cells):
    """A passing record observed before NOW and expiring after it."""
    rec = {
        "tc": tid,
        "outcome": "pass",
        "observed_at": "2026-09-01T00:00:00Z",
        "provenance": "a reader new to the code",
        "expires": "2026-10-01T00:00:00Z",
        "judged": DIGEST,
        "file": tid + ".2026-09-01T000000Z.toml",
    }
    rec.update(cells)
    return rec


@pytest.mark.parametrize(
    "name",
    [
        "EVIDENCE_LEVELS",
        "LEVEL_ASSUMED",
        "LEVEL_SPECIFIED",
        "LEVEL_MONITORED",
        "LEVEL_SAMPLED",
        "RISK_EVIDENCED",
        "evidence_level",
        "evidence_level_advisories",
        "result_current",
        "tier_covers",
    ],
)
def test_no_evidence_level_is_declared_or_computed(rules, name):
    assert not hasattr(rules, name), name


def _observed(rules, das, tcs, records=()):
    return rules.observation_evidence_findings(
        [_sr("SR-001", **{"DA-Refs": "DA-001"})],
        das,
        tcs,
        [],
        BIFS,
        records=list(records),
        raw_files={},
        views={},
    )


def test_an_accepted_active_assumption_with_no_result_is_not_reported(rules):
    """Neither no citing case nor a citing case with no result is a finding: an
    assumption is never asked for evidence that would show it holds."""
    das = [_da(Status="Accepted")]
    assert _observed(rules, das, []) == ([], [])
    assert _observed(rules, das, [_sampled()]) == ([], [])
    assert _observed(rules, das, [_sampled()], [_record()]) == ([], [])


def test_a_failing_record_is_the_one_signal_reported(rules):
    _integrity, advisories = _observed(
        rules, [_da(Status="Accepted")], [_sampled()], [_record(outcome="fail")]
    )
    assert len(advisories) == 1 and "DA-001" in advisories[0], advisories
    assert "evidence level" not in advisories[0]


# --- TC-238's rule: the release half reads standing (SR-206, LLR-243) ----------
# Pure, over in-memory rows; the step that runs it is driven on a scaffold in
# tests/test_assumption_gate.py.

GATE_SRS = [
    _sr("SR-001", **{"DA-Refs": "DA-001"}),
    _sr("SR-002", **{"DA-Refs": "DA-002"}),
]


def _released(rules, das, risks=None):
    return rules.release_gate_findings(das, GATE_SRS, risks or {})


def test_an_active_assumption_passes_release_whatever_its_results(rules):
    assert _released(rules, [_da(Status="Accepted")]) == []


def test_a_falsified_assumption_with_no_accepted_risk_fails_release(rules):
    lines = _released(rules, [_da(Status="Accepted", Standing="falsified")])
    assert len(lines) == 1, lines
    assert "DA-001" in lines[0] and "SR-001" in lines[0] and "falsified" in lines[0]
    assert "no accepted risk" in lines[0]


def test_a_falsified_assumption_under_a_standing_accepted_risk_passes(rules):
    da = _da(Status="Accepted", Standing="falsified", AcceptedRisk="Ship it.")
    assert _released(rules, [da], {"DA-001": (rules.RISK_COVERED, [])}) == []


def test_a_falsified_assumption_under_a_reopened_risk_fails_naming_the_trigger(rules):
    da = _da(Status="Accepted", Standing="falsified", AcceptedRisk="Ship it.")
    risks = {"DA-001": (rules.RISK_UNPROVEN, ["need SN-001's need changed"])}
    lines = _released(rules, [da], risks)
    assert len(lines) == 1 and "reopened" in lines[0], lines
    assert "SN-001's need changed" in lines[0]


def test_an_uncited_falsified_assumption_is_not_judged_at_release(rules):
    assert _released(rules, [_da("DA-009", Standing="falsified")]) == []


def test_an_accepted_risk_reads_covered_or_unproven_and_never_evidenced(rules):
    """The risk's reading takes no level: with no act found it reads unproven,
    and nothing a result says can make it moot."""
    da = _da(AcceptedRisk="Ship it.")
    state, reasons = rules.accepted_risk_state(da, None, [], [_sampled()], [_record()])
    assert state == rules.RISK_UNPROVEN and reasons, (state, reasons)
    assert rules.accepted_risk_state(_da(), None, []) == (None, [])


# --- TC-501: the release gate words an unproven risk by why it reads unproven --
# Each view is shaped as the act reader writes one: an act that accepted the
# risk, the assumption's text differing now; no anchoring act in a record read
# whole; and no anchoring act because the record could not be read whole.

RISKY = _da(Status="Accepted", Standing="falsified", AcceptedRisk="Ship it.")
REOPENED_VIEW = {
    "act": "a" * 40,
    "reason": "the acceptance act aaaaaaaaaaaa accepted its risk",
    "assumption": dict(RISKY, Assumption="A reviewer skims the brief."),
    "srs": [],
    "needs": {},
    "known": [],
}
NEVER_REASON = (
    "no acceptance act names DA-001, so its accepted risk is unanchored; accept "
    "it in an acceptance act that names DA-001"
)
NEVER_VIEW = {"act": None, "reason": NEVER_REASON, "unaccepted": True}
UNREAD_VIEW = {
    "act": None,
    "reason": "history too shallow to find the acceptance act accepting DA-001's "
    "risk: this is a shallow clone, and the act may lie beyond its window; fetch "
    "the full history",
    "unaccepted": False,
}


def _release_line(rules, view):
    """The one release failure for RISKY, its risk read from `view` by the
    accepted-risk rule, as the gate's step composes it."""
    risks = {"DA-001": rules.accepted_risk_state(RISKY, view, [])}
    lines = _released(rules, [RISKY], risks)
    assert len(lines) == 1 and "DA-001" in lines[0] and "SR-001" in lines[0], lines
    return lines[0]


def test_the_release_gate_words_an_unproven_risk_by_why_it_reads_unproven(rules):
    """Only a risk an act accepted can have reopened. Read from an act whose
    assumption text differs now, the failure says the risk has reopened and
    covers nothing until accepted again, naming the trigger. Read with no
    anchoring act from a record read whole, it says the risk was never
    accepted and that an act accepting it is what covers it, claiming no
    reopening. Read with no anchoring act because the record could not be read
    whole, or from no view at all, it carries the reading's own reason and
    claims neither.

    Implements: TC-501
    """
    reopened = _release_line(rules, REOPENED_VIEW)
    assert "has reopened" in reopened, reopened
    assert "covers nothing until the risk is accepted again" in reopened, reopened
    assert "Assumption changed since the act aaaaaaaaaaaa" in reopened, reopened
    assert "never accepted" not in reopened, reopened

    never = _release_line(rules, NEVER_VIEW)
    assert "never accepted" in never, never
    assert "covers nothing until an act accepts it" in never, never
    assert NEVER_REASON in never, never
    assert "reopen" not in never and "accepted again" not in never, never

    for view in (UNREAD_VIEW, None):
        unread = _release_line(rules, view)
        (reason,) = rules.accepted_risk_state(RISKY, view, [])[1]
        assert reason in unread, (reason, unread)
        assert "reopen" not in unread and "never accepted" not in unread, unread


# --- TC-235's chain: what the brief shows for an assumption (SR-203) -----------


def test_the_chain_names_the_cases_that_can_falsify_it_and_no_level(rules):
    reg = {
        "srs": [_sr("SR-001", **{"DA-Refs": "DA-001"})],
        "das": [_da()],
        "tcs": [
            _sampled("TC-001"),
            _sampled("TC-009", **{"Assumption-Refs": "DA-009"}),
        ],
    }
    chain = rules.assumption_chain("DA-001", reg)
    assert chain["cases"] == ["TC-001"]
    assert chain["falsifier"] == _da()["Falsifier"]
    assert "level" not in chain


def test_an_id_the_registries_do_not_declare_has_no_chain(rules):
    """Neither an undeclared assumption nor an undeclared surrogate has a
    chain, and the template's example rows declare nothing.

    Implements: TC-235"""
    reg = {
        "das": [_da(), _da("DA-000")],
        "surs": [_sur(), _sur("SUR-000")],
    }
    for rid in ("DA-009", "SUR-009", "DA-000", "SUR-000"):
        assert rules.assumption_chain(rid, reg) is None, rid
    assert rules.assumption_chain("DA-001", reg)["id"] == "DA-001"
    assert rules.assumption_chain("SUR-001", reg)["id"] == "SUR-001"


# --- TC-233: the falsification worklist (SR-201, LLR-238) ---------------------
# One assumption can sit under many requirements, so a falsified one is
# reported with everything relying on it: a worklist, not a search. A failing
# sample is evidence against the assumption, and recording it false stays a
# judgment, so the list never writes the standing cell.

WORKLIST_SRS = [
    _sr("SR-001", **{"SN-Refs": "SN-001;SN-002", "DA-Refs": "DA-001"}),
    _sr("SR-002", **{"SN-Refs": "SN-002;SN-003", "DA-Refs": "DA-001"}),
    _sr("SR-003", **{"SN-Refs": "SN-009"}),
]
WORKLIST_TCS = [
    _sampled("TC-001"),
    _sampled("TC-002"),
    _sampled("TC-009", **{"Assumption-Refs": "DA-009"}),
]


def _worklist(rules, das, records=(), gate=False):
    return rules.falsification_worklist(
        das, WORKLIST_SRS, WORKLIST_TCS, list(records), gate=gate
    )


def test_a_falsified_assumption_lists_each_relying_row_exactly_once(rules):
    lines = _worklist(rules, [_da(Standing="falsified")])
    assert len(lines) == 1, lines
    line = lines[0]
    assert "DA-001" in line
    for rid in ("SR-001", "SR-002", "SN-001", "SN-002", "SN-003", "TC-001", "TC-002"):
        assert re.findall(r"\b{}\b".format(rid), line) == [rid], (rid, line)
    for absent in ("SR-003", "SN-009", "TC-009"):
        assert absent not in line
    # The cases are named for what they can do, never as evidence it holds.
    assert "can be falsified by TC-001, TC-002" in line, line
    assert "evidenced by" not in line


def test_a_failing_latest_record_is_falsification_evidence_and_leaves_the_standing(
    rules,
):
    da = _da(Status="Accepted")
    before = copy.deepcopy(da)
    lines = _worklist(rules, [da], [_record("TC-002", outcome="fail")])
    assert len(lines) == 1 and "DA-001" in lines[0], lines
    assert "TC-002" in lines[0] and "fail" in lines[0]
    assert da == before and da["Standing"] == "active"


def test_an_active_assumption_with_no_failing_record_produces_nothing(rules):
    assert _worklist(rules, [_da()]) == []
    assert _worklist(rules, [_da()], [_record("TC-001")]) == []
    recovered = [
        _record("TC-001", outcome="fail", observed_at="2026-09-01T00:00:00Z"),
        _record("TC-001", observed_at="2026-09-02T00:00:00Z"),
    ]
    assert _worklist(rules, [_da()], recovered) == []


def test_with_the_gate_on_a_falsified_assumption_is_not_listed_twice(rules):
    """The boundary gate fails a falsified assumption through its not-active
    condition, so the worklist stays silent on it rather than counting it
    twice; a failing sample on an active one is still listed."""
    assert _worklist(rules, [_da(Standing="falsified")], gate=True) == []
    lines = _worklist(rules, [_da()], [_record("TC-001", outcome="fail")], gate=True)
    assert len(lines) == 1 and "DA-001" in lines[0]


def test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared(
    rules,
):
    """Beside a declared crossing a falsified assumption is on the worklist and
    an accepted risk no act could be read for is reported unproven; with no
    crossing declared neither is reported.

    Implements: TC-234
    """
    das = [
        _da("DA-001", Standing="falsified"),
        _da("DA-002", AcceptedRisk="The operator accepts the gap until the survey."),
    ]
    srs = [_sr("SR-001", **{"DA-Refs": "DA-001;DA-002"})]

    def observed(bifs):
        return rules.observation_evidence_findings(
            srs, das, [], [], bifs, records=[], raw_files={}, views={}
        )

    _integrity, framed = observed(BIFS)
    assert _named(framed, "DA-001", "falsified"), framed
    assert _named(framed, "DA-002", "unproven"), framed
    assert observed([]) == ([], [])


# --- the architecture arm reads the requirement tree (LLR-244, WI-1027) -------


def _tree_rows():
    """SR-001 holds a top-level design row, its child and its grandchild; only
    the grandchild is realized in the boundary interface's body file, and only
    the grandchild's case names the interface."""
    srs = [_sr("SR-001", Form="interface", **{"DA-Refs": "DA-001"})]
    llrs = [
        {"LLR-ID": "LLR-001", "SR-Refs": "SR-001"},
        {"LLR-ID": "LLR-002", "Parent": "LLR-001"},
        {"LLR-ID": "LLR-003", "Parent": "LLR-002"},
    ]
    ifs = [
        {"IF-ID": "IF-001", "Owner": "CMP-001", "InterfaceToExternal": "B-01",
         "BridgedBy": "DA-001"},
    ]  # fmt: skip
    index = {"LLR-003": ["project-trajectory/scripts/flags.py"]}
    homes = {"IF-001": "project-trajectory/scripts/flags.py"}
    tcs = [{"TC-ID": "TC-003", "Verifies": "LLR-003; IF-001"}]
    return srs, llrs, ifs, index, homes, tcs


def test_a_boundary_interface_reaches_a_requirement_through_a_grandchild(rules):
    """Implements: TC-564"""
    srs, llrs, ifs, index, homes, tcs = _tree_rows()
    assert rules.if_reached_srs(ifs, llrs, homes, index, []) == {"IF-001": ["SR-001"]}
    assert rules.if_reached_srs(ifs, llrs, None, index, tcs) == {"IF-001": ["SR-001"]}


def test_a_requirement_reached_through_a_grandchild_is_judged_as_through_a_top_row(
    rules,
):
    """Implements: TC-564"""
    srs, llrs, ifs, index, homes, tcs = _tree_rows()
    assert rules.interface_form_gate_findings(srs, ifs, llrs, homes, index, tcs) == []
    unbridged = [dict(ifs[0], BridgedBy="DA-009")]
    [line] = rules.interface_form_gate_findings(srs, unbridged, llrs, homes, index, tcs)
    assert line.startswith("SR SR-001 is reached by boundary interface IF-001,")
