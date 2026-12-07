+++
id = "WI-1121"
title = "adjudicate: the thirty-second sitting, SR-252's chain whole as WI-1119 answered it, in one first-acceptance sitting"
workstream = "process"
specref = "docs/archive/work/complete/WI-1119-sr252-returned-rows.md"
sr_refs = ["SR-252"]
needs = ["WI-1119"]
buildtier = "medium"
safety_class = "adjudication"
brief = "first-acceptance"
adjudicates = ["SR-252", "LLR-611", "LLR-612", "LLR-613", "LLR-614", "LLR-615", "LLR-616", "LLR-617", "LLR-618", "LLR-619", "TC-727", "TC-728", "TC-729", "TC-730", "TC-731", "TC-732", "TC-733", "TC-734", "TC-735"]
priority = 2
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing: SR-252's chain whole,
as WI-1119 (the specref) answered the thirty-first sitting's returns.
- **First acceptances (19), parent first:** SR-252 (its refusal bounded to
  the landing step and the merge slot with the adjudication exemption, the
  hook's report advisory, the canary refusal qualified, the scaffold clause
  and `FIRST-RUN-ADOPTER` added); its design rows LLR-611 to LLR-619
  (LLR-611, LLR-613 and LLR-616 reworded to their returns; LLR-619 new, the
  scaffold obligation split from LLR-613); and their test cases TC-727 to
  TC-735 (TC-727 to TC-734 reworded to their returns; TC-735 new).
- **The five rows the thirty-first sitting accepted** (LLR-612, LLR-614,
  LLR-615, LLR-617, LLR-618) are judged again with the chain, as the fifth
  sitting judged LLR-406 with SR-251's (WI-1061): their text is unchanged,
  but their parent's is not, and a flip is taken only from the latest
  verdict that judged a row with its parent's current text.

No amendment is owed: no accepted spine row differs from its recorded
copy. The off-spine rows stay owed (IF-312, CMP-006 to CMP-009, and the
`Drafted` interface rows, IF-329 to IF-332 among them); the brief shows
none.

**The act.** The first acceptances' flips in one commit, parent first,
with `trace.py --strict` run after the flips; a row returned stays
`Drafted` and its follow-up is filed.

**How it runs** (HANDOFF §3.7; WI-1061's Deliverable for a single-kind
sitting). The kit's own pieces run on trunk, with the launch by hand: the
brief composed by `adjudicate_brief.compose` through
`scripts/coordinator/compose_lane.py`, the verdict path reserved and the
request bound as the entry point does, one Gemini Neon session at high
effort through the Antigravity CLI in plan mode with a single-kind
preface (row lines, hat and stopping-boundary lines, one `OUTCOME:` line;
no kind heading and no `SITTING:` line), its reply kept verbatim and
recorded by `record_outcome`, and the act `adjudicate_act.compose_act`
derives, its snapshot tested read-only before it is taken. One session,
never fanned out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1121-adjudicate-32nd-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [ ] Each RETURN is listed in the Deliverable with its finding, and its
      follow-up is filed or named.
