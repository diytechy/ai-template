"""The depth-0 FRAME registry (WI-442, sitting-2 §1R): `external.toml`.

Three tiers on one path — entities (`EXT-###`), boundary crossings (`B-##`) and
external-to-external relationships (`REL-###`) — plus the directional tie-back an
`IF-###` row carries when it REALIZES a crossing.

The frame's *content* is an operator ruling and nothing here judges it. What is
mechanized, and what this module pins, is the joining: a crossing names a
declared entity, a relationship names two, a tie-back names a declared crossing,
and every row carries the one maturity field the boundary rung reads
(`spine_rules.boundary_incomplete` — its own tests live in
tests/test_acceptance_level.py).
"""

import tomllib

from conftest import (
    ROOT,
    load_script,
    make_minimal_project,
    record_ids,
    run_py,
)

CARRIER = load_script("spine_carrier")
TRACE = load_script("trace")

LIVE = ROOT / "docs" / "requirements" / "external.toml"

# A complete, resolving frame — the fixture every mutation below starts from.
CLEAN_FRAME = """
[entity.EXT-001]
name = "Downstream adopter"
class = "operational"
description = "The team that adopts the package."
status = "Drafted"

[boundary.B-01]
entity = "EXT-001"
direction = "out"
carries = "the delivered package"
status = "Drafted"

[relationship.REL-001]
from = "EXT-001"
to = "EXT-001"
kind = "hands-off"
flow = "a flow this system is not a party to"
status = "Drafted"
"""


def _frame(scaffold, text=CLEAN_FRAME):
    (scaffold / "docs" / "requirements" / "external.toml").write_text(
        text, encoding="utf-8"
    )


def _run(scaffold, *args):
    record_ids(scaffold)
    return run_py(["scripts/trace.py", *args], cwd=scaffold)


# --- the carrier: three tiers, ONE path ---------------------------------------


def test_the_three_tiers_load_off_one_path_without_a_new_loader():
    """The whole reason the carrier keys registries by ID COLUMN rather than by
    path. `external.toml` is the first file to carry more than one tier, and it
    needed no loader change at all — `load(path, "B-ID")` returns exactly the
    crossings because the tier, not the file, is what the key names."""
    for id_col, table in (
        ("EXT-ID", "entity"),
        ("B-ID", "boundary"),
        ("REL-ID", "relationship"),
    ):
        assert CARRIER.REGISTRY_TABLE[id_col] == table
        rows = CARRIER.load(LIVE, id_col)
        assert rows, id_col
        assert all(r[id_col] for r in rows)
    # ...and the three do not bleed into each other.
    ext_ids = {r["EXT-ID"] for r in CARRIER.load(LIVE, "EXT-ID")}
    bif_ids = {r["B-ID"] for r in CARRIER.load(LIVE, "B-ID")}
    assert not (ext_ids & bif_ids)


def test_the_live_frame_is_the_LOCKED_one():
    """5 entities, 7 crossings, 1 relationship — the C1 sitting of the
    assumption-tier plan (docs/plans/2026-09-25-c1-sitting-package.md §1,
    ruled 2026-09-25), which redrew the frame sitting-2 §1R.7 locked at
    2026-08-13o (4/4/3 after the 13u removal of B-03 and the 2026-08-16q
    hosted-CI cut): the person and hosted CI drawn as parties, the
    read set returned as a crossing, the model runner promoted from a
    relationship to a crossing, and the Adopter folded into the
    person. A count is a weak assertion about most registries and a strong
    one here, because this frame is closed by a ruling: a row appearing or
    vanishing without a sitting is the defect, not a growth curve. THIS TEST
    IS EXPECTED TO BE EDITED BY A SITTING and by nothing else — it red-flagged
    the 2026-08-16q cut before that ruling had been written down anywhere,
    which is the behaviour to keep."""
    tables = tomllib.loads(LIVE.read_text(encoding="utf-8"))
    assert len(tables["entity"]) == 5
    assert len(tables["boundary"]) == 7
    assert len(tables["relationship"]) == 1
    # THE SPENT IDS, asserted rather than left to the counts, because a count
    # alone would be satisfied by any five entities. Each gap is load-bearing:
    # it keeps id and frame name aligned 1:1 rather than renumbering a locked
    # table, and `docs/id-watermark` keeps a mint from landing on one. EXT-003
    # (the Adopter) was dropped at C1 — an adopting team is the person operating
    # the kit in its own repository (EXT-006); EXT-004 (the cut hosted-CI
    # entity) stays spent although hosted CI is drawn again, as EXT-007.
    for gone in ("EXT-003", "EXT-004"):
        assert gone not in tables["entity"], gone
    # B-03 (removed 13u; its content came back as B-09), B-06/B-07 (the
    # 2026-08-16q cut; absorbed by B-11 — being outside design control is what
    # makes hosted CI an external party, not a reason to leave it undrawn) and
    # B-08 (13o: the vendored-doc check is not a crossing until a repository
    # vendors something).
    for gone in ("B-03", "B-06", "B-07", "B-08"):
        assert gone not in tables["boundary"], gone
    # REL-001 merged into REL-002 when EXT-003 went; REL-003 promoted to B-10
    # (the loop's invocation of a model runner crosses the operation frame);
    # REL-004 folded at 13o. REL-002 alone survives, as Transition.
    for gone in ("REL-001", "REL-003", "REL-004"):
        assert gone not in tables["relationship"], gone
    assert set(tables["relationship"]) == {"REL-002"}


