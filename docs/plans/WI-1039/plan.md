# Plan: WI-1039 — Smoke Tier Re-tier Under CPU Budget

- **Work item:** `docs/work/queued/WI-1039-smoke-tier-retier.md` (`planmode = "single"`, `priority = 2`, `safety_class = "ordinary"`)
- **Base revision:** `a62918651` (`maint/wi-1039`, branched from `refactor_again`)
- **Measured:** 2026-12-06 on this 24-logical-CPU Windows workstation (`.venv/Scripts/python.exe`, Python 3.11.9, `-n auto` = 12 xdist workers), quiet box (no other test runs or agent sessions launched)
- **Scope:** S1–S6 settled; S5 forbids changing any script or its behaviour — only test-tier membership (plus traced-cell updates if hybrid test modules are split verbatim, see D1–D2).

---

## Executive Summary

All three quiet readings of `scripts/check_smoke_budget.py --mode warn` breached `cpu-seconds = 540`: **986.0 s** (cold/first run), **667.7 s**, and **653.8 s** CPU (warm quiet mean **660.8 s**, 122% of budget, and **228.8 s** above the Done-when 3 target of **< 432.0 s** = 80% of 540 s). The breach is **not** external load; re-tiering is required.

Per-module CPU metering of the top 30 modules (shortlisted from a `--durations=0` run where those 30 modules accounted for **87.9%** of summed duration) against a `0.500 s` baseline (`test_dashboard_size_budget.py`) revealed a decisive structural fact:

