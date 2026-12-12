# WI-1159 build record: TC-182 states what the requirement join's finding names and drives each arm of the frame's no-entity guard

Built on the maintenance branch `maint/wi-1159`, at `f74cee659` (tree
`440922c68`), from [the spec](../../archive/work/complete/WI-1159-tc182-join-and-guard-arms.md)
(`planmode = "none"`), its specref, the forty-seventh sitting's verdict
([`001-ADJUDICATE-9b95c87.md`](../../reviews/wi-1158-adjudicate-47th-sitting/001-ADJUDICATE-9b95c87.md)),
and the coordinator's brief `D:/rt1159/brief-1159.md`. One builder session,
with the commit hooks on. No id was minted, no status moved, no snapshot was
taken in the worktree, and there is no decisions record: every call made
here is stated by a row or the brief, or is about conducting the run. No
code, shipped script or template changed, so there is no RESYNC entry.
Scratch for every figure below is under `D:/rt1159/build/` (logs, the
scripts, the breakage harness); section 9 is the run table every quoted
figure points at.

## 1. The commits

| Commit | Tree | What |
|---|---|---|
| `916919ecd` (C1) | `31b5734af` | the two guard-arm tests; TC-182's `method` (D1 and D2) and its regenerated `evidence`; the views |
| C2 | | this close-out: this record, the Deliverable, the move to `docs/archive/work/complete/`, the cleared `specref`, the log fragment, the views |

## 2. The spec's facts, read against the code and tests at `f74cee659`

Each fact the spec's Context states was read in the code and the tests
before building on it; none was found false.

- **D1.** `test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding`
  asserts `SR SR-001 Boundary-Refs references unknown crossing B-99` in the
  strict run's output, and exit 1, over the clean frame.
  `test_a_frame_declaring_entities_and_no_crossing_judges_every_reference`
  asserts `FINDING (frame): SR SR-001 Boundary-Refs references unknown
  crossing B-99`, exit 1 and no clean line, over a frame of one entity. Both
  lines name the requirement and the crossing, and both tests are in
  TC-182's evidence. The finding is built in one line of the requirement
  join (`sr_boundary_findings`, `project-trajectory/scripts/trace.py` line
  2311): `f"SR {sid} Boundary-Refs references unknown crossing {x}"`.
- **D2.** The frame resolver (`frame_findings`) returns at once on an empty
  entity set, after its guard (line 2244, `if bifs or rels:`) appends
  `external.toml declares {} crossing(s) and {} relationship(s) but NO
  entity — every reference in them resolves to nothing`. With no entity the
  per-reference checks never run, so the guard is the only finding the
  resolver gives such a frame. The one guard test,
  `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`,
  drives a frame of one crossing and one relationship.
- **The report.** The frame section (`_frame_report_section`) prints its
  clean line ("... every crossing Entity, relationship From/To and IF
  tie-back resolves.") only when the frame class holds no finding, and
  otherwise lists each finding as `- <finding>`.
- **LLR-187's wording.** "A frame declaring crossings or relationships but
  no entity" is what the code does: it fires on either, and the probe
  (section 4) shows each arm alone drawing the finding. No stop.

One reading note, not a false fact: a frame of crossings or relationships
with no entity still declares a row, so the requirement join and the
tie-back resolver judge. Over the scaffold's minimal project (no boundary
reference, no interface row) they raise advisories only, so the guard's
finding is the run's one strict finding and exit 1 is its doing: under
breakages G1 to G3 the broken arm's run exits 0 (section 4).

## 3. D1: the Method's text, and the assertion that holds it

TC-182's requirement-join claim now reads "a requirement naming an
undeclared crossing is a HARD finding naming the requirement and the
crossing, and a declared one is clean", in LLR-187's words ("a finding
naming the requirement and the crossing"); SR-162's acceptance asks for
the finding "naming the row". The assertion that holds it is
`test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding`'s
`assert "SR SR-001 Boundary-Refs references unknown crossing B-99" in
proc.stdout`, beside its `assert proc.returncode == 1` (HARD). The
entities-only frame's test asserts the same line under the frame class's
prefix (the verdict: it "may share the assertion"). The VACUITY THAT IS
REAL claim keeps its words, as the brief directs.

