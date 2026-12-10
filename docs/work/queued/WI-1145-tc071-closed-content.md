+++
id = "WI-1145"
title = "TC-071's Expected states each brief's content as one closed set; its sitting shows SR-155's chain"
workstream = "requirements"
sr_refs = ["SR-155"]
needs = ["WI-1144"]
specref = "docs/reviews/wi-1144-adjudicate-43rd-sitting/001-ADJUDICATE-988f181.md"
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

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

- [ ] TC-071's Expected states each brief's content as one closed set a
      correct implementation passes (point 1), each phrase LLR-071's or
      SR-155's own, under the three row rules; each changed assertion
      proved by a one-line breakage, quoted; its evidence regenerated.
- [ ] The Deliverable states, from the registries and the record copies,
      which row (if any) states a hat vocabulary, and how the Expected's
      three named briefs succeed the dropped clause (point 2).
- [ ] A dry run before the close-out (HANDOFF §9): TC-071 re-accepted with
      the act's copy in a throwaway clone, `trace.py --strict` clean,
      quoted; the Deliverable lists TC-071 owed to one amendment sitting
      whose preface shows SR-155's chain (point 3); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
