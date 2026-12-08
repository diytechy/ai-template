# WI-1113 build record

The builder's record for WI-1113 (this repository's test tiers move onto the
template's opt-in smoke marks; the smoke budget's bookkeeping retires), built
on `maint/wi-1113` from `c1c09f8e3` against [the plan](plan.md) and the
coordinator's answers D1 to D8 at its end. Scratch, scripts and raw outputs are
under `D:/rt1113/` (outside the repository). Every pytest run below used
`-p no:cacheprovider` and a `--basetemp` under `D:/rt1113/pt/`.

## Where the plan was wrong about the code, or this build departs from it

- **Heavy fixtures.** The plan says no marked module's tests take the
  `scaffold`, `hooked_checkout` or `claimed_lane` fixtures. Only `scaffold` is a
  pytest fixture; the other two are `tests/conftest.py` helpers a test calls.
  No marked module takes any of the three as a parameter, but six marked
  modules call the helpers: `test_accounts`, `test_adjudicator_token`,
  `test_blackout_window`, `test_coordinator_guard` and `test_session_service`
  call `hooked_checkout`, and `test_session_keep` calls `claimed_lane`. All
  six were in the smoke tier under the retired list, which D1 takes as the
  initial application's record, so they are marked. The successor guard's
  heavy-fixture test checks parameters (the plan's test 3); a check of the
  helpers' calls would fail on these six today and was not added. Named for
  the coordinator.
- **The subprocess check (D6).** Not added: 15 of the 89 marked modules
  import the subprocess module today (`test_acceptance_record`,
  `test_adjudicate_act`, `test_agent_route`, `test_blackout_window`,
  `test_check_iterate`, `test_constrains`, `test_decision_overrule`,
  `test_expected_failure`, `test_landing_checks`, `test_migrate_carrier`,
  `test_policy_one_home`, `test_schedule`, `test_session_keep`,
  `test_spine_carrier`, `test_stage_ladder`).
- **The marking rule is stated once**, beside the marker in the root
  `pytest.ini`, in D1's forward wording; `tests/conftest.py` points there
  rather than restating it.

## Commit 1: the opt-in marks, the static reader, both pytest.ini files, the guards, the tier token, LLR-260 and TC-255

**What changed.**

- `tests/conftest.py`: `SLOW_MODULES` and the collection hook's tier marking
  are gone. `smoke_tier_for(stem, tests_dir)` reads a module's top-level
  `pytestmark` from its source (the smoke mark bare, called, or in a list or
  tuple) and answers `smoke` or `full`; a missing or unreadable module is
  `full`. The collection hook adds the `canary` mark and nothing else.
- Root `pytest.ini`: the template's four markers (`slow` retired, D3) and the
  marking rule beside them (D1, forward wording).
- The marks, applied from the live registry by `D:/rt1113/mark_smoke.py`
  (report mode prints the selection; apply mode writes it). Its selection:
  live Smoke cases (Accepted or Drafted) cite 121 test modules; 33 are in the
  retired list at `c1c09f8e3` (heavy, unmarked); 88 are light, plus the
  partition guard: 89 marked modules. 87 were edited by the script (84 a new
  `pytestmark = pytest.mark.smoke` at the module head, 30 of them also gaining
  `import pytest`; 3 merged into an existing `pytestmark` list:
  `test_adjudicate_act`, `test_adjudicator_token`, `test_session_keep`;
  `test_adjudicate_act` gained `import pytest` by hand after ruff named it);
  `test_test_evidence` was already marked and `test_smoke_tier` was written
  marked. In `test_check_iterate` and `test_landing_checks` the mark is the
  only edit, at the module head.
- `tests/test_smoke_tier.py`: the successor partition guard, five tests (the
  plan's section 5, under its names).
- `project-trajectory/scripts/kitlib/spine.py` `tier_findings` (D4-A): the
  non-smoke token is `full`; the Full advisory reads "none of its evidence is
  full-only". `tests/test_evidence_join.py` binds its live tier function to the
  static reader and its literal tables say `full`.
- `project-trajectory/pytest.ini`: the inverse-pairing comment is gone
  (comment only). `project-trajectory/RESYNC_PACK.md`: one entry anchored
  `[since c1c09f8e3]` for both shipped files.
- LLR-260 (`detail`, `rationale`) and TC-255 (`method`, `expected`), text only,
  by `D:/rt1113/rows_commit1.py` (byte-exact cell replacement, every other
  cell asserted unchanged through `tomllib`); `trunk_step.py --regen` then
  refreshed `PROJECT_STATE.html`, `docs/open-items.html`,
  `docs/ratify/CURRENT.md` and `docs/stage`.

**Red first** (the new guard against the opt-out conftest, before the reader):

```
FAILED tests/test_smoke_tier.py::test_unmarked_module_defaults_to_full_tier
FAILED tests/test_smoke_tier.py::test_smoke_mark_reader_handles_single_list_tuple_and_unmarked
FAILED tests/test_smoke_tier.py::test_collection_hook_adds_only_canary_never_a_tier_marker
3 failed, 2 passed in 4.39s
```

(`assert 'slow' == 'full'` for `test_bootstrap`; `TypeError: smoke_tier_for()
takes 1 positional argument but 2 were given`; `assert ['slow', 'canary'] ==
['canary']`. The two that passed are invariants the old tiering also met.)

**Checks run before the commit.**

- `trace.py --root . --regen-evidence`: `trace: every evidence cell is current`.
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=142 LLR=394
  TC=474 orphans=0 integrity=0 ...`.
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1116 work item(s), 993 done (89%), 37 cancelled, graph acyclic).`
- `scripts/check_resync.py`: `check_resync: OK, 2 shipped path(s) changed;
  entry anchored at c1c09f8e319abf4cdd3215e1dc4e98c8fea39af3`.
- The no-code standing view (`row_text_gate.standing_findings`): no finding on
  LLR-260.
- `run_menu.py iterate`: `iterate: WIDE - pytest.ini is shared by every test`;
  `smoke tier | 3140 passed, 7 warnings in 161.34s`; `canary set | 16 passed
  in 56.19s`; `iterate: passed in 220.2s wall.`
- 53 modules at `-n 6`: the spine-linked and importing tests of
  `kitlib/spine.py` (`trace.py --tests-for` plus a grep of the importers), the
  guard and the evidence join, the readers of either `pytest.ini`
  (`test_check_iterate`, `test_profile`, `test_bootstrap`), the whole-tree
  tests (`test_dogfood_sync`, `test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_ci_tier_declaration`, `test_resync_pack`),
  `test_smoke_budget` (the membership ratchet still standing: 3140 within
  4315) and `test_cpu_cap`: `1890 passed, 2 skipped, 7 warnings in 2473.49s`.
  The seven warnings are the evidence join's Full advisories: TC-024, TC-025,
  TC-035, TC-036, TC-055, TC-059, TC-091 (the plan's seven).

**Breakage proofs** (after the commit, on its clean tree; `D:/rt1113/breakage.py
c1`: each a one-line byte-exact replace, the one test run alone, the file
restored, `git status` clean after each):

```
BREAK tests/conftest.py : 'return "smoke" if _marks_smoke_at(str(path), stamp) else "full"' -> '... else "smoke"'
  RUN  tests/test_smoke_tier.py::test_unmarked_module_defaults_to_full_tier
  GOT  1 failed in 0.40s | E           AssertionError: test_bootstrap
BREAK tests/conftest.py : 'marks = value.elts if isinstance(value, (ast.List, ast.Tuple)) else [value]' -> 'marks = [value]'
  RUN  tests/test_smoke_tier.py::test_smoke_mark_reader_handles_single_list_tuple_and_unmarked
  GOT  1 failed in 0.32s | E           AssertionError: test_list
BREAK tests/test_frame_rules.py : 'def test_crossing_systems_of_no_frame_is_empty():' -> '...(scaffold):'
  RUN  tests/test_smoke_tier.py::test_every_smoke_marked_module_has_no_heavy_fixture
  GOT  1 failed in 3.57s | E       AssertionError: ["test_frame_rules.py::test_crossing_systems_of_no_frame_is_empty takes ['scaffold']"]
BREAK tests/test_bootstrap.py : 'import pytest' -> 'import pytest; SMOKE = pytest.mark.smoke'
  RUN  tests/test_smoke_tier.py::test_smoke_marks_are_module_level_so_path_tiering_stays_exact
  GOT  1 failed in 5.60s | E       AssertionError: ['test_bootstrap.py:11']
BREAK tests/conftest.py : 'if item.nodeid in CANARY:' -> 'if item.add_marker("smoke") or item.nodeid in CANARY:'
  RUN  tests/test_smoke_tier.py::test_collection_hook_adds_only_canary_never_a_tier_marker
  GOT  1 failed in 0.37s | E       AssertionError: assert ['smoke', 'canary'] == ['canary']
BREAK tests/test_frame_rules.py : 'pytestmark = pytest.mark.smoke' -> 'pytestmark = []'
  RUN  tests/test_evidence_join.py::test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier
  GOT  1 failed, 7 warnings in 3.95s | E           Failed: 1 accepted Smoke test case(s) have no evidence in the smoke tier. ...
BREAK project-trajectory/scripts/kitlib/spine.py : 'elif tier == "Full" and "full" not in tiers:' -> '... "slow" not in tiers:'
  RUN  tests/test_evidence_join.py::test_a_full_case_with_slow_evidence_or_a_release_case_is_silent
  GOT  1 failed in 0.48s | E       AssertionError: assert ([], ['TC-001...t_heavy.py)']) == ([], [])
```

(The first commit attempt stopped at the hook's format step: `ruff format`
wanted the evidence join's failure message on one line. Reformatted, its
module re-run, `16 passed, 7 warnings in 5.73s`, and committed with the hook
passing.)

## Commit 2: the retirements, TC-374 with its moved test, the twelve Full cases and TC-431, the comment cleanup

**What changed.**

- Deleted: `scripts/check_smoke_budget.py`, `tests/test_smoke_budget.py`,
  `tests/test_check_smoke_budget.py`, `tests/test_smoke_budget_meter.py`.
- `docs/stack.ini`: `[smoke-budget]` removed whole (1,012 lines, its stamp
  history kept in git at `c1c09f8e3`); `[run] smoke` ends with `python -m
  pytest -q -n auto -m smoke` in place of the budget step; `[run] audit` is
  the ruled-cover report alone; both `desc` lines say so.
- **`[step:smoke]` is kept, not deleted (a departure from the plan).** Its
  command runs the tier directly (`{py} -m pytest -q -n auto -m smoke`) and
  its paths drop the retired script. Reasons: the spec names the budget step
  in `[run] smoke` for removal, not the harness's smoke step; the step is a
  tier run, not budget bookkeeping; deleting it would make TC-304 (Accepted,
  Smoke: "assert all four sensors cover their code, baseline, script and
  config inputs") false, a row the plan did not list; and WI-1032's queued
  spec still plans `[step:smoke]`'s TOML shape. `tests/test_step_path_trigger.py`'s
  smoke sensor inputs are now `pytest.ini` and `tests/conftest.py`.
- `.github/workflows/test.yml`: the smoke-budget job and the comment naming
  it are gone. `tests/test_bootstrap.py` expects at least the test and gate
  jobs.
- The moved test: `test_a_joined_job_counts_an_exited_grandchild` moved
  verbatim from the retired meter module to `tests/test_kitlib_winjob.py`
  with the two strings it reads and its Windows-only mark. The meter module's
  other three cases drove the retired step and retire with it.
- Readers the plan named: `tests/test_ruled_open_item_cover.py` (the audit
  case renamed, asserting the audit is the report alone),
  `tests/test_stack_profile.py` (the budget's reader site, nine cells, gone;
  the ruled-cell count 17 to 16, renamed), `tests/test_check_iterate.py`
  (three lines: the synthetic helper name is `CANARY`, and the lints are
  asserted to hold no pytest step), `scripts/check_resync.py`,
  `project-trajectory/scripts/kitlib/winjob.py` (docstring, shipped: the
  RESYNC entry names it), `project-trajectory/scripts/check_dupes_census.py`
  (comments; not shipped), the root `conftest.py` (prose; the private job
  mode stays, `tests/test_cpu_cap.py` pins it) and `tests/conftest.py` (one
  comment).
- **A reader the plan missed:** `tests/test_cpu_cap.py` collected
  `tests/test_smoke_budget.py` as its repo-test probe; it now collects
  `tests/test_smoke_tier.py`.
- D8: the prose of 77 test modules no longer names the retired list (`D:/rt1113/d8_edits.py`,
  80 byte-exact edits), plus four stale "slow tier"/"membership budget"
  phrases.
- Rows, text only, by `D:/rt1113/rows_commit2.py`; `trace.py
  --regen-evidence` then rewrote TC-374's evidence (the moved test in, the
  three retired out):
  - **TC-374** (`method`, `expected`): the test names and `kernel32` scrubbed
    to contract terms; the clause "excluding an outside process" cut, since
    its one test drove the retired step's reading, which no code now takes;
    the dangling `IF-302:` label (no such interface row exists) dropped.
  - **The twelve Full cases** (`method`): TC-212, TC-230, TC-231, TC-234,
    TC-238, TC-239, TC-243, TC-249, TC-250, TC-252, TC-254, TC-257. The
    retired phrase "in a module registered as slow" (TC-257: "in modules")
    is **cut, not reworded to "in the full tier"** as the plan proposed: no
    test drives where a case's module is tiered (row rule 2), the tier cell
    already says Full, and the registration's code is gone (row rule 3).
    Inherited code names scrubbed (row rule 1): TC-238's two function names
    (`accepted_risk_state`, `observation_evidence_findings`) become "the
    observation rules' accepted-risk reading" and "that composition";
    TC-254's backticked `needs` and its `docs/work` path become "needs line"
    and "work-item tree".
  - **TC-431** (`method`, `expected`), **a row the plan missed**: it read
    "the smoke budget step in enforce mode follows it" and "the audit runs it
    ahead of the budget step". With the step retired it says the audit's one
    step runs the report alone; `docs/stack.ini's [run] audit line` became
    "the declared audit action". D5's reason (a row would otherwise state
    what no longer exists) applies to it unchanged, so it joins the sitting's
    list, flagged for the coordinator.

**Checks run before the commit.**

- `trace.py --root . --regen-evidence`: `trace: evidence regenerated for TC-374`.
- `trunk_step.py --root . --regen`: every view `ok`.
- `trace.py --root . --strict`: exit 0; `check_trajectory.py --root . --strict`:
  exit 0, `check_trajectory: clean (1116 work item(s), 993 done (89%), 37
  cancelled, graph acyclic).`; `scripts/check_resync.py`: `check_resync: OK,
  3 shipped path(s) changed; entry anchored at
  c1c09f8e319abf4cdd3215e1dc4e98c8fea39af3`.
- Whole-suite collection (syntax and import of every edited module):
  `9485 tests collected in 14.72s`.
- `run_menu.py iterate`: `iterate: WIDE - tests/conftest.py changed outside
  a named helper`; `smoke tier | 3140 passed, 7 warnings in 54.03s`; `canary
  set | 16 passed in 27.26s`; `iterate: passed in 82.4s wall.`
- `run_menu.py smoke` (the new chain): exit 0, `3140 passed, 7 warnings in
  49.99s`. `run_menu.py audit`: exit 0, `gen_open_items: ruled-item cover: 0
  finding(s), warn-only`. `check.py --list`: `smoke [product] [>=DevStg-Tests]
  ...python.exe -m pytest -q -n auto -m smoke`.
- 51 modules at `-n 6`: the modules holding the tests tagged with every case
  this commit touches (TC-212, 230, 231, 234, 238, 239, 243, 249, 250, 252,
  254, 257, 374, 431, among them `test_verdict_record`,
  `test_consolidate_close`, `test_integrate`, `test_intake`,
  `test_done_when_blessing`, `test_agent_loop_review`, `test_bootstrap`), the
  readers of the live `docs/stack.ini` and the workflow, the importers of
  `kitlib/winjob.py`, `scripts/check_resync.py`, `check_dupes_census.py` and
  the root conftest, and the whole-tree tests: `2345 passed, 4 skipped, 7
  warnings in 2424.45s`.

**Breakage proofs for commit 2's changed assertions** (`D:/rt1113/breakage.py c2`,
on its clean tree):

```
BREAK docs/stack.ini : 'audit = python project-trajectory/scripts/gen_open_items.py --ruled-cover' -> '... --ruled-cover && python -m pytest -q -m smoke'
  RUN  tests/test_ruled_open_item_cover.py::test_the_audit_runs_the_ruled_cover_report
  GOT  1 failed in 0.25s | E       AssertionError: ['python project-trajectory/scripts/gen_open_items.py --ruled-cover', 'python -m pytest -q -m smoke']
BREAK docs/stack.ini : 'paths = ... pyproject.toml pytest.ini requirements-dev.txt .coveragerc' -> 'paths = ... pyproject.toml requirements-dev.txt .coveragerc'
  RUN  tests/test_step_path_trigger.py::test_repo_sensors_include_their_inputs
  GOT  1 failed in 0.20s | E               AssertionError: ('smoke', 'pytest.ini')
```

## Commit 3: the prose says what the tiers now are, and the byte re-stamps

**What changed** (`D:/rt1113/c3_edits.py`, byte-exact; the two agent copies
of each skill file copied byte for byte from the kit's source):

- `CLAUDE.md`'s self-test paragraph: the widening names `run.cmd smoke` and
  "the opt-in `smoke` marks". 7,773 to 7,759 bytes (-14; cap 8,500).
- `byte-budget-guard` (three copies): the `CLAUDE.md` row re-stamped (7,759,
  2026-12-07, "-14: WI-1113 ...") and the skill's own row re-measured to its
  new size, 4,655 to 4,607 (cap 5,000).
- `session-protocol` §3 (three copies): `run.cmd smoke` is the strict lints
  then the smoke tier; tiering is opt-in by the rule beside the marker; no
  budget caps the tier.
- `coordinator-cycle` recipes (three copies): the "never fold parametrized
  cases to stay under `max-tests`" brief line and the "count the tier against
  `max-tests` and re-stamp" bullet are deleted (each existed only for the
  ceiling); the act-turn note says an accepted Smoke case with no smoke-marked
  evidence fails the evidence join and how to fix it; the TC-tier check reads
  the evidence modules' marks; the smoke-checks bullet says the run is the
  lints then the opt-in tier, with no budget and the audit the report alone.
- The queue-drill hand-off's §9 gotcha: no membership budget since WI-1113.
- `docs/registry-machinery-reference.md` §9.2: the `[smoke-budget]` paragraph
  becomes one saying this repo tiers its suite the same way, with no budget.
- `docs/process.toml`'s `[required-checks]` comment: "its opt-in smoke tier".
- The skill files are not shipped (`scope: this-repo`, excluded by the
  delivery inventory), so they need no RESYNC entry; `check_resync` still
  counts three shipped paths.

**Checks run before the commit.**

- `run_menu.py iterate` (not widened: 13 changed paths, 22 test files named
  by them plus the canary set): `tests | 1464 passed, 1 skipped in 170.00s`;
  `check_resync: OK, 3 shipped path(s) changed`; `check_docs: OK - 3900
  doc(s), 3930 intra-repo link(s), 0 broken.`; `trace.py --strict` and
  `check_trajectory.py --strict` ok; `iterate: passed in 170.6s wall.`
- The whole-tree tests not in that selection, with the recipes' and the
  reference's other readers (`test_import_layers`, `test_complexity_ratchet`,
  `test_ci_tier_declaration`, `test_evidence_join`, `test_resync_pack`,
  `test_smoke_tier`, `test_adoption_record`, `test_disposition_adoption`,
  `test_mapping_purpose`, `test_blackout_window`,
  `test_dashboard_size_budget`): `294 passed, 7 warnings in 135.17s`.
