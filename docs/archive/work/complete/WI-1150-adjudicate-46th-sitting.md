+++
id = "WI-1150"
title = "adjudicate: the forty-sixth sitting: SN-037, SR-162, SR-159, LLR-187 and TC-182 amended, signal typing retired"
workstream = "process"
specref = ""
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1105"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:SN-037", "amendment:SR-162", "amendment:SR-159", "amendment:LLR-187", "amendment:TC-182"]
priority = 6
+++

## Deliverable

Run on trunk by the queue drill's coordinator on 2026-12-10, after
WI-1105's landing (merge `269cc6a51`, regen `286817208`).

**How it ran.** The forty-sixth adjudication sitting (a combined brief,
its amendment part alone) judged WI-1105's five rows on an independent
Claude Opus session: one fresh session of about 8 minutes, whose only tool
calls read the bundle. The bundle, 125K characters composed at
`0268e0610`, held:
- the preface, which quoted the operator's ruling of 2026-12-10;
- the 52K brief;
- 69K of accepted context, rendered by the kit's own row renderer (scratch
  `sit/mkctx1150.py`): SR-159's whole chain (32 rows), its needs SN-002,
  SN-012 and SN-023, and SN-037's seven other system requirements, each
  row whole.

**The dry run.** Before filing, the coordinator took the act's copy in a
throwaway clone of trunk at `286817208`: SR-162, SR-159, LLR-187 and
TC-182 re-accepted, then SN-037. `trace.py --strict` exited 0 after each,
and the record copies equalled the live registries. The clone was then
discarded.

**The verdict** (`docs/reviews/wi-1150-adjudicate-46th-sitting/001-ADJUDICATE-0268e06.md`,
`4a90baa2f`) passed the verdict check and was recorded (`3f546c67c`).

**Amendment (VERDICT: MEANING rows=5).**
- **SN-037: MEANING+BLESS,** recommended to the operator. It applies the
  ruling word for word, and every remaining clause has a home among
  SN-037's eight system requirements. The need tier is held, so the
  signature is the operator's and the act did not re-anchor it. The
  verdict asks the operator to confirm that SN-037's unshown `need` and
  `why` cells no longer state signal typing. The coordinator read both:
  neither mentions a signal.
- **SR-162: MEANING+BLESS,** re-accepted `04f9b116f`, gated on
  `trace.py --strict` (exit 0).
- **SR-159: MEANING, not blessed.** Its corrected carve-out assigns every
  rule at the owner and far-side cells to SR-162 or SR-157. But its own
  child, LLR-041, holds the endpoint-form and far-side rules, so the
  carve-out disowns rules its chain carries. It also names a different
  checker for the far-side observable than the amended LLR-187 does.
- **LLR-187: MEANING, not blessed.** It keys vacuity three ways where
  SR-162 states one condition. In particular, no tie-back is judged while
  the frame declares no crossing, so a frame declaring entities and no
  crossing passes an undeclared tie-back and its section prints that
  every reference resolves.
- **TC-182: MEANING, not blessed.** It asserts that exemption, and never
  runs the requirement join over a frame registry declaring nothing.

The act re-accepted SR-162 alone. It left SR-159, LLR-187 and TC-182
owed, and SN-037 held.

**Follow-up:** WI-1151, filed in this commit, answers the three. The
coordinator's choice, from the code: the code comes to SR-162's one
condition (any declared frame row arms every frame rule), rather than
SR-162 coming to the code. SR-159's carve-out keeps LLR-041's rules.
TC-182 drives the four frame states.

**Found, not yet a row.** Twice the verdict could not check an amended
row's unmoved cells, because the amendment section does not show them:
SN-037's `need` and `why`, and TC-182's `expected` and `evidence`. WI-1070
shows unmoved cells only for a row with a moved link. This sits beside
WI-1149's chain gap, and is recorded in the queue-drill hand-off.

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7) on an
independent Claude Opus session, by the operator's ruling of 2026-12-08
("adjudication should run on an independent opus session"). That is a
fresh session that wrote none of these rows, handed only the composed
brief behind the coordinator's preface.

**Scope:** the five spine rows WI-1105 (the specref) owes, all amended,
all MEANING by the build's own account. They carry out the operator's
ruling of 2026-12-10, choice (a): signal typing is retired as a need, and
no carrier is restored.
- **SN-037** (`acceptance`): the clause that each interface says whether
  its signal is discrete or variable, and the clause that incompatible
  signal types are mechanical findings, leave it. Every other word stands.
  The need tier is held: its verdict stops there and its re-acceptance
  waits for the operator's signature (the SN-026 precedent, WI-1101).
- **SR-162** (`requirement`, `acceptance_criteria`, `rationale`): states
  what the code resolves. Each interface tie-back is resolved against the
  frame's crossings (strict). An interface naming no owner or no far side
  draws an advisory. The no-frame vacuity covers the frame's resolution and
  coverage. The named residual is kept.
- **SR-159** (`acceptance_criteria`, one sentence): its carve-out names the
  owner and the far side as SR-162's observables, in place of the retired
  vocabulary (WI-1105's D3 (b)).
- **LLR-187** (`title`, `detail`): names no code and states each clause a
  test drives.
- **TC-182** (`method`, `evidence`): drives every clause of SR-162 and
  LLR-187.

**Context appended** (WI-1149's rule, until it lands): the amendment
section shows moved cells and none of the rows' chains. The coordinator
appends, as accepted context not under judgement:
- SR-159's whole chain;
- the needs SR-159 cites;
- SN-037's seven other system requirements, each row whole.

SR-162's chain holds only rows under judgement. The rows are rendered by
the kit's own row renderer from the registries at the filing commit.

The off-spine rows stay owed; the brief shows none. **Dry run before
filing** (HANDOFF §9): the builder's (WI-1105's Deliverable), and the
coordinator's in a throwaway clone of trunk after the landing (the four
rows re-accepted with the act's copy, then SN-037). Both are recorded in
the Deliverable.

**The act.** The re-acceptance of the blessed rows, gated on `trace.py
--strict`. SN-037 holds for the operator's signature.

**How it runs** (HANDOFF §3.7; WI-1138's Deliverable): the kit's own
pieces run on trunk, with the launch by hand. One independent Claude Opus
session gets the preface and the appended context. Its reply is taken
verbatim from the session's transcript, checked (its rows counted as the
act reads them) and recorded, and then the act `compose_act` derives is
taken. One session, never fanned out (PROCESS.md §6).

## Done-when

- [x] The verdict is recorded beside its binding under
      `docs/reviews/wi-1150-adjudicate-46th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [x] The act `compose_act` derives is taken, gated on `trace.py --strict`.
      SN-037's MEANING verdict is left for the operator's signature. A
      refusal of any other kind goes to the operator.
- [x] A MEANING amendment left unblessed is listed in the Deliverable with
      its finding, and its follow-up is filed or named.
