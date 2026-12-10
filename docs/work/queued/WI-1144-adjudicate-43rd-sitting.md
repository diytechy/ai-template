+++
id = "WI-1144"
title = "adjudicate: the forty-third sitting: TC-758; TC-071 amended"
workstream = "process"
specref = "docs/archive/work/complete/WI-1143-tc758-tc071.md"
sr_refs = ["SR-254", "SR-155"]
needs = ["WI-1143"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:TC-071", "first-acceptance:TC-758"]
priority = 6
+++

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7) on an independent
Claude Opus session, by the operator's ruling of 2026-12-08 ("adjudication
should run on an independent opus session"): a fresh session that wrote
none of these rows, handed only the composed brief behind the combined
preface.

**Scope:** every spine row WI-1143 (the specref) owes.
- **Amendment (1):** TC-071 (the dual-plan briefs' allowlist test: each of
  the three briefs strictly filling its own template, an operator's
  override or the shipped one; the planner-brief condition closed in the
  round, the planner's briefs composed through the shipped template with a
  hats roster declared and the work item's requirement reaching a
  component carrying the perspective block and the component context, the
  critic's and the arbiter's neither; each assembly's override and roster
  stated in the Method), answering the forty-second sitting's unblessed
  amendment.
- **First acceptance (1):** TC-758 (the component-context block: its
  ordering fixture numbered so each ordering key decides against the keys
  after it, and an unplaced list of twenty-three rendered ten to a line),
  answering the forty-second sitting's return; the last `Drafted` row of
  SR-254's chain.

The off-spine rows stay owed; the brief shows none. **Dry run before
filing** (HANDOFF §9): the builder's, and the coordinator's in a throwaway
clone of trunk after the landing (TC-758 flipped with the act's copy,
TC-071 re-accepted): recorded in the Deliverable.

**The act.** The re-acceptance first, then the first acceptance's flip,
each gated on `trace.py --strict`.

**How it runs** (HANDOFF §3.7; WI-1138's Deliverable): the kit's own
pieces on trunk with the launch by hand, one independent Claude Opus session
with the combined preface, its reply taken verbatim from the session's
transcript, checked (its rows counted as the act reads them) and recorded,
and the acts `compose_act` derives. One session, never fanned out
(PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1144-adjudicate-43rd-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The acts `compose_act` derives are taken, each gated on
      `trace.py --strict`; a row an act leaves owed is listed. A refusal of
      any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
