# WI-1030 build record (maint/wi-1030)

The build of WI-1030 from its plan (`plan.md`, with the coordinator's
answers D1 to D7). Each section is one commit: what changed, the checks run
before it with their real summary lines, the red-first lines and the one-line
breakage proofs. Breakages were made with a scratch tool that replaces one
byte-exact string, runs the one test node with no parallel workers, restores
the file's bytes and compares `git status --porcelain` before and after.

## Commit 1: checks A and C, check A in the traceability check, SR-253, IF-333, LLR-627, LLR-628, TC-747, TC-748

**What changed.**
- `project-trajectory/scripts/arch_checks.py` (new, CMP-006): check A
  (`domain_check`, its console, summary and report lines), check C
  (`dependency_matrices`, `hub_threshold`, `matrix_lines`) and
  `architecture_findings`, the architecture rules for the audit's bundle.
  States `Contract IF-333:` in its docstring.
- `project-trajectory/scripts/trace.py`: imports `arch_checks`; the findings
  bag gains one field, `domain` (check A's answer), set by one keyword line in
  `analyze`; the console prints its lines in the advisory loop, the summary
  line gains `domain-advisories=<n>` when there is a finding, and the report
  gains a `## Value-domain advisories (warn-only)` section. `exit_code` is
  unchanged.
- Rows (all `Drafted`): SR-253; IF-333 (call, CMP-006, requested by CMP-009),
  its `data` cell generated from its body (`trace.py --regen-forms`); LLR-627
  and LLR-628 (constraining IF-333); TC-747 and TC-748 (evidence generated,
  `--regen-evidence`); the watermark raised (`--bump-ids`: IF 333, LLR 628,
  SR 253, TC 748).
- `tests/test_arch_checks.py` (new): TC-747 and TC-748.
- `tests/golden/{clean,offspine,orphan}.txt` regenerated deliberately
  (`UPDATE_TRACE_GOLDEN=1`): the only change is the new report section and
  the dimensions notice's warning line.
- `tests/test_module_size_ratchet.py`: `trace.py` 3908 -> 3914, reviewed bump
  (D6), reason in its entry.
- `kitlib/bootstrap_manifest.py` ships `arch_checks.py`; `README.md` kit
  contents gains its row; `RESYNC_PACK.md` gains the entry, anchored at
  `c0bf33e5c`.

**Measured on this tree** (the plan's figures, re-checked): check A reports
five boolean-cluster findings (IF-089, IF-200, IF-246, IF-248, IF-294, each
two or more `whether` switches in one clause), no duplicate label and no
catch-all, and the notice that 0 of 397 design rows declare a dimensions cell
(246 interface forms judged). Check C: CMP-008 56 modules, 201 import edges,
propagation cost 0.25, separable clusters, ranked first; CMP-009 23 modules,
24 edges, 0.06; CMP-007 23 modules, 7 edges, 0.01; CMP-006 43 modules, 169
edges, 0.17, not a candidate.

**Red first.**
- The tests before the module:
  `ERROR tests/test_arch_checks.py - FileNotFoundError: [Errno 2] No such file or directory: 'D:\ai-template-wt-wi1030\project-trajectory\scripts\arch_checks.py'`
  (`1 error in 0.30s`).
- The traceability wiring before it existed (the module in place):
  `FAILED tests/test_arch_checks.py::test_the_traceability_check_prints_the_advisories_and_still_passes`
  with `AttributeError: 'Findings' object has no attribute 'domain_advisories'`
  (`1 failed, 23 passed in 0.90s`); the field became one `domain` field once
  the composer budget below was met.
- The first iterate run caught three of the change's own reds, each fixed:
  `test_trace_coherence.py::test_analyze_is_a_composer_and_stays_one`
  (`analyze is 244 lines (was 553; composer budget 240)`: the check's answer
  became one field and one keyword line), the three `test_trace_golden.py`
  goldens (regenerated deliberately, the new section only), and, in the
  importer run, `test_complexity_ratchet.py::test_c901_census_exactly_matches_the_committed_baseline`
  (`arch_checks.py:_cycles baseline absent -> now 11`: the cycle reading
  became a mutual-reachability grouping over a shared `_reachable`) and
  `test_derive_stage.py::test_this_repo_s_committed_stage_is_current`
  (the views regenerated with `trunk_step.py --root . --regen`). The first
  iterate run's `test_check_harness.py::test_minimal_project_passes` red was
  this session's own environment (a `PYTEST_ADDOPTS` base-temp the nested
  scaffold run inherited, pytest exit 4); it passes without it.
- The commit hook's first attempt refused the commit at its path-triggered
  `complexity` step: `check_complexity: FAIL - ... arch_checks.py::_clusters
  cognitive None -> 16`, and `_dimensions_findings` 20, `_form_findings` 21,
  `_interface_edges` 27, `domain_check` 22. Each was decomposed outward into
  sibling functions, no baseline row added: `check.py --path-triggered`
  then read `check_complexity: OK - 165 row(s) over 15, unchanged from
  baseline.` and `readability: OK - no worsening (index against HEAD)`,
  `RESULT: PASS`. Its `dupes-census` warning (`4 group(s) ... vs the stamped
  baseline 2 / 2 / 32`) is the tree's before this change: the four groups
  are in `agent_policy`, `check_trajectory`/`gen_release_checklist`,
  `contract_home`/`row_text_gate` and `iterate_checks`/`landing_checks`.

**Breakage proofs** (one line each; every run restored byte-exact with `git
status` unchanged):
- `key = label.casefold()` -> `key = label`:
  `test_a_duplicate_label_is_reported_in_each_enumeration_shape -> 1 failed in 0.22s`
- `lambda x: out_of_domain or _declares(x, rest)` -> `lambda x: out_of_domain`:
  `test_a_catch_all_with_a_declared_behaviour_is_not_reported -> 1 failed in 0.23s`
- `BOOLEAN_MIN = 2` -> `BOOLEAN_MIN = 3`:
  `test_two_booleans_are_a_cluster_and_one_is_not -> 1 failed in 0.22s`
- `if llrs and not any((r.get("Dimensions") or "").strip() for r in llrs):` -> `if False:`:
  `test_zero_dimensions_input_is_a_notice_and_the_forms_are_still_judged -> 1 failed in 0.24s`
- `if degree[m] >= hub_threshold(n)` -> `>`:
  `test_a_hub_at_the_threshold_is_excluded_and_its_clusters_separate -> 1 failed in 0.26s`
- `pairs * COUPLING_DIVISOR >= n * (n - 1)` -> `>`:
  `test_a_coupling_of_one_fifth_is_the_boundary -> 1 failed in 0.27s`
- `if n > trajectory_arch.TOP_VIEW_MAX and` -> `>=`:
  `test_an_oversized_coupled_core_is_a_candidate_and_ten_modules_are_not -> 1 failed in 0.31s`
- `if not ep.files:` -> `if False:`:
  `test_every_missing_endpoint_is_named -> 1 failed in 0.27s`
- `w == v or (w in reach[v] and v in reach[w])` -> `w == v or w in reach[v]`:
  `test_a_cross_component_cycle_is_reported -> 1 failed in 0.27s`
- `trace.py`'s `+ arch_checks.console_lines(findings.domain)` -> removed:
  `test_the_traceability_check_prints_the_advisories_and_still_passes -> 1 failed in 0.27s`

**Checks before the commit** (real summary lines):
- `run_menu.py iterate` (23 changed paths against `3b054eba71`, after the
  decomposition above): check_resync `OK, 3 shipped path(s) changed; entry
  anchored at c0bf33e5c...`; check_docs `OK - 3938 doc(s), 3946 intra-repo
  link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31 SR=143
  LLR=397 TC=477 orphans=0 integrity=0 ... drafts=5 ...`;
  `check_trajectory.py --strict` `clean (1125 work item(s), 1004 done (89%),
  37 cancelled, graph acyclic).`; tests `2282 passed, 3 skipped, 7 warnings
  in 449.06s (0:07:29)`; `iterate: passed in 449.7s wall.`
- After the decomposition: `test_complexity_ratchet.py` with
  `test_arch_checks.py`, `25 passed in 1.48s`.
- The importers of the changed modules the iterate selection narrowed away
  (`trace.py` is named by 95 test files and the selection kept 49;
  `bootstrap_manifest.py` by 6, kept 4), with the whole-tree tests, run with
  `-n 6`: 61 test modules, `2 failed, 1913 passed, 2 skipped in 1824.99s`;
  the two reds (`test_complexity_ratchet`, `test_derive_stage`) are fixed above
  and re-run with the whole-tree set and this commit's own modules:
  `158 passed, 1 skipped in 31.14s` (`test_derive_stage.py`,
  `test_complexity_ratchet.py`, `test_import_layers.py`,
  `test_module_size_ratchet.py`, `test_dogfood_sync.py`,
  `test_resync_pack.py`, `test_arch_checks.py`, `test_trace_golden.py`,
  `test_trace_coherence.py`).
- `trace.py --root . --strict` exit 0 and `check_trajectory.py --root .
  --strict` `clean`, as in the iterate lints above.

## Commit 2: the dashboard's advisory section for checks A and C

**What changed.**
- `project-trajectory/scripts/rendering/traj_arch_suggest.py` (new, CMP-009,
  `Requests: IF-333`): `arch_suggestions_block(root)` renders the How
  (SW architecture) tab's `Architecture suggestions (advisory)` section under a
  banner saying the checks never gate: check A's findings counted by class
  with its notices; check C's summary table, each component's module grid
  (`x` where the row's module imports the column's, with a numbered key), its
  excluded hubs, its clusters and its unplaced endpoints, then the
  component-level edges, the cycles and the modules in no component. "" when
  there is nothing to show.
- `gen_trajectory.py`: imports the view and splices the section after the
  runtime flows through `_splice_suggestions`, a sibling function (a guard
  inside `build_html` raised its cognitive complexity 27 -> 29, which the
  hook's complexity step refuses).
- `arch_checks.py`: a one-module component was reported as a decomposition
  candidate (commit 1 passed its `vacuous` flag in the `candidate` slot); the
  dashboard test caught it (`check C): 2 candidate(s)` where one was owed),
  and the vacuous test now asserts it is no candidate.
- Rows (`Drafted`, text only): LLR-627 and LLR-628 gain the dashboard
  sentence; TC-747 and TC-748 gain the section's render and the generated
  dashboard; their evidence regenerated.
- `kitlib/bootstrap_manifest.py` ships the view; `README.md` names it; the
  RESYNC entry gains the section and the two files.
- The views regenerated (`trunk_step.py --root . --regen`): `PROJECT_STATE.html`
  carries the section (4,342,556 bytes against the size budget's 4,630,000).

**Red first.** The three dashboard tests before the view:
`FAILED tests/test_arch_checks.py::test_nothing_to_suggest_renders_nothing`,
`...::test_the_suggestion_section_shows_both_checks_as_advice` (each
`ImportError: cannot import name 'traj_arch_suggest' from 'rendering'`) and
`...::test_the_dashboard_carries_the_section_on_its_architecture_tab`
(`assert '<h2>Architecture suggestions (advisory)</h2>' in ...` the panel);
`3 failed, 24 passed in 1.92s`.

**Breakage proofs** (each restored byte-exact, `git status` unchanged):
- `if not (check.findings or check.notices or shown):` -> `if True:`:
  `test_the_suggestion_section_shows_both_checks_as_advice -> 1 failed in 0.27s`
- `shown = [m for m in report.components if not m.vacuous]` -> `shown = report.components`:
  `test_nothing_to_suggest_renders_nothing -> 1 failed in 0.24s`
- `gen_trajectory.py`'s `panel = _splice_suggestions(panel, root)` -> removed:
  `test_the_dashboard_carries_the_section_on_its_architecture_tab -> 1 failed in 0.60s`
- `"candidate": False` -> `"candidate": True`:
  `test_a_one_module_component_is_vacuous -> 1 failed in 0.26s`

**Checks before the commit.**
- `check.py --path-triggered`: dupes-census, complexity, readability all
  `PASS`, `RESULT: PASS`.
- `run_menu.py iterate` (14 changed paths against `547a58f642`): check_resync
  `OK, 5 shipped path(s) changed`; check_docs `OK - 3938 doc(s), 3946
  intra-repo link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31
  SR=143 LLR=397 TC=477 orphans=0 integrity=0 ...`; `check_trajectory.py
  --strict` `clean (1125 work item(s), ...)`; tests `936 passed in 180.70s
  (0:03:00)`; `iterate: passed in 181.3s wall.`
- The importers of `gen_trajectory.py`, the rendering view, `arch_checks.py`
  and the manifest the selection left out (13 modules), with
  `test_complexity_ratchet.py`, `test_dogfood_sync.py`, `test_resync_pack.py`,
  `test_dashboard_size_budget.py` and `test_arch_checks.py`, `-n 6`:
  `537 passed, 1 skipped in 299.14s (0:04:59)`.
