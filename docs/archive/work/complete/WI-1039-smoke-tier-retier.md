+++
id = "WI-1039"
title = "The smoke tier is brought back under its CPU budget by moving its heaviest cases to the full tier"
workstream = "process"
sr_refs = []
needs = []
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1039` (cut from `refactor_again` at `a62918651`) from
the single plan `docs/plans/WI-1039/plan.md` and the coordinator's answers
at its end (D1 verbatim only, D2 traced cells only, D3 the whole move of
`test_plan_coverage`, D4 the reserve shelf only at or over 432 s). The
breach was growth, not load: the tier moved. No act is owed: the spine
edits are traced cells only (below).

**Review** (round 1, over `a62918651..c20613a9d`): OpenAI Sol (low effort)
read the whole diff, ran the verbatim proof (`moved test defs: 92; kept
test defs: 276`, every syntax tree identical) and the collection comparison
(9464 node ids before and after), and collected the full suite itself
(`9464 tests collected`): APPROVE, no findings. Gemini Neon (low effort,
through the Antigravity CLI) read the prose and registry diff: APPROVE, no
findings. Nothing was fixed after the review.

**The readings before the move** (the planner's, plan section 1.1,
`scripts/check_smoke_budget.py --mode warn` on this 24-logical-CPU box,
`-n auto` = 12 workers, 4401 collected), each verdict line whole, the
`typeperf "\Processor(_Total)\% Processor Time" -sc 3` samples beside it:

1. `13.57%`, `9.63%`, `17.41%` (cold, first run in the worktree):
   `smoke budget: CPU 986.0 s vs 540 s cpu-seconds; wall 171.6 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`
2. `16.91%`, `19.11%`, `17.71%` (after three one-minute waits):
   `smoke budget: CPU 667.7 s vs 540 s cpu-seconds; wall 92.8 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`
3. `13.92%`, `21.07%`, `16.34%`:
   `smoke budget: CPU 653.8 s vs 540 s cpu-seconds; wall 94.4 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`

**The ranking.** One `-m smoke --durations=0` run shortlisted the 30
modules with the largest summed durations (87.9% of the total), and each
ran alone (`-p no:xdist`) under the step's own windows-job meter against a
0.500 s baseline (`test_dashboard_size_budget`): the plan's sections 1.3
and 1.4 hold both tables. By metered CPU the heaviest were
`test_adjudicate_act` (63.08 s net), `test_coordinator_adjudicate`
(17.55 s), `test_decision_overrule` (15.22 s), `test_session_service`
(12.81 s), `test_session_keep` (11.25 s) and `test_ruling_sync` (10.83 s).
Whole-module moves alone could not reach 432 s (plan section 2.2), so the
heavy hybrids split along their git or subprocess seam (D1).

**The moves, each family's in-process pin named** (beside each entry in
`tests/conftest.py` `SLOW_MODULES`; 253 of 4401 smoke cases leave the
tier):

- Whole: `test_coordinator_adjudicate` (65 cases; pins
  `test_judged_identity_lines` and `test_blackout_window`),
  `test_ruling_sync` (16; pins `test_parent_first` and
  `test_kitlib_spec_listing` for landing_rules, `test_generated_set` and
  `test_held_status` for integrate, `test_rule_sync` for
  check_trajectory), `test_baseline_drift` (4; pins
  `test_acceptance_model`, `test_acceptance_record`, `test_rule_sync`),
  `test_plan_coverage` (54; pin `test_rule_sync`'s `parse_plan` and
  `split_refs` cases, with `test_plan_coverage_step`).
- Split, the moved cases to a new sibling, the kept module the pin:
  `test_adjudicate_act_git` (40 defs, 48 cases; pin `test_adjudicate_act`,
  7 pure TC-368 cases), `test_decision_overrule_git` (21 defs, 27 cases;
  pin `test_decision_overrule`, 24 cases), `test_session_service_git`
  (9 defs, 10 cases; pin `test_session_service`, 49 cases),
  `test_stage_ladder_driven` (7 defs, 12 cases; pin `test_stage_ladder`,
  10 cases), `test_constrains_git` (2 defs, 2 cases; pin
  `test_constrains`, 23 cases), `test_check_resync_git` (6 defs, 6 cases;
  pin `test_check_resync`, 20 cases); and 7 defs (9 cases) appended to the
  existing `test_id_watermark_driven` (pin `test_id_watermark`, 47 cases).

Two whole moves carry some in-process cases with them, as a whole move
does: 15 of `test_coordinator_adjudicate`'s 47 defs and 3 of
`test_plan_coverage`'s 50 build no repository and spawn no process.

**The named pin gaps** (top-30 modules not moved, plan section 2.4):
`test_llr_trace_cells` (sole smoke module for `arch_tags.py`, sole smoke
evidence for TC-481 to TC-485), `test_coordinator_guard` (sole smoke
module for `kitlib.guard_hooks`), `test_usage_ingest` (the pin of
`test_usage_ingest_git`), `test_commit_hooks` (the pin of
`test_hooks_on_routes`), `test_codex_call` (the pin of
`test_codex_call_git`), `test_expected_failure` (sole pin for
`kitlib.expected_failure`) and `test_session_keep` (the pin cited for
`session_keep`, sole smoke evidence for TC-266 and TC-329; first on the
reserve shelf, not pulled).

**The narrower per-commit cover** each move leaves (plan section 3; every
moved case still runs at slice or phase close and in CI): the real-git
revision reads of committed verdicts, bindings and recorded copies in
`adjudicate_act.py`; the coordinator's adjudication launch on a linked
worktree, the sign-in probe gating and retained-session resume wiring;
the overrule's commit and merge-slot refusal on real repositories and
`check.py --ruling-sync`; the session service's record on a claimed lane
and the retired paths' whole-kit walk; the two-tree ruling sync at
pre-commit and the merge slot; drift replayed against the live
registries; `plan_coverage.py`'s command line: its coverage-diff rules
(SR and TC diff, item SRs no row cites, a test case verifying an item SR),
its exclusion rules (undeclared or reasonless exclusions, exclusions
citing a FIX, ESCALATE, unaccepted or mismatched ruling), its review-verdict
and dispute-ruling resolution (SUCCESSOR and DISMISS, rounds reusing ids)
and its malformed-input exits; the watermark's reservation records across
a git history and a merge; `check_vocab.py`'s exit codes, carve-outs and
markers as a process, and its live-repository sweep; the three-commit
routed-amendment walk of a `constrains` cell; and `check_resync.py`'s
command line on a real repository.

**The readings after the move**, on `4c34ad969` (the moves' commit), after
this build's own test runs, one after another, nothing else on the box:

1. `13.50%`, `6.42%`, `8.81%`:
   `smoke budget: CPU 393.7 s vs 540 s cpu-seconds; wall 51.0 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> within`
2. `11.08%`, `17.24%`, `15.08%`:
   `smoke budget: CPU 412.7 s vs 540 s cpu-seconds; wall 52.7 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> within`
3. The first sample read `16.15%`, `13.19%`, `26.36%`, and the next, after
   a one-minute wait, `12.55%`, `21.64%`, `28.51%`: each had a point over
   25%, so the reading waited twice. After the second wait: `19.51%`,
   `15.43%`, `11.53%`:
   `smoke budget: CPU 400.5 s vs 540 s cpu-seconds; wall 53.1 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> within`

Each tier run read `4145 passed, 3 skipped, 14 warnings`. All three sit
under 432 s (80% of `cpu-seconds`); no reading was discarded and the
reserve shelf was not pulled. After the re-stamp, `--mode enforce` read
(sample `12.15%`, `9.67%`, `21.02%`), exit 0:
`smoke budget: CPU 394.3 s vs 540 s cpu-seconds; wall 45.0 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> within`
and `smoke tier count: 4148 tests vs 4315 max-tests -> within`.
<!-- fig: cmd="python scripts/check_smoke_budget.py --mode warn" rev="4c34ad969" -->
<!-- fig: cmd="python scripts/check_smoke_budget.py --mode enforce" rev="4c34ad969 plus the [smoke-budget] re-stamp" -->

**The re-stamp.** `docs/stack.ini` `[smoke-budget]` `max-tests` 4405 ->
4315: the tier collects 4148 after the move, and 4315 is
`ceil(4148 x 1.04)` = 4314 rounded up to the next 5, about 4% headroom
(the plan's rule, never current+1), with the record in the file's
existing shape. `cpu-seconds = 540` and `wall-seconds = 600` are
unchanged.
<!-- fig: cmd="python -m pytest -q -m smoke --collect-only -p no:cacheprovider" rev="4c34ad969" -->

**Collection invariance.** The full suite collects `9464 tests collected`
after the move, as before. Compared with the planner's pre-move list
(`compare_collect.py`, the build's scratch): the test names (function
plus parameters, module path dropped) are identical, and the 114 node ids
whose path changed are each a planned move (`test_adjudicate_act` -> `_git`
48, `test_decision_overrule` -> `_git` 27, `test_session_service` -> `_git`
10, `test_stage_ladder` -> `_driven` 12, `test_id_watermark` ->
`test_id_watermark_driven` 9, `test_check_resync` -> `_git` 6,
`test_constrains` -> `_git` 2).
<!-- fig: cmd="python -m pytest --collect-only -q -p no:cacheprovider" rev="the moves' tree, committed as 4c34ad969" -->

**Verbatim (D1).** A syntax-tree comparison (`ast.dump`, docstrings and
decorators included) of every top-level function of the 13 touched modules
at `a62918651` against the tip: `moved test defs: 92; kept test defs:
276`, every test's tree identical, every helper unchanged and still in its
module (D6: the siblings import them; `test_coordinator_act.py` is
untouched). A sibling adds only imports, its docstring, the module-level
`Implements:` tag its tests carried (TC-265 on `test_session_service_git`,
TC-163 on `test_stage_ladder_driven`) and, on `test_adjudicate_act_git`,
the module's `pytestmark = env_gate_skipif("git")` its cases carried. The
stage ladder's `planted` fixture is imported by name
(`import planted as planted`), so pytest finds it and the linter reads a
re-export.

**Docstrings and one marker.** The four the plan called stale are corrected
(`test_baseline_drift`, `test_id_watermark`, `test_id_watermark_driven`,
`test_plan_coverage_shapes`), and each kept module's docstring points at its
sibling. `test_stage_ladder.py` gains `check_vocab: allow-file` in its
docstring: the file had been exempt whole only because the allow-marker
case's fixture text carried that marker, and that case moved, so
`test_this_repo_is_clean_at_the_ERROR_severity` failed on the kept module's
own examples until the marker was stated.

**Traced cells only (D2).** `trace.py --root . --regen-evidence` rewrote the
`Evidence` cells of TC-002, TC-158, TC-163, TC-172, TC-265, TC-293, TC-319,
TC-368, TC-384, TC-398, TC-401 and TC-530, and LLR-359's `TestRefs` names
`tests/test_adjudicate_act_git.py` for the held CLARITY case. No accepted
cell, `tier` cell or status moved; no id was minted; the commit hook's
`row-text-no-code` step passed. `trace.py --root . --strict` and
`check_trajectory.py --root . --strict` exited 0.

**Tests**, each module alone, `-p no:cacheprovider`, its own `--basetemp`:
the guards `test_smoke_tier` `3 passed in 0.13s`, `test_smoke_budget`
`4 passed in 8.05s`, `test_check_smoke_budget` `72 passed in 1.03s`,
`test_smoke_budget_meter` `3 passed, 1 skipped in 6.85s`,
`test_dogfood_sync` `44 passed, 1 skipped in 1.79s`, `test_import_layers`
`7 passed in 6.06s`, `test_evidence_join` `16 passed, 14 warnings in
1.91s`; then at `-n 6`: `test_adjudicate_act` `7 passed in 3.36s`,
`test_adjudicate_act_git` `48 passed in 76.53s`, `test_coordinator_act`
`45 passed in 128.28s`, `test_decision_overrule` `24 passed in 2.34s`,
`test_decision_overrule_git` `27 passed in 20.06s`, `test_session_service`
`49 passed in 4.11s`, `test_session_service_git` `10 passed in 10.13s`,
`test_coordinator_adjudicate` `65 passed in 28.18s`,
`test_adjudicator_token` `32 passed in 6.83s`, `test_ruling_sync`
`16 passed in 15.00s`, `test_intake_held_act` `31 passed in 94.79s`,
`test_intake_settled` `27 passed in 71.52s`, `test_baseline_drift`
`4 passed in 4.63s`, `test_plan_coverage` `54 passed in 4.45s`,
`test_plan_coverage_shapes` `1 passed in 2.07s`, `test_id_watermark`
`47 passed in 2.42s`, `test_id_watermark_driven` `10 passed in 14.42s`,
`test_stage_ladder` `10 passed in 0.44s` and `test_stage_ladder_driven`
`12 passed in 7.66s` (after the marker above; before it, `1 failed, 11
passed`), `test_constrains` `23 passed in 3.72s`, `test_constrains_git`
`2 passed in 5.12s`, `test_check_resync` `20 passed in 1.57s`,
`test_check_resync_git` `6 passed in 5.74s`, `test_module_size_ratchet`
`4 passed in 2.22s`, `test_complexity_ratchet` `1 passed in 1.36s`, and
the text-scanning guards `test_env_gates` `24 passed in 4.88s`,
`test_blackout_isolation` `14 passed in 1.75s`, `test_dependency_ledger`
`5 passed in 1.93s`, `test_generated_newlines` `10 passed in 2.15s`.
<!-- fig: cmd="python -m pytest -q [-n 6] -p no:cacheprovider --basetemp D:/rt1039/pt/<module> tests/<module>.py, one module at a time, the modules named" rev="the moves' tree, committed as 4c34ad969" -->
Last, `run_menu.py smoke` over the close-out tree exited 0, its tier run
`4145 passed, 3 skipped, 14 warnings in 46.08s` and its warn reading (not
one of the three above)
`smoke budget: CPU 410.9 s vs 540 s cpu-seconds; wall 46.7 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> within`.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="4c34ad969 plus the re-stamp and this close-out" -->

**Red on the base too, outside this row:** `ruff check project-trajectory/scripts
tests` reports one F401 in `tests/test_migrate_vocabulary_record.py`,
unchanged since `a62918651`; `check_doc_refs.py --strict` (the plan's
section 6.5 command) exits 1 on the same 260 dangling references at the
base and here; `check_figures.py --strict` exits 1 on 38 figures in other
files. `ruff format --check` and `check_complexity.py --mode enforce`
pass.

## Context

Filed on trunk on 2026-11-21 at the operator's direction (queue-drill
HANDOFF §3.4), from WI-1019's commit checks. The operator asked why
iteration is slow; the per-commit smoke tier is where a builder waits.

CLAUDE.md: the smoke tier's CPU seconds and wall time are only reported at
the commit; `run.cmd audit` judges them against `docs/stack.ini`
`[smoke-budget]`, and "a breach is filed as a re-tier row, never charged to
the lane that ran it". This is that row.

**The readings.** WI-940 stamped the budget on 2026-10-21 on this
24-logical-CPU workstation (`-n auto`, 12 workers): quiet, about 335 CPU
seconds and 55 seconds wall; loaded by two concurrent tier runs, about 425
CPU seconds and 105 seconds wall; `cpu-seconds = 540` is the highest loaded
reading plus 25%. WI-1019's `run_menu.py smoke` on 2026-11-21 read 1,014.6
CPU seconds and 351 seconds wall for 3,698 passed and 3 skipped, against
`max-tests = 3720`. The test count rose about 9% since the stamp; the CPU
rose about threefold. Part of that reading may be load (the coordinator ran
reviewer sessions beside it), so this row measures before it moves anything.

**The rule it keeps.** Heavy cases live in `tests/conftest.py`
`SLOW_MODULES`, and every script family keeps an in-process pin in the smoke
tier (CLAUDE.md, "Self-test before claiming done"). A module moves to the full
tier only with a named in-process pin for its script family, recorded beside
its `SLOW_MODULES` entry as the existing entries do.

**Scope answers.** S1: one deliverable, the tier back under budget; the
measurement and the moves land together, since a move without its reading
cannot be judged. S2: no file gains authority; the budget step stays
warn-only at the commit. S3: the candidate set is closed: the smoke tier's
modules ranked by their measured CPU, taken heaviest first; a module with no
in-process pin for its family is not moved, and the gap is named in the
Deliverable. S4: `planmode = "single"`: the moves are an empirical selection
over the measured modules and their pins, so the plan records the readings
and the chosen set before any move. S5:
no change to any script or its behaviour; only test-tier membership. S6:
nothing waits.

## Done-when

- [x] The budget step's own reading (`check_smoke_budget.py --mode warn`)
      is taken three times on a quiet box (no other test run, no reviewer
      sessions launched), and quoted in the Deliverable.
- [x] Per-module CPU is measured, not inferred from elapsed time: one
      `pytest -m smoke --durations=0` run shortlists the 30 modules with
      the largest summed durations, and each shortlisted module is then run
      alone (`pytest -m smoke -p no:xdist <module>`) under the budget step's
      own process-tree meter (on Windows the job object of `kitlib.winjob`,
      descendants and exited processes included; elsewhere
      `getrusage(RUSAGE_CHILDREN)`). The ranking is by that CPU reading,
      quoted per module in the plan.
- [x] If the quiet readings are under `cpu-seconds`, the Deliverable says
      the breach was load, and nothing moves. Otherwise the heaviest
      modules move to `SLOW_MODULES`, each with its family's in-process pin
      named, until three quiet readings sit under 80% of `cpu-seconds`.
- [x] `max-tests` and `[smoke-budget]`'s comments are re-stamped from the
      new collection and readings, in the file's existing record shape; the
      budget value itself is not raised.
- [x] The full unfiltered suite still collects every moved case, and
      `test_dogfood_sync`, `test_import_layers` and the budget step's own
      tests pass.
