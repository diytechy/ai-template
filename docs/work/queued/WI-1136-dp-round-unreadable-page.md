+++
id = "WI-1136"
title = "The dual-plan round pages on an unreadable design, test-case or component registry and leaves no empty round directory"
workstream = "process"
sr_refs = ["SR-155"]
needs = []
specref = "docs/plans/2026-11-21-queue-drill/HANDOFF.md"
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

**The rows, named at critique:** LLR-076 (accepted, the fresh-session
dual-plan runner, SR-155), whose detail lists the round's honest pages
("position bias, a missing rubric or no available route pages honestly
rather than selecting"), gains the unreadable-registry page: an unreadable
design, test-case or component registry pages, naming the registry, with no
round directory left and the identifier watermark unchanged. TC-076 (its
case, accepted) gains the three cases. Both are amendments of accepted rows
(text only), owed to an amendment sitting. WI-1134's LLR-639 says only that
the round stops before its brief is composed and leaves how it stops to the
round's rows, which is LLR-076.

## Scope answers

- **S1.** One deliverable: the round pages cleanly when the design,
  test-case or component registry cannot be read. The requirement and
  interface registries keep their existing page at the round's surface
  read, unchanged.
- **S2.** No authority moves.
- **S3.** Coverage, closed: the carrier's refusal on reading the design,
  test-case or component registry while the round's directory allocation
  raises the identifier watermark, for each of the three; the requirement
  and interface registries' refusal is already caught at the surface read.
  Bounded to supported workflows and kit routes (PROCESS.md §6): a
  hand-edited watermark or round directory, and two allocations at once,
  are outside it. The edit surface: the allocation, the round's catch,
  LLR-076, TC-076 and their tests.
- **S4.** `planmode = "none"`: the fix and its two parts are settled above
  from the code; one cheap test per registry specifies it.
- **S5.** No new component or interface. The round's page output gains an
  input (the allocation's registry reads), and a state is no longer
  reachable (an empty round directory with no stage artifact). LLR-076 and
  TC-076 are re-cut (text), as named above; no other row.
- **S6.** No need: the code is on trunk. Independent of WI-1134 (different
  rows); if both are open at once, land either first.

## Done-when

- [ ] An unreadable design, test-case or component registry at the
      dual-plan round pages with the reason "the planning context is
      unusable: " and the cause naming the registry, composes no planner
      brief, leaves no round directory and leaves the watermark unchanged,
      each case red first and then proved by a one-line breakage, quoted.
- [ ] LLR-076 states the unreadable-registry page and TC-076 its three
      cases, under the three row rules (text only; both stay `Accepted`,
      owed to an amendment sitting).
- [ ] `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists the rows owed to a sitting.