- `tests/test_bootstrap.py -k "byte_caps or size_budget or baselines"`:
  `3 passed, 73 deselected in 0.12s`.

## Commit 4: the close-out

**What changed.** The spec gains its `## Deliverable` (before `## Context`)
with its seven Done-when boxes ticked, moves to
`docs/archive/work/complete/` by `spec_move.py`, and its `specref` is
cleared; `check_docs.py --root .`: `check_docs: OK - 3900 doc(s), 3932
intra-repo link(s), 0 broken.` The log fragment is
`docs/log.d/WI-1113-repo-tiers-opt-in.md`. `trunk_step.py --regen` refreshed
`PROJECT_STATE.html`, `docs/stage` and `docs/status.md` (the row leaves the
queue). No test module changes in this commit, so the after list below,
collected at `fddf94006`, is the final commit's.

**The collection proof** (Done-when 5). Before: `c1c09f8e3`'s tree (the
planner's `D:/rt1113/co_all.txt` and this build's `D:/rt1113/before_all.txt`
hold the same 9,572 node ids). After: `fddf94006`. Both by `python -m pytest
--collect-only -q -p no:cacheprovider -p no:xdist`, node ids diffed by
`D:/rt1113/coll_diff.py`, which enumerates each difference against the plan's
section 6:

