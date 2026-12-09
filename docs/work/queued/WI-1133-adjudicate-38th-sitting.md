+++
id = "WI-1133"
title = "adjudicate: the thirty-eighth sitting, F-9's rows: SR-254, LLR-635 to 640, TC-755 to 760; LLR-071, 313, 581 amended"
workstream = "process"
specref = "docs/archive/work/complete/WI-1029-brief-component-context.md"
sr_refs = ["SR-254"]
needs = ["WI-1029"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:LLR-071", "amendment:LLR-313", "amendment:LLR-581", "first-acceptance:SR-254", "first-acceptance:LLR-635", "first-acceptance:LLR-636", "first-acceptance:LLR-637", "first-acceptance:LLR-638", "first-acceptance:LLR-639", "first-acceptance:LLR-640", "first-acceptance:TC-755", "first-acceptance:TC-756", "first-acceptance:TC-757", "first-acceptance:TC-758", "first-acceptance:TC-759", "first-acceptance:TC-760"]
priority = 3
+++

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7) on an independent
Claude Opus session, by the operator's ruling of 2026-12-08 ("adjudication
should run on an independent opus session"): a fresh session that wrote
none of these rows, handed only the composed brief behind the combined
preface.

**Scope:** every spine row F-9 (WI-1029, the specref) owes.
- **First acceptances (13), parent first:** SR-254 (minted by the
  coordinator's D1: each brief that starts a build or a plan carries its
  work item's component context, derived from the rows), its design rows
  LLR-635 to LLR-640, and their cases TC-755 to TC-760.
- **Amendments (3):** LLR-071 (the dual-plan briefs: the planner brief also
  from the work item's component context, one phrase), LLR-313 (the
  single-plan brief's slots gain the component context, one phrase), and
  LLR-581 (the effective-contract reader: its text unchanged, it gains a
  routed `constrains` pointer to IF-337, the reader's new interface row).

The off-spine rows stay owed (IF-337 new, IF-316 and IF-288 amended, and
the earlier ones); the brief shows none. SR-253's chain is not in scope: it
waits on WI-1132. **Dry run before filing** (HANDOFF §9): F-9's builder's,
at `de825b8ef`, and the coordinator's in a throwaway clone of trunk at
`0eff14728` (the thirteen first acceptances flipped, the act's copy written,
LLR-071, LLR-313 and LLR-581 left owed): `trace.py --strict` exit 0, no
finding; discarded.

**The act.** The re-acceptances first, then the first acceptances' flips,
parent first, each gated on `trace.py --strict` before its commit.

**How it runs** (HANDOFF §3.7; WI-1129's Deliverable for a combined
sitting): the kit's own pieces on trunk with the launch by hand, one
independent Claude Opus session with the combined preface that names the
bracketed row form, its reply taken verbatim from the session's transcript,
checked (its rows counted as the act reads them, WI-1125) and recorded, and
the acts `compose_act` derives. One session, never fanned out (PROCESS.md
§6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1133-adjudicate-38th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The acts `compose_act` derives are taken, each gated on
      `trace.py --strict`; a row an act leaves owed is listed. A refusal of
      any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
