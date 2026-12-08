## 2026-12-07 — WI-1113: this repo's tests opt in to the smoke tier by mark, as the template's do, and the smoke budget's bookkeeping retires

Built on `maint/wi-1113` from the confirmed plan
([plan](../plans/WI-1113/plan.md), D1 to D8), in its four ordered commits
plus the [build record](../plans/WI-1113/record.md). The spec, with its
Deliverable, is
[closed](../archive/work/complete/WI-1113-repo-tiers-opt-in.md).

- **Deliverables.** Opt-in tiering: a test runs in the smoke tier only when
  its module carries the module-level smoke mark; an unmarked test runs in the
  full tier. The marking rule (D1) is stated beside the marker in the root
  `pytest.ini` and was applied from the live registry by a script: 89 marked
  modules, 33 cited heavy modules left unmarked. `tests/conftest.py` reads a
  module's mark statically; `SLOW_MODULES` and the tier hook are gone; the
  successor partition guard is `tests/test_smoke_tier.py`. The shipped tier
  rule's non-smoke token is `full` (D4-A, a departure from S5), with its
  RESYNC entry. Retired: `scripts/check_smoke_budget.py` and its three test
  modules, `[smoke-budget]`, the budget step in `[run] smoke` and `[run]
  audit`, and the CI smoke-budget job. The instructions say what the tiers
  now are.
- **Rows** (Accepted, text only, owed to one sitting): LLR-260 (`detail`,
  `rationale`), TC-255 (`method`, `expected`), TC-374 (`method`, `expected`;
  evidence regenerated), TC-212, TC-230, TC-231, TC-234, TC-238, TC-239,
  TC-243, TC-249, TC-250, TC-252, TC-254, TC-257 (`method`), and TC-431
  (`method`, `expected`; the plan missed it). No `tier` cell changed.
- **Deviations from the plan** (record, first section): `[step:smoke]` kept,
  running the tier directly; the twelve cases' retired phrase cut, not
  reworded; TC-431 amended; the CPU-cap test's probe moved off the retired
  module; the heavy-fixture guard checks parameters (six marked modules call
  the hooked-checkout or claimed-lane helpers); no subprocess-import check
  (15 marked modules import it). The coordinator ruled on each (2026-12-07):
  all confirmed, the six helper-calling modules accepted as light under the
  initial application; the rulings are in the Deliverable.
- **Follow-up at the coordinator's direction.** 24 test modules' docstrings
  that said an unmarked module kept a test in the smoke tier now say it runs
  in the full tier (or drop the claim); the rule's sentence beside the marker
  says what the guard checks and leaves the rest to the author's judgement;
  the marking script's text is the record's appendix.
- **Smoke tier and collection.** The smoke tier collects 3,140 tests (4,221
  before); the unfiltered suite 9,483 node ids after review round 1 (9,572
  before): 96 removed and 7 added, every one in the plan's section 6 or the
  round's ruling. <!-- fig: cmd="python -m pytest --collect-only -q -p no:cacheprovider -p no:xdist [-m smoke]; python D:/rt1113/coll_diff.py" rev="99d2d80b5 plus the review round 1 commit's tree" -->
- **Byte deltas on budgeted files.** `CLAUDE.md` 7,773 -> 7,759 (-14, cap
  8,500); the `byte-budget-guard` skill 4,655 -> 4,607 (-48, cap 5,000), both
  rows re-stamped. <!-- fig: cmd="wc -c CLAUDE.md project-trajectory/skills/byte-budget-guard/SKILL.md" rev=fddf94006 -->
- **Tests.** Per commit, the modules importing a changed module, holding a
  touched case's tests, or whole-tree: `1890 passed, 2 skipped`, `2345
  passed, 4 skipped`, and `1464 passed, 1 skipped` with `294 passed`; the
  smoke tier `3140 passed`. <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 <modules per record>; run_menu.py iterate" rev=fddf94006 -->
  The unfiltered suite was not run: the landing runs it.
- **Review round 1** (`c1c09f8e3..99d2d80b5`): Sol (`gpt-6.1-sol`, low,
  `codex exec`, two halves) code half APPROVE; Neon (`gemini-4-neon-low`,
  `agy`) APPROVE; Sol docs half two MINORs: the coordinator-cycle recipe's
  tier sentence contradicted LLR-260, and TC-374's accounting clauses
  exceeded SR-238 and LLR-026. Coordinator's rulings: the recipe states
  LLR-260's rule and names its home (three copies); the shipped job module's
  `create_joined_job` and `job_cpu_seconds`, uncalled since the budget meter
  retired, are removed with their two tests (B5), TC-374 is scoped to its
  parents and the RESYNC entry names the removal. Fixed in "WI-1113: review
  round 1: the recipe states LLR-260's tier rule; the unused job accounting
  helpers retire with the budget".
- **For the coordinator.** WI-1032 (lines 21, 24, 39, 74) and WI-1030 (line
  37) carry stale lines about `[smoke-budget]` (D7, not edited here). TC-205
  still names slow modules (found, not fixed).

Deferred open items: none — every call the build met was the plan's or the
coordinator's (D1 to D8, and the rulings on the departures), and the
amended rows are owed to a sitting, not to an open item.
