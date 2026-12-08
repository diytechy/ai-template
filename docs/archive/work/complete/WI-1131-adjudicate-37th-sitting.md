+++
id = "WI-1131"
title = "adjudicate: the thirty-seventh sitting, SR-253 and the rows WI-1130 answered, closing F-10's chain"
workstream = "process"
specref = ""
sr_refs = ["SR-253"]
needs = ["WI-1130"]
buildtier = "medium"
safety_class = "adjudication"
brief = "first-acceptance"
adjudicates = ["SR-253", "LLR-628", "LLR-631", "LLR-633", "LLR-634", "TC-749", "TC-751", "TC-753", "TC-754"]
priority = 8
+++

## Deliverable

Run on trunk by the queue drill's coordinator on 2026-12-08. The
thirty-seventh adjudication sitting (a first-acceptance brief, single kind)
judged the nine rows WI-1130 answered, on an independent Claude Opus session
(the operator's route from 2026-12-08: one fresh session that wrote none of
the rows, its only tool calls two reads of the bundle; about 9 minutes, a
72K-character bundle composed at `bc3472846`). Before filing, all seventeen
rows of SR-253's chain were flipped with the act's copy in a throwaway clone
of trunk at `d4f1b59c7`: `trace.py --strict` exit 0; discarded. Its verdict
(`docs/reviews/wi-1131-adjudicate-37th-sitting/001-ADJUDICATE-bc34728.md`,
`696fbd2a7`) passed the verdict check (its rows counted as the act reads
them) and was recorded (`0d6cae712`).

**Outcome: RETURN rows=9.** Accepted: LLR-633, LLR-634, TC-749, TC-751 and
TC-754. Returned:
- **SR-253:** its requirement says the critique session "writes nothing" to
  the protected set, while its own criteria, LLR-633 and TC-753 deliver a
  refusal after the fact (a session can change those files and is then
  refused with nothing filed), and intake's filing writes the open-items
  registry, so the clause is false whichever noun "which" takes; its
  rationale repeats the claim ("a critic unable to edit what it judges");
  and "each running an independent critique session" reads as one session
  a part where the perspectives part runs one a batch of needs.
- **LLR-628:** "each import that resolves to no one module" leaves the
  import domain open (a standard-library or third-party import read
  literally), and the row's rendered summary rows, component-level edges and
  cycles are checked by no TC-748 expectation.
- **LLR-631:** its filing clause states without condition what LLR-633
  owns and conditions; its rationale repeats the prevention claim; TC-751
  expects the no-skill refusal to name the copies tried, which the row does
  not state.
- **TC-753:** for the unreadable file, the malformed line, the unknown route
  and the named entry the pool lacks it says only "each refuse", never the
  exit 2, the named cause and no session.

Hats: CONSISTENCY and MAINTAINER findings carried by the returns above;
INTEGRITY-RECOVERABILITY ready on LLR-633; noted, not returned: the module
grid's size at the largest components (UX-ENGINEER) and the skill read
lexically by TC-754 (TEST-ENGINEER).

**No act.** `compose_act` derives none at HEAD: every flip this verdict
accepts waits on SR-253, which is returned (and TC-749, TC-751 and TC-754
also on LLR-629, LLR-631 and LLR-634 still `Drafted`). The eight rows
WI-1129 accepted (LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748,
TC-750, TC-752) and the five this verdict accepted wait on SR-253, their
text unchanged.

**Follow-up:** WI-1132 answers the four returns (and TC-748's rendering
expectations, which LLR-628's return asks of it), filed in this commit.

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

- [x] The verdict is recorded beside its binding under
      `docs/reviews/wi-1131-adjudicate-37th-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [x] The act `compose_act` derives is taken, with the eight waiting flips,
      gated on `trace.py --strict`.
- [x] Each RETURN is listed in the Deliverable with its finding, and its
      follow-up is filed or named.
