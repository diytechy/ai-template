+++
id = "WI-1136"
title = "The dual-plan round pages on an unreadable design, test-case or component registry and leaves no empty round directory"
workstream = "process"
sr_refs = ["SR-155"]
needs = []
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "none"
+++

## Context

Found by WI-1134's builder on 2026-12-08 (its build record), confirmed by
the coordinator by reading the code. When the design, test-case or
component registry cannot be read, the dual-plan round composes its
component-context block as one line (F-9's gatherer catches the read), then
allocates its round directory: the allocation creates
`docs/plans/DP-NNN-<wi>/` and then raises the identifier watermark, which
reads every registry; the carrier's refusal there is an exit the round does
not catch. So the round neither pages nor composes its brief: the exit
escapes the round, and an empty round directory is left in the tree (an id
handed out with no record of it, which the next allocation skips).

An unreadable requirement or interface registry already pages earlier
("the planning context is unusable: ..."), before any allocation; the other
three registries reach the allocation first.

**The fix, settled from the code at filing:** (1) the allocation removes
the directory it just created when raising the watermark fails, then
re-raises, so no empty round directory is left and the mark does not move;
(2) the round catches the carrier's refusal around the allocation as it does
around its surface read, and pages with the same reason form ("the
planning context is unusable: <the cause naming the registry>"). Red first:
a test of each of the three registries unreadable at the round, asserting a
PAGE naming the registry, no round directory, the watermark unchanged, and
no planner brief composed.

The rows: find the row that states the dual-plan round's page reasons (the
round under SR-155; the docstring's `Implements:` lines name it) and add the
unreadable-registry page to it, with its case; WI-1134's LLR-639 says only
that the round stops before its brief is composed and leaves how it stops to
the round's rows.

## Scope answers

- **S1.** One deliverable: the round pages cleanly on any unreadable
  registry it reads.
- **S2.** No authority moves.
- **S3.** The round directory's allocation, the round's catch, the row that
  states the round's page reasons and its case, the tests.
- **S4.** `planmode = "none"`: the fix and its two parts are settled above
  from the code; one cheap test per registry specifies it.
- **S5.** No new component or interface; a state no longer reachable (an
  empty round directory with no stage artifact).
- **S6.** No need: the code is on trunk. Independent of WI-1134 (different
  rows); if both are open at once, land either first.

## Done-when

- [ ] An unreadable design, test-case or component registry at the
      dual-plan round pages with the registry named, leaves no round
      directory and leaves the watermark unchanged, each case red first and
      then proved by a one-line breakage, quoted.
- [ ] The row stating the round's page reasons names the unreadable
      registry, under the three row rules, with its case.
- [ ] `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists the rows owed to a sitting.
