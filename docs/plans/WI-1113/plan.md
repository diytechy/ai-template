# Plan: WI-1113 — Move This Repository's Test Tiers onto the Template's Opt-In Smoke Marks and Retire Smoke-Budget Bookkeeping (B3)

- **Work item:** `WI-1113` (*This repo's test tiers move onto the template's opt-in smoke marks, and the smoke budget's bookkeeping retires (B3)*)
- **Worktree / branch:** `D:/ai-template-wt-wi1113` (`maint/wi-1113`, cut from `refactor_again` at `c1c09f8e3`)
- **Spec:** `docs/work/queued/WI-1113-repo-tiers-opt-in.md` (with all three findings from `docs/reviews/2026-12-06-scope-critiques/WI-1113.md` adopted)
- **Specref:** `project-trajectory/pytest.ini` (shipped opt-in tier markers) and `docs/plans/2026-11-11-test-tiers/HANDOFF.md` §6 (B3) / `README.md` §§4–6, §9 item 4
- **Prerequisite:** `WI-1111` (landed 2026-12-07: commits now pass `iterate` checks; landings run the unfiltered suite once via `landing_checks.py`)

---

## 0. Architectural Delta & Baseline Measurements

```
DELTA: repo-local tiering flip + one small shipped alignment in kitlib/spine.py::tier_findings (if D4 Option A is confirmed) and comment-only edit in project-trajectory/pytest.ini.
  Removed:  scripts/check_smoke_budget.py, tests/test_smoke_budget.py, tests/test_check_smoke_budget.py,
            tests/test_smoke_budget_meter.py, docs/stack.ini [smoke-budget] and [step:smoke],
            .github/workflows/test.yml smoke-budget job, tests/conftest.py SLOW_MODULES and auto-tier hook,
            root pytest.ini `slow` marker.
  Changed:  root pytest.ini, project-trajectory/pytest.ini (comment only), tests/conftest.py (static opt-in
            tier reader), module-level `pytestmark = pytest.mark.smoke` on 89 test modules,
            tests/test_smoke_tier.py (successor guard), tests/test_evidence_join.py,
            project-trajectory/scripts/kitlib/spine.py::tier_findings ("slow" -> "full", D4 Option A),
            live readers of retired budget step/job/section, prose & skill instructions, RESYNC_PACK.md.
  Unchanged: components, interfaces (IF-*), kit CLI/harness contracts, docs/stack.ini [tiers] and [ci-tiers],
             all test-case `tier` cells.
```

### Live baseline on `c1c09f8e3` (measured via `--collect-only -q -p no:cacheprovider -p no:xdist`)

| Metric | Before WI-1113 (`c1c09f8e3`) | After WI-1113 (planned) | Delta |
|---|---:|---:|---:|
| Unfiltered suite (`pytest --collect-only -q`) | **9,572** tests (308 modules) | **9,485** tests (305 modules) | **-87** net (-93 retired/replaced, +6 added/moved; 2 renamed) |
| Smoke tier (`pytest --collect-only -q -m smoke`) | **4,221** tests (150 modules) | **3,140** tests (89 modules) | **-1,081** (-25.6% vs today; -1,008 vs WI-1039's 4,148) |
| Full-only / unmarked tests (`not smoke`) | **5,351** tests (158 `SLOW_MODULES`) | **6,345** tests (216 modules) | **+994** (all run in `full`, `landing`, and CI) |
| Accepted `Smoke`-tier TCs with smoke evidence | **182 / 182** | **182 / 182** | **0** `tier` cell changes |
| Accepted `Full`-tier TC advisories (`tier_findings`) | **14** | **7** | **-7** (7 modules move to unmarked `full`) |

*(Note: `test_smoke_budget.py` + `test_check_smoke_budget.py` + `test_smoke_budget_meter.py` = 81 tests; `test_smoke_tier.py` replaces 3 tests with 5; `test_stack_profile.py` retires 9 `check_smoke_budget._profile-*` cells; `test_kitlib_winjob.py` receives 1 moved winjob test from `test_smoke_budget_meter.py`. Exact node-id accounting is in §6.)*

---

## 1. The Marking Rule (S3 — Decision D1)

### The rule (stated in one sentence, applied mechanically)

> **A test module under `tests/` carries module-level `pytestmark = pytest.mark.smoke` if and only if it is an in-process module (using none of the `scaffold`, `hooked_checkout`, or `claimed_lane` fixtures and outside the retired subprocess/git-heavy set) that is cited as evidence by any live `Smoke`-tier test case (`Accepted` or `Drafted`), or it is the smoke-tier partition guard itself (`tests/test_smoke_tier.py`); every other test module is unmarked and runs in the `full` tier.**

### Why this rule, and why not its alternatives

1. **Zero hand-picking, 100% mechanical derivation:** Every marked module comes from one reproducible query over `docs/test/test-cases.toml` (all `Smoke`-tier rows, both `Accepted` and `Drafted`) intersected with the in-process test modules, plus `tests/test_smoke_tier.py`.
2. **Every Accepted `Smoke`-tier TC keeps all of its in-process smoke evidence (182 / 182):** Zero `tier` cells change, `test_evidence_join.py` passes cleanly, and no Accepted `Smoke`-tier TC loses part of its cited in-process evidence.
3. **Including the 2 `Drafted` `Smoke`-tier TC modules (`test_check_iterate.py`, `test_landing_checks.py`):** WI-1111 just landed 6 `Drafted` `Smoke`-tier TCs (`TC-727`, `TC-728`, `TC-730`, `TC-731`, `TC-733`, `TC-734`) whose sitting is imminent. Marking their 2 in-process modules now (+92 tests) prevents `test_evidence_join.py` from breaking the instant that sitting accepts them.
4. **Why the 25 other conftest-named family pins stay unmarked (Alt D1b rejected):** Before WI-1111, every script family needed an in-process pin inside `smoke` because commits ran `-m smoke` alone. After WI-1111, commits run `iterate` (which selects tests by diff + imports + spine links and runs the 16-node end-to-end canary set `tests/canary.txt`), and landings run the unfiltered suite. The 25 remaining conftest-named pins (`test_acceptance_model`, `test_blackout_isolation`, `test_check_figures_rules`, `test_check_need_form_rules`, `test_check_resync`, `test_checker_census`, `test_codex_call`, `test_commit_hooks`, `test_disposition_adoption`, `test_env_gates`, `test_gen_open_items_render`, `test_gen_trajectory_splice`, `test_generated_freshness_census`, `test_generated_set`, `test_handback_records`, `test_held_status`, `test_id_carrier`, `test_judged_identity_lines`, `test_overnight_legs`, `test_parent_first`, `test_plan_pass`, `test_review_brief`, `test_stage_event_detectors`, `test_trunk_step_plan`, `test_verdict_rollup_render` — 515 tests) are cited only by `Full` TCs or un-cited. Adding them would keep `smoke` at 3,655 tests (87% of today) for zero `Smoke`-TC obligation. *(Presented as Alternative D1b for coordinator confirmation.)*
5. **Why not a 1-test-per-TC minimal per-test pin (Alt D1c rejected):** Marking only the first in-process test of each `Smoke`-tier TC would drop `smoke` to ~265 tests, but: (a) for the 38 whole-file-cited and 123 multi-node-cited Accepted `Smoke` TCs, ~90% of their cited fast tests would stop running in `smoke`; (b) mixed-tier files break path-level `tier_findings(tcs, tier_of)` (a path-only `tier_of` would produce false passes on unmarked nodes in mixed files, forcing a signature rewrite of shipped `kitlib/spine.py::tier_findings` to accept `(path, node)` and return tier sets for whole-file citations); and (c) widening on a `pytest.ini` or `conftest.py` hook edit would then exercise under 3% of the suite. *(Presented as Alternative D1c for coordinator confirmation.)*
6. **Zero heavy fixtures in the marked set:** AST verification across all 89 marked modules confirms **0** tests take `scaffold`, `hooked_checkout`, or `claimed_lane`.

### Complete list of the 89 marked modules (3,140 collected tests)

- **86** Accepted `Smoke`-TC modules: **3,043** tests
- **2** Drafted `Smoke`-TC modules (`test_check_iterate.py`, `test_landing_checks.py`): **92** tests
- **1** partition guard (`test_smoke_tier.py`): **5** tests (replaces 3)
- **Total:** **89 modules, 3,140 tests** (down from 150 modules / 4,221 tests today on `c1c09f8e3`)

| Module | Collected tests | Rule basis | Edit |
|---|---:|---|---|
| `tests/test_absolute_terms.py` | 20 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_acceptance_level.py` | 99 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_acceptance_record.py` | 15 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_accounts.py` | 98 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_adjudicate_act.py` | 7 | Accepted Smoke TC | Merge into list: `pytestmark = env_gate_skipif("git")` -> `[..., pytest.mark.smoke]` |
| `tests/test_adjudicator_token.py` | 32 | Accepted Smoke TC | Merge into list: `pytestmark = pytest.mark.usefixtures("retained_runners")` -> `[..., pytest.mark.smoke]` |
| `tests/test_agent_route.py` | 62 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_assumption_observation_briefs.py` | 5 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_assumption_rules.py` | 192 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_blackout_window.py` | 112 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_brief_egress_conventions.py` | 6 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_check_complexity.py` | 54 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_check_dupes_census.py` | 8 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_check_iterate.py` | 54 | Drafted Smoke TC (WI-1111) | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_ci_tier_declaration.py` | 17 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_claude_transcripts.py` | 38 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_commit_check_failure_cap.py` | 10 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_component_headers.py` | 16 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_consolidate.py` | 105 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_constrains.py` | 23 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_contract_home.py` | 23 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_coordinator_guard.py` | 123 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_decision_overrule.py` | 24 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_decision_record.py` | 98 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_decisions_to_review.py` | 24 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_dispatch_admission.py` | 18 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_done_when.py` | 9 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_evidence_join.py` | 16 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_evidence_partition.py` | 7 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_expected_failure.py` | 65 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_flag_axis.py` | 21 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_frame_context.py` | 4 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_frame_rules.py` | 15 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_gen_cases.py` | 12 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_gen_components.py` | 25 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_guardrails_payload.py` | 5 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_hats.py` | 93 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_id_watermark.py` | 47 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_if_owner_component.py` | 10 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_import_layers.py` | 7 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_kitlib_ladder.py` | 7 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_kitlib_spec_listing.py` | 2 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_kitlib_stage.py` | 31 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_kitlib_station.py` | 10 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_landing_checks.py` | 38 | Drafted Smoke TC (WI-1111) | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_llr_trace_cells.py` | 28 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_loop_order.py` | 36 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_mapping_purpose.py` | 28 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_migrate_carrier.py` | 56 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_migrate_vocabulary.py` | 90 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_no_code_row_text.py` | 20 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_observation_record.py` | 57 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_open_item_queue.py` | 8 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_open_item_readiness.py` | 26 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_open_items_assumptions.py` | 3 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_plan_artifacts.py` | 19 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_plan_briefs.py` | 34 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_plan_coverage_step.py` | 7 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_plan_round.py` | 18 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_policy_one_home.py` | 27 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_prompts.py` | 110 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_registry_id_inputs.py` | 2 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_rejudge_rubric.py` | 1 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_release_assumptions.py` | 5 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_requirement_tree.py` | 79 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_review_scope.py` | 3 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_review_set_walk.py` | 18 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_role_home.py` | 16 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_routed_link_owed.py` | 16 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_routing_and_prompts.py` | 33 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_rule_sync.py` | 63 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_ruled_open_item_cover.py` | 32 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_schedule.py` | 62 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_seam_import_forms.py` | 20 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_session_adapters.py` | 33 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_session_keep.py` | 216 | Accepted Smoke TC | Merge into list: `pytestmark = pytest.mark.usefixtures("retained_runners")` -> `[..., pytest.mark.smoke]` |
| `tests/test_session_service.py` | 49 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_skill_materialization.py` | 3 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_skills_index.py` | 14 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_smoke_tier.py` | 5 (replaces 3) | Partition guard | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_spine_carrier.py` | 33 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_stage_ladder.py` | 10 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_step_path_trigger.py` | 27 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_test_evidence.py` | 29 | Accepted Smoke TC | Already `pytestmark = pytest.mark.smoke` (no change) |
| `tests/test_trace_coherence.py` | 26 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_trace_hats.py` | 32 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_trajectory_forward_only.py` | 2 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_usage_ingest.py` | 31 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |
| `tests/test_verification_coherence.py` | 6 | Accepted Smoke TC | Add `pytestmark = pytest.mark.smoke` |

### Complete mapping of all 182 Accepted `Smoke`-tier test cases

Every accepted `Smoke`-tier test case keeps smoke-tier evidence under the rule (zero `tier` cells change; all 182 verified against `docs/test/test-cases.toml` and `co_all.txt`):

| TC-ID | In-process evidence cited (kept in `smoke`) | Marked module(s) | Also cites unmarked (`full`) module(s) |
|---|---|---|---|
| TC-070 | `tests/test_plan_round.py`; `tests/test_plan_round.py::test_page_action_maps_the_acceptance_level_and_fails_safe` | `tests/test_plan_round.py` (18) | — |
| TC-071 | `tests/test_plan_briefs.py` | `tests/test_plan_briefs.py` (34) | — |
| TC-072 | `tests/test_agent_route.py` (7 node(s), e.g. `test_planner_pair_two_family_branch`) | `tests/test_agent_route.py` (62) | — |
| TC-073 | `tests/test_plan_coverage_step.py` | `tests/test_plan_coverage_step.py` (7) | — |
| TC-074 | `tests/test_plan_artifacts.py` | `tests/test_plan_artifacts.py` (19) | — |
| TC-075 | `tests/test_trajectory_forward_only.py::test_forward_only_unit_over_the_real_meta_repo`; `tests/test_trajectory_forward_only.py::test_an_unknown_id_and_an_absent_status_page_draw_no_finding` | `tests/test_trajectory_forward_only.py` (2) | `tests/test_trajectory.py` |
| TC-084 | `tests/test_agent_route.py` (4 node(s), e.g. `test_escalate_swap_then_tier_up_then_page`) | `tests/test_agent_route.py` (62) | `tests/test_agent_loop_review.py` |
| TC-151 | `tests/test_acceptance_level.py`; `tests/test_rule_sync.py::test_the_two_held_status_predicates_agree_by_value` | `tests/test_acceptance_level.py` (99), `tests/test_rule_sync.py` (63) | — |
| TC-153 | `tests/test_acceptance_record.py` (5 node(s), e.g. `test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses`) | `tests/test_acceptance_record.py` (15) | `tests/test_baseline_drift.py`, `tests/test_baseline_snapshot.py`, `tests/test_intake.py`, `tests/test_integrate_admission.py`, `tests/test_trajectory_staged.py` |
| TC-155 | `tests/test_loop_order.py` | `tests/test_loop_order.py` (36) | — |
| TC-157 | `tests/test_prompts.py`; `tests/test_routing_and_prompts.py` | `tests/test_prompts.py` (110), `tests/test_routing_and_prompts.py` (33) | — |
| TC-158 | `tests/test_id_watermark.py` (6 node(s), e.g. `test_the_rules_are_actually_WIRED_INTO_the_integrity_floor`) | `tests/test_id_watermark.py` (47) | `tests/test_id_watermark_driven.py` |
| TC-159 | `tests/test_migrate_carrier.py` | `tests/test_migrate_carrier.py` (56) | — |
| TC-160 | `tests/test_gen_cases.py` (1 node(s), e.g. `test_csv_format_stays_available_for_the_legacy_carrier`); `tests/test_rule_sync.py` (2 node(s), e.g. `test_the_two_spine_carrier_readers_agree`); `tests/test_spine_carrier.py` (21 node(s), e.g. `test_BOTH_homes_at_once_is_refused_rather_than_resolved`) | `tests/test_gen_cases.py` (12), `tests/test_rule_sync.py` (63), `tests/test_spine_carrier.py` (33) | `tests/test_trajectory_staged.py` |
| TC-162 | `tests/test_hats.py` | `tests/test_hats.py` (93) | — |
| TC-163 | `tests/test_stage_ladder.py` | `tests/test_stage_ladder.py` (10) | `tests/test_stage_ladder_driven.py` |
| TC-171 | `tests/test_brief_egress_conventions.py` (6 node(s), e.g. `test_no_authorship_token_in_the_prompt_composing_path`); `tests/test_plan_briefs.py` (1 node(s), e.g. `test_build_surface_reads_only_the_two_registries`) | `tests/test_brief_egress_conventions.py` (6), `tests/test_plan_briefs.py` (34) | — |
| TC-177 | `tests/test_import_layers.py` (3 node(s), e.g. `test_a_view_never_imports_a_lifecycle_service`); `tests/test_kitlib_station.py` (7 node(s), e.g. `test_outcome_of_names_one_outcome_or_none`) | `tests/test_import_layers.py` (7), `tests/test_kitlib_station.py` (10) | — |
| TC-179 | `tests/test_kitlib_ladder.py` (7 node(s), e.g. `test_the_ladder_is_the_ruled_EIGHT_RUNGS_in_the_ruled_ORDER`) | `tests/test_kitlib_ladder.py` (7) | — |
| TC-180 | `tests/test_kitlib_stage.py` (20 node(s), e.g. `test_DevStg_Below_participates_in_ordering_without_raising`) | `tests/test_kitlib_stage.py` (31) | — |
| TC-183 | `tests/test_dispatch_admission.py` (2 node(s), e.g. `test_gap_census_names_the_three_gap_classes_mechanically`); `tests/test_import_layers.py` (2 node(s), e.g. `test_no_new_import_cycle`); `tests/test_loop_order.py` (12 node(s), e.g. `test_an_evidence_gap_under_a_closed_row_is_named`) | `tests/test_dispatch_admission.py` (18), `tests/test_import_layers.py` (7), `tests/test_loop_order.py` (36) | — |
| TC-184 | `tests/test_import_layers.py` (3 node(s), e.g. `test_no_new_import_cycle`); `tests/test_kitlib_station.py` (4 node(s), e.g. `test_a_report_claiming_an_outcome_outside_the_declared_set_is_refused`) | `tests/test_import_layers.py` (7), `tests/test_kitlib_station.py` (10) | `tests/test_handback.py` |
| TC-185 | `tests/test_ci_tier_declaration.py` | `tests/test_ci_tier_declaration.py` (17) | — |
| TC-186 | `tests/test_ci_tier_declaration.py` (whole); `tests/test_test_evidence.py` (10 node(s), e.g. `test_a_PASSING_run_writes_a_record_that_HOLDS`) | `tests/test_ci_tier_declaration.py` (17), `tests/test_test_evidence.py` (29) | — |
| TC-187 | `tests/test_acceptance_level.py` (1 node(s), e.g. `test_the_RELEASE_rung_has_EXACTLY_ONE_PRODUCER_and_it_is_the_EVIDENCE_VERDICT`); `tests/test_test_evidence.py` (14 node(s), e.g. `test_the_record_round_trips_through_its_own_parser`) | `tests/test_acceptance_level.py` (99), `tests/test_test_evidence.py` (29) | — |
| TC-190 | `tests/test_check_dupes_census.py` (whole); `tests/test_rule_sync.py` (1 node(s), e.g. `test_the_leading_docstring_test_is_the_stdlibs`) | `tests/test_check_dupes_census.py` (8), `tests/test_rule_sync.py` (63) | — |
| TC-193 | `tests/test_rule_sync.py` (7 node(s), e.g. `test_the_spine_row_vocabulary_is_one_home`) | `tests/test_rule_sync.py` (63) | `tests/test_bootstrap.py`, `tests/test_wi_convert.py` |
| TC-194 | `tests/test_import_layers.py::test_a_facade_is_an_entry_point_and_nothing_imports_it`; `tests/test_import_layers.py::test_a_view_never_imports_a_lifecycle_service` | `tests/test_import_layers.py` (7) | `tests/test_gen_trajectory.py`, `tests/test_gen_trajectory_pending.py` |
| TC-195 | `tests/test_gen_components.py` (22 node(s), e.g. `test_membership_and_the_requirement_reach`); `tests/test_llr_trace_cells.py` (1 node(s), e.g. `test_the_views_show_where_each_design_row_sits`) | `tests/test_gen_components.py` (25), `tests/test_llr_trace_cells.py` (28) | — |
| TC-196 | `tests/test_frame_context.py` (4 node(s), e.g. `test_frame_context_is_none_without_a_declared_frame`) | `tests/test_frame_context.py` (4) | `tests/test_traj_views.py` |
| TC-197 | `tests/test_trace_coherence.py` (18 node(s), e.g. `test_the_orphan_rules_emit_sr_then_llr_then_tc_then_sn`) | `tests/test_trace_coherence.py` (26) | — |
| TC-202 | `tests/test_check_complexity.py` (whole) | `tests/test_check_complexity.py` (54) | — |
| TC-204 | `tests/test_mapping_purpose.py` (13 node(s), e.g. `test_checker_catches_unmapped_file`) | `tests/test_mapping_purpose.py` (28) | — |
| TC-208 | `tests/test_consolidate.py` (41 node(s), e.g. `test_the_queue_digest_covers_the_four_fields_that_change_the_question`) | `tests/test_consolidate.py` (105) | — |
| TC-213 | `tests/test_frame_rules.py` | `tests/test_frame_rules.py` (15) | — |
| TC-214 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-219 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-220 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-221 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-223 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-224 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-225 | `tests/test_trace_coherence.py` | `tests/test_trace_coherence.py` (26) | — |
| TC-227 | `tests/test_evidence_partition.py` | `tests/test_evidence_partition.py` (7) | — |
| TC-228 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-229 | `tests/test_observation_record.py` | `tests/test_observation_record.py` (57) | `tests/test_observation_writer.py` |
| TC-233 | `tests/test_assumption_rules.py` | `tests/test_assumption_rules.py` (192) | — |
| TC-245 | `tests/test_hats.py`; `tests/test_trace_hats.py` | `tests/test_hats.py` (93), `tests/test_trace_hats.py` (32) | — |
| TC-246 | `tests/test_assumption_rules.py`; `tests/test_trace_hats.py::test_the_checker_passes_an_obstacle_perspective_the_roster_declares` | `tests/test_assumption_rules.py` (192), `tests/test_trace_hats.py` (32) | `tests/test_trace_interfaces.py` |
| TC-253 | `tests/test_schedule.py` (3 node(s), e.g. `test_load_oi_status_resolves_a_real_open_items_registry`) | `tests/test_schedule.py` (62) | — |
| TC-255 | `tests/test_evidence_join.py` (9 node(s), e.g. `test_evidence_items_read_every_spelling_the_registry_uses`) | `tests/test_evidence_join.py` (16) | — |
| TC-256 | `tests/test_flag_axis.py` | `tests/test_flag_axis.py` (21) | `tests/test_bootstrap.py` |
| TC-258 | `tests/test_evidence_join.py` (7 node(s), e.g. `test_the_module_map_follows_design_rows_not_file_names`) | `tests/test_evidence_join.py` (16) | — |
| TC-259 | `tests/test_review_scope.py`; `tests/test_done_when.py` | `tests/test_done_when.py` (9), `tests/test_review_scope.py` (3) | — |
| TC-262 | `tests/test_session_adapters.py` | `tests/test_session_adapters.py` (33) | — |
| TC-263 | `tests/test_session_adapters.py` | `tests/test_session_adapters.py` (33) | — |
| TC-264 | `tests/test_session_service.py` | `tests/test_session_service.py` (49) | — |
| TC-265 | `tests/test_session_service.py` (whole) | `tests/test_session_service.py` (49) | `tests/test_session_service_git.py` |
| TC-266 | `tests/test_session_keep.py` | `tests/test_session_keep.py` (216) | — |
| TC-267 | `tests/test_accounts.py` (1 node(s), e.g. `test_a_marker_names_its_account_and_another_accounts_read_ignores_it`); `tests/test_adjudicator_token.py` (9 node(s), e.g. `test_an_auth_failure_records_the_call_failed_and_keeps_the_session`); `tests/test_blackout_window.py` (6 node(s), e.g. `test_the_first_keep_call_after_a_window_retires_by_the_predicate`); `tests/test_session_keep.py` (66 node(s), e.g. `test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes`) | `tests/test_accounts.py` (98), `tests/test_adjudicator_token.py` (32), `tests/test_blackout_window.py` (112), `tests/test_session_keep.py` (216) | `tests/test_coordinator_adjudicate.py` |
| TC-268 | `tests/test_adjudicator_token.py` (3 node(s), e.g. `test_a_keep_warm_ping_passes_the_token_or_skips_and_keeps_the_session`); `tests/test_session_keep.py` (whole) | `tests/test_adjudicator_token.py` (32), `tests/test_session_keep.py` (216) | `tests/test_dispatch.py` |
| TC-272 | `tests/test_spine_carrier.py` (4 node(s), e.g. `test_needs_from_text_takes_the_carrier_from_the_file_not_the_text`) | `tests/test_spine_carrier.py` (33) | — |
| TC-273 | `tests/test_absolute_terms.py` | `tests/test_absolute_terms.py` (20) | — |
| TC-275 | `tests/test_verification_coherence.py` | `tests/test_verification_coherence.py` (6) | — |
| TC-276 | `tests/test_assumption_rules.py::test_a_registry_row_id_is_a_legal_declared_input`; `tests/test_registry_id_inputs.py` | `tests/test_assumption_rules.py` (192), `tests/test_registry_id_inputs.py` (2) | — |
| TC-289 | `tests/test_skill_materialization.py` (3 node(s), e.g. `test_a_multi_file_skill_materializes_whole_and_passes_the_drift_check`) | `tests/test_skill_materialization.py` (3) | `tests/test_bootstrap.py` |
| TC-290 | `tests/test_guardrails_payload.py` (5 node(s), e.g. `test_the_longest_matching_substring_selects_the_payload`) | `tests/test_guardrails_payload.py` (5) | — |
| TC-291 | `tests/test_skills_index.py` (7 node(s), e.g. `test_check_refuses_a_description_under_the_floor`) | `tests/test_skills_index.py` (14) | — |
| TC-292 | `tests/test_decision_record.py` (10 node(s), e.g. `test_each_declared_value_reads_as_itself`) | `tests/test_decision_record.py` (98) | — |
| TC-293 | `tests/test_decision_overrule.py` (1 node(s), e.g. `test_the_citation_reader_takes_no_surrounding_prose`); `tests/test_decision_record.py` (whole); `tests/test_decisions_to_review.py` (whole) | `tests/test_decision_overrule.py` (24), `tests/test_decision_record.py` (98), `tests/test_decisions_to_review.py` (24) | `tests/test_decision_overrule_git.py` |
| TC-301 | `tests/test_open_item_readiness.py` | `tests/test_open_item_readiness.py` (26) | — |
| TC-303 | `tests/test_session_keep.py`; `tests/test_session_adapters.py::test_codex_occupancy_falls_back_to_codexs_default_home` | `tests/test_session_adapters.py` (33), `tests/test_session_keep.py` (216) | — |
| TC-304 | `tests/test_step_path_trigger.py` | `tests/test_step_path_trigger.py` (27) | — |
| TC-307 | `tests/test_rejudge_rubric.py` | `tests/test_rejudge_rubric.py` (1) | — |
| TC-308 | `tests/test_assumption_observation_briefs.py` (3 node(s), e.g. `test_first_acceptance_shows_assumption_only_case`) | `tests/test_assumption_observation_briefs.py` (5) | — |
| TC-309 | `tests/test_assumption_observation_briefs.py::test_rejudge_shows_assumption_only_case`; `tests/test_assumption_observation_briefs.py::test_rejudge_refuses_an_unresolved_assumption_or_a_missing_cell` | `tests/test_assumption_observation_briefs.py` (5) | — |
| TC-310 | `tests/test_release_assumptions.py` | `tests/test_release_assumptions.py` (5) | — |
| TC-313 | `tests/test_kitlib_spec_listing.py` | `tests/test_kitlib_spec_listing.py` (2) | `tests/test_ruling_sync.py` |
| TC-314 | `tests/test_open_item_queue.py` (3 node(s), e.g. `test_an_uncited_pending_item_is_a_notice_not_a_card`); `tests/test_open_item_readiness.py` (11 node(s), e.g. `test_an_uncited_pending_item_is_an_error_even_with_no_work_items`); `tests/test_rule_sync.py` (4 node(s), e.g. `test_the_open_items_status_filter_is_one_home`) | `tests/test_open_item_queue.py` (8), `tests/test_open_item_readiness.py` (26), `tests/test_rule_sync.py` (63) | `tests/test_ruling_sync.py` |
| TC-315 | `tests/test_coordinator_guard.py` (13 node(s), e.g. `test_occupancy_counts_input_cache_read_and_cache_creation`) | `tests/test_coordinator_guard.py` (123) | — |
| TC-316 | `tests/test_blackout_window.py` (1 node(s), e.g. `test_reopening_the_same_session_with_both_drains_needs_the_operators_clear`); `tests/test_coordinator_guard.py` (19 node(s), e.g. `test_a_subagent_and_another_sessions_hook_calls_are_no_ops`) | `tests/test_blackout_window.py` (112), `tests/test_coordinator_guard.py` (123) | — |
| TC-319 | `tests/test_decision_overrule.py::test_the_citation_reader_takes_no_surrounding_prose`; `tests/test_decision_overrule.py::test_the_owed_citations_come_in_entry_id_order` | `tests/test_decision_overrule.py` (24) | `tests/test_decision_overrule_git.py`, `tests/test_ruling_sync.py` |
| TC-320 | `tests/test_decision_overrule.py` (19 node(s), e.g. `test_the_migrator_rewrites_the_retired_key_keeping_each_note`) | `tests/test_decision_overrule.py` (24) | — |
| TC-322 | `tests/test_session_keep.py::test_a_review_rounds_brief_and_identity_share_one_template_read` | `tests/test_session_keep.py` (216) | `tests/test_coordinator_adjudicate.py` |
| TC-323 | `tests/test_adjudicator_token.py::test_the_claude_probe_reads_the_token_file_and_runs_nothing` | `tests/test_adjudicator_token.py` (32) | `tests/test_coordinator_adjudicate.py` |
| TC-324 | `tests/test_adjudicator_token.py::test_a_token_that_cannot_be_read_refuses_before_launch` | `tests/test_adjudicator_token.py` (32) | `tests/test_coordinator_adjudicate.py` |
| TC-329 | `tests/test_session_keep.py` (6 node(s), e.g. `test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained`) | `tests/test_session_keep.py` (216) | — |
| TC-330 | `tests/test_adjudicator_token.py` (18 node(s), e.g. `test_the_token_is_read_at_launch_and_never_logged`) | `tests/test_adjudicator_token.py` (32) | — |
| TC-332 | `tests/test_prompts.py` (7 node(s), e.g. `test_the_reviewer_brief_links_the_review_threat_model_and_restates_nothing`) | `tests/test_prompts.py` (110) | — |
| TC-335 | `tests/test_blackout_window.py` (8 node(s), e.g. `test_the_end_minute_is_exclusive_and_the_last_end_inclusive`) | `tests/test_blackout_window.py` (112) | — |
| TC-336 | `tests/test_blackout_window.py` (10 node(s), e.g. `test_a_non_adjudication_launch_is_refused_inside_the_window`) | `tests/test_blackout_window.py` (112) | — |
| TC-337 | `tests/test_blackout_window.py` (4 node(s), e.g. `test_the_loops_pre_session_wait_asks_the_window_function`) | `tests/test_blackout_window.py` (112) | — |
| TC-338 | `tests/test_blackout_window.py` (3 node(s), e.g. `test_the_dispatchers_claim_is_refused_inside_the_window`) | `tests/test_blackout_window.py` (112) | — |
| TC-339 | `tests/test_blackout_window.py::test_a_claim_inside_the_window_is_refused_with_the_guard_off`; `tests/test_blackout_window.py::test_the_dispatchers_claim_is_refused_inside_the_window` | `tests/test_blackout_window.py` (112) | — |
| TC-340 | `tests/test_blackout_window.py` (3 node(s), e.g. `test_the_window_check_subcommand_exits_nonzero_inside`) | `tests/test_blackout_window.py` (112) | `tests/test_run_devsetup.py` |
| TC-341 | `tests/test_blackout_window.py` (5 node(s), e.g. `test_the_first_keep_call_after_a_window_retires_by_the_predicate`) | `tests/test_blackout_window.py` (112) | — |
| TC-344 | `tests/test_blackout_window.py::test_the_sign_in_reading_is_off_while_retention_is_off`; `tests/test_blackout_window.py::test_the_sign_in_reading_names_signed_in_and_missing` | `tests/test_blackout_window.py` (112) | `tests/test_run_devsetup.py` |
| TC-345 | `tests/test_blackout_window.py` (10 node(s), e.g. `test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written`); `tests/test_coordinator_guard.py` (12 node(s), e.g. `test_the_guard_hooks_are_this_repos_opt_in_not_its_tracked_settings`) | `tests/test_blackout_window.py` (112), `tests/test_coordinator_guard.py` (123) | `tests/test_coordinator_guard_e2e.py`, `tests/test_run_devsetup.py` |
| TC-351 | `tests/test_session_keep.py` (27 node(s), e.g. `test_two_iteration_rounds_resume_one_review_session`) | `tests/test_session_keep.py` (216) | `tests/test_coordinator_adjudicate.py` |
| TC-361 | `tests/test_accounts.py` (12 node(s), e.g. `test_account_tables_load_and_a_qualified_entry_carries_its_account`) | `tests/test_accounts.py` (98) | — |
| TC-362 | `tests/test_accounts.py` (22 node(s), e.g. `test_two_accounts_of_one_cli_launch_under_two_homes`) | `tests/test_accounts.py` (98) | — |
| TC-363 | `tests/test_accounts.py` (3 node(s), e.g. `test_two_accounts_on_one_route_cool_and_select_independently`) | `tests/test_accounts.py` (98) | — |
| TC-364 | `tests/test_accounts.py` (5 node(s), e.g. `test_a_record_written_before_accounts_is_not_its_own_and_mints_once`) | `tests/test_accounts.py` (98) | — |
| TC-365 | `tests/test_accounts.py` (15 node(s), e.g. `test_the_adjudicator_refuses_a_registry_error_an_undeclared_account_or_an_unreadable_list`); `tests/test_adjudicator_token.py` (1 node(s), e.g. `test_the_token_is_read_at_launch_and_never_logged`); `tests/test_blackout_window.py` (1 node(s), e.g. `test_the_sign_in_reading_is_off_while_retention_is_off`) | `tests/test_accounts.py` (98), `tests/test_adjudicator_token.py` (32), `tests/test_blackout_window.py` (112) | `tests/test_run_devsetup.py` |
| TC-366 | `tests/test_accounts.py` (3 node(s), e.g. `test_preflight_prints_each_enabled_unverified_account_only`) | `tests/test_accounts.py` (98) | — |
| TC-368 | `tests/test_adjudicate_act.py` (7 node(s), e.g. `test_a_MEANING_BLESS_row_reads_MEANING_and_blessed`) | `tests/test_adjudicate_act.py` (7) | `tests/test_adjudicate_act_git.py`, `tests/test_coordinator_act.py` |
| TC-382 | `tests/test_commit_check_failure_cap.py::test_the_failure_cap_reads_3_when_absent_and_refuses_each_bad_value`; `tests/test_commit_check_failure_cap.py::test_the_retired_key_is_refused_naming_the_new_one` | `tests/test_commit_check_failure_cap.py` (10) | — |
| TC-385 | `tests/test_prompts.py::test_the_cycle_says_sol_and_terra_calls_are_refused_in_the_blackout_window`; `tests/test_prompts.py::test_no_recipe_launches_sol_or_terra_outside_the_entry_point` | `tests/test_prompts.py` (110) | — |
| TC-386 | `tests/test_claude_transcripts.py` (3 node(s), e.g. `test_a_session_with_nested_agents_yields_four_invocations_with_their_identities`); `tests/test_usage_ingest.py` (1 node(s), e.g. `test_the_invocation_id_is_derived_from_the_transcript_identity`) | `tests/test_claude_transcripts.py` (38), `tests/test_usage_ingest.py` (31) | — |
| TC-387 | `tests/test_claude_transcripts.py` (5 node(s), e.g. `test_each_invocation_usage_is_its_unique_message_sum`); `tests/test_usage_ingest.py` (1 node(s), e.g. `test_one_ingest_records_four_logs_with_the_usage_vocabulary`) | `tests/test_claude_transcripts.py` (38), `tests/test_usage_ingest.py` (31) | — |
| TC-388 | `tests/test_claude_transcripts.py` (6 node(s), e.g. `test_an_open_last_message_is_named_and_not_counted`); `tests/test_usage_ingest.py` (1 node(s), e.g. `test_a_finished_agents_hand_back_is_recorded_once`) | `tests/test_claude_transcripts.py` (38), `tests/test_usage_ingest.py` (31) | — |
| TC-390 | `tests/test_usage_ingest.py::test_a_service_recorded_session_skips_its_main_transcript`; `tests/test_usage_ingest.py::test_an_unreadable_service_record_refuses_every_transcript_it_governs` | `tests/test_usage_ingest.py` (31) | — |
| TC-391 | `tests/test_claude_transcripts.py` (4 node(s), e.g. `test_an_unknown_shape_is_refused_naming_file_and_field`); `tests/test_usage_ingest.py` (4 node(s), e.g. `test_an_unknown_shape_exits_nonzero_and_records_nothing_for_that_transcript`) | `tests/test_claude_transcripts.py` (38), `tests/test_usage_ingest.py` (31) | — |
| TC-392 | `tests/test_usage_ingest.py::test_no_transcript_text_reaches_any_written_log`; `tests/test_usage_ingest.py::test_each_log_body_is_the_fixed_summary_of_counts_ids_and_timestamps` | `tests/test_usage_ingest.py` (31) | — |
| TC-395 | `tests/test_prompts.py::test_the_close_out_and_headless_leg_run_the_usage_ingest`; `tests/test_prompts.py::test_the_close_out_and_headless_leg_ingest_before_the_handoff_is_written` | `tests/test_prompts.py` (110) | — |
| TC-413 | `tests/test_review_set_walk.py` (7 node(s), e.g. `test_a_drafted_tc_is_in_scope`) | `tests/test_review_set_walk.py` (18) | — |
| TC-421 | `tests/test_expected_failure.py` (11 node(s), e.g. `test_a_declared_value_is_the_stripped_text`) | `tests/test_expected_failure.py` (65) | — |
| TC-422 | `tests/test_expected_failure.py` (8 node(s), e.g. `test_a_count_is_non_overlapping_occurrences`) | `tests/test_expected_failure.py` (65) | — |
| TC-423 | `tests/test_expected_failure.py` (11 node(s), e.g. `test_a_file_gone_from_the_staged_tree_is_not_judged`) | `tests/test_expected_failure.py` (65) | — |
| TC-427 | `tests/test_migrate_vocabulary.py` (53 node(s), e.g. `test_a_binding_whose_outcome_reads_accepted_is_rewritten_to_recorded`) | `tests/test_migrate_vocabulary.py` (90) | `tests/test_migrate_vocabulary_record.py` |
| TC-430 | `tests/test_ruled_open_item_cover.py` | `tests/test_ruled_open_item_cover.py` (32) | — |
| TC-431 | `tests/test_ruled_open_item_cover.py` | `tests/test_ruled_open_item_cover.py` (32) | — |
| TC-435 | `tests/test_component_headers.py` (2 node(s), e.g. `test_every_membership_reader_reads_the_one_join`); `tests/test_gen_components.py` (2 node(s), e.g. `test_seam_placement_reads_the_endpoint_cells_and_no_join`) | `tests/test_component_headers.py` (16), `tests/test_gen_components.py` (25) | `tests/test_components_registry.py` |
| TC-436 | `tests/test_seam_import_forms.py` | `tests/test_seam_import_forms.py` (20) | — |
| TC-438 | `tests/test_rule_sync.py::test_the_carrier_value_cell_has_one_home_and_reads_none_as_empty` | `tests/test_rule_sync.py` (63) | — |
| TC-439 | `tests/test_policy_one_home.py`; `tests/test_policy_one_home.py::test_the_if_shape_migration_folds_an_owner_through_the_one_module_key` | `tests/test_policy_one_home.py` (27) | — |
| TC-440 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | — |
| TC-441 | `tests/test_policy_one_home.py` (whole); `tests/test_rule_sync.py` (1 node(s), e.g. `test_the_need_reader_agrees_with_the_sn_universe_on_the_toml_needs_file`) | `tests/test_policy_one_home.py` (27), `tests/test_rule_sync.py` (63) | — |
| TC-442 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | — |
| TC-443 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | `tests/test_wi_convert.py`, `tests/test_wi_folder_loaders.py` |
| TC-444 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | — |
| TC-445 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | — |
| TC-446 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | — |
| TC-447 | `tests/test_policy_one_home.py` (whole) | `tests/test_policy_one_home.py` (27) | — |
| TC-448 | `tests/test_open_items_assumptions.py` (whole) | `tests/test_open_items_assumptions.py` (3) | — |
| TC-457 | `tests/test_component_headers.py` (6 node(s), e.g. `test_each_carrier_declares_through_its_own_comment_syntax`) | `tests/test_component_headers.py` (16) | — |
| TC-458 | `tests/test_component_headers.py` (4 node(s), e.g. `test_the_census_names_every_finding_class_and_keeps_the_valid_ones`) | `tests/test_component_headers.py` (16) | `tests/test_trajectory_arch.py` |
| TC-459 | `tests/test_component_headers.py` (4 node(s), e.g. `test_the_top_view_reads_the_headers_and_not_the_design_rows`) | `tests/test_component_headers.py` (16) | `tests/test_trajectory_arch.py` |
| TC-460 | `tests/test_gen_components.py::test_the_modules_and_the_seams_follow_the_headers` | `tests/test_gen_components.py` (25) | — |
| TC-461 | `tests/test_acceptance_record.py::test_the_text_digest_takes_its_width_from_the_done_when_digest` | `tests/test_acceptance_record.py` (15) | — |
| TC-462 | `tests/test_if_owner_component.py::test_each_endpoint_takes_one_of_two_forms` | `tests/test_if_owner_component.py` (10) | — |
| TC-463 | `tests/test_if_owner_component.py::test_one_body_per_interface_in_a_file_of_the_right_component` | `tests/test_if_owner_component.py` (10) | — |
| TC-464 | `tests/test_if_owner_component.py::test_only_a_call_row_owned_by_the_imported_component_naming_the_importer_covers` | `tests/test_if_owner_component.py` (10) | — |
| TC-465 | `tests/test_if_owner_component.py::test_a_row_is_internal_to_the_lowest_component_enclosing_every_endpoint` | `tests/test_if_owner_component.py` (10) | — |
| TC-466 | `tests/test_if_owner_component.py::test_a_boundary_row_reaches_requirements_through_the_file_stating_its_body`; `tests/test_if_owner_component.py::test_with_no_scanned_source_a_row_is_placed_by_the_interface_it_constrains` | `tests/test_if_owner_component.py` (10) | — |
| TC-467 | `tests/test_if_owner_component.py::test_connectivity_warns_name_components_not_modules` | `tests/test_if_owner_component.py` (10) | — |
| TC-480 | `tests/test_constrains.py` (1 node(s), e.g. `test_a_design_row_is_placed_through_the_interfaces_it_constrains`); `tests/test_llr_trace_cells.py` (3 node(s), e.g. `test_a_design_row_is_placed_through_the_interfaces_its_cases_name`) | `tests/test_constrains.py` (23), `tests/test_llr_trace_cells.py` (28) | `tests/test_trace.py` |
| TC-481 | `tests/test_llr_trace_cells.py` (3 node(s), e.g. `test_the_loader_refuses_a_key_a_requirement_tier_does_not_declare`) | `tests/test_llr_trace_cells.py` (28) | — |
| TC-482 | `tests/test_llr_trace_cells.py` (3 node(s), e.g. `test_the_implements_index_feeds_the_module_listing`) | `tests/test_llr_trace_cells.py` (28) | — |
| TC-483 | `tests/test_llr_trace_cells.py` (10 node(s), e.g. `test_the_evidence_column_is_generated_from_the_tags`) | `tests/test_llr_trace_cells.py` (28) | — |
| TC-484 | `tests/test_llr_trace_cells.py` (5 node(s), e.g. `test_the_migration_drops_the_three_cells_and_nothing_else`) | `tests/test_llr_trace_cells.py` (28) | — |
| TC-485 | `tests/test_llr_trace_cells.py` (4 node(s), e.g. `test_a_design_row_is_discharged_by_a_case_of_any_kind`) | `tests/test_llr_trace_cells.py` (28) | `tests/test_trace.py` |
| TC-501 | `tests/test_assumption_rules.py::test_the_release_gate_words_an_unproven_risk_by_why_it_reads_unproven` | `tests/test_assumption_rules.py` (192) | — |
| TC-527 | `tests/test_constrains.py::test_a_constrains_id_naming_no_live_interface_fails_the_strict_check`; `tests/test_constrains.py::test_a_live_constrains_cell_passes_and_an_empty_one_is_refused_on_read` | `tests/test_constrains.py` (23) | — |
| TC-528 | `tests/test_constrains.py::test_a_companion_cell_that_does_not_parse_or_constrains_nothing_fails`; `tests/test_constrains.py::test_the_cell_and_the_generator_read_one_grammar` | `tests/test_constrains.py` (23) | — |
| TC-529 | `tests/test_constrains.py::test_a_constraining_row_without_its_companions_is_counted_and_passes` | `tests/test_constrains.py` (23) | — |
| TC-530 | `tests/test_constrains.py::test_constrains_is_traced_and_routed_and_its_companions_are_accepted` | `tests/test_constrains.py` (23) | `tests/test_constrains_git.py` |
| TC-531 | `tests/test_constrains.py` (7 node(s), e.g. `test_each_interface_reaches_a_run_case_through_a_constraining_row_or_a_naming_case`) | `tests/test_constrains.py` (23) | — |
| TC-532 | `tests/test_constrains.py::test_a_name_every_verified_row_already_constrains_is_reported_per_pair`; `tests/test_constrains.py::test_a_name_a_verified_requirement_already_constrains_is_reported` | `tests/test_constrains.py` (23) | — |
| TC-533 | `tests/test_coordinator_guard.py` (3 node(s), e.g. `test_the_guard_reads_its_caller_from_the_agent_tools_session_variable`) | `tests/test_coordinator_guard.py` (123) | — |
| TC-534 | `tests/test_coordinator_guard.py::test_a_guard_command_reads_its_root_from_the_agent_tools_project_variable` | `tests/test_coordinator_guard.py` (123) | — |
| TC-560 | `tests/test_requirement_tree.py` (9 node(s), e.g. `test_a_design_registry_whose_rows_carry_a_parent_loads`) | `tests/test_requirement_tree.py` (79) | — |
| TC-561 | `tests/test_requirement_tree.py` (6 node(s), e.g. `test_a_missing_parent_or_a_cycle_reaches_no_requirement_and_the_walk_returns`) | `tests/test_requirement_tree.py` (79) | — |
| TC-562 | `tests/test_requirement_tree.py` (3 node(s), e.g. `test_a_spine_with_no_child_keeps_one_design_column`) | `tests/test_requirement_tree.py` (79) | — |
| TC-563 | `tests/test_review_set_walk.py` (3 node(s), e.g. `test_a_grandchilds_tagged_file_is_in_the_set`) | `tests/test_review_set_walk.py` (18) | — |
| TC-564 | `tests/test_assumption_rules.py::test_a_boundary_interface_reaches_a_requirement_through_a_grandchild`; `tests/test_assumption_rules.py::test_a_requirement_reached_through_a_grandchild_is_judged_as_through_a_top_row` | `tests/test_assumption_rules.py` (192) | — |
| TC-565 | `tests/test_requirement_tree.py::test_a_case_naming_only_a_grandchild_is_paired_with_its_chains_requirement` | `tests/test_requirement_tree.py` (79) | — |
| TC-566 | `tests/test_requirement_tree.py` (4 node(s), e.g. `test_a_parent_named_by_its_own_case_or_drafted_is_not_reported`) | `tests/test_requirement_tree.py` (79) | — |
| TC-567 | `tests/test_requirement_tree.py` (9 node(s), e.g. `test_a_drafted_grandchild_holds_its_phases_live_reading`) | `tests/test_requirement_tree.py` (79) | — |
| TC-568 | `tests/test_requirement_tree.py::test_the_required_field_check_asks_sr_refs_of_a_top_level_row_only` | `tests/test_requirement_tree.py` (79) | — |
| TC-571 | `tests/test_routed_link_owed.py` (10 node(s), e.g. `test_a_link_moved_alone_puts_its_chain_in_the_model`) | `tests/test_routed_link_owed.py` (16) | — |
| TC-624 | `tests/test_id_watermark.py` (11 node(s), e.g. `test_a_malformed_file_does_not_let_the_writer_discard_the_record`) | `tests/test_id_watermark.py` (47) | — |
| TC-629 | `tests/test_migrate_carrier.py` (5 node(s), e.g. `test_the_if_shape_cli_reports_and_honours_check`) | `tests/test_migrate_carrier.py` (56) | — |
| TC-665 | `tests/test_blackout_window.py` (16 node(s), e.g. `test_a_json_array_template_names_its_cli`) | `tests/test_blackout_window.py` (112) | — |
| TC-691 | `tests/test_contract_home.py` (4 node(s), e.g. `test_the_brief_shows_a_linked_interface_form_as_read`) | `tests/test_contract_home.py` (23) | — |
| TC-692 | `tests/test_contract_home.py` (6 node(s), e.g. `test_a_stale_cell_is_reported_naming_the_interface_and_its_file`) | `tests/test_contract_home.py` (23) | `tests/test_contract_handover_git.py` |
| TC-694 | `tests/test_contract_home.py` (7 node(s), e.g. `test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code`) | `tests/test_contract_home.py` (23) | `tests/test_trace_interfaces.py` |
| TC-695 | `tests/test_role_home.py` (6 node(s), e.g. `test_a_line_outside_the_carrier_or_of_another_keyword_cites_nothing`) | `tests/test_role_home.py` (16) | — |
| TC-696 | `tests/test_role_home.py` (3 node(s), e.g. `test_a_role_tag_fault_fails_both_strict_checks_and_warns_a_plain_run`) | `tests/test_role_home.py` (16) | — |
| TC-698 | `tests/test_role_home.py` (3 node(s), e.g. `test_an_untaken_endpoint_warns_both_checks_and_fails_neither`) | `tests/test_role_home.py` (16) | — |
| TC-717 | `tests/test_no_code_row_text.py` (15 node(s), e.g. `test_a_boundary_file_is_refused_except_in_a_design_row`) | `tests/test_no_code_row_text.py` (20) | — |
| TC-718 | `tests/test_mapping_purpose.py` (8 node(s), e.g. `test_a_malformed_entry_is_a_finding_and_is_left_out`) | `tests/test_mapping_purpose.py` (28) | — |
| TC-719 | `tests/test_loop_order.py` (4 node(s), e.g. `test_an_adjudication_row_outranks_a_spine_work_item`) | `tests/test_loop_order.py` (36) | — |

---

## 2. How a Mark Is Applied (Decision D2)

| Mechanism | Verdict | Argument |
|---|---|---|
| **Module-level `pytestmark = pytest.mark.smoke`** (list-merged on the 3 files with an existing `pytestmark`) | **Recommended** | Honors "a test is `smoke` only when marked" directly in each test file with zero conftest auto-marking; 88 one-line edits (`test_test_evidence.py` already has it) vs ~1,178 per-function decorators; zero mixed-tier files so the evidence-join static AST reader (`smoke_tier_for(path)`) is 100% exact in ~25 ms with zero subprocess collection. |
| **Per-test `@pytest.mark.smoke` decorators** | Rejected as default | Either ~1,178 noisy decorators across 48 files (saving only ~410 tests over module-level: 2,731 vs 3,140) or a 1-per-TC sliver (~265 tests) that drops most cited `Smoke`-TC tests and forces `kitlib/spine.py::tier_findings` to change from `tier_of(path)` to per-node `tier_of(path, node)` returning tier sets for whole-file citations. |
| **Conftest hook reading a declared `SMOKE_MODULES` list** | **Rejected** | Merely `SLOW_MODULES` inverted — still a central hook silently marking tests behind their modules' backs, violating Done-when 1 ("a test is `smoke` only when marked, and an unmarked test runs in the full tier") and breaking structural parity with `project-trajectory/pytest.ini`. |

### Exact edit pattern for existing `pytestmark` files

Four of the 89 marked modules already have a top-level `pytestmark` line:
1. `tests/test_test_evidence.py:31` — already `pytestmark = pytest.mark.smoke` (no edit).
2. `tests/test_adjudicate_act.py:39` — `pytestmark = env_gate_skipif("git")` -> `pytestmark = [env_gate_skipif("git"), pytest.mark.smoke]`.
3. `tests/test_adjudicator_token.py:39` — `pytestmark = pytest.mark.usefixtures("retained_runners")` -> `pytestmark = [pytest.mark.usefixtures("retained_runners"), pytest.mark.smoke]`.
4. `tests/test_session_keep.py:35` — `pytestmark = pytest.mark.usefixtures("retained_runners")` -> `pytestmark = [pytest.mark.usefixtures("retained_runners"), pytest.mark.smoke]`.

All other 85 modules add `import pytest` (if not already imported) and `pytestmark = pytest.mark.smoke` directly after imports.

### Where the rule is stated beside the marker (Done-when 2)

- **Root `pytest.ini`** (comment above `markers =` and description of `smoke:`): states the one-sentence opt-in rule and that unmarked tests run in `full`.
- **`tests/conftest.py`** (comment and docstring above `smoke_tier_for`, where `SLOW_MODULES` stood): states the full rule and documents the static AST mark reader.

---

## 3. The `slow` Marker and Root `pytest.ini` (Decision D3)

### Live readers of `-m slow` / `not slow` / `@pytest.mark.slow`

Verified via `git grep` across all live code, workflows, configs, and tests (excluding archives/logs/reviews/dated plans):
- `.github/workflows/test.yml`: **0** hits (`test` job runs `python -m pytest -q -n auto`; `gate` runs `check.py --jobs 0`).
- `docs/stack.ini` `[tiers]`: already `smoke = -m smoke`, `full = -m "not release"`, `release =`, `all =` (**0** hits; unchanged).
- `docs/stack.ini` `[ci-tiers]`: `push = all`, `pull_request = all` (**0** hits; unchanged; `test_ci_tier_declaration.py` stays green).
- `docs/stack.ini` `[run]` and `[check-suites]`: **0** hits.
- `tests/` (code): only `tests/conftest.py`, `tests/test_smoke_tier.py`, and `tests/test_evidence_join.py` (all updated by this WI).

### Markers remaining in root `pytest.ini` (exact parity with `project-trajectory/pytest.ini`)

**Retire the `slow` marker.** Keep the exact four markers shipped in `project-trajectory/pytest.ini` (preserving `testpaths = tests`, `addopts = --strict-markers`, and `tmp_path_retention_policy = failed` from WI-840):

```ini
[pytest]
# Self-tests for the kit (this meta-repo only). Downstream repos get the kit's
# own pytest.ini via bootstrap; this file uses the same opt-in tier markers
# (project-trajectory/pytest.ini): a test runs in `smoke` only when marked, and
# an unmarked test runs in the `full` and `release` tiers.
#
# Marking rule (WI-1113): an in-process test module (no scaffold, hooked_checkout
# or claimed_lane fixture) carries module-level `pytestmark = pytest.mark.smoke`
# when it is cited as evidence by a live Smoke-tier test case (Accepted or
# Drafted), or is the smoke-tier partition guard (tests/test_smoke_tier.py);
# every other module stays unmarked and runs in `full`.
testpaths = tests
addopts = --strict-markers
# WI-840: a passing test's tmp_path is removed as the test finishes, even under
# a literal --basetemp (which pytest otherwise leaves until its next same-name
# run); a test whose CALL phase fails keeps its directory for the post-mortem
# (a failure only in fixture teardown does not, and removal is best effort).
# tmp_path_factory dirs (module/session fixtures) are not per-test and stay
# until that next run.
tmp_path_retention_policy = failed
markers =
    smoke: opt-in fast in-process checks (module-level pytestmark on Smoke-TC modules and tests/test_smoke_tier.py); widening fallback for iterate checks
    canary: one end-to-end happy path per capability, listed in tests/canary.txt and capped by docs/stack.ini [iterate] canary_max; the iterate checks run it beside the tests a change names
    full: optional label for the pre-merge suite (unmarked tests run there anyway)
    release: slow / hardware / long-running / manual-adjacent; reserved for parity with the shipped template tiers
```

---

## 4. The Evidence-Join Tier Rule (`LLR-260`, `TC-255`, `kitlib/spine.py`) and Other Registry Rows (Decisions D4 & D5)

### Critical code finding in `project-trajectory/scripts/kitlib/spine.py`

Inspecting `project-trajectory/scripts/kitlib/spine.py:1445-1488` (`tier_findings`, `Implements: SR-157, LLR-260`) reveals a direct conflict between two clauses of WI-1113 S5:
- S5 says *"No kit script, component or interface changes"*, **and**
- S5 says *"LLR-260 (under SR-157) says 'this repository binds the tier function to its test-module tiering' and names the tiers 'smoke' and 'slow' ... Both are amended (text only) to the new binding and tier names"*.

In `kitlib/spine.py:1482`, `"slow"` is hardcoded in the shipped library:
```python
elif tier == "Full" and "slow" not in tiers:
    advisories.append(
        "{}: tier Full, but none of its evidence is slow ({})".format(...)
    )
```
Under Row Rule 2 (*every clause a row states is driven by a test its TC names*), `LLR-260` cannot honestly replace `"slow"` with `"full"` while `kitlib/spine.py:1482` still compares against `"slow"`. Furthermore, shipped `project-trajectory/pytest.ini` has **never** defined a `slow` marker (its tiers are `smoke` and `full`); `"slow"` in `kitlib/spine.py` was a meta-repo leak. The **only** caller of `tier_findings` in this repository is `tests/test_evidence_join.py`, `kitlib/spine.py` has SLOC `876` (124 under the 1,000-line ratchet), and no `IF-*` row owns `tier_findings`.

### Decision D4: How `tier_findings` and the live tier reader work

- **Option D4-A (Recommended — align shipped `kitlib/spine.py::tier_findings` to `"smoke"` / `"full"`):**
  1. In `project-trajectory/scripts/kitlib/spine.py::tier_findings` (~5 lines): check `elif tier == "Full" and "full" not in tiers:` and emit `"{}: tier Full, but none of its evidence is full-only ({})"`. Clean cut with no `"slow"` compatibility alias (operator ruling D3); documented in the `RESYNC_PACK.md` entry already owed for `project-trajectory/pytest.ini`.
  2. In `tests/conftest.py`: replace `SLOW_MODULES` and `smoke_tier_for(module_stem)` with a static AST mark reader `smoke_tier_for(module_stem, tests_dir=ROOT / "tests") -> str`:
     - Parses `tests_dir / f"{module_stem}.py"` with `ast.parse` (cached per path via `functools.lru_cache` or simple dict for speed over repeated lookups).
     - Inspects top-level `ast.Assign` targets named `pytestmark` (single `pytest.mark.smoke` attribute call/ref, or `ast.List` / `ast.Tuple` containing it).
     - Returns `"smoke"` when module-level `pytest.mark.smoke` is present, else `"full"`.
  3. **Cost and honesty of static AST reading vs subprocess collection:**
     - *Cost:* ~25 ms total across all test files in `tests/` (pure in-process stdlib `ast`), vs ~5–10 s for a nested `pytest --collect-only` subprocess (the exact anti-pattern WI-1113 retires by deleting `test_smoke_budget.py`!).
     - *Honesty:* 100% exact as long as no unmarked module contains stray per-test `@pytest.mark.smoke` decorators. Test 4 of the successor partition guard (`tests/test_smoke_tier.py`) mechanically enforces that invariant across every `tests/test_*.py` file — so if a future author ever adds a per-test `@pytest.mark.smoke` inside an unmarked module, the guard fails loudly rather than letting `smoke_tier_for` give a false negative/positive.
  4. In `tests/test_evidence_join.py`: `_live_tier_of(path)` checks `p.parts[:1] == ("tests",) and p.suffix == ".py" and (ROOT / p).is_file()` (else `None`) and delegates to `smoke_tier_for(p.stem)`; synthetic unit tests pass `"full"` in place of `"slow"`.
  5. **How the Full-case advisory reads:** `"TC-NNN: tier Full, but none of its evidence is full-only (...)"` — fires when an accepted `Full` case's evidence consists solely of `smoke`-marked modules or non-test files (today 14 cases; drops to 7 under D1: `TC-024`, `TC-025`, `TC-035`, `TC-036`, `TC-055`, `TC-059`, `TC-091`).
- **Option D4-B (Fallback if coordinator insists on zero edits to `kitlib/spine.py`):**
  - Keep `kitlib/spine.py::tier_findings` untouched (checking `"slow"`), have `_live_tier_of` map unmarked modules to `"slow"`, and amend `LLR-260` / `TC-255` ONLY for the opt-in binding while retaining the tier token `"slow"` in both rows. *(Honest under Row Rule 2, but leaves `"slow"` in shipped `kitlib/spine.py` and `LLR-260` after the `slow` marker is retired.)*

### Exact amended row texts (verified 0 findings under `trace_text.no_code_tokens`, 0 `shall` in LLR, every clause tested, within parent `SR-157` / `SR-238`)

#### `LLR-260` (under `SR-157`, `Accepted`, text only — owed to sitting)
- **`title`** *(unchanged)*: `An accepted test case's tier agrees with where its evidence runs`
- **`detail`**:
  > The evidence-cell reader reads a test case's evidence cell as path and test pairs: items separated by a semicolon or whitespace outside a test's bracketed parametrization, a qualified test identifier kept whole with its parametrized suffix, spaces inside the brackets included, a parenthetical note dropped and a path carrying an anchor after a hash mark read as its document. The tier rule judges only accepted test cases, taking the tier a path runs in from a tier function its caller supplies, which answers smoke, full or no tier for a path that is no test the harness runs: a case whose tier is Smoke and none of whose evidence runs in the smoke tier is an error naming the case and its evidence paths, and a case whose tier is Full and none of whose evidence runs outside the smoke tier is an advisory in the same shape, never an error; a Release case and a case below acceptance are silent. This repository binds the tier function to its opt-in smoke marks in a smoke-tier test, so an error fails the smoke tier and every full-suite run.
- **`rationale`**:
  > SR-157 asks the harness to report every declared spine rule violation naming the at-fault row and cell, gating the declared failure set while advisory classes never change the exit code. A test case's tier cell is such a rule: an accepted Smoke case whose evidence carries no smoke mark claims smoke-tier coverage that does not happen, and nothing checked it, so moving or unmarking a test left the cell false. The error names the case and its evidence and gates; the Full-side disagreement understates rather than falsifies, so it stays advisory. Which tier a test runs in is the harness's answer, which the kit cannot read in a stack-neutral way, so the rule is pure over a tier function the project binds. The evidence cell's reading sits in this row because the rule is its first reader; the module listing reads the same cell through it.

#### `TC-255` (verifies `SR-157`, `LLR-260`, `tier = "Smoke"`, `Accepted`, text only — owed to sitting)
- **`method`**:
  > In-process, over literal rows and the live registry read as data. THE CELL: an evidence cell spelled with semicolon, semicolon-space and bare-space separators, a parametrized test identifier, a parenthetical note and a hash anchor reads as path and test pairs, and an empty or absent cell as none; a test identifier whose parametrization carries a space or a semicolon inside its brackets reads as one exact pair. THE TIER RULE, over a literal tier table: a Smoke case with full-only evidence is one error naming it and its evidence; a Smoke case with one smoke item is silent; a Smoke case whose only evidence is a document is an error; a Full case whose evidence is all smoke, and one whose evidence is only a non-test file, are each one advisory and no error; a Full case with full-only evidence and a Release case are silent; a Drafted Smoke case with full-only evidence is not judged. THE LIVE CHECK: bound to this repository's opt-in smoke marks, no accepted Smoke case in the live registry lacks evidence in the smoke tier.
- **`expected`**:
  > Satisfies LLR-260: the cell read as its path and test pairs, a bracketed parametrization kept whole; a Smoke case with no smoke evidence an error and a Full case with no full-only evidence an advisory, accepted rows only; and the live registry clean of Smoke errors.

### Other registry rows found by full-registry search (Decision D5)

Searching every TOML registry (`stakeholder-needs`, `system-requirements`, `low-level-requirements`, `interfaces`, `components`, `assumptions`, `test-cases`) found **14 additional rows** (no new LLR/TC IDs needed from LLR 621–623 / TC 741–743):

1. **`TC-374` (`Accepted`, `Full`, verifies `SR-238`, `LLR-026`) — REQUIRED fix (blocks `check_trajectory.py --strict`):**
   - Its `evidence` cell currently cites 3 tests in `tests/test_smoke_budget_meter.py` (which WI-1113 deletes):
     - `test_a_joined_job_counts_an_exited_grandchild` — tests `kitlib.winjob.create_joined_job()` and `job_cpu_seconds()` directly with **zero** `check_smoke_budget.py` dependency. **Move verbatim** into `tests/test_kitlib_winjob.py` (an unmarked `full`-tier module) so shipped `kitlib/winjob.py`'s Windows job accounting keeps real integration coverage.
     - `test_a_windows_reading_counts_the_exited_grandchild` and `test_an_outside_process_cannot_raise_a_reading` — both drive the retired `scripts/check_smoke_budget.py` and retire with `tests/test_smoke_budget_meter.py`.
   - Update `TC-374` `evidence` to the 6 surviving tests (`test_kitlib_winjob.py` x4 + `test_session_stdin.py` x2) and amend `TC-374` `method` and `expected` (text only, zero code names — verified 0 findings under `trace_text.no_code_tokens` — owed to the sitting):
     - **`method`**:
       > Run the shared job-helper unit checks, the session-kill tree-end integration checks, and the Windows joined-job accounting integration check. Assert that the shared helpers import without loading the Windows kernel library, the session runner reaches the shared declarations, the active-process reader governs the session-tree termination bound (raising on a ten-second overrun or an unopenable live member), the processor-time reader sums user and kernel time, and a newly created unnamed joined job reports the processor time of an exited grandchild.
     - **`expected`**:
       > Satisfies SR-238 and LLR-026: the session job's active-process reader governs the tree-end bound, so an overrun past ten seconds raises naming the survivor and an unopenable live member raises after termination; the shared job helpers import cleanly without loading the Windows kernel library, the session runner uses the shared declarations, and an unnamed joined job's processor-time reading sums user and kernel time and counts exited descendants.
2. **12 Accepted `Full`-tier TCs stating `"in a module registered as slow"` / `"in modules registered as slow"`:**
   - `TC-212`, `TC-230`, `TC-231`, `TC-234`, `TC-238`, `TC-239`, `TC-243`, `TC-249`, `TC-250`, `TC-252`, `TC-254`, `TC-257`.
   - **Recommended (D5):** Amend that one retired phrase in each row's `method` cell to `"in the full tier"` (text only, zero code names, owed to the same sitting) so zero accepted rows describe the retired opt-out `SLOW_MODULES` registration. *(Alternative: defer all 12 to keep the sitting at 3 rows: `LLR-260`, `TC-255`, `TC-374`.)*
3. **`TC-205` (`Accepted`, `Full`):** Its long legacy `method` cell contains `"the cited set includes slow modules, including test_integrate_admission..."` alongside dozens of other legacy code names. **Leave untouched** in WI-1113 (belongs to its own no-code rewrite row).

---

## 5. The Partition Guard's Successor (`tests/test_smoke_tier.py`, Decision D6)

### What `tests/test_smoke_tier.py` asserts today (3 tests, all opt-out)

1. `test_tiering_is_total_smoke_or_slow` — `smoke_tier_for` maps any unlisted stem to `"smoke"` and every `SLOW_MODULES` stem to `"slow"`.
2. `test_wi277_split_modules_stay_slow` — 16 named WI-277 split stems + every `test_traj_*.py` stem map to `"slow"`.
3. `test_slow_modules_are_real_test_files` — every entry in `SLOW_MODULES` exists on disk under `tests/`.

### What replaces them under opt-in (5 tests, `pytestmark = pytest.mark.smoke`)

1. **`test_unmarked_module_defaults_to_full_tier`**: known heavy/full modules (`test_bootstrap`, `test_gen_trajectory`, `test_pre_push_hook`, every `test_traj_*.py`) and a brand-new unmarked file in `tmp_path` map to `"full"`, never `"smoke"` — pinning opt-in deny-by-default.
2. **`test_smoke_mark_reader_handles_single_list_tuple_and_unmarked`** *(bite proof in `tmp_path`)*: `smoke_tier_for` returns `"smoke"` for `pytestmark = pytest.mark.smoke`, `pytestmark = [env_gate, pytest.mark.smoke]`, and `pytestmark = (env_gate, pytest.mark.smoke)`, and `"full"` for an unmarked file, a file with `pytestmark = pytest.mark.usefixtures("x")` alone, a commented-out `# pytestmark = pytest.mark.smoke`, and a missing stem.
3. **`test_every_smoke_marked_module_has_no_heavy_fixture`**: AST-scans every `tests/test_*.py` where `smoke_tier_for(stem) == "smoke"` and asserts (a) no `test_*` function accepts `scaffold`, `hooked_checkout`, or `claimed_lane` as a parameter, and (b) no `test_traj_*.py` module is marked `smoke` — preventing heavy scaffold/e2e modules from accidentally opting into `smoke`.
4. **`test_smoke_marks_are_module_level_so_path_tiering_stays_exact`**: AST-scans every `tests/test_*.py` and asserts that no unmarked module carries a per-test `@pytest.mark.smoke` decorator (or `pytest.param(..., marks=pytest.mark.smoke)`) — guaranteeing that `smoke_tier_for(path)` stays 100% exact for `test_evidence_join.py` with zero mixed-tier false passes.
5. **`test_collection_hook_adds_only_canary_never_a_tier_marker`**: drives `conftest.pytest_collection_modifyitems` directly on two synthetic items (one in `CANARY`, one not) and asserts neither receives `smoke` or `slow`, and only the listed node receives `canary` — proving the opt-out auto-tier hook is gone.

*(No test pins an exact membership count or a hand-picked list of modules, so adding or removing a `smoke` mark never creates a re-stamp churn loop.)*

---

## 6. The Collection Proof (Done-when 5)

### Before and after commands (run from worktree root, outputs in scratch `D:/rt1113/`)

```powershell
# Before (on base commit c1c09f8e3 — already captured as D:/rt1113/co_all.txt = 9,572):
.venv/Scripts/python.exe -m pytest --collect-only -q -p no:cacheprovider -p no:xdist --basetemp D:/rt1113/pt/before > D:/rt1113/before_all.txt

# After (at final WI-1113 commit):
.venv/Scripts/python.exe -m pytest --collect-only -q -p no:cacheprovider -p no:xdist --basetemp D:/rt1113/pt/after > D:/rt1113/after_all.txt
.venv/Scripts/python.exe -m pytest --collect-only -q -p no:cacheprovider -p no:xdist -m smoke --basetemp D:/rt1113/pt/after_smoke > D:/rt1113/after_smoke.txt
```

### Diff method (exact node-id set comparison)

```python
before = {ln.strip() for ln in open("D:/rt1113/before_all.txt", encoding="utf-8") if "::" in ln}
after  = {ln.strip() for ln in open("D:/rt1113/after_all.txt", encoding="utf-8") if "::" in ln}
removed = sorted(before - after)
added   = sorted(after - before)
```

### Complete enumeration of expected collection differences

**Removed node ids (`before - after`: 95 total — 93 retired/replaced + 2 renamed):**
1. **`tests/test_smoke_budget.py` (4 tests — retired budget module):**
   - `test_smoke_tier_stays_within_its_membership_budget`
   - `test_membership_ratchet_bites_past_the_ceiling`
   - `test_the_declared_commit_checks_run_the_strict_lints_before_their_budget`
   - `test_nested_collection_survives_a_non_utf8_console_byte`
2. **`tests/test_check_smoke_budget.py` (73 tests — retired budget module):** all 73 collected parametrized/plain node ids of the deleted module.
3. **`tests/test_smoke_budget_meter.py` (4 tests — retired budget module):**
   - `test_a_windows_reading_counts_the_exited_grandchild`
   - `test_a_posix_reading_counts_a_waited_grandchild`
   - `test_a_joined_job_counts_an_exited_grandchild` *(moved verbatim to `tests/test_kitlib_winjob.py`)*
   - `test_an_outside_process_cannot_raise_a_reading`
4. **`tests/test_smoke_tier.py` (3 tests — replaced by opt-in successor guard):**
   - `test_tiering_is_total_smoke_or_slow`
   - `test_wi277_split_modules_stay_slow`
   - `test_slow_modules_are_real_test_files`
5. **`tests/test_stack_profile.py` (9 parametrized cells — `check_smoke_budget._profile` reader retired):**
   - `tests/test_stack_profile.py::test_each_stack_ini_reader_keeps_its_outcome[check_smoke_budget._profile-{absent,empty,valid,bom,stray,parse,upper,twin,directory}]`
6. **2 renamed tests whose assertions drop the retired budget step / retired 17th cell:**
   - `tests/test_ruled_open_item_cover.py::test_the_audit_runs_the_report_before_the_budget_step` -> `::test_the_audit_runs_the_ruled_cover_report`
   - `tests/test_stack_profile.py::test_the_ruled_read_changes_move_exactly_seventeen_cells` -> `::test_the_ruled_read_changes_move_exactly_sixteen_cells`

**Added node ids (`after - before`: 8 total — 5 successor guard + 1 moved winjob + 2 renamed):**
1. **`tests/test_smoke_tier.py` (5 tests):** the 5 successor opt-in guard tests listed in §5.
2. **`tests/test_kitlib_winjob.py` (1 test):** `test_a_joined_job_counts_an_exited_grandchild` (moved verbatim from `test_smoke_budget_meter.py`).
3. **2 renamed tests:** `test_the_audit_runs_the_ruled_cover_report` and `test_the_ruled_read_changes_move_exactly_sixteen_cells`.

**Expected exact totals:** `len(before) = 9,572`, `len(after) = 9,485` (`9,572 - 95 + 8`), `unexpected_removed = []`, `smoke_after = 3,140`.

---

## 7. Retirements, Live Readers, Baselines, and WI-1032 (Decisions D7 & D8)

### Files deleted (4)
- `scripts/check_smoke_budget.py`
- `tests/test_smoke_budget.py`
- `tests/test_check_smoke_budget.py`
- `tests/test_smoke_budget_meter.py`

### Config sections and CI jobs removed (3)
- `docs/stack.ini` `[smoke-budget]` (lines 97–1107: `max-tests`, `cpu-seconds`, `wall-seconds`, and 1,000+ lines of stamp history — preserved permanently in git history)
- `docs/stack.ini` `[step:smoke]` (lines 1152–1158)
- `.github/workflows/test.yml` `smoke-budget` job (lines 89–115) and its comment on line 27 (`# fewer cores, and a smoke-budget job below that reports the tier's seconds.` -> `# fewer cores.`)

### Updated `[run]` actions in `docs/stack.ini`

```ini
smoke = python project-trajectory/scripts/trace.py --strict && python project-trajectory/scripts/check_trajectory.py --strict && python project-trajectory/scripts/check_docs.py --root . --stale && python scripts/check_resync.py && python -m pytest -q -n auto -m smoke
smoke.desc = the strict lints, docs staleness and RESYNC checks, then the opt-in smoke tier (`-m smoke`); a lint failure stops the run before the tier starts
audit = python project-trajectory/scripts/gen_open_items.py --ruled-cover
audit.desc = the audit, run by hand and at phase close: each ruled open item no work item, later open item or follow_up cell carries (WI-1006), warn-only, so a finding never changes the exit code
```

*(Note: `[check-suites] smoke = python project-trajectory/scripts/run_menu.py smoke` stays valid and unchanged!)*

### Complete inventory of live readers (`git grep` outside `docs/archive/`, `docs/reviews/`, `docs/log*`, `docs/decisions/`, `docs/iteration/`, `docs/handbacks/`, `docs/ratify/`, `docs/ai-template-redesign-*/`, and dated plans/handoffs)

| File | Current reference | Disposition |
|---|---|---|
| `tests/conftest.py` | `SLOW_MODULES`, `smoke_tier_for`, `pytest_collection_modifyitems`, line 786 `[smoke-budget]` comment | Delete `SLOW_MODULES` and collection tier-marking; replace `smoke_tier_for` with static AST reader; update line 786 comment |
| `conftest.py` (root) | Lines 45, 66, 71, 141 citing `SLOW_MODULES` and `smoke-budget` | Reword comments to describe full-tier subprocess tests and callers metering a private job; keep `PYTEST_CPU_CAP_JOB=private` dial intact (`test_cpu_cap.py` pins it) |
| `pytest.ini` | Lines 4–17, 27–28 (`SLOW_MODULES`, `[smoke-budget]`, `test_smoke_budget.py`, `slow` marker) | Replace with opt-in template markers & rule (§3) |
| `docs/stack.ini` | `[smoke-budget]`, `[step:smoke]`, `[run] smoke`, `[run] audit` | Delete `[smoke-budget]` & `[step:smoke]`; update `[run] smoke` & `audit` |
| `.github/workflows/test.yml` | Line 27 comment, lines 89–115 `smoke-budget` job | Remove job and comment |
| `tests/test_smoke_tier.py` | `SLOW_MODULES`, `smoke_tier_for` opt-out assertions | Replace with 5 opt-in successor tests (§5) |
| `tests/test_evidence_join.py` | Opt-out `smoke_tier_for` + `"slow"` unit tests | Bind to static opt-in reader; update unit tests to `"full"` (D4-A) |
| `tests/test_bootstrap.py` | Line 374: `assert len(jobs) >= 3, "expected at least test/smoke-budget/gate..."` | Update to `assert len(jobs) >= 2, "expected at least test/gate, got " + repr(jobs)` |
| `tests/test_ruled_open_item_cover.py` | Line 314–320: asserts `check_smoke_budget.py --mode enforce` in `[run] audit` | Rename to `test_the_audit_runs_the_ruled_cover_report`; assert `steps == [report]` |
| `tests/test_stack_profile.py` | Lines 593–597, 904–944, 965–971: `check_smoke_budget._profile` site + 17-cell count | Remove `_smoke_budget_*` helpers and site (-9 cells); update count 17 -> 16 and rename test |
| `tests/test_step_path_trigger.py` | Lines 173–177: `"smoke"` entry in `own` citing `check_smoke_budget.py` & `test_smoke_budget.py` | Remove `"smoke"` entry from `own` (`test_hook_excludes_smoke_but_gate_keeps_it` uses synthetic profile and stays unchanged) |
| `tests/test_check_iterate.py` | Lines 301, 305 (`SLOW_MODULES` fixture symbol), 356 (`check_smoke_budget` check) | Replace fixture symbol with `CANARY`; assert `all("pytest" not in step for step in lints)` |
| `tests/test_kitlib_winjob.py` | Missing `create_joined_job` live Windows check once `test_smoke_budget_meter.py` retires | Receive `test_a_joined_job_counts_an_exited_grandchild` verbatim (D5) |
| `scripts/check_resync.py` | Line 25 docstring: `like check_smoke_budget.py` | Reword to `like scripts/dev-setup` |
| `project-trajectory/scripts/kitlib/winjob.py` | Lines 8–11 docstring mentioning `scripts/check_smoke_budget.py` | Reword docstring to describe unnamed-job CPU accounting without naming the retired repo-local script (covered by the same RESYNC entry) |
| `project-trajectory/scripts/check_dupes_census.py` | Lines 11, 24 comments comparing to `smoke-budget` ratchet | Reword to cite `the module-size ratchet` only (`excluded=True`, not shipped) |
| `project-trajectory/prompts/worker.template.md` | Line 35 HTML comment (`DISPATCHER NOTES`, stripped before send): past-tense WI-668 history | Leave as historical dispatcher note (changing a prompt template triggers `gen_prompt_catalog.py`), OR clean if strict grep requires it (noted in D8) |
| `docs/registry-machinery-reference.md` | Lines 659–673 describing opt-out and `[smoke-budget]` | Replace with opt-in `smoke` / unmarked `full` description (§8) |
| `docs/process.toml` | Line 327 comment: `its whole in-process tier` | Update to `its opt-in smoke tier` |
| `CLAUDE.md`, `session-protocol/SKILL.md` (x3), `coordinator-cycle/references/recipes.md` (x3), `queue-drill/HANDOFF.md` §9, `project-trajectory/pytest.ini` | Instructions and inverse-pairing comment | Updated verbatim per §8 |
| ~49 `tests/test_*.py` module docstrings | Prose comments explaining why each module was in `SLOW_MODULES` | **Decision D8:** clean up the ~49 one-line docstring mentions to say "full tier" / remove `SLOW_MODULES` so `git grep` returns **0** live hits across `tests/` |
| `docs/work/queued/WI-1030-arch-audit-builds.md` | Line 37: mentions `then the smoke-budget judgement` | Note in Deliverable (or update line 37 alongside WI-1032 under D7) |
| `docs/work/queued/WI-1032-stack-ini-into-process-toml.md` | Lines 21, 24, 39, 74: moves `[smoke-budget]` and its history log | **Decision D7 (S6):** update WI-1032's queued spec to strike `[smoke-budget]` from its section list and Done-when (history stays in git at pre-WI-1113 commit), OR leave queued WI-1032 untouched and record the re-read note in WI-1113's Deliverable |
| `docs/status.md` | Line 201: historical follow-up note citing WI-958 `max-tests` wording | Leave (historical status bullet; `docs/status.md` is regenerated at trunk step) |
| `docs/requirements/open-items.toml` | Closed/historical OI-52 / OI-92 rulings | Leave untouched (historical rulings) |
| `docs/specs/WI-910.md` | Closed spec prose | Leave untouched (historical spec) |

### Baselines & ratchets verified clean

Checked all 7 baselines/ratchets — **zero** entries name `check_smoke_budget`, `test_smoke_budget`, `test_check_smoke_budget`, `test_smoke_budget_meter`, or `test_smoke_tier`:
- `docs/complexity-baseline`: 0 hits
- `docs/flag-axis-baseline`: 0 hits
- `docs/coverage-floors`: 0 hits
- `docs/declared-absences`: 0 hits
- `tests/test_module_size_ratchet.py`: 0 hits (`kitlib/spine.py` is 876 SLOC < 1,000)
- `tests/test_complexity_ratchet.py` & `tests/test_import_layers.py`: 0 hits
- `docs/stack.ini` `[dupes-census]`: 0 hits (`2/2/32` unchanged)

### Verification grep for Done-when 4

```bash
git grep -n -E "SLOW_MODULES|smoke-budget|smoke_budget|max-tests|check_smoke_budget" --   ":!OPERATOR_SCRATCHPAD.md" ":!PROJECT_STATE.html" ":!docs/archive/**" ":!docs/reviews/**"   ":!docs/log*" ":!docs/decisions/**" ":!docs/iteration/**" ":!docs/handbacks/**"   ":!docs/ratify/**" ":!docs/plans/**" ":!docs/ai-template-redesign-*/**"   ":!docs/requirements/open-items.toml" ":!docs/specs/**" ":!docs/status.md"   ":!project-trajectory/RESYNC_PACK.md" ":!docs/work/queued/WI-1113-*"
```
Must return **0 hits** (with `worker.template.md:35`, `WI-1030`, `WI-1032`, and the ~49 test docstrings resolved per D7/D8).

---

## 8. Exact Prose Updates, Byte Budgets, and RESYNC Entry

### 8.1 `CLAUDE.md` (capped at 8,500 bytes; before: **7,773 bytes**)

Line 64 — replace:
```markdown
  tier (`run.cmd smoke`, `tests/conftest.py` `SLOW_MODULES` out) and says so.
```
with:
```markdown
  tier (`run.cmd smoke`, opt-in `@pytest.mark.smoke` tests) and says so.
```
- **Byte delta:** `7,773 -> 7,772` (**-1 byte**, 728 bytes headroom under 8,500).
- **Re-stamp `byte-budget-guard/SKILL.md`** across all **three byte-equal copies** (`project-trajectory/skills/byte-budget-guard/SKILL.md`, `.claude/skills/byte-budget-guard/SKILL.md`, `.agents/skills/byte-budget-guard/SKILL.md`): update the `CLAUDE.md` baseline row (`7,772`, date, `-1: WI-1113, the self-test paragraph names opt-in smoke marks in place of SLOW_MODULES`), then re-measure and re-stamp `project-trajectory/skills/byte-budget-guard/SKILL.md`'s own baseline row (must stay `<= 5,000` bytes; currently `4,655`). Confirm with `pytest tests/test_bootstrap.py -q -k "byte_caps or size_budget or baselines"`.

### 8.2 `project-trajectory/skills/session-protocol/SKILL.md` (3 byte-equal copies; not byte-capped)

Lines 114–119 — replace:
```markdown
`run.cmd smoke` (`[run] smoke`) is the whole in-process tier with its lints,
the iterate checks' widening fallback; tiering is opt-out (`tests/conftest.py`
`SLOW_MODULES`), its membership is ratcheted by `tests/test_smoke_budget.py`
against `max-tests`, and `run.cmd audit` judges its seconds by hand and at
phase close, a breach filed as a re-tier row, never charged to a lane. Do not
run the unfiltered suite inside a build round: the landing runs it.
```
with:
```markdown
`run.cmd smoke` (`[run] smoke`) runs the four strict lints and the opt-in
smoke tier (`-m smoke`), the iterate checks' widening fallback; tiering is
opt-in (module-level `pytestmark = pytest.mark.smoke`, unmarked tests in the
full tier), with no membership cap or smoke budget, and `run.cmd audit` runs
the ruled-open-items coverage report by hand and at phase close. Do not run
the unfiltered suite inside a build round: the landing runs it.
```
Copy byte-identically to `.claude/skills/session-protocol/SKILL.md` and `.agents/skills/session-protocol/SKILL.md` (and run `bootstrap.py --dest . --sync` / `test_skills_sync`).

### 8.3 `project-trajectory/skills/coordinator-cycle/references/recipes.md` (3 byte-equal copies; not byte-capped)

Update all five passages identically across `project-trajectory/skills/`, `.claude/skills/`, and `.agents/skills/`:

1. **Lines 49–52** — delete the `max-tests` folding/re-stamp instruction:
   - *Remove:* `Tell every builder never to fold parametrized cases into one looping test to stay under the smoke tier's max-tests: in-process growth re-stamps the ceiling instead (wi-927 D-002). Two lanes carrying the same re-stamp hunk, byte for byte, merge cleanly (2026-10-18b).`
   - *Replace with:* `Tell every builder never to fold parametrized cases into one looping test: tiering is opt-in (unmarked tests run in the full tier) and there is no smoke-tier test-count ceiling.`
2. **Lines 834–838** — replace `SLOW_MODULES` with unmarked / opt-in smoke marks:
   - *Replace:* `an accepted Smoke TC whose evidence sits in a SLOW_MODULES module fails test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier. Fix it in the lane (move the case to a fast module, a traced-only change) and re-anchor there, never on trunk (wi-958 D-019).`
   - *With:* `an accepted Smoke TC whose evidence carries no opt-in smoke mark fails test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier. Fix it in the lane (mark its in-process evidence module with pytestmark = pytest.mark.smoke, or move its in-process clauses to one) and re-anchor there, never on trunk (wi-958 D-019).`
3. **Lines 1231–1234** — replace `SLOW_MODULES` check:
   - *Replace:* `A TC's tier is the cheapest tier at which every cited arm runs (TC-205's rule): a TC citing any test in SLOW_MODULES is Full. Check each new TC against conftest.SLOW_MODULES before its sitting (wi-960 D-013).`
   - *With:* `A TC's tier is the cheapest tier at which every cited arm runs (TC-205's rule): a TC citing any unmarked (full-only) test module is Full. Check each new TC's evidence modules for pytestmark = pytest.mark.smoke before its sitting (wi-960 D-013).`
4. **Lines 1324–1337** — replace the smoke-budget and `max-tests` re-stamp bullets:
   - *Replace both bullets with one bullet:*
     `- The smoke checks (run.cmd smoke, the iterate checks' widening fallback) run the four strict lints and then pytest -q -n auto -m smoke over the opt-in smoke tier. There is no smoke budget or max-tests ceiling; run.cmd audit runs the ruled-open-items coverage report alone.`
5. **Lines 1412–1415** — delete the `max-tests` pre-check bullet:
   - *Remove:* `- A tests stage's in-process cases can carry the smoke tier past max-tests at its first record-checks run: count the tier first (pytest -q -m smoke --collect-only, against docs/stack.ini's max-tests) and re-stamp in that commit (wi-856 D-002).`

### 8.4 `docs/plans/2026-11-21-queue-drill/HANDOFF.md`

- **§5 Builder rules:** Verified on `c1c09f8e3` that §5 has rules **1 through 13** (no rule 16 exists; rule 5 already names `run_menu.py iterate`, updated by WI-1111). No edit needed in §5.
- **§9 Gotchas (lines 1785–1788)** — replace:
  ```markdown
  - **The smoke tier's membership budget** (`docs/stack.ini` `[smoke-budget]`
    `max-tests`) fails the smoke tier when in-process tests outgrow it.
    Re-stamp it with the reason and about 4% headroom over the measured
    count, never at current+1 (`ff5b15e4a`).
  ```
  with:
  ```markdown
  - **The smoke tier's membership budget** (`[smoke-budget]`, `max-tests`,
    `SLOW_MODULES` and `scripts/check_smoke_budget.py`) retired in WI-1113:
    this repository now uses the template's opt-in `smoke` marks
    (`pytestmark = pytest.mark.smoke`), with unmarked tests in the full tier
    and no ceiling to re-stamp.
  ```

### 8.5 `docs/registry-machinery-reference.md` (lines 659–673)

Replace lines 659–673 with:
```markdown
The default is **opt-in for `smoke` and opt-out for `release`**: a test runs in
`smoke` only when marked `@pytest.mark.smoke` (module-level `pytestmark =
pytest.mark.smoke` in this repo), an **unmarked test runs in `full` and above**
so a forgotten marker can never silently drop a test from the pre-merge suite,
and marking a test `release` opts it *out* of pre-merge. `docs/stack.ini`
`[tiers]` overrides the built-in map with stack-native expressions.
```

### 8.6 `project-trajectory/pytest.ini` (shipped text) & `project-trajectory/RESYNC_PACK.md`

Replace lines 2–9 of `project-trajectory/pytest.ini`:
```ini
# Test discovery + the tier markers the check harness selects with --tier.
# Opt-in @pytest.mark.smoke marks: a test runs in `smoke` only when marked.
# An UNMARKED test runs in the `full` and `release` tiers — the safe default, so
# forgetting a marker can't silently drop a test from the pre-merge suite.
```
(`testpaths`, `addopts`, and the four `markers =` lines stay unchanged.)

**RESYNC entry owed:** `bootstrap.delivery_inventory()` confirms `project-trajectory/pytest.ini` (and under D4-A `project-trajectory/scripts/kitlib/spine.py`, plus `project-trajectory/scripts/kitlib/winjob.py` if its docstring comment is cleaned) are **shipped files** (`in_sources=True, excluded=False`), so `scripts/check_resync.py` requires a §3 entry anchored at the branch's trunk base (`[since c1c09f8e3]`, updated if rebased onto post-WI-1119 trunk):

```markdown
### Opt-in smoke tier wording in pytest.ini and `full` tier token in `kitlib.spine.tier_findings` [since c1c09f8e3]

**What changed.** `project-trajectory/pytest.ini`'s header comment no longer
describes an inverse opt-out pairing with the kit meta-repo (the meta-repo now
uses the same opt-in `smoke` marks). `kitlib.spine.tier_findings` now expects
the caller-supplied tier function to return `"smoke"`, `"full"`, or `None`
(replacing `"slow"`, which the shipped `pytest.ini` never declared), and its
Full-tier advisory reads `"tier Full, but none of its evidence is full-only"`.
`kitlib/winjob.py`'s module docstring drops its mention of a retired meta-repo
script.

**Forced migrations: none** for adopters that do not call
`kitlib.spine.tier_findings` directly. An adopter that binds
`kitlib.spine.tier_findings` to its own test harness changes its tier callback
to return `"full"` in place of `"slow"`.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/kitlib/winjob.py`, `pytest.ini` (comment-only update; optional).
```

*(If D4-B is chosen instead of D4-A, trim this entry to the comment-only `pytest.ini` update with `Forced migrations: none`.)*

---

## 9. Iterate Checks and Landing After WI-1113

1. **Widening fallback in this repo (`iterate_checks.py`):** When a change touches `pytest.ini`, `pyproject.toml`, `.coveragerc`, `requirements-dev*`, a `conftest.py` hook or code outside a named helper, `--wide`, or an unavailable comparison base, `iterate_checks.py` runs `pytest -n auto -m smoke` (**89 modules, 3,140 tests**, down from 4,221) followed by the **16-node canary set** (`tests/canary.txt`).
2. **No-selector run (`LLR-612`):** A stack with `selector = none` (or `auto` on a non-pytest / `files`-mode stack) runs declared lints, `[product] test` + `[tiers] smoke`, and its canary command/list. This repository pins `selector = python-pytest`, so the no-selector path is unaffected locally and still verified by `tests/test_check_iterate.py` (`TC-728`).
3. **Escape classification on a widened landing (`landing_checks.py::classify`, `LLR-617`):** When a landing's whole-change selection widens, `classify` collects `_smoke_nodes` via `pytest --collect-only -m smoke` and marks any failing test outside `_smoke_nodes | canary` as an escape. Shrinking `-m smoke` from 4,221 to 3,140 means regressions in the 59 newly-unmarked in-process modules (1,006 tests) now classify as escapes on a widened run — which is **honest**, because the widened iterate run genuinely did not run them.
4. **Honesty check against WI-1111:** WI-1111 (`SR-252`, `LLR-611`, `LLR-617`) defines widening as running the declared `[tiers] smoke` plus the canary set, with the unfiltered suite at every landing (`landing_checks.py`) catching every miss. Keeping all 182 Accepted `Smoke`-tier TCs' in-process modules (plus WI-1111's 2 Drafted `Smoke`-tier modules and the partition guard) inside `-m smoke` keeps the widening fallback substantial, fast, and 100% consistent with `test_evidence_join.py`.
5. **Shipped text naming this repository's tier sizes:** Verified by `git grep` across `project-trajectory/` (excluding historical `RESYNC_PACK.md` entries): **none** — zero shipped files quote this repository's smoke or full test counts.

---

## 10. Branch Strategy, Commit Order, Per-Commit Tests, and Close-Out

**One branch:** `maint/wi-1113` (rebased or merged onto post-WI-1119 trunk before landing).
**Four ordered commits**, each independently green with hooks on (never `--no-verify`):

### Commit 1 — Opt-in `smoke` marks, static tier reader, `pytest.ini`, guards, and `LLR-260` / `TC-255`
- **Changes:** Add module-level `pytestmark = pytest.mark.smoke` (list-merged on the 3 existing-`pytestmark` files) across the 88 `Smoke`-TC modules (`test_test_evidence.py` already has it) + `tests/test_smoke_tier.py`; update `tests/conftest.py` (delete `SLOW_MODULES` and collection tier-marking, add static AST `smoke_tier_for`); update root `pytest.ini` and `project-trajectory/pytest.ini`; update `project-trajectory/scripts/kitlib/spine.py::tier_findings` (D4-A) + add the `project-trajectory/RESYNC_PACK.md` §3 entry; update `tests/test_evidence_join.py` and replace `tests/test_smoke_tier.py` with its 5 successor tests; amend `LLR-260` and `TC-255` (text only).
- **Why green on its own:** `test_smoke_budget.py` still passes on Commit 1 because `3,140 <= 4,315` (`max-tests`), and `check_resync.py` passes because the RESYNC entry lands with the shipped file edits.
- **Checks to run:**
  - `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py iterate` *(widens because `pytest.ini` and `conftest.py` hook change — exercises the new 3,140-test smoke tier + 16 canaries live!)*
  - `.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider -n 6 tests/test_smoke_tier.py tests/test_evidence_join.py tests/test_dogfood_sync.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_ci_tier_declaration.py tests/test_resync_pack.py`
  - `trace.py --strict`, `check_trajectory.py --strict`, `check_docs.py --root . --stale`, `scripts/check_resync.py`.

### Commit 2 — Retire `[smoke-budget]`, `scripts/check_smoke_budget.py`, its tests, `[step:smoke]`, and CI `smoke-budget` job
- **Changes:** Move `test_a_joined_job_counts_an_exited_grandchild` verbatim to `tests/test_kitlib_winjob.py` and amend `TC-374` (`evidence`, `method`, `expected`); delete `scripts/check_smoke_budget.py`, `tests/test_smoke_budget.py`, `tests/test_check_smoke_budget.py`, `tests/test_smoke_budget_meter.py`; update `docs/stack.ini` (remove `[smoke-budget]` and `[step:smoke]`, update `[run] smoke` and `[run] audit`), `.github/workflows/test.yml`, root `conftest.py`, `scripts/check_resync.py`, `tests/test_bootstrap.py`, `tests/test_ruled_open_item_cover.py`, `tests/test_stack_profile.py`, `tests/test_step_path_trigger.py`, `tests/test_check_iterate.py`, `project-trajectory/scripts/kitlib/winjob.py`, `project-trajectory/scripts/check_dupes_census.py`; clean ~49 `tests/test_*.py` `SLOW_MODULES` docstrings (D8); amend the 12 `"in a module registered as slow"` TCs (D5).
- **Checks to run:**
  - `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py iterate`
  - `.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider -n 6 tests/test_bootstrap.py tests/test_ruled_open_item_cover.py tests/test_stack_profile.py tests/test_step_path_trigger.py tests/test_check_iterate.py tests/test_kitlib_winjob.py tests/test_cpu_cap.py tests/test_smoke_tier.py tests/test_evidence_join.py tests/test_dogfood_sync.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_ci_tier_declaration.py tests/test_resync_pack.py`
  - `check.py --path-triggered`, `ruff format --check`, `ruff check`, `trace.py --strict`, `check_trajectory.py --strict`, `scripts/check_resync.py`.

### Commit 3 — Prose, skills (three byte-equal copies), and byte-budget re-stamp
- **Changes:** Update `CLAUDE.md`, re-stamp `byte-budget-guard/SKILL.md` (3 copies), update `session-protocol/SKILL.md` (3 copies), `coordinator-cycle/references/recipes.md` (3 copies), `docs/registry-machinery-reference.md`, `docs/process.toml` comment, `docs/plans/2026-11-21-queue-drill/HANDOFF.md` §9 (and `WI-1032` / `WI-1030` if D7 confirms). Run `bootstrap.py --dest . --sync` if needed for `INDEX.csv`.
- **Checks to run:**
  - `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py iterate`
  - `.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider -n 6 tests/test_bootstrap.py -k "byte_caps or size_budget or baselines"` + `tests/test_skills_sync.py` + `tests/test_dogfood_sync.py`.

### Commit 4 — Close-out
- **Changes:** Run the §6 collection diff against base and the §7 `git grep` zero-live-readers proof; move `docs/work/queued/WI-1113-repo-tiers-opt-in.md` -> `docs/archive/work/complete/WI-1113-repo-tiers-opt-in.md` with `## Deliverable` before `## Context` (quoting the new smoke count, collection diff, `git grep` proof, byte deltas, and the exact list of amended rows owed to the sitting); add `docs/log.d/WI-1113-repo-tiers-opt-in.md`; run `trunk_step.py --root . --regen` if any generated view moved; run `run_menu.py iterate` and `run_menu.py smoke` once.

### Landing (after WI-1119 lands)
- Rebase/merge onto post-WI-1119 trunk (re-anchoring the `RESYNC_PACK.md` `[since <sha>]` heading if trunk moved, and re-running the collection diff against the new trunk base).
- On the staged landing squash on trunk: run `trunk_step.py --regen`, then `landing_checks.py --work-item WI-1113 --tip maint/wi-1113` (runs the unfiltered ~9,485-test suite once, ~33 minutes) and `landing_checks.py --verify`, commit with the `Landing-Checks:` trailer.
- Hold the amendment sitting for the amended `Accepted` rows (`LLR-260`, `TC-255`, `TC-374`, plus the 12 `TC-*` rows if D5 confirms).

---

## Coordinator Decisions to Confirm

- **D1 — Marking rule (recommended: `Smoke`-TC in-process modules + guard = 89 modules / 3,140 tests):**
  - *Recommended:* Mark every in-process module (no `scaffold`/`hooked_checkout`/`claimed_lane`, outside retired slow set) cited by any live `Smoke`-tier TC (`Accepted` or `Drafted`) plus `tests/test_smoke_tier.py` (**89 modules, 3,140 tests**, down from 4,221).
  - *Alt D1b:* Also mark the 25 surviving conftest-named family pins cited only by `Full` TCs or un-cited (**114 modules, 3,655 tests**).
  - *Alt D1c:* Per-test minimal pin (first fast evidence test per `Smoke`-tier TC, **~265 tests**; drops most cited `Smoke`-TC tests from `-m smoke` and forces a per-node signature rewrite of `kitlib/spine.py::tier_findings`).
- **D2 — How marks are applied (recommended: module-level `pytestmark = pytest.mark.smoke`):**
  - Module-level `pytestmark = pytest.mark.smoke` directly in each marked file (list-merged on the 3 files with an existing `pytestmark`; zero conftest auto-marking).
- **D3 — Retire the `slow` marker in root `pytest.ini` (recommended: yes):**
  - Root `pytest.ini` keeps the exact 4 shipped template markers (`smoke`, `canary`, `full`, `release`); zero live callers invoke `-m slow` or `not slow`.
- **D4 — Shipped `kitlib/spine.py::tier_findings` tier token (recommended: Option D4-A):**
  - *Option D4-A (Recommended):* Update `kitlib/spine.py::tier_findings` (~5 lines, covered by the RESYNC entry already owed for `project-trajectory/pytest.ini`) to expect `"smoke"` / `"full"` / `None` (clean cut, no `"slow"` alias) and emit `"tier Full, but none of its evidence is full-only"`, matching shipped `project-trajectory/pytest.ini` and making the amended `LLR-260` / `TC-255` 100% honest under Row Rule 2.
  - *Option D4-B:* Leave `kitlib/spine.py` completely untouched (strict zero-kit-script-change reading of S5), keep `"slow"` as the non-smoke token in `LLR-260` / `TC-255` / `_live_tier_of`, and amend only the opt-in binding text.
- **D5 — Other registry rows (`TC-374` + 12 `"in a module registered as slow"` TCs):**
  - *`TC-374` (Required):* Move `test_a_joined_job_counts_an_exited_grandchild` verbatim to `tests/test_kitlib_winjob.py`, retire the other 3 tests with `tests/test_smoke_budget_meter.py`, and amend `TC-374` (`evidence`, `method`, `expected` — no code names, owed to sitting).
  - *12 `Full`-tier TCs (`TC-212`, `230`, `231`, `234`, `238`, `239`, `243`, `249`, `250`, `252`, `254`, `257`):* Recommended to amend `"in a module registered as slow"` -> `"in the full tier"` in the same sitting (leave legacy `TC-205` for its own no-code row); alternative is to defer all 12 to keep the sitting at 3 rows.
- **D6 — Successor partition guard (`tests/test_smoke_tier.py`, recommended: 5 tests):**
  - Replace the 3 opt-out tests with the 5 opt-in tests in §5 (unmarked defaults to `full`; static mark-reader bite proof; no heavy fixture in `smoke`; no mixed per-test `smoke` marks in unmarked modules; conftest collection hook adds only `canary`).
- **D7 — Queued specs citing `[smoke-budget]` (`WI-1032`, `WI-1030`, per S6):**
  - *Recommended:* Record in WI-1113's Deliverable that `[smoke-budget]` retired (history preserved in git at pre-WI-1113) and leave `docs/work/queued/WI-1032-*.md` and `WI-1030-*.md` to be updated on trunk when re-read/claimed (keeping WI-1113 strictly within its own work item); alternative is to strike the `[smoke-budget]` bullets in `WI-1032` and `WI-1030` directly in Commit 3.
- **D8 — Clean up prose-only `SLOW_MODULES` docstrings in ~49 test files and `worker.template.md` historical note:**
  - *Recommended:* Clean the ~49 one-line `SLOW_MODULES` comments in `tests/test_*.py` so `git grep` across `tests/` returns 0 hits, while leaving `project-trajectory/prompts/worker.template.md:35`'s past-tense WI-668 HTML dispatcher note untouched (avoids unnecessary `CATALOG.md` churn).

## The coordinator's answers (2026-12-07)

- **D1: the recommended rule, stated in forward terms.** Mark a test module
  `smoke` when a live `Smoke`-tier test case (`Accepted` or `Drafted`) cites
  it as evidence and the module is light, or when it is the partition guard.
  The rule beside the marker must not lean on the retired list: "light"
  means its tests take none of the scaffold, hooked-checkout or claimed-lane
  fixtures and drive no subprocess- or git-driven end-to-end flow, the
  author's call at marking time, as with the shipped template's opt-in
  marks. The initial application takes the retired opt-out list as its
  record of which cited modules are heavy: of the 121 modules a live
  `Smoke` case cites, 33 are in that list and stay unmarked; the
  Deliverable lists all 33 by name with that reason, so the classification
  outlives the list. A future `Smoke` case whose only evidence is unmarked
  fails the evidence-join guard, so the rule enforces itself: the author
  marks a light module or sets the case's tier to `Full` in its own row.
  Not D1b or D1c.
- **D2: confirmed.** Module-level `pytestmark`, list-merged where one exists.
- **D3: confirmed.** The `slow` marker retires; the root `pytest.ini` keeps
  the shipped template's four markers.
- **D4: Option D4-A.** The shipped `pytest.ini` has only `smoke` and
  `full`, so `slow` in the shipped tier rule is this repository's leak into
  the kit, and LLR-260 is amended to "smoke, full or no tier" anyway. This
  departs from the spec's S5 ("no kit script changes"): record the departure
  and its reason in the Deliverable. The RESYNC entry is the plan's §8.6
  (anchored at the branch's trunk base), `scripts/check_resync.py` and
  `tests/test_resync_pack.py` passing.
- **D5: TC-374 as planned (required). The twelve `Full` cases amended in
  the same sitting** (their text would otherwise state a registration that
  no longer exists). TC-205 left; name it in the Deliverable's "found, not
  fixed". Every amended row is listed for one sitting: LLR-260, TC-255,
  TC-374 and the twelve, each by id and cell.
- **D6: confirmed,** with D1's forward criterion folded into guard test 3
  as far as it can be read statically: the heavy fixtures always; add a
  check that a marked module does not import the subprocess module only if
  the 89 marked modules all satisfy it today (say which way it went). Guard
  test 1 may name modules (it is a test, not a row).
- **D7: confirmed as recommended.** Record in the Deliverable that
  `[smoke-budget]` is retired and that WI-1032 and WI-1030 carry stale lines
  about it; the coordinator corrects them on trunk. Do not edit other rows'
  specs on this branch.
- **D8: confirmed.**

**Building beside you:** WI-1119's builder works in
`D:/ai-template-wt-wi1119` and edits SR-252, LLR-611, LLR-613, LLR-616,
TC-727 to TC-734, and probably `tests/test_check_iterate.py` and the
landing tests. It lands first. Do not touch those rows; where you edit
`tests/test_check_iterate.py` or `tests/test_landing_checks.py` (the
`pytestmark` lines), keep the edit to the module head so the merge is
simple. The coordinator merges and resolves; you never merge trunk in.

**Write every file with LF line endings** (this plan arrived CRLF from the
planner and was converted before its commit). Check with
`git ls-files --eol <path>` (`w/lf`).

Ids for the build: none expected (LLR 621 to 623 and TC 741 to 743 held
for a row the build finds it needs; stop and ask before minting).
