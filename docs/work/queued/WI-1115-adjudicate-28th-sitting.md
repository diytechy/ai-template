+++
id = "WI-1115"
title = "adjudicate: the twenty-eighth sitting, WI-1104's re-cut rows: 4 retirements, 3 amended rows, 2 first acceptances"
workstream = "process"
specref = "docs/plans/WI-1104/record.md"
sr_refs = ["SR-049", "SR-137", "SR-139", "SR-148"]
needs = ["WI-1104"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:LLR-050", "amendment:LLR-157", "amendment:LLR-159", "amendment:TC-154", "amendment:LLR-186", "amendment:TC-050", "amendment:TC-151", "first-acceptance:LLR-603", "first-acceptance:TC-719"]
priority = 2
+++

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing, read with the
acceptance record's refresh ledger: WI-1104's re-cut of the three design
rows F-8's no-code rewrite could not keep (the specref, the build record;
WI-1104's Deliverable).
- **Retirements (4):** LLR-050 into LLR-186; LLR-157 into LLR-186; LLR-159
  into LLR-603; TC-154 into TC-719. Each is briefed as a removal: its
  accepted text before, the removal after.
- **Amendments (3):** LLR-186 (`detail`, `rationale`: the clauses carried
  from LLR-050 and LLR-157, and the order the stage fall-through reads its
  holds in, ruled to the code by the coordinator: the record's section
  10.1 and review round 1); TC-050 (`verifies` re-pointed to SR-049 and
  LLR-186, `method`, `expected`); TC-151 (`verifies` re-pointed to SR-139,
  LLR-155 and LLR-186, `method`, `expected`; its dial clauses cover the
  dials below the top one, no claim on the top dial, the record's section
  10.5, with SR-139's terminal-rung clause filed as WI-1114).
- **First acceptances (2):** LLR-603 and TC-719 (the judgement-first
  admission partition, `Drafted`), together, parent first.

The off-spine rows stay owed (IF-312, CMP-006 to CMP-009, and the `Drafted`
interface rows); the brief shows none.

A dry compose of the nine tokens on WI-1104's branch tip measured 147,752
characters, under the hand-off's 400K bound, so one sitting.

**The act.** The row-scoped copy (WI-1060) records the rows the act names
and leaves an unblessed row kept and owed: the re-acceptances (and the
removals) first, then the first acceptances' flips in their own commit,
with `trace.py --strict` run after the flips.

**How it runs** (HANDOFF §3.7; WI-1076's Deliverable). The kit's own
pieces run on trunk, with the launch by hand: the brief composed by
`adjudicate_brief.compose` through `scripts/coordinator/compose_lane.py`,
the verdict path reserved and the request bound as the entry point does,
one Gemini Neon session at high effort through the Antigravity CLI in plan
mode with a combined preface, its reply kept verbatim and recorded by
`record_outcome`, and the act `adjudicate_act.compose_act` derives, its
snapshot tested read-only before it is taken. One session, never fanned
out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1115-adjudicate-28th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