def test_every_frame_row_carries_the_acceptance_element():
    """D12's requirement, from the file's FIRST commit: a frame with no acceptance
    element can never be accepted, and the rung that reads it would have nothing
    honest to read. Checked over every row of every tier, because a single
    unaccepted-by-omission crossing is what would silently clear rung 1."""
    tables = tomllib.loads(LIVE.read_text(encoding="utf-8"))
    for table in ("entity", "boundary", "relationship"):
        for rid, row in tables[table].items():
            assert row.get("status") in ("Drafted", "Accepted"), (table, rid)


def test_the_live_frame_acceptance_state_is_pinned():
    """The flip authority, asserted rather than asked for: a `status` cell here
    is the OPERATOR's to flip in a reviewed commit, and nothing the kit builds may
    set one. The pre-sign form of this test pinned {"Drafted"} and fired — as
    designed — at the 2026-08-20 sitting-3 acceptance, where the operator
    accepted the locked frame in writing (log Decisions 2026-08-20a); this
    edit IS that acceptance's sanctioned update. The tripwire now points the
    other way: the frame is uniformly Accepted, and any row leaving that state
    is again a failing test rather than a quiet line in a diff."""
    tables = tomllib.loads(LIVE.read_text(encoding="utf-8"))
    acceptances = {
        row.get("status")
        for table in ("entity", "boundary", "relationship")
        for row in tables[table].values()
    }
    assert acceptances == {"Accepted"}


# --- the join rules ------------------------------------------------------------


