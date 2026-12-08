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

## Commit 3: the audit, its parts, its mechanical and judgement halves, and the filing

**What changed.**
- `project-trajectory/scripts/audit.py` (new, CMP-009, `Requests: IF-333,
  IF-334, IF-335`, states `Contract IF-336:`): the closed part set
  (`selected_parts`), the findings bundle (`bundle.json`,
  `findings-bundle.md`, under `out/audit/<stamp>/` or `--bundle`), the
  ruled-cover part (`ruled_cover_argv`), the arch part's mechanical half (the
  architecture rules, check A, check C, the complexity census, the
  readability report, the duplicates census, the architecture map written
  into the bundle, then `[audit] tools`, a missing program or module recorded
  `not-installed`), the hats part's worksheet, and both judgement halves
  (`--mechanical-only` skips them). Exit 0, 1 for a failed or refused session
  or findings, 2 for a refusal before a part's next step.
- `project-trajectory/scripts/audit_session.py` (new, CMP-008,
  `Requests: IF-102`, states `Contract IF-334:`): the route from the enabled
  pool only (the strong tier, or `--route`), refusing an absent, empty,
  unreadable or malformed pool, an unknown route, an entry the pool lacks or no
  strong route, naming `docs/agents-enabled` and how to enable a route (D3);
  the session through `session_service.call`; the spine guard (every file git
  tracks or would track under `docs/requirements/`, `docs/test/` and
  `docs/runtime-flows.md`, hashed before and after); the arch brief and the
  hats briefs (scope, batches of four by default, D7, each need's
  applicable perspectives from `hats.applicable`).
- `intake.py`: `file_audit_findings` (states `Contract IF-335:`), the
  `## Dispositions` parser and the one mint; an `[open_item]` table on a
  block mints its pending open item beside the work item.
- `docs/stack.ini`: `[run] audit` runs the audit; a new `[audit] tools` key,
  empty; `Contract IF-022:` gains the key, and IF-022's `data` cell is
  regenerated in the same commit (`--regen-forms`; the hand-over passes, body
  and cell both moving). `stack.ini.template`: `[run]` is active with the
  audit (D3), the examples stay commented, and `[audit] tools` ships empty
  with its commented examples (D4). `gitignore.template`: `out/audit/`.
- Rows (`Drafted`): IF-334, IF-335, IF-336 (cells generated from their
  bodies); LLR-629 to LLR-633; TC-749 to TC-753; the watermark raised (IF 336,
  LLR 633, TC 753). TC-431 (accepted) amended, text only, below.
- Tests: `tests/test_audit.py` (new, TC-749 to TC-753);
  `test_ruled_open_item_cover.py` (the declared audit action is the audit
  command, its ruled-cover part's one step the report alone, read in process,
  the module staying light); `test_bootstrap.py` (a scaffold's `[run]`
  declares the audit and ships `scripts/audit.py`); `test_run_devsetup.py`
  (its scaffold fixture adds its capability inside the scaffold's `[run]`
  section, which a second `[run]` would refuse);
  `test_module_size_ratchet.py` (`intake.py` 1947 -> 1954, D6, reason in its
  entry).
- `kitlib/bootstrap_manifest.py` ships both scripts; `README.md` kit contents
  gain their row; the RESYNC entry gains the audit, the optional
  `docs/stack.ini` lines and the `.gitignore` line, and its title.
- The views regenerated.

**The existing rows read against the change (D5(a)).**
- LLR-047 (the run menu): unchanged and still true: the menu forwards
  `run.cmd audit <part>` as one literal argument, and the audit capability is
  one more declared line.
- LLR-370 (the ruled-cover rule and report): unchanged and still true: it
  states the report, and says nothing of the audit; the report is unchanged.
- LLR-168 and LLR-251 (the roster reader, `speaks_for`): unchanged and still
  true: the hats part reads the roster through the same loader and evaluator.
- **TC-431 (accepted) is amended, text only**: its method read "Read the
  declared audit action: its one step runs the report and nothing else." and
  its expected "the audit runs it alone"; the declared action is now the audit
  command. Method now: "Read the declared audit action and the audit's
  ruled-cover part: the action runs the audit command, and that part's one
  step runs the report with its ruled-cover option and nothing else."
  Expected now: "the audit's ruled-cover part runs it alone". Owed to the
  sitting as an amendment (cells `Method`, `Expected`).

