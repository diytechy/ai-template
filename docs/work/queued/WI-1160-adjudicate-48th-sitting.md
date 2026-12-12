+++
id = "WI-1160"
title = "adjudicate: the forty-eighth sitting: TC-182 amended, the requirement join's finding and each arm of the no-entity guard"
workstream = "process"
specref = "docs/archive/work/complete/WI-1159-tc182-join-and-guard-arms.md"
sr_refs = ["SR-162"]
needs = ["WI-1159"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:TC-182"]
priority = 6
+++

## Context

Filed on trunk by the queue drill's coordinator: an automated adjudication
sitting (queue-drill HANDOFF §3.7) on an independent Claude Opus session,
by the operator's ruling of 2026-12-08 ("adjudication should run on an
independent opus session"). That is a fresh session that wrote none of
these rows, handed only the composed brief behind the coordinator's
preface.

**Scope:** the one spine row WI-1159 (the specref) owes, amended,
answering the forty-seventh sitting (WI-1158), which left it unblessed.
- **TC-182** (`method`, `evidence`): states that the requirement join's
  HARD finding names the requirement and the crossing, and drives the
  no-entity guard over a frame declaring crossings and no entity, one
  declaring relationships and no entity, and one declaring both.

SR-162 and LLR-187 (both re-accepted, `04f9b116f` and `7b94d78b0`) do not
change.

**Context appended** (WI-1149's rule, until it lands): the amendment
section shows moved cells and none of the row's chain. The coordinator
appends TC-182 whole, as the row under judgement, then, as accepted
context not under judgement, SR-162 and LLR-187 whole: the rows TC-182
verifies. The rows are rendered by the kit's own row renderer from the
registries at the filing commit.

**Dry run before filing** (HANDOFF §9): the builder's (WI-1159's
Deliverable), and the coordinator's in a throwaway clone of trunk after
the landing (TC-182 re-accepted with the act's copy). Both are recorded
in the Deliverable.

**The act.** The re-acceptance of the blessed row, gated on `trace.py
--strict`.

**How it runs** (HANDOFF §3.7): the kit's own pieces run on trunk, with
the launch by hand. One independent Claude Opus session gets the preface
and the appended context. Its reply is taken verbatim from the session's
transcript, checked and recorded, and then the act `compose_act` derives
is taken. One session, never fanned out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1160-adjudicate-48th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken, gated on `trace.py --strict`.
      A refusal of any other kind goes to the operator.
- [ ] A MEANING amendment left unblessed is listed in the Deliverable with
      its finding, and its follow-up is filed or named.
