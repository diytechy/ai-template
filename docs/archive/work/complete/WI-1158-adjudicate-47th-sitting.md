+++
id = "WI-1158"
title = "adjudicate: the forty-seventh sitting: SR-159, LLR-187 and TC-182 amended, one frame vacuity condition"
workstream = "process"
specref = ""
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1151"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:SR-159", "amendment:LLR-187", "amendment:TC-182"]
priority = 6
+++

## Deliverable

Run on trunk by the queue drill's coordinator on 2026-12-11, after
WI-1151's landing (merge `f6e4d4682`, regen `57384f3a5`).

**How it ran.** The forty-seventh adjudication sitting (a combined brief,
its amendment part alone) judged WI-1151's three rows on an independent
Claude Opus session. The first launch died on a network error (the API
server unreachable) before it returned anything, and no verdict was
written. A fresh session was launched on the same bundle; it ran about 8
minutes, and its only tool calls were two reads of the bundle. The bundle,
117K characters composed at `9b95c87b0`, held:
- the preface, which quoted the operator's ruling of 2026-12-10;
- the 38K brief;
- 76K appended by the coordinator, rendered by the kit's own row renderer
  (scratch `sit/mkctx1158.py`). First, the three rows under judgement, each
  whole (the operator's word of 2026-12-11, a stopgap until WI-1149
  lands). Then, as accepted context: SR-159's whole chain (32 rows), its
  needs SN-002, SN-012 and SN-023, SR-162 whole, and SR-157 and LLR-003.

**The dry run.** Before filing, the coordinator took the act's copy in a
throwaway clone of trunk at `a8c6e378c`: SR-159, LLR-187 and TC-182
re-accepted. `intake.py snapshot` and `trace.py --strict` both exited 0.
The clone was then discarded.

**The verdict** (`docs/reviews/wi-1158-adjudicate-47th-sitting/001-ADJUDICATE-9b95c87.md`,
`105b31891`) passed the verdict check and was recorded (`a0a0d8e6c`).

**Amendment (VERDICT: MEANING rows=3).**
- **SR-159: MEANING+BLESS,** re-accepted `7b94d78b0`. Dropping Signal
  carries out the ruling. The two rules claimed back are the ones LLR-041
  already holds under SR-159. The owner and far-side split matches SR-162.
  Noted, not returned: "held by LLR-041" copies LLR-041's up-link into an
  SR cell, so replacing LLR-041 means amending this cell too.
- **LLR-187: MEANING+BLESS,** re-accepted `7b94d78b0`. Each clause
  decomposes SR-162 as re-accepted, and the unmoved Rationale agrees.
- **TC-182: MEANING, not blessed.** It claims to verify SR-162 and LLR-187
  but leaves two of their clauses unchecked. Its Method never states that
  the requirement join's HARD finding names the requirement and the
  crossing. Its guard is driven only over a frame declaring both
  crossings and relationships, so a guard firing only when both are
  present would pass. Its unmoved cells agree with the new Method.

The act (`compose_act`) re-accepted SR-159 and LLR-187, gated on
`trace.py --strict` (exit 0), and left TC-182 owed. SN-037 stays held for
the operator's signature.

**Follow-up:** WI-1159, filed in this commit, answers TC-182 from the
verdict's Dispositions. The coordinator's reading of the tests: both
requirement-join tests already assert the line naming the requirement and
the crossing, so that gap is the Method's text. The code's guard fires on
either arm (`if bifs or rels`), so the second gap is two fixture frames and
their assertions. No code changes.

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

- [x] The verdict is recorded beside its binding under
      `docs/reviews/wi-1158-adjudicate-47th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [x] The act `compose_act` derives is taken, gated on `trace.py --strict`.
      A refusal of any other kind goes to the operator.
- [x] A MEANING amendment left unblessed is listed in the Deliverable with
      its finding, and its follow-up is filed or named.
