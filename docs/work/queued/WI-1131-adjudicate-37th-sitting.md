+++
id = "WI-1131"
title = "adjudicate: the thirty-seventh sitting, SR-253 and the rows WI-1130 answered, closing F-10's chain"
workstream = "process"
specref = "docs/archive/work/complete/WI-1130-sr253-returned-rows.md"
sr_refs = ["SR-253"]
needs = ["WI-1130"]
buildtier = "medium"
safety_class = "adjudication"
brief = "first-acceptance"
adjudicates = ["SR-253", "LLR-628", "LLR-631", "LLR-633", "LLR-634", "TC-749", "TC-751", "TC-753", "TC-754"]
priority = 8
+++

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7). **The
adjudicator is an independent Claude Opus session**, by the operator's
ruling of 2026-12-08 ("adjudication should run on an independent opus
session"), which replaces the Gemini Neon route of HANDOFF §3.6's first
question: a fresh session that wrote none of these rows, handed only the
composed brief behind the single-kind preface.

**Scope:** the nine rows the thirty-sixth sitting (WI-1129) returned, as
WI-1130 (the specref) answered them, all first acceptances: SR-253 (one
protected set, the pool refusal aligned, `SECURITY`), LLR-628 (the
section's fourth leave-out clause), LLR-631 (the excerpt bound of 20,000
characters), LLR-633 (the protected set named, `INTEGRITY-RECOVERABILITY`),
LLR-634 (the skill's protected set), and TC-749, TC-751, TC-753 and TC-754
(the missing cases driven). LLR-627, LLR-629, LLR-630, LLR-632, TC-747,
TC-748, TC-750 and TC-752 were accepted by WI-1129 and wait on SR-253,
their text unchanged since (WI-1130's Deliverable); they are not judged
again.

No amendment is owed: no accepted spine row differs from its recorded copy.
The off-spine rows stay owed; the brief shows none. **Dry run before
filing** (HANDOFF §9): WI-1130's builder flipped all seventeen rows of
SR-253's chain with the act's copy in a throwaway clone: `trace.py
--strict` exit 0 (WI-1130's Deliverable); and the coordinator's, after
the landing and LLR-633's review fix, in a throwaway clone of trunk at
`d4f1b59c7` (all seventeen flipped, the act's copy written, nothing left
owed): `trace.py --strict` exit 0, no finding; discarded.

**The act.** The accepted rows of this verdict, parent first (SR-253, then
its design rows, then its cases), and with them, once SR-253 is accepted,
the eight flips WI-1129's verdict accepted, their text unchanged since that
verdict; gated on `trace.py --strict`.

**How it runs** (HANDOFF §3.7; WI-1123's Deliverable for a single-kind
sitting): the kit's own pieces on trunk with the launch by hand, one
independent Claude Opus session with the single-kind preface that names the
bracketed row form, its reply kept verbatim, checked (its rows counted as
the act reads them, WI-1125) and recorded, and the act `compose_act`
derives. One session, never fanned out (PROCESS.md §6).

## Done-when

- [ ] The verdict is recorded beside its binding under
      `docs/reviews/wi-1131-adjudicate-37th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The act `compose_act` derives is taken, with the eight waiting flips,
      gated on `trace.py --strict`.
- [ ] Each RETURN is listed in the Deliverable with its finding, and its
      follow-up is filed or named.