```
9485 tests collected in 4.89s
3140/9485 tests collected (6345 deselected) in 4.92s
before: 9572 node ids; after: 9485 node ids
removed: 95 (before - after); added: 8 (after - before)
removed, enumerated against the plan's section 6:
    73  tests/test_check_smoke_budget.py
     1  tests/test_ruled_open_item_cover.py::test_the_audit_runs_the_report_before_the_budget_step
     4  tests/test_smoke_budget.py
     4  tests/test_smoke_budget_meter.py
     1  tests/test_smoke_tier.py::test_slow_modules_are_real_test_files
     1  tests/test_smoke_tier.py::test_tiering_is_total_smoke_or_slow
     1  tests/test_smoke_tier.py::test_wi277_split_modules_stay_slow
     9  tests/test_stack_profile.py check_smoke_budget._profile cells
     1  tests/test_stack_profile.py::test_the_ruled_read_changes_move_exactly_seventeen_cells
added, enumerated against the plan's section 6:
     1  tests/test_kitlib_winjob.py::test_a_joined_job_counts_an_exited_grandchild
     1  tests/test_ruled_open_item_cover.py::test_the_audit_runs_the_ruled_cover_report
     1  tests/test_smoke_tier.py::test_collection_hook_adds_only_canary_never_a_tier_marker
     1  tests/test_smoke_tier.py::test_every_smoke_marked_module_has_no_heavy_fixture
     1  tests/test_smoke_tier.py::test_smoke_mark_reader_handles_single_list_tuple_and_unmarked
     1  tests/test_smoke_tier.py::test_smoke_marks_are_module_level_so_path_tiering_stays_exact
     1  tests/test_smoke_tier.py::test_unmarked_module_defaults_to_full_tier
     1  tests/test_stack_profile.py::test_the_ruled_read_changes_move_exactly_sixteen_cells
unexpected removed: none
unexpected added: none
```

