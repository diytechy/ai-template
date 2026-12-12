# Build record: WI-1152 — the shipped duplicate finder

The spec's Deliverable is the summary; this record holds the breakage runs
and the tests run, so the Deliverable need not.

## 1. Breakage runs

Each test was run against a one-line breakage of the code it guards, in a
scratch copy of the tree (`/tmp/bk`, the worktree copied without `.git`), with
`python3 -m pytest -q -x` on the one test; the code was restored after each
run. Every run below went red; the line quoted is the first `E` line pytest
printed.

Four tests stayed green on their first breakage and were tightened before the
code commit, then re-run red (the runs below are the tightened tests):

- `test_behaviour_needs_four_features_and_two_shared` held with
  `MIN_FEATURES = 0` and with `MIN_SHARED = 0`, because its thin fixture fell
  below the threshold anyway. It now has a three-feature pair overlapping
  wholly and a four-feature pair sharing one heavy feature.
- `test_a_nested_pair_is_skipped` held with the nested filter removed,
  because the fixture's enclosing function doubles the nested one's features
  (overlap 0.5). It now also has a holder that returns its nested function.
- `test_an_entry_with_both_or_neither_mark_is_malformed` held with the
  neither check removed, because the digest check then reported the entry.
  It now asserts the problem names the mark at fault.
- `test_changed_since_keeps_findings_touching_a_changed_file` held with
  `--relative` removed, because its only change was untracked. It now also
  changes a tracked file under the inner root.

A new test, `test_the_join_finds_every_pair_an_exhaustive_comparison_finds`,
checks the exact join against a comparison of every pair.

- **TC-190** `test_a_bytecode_cache_directory_is_not_walked`
  - break scope.py: `return name == "__pycache__" or name.startswith(".")` -> `return name.startswith(".")`
  - `E       AssertionError: assert '0 group(s)' in 'check_duplicates: 1 group(s) / 1 redundant copy/copies / 5 redundant line(s) — no baseline stamped (docs/stac...`
- **TC-190** `test_a_regression_warns_but_never_gates_even_under_strict`
  - break report.py: `if worse:` -> `if False:`
  - `E           AssertionError: assert 'WARN' in ''`
- **TC-190** `test_an_improvement_asks_for_a_downward_restamp`
  - break report.py: `if better:` -> `if False:`
  - `E       AssertionError: assert 'the census improved' in ''`
- **TC-190** `test_no_baseline_reports_the_reading_and_passes`
  - break report.py: `lines += sum(u.end_line - u.line + 1 for` -> `lines += sum(u.end_line - u.line for`
  - `E       AssertionError: assert '1 group(s) / 1 redundant copy/copies / 5 redundant line(s)' in 'check_duplicates: 1 group(s) / 1 redundant copy/copies / 4 re...`
- **TC-190** `test_no_scripts_dir_is_vacuously_ok`
  - break check_duplicates.py: `if not (Path(root) / CENSUS_TREE).is_dir():` -> `if False:`
  - `E       AssertionError: assert 'OK' in 'check_duplicates: 0 group(s) / 0 redundant copy/copies / 0 redundant line(s) — no baseline stamped (docs/stack.ini [d...`
- **TC-190** `test_the_census_counts_the_identical_modes_classes`
  - break python_reader.py: `return self.renamed.setdefault(name, "_v{}".format(len(self.renamed)))` -> `return name`
  - `E       AssertionError: assert '1 group(s) / 1 redundant copy/copies / 5 redundant line(s)' in 'check_duplicates: 0 group(s) / 0 redundant copy/copies / 0 re...`
- **TC-190** `test_this_repository_runs_the_census_as_a_product_step_from_impl`
  - break stack.ini: `command = {py} project-trajectory/scripts/check_duplicates.py --root . --census` -> `command = {py} project-trajectory/scripts/check_duplicates.py --root .`
  - `E       AssertionError: assert '--census' in ['python', 'project-trajectory/scripts/check_duplicates.py', '--root', '.']`
- **TC-190** `test_unchanged_reading_passes_ok`
  - break report.py: `return ["{}: OK - {}, unchanged from baseline.".format(NAME, measured)], []` -> `return [], []`
  - `E       AssertionError: assert 'OK' in ''`
- **TC-836** `test_a_body_under_three_code_lines_is_not_compared`
  - break units.py: `MIN_CODE_LINES = 3` -> `MIN_CODE_LINES = 2`
  - `E       AssertionError: assert [{'mode': 'id...: False, ...}] == []`
