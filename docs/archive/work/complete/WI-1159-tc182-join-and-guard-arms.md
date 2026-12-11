+++
id = "WI-1159"
title = "TC-182 states what the requirement join's finding names and drives each arm of the frame's no-entity guard"
workstream = "requirements"
sr_refs = ["SR-162"]
needs = ["WI-1158"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1159`, at `f74cee659`, by one
builder from the coordinator's brief, with the commit hooks on
(`planmode = "none"`: no plan). No id was minted, no status moved, no
snapshot was taken in the worktree, and there is no decisions record. No
code, shipped script or template changed, so there is no RESYNC entry. The
[build record](../../../plans/WI-1159/record.md) holds TC-182's changed
cells before and after, the cell-by-cell identity check, the breakage
proofs, the strict trace, the dry run and every run's command and tree (its
section 9). No fact the Context states was found false in the code or the
tests (record, section 2), and LLR-187's "crossings or relationships" is
the right wording for the guard: the code fires on either arm.

- `916919ecd` (C1): the two guard-arm tests; TC-182's method and its
  regenerated evidence; the views.
- The commit after it (C2): this close-out.

**Done-when 1 (D1): what the requirement join's finding names.** Both
requirement-join tests already assert the line naming the requirement and
the crossing: `test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding`
asserts `SR SR-001 Boundary-Refs references unknown crossing B-99` and exit
1, and `test_a_frame_declaring_entities_and_no_crossing_judges_every_reference`
asserts the same line under `FINDING (frame): `. The first is the assertion
that holds the Method's new phrase. Two one-line breakages of the
finding's text in the requirement join, each restored byte for byte: the
crossing dropped turns both tests red (`2 failed, 3 passed in 8.54s`, the
line printed as `FINDING (frame): SR SR-001 Boundary-Refs references
unknown crossing`), and the requirement dropped does the same (`2 failed,
3 passed in 9.06s`, `FINDING (frame): SR Boundary-Refs references unknown
crossing B-99`). The exit stays 1 under both, so the naming assertion is
what holds D1.
<!-- fig: derived="runs J1 and J2 in the build record's run table (docs/plans/WI-1159/record.md, section 9): py -I -X utf8 D:/rt1159/build/breakage.py on C1's test file and trace.py blob 367f94830" -->

**Done-when 2 (D2): each arm of the guard.** Two new tests in
`tests/test_external_frame.py`, beside the existing guard test, each tagged
`Implements: TC-182`, through one helper that asserts what the existing
test asserts (`but NO entity` in the output, strict exit 1, the finding in
the report, whose frame section is the one place it appears, and the frame
section printed without its clean line):

- `test_crossings_alone_with_NO_entity_declared_is_a_FINDING`: one
  crossing, no entity, no relationship.
- `test_relationships_alone_with_NO_entity_declared_is_a_FINDING`: one
  relationship, no entity, no crossing.
- `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`,
  kept unchanged: both, no entity.

The code already fires on either arm, so there is no red first: the five
tests of the harness pass on the base (`5 passed in 10.25s`). Three
one-line breakages of the guard's condition, each restored byte for byte:
`if bifs and rels` turns both new arms red (`2 failed, 3 passed in
10.61s`), `if bifs` the relationships arm (`1 failed, 4 passed in
11.61s`), and `if rels` the crossings arm (`1 failed, 4 passed in
10.61s`). Under each the broken arm exits 0 and its frame section prints
"every crossing Entity, relationship From/To and IF tie-back resolves",
the false pass the guard prevents; the both-arms test passes under all
three, which is the gap the verdict named.
<!-- fig: derived="runs X0 and G1 to G3 in the build record's run table (docs/plans/WI-1159/record.md, section 9): py -I -X utf8 D:/rt1159/build/breakage.py on C1's test file and trace.py blob 367f94830" -->

**Done-when 3: the row, the evidence, the checks and the dry run.**
TC-182's changed cells, each against the verdict's finding (the full before
and after text is in the record, section 5; every other cell of every
registry is identical, section 6):

- `method`, finding (1), the requirement join's HARD finding asserted only
  as strict: the claim now reads "a requirement naming an undeclared
  crossing is a HARD finding naming the requirement and the crossing, and
  a declared one is clean", LLR-187's own words.
- `method`, finding (2), the guard driven only over a frame declaring
  both: the claim now reads "a frame declaring crossings but NO entity and
  no relationship, one declaring relationships but NO entity and no
  crossing, and one declaring crossings and relationships but NO entity
  are each a finding in its own right that fails the strict run, listed in
  the report's frame section, which does not print the clean line over
  it". Every other word of the method is kept.
- `evidence`, Disposition 3: regenerated from the tags (`trace: evidence
  regenerated for TC-182`, 19 parts to 21); the two new tests are
  appended, and D1's test was already listed.

Under the three row rules (record, section 7): no code name in the
method; each new phrase is held by a test it names and proved by a
breakage; both are LLR-187's clauses in its words, within SR-162, and the
row narrates no change. `expected`, `verifies`, `level`, `tier`,
`automated`, `status` and `phase` are unchanged.

`trace.py --root . --strict` is byte-identical to the base's on C1 (exit
0, `orphans=0 integrity=0 ... interface-findings=0`), and
`check_trajectory.py --root . --strict` is clean (`check_trajectory: clean
(1156 work item(s), 1030 done (89%), 37 cancelled, graph acyclic).`). The
commit checks on C1: `run_menu.py iterate` `42 passed in 50.83s`
(`iterate: passed in 51.5s wall.`), and the focused set with the
whole-tree tests `143 passed, 1 skipped in 101.30s (0:01:41)`.
<!-- fig: derived="runs B0, S1, R1 and P1 in the build record's run table (docs/plans/WI-1159/record.md, section 9)" -->

The dry run, before the close-out: in a throwaway clone at C1
(`916919ecd`), `intake.py snapshot --reaccepts TC-182` (`RE-ACCEPTED:
TC-182`), then `trace.py --root . --strict`: exit 0, its output
byte-identical to C1's. Only TC-182 moved in the record copy, and the
test-case copy equals the live registry byte for byte. SN-037 still
differs, waiting for the operator's signature outside this item, and the
interface registry's copy differs from live on rows the act never touched
(standing; record, section 8). No finding, so nothing changed after it.
<!-- fig: derived="run D1 in the build record's run table (docs/plans/WI-1159/record.md, section 9)" -->

The row owed, as an amendment to one amendment-only sitting (`Accepted`,
amended, its status unmoved):

| Row | Cells moved | Answers |
|---|---|---|
| TC-182 | `method`, `evidence` | the forty-seventh sitting's TC-182 disposition, points 1 to 3 |

TC-182 is shown whole, every cell including the unmoved `verifies`,
`level`, `tier`, `expected`, `automated`, `status` and `phase`. SR-162
(re-accepted `04f9b116f`) and LLR-187 (re-accepted `7b94d78b0`) are beside
it as accepted context, not under judgement; neither changed here.

**Review.** Round 1, over `f74cee659..54eaf6832`: Sol (the whole diff,
reading the build record, the code, LLR-187 and the test fixtures at the
tip) and Hydrogen high (the prose and registry text) each approved with
no findings. Nothing changed after the review but this record.

## Context

Filed on trunk on 2026-12-11 by the queue drill's coordinator at the close
of the forty-seventh sitting (WI-1158). That sitting ran on an independent
Claude Opus session, with the three rows under judgement shown whole and
SR-159's chain beside the brief. It blessed SR-159 and LLR-187
(re-accepted `7b94d78b0`) and left TC-182's amendment MEANING, not
blessed, naming two gaps. The specref's Dispositions are this row's
source. SR-159, SR-162 and LLR-187 need no change: they are blessed or
unchanged. The sitting found TC-182's unmoved cells (Evidence, Expected,
Verifies) in agreement with its new Method.

**D1. What the requirement join's finding names.** TC-182's Method
asserts the HARD finding for a requirement naming an undeclared crossing
only as strict. It never states that the finding names the requirement
and the crossing, which LLR-187 requires ("a finding naming the
requirement and the crossing") and SR-162's acceptance requires ("naming
the row"). Every other finding in the Method is asserted with what it
names, and TC-182 is SR-162's only test case. What the tests hold today
(the coordinator's reading, to be confirmed by the builder):
`test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding` already
asserts the line `SR SR-001 Boundary-Refs references unknown crossing
B-99`, and `test_a_frame_declaring_entities_and_no_crossing_judges_every_reference`
asserts the same line under the frame class's `FINDING (frame):` prefix.
Both name the requirement and the crossing, and both are in TC-182's
Evidence. So D1 is the Method's text: it states that the finding names
the requirement and the crossing. The entities-only frame's
requirement-boundary finding may share the assertion (the verdict's
words).

**D2. Each arm of the no-entity guard.** LLR-187 raises the guard for a
frame declaring crossings or relationships with no entity. The Method
drives only a frame declaring both, so a guard that fired only when both
were present would pass it. The code fires on either: the frame check in
`project-trajectory/scripts/trace.py` tests `if bifs or rels` when the
entity set is empty. The one test,
`test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`,
drives a frame of one crossing and one relationship. The Method adds a
frame declaring crossings and no entity, and one declaring relationships
and no entity, beside the existing frame declaring both. Each is a strict
finding of its own, listed in the report's frame section, which does not
print the clean line over it. The tests drive both new frames, and the
Evidence lists them.

Each new or changed assertion drives behaviour the code has, and is proved
by a one-line breakage: `if bifs or rels` changed to `if bifs and rels`
fails both new arms, and to `if bifs` or `if rels` fails one each. Read the
code and the tests (`tests/test_external_frame.py`) and state any fact
here found false before building on it. Nothing else in TC-182 moves.
If the builder finds that LLR-187's "crossings or relationships" is the
wrong wording for the guard, that is an amendment to LLR-187 through its
own sitting, not a narrowing of this test case (the verdict's words); stop
and report it.

## Scope answers

- **S1.** One deliverable: TC-182's amendment closed (SR-162), presented
  to one amendment sitting with TC-182 shown whole and SR-162's chain
  beside it.
- **S2.** No authority moves.
- **S3.** One test case's text and its tests; no code. Bounded to
  supported workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`, S4's cheap-test case: the row restates one
  test case's text over behaviour the code already has (the requirement
  join's finding naming its row and crossing; the guard firing on either
  arm), and adds at most two fixture frames and their assertions. It adds
  no code path, and each changed assertion is specified whole by one test
  and its one-line breakage.
- **S5.** No new component, interface or row; no row but TC-182 changes.
- **S6.** Needs WI-1158 (the verdict).

Critiqued 2026-12-11 (Sol and Hydrogen high both APPROVE, no findings;
`docs/reviews/2026-12-11-scope-critiques/WI-1159.md`).

## Done-when

- [x] D1: TC-182's Method states that the requirement join's HARD finding
      names the requirement and the crossing; the assertion that holds it
      is named, and proved by a one-line breakage, quoted.
- [x] D2: TC-182's Method drives the guard over a frame declaring
      crossings and no entity, and over one declaring relationships and no
      entity, beside the frame declaring both. Each is a strict finding
      listed in the report's frame section without the clean line. The
      tests assert it, and each arm is proved by a one-line breakage,
      quoted.
- [x] TC-182's Evidence lists the passing test that holds each new
      assertion. Under the three row rules, each phrase is SR-162's or
      LLR-187's own; the evidence regenerated; a dry run before the
      close-out (HANDOFF §9): TC-182 re-accepted with the act's copy in a
      throwaway clone, `trace.py --strict` clean, quoted; the Deliverable
      lists TC-182 owed to one amendment sitting; `trace.py --strict` and
      `check_trajectory.py --strict` pass.