**The proof.** Two one-line breakages of the finding's text, one per name
it carries, each run by the harness of section 4 (runs J1, J2):

| Id | One line (`trace.py` line 2311) | pytest | The join's line as the probe saw it |
|---|---|---|---|
| J1 | the crossing dropped: `f"SR {sid} Boundary-Refs references unknown crossing {x}"` -> `f"SR {sid} Boundary-Refs references unknown crossing"` | `2 failed, 3 passed in 8.54s` | `FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing` |
| J2 | the requirement dropped: the same line -> `f"SR Boundary-Refs references unknown crossing {x}"` | `2 failed, 3 passed in 9.06s` | `FINDING (frame): SR Boundary-Refs references unknown crossing B-99` |

Each time the two failures are the two requirement-join tests; the three
guard tests pass. J1 as pytest printed it:

```text
E   assert 'SR SR-001 Boundary-Refs references unknown crossing B-99' in 'WARNING (advisory): boundary crossing(s) named by NO requirement: B-01 — a crossing with no SR is a frame nobody has ...fied-mechanized=1 verified-demonstrated=0 verified-vouched=0 watermark-advisories=1. Report -> docs\\test\\report.md\n'
E   assert 'FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing B-99' in 'WARNING (advisory): EXT EXT-001 has empty required field Description\nWARNING (advisory): EXT EXT-001 has empty requi...fied-mechanized=1 verified-demonstrated=0 verified-vouched=0 watermark-advisories=1. Report -> docs\\test\\report.md\n'
FAILED tests/test_external_frame.py::test_a_frame_declaring_entities_and_no_crossing_judges_every_reference
FAILED tests/test_external_frame.py::test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding
```

In both the exit stays 1: the finding still joins the strict failure set,
and only what it names fails. So the naming assertion, not the exit code,
is what holds D1.

## 4. D2: each arm of the guard, the tests and their breakages