- **TC-836** `test_a_cache_or_hidden_directory_is_not_walked`
  - break scope.py: `return name == "__pycache__" or name.startswith(".")` -> `return False`
  - `E       AssertionError: assert [{'mode': 'id...: False, ...}] == []`
- **TC-836** `test_a_file_that_fails_to_parse_is_a_notice_and_is_skipped`
  - break check_duplicates.py: `notices.append("{}: not read ({})".format(rel, exc.__class__.__name__))` -> `pass`
  - `E       AssertionError: assert 'latin.py' in 'broken.py: not read (does not parse (SyntaxError))'`
- **TC-836** `test_every_format_reports_and_exits_0`
  - break report.py: `key=lambda f: (f.test, rank` -> `key=lambda f: (not f.test, rank`
  - `E       AssertionError: [True, False]`
- **TC-836** `test_every_format_reports_and_exits_0`
  - break check_duplicates.py: `unit.test = scope.is_test(rel)` -> `unit.test = False`
  - `E       assert (False is False and False is True)`
- **TC-836** `test_units_are_named_by_qualified_name_and_nested_functions_count`
  - break python_reader.py: `yield from _walk_defs(child, prefix + child.name + ".", True)` -> `yield from _walk_defs(child, "", True)`
  - `E       AssertionError: assert [['a.py::oute... 'b.py::put']] == [['a.py::Box....::Crate.put']]`
- **TC-837** `test_a_mapping_patterns_rest_capture_is_a_renamed_local`
  - break python_reader.py: `return [node.rest]` -> `return []`
  - `E       AssertionError: assert [] == [['a.py::m1', 'b.py::m2']]`
- **TC-837** `test_identical_matches_through_renamed_locals_docstrings_and_annotations`
  - break python_reader.py: `return self.renamed.setdefault(name, "_v{}".format(len(self.renamed)))` -> `return name`
  - `E       AssertionError: assert [] == [['a.py::firs....py::second']]`
- **TC-838** `test_a_unit_under_thirty_tokens_is_not_paired_by_similar`
  - break modes.py: `MIN_TOKENS = 30` -> `MIN_TOKENS = 3`
  - `E       AssertionError: assert [('a.py::f', 'b.py::g')] == []`
- **TC-838** `test_similar_reports_a_near_identical_pair_and_not_an_unrelated_one`
  - break modes.py: `SIMILAR_THRESHOLD = 0.85` -> `SIMILAR_THRESHOLD = 0.99`
  - `E       AssertionError: assert [] == [('a.py::buil...py::compose')]`
- **TC-839** `test_a_six_way_behaviour_clone_gives_fifteen_pairs`
  - break join.py: `found.update(j for j in holders[feature] if j > i)` -> `found.update(j for j in holders[feature] if j > i + 1)`
  - `E       AssertionError: [('read.py::v1', 'read.py::v3'), ('read.py::v1', 'read.py::v4'), ...]`, then `E       assert 10 == 15`
- **TC-839** `test_behaviour_needs_four_features_and_two_shared`
  - break modes.py: `MIN_FEATURES = 4` -> `MIN_FEATURES = 0`
  - `E       AssertionError: assert [('a.py::open...y::reopener')] == []`
- **TC-839** `test_behaviour_needs_four_features_and_two_shared`
  - break modes.py: `MIN_SHARED = 2` -> `MIN_SHARED = 0`
  - `E       AssertionError: assert [('a.py::left...b.py::right')] == []`
- **TC-839** `test_the_join_finds_every_pair_an_exhaustive_comparison_finds`
  - break join.py: `if remaining < (threshold - EPSILON) * total:` -> `if True:`
  - `E           AssertionError: 0.3`
- **TC-840** `test_a_direct_call_pair_is_a_wrapper_and_is_skipped`
  - break modes.py: `if key in seen or nested(a, b) or wrapper(a, b):` -> `if key in seen or nested(a, b):`
  - `E       AssertionError: assert ('a.py::read_name', 'a.py::read_name_again') not in [('a.py::Reader.read', 'a.py::Reader.read_twice'), ('a.py::Reader.read', '...`
- **TC-840** `test_a_library_call_never_makes_a_local_function_a_wrapper`
  - break python_reader.py: `elif isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):` -> `elif isinstance(func, ast.Attribute) and not calls.add(("name", func.attr)) and isinstance(func.value, ast.Name):`
  - `E       AssertionError: assert [] == [('a.py::load...::read_name')]`
- **TC-840** `test_a_looser_mode_never_repeats_a_stricter_modes_pair`
  - break modes.py: `if key in seen or nested(a, b) or wrapper(a, b):` -> `if nested(a, b) or wrapper(a, b):`
  - `E       AssertionError: assert ['identical',...', 'behavior'] == ['identical']`
