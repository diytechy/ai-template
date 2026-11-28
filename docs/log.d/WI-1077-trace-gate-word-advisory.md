## 2026-11-28 — WI-1077: the traceability check labels a finding advisory on a run whose flags do not gate its class

Built on `maint/wi-1077` (cut from `refactor_again` at `8c534943e`) under the
plan `docs/plans/WI-1077/plan.md`, which the coordinator approved on
2026-11-28 before any build: D1 to D11 confirmed, with rulings on D2 (the
`--strict-integrity` change for two classes is in scope and stated plainly),
D3 (the repeated integrity line stays, recorded as found, not fixed) and D10
(the size-ratchet bump carries its reason). The spec's Deliverable holds the
per-item record, the red-first lines and the acts owed.

- **What changed.** The traceability check printed its requirement form,
  spine stand-alone and acceptance record findings as `FINDING (<class>)` on
  every run: eleven of the 24 runs the census drives showed the gate word at
  exit 0, among them the `--strict-integrity` run the pre-commit hook makes,
  for the first two classes. Each now carries the gate word only under a flag
  that gates it (`--strict` for all three, `--strict-integrity` for the
  acceptance record too) and `WARNING (advisory)` otherwise, the message
  unchanged. No exit code moved and `--strict` output is byte-identical. The
  three loops left `render_console` for one sibling printer.
- **The census.** The shared failure label widened to `FAIL`, `ERROR` or
  `FINDING`; the traceability check's advisory case plants one finding of
  each class (its strict run now exits 1); a driven class-by-flag matrix, its
  in-process pin and a mirror holding the classes to LLR-516 were added.
- **Rows.** `Drafted`, amended in text, each owed a first acceptance:
  LLR-516 (`detail`) and TC-613 (`method`, `expected`). No `Accepted` row
  amended; no id minted.
- **Deviations from the plan:** `trace.py` 3,861 -> 3,869 source lines (the
  plan's prototype measured 3,865; the formatter wraps the printer's first
  tuple row); the absent-input case reads its argument sets from the new
  `TRACE_RUNS`.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first `6 failed, 38 passed in 12.02s` (today's `FINDING`
  lines on exit-0 runs, and the row read); after the printer `1 failed, 43
  passed in 20.14s`; after the rows `44 passed in 18.90s`; the plan's 68
  modules (the importers of `trace`, its output readers, the census and the
  ratchets) `2410 passed, 2 skipped, 17 warnings in 3181.00s (0:53:01)`;
  `trace.py --strict` and `check_trajectory.py --strict` clean;
  `check_complexity.py --mode enforce` unchanged from its baseline (with
  `render_console` re-stamped down, 27 -> 24). `run_menu.py smoke` exit 0, the smoke tier `4022 passed, 3 skipped, 17 warnings in 137.38s (0:02:17)` (4,025 collected of 4,060; CPU 694.9 s over 540, reported only). The unfiltered suite is the coordinator's, before the merge.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1077/pt/red|green tests/test_checker_census.py tests/test_checker_census_driven.py; python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1077/pt/set68 <the 68 modules>; python project-trajectory/scripts/run_menu.py smoke" rev="834a6aa33 plus the uncommitted census edits (red), 5441618d7's tree (after, modules) and the close-out tree (smoke), 2026-11-28" -->
- **Found, not fixed** (the coordinator notes it): under its gating flags an
  acceptance-record finding prints twice, as `FINDING (acceptance record)`
  and again as `FINDING (integrity)`, since it joins the integrity class.
- Review round 1: Sol and Hydrogen APPROVE, findings=0.
- Deferred open items: none — the operator owes no decision from this row;
  the two amended rows go to the next sitting as owed acts.
