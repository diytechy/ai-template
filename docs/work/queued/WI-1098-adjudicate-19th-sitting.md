+++
id = "WI-1098"
title = "adjudicate: the nineteenth sitting, SR-201 and SR-202 (WI-1097) with LLR-238, LLR-239, TC-233 and TC-234"
workstream = "process"
specref = "docs/archive/work/complete/WI-1097-sr-201-202-frame-scope.md"
sr_refs = ["SR-201", "SR-202"]
needs = ["WI-1097"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:SR-201", "amendment:SR-202", "amendment:LLR-238", "amendment:LLR-239", "amendment:TC-233", "amendment:TC-234"]
priority = 2
+++

## Context

Filed on trunk on 2026-11-30 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing, read with the
acceptance record's refresh ledger: the six rows of one chain.
- SR-201 and SR-202, amended by WI-1097 (the specref) in their
  `acceptance_criteria`: each now states that its report is made only
  where the project's frame declares a crossing for an assumption to land
  on (SR-191's applies-when for the assumption tier).
- LLR-238, TC-233, LLR-239 and TC-234, amended by WI-1025's slice 3 and
  left MEANING and owed by the eighteenth sitting (WI-1096), whose
  dispositions asked that SR-201 and SR-202 be amended and sat with or
  before them. Their text is unchanged since that sitting.
All six are amendments to `Accepted` rows; none is new.

Held out: LLR-581 to LLR-584 and TC-691 to TC-694 (`Drafted` until
WI-1025's slice 5). The off-spine rows stay owed; the brief shows none.

A dry compose of the six tokens on trunk gave a 38,973-character brief:
one sitting.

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
      `docs/reviews/wi-1098-adjudicate-19th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed is listed in the Deliverable
      with its finding, and its follow-up is filed or named.