- **TC-840** `test_a_nested_pair_is_skipped`
  - break modes.py: `if key in seen or nested(a, b) or wrapper(a, b):` -> `if key in seen or wrapper(a, b):`
  - `E       AssertionError: assert [{'mode': 'be...: False, ...}] == []`
- **TC-841** `test_a_fork_entry_never_reopens`
  - break suppress.py: `changed = [] if entry.fork else _changed(entry, digests)` -> `changed = _changed(entry, digests)`
  - `E       AssertionError: assert [{'mode': 'id...: False, ...}] == []`
- **TC-841** `test_a_group_that_grows_names_the_entry_it_grew_past`
  - break suppress.py: `finding.note = "grew past " + ", ".join(grown)` -> `finding.note = ""`
  - `E       AssertionError: assert 'grew past DUP-1' in ''`
- **TC-841** `test_a_stale_entry_is_listed_on_a_full_tree_run_only`
  - break check_duplicates.py: `self.full_tree = not args.paths and not args.changed_since` -> `self.full_tree = True`
  - `E       AssertionError: assert ['DUP-1'] == []`
- **TC-841** `test_an_emitted_entry_suppresses_and_a_body_edit_reopens_it`
  - break suppress.py: `changed = [] if entry.fork else _changed(entry, digests)` -> `changed = []`
  - `E       AssertionError: assert [] == [['f.py::f', 'g.py::g']]`
- **TC-841** `test_an_entry_with_both_or_neither_mark_is_malformed`
  - break declared.py: `if has_digests and fork:` -> `if False:`
  - `E           AssertionError: assert [] == [['f.py::f', 'g.py::g']]`
- **TC-841** `test_an_entry_with_both_or_neither_mark_is_malformed`
  - break declared.py: `if not has_digests and not fork:` -> `if False:`
  - `E           AssertionError: docs/duplicates-reviewed.toml: DUP-1: digests is not a table of strings`
- **TC-841** `test_malformed_entries_and_files_are_reported_not_raised`
  - break declared.py: `out.problems.append("{}: does not parse as TOML, read as empty".format(rel))` -> `pass`
  - `E           AssertionError: []`
- **TC-841** `test_skip_tests_drops_test_findings_after_suppression`
  - break check_duplicates.py: `found = modes.find(self.units, self.modes)` -> `found = [f for f in modes.find(self.units, self.modes) if not (skip_tests and f.test)]`
  - `E       AssertionError: assert ([] == []`
- **TC-842** `test_a_malformed_rule_or_rules_file_is_reported_not_raised`
  - break declared.py: `out.problems.append("{}: does not parse as TOML, read as empty".format(rel))` -> `pass`
  - `E       assert (0 == 1)`
- **TC-842** `test_a_rule_with_file_scope_reads_only_its_scope`
  - break rules.py: `if rule.scope and not matches(rel, rule.scope):` -> `if False:`
  - `E       AssertionError: assert ('R-1', 'pkg/other.py', 4) not in [('R-1', 'pkg/other.py', 4), ('R-2', 'pkg/missing_*.py', None)]`
- **TC-842** `test_the_code_map_renders_owners_and_open_overlaps`
  - break rules.py: `"open": len(hits),` -> `"open": 0,`
  - `E       AssertionError: assert '1 open' in 'R-1  reading the profile  owner: pkg/config.py  allowed: pkg/allowed.py  0 open'`
- **TC-842** `test_the_rule_mode_reports_a_fingerprint_outside_its_owner`
  - break check_duplicates.py: `blanked[rel] = reader.blank(text)` -> `blanked[rel] = text`
  - `E       AssertionError: assert [('R-1', 'pkg..._*.py', None)] == [('R-1', 'pkg..._*.py', None)]`
- **TC-842** `test_the_rule_mode_reports_a_fingerprint_outside_its_owner`
  - break check_duplicates.py: `found += rules.unmatched_owners(self.rules.items, self.files)` -> `found += []`
  - `E       AssertionError: assert [('R-1', 'pkg/other.py', 4)] == [('R-1', 'pkg..._*.py', None)]`
- **TC-843** `test_changed_since_keeps_findings_touching_a_changed_file`
  - break scope.py: `["diff", "--name-only", "--relative", base.strip()]` -> `["diff", "--name-only", base.strip()]`
  - `E       AssertionError: assert [['keep1.py::...eaué.py::k2']] == [['edit.py::e...eaué.py::k2']]`
