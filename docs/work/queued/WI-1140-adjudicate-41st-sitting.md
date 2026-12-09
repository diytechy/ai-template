+++
id = "WI-1140"
title = "adjudicate: the forty-first sitting: LLR-631 and TC-751; LLR-633, TC-753, LLR-076 and TC-076 amended"
workstream = "process"
specref = "docs/archive/work/complete/WI-1137-llr631-session-outcome.md"
sr_refs = ["SR-253", "SR-155"]
needs = ["WI-1137", "WI-1136"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:LLR-633", "amendment:TC-753", "amendment:LLR-076", "amendment:TC-076", "first-acceptance:LLR-631", "first-acceptance:TC-751"]
priority = 6
+++

## Context

Filed on trunk on 2026-12-09 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7) on an independent
Claude Opus session, by the operator's ruling of 2026-12-08 ("adjudication
should run on an independent opus session"): a fresh session that wrote
none of these rows, handed only the composed brief behind the combined
preface.

**Scope:** every spine row WI-1137 (the specref) and WI-1136
(`docs/archive/work/complete/WI-1136-dp-round-unreadable-page.md`) owe.
- **Amendments (4):** LLR-633 (the shared guard: a critique session that
  does not complete, it exits nonzero, times out, reports an error or
  returns no answer, is refused with exit 1 and nothing filed) and TC-753
  (the four outcomes), from WI-1137; LLR-076 (the dual-plan runner: a
  registry the round reads that cannot be read makes it page, naming the
  registry, with no round directory left and the watermark unchanged) and
  TC-076 (each such registry in turn), from WI-1136.
- **First acceptances (2):** LLR-631 (the architecture judgement's brief:
  it cites the shared guard for a session that does not complete, and
  states the skill copy order) and TC-751 (accepted by WI-1131, its text
  now changed: the copy order and its fallback). They close SR-253's chain.

The off-spine rows stay owed; the brief shows none. **Dry run before
filing** (HANDOFF §9): the builders', and the coordinator's in a throwaway
clone of trunk after both landings (LLR-631 and TC-751 flipped with the
act's copy, LLR-633, TC-753, LLR-076 and TC-076 re-accepted) at
`a37db7455`: `trace.py --strict` exit 0, no finding (TC-071 left owed to
WI-1139); discarded.

**The act.** The re-acceptances first, then the first acceptances' flips,
parent first, each gated on `trace.py --strict`.

**How it runs** (HANDOFF §3.7; WI-1138's Deliverable): the kit's own
pieces on trunk with the launch by hand, one independent Claude Opus session
with the combined preface, its reply taken verbatim from the session's
transcript, checked (its rows counted as the act reads them) and recorded,
and the acts `compose_act` derives. One session, never fanned out
(PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1140-adjudicate-41st-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The acts `compose_act` derives are taken, each gated on
      `trace.py --strict`; a row an act leaves owed is listed. A refusal of
      any other kind goes to the operator.
- [ ] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