def test_a_clean_frame_produces_no_finding(scaffold):
    """The fixture floor every mutation below stands on: if a resolving frame
    already reported something, none of the bite-proofs would mean anything.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold)
    proc = _run(scaffold, "--strict")
    assert "FINDING (frame)" not in proc.stdout
    assert "references unknown" not in proc.stdout
    # ...and the report's frame section reads out the clean counts, so a silently
    # SKIPPED section cannot masquerade as a clean one.
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "## The depth-0 frame" in report
    assert "1 entity, 1 boundary-crossing and 1 relationship row(s)" in report


def test_a_crossing_naming_an_undeclared_entity_is_a_FINDING(scaffold):
    """Implements: TC-182"""
    make_minimal_project(scaffold)
    _frame(scaffold, CLEAN_FRAME.replace('entity = "EXT-001"', 'entity = "EXT-009"'))
    proc = _run(scaffold, "--strict")
    assert "boundary B-01 Entity references unknown EXT-009" in proc.stdout
    assert proc.returncode == 1


def test_a_relationship_naming_an_undeclared_entity_is_a_FINDING(scaffold):
    """Implements: TC-182"""
    make_minimal_project(scaffold)
    _frame(scaffold, CLEAN_FRAME.replace('to = "EXT-001"', 'to = "EXT-009"'))
    proc = _run(scaffold, "--strict")
    assert "relationship REL-001 To references unknown EXT-009" in proc.stdout
    assert proc.returncode == 1


def test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING(scaffold):
    """Implements: TC-182"""
    make_minimal_project(scaffold)
    _frame(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        "[interface.IF-001]\n"
        'owner = "src/demo"\n'
        'consumers = ["external:downstream adopter"]\n'
        'channel = "bytes"\n'
        'data = "the package"\n'
        'version = "v1"\n'
        'status = "Drafted"\n'
        'interface_to_external = "B-99"\n',
        encoding="utf-8",
    )
    proc = _run(scaffold, "--strict")
    # Read with the frame class's prefix: this row draws strict findings of its
    # own (its owner is a path, its party undeclared), so the exit code alone
    # cannot say the tie-back joined the failure set.
    assert (
        "FINDING (frame): IF IF-001 InterfaceToExternal references unknown "
        "crossing B-99" in proc.stdout
    )
    assert proc.returncode == 1


def test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS(
    scaffold,
):
    """Implements: TC-182"""
    # The other side of each rule above: a relationship's `from` party and an
    # interface's from-external tie-back, each read off the frame class's own
    # finding line for the reason the tie-back test gives.
    make_minimal_project(scaffold)
    _frame(scaffold, CLEAN_FRAME.replace('from = "EXT-001"', 'from = "EXT-009"'))
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        "[interface.IF-001]\n"
        'owner = "src/demo"\n'
        'consumers = ["external:downstream adopter"]\n'
        'channel = "bytes"\n'
        'data = "the package"\n'
        'version = "v1"\n'
        'status = "Drafted"\n'
        'interface_from_external = "B-98"\n',
        encoding="utf-8",
    )
    proc = _run(scaffold, "--strict")
    assert (
        "FINDING (frame): relationship REL-001 From references unknown EXT-009"
        in proc.stdout
    )
    assert (
        "FINDING (frame): IF IF-001 InterfaceFromExternal references unknown "
        "crossing B-98" in proc.stdout
    )
    assert proc.returncode == 1


def test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass(scaffold):
    """THE FALSE PASS AN ADVERSARIAL ROUND CAUGHT, pinned so it cannot return.

    The first version returned `[]` the moment the entity set was empty,
    reasoning that the rules below had nothing to resolve against. They did: six
    crossings referencing five entities that do not exist resolved to SILENCE,
    and the report then printed "every crossing Entity ... resolves" over the
    top of it — a literal false pass in the checker whose job is to prevent
    one. Not an exotic state either: it is the natural authoring order (draw the
    boundary, then name who is on the far side) and what a refactor that drops
    an entity block leaves behind.

    An empty frame stays vacuous; an empty entity set UNDER crossings or
    relationships is the finding.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    entity, rest = CLEAN_FRAME.split("[boundary.B-01]", 1)
    _frame(scaffold, "[boundary.B-01]" + rest)  # crossings + relationship, no entity
    proc = _run(scaffold, "--strict")
    assert "but NO entity" in proc.stdout
    assert proc.returncode == 1
    # ...and the report lists the finding in its frame section, and must not
    # print the clean sentence over the top of it.
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "but NO entity" in report.replace("\n", " ")
    assert "relationship From/To and IF tie-back \nresolves" not in report
    assert "IF tie-back resolves" not in report.replace("\n", " ")