**The tests** (`tests/test_external_frame.py`, beside the existing guard
test, each tagged `Implements: TC-182`). One helper,
`_the_guard_fires_over(scaffold, frame)`, makes the minimal project, writes
the frame and runs `trace.py --strict`, then asserts what the existing test
asserts: `but NO entity` in the output, exit 1, `but NO entity` in the
report, and the report's frame section printed without its clean line
(through the file's `_frame_section_prints_its_clean_line`). The frames are
cut from the file's `CLEAN_FRAME`:

| Frame | Test |
|---|---|
| one crossing, NO entity and no relationship | `test_crossings_alone_with_NO_entity_declared_is_a_FINDING` (new) |
| one relationship, NO entity and no crossing | `test_relationships_alone_with_NO_entity_declared_is_a_FINDING` (new) |
| one crossing and one relationship, NO entity | `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass` (kept, unchanged) |

The guard's finding is in the report once, inside the frame section (the
probe reads the section's text): `- external.toml declares 1 crossing(s)
and 0 relationship(s) but NO entity — every reference in them resolves to
nothing`, and `0 crossing(s) and 1 relationship(s)` for the other arm. So
"in the report" reads as "in the frame section" over these frames, as in
the existing test.

**No red first.** The code fires on either arm, so both new tests pass on
the base (run X0: `5 passed in 10.25s`, the five tests of the harness,
every probe line `PASS`). Each arm is proved by breakage instead.

**The harness.** `D:/rt1159/build/breakage.py <worktree> <id>` writes one
breakage into `project-trajectory/scripts/trace.py` (asserting the old text
occurs once), runs five tests (the two requirement-join tests and the
three guard tests: `pytest -p no:cacheprovider -n 5 -q --tb=line
--basetemp D:/rt1159/pt/brk-<id>`) and the per-assertion probe
(`D:/rt1159/build/probe.py`, which builds each state with the test
module's own helpers and evaluates every assertion separately), then
restores the file byte for byte and checks its sha256 (`08099055da14be6d`
after every run). It ran on C1's test file (blob `cce08930a`) and
`trace.py` as at the base and at C1 (blob `367f94830`, unchanged by this
item). In the probe's lines, "exit 1 (was N)" gives the exit the run
returned.

| Id | One line (`trace.py` line 2244) | pytest | Failed | Assertions the probe saw fail |
|---|---|---|---|---|
| G1 | `if bifs or rels:` -> `if bifs and rels:` | `2 failed, 3 passed in 10.61s` | both new arms | crossings alone and relationships alone: `but NO entity` in the output, exit 1 (was 0), `but NO entity` in the report, the section without its clean line |
| G2 | `if bifs or rels:` -> `if bifs:` | `1 failed, 4 passed in 11.61s` | `test_relationships_alone_with_NO_entity_declared_is_a_FINDING` | relationships alone: the same four |
| G3 | `if bifs or rels:` -> `if rels:` | `1 failed, 4 passed in 10.61s` | `test_crossings_alone_with_NO_entity_declared_is_a_FINDING` | crossings alone: the same four |

The existing both-arms test passes under all three, which is the gap the
verdict named. Under each, the broken arm's frame section prints the false
pass the guard exists to prevent, as the probe read it under G1:

```text
(crossings alone) frame section = '(external.toml resolution) 0 entity, 1 boundary-crossing and 0 relationship row(s); every crossing Entity, relationship From/To and IF tie-back resolves.'
(relationships alone) frame section = '(external.toml resolution) 0 entity, 0 boundary-crossing and 1 relationship row(s); every crossing Entity, relationship From/To and IF tie-back resolves.'
```

G1's failures as pytest printed them (G2 and G3 print the one line each):

```text
E   assert 'but NO entity' in 'WARNING (advisory): SR->boundary coverage: 1 of 1 requirement(s) name no crossing in Boundary-Refs (SN-037; the re-ti...fied-mechanized=1 verified-demonstrated=0 verified-vouched=0 watermark-advisories=1. Report -> docs\\test\\report.md\n'
FAILED tests/test_external_frame.py::test_crossings_alone_with_NO_entity_declared_is_a_FINDING
FAILED tests/test_external_frame.py::test_relationships_alone_with_NO_entity_declared_is_a_FINDING
```

Every new assertion fails under at least one breakage except the
precondition "frame section printed", which keeps the clean-line assertion
from passing over a skipped section and holds before and after. After each
run the file's sha256 was the restored one.

## 5. The changed cells, before and after

### TC-182 `method` (`docs/test/test-cases.toml`), C1

Before, at `f74cee659`:

```text
Five claims, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one as its from party and as its to party, and an interface tie-back naming an undeclared crossing on its to-external side and on its from-external side are each reported naming the row, the cell and the reference, and each joins the strict failure set, a tie-back's read off the frame class's own finding line because the fixture's interface row draws findings of its own; a clean frame is silent, and the report's frame section reads out its counts. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings and relationships but NO entity is a finding in its own right that fails the strict run, listed in the report's frame section, which does not print the clean line over it. VACUITY THAT IS REAL: only a project declaring no frame is vacuous. A frame declaring entities and no crossing has its references judged: an interface tie-back and a requirement boundary reference each naming an undeclared crossing are each a strict finding, and the report's frame section does not print its clean line over either; a frame registry declaring nothing, with one requirement naming a crossing and one naming none, draws no frame finding, no requirement-join finding, no advisory line and no frame section and passes the strict run, and an interface tie-back naming a crossing draws no frame finding there either; an absent frame registry draws the same. THE REQUIREMENT JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding and a declared one is clean; over a frame of two crossings that no requirement names and no tie-back realizes, the uncovered-requirement count, the crossings named by no requirement and the realization gap are each exactly one advisory line, each list naming both crossings, and the strict run exits zero. THE INTERFACE'S ENDPOINTS: an interface row naming no owner, and one naming neither requestors nor consumers, are each one advisory naming the row and the strict run exits zero — the observable is this parent's while the checkers that raise it are the interface tier's own, so the assertion is on the message and the exit code together.
```

After, at `916919ecd`:

```text
Five claims, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one as its from party and as its to party, and an interface tie-back naming an undeclared crossing on its to-external side and on its from-external side are each reported naming the row, the cell and the reference, and each joins the strict failure set, a tie-back's read off the frame class's own finding line because the fixture's interface row draws findings of its own; a clean frame is silent, and the report's frame section reads out its counts. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings but NO entity and no relationship, one declaring relationships but NO entity and no crossing, and one declaring crossings and relationships but NO entity are each a finding in its own right that fails the strict run, listed in the report's frame section, which does not print the clean line over it. VACUITY THAT IS REAL: only a project declaring no frame is vacuous. A frame declaring entities and no crossing has its references judged: an interface tie-back and a requirement boundary reference each naming an undeclared crossing are each a strict finding, and the report's frame section does not print its clean line over either; a frame registry declaring nothing, with one requirement naming a crossing and one naming none, draws no frame finding, no requirement-join finding, no advisory line and no frame section and passes the strict run, and an interface tie-back naming a crossing draws no frame finding there either; an absent frame registry draws the same. THE REQUIREMENT JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding naming the requirement and the crossing, and a declared one is clean; over a frame of two crossings that no requirement names and no tie-back realizes, the uncovered-requirement count, the crossings named by no requirement and the realization gap are each exactly one advisory line, each list naming both crossings, and the strict run exits zero. THE INTERFACE'S ENDPOINTS: an interface row naming no owner, and one naming neither requestors nor consumers, are each one advisory naming the row and the strict run exits zero — the observable is this parent's while the checkers that raise it are the interface tier's own, so the assertion is on the message and the exit code together.
```

Two places move, word for word (a word diff of the two texts,
`D:/rt1159/build/method-before.txt` against `method-after.txt`): the guard
claim's frame ("a frame declaring crossings and relationships but NO entity
is" becomes "a frame declaring crossings but NO entity and no relationship,
one declaring relationships but NO entity and no crossing, and one
declaring crossings and relationships but NO entity are each"), and the
requirement join's HARD finding gains "naming the requirement and the
crossing,". Every other word is kept. The arms say "no relationship" and
"no crossing" so that a frame declaring both cannot stand in for either
arm, which is the gap the verdict named. The cell was written by exact
replacement (`D:/rt1159/build/c1_rows.py`), which asserts each replaced
phrase occurs once in the cell and in the file, and reads the registry back
through `tomllib`, requiring TC-182's `method` to equal its intended text
and every other cell of every row to be unchanged (`ok: changed
['test.TC-182.method']`).

### TC-182 `evidence` (`docs/test/test-cases.toml`), C1

Regenerated from the tags (run E1, `trace: evidence regenerated for
TC-182`). Before (19 parts), at `f74cee659`:

```text
tests/test_external_frame.py::test_a_clean_frame_produces_no_finding
tests/test_external_frame.py::test_a_crossing_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_a_relationship_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING
tests/test_external_frame.py::test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass
tests/test_external_frame.py::test_a_frame_declaring_NOTHING_stays_vacuous
tests/test_external_frame.py::test_the_frame_rules_are_VACUOUS_without_the_registry
tests/test_external_frame.py::test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding
tests/test_external_frame.py::test_an_SR_naming_a_DECLARED_crossing_is_clean
tests/test_external_frame.py::test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error
tests/test_external_frame.py::test_the_realization_gap_is_REPORTED_and_never_gated
tests/test_external_frame.py::test_the_SR_boundary_rule_is_vacuous_without_a_frame
tests/test_external_frame.py::test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS
tests/test_external_frame.py::test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each
tests/test_trace_interfaces.py::test_a_missing_owner_is_the_required_field_rule_not_a_second_one
tests/test_trace_interfaces.py::test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn
tests/test_external_frame.py::test_a_frame_declaring_entities_and_no_crossing_judges_every_reference
tests/test_external_frame.py::test_a_frame_registry_declaring_no_row_draws_nothing_from_the_frame
tests/test_external_frame.py::test_an_absent_frame_registry_draws_nothing_from_the_frame
```

After (21 parts), at `916919ecd`:

```text
tests/test_external_frame.py::test_a_clean_frame_produces_no_finding
tests/test_external_frame.py::test_a_crossing_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_a_relationship_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING
tests/test_external_frame.py::test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass
tests/test_external_frame.py::test_a_frame_declaring_NOTHING_stays_vacuous
tests/test_external_frame.py::test_the_frame_rules_are_VACUOUS_without_the_registry
tests/test_external_frame.py::test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding
tests/test_external_frame.py::test_an_SR_naming_a_DECLARED_crossing_is_clean
tests/test_external_frame.py::test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error
tests/test_external_frame.py::test_the_realization_gap_is_REPORTED_and_never_gated
tests/test_external_frame.py::test_the_SR_boundary_rule_is_vacuous_without_a_frame
tests/test_external_frame.py::test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS
tests/test_external_frame.py::test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each
tests/test_trace_interfaces.py::test_a_missing_owner_is_the_required_field_rule_not_a_second_one
tests/test_trace_interfaces.py::test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn
tests/test_external_frame.py::test_a_frame_declaring_entities_and_no_crossing_judges_every_reference
tests/test_external_frame.py::test_a_frame_registry_declaring_no_row_draws_nothing_from_the_frame
tests/test_external_frame.py::test_an_absent_frame_registry_draws_nothing_from_the_frame
tests/test_external_frame.py::test_crossings_alone_with_NO_entity_declared_is_a_FINDING
tests/test_external_frame.py::test_relationships_alone_with_NO_entity_declared_is_a_FINDING
```

The 19 parts keep their order, and the two new tests are appended. The
test holding each new assertion is listed: D1's,
`test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding` (and the
entities-only frame's test), was already there; D2's two arms are the two
new parts, and the both-arms test was already there.

## 6. The cell-by-cell identity check

`D:/rt1159/build/cellcheck.py` parses each registry at two revisions with
`tomllib` and compares every cell of every row. Base to C1 (run I1):

```text
docs/requirements/stakeholder-needs.toml: 0 cell(s) changed, 223 cell(s) identical
docs/requirements/system-requirements.toml: 0 cell(s) changed, 1790 cell(s) identical
   SR-159: 13 cell(s), all identical
   SR-162: 12 cell(s), all identical
docs/requirements/low-level-requirements.toml: 0 cell(s) changed, 2846 cell(s) identical
   LLR-187: 7 cell(s), all identical
docs/test/test-cases.toml: 2 cell(s) changed, 4458 cell(s) identical
   changed: test.TC-182.evidence
   changed: test.TC-182.method
docs/requirements/interfaces.toml: 0 cell(s) changed, 1904 cell(s) identical
docs/requirements/external.toml: 0 cell(s) changed, 80 cell(s) identical
```

| Row | Cells changed | Cells byte-identical |
|---|---|---|
| TC-182 | `method`, `evidence` | `verifies`, `level`, `tier`, `expected`, `automated`, `status`, `phase` |
| SR-162, LLR-187, SR-159 (read only) | none | every cell |

TC-182's `status` stays `Accepted`; `expected` ("Satisfies the acceptance
folded into LLR-187 (parent SR-162)") and `verifies` (`SR-162`, `LLR-187`)
still fit, as the verdict found. The close-out changes no registry.

## 7. The row against the three row rules

**Rule 1 (no code names).** The two new phrases name no function, file,
module, symbol, flag or test; the evidence cell lists test ids by its own
convention. The commit hook's `row-text-no-code` step passed on C1 (run
H1).

**Rule 2 (one obligation, every clause tested).** The requirement join's
"HARD finding naming the requirement and the crossing" is held by
`test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding` (the line and
exit 1), proved by J1 and J2. The guard's three frames are held by the
three guard tests, each asserting the strict finding, its listing in the
report's frame section, and the absent clean line; G1 to G3 prove the two
new arms. Every other clause keeps its words and the tests its last
amendments named ([WI-1105's record](../WI-1105/record.md), section 5, and
[WI-1151's](../WI-1151/record.md), section 5, map them); no test was
removed or changed.

**Rule 3 (a child within its parent).** LLR-187: "A frame declaring
crossings or relationships but no entity is itself a finding that joins the
strict failure set, not a vacuous pass"; the three frames are that clause's
two arms and their union, and "fails the strict run, listed in the
report's frame section, which does not print the clean line over it"
follows its report clause ("saying every reference resolves when the frame
class holds no finding, and otherwise each finding of the class on its own
line"). LLR-187: "one naming an undeclared crossing is a finding naming the
requirement and the crossing, and it joins the strict failure set"; SR-162:
"A Boundary-Refs value naming an undeclared crossing joins the strict
failure set naming the row". The new phrase is LLR-187's own words and
asks for nothing SR-162 does not. The row narrates no change.

## 8. The strict trace, and the dry run

`trace.py --root . --strict` on the base (run B0, `trace-base.txt`, 177
lines, exit 0) and on C1's tree (run S1) are byte-identical; so is the
close-out's (run S2). Its summary line, each time: `Traceability: SN=31
SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137
verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0
components=4 component-findings=0 interfaces=250 interface-findings=0
ac-advisories=1 paraphrase-advisories=2 domain-advisories=5.`

**The dry run (run D1).** In a throwaway clone, `D:/rt1159/dry` (`git clone
--no-checkout` of the worktree's repository, checked out at C1
`916919ecd`, tree `31b5734af`), from the clone's root with the worktree's
venv Python (`D:/rt1159/build/dry-i.log`):

```text
$ python project-trajectory/scripts/intake.py snapshot --reaccepts TC-182
intake: snapshot: 1 registry file(s) copied to docs/archive/last_accepted (RE-ACCEPTED: TC-182 — recorded in the snapshot's stamp)
exit=0
$ python project-trajectory/scripts/trace.py --root . --strict
exit=0
Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5. Report -> docs\test\report.md
```

The strict trace's whole output is byte-identical to C1's (run S1). The
record copy against the live registries, row for row
(`D:/rt1159/build/copycheck.py`: the copy before the act against the copy
after it, then the copy against the live registry):

```text
docs/requirements/stakeholder-needs.toml: rows moved in the copy: []; copy rows differing from live: ['SN-037']; copy == live bytes: False
docs/requirements/system-requirements.toml: rows moved in the copy: []; copy rows differing from live: []; copy == live bytes: True
docs/requirements/low-level-requirements.toml: rows moved in the copy: []; copy rows differing from live: []; copy == live bytes: True
docs/test/test-cases.toml: rows moved in the copy: ['TC-182']; copy rows differing from live: []; copy == live bytes: True
docs/requirements/external.toml: rows moved in the copy: []; copy rows differing from live: []; copy == live bytes: True
```

Only TC-182 moved in the copy, and the test-case copy is byte-identical to
its live registry. SN-037 alone still differs among the spine registries:
it was blessed at the forty-sixth sitting and waits for the operator's
signature, outside this item. The interface registry's copy also differs
from live on most rows (`owner`, `data` and other cells; its copy was last
written at act 184, `0e67ffffb`, and the registry has been reworked since).
The act touched none of it; it is standing and outside this item. The act
appended act 255 to `acts.toml` (`reaccepted = ["TC-182"]`, `copied =
["docs/test/test-cases.toml"]`, `kept = []`) and one stamp line to the
record's `README.md`; nothing else in the clone changed. No finding, so
nothing changed after the dry run.

## 9. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is `py
-m pytest`. Every pytest run of mine passed `-p no:cacheprovider`, `-n 6`
or fewer workers, and a `--basetemp` under `D:/rt1159/pt/`. The iterate
checks pick their own worker count and temporary root; they ran as the
brief names them, `py project-trajectory/scripts/run_menu.py iterate`.
`PYTEST_DEBUG_TEMPROOT` was unset. A run "on a commit's tree" ran on the
staged tree that commit then recorded, nothing written between (the tree
hash is `git write-tree` of the staged run tree, equal to the commit's).

The focused set: `tests/test_external_frame.py tests/test_trace_interfaces.py
tests/test_import_layers.py tests/test_module_size_ratchet.py
tests/test_complexity_ratchet.py tests/test_dogfood_sync.py
tests/test_resync_pack.py`.

| Run | Command | Tree | Figures |
|---|---|---|---|
| B0 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-base.txt`); `py project-trajectory/scripts/check_trajectory.py --root . --strict` (`ct-base.txt`) | `f74cee659` (tree `440922c68`) | exit 0, 177 lines; `check_trajectory: clean (1156 work item(s), 1030 done (89%), 37 cancelled, graph acyclic).` |
| X0 | `py -I -X utf8 D:/rt1159/build/breakage.py <wt> none` (`brk-none.txt`) | the base with C1's test file | `5 passed in 10.25s`; every probe line `PASS` |
| J1, J2, G1 to G3 | `py -I -X utf8 D:/rt1159/build/breakage.py <wt> J1 J2 G1 G2 G3` (`breakage-proofs.txt`) | as X0, one breakage at a time, restored | J1 `2 failed, 3 passed in 8.54s`; J2 `2 failed, 3 passed in 9.06s`; G1 `2 failed, 3 passed in 10.61s`; G2 `1 failed, 4 passed in 11.61s`; G3 `1 failed, 4 passed in 10.61s`; sha256 `08099055da14be6d` after each |
| E1 | `py project-trajectory/scripts/trace.py --root . --regen-evidence` | after the tests, before C1 | `trace: evidence regenerated for TC-182` (19 parts to 21) |
| W1 | `py -I -X utf8 D:/rt1159/build/c1_rows.py <wt>` | after E1 | `ok: changed ['test.TC-182.method']` |
| V1 | `py project-trajectory/scripts/trunk_step.py --root . --regen` (`regen-c1.txt`) | after W1 | ten generators `ok`; `PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md` and `docs/stage` changed, staged in C1 |
| S1 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-c1.txt`); `py project-trajectory/scripts/check_trajectory.py --root . --strict` (`ct-c1.txt`) | `916919ecd` (tree `31b5734af`) | exit 0, byte-identical to B0; `check_trajectory: clean (1156 work item(s), 1030 done (89%), 37 cancelled, graph acyclic).` |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c1.txt`) | as S1 | `iterate: 6 changed path(s) against f74cee6591`; `UNMAPPED docs/test/test-cases.toml (named by 49 test files: too broad to focus)`; `check_resync: OK, no shipped path changed`; `check_docs: OK - 4037 doc(s), 3975 intra-repo link(s), 0 broken.`; the strict trace and `check_trajectory` `ok`; `tests \| 42 passed in 50.83s`; `iterate: passed in 51.5s wall.` |
| P1 | `pytest <the focused set> -n 6 -p no:cacheprovider --basetemp D:/rt1159/pt/c1 -q` (`pytest-c1.txt`) | as S1 | `143 passed, 1 skipped in 101.30s (0:01:41)`, exit 0 |
| H1 | the commit hook (`commit-c1.log`) | committing `916919ecd` | `RESULT: PASS`, 31 steps `PASS` (`format`: `470 files already formatted`; `row-text-no-code` `PASS`); warnings: TC-182's "accepted cell(s) Method amended while Status stays put", the dupes census's standing `4 group(s) ... vs the stamped baseline 2 / 2 / 32` (it measures `project-trajectory/scripts` only, which this item does not touch), and the standing open-items lines |
| I1 | `py -I -X utf8 D:/rt1159/build/cellcheck.py <wt> f74cee659 916919ecd` (`I1.txt`) | C1 against the base | section 6 |
| D1 | the dry run (section 8; `dry-i.log`, `trace-dry.txt`, `copycheck.txt`) | `916919ecd` in `D:/rt1159/dry` | `RE-ACCEPTED: TC-182`; strict trace exit 0, byte-identical to S1; only TC-182 moved in the copy |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c2.txt`) | the close-out's staged tree `659b5bd60`, before R2's, S2's and P2's figures were written into this record and the fragment (the Deliverable quotes none of them) | `iterate: 7 changed path(s) against 916919ecd6`; `iterate: no test - the change is records or lint-held state`; `check_resync: OK, no shipped path changed`; `check_docs: OK - 4039 doc(s), 3981 intra-repo link(s), 0 broken.`; the strict trace and `check_trajectory` `ok`; `iterate: passed in 15.9s wall.` |
| S2 | as S1 (`trace-c2.txt`, `ct-c2.txt`) | as R2 | exit 0, byte-identical to B0; `check_trajectory: clean (1156 work item(s), 1031 done (89%), 37 cancelled, graph acyclic).` |
| P2 | `pytest <the focused set> -n 6 -p no:cacheprovider --basetemp D:/rt1159/pt/c2 -q` (`pytest-c2.txt`) | as R2 | `143 passed, 1 skipped in 106.94s (0:01:46)`, exit 0 |

Every figure the Deliverable and the fragment quote is one of these rows'.
