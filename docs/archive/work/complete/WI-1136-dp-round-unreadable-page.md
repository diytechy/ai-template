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

## Deliverable

Built on the maintenance branch `maint/wi-1136`, cut at `94db2e10b`, from
this spec alone (`planmode = "none"`), test-first, with the commit hooks on.
No id was minted, no status moved, no snapshot was taken, and there is no
decisions record. The [build record](../../../plans/WI-1136/record.md) holds
the red-first failures, the fix, the breakage runs, the rows' before and
after text and the tests run.

- `5930b9cf3`: the red-first tests, the fix, the rows, TC-076's evidence
  regenerated, the RESYNC entry and the regenerated views.
- The commit after it: the build record and this close-out.

**Done-when 1: the page.** One test of the round's in-process module, three
cases (`[design]`, `[test-case]`, `[component]`), each with the requirement
and interface registries readable and the registry under test malformed:
outcome `PAGE`, the reason "the planning context is unusable: " followed by
the carrier's refusal naming the registry's path, no planner brief composed
and no session launched, nothing under `docs/plans/`, the watermark's bytes
unchanged. Red first on the old code, the carrier's refusal escaping the
round (`3 failed, 15 deselected in 2.04s`, each
`SystemExit: spine_carrier: ...<registry>.toml does not parse as TOML`), an
empty `DP-001-wi-9` left in each case's tree. The fix as settled: the
allocation removes the directory it just created when raising the watermark
fails, then re-raises, so the mark does not move; the round catches the
carrier's refusal around the allocation as it does around its surface read
and pages with the same reason form. Each case then proved by two one-line
breakages, each red and restored with `git status` clean: the allocation's
removal (`round_dir.rmdir()` to `pass`: the round directory left) and the
round's catch (`except SystemExit` to `except KeyError`: the refusal
escapes). The allocation's refusal on an absent or malformed watermark is
kept; that refusal is not the carrier's, so the round's new catch does not
take it and it escapes the round as before (outside S3's bound; the build
record, section 3). The new `except` arm took the round's C901 score past its
baseline of 30, so the round's budget read moved to a helper (behaviour
unchanged) and the score is 30 again; the round's cognitive row was
re-stamped down, 90 to 89.

**Done-when 2: the rows.** LLR-076's detail gains "An unreadable design,
test-case or component registry pages with a reason naming that registry
before any planner brief is composed, leaving no round directory and the
identifier watermark unchanged." TC-076's method gains "and run the round
once with each of the design, test-case and component registries unreadable
while the requirement and interface registries read", its expected "each
unreadable design, test-case or component registry pages with a reason naming
that registry, composing no planner brief and leaving no round directory and
the identifier watermark unchanged", and its evidence the new test
(regenerated from the tags). Every clause each row stated is kept; no code
name in either row's prose; each new clause asserted by each case; neither
exceeds SR-155 (the page comes before any evidence exists). Text only: both
stay `Accepted`.

**Done-when 3: the checks.** `trace.py --root . --strict` exit 0
(`Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ...`);
`check_trajectory.py --root . --strict` exit 0 (`check_trajectory: clean
(1133 work item(s), 1012 done (89%), 37 cancelled, graph acyclic).`), after
the move.

**Rows owed to an amendment sitting:** LLR-076 and TC-076 (accepted rows,
amended in text).

**Tests:** the new cases `3 passed in 0.38s`. Before commit 1:
`run_menu.py iterate` `493 passed in 254.55s (0:04:14)` (its one red, the
queued spec's own empty specref, cleared by the move); the 62 modules
importing the round's two scripts, holding TC-076's tests, naming the
unmapped test-case registry, and the whole-tree modules `1 failed, 2626
passed, 1 skipped, 7 warnings in 6054.82s (1:40:54)` (the C901 ratchet,
then answered by the helper); after the helper, the round's importers,
TC-076's modules and the whole-tree modules `314 passed, 1 skipped in
36.77s`. Before the close-out commit: `iterate: passed in 22.2s wall.`
(records only, no test), and the modules importing either script, TC-076's
modules and the whole-tree modules `468 passed, 1 skipped in 45.25s`.

**Deviations from spec:** the round's budget read moved to a helper so the
C901 ratchet holds (behaviour unchanged). **RESYNC:** one entry, the two
scripts to overwrite.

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

- **S1.** One deliverable: the round pages cleanly when any registry it
  reads cannot be read. (Amended on the branch by the coordinator's ruling
  on review round 1's finding; it read "when the design, test-case or
  component registry cannot be read", the requirement and interface
  registries keeping their existing page at the round's surface read.)
- **S2.** No authority moves.
- **S3.** Coverage, closed: the carrier's refusal on any registry the round
  reads before its brief: the requirement and interface registries at its
  surface read, and the design, test-case, component, needs, open-items,
  frame and assumptions registries when its directory allocation raises the
  identifier watermark, each in turn. The watermark reader's own refusal (an
  absent or malformed mark) stays outside, as ruled. Bounded to supported
  workflows and kit routes (PROCESS.md §6): a hand-edited watermark or round
  directory, and two allocations at once, are outside it. The edit surface:
  the allocation, the round's catch, LLR-076, TC-076 and their tests.
  (Amended on the branch by the same ruling; it covered the design,
  test-case and component registries alone.)
- **S4.** `planmode = "none"`: the fix and its two parts are settled above
  from the code; one cheap test per registry specifies it.
- **S5.** No new component or interface. The round's page output gains an
  input (the allocation's registry reads), and a state is no longer
  reachable (an empty round directory with no stage artifact). LLR-076 and
  TC-076 are re-cut (text), as named above; no other row.
- **S6.** No need: the code is on trunk. Independent of WI-1134 (different
  rows); if both are open at once, land either first.

## Done-when

- [x] An unreadable design, test-case or component registry at the
      dual-plan round pages with the reason "the planning context is
      unusable: " and the cause naming the registry, composes no planner
      brief, leaves no round directory and leaves the watermark unchanged,
      each case red first and then proved by a one-line breakage, quoted.
- [x] LLR-076 states the unreadable-registry page and TC-076 its three
      cases, under the three row rules (text only; both stay `Accepted`,
      owed to an amendment sitting).
- [x] `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists the rows owed to a sitting.
