+++
id = "WI-1150"
title = "adjudicate: the forty-sixth sitting: SN-037, SR-162, SR-159, LLR-187 and TC-182 amended, signal typing retired"
workstream = "process"
specref = "docs/archive/work/complete/WI-1105-sr-162-signal-clause.md"
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1105"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:SN-037", "amendment:SR-162", "amendment:SR-159", "amendment:LLR-187", "amendment:TC-182"]
priority = 6
+++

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

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1150-adjudicate-46th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken, gated on `trace.py --strict`.
      SN-037's MEANING verdict is left for the operator's signature. A
      refusal of any other kind goes to the operator.
- [ ] A MEANING amendment left unblessed is listed in the Deliverable with
      its finding, and its follow-up is filed or named.