def _the_guard_fires_over(scaffold, frame):
    """The no-entity guard over one frame: the finding, the strict exit, and the
    report's frame section listing it without the clean line over it."""
    make_minimal_project(scaffold)
    _frame(scaffold, frame)
    proc = _run(scaffold, "--strict")
    assert "but NO entity" in proc.stdout
    assert proc.returncode == 1, proc.stdout + proc.stderr
    report = (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8")
    assert "but NO entity" in report.replace("\n", " ")
    assert not _frame_section_prints_its_clean_line(scaffold)


def test_crossings_alone_with_NO_entity_declared_is_a_FINDING(scaffold):
    """The guard's crossing arm on its own: a frame of one crossing, with no
    entity and no relationship. The test above declares both, so a guard that
    fired only when both were present would pass it and fail this.

    Implements: TC-182
    """
    _, rest = CLEAN_FRAME.split("[boundary.B-01]", 1)
    crossing, _ = rest.split("[relationship.REL-001]", 1)
    _the_guard_fires_over(scaffold, "[boundary.B-01]" + crossing)


def test_relationships_alone_with_NO_entity_declared_is_a_FINDING(scaffold):
    """The guard's relationship arm on its own: a frame of one relationship,
    with no entity and no crossing.

    Implements: TC-182
    """
    _, relationship = CLEAN_FRAME.split("[relationship.REL-001]", 1)
    _the_guard_fires_over(scaffold, "[relationship.REL-001]" + relationship)


def test_a_frame_declaring_NOTHING_stays_vacuous(scaffold):
    """The other side of the rule above, so the fix cannot over-correct into "an
    empty external.toml is broken" — an adopter who creates the file before
    filling it is mid-authoring, not in error.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold, "# nothing declared yet\n")
    proc = _run(scaffold, "--strict")
    assert "but NO entity" not in proc.stdout
    assert proc.returncode == 0


def test_the_frame_rules_are_VACUOUS_without_the_registry(scaffold):
    """The applies-when, at the checker tier. A project that declares no boundary
    has no `external.toml`, and every rule above must then say nothing at all —
    not "no entities declared", which would make the frame mandatory by the back
    door for every adopter who never wanted it.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    # bootstrap SCAFFOLDS the file (inert, `-000` rows only). Deleting it is what
    # "a project that never adopts the tier" actually looks like — the same act
    # ADOPTING.md tells an adopter to take for any registry they do not want.
    (scaffold / "docs" / "requirements" / "external.toml").unlink()
    proc = _run(scaffold, "--strict")
    assert "FINDING (frame)" not in proc.stdout
    assert "depth-0 frame" not in (scaffold / "docs" / "test" / "report.md").read_text(
        encoding="utf-8"
    )


def _frame_section_prints_its_clean_line(scaffold):
    """Whether the report's frame section, which must be printed, says every
    reference resolves (read with its line breaks folded)."""
    report = " ".join(
        (scaffold / "docs" / "test" / "report.md").read_text(encoding="utf-8").split()
    )
    assert "## The depth-0 frame" in report
    return "IF tie-back resolves" in report


def test_a_frame_declaring_entities_and_no_crossing_judges_every_reference(scaffold):
    """Once the frame declares any row, every reference into it is judged. A
    frame of entities alone declares no crossing, so a requirement boundary
    reference and an interface tie-back naming one are each a dangling
    reference. Waiting for the first crossing instead left both unjudged while
    the frame section printed that every tie-back resolves: the false pass the
    no-entity guard above exists to prevent. Each reference is run alone, so
    each one is seen to keep the clean line off.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold, '[entity.EXT-001]\nname = "A"\nclass = "operational"\n')
    _srs(scaffold, 'boundary_refs = ["B-99"]\n')
    proc = _run(scaffold, "--strict")
    assert (
        "FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing "
        "B-99" in proc.stdout
    )
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert not _frame_section_prints_its_clean_line(scaffold)
    # The tie-back alone, read off the frame class's own line for the reason
    # the tie-back test gives: the interface row draws strict findings of its
    # own.
    _srs(scaffold)
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        "[interface.IF-001]\n"
        'owner = "src/demo"\n'
        'consumers = ["external:downstream adopter"]\n'
        'channel = "bytes"\n'
        'data = "the package"\n'
        'version = "v1"\n'
        'status = "Drafted"\n'
        'interface_to_external = "B-99"\n',
        encoding="utf-8",
    )
    proc = _run(scaffold, "--strict")
    assert (
        "FINDING (frame): IF IF-001 InterfaceToExternal references unknown "
        "crossing B-99" in proc.stdout
    )
    assert not _frame_section_prints_its_clean_line(scaffold)


# --- SN-037's SR -> boundary rule, at its two severities -----------------------


def _srs(scaffold, extra_keys=""):
    # `make_minimal_project` writes the CSV carrier; the dual-home refusal is
    # deliberate and hard, so the legacy file goes when the TOML one arrives.
    csv = scaffold / "docs" / "requirements" / "system-requirements.csv"
    if csv.exists():
        csv.unlink()
    (scaffold / "docs" / "requirements" / "system-requirements.toml").write_text(
        "[requirement.SR-001]\n"
        'title = "Addition"\n'
        'sn_refs = ["SN-001"]\n'
        "{}"
        'requirement = "The system shall add two numbers."\n'
        'rationale = "Realizes SN-001."\n'
        'acceptance_criteria = "add(1,2) == 3"\n'
        'priority = "M"\n'
        'verification_method = "Test"\n'
        'status = "Accepted"\n'.format(extra_keys),
        encoding="utf-8",
    )


def test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding(scaffold):
    """The half of SN-037 that can be true today, and the only half that is an
    error: a dangling reference, exactly like an SR citing a deleted SN.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold)
    _srs(scaffold, 'boundary_refs = ["B-99"]\n')
    proc = _run(scaffold, "--strict")
    assert "SR SR-001 Boundary-Refs references unknown crossing B-99" in proc.stdout
    assert proc.returncode == 1