The smoke tier: 3,140 tests in 89 modules (4,221 in 150 modules before).
Nothing unenumerated.

**The zero-reader proof** (Done-when 4). Over the live code, configuration
and instructions:

```
$ git grep -n -E "SLOW_MODULES|smoke-budget|smoke_budget|max-tests|check_smoke_budget" -- tests/ scripts/ project-trajectory/scripts/ conftest.py pytest.ini project-trajectory/pytest.ini docs/stack.ini docs/process.toml .github/ CLAUDE.md .claude/ .agents/ project-trajectory/skills/
$ echo $?
1
```

Over the whole tree, history excluded (`OPERATOR_SCRATCHPAD.md`,
`PROJECT_STATE.html`, `docs/archive/`, `docs/reviews/`, `docs/log.md`,
`docs/log.d/`, `docs/decisions/`, `docs/decisions-for-review-*`,
`docs/iteration/`, `docs/handbacks/`, `docs/handoff-*`, `docs/work/handback/`,
`docs/ratify/`, `docs/plans/`, `docs/ai-template-redesign-*/`,
`docs/requirements/open-items.toml`, `docs/specs/`, `docs/status.md`,
`project-trajectory/RESYNC_PACK.md`, this spec), `git grep -c` names four
files, none a reader:

```
docs/open-items.html:1
docs/work/queued/WI-1030-arch-audit-builds.md:1
docs/work/queued/WI-1032-stack-ini-into-process-toml.md:4
project-trajectory/prompts/worker.template.md:1
```