1. **Whole-module moves alone cannot hit < 432 s.** Only **8** of the top 30 modules can move whole without either violating the in-process pin rule or failing `tests/test_evidence_join.py::test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier` (TC-255). Together they remove only **53.57 s** of single-process net CPU (**23.4%** of tier duration), leaving the predicted warm quiet tier at **~526–548 s** — still ~95–115 s over 432 s.
2. **The heaviest CPU hogs are hybrid modules** bundling a tiny fast in-process core (which holds the script family's pin and Accepted `Smoke` TC evidence) alongside dozens of real-git or `run_py`/subprocess cases that burn **72–100%** of the module's time — led by `#1 test_adjudicate_act.py` (**63.08 s** net CPU, **157.19 s** wall, **437.07 s** xdist duration, where 40 real-git functions take **437.05 s = 100.0%** and 7 pure `TC-368` functions take **0.02 s**).
3. **Recommended plan (WI-652 precedent):** **4 whole-module moves** + **7 verbatim `*_git.py` / `*_driven.py` splits** (one moving into the existing slow module `tests/test_id_watermark_driven.py`), removing **~154.0 s** single-process net CPU (**72.0%** of top-30 net CPU, **53.9%** of total tier duration) while moving only **253 of 4,401** smoke tests (**5.7%**) to the full tier. Predicted warm quiet tier CPU drops from **~661 s** to **~337–353 s** (**62–65%** of 540 s, **79–95 s** margin under 432 s), with **0** `test_evidence_join` errors, **0** accepted spine cell amendments, **0** new IDs, and **9,464** full-suite tests preserved verbatim.

---

## 1. The Measurements (Done-when 1 and 2)

### 1.1 Three quiet budget readings (`scripts/check_smoke_budget.py --mode warn`)

Command run from worktree root `D:/ai-template-wt-wi1039`, one at a time, sequentially:
```
.venv/Scripts/python.exe scripts/check_smoke_budget.py --mode warn
```

| # | Pre-reading `typeperf "\Processor(_Total)\% Processor Time" -sc 3` | Pytest summary | Verdict line (verbatim) |
|---:|---|---|---|
| 1 | `13.57%`, `9.63%`, `17.41%` (mean 13.54%) | `4398 passed, 3 skipped, 14 warnings in 169.35s (0:02:49)` | `smoke budget: CPU 986.0 s vs 540 s cpu-seconds; wall 171.6 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` |
| 2 | Waited 3 × 60 s per quiet-box rule (prior samples: `23.36 / 25.71 / 22.99%`, `25.85 / 27.77 / 24.63%`, `19.35 / 30.68 / 27.40%`), then `16.91%`, `19.11%`, `17.71%` (mean 17.91%) | `4398 passed, 3 skipped, 14 warnings in 92.18s (0:01:32)` | `smoke budget: CPU 667.7 s vs 540 s cpu-seconds; wall 92.8 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` |
| 3 | `13.92%`, `21.07%`, `16.34%` (mean 17.11%) | `4398 passed, 3 skipped, 14 warnings in 93.74s (0:01:33)` | `smoke budget: CPU 653.8 s vs 540 s cpu-seconds; wall 94.4 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` |

Notes:
- Reading 1 was the first run in this fresh worktree (cold filesystem/bytecode caches) and coincided with a transient background CPU spike (~25–30% immediately afterward, which cleared after 3 one-minute waits). Readings 2 and 3 are clean, warm, quiet readings (**667.7 s** and **653.8 s**, mean **660.8 s**, spread 2.1%).
- Every reading printed `WARN: smoke tier CPU ... is over cpu-seconds = 540 (docs/stack.ini [smoke-budget]).` and exited `0` (green tier). Wall time (92.8–171.6 s) stayed well under `wall-seconds = 600`.
- **Verdict on Done-when 3's first branch:** All three readings are well over `cpu-seconds = 540` (even the quietest warm reading, 653.8 s, is +113.8 s over 540 s and +221.8 s over the 80% target of 432.0 s). The breach is real tier growth, not load.

### 1.2 Collection counts (baseline before moves)

- **Smoke tier:** `.venv/Scripts/python.exe -m pytest --collect-only -q -m smoke -p no:cacheprovider`
  - Last line: `4401/9464 tests collected (5063 deselected) in 4.41s`
  - Against `docs/stack.ini` `[smoke-budget] max-tests = 4405`: **4,401 / 4,405** (only **4 tests** of headroom remaining; 153 smoke modules, 148 slow modules, 301 test modules total).
- **Full unfiltered suite (for builder verification):** `.venv/Scripts/python.exe -m pytest --collect-only -q -p no:cacheprovider`
  - Last line: `9464 tests collected in 4.30s` (raw list saved at `D:/rt1039/collect_full.txt`).

### 1.3 Shortlist: top 30 smoke modules by summed `--durations=0`

Command (`smoke_argv` + durations/temp flags, `PYTEST_CPU_CAP_JOB=private`):
```
.venv/Scripts/python.exe -m pytest -q -n auto -m smoke --durations=0 -p no:cacheprovider --basetemp D:/rt1039/pt/durations
```
Result: `4398 passed, 3 skipped, 14 warnings in 267.76s (0:04:27)` (raw output saved at `D:/rt1039/durations_raw.txt`; parsed JSON at `D:/rt1039/shortlist.json`).
Grand total of all reported setup+call+teardown durations across 134 smoke modules with `>= 0.005 s` entries: **2,025.30 s**. The top 30 modules sum to **1,780.50 s (87.9%)**.

| Dur Rank | Module | Sum (s) | Setup (s) | Call (s) | Teardown (s) | Smoke Tests |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `test_adjudicate_act` | 437.07 | 0.63 | 431.97 | 4.47 | 55 |
| 2 | `test_coordinator_adjudicate` | 209.90 | 3.15 | 204.06 | 2.69 | 65 |
| 3 | `test_decision_overrule` | 156.34 | 0.50 | 154.36 | 1.48 | 51 |
| 4 | `test_session_keep` | 137.14 | 14.44 | 119.97 | 2.73 | 216 |
| 5 | `test_coordinator_guard` | 113.35 | 11.27 | 100.08 | 2.00 | 123 |
| 6 | `test_ruling_sync` | 94.29 | 1.09 | 92.49 | 0.71 | 16 |
| 7 | `test_language_neutral_scheme` | 74.92 | 63.42 | 2.64 | 8.86 | 37 |
| 8 | `test_blackout_window` | 72.94 | 19.64 | 51.40 | 1.90 | 112 |
| 9 | `test_session_service` | 59.64 | 2.03 | 55.64 | 1.97 | 59 |
| 10 | `test_id_watermark` | 43.79 | 1.02 | 42.26 | 0.51 | 56 |
| 11 | `test_check_resync` | 33.19 | 0.11 | 32.67 | 0.41 | 26 |
| 12 | `test_constrains` | 31.94 | 0.24 | 31.10 | 0.60 | 25 |
| 13 | `test_usage_ingest` | 31.14 | 12.91 | 16.61 | 1.62 | 31 |
| 14 | `test_commit_hooks` | 30.46 | 0.36 | 28.46 | 1.64 | 17 |
| 15 | `test_spec_move` | 24.59 | 0.61 | 22.56 | 1.42 | 31 |
| 16 | `test_claude_transcripts` | 22.93 | 0.65 | 19.10 | 3.18 | 38 |
| 17 | `test_trunk_name` | 21.89 | 0.04 | 21.22 | 0.63 | 7 |
| 18 | `test_policy_one_home` | 21.63 | 0.04 | 21.07 | 0.52 | 27 |
| 19 | `test_plan_coverage` | 21.49 | 0.50 | 19.06 | 1.93 | 54 |
| 20 | `test_codex_call` | 17.44 | 0.40 | 16.19 | 0.85 | 23 |
| 21 | `test_baseline_drift` | 14.89 | 0.04 | 14.81 | 0.04 | 4 |
| 22 | `test_stage_ladder` | 13.55 | 3.59 | 8.99 | 0.97 | 22 |
| 23 | `test_expected_failure` | 13.52 | 0.67 | 12.75 | 0.10 | 65 |
| 24 | `test_amendment_brief_links` | 12.96 | 0.32 | 11.41 | 1.23 | 29 |
| 25 | `test_llr_trace_cells` | 12.39 | 0.37 | 11.58 | 0.44 | 28 |
| 26 | `test_adjudicator_token` | 12.38 | 0.38 | 11.84 | 0.16 | 32 |
| 27 | `test_acceptance_level` | 11.96 | 0.65 | 10.99 | 0.32 | 97 |
| 28 | `test_migrate_vocabulary` | 11.62 | 1.53 | 9.06 | 1.03 | 90 |
| 29 | `test_accounts` | 10.59 | 0.58 | 8.84 | 1.17 | 98 |
| 30 | `test_review_brief` | 10.56 | 0.47 | 9.16 | 0.93 | 36 |
| **Total** | **Top 30** | **1,780.50** | | | | **1,474** |

### 1.4 Per-module metered CPU (ranked by metered CPU)

Driver: `D:/rt1039/meter_modules.py` (imports `scripts/check_smoke_budget.py` directly, calls `select_meter()` -> `_JobMeter` over `kitlib.winjob`, `tier_env()` with `PYTEST_CPU_CAP_JOB=private`, and `measure()`). Each module ran sequentially in a fresh `--one` driver process (avoiding Windows job nesting across 31 runs) executing:
```
.venv/Scripts/python.exe -m pytest -q -m smoke -p no:xdist -p no:cacheprovider --basetemp D:/rt1039/pt/<module> tests/<module>.py
```
Raw JSON at `D:/rt1039/metered.json`, per-module logs under `D:/rt1039/meter_logs/`. Every module exited `0`.

- **Baseline overhead run (smallest smoke module):** `tests/test_dashboard_size_budget.py` (1 test, single `Path.stat()` call, no script import):
  - **CPU = `0.500 s`**, **wall = `0.562 s`**, tests run = `1`, exit = `0`.

| CPU Rank | Module | CPU (s) | CPU − Base (s) | Wall (s) | Tests Run | Dur Rank | Dur Sum (s) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | `test_adjudicate_act` | 63.58 | 63.08 | 157.19 | 55 | 1 | 437.07 |
| 2 | `test_coordinator_adjudicate` | 18.05 | 17.55 | 47.08 | 65 | 2 | 209.90 |
| 3 | `test_decision_overrule` | 15.72 | 15.22 | 38.30 | 51 | 3 | 156.34 |
| 4 | `test_session_service` | 13.31 | 12.81 | 19.65 | 59 | 9 | 59.64 |
| 5 | `test_session_keep` | 11.75 | 11.25 | 27.16 | 216 | 4 | 137.14 |
| 6 | `test_ruling_sync` | 11.33 | 10.83 | 25.86 | 16 | 6 | 94.29 |
| 7 | `test_baseline_drift` | 9.00 | 8.50 | 9.55 | 4 | 21 | 14.89 |
| 8 | `test_plan_coverage` | 8.14 | 7.64 | 10.57 | 54 | 19 | 21.49 |
| 9 | `test_id_watermark` | 7.14 | 6.64 | 11.78 | 56 | 10 | 43.79 |
| 10 | `test_stage_ladder` | 7.02 | 6.52 | 7.88 | 22 | 22 | 13.55 |
| 11 | `test_constrains` | 6.36 | 5.86 | 9.61 | 25 | 12 | 31.94 |
| 12 | `test_llr_trace_cells` | 5.45 | 4.95 | 6.24 | 28 | 25 | 12.39 |
| 13 | `test_coordinator_guard` | 4.89 | 4.39 | 21.31 | 123 | 5 | 113.35 |
| 14 | `test_usage_ingest` | 4.73 | 4.23 | 5.73 | 31 | 13 | 31.14 |
| 15 | `test_check_resync` | 4.67 | 4.17 | 9.24 | 26 | 11 | 33.19 |
| 16 | `test_adjudicator_token` | 4.50 | 4.00 | 8.43 | 32 | 26 | 12.38 |
| 17 | `test_amendment_brief_links` | 3.94 | 3.44 | 4.39 | 29 | 24 | 12.96 |
| 18 | `test_blackout_window` | 3.75 | 3.25 | 12.23 | 112 | 8 | 72.94 |
| 19 | `test_commit_hooks` | 3.58 | 3.08 | 5.26 | 17 | 14 | 30.46 |
| 20 | `test_spec_move` | 3.14 | 2.64 | 4.83 | 31 | 15 | 24.59 |
| 21 | `test_accounts` | 3.00 | 2.50 | 3.99 | 98 | 29 | 10.59 |
| 22 | `test_acceptance_level` | 2.19 | 1.69 | 3.87 | 97 | 27 | 11.96 |
| 23 | `test_language_neutral_scheme` | 2.17 | 1.67 | 5.69 | 37 | 7 | 74.92 |
| 24 | `test_codex_call` | 1.91 | 1.41 | 3.89 | 23 | 20 | 17.44 |
| 25 | `test_migrate_vocabulary` | 1.91 | 1.41 | 2.69 | 90 | 28 | 11.62 |
| 26 | `test_trunk_name` | 1.80 | 1.30 | 4.16 | 7 | 17 | 21.89 |
| 27 | `test_policy_one_home` | 1.77 | 1.27 | 4.69 | 27 | 18 | 21.63 |
| 28 | `test_expected_failure` | 1.56 | 1.06 | 3.41 | 65 | 23 | 13.52 |
| 29 | `test_review_brief` | 1.23 | 0.73 | 2.15 | 36 | 30 | 10.56 |
| 30 | `test_claude_transcripts` | 1.20 | 0.70 | 2.10 | 38 | 16 | 22.93 |
| **Sum** | **Top 30** | **228.78** | **213.78** | **474.95** | **1,474** | | **1,780.50** |

*Note on ranking divergence (Sol S3 critique confirmed):* Duration rank and CPU rank diverged sharply — e.g. `test_baseline_drift` jumped from #21 by duration to **#7 by CPU** (8.50 s net CPU for 4 tests), `test_plan_coverage` #19 -> **#8**, `test_stage_ladder` #22 -> **#10**, `test_session_service` #9 -> **#4**; while `test_language_neutral_scheme` dropped from #7 by duration to **#23 by CPU** (1.67 s) and `test_coordinator_guard` dropped from #5 to **#13** (4.39 s).

---

## 2. The Chosen Set (Done-when 3)

### 2.1 Predicting xdist tier CPU from single-process per-module CPU (and uncertainty)

Warm quiet tier CPU is **660.8 s** (667.7 s / 653.8 s) under `-n auto` (12 workers), whereas the top 30 modules (87.9% of summed durations) sum to **213.78 s** single-process net CPU. That gap comes from two physical terms:

1. **Fixed 12-worker overhead `F` (does not shrink when modules move to `SLOW_MODULES`):** Each of the 12 xdist workers + 1 controller boots Python, loads `conftest.py`, and collects all **9,464** tests before deselecting `slow` (single-process collect-only took 4.41 s wall), plus `test_smoke_budget.py` spawns one nested `pytest --co -q -m smoke` subprocess. Estimated `F ≈ 60–110 s` CPU (central `~90 s`, consistent with WI-940's 335 s Windows xdist vs 57 s WSL serial at 3,140 tests).
2. **Variable execution CPU under 12-worker xdist (`660.8 - F ≈ 550–600 s`) vs total single-process net CPU (`213.78 s` top 30 + `~35–65 s` remaining 123 modules ≈ `250–280 s`):** Implied xdist CPU inflation factor **`k ≈ 2.0–2.4×`** (central `k = 2.1×`), driven by SMT contention (12 workers + spawned `git`/`python` children = 20–30+ runnable threads across 12 physical cores / 24 SMT threads), Windows kernel/NTFS lock contention on concurrent process spawns, and the 50% hard CPU rate cap in root `conftest.py`.

**Uncertainty:** Pure Python modules inflate less than `git`/subprocess-heavy modules under xdist, while removing `git`/subprocess-heavy modules also relieves contention for the remaining smoke tests. We therefore bracket predictions with three models:
- **Central (`k = 2.1×`):** `CPU_after = 660.8 - 2.1 * Δ_net`
- **Duration-proportional cross-check:** `CPU_after = 90 + 570.8 * (1 - Δ_dur / 2025.3)`
- **Conservative lower bound (`k = 1.6×`):** `CPU_after = 660.8 - 1.6 * Δ_net`

### 2.2 Why whole-module moves alone fail to reach < 432 s

Auditing every module in the top 30 against (a) the in-process pin rule (CLAUDE.md / WI-1039 S3) and (b) `tests/test_evidence_join.py::test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier` (which **fails the smoke tier** if any Accepted `tier = "Smoke"` TC loses its last smoke-tier `evidence` module):

- Only **8** modules in the top 30 can move whole without breaking `test_evidence_join.py` or losing a family's sole smoke pin: `#2 test_coordinator_adjudicate` (17.55 s), `#6 test_ruling_sync` (10.83 s), `#7 test_baseline_drift` (8.50 s), `#8 test_plan_coverage` (7.64 s), `#17 test_amendment_brief_links` (3.44 s), `#20 test_spec_move` (2.64 s), `#23 test_language_neutral_scheme` (1.67 s), and `#26 test_trunk_name` (1.30 s).
- Combined removal of all 8 whole-module moves: **Δ_net = 53.57 s**, **Δ_dur = 474.93 s (23.4%)**.
- Predicted warm quiet CPU after whole-module moves only: **~548 s** (central `2.1×`), **~526 s** (duration-proportional), **~575 s** (conservative `1.6×`). **All three stay ~95–143 s above 432 s** (and fail even the 540 s ceiling under central/conservative bounds).
- Even if accepted TC `tier` cells were amended to `Full` (requiring adjudication/operator acceptance), `#1 test_adjudicate_act` (63.08 s), `#3 test_decision_overrule` (15.22 s), `#10 test_stage_ladder` (6.52 s), `#14 test_usage_ingest` (4.23 s), and `#15 test_check_resync` (4.17 s) are each the **only** smoke module for their script (`adjudicate_act`, `migrate_decisions`, `check_vocab`, `usage_ingest`, `scripts/check_resync`), so whole-module moves are still blocked by S3's pin rule.

### 2.3 Recommended primary chosen set (11 items: 4 whole moves + 7 verbatim splits)

Following the established WI-652 precedent in `tests/conftest.py` (`test_id_watermark_driven`, `test_rule_sync_driven`, `test_check_coverage_driven`, `test_trace_hats_driven`, `test_prompts_driven`), hybrid modules split verbatim along their existing pure-vs-git/subprocess seam: the fast in-process pin stays in `tests/test_<x>.py` (smoke) and the heavy git/subprocess cases move verbatim to `tests/test_<x>_git.py` or `tests/test_<x>_driven.py` (`SLOW_MODULES`). No script or test assertion changes (S5).

Taken heaviest-first by metered CPU:

| CPU Rank | Source Module | Net CPU | Action & Exact Cut | Est. Δ Net CPU | Δ Dur (s) | Cases Moved / Kept | Script Family & Verified In-Process Pin Kept in Smoke |
|---:|---|---:|---|---:|---:|---:|---|
| 1 | `test_adjudicate_act` | 63.08 s | **Split** 40 real-git defs (`_repo`/`_git`) -> new `tests/test_adjudicate_act_git.py` (`SLOW_MODULES`). Keep helpers/constants in `test_adjudicate_act.py` (imported by `_git` and unchanged `test_coordinator_act.py`). | ~63.0 s | 437.05 | 48 / 7 | `adjudicate_act.py`, `kitlib.verdict`, `kitlib.sitting` -> **`tests/test_adjudicate_act.py`** (7 pure `TC-368` tests, 0.02 s: `act._arm`, parent-first source invariant, `blessed_rows`, `judged_rows`). |
| 2 | `test_coordinator_adjudicate` | 17.55 s | **Move whole** -> `SLOW_MODULES` (65 tests; primary+linked-worktree git fixture per lane test). | 17.55 s | 209.90 | 65 / 0 | `coordinator_adjudicate.py` -> **`tests/test_judged_identity_lines.py`** (`bind_requested`, confirmed L28/179/301/312) and **`tests/test_blackout_window.py`** (`adjudicate` blackout refusal, confirmed L28/406); `test_session_keep` & `test_adjudicator_token` keep Smoke TCs 267/322/323/324/351. |
| 3 | `test_decision_overrule` | 15.22 s | **Split** 21 real-git + `run_py` overrule defs -> new `tests/test_decision_overrule_git.py` (`SLOW_MODULES`). | ~15.1 s | 155.82 | 27 / 24 | `migrate_decisions.py` + `landing_rules.py` overrule citation/order rules -> **`tests/test_decision_overrule.py`** (21 pure defs / 24 cases, 0.52 s: 19 `migrate_decisions` `TC-320` tests + `test_the_owed_citations_come_in_entry_id_order` [`TC-319`] + `test_the_citation_reader_takes_no_surrounding_prose` [`TC-293`, `TC-319`]). |
| 4 | `test_session_service` | 12.81 s | **Split** 8 `claimed_lane` real-git defs (L400, 431, 459, 499, 514, 630, 670, 1181) + 1 whole-repo AST walk (`test_the_retired_launch_and_logging_paths_are_gone`, L1135) -> new `tests/test_session_service_git.py` (`SLOW_MODULES`, module docstring `Implements: TC-265`). | ~11.0 s | 51.41 | 10 / 49 | `session_service.py` + `session_adapters.py` -> **`tests/test_session_service.py`** (36 pure in-memory defs / 49 cases, 8.23 s dur; keeps `TC-264`, `TC-265`). |
| 6 | `test_ruling_sync` | 10.83 s | **Move whole** -> `SLOW_MODULES` (all 16 tests build real git repos + `run_py` `check.py --ruling-sync`). | 10.83 s | 94.29 | 16 / 0 | `landing_rules.py` -> **`tests/test_parent_first.py`** & **`tests/test_kitlib_spec_listing.py`**; `integrate.py` -> **`tests/test_generated_set.py`** & **`tests/test_held_status.py`**; `check_trajectory.py` -> **`tests/test_rule_sync.py`**. (`TC-313/314/319` stay in smoke via `test_kitlib_spec_listing`, `test_open_item_queue`, `test_decision_overrule`.) |
| 7 | `test_baseline_drift` | 8.50 s | **Move whole** -> `SLOW_MODULES` (all 4 tests copy and re-parse the entire live repo registries 4×, >2.1 s CPU each). | 8.50 s | 14.89 | 4 / 0 | `baseline_snapshot.py` -> **`tests/test_acceptance_model.py`** (drives `baseline_snapshot` in-process over synthetic `routed_link_fixtures`, confirmed L16/38), **`tests/test_acceptance_record.py`** (also keeps `TC-153` in smoke), and **`tests/test_rule_sync.py`**. |
| 8 | `test_plan_coverage` | 7.64 s | **Move whole** -> `SLOW_MODULES` (all 54 tests spawn `plan_coverage.py` via `run_py` subprocesses; `TC-069` is `Full`). | 7.64 s | 21.49 | 54 / 0 | `plan_coverage.py` -> **`tests/test_rule_sync.py`** (`test_the_cell_shape_rules_are_one_home` L1445 and `test_the_plan_table_walk_is_one_home` L1814 drive `plan_coverage.split_refs` and `plan_coverage.parse_plan` in-process; update `conftest.py` comment on `test_plan_coverage_shapes`). *(See Decision D3.)* |
| 9 | `test_id_watermark` | 6.64 s | **Move** 7 `_committed` real-git defs (L899, 932, 940, 952, 962, 971, 1015 — 9 cases) into **existing** `tests/test_id_watermark_driven.py` (already in `SLOW_MODULES`). | ~5.8 s | 38.34 | 9 / 47 | `trace.py` watermark rules -> **`tests/test_id_watermark.py`** (47 in-process tests, 5.45 s dur; keeps `TC-158`, `TC-624`). |
| 10 | `test_stage_ladder` | 6.52 s | **Split** 7 `_run_vocab` subprocess defs (L267, 276, 301 [6 params], 311, 321, 396, 412 — 12 cases, incl. whole-repo live scan) -> new `tests/test_stage_ladder_driven.py` (`SLOW_MODULES`, module docstring `Implements: TC-163`). | ~6.3 s | 13.11 | 12 / 10 | `check_vocab.py`, `check.py`, `spine_rules.py` -> **`tests/test_stage_ladder.py`** (10 pure in-process tests, 0.44 s: `vocab.scan`, `vocab.findings_for`, `vocab.SUGGEST`, `vocab.RETIRED_TAG_RE`, ladder/harness checks; keeps `TC-163`). |
| 11 | `test_constrains` | 5.86 s | **Split** 2 `_two_ranges` real-git defs (L355, 377) -> new `tests/test_constrains_git.py` (`SLOW_MODULES`). | ~4.2 s | 23.03 | 2 / 23 | `trace.py` / `coherence.py` / `gen_components.py` constrains rules -> **`tests/test_constrains.py`** (23 in-process tests, incl. `TC-530`'s `test_constrains_is_traced_and_routed_and_its_companions_are_accepted`, plus all `TC-480/527..532`). |
| 15 | `test_check_resync` | 4.17 s | **Split** 6 git-backed CLI defs (L252–333, already grouped under `# --- git-backed:`) -> new `tests/test_check_resync_git.py` (`SLOW_MODULES`). | ~4.1 s | 33.00 | 6 / 20 | `scripts/check_resync.py` -> **`tests/test_check_resync.py`** (20 pure in-process tests, 0.19 s). |
| **Total** | **11 items** | | **4 whole + 6 new siblings + 1 existing sibling** | **~154.0 s** | **1,092.33 s (53.9%)** | **253 moved** | **Every family retains a verified in-process pin; 0 `test_evidence_join` errors** |

**Predicted post-move tier CPU (primary 11-item set):**
- **Central (`k = 2.1×`):** `660.8 - 2.1 × 154.0 =` **337.4 s** (**62.5%** of 540 s; **94.6 s margin** below 432 s — matching WI-940's original ~335 s quiet baseline).
- **Duration-proportional cross-check:** `90 + 570.8 × (1 - 1092.33 / 2025.30) =` **353.1 s** (**65.4%** of 540 s; **78.9 s margin** below 432 s).
- **Conservative lower bound (`k = 1.6×`):** `660.8 - 1.6 × 154.0 =` **414.4 s** (still **17.6 s** under 432 s even at a harsh 1.6× floor).

### 2.4 Named gaps & unmoved top-30 modules (plus pre-audited reserve shelf)

Modules in the top 30 **not** moved in the primary set, with their reason or pin gap named (Done-when 3 / S3):
- **`#5 test_session_keep` (11.25 s, 216 tests):** **Deferred to Reserve Shelf.** Sole smoke evidence for `TC-266`, `TC-329` and cited in `conftest.py` as `session_keep`'s pin. Its 10 `claimed_lane`/git/ping functions (11 cases: L995, 1403, 1537, 1569, 1582, 1621, 1757 [2], 1809, 1848, 2927) take 52.83 s / 137.14 s (38.5%, ~4.3 s net CPU) inside a 3,750-line file with shared fixtures; skipped unless post-move readings need another ~9 s xdist cut.
- **`#12 test_llr_trace_cells` (4.95 s, 28 tests):** **Not moved (pin gap + Smoke TCs).** Sole smoke module for `arch_tags.py` and sole smoke evidence for `TC-481..485`; its cost is one in-process tag-regeneration test (`test_the_evidence_column_is_generated_from_the_tags`, 7.16 s dur), not git/subprocesses.
- **`#13 test_coordinator_guard` (4.39 s, 123 tests):** **Not moved (pin gap + Smoke TCs).** Sole smoke module for `kitlib.guard_hooks` and sole smoke evidence for `TC-315, TC-533, TC-534`.
- **`#14 test_usage_ingest` (4.23 s, 31 tests):** **Not moved (pin gap + Smoke TCs).** Sole smoke module for `usage_ingest.py`, cited in `conftest.py` as `test_usage_ingest_git`'s in-process pin, and sole smoke evidence for `TC-390, TC-392` (pure in-process).
- **`#16 test_adjudicator_token` (4.00 s, 32 tests):** **Not moved.** Sole smoke evidence for `TC-330` and provides smoke cover for `TC-323/324` once `test_coordinator_adjudicate` moves.
- **`#18 test_blackout_window` (3.25 s, 112 tests):** **Not moved.** Sole smoke evidence for 9 Accepted Smoke TCs (`TC-335..341, 344, 665`), cited as `test_run_devsetup`'s pin, and provides an in-process pin for `coordinator_adjudicate`.
- **`#19 test_commit_hooks` (3.08 s, 17 tests):** **Not moved (pin gap).** Cited in `conftest.py` as `test_hooks_on_routes`'s in-process pin (`kitlib.commit_hooks` has no other dedicated pin; `test_overnight_legs` calls `hooks_refusal` only incidentally).
- **`#21 test_accounts` (2.50 s), `#24 test_codex_call` (1.41 s — sole pin for `codex_call.py` / `test_codex_call_git`), `#25 test_migrate_vocabulary` (1.41 s — `TC-427` + pin for `test_migrate_vocabulary_record`), `#27 test_policy_one_home` (1.27 s — `TC-439..447`), `#28 test_expected_failure` (1.06 s — sole pin for `kitlib.expected_failure` + `TC-421..423`), `#29 test_review_brief` (0.73 s — pin for `test_review_brief_git`), `#30 test_claude_transcripts` (0.70 s — pure in-process):** All small and/or required pins/Smoke TC evidence.
- **Pre-audited Reserve Shelf** (use in order ONLY if the builder's first quiet post-move reading exceeds 432 s or sits within < 25 s of 432 s; see D4):
  1. `#5 test_session_keep` split (10 `claimed_lane`/git defs -> `test_session_keep_git.py`, ~4.3 s net CPU, 52.83 s dur, 11 cases)
  2. `#17 test_amendment_brief_links` whole move (3.44 s net CPU, 12.96 s dur, 29 cases; all TCs `Full`; pins: `test_judged_identity_lines`, `test_acceptance_record`)
  3. `#20 test_spec_move` whole move (2.64 s net CPU, 24.59 s dur, 31 cases; 7 `run_py` + 19 git refs; `TC-139` `Full`; pin: `test_rule_sync.py:1940` `expected_rebase`)
  4. `#23 test_language_neutral_scheme` whole move (1.67 s net CPU, 74.92 s dur, 37 cases; `TC-165` `Full`; pin: `test_trace_coherence`)
  5. `#26 test_trunk_name` whole move (1.30 s net CPU, 21.89 s dur, 7 cases; git+subprocess; `TC-369` `Full`; pin: `test_agent_common_harness`)

### 2.5 Exact `SLOW_MODULES` entries and comments for `tests/conftest.py`

Add the following block to `SLOW_MODULES` in `tests/conftest.py` (and update two existing comments in place):

```python
        # WI-1039: smoke tier re-tiered under cpu-seconds = 540 (three quiet
        # readings 986.0 / 667.7 / 653.8 s CPU; target < 432 s). Ranked by
        # per-module windows-job CPU; four all-heavy modules move whole and six
        # hybrid modules split their real-git/subprocess cases into siblings
        # (plus seven real-git cases moved into existing test_id_watermark_driven).
        "test_adjudicate_act_git",  # 48 cases, ~63.0 s CPU: real git repos per act case; adjudicate_act's in-process pin stays in test_adjudicate_act (7 pure TC-368 cases)
        "test_coordinator_adjudicate",  # 65 cases, 17.55 s net CPU: primary + linked-worktree git fixtures per lane case; coordinator_adjudicate's in-process pins are test_judged_identity_lines and test_blackout_window
        "test_decision_overrule_git",  # 27 cases, ~15.1 s CPU: real git repos + check.py --ruling-sync subprocesses; migrate_decisions and overrule citation/order pins stay in test_decision_overrule
        "test_session_service_git",  # 10 cases, ~11.0 s CPU: claimed_lane real git repos + whole-repo retired-path AST walk; session_service's in-process pin stays in test_session_service
        "test_ruling_sync",  # 16 cases, 10.83 s net CPU: real git repos + check.py --ruling-sync subprocesses; in-process pins are test_parent_first and test_kitlib_spec_listing (landing_rules), test_generated_set and test_held_status (integrate), test_rule_sync (check_trajectory)
        "test_baseline_drift",  # 4 cases, 8.50 s net CPU: copies and parses the full live registries four times; baseline_snapshot's in-process pins are test_acceptance_model, test_acceptance_record and test_rule_sync
        "test_plan_coverage",  # 54 cases, 7.64 s net CPU: plan_coverage.py driven via run_py subprocess per case; plan_coverage's in-process pin is test_rule_sync (parse_plan, split_refs)
        "test_stage_ladder_driven",  # 12 cases, ~6.3 s CPU: check_vocab.py subprocess runs incl. live-repo walk; check_vocab's in-process pin stays in test_stage_ladder
        "test_constrains_git",  # 2 cases, ~4.2 s CPU: three-commit git repos for routed-amendment walks; constrains' in-process pin stays in test_constrains
        "test_check_resync_git",  # 6 cases, ~4.1 s CPU: real git repos + scripts/check_resync.py CLI subprocesses; check_resync's in-process pin stays in test_check_resync
```

And update two existing `SLOW_MODULES` comments in `tests/conftest.py`:
- Line 402 (`test_plan_coverage_shapes`): change `; the rules stay in test_plan_coverage` -> `; plan_coverage's in-process pin is test_rule_sync (test_plan_coverage moved in WI-1039)`.
- Line 423 (`test_id_watermark_driven`): note `+ 9 real-git reservation/history cases moved from test_id_watermark in WI-1039; in-process pin stays in test_id_watermark`.

---

## 3. What the Moves Cost the Per-Commit Checks

Total tests leaving `-m smoke`: **253 of 4,401 (5.7%)**, leaving **4,148** tests per commit. Every moved case continues to run in full at slice/phase close and in CI (`.github/workflows/test.yml` runs the unfiltered suite).

| Module / Split | Tests Cut | Behaviour that now runs only at close + CI (no in-process smoke cover) |
|---|---:|---|
| `test_adjudicate_act_git` (split) | 48 | Real-git revision reads of committed verdicts, bindings, registries, recorded copies, and parent-first waits in `adjudicate_act.py`. Smoke retains pure `_arm`, `blessed_rows`, `judged_rows`, and parent-first wiring invariants. |
| `test_coordinator_adjudicate` (whole) | 65 | End-to-end `coordinator_adjudicate` CLI launch on a linked worktree, sign-in probe gating, and retained-session resume wiring. Smoke retains `bind_requested` (`test_judged_identity_lines`), blackout refusal (`test_blackout_window`), token checks (`test_adjudicator_token`), and keep state machine (`test_session_keep`). |
| `test_decision_overrule_git` (split) | 27 | Real-git commit/merge-slot refusal of overruled decisions and `check.py --ruling-sync` subprocess integration. Smoke retains `migrate_decisions` and pure citation/order checks. |
| `test_session_service_git` (split) | 10 | `claimed_lane` git telemetry commits, `KeyboardInterrupt` lane-log persistence, credential redaction in committed lane headers, and the whole-repo retired-path AST walk. Smoke retains all 49 pure `act`/`record`/spool/adapter/usage cases. |
| `test_ruling_sync` (whole) | 16 | Two-tree git diffs for open-item ruling sync at pre-commit and merge slot, including shallow-clone and `--no-verify` lane commits. Smoke retains `landing_rules` pure pins (`test_parent_first`, `test_kitlib_spec_listing`) and `test_open_item_queue`. |
| `test_baseline_drift` (whole) | 4 | Drift detection replayed against copies of this repo's live registries. Smoke retains synthetic in-process drift/acceptance model checks (`test_acceptance_model`, `test_acceptance_record`). |
| `test_plan_coverage` (whole) | 54 | Full `plan_coverage.py` CLI coverage-diff, exclusion, and dispute-finding resolution rules (all driven as `run_py` subprocesses). Smoke retains `parse_plan`/`split_refs` (`test_rule_sync`) and `plan_coverage_step` (`test_plan_coverage_step`). *(See D3.)* |
| `test_id_watermark_driven` (append) | 9 | Multi-commit git history/merge checks of watermark reservation records under `trace.py --strict-integrity`. Smoke retains 47 in-process watermark/correction/reservation-parsing tests. |
| `test_stage_ladder_driven` (split) | 12 | `check_vocab.py` CLI subprocess exit/carve-out/allow-marker checks and the live-repo retired-vocabulary sweep. Smoke retains 10 in-process `vocab.scan`/`findings_for`/`SUGGEST` and ladder checks. |
| `test_constrains_git` (split) | 2 | Three-commit git diff proving `constrains`-only edits route without moving accepted text and companion-cell edits amend accepted text alone. Smoke retains 23 in-process `constrains` grammar/coverage/traced-class checks. |
| `test_check_resync_git` (split) | 6 | Real-git `scripts/check_resync.py` CLI runs (unreadable base, absent pack, untracked shipped files, cp1252 console encoding). Smoke retains 20 pure in-process classification and anchor-grammar tests. |
| **Total** | **253** | |

---

## 4. The Re-stamp (`docs/stack.ini` `[smoke-budget]`, Done-when 4)

- **Predicted new smoke collection count:** `4401 - 253 =` **4,148** (builder re-measures with `.venv/Scripts/python.exe -m pytest -q -m smoke --collect-only` after the moves).
- **Predicted new `max-tests`:** **4,315** (`ceil(4148 × 1.04) = 4314`, rounded up to nearest 5 = **4,315**, giving +167 tests = **4.03%** headroom). This matches the ~4% headroom posture of the last ten stamps in `docs/stack.ini` and avoids the current+1 freeze defect documented throughout `[smoke-budget]`. If the builder pulls from the reserve shelf, compute `ceil(measured × 1.04)` rounded up to the next multiple of 5.
- **`cpu-seconds = 540`:** **Unchanged** (never raised; WI-1039 Done-when 4).
- **`wall-seconds = 600`:** **Unchanged** (measured warm quiet wall is 92.8–94.4 s today and will fall further after the moves; no reason to tighten or loosen).
- **Exact comment lines to add to `docs/stack.ini` `[smoke-budget]`** (in the file's existing record shape; builder fills `<POST_COUNT>`, `<NEW_MAX>`, `<R1>/<R2>/<R3>`, `<WALL_RANGE>`, and `<REV>` from the actual post-move quiet measurements):

Above `max-tests`:
```ini
# Re-tiered 2026-12-06 (WI-1039, maint/wi-1039): 4405 -> <NEW_MAX>. Quiet box
# readings before the move (check_smoke_budget.py --mode warn, 24 logical CPUs,
# -n auto = 12 workers) breached cpu-seconds = 540: 986.0 s (cold) / 667.7 s /
# 653.8 s CPU, wall 171.6 / 92.8 / 94.4 s, at 4401 collected. Ranked top 30
# modules by single-process windows-job CPU (baseline test_dashboard_size_budget
# 0.500 s) and moved four all-heavy modules whole (test_coordinator_adjudicate,
# test_ruling_sync, test_baseline_drift, test_plan_coverage) plus seven
# real-git/subprocess splits (test_adjudicate_act_git, test_decision_overrule_git,
# test_session_service_git, test_stage_ladder_driven, test_constrains_git,
# test_check_resync_git, and nine cases into test_id_watermark_driven) to
# conftest.SLOW_MODULES, every family keeping a named in-process pin in smoke.
# After the move: <POST_COUNT> collected; three quiet readings <R1> / <R2> /
# <R3> s CPU (<WALL_RANGE> s wall), all under 80% of cpu-seconds (432 s).
# <NEW_MAX> keeps about 4% headroom over <POST_COUNT>.
# fig: cmd="python -m pytest -q -m smoke --collect-only" rev="<REV>"
# fig: cmd="python scripts/check_smoke_budget.py --mode warn" rev="<REV>"
max-tests = <NEW_MAX>
```

---

## 5. Audit of Every Other Reference to Tier Membership, `SLOW_MODULES`, or `[smoke-budget]`

Grep across `CLAUDE.md`, `project-trajectory/`, `docs/`, `.claude/skills/`, `.agents/skills/`, `.github/`, and `tests/`:

| Surface | What it states | Stale after moves? | Action |
|---|---|---|---|
| `CLAUDE.md` (8,052 / 8,500 B) | Rule that heavy cases live in `SLOW_MODULES` with an in-process pin per family; audit judges `[smoke-budget]`. Names no modules or numbers. | No | None (0 B delta) |
| `project-trajectory/AGENTS.template.md` (9,964 / 10,000 B), `PROCESS.md` (104,372 B), `PROCESS_OPTIONS.md` (202,221 B), `byte-budget-guard/SKILL.md` (4,607 / 5,000 B) | No meta-repo `[smoke-budget]` values or `SLOW_MODULES` names. | No | None (0 B delta) |
| `session-protocol/SKILL.md` & `coordinator-cycle/references/recipes.md` (`.agents/`, `.claude/`, `project-trajectory/skills/`) | Describe `--mode warn`/`enforce`, `SLOW_MODULES`, `max-tests`, and TC-205/TC-255 rules generically without numbers or module names. | No | None |
| `docs/registry-machinery-reference.md` §9.2 & `.github/workflows/test.yml` | Name `[smoke-budget]` keys and `check_smoke_budget.py --mode warn` without numeric values or module lists. | No | None |
| `tests/canary.txt` | Lists 16 canary node ids; none are in our 11 moved/split modules. | No | None |
| `tests/test_smoke_tier.py` | Guards `SLOW_MODULES` totality, WI-277 split list, `test_traj_*.py`, and file existence. None of the 11 items conflict. | No | None |
| `tests/test_evidence_join.py` | Fails if any Accepted `Smoke` TC has zero smoke-tier evidence. Simulated across all 11 items: **0 errors, 14 advisories** (unchanged from baseline). | No | None |
| `docs/complexity-baseline`, `docs/flag-axis-baseline`, `tests/test_module_size_ratchet.py` | Grep across all 16 candidate/reserve modules: **0 matches**. | No | None |
| `tests/test_coordinator_act.py` (`import test_adjudicate_act as taa`), `tests/test_adjudicator_token.py` (`import test_coordinator_adjudicate as coord`), `tests/test_intake_held_act.py` & `tests/test_intake_settled.py` (`from test_ruling_sync import _drop_blob`), `tests/test_plan_coverage_shapes.py` (`from test_plan_coverage import ...`) | Cross-module test imports. Whole-module moves leave files intact on disk; keeping helpers in `test_adjudicate_act.py` keeps `test_coordinator_act.py` intact without edits (see D6). | No | Keep helpers in `test_adjudicate_act.py` |
| `tests/test_baseline_drift.py`, `tests/test_id_watermark.py`, `tests/test_id_watermark_driven.py`, `tests/test_plan_coverage_shapes.py` | Module docstrings note old tier placement (`test_baseline_drift` in smoke, only `bootstrap --force` in `test_id_watermark_driven`, `test_plan_coverage` as pin). | Minor prose | Update those brief docstrings alongside the moves |
| `docs/test/test-cases.toml` (spine — **traced** `evidence` cell only) | Lists test node ids generated from `Implements: TC-###` tags (`SPINE_TRACED_CELLS`, unrouted, never an accepted cell). | Yes, for split test nodes | Run `python project-trajectory/scripts/trace.py --regen-evidence` after splits (0 accepted cells changed, 0 `tier` cells changed; see D2) |
| `docs/requirements/low-level-requirements.toml` L2240 (`LLR-359` — **traced** `test_refs` cell only) | `test_refs` cites `tests/test_adjudicate_act.py::test_a_held_CLARITY_act_whose_text_changed_after_the_verdict_is_refused` (checked by `check_doc_refs.py`). | Yes, once that def moves to `test_adjudicate_act_git.py` | Update that one path in `LLR-359.test_refs` (traced, unrouted cell; 0 accepted cells changed; see D2) |
| **IDs (SN/SR/LLR/TC/IF/WI)** | None planned; none needed. | No | None |

---

## 6. The Builder's Verification (Done-when 3 to 5)

The builder runs alone on a quiet box (same `typeperf "\Processor(_Total)\% Processor Time" -sc 3` pre-check before each budget reading; wait 1 min if > 25%, max 3 waits):

1. **Three quiet budget readings after the moves:**
   ```
   .venv/Scripts/python.exe scripts/check_smoke_budget.py --mode warn
   ```
   All three readings must be **green** and **< 432.0 s CPU** (80% of `cpu-seconds = 540`) and `< 600 s` wall.
2. **Enforce-mode audit check:**
   ```
   .venv/Scripts/python.exe scripts/check_smoke_budget.py --mode enforce
   ```
   Must exit `0` (`within` on `cpu-seconds`, `wall-seconds`, and the re-stamped `max-tests`).
3. **Collection invariance (Done-when 5):**
   - Full unfiltered suite: `.venv/Scripts/python.exe -m pytest --collect-only -q -p no:cacheprovider` -> must still report **`9464 tests collected`** (every moved/split case preserved, zero dropped).
   - Smoke tier: `.venv/Scripts/python.exe -m pytest --collect-only -q -m smoke -p no:cacheprovider` -> matches the re-stamp's `<POST_COUNT>` (predicted **4,148**).
4. **Required guard & touched-module test pass (Done-when 5):**
   ```
   .venv/Scripts/python.exe -m pytest -q tests/test_smoke_tier.py tests/test_smoke_budget.py tests/test_check_smoke_budget.py tests/test_smoke_budget_meter.py tests/test_dogfood_sync.py tests/test_import_layers.py tests/test_evidence_join.py
   ```
   Plus run all moved/split modules and their cross-importers (`test_adjudicate_act.py`, `test_adjudicate_act_git.py`, `test_coordinator_act.py`, `test_coordinator_adjudicate.py`, `test_adjudicator_token.py`, `test_decision_overrule.py`, `test_decision_overrule_git.py`, `test_ruling_sync.py`, `test_intake_held_act.py`, `test_intake_settled.py`, `test_session_service.py`, `test_session_service_git.py`, `test_baseline_drift.py`, `test_plan_coverage.py`, `test_plan_coverage_shapes.py`, `test_id_watermark.py`, `test_id_watermark_driven.py`, `test_stage_ladder.py`, `test_stage_ladder_driven.py`, `test_constrains.py`, `test_constrains_git.py`, `test_check_resync.py`, `test_check_resync_git.py`).
5. **Lint, spine, doc-ref, figure, complexity, and commit checks:**
   - `.venv/Scripts/python.exe -m ruff format --check project-trajectory/scripts tests`
   - `.venv/Scripts/python.exe -m ruff check project-trajectory/scripts tests`
   - `.venv/Scripts/python.exe project-trajectory/scripts/check_doc_refs.py --root . --strict --record-prefix docs/log.md --record-prefix docs/archive/ --record-prefix docs/reviews/ --record-prefix docs/plans/ --record-prefix docs/repo-review- --record-prefix docs/test/report.md --record-prefix docs/ai-template-redesign-`
   - `.venv/Scripts/python.exe project-trajectory/scripts/check_figures.py --root . --strict`
   - `.venv/Scripts/python.exe project-trajectory/scripts/check_complexity.py --root . --mode enforce`
   - `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py smoke` (runs `trace.py --strict`, `check_trajectory.py --strict`, `check_docs.py --root . --stale`, `scripts/check_resync.py`, and `scripts/check_smoke_budget.py --mode warn`).

---

## 7. Commits on `maint/wi-1039` and Close-out (S1)

Per S1, the measurement, the moves, and the re-stamp land together on `maint/wi-1039`:

1. **Commit 1 — Re-tier smoke modules and regenerate traced evidence:**
   - Split the 7 hybrid modules verbatim (`test_adjudicate_act_git.py`, `test_decision_overrule_git.py`, `test_session_service_git.py`, `test_stage_ladder_driven.py`, `test_constrains_git.py`, `test_check_resync_git.py`, and append 7 defs into `test_id_watermark_driven.py`), update brief docstrings where stale.
   - Add the 10 new `SLOW_MODULES` entries (4 whole + 6 new siblings) and update the 2 existing comments in `tests/conftest.py`.
   - Run `trace.py --regen-evidence` (`docs/test/test-cases.toml` traced `evidence` cells) and update `LLR-359`'s traced `test_refs` path in `docs/requirements/low-level-requirements.toml`.
   - Re-stamp `docs/stack.ini` `[smoke-budget]` `max-tests` and add the dated comment + `# fig:` lines quoting the measured pre- and post-move readings (leaving `cpu-seconds = 540` and `wall-seconds = 600` unchanged).
2. **Commit 2 — Close-out WI-1039 (or folded into Commit 1 if the lane prefers a single landing commit):**
   - Fill `## Deliverable` in `WI-1039-smoke-tier-retier.md` quoting the three pre-move quiet readings, the per-module metered ranking summary, the named pin gaps (`test_llr_trace_cells`, `test_coordinator_guard`, `test_usage_ingest`, `test_commit_hooks`, `test_codex_call`, `test_expected_failure`), the chosen moves/splits, and the three post-move quiet readings (< 432 s); check off all five Done-when boxes.
   - Move the spec via `spec_move.py` from `docs/work/queued/WI-1039-smoke-tier-retier.md` to `docs/archive/work/complete/WI-1039-smoke-tier-retier.md`.
   - Add the session/WI log fragment under `docs/log.d/` (e.g. `docs/log.d/2026-12-06-wi1039-smoke-tier-retier.md`) recording the before/after readings, spread, and `max-tests` re-stamp reason.
   - Do **not** touch trunk-owned `[generated]` artifacts (`PROJECT_STATE.html`, `docs/status.md`, `docs/stage`, etc.) on the work branch.

---

## Decisions for the Coordinator to Confirm

- **D1 — Hybrid verbatim splits (`*_git.py` / `*_driven.py`) beside whole-module moves (Recommended: Approve).** Whole-module moves alone cut at most 53.57 s net CPU (23.4% duration -> predicted ~526–548 s), which cannot meet Done-when 3 (< 432 s). Splitting the 7 heaviest hybrid modules verbatim (WI-652 precedent) preserves every script family's in-process pin, keeps every Accepted `Smoke` TC green in `test_evidence_join.py`, changes no script or assertion (S5), and cuts ~154.0 s net CPU (53.9% duration -> predicted ~337–353 s).
- **D2 — Traced-cell-only spine updates from the splits (Recommended: Approve).** Splitting test functions into `*_git.py` / `*_driven.py` siblings requires (a) `trace.py --regen-evidence` on `docs/test/test-cases.toml` (`evidence` is in `SPINE_TRACED_CELLS`, unrouted) and (b) updating one path in `LLR-359.test_refs` (`docs/requirements/low-level-requirements.toml` L2240, also in `SPINE_TRACED_CELLS`, unrouted) so `check_doc_refs.py --strict` passes. Zero accepted cells change, zero `tier` cells change, and zero IDs are minted.
- **D3 — Whole-module move of `#8 test_plan_coverage` (7.64 s net CPU, 54 `run_py` subprocess tests) (Recommended: Approve).** Its `TC-069` is `Full`, and `tests/test_rule_sync.py` already pins `plan_coverage.parse_plan` and `plan_coverage.split_refs` in-process (narrower than full coverage-diff rules, though `tests/test_plan_coverage_step.py` also exercises the step). Alternative: keep `test_plan_coverage.py` in smoke and pull `#17 test_amendment_brief_links` (3.44 s), `#20 test_spec_move` (2.64 s), and `#26 test_trunk_name` (1.30 s) from the reserve shelf instead (7.38 s net CPU, 67 tests).
- **D4 — Builder reserve-shelf authority and stopping rule (Recommended: Apply all 11 primary items; pull from the pre-audited reserve shelf in rank order `#5 test_session_keep` split -> `#17` -> `#20` -> `#23` -> `#26` only if post-move quiet readings sit > 432 s or with < 25 s margin).** Applying all 11 primary items together targets ~337–353 s (~80–95 s below 432 s), giving real headroom against future in-process growth rather than landing just under 432 s.
- **D5 — Budget re-stamp values (`max-tests` ~4% headroom; `cpu-seconds = 540` and `wall-seconds = 600` unchanged) (Recommended: Approve).** Predicted `4,148` smoke tests -> `max-tests = 4315` (re-measured after the moves by the builder as `ceil(measured × 1.04)` rounded up to the next 5).
- **D6 — Shared helpers for `test_adjudicate_act` / `test_adjudicate_act_git` / `test_coordinator_act` (Recommended: Keep fixture helpers/constants in `test_adjudicate_act.py` and import them in `test_adjudicate_act_git.py`).** Mirrors `test_parent_first.py` / `test_parent_first_git.py` and leaves `tests/test_coordinator_act.py` untouched. Alternative: extract a non-test `tests/adjudicate_act_fixtures.py` and update `test_coordinator_act.py`'s import line.

## The coordinator's answers (2026-12-06)

The plan is by the Antigravity CLI planner (Gemini Neon at high effort, 38
minutes, measurements included); the coordinator checked its git footprint
(the plan alone, no state change on the worktree, trunk or the remote) and
its claim that the split's spine edits touch traced cells only
(`acceptance_record.SPINE_TRACED_CELLS`: `TestRefs` on the design registry,
`Evidence` on the test-case registry) before answering. The readings stand:
the two warm quiet readings (667.7 s, 653.8 s) are over 540 s, so the breach
is growth, not load (Done-when 3's second branch).

- **D1: confirmed, verbatim only.** A hybrid module's git or subprocess
  cases move to a `*_git` or `*_driven` sibling listed in `SLOW_MODULES`,
  on the precedent of the existing siblings in `tests/conftest.py`. This is
  test-tier membership at the case's grain, which S5 admits; S3's "taken
  heaviest first" still orders the set. "Verbatim" means: each moved test
  function's body and decorators unchanged (confirm with a syntax-tree
  comparison of each moved function, base against tip); a sibling gains
  only imports, its module docstring and the `Implements:` tags its tests
  carried; no assertion is changed, added or dropped. The full suite's
  collection stays at 9,464 and its test names are the same apart from the
  module path. The kept module must still drive its family in process: the
  pin the plan names in section 2.3 is the pin the `SLOW_MODULES` comment
  names.
- **D2: confirmed.** `trace.py --regen-evidence` for the moved cases'
  `Evidence` cells, and the one `LLR-359` `TestRefs` path, both traced
  cells: no row drifts and no sitting is owed. If the commit hook's
  no-code check refuses the new `TestRefs` path, stop and report; do not
  work around it.
- **D3: confirmed.** `test_plan_coverage` is eighth by metered CPU, its
  family keeps an in-process pin (`test_rule_sync`'s `parse_plan` and
  `split_refs` cases, with `test_plan_coverage_step`), and its case is
  `Full`; S3's heaviest-first rule takes it. The narrower per-commit cover
  of the coverage-diff rules is named in the Deliverable.
- **D4: amended.** Apply the 11 primary items together. Pull from the
  reserve shelf, in the plan's order, only if a post-move quiet reading is
  at or over 432 s; not for margin, since the spec's rule stops at 80%.
  Each pull is recorded with the reading that caused it.
- **D5: confirmed.** `max-tests` from the measured post-move count with
  about 4% headroom (the plan's rounding rule), the reason in the record;
  `cpu-seconds` and `wall-seconds` unchanged.
- **D6: confirmed.** The shared helpers stay in `test_adjudicate_act.py`
  and the `_git` sibling imports them, as `test_parent_first_git` does;
  `test_coordinator_act.py` is untouched.

The quiet-box rule binds the build too: the builder takes its three
post-move readings with nothing else running on the box, after its own test
runs (so caches are warm), each with a `typeperf` sample quoted, and quotes
any reading it discards with the reason. Ids: none.
