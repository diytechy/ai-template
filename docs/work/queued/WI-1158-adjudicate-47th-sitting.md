+++
id = "WI-1158"
title = "adjudicate: the forty-seventh sitting: SR-159, LLR-187 and TC-182 amended, one frame vacuity condition"
workstream = "process"
specref = "docs/archive/work/complete/WI-1151-frame-vacuity-one-rule.md"
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1151"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:SR-159", "amendment:LLR-187", "amendment:TC-182"]
priority = 6
+++

## Context

Filed on trunk by the queue drill's coordinator: an automated adjudication
sitting (queue-drill HANDOFF §3.7) on an independent Claude Opus session,
by the operator's ruling of 2026-12-08 ("adjudication should run on an
independent opus session"). That is a fresh session that wrote none of
these rows, handed only the composed brief behind the coordinator's
preface.

**Scope:** the three spine rows WI-1151 (the specref) owes, all amended,
answering the forty-sixth sitting (WI-1150), which left them unblessed.
- **SR-159** (`acceptance_criteria`, one sentence): the carve-out keeps
  the endpoint-form rule and the rule against naming both or neither far
  side as SR-159's own, held by LLR-041.
- **LLR-187** (`detail`): one vacuity condition, SR-162's. A project
  declaring no frame draws nothing from the frame's resolution, its
  tie-backs or the requirement join; once the frame declares any row,
  every tie-back and requirement boundary reference is judged.
- **TC-182** (`method`, `evidence`): drives the four frame states.

SR-162 (re-accepted `04f9b116f`) and SN-037 (held for the operator's
signature) do not change.

**Context appended** (WI-1149's rule, until it lands): the amendment
section shows moved cells and none of the rows' chains. The coordinator
appends, as accepted context not under judgement:
- SR-159's whole chain, LLR-041 among it;
- the needs SR-159 cites;
- SR-162, whole;
- SR-157 and LLR-003, which SR-159's carve-out names.

The rows are rendered by the kit's own row renderer from the registries
at the filing commit.

**Dry run before filing** (HANDOFF §9): the builder's (WI-1151's
Deliverable), and the coordinator's in a throwaway clone of trunk after
the landing (the three rows re-accepted with the act's copy). Both are
recorded in the Deliverable.

**The act.** The re-acceptance of the blessed rows, gated on `trace.py
--strict`.

**How it runs** (HANDOFF §3.7): the kit's own pieces run on trunk, with
the launch by hand. One independent Claude Opus session gets the preface
and the appended context. Its reply is taken verbatim from the session's
transcript, checked and recorded, and then the act `compose_act` derives
is taken. One session, never fanned out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1158-adjudicate-47th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken, gated on `trace.py --strict`.
      A refusal of any other kind goes to the operator.
- [ ] A MEANING amendment left unblessed is listed in the Deliverable with
      its finding, and its follow-up is filed or named.
