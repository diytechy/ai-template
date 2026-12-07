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