- **TC-843** `test_changed_since_keeps_findings_touching_a_changed_file`
  - break scope.py: `untracked = kitgit.git_paths(root, ["ls-files", "--others", "--exclude-standard"])` -> `untracked = []`
  - `E       AssertionError: assert [['edit.py::e...rtner.py::p']] == [['edit.py::e...eaué.py::k2']]`
- **TC-843** `test_changed_since_reads_committed_staged_and_unstaged_changes`
  - break scope.py: `["diff", "--name-only", "--relative", base.strip()]` -> `["diff", "--name-only", "--relative", base.strip(), "HEAD"]`
  - `E       AssertionError: assert [['a.py::a', 'p1.py::p1']] == [['a.py::a', ... 'p3.py::p3']]`
- **TC-844** `test_a_usage_error_exits_2_with_no_report`
  - break scope.py: `raise UsageError("no such path: {}".format(name))` -> `continue`
  - `E       AssertionError: check_duplicates: 0 finding(s)`
- **TC-844** `test_a_usage_error_exits_2_with_no_report`
  - break scope.py: `if base is None or not base.strip():` -> `if False:`
  - `E       assert (1 == 2)`
- **TC-844** `test_absent_declared_files_are_named_and_read_as_empty`
  - break check_duplicates.py: `"absent": [d.absent for d in (self.rules, self.reviewed) if d.absent],` -> `"absent": [],`
  - `E       AssertionError: assert ('docs/duplicates-rules.toml' in '')`

## 2. Tests run

All under `env -u PYTEST_DEBUG_TEMPROOT python3 -m pytest -q` (no `-n`:
pytest-xdist is not installed here). The unfiltered suite was not run.

- Red first, the three new files before the code: 30 failed (the module
  missing).
- The three new files after the code: `38 passed in 1.61s`.
- The census, stack-profile, step-path, rule-sync, bootstrap, import-layer,
  module-size and dogfood modules with the three new files:
  `447 passed, 2 skipped in 288.67s (0:04:48)`.
- Every test module naming a changed module or file, in three shards after
  the tests were tightened:
  - `634 passed in 1459.97s (0:24:19)`;
  - `1 failed, 428 passed, 1 skipped in 332.86s (0:05:32)`: the failure was
    `test_this_repo_s_committed_stage_is_current`, the committed stage not
    yet regenerated after the test-case text changed; after the regeneration,
    `tests/test_derive_stage.py`: `35 passed in 70.79s (0:01:10)`;
  - `1 failed, 620 passed, 3 skipped in 531.63s (0:08:51)`: the failure was
    `test_every_anchor_names_a_commit_that_really_exists`, which fails because
    this clone is shallow (`git rev-parse --is-shallow-repository` answers
    `true`). The 23 anchors it names (such as `3ea00aa5`) predate this branch;
    this entry's anchor, `a8c6e378c`, resolves.

## 3. Checks

- `trace.py --strict`: exit 0, `orphans=0 integrity=0 ... drafts=17`.
- `check_trajectory.py --strict`: exit 0, `clean (1154 work item(s), ...)`.
- `row_text_gate.py --staged`: `ok row-text-no-code`.
- `check_complexity.py --mode enforce`: `OK - 164 row(s) over 15, unchanged
  from baseline.`
- `check_doc_refs.py`: 324 dangling references, the same count as at the
  lane base.
- `run_menu.py iterate`: `check_docs`, `check_trajectory --strict` and
  `trace.py --strict` ok. `check_resync` refused because this clone has no
  local `refactor_again` branch. The focused pytest run did not finish within
  900 s on this shared box; the shards above stand in for it.
- Commit hooks: `RESULT: PASS` on each commit. The `format` step did not run
  because ruff is not installed here.

## 4. Review round 1 (Opus, cloud)

The ten findings and their fixes are listed in the spec's Deliverable. Each
fix's test was written first and ran red against the unfixed code (9 failed
of the round's new tests; the code-map test, written with its fix, ran red
with `report.py` restored to `415629778`). Each test was then run against a
one-line breakage of the fixed code, in place, restored after each run, with
`python3 -m pytest -q` on the one test; the line quoted is the first `E`
line.

- **1** `test_the_code_map_carries_problems_notices_and_absent_inputs`
  - `report.py` at `415629778`
  - `E       AssertionError: check_duplicates: code map, 0 concern(s)`
- **2** `test_a_form_feed_or_unicode_line_break_never_shifts_a_unit`
  - break python_reader.py: `lines = text.split("\n")` -> `lines = text.splitlines()`
  - `E       AssertionError: assert 'fcfec504777ed52b' == 'b15beb2bc553f0ad'`
  - break python_reader.py: the `text = _newlines(text)` line in `read` removed
  - `E       AssertionError: assert '896ef8989a2458a1' == 'b15beb2bc553f0ad'`
