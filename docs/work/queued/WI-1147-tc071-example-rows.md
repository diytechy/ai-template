+++
id = "WI-1147"
title = "TC-071 plants example rows in its briefs' sources and declares a hat that applies to the work item"
workstream = "requirements"
sr_refs = ["SR-155"]
needs = ["WI-1146"]
specref = "docs/reviews/wi-1146-adjudicate-44th-sitting/001-ADJUDICATE-865d64d.md"
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator at the close
of the forty-fourth sitting (WI-1146, an independent Claude Opus session,
SR-155's chain shown beside the brief), which left TC-071's amendment
MEANING, not blessed, for the fourth time, naming two gaps (its D1 and D2)
and stating that the rest of the amended text matches LLR-071 and needs no
change. The specref's Dispositions are this row's source. LLR-071's text
needs no change.

**D1. Example rows.** TC-071's Expected says example rows are dropped
(LLR-071: "example rows contribute nothing"), but its Method plants nothing
in an example row. What the tests hold today (the coordinator's reading,
to be confirmed by the builder): the assembly fixture already writes an
example requirement row (SR-000, its requirement text "ignored stub") and
an example interface row (IF-000, its data "example stub"), and only a
surface test tagged to another test case asserts their ids absent from the
surface; no TC-071 assertion checks a brief for them, and the round's
fixture holds no example row. The Method holds an example row in the
requirement registry and one in the interface registry, in the assembled
briefs and in the round, each with a marker in a cell the allowlist
carries for a real row (the requirement text; the interface's data), and
the Expected states that neither marker appears in any planner, critic or
arbiter brief. Dropping the clause instead would leave LLR-071's example
rows clause verified by no test case in SR-155's chain.

**D2. A hat that applies.** "A hats roster declared" does not require a
declared hat to apply to the work item, so the perspective-block
conditions could hold on an empty block. The round's fixture already
declares a hat whose applies-when holds always, and the round test already
asserts its question in each planner brief and in no critic or arbiter
brief. The Method states that the roster holds a hat applying to the work
item, and the Expected names that hat's question as appearing in every
planner brief of the round and in no critic or arbiter brief. Text only,
unless the builder finds the test does not hold this.

Each new or changed assertion drives behaviour the code has, and is proved
by a one-line breakage; read the code and the tests (`tests/test_plan_briefs.py`)
and state any fact here found false before building on it. Nothing else in
TC-071 moves: the verdict's re-entry clause names the rest as matching
LLR-071.

## Scope answers

- **S1.** One deliverable: TC-071's amendment closed (SR-155), presented to
  one amendment sitting with SR-155's chain shown as at the forty-fourth.
- **S2.** No authority moves.
- **S3.** One test case's text and its tests; no code. Bounded to supported
  workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`, S4's cheap-test case: the row restates one
  test case's text over behaviour the code already has (an example row
  contributing nothing; a hat that applies reaching the planner's brief)
  and adds at most fixture rows and assertions; it adds no code path and
  constructs nothing a plan step would check, and each changed assertion is
  specified whole by one test and its one-line breakage.
- **S5.** No new component, interface or row; no row but TC-071 changes.
- **S6.** Needs WI-1146 (the verdict).

## Done-when

- [ ] D1: TC-071's Method holds an example requirement row and an example
      interface row, each with a marker in a cell the allowlist carries for
      a real row, in the assembled briefs and in the round; its Expected
      states neither marker appears in any brief; the tests plant them and
      assert it, each new assertion proved by a one-line breakage, quoted.
- [ ] D2: TC-071's Method states the roster holds a hat applying to the
      work item; its Expected names that hat's question in every planner
      brief of the round and in no critic or arbiter brief; the assertion
      that checks it is named, and proved by a one-line breakage, quoted.
- [ ] Under the three row rules, each phrase LLR-071's or SR-155's own; the
      evidence regenerated; a dry run before the close-out (HANDOFF §9):
      TC-071 re-accepted with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted; the Deliverable lists TC-071 owed
      to one amendment sitting with SR-155's chain shown; `trace.py
      --strict` and `check_trajectory.py --strict` pass.
