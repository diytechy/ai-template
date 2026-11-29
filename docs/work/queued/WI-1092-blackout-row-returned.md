+++
id = "WI-1092"
title = "LLR-564 states the window check's exit outside a window, and TC-665 drives the denial reasons and a subagent's call"
workstream = "verification"
specref = "docs/reviews/wi-1091-adjudicate-fourteenth-sitting/001-ADJUDICATE-e7b262c.md"
sr_refs = ["SR-237"]
needs = ["WI-1091"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Context

Filed on trunk on 2026-11-29 by the queue drill's coordinator, from the
fourteenth sitting's RETURN of LLR-564 and TC-665 (WI-1091; its verdict is
the specref, and its `## Dispositions` draft is carried here; the sitting
ran on trunk, so the coordinator files its follow-up rather than leaving a
draft block for intake).

LLR-564 (`Drafted`, WI-1088) is the blackout pause carved out of LLR-300:
during an armed blackout window, at any context-guard dial, the main
session's model launches are denied with a reason, a subagent's call never
is, shell lines are read quote-aware, the window check exits nonzero
inside a window, and the close-down instruction is injected at every
session start and every twentieth monitored event per session per window.
TC-665 (`Drafted`) is its test case. The sitting returned both:

- **LLR-564's window check is half-closed.** It states only that the check
  exits nonzero inside an armed window, so an implementation that always
  exits nonzero satisfies the text. The code exits 0 outside a window, and
  the existing window-check test already asserts both exits.
- **TC-665 under-verifies and over-reaches.** Its method and expected do
  not assert LLR-564's denial reasons (naming the window's end, and for an
  unreadable line that the line cannot be read), do not drive a subagent's
  call, and check the window check only inside a window; and they carry
  claim-refusal and drain-latch-replacement clauses that belong to LLR-300.
- **TC-339 duplicates the moved obligations.** TC-339 (`Accepted`) still
  states the blackout hook denials, the quote-aware reading and the
  close-down cadence beside LLR-300 and SR-237, with evidence overlapping
  TC-665's, although those obligations now live in LLR-564.

**Choices settled at filing.**
1. LLR-564's text gains the window check's exit outside a window (zero)
   beside the nonzero exit inside one. The window-end timezone is stated
   only if the code enforces one rule for it; otherwise the text stays
   silent on it. No code change is expected.
2. TC-665's method and expected assert the denial reasons (the window's
   end; an unreadable line's cause), drive a subagent's call and assert it
   is never denied, and assert the window check's exit on both sides of a
   window. Its claim-refusal and drain-latch-replacement clauses, and their
   tags, leave it (LLR-300's test cases already state them; if one does
   not, it moves to the LLR-300 case that should).
3. TC-339 is narrowed to what LLR-300 and SR-237 state about claims during
   a blackout (the claim refusal on both routes, with the guard off); its
   hook-denial, shell-reading and close-down clauses and their evidence
   move to TC-665. TC-339 is `Accepted`, so its narrowing is a text
   amendment owed to the next sitting; it keeps every clause still driven
   by a test it names.
4. Each test TC-665 then names drives a clause it states, and each clause
   it states is driven by one of them, red first against a one-line
   breakage for any assertion new to a test.

`planmode` is `none`: the change is two test cases' text, one design row's
text and test tags, over behaviour the code already has.

Critiqued 2026-11-29 (Sol and Hydrogen, both APPROVE with no finding;
`docs/reviews/2026-11-29-scope-critiques/WI-1092.md`).

## Done-when

- [ ] LLR-564 states the window check's exit inside and outside an armed
      window; LLR-564 states nothing SR-237 does not, and names no code.
- [ ] TC-665 asserts LLR-564's denial reasons, a subagent's call never
      denied, and the window check's exit on both sides of a window, and
      carries no clause LLR-300 owns; every clause is driven by a test it
      names, each new assertion shown red against a one-line breakage.
- [ ] TC-339 states only what LLR-300 and SR-237 state about claims during
      a blackout, every remaining clause driven by a test it names; the
      moved clauses and evidence are TC-665's.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists the acts owed: LLR-564 and TC-665 for a first
      acceptance, TC-339's amendment.