def test_an_SR_naming_a_DECLARED_crossing_is_clean(scaffold):
    """Implements: TC-182"""
    make_minimal_project(scaffold)
    _frame(scaffold)
    _srs(scaffold, 'boundary_refs = ["B-01"]\n')
    proc = _run(scaffold, "--strict")
    assert "Boundary-Refs references unknown" not in proc.stdout
    # ...and the crossing is no longer reported as named by nobody.
    assert "named by NO requirement" not in proc.stdout


def test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error(scaffold):
    """The other half, and the severity split is the point. "Every SR references
    a declared interface" is SN-037's wording, but enforcing it the day the column
    ships would fail every row in the registry for work the re-tier campaign owns
    — and under a form rule that is itself a guideline with recorded waivers. A
    gate that fails everything on day one is a gate someone turns off.

    So: ONE line carrying the count the campaign has to move, on the advisory
    pipe, with the exit code untouched.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold)
    _srs(scaffold)  # no boundary_refs at all
    proc = _run(scaffold, "--strict")
    assert "SR->boundary coverage: 1 of 1 requirement(s) name no crossing" in (
        proc.stdout
    )
    assert proc.returncode == 0
    # One summary line, not one per row — the ergonomic rule the retired
    # seam-TC warn had already learned.
    assert len([ln for ln in proc.stdout.splitlines() if "->boundary" in ln]) == 1


def test_the_realization_gap_is_REPORTED_and_never_gated(scaffold):
    """Decision 6's question — a crossing with no realizing IF row — deferred BY
    RULING to post-schema. It is visible (a deferral nobody can see is a
    deferral nobody honours) and it changes no exit code, which is the same
    restraint that keeps `boundary_incomplete` reading acceptance rather than
    realization coverage.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold)
    _srs(scaffold, 'boundary_refs = ["B-01"]\n')
    proc = _run(scaffold, "--strict")
    assert "boundary crossing(s) realized by NO interface row: B-01" in proc.stdout
    assert proc.returncode == 0


def test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each(
    scaffold,
):
    """Implements: TC-182"""
    # Two crossings, so each list must name EVERY one on its single line: a list
    # that stopped at its first entry, or a line per crossing, passes every
    # one-crossing test above.
    make_minimal_project(scaffold)
    _frame(
        scaffold,
        CLEAN_FRAME.replace(
            "[relationship.REL-001]",
            "[boundary.B-02]\n"
            'entity = "EXT-001"\n'
            'direction = "in"\n'
            'carries = "the adopter\'s request"\n'
            'status = "Drafted"\n\n'
            "[relationship.REL-001]",
        ),
    )
    _srs(scaffold)  # no boundary_refs at all
    proc = _run(scaffold, "--strict")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    lines = proc.stdout.splitlines()
    for needle, named in (
        ("->boundary coverage", "1 of 1 requirement(s)"),
        ("named by NO requirement", "B-01, B-02"),
        ("realized by NO interface row", "B-01, B-02"),
    ):
        hits = [ln for ln in lines if needle in ln]
        assert len(hits) == 1, (needle, hits)
        assert named in hits[0], (needle, hits[0])


def test_the_SR_boundary_rule_is_vacuous_without_a_frame(scaffold):
    """Implements: TC-182"""
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "external.toml").unlink()
    _srs(scaffold, 'boundary_refs = ["B-99"]\n')
    proc = _run(scaffold, "--strict")
    assert "Boundary-Refs" not in proc.stdout
    assert "->boundary coverage" not in proc.stdout


# --- one vacuity condition: a project declaring no frame -----------------------


