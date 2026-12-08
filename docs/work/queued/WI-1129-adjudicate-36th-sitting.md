+++
id = "WI-1129"
title = "adjudicate: the thirty-sixth sitting, F-10's rows: SR-253, LLR-627 to 634, TC-747 to 754; TC-431 amended"
workstream = "process"
specref = "docs/archive/work/complete/WI-1030-arch-audit-builds.md"
sr_refs = ["SR-148", "SR-253"]
needs = ["WI-1030"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:TC-431", "first-acceptance:SR-253", "first-acceptance:LLR-627", "first-acceptance:LLR-628", "first-acceptance:LLR-629", "first-acceptance:LLR-630", "first-acceptance:LLR-631", "first-acceptance:LLR-632", "first-acceptance:LLR-633", "first-acceptance:LLR-634", "first-acceptance:TC-747", "first-acceptance:TC-748", "first-acceptance:TC-749", "first-acceptance:TC-750", "first-acceptance:TC-751", "first-acceptance:TC-752", "first-acceptance:TC-753", "first-acceptance:TC-754"]
priority = 2
+++

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** every spine row owed on trunk at filing: F-10's (WI-1030, the
specref).
- **First acceptances (17), parent first:** SR-253 (minted by the
  coordinator's D5: advisory value-domain and dependency checks and an
  on-demand audit whose architecture and perspectives parts each run an
  independent critique session filing through intake), its design rows
  LLR-627 to LLR-634, and their cases TC-747 to TC-754.
- **Amendment (1):** TC-431 (`method`, `expected`: the audit's ruled-cover
  part runs the report, where its text said the audit runs it alone).

The off-spine rows stay owed (IF-312, CMP-006 to CMP-009, and the
`Drafted` interface rows, IF-333 to IF-336 among them); the brief shows
none. **Dry run before filing** (HANDOFF §9): the builder's, at
`4e35b35c0` in a throwaway clone with the act's copy, `trace.py --strict`
exit 0, and the coordinator's at `5f15a85e8` in a throwaway worktree (every
row flipped with the act's copy: `trace.py --strict` exit 0, the
evidence-join test passing; discarded).

**The act.** The re-acceptance first, then the first acceptances' flips,
parent first, each gated on `trace.py --strict` before its commit.

**How it runs** (HANDOFF §3.7; WI-1126's Deliverable for a combined
sitting): the kit's own pieces on trunk with the launch by hand, one Gemini
Neon session at high effort in plan mode with the combined preface that
names the bracketed row form, its reply kept verbatim, checked (its rows
counted as the act reads them, WI-1125) and recorded, and the acts
`compose_act` derives. One session, never fanned out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1129-adjudicate-36th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The acts `compose_act` derives are taken, each gated on
      `trace.py --strict`; a row an act leaves owed is listed. A refusal of
      any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
