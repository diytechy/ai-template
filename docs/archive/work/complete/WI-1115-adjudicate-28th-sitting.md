+++
id = "WI-1115"
title = "adjudicate: the twenty-eighth sitting, WI-1104's re-cut rows: 4 retirements, 3 amended rows, 2 first acceptances"
workstream = "process"
specref = ""
sr_refs = ["SR-049", "SR-137", "SR-139", "SR-148"]
needs = ["WI-1104"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:LLR-050", "amendment:LLR-157", "amendment:LLR-159", "amendment:TC-154", "amendment:LLR-186", "amendment:TC-050", "amendment:TC-151", "first-acceptance:LLR-603", "first-acceptance:TC-719"]
priority = 2
+++

## Deliverable

Run on trunk by the queue drill's coordinator on 2026-12-01 and 2026-12-02.
The twenty-second adjudication sitting (a combined brief: amendments and
first acceptances) judged the 17 rows its `adjudicates` names (Gemini Neon
at high effort, about 5 minutes, one session, on a 244,443-character brief
composed at `b06b5a22f`). Its verdict
(`docs/reviews/wi-1103-adjudicate-22nd-sitting/001-ADJUDICATE-b06b5a2.md`,
`ab05cb165`) was recorded by `record_outcome` (`28a9c86a1`), and the act it
derives is taken whole. The act's first snapshot was tested read-only and
read no refusal.

- **Re-accepted (`5f493131b`), 4 rows:** LLR-322 and LLR-069 (CLARITY: each
  gains a `constrains` link to IF-327 or IF-328, the new crossing `call`
  rows, with no change in obligation) and LLR-067 and TC-067
  (MEANING+BLESS: cover at the importing file once a requestor endpoint is
  taken).
- **Accepted (`8f1d29c85`), 13 rows:** WI-1102's LLR-583, LLR-584, TC-692,
  TC-693 and TC-694 (the twenty-first sitting's returns, answered), and
  F-6's LLR-585 to LLR-588 and TC-695 to TC-698. `trace.py --strict` exits
  0 after the flips.
- **Not shown:** the off-spine rows (IF-312 and CMP-006 drifted; the
  `Drafted` interface rows, IF-327 and IF-328 among them).

After the act no accepted spine row differs from its recorded copy and no
spine row is `Drafted`. WI-1102 and WI-1026 (F-6) owe no other act.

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

- [x] The verdict is recorded beside its binding under
      `docs/reviews/wi-1115-adjudicate-28th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [x] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [x] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
