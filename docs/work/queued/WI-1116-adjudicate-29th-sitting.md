+++
id = "WI-1116"
title = "adjudicate: the twenty-ninth sitting, WI-1112's amended rows: LLR-249 and TC-243"
workstream = "process"
specref = "docs/archive/work/complete/WI-1112-trajectory-history-cache.md"
sr_refs = ["SR-210"]
needs = ["WI-1112"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:LLR-249", "amendment:TC-243"]
priority = 2
+++

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing, read with the
acceptance record's refresh ledger: WI-1112's amendments (the specref's
Deliverable; test-tiers B2).
- **LLR-249** (`detail`): the trajectory check keeps each loop commit's
  held-status judgement in one untracked file under the common git
  directory, keyed by the commit, its first parent and a digest of the
  judging code and kit version; every unreadable, corrupt, mismatched or
  unwritable state falls back to a fresh judgement with identical output; a
  judgement that met a failed read is never kept (the coordinator's D3(b));
  while object replacements could apply, nothing is kept or read (review
  round 1).
- **TC-243** (`method`, `expected`): the tests that drive each of those
  clauses.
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
      `docs/reviews/wi-1116-adjudicate-29th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed is listed in the Deliverable
      with its finding, and its follow-up is filed or named.
