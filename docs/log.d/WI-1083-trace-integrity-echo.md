## 2026-11-29 — WI-1083: a gated acceptance-record finding prints once, under its own class

Built on `maint/wi-1083` (cut from `refactor_again` at `b912c3250`) under the
plan `docs/plans/WI-1083/plan.md`, which the coordinator approved on
2026-11-28 before any build: D1 to D8 confirmed as proposed, no row amended
(D4), the size ratchet re-stamped with its measured figure and reason (D7).
The spec's Deliverable holds the per-item record, the red-first lines and the
acts owed.

- **What changed.** On a run carrying `--strict`, `--strict-integrity` or
  both, the traceability check printed each acceptance-record finding twice,
  as `FINDING (acceptance record)` and again as `FINDING (integrity)`, since
  the record's findings join the integrity class. The gating printer now
  prints the integrity class less the record's findings, which keep their
  one line under their own label; the integrity class still counts them, so
  the summary's counters, the exit code, what each flag gates and the report
  did not move. The integrity cut's `+N more` line now counts only what the
  run left unprinted. Runs with neither flag are unchanged. No other class
  printed twice.
- **The tests.** The census's label reader returns one label per line, and
  each promoted class has one gated label (the echo no longer held as
  expected output); two new tests in `tests/test_trace.py` (TC-001): the
  record once beside an ordinary integrity finding under `--strict-integrity`,
  `--strict` and both, and the integrity cut's count. Smoke membership
  unchanged.
- **Rows.** None amended, none minted: LLR-516's "carries one" and LLR-001's
  console sentence already state the obligation. No act owed.
- **Deviations from the plan:** none.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first `6 failed, 43 passed in 22.72s` (the census pin and
  matrix, the once-only test under each of its three argument sets, the cut
  test); after the printer `49 passed in 25.63s`; the plan's 71 modules (the
  importers of `trace`, its output readers, the census and the ratchets)
  `2492 passed, 2 skipped, 16 warnings in 4051.49s (1:07:31)`; `trace.py
  --strict` and `check_trajectory.py --strict` clean; `check_complexity.py
  --mode enforce` unchanged from its baseline. `run_menu.py smoke` exit 0,
  the smoke tier `4067 passed, 3 skipped, 16 warnings in 127.08s (0:02:07)`
  (4,070 of `max-tests = 4235`; CPU 681.5 s over 540, reported only). The
  unfiltered suite is the coordinator's, before the merge.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1083/pt/red|green <the two census modules and the two new tests>; python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1083/pt/set71 <the 71 modules>; python project-trajectory/scripts/run_menu.py smoke" rev="b3d09366b plus the uncommitted test edits (red) and ff0fa3dcb's tree (after, modules), 2026-11-28 to 2026-11-29; the close-out tree (smoke), 2026-11-29" -->
- Deferred open items: none — the operator owes no decision from this row,
  and no act is owed.
- **Review round 1:** Sol and Hydrogen APPROVE, findings=0.