`docs/open-items.html` is generated: TC-374's re-accept card shows its
accepted evidence struck through until the sitting. WI-1030 (line 37) and
WI-1032 (lines 21, 24, 39, 74) are the stale lines D7 leaves to the
coordinator. `worker.template.md:35` is a past-tense dispatcher note in an
HTML comment, left by D8.

**Other checks.** `check_figures.py --root . --strict` reports the same 41
pre-existing findings with and without this commit's files, none in them.
`gen_open_items.py --check`: `open-items view up to date.`
`run_menu.py iterate`: `iterate: no test - the change is records or
lint-held state`; `check_resync: OK, 3 shipped path(s) changed`;
`check_docs: OK - 3901 doc(s), 3935 intra-repo link(s), 0 broken.`;
`trace.py --strict` ok; `check_trajectory: clean (1116 work item(s), 994 done
(89%), 37 cancelled, graph acyclic).`; `iterate: passed in 12.7s wall.`
`run_menu.py smoke` (the lints, then the opt-in tier): exit 0, `3140 passed,
7 warnings in 51.69s`.

## Commit 5: the coordinator's rulings, and two fixes

**The rulings** (2026-12-07, on the builder's report; recorded in the
Deliverable's departures): TC-431 amended, confirmed (16 rows to the
sitting); `[step:smoke]` kept, running the tier directly, confirmed; the
twelve `Full` cases' phrase cut and TC-238's and TC-254's code names
scrubbed, confirmed; the six marked modules that call the hooked-checkout or
claimed-lane helpers accepted as light under the initial application; D6's
subprocess check not added, confirmed.