**Red first.** The test module before the scripts:
`ERROR tests/test_audit.py - FileNotFoundError: [Errno 2] No such file or
dire...` (`1 error in 0.28s`). With the scripts in place and the stack
profiles not yet changed: `8 failed, 11 passed in 15.61s`, among them
`KeyError: 'run'` (the template's `[run]` was still commented) and a
`TypeError` from the arch half calling check A's console lines with the
retired two-argument form; both fixed in the code. Two more reds were the
stand-in's, not the code's: it read the brief on standard input in the
console's code page (the em dash arrived mangled), and it wrote the brief in
text mode (doubling line breaks on Windows); it now reads and writes UTF-8
bytes. A first `check_trajectory.py --strict` then refused
`cross-component import scripts/audit_session (CMP-008) ->
scripts/spine_carrier (CMP-006) has no declared IF-### seam at the
importing file`: CMP-008's requestor endpoints on the carrier rows are taken
by tagged files, so `audit_session.py` carries `Requests: IF-102`, as the plan
said.

**Breakage proofs** (each restored byte-exact, `git status` unchanged):
- `audit.py` `if len(parts) == 1 and parts[0] in PARTS:` -> `if parts[0] in PARTS:`:
  `test_any_other_argument_is_refused_naming_the_set -> 1 failed in 0.99s`
- `audit.py` `return importlib.util.find_spec(argv[2]) is not None` -> `return True`:
  `test_the_arch_mechanical_half_bundles_every_instrument_and_tool -> 1 failed in 2.08s`
- `audit_session.py` `if not entries:` -> `if False:`:
  `test_an_absent_or_empty_pool_refuses_with_no_session -> 1 failed in 1.68s`
- `audit_session.py` `if changed:` -> `if False:`:
  `test_a_session_that_changes_the_spine_is_refused_and_files_nothing -> 1 failed in 2.06s`
- `audit_session.py` `if size < 1:` -> `if size < 0:`:
  `test_an_unknown_need_or_a_batch_below_one_is_refused_before_any_session -> 1 failed in 2.37s`
- `audit_session.py` `unknown = [t for t in wanted if t not in by_id]` -> `unknown = []`:
  same test `-> 1 failed in 2.09s`
- `audit_session.py` `TIER = "strong"` -> `TIER = "quick"`:
  `test_an_unknown_or_ineligible_route_refuses -> 1 failed in 1.31s`
- `audit_session.py` `if len(text) <= EXCERPT_CHARS:` -> `if True:`:
  `test_a_long_bundle_is_cut_in_the_brief_and_named_whole -> 1 failed in 0.36s`
- `intake.py` the parse's refusal dropped (`... where)` -> `... where)[0], None`):
  `test_a_malformed_block_files_nothing -> 1 failed in 1.28s`
  (a first attempt, `if refusal or not drafts:` -> `if not drafts:`, left the
  test passing: an empty draft list still returns the refusal, so that line
  guards nothing alone)
- `intake.py` the mint call -> `return [], None`:
  `test_valid_findings_mint_work_items_and_an_open_item -> 1 failed in 1.69s`

**Checks before the commit.**
- `check.py --path-triggered`: `RESULT: PASS` (its readability step warns
  of boolean-literal call sites in `tests/test_bootstrap.py`, 5 -> 8, a
  measure declared non-gating).
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=143 LLR=402
  TC=482 orphans=0 integrity=0 ... drafts=15 ... interfaces=249
  interface-findings=0 ... domain-advisories=5`.
  `check_trajectory.py --root . --strict`: `clean (1125 work item(s), 1004
  done (89%), 37 cancelled, graph acyclic).`
  `row_text_gate.py --staged`: `ok row-text-no-code no requirement or
  architecture row adds a code token or a file name its tier may not name`.
- `run_menu.py iterate` (26 changed paths against `d45d319691`): check_resync
  `OK, 10 shipped path(s) changed`; check_docs `OK - 3938 doc(s), 3946
  intra-repo link(s), 0 broken.`; the two strict lints as above; tests
  `1350 passed, 17 skipped in 216.46s (0:03:36)`; `iterate: passed in 217.0s
  wall.`
- The importers of `intake.py`, `audit.py`, `audit_session.py`, the manifest,
  the stack profile template and the gitignore template the selection left out
  (50 modules, `test_integrate.py`, `test_hats.py`, `test_dogfood_sync.py`,
  `test_import_layers.py` and `test_complexity_ratchet.py` among them), `-n 6`:
  `2473 passed, 1 skipped in 2376.66s (0:39:36)`.

## Commit 4: the audit-critique skill, its index row and its agent copies, LLR-634, TC-754

**What changed.**
- `project-trajectory/skills/audit-critique/SKILL.md` (new, `scope: kit`):
  the shared rules (the bundle as evidence, a nonzero exit code as evidence
  and a tool `not-installed` as unrun, checks A and C as questions; nothing
  written under `docs/requirements/`, `docs/test/` or to
  `docs/runtime-flows.md`; every finding a `## Dispositions` block, an
  `[open_item]` table for an operator's call), the architecture procedure
  (judged against `docs/rubrics/architecture-decomposition.md` by anchor id,
  A1 to A8 and B1 to B4, none restated; a component called under-decomposed
  only with a candidate cut argued under A7; the components ranked by what a
  refactor would gain) and the perspectives procedure (each applicable
  perspective's question put to the need's system requirements, a missing
  obligation filed naming the perspective). Shaped like
  `render-dashboard-critique`; the audit's briefs name it.
- `project-trajectory/skills/INDEX.csv` regenerated (`gen_skills_index.py
  --skills project-trajectory/skills`, 34 skills); `.claude/skills/` and
  `.agents/skills/` carry byte-identical copies.
- Rows (`Drafted`): LLR-634 and TC-754; evidence regenerated; the watermark
  raised (LLR 634, TC 754). The RESYNC entry names the skill and the index.
- The views regenerated.

**Red first.** The two skill tests before the skill:
`FileNotFoundError: [Errno 2] No such file or directory:
'...\project-trajectory\skills\audit-critique\SKILL.md'` and
`AssertionError: assert '\naudit-critique,kit,' in '# GENERATED by
scripts/gen_skills_index.py ...'`; `2 failed, 23 deselected in 0.42s`.

**Breakage proofs** (each restored byte-exact, `git status` unchanged):
- the skill restating A1 (`citing its anchors by id (A1 to A8` -> `citing
  its anchors (A1, each boundary hides a named decision; A1 to A8`):
  `test_the_skill_states_both_procedures_and_cites_the_rubric -> 1 failed in
  0.40s`. A first run of this breakage passed: the restatement check compared
  case, so the anchor's statement in lower case slipped by; it now compares
  case folded.
- `End your answer with a \`## Dispositions\` section` -> `End your answer
  with a findings section`: the same test `-> 1 failed in 0.32s`
- the `.claude` copy drifting (`**Shared rules.**` -> `**Shared rules:**`):
  `test_the_skill_is_indexed_and_its_copies_are_the_kits -> 1 failed in 0.32s`

**Checks before the commit.**
- `check.py --path-triggered`: `RESULT: PASS`; `check_resync`: `OK, 11
  shipped path(s) changed`.
- `run_menu.py iterate` (15 changed paths against `e2fbff0c58`): check_resync
  `OK, 11 shipped path(s) changed`; check_docs `OK - 3938 doc(s), 3946
  intra-repo link(s), 0 broken.`; `trace.py --strict` `Traceability: SN=31
  SR=143 LLR=403 TC=483 orphans=0 integrity=0 ... drafts=17 ...`;
  `check_trajectory.py --strict` `clean (1125 work item(s), 1004 done (89%),
  37 cancelled, graph acyclic).`; tests `387 passed in 54.08s`; `iterate:
  passed in 54.6s wall.`
- Every test module naming the skills directory or its index (24, among them
  `test_skills_index.py`, `test_skill_materialization.py` and
  `test_bootstrap.py`), with the whole-tree set, `-n 6`: `1045 passed, 2
  skipped in 363.23s (0:06:03)`.

## Commit 5: SR-253's fan-out re-stamp, the dry run's one advisory

The dry run (below) found no strict finding; with the rows flipped it warned
`SR SR-253 has 8 direct LLR children, over the declared bound of 7`. SR-253's
rationale now records its `Fan-out re-stamp:` (the eight design rows are the
capability's independently observable decisions), which clears the warning.
Text only, on a `Drafted` row; the views regenerated.

**Checks before the commit.** `run_menu.py iterate` (5 changed paths
against `24563efa5f`): the four lints `ok` (`trace.py --strict`
`Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`;
`check_trajectory.py --strict` `clean (...)`), tests `16 passed in 24.51s`,
`iterate: passed in 25.0s wall.`

## The dry run (before the close-out)

In a throwaway clone of the branch under `D:/rt1030/` (`git clone`, deleted
after each run), a scratch script set `status = "Accepted"` on SR-253,
LLR-627 to LLR-634 and TC-747 to TC-754, each read `Drafted` first and the
registries re-parsed; then the act's record copy was written by the kit's own
copy step, `baseline_snapshot.copy_live` (the step `intake.py snapshot`
calls), on the clone.

- At `24563efa5`: flips alone, `trace.py --root . --strict` exit 1 with
  seventeen `FINDING (acceptance record)` lines (`... is ABSENT from the
  docs/archive/last_accepted snapshot`), `orphans=0`, no other finding; with
  the record copy (it left TC-431 owed), exit 0, no FINDING line, and one
  advisory on a flipped row: `SR SR-253 has 8 direct LLR children, over the
  declared bound of 7`. Fixed by commit 5.
- At `73a9379e3`: flips alone, exit 1, the same seventeen acceptance-record
  findings and no other; with the record copy (TC-431 left owed), exit 0, no
  FINDING line, no advisory on a flipped row but check A's five,
  `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0
  verified-mechanized=136 verified-demonstrated=7 verified-vouched=0
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=249 interface-findings=0 ac-advisories=1
  paraphrase-advisories=2 domain-advisories=5`; `check_trajectory.py --root .
  --strict` `clean (1125 work item(s), 1004 done (89%), 37 cancelled, graph
  acyclic).`

## Commit 6: the close-out

The spec's `## Deliverable` (before `## Context`, every Done-when box ticked),
the move with `spec_move.py --root .` to
`docs/archive/work/complete/WI-1030-arch-audit-builds.md`, its `specref`
cleared to `""`, `check_docs.py --root .` (`OK - 3938 doc(s), 3946 intra-repo
link(s), 0 broken.`), the log fragment `docs/log.d/WI-1030-arch-audit-builds.md`,
and the regenerated views.

**Checks before the commit.** `run_menu.py iterate` (7 changed paths against `73a9379e3d`): `no test - the change is records or lint-held state`; the four lints `ok` (`check_trajectory.py --strict` `clean (1125 work item(s), 1005 done (89%), 37 cancelled, graph acyclic).`); `iterate: passed in 13.1s wall.` `check.py --path-triggered` `RESULT: PASS`; `check_figures.py --root . --strict` names none of this item's five declared figures.

## Commits 7 and 8: review round 1

**Review round 1** (range `c0bf33e5c..cd157641a`). Reviewers: Sol
(`gpt-6.1-sol`, reasoning effort low, via `codex exec`, a code half and a docs
half) and Neon (`gemini-4-neon-low`, via `agy`), Neon APPROVE. Sol's findings,
each adopted by the coordinator's ruling, and the fix commit `4e35b35c0`:

- [MAJOR] a declared `{py} -m absent_package.tool` made the module probe raise
  `ModuleNotFoundError` and aborted the audit. Ruling 1: any exception from the
  probe records the tool `not-installed` with the probe's error as the reason
  (`audit._missing`). Red first: `FAILED
  tests/test_audit.py::test_a_tool_whose_probe_fails_is_not_installed_with_its_reason`,
  `ModuleNotFoundError: No module named 'absent_package_wi1030'`. Breakages:
  the probe's `except Exception` narrowed to `ImportError`, and to
  `ValueError` (the empty-name probe), each `-> 1 failed in 0.86s`. LLR-630 and
  TC-750 state and drive it.
- [MINOR] a vacuous component's unplaced endpoints were dropped by both
  renderers, and a report holding only unplaced endpoints hid the dashboard
  section. Ruling 2: every component's endpoints are rendered, and such a
  section is kept. Red first: `FAILED
  tests/test_arch_checks.py::test_a_vacuous_owner_still_names_its_unplaced_endpoints`
  (`assert '  untaken endpoint: IF-001 consumers CMP-002, ...' in
  ['CMP-001: 1 module(s), vacuous', ...]`). Breakages, each `-> 1 failed`:
  the vacuous branch's endpoint lines in `matrix_lines` removed (0.25s); the
  vacuous `_component`'s `_unplaced(matrix)` -> `""` (0.27s); `shown` back to
  non-vacuous components only (0.27s); the guard without `report.missing`
  (0.30s). LLR-628 and TC-748 state and drive it.
- [MINOR] SR-253 gave every audit part a judgement session; `ruled-cover` has
  none. Ruling 3: its requirement and acceptance criteria give the judgement
  half to the architecture and perspectives parts only, one `shall` kept. No
  child or case said otherwise.
- [MINOR] LLR-634's rationale said the briefs reference the skill, while
  `audit_session.py` repeated its rules. Ruling 4: the skill is the rules'
  one home; each brief carries the skill's text whole, read from the skill
  file at launch (the kit's copy beside the scripts, else an agent's copy in
  the repository), then only its session's evidence; with no copy the
  judgement half refuses, exit 2. Red first: `FAILED
  tests/test_audit.py::test_each_brief_carries_the_skill_verbatim_and_no_second_copy`
  (`ValueError: too many values to unpack (expected 2)`) and `FAILED
  ...::test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill`
  (`AttributeError: ... has no attribute 'KIT_SKILL'`). Breakages, each
  `-> 1 failed`: the kit's copy dropped from the copies tried (0.33s); the
  skill's text dropped from the brief (2.11s); the agent copies dropped
  (2.07s); the arch half's refusal skipped (`if why:` -> `if False:`, 2.74s);
  one rule restated in the composer's opening (2.12s). LLR-631, LLR-632,
  LLR-634, TC-751, TC-752 and IF-334's contract state it.

Checks after the fixes: `run_menu.py iterate` (16 changed paths against
`cd157641ad`): the four lints `ok` (`trace.py --strict` `Traceability: SN=31
SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`; `check_trajectory.py
--strict` `clean (1125 work item(s), 1005 done (89%), 37 cancelled, graph
acyclic).`), tests `327 passed in 40.09s`, `iterate: passed in 40.6s wall.`;
the changed modules' importers and the whole-tree set (`test_arch_checks.py`,
`test_audit.py`, `test_ruled_open_item_cover.py`, `test_import_layers.py`,
`test_module_size_ratchet.py`, `test_complexity_ratchet.py`,
`test_dogfood_sync.py`, `test_resync_pack.py`, `test_gen_trajectory.py`,
`test_dashboard_size_budget.py`, `test_bootstrap.py`), `-n 6`: `255 passed,
1 skipped in 106.67s (0:01:46)`; `check.py --path-triggered` `RESULT: PASS`.
The dry run again, at `4e35b35c0`: flips alone exit 1 with the seventeen
acceptance-record findings and no other; with the act's record copy (TC-431
left owed) exit 0, no FINDING line, `Traceability: SN=31 SR=143 LLR=403
TC=483 orphans=0 integrity=0 verified-mechanized=136 verified-demonstrated=7
verified-vouched=0 budgets=4 budget-findings=0 components=4
component-findings=0 interfaces=249 interface-findings=0 ac-advisories=1
paraphrase-advisories=2 domain-advisories=5`; `check_trajectory.py --strict`
`clean`.
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict (SR-253, LLR-627..634, TC-747..754 flipped, the record copy written)" rev=4e35b35c0 -->
