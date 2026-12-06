## 2026-12-06 — WI-1039: the smoke tier is back under its CPU budget; its heaviest cases moved to the full tier

Built on `maint/wi-1039` (cut from `refactor_again` at `a62918651`) from the
single plan (`../plans/WI-1039/plan.md`, by the Antigravity CLI planner) and
the coordinator's answers D1 to D6 at its end. The spec's Deliverable
(`../archive/work/complete/WI-1039-smoke-tier-retier.md`) holds the readings
with their CPU samples, the moves with each family's pin, the named pin gaps,
the narrower per-commit cover and every test line.

- **Before.** Three quiet readings (the planner's) breached `cpu-seconds =
  540`: 986.0 s (cold) / 667.7 s / 653.8 s CPU at 4401 collected. Growth, not
  load.
- **The moves.** Ranked by per-module windows-job CPU: four modules whole to
  `SLOW_MODULES` (`test_coordinator_adjudicate`, `test_ruling_sync`,
  `test_baseline_drift`, `test_plan_coverage`), six verbatim splits along
  the git or subprocess seam into new siblings (`test_adjudicate_act_git`,
  `test_decision_overrule_git`, `test_session_service_git`,
  `test_stage_ladder_driven`, `test_constrains_git`, `test_check_resync_git`)
  and nine cases appended to `test_id_watermark_driven`: 253 cases leave the
  tier, every family keeping a named in-process pin.
- **After.** Three quiet readings on `4c34ad969`: 393.7 / 412.7 / 400.5 s
  CPU, wall 51.0 to 53.1 s, all under 432 s (80% of `cpu-seconds`); the
  reserve shelf was not pulled. `--mode enforce` after the re-stamp: CPU
  394.3 s, 4148 tests vs 4315 `max-tests`, within, exit 0.
  <!-- fig: cmd="python scripts/check_smoke_budget.py --mode warn" rev="4c34ad969" -->
- **The re-stamp.** `[smoke-budget]` `max-tests` 4405 -> 4315 over the
  measured 4148 (about 4% headroom, rounded up to the next 5);
  `cpu-seconds` and `wall-seconds` unchanged.
  <!-- fig: cmd="python -m pytest -q -m smoke --collect-only -p no:cacheprovider" rev="4c34ad969" -->
- **Verbatim and invariant.** Every moved and kept test function's syntax
  tree (docstring and decorators included) is identical at `a62918651` and
  the tip (92 moved defs, 276 kept), every helper unchanged in place. The
  full suite still collects 9464, the same test names apart from the module
  path, the 114 changed node ids each a planned move.
  <!-- fig: cmd="python -m pytest --collect-only -q -p no:cacheprovider" rev="4c34ad969" -->
- **Spine.** Traced cells only: twelve test cases' `Evidence` regenerated
  and LLR-359's `TestRefs` path follows its case to the `_git` sibling. No
  accepted cell, tier or status moved; no id minted; no act owed.
- **Deviations from the plan:** `test_stage_ladder.py` states
  `check_vocab: allow-file` in its docstring, since its exemption had ridden
  in a moved case's fixture text; each kept module's docstring points at its
  sibling; `test_adjudicate_act_git` carries the module's git gate its cases
  carried; the `test_plan_coverage` comment counts its 51 subprocess cases of
  54 (the plan said all). No reserve-shelf pull.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** `run_menu.py smoke` exited 0 over the close-out tree, its tier
  `4145 passed, 3 skipped, 14 warnings in 46.08s` (CPU 410.9 s, within).
  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="4c34ad969 plus the re-stamp and this close-out" -->
  Every touched, split and cross-importing module
  passed alone (the Deliverable lists each summary line). Red on the base
  too and untouched here: one ruff F401 in
  `tests/test_migrate_vocabulary_record.py`, `check_doc_refs.py --strict`'s
  260 dangling references, `check_figures.py --strict`'s 38 figures in other
  files.
- **Review.** Round 1 over `a62918651..c20613a9d`: OpenAI Sol (the whole
  diff, the verbatim and collection proofs re-run) and Gemini Neon low (the
  prose) both APPROVE, no findings.
- Deferred open items: none. The row owes the operator no decision.