**The rule's sentence beside the marker** (root `pytest.ini`) now says what
the partition guard checks (no test takes the scaffold, hooked-checkout or
claimed-lane fixture as a parameter) and leaves the rest (no subprocess- or
git-driven end-to-end flow) to the author's judgement at marking time,
naming the first application's use of the retired classification. The
Deliverable lists the six helper-calling modules beside the 33 heavy ones.

**Fix A: test docstrings say which tier a module is in.** Each module below
said that it, or a sibling module, kept a test "in the (per-commit) smoke
tier" where the module is unmarked under the new rule; each now says the
module runs in the full tier, or drops the tier claim (`D:/rt1113/fixA_edits.py`,
26 byte-exact edits over 24 files):

- unmarked modules, about themselves: `test_assumption_gate_absent`,
  `test_check_figures_rules`, `test_check_need_form_rules`,
  `test_commit_floor_census`, `test_coordinator_adjudicate` (a test's
  docstring), `test_disposition_adoption`, `test_gen_open_items_render`,
  `test_gen_trajectory_splice`, `test_generated_freshness_census`,
  `test_handback_records`, `test_held_rung_doctrine`, `test_plan_pass`,
  `test_stage_event_detectors`, `test_trunk_step_plan`,
  `test_verdict_rollup_render`;
- unmarked modules, about an unmarked sibling: `test_baseline_drift`
  (`test_acceptance_model`), `test_check_coverage_driven`
  (`test_check_coverage`), `test_dogfood_widening` (`test_dogfood_sync`),
  `test_gen_open_items` (`test_gen_open_items_render`),
  `test_generated_freshness_wiring` (`test_generated_freshness_census`, two
  places), `test_review_brief_git` (`test_review_brief`), `test_trunk_step`
  (`test_trunk_step_plan`);
- marked modules whose stated reason no longer held: `test_schedule` ("in
  the smoke tier by default" is now "by its mark") and `test_blackout_window`
  (a comment gave the retired membership budget as its reason; dropped).

Left as they are, because still true: a marked module saying it is in the
smoke tier (for example `test_constrains`, `test_flag_axis`,
`test_llr_trace_cells`), and an unmarked module naming a marked sibling as
the smoke-tier pin (`test_frame_system`, `test_id_watermark_driven`,
`test_mapping_purpose_cli`, `test_plan_coverage_shapes`, `test_prompts_driven`,
`test_rule_sync_driven`, `test_trace_hats_driven`, `test_traj_parse`) or
saying it runs outside the smoke tier.

**Fix B: the marking script.** Its text is Appendix A below, byte for byte
as run, so the selection is reproducible from the repository alone (from the
worktree root, `python <script> report` prints it; at this branch's tip it
still prints `live Smoke cases cite 121 test modules`, `heavy (in the retired
opt-out list at c1c09f8e3): 33`, `light (marked): 88; plus the partition
guard -> 89 marked modules`).

**Checks run before the commit.**

- The 24 modules whose docstrings changed, at `-n 6`: `499 passed in
  97.22s`; `ruff format --check` on them: `24 files already formatted`.
- `run_menu.py iterate`: `iterate: WIDE - pytest.ini is shared by every
  test`; `smoke tier | 3140 passed, 7 warnings in 54.85s`; `canary set | 16
  passed in 30.20s`; `check_resync: OK, 3 shipped path(s) changed`;
  `check_docs: OK - 3901 doc(s), 3935 intra-repo link(s), 0 broken.`;
  `iterate: passed in 86.4s wall.`
- `trace.py --root . --strict`: exit 0; `check_trajectory.py --root .
  --strict`: exit 0, `check_trajectory: clean (1116 work item(s), 994 done
  (89%), 37 cancelled, graph acyclic).`

## Commit 6: review round 1

**The round** (range `c1c09f8e3..99d2d80b5`): Sol (`gpt-6.1-sol`, low, via
`codex exec`, in two halves) code half APPROVE; Neon (`gemini-4-neon-low`,
via `agy`) APPROVE; Sol docs half two MINORs:

1. `coordinator-cycle` recipes (three copies), the TC-tier bullet: "every
   cited arm runs" contradicted LLR-260 and its mixed-evidence test (one
   smoke item suffices). **Coordinator's ruling:** state LLR-260's rule and
   name that row as its home; keep the check-the-marks advice. The bullet now
   reads: a `Smoke` TC needs at least one evidence test in a smoke-marked
   module (an error otherwise), and a TC citing only tests in unmarked
   modules is `Full`. No watched copy changes size, so no byte re-stamp.
2. TC-374: CPU-time summation and exited-descendant accounting exceeded its
   parents SR-238 and LLR-026. **Coordinator's ruling:** `job_cpu_seconds`
   and `create_joined_job` in `project-trajectory/scripts/kitlib/winjob.py`
   (no `Implements:` line on either) had no caller but tests once the budget
   meter retired, so by the standing ruling that code and tests serving no
   requirement are cut (B5) both are removed, with
   `test_the_cpu_reader_sums_user_and_kernel_time` and the moved
   `test_a_joined_job_counts_an_exited_grandchild`; `_accounting`, the query
   the active-process reader makes, stays. The module docstring no longer
   describes them. TC-374's `method` and `expected` are scoped to SR-238 and
   LLR-026 (the helpers import without the kernel library, the session
   reaches the shared declarations, the active-process reader governs the
   tree-end bound); `trace.py --regen-evidence` rewrote its evidence to the
   two job-helper tests and the two tree-end tests. The RESYNC entry says the
   two helpers are removed and that an adopter calling them keeps its own
   copy. `tests/test_kitlib_winjob.py` is back to its `c1c09f8e3` text less
   the CPU-reader case.