def _a_project_declaring_no_frame_draws_nothing_from_it(scaffold):
    """The silence SR-162 grants a project declaring no frame, read over every
    reference the frame's rules could judge. SR-001 names the crossing B-99 and
    SR-002 names none, both traced through the scaffold's one design row and
    test case, so the strict run has nothing to fail on but what the frame
    raises; then an interface tie-back names B-99 too."""
    _srs(scaffold, 'boundary_refs = ["B-99"]\n')
    srs = scaffold / "docs" / "requirements" / "system-requirements.toml"
    one = srs.read_text(encoding="utf-8")
    two = one.replace("SR-001", "SR-002").replace('boundary_refs = ["B-99"]\n', "")
    srs.write_text(one + "\n" + two, encoding="utf-8")
    for path, old, new in (
        (
            scaffold / "docs" / "requirements" / "low-level-requirements.csv",
            "LLR-001,SR-001,",
            "LLR-001,SR-001;SR-002,",
        ),
        (
            scaffold / "docs" / "test" / "test-cases.csv",
            "TC-001,SR-001;LLR-001,",
            "TC-001,SR-001;SR-002;LLR-001,",
        ),
    ):
        text = path.read_text(encoding="utf-8")
        assert old in text, path
        path.write_text(text.replace(old, new), encoding="utf-8")
    report = scaffold / "docs" / "test" / "report.md"
    proc = _run(scaffold, "--strict")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "FINDING (frame)" not in proc.stdout
    assert "Boundary-Refs" not in proc.stdout
    # The one advisory line a project with no crossing could draw: the other
    # two each list declared crossings, and there are none to list.
    assert "->boundary coverage" not in proc.stdout
    assert "depth-0 frame" not in report.read_text(encoding="utf-8")
    # The tie-back stands down on the same condition. The interface row draws
    # strict findings of its own, so this run reads the frame class's lines.
    (scaffold / "docs" / "requirements" / "interfaces.toml").write_text(
        "[interface.IF-001]\n"
        'owner = "src/demo"\n'
        'consumers = ["external:downstream adopter"]\n'
        'channel = "bytes"\n'
        'data = "the package"\n'
        'version = "v1"\n'
        'status = "Drafted"\n'
        'interface_to_external = "B-99"\n',
        encoding="utf-8",
    )
    proc = _run(scaffold, "--strict")
    assert "FINDING (frame)" not in proc.stdout
    assert "references unknown crossing" not in proc.stdout
    assert "depth-0 frame" not in report.read_text(encoding="utf-8")


def test_a_frame_registry_declaring_no_row_draws_nothing_from_the_frame(scaffold):
    """A frame registry declaring no entity, crossing or relationship is a
    project declaring no frame: an adopter who creates the file before filling
    it is mid-authoring, not in error.

    Implements: TC-182
    """
    make_minimal_project(scaffold)
    _frame(scaffold, "# nothing declared yet\n")
    _a_project_declaring_no_frame_draws_nothing_from_it(scaffold)


def test_an_absent_frame_registry_draws_nothing_from_the_frame(scaffold):
    """Implements: TC-182"""
    make_minimal_project(scaffold)
    (scaffold / "docs" / "requirements" / "external.toml").unlink()
    _a_project_declaring_no_frame_draws_nothing_from_it(scaffold)


# --- the schema tier (warn-first, like IF/CMP) ---------------------------------


def test_an_out_of_vocabulary_frame_value_WARNS_and_never_fails(scaffold):
    """The frame tiers join the ADVISORY schema tier, the same ruled warn-first
    sequencing IF and CMP got at WI-443 — a vocabulary is closed the moment it is
    stated, and promotion to ERROR is a later, separate decision. The resolution
    rules above are hard; a typo in a vocabulary cell is not."""
    make_minimal_project(scaffold)
    _frame(scaffold, CLEAN_FRAME.replace('class = "operational"', 'class = "vendor"'))
    proc = _run(scaffold, "--strict")
    assert "EXT EXT-001 has Class='vendor'" in proc.stdout
    assert "not in the closed vocabulary" in proc.stdout
    # ...and it did not join the failure set. The EXIT CODE is the half this
    # test is NAMED for, and asserting only the absent FINDING line left "never
    # fails" untested — promoting the frame schema tier to --strict would have
    # kept this passing.
    assert "FINDING (frame)" not in proc.stdout
    assert proc.returncode == 0


def test_an_empty_required_frame_field_WARNS(scaffold):
    make_minimal_project(scaffold)
    _frame(scaffold, CLEAN_FRAME.replace('carries = "the delivered package"\n', ""))
    proc = _run(scaffold, "--strict")
    assert "B B-01 has empty required field Carries" in proc.stdout
    assert proc.returncode == 0  # warn-first, like the IF/CMP schema tier


def test_the_example_rows_are_inert(scaffold):
    """The `-000` convention, applied to a registry whose ids are NOT three
    digits. `B-000` and `EXT-000` must be skipped exactly like `IF-000`, or a
    freshly bootstrapped repo reports findings against the template it just
    copied — and the crossing example, which points at `EXT-000`, would resolve
    against nothing."""
    make_minimal_project(scaffold)
    template = (
        ROOT / "project-trajectory" / "registries" / "external.template.toml"
    ).read_text(encoding="utf-8")
    _frame(scaffold, template)
    proc = _run(scaffold, "--strict")
    assert "FINDING (frame)" not in proc.stdout
    assert "EXT-000" not in proc.stdout
    assert TRACE.is_example("B-000") and TRACE.is_example("EXT-000")