- **2** `test_a_form_feed_never_shifts_the_rule_scans_blanking`
  - break python_reader.py: in `blank`, `lines = text.split("\n")` -> `lines = text.splitlines(keepends=True)`
  - `E       AssertionError: assert [('R-1', 'pkg...ther.py', 11)] == [('R-1', 'pkg/other.py', 5)]`
- **3** `test_a_unit_nested_too_deep_to_normalize_is_a_read_notice`
  - break python_reader.py: `except RecursionError` (in `read`) -> `except ZeroDivisionError`
  - `E       RecursionError: maximum recursion depth exceeded`
- **4** `test_a_reopened_entry_is_emitted_as_its_replacement`
  - break suppress.py: `entry = finding.reopens` -> `entry = None`
  - `E       assert ('id = "DUP-1"' in '[[entry]]\nid = "DUP-2"\nmode = "identical"\n...`
- **4** `test_two_entries_with_one_member_set_are_a_problem`
  - break declared.py: `earlier = None if problems else _same_members(table, first)` -> `earlier = None`
  - `E       ValueError: not enough values to unpack (expected 1, got 0)`
- **5** `test_the_test_tag_is_the_readers_own_predicate`
  - break check_duplicates.py: `unit.test = reader.is_test(rel)` -> a tag read as `rel.startswith("tests/")`
  - `E       assert [False] == [True]`
  - break python_reader.py: the `conftest.py` clause of `_PythonReader.is_test` removed
  - `E       AssertionError: assert False`
- **6** `test_a_call_is_a_wrapper_only_where_it_resolves_to_the_callee`
  - break modes.py: `(origin == "" and caller.path == callee.path)` -> `(origin == "")`
  - `E       AssertionError: assert ('a.py::check', 'b.py::validate') in []`
  - break modes.py: `origin and _from_module(origin, callee.path)` -> `origin`
  - `E       AssertionError: assert ('a.py::check', 'b.py::validate') in []`
  - break modes.py: the same-class test -> any `("self", name)` call
  - `E       AssertionError: assert ('a.py::Checker.validate', 'a.py::Runner.run') in []`
  - break python_reader.py: the relative import's base -> `base = []`
  - `E       AssertionError: assert ('pkg/a.py::check', 'pkg/b.py::validate') not in [('pkg/a.py::check', 'pkg/b.py::validate')]`
- **8** `test_a_nested_scopes_docstring_adds_no_code_line_or_feature`
  - break python_reader.py: `_walk_code` keeps nested docstrings
  - `E       AssertionError: 8`
- **10** `test_a_repeated_id_is_caught_beside_a_malformed_entry_or_rule`
  - break declared.py: `seen.add(rid)` removed from `_id_problems`
  - `E       AssertionError: ['docs/duplicates-reviewed.toml: DUP-1: members is not a list ...`

Findings 7 (the RESYNC entry) and 9 (LLR-709's text) are prose; `check_resync`
and `trace.py --strict` pass over them.

Tests run, with `-n 4` (pytest-xdist and ruff are installed for this round):

- The three finder test files: `49 passed in 3.52s`.
- The modules importing the finder (`test_bootstrap`, `test_check_duplicates`,
  `_census`, `_declared`, `test_checker_census`, `test_stack_profile`,
  `test_step_path_trigger`) with `test_import_layers`,
  `test_module_size_ratchet`, `test_dogfood_sync`, `test_resync_pack`,
  `test_check_resync`, `test_no_code_row_text`, `test_registry_checks`,
  `test_derive_stage`, `test_generated_newlines` and
  `test_complexity_ratchet`: `495 passed, 1 skipped in 291.52s (0:04:51)`.
- `run_menu.py iterate` before `2a103595d`: `364 passed in 83.31s`, and
  `check_resync`, `check_docs --stale`, `check_trajectory --strict` and
  `trace.py --strict` ok.

Checks: `trace.py --strict` `orphans=0 integrity=0 ... drafts=17`;
`check_trajectory.py --strict` `clean (1154 work item(s), 1030 done (89%), 37
cancelled, graph acyclic)`; `check_complexity.py --mode warn` `OK - 164 row(s)
over 15, unchanged from baseline.`; the census `OK - 5 group(s) / 5 redundant
copy/copies / 45 redundant line(s), unchanged from baseline.` Commit hooks
pass on `338b63c72` and `2a103595d`, the format step included.