**No other caller** (the grep, history excluded only by reading the hits):

```
$ git grep -n -E "job_cpu_seconds|create_joined_job" -- . ':!docs/iteration/**' ':!docs/archive/**' ':!docs/reviews/**'
docs/decisions/wi-940.toml:36, :64          (WI-940's decisions record)
docs/handoff-2026-10-21b-leg08-coordinator.md:109-110   (a dated hand-off)
docs/plans/WI-1113/plan.md:471, :600         (this row's plan)
docs/plans/WI-940/critique-2.md:19, docs/plans/WI-940/plan.md (11 lines)   (WI-940's plan)
project-trajectory/RESYNC_PACK.md:9487-9488  (WI-940's own entry, history)
```

No kit script, repository script, test, template or registry names either
function; the only code hits before the change were the definitions and the
two tests.

**The collection proof, updated** (`D:/rt1113/coll_diff.py`, now also
enumerating the round's ruling):

```
before: 9572 node ids; after: 9483 node ids
removed: 96 (before - after); added: 7 (after - before)
removed, enumerated against the plan's section 6:
    73  tests/test_check_smoke_budget.py
     1  tests/test_kitlib_winjob.py::test_the_cpu_reader_sums_user_and_kernel_time  (review round 1 ruling)
     1  tests/test_ruled_open_item_cover.py::test_the_audit_runs_the_report_before_the_budget_step
     4  tests/test_smoke_budget.py
     4  tests/test_smoke_budget_meter.py
     1  tests/test_smoke_tier.py::test_slow_modules_are_real_test_files
     1  tests/test_smoke_tier.py::test_tiering_is_total_smoke_or_slow
     1  tests/test_smoke_tier.py::test_wi277_split_modules_stay_slow
     9  tests/test_stack_profile.py check_smoke_budget._profile cells
     1  tests/test_stack_profile.py::test_the_ruled_read_changes_move_exactly_seventeen_cells
added, enumerated against the plan's section 6:
     1  tests/test_ruled_open_item_cover.py::test_the_audit_runs_the_ruled_cover_report
     1  tests/test_smoke_tier.py::test_collection_hook_adds_only_canary_never_a_tier_marker
     1  tests/test_smoke_tier.py::test_every_smoke_marked_module_has_no_heavy_fixture
     1  tests/test_smoke_tier.py::test_smoke_mark_reader_handles_single_list_tuple_and_unmarked
     1  tests/test_smoke_tier.py::test_smoke_marks_are_module_level_so_path_tiering_stays_exact
     1  tests/test_smoke_tier.py::test_unmarked_module_defaults_to_full_tier
     1  tests/test_stack_profile.py::test_the_ruled_read_changes_move_exactly_sixteen_cells
  plan section 6 added it; review round 1 retired it: tests/test_kitlib_winjob.py::test_a_joined_job_counts_an_exited_grandchild (absent)
unexpected removed: none
unexpected added: none
```

The smoke tier is unchanged: `3140/9483 tests collected (6343 deselected)`.

**Checks run before the commit.**

- `tests/test_kitlib_winjob.py`, `tests/test_session_stdin.py`, the importers
  of `kitlib/winjob.py` and the spine-linked tests (`test_cpu_cap`,
  `test_agent_loop`, `test_session_keep`), `test_import_layers`,
  `test_module_size_ratchet`, `test_resync_pack`, `test_dogfood_sync`,
  `test_evidence_join`, and the recipes' readers (`test_skills_sync`,
  `test_prompts`, `test_overnight_legs`, `test_adoption_record`,
  `test_disposition_adoption`, `test_mapping_purpose`), at `-n 6`: `721
  passed, 1 skipped, 7 warnings in 367.62s`.
- `trunk_step.py --regen`: every view `ok`.
- `trace.py --root . --strict`: exit 0; `check_trajectory.py --root .
  --strict`: `check_trajectory: clean (1116 work item(s), 994 done (89%), 37
  cancelled, graph acyclic).`
- `run_menu.py iterate`: `tests | 336 passed in 83.29s`; `check_resync: OK, 3
  shipped path(s) changed`; `check_docs: OK - 3901 doc(s), 3935 intra-repo
  link(s), 0 broken.`; `iterate: passed in 84.3s wall.`

## Appendix A: the marking script, as run (`D:/rt1113/mark_smoke.py`)

