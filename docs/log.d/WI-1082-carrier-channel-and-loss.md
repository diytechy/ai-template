## 2026-11-28 — WI-1082: the carrier migration keeps a row's own channel beside retired cells, and a converting run that finds a loss writes nothing

Built on `maint/wi-1082` (cut from `refactor_again` at `11b29c30f`) under the
plan `docs/plans/WI-1082/plan.md`. The coordinator approved revision 1 on
2026-11-28 before any build: D1 to D6 and D8 to D13 confirmed, and D7 ruled
the alternative (TC-159 states only the corruption classes its tests drive).
Revision 2 records the rulings. The spec's Deliverable holds the per-item
record, the red-first lines, the breakage runs and the acts owed.

- **The channel fix.** The interface-shape migration rewrote a row carrying
  a channel beside retired cells as a row with no channel. It seeded a second
  channel, the re-read refused the duplicate key, and one such row stopped
  every other row's migration, check mode included. Such a row now keeps its
  own channel and gains no seeded one. Its retired cells go, its owner is
  derived as for a row with no channel, and the report names the channel it
  kept. The two existing kinds are rewritten byte for byte as before.
- **The write order.** A writing run of the default converting mode wrote
  each registry as it went, so a run that found a loss exited 1 with every
  converted file on disk, the lossy one included. It now converts and
  compares every registry, spine and off-spine, first, and writes none when
  any finding is raised. The output, the findings and the exit code are
  unchanged, and a clean run writes the same files, order and bytes.
- **Rows.** Each is `Accepted`, amended in text, and owes re-acceptance:
  LLR-531 (`detail`), TC-629 (`method`, `expected`), LLR-165 (`detail`,
  `rationale`) and TC-159 (`method`, `expected`, a MEANING change: the
  corruption list narrowed to the driven classes, the live-spine round trip
  moved to a tree holding every tier, the SR-147 pointer restated). No id
  minted. IF-103's contract body gains the write-order sentence. There is a
  RESYNC entry anchored `[since 11b29c30f]`.
- **Deviations from the plan:** the write sits in a sibling function, since
  the cognitive-complexity ratchet refused `convert` at 25 over 21 (it stays
  at 21); TC-159 follows revision 2.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first, `1 failed in 0.50s` (the mixed registry,
  `TOMLDecodeError: Cannot overwrite a value`), then `2 failed, 1 passed, 38
  deselected in 4.26s` (the lossy write, the clean-run guard passing). After
  the fixes, the module ran `39 passed in 8.45s` and then `41 passed in
  14.43s`. Four breakage runs each gave `1 failed`, `3 passed in 0.64s`
  restored. The importer, tagged and ratchet modules: `555 passed, 1 skipped in 986.27s (0:16:26)` (`-n 6`).
  `trace.py --strict` exit 0 (`Traceability: SN=31 SR=141 LLR=376 TC=453 orphans=0 integrity=0 ... interfaces=239 interface-findings=0 ...`); `check_trajectory.py --strict` exit 0 (`check_trajectory: clean (1081 work item(s), 952 done (88%), 37 cancelled, graph acyclic).`).
  `run_menu.py smoke`: exit 0, the smoke tier `4053 passed, 3 skipped, 17 warnings in 184.65s (0:03:04)` (4,056 collected of `max-tests = 4060`, no re-stamp; CPU 820.4 s over cpu-seconds 540 and wall 185.6 s, reported only, on a box shared with sibling builds). The unfiltered suite is the coordinator's,
  before the merge.

<!-- fig: cmd="python -m pytest -q -p no:randomly --basetemp D:/rt1082/pt tests/test_migrate_carrier.py (red and green); python -m pytest -q -n 6 -p no:randomly --basetemp D:/rt1082/pt-mods <the 17 modules>; python project-trajectory/scripts/run_menu.py smoke" rev="11b29c30f plus the uncommitted tests (red), d6e7d0383's tree (modules) and the close-out tree (smoke), 2026-11-28" -->
- **Found, not fixed:** F1, a spine cell past its header dropped in silence,
  and F2, a re-typed value compared clean. The coordinator files both as one
  row on trunk. F3, an earlier-shape row with a provider and no owner losing
  its provider, is recorded only, outside the coverage bound.
- **Review round 1** (`11b29c30f..465ae411f`): Hydrogen APPROVE,
  findings=0. Sol CHANGES-REQUESTED, one MAJOR, adopted as worded: the
  RESYNC entry's lossy-write recovery backed up only the registries the
  LOSSY lines named, yet the converting rerun rewrites every registry whose
  legacy source exists, so later edits in a clean one could be overwritten
  unreconciled. The coordinator ruled that the recovery keeps and reconciles
  every `.toml` the rerun will rewrite. Fixed in `2bcc840da`: steps 1 to 5
  list those files from a `--check` run's `<source> -> <file>` lines, move
  each aside, rerun clean, and diff each against its kept copy. Nothing
  else changed. `check_resync` OK; the pack-reading modules `96 passed in
  56.84s`.
- **Review round 2** (narrow, over the fix): Sol and Hydrogen APPROVE,
  findings=0.
- Deferred open items: none — the operator owes no decision from this row;
  the four amended rows go to the next sitting as owed acts.
