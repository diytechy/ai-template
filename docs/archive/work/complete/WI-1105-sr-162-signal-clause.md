+++
id = "WI-1105"
title = "SR-162 stops requiring an interface signal cell that variant F removed from the interface registry"
workstream = "requirements"
specref = ""
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1028"]
buildtier = "quick"
safety_class = "spine"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1105`, at `5f6de1146` (trunk
`ce0cf371c` plus the approved plan), from [the plan](../../../plans/WI-1105/plan.md)
and the coordinator's answers D1 to D10 at its end, every decision as
recommended (D3 is (b)), by one builder, with the commit hooks on. No id was
minted (the ranges LLR 641 to 645 and TC 761 to 768 stay unused), no status
moved, no snapshot was taken in the worktree, and there is no decisions
record. The [build record](../../../plans/WI-1105/record.md) holds each changed
cell's before and after text, the cell-by-cell identity check, the strict
trace diff, the breakage proofs, the AST proof, the dry run and every run's
command and tree (its section 9).

- `3084cde7e` (C1): SN-037's acceptance, SR-162's requirement, acceptance
  criteria and rationale, SR-159's carve-out sentence, LLR-187's title and
  detail, this spec's `sr_refs` gaining SR-159, the views.
- `72516d754` (C2): TC-182's method and its regenerated evidence, its
  tests, the views.
- `27ab43f0c` (C3): three comments and one docstring in the traceability
  script, and the RESYNC entry.
- The commit after it (C4): this close-out.

**Done-when 1: the operator's ruling.** On 2026-12-10, given in the coordinator's
session, the operator chose (a): "agreed with the recommendation to just
retire the signal typing" (Context). Signal typing is no longer a need: the
clause that each interface says whether its signal is discrete or variable,
and the clause that incompatible signal types are mechanical findings,
leave SN-037's acceptance and SR-162. No carrier is restored, and the rest
of SN-037 stands, the endpoint clause included.

**Done-when 2: LLR-187.** Its title is now "Frame-reference resolution and
the requirement-boundary join", and its detail states what the code does:
the frame's references resolved (a crossing's entity, a relationship's from
and to parties, an interface's to-external and from-external tie-back),
each unresolved one a finding, naming the row, the cell and the reference,
that joins the strict failure set; the no-entity guard; the real
vacuities; the requirement join at its two severities; the report's frame
section; and the interface endpoint advisories, raised by the interface
tier's own rules and named as this row's observables. It names no code:
the strict trace's three no-code advisories on its detail are gone, and no
line was added (run S1 against B0). Each of its seventeen clauses (the
plan's L1 to L17) is driven by a test TC-182 names, after C2's two new
tests, two tightened assertions and three tags (record, section 5). Its
four cut clauses, each with its successor or reason:

- "It returns finding strings, not the older spine rules' (at_fault_id,
  finding) pairs, because no caller uses the id": the code's shape, not a
  contract behaviour (rule 1), and no test can tell the two shapes apart
  through the interface (rule 2). No successor.
- "At the IF entries ... endpoint pairs and the closed discrete/variable
  signal vocabulary are declared as this row's observables": the
  vocabulary goes under the ruling; the endpoint half's successor is the
  closing sentence, an interface naming no owner and one naming neither
  requestors nor consumers (L16, L17).
- "NOT DISCHARGED: incompatible signal types on joined seams ...": the
  parent no longer requires it (the ruling). No successor.
- "The cross-side requirement/interface amendment rule is also
  unimplemented": SR-162's named residual, a review obligation SR-185
  carries; SR-162's rationale keeps the residual and now says SR-185
  carries it. A design row states what its code does.

**Done-when 3: SR-162 and SN-037 state no obligation on an interface
signal type; rule 3 both ways.** SN-037's acceptance loses the two
signal-typing clauses and keeps every other word. SR-162's requirement,
acceptance criteria and rationale no longer require a signal type, a closed
discrete/variable vocabulary or an incompatible-join report, and now state
the code: the interface tie-back resolved against the frame's crossings
(strict), an interface naming no owner or no far side reported, entity and
relationship resolution in the requirement too, the vacuity scoped to the
frame's resolution and coverage, and the named residual kept with SR-185
carrying it. The rationale names the ruling without its date (D2): a bare
date in a rationale is a citation frame the strict trace reports. SR-162's
remaining obligation is driven by TC-182, its one case, which verifies
SR-162 and LLR-187. The five rows' every other cell is byte-identical
(record, section 3). Rule 3, both ways (the plan's section 7, as
confirmed):

| Check | Finding |
|---|---|
| SR-162 against the amended SN-037 | Each clause of the need has its place. "Every system-requirement input and output references a declared interface": the coverage count and hard resolution of each boundary reference. "Every referenced interface identifies its boundary endpoints": the advisory for an interface naming no owner or no far side, beside the hard tie-back resolution. "Every declared component-boundary crossing has an interface row": the realization gap (SR-162 reads the clause as the frame's crossings, as it did before; unchanged). "Unresolved references and uncovered crossings are mechanical findings": resolution hard, both uncovered-crossing lists advisory. The last clause is the named residual, carried by SR-162 and SR-185. What SR-162 adds, the frame's internal references (entity, relationship parties) and the no-frame vacuity, is the need's "unresolved references" applied to the frame's own rows, plus the opt-out the kit's other frame rules share: it neither exceeds nor contradicts. Nothing of signal typing remains on either side. |
| SN-037 against SR-185 | "When a reviewed change alters one side of a requirement/interface relationship ..." is the need's last clause, as a review obligation. Its rationale's "a changed signal" means what crosses, not its type. No signal typing; it still serves the need. Its "SR-162 already owns the mechanical frame and interface resolution" stays true. TC-210 (Inspection): none. |
| SN-037 against SR-187 | A crossing's system of interest (closed pair). No typing. LLR-211, LLR-212, TC-212: none. Serves "where each promised behavior enters or leaves". |
| SN-037 against SR-188 | A need met in operation reaches an operation crossing. No typing. LLR-214, TC-214: none. |
| SN-037 against SR-194 | Each requirement declares its form (interface, assumption, cross-cutting). No typing. LLR-224, LLR-225, TC-221, TC-222: none. |
| SN-037 against SR-211 | A boundary interface is bridged or coincident. No typing. LLR-225, LLR-250, TC-222, TC-244: none. TC-244's evidence (the whole interfaces test module) does not move (section 5, row 15). |
| SN-037 against SR-212 | The assumption gate at the boundary and architecture rungs. No typing. LLR-244, TC-239, TC-466, TC-564: none. |
| SN-037 against SR-219 | A requirement's system of interest is derived from its crossings. No typing. LLR-213, TC-213: none. |
| LLR-187 against SR-162 | L1 to L5 and L9 are the requirement's "resolve ... an unresolvable reference failing the strict trace naming the row". L6 is the design of entity resolution: a frame with crossings and no entity must not read as resolved. L7, L8 and L13 are the vacuity. L10 to L12 are the three advisories. L14 and L15 are how findings and advisories are reported. L16 and L17 are the endpoint advisory, as observables raised by other rows' checkers (the pattern of the cell it replaces). Nothing exceeds or contradicts the parent. |
| TC-182 against SR-162 and LLR-187 | The five claims cover L1 to L17 and every clause of SR-162's requirement and acceptance criteria. They claim nothing beyond them. TC-182's tie-back claim, today beyond both rows, is now stated by both. |
| SR-159 (D3 (a) or (b)) against SN-023, SN-002, SN-012 and SR-162 | Only the carve-out's partition changes, and it now agrees with SR-162's endpoint observable. None of its needs asks for signal typing; its design rows and cases carry none. |

**SR-159 joined (D3 (b)).** SR-159's acceptance criteria ended with a
carve-out naming "the interface endpoint-pair cells and the closed
discrete/variable Signal vocabulary" as SR-162's observables and "their
resolution against the declared external frame" as SN-037's need. Once
SR-162 is amended, an accepted row naming the retired vocabulary as
SR-162's observable contradicts it, so the correction follows from the
ruling and adds no scope (the coordinator's D3). The one sentence now names
"the interface endpoint cells, the owner and the far side" as SR-162's
observables, "that every interface identifies its boundary endpoints" as
SN-037's need, and "the generic required-field checker" as SR-157's, the
partition rule kept verbatim; every other word of the cell is unchanged.
This spec's `sr_refs` gained SR-159 in C1.

**TC-182.** Its method states five claims over the amended rows (record,
section 5); `expected` is unchanged; its evidence is regenerated from the
tags (`trace: evidence regenerated for TC-182`, run E2). Its old fifth
claim, "THE CARVED-OUT INTERFACE CELLS: a signal value outside the closed
discrete/variable vocabulary is reported naming the row and the
vocabulary, and stays warn-first", leaves under the ruling; its successor
is the endpoint claim, "THE INTERFACE'S ENDPOINTS: an interface row naming
no owner, and one naming neither requestors nor consumers, are each one
advisory naming the row and the strict run exits zero". The channel
vocabulary test that evidenced the old claim is untagged and stays under
its module's TC-244 (SR-157's closed-vocabulary rule; TC-244's evidence is
the whole module, so it does not move); its comment, and the retired-cell
test's, no longer say anything subsumed the signal typing. Each new test
and tightened assertion passed on the code as it is and went red on the
one-line breakage the plan names, as did each tagged test, the code
restored and `project-trajectory/` clean after each: `7 passed in 49.25s`,
then `1 failed` for each of the eight breakages; the two old assertions
passed under their breakages (`1 passed` each), the overdetermination the
plan found.
<!-- fig: derived="runs B1 and B2 in the build record's run table (docs/plans/WI-1105/record.md, section 9): py -I -X utf8 D:/rt1105/build/breakage.py on 3084cde7e's tree, with C2's test files for B2" -->

**The code a signal cell touches (section 5's dispositions, D6, D7).** The
coordinator's reading of S3 (D6): S3's "removed together with the clause"
is the coordinator's wording of the ruling, and it meant code that reads
the cell as typing; none does. The only readers refuse a stray `signal` or
`signal_note` cell (the retired-cell finding, LLR-041 under SR-159) or drop
it from an older adopter's registry (the interface-row shape converter,
LLR-531 under SR-036). A refusal and a converter carry nothing: they are
what "no carrier" looks like, and removing them would let a stale cell sit
unreported or unconverted. So:

- (a), removed with the clause: the channel vocabulary test's TC-182 tag.
- (b), kept: the retired-cell refusal and its docstring and comment in the
  traceability script; the shape converter's retired list and the legacy
  carriers' key maps; the template and registry headers listing the
  retired cells; the dated history (the converter's and the spine
  module's notes, the planning brief's, `RESYNC_PACK.md`'s dated entries,
  the log and the dated records); and the tests holding the live registry
  and the converters to the rule.
- (c), corrected: four places in the traceability script (an optional
  cell, a closed vocabulary, a reason cell, the citation sweep's
  docstring), the channel test's comment and the retired-cell test's.
  No executable line moved: the script's AST with docstrings stripped is
  identical before and after (run A3).
- D7: the dated OI-67 RESYNC entry's "subsumed by `channel`" stays as
  adopters replayed it; the new entry corrects it.

**Done-when 4: the checks, and the rows for the sitting.**
`trace.py --root . --strict` exits 0 at each commit (runs S1 to S3), its
output the base's less the three LLR-187 no-code advisories, and
`check_trajectory.py --root . --strict` is clean (`check_trajectory: clean
(1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic).`, runs
R1 to R3, S2, S3); on this close-out `check_trajectory: clean (1146 work item(s), 1027 done (90%), 37 cancelled, graph acyclic).`, and the strict trace's output is S3's (runs R4, S4).
`check_need_form.py --root . --strict` is clean (run N1).
<!-- fig: derived="runs S1, S2, S3, S4, R1, R2, R3, R4 and N1 in the build record's run table (docs/plans/WI-1105/record.md, section 9)" -->

The rows owed, as amendments to one amendment-only sitting (plan section 9,
D9):

| Row | Cells moved | Expected outcome |
|---|---|---|
| SN-037 | `acceptance` | MEANING; the need tier is held, so SN-037 holds at its MEANING verdict for the operator's signature |
| SR-162 | `requirement`, `acceptance_criteria`, `rationale` | MEANING, blessable |
| SR-159 | `acceptance_criteria` (one sentence) | MEANING, blessable |
| LLR-187 | `title`, `detail` | MEANING, blessable |
| TC-182 | `method`, `evidence` | MEANING, blessable |

The preface quotes the operator's ruling of 2026-12-10. Until WI-1149
lands, each amended row's chain is appended as accepted context, not under
judgement: SR-162 → SN-037; SR-159 → SN-023, SN-002, SN-012; LLR-187 →
SR-162 → SN-037; TC-182 → SR-162, LLR-187; and SN-037's seven other system
requirements (SR-185, SR-187, SR-188, SR-194, SR-211, SR-212, SR-219).
Every other row is unchanged.

**The dry run.** In a throwaway clone at `27ab43f0c`: (i) `intake.py
snapshot --reaccepts SR-162,SR-159,LLR-187,TC-182` (`RE-ACCEPTED: LLR-187,
SR-159, SR-162, TC-182`), then `trace.py --root . --strict`: exit 0,
`orphans=0 integrity=0 ... interface-findings=0`, SN-037 alone still
differing from its record copy; (ii) `intake.py snapshot --reaccepts
SN-037` (`RE-ACCEPTED: SN-037`), then the strict trace again: exit 0, the
same line. After (ii) each record copy equals its live registry row for row
and byte for byte, and only those five rows moved in it (record,
section 7). No finding, so nothing changed after it.
<!-- fig: cmd="python project-trajectory/scripts/intake.py snapshot --reaccepts SR-162,SR-159,LLR-187,TC-182; python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/intake.py snapshot --reaccepts SN-037; python project-trajectory/scripts/trace.py --root . --strict" rev="27ab43f0c in the clone D:/rt1105/dry (runs D1 and D2)" -->

**Noted, not fixed** (the plan's section 10; D10: no follow-up filed):

- SR-162 declares no `form` (SR-194's advisory, in the strict trace
  today). Declaring one reopens acceptance and is outside the ruling.
- LLR-041 (under SR-159) states the endpoint-shape and far-side rules,
  while SR-159's carve-out assigns rules at the endpoint cells to SR-162
  and SR-157. The tension predates the ruling and remains under D3 (b).
- No test puts a `signal` cell in front of the retired-cell finding: its
  test plants `contract` and `req_refs`, and `signal` is pinned only on the
  live registry. That belongs to LLR-041 and TC-044.
- LLR-041's far-side advisory clause has no case naming its test. After
  C2, TC-182 names it as SR-162's observable; TC-044 still does not.

**The spec's stale facts, corrected by the plan** (its section 0): the
signal cell left the interface row at OI-67 (ruled (a) 2026-08-29), not at
variant F; S1's endpoint-pair half is rewritten, not cut, since the owner
and its far side carry the endpoints; SR-162's "endpoint pair ... against
the declared external frame" was what no code did, so the requirement now
states the tie-back's resolution, which TC-182 already tested; S3's removal
reads as D6 above; SR-159 joined under D3.

**Deviations.** One phrase of the RESYNC entry differs from the plan's
text: its anchor note reads "Anchored at the branch's base", not "the
preceding commit", since its anchor `ce0cf371c` is the base (record,
section 6). The iterate checks ran at their own worker count, as their
command sets it; every other test run used `-n 6`.

**The tests run.** Each figure is one run of the build record's run table
(section 9), with its command and tree. C1 (`3084cde7e`): R1, `run_menu.py
iterate`, `193 passed in 66.18s (0:01:06)`, `iterate: passed in 66.9s
wall.`; M1, the 66 modules (the 60 naming the unmapped requirement
registry, the focused modules and the whole-tree tests), `2571 passed, 2
skipped in 2753.37s (0:45:53)`. C2 (`72516d754`): P2,
`tests/test_external_frame.py` `22 passed in 26.09s`,
`tests/test_trace_interfaces.py` `49 passed in 77.45s (0:01:17)`,
`tests/test_seam_resolution.py` `4 passed in 2.37s`; R2, `87 passed in
82.48s (0:01:22)`, `iterate: passed in 83.2s wall.`; M2, the 56 modules (the
49 naming the unmapped test-case registry, the focused modules and the
whole-tree tests), `2546 passed, 1 skipped, 7 warnings in 2130.68s
(0:35:30)`. C3 (`27ab43f0c`): R3, `511 passed, 1 skipped in 141.44s
(0:02:21)`, `iterate: passed in 142.1s wall.`; M3, the 41 modules (the 34
the traceability script's `--tests-for` lists, the focused modules, the
whole-tree tests and the resync check's), `1548 passed, 2 skipped, 7
warnings in 1361.22s (0:22:41)`. This close-out: R4, `run_menu.py iterate`, `iterate: no test - the change is records or lint-held state`, the four lints `ok`, `iterate: passed in 15.0s wall.`; P4, the three focused modules and the five whole-tree tests, `143 passed, 1 skipped in 88.47s (0:01:28)`.
<!-- fig: derived="runs R1, M1, P2, R2, M2, R3, M3, R4 and P4 in the build record's run table (docs/plans/WI-1105/record.md, section 9) carry each figure's command and revision" -->

**RESYNC:** one entry, "The traceability script's comments stop describing
an interface signal type [since ce0cf371c]": `scripts/trace.py`, comments
and one docstring, no behaviour change; `check_resync: OK, 1 shipped
path(s) changed; entry anchored at
ce0cf371cd0811167856eca07c45d1316a5c7f66` (run R3).

**Byte deltas on budgeted files:** none.

**Review.** Round 1, over `ce0cf371c..31beaad1c`: Sol (the whole diff)
and Hydrogen high (the prose and registry text) each approved with no
findings. Nothing changed after the review but this record.

## Context

Filed on trunk on 2026-12-02 by the queue drill's coordinator at the merge
of WI-1028's slice 1 (F-8), as its answer D6 requires. F-8's plan (the
specref, section 5, item 4) found that SR-162 (under SN-037) requires, in
its requirement, acceptance criteria and rationale, an interface `signal`
cell (`discrete` or `variable`) that the interface registry no longer
carries after variant F. F-8's slice 2 removes only a file name from its
rationale; the retired clause is this row's.

**SN-037 says it too (for the operator, before claim).** SR-162's need,
SN-037, states in its acceptance that every referenced interface says
whether its signal is discrete or variable and that incompatible signal
types are mechanical findings. Removing the clause from SR-162 alone would
narrow the need. Amending a need ends in the operator's signature (the
need tier is held for an operator; the twenty-first sitting, SN-026). The
operator chooses before this row is claimed: (a) SN-037's signal-typing
clause is retired too, the sitting judges SN-037 with SR-162 and the
operator signs; or (b) signal typing stays a need, and this row restores a
carrier for it (a cell or a form) instead of removing the clause.

**The operator chose (a)** (operator, 2026-12-10, given in the
coordinator's session: "agreed with the recommendation to just retire the
signal typing"). Signal typing is no longer a need. This row removes it from
SN-037's acceptance as well as from SR-162: the clause that each interface
says whether its signal is discrete or variable, and the clause that
incompatible signal types are mechanical findings. No carrier is restored.
The ruling covers signal typing only. The rest of SN-037's acceptance
stands, including the clause that each referenced interface identifies its
boundary endpoints. The plan checks whether each interface's owner and its
far side (`requestors` or `consumers`) now carry that clause, and reports
it if they do not. The sitting judges SN-037 with SR-162 and the rows this
row touches. A MEANING verdict on a need stops at the verdict, so SN-037's
re-acceptance waits for the operator's signature, as SN-026's did (the
twenty-first sitting).

## Scope answers

- **S1.** One deliverable: SR-162 and SN-037 without the signal-typing
  clause (the operator's choice (a), above; no carrier restored); and
  **LLR-187**, SR-162's design row, which still describes the signal
  and endpoint-pair cells the interface registry no longer carries (added
  2026-12-02 by the coordinator when F-8's slice 3 held it: F-8 leaves it
  as accepted, its code names included, for this row).
- **S2.** No new authority.
- **S3.** The plan reads the code and the registry. Under the operator's
  choice (a), the signal-typing clause leaves SR-162 and SN-037 whatever
  the code does: both removals are MEANING changes for the sitting. If any
  code still reads a signal cell, the plan names it, and that code is
  removed together with the clause. SR-162's remaining obligation is
  checked against its design rows and against SN-037's remaining
  acceptance, and the evidence is stated.
- **S4.** `single`: a requirement's obligation changes, so its children
  and need are read both ways first.
- **S5.** No new state, boundary or id expected.
- **S6.** `needs` WI-1028: F-8's slice 2 edits SR-162's rationale, and a
  work item cannot name one slice, so this row builds after F-8 closes.

Critiqued 2026-12-02 (Sol a MAJOR, S6; Neon low the same and a MAJOR on
SN-037, S1; all adopted above, the SN-037 choice put to the operator;
`docs/reviews/2026-12-02-scope-critiques/WI-1105.md`).

## Done-when

- [x] The operator's SN-037 choice is recorded in this spec before claim
      (choice (a), 2026-12-10; Context).
- [x] LLR-187 states what the code does under the chosen SN-037 route,
      names no code, and every clause is driven by a test its case names.
- [x] SR-162 and SN-037 state no obligation on an interface signal type.
      SR-162's remaining obligation, if any, is driven by its design rows'
      cases. Rule 3 is checked both ways: SR-162 against SN-037 and its
      children, and SN-037 against its other system requirements (SR-185,
      SR-187, SR-188, SR-194, SR-211, SR-212, SR-219).
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists SR-162, SN-037 and any child touched for the
      sitting.