```python
"""WI-1113: apply the marking rule (D1) from the live registry, not by hand.

The rule: a test module under tests/ carries module-level
`pytestmark = pytest.mark.smoke` when a live Smoke-tier test case (Accepted or
Drafted) cites it as evidence and the module is light, or when it is the
partition guard (tests/test_smoke_tier.py). The initial application takes the
retired opt-out list (SLOW_MODULES at the base commit c1c09f8e3) as its record
of which cited modules are heavy.

Usage (from the worktree root):
  python D:/rt1113/mark_smoke.py report   # print the selection, change nothing
  python D:/rt1113/mark_smoke.py apply    # write the marks (LF, bytes)
"""

import ast
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path.cwd()
BASE = "c1c09f8e3"
GUARD = "tests/test_smoke_tier.py"
sys.path.insert(0, str(ROOT / "project-trajectory" / "scripts"))
from kitlib import spine  # noqa: E402


def retired_heavy_list():
    """SLOW_MODULES as the base commit's tests/conftest.py declared it."""
    src = subprocess.run(
        ["git", "show", BASE + ":tests/conftest.py"],
        cwd=ROOT, capture_output=True, check=True,
    ).stdout.decode("utf-8")
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "SLOW_MODULES" for t in node.targets
        ):
            call = node.value  # frozenset({...})
            return frozenset(ast.literal_eval(call.args[0]))
    raise SystemExit("SLOW_MODULES not found at " + BASE)


def cited_modules():
    """{module path: [citing TC ids]} over live Smoke-tier cases."""
    rows = tomllib.loads((ROOT / "docs/test/test-cases.toml").read_text("utf-8"))
    cited = {}
    for tcid, row in rows["test"].items():
        if row.get("tier") != "Smoke" or row.get("status") not in ("Accepted", "Drafted"):
            continue
        for path, _node in spine.evidence_items(row.get("evidence")):
            p = Path(path)
            if p.parts[:1] == ("tests",) and p.suffix == ".py" and (ROOT / p).is_file():
                cited.setdefault(path, []).append(tcid)
    return cited


def selection():
    heavy_list = retired_heavy_list()
    cited = cited_modules()
    heavy = sorted(p for p in cited if Path(p).stem in heavy_list)
    light = sorted(p for p in cited if Path(p).stem not in heavy_list)
    marked = sorted(set(light) | {GUARD})
    return cited, heavy, light, marked


SMOKE = "pytest.mark.smoke"


def _is_smoke(node):
    return ast.unparse(node) == SMOKE


def mark_file(path):
    """Add the module-level smoke mark; returns a short description."""
    raw = (ROOT / path).read_bytes()
    assert b"\r\n" not in raw, path
    text = raw.decode("utf-8")
    tree = ast.parse(text)
    lines = text.split("\n")
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets
        ):
            value = node.value
            if _is_smoke(value) or (
                isinstance(value, (ast.List, ast.Tuple)) and any(_is_smoke(e) for e in value.elts)
            ):
                return "already marked"
            assert node.lineno == node.end_lineno, (path, "multi-line pytestmark")
            # The source text as written (its quotes kept), not ast.unparse's.
            old = ast.get_source_segment(text, value)
            if isinstance(value, (ast.List, ast.Tuple)):
                new_value = "[{}, {}]".format(
                    ", ".join(ast.get_source_segment(text, e) for e in value.elts), SMOKE
                )
            else:
                new_value = "[{}, {}]".format(old, SMOKE)
            line = lines[node.lineno - 1]
            head = line[: line.index("=") + 1]
            lines[node.lineno - 1] = "{} {}".format(head, new_value)
            (ROOT / path).write_bytes("\n".join(lines).encode("utf-8"))
            return "merged into the existing pytestmark: " + new_value
    # The leading run of imports, after the docstring.
    body = list(tree.body)
    i = 0
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) and isinstance(body[0].value.value, str):
        i = 1
    last_import = None
    while i < len(body) and isinstance(body[i], (ast.Import, ast.ImportFrom)):
        last_import = body[i]
        i += 1
    assert last_import is not None, (path, "no import block")
    has_pytest = any(
        isinstance(n, ast.Import) and any(a.name == "pytest" and a.asname is None for a in n.names)
        for n in tree.body[: i]
    )
    insert_at = last_import.end_lineno  # 1-based end -> index of the next line
    added = ["", "pytestmark = pytest.mark.smoke"]
    if not has_pytest:
        # `import pytest` joins the third-party group: before the first
        # `from conftest`/`from kitlib` import, else after the last import.
        first_local = None
        for n in tree.body[: i]:
            if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] in ("conftest", "kitlib", "integrate_fixtures"):
                first_local = n
                break
        if first_local is not None:
            idx = first_local.lineno - 1
            lines[idx:idx] = ["import pytest"]
            insert_at += 1
        else:
            lines[insert_at:insert_at] = ["import pytest"]
            insert_at += 1
    lines[insert_at:insert_at] = added
    (ROOT / path).write_bytes("\n".join(lines).encode("utf-8"))
    return "added" + ("" if has_pytest else " (with import pytest)")


def main(argv):
    mode = argv[1] if len(argv) > 1 else "report"
    cited, heavy, light, marked = selection()
    print("live Smoke cases cite {} test modules".format(len(cited)))
    print("heavy (in the retired opt-out list at {}): {}".format(BASE, len(heavy)))
    for p in heavy:
        print("  heavy  {}  ({})".format(p, ", ".join(sorted(set(cited[p])))))
    print("light (marked): {}; plus the partition guard -> {} marked modules".format(len(light), len(marked)))
    for p in marked:
        note = ""
        if mode == "apply":
            note = "  -> " + mark_file(p)
        print("  smoke  {}{}".format(p, note))


if __name__ == "__main__":
    main(sys.argv)
```
