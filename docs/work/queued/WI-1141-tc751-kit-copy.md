+++
id = "WI-1141"
title = "TC-751 drives the kit copy's precedence over an agent copy and states the brief's content as a closed condition"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1140"]
specref = "docs/reviews/wi-1140-adjudicate-41st-sitting/001-ADJUDICATE-ed8939a.md"
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-09 by the queue drill's coordinator at the close
of the forty-first sitting (WI-1140, an independent Claude Opus session),
which accepted LLR-631 and returned TC-751 alone, the last `Drafted` row of
SR-253's chain. LLR-631's text needs no change. The return's four points
(the specref; its Dispositions draft lists them):

1. **The kit copy's precedence:** a case with the kit's copy present beside
   the scripts and a distinct copy in each of the Claude, generic agents'
   and Gemini skill folders, the brief carrying the kit's copy alone. Every
   distinct-copy case today has the kit's copy absent, so an
   implementation reading the agent folders first passes. (A test drives
   behaviour the code has: the kit's copy is tried first; prove it by the
   one-line breakage that reorders the tried copies.)
2. **The brief's content as a closed condition:** the Expected phrase
   "carries the skill's text verbatim, and with it the rubric, the anchors
   cited by id, the components ranked by what a refactor would gain and the
   spine left unchanged" becomes a condition on the brief's text: the
   skill's text, carried verbatim, gives the rubric's path and anchor ids
   (not the rubric's statements, which the skill does not restate), the
   instruction to rank the components by what a refactor would gain, and
   the rule that leaves the spine unchanged; no run outcome is asserted.
3. **The shared rules:** the Expected checks the brief asks the session to
   follow the skill's shared rules as well as its architecture procedure.
4. **The refusal's copies:** with no readable skill, the refusal names the
   kit's copy and each of the three agent copies (LLR-631: every copy
   tried, the kit's and each agent's).

Each new test or assertion drives behaviour the code already has; each is
proved by a one-line breakage. TC-751's evidence gains the new test.

## Scope answers

- **S1.** One deliverable: TC-751 answered so the next sitting can accept
  it, closing SR-253's chain.
- **S2.** No authority moves.
- **S3.** TC-751's text and its tests; no code. Bounded to supported
  workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`: each point names its change; no code path is
  added.
- **S5.** No new component, interface or row; no row but TC-751 changes.
- **S6.** Needs WI-1140 (the verdict).

## Done-when

- [ ] TC-751's Method and Expected carry the four points, under the three
      row rules; each new test or assertion fails on a one-line breakage,
      quoted; its evidence regenerated.
- [ ] A dry run before the close-out (HANDOFF §9): TC-751 flipped with the
      act's copy in a throwaway clone, `trace.py --strict` clean, quoted.
- [ ] The Deliverable lists the row owed to a sitting (TC-751 as a first
      acceptance); `trace.py --strict` and `check_trajectory.py --strict`
      pass.
