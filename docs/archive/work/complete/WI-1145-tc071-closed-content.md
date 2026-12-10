+++
id = "WI-1145"
title = "TC-071's Expected states each brief's content as one closed set; its sitting shows SR-155's chain"
workstream = "requirements"
sr_refs = ["SR-155"]
needs = ["WI-1144"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1145`, cut at `da44ae645`, from
this spec alone (`planmode = "none"`), with the commit hooks on, by one
builder. No id was minted, no status moved, no snapshot was taken in the
worktree, no code and no test changed, and there is no decisions record.
The [build record](../../../plans/WI-1145/record.md) holds each changed
cell's before and after text, the phrase-by-phrase check against LLR-071,
the breakage runs, the hat-vocabulary account, the dry run and every run's
command and tree.

- `5b5503a0f`: TC-071's `expected`, the regenerated views.
- The commit after it: this close-out (the record, this Deliverable, the
  move, the log fragment).

**Done-when 1: TC-071's Expected, one closed set.** It now reads: each of
the three briefs, the planner's, the critic's and the arbiter's, strictly
fills its own template (an operator's override or, without one, the
shipped template; an unknown or unfilled slot fails); each brief fills its
slots only from the allowlisted cells (the requirement surface's id, title
and requirement text of each real row; the interface surface's id, owner,
requestors, consumers, channel and data; example rows dropped) and the
round's own texts, the planner's brief alone also from the perspective
block and the work item's component context; nothing else reaches a
brief, so no sentinel appears in any; and the round's condition,
unchanged. Two sentences a correct implementation failed as written are
closed: the sitting's (the component context outside the listed set), and
one found reading the whole Expected (every brief also holds its
template's own words, which "holding only allowlisted cells ... and the
round's own texts" excluded), closed by binding the set to what fills the
brief's slots, after the template sentence. Each phrase is LLR-071's own
(record, section 2); no code names, no narrated change. The Method, Level,
Tier and Evidence are unchanged: the Method already plants each sentinel
in a source the set excludes.

No test changed, because no assertion is new: the restated set's clauses
are those the present tests already check, the planner's allowance and
the critic's and arbiter's exclusion by
`test_a_round_composes_each_brief_from_the_allowlist_alone`, the excluded
sources by it and `test_an_assembled_brief_carries_no_sentinel`, the
surfaces' cells and dropped example rows by
`test_build_surface_reads_only_the_two_registries` and the two
interface-surface tests, the template clause by
`test_each_brief_strictly_fills_its_own_override_or_the_shipped_template`
and the two strict-fill tests. Shown, not owed: six one-line breakages of
the shipped code, each red in those tests and restored, `git status`
unchanged: the status surface reaching the round's briefs (`assert
'TOPSECRET-S...MENT-LEAK-42' not in ...`, `1 failed, 34 passed`); a
requirement's rationale on its surface (`assert
'CELL-OUTSID...ALLOWLIST-77' not in ...`, `1 failed, 34 passed`); an
interface's rationale on its surface (`6 failed, 29 passed`); example rows
kept (`assert 'SR-000' not in ...`, `1 failed, 34 passed`); the critic's
and the arbiter's briefs given the planner's perspective block and context
(`assert 'PERSPECTIVE-QUESTION-MARK?' not in ...`, `1 failed, 34 passed`
each).
<!-- fig: derived="run B1 in the build record's run table (docs/plans/WI-1145/record.md, section 8): python -I D:/rt1145/breakage.py <worktree> N1..N6 on the staged tree 60b30ae66" -->
TC-071's evidence is its module: not owed a regeneration, and `trace:
every evidence cell is current`. Text only; `Accepted`, its status and
record copy untouched.

**Done-when 2: the hat vocabulary.** Confirmed from the registries and the
record copies: no row TC-071 verifies states a hat vocabulary, and no
registry row names the dual-plan template override keys. "Hat vocabulary"
was the three override keys (`DUALPLAN-PLANNER`, `DUALPLAN-CRITIC`,
`DUALPLAN-ARBITER`) and their templates, asserted by TC-071's first text
(WI-195, 2026-07-17) beside LLR-071's first text, which then named them.
WI-229's migration (`f57d28f92`, 2026-07-19) rewrote LLR-071 without the
keys, while TC-071 kept the clause; so its removal follows that amendment
of the row TC-071 verifies. LLR-071 in each record copy the drill reads
(`7422266b4`, `48d2d47ff`, `83b81f1d1`, the last equal to the live row)
names the planner's, the critic's and the arbiter's briefs and no other,
and no key; SR-155 (byte-equal in all three and live) and IF-059 state
none; a word-bounded search of every registry and record copy finds the
phrase only in TC-071's own accepted text. LLR-168's roster keys are the
expert-perspective roster's schema (verified by TC-162), a later and
different sense of "hat": not a stop. The successor is the set of briefs
LLR-071 names: the Expected names exactly those three, each strictly
filling its own template.

SR-155, LLR-071, LLR-168, LLR-639, TC-759 and every other row are
unchanged, and no answer here changes what one says.

**Done-when 3: the dry run and the row owed.** In a throwaway clone
`D:/rt1145/dry` (run D1, `da44ae645` with commit 1's staged diff applied,
tree `60b30ae66`, `5b5503a0f`'s): `intake.py snapshot --reaccepts TC-071`
(`RE-ACCEPTED: TC-071 — recorded in the snapshot's stamp`), then
`trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409
TC=489 orphans=0 integrity=0 ... budget-findings=0 components=4
component-findings=0 interfaces=250 interface-findings=0 ...`, no draft,
and no line naming TC-071 or LLR-071 (the one line naming SR-155 is its
standing no-Form advisory). The act's copy changed TC-071 alone and left
the record copy equal to the live registry.
<!-- fig: cmd="python project-trajectory/scripts/intake.py snapshot --reaccepts TC-071; python project-trajectory/scripts/trace.py --root . --strict" rev="da44ae645 + the staged diff of commit 1 (tree 60b30ae66)" -->

| Row | Cells written | Cells moved against its record copy | Act owed |
|---|---|---|---|
| TC-071 (`Accepted`, its amendment unblessed) | `expected` | Expected, Level, Method | amendment |

TC-071 goes to one amendment sitting whose preface shows SR-155's chain,
as accepted context not under judgement, verbatim from the registries at
the filing commit: SR-155; LLR-069, LLR-070, LLR-071, LLR-072, LLR-073,
LLR-074, LLR-076, LLR-095, LLR-096, LLR-132 and LLR-168; TC-069, TC-070,
TC-071, TC-072, TC-073, TC-074, TC-076, TC-097, TC-098, TC-162 and TC-759.
`trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exit 0 (run S1, on `5b5503a0f`'s tree: `Traceability: SN=31 SR=144 LLR=409
TC=489 orphans=0 integrity=0 ...`; `check_trajectory: clean (1142 work
item(s), 1022 done (89%), 37 cancelled, graph acyclic).`; run R2 on this
close-out: `check_trajectory: clean (1142 work item(s), 1023 done (90%), 37 cancelled, graph acyclic).` and `trace.py --strict` `orphans=0 integrity=0`).
<!-- fig: derived="runs S1 and R2 in the build record's run table (docs/plans/WI-1145/record.md, section 8)" -->

**The tests run.** Each figure is one run of the build record's run table
(section 8), with its command and tree. Commit 1 (`5b5503a0f`, tree
`60b30ae66`): R1, `run_menu.py iterate`, `16 passed in 31.03s`, `iterate:
passed in 31.7s wall.`; P1, the two modules, `78 passed in 2.56s`; M1, the
53 modules (the 49 naming the unmapped test-case registry, which hold the
two modules and one whole-tree test, and the other four whole-tree
tests), `2471 passed, 1 skipped, 7 warnings in 2112.91s (0:35:12)`. The close-out: R2, records only, `iterate: no test - the change is records or lint-held state`, the four lints `ok`, `iterate: passed in 18.4s wall.`; P2, the two modules and the five
whole-tree tests, `146 passed, 1 skipped in 6.83s`.
<!-- fig: derived="runs R1, P1, M1, R2 and P2 in the build record's run table (docs/plans/WI-1145/record.md, section 8)" -->

**RESYNC:** none: no shipped path changed; `check_resync: OK, no shipped
path changed (base da44ae645ee5e56a0b488c7a2aecb0a58f5d3ae7)`.

**Deviations from the spec:** one wording, inside its point 1's own
instruction to fix any other sentence a correct implementation fails: the
content set binds what fills each brief's slots ("fills its slots only
from", LLR-071's "strictly fills its template's slots" and "only from"),
not what a brief "carries", since every brief also carries its template's
own words. The template sentence moved ahead of it, its text unchanged.

**Found, not fixed:** nothing.

**Review.** Round 1, over `da44ae645..8231a4a58`: Sol (the whole diff)
and Hydrogen high (the prose and registry text) each approved with no
findings. Nothing changed after the review but this record.

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator at the close
of the forty-third sitting (WI-1144, an independent Claude Opus session),
which accepted TC-758 (closing SR-254's chain) and left TC-071's amendment
MEANING, not blessed, for the third time (the fortieth sitting, WI-1138;
the forty-second, WI-1142; the forty-third). The specref's amendment
Dispositions draft is this row's source. LLR-071's text needs no change.

TC-071 is accepted; its amended text (WI-1139, then WI-1143) is owed an
amendment sitting. Its record copy (the accepted text) reads "Only SR/IF
content appears; sentinels do not; invalid slots fail; override/fallback
and hat vocabulary hold."

**1. The Expected's content condition is not closed.** It opens "No brief
carries anything outside its allowlist: no sentinel appears in any brief,
each holding only allowlisted cells", and lists those cells as the
requirement surface, the interface surface and the round's own texts; a
later sentence requires the round's planner briefs to carry the perspective
block and the work item's component context, which that list does not
hold. Read literally, a correct implementation fails it. The Expected
states each brief's content as one closed set, in LLR-071's own terms:
each of the three briefs, the planner's, the critic's and the arbiter's,
carries only the allowlisted cells (the requirement surface's id, title and
requirement text of each real row; the interface surface's id, owner,
requestors, consumers, channel and data; example rows dropped) and the
round's own texts, the planner's brief alone also the perspective block
and the work item's component context; nothing else, so no sentinel. The
round's condition stays as it is: the planner's briefs, composed through
the shipped template with a hats roster declared and the work item's
requirement reaching a component, carry both; the critic's and the
arbiter's carry neither.

**2. The dropped hat-vocabulary clause.** The coordinator's reading of the
record: no row TC-071 verifies states a hat vocabulary. LLR-071's accepted
text, in each record copy the drill reads (`7422266b4`, `48d2d47ff`,
`83b81f1d1`), names the planner's, the critic's and the arbiter's briefs
and no other; SR-155 states none; the interface LLR-071 constrains (IF-059)
states none; and no registry row names the dual-plan template override
keys. So the clause asserted what no verified row states, and its closed
successor is the set of briefs LLR-071 names: the Expected names exactly
those three, each strictly filling its own template. The builder confirms
or corrects this reading from the registries and the record copies and
states the outcome in the Deliverable; a row it finds stating a hat
vocabulary is a stop (rule 12).

**3. The sitting shows SR-155's chain.** The combined brief's amendment
section shows an amended row's moved cells and none of its chain, while
its instructions ask the adjudicator to read the chain upward. For
TC-071's next sitting the coordinator appends SR-155's chain to the
sitting's preface, as accepted context not under judgement: SR-155, its
eleven design rows and the test cases verifying them, verbatim from the
registries at the filing commit. The brief composer's gap is the kit's,
recorded in the queue drill's hand-off, not this row's scope.

Each new or changed assertion drives behaviour the code has, and is proved
by a one-line breakage; read the code and the tests (`tests/test_plan_briefs.py`)
and state any fact here found false before building on it.

## Scope answers

- **S1.** One deliverable: TC-071's amendment closed (SR-155), presented to
  one amendment sitting.
- **S2.** No authority moves.
- **S3.** One test case's text, and its tests only where a changed
  assertion needs one; no code. Bounded to supported workflows and kit
  routes (PROCESS.md §6).
- **S4.** `planmode = "none"`, S4's cheap-test case: the row restates one
  test case's text over behaviour the code already has and its present
  tests already drive (the three briefs, their templates and slot states,
  the round); it adds no code path and constructs nothing a plan step
  would check, and any changed assertion is specified whole by one test
  and its one-line breakage.
- **S5.** No new component, interface or row; no row but TC-071 changes.
- **S6.** Needs WI-1144 (the verdict).

## Done-when

- [x] TC-071's Expected states each brief's content as one closed set a
      correct implementation passes (point 1), each phrase LLR-071's or
      SR-155's own, under the three row rules; each changed assertion
      proved by a one-line breakage, quoted; its evidence regenerated.
- [x] The Deliverable states, from the registries and the record copies,
      which row (if any) states a hat vocabulary, and how the Expected's
      three named briefs succeed the dropped clause (point 2).
- [x] A dry run before the close-out (HANDOFF §9): TC-071 re-accepted with
      the act's copy in a throwaway clone, `trace.py --strict` clean,
      quoted; the Deliverable lists TC-071 owed to one amendment sitting
      whose preface shows SR-155's chain (point 3); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
