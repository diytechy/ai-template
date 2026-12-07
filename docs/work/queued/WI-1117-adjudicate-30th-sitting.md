+++
id = "WI-1117"
title = "adjudicate: the thirtieth sitting, WI-1114's amended rows: SR-139 and TC-151"
workstream = "process"
specref = "docs/archive/work/complete/WI-1114-sr139-top-dial.md"
sr_refs = ["SR-139"]
needs = ["WI-1114"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:SR-139", "amendment:TC-151"]
priority = 2
+++

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing, read with the
acceptance record's refresh ledger: WI-1114's amendments (the specref's
Deliverable), found by WI-1104's review.
- **SR-139** (`acceptance_criteria`): the comparison the code deliberately
  makes, each level holding every stage rung at or below it, so the top
  level holds the terminal rung (the fix the shipped default relies on);
  the end-of-run hold stated as its own dial; an unreadable stage read as
  operator-held at every level but the one holding none (qualified to the
  code). SN-029 does not require the old strictly-less-than reading (quoted
  in the specref).
- **TC-151** (`method`, `expected`): the dial clause for every legal dial,
  the top one included, WI-1104's narrowing lifted.
Both are amendments to `Accepted` rows; none is new.

The off-spine rows stay owed (IF-312, CMP-006 to CMP-009, and the `Drafted`
interface rows); the brief shows none.

**The act.** The row-scoped copy (WI-1060) records the rows the act names
and leaves an unblessed row kept and owed: the re-acceptance only, since no
row awaits a first acceptance.

**How it runs** (HANDOFF §3.7; WI-1076's Deliverable). The kit's own
pieces run on trunk, with the launch by hand: the brief composed by
`adjudicate_brief.compose` through `scripts/coordinator/compose_lane.py`,
the verdict path reserved and the request bound as the entry point does,
one Gemini Neon session at high effort through the Antigravity CLI in plan
mode with an amendment-only preface, its reply kept verbatim and recorded
by `record_outcome`, and the act `adjudicate_act.compose_act` derives,
its snapshot tested read-only before it is taken. One session, never
fanned out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1116-adjudicate-30th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed is listed in the Deliverable
      with its finding, and its follow-up is filed or named.
