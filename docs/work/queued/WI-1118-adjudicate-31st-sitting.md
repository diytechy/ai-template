+++
id = "WI-1118"
title = "adjudicate: the thirty-first sitting, WI-1111's rows: SR-252 and its 16 design rows and cases, LLR-006 and TC-006 amended"
workstream = "process"
specref = "docs/archive/work/complete/WI-1111-commit-checks-iterate.md"
sr_refs = ["SR-006", "SR-252"]
needs = ["WI-1111"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:LLR-006", "amendment:TC-006", "first-acceptance:SR-252", "first-acceptance:LLR-611", "first-acceptance:LLR-612", "first-acceptance:LLR-613", "first-acceptance:LLR-614", "first-acceptance:LLR-615", "first-acceptance:LLR-616", "first-acceptance:LLR-617", "first-acceptance:LLR-618", "first-acceptance:TC-727", "first-acceptance:TC-728", "first-acceptance:TC-729", "first-acceptance:TC-730", "first-acceptance:TC-731", "first-acceptance:TC-732", "first-acceptance:TC-733", "first-acceptance:TC-734"]
priority = 2
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing, read with the
acceptance record's refresh ledger: WI-1111 (the specref; test-tiers B1),
the kit's iterate commit checks, canary set and landing run.
- **First acceptances (17), parent first:** SR-252 (minted under SN-004 and
  SN-008 by the coordinator's D6, in place of widening SR-006), its design
  rows LLR-611 to LLR-618 (the shipped iterate step, the stack fallback,
  the canary list and its check, the commit switch, the landing step and
  its record with the one shared reader, the stage pin and the SKIP-line
  refusal, the escape log, the hook's report), and their test cases TC-727
  to TC-734.
- **Amendments (2):** LLR-006 (`detail`: the gate harness's option to skip
  its test step so the iterate checks run their lints without running the
  tests twice) and TC-006 (`method`, `expected`).

The off-spine rows stay owed (IF-312, CMP-006 to CMP-009, and the `Drafted`
interface rows, IF-329 to IF-332 among them); the brief shows none.

**The act.** The row-scoped copy (WI-1060) records the rows the act names
and leaves an unblessed row kept and owed: the re-acceptances first, then
the first acceptances' flips in their own commit, with `trace.py --strict`
run after the flips.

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
      `docs/reviews/wi-1118-adjudicate-31st-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken; a row the act leaves owed is
      listed. A refusal of any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
