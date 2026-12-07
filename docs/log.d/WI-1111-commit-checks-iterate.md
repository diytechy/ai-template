## 2026-12-06 — WI-1111: the kit ships the iterate commit checks and a landing that runs the full suite once; this repo runs on them

Built on `maint/wi-1111` from the confirmed plan
([plan](../plans/WI-1111/plan.md), D1 to D9), in its four ordered commits
plus the [build record](../plans/WI-1111/record.md) and this close-out.
The spec, with its Deliverable, is
[closed](../archive/work/complete/WI-1111-commit-checks-iterate.md).

- **Deliverables.** The shipped iterate step (`iterate_checks.py`: the lints,
  the tests a change names and the fixed-size canary set; records alone run
  no test; an unmappable change widens to the smoke tier and the canary set;
  a stack with no selector runs its smoke tier and canary set) with the
  canary list, its cap and marker, and `check.py --skip-tests`; the landing
  step (`landing_checks.py`) and its one shared reader (`kitlib/landing.py`):
  the declared landing suite once on the staged tree, an untracked record
  bound to it, the `Landing-Checks:` trailer, the escape log and its running
  count; the merge slot and the hook reading them; this repo on `commit =
  "iterate"` and `landing = "landing"`; the shipped prose, `CLAUDE.md` and the
  queue-drill hand-off; the RESYNC entry.
- **Rows** (Drafted): SR-252 (SN-004, SN-008), LLR-611 to 618, TC-727 to 734,
  IF-329 to 332. Amended: LLR-006 and TC-006 (Accepted, text only: acts owed
  to the sitting), IF-022, IF-037, IF-315 (Drafted).
- **Deviations from the plan** (record §8): the rows land with the code in
  commit 2; the lints run beside the tests; the comparison base stays `HEAD`;
  a widened run is two runs; the shipped landing line carries `{tier}`; the
  canary list is not validated at collection; commits 2 to 4 were rebuilt
  once so each is green alone (IF-331's consumer).
- **Byte deltas on budgeted files.** `CLAUDE.md` 8,052 -> 7,773 (-279, cap
  8,500); `PROCESS_OPTIONS.md` 202,221 -> 202,591 (+370, watched); the
  `byte-budget-guard` skill 4,607 -> 4,655 (+48, cap 5,000), re-stamping both
  rows. <!-- fig: cmd="wc -c CLAUDE.md project-trajectory/PROCESS_OPTIONS.md project-trajectory/skills/byte-budget-guard/SKILL.md" rev=8d964a06f -->
- **Measured** (Done-when 6, a quiet box): iterate 25.8 s and 0 tests for a
  change of records alone, 33.0 s and 37 tests for one script, 58.1 s and 114
  tests for a shared module narrowed by its definition, against the smoke
  checks' 111.8 to 113.7 s and 4,216 tests. <!-- fig: cmd="sh D:/rt1111/scr/measure.sh (run_menu.py iterate, run_menu.py smoke per change)" rev=8d964a06f -->
- **Tests.** At the tip, the whole-tree tests and every module holding a case
  this branch mints or amends: `732 passed, 2 skipped in 387.83s`. <!-- fig: cmd="python -m pytest -q -n 6 (18 modules, record §7)" rev=8d964a06f -->
  The unfiltered suite was not run: this row's own landing runs it, the first
  landing the new step governs.

- **Review round 1: Sol (code) two MAJORs and two MINORs, Sol (registries) the same two MAJORs and one MINOR, Neon low the same MAJOR; fixed in `8fd4819e2`, `bfb072616`, `ca4f7b182`, `54c49973a` and `2437eae1f`.** The declared landing route
  carries the `checks_stage` pin (`{stage}`) or refuses; a run reporting a
  skipped step is refused by the full gate's own reading; a widened run's
  escapes are judged against what it ran; a parametrized canary entry is
  checked against its collected node ids; an unavailable base widens. Record
  §12. Tests: 55 modules `2389 passed, 3 skipped in 2519.52s`; the iterate
  checks over the round `1147 passed, 2 skipped in 299.48s`. <!-- fig: cmd="python -m pytest -q -n 6 (55 modules, record §12); run_menu.py iterate --base fb45ffd61" rev=2437eae1f -->
- **Review round 2:** Neon low APPROVE; Sol one MINOR (command whitespace), fixed in the commit that records this line ("WI-1111: review round 2: the landing step changes only the stage placeholder of a suite's line"): the placeholder alone is replaced, every other byte of the declared line reaches the shell as written, and a quoted argument holding repeated spaces is driven unpinned and pinned (red on the code before); LLR-615 and TC-731 say so. `tests/test_landing_checks.py`: `38 passed in 48.65s`; `trace.py --strict` and `check_trajectory.py --strict` clean.
- **Review round 3** (narrow, over `20e7db672..b18693e43`): Sol and Neon
  low APPROVE, no findings.

Deferred open items: none — every call the build met was the plan's or the
coordinator's (D1 to D9, and review round 1's rulings, all fixed).
