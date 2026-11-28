# WI-1024 slice 4: the record

The fourth of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the population of the interfaces CMP-006 owns, for sittings D1 and D2.
Built on `maint/wi-1024` at `b8e91e7cd` (slice 3 merged as `eb96d6298`), from
the confirmed plan, the coordinator's answers carried from slices 1 to 3, and
the tenth sitting's verdict
([001-ADJUDICATE-fa26be4.md](../../reviews/wi-1076-adjudicate-tenth-sitting/001-ADJUDICATE-fa26be4.md)),
which re-accepted every slice-3 row: a link-only row whose unmoved text already
stated the linked contract was CLARITY, a de-naming that kept every clause was
CLARITY, and a MEANING change was blessed where the new text stated what the
code does and the linked interface carries. This slice works the same way. It
also answers slice 3's section 6 item 10 (LLR-288 for IF-054 and IF-073) and
leaves items 3, 4, 9 and 11 as the coordinator answered them. The spec stays in
`docs/work/queued/` until slice 5 (D10); this file stands in for the
Deliverable until then, as [slice-1.md](slice-1.md), [slice-2.md](slice-2.md)
and [slice-3.md](slice-3.md) do.

Registries and tests only: no shipped file changed, so no RESYNC entry.

The judging was split by surface over six parallel passes in one worktree (F1
to F6 below), each drafting its rows, clause accounting and tests from one
brief, with each accepted row owned by one pass; a seventh (F7) took the two
interfaces whose row sat unamended on another pass's list. Where a pass found
its interface's row on another pass's list, it proposed the link and the
builder joined it after that pass's amendment (section 3.2, the builder's
joins). The builder applied the registry changes once, regenerated the
`evidence` cells and the views, and ran the module set over the whole
(section 2).

## 1. What changed, against the Done-when

| Done-when | Slice 4 |
|---|---|
| 1. The cells | Unchanged (slice 1). |
| 2. The derived check | Unchanged; its count line moves (section 3.3). |
| 3. The repeat check | Unchanged; it now reports five repeated names: TC-301's IF-054, IF-073, IF-264 and IF-265, and TC-253's IF-176 (section 6, item 4). |
| 4. Every interface reached | CMP-006: 96 of its 97 interfaces now reached through a constraining design row; IF-075 carried (section 6, item 2), reached through its naming test case TC-161. IF-308, CMP-006's at the plan's measure and CMP-008's since WI-1045, linked (section 6, item 3). 232 of 239 overall through a constraining design row. |
| 5. Strict, OI-43 retired | Not in this slice (slice 5). |
| 6. The readers | Unchanged. |
| 7. RESYNC | None owed: no shipped file changed. |
| 8. Checks and tests | Section 2. |

The registry changes: 59 accepted design rows gain `constrains`, 49 of them
with `detail` amended under rule 1 and answers 1 and 5 (every recorded clause
kept, code names scrubbed, and the behaviour across the named interface written
in and tested where the text did not yet state it) and 10 a link only (review
round 1 amended LLR-367, a link only in the build, and LLR-388, LLR-393 and
the new LLR-526 and LLR-531 again; section 7). Seven
also amend `rationale` (LLR-158, LLR-165, LLR-166, LLR-186, LLR-205, LLR-286,
LLR-299); no `title` changed. Two add a parent to their requirements cell, each
a routed change: LLR-186 gains SR-049 and LLR-388 SR-157. Ten of the 59 are
rows slices 1 to 3 linked (LLR-014, LLR-016, LLR-033, LLR-038, LLR-039,
LLR-058, LLR-199, LLR-257, LLR-288, LLR-367), each gaining a further routed
link. 113 links in all. Three new `Drafted` design rows, each with a new
`Drafted` test case naming the existing or added tests that drive it: LLR-526
and TC-624 (the id watermark's read and bump, IF-101), LLR-531 and TC-629 (the
interface-shape arm of the carrier migration, IF-103), LLR-534 and TC-633 (the
act ledger's entries, IF-220). `trace.py --root . --bump-ids` raised the
watermark to LLR 534 and TC 633. 25 accepted test cases gained tagged tests in
`evidence` (traced, no act owed). No `dimensions` or `out_of_domain` cell
(answer 4).

## 2. The tests added and run

**Added for a kept or new clause no named test drove** (answer 1), each shown
to fail against a deliberate breakage of the behaviour and to pass restored: a
scratch runner outside the repository replaced the shipped code byte-exact,
cleared that module's cached bytecode, ran the one test by node id and restored
the file in the same process (`git status` clean after each). The failing line
each breakage drew is quoted, by pass.

**F1, the registry and document formats**

Each new test or assertion was shown to fail against a deliberate breakage of
the shipped code and to pass restored: a scratch runner outside the repository replaced
the code byte-exact, ran the one test by node id with bytecode writing off and
the module's cached bytecode deleted, and restored the file in the same
process; `git status --short project-trajectory/` was clean after every run.

| Test | Row, clause | Breakage it caught |
|---|---|---|
| `tests/test_open_item_readiness.py::test_the_held_rows_titles_come_through_the_carrier_and_a_broken_registry_refuses` | LLR-288, the titles through the carrier | (a) the open-items rows never read: `AssertionError: assert [{'id': 'OI-98', 'title': ''}] == [{'id': 'OI-9...egacy title'}]`, `1 failed in 0.24s`; (b) a registry that does not parse read as holding none: `Failed: DID NOT RAISE SystemExit`, `1 failed in 0.24s` |
| `tests/test_wi_convert.py::test_a_written_spec_that_does_not_read_back_as_its_row_is_refused_and_kept` | LLR-136, the writer's re-read | (a) the mismatch not refused: `Failed: DID NOT RAISE ConvertError`, `1 failed in 0.18s`; (b) the order key not compared: `assert 'order: 3 -> None' in "...WI-001-kept.md: does not read back as its source row — Workstream: 'scripts' -> ''"`, `1 failed in 0.19s`; (c) the refused file removed: `AssertionError: assert False` (`is_file()`), `1 failed in 0.20s` |
| `tests/test_wi_convert.py::test_verify_exits_1_on_a_cell_mismatch_and_writes_neither_home` | LLR-136, the verify mode's exit and "writing neither home" | (a) the verify mode passing whatever it found: `assert 0 == 1` (`wi_convert.main()`), `1 failed in 0.20s`; (b) a copy written beside the source: `AssertionError: assert ['in.csv', 'rebuilt.csv'] == ['in.csv']`, `1 failed in 0.21s` |
| `tests/test_wi_convert.py::test_the_bulk_conversion_writes_each_spec_through_the_single_writer` | LLR-136, the bulk conversion through the writer | the conversion rendering and writing each file itself: `AssertionError: assert [] == ['WI-001', 'WI-002']`, `1 failed in 0.22s` |
| `tests/test_plan_artifacts.py::test_filing_writes_each_spec_through_the_formats_single_writer` (tagged TC-129) | LLR-136, filing through the writer | the filer writing each spec around the writer: `AssertionError: assert [] == ['WI-011', 'WI-012', 'WI-013']`, `1 failed in 0.33s` |
| `tests/test_wi_convert.py::test_a_readme_under_a_status_directory_is_residue_to_both_sides` | LLR-136, the read side's walk | the converter walking every markdown file under the folder itself: `wi_convert.ConvertError: ...\work\cancelled\README.md: no closed '+++' frontmatter fence`, `1 failed in 0.29s` |
| `tests/test_wi_convert.py::test_the_checks_stage_cell_round_trips_and_a_context_body_is_read_past` (one assertion added; tagged TC-443) | LLR-388, the handback note read past | the handback partition removed: `AssertionError: assert 'shipped\n\n#...nwhat remains' == 'shipped'`, `1 failed in 0.20s` |
| `tests/test_gen_okf.py::test_prune_removes_emptied_tier_directory` (extended) | LLR-039, an absent registry | the interface tier failing when its registry is absent: the generator's traceback (`gen_okf.py, line 741 ... sys.exit(main())`) in the asserted output, `1 failed in 5.40s` |
| `tests/test_gen_release_checklist.py::test_needs_carry_their_acceptance_and_only_provided_interfaces_are_listed` (new, tagged TC-033) | LLR-033, the needs and the provided interfaces | (a) the need's text in place of its acceptance: the SN-001 line asserted absent from the checklist, `1 failed in 4.57s`; (b) every interface row listed: `assert ('SN=1 ' in '...(SN=1 human-SR=0 manual-TC=0 IF=2 PB=0)\n' and ' IF=1 ' in ...)`, `1 failed in 4.29s` |
| `tests/test_gen_release_checklist.py::test_absent_registries_still_produce_a_sane_checklist` (two assertions added; tagged TC-033) | LLR-033, the sections left out | the interface heading always written: `AssertionError: assert 'Cross-project contracts' not in '# Release C...'`, `1 failed in 0.63s` |
| `tests/test_gen_release_checklist.py::test_blank_automated_lands_on_the_human_checklist` (extended; tagged TC-033) | LLR-033, the release-tier cases and the human methods | (a) an automated release-tier case left off: `AssertionError: assert 'TC-003' in '# Release Checklist ...'`, `1 failed in 4.44s`; (b) every requirement counted human-verified: `... (SN=0 human-SR=3 manual-TC=2 IF=0 PB=0)` where `human-SR=2` was asserted, `1 failed in 4.63s`; (c) Manual dropped from the human methods: `... (SN=0 human-SR=1 manual-TC=2 ...)`, `1 failed in 5.40s` |
| `tests/test_check_perf.py::test_no_real_budgets_passes` (extended) | LLR-014, an absent registry | the absent-file arm removed from the budget loader: the comparator's traceback (`check_perf.py, line 414 ... main()`) in the asserted output, `1 failed in 4.21s` |

Restored: the ten new or extended nodes together, `10 passed in 18.83s`; the
readme and bulk-writer tests `1 passed in 0.16s` and `1 passed in 0.21s`; the
extended checklist test `1 passed in 4.41s`. The touched modules
(`tests/test_open_item_readiness.py`, `tests/test_wi_convert.py`,
`tests/test_plan_artifacts.py`, `tests/test_wi_folder_loaders.py`,
`tests/test_gen_okf.py`, `tests/test_gen_release_checklist.py`,
`tests/test_check_perf.py`, `tests/test_csv_header.py`,
`tests/test_plan_briefs.py`, `tests/test_policy_one_home.py`,
`tests/test_open_item_queue.py`), `-n 4`: `262 passed in 135.78s (0:02:15)`.
`ruff format --check` and `ruff check` over the eight edited modules: clean
(one layout fix applied in `tests/test_wi_convert.py`).

**F2, the traceability check, stage derivation, retirement and work-item conversion**

Each shown to fail against a deliberate breakage of the code and pass
restored: a scratch runner outside the repository replaced the shipped code
byte-exact, cleared that module's bytecode, ran the one test by node id and
restored the file in the same process (`git status` clean after each run).

| Test node id | Row, clause | Breakage it caught |
|---|---|---|
| `tests/test_trace.py::test_the_html_view_labels_each_node_and_a_run_without_the_flag_leaves_it` | LLR-001, the HTML page's node labels and its absence without the flag | (a) the orphan flag dropped from a node's label: `assert '<div class="leaf orphan">SR-002 [Accepted] [orphan] — Orphaned</div>' in '<!DOCTYPE html>...'`, `1 failed in 6.23s`; (b) the page written whatever was asked: `assert '<!DOCTYPE ht...y>\n</html>\n' == 'an earlier page\n'`, `1 failed in 7.42s` |
| `tests/test_trace.py::test_every_checking_run_writes_the_report_anew` | LLR-001, the report rewritten whole | the report written only when absent: `AssertionError: assert 'STALE LINE ... EARLIER RUN' not in 'STALE LINE ...ARLIER RUN\n'`, `1 failed in 6.49s` |
| `tests/test_trace.py::test_the_console_caps_each_failing_class_and_closes_on_the_summary` | LLR-001, the console's warning lines, cap and counting line | (a) the cap removed: `AssertionError: assert 22 == 10`, `1 failed in 6.89s`; (b) the counting line dropped: `AssertionError: assert '... +12 more orphan finding(s) in the report' in [...]`, `1 failed in 6.17s`; (c) the advisory lines dropped: `assert False` (no warning line), `1 failed in 6.30s` |
| `tests/test_trace.py::test_the_engine_is_a_load_call_then_a_judging_call` | LLR-001, the two library calls | the requirement tier loaded from a file name no carrier holds: `AssertionError: assert [] == ['SR-001', 'SR-002']`, `1 failed in 4.97s` |
| `tests/test_schedule.py::test_an_open_items_state_is_its_trimmed_status_and_only_open_item_ids_count` (tagged TC-253) | LLR-058, trimmed status and open-item ids only | (a) the status not trimmed: `AssertionError: assert {'OI-70': 'pe...: ' pending '} == {...'OI-72': 'pending'}`, `1 failed in 0.32s`; (b) any id read as an open item: `AssertionError: assert {'OI-70': 'pe...I-9': 'ruled'} == {...}`, `1 failed in 0.26s` |
| `tests/test_derive_stage.py::test_print_answers_the_record_and_writes_nothing` (tagged TC-181) | LLR-186, the print mode's exit 0 and no write | (a) the print mode returning 1: the exit asserted 0 (`AssertionError: stage = DevStg-Reqs ...`), `1 failed in 4.11s`; (b) the print mode falling through to the write: `AssertionError: assert not True` (`exists()`), `1 failed in 4.35s` |
| `tests/test_retire.py::test_the_command_answers_on_one_line_and_a_usage_error_exits_2` (tagged TC-299) | LLR-286, the command's lines and exits, the seed-only options | (a) a usage error caught and returned as 1: the exit asserted 2 (`AssertionError: usage: retire.py [-h] ...`), `1 failed in 1.60s`; (b) the refusal printed on standard output: `AssertionError: assert 'retire: REFU...as written.\n' == ''`, `1 failed in 1.82s`; (c) the success line printed on standard error: `AssertionError: assert 'retire: remo...th together\n' == ''`, `1 failed in 1.80s`; (d) the seed-only options allowed with a row: `AssertionError: retire: removed SR-002 from system-requirements.toml ...`, `1 failed in 5.93s` |
| `tests/test_retire.py::test_a_cut_that_would_change_another_row_is_refused` (tagged TC-299) | LLR-286, the cut refused unless it parses to the old document minus the row | the parse comparison removed: `Failed: DID NOT RAISE ValueError`, `1 failed in 0.29s` |
| `tests/test_gen_components.py::test_the_example_rows_never_enter_the_view` (tagged TC-195) | LLR-199, no example row enters the view | the design, interface and component registries each read with their example rows: `assert '-000' not in '# GENERATED...'`, `1 failed in 0.27s`, `1 failed in 0.24s`, `1 failed in 0.24s` |

Each passed restored. The seven test modules F2 edited, after the last edit
and the formatter, `-n 4`: `259 passed, 1 skipped in 228.48s (0:03:48)`
(`tests/test_trace.py`, `tests/test_trace_golden.py`, `tests/test_schedule.py`,
`tests/test_id_watermark.py`, `tests/test_derive_stage.py`,
`tests/test_retire.py`, `tests/test_gen_components.py`). `git status` clean
under `project-trajectory/` and `docs/`.

**F3, the trajectory check, plan coverage, the architecture map and the code inventory**

Each new test or assertion failed against a deliberate breakage of the code and
passed restored (a scratch runner, byte-exact replace, one node run, restore in
the same process, the module's bytecode cleared; `git diff --stat
project-trajectory/` clean for every file F3 broke).

| Test | Row, clause | Breakage it caught |
|---|---|---|
| `tests/test_trajectory.py::test_opt_out_silences_even_a_broken_registry` (extended) | LLR-034, the declared opt-out home | the dial read under another key: `check_trajectory: ERROR - dependency cycle: WI-001 -> WI-002 -> WI-001`, `1 failed in 1.23s`; restored `1 passed in 0.95s` |
| `tests/test_trajectory.py::test_a_command_line_the_check_does_not_accept_exits_2` (new) | LLR-034, exit 2 | an unknown argument accepted: `assert 0 == 2`, `1 failed in 0.55s`; restored `1 passed in 0.42s` |
| `tests/test_gen_trajectory.py::test_placeholder_only_renders_nothing` (extended) | LLR-035, the vacuous run says so | the line's last words dropped: `assert 'vacuously clean' in 'gen_trajectory: no work items (placeholder-only or absent registry) — nothing to render.\n'`, `1 failed in 0.45s`; restored `1 passed in 0.57s` |
| `tests/test_traj_views.py::test_cycle_refuses_to_render` (extended) | LLR-035, the loader's finding refused | the loader's id errors left out of the refusal: `gen_trajectory: wrote PROJECT_STATE.html`, `assert 0 == 1`, `1 failed in 0.92s`; restored `1 passed in 0.72s` |
| `tests/test_traj_status.py::test_the_status_block_counts_the_interface_rows_the_check_reads` (new) | LLR-035, the interface rows counted | the count not read from the rows: `assert ' · 2 seams · ' in ...`, `1 failed in 0.50s`; restored `1 passed in 0.40s` |
| `tests/test_loop_order.py::test_the_overlaps_are_given_to_a_caller_as_sorted_pairs_of_ids_and_finding` (new) | LLR-160, the overlaps as data | a pair's ids in row order: `At index 0 diff: ('WI-002', 'WI-001') != ('WI-001', 'WI-002')`, `1 failed in 0.32s`; restored `1 passed in 0.23s` |
| `tests/test_plan_coverage_shapes.py::test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report` (new; moved to this slow module in review round 1) | LLR-069, the run's shapes, an absent input, no report on a malformed run | (a) goal and item neither exclusive nor required: the both-run reported `# Plan coverage report`, `1 failed in 0.42s`; (b) a findings input accepted beside a goal: the same, `1 failed in 0.68s`; (c) an absent input not malformed: `Traceback ... main()`, `1 failed in 0.81s`; (d) the report written before the inputs are read: `assert not True` (`exists()`), `1 failed in 0.84s`; each restored `1 passed` (0.86s, 0.90s, 0.84s, 0.92s) |
| `tests/test_plan_coverage.py::test_two_plans_pass_with_coverage_diff` (extended) | LLR-069, the OK line's counts | the counts dropped: `assert 'plan_coverage: OK - 2 plan(s), 4 clause(s)' in ...`, `1 failed in 0.47s`; restored `1 passed in 0.37s` |
| `tests/test_gen_arch_map.py::test_an_empty_module_is_left_out_and_an_undecodable_one_fails_only_the_map` (new) | LLR-023, the inventory's skips | (a) an empty module kept: `assert ['src/a', 'src/empty'] == ['src/a']`, `1 failed in 0.24s`; (b) the data read failing on an undecodable module: `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9`, `1 failed in 0.31s`; (c) the map dropping it silently: `Failed: DID NOT RAISE UnicodeDecodeError`, `1 failed in 0.25s`; each restored `1 passed in 0.14s` |
| `tests/test_gen_arch_map.py::test_the_map_targets_are_refused_unless_present_and_marked` (new) | LLR-023, the refusals and the check mode writing nothing | (a) no map target accepted: `assert (0 != 0)`, `1 failed in 0.49s`; (b) an absent target read without the refusal: `FileNotFoundError ... 'nowhere.md'` where the message was asserted, `1 failed in 0.61s`; (c) a target without the marker pair passed over: `assert (0 != 0)` ("code map already up to date"), `1 failed in 1.09s`; (d) the check mode writing the stale target: the bytes differ, `1 failed in 1.09s`; restored `1 passed` (1.14s, 1.14s, 1.21s, 1.42s) |
| `tests/test_check_doc_refs.py::test_the_inventory_holds_public_top_level_functions_and_a_broken_module_none` (new) | LLR-038, function-only inventory, a broken module's own names | (a) a class name taken into the inventory: the Widget finding absent, `1 failed in 0.40s`; (b) a module that does not parse ending the scan: `SyntaxError: invalid syntax` traceback, `1 failed in 0.40s`; restored `1 passed` (0.32s, 0.31s) |
| `tests/test_traj_views.py::test_the_software_view_keeps_modules_with_a_public_function_and_files_mode_omits_it` (new) | LLR-078, modules with a public function, files mode | (a) a class-only module kept: `assert ['src/klass', 'src/m'] == ['src/m']`, `1 failed in 0.27s`; (b) files mode scanned: `Left contains one more item: {'name': 'src/m', ...}`, `1 failed in 0.26s`; restored `1 passed` (0.52s, 0.50s) |
| `tests/test_check_test_first.py::test_first_implementation_commits_reads_each_id_at_its_earliest_line` (extended) | LLR-257, the scan's file types | every file type under the source root read: `assert 'SR-004' not in {...}`, `1 failed in 3.02s`; restored `1 passed in 2.05s` |

The edited modules together, `-n 4`: `469 passed in 275.35s (0:04:35)`
(`tests/test_trajectory.py`, `test_gen_trajectory.py`, `test_traj_views.py`,
`test_traj_status.py`, `test_loop_order.py`, `test_plan_coverage.py`,
`test_gen_arch_map.py`, `test_check_doc_refs.py`, `test_check_test_first.py`,
`test_check_stubs.py`, and the two single nodes in `test_consolidate.py` and
`test_registry_checks.py`).

Eight new tests (smoke-tier membership): one each in `test_trajectory.py`,
`test_traj_status.py`, `test_traj_views.py`, `test_loop_order.py`,
`test_plan_coverage.py`, `test_check_doc_refs.py`, two in
`test_gen_arch_map.py`.

**F4, the spine carrier, its converter and the vocabulary**

Each new test or assertion failed against a deliberate breakage and passed
restored (a scratch runner outside the repository: byte-exact replace, one test by node
id, restore in a `finally`, bytecode cleared, `git status` clean for the three
scripts after).

| Test | Row, clause | Breakage it caught |
|---|---|---|
| `tests/test_spine_carrier.py::test_the_reader_runs_no_git_reads_no_command_line_and_writes_nothing` | LLR-166 clause 1 | a process module imported: `AssertionError: {'csv', 'io', 'kitlib', 'os', 'pathlib', 're', ...}`, `1 failed in 0.23s`; restored `1 passed in 0.15s` |
| `tests/test_spine_carrier.py::test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them` | LLR-166, the loader's examples and order, the cell text | (a) examples always dropped: `assert ['SR-002', 'SR-001'] == ['SR-002', 'SR-000', 'SR-001']`, `1 failed in 0.22s`; (b) the ask ignored: `assert ['SR-002', 'SR-000', 'SR-001'] == ['SR-002', 'SR-001']`, `1 failed in 0.24s`; (c) a typed value not written through the cell text: `assert 5 == '5'`, `1 failed in 0.23s`; each restored `1 passed` (0.15s, 0.16s, 0.15s) |
| `tests/test_spine_carrier.py::test_resolve_names_the_live_carrier_under_either_suffix_or_none` | LLR-166 clause 8, resolution | (a) an absent registry resolving to a path: `assert WindowsPath('.../system-requirements.toml') is None`, `1 failed in 0.24s`; (b) the row carriers searching markdown: `AssertionError: the row carriers never name a markdown file`, `1 failed in 0.24s`; restored `1 passed in 0.15s`, `1 passed in 0.16s` |
| `tests/test_spine_carrier.py::test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse` | LLR-166 clause 5, status cells | (a) the named-tables filter dropped: `assert {'SN-001': 'D...': 'Accepted'} == {'STK-01': 'Accepted'}`, `1 failed in 0.23s`; (b) the sequence reader answering empty: `assert [] is None`, `1 failed in 0.24s`; restored `1 passed in 0.15s` each |
| `tests/test_spine_carrier.py::test_the_need_tier_reads_through_either_carrier_and_refuses_an_unreadable_one` | LLR-166, the need tier | (a) an unparseable TOML read as no needs: `Failed: DID NOT RAISE SystemExit`, `1 failed in 0.23s`; (b) the markdown carrier not read: `assert [] == ['SN-001']`, `1 failed in 0.22s`; restored `1 passed in 0.15s`, `1 passed in 0.16s` |
| `tests/test_spine_carrier.py::test_the_folded_needs_are_the_core_four_in_id_order_without_examples_or_emphasis` | LLR-166, the fold | (a) not sorted, (b) the example kept, (c) emphasis kept: each `AssertionError: assert [{'id': 'SN-0...` , `1 failed` (0.23s, 0.73s, 0.22s); restored `1 passed` (0.22s, 0.15s, 0.15s) |
| `tests/test_spine_carrier.py::test_an_open_items_registry_that_does_not_parse_is_absent_never_empty` (one assertion added) | LLR-166 clause 7, the file named | the path dropped from the refusal: `AssertionError: the refusal names the file`, `1 failed in 0.23s`; restored `1 passed in 0.14s` |
| `tests/test_migrate_carrier.py::test_the_command_names_each_lost_cell_exits_1_and_its_check_mode_writes_nothing` | LLR-165 clause 1, the command sentence, the copied status | (a) the check mode writing: `AssertionError: the check mode wrote the converted registry`, `1 failed in 0.24s`; (b) a loss exiting 0: `assert 0 == 1`, `1 failed in 0.24s`; (c) the LOSSY line dropped: the assertion on its one line, `1 failed in 0.24s`; (d) the status mapped: the check run exits 1 on the loss its oracle sees, `assert 1 == 0`, `1 failed in 0.24s`; (e) the per-registry line reworded: `assert 'migrate_carrier: docs/requirements/system-requirements.csv -> ...' in ...`, `1 failed in 0.24s`; (f) the refusal line's count dropped: `assert 'migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip' in ...`, `1 failed in 0.25s`; each restored `1 passed` (0.16s to 0.20s) |
| `tests/test_migrate_carrier.py::test_a_long_open_items_cell_round_trips_cell_for_cell` (one assertion added) | LLR-165 clause 4, the long arm | the length threshold dropped: `AssertionError: a long value is a multi-line basic string`, `1 failed in 0.25s`; restored `1 passed in 0.16s` |
| `tests/test_spine_rules.py::test_the_loader_returns_every_tier_but_the_evidence_record_without_examples` | LLR-393, the added sentences | (a) the requirement examples kept: `AssertionError: ('srs', ['SR-000', 'SR-001'])`, `1 failed in 0.23s`; (b) the evidence verdict returned: `assert {'bifs', 'cmp...ve_cmps', ...} == {...}`, `1 failed in 0.23s`; (c) a write in the loader: `AssertionError: the loader wrote`, `1 failed in 0.24s`; restored `1 passed` (0.16s, 0.14s, 0.15s) |

The four edited modules, restored: `90 passed in 36.09s`
(`tests/test_spine_carrier.py`, `tests/test_migrate_carrier.py`,
`tests/test_gen_cases.py`, `tests/test_spine_rules.py`). The formatter then
rewrote the three test modules' new lines (layout only; `ruff check` clean),
and the four ran again: `90 passed in 42.57s`.

**F5, the assumption rules, the frame and term rule libraries, the credential classes and authority**

Each failed against a deliberate breakage of the code and passed restored, by
a scratch runner outside the repository (byte-exact replace, the one test by node id,
restore in the same process, bytecode cleared; `git status` clean after each).

| Test | Row, clause | Breakage it caught |
|---|---|---|
| `tests/test_assumption_rules.py::test_an_inside_input_is_read_as_the_repository_relative_path_it_names` | LLR-233, the inside input's repository-relative path | inner climbs not resolved: `AssertionError: assert 'docs/../src/a.txt' == 'src/a.txt'`, `1 failed in 0.24s`; restored `1 passed in 0.13s` |
| `tests/test_assumption_rules.py::test_the_citing_map_keeps_row_order_names_each_row_once_and_skips_the_example` | LLR-223, the example requirement contributing nothing, each requirement once | (a) the example requirement read: `AssertionError: assert {'DA-001': ['...': ['SR-001']} == {'DA-001': ['...': ['SR-001']}`, `1 failed in 0.23s`; (b) a requirement listed once per citation: the same assertion, `1 failed in 0.23s`; restored `1 passed in 0.14s`, `1 passed in 0.13s` |
| `tests/test_assumption_rules.py::test_an_id_the_registries_do_not_declare_has_no_chain` (tagged TC-235) | LLR-240, an undeclared id has no chain | (a) an undeclared assumption given a chain: `AssertionError: DA-009` / `assert {'id': 'DA-009'} is None`, `1 failed in 0.24s`; (b) an undeclared surrogate given one: `AssertionError: SUR-009` / `assert {'id': 'SUR-009'} is None`, `1 failed in 0.23s`; restored `1 passed in 0.13s` each |
| `tests/test_assumption_rules.py::test_a_malformed_observation_declaration_joins_the_integrity_floor` | LLR-233, clause 13, the failures composed into the integrity class | the checker composing the declaration failures into the warn pipe: `AssertionError: []` / `assert 0 == 1`, `1 failed in 0.33s`; restored `1 passed in 0.23s` |
| `tests/test_kitlib_secret_classes.py::test_a_token_of_an_unknown_shape_passes_both_sides` (two cases) | LLR-205, clause 6, an unknown shape passes the redactor | a catch-all redact pattern for long tokens: `AssertionError: token=zq9KKKK...` / `assert True is False` where `True = _redactor_catches(...)`, `2 failed in 0.23s`; restored `2 passed in 0.14s` |

The touched modules, run after: `tests/test_assumption_rules.py`,
`tests/test_kitlib_secret_classes.py`, `tests/test_frame_rules.py`,
`tests/test_absolute_terms.py` and the two tagged checker tests:
`237 passed, 1 skipped in 7.52s` (before the composition test was added);
after it and the layout fixes (`ruff format --check`: 4 files already
formatted), `tests/test_assumption_rules.py`,
`tests/test_kitlib_secret_classes.py`, `tests/test_trace_hats.py` and the
tagged `tests/test_trace_interfaces.py` test: `231 passed, 1 skipped in 9.09s`.

**F6, the acceptance record, the snapshot and re-acceptance model, and observations**

Each new test or assertion failed against a deliberate breakage of the code
and passed restored, by a scratch runner outside the repository (byte-exact replace, the
module's bytecode cleared, one node id run with `PYTHONDONTWRITEBYTECODE=1`,
the file restored in the same process, `git status` clean after each).

| Test node id | Row, clause | Breakage it caught |
|---|---|---|
| `tests/test_observation_record.py::test_the_write_takes_any_text_as_utf8_with_lf_line_ends` (new) | LLR-234, LF line ends | the temporary opened with `newline=None`: `assert b'{"holder": ...cond line\r\n' == b'{"holder": ...second line\n'`, `1 failed in 0.28s` |
| same | LLR-234, UTF-8 | the temporary opened as cp1252: `At index 22 diff: b'\x97' != b'\xe2'`, `1 failed in 0.29s` |
| `tests/test_observation_record.py::test_the_write_raises_after_its_bounded_retries_and_leaves_no_readable_record` (assertion added) | LLR-234, the temporary removed whenever the write fails | the clean-up's unlink replaced by `pass`: `AssertionError: the failed write left its temporary file`, `1 failed in 0.29s` |
| `tests/test_observation_record.py::test_the_record_module_imports_only_the_standard_library_and_its_package` (new) | LLR-234, imports no sibling script | an import of a sibling script added inside a function: `AssertionError: assert {'trace_text'} == set()`, `1 failed in 0.18s` |
| `tests/test_observation_writer.py::test_the_writer_refuses_and_writes_nothing[automated]` (assertions added) | LLR-235, exit 1 | the refusal printed then `SystemExit(2)`: `assert 2 == 1`, `1 failed in 6.44s` |
| same | LLR-235, the line opens with the writer's name and REFUSED | the line reworded "the observation writer REFUSED": `assert False` (no line opens with the marker), `1 failed in 6.40s` |
| `tests/test_accepted_risk.py::test_with_no_git_to_read_there_is_no_anchor_and_the_reason_says_so` (new) | LLR-239, no git | the no-git arm answering "no acceptance act names this assumption" with `unaccepted` true: `AssertionError: no acceptance act names this assumption`, `1 failed in 0.38s` |
| `tests/test_baseline_snapshot.py::test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted` (assertion added) | LLR-534, one above the highest | the writer numbering `+ 2`: `assert [2, 4, 6] == [1, 2, 3]`, `1 failed in 7.61s` |
| `tests/test_baseline_snapshot.py::test_no_generated_view_writes_the_record` (new; replaced in review round 1 by `::test_regenerating_every_view_leaves_the_record_byte_for_byte`, section 7) | LLR-173, no generated view writes the record | the record's writer named in the open-items generator: `AssertionError: a generated view names the record's writer: gen_open_items.py`, `1 failed in 0.29s` |
| `tests/test_snapshot_readers.py::test_the_off_spine_census_cites_the_rulings_since_each_registrys_own_copy` (new) | LLR-273, the census since each registry's own copy | the census reading the record's newest write: `assert 'none cited' == 'WI-901'`, `1 failed in 8.14s` |
| `tests/test_snapshot_readers.py::test_the_operators_brief_and_open_items_name_each_registrys_own_copy` (assertion added) | LLR-273, the requirement registry's copy as the entry's baseline | the entry's baseline taken from the test-case copy: `assert 'd1e752a' == '9dbb700'`, `1 failed in 42.10s` |
| `tests/test_trajectory_staged.py::test_the_walks_readers_return_no_rows_where_git_cannot_answer` (new; moved to this slow module in review round 1) | LLR-158, off git no rows | the walk raising where git cannot answer: `RuntimeError: git cannot answer`, `1 failed in 0.26s` |

Restored, each passed: the four record tests `55 passed in 0.48s` (the
module), the writer's refusal cases `7 passed in 10.84s`, the no-git test
`1 passed in 0.42s`, the ledger test `1 passed in 7.52s`, the grep `1 passed in
0.41s`, the census test `1 passed in 8.59s`, the brief test `1 passed in
45.36s`, the off-git test `1 passed in 0.26s`. The touched tests and fast
modules together, `-n 4`: `185 passed in 204.54s (0:03:24)` (the two record
modules whole, `tests/test_accepted_risk.py` whole, `tests/test_acceptance_record.py`
whole, `tests/test_observation_writer.py` whole, and the tagged or new tests of
`tests/test_trajectory_staged.py`, `tests/test_rejudge.py`,
`tests/test_baseline_snapshot.py` and `tests/test_snapshot_readers.py` by node id).

**F7, the perspective derivation (and the acceptance model, carried)**

Each new test, and each tagged test whose clause is new to the row, failed
against a deliberate breakage of the shipped code and passed restored, by
a scratch runner outside the repository (byte-exact replace, one test by node id with
bytecode off and the module's cached bytecode deleted, restore in a
`finally`, `git status` clean for the file after each):

| test node id | row, clause | breakage it caught |
|---|---|---|
| `tests/test_trace_hats.py::test_the_cell_is_an_optional_list_of_names_on_both_row_tiers` (new, TC-178) | LLR-183, clauses 2 and 5 | `hat_refs` dropped from the design tier's declared keys: `SystemExit: spine_carrier: ...low-level-requirements.toml: LLR-001 sets `hat_refs`, a key the LLR tier does not declare ...`, `1 failed in 0.29s`; restored `1 passed in 0.15s` |
| `tests/test_trace_hats.py::test_the_cell_is_traced_on_both_row_tiers_so_moving_it_drifts_nothing` (new, TC-178) | LLR-183, clause 14 | Hat-Refs dropped from the design registry's traced cells: `AssertionError: docs/requirements/low-level-requirements.toml` / `assert 'accepted' == 'traced'`, `1 failed in 0.24s`; restored `1 passed in 0.15s` |
| `tests/test_trace_hats.py::test_multiple_parents_all_contribute_and_duplicates_collapse` (tagged TC-178) | LLR-183, added: sorted | the answer sorted in reverse: `AssertionError: assert ['SECURITY', 'MAINTAINER'] == ['MAINTAINER', 'SECURITY']`, `1 failed in 0.26s`; restored `1 passed in 0.18s` |
| `tests/test_requirement_tree.py::test_a_grandchilds_effective_perspectives_include_its_chains_requirements` (tagged TC-178) | LLR-183, added: the builder chain | the upward relation ignored: `AssertionError: assert [] == ['SECURITY']`, `1 failed in 0.24s`; restored `1 passed in 0.15s` |

The touched and cited modules, restored:
`tests/test_trace_hats.py tests/test_requirement_tree.py tests/test_hats.py tests/test_plan_briefs.py tests/test_trace_hats_driven.py`
plus the cited TC-198 and TC-398 tests by node id: `239 passed in 12.11s`.
`ruff format --check` (4 files already formatted) and `ruff check` clean.

**The builder's joins** (section 3.2): no new test; one tag, `Implements: TC-038` on `tests/test_traj_views.py::test_wi272_deferred_and_blocked_are_never_rewritten_as_queued` (LLR-035's roadmap sentence), and one owed by F3, `Implements: TC-037` on `tests/test_wi_folder_loaders.py::test_the_validator_fails_the_run_on_a_stray_csv` (LLR-034's stray-registry clause at the exit code).

**Tagged** (a test docstring's `Implements:` line; the `evidence` cells
regenerated by `trace.py --root . --regen-evidence`, which rewrote 25 accepted
test cases' cells and wrote the three new ones': TC-001, TC-002, TC-014,
TC-023, TC-033, TC-037, TC-038, TC-069, TC-078, TC-129, TC-153, TC-160, TC-167,
TC-178, TC-181, TC-195, TC-217, TC-230, TC-235, TC-246, TC-253, TC-271, TC-299,
TC-443, TC-455; TC-624, TC-629, TC-633), by pass:

**F1, the registry and document formats**

- `tests/test_wi_convert.py`: module docstring `Implements: TC-129` (file
  level, the converter suite TC-129's method names); `test_an_in_flight_claim_refuses_conversion_by_name`
  and `test_the_checks_stage_cell_round_trips_and_a_context_body_is_read_past`:
  `Implements: TC-443`.
- `tests/test_wi_folder_loaders.py`: `Implements: TC-443` on
  `test_the_directory_is_the_status`, `test_terminal_history_reads_from_its_archive_home`,
  `test_the_validator_reports_a_malformed_spec_and_names_the_file`,
  `test_the_scheduler_and_coordinator_skip_a_malformed_spec_silently`,
  `test_an_unknown_status_directory_is_refused_not_bucketed`.
- `tests/test_plan_artifacts.py`: the new filing test, `Implements: TC-129`
  (beside the module's TC-074).
- `tests/test_gen_release_checklist.py`: `Implements: TC-033` on the new test
  and on `test_phase_filter_drops_deferred_and_keeps_foundation`,
  `test_blank_automated_lands_on_the_human_checklist`,
  `test_absent_registries_still_produce_a_sane_checklist`,
  `test_fresh_scaffold_example_rows_do_not_count`.
- `tests/test_csv_header.py`: `test_check_perf_reads_a_header_carrying_registry_end_to_end`,
  `Implements: TC-014`.

Evidence cells to regenerate: TC-014, TC-033, TC-129, TC-443 (TC-301,
TC-042 and TC-071 are file level already).

**F2, the traceability check, stage derivation, retirement and work-item conversion**

- `tests/test_trace_golden.py::test_golden_clean_spine`, `::test_golden_offspine_rich_spine`, `::test_golden_orphaned_spine`: `Implements: TC-001`.
- `tests/test_trace.py::test_strict_integrity_ignores_orphans_but_fails_bad_ids`: `Implements: TC-002` (its module carries TC-001).
- `tests/test_id_watermark.py`: `Implements: TC-624` on `test_an_absent_mark_file_is_an_ERROR_not_an_empty_set`, `test_a_malformed_line_is_refused_rather_than_skipped`, `test_the_mint_refuses_when_the_mark_is_missing`, `test_bump_ids_covers_all_four_spine_tiers_over_the_toml_carrier`, `test_bump_only_ever_raises`, `test_bump_raises_to_the_live_maximum`, `test_bump_watermark_preserves_a_recorded_correction`, `test_a_malformed_file_does_not_let_the_writer_discard_the_record`; `TC-158` -> `TC-158, TC-624` on `test_bump_ids_keeps_every_reservation_record` and `test_the_mint_does_not_reissue_a_deleted_id`.
- `tests/test_derive_stage.py`: `Implements: TC-181` on `test_write_then_check_roundtrips`, `test_check_detects_state_drift`, `test_check_on_an_ABSENT_file_asks_for_the_first_generation`, `test_next_phase_prints_max_plus_one` (the module carries TC-142, TC-226, TC-236).
- The new tests carry their row's test case's tag (TC-253, TC-181, TC-299 twice, TC-195); the four new `tests/test_trace.py` tests sit under its module tag TC-001 and carry none of their own.
- Evidence cells to regenerate: TC-001, TC-002, TC-181, TC-195, TC-253, TC-299, TC-624 (new; TC-158 unchanged in membership).

**F3, the trajectory check, plan coverage, the architecture map and the code inventory**

- TC-037: `tests/test_trajectory.py::test_duplicate_id_fails`, `::test_soft_only_cycle_warns_but_passes`; the new exit-2 test.
- TC-038: `tests/test_gen_trajectory.py::test_placeholder_only_renders_nothing`, `::test_opt_out_silences`, `::test_load_script_resolves_sibling_import_in_process`; `tests/test_traj_views.py::test_cycle_refuses_to_render`, `::test_how_sw_collapses_above_component_threshold` (beside TC-088, TC-102), `::test_how_sw_view_renders_from_the_module_map` (beside TC-078); `tests/test_traj_status.py::test_status_splices_derived_facts`; the new status test.
- TC-069: `tests/test_plan_coverage.py::test_two_plans_pass_with_coverage_diff`, `::test_out_writes_the_report_file`, `::test_absent_registries_degrade_to_notes_not_findings`, `::test_goal_without_clauses_is_a_malformed_input`, `::test_plan_without_table_is_a_malformed_input`, `::test_unknown_clause_and_sr_refs_fail`, `::test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail`, `::test_a_dual_gap_fails_naming_only_its_plan`; the new argument test.
- TC-023: `tests/test_registry_checks.py::test_strict_parse_cli_fails_only_with_flag` (a module tagged TC-002, TC-003; F2's surface, no other edit open in it when tagged).
- TC-078: the new software-view test.
- The new tests in module-tagged modules carry their module's tag: `tests/test_loop_order.py` (TC-154, TC-155), `tests/test_gen_arch_map.py` (TC-023), `tests/test_check_doc_refs.py` (TC-041), `tests/test_check_test_first.py` (TC-250).

**F4, the spine carrier, its converter and the vocabulary**

- `Implements: TC-160` on 14 existing `tests/test_spine_carrier.py` tests:
  `test_a_duplicate_id_is_a_PARSE_error_not_a_check`,
  `test_a_ref_list_is_an_ARRAY_so_prose_cannot_become_an_orphan`,
  `test_an_ABSENT_key_is_absent_and_reads_as_empty_downstream`,
  `test_an_EXPLICIT_empty_string_is_REFUSED_not_quietly_accepted`,
  `test_a_BASELINE_read_stays_permissive_about_empty_strings`,
  `test_the_live_loader_keeps_DUPLICATE_csv_ids_for_the_integrity_check`,
  `test_BOTH_homes_at_once_is_refused_rather_than_resolved`,
  `test_resolve_does_not_mangle_a_MULTI_DOT_filename`,
  `test_every_tier_schema_key_is_one_the_carrier_can_map`,
  `test_an_open_items_registry_that_does_not_parse_is_absent_never_empty`,
  `test_an_absent_registry_is_still_an_empty_list`,
  `test_an_unquoted_dotted_id_is_refused_rather_than_read_as_a_table`,
  `test_both_carriers_at_once_is_refused_for_the_new_registries`,
  `test_draft_need_ids_reads_STATUS_and_nothing_else`; the six new tests carry
  `Implements: TC-160`.
- `Implements: TC-160` on `tests/test_gen_cases.py::test_csv_format_stays_available_for_the_legacy_carrier`
  (beside the module's TC-024).
- `Implements: TC-629` on `tests/test_migrate_carrier.py::test_the_if_shape_converter_folds_the_owner_and_drops_the_four_retired_cells`,
  `::test_the_if_shape_converter_is_a_no_op_on_the_new_shape_and_check_writes_nothing`,
  `::test_the_if_shape_cli_reports_and_honours_check` (beside the module's TC-159).
- `Implements: TC-455` on the new `tests/test_spine_rules.py` test.

**F5, the assumption rules, the frame and term rule libraries, the credential classes and authority**

- `tests/test_assumption_rules.py::test_with_no_crossing_declared_the_whole_tier_is_vacuous`: `Implements: TC-217` (LLR-219's added clause; TC-217's own module is the scaffold one).
- `tests/test_assumption_rules.py::test_an_id_the_registries_do_not_declare_has_no_chain`: `Implements: TC-235` (new).
- `tests/test_trace_interfaces.py::test_an_obstacle_perspective_with_no_roster_fails_and_is_counted`: `Implements: TC-246` (beside the module's TC-244).
- `tests/test_trace_hats.py::test_the_checker_passes_an_obstacle_perspective_the_roster_declares`: `Implements: TC-246` (beside the module's TC-245).
- The three other new tests sit in modules already tagged with their row's test case (TC-220 and TC-228 on `tests/test_assumption_rules.py`, TC-201 on `tests/test_kitlib_secret_classes.py`), so no per-test tag.

Evidence cells to regenerate: TC-217, TC-235, TC-246 gain per-test entries.

**F6, the acceptance record, the snapshot and re-acceptance model, and observations**

- TC-230 on five `tests/test_rejudge.py` tests (the writer's digest through the
  checkpoint and directly): `test_an_input_outside_the_repository_is_never_hashed`,
  `test_a_committed_symlink_leaving_the_repository_is_never_read`,
  `test_a_checked_out_symlink_leaving_the_repository_is_never_read`,
  `test_a_committed_link_is_not_content`, `test_a_directory_link_to_itself_is_harmless`.
- TC-633 (new) on `tests/test_baseline_snapshot.py`:
  `test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted`,
  `test_an_act_that_copies_nothing_adds_no_ledger_entry` (beside TC-400),
  `test_a_malformed_act_ledger_is_refused_whole` (beside TC-400),
  `test_a_well_formed_act_ledger_parses_in_file_order` (it had no docstring),
  `test_a_ledger_entry_may_name_the_verdict_that_ruled_it`,
  `test_a_malformed_ledger_refuses_the_act_before_the_record_moves`,
  `test_a_malformed_ledger_REDS_A_REAL_STRICT_INTEGRITY_RUN`; on
  `tests/test_accepted_risk.py`: `test_two_identical_re_acceptances_on_one_day_are_two_acts`,
  `test_a_malformed_act_ledger_in_history_refuses_rather_than_guesses`; on
  `tests/test_snapshot_readers.py::test_an_accepted_stakeholder_is_recorded_by_the_act_that_accepts_it`
  (beside TC-269).
- TC-153 on ten `tests/test_trajectory_staged.py` tests (none had a tag but the
  Hat-Refs one, TC-198, kept): `test_staged_spine_amend_without_flip_warns`,
  `test_staged_spine_amend_with_a_status_move_is_silent`,
  `test_staged_spine_new_row_and_status_only_flip_are_silent`,
  `test_a_status_flip_into_accepted_is_read_as_an_acceptance_act`,
  `test_a_row_born_accepted_is_read_as_an_acceptance_act`,
  `test_born_and_withdrawn_drafted_rows_reach_first_acceptance_not_refusal`,
  `test_the_lane_refusal_names_every_act_and_the_snapshot_write`,
  `test_staged_spine_amendments_expose_the_traced_half_for_adjudication`,
  `test_staged_spine_amendments_read_a_commit_range_not_only_the_index`,
  `test_hat_refs_arm_is_silent_on_a_tier_that_carries_no_such_column`; and on four
  `tests/test_acceptance_record.py` tests: `test_the_cell_split_tables_still_cover_both_halves`,
  `test_no_snapshotted_tier_can_go_unseen_by_the_acceptance_rung`,
  `test_an_off_spine_status_flip_is_not_the_act_this_rung_refuses`,
  `test_the_checker_re_exports_the_same_objects_not_copies`.
- The new tests carry their row's case: TC-229 by module tag (the record
  tests), TC-230 by module tag (the writer's assertions), TC-234 by module tag
  (the no-git test), TC-167 (the grep), TC-271 (the census test), TC-153 (the
  off-git test).

**F7, the perspective derivation (and the acceptance model, carried)**

- `Implements: TC-178` on `tests/test_trace_hats.py::test_a_declared_name_is_silent`,
  `::test_a_well_formed_roster_yields_its_names`,
  `::test_a_roster_whose_hat_table_is_not_a_table_is_vacuous`,
  `::test_multiple_parents_all_contribute_and_duplicates_collapse` (each had
  no docstring tag); the two new tests carry it.
- `tests/test_requirement_tree.py::test_a_grandchilds_effective_perspectives_include_its_chains_requirements`:
  `TC-567` -> `TC-567, TC-178`.
- `tests/test_hats.py::test_selection_filters_on_the_declared_condition`
  (no tag before) and `::test_a_composed_brief_carries_every_applicable_hats_question_and_no_other`
  (a docstring line added): `TC-178`.
- `tests/test_plan_briefs.py::test_the_round_block_asks_one_outcome_line_per_hat_in_a_non_ruling_form`:
  `TC-399` -> `TC-399, TC-178`.

TC-178's `evidence` needs regenerating (`trace.py --regen-evidence`).

**The tests run** (builder rule 5): the modules holding the tests every test
case verifying a touched row names (94 test cases), every test module this
slice edited, the four named ratchet and sync modules and the smoke-budget
ratchet, 98 modules, `-n 6`, with a `--basetemp` outside the repository:

```
1 failed, 3751 passed, 3 skipped, 17 warnings in 4320.50s (1:12:00)
```

The one failure, `tests/test_llr_trace_cells.py::test_the_evidence_column_is_generated_from_the_tags`,
was the builder's own ordering: while the run was going the builder tagged
`tests/test_plan_coverage.py::test_unresolvable_if_and_rationale_less_proposed_fail`
TC-069 (section 4, LLR-069), and the test compares this repository's
`evidence` cells with a regeneration (`assert {'TC-069': ...} == {}`). After
`trace.py --root . --regen-evidence` (TC-069 alone regenerated), the module and
the retagged one: `76 passed in 28.20s`. One module the hook's format step
would have re-wrapped (`tests/test_gen_arch_map.py`, two test signatures,
layout only) was formatted before the commit and rerun: `115 passed in
57.32s`.

- `trace.py --root . --strict` at the build commit: exit 0, no finding:
  `Traceability: SN=31 SR=141 LLR=375 TC=451 orphans=0 integrity=0 ...
  interfaces=239 interface-findings=0 ac-advisories=1 paraphrase-advisories=1`.
- `check_trajectory.py --root . --strict`: `check_trajectory: clean (1073
  work item(s), 947 done (88%), 37 cancelled, graph acyclic).`
- The views were regenerated (`trunk_step.py --root . --regen`) before the
  build commit; the derived stage's headline is unchanged (DevStg-Impl), its
  live per-phase reading and draft count moving with the three new `Drafted`
  rows and their test cases. The build commit, `e9ba7941e`, passed the hook
  on its first attempt.
- `run_menu.py smoke`, once, after the build commit: exit 0. `check_docs: OK -
  3730 doc(s), 3854 intra-repo link(s), 0 broken.`; `check_resync: OK, no
  shipped path changed (base b8e91e7cdb280d230156ff23f4936a2e52a9df6e)`; the
  tier `4038 passed, 3 skipped, 17 warnings in 139.38s (0:02:19)`; `smoke
  budget: CPU 659.7 s vs 540 s cpu-seconds; wall 140.1 s vs 600 s
  wall-seconds; meter windows-job; 24 logical CPUs -> OVER`, a warning the
  checks do not fail on (the known over-budget tier, re-tier row WI-1039).
  The tier's membership, 4041 with the skips, stays under `max-tests =
  4060`, and its ratchet passed in the tier, so `[smoke-budget]` is not
  re-stamped.

## 3. The population

### 3.1 The measure, re-taken at `b8e91e7cd`

The 97 live interfaces CMP-006 owns at `b8e91e7cd` (the plan counted 98 at
`bba30552f`; IF-308 has since moved to CMP-008, section 6, item 3). None was
constrained before this slice. The test cases naming each are re-taken at the
base; the tier and candidate column is [candidates.md](candidates.md)'s at
`bba30552f` (tiers as the plan's section 3 defines them), which the judged
table below supersedes. Each pass also searched the design-row registry
beyond the scripted candidates, which missed rows whose back-link sits
outside the contract's file (LLR-166 for the spine carrier's calls, LLR-136
for the work-item formats, LLR-035 for the trajectory check's loaders).
Grouped as the passes and the sittings take them (section 3.2).

**D1: F1, the registry and document formats**

| Interface | Channel | Case naming it today | Tier and candidate |
|---|---|---|---|
| IF-021 | file | none | 7: none |
| IF-033 | file | none | 7: none |
| IF-034 | file | none | 7: none |
| IF-051 | file | none | 7: none |
| IF-059 | file | none | 7: none |
| IF-057 | file | none | 7: text names its file: LLR-199 |
| IF-073 | file | TC-301, TC-314, TC-430, TC-431 | 3: LLR-288, LLR-299, LLR-370 |
| IF-031 | file | none | 7: none |
| IF-161 | file | none | 7: none |
| IF-023 | file | none | 7: none |
| IF-024 | file | none | 7: none |
| IF-054 | file | TC-301, TC-314 | 3: LLR-288, LLR-299 |
| IF-079 | file | none | 7: none |
| IF-159 | file | none | 7: none |
| IF-265 | call | TC-301 | 3: LLR-288 |

**D1: F2, the traceability check, stage derivation, retirement and work-item conversion**

| Interface | Channel | Case naming it today | Tier and candidate |
|---|---|---|---|
| IF-001 | stdout | none | 6: LLR-001, LLR-002, LLR-003, LLR-041, LLR-215, LLR-229 +12 |
| IF-042 | exit-code | none | 6: LLR-001, LLR-002, LLR-003, LLR-041, LLR-215, LLR-229 +12 |
| IF-145 | exit-code | none | 6: LLR-001, LLR-002, LLR-003, LLR-041, LLR-215, LLR-229 +12 |
| IF-146 | file | none | 6: LLR-001, LLR-002, LLR-003, LLR-041, LLR-215, LLR-229 +12 |
| IF-166 | file | none | 6: LLR-001, LLR-002, LLR-003, LLR-041, LLR-215, LLR-229 +12 |
| IF-089 | call | none | 6: LLR-001, LLR-002, LLR-003, LLR-041, LLR-215, LLR-229 +12 |
| IF-101 | call | TC-158, TC-401, TC-402 | 1: LLR-362, LLR-363 |
| IF-141 | call | TC-195 | 3: LLR-199 |
| IF-142 | call | TC-195 | 3: LLR-199 |
| IF-176 | call | TC-253 | 3: LLR-058 |
| IF-233 | cli | TC-258 | 1: LLR-263 |
| IF-050 | file | none | 6: LLR-148, LLR-230 |
| IF-165 | exit-code | none | 6: LLR-148, LLR-230 |
| IF-257 | file | TC-299, TC-300 | 1: LLR-286 |
| IF-258 | cli | TC-299 | 1: LLR-286 |
| IF-078 | call | none | 7: none |
| IF-092 | call | TC-399 | 3: LLR-360 |

**D1: F3, the trajectory check, plan coverage, the architecture map and the code inventory**

| Interface | Channel | Case naming it today | Tier and candidate |
|---|---|---|---|
| IF-009 | exit-code | none | 6: LLR-034, LLR-075, LLR-077, LLR-084, LLR-097, LLR-160 +2 |
| IF-056 | call | none | 2: LLR-034 |
| IF-082 | call | none | 6: LLR-034, LLR-075, LLR-077, LLR-084, LLR-097, LLR-160 +2 |
| IF-083 | call | none | 6: LLR-034, LLR-075, LLR-077, LLR-084, LLR-097, LLR-160 +2 |
| IF-084 | call | none | 6: LLR-034, LLR-075, LLR-077, LLR-084, LLR-097, LLR-160 +2 |
| IF-177 | call | TC-208 | 2: LLR-160 |
| IF-178 | call | TC-208 | 3: LLR-210 |
| IF-060 | exit-code | none | 5: LLR-069 |
| IF-152 | cli | none | 5: LLR-069 |
| IF-153 | file | none | 5: LLR-069 |
| IF-010 | cli | none | 6: LLR-276, LLR-365, LLR-374, LLR-396, LLR-397, LLR-398 |
| IF-028 | call | none | 6: LLR-276, LLR-365, LLR-374, LLR-396, LLR-397, LLR-398 |
| IF-131 | call | TC-409 | 1: LLR-365 |
| IF-132 | call | none | 6: LLR-276, LLR-365, LLR-374, LLR-396, LLR-397, LLR-398 |
| IF-150 | exit-code | none | 6: LLR-276, LLR-365, LLR-374, LLR-396, LLR-397, LLR-398 |
| IF-199 | call | TC-250 | 3: LLR-257 |
| IF-310 | call | TC-416 | 2: LLR-365 |
| IF-311 | call | TC-416 | 3: LLR-367 |
| IF-316 | call | TC-080, TC-458 | 1: LLR-397 |
| IF-025 | file | none | 7: none |
| IF-026 | file | none | 7: none |

**D2: F4, the spine carrier, its converter and the vocabulary**

| Interface | Channel | Case naming it today | Tier and candidate |
|---|---|---|---|
| IF-102 | call | none | 2: LLR-277 |
| IF-104 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-105 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-106 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-107 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-108 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-109 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-110 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-111 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-112 | call | TC-272 | 1: LLR-277 |
| IF-114 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-118 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-119 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-120 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-122 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-133 | call | none | 6: LLR-215, LLR-218, LLR-222, LLR-232, LLR-277, LLR-404 |
| IF-270 | call | TC-024 | 3: LLR-024 |
| IF-103 | bytes | none | 6: LLR-222, LLR-407 |
| IF-325 | call | TC-456 | 3: LLR-394 |
| IF-312 | call | TC-427 | 1: LLR-369 |

**D2: F5, the assumption rules, the frame and term rule libraries, the credential classes and authority**

| Interface | Channel | Case naming it today | Tier and candidate |
|---|---|---|---|
| IF-190 | call | TC-217 | 1: LLR-219 |
| IF-200 | call | TC-228 | 1: LLR-233 |
| IF-201 | call | TC-226, TC-227 | 2: LLR-223 |
| IF-208 | call | TC-244, TC-246 | 1: LLR-250, LLR-252 |
| IF-216 | call | TC-238 | 1: LLR-243 |
| IF-226 | call | TC-235 | 1: LLR-240 |
| IF-231 | call | TC-239 | 1: LLR-244 |
| IF-180 | call | TC-213 | 1: LLR-213 |
| IF-252 | call | TC-273 | 1: LLR-274 |
| IF-314 | call | TC-201 | 3: LLR-205 |
| IF-195 | call | TC-243 | 1: LLR-249 |
| IF-196 | call | TC-241, TC-243 | 1: LLR-246, LLR-249 |

**D2: F6, the acceptance record, the snapshot and re-acceptance model, and observations**

| Interface | Channel | Case naming it today | Tier and candidate |
|---|---|---|---|
| IF-075 | call | TC-161 | 2: LLR-240, LLR-271 |
| IF-123 | call | TC-167 | 2: LLR-245, LLR-271 |
| IF-124 | call | TC-161 | 3: LLR-167 |
| IF-125 | call | none | 2: LLR-271 |
| IF-126 | call | TC-271 | 1: LLR-273 |
| IF-217 | call | TC-234 | 1: LLR-239 |
| IF-220 | file | TC-234, TC-400 | 1: LLR-239, LLR-361 |
| IF-091 | call | TC-147, TC-153, TC-278, TC-331, TC-403 | 1: LLR-153, LLR-158, LLR-278, LLR-364 |
| IF-129 | call | TC-167, TC-398 | 1: LLR-359 |
| IF-214 | file | TC-229 | 1: LLR-234 |
| IF-315 | call | TC-229 | 1: LLR-234 |
| IF-215 | cli | TC-230 | 1: LLR-235 |

IF-308 (CMP-008's since WI-1045, CMP-006's at `bba30552f`): call, named by
TC-397, tier 1 candidate LLR-358 at `bba30552f`.

### 3.2 The judged table, in the two halves the sittings take

One row per interface; a row constraining several interfaces of one surface
constrains them all. "Link" means only `constrains` changed; "amended" means
the row's `detail` changed too: its code names scrubbed (rule 1, every clause
kept, answer 1) and, where the text did not yet state the behaviour across the
interface, that behaviour written in and tested (answer 5). The full per-row
clause accounting is section 4. Where an interface is constrained by two or
three rows, each states one call or arm of its form and none restates another
(slice 3's IF-269 precedent).

The halves are by surface, about equal in rows (section 5): **D1**, the
registry and document formats, the traceability check's own command line,
report, library call, watermark and perspective derivation, the stage record,
the retirement command and the work-item converter, then the trajectory check
and the state view it feeds, plan coverage, the architecture map, the code
inventory and its readers (32 rows, 54 links over 49 interfaces); **D2**,
the spine carrier's reader, its converter and the vocabulary migrator, the
assumption rules, the frame and term rule libraries, the credential classes
and the authority dial, then the acceptance record, the snapshot command and
its readers, the act ledger, the comparison basis, the observation record and
the parent-first judgement (33 rows, 59 links over 48 interfaces, IF-308
among them). Three of F1's formats (IF-021, IF-161, IF-051) and F3's IF-178
are linked on F4's rows, so they go to D2 with those rows. A pass's "left" or
"proposed" line is dropped from its table and stated in the builder's joins
table at the end of the half that holds the row.

#### D1

**F1, the registry and document formats**

Ten of the 15 are constrained here, by eight accepted rows, each with its
`detail` amended (LLR-288's links to IF-054 and IF-073 are links on a row
amended for IF-265). Five go to the builder as proposals, because the row that
states them is on another group's list (IF-021, IF-161, IF-051, IF-057) or
another group is already amending it (IF-024 on LLR-035); IF-054's work-item
half is proposed on F2's LLR-058 beside LLR-288. No new row, no id minted
(LLR-519 to LLR-525 and TC-617 to TC-623 unused).

**The open-item and work-item registries**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-073 | file | LLR-288 and LLR-299 | LLR-288: link (routed; its `detail` is amended for IF-265); LLR-299: amended `detail`, `rationale` (code names scrubbed, every clause kept) | the item's status read pending, absent (unknown) or ruled: LLR-288's tests; a pending item with no queued or claimed citer is an error, the spec-reference checks, the per-item staleness clock: TC-314's named tests |
| IF-265 | call | LLR-288 | amended `detail` (one sentence) | the titles read through the shared carrier in either form, an absent registry giving none, an unparseable one refused naming the file: `test_the_held_rows_titles_come_through_the_carrier_and_a_broken_registry_refuses` (new) |
| IF-023 | file | LLR-388 | amended `detail` (code names scrubbed, every clause kept, the registry's format written in); `sr_refs` gains SR-157 (routed) | fence, TOML and body refusals naming the file, the status as the first directory, an undeclared directory refused naming it, the work folder and archive read as one registry, a refused spec reported to the caller's sink and skipped: five `tests/test_wi_folder_loaders.py` tests and two `tests/test_wi_convert.py` tests tagged TC-443 (one assertion added) |
| IF-079 | file | LLR-136 | amended `detail` (code names scrubbed, every clause kept) | the two forms and the grammar, the verify mode in a temporary directory writing neither home and exiting 1 on a mismatch, byte identity reported: TC-129 (`tests/test_wi_convert.py` now module-tagged) by name, one new test |
| IF-159 | file | LLR-136 | (same amendment) | the single writer for bulk conversion and filing, the status directory and file name, UTF-8 and LF, the re-read refusing a file that does not reconstruct its row and leaving it: three new tests, `test_emitted_specs_are_lf_on_every_platform`, `test_status_becomes_the_directory_and_cancellation_stays_visible` |

**The spine registries, the bundle, the release checklist, the planning brief and the budgets**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-033 | file | LLR-039 (routed; slice 1's row, WI-1071's restored text) | amended `detail` (one clause appended) | an absent registry contributes no file and no index entry and the run goes on: `tests/test_gen_okf.py::test_prune_removes_emptied_tier_directory` (extended); the rest TC-042 (module tag) by name |
| IF-034 | file | LLR-033 (routed; slice 1's row) | amended `detail` | the needs with acceptance, the human-verified requirements, the release-tier and non-automated cases, the provided interfaces, the warn-tier budgets, example rows, absent registries: one new and three extended tests in `tests/test_gen_release_checklist.py` (tagged TC-033), TC-033's budget test |
| IF-059 | file | LLR-071 | amended `detail` | the two registries only, the cells each surface carries and no other, example rows dropped, the excluded status, log and self-assessment, the slots: TC-071 `tests/test_plan_briefs.py` (file level) by name |
| IF-031 | file | LLR-014 (routed; slice 2's row, re-accepted at the tenth sitting) | amended `detail` (one sentence) | the rows read past the comment block, the example row and an absent registry: `tests/test_csv_header.py::test_check_perf_reads_a_header_carrying_registry_end_to_end` (tagged TC-014), `test_no_real_budgets_passes` (extended) |

**Slice 3's item 10 (LLR-288 for IF-054 and IF-073), answered.** LLR-288 is
IF-054's row for the half its text states, the open-item edge ("pending OI
blocks its citer", the data cell's third part): a cited item pending or absent
holds the row blocked, named, and a ruling releases it with no edit. It is not
the whole of IF-054: the work-item edges (a hard edge satisfied only by an
integrated done predecessor, a `~` soft edge never blocking) and the absent
safety class read as unclassified and never scheduled are the scheduler's,
stated in part by LLR-058 (F2's list), so LLR-058 is proposed as IF-054's
second row, with two clauses (below). For IF-073, LLR-288 states the status
reading (pending holds, ruled releases, an absent item is unknown), and LLR-299
states the data cell's second part (every pending item has a queued or claimed
citer), so both constrain it, each stating one decision (the IF-269 precedent:
neither restates the other). Both are links on LLR-288 (CLARITY), though its
`detail` also gains IF-265's sentence. IF-073's third part, the optional
follow-up cell on a ruled item, is LLR-370's statement, not linked: LLR-370
carries about 25 code names over 2,000 characters, and the two linked rows
already state the status and citer contract the form is read for.

**Why LLR-136 for both IF-079 and IF-159.** LLR-136 is the converter's row
and already stated the single writer and the verify round trip; the writer's
re-read (IF-159) is the same row's self-check, so it is written in rather than
a focused row beside it (answer 2). LLR-360 (F2's) is the converter's
authoring-tags row and states neither.

**Why LLR-388 for IF-023.** LLR-388 is the one spec parse every registry
reader and the converter call, and already stated the file-name id refusal
and the reader's error sink; the rest of the format (the fenced frontmatter,
the body, the status directory and its refusal, the two trees read as one
registry) is what the same parse does, so it is written in. Its parent SR-166
(the delivered package's structure) does not cover reporting a malformed
work-registry row, so SR-157 ("every declared ... work-registry rule
violation ... naming the at-fault row") joins its requirements cell, a routed
change.

**F2, the traceability check, stage derivation, retirement and work-item conversion**

**The traceability check's command line, its report and its library call**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-001, IF-145, IF-146, IF-166, IF-089 | stdout, exit-code, file, file, call | LLR-001 | amended `detail` | every recorded clause kept (code names scrubbed); added: the strict verdict over every declared failing finding, the two library calls, the report rewritten whole and its sections, the HTML page and its absence without the flag, the console's lines, cap and summary: TC-001 (`tests/test_trace.py`, module tag) by name; four new tests; the three golden report tests tagged TC-001 |
| IF-042 (and IF-145) | exit-code | LLR-002 | amended `detail` | every recorded clause kept, code names scrubbed; added: the integrity floor alone exits 1 on any integrity finding and 0 on none: TC-002 (`tests/test_registry_checks.py`, module tag) by name; `tests/test_trace.py::test_strict_integrity_ignores_orphans_but_fails_bad_ids` tagged TC-002 |
| IF-233 | cli | LLR-263 | amended `detail` (one phrase: "that IF-233 states" scrubbed) | the listing, its resolution and the command's exits: TC-258's tests (unchanged) |
| IF-176 | call | LLR-058 (routed; slice 3's row) | amended `detail` (one sentence added) | the open-item states the readiness gate reads: TC-253 `tests/test_schedule.py::test_load_oi_status_resolves_a_real_open_items_registry`, `::test_load_oi_status_answers_empty_where_the_repo_has_no_registry`, one new test |
| IF-101 | call | LLR-526 (new, Drafted), LLR-362, LLR-363 | new; link; link | the watermark's read and bump: TC-624 (new) over ten existing `tests/test_id_watermark.py` tests; the reservation and fold: LLR-362's recorded text, TC-401's tests; the landing check and the fold lag: LLR-363's recorded text, TC-402's tests |
| IF-142 | call | LLR-199 (routed; slice 1's re-cut row) | amended `detail` (one clause added) | the example rows never enter the view: TC-195 `tests/test_gen_components.py::test_the_example_rows_never_enter_the_view` (new) |

**Stage derivation, retirement and work-item conversion**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-050, IF-165 | file, exit-code | LLR-186 | amended `detail`, `rationale` (code names), `sr_refs` gains SR-049 | every recorded clause kept; added: the freshness check's exits and their reasons on standard error, the write run's and both print modes' exit 0: TC-181 by name, four existing `tests/test_derive_stage.py` tests tagged TC-181, one new test |
| IF-257, IF-258 | file, cli | LLR-286 | amended `detail`, `rationale` (code names scrubbed) | every recorded clause kept; added: one `retire:` line on standard output and exit 0, the REFUSED line alone on standard error, a usage error exiting 2: TC-299 and TC-300 by name; two new tests (the command's lines and exits, which also drives the recorded seed-only-options refusal; the cut's refusal) |
| IF-092 | call | none: left for the builder | LLR-136 is the row (F1 is amending it) | stays reached through its naming case TC-399 |

**Why one row for five trace interfaces (LLR-001).** The plan prefers the
row that already states a sibling of the same surface: LLR-001 is the
checker's join and its strict verdict, and its test case's module
(`tests/test_trace.py`, tagged TC-001) already held the report, outline,
graph, HTML and console tests. No other row states the report file, the
HTML page or the library call: LLR-188 (the gap census, unassigned) states
the census's reuse of the engine from the caller's side, and LLR-201 the
coherence module below the engine. IF-145 is linked to LLR-001 (the strict
check) and LLR-002 (the integrity floor alone), each stating one arm, as
slice 3 linked IF-269 to two rows.

**Why a new row for IF-101 (LLR-526).** IF-101 bundles six calls. LLR-362
states the reservation and the fold, LLR-363 the landing check and its fold
lag; no row states the watermark's read refusal or the bump (TC-158 drives
both against SR-174 directly, verifying no design row). LLR-153 (F6's list)
states that the work-item mint counts from the larger of the mark and its
file sweep and does not catch the read's refusal, which is the mint's
behaviour, not the read's or the bump's. LLR-526 states the read and the
bump and nothing else, one obligation, under SR-174 ("allocation counts from
the recorded high-water mark ...; a mark rises only by allocation, by a ruled
correction, or by a recorded reservation"). LLR-362 and LLR-363 are linked
beside it, link only, so each call has a row stating it.

**Why IF-078 and IF-092 are left.** LLR-136 (the registry converter,
unassigned) states the format's single writer, which the plan filing goes
through, the refusal of an unknown status by row and the column schema the
mint builds its row against. What the two interfaces add beyond that is the
self-verifying write (each spec read back cell-exact before its path is
returned) and the filing directory resolved from the row's status: exactly
what F1's IF-159 ("written and read back cell-exact before its path is
returned") and IF-023 ("status is the directory") ask of LLR-136, and F1's
breakage script drives both
(`test_a_written_spec_that_does_not_read_back_as_its_row_is_refused_and_kept`,
`test_filing_writes_each_spec_through_the_formats_single_writer`). Once F1's
amendment of LLR-136 lands, add IF-078 and IF-092 to its `constrains`
(a link only) if its text states: the plan filing writes through the single
writer; the spec's directory is the one its status names, an unknown status
refused rather than filed elsewhere; every write read back and rebuilt
against its row, refused rather than answering with its path when a cell
differs; the rows keyed by the format's column schema. IF-092's authoring
tags cell is LLR-360's statement (TC-399 names IF-092 for it); its
semicolon-joined spelling is form.

**Why IF-141 is left.** LLR-183 (F4's list; F4's output does not amend it)
states it: "trace.effective_hats derives a design row's effective set as its
own refs unioned with its SR parents', so the LLR cell holds only what its
own decomposition raised and a dangling parent contributes nothing rather
than raising", driven by TC-178's
`tests/test_trace_hats.py::test_effective_hats_unions_the_parents`,
`::test_a_parent_re_ruling_moves_the_child_with_no_child_cell_edited`,
`::test_a_dangling_parent_contributes_nothing_rather_than_raising`. Linking
it needs LLR-183's rule-1 scrub (`spine_carrier`, `hat_refs`, `C-###`,
`trace.load_hat_names`, `hats.py`, `trace.hat_findings`,
`trace.effective_hats`, `check_trajectory`) and two parts its text omits:
the answer is sorted, and a child design row's parents are read up its
parent chain (the code's up-map argument, WI-1027). LLR-199 states only "the
perspectives in effect on those members", the view's use of the answer;
restating the derivation there would give it a second home (answer 2).

**F3, the trajectory check, plan coverage, the architecture map and the code inventory**

**The work-item check and the state view that renders through its loaders**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-009 | exit-code | LLR-034 | amended `detail` | the checks it names and the vacuity rules: TC-037 `tests/test_trajectory.py` tests by name (duplicate id tagged); the process configuration's dial: `test_opt_out_silences_even_a_broken_registry` (extended); exit 1 / 0 with warnings / 2: `test_cycle_fails`, `test_valid_graph_passes`, `test_soft_only_cycle_warns_but_passes` (tagged), `test_a_command_line_the_check_does_not_accept_exits_2` (new); the stray retired registry file: `tests/test_wi_folder_loaders.py::test_the_validator_fails_the_run_on_a_stray_csv` (tag owed, see section 6) |
| IF-056, IF-082, IF-083, IF-084 | call, call, call, call | LLR-035 (unassigned) | amended `detail` | the view, its status block and its contents: TC-038 `tests/test_gen_trajectory.py::test_generates_self_contained_dashboard`, `tests/test_traj_graph.py::test_dag_layers_by_dependency_rank`, `tests/test_traj_status.py::test_status_splices_derived_facts` (tagged); the loaders: `test_load_script_resolves_sibling_import_in_process` (tagged); off, vacuous, refusal: `test_opt_out_silences` (tagged), `test_placeholder_only_renders_nothing` (tagged, extended), `tests/test_traj_views.py::test_cycle_refuses_to_render` (tagged, extended); the scan profile and the top view: `test_how_sw_view_renders_from_the_module_map`, `test_how_sw_collapses_above_component_threshold` (both tagged); the interface rows: `tests/test_traj_status.py::test_the_status_block_counts_the_interface_rows_the_check_reads` (new) |
| IF-177 | call | LLR-160 | amended `detail` | the three signals, open rows, once per pair per signal, sorted, warn-only: TC-155 `tests/test_loop_order.py` (file level); the overlaps as data: `test_the_overlaps_are_given_to_a_caller_as_sorted_pairs_of_ids_and_finding` (new) |

**Plan coverage**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-060, IF-152, IF-153 | exit-code, cli, file | LLR-069 | amended `detail` | every recorded clause: TC-069's named tests; the run's shapes, an absent input, a malformed run's missing report: `tests/test_plan_coverage_shapes.py::test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report` (moved there in round 1) (new); exit 0 and the OK line: `test_two_plans_pass_with_coverage_diff` (tagged, extended); the report file: `test_out_writes_the_report_file`, `test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` (tagged); FAIL lines naming the plan: `test_a_dual_gap_fails_naming_only_its_plan` (tagged); malformed goal and plan, references at the root: `test_goal_without_clauses_is_a_malformed_input`, `test_plan_without_table_is_a_malformed_input`, `test_unknown_clause_and_sr_refs_fail`, `test_absent_registries_degrade_to_notes_not_findings` (tagged) |

**The architecture map, its inventory and the readers of it**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-010, IF-150, IF-025 | cli, exit-code, file | LLR-023 (unassigned) | amended `detail` | TC-023 `tests/test_gen_arch_map.py` (file level): the splice, the check mode, files mode, the report modes and their worst code; the refusals and the check mode writing nothing: `test_the_map_targets_are_refused_unless_present_and_marked` (new); the inventory's empty and undecodable modules: `test_an_empty_module_is_left_out_and_an_undecodable_one_fails_only_the_map` (new); the parse mode: `tests/test_registry_checks.py::test_strict_parse_cli_fails_only_with_flag` (tagged) |
| IF-028 | call | LLR-038 (unassigned; slice 2's row) | amended `detail`; routed link beside IF-008, IF-072 | TC-041 `tests/test_check_doc_refs.py` (file level); public top-level functions only and a broken module costing its own names: `test_the_inventory_holds_public_top_level_functions_and_a_broken_module_none` (new) |
| IF-131 | call | LLR-365 | link | the tag reader's answer: each live id to its node, each refusal naming file, line and shape (misplaced, malformed, unknown, unreadable): TC-404 to TC-409, TC-411 by name |
| IF-132 | call | LLR-078 (unassigned) | amended `detail` | the conditional views: TC-078's four tests; modules with a public function, files mode: `tests/test_traj_views.py::test_the_software_view_keeps_modules_with_a_public_function_and_files_mode_omits_it` (new) |
| IF-199 | call | LLR-257 | amended `detail` (one sentence); routed link beside IF-198 | the landing read with the one back-link grammar, under the source root, in the scan's file types: TC-250 `tests/test_check_test_first.py` (file level), `test_first_implementation_commits_reads_each_id_at_its_earliest_line` (extended) |
| IF-310, IF-311 | call, call | LLR-367 (slice 3's row) | routed link beside IF-309; amended `detail` (one sentence, review round 1) | a test-declaration refusal and an unreadable or malformed registry refuse by name, the lane's own tree read: TC-416 `test_the_tag_readers_refusal_passes_through`, `test_each_unreadable_input_refuses_by_name`, `test_a_lane_closed_in_its_own_tree_reads_its_closed_copy`; each tag-reader finding passed through with its file, line and detail (round 1): `test_the_tag_readers_refusal_passes_through` (extended) |
| IF-316 | call | LLR-397 | amended `detail` (one token) | every clause unchanged: TC-458 by name |
| IF-026 | file | LLR-016 (unassigned; slice 2's row) | amended `detail`; routed link beside IF-006 | public functions and public classes' methods, after an optional docstring, the five stub shapes, abstract and overload skipped, warn-first and strict: TC-016 `tests/test_check_stubs.py` (file level), `test_stub_kind_recognizes_every_shape`, `test_find_stubs_scope_and_skips`, `test_stub_flagged_but_warn_first`, `test_strict_gates_when_stubs_present` |

Why LLR-035 for the four loader surfaces: IF-056, IF-082, IF-083 and IF-084 are
one contract (the dashboard generator and its split siblings take the
registry parse, the validity verdict, the spine readers, the scan profile, the
top-view join and bound and the interface loader from the work-item check)
declared once per importing module. No row stated it; LLR-035 is the state
view's own core row (SR-168, SR-070) and already named the status block, so
one sentence of inputs and the three outcomes they give the view states all
four. A focused new row would restate LLR-035's subject (answer 2). LLR-035
is placed at CMP-006 as well by the link (its cases place it where they do).

Why LLR-365 alone for IF-131: IF-131 is a bundle (the inventory scan for the
coverage, containment and cross-component rules, import resolution, the
contract grammar readers, the test-tag reader). TC-409 already names it for
LLR-365, whose clean text states the tag reader's answer whole. The other
parts are stated by rows not linked (section 6), as slice 3 did for
IF-175, IF-245 and IF-246.

Why LLR-397 for IF-316: TC-458 names IF-316 for it, and it states the
component-header half (the closed scope, the census's findings, vacuous with no
live component row, silenced by the components dial); the other halves are
stated by rows not linked (section 6).

**F7, the perspective derivation (and the acceptance model, carried)**

**The traceability check's perspective derivation, and the acceptance model**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-141 | call | LLR-183 (F4's list, unamended by F4) | amended `detail` | every recorded clause kept in contract terms (TC-178's named tests; the review-path clause by three tests tagged TC-178); added: the answer sorted, each name once, `tests/test_trace_hats.py::test_multiple_parents_all_contribute_and_duplicates_collapse` (tagged); a child design row's parents read up its chain when the tree's upward relation is given, `tests/test_requirement_tree.py::test_a_grandchilds_effective_perspectives_include_its_chains_requirements` (tagged); the cell's declaration and its traced class, two new tests |

**Why LLR-183 for IF-141.** IF-141 is the effective perspective set: a
design row's own names unioned with its requirement parents', sorted, a
child read up its parent chain when the requirement tree's up map is given,
derived on every read, a dangling parent contributing nothing. LLR-183 is
the one row stating the derivation (F2's paragraph); LLR-199 states only the
component view's use of the answer, and restating the derivation there would
give it a second home (answer 2). The two parts the recorded text left out
(sorted; the builder chain) are written in and driven.

**IF-075 stopped: LLR-484 would exceed SR-178.** IF-075 carries two calls.
The re-accept model selects a chain when a row in it owes a first acceptance
(a Drafted row or one with no status cell, chain-wide, whatever the
requirement's own status), when a row's accepted text drifted from its
recorded copy, or when a row's adjudicated link moved; compared against no
copy it falls back to the first-acceptance arm alone; and an empty model is
an answer the caller refuses on. LLR-484 (SR-178) states the link arm and
the three cell groups. SR-178 is "text that has moved away from its
acceptance record is reported", and its criterion says "a row below
acceptance has no claim to fall from and is not reported": the
first-acceptance arm, the no-copy fallback (the first-acceptance arm alone)
and the empty answer (no drift and no first acceptance owed) are not drift,
so writing them into LLR-484 would exceed its parent and read against its
criterion. Per the directive, stopped: LLR-484 is not amended.

What states the rest today, none linked: the no-status half of the
first-acceptance arm, LLR-272 (SR-157; it names code); the per-registry
stamps each model entry carries, LLR-273 as F6 amended it ("each entry of the
acceptance model carries the stamp of each spine registry's own copy, the
requirement registry's standing as the entry's baseline"); the operator
page's reading of the model and its "no second opinion", LLR-118 (SR-049,
constrains IF-074); the chain-wide release rule's reading of what a chain
owes, LLR-259. No row states the model's chain-wide Drafted arm, the no-copy
fallback or the empty answer as the model's own behaviour.

**LLR-271 for the assumption call: sound for that call, not as IF-075's only
row.** LLR-271's recorded text states the assumption model's rule ("The one
owing rule returns, for each row of a tier owing an act, its id, why, its
moved cells and the row: a Drafted row, a row with no status cell, and a row
claiming acceptance whose accepted cells moved ...; the assumption section
reads it as well, and its general form applies it to any ordered set of
tiers, the amendment brief's need, assumption and surrogate rows included")
and its readers ("the same owing assumption and surrogate rows as the
brief's assumption section, read from the one model that section renders").
It lacks each row's chain (LLR-240's, which F5 amended for IF-226), the
assumption-then-surrogate order beyond "any ordered set of tiers", and the
empty list as an answer. Linked alone it would count IF-075 as reached
through a constraining row while its main call, the re-accept model, has no
row (the IF-269 precedent gives each call its own row). So this pass's output
carries no LLR-271 link; the builder or coordinator decides (section 6, item 2).

**The builder's joins on D1's rows** (each a pass's proposal on another
pass's row, joined after that pass's amendment and checked against the
amended text; the passes' "Why ... is left" paragraphs above are answered
here)

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-054 | file | LLR-288 (F1's: the open-item half) and LLR-058 (F2's: the work-item half) | LLR-288 link on its F1 amendment; LLR-058 one sentence added by the builder (F1's proposal) | a cited pending or unknown item holds the row blocked: TC-301 `tests/test_open_item_readiness.py` (file level); a soft edge never blocks, and an absent, unknown or contradicted safety class reads unclassified, never on the frontier, the other items still schedulable: TC-058 (module tag on `tests/test_schedule.py`) `test_soft_edge_does_not_block`, `test_missing_and_unknown_safetyclass_fail_closed_only_for_that_wi`, `test_planmode_dual_contradicting_safetyclass_quarantines`, `test_ordinary_declaration_with_structural_spine_fails_closed` |
| IF-024 | file | LLR-035 (F3's) | one sentence added by the builder (F1's proposal, checked against the code) | the roadmap's ids and titles, each status reaching the page as itself, the hard-edge ranks and the dashed soft edge that never deepens a rank: TC-038 `tests/test_traj_graph.py::test_dag_layers_by_dependency_rank`, `tests/test_gen_trajectory.py::test_generates_self_contained_dashboard`, `tests/test_traj_views.py::test_wi272_deferred_and_blocked_are_never_rewritten_as_queued` (tagged TC-038 here) |
| IF-057 | file | LLR-069 (F3's) | link (F1's proposal) | an interface reference in a decomposition resolved against the registry, one matching no row a finding that exits 1, an absent registry a note rather than a finding: TC-069 `tests/test_plan_coverage.py::test_unresolvable_if_and_rationale_less_proposed_fail`, `::test_absent_registries_degrade_to_notes_not_findings` |
| IF-078, IF-092 | call, call | LLR-136 (F1's) | link (F2's proposal) | the plan filing and the bulk conversion through the one spec writer, the spec under the directory its status names and an unknown status refused naming its row, every write read back and refused, with no path returned, when it does not rebuild its row, the rows keyed by the converter's column list: TC-129 (module tag on `tests/test_wi_convert.py`) `test_a_written_spec_that_does_not_read_back_as_its_row_is_refused_and_kept`, `tests/test_plan_artifacts.py::test_filing_writes_each_spec_through_the_formats_single_writer` (section 4, F1's LLR-136); IF-092's authoring-tags cell is LLR-360's (TC-399 names IF-092 for it) |

#### D2

**F4, the spine carrier, its converter and the vocabulary**

**The carrier's read surface (the bundle and its constituents, the column map)**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-102 | call | LLR-166 | amended `detail`, `rationale` | the column map and table, the text readers (none, never empty, on TOML that does not parse), resolve, the stem and both carrier paths, the live loader, status cells: TC-160 `tests/test_spine_carrier.py` tests by name (14 tagged, six new, one extended), `tests/test_rule_sync.py::test_the_readers_are_the_exact_inverse_of_the_writer`; its two need-aware readers are LLR-277's (section 6, item 2) |
| IF-104 | call | LLR-166 | (the same row) | resolve asked first (none when absent), the loader's rows under today's column names whichever carrier is live, the refusal of a file that will not parse: `test_resolve_names_the_live_carrier_under_either_suffix_or_none`, `test_a_ref_list_is_an_ARRAY_so_prose_cannot_become_an_orphan`, `test_a_duplicate_id_is_a_PARSE_error_not_a_check` |
| IF-105 | call | LLR-166 | (the same row) | the loader's id sets, resolve over the need carriers when asked: `test_resolve_names_the_live_carrier_under_either_suffix_or_none` (a markdown needs file found only under the need carriers), `test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them` |
| IF-106 | call | LLR-166 | (the same row) | the loader, the folded needs from the repository root (examples dropped, id order), resolve and the stem: `test_the_folded_needs_are_the_core_four_in_id_order_without_examples_or_emphasis`, the resolve test |
| IF-107 | call | LLR-166 | (the same row) | the loader, the folded needs, an integer phase read as its cell text: the loader test (`Phase` `"5"`), the folded-needs test; the cell text rule itself LLR-382's (`tests/test_rule_sync.py::test_the_carrier_value_cell_has_one_home_and_reads_none_as_empty`) |
| IF-108 | call | LLR-166 | (the same row) | rows in file order under today's names, none when absent, a refusal when the file will not parse: the loader test, `test_an_absent_registry_is_still_an_empty_list`, the parse-error tests |
| IF-109 | call | LLR-166 | (the same row) | the loader over two tiers, one vocabulary: the loader test, `test_the_readers_are_the_exact_inverse_of_the_writer` |
| IF-110 | call | LLR-166 | (the same row) | the loader over five registries, resolve, the stem, both carrier sets, the table keyed on the id column: the loader and resolve tests, `test_every_tier_schema_key_is_one_the_carrier_can_map` |
| IF-111 | call | LLR-166 | (the same row) | the folded needs from the root (core four, examples dropped, emphasis stripped, id order), the loader: the folded-needs test |
| IF-112 | call | LLR-166 | (the same row) | the drafted predicate (any letter case, padding ignored; no status is not drafted), resolve over the need carriers as the presence test, the loader over the open-items registry: `test_draft_need_ids_reads_STATUS_and_nothing_else`, the resolve test, `test_an_open_items_registry_that_does_not_parse_is_absent_never_empty`; its refusing need-text reader is LLR-277's, and TC-272 names IF-112 for it (section 6, item 2) |
| IF-114 | call | LLR-166 | (the same row) | the loader over three tiers, read-only: the loader test, `test_the_reader_runs_no_git_reads_no_command_line_and_writes_nothing` |
| IF-118 | call | LLR-166 | (the same row) | resolve and the loader over the open-items registry: none only when absent, a refusal naming the file when it will not parse: `test_an_absent_registry_is_still_an_empty_list`, `test_an_open_items_registry_that_does_not_parse_is_absent_never_empty` (extended: the file named) |
| IF-119 | call | LLR-166 | (the same row) | resolve, the sequence text reader (file order, duplicates kept, none for TOML that does not parse): `test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse`, `test_the_live_loader_keeps_DUPLICATE_csv_ids_for_the_integrity_check`, `test_an_unquoted_dotted_id_is_refused_rather_than_read_as_a_table` |
| IF-120 | call | LLR-166 | (the same row) | resolve: none when absent, refused when both carriers exist: the resolve test, `test_BOTH_homes_at_once_is_refused_rather_than_resolved`, `test_both_carriers_at_once_is_refused_for_the_new_registries` |
| IF-122 | call | LLR-166 | (the same row) | the need tier through whichever carrier is live: none when absent, markdown or TOML, a refusal naming the file when TOML will not parse; resolve over the need carriers: `test_the_need_tier_reads_through_either_carrier_and_refuses_an_unreadable_one`, the resolve test |
| IF-133 | call | LLR-166 | (the same row) | the need tier reader, resolve, the stem, the folded need: the need-tier test, the resolve test, the folded-needs test (`folded` on one need) |
| IF-270 | call | LLR-166 | (the same row) | the column map names a column for every key a tier's schema declares, so a header built from those keys names every cell: `test_every_tier_schema_key_is_one_the_carrier_can_map`, `tests/test_gen_cases.py::test_csv_format_stays_available_for_the_legacy_carrier` (tagged TC-160) |

**The converter, the stage's rung table and the vocabulary migrator**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-103 | bytes | LLR-165, LLR-407, LLR-531 | LLR-165 amended `detail`, `rationale`; LLR-407 link; LLR-531 new, Drafted | one row per arm of the command, each stating one: the converting arm (LLR-165; TC-159, `tests/test_migrate_carrier.py`, module-tagged; one new test, one assertion added), the design rows' trace-cell arm (LLR-407; TC-484, `tests/test_llr_trace_cells.py` five tests), the interface-shape arm (LLR-531; TC-629, three `tests/test_migrate_carrier.py` tests tagged) |
| IF-325 | call | LLR-393 | amended `detail` (one sentence appended) | the rung table: TC-455 `tests/test_spine_rules.py::test_rung_tiers_covers_the_ladder_and_every_input_spine_stage_reads`, `::test_each_tier_in_work_holds_the_rung_rung_tiers_names`; the loader (added): `::test_the_loader_returns_every_tier_but_the_evidence_record_without_examples` (new, tagged TC-455) |
| IF-312 | call | LLR-369 | link | the report for the vocabulary check: TC-427 `tests/test_migrate_vocabulary.py::test_spellings_owed_names_what_check_names_less_the_records_copies`, `::test_a_record_copy_that_differs_from_live_is_owed_by_a_run_but_not_a_spelling`, `::test_check_vocab_reports_the_refusal`, `::test_check_vocab_reports_what_the_migrator_owes_until_it_has_run` |

**Why LLR-166 for the bundle and its fifteen constituents.** Every constituent
is one requestor's use of the carrier's read surface: the loader, resolve, the
stem and carrier paths, the text readers, the status reader, the need tier
reader, the fold and the drafted predicate. LLR-166 is the carrier's one
reader; its recorded text stated the parse-failure, dual-home and vocabulary
rules, and now states each answer a constituent crosses (D19: each constituent
is reached through its own link). Two answers of the surface stay where they
already have a home, LLR-277's need-text reader and tier carrier choice, and
LLR-382's cell text, which LLR-166 cites rather than restates (answer 2).

**Why LLR-393 for IF-325, not LLR-394.** IF-325 is the stage derivation's
side (owner CMP-006): the rung table and the derivation's loader. LLR-393
states the rung table already; one sentence states the loader. LLR-394 is the
Process tab panel's row, the requestor (CMP-009); TC-456 names IF-325 for it,
which is no repeat, since LLR-394 does not constrain IF-325.

**Why LLR-166 for IF-270, not LLR-024.** IF-270 is the carrier's column map
(owner CMP-006); the case generator (CMP-009) builds its legacy header from
it. LLR-024, the generator's expander, states nothing of the header; TC-024
names IF-270 for it, no repeat.

**Why a new row, LLR-531, for IF-103's interface-shape arm.** The command's
third arm rewrites an earlier-shape interface registry to the owner, far-side
and channel shape and reports every call it does not make. No row states it:
LLR-165 is the carrier conversion under SR-147, which this arm is not (it is
neither a carrier change nor cell for cell: it drops cells and replaces the
owner), and LLR-407 states the design rows' trace-cell arm alone. Its home is
beside LLR-407, under SR-036 (a re-sync migration preserving an adopter's
filled registry). Its tests existed, module-tagged TC-159, and are tagged
TC-629.

**F5, the assumption rules, the frame and term rule libraries, the credential classes and authority**

**The assumption tier's rule surface, the observation declaration, the
interface and perspective pointers, observations and the gate**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-190 | call | LLR-219, LLR-223 | amended `detail` (both) | the row rule in the frame class, each failure naming row and cell, the id spaces, vacuity with no crossing and the whole tier silent with it: TC-217 `tests/test_assumptions_registry.py` by name, `tests/test_assumption_rules.py::test_with_no_crossing_declared_the_whole_tier_is_vacuous` (tagged TC-217); the classification rule and the citing map: TC-220 `tests/test_assumption_rules.py` (file level) by name |
| IF-201 | call | LLR-223 | amended `detail` | the one citing derivation in row order, each requirement once, the example row contributing nothing, a requirement citing none appearing nowhere: TC-220 `test_an_assumptions_needs_are_derived_from_the_requirements_citing_it`, one new test |
| IF-200 | call | LLR-233 | amended `detail` | the one marker, the row-id input, every declaration failure and omission, the model, and the inside input's repository-relative path (added): TC-228 tests by name, TC-276 `test_a_registry_row_id_is_a_legal_declared_input`; two new tests |
| IF-208 | call | LLR-250, LLR-252 | amended `detail` (both) | the bridging rule over boundary interfaces, its classes and adoption vacuity: TC-244 `tests/test_trace_interfaces.py` by name; the obstacle-perspective rule against the roster the checker passes: TC-246 `tests/test_assumption_rules.py` by name, two checker tests tagged |
| IF-216 | call | LLR-238, LLR-243 | amended `detail` (LLR-238); link (LLR-243) | the falsification worklist, advisory, never writing the standing, left out under the gate: TC-233 by name; the accepted-risk reading the release gate reads: TC-238, TC-501 by name |
| IF-226 | call | LLR-240 | amended `detail` | the assumption's and the surrogate's chain, none for an undeclared id (added), the brief's placement, scope and freshness: TC-235 `tests/test_trace_briefs.py` by name; one new test |
| IF-231 | call | LLR-244, LLR-243 | link (both) | the architecture and boundary arms over the derived reach: TC-239, TC-466, TC-564 by name; the release gate: TC-238, TC-501 by name |

**The frame and term rule libraries, the credential classes and the dial**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-180 | call | LLR-213 | amended `detail` | the crossing-to-system map leaving out a crossing with no or an out-of-pair value (added), the mixed-system advisory, nothing written back: TC-213 `tests/test_frame_rules.py` by name |
| IF-252 | call | LLR-274 | amended `detail` | the scanned-cell table, the waiver, the tokenization, the suppression, the advisories, the console line or none (narrowed) and the report section: TC-273 `tests/test_absolute_terms.py` (file level) |
| IF-314 | call | LLR-205 | amended `detail`, `rationale` | the seven classes and their two patterns, either absent by decision, both readers derived from the table, no exhaustiveness: TC-201 `tests/test_kitlib_secret_classes.py` by name; one new test |
| IF-195, IF-196 | call, call | LLR-249 | amended `detail` | the dial read and the comparison (the below-ladder dial and the unrecognised ends written in), the rung maps beside it and re-exported, a commit's status moves, the history check warn-only: TC-243 `tests/test_loop_provenance.py` (file level) by name |

**Why these rows.** Each interface here is a bundle of pure rule calls, and
the rows already split the bundle one call per row (the assumption tier's six
rules over LLR-219, LLR-221, LLR-223, LLR-224, LLR-228, LLR-227 and LLR-214;
the frame rules over LLR-212, LLR-213, LLR-216, LLR-217, LLR-226). One row is
enough for reach (plan section 3), so each interface takes the row its naming
test case already verifies (tier 1), and a second row only where the form
carries a second call that row states whole and the row is small or already
touched: IF-190 gains LLR-223 beside LLR-219 (the classification and the
citing map ride IF-190's seam, and LLR-223 is touched for IF-201); IF-208
takes LLR-250 and LLR-252, one call each, IF-269's precedent in slice 3;
IF-216 takes LLR-238 (the worklist, IF-216's own call) and LLR-243 (the
accepted-risk reading, which IF-216 carries to the release gate); IF-231 takes
LLR-244 (its arms and the derived reach) and LLR-243 (its release rule). The
other calls stay stated by their own rows, not linked (section 6).

**Why LLR-249 for IF-196 rather than LLR-246.** TC-243 names IF-195 and IF-196
for LLR-249, which states the dial comparison (IF-195) and a commit's status
moves with the history check's held-status lines (IF-196's committed reader).
LLR-246 states the rest of IF-196 (the staged and pending moves, the held-rung
claim rule, the lane rider, the marked refusal) and IF-195's live dial read,
but it is 3,400 characters with 16 code names and about 40 tests; one row is
enough, and LLR-246's statements stay its own.

No new row: every call has a row stating it (answer 2).

**F6, the acceptance record, the snapshot and re-acceptance model, and observations**

**The observation record and its writer**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-214 | file | LLR-234 | amended `detail` | the one module importing no sibling script (new test); one file per record named by case and colon-free instant; six fields as text; the outcome pair; the empty judged digest; the canonical UTC form; a text a record only when whole; the name a file must carry, the stated reason, each record carrying its file name; no dot-named file read; no reader raising, an absent directory as no records; the latest by instant: TC-229 (`tests/test_observation_record.py`, module tag) by name |
| IF-315 | call | LLR-234 | amended `detail` (same row) | any text written as UTF-8 with LF ends to a dot-named temporary, one replace, a refused replace retried a bounded number of times then raised, the temporary removed whenever the write fails: TC-229 `test_the_write_retries_a_refused_replace_and_then_succeeds`, `test_the_write_raises_after_its_bounded_retries_and_leaves_no_readable_record` (assertion added), `test_the_write_takes_any_text_as_utf8_with_lf_line_ends` (new) |
| IF-215 | cli | LLR-235 | amended `detail` | the command's inputs; each refusal (undeclared or automated case, outcome, provenance, no lifetime, expiry beyond the lifetime or not canonical, an input outside the repository); the one refusal line, nothing written, exit 1 (assertions added); the default expiry; the digest (empty for none, the declared-order fold, a directory's files, a registry row of any tier by its cells, a fixed token for a missing row, links and outside paths never read); the atomic write and exit 0; the registry never written; the scaffold; no stage or release input: TC-230 (`tests/test_observation_writer.py`, module tag) by name; five `tests/test_rejudge.py` digest tests tagged TC-230 |

**The accepted risk's anchor and the act ledger**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-217 | call | LLR-239 | amended `detail` (two cell names in words; the no-git reading added) | the anchor, the unanchored reason, the reading's comparison, the failing record by ancestry, no clock, shallow history and no git read unproven with the reason, the three advisory wordings: TC-234 (`tests/test_accepted_risk.py`, module tag), TC-500 by name; one new test |
| IF-220 | file | LLR-534 (new, Drafted) and LLR-361 | new, Drafted; LLR-361 link | LLR-534: one numbered entry per copying act, its day, accepted and re-accepted ids, the optional verdict, a faulty ledger refused whole, the act refused before the record moves, the integrity report, no anchor through it: TC-633 (new) over ten existing tests tagged, one assertion added. LLR-361: the copied files and kept rows and their commit-bound and whole-ledger rules: TC-400 by name |

**The acceptance record and the snapshot command's write**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-123 | call | LLR-173, LLR-245 and LLR-271 | LLR-173 amended `detail` (one sentence); LLR-245 amended `detail`; LLR-271 link | the record's copies, seed, refusals, one reader, drift, stamp and unanchored findings (LLR-173: TC-167, `tests/test_baseline_snapshot.py` module tag); the act's scope, the returned paths, the accepts and re-accept options and their refusals, row by row, the kept rows, the stamp (LLR-245: TC-240, same module); the one owing rule (LLR-271: TC-269, TC-448) |
| IF-124 | call | LLR-173 | amended (same row) | the absent record read as no record, the copy's last writing commit advisory and empty off a checkout, per registry, a row's acting reviewer: TC-167 by name and file level |
| IF-125 | call | LLR-173 | amended (same row) | drift on the accepted half only through LLR-158's basis, the unanchored rule for a claiming row the copy lacks, no record as no rows, no generated view writing the record (new test): TC-167, TC-153's `tests/test_baseline_drift.py` tests |
| IF-126 | call | LLR-273 and LLR-271 | LLR-273 amended `detail` (scrub); LLR-271 link | the stamp read and its five readers (LLR-273: TC-271 by name; the census clause by a new test, the model's baseline by an added assertion); the needs read, the one owing rule's rows (LLR-271: TC-269, TC-448 by name) |

**The comparison basis and the judged-text identity**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-091 | call | LLR-158 | amended `detail` (scrub, one clause narrowed, one added) and `rationale` (one command name) | the two-tree walk, its four readers, the trees as a parameter, the exemption-equals-report rule, the two declared sets and their pin, the need tier, the unscoped lane, the off-git degrade (added): TC-153 (13 existing tests tagged, one new), TC-331 by name |
| IF-129 | call | LLR-158 and LLR-359 | LLR-158 (same row); LLR-359 amended `detail` (one phrase) | the comparison basis: id and status excluded, the split by the one classifier, the before and after pairs (LLR-158: TC-153's `tests/test_baseline_drift.py`, `tests/test_acceptance_record.py`); the digest's identity and its written form, sha256: and 16 lowercase hex characters (LLR-359: TC-461 `test_the_text_digest_takes_its_width_from_the_done_when_digest`, TC-398 `tests/test_held_status.py::test_the_digest_has_the_done_when_shape`) |

**Not constrained here**

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|

**Why a new row for IF-220 rather than an amended one** (answer 2). The act
ledger's base entry (the number, the day, the accepted and re-accepted ids, the
optional verdict, one entry per copying act) and its fail-closed reading are
stated by no row: LLR-361 states only the `copied` and `kept` fields its
WI added, LLR-239 reads the ledger without stating it, and LLR-173 and LLR-178
name it as the record of which act accepted a row. Amending LLR-361 would
change its title and scope; the new row states the base format beside it and
points at it for the two fields it holds ("the files it copied and the rows it
kept are LLR-361's"), so each field has one home. Its parent is SR-140, whose
criterion makes a row's acting reviewer "the author of the latest commit whose
acceptance act names that row as accepted or re-accepted", which the entry's
two id lists are.

**Why three rows for IF-123.** It is a bundle of eleven calls: the record's
read side and seed rule are LLR-173's, the act's write (scope, options, row by
row, kept rows, stamp) LLR-245's, and the owing rule (one of its calls) LLR-271's.
Each states its own part; none restates another's (the IF-269 precedent in slice
3). IF-124 and IF-125 are its read-side constituents and need LLR-173 alone;
IF-126's two calls are LLR-273's stamp read and LLR-271's needs read.

**Why LLR-158 for IF-091 rather than LLR-278 or LLR-364.** IF-091's contract
opens with the staged amendment set and the same walk answering the
acceptance-act questions, which is LLR-158's statement whole; its merge call's
first two arms (each act backed by a recorded verdict over its own rows, a
record written with no act) are LLR-158's too. The merge call's scope arm
(re-acceptances outside the claimed amendment rows refused, read from the act
ledger entries the delta added) is LLR-278's, and the record reads at a
revision the landing rules take are stated through the rules that use them
(LLR-364's settled filter, LLR-358's parent-first judgement): stated
elsewhere, not linked, as slice 3 left IF-175's other halves to the rows that
state them.

**The builder's joins on D2's rows** (as for D1: each proposal joined after
the owning pass's amendment and checked against the amended text; IF-308 and
IF-075 are the builder's own calls, section 6, items 2 and 3)

| Interface | Channel | Constraining row | Change | Clause-to-test |
|---|---|---|---|---|
| IF-021 | file | LLR-166 (F4's) | link (F1's proposal), with one sentence added by the builder | the id-keyed form read through the carrier: each row its own table keyed by its id, so an id written twice does not parse and the read is refused naming the file (added): TC-160 `tests/test_spine_carrier.py::test_a_duplicate_id_is_a_PARSE_error_not_a_check`; rows under the registries' own column names, an absent key staying absent, the example rows left out on request: TC-160's tests (section 4, F4's LLR-166) |
| IF-161 | file | LLR-166 (F4's) | link (F1's proposal) | the test-case registry read the same way, the legacy carrier resolved when no TOML file exists and both refused rather than picked: TC-160 `tests/test_spine_carrier.py::test_resolve_names_the_live_carrier_under_either_suffix_or_none`, `::test_BOTH_homes_at_once_is_refused_rather_than_resolved`, the duplicate-id test |
| IF-178 | call | LLR-166 (F4's) | link (F3's proposal) | resolve's none when neither carrier exists and its refusal when both do: the same two TC-160 tests; the consumer side `tests/test_consolidate.py::test_the_spine_digest_hashes_whichever_carrier_is_live` (TC-208, which names IF-178 for LLR-210) |
| IF-051 | file | LLR-393 (F4's) | link (F1's proposal) | the derivation's one loader returning what each tier holds with every example row left out and whether the boundary frame's registry and the component registry exist, and the rung table giving each rung the tiers whose in-work rows hold it: TC-455 `tests/test_spine_rules.py::test_the_loader_returns_every_tier_but_the_evidence_record_without_examples`, `::test_each_tier_in_work_holds_the_rung_rung_tiers_names`, `::test_rung_tiers_covers_the_ladder_and_every_input_spine_stage_reads` |
| IF-308 | call | LLR-358 | link | the staged and lane-commit judgements over every parent, the `the index:` and `commit <sha10>:` prefixes, a listing or a current-side registry that cannot be read refused, a comparison side that cannot be read counting every status as moved, an absent registry as no rows, no refusal for a first commit, an untouched carrier or an unmoved status: TC-397's tests by name (`tests/test_parent_first.py`, `tests/test_parent_first_git.py`) |
| IF-075 | call | none: carried (section 6, item 2) | LLR-484 cannot state the re-accept model within SR-178 (F7) | reached through its naming case TC-161 |

### 3.3 By channel, and the tip's lines

The warn-first companion line at the tip, slices 1 to 4 together (every pair
is "without"; slice 4's own pairs in brackets, an interface counted once for
each row constraining it):

| Channel | Constrained pairs | With both companion cells | Without |
|---|---:|---:|---:|
| bytes | 6 (3) | 0 | 6 |
| call | 110 (71) | 0 | 110 |
| cli | 22 (5) | 0 | 22 |
| env | 3 (0) | 0 | 3 |
| exit-code | 39 (7) | 0 | 39 |
| file | 56 (26) | 0 | 56 |
| git | 2 (0) | 0 | 2 |
| stdout | 12 (1) | 0 | 12 |

No companion cells (answer 4): the counts are the evidence for the later
strictness call. The line reads `137 design row(s) constrain an interface
without both a Dimensions and an OutOfDomain cell` (85 at the base: this
slice adds 52 rows that constrained nothing before, 49 accepted and three
new; the other ten already constrained an interface).

The tip's lines: `placement: 176 design row(s) placed, 199 unplaced`;
`interface coverage: 239 interface(s): 232 through a constraining design row,
0 through a constraining requirement, 6 through a naming test case, 0 by
observation alone, 1 unreached`; five repeated names reported (section 6,
item 4). Against the base (135, 0, 51, 0, 53), the 97 interfaces this slice
links moved into the first count: 45 from the naming-case count, 52 from
unreached. Every CMP-006 interface is now reached, IF-075 through its naming
case alone; the one unreached interface is CMP-007's IF-144 (WI-1075's).
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="e9ba7941e" -->

## 4. The clause accounting (answer 1)

Per touched row, each clause of the recorded text and where it went, then the
clauses added to state the behaviour across the interface, then the rule-3
check against its parent. A test named bare sits in the row's own test case's
module; "file level" is the test case's module-level `Implements` tag (answer
3). "Verbatim" means the clause's words are unchanged; "kept" means kept in
contract terms with its code names removed. For a link-only row, the words
that state the behaviour across the interface and the tests that drive them.
For a new row, each clause and its test. By pass, in the two halves; each
half ends with the builder's joins on its rows.

### D1

#### F1, the registry and document formats

A test named bare sits in the row's own test case's module; "file level" is
that module's `Implements` tag.

**LLR-288** (SR-148; TC-301, `tests/test_open_item_readiness.py`, file level).
Title and rationale unchanged (clean).
1. "Attach to each work row the id and title of every open item its needs cite": verbatim; `test_a_cited_pending_item_blocks_and_its_ruling_releases_the_row`, `test_multiple_gates_all_have_to_be_ruled`.
2. "The shared readiness predicate, which mutex candidacy also reads, is unmet while a cited item is pending or absent from the open-items registry": verbatim; `test_a_cited_pending_item_blocks_and_its_ruling_releases_the_row` (no mutex stolen), `test_a_missing_open_item_stays_unsatisfied_under_the_dangling_edge_error`, `test_no_registry_leaves_every_open_item_edge_unmet`, `test_an_example_open_item_is_never_a_real_one`.
3. "such a row reads blocked, with one reason code per holding item naming it pending or unknown": verbatim; the same tests (`blocked:open-item-pending:OI-98`, `blocked:open-item-unknown:OI-404`).
4. "followed by the row's work-item waiting reasons when those edges are unmet too": verbatim; `test_no_waiting_state_is_left_for_an_open_item_edge`.
5. "and its record lists exactly the holding items with their titles": verbatim; `test_multiple_gates_all_have_to_be_ruled`.
6. "Ruling the holding items releases the row with no edit to it": verbatim; `test_a_cited_pending_item_blocks_and_its_ruling_releases_the_row` (the spec's bytes unchanged).
- Added (IF-265): "the titles read from the open-items registry through the shared registry carrier in either of its forms, the TOML file or the legacy CSV: an absent registry supplies no title, and one that does not parse is refused, naming the file, rather than read as holding no item": `test_the_held_rows_titles_come_through_the_carrier_and_a_broken_registry_refuses` (new: no registry gives an empty title; a legacy CSV registry supplies its title; a TOML file that does not parse raises the carrier's refusal naming `open-items.toml` and "does not parse"). Read in the code: the scheduler's whole read loads the open-items rows through the shared carrier's live loader, which returns no rows for an absent file and refuses a file that exists and does not parse.
- Links: IF-054 (clauses 2 to 6 state its open-item edge), IF-073 (clauses 2, 3 and 6 state its status reading), IF-265 (the added sentence), beside slice 3's IF-264.
- Rule 3: SR-148 ("operator holds applied only from the" registries, an item whose inputs are missing failing closed); the added sentence is the refusal of an unreadable hold registry, within it.

**LLR-299** (SR-148; TC-314 by name). Title unchanged (clean).
1. "Report as an error, whatever the gate and before the checker's no-work-items return, a pending open item that no queued or claimed work item cites in its needs": verbatim; `test_an_uncited_pending_item_is_an_error_even_with_no_work_items`, `test_an_item_only_a_claimed_row_cites_is_no_error`.
2. "read from the one queue projection, open_item_queue, that also feeds the operator surface and the status snapshot": kept, the projection's name dropped; `tests/test_open_item_queue.py::test_an_uncited_pending_item_is_a_notice_not_a_card`, `::test_the_status_snapshot_lists_the_same_projection`, `::test_a_claimed_citer_counts_beside_a_queued_one`.
3. "a citer that is neither queued nor claimed does not count": verbatim; `test_a_draft_or_deferred_citer_still_reads_uncited`.
4. "For each open work row whose SpecRef names the open-items registry under either carrier's spelling, report the row when the SpecRef carries an #OI anchor naming an item its needs do not cite": kept ("spec reference", "an open-item anchor"); `test_a_registry_specref_must_name_an_item_the_row_cites`, `test_the_csv_carriers_registry_specref_is_judged_too`.
5. "and when none of the items it cites is pending or absent from the registry, a row citing none included": verbatim; `test_a_ruled_items_row_may_not_keep_the_registry_as_its_specref`, `test_specref_integrity_judges_every_open_row`, `test_a_cited_item_missing_from_the_registry_is_not_ruled`, `test_a_registry_specref_on_a_row_citing_no_item_is_reported`.
6. "Backlog staleness clocks such a SpecRef per item, each item the row cites and the item its anchor names, never by the registry file, so filing another item stales no row": kept ("spec reference"); `tests/test_ruling_sync.py::test_a_registry_specref_is_clocked_per_cited_item`.
- Rationale: "a registry SpecRef" reads "a registry spec reference"; every other word verbatim.
- Link: IF-073 (clause 1 states its data cell's second part).
- Nothing added; rule 3: SR-148 unchanged in reach.

**LLR-388** (SR-166, and SR-157 added; TC-443, `tests/test_policy_one_home.py` file level and by name, and the tests tagged below). Review round 1 moved clause 8 to its one home, LLR-136 (section 7, finding 6). Title and rationale unchanged (clean).
1. "parse_spec_row in kitlib/registry.py reads one spec file into its registry row": kept ("The one spec parse reads one spec file into its work-item row"); `test_the_converter_parses_a_spec_through_the_one_parser`.
2. "It refuses, naming the file, an id the filename does not carry": kept ("an id that ... is not the one the file name carries"); file level (its parametrized case), `tests/test_wi_folder_loaders.py::test_the_validator_reports_a_malformed_spec_and_names_the_file` (`id-filename-mismatch`, tagged).
3. "an adjudicates value adjudicates_tokens refuses": kept ("an adjudicates value its token reader refuses"); file level (the two adjudicates cases).
4. "and a value that is not text where a cell is owed": verbatim; `test_a_spec_with_a_non_string_title_is_reported_and_skipped`.
5. "scalar_cell takes a scalar as text, a priority also as an integer, and a supersedes list as elements joined on ;": kept ("a scalar is taken as text, ... joined on a semicolon"); `test_the_schedule_keys_keep_their_list_and_integer_spellings`.
6. "spec_list_element holds each element of a list key to text carrying no ;, so one element never reads downstream as two references": kept ("each element of a list key must be text carrying no semicolon"); `test_a_list_element_carrying_the_cell_join_is_refused`.
7. "read_spec_rows reports such a spec through its error sink and skips it": kept ("The registry's row reader ... reports a spec the parse refuses to the error sink its caller gives, if any, and skips it"; "if any" is what the code does: with no sink it skips silently); `test_a_spec_with_a_non_string_title_is_reported_and_skipped`, `tests/test_wi_folder_loaders.py::test_the_validator_reports_a_malformed_spec_and_names_the_file` and `::test_the_scheduler_and_coordinator_skip_a_malformed_spec_silently` (both tagged).
8. "wi_convert's parse_spec refuses a spec under active/ (a conversion runs only when no claim is in flight)": kept ("The converter's spec read refuses a spec under the claimed directory"); `tests/test_wi_convert.py::test_an_in_flight_claim_refuses_conversion_by_name` (tagged TC-443).
9. "then calls parse_spec_row and raises its refusal as a ConvertError naming the file as the caller knows it": kept ("as its own conversion error"); `test_the_converter_parses_a_spec_through_the_one_parser`.
10. "the converter holds no fence split, body parse, status lookup or scalar rule of its own": verbatim; the same test (it looks for the former helpers).
- Added (IF-023): "A work item is one spec file: TOML frontmatter between two fence lines, carrying the item's id and its other keys, then a body that is empty or one Deliverable section, with a handback note or a context block after it read past; a frontmatter that is not fenced or does not parse, or any other body, is refused naming the file": `test_the_validator_reports_a_malformed_spec_and_names_the_file` (`bad-toml`, `no-fence`, `unclosed-fence`, `body-is-not-deliverable`), `tests/test_wi_convert.py::test_the_checks_stage_cell_round_trips_and_a_context_body_is_read_past` (tagged; a handback assertion added).
- Added: "an id that is missing, is not text" (beside clause 2): `test_the_validator_reports_a_malformed_spec_and_names_the_file` (`no-id`, `non-string-id`).
- Added: "Its status is the first directory of the file's path under the work folder or its archive, one of the declared status directories, and a spec under any other directory is refused naming that directory": `test_the_directory_is_the_status` (seven cases, `active/<branch>` among them), `test_an_unknown_status_directory_is_refused_not_bucketed` (both tagged).
- Added: "The registry's row reader reads the work folder and its archive as one registry": `test_terminal_history_reads_from_its_archive_home` (tagged).
- Rule 3: SR-166 (one parse for the package's readers and converter) holds clauses 1 to 10; the added refusals report a malformed work-registry row naming the file, SR-157's "work-registry rule violation ... naming the at-fault row", so SR-157 joins the requirements cell (routed). Nothing exceeds either.

**LLR-136** (SR-129; TC-129, `tests/test_wi_convert.py` now module-tagged TC-129). Title and rationale unchanged (clean).
1. "Converts between the spec folder (the live docs/work/ home) and the retired CSV form (docs/requirements/work-items.csv) per the Phase 2a grammar (TOML +++ frontmatter, Deliverable in the body, status from the directory, order key only as a CSV-order migration artifact)": kept in contract terms ("the live work-item registry home", "the legacy work-item registry file", "per the spec grammar: TOML frontmatter between fence lines, ..."); the plan pointer "Phase 2a" dropped (a pointer, not an obligation); `test_status_becomes_the_directory_and_cancellation_stays_visible`, `test_a_markdown_deliverable_round_trips_exactly`, `test_row_order_survives_a_registry_that_is_not_id_sorted`, `test_the_toml_emitter_escapes_what_tomllib_must_read_back`.
2. "--verify round-trips CSV->specs->CSV in a temp dir, exits nonzero on any cell mismatch, and reports byte identity with a reason": kept ("Its verify mode round-trips the CSV to spec files and back to CSV in a temporary directory, ..., and reports byte identity, with a reason when the bytes differ": the reason prints only on a difference); `test_the_live_registry_round_trips_in_whichever_home_is_authoritative`, `test_a_byte_difference_is_reported_with_its_reason_not_asserted`; "exits nonzero on any cell mismatch" had no test: `test_verify_exits_1_on_a_cell_mismatch_and_writes_neither_home` (new).
3. "write_spec_file is the single spec writer (to_specs and plan_artifacts filing both go through it)": kept ("The spec writer is the format's single writer: the bulk conversion and the filing of planned work items both go through it"); no test drove either route: `test_the_bulk_conversion_writes_each_spec_through_the_single_writer` (new), `tests/test_plan_artifacts.py::test_filing_writes_each_spec_through_the_formats_single_writer` (new, tagged TC-129).
4. "Refuses unknown statuses by row, non-empty targets without --force, and any in-flight active/<branch>/ claim by name": kept ("an unknown status naming its row, a non-empty target unless forced, and any in-flight claim under the claimed directory by name"); `test_an_unknown_status_is_refused_by_name`, `test_to_specs_refuses_a_non_empty_work_dir_without_force`, `test_an_in_flight_claim_refuses_conversion_by_name`.
5. "(status is the FIRST path component, the loaders' rule; conversion is a drained-stop operation per §3.2 - the Phase 4 claim protocol made the state reachable)": kept ("status is the first path component, the loaders' rule; conversion is a drained-stop operation, since the claim protocol made that state reachable"; the section and phase pointers dropped); `test_an_in_flight_claim_refuses_conversion_by_name` (its "drained-stop" refusal).
6. "The folder walk is the READ side's, not a second one: read_specs takes its population from spec_paths (the kitlib.registry.spec_files re-export), so the write side and the read side agree on what a spec file IS - <status>/WI-*.md - and a tracked non-spec file under a status directory (a README) is residue to both rather than a broken row to one of them": kept ("the converter's spec read takes its population from the registry's spec-file listing, ... a work-item file under a status directory, ... (a readme)"); no test drove the residue: `test_a_readme_under_a_status_directory_is_residue_to_both_sides` (new); `test_a_spec_in_an_unknown_directory_is_refused`.
7. "The schema those rows are keyed by is COLUMNS, whose read-side twin kitlib.registry.WI_COLUMNS is pinned equal to it: a column in one table and not the other is written by the mint and invisible to every consumer": kept ("the converter's column list, whose read-side twin, the registry's work-item column list, ..., a column in one list"); `test_columns_are_pinned_to_the_shipped_registry_header`.
- Added (IF-079): "writing neither home": `test_verify_exits_1_on_a_cell_mismatch_and_writes_neither_home` (the source CSV byte-identical, nothing written beside it).
- Added (IF-159): "It writes one row as one spec file under the row's status directory, named for the row's id and a slug of its title, in UTF-8 with LF line endings on every platform": `test_status_becomes_the_directory_and_cancellation_stays_visible`, `test_the_bulk_conversion_writes_each_spec_through_the_single_writer` (`queued/WI-001-wi-001.md`, `complete/WI-002-wi-002.md`), `test_emitted_specs_are_lf_on_every_platform`; "then re-reads and re-parses the file before returning its path; a file that does not reconstruct its source row cell-exact, the order key included, is refused naming the file and each mismatching cell and is left where it was written, and no path is returned for it": `test_a_written_spec_that_does_not_read_back_as_its_row_is_refused_and_kept` (new).
- Rule 3: SR-129 ("without losing or altering any cell", a verification pass reporting cell-exact equality, an unknown status and an in-flight claim refused): the writer's re-read and the verify mode's exit are that guarantee per file and per run. Nothing beyond it.

**LLR-071** (SR-155; TC-071, `tests/test_plan_briefs.py`, file level). No title change needed (clean); no rationale.
1. "Builds planner/critic/arbiter briefs only from SR/IF registries": kept ("planner, critic and arbiter briefs only from the system-requirement and interface registries"); `test_build_surface_reads_only_the_two_registries`, `test_assembled_brief_has_registry_material_never_sentinel`, `test_planner_and_critic_embed_the_if_registry`.
2. "with strict template slots": verbatim; `test_assemble_fills_every_placeholder`, `test_slot_value_containing_brace_pair_is_passed_through`.
3. "and override/fallback loading": kept ("loading an operator's override template or, without one, the shipped template"); `test_prompt_map_override_wins_over_kit_template`, `test_load_template_rejects_unknown_hat`.
4. "Status, log and self-assessment data are excluded by construction": verbatim; `test_build_surface_reads_only_the_two_registries`, `test_cli_surface_prints_registry_material_not_sentinel`.
5. "an unknown or unfilled template slot is rejected": verbatim; `test_unfilled_placeholder_raises_and_names_it`, `test_unknown_slot_key_raises_and_names_it`.
- Added (IF-059): "The system-requirement surface gives each real row's id, title and requirement text, and the interface surface gives each real row's id, owner, requestors, consumers, channel and data and no other cell; example rows contribute nothing": `test_build_surface_reads_only_the_two_registries` (id, title, requirement; both example rows dropped), `test_if_surface_no_longer_hands_a_planner_the_retired_status_column` (the six cells pinned whole), `test_if_surface_carries_no_rationale_notes_or_component_cell`. The interface cells are not stated verbatim: a pipe in a cell is escaped and a newline flattened for the table (read in the code).
- Rule 3: SR-155's rounds run in fresh sessions on allowlisted input; the surface's cell list is that allowlist. Within it.

**LLR-039** (SR-070; TC-042, `tests/test_gen_okf.py`, module tag). Every recorded clause verbatim (WI-1071's restored text, linked in slice 1 to IF-012 and IF-149), its tests unchanged; one clause appended.
- Added (IF-033): "and a registry the repository does not carry contributes no file and no index entry for its tier, the run going on without it": `test_prune_removes_emptied_tier_directory` (extended: the interface registry deleted, the run exits 0, no interface directory, no interface entry in the root index, the requirement tier still exported).
- Rule 3: SR-070 ("omitting a view whose source registries the adopting repository does not carry rather than emitting an empty one") is the added clause, per tier.

**LLR-033** (SR-033; TC-033, `tests/test_check_perf.py::test_release_checklist_lists_perf_budgets`, and the four `tests/test_gen_release_checklist.py` tests now tagged TC-033). No title change (clean); no rationale.
1. "Emits the release checklist": kept ("Emits the release checklist from the registries"); every test below.
2. "including a performance-budgets section listing each warn-tier budget's id and allocation, read from the budgets registry": verbatim; `tests/test_check_perf.py::test_release_checklist_lists_perf_budgets`. (Read in the code: the section lists every real budget, its gate shown; "each warn-tier budget" is true of it and is left as recorded, SR-033's wording.)
- Added (IF-034): the needs with their acceptance intent: `test_needs_carry_their_acceptance_and_only_provided_interfaces_are_listed` (new); the requirements verified by Demonstration, Manual or Inspection: `test_phase_filter_drops_deferred_and_keeps_foundation` (Demonstration), `test_blank_automated_lands_on_the_human_checklist` (extended: Manual and Inspection listed, Test not); the release-tier cases and those not automated, blank counting as not automated: `test_blank_automated_lands_on_the_human_checklist` (extended: an automated release-tier case listed), `test_tc_citing_only_an_llr_follows_the_parent_sr_phase`; the interface rows an external party requests or consumes whose owner is not external: the new test (an internal seam left off); "Example rows are never items": `test_fresh_scaffold_example_rows_do_not_count`; "A registry the repository does not carry contributes no item: the needs, requirement and test-case sections each say they have none, and the interface and budget sections are left out": `test_absent_registries_still_produce_a_sane_checklist` (extended: the two sections absent).
- Rule 3: SR-033 ("emit the release-gate checklist, including the warn-tier performance budgets"); the sections are the checklist's content, nothing beyond it.

**LLR-014** (SR-006, SR-167; TC-014, `tests/test_check_perf.py`, module tag). Every clause of the tenth sitting's re-accepted text verbatim, its tests as slice 3 recorded them; one sentence added.
- Added (IF-031): "It reads the budget registry's rows past the registry's leading comment block, the example row being no budget and an absent registry holding none": `tests/test_csv_header.py::test_check_perf_reads_a_header_carrying_registry_end_to_end` (tagged TC-014: a registry opening with a comment block is read, its budget fails), `test_no_real_budgets_passes` (the example-only scaffold, and extended: the registry deleted, still one OK line saying there are no budgets, exit 0).
- Rule 3: SR-167's in-tier rows are what the reader yields; nothing beyond it.

#### F2, the traceability check, stage derivation, retirement and work-item conversion

A test named bare sits in the row's own test case's module; "file-level" is
the module's `Implements` tag (answer 3). "Verbatim" means the words are
unchanged; "kept" means kept in contract terms with code names removed.

**LLR-001** (SR-157; TC-001, `tests/test_trace.py`, module-tagged TC-001;
the three golden tests in `tests/test_trace_golden.py` tagged TC-001). Title
unchanged; no rationale.
1. "Loads the four registries, computes the orphan set (SR without LLR/TC, LLR/TC without a parent, SN without an SR)": kept, the tiers spelled out; `test_orphan_sr_fails_strict` (a requirement with no design row and no test case), `test_sr_with_no_sn_link_is_an_orphan` (a need with no requirement, a requirement linking no need); the rest file-level.
2. "and exits 1 under --strict": kept ("under the strict flag"); `test_orphan_sr_fails_strict`.
3. "A fully linked chain exits 0 under --strict": kept; `test_happy_chain_is_orphan_free`.
4. "and the orphan report names each at-fault id": verbatim; `test_orphan_sr_fails_strict` (the report names SR-002 twice), `test_strict_failure_prints_findings_to_console`.
- Added (IF-145): "Under the strict flag the run exits 1 when it holds any finding a declared rule fails the strict check on, an orphan among them, and 0 when it holds none": `test_orphan_sr_fails_strict` (1), `test_happy_chain_is_orphan_free` (0). Which classes the strict check fails on is each rule's own row's statement (SR-157's criterion: "each recorded at its declaration site, not restated here"), so the clause names the verdict, not the inventory; read in the code: the exit reads the orphan, status, integrity, placeholder, schema, budget, delegation, component, interface, frame, perspective, stand-alone and requirement-form findings.
- Added (IF-089): "The loading and the judging are also offered as two library calls: loading returns the registries' rows, an absent optional registry loading empty, and judging returns the findings from what was loaded, the orphans and the status findings among them, so a tree holding no registry has no finding": `test_the_engine_is_a_load_call_then_a_judging_call` (new).
- Added (IF-146): "Every run that judges the registries rewrites the report file whole: the row counts, the matrix ..., the orphan, integrity and advisory sections, the sections its flags or its rows call for, the status findings among them, the verification split, and the join ... rendered twice, as an indented outline and as a graph marking the orphan and the drafted rows": `test_every_checking_run_writes_the_report_anew` (new: an earlier line gone, the title and the matrix there), `test_report_has_text_outline_and_mermaid_graph`, `test_orphan_node_flagged_in_outline_and_graph`, and `tests/test_trace_golden.py::test_golden_clean_spine`, `::test_golden_offspine_rich_spine` (the drafted rows' graph class, the status, drafted and off-spine sections), `::test_golden_orphaned_spine` (each tagged TC-001: the whole report compared byte for byte).
- Added (IF-166): "Asked for its HTML view, the run also writes one self-contained page, its styles inline and with no script, holding the same join as a collapsible tree whose every node gives its row's id with its status, an orphan flag where it is an orphan and its title, the orphan and the drafted rows marked; a run that does not ask for the page leaves the last one as it was": `test_html_view_is_self_contained`, `test_the_html_view_labels_each_node_and_a_run_without_the_flag_leaves_it` (new).
- Added (IF-001): "On standard output the run prints its advisories as warning lines and, under a strict flag, the findings that flag fails on as lines naming their class, the orphan, integrity and status classes cut at ten lines each with one line counting the rest the report lists; its last line is one summary counting each tier's rows, the orphans and the integrity findings": `test_strict_failure_prints_findings_to_console`, `test_the_console_caps_each_failing_class_and_closes_on_the_summary` (new). Read in the code (answer 6): the cap is ten lines a gating class with a "... +N more <class> finding(s) in the report" line; the absolute-term advisories print as one summary, so the clause says "its advisories as warning lines", not "each advisory"; the requirement-form, stand-alone and acceptance-record findings print on every run.
- Rule 3: SR-157 asks every rule violation reported naming its row, the declared strict set gating and advisories never joining the exit code. The added clauses state where and how those findings are reported (the console, the report, the page) and the verdict; the library call is the same engine offered to the census and the assumption gate. A sitting may read the page and the report's two renderings of the join as beyond "report every violation"; both mark each orphan in place, which is that report.

**LLR-002** (SR-157; TC-002, `tests/test_registry_checks.py`, module-tagged TC-002 and TC-003). Title and rationale unchanged.
1. "Duplicate/malformed id detection per ID_PATTERNS": kept ("detects a duplicate or malformed id against the declared id patterns"); `test_duplicate_id_fails_strict`, `test_malformed_id_fails_strict`.
2. "a per-row column-count check over each CSV registry": kept ("checks each row of every comma-separated registry against its header's column count"); `test_short_row_fails_strict_integrity`, `test_unquoted_comma_fails_strict_integrity_with_loud_detail`, `test_structure_swept_across_all_registry_csvs`, `test_structure_ignores_blank_rows_and_quoted_newlines`.
3. "and SR/LLR citation coherence (triangle_findings)": kept as what the rule checks, read in the code ("for a test case citing both, that each design row it cites decomposes one of the system requirements it cites"); `test_incoherent_sr_llr_pair_fails_strict_integrity`, `test_coherent_sr_llr_pairs_pass`, `test_triangle_findings_unit_ignores_llr_only_and_analytic`, `test_triangle_findings_unit_multi_parent_and_empty_parent`.
4. "the always-valid --strict-integrity floor": kept ("each runs on the always-valid integrity floor"); `test_harness_runs_registry_integrity_at_g1`.
5. "The id vocabulary spans SR/LLR/TC/PB/REPO/MOD/PART/ASSET/CMP/IF (MOD the legacy compatibility id for current REPO rows)": kept, the prefixes as a list (id prefixes are registry vocabulary); file-level.
6. "a clean registry set exits 0": verbatim; `test_quoted_comma_control_passes`, `test_coherent_sr_llr_pairs_pass`.
7. "and orphans never affect the --strict-integrity verdict": kept ("its verdict"); `tests/test_trace.py::test_strict_integrity_ignores_orphans_but_fails_bad_ids` (tagged TC-002).
- Added (IF-042): "Asked for alone, the integrity floor exits 1 when the run holds any integrity finding and 0 when it holds none": `test_short_row_fails_strict_integrity`, `test_incoherent_sr_llr_pair_fails_strict_integrity` (1), `tests/test_trace.py::test_strict_integrity_ignores_orphans_but_fails_bad_ids` (0 with orphans, 1 with a malformed id). That 0-when-none also answers IF-042's "status findings never gate this flag".
- Rule 3: SR-157's integrity faults gating at every stage; within it.

**LLR-263** (SR-221; TC-258, TC-482). Every clause verbatim but one phrase: "The command-line arm that IF-233 states prints the listing" reads "The spine checker's command-line arm prints the listing" (a row names no interface id; slice 3's round-1 finding on LLR-306). The text already states IF-233 whole: sorted, distinct, one path per line; the design rows the back-link index names for the file and every case of any status verifying them; the evidence under the declared test root; resolution by path, trailing part or stem; the registries and stack profile of the docs directory pointed at, else the repository's, the back-links of the repository holding it; no check run; exits 0, 1, 2 naming the candidates. Driven by TC-258's `tests/test_evidence_join.py` tests by name and TC-482's.

**LLR-058** (SR-148; TC-058, module tag on `tests/test_schedule.py`; TC-253 by name). Slice 3's row as the tenth sitting re-accepted it; every clause verbatim (slice 3's accounting stands). One sentence added after the ready-set sentence:
- Added (IF-176): "Those states are the spine checker's one reading of that registry: each open-item row's status, trimmed and in lower case, the example row and a row whose id is not an open-item id left out; with no registry there is no state, so every open-item edge fails closed": `test_load_oi_status_resolves_a_real_open_items_registry` (a `Pending` status read as pending, the example row dropped), `test_an_open_items_state_is_its_trimmed_status_and_only_open_item_ids_count` (new: a padded status, a non-open-item id), `test_load_oi_status_answers_empty_where_the_repo_has_no_registry` (no state, the edge fails closed). Read in the code: the checker answers "no registry" apart from "no item" and the scheduler collapses the first to an empty map at its boundary, so what the readiness gate observes is stated.
- Rule 3: SR-148's derivation from tracked registries alone; within it.

**LLR-362** (SR-174; TC-401). Link only, the recorded text verbatim. It states IF-101's reservation and fold: "A reservation moves the carrier by compare-and-swap and appends one record per requested space, stating its inclusive range and work item", "Each range starts one above the larger of the carrier's mark and the integration branch's committed mark", "A refused reserve argument or lost compare-and-swap writes neither the carrier nor the receiving watermark", "The first reservation creates the carrier from the integration branch's committed watermark", "A fold yields each space's maximum mark, the union of reservation and correction records, and a basis computed from the receiving tree's live ids", "Every watermark writer preserves the records it receives" (the bump's carrying of the records). Driven by TC-401's `tests/test_id_carrier.py` (file-level) and its named `tests/test_id_carrier_git.py` tests (`test_first_reservation_seeds_the_carrier_from_trunk`, `test_a_lost_race_refuses_with_nothing_written`, `test_sequential_reservations_are_disjoint`, `test_stale_base_reservations_are_disjoint`, `test_fold_ids_on_a_conflicted_watermark`).

**LLR-363** (SR-174; TC-402). Link only, the recorded text verbatim. It states IF-101's landing check and fold lag: "A landing with no added carrier-space identity passes without a reservation ... an added identity outside such a record, an unreadable claim when identities were added, a missing carrier, or a landing-only record refuses before landing", the retired-identity refusals, "An identity is added when the lane's tip holds it and its merge base with the integration branch does not, and a hand landing also judges an identity its staged tree adds over the integration branch's tip", and "Each landing carries the fold of the carrier tip it read: the automated landing refreshes a lagging tip, and the hand landing folds its staged watermark and refuses while it still lags". Driven by TC-402's `tests/test_id_landing.py` tests by name, `test_landing_fold_lag_reads_a_commit_and_an_index_tree` among them.

**LLR-526** (new, Drafted, SR-174; TC-624, new). Review round 1 restated clauses 3 and 7 as the code has them (section 7, finding 4). Each clause and its test, all in `tests/test_id_watermark.py`, each tagged TC-624 (two beside TC-158):
1. "The id watermark records each id space's mark, the highest id ever allocated in it": `test_bump_raises_to_the_live_maximum` (the written mark read back).
2. "Reading it refuses a watermark that is absent ... rather than reading any space as holding no id": `test_an_absent_mark_file_is_an_ERROR_not_an_empty_set`, `test_the_mint_refuses_when_the_mark_is_missing`.
3. "or that holds a line other than a comment or a space and a whole number": `test_a_malformed_line_is_refused_rather_than_skipped`.
4. "A bump raises each space's mark to the highest id live in that space": `test_bump_raises_to_the_live_maximum`, `test_bump_ids_covers_all_four_spine_tiers_over_the_toml_carrier`.
5. "never lowering a mark": `test_bump_only_ever_raises`.
6. "keeps every correction and reservation record the watermark carries": `test_bump_watermark_preserves_a_recorded_correction`, `test_bump_ids_keeps_every_reservation_record`.
7. "and starts each space from zero only when it creates the watermark": `test_the_mint_does_not_reissue_a_deleted_id` (its fixture's first bump writes the work-item mark from the one live item; the mark stays after the item is deleted).
8. "a watermark it cannot read is refused and left as it was": `test_a_malformed_file_does_not_let_the_writer_discard_the_record`.
- TC-624's `method` and `expected` promise only what those ten tests assert (read in each). Rule 3: SR-174's "allocation counts from the recorded high-water mark", "an identity freed by deleting its record is not re-issued", "a mark rises only by allocation, by a ruled correction, or by a recorded reservation"; nothing beyond.

**LLR-186** (SR-139, now SR-049 beside it; TC-181 by name in `tests/test_derive_stage.py`). Title unchanged.
1. "The producer that turns registry rows into the docs/stage record": kept ("the stage record"); `test_write_then_check_roundtrips` (tagged TC-181).
2. "It loads the spine through spine_rules.load_spine and re-uses spine_rules's own rung predicates and fall-through rather than restating them": kept ("through the spine rules' own loader and re-uses their rung predicates"); `test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them`, `test_the_need_coverage_rung_stays_REPO_GLOBAL_across_phases`.
3. "groups the rows into phases by REFERENCE (an LLR belongs to the phase of the SR it decomposes, and a TC citing only its LLR resolves back through it)": kept, the tiers spelled out; `test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them`.
4. "derives each phase's stage twice: ... live ... and ... settled subset with every Drafted row removed, off-spine rows included": verbatim; `test_ONE_drafted_row_does_not_drop_the_effective_stage`, `test_a_draft_that_OPENS_A_NEW_PHASE_does_not_drop_it_either`.
5. "The headline effective stage is the min over the phases that have EARNED a rung ... then floored": verbatim; `test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them`, `test_a_fresh_scaffold_reads_a_DEFINED_non_raising_selection_value`.
6. "The file records the effective value, ... and the input fingerprint": verbatim; `test_write_then_check_roundtrips` (the written field block holds under the recompute).
7. "--check recomputes and compares the whole field block": kept ("the freshness check"); `test_check_detects_state_drift` (tagged TC-181), `test_the_check_py_STEP_fails_on_a_stale_cache`.
8. "and treats the comment-only scaffold placeholder as not-yet-derived rather than stale": verbatim; `test_a_freshly_scaffolded_repo_PASSES_on_the_placeholder`.
- Rationale: "kitlib" and "spine_rules" read "the shared helper package" and "the spine rules module"; every other word verbatim.
- Added (IF-165): "The freshness check exits 1, saying why on standard error, when the record is absent or the recompute no longer reproduces its field block, and 0 when it does or the file is that placeholder": `test_check_on_an_ABSENT_file_asks_for_the_first_generation` (1, "absent" on standard error; tagged TC-181), `test_check_detects_state_drift` (1, "STALE" on standard error), `test_write_then_check_roundtrips` (0), `test_a_freshly_scaffolded_repo_PASSES_on_the_placeholder` (0). "the write run, the run printing the record without writing it and the run printing the next phase each exit 0": `test_write_then_check_roundtrips` (the write), `test_print_answers_the_record_and_writes_nothing` (new), `test_next_phase_prints_max_plus_one` (tagged TC-181 beside its module's TC-142).
- Rule 3: the added exit clauses decompose SR-049's criterion ("the freshness check exits nonzero when a state change is not reflected in the cached derived value's basis") more than SR-139's, so SR-049 joins the requirements cell, a routed change (SR-049 is Accepted). The decrease rule's arm of IF-165 (warn and exit 0, 1 only under its strict flag) is LLR-209's statement, not restated; the next phase's printed value is LLR-148's.

**LLR-286** (SR-226; TC-299, TC-300 by name in `tests/test_retire.py`, `tests/test_retire_dashboard.py`). Title unchanged; rationale: "blobs" reads "stored contents" and "hash-object" "the content hash", every other word verbatim.
1. "retire(root, row_id, reason, successor, date) judges the whole retirement before writing anything": kept ("A retirement is judged whole before anything is written"); `test_each_refusal_writes_nothing` (every refusal leaves the registry byte-identical and no record).
2. "the id is SN, SR, LLR or TC with a nonzero number and is a live row of its tier's registry, in whichever carrier form the kit's registry reader resolves": verbatim; `test_each_refusal_writes_nothing` (not live, the example id, outside the spine), `test_legacy_registry_rows_are_live_and_only_a_spent_id_is_reported`.
3. "the reason is not blank": verbatim; `test_each_refusal_writes_nothing` (blank reason).
4. "the date is a real YYYY-MM-DD date, today when not given": verbatim; malformed-date case, `test_a_retirement_without_a_successor_records_none` (no date records a calendar date).
5. "the successor, when given, is another live spine id": verbatim; the successor-not-live and successor-is-itself cases.
6. "and RETIRED_DIR/<id>.md does not exist": kept ("the id has no record file in the retirement-record directory yet"); `test_an_id_already_recorded_is_refused`.
7. "drop_row(text, table, id) cuts the row's table from its header line to the next table header, leaving the comment lines directly above that header and one blank line between rows": kept ("The row is cut from its registry's text, its table from ..."); `test_retiring_a_live_row_removes_it_and_writes_its_record` (the comment above the next row stays with it).
8. "and refuses unless the result parses to the old document minus exactly that row": kept ("the cut is refused unless ..."); no test drove it, `test_a_cut_that_would_change_another_row_is_refused` added (a sub-table of the row, a header-shaped line inside a multi-line string).
9. "The record is then created exclusively and the registry rewritten, both as working-tree changes the caller commits together": verbatim; `test_retiring_a_live_row_removes_it_and_writes_its_record` (the two changes are the only ones and land in one commit), `test_an_id_already_recorded_is_refused`.
10. "fragment_text writes the id, date, successor (empty when none) and reason as a +++ TOML front matter": kept ("The record holds ..."); `test_retiring_a_live_row_removes_it_and_writes_its_record`, `test_a_retirement_without_a_successor_records_none`.
11. "parse_fragment reads it back through kitlib.registry.parse_spec_frontmatter and refuses a record whose keys are not exactly those four text cells, that has anything after the closing fence but the file's final newline, whitespace included, whose id is not its file name, whose date is not a real date by datetime.date.fromisoformat, whose reason is blank or whose successor is not a spine id": kept ("the record reader reads it back through the shared front-matter reader the work-item specs are read with", "whose date is not a real YYYY-MM-DD date": the reader matches the four-two-two digit form, then the calendar); `test_a_record_outside_the_declared_format_is_unreadable` (every case), `test_the_final_newline_alone_is_not_a_body`, `test_an_unreadable_record_is_reported`.
12. "seed_census writes CENSUS, before-the-record.toml under RETIRED_DIR, holding per tier the ids at or below the tier's watermark mark that are neither live nor recorded, as comma-separated numbers and ranges": kept ("The census seed writes the census file in the retirement-record directory ..."); `test_the_seed_declares_the_spent_ids_once`.
13. "never naming an id parse_exclusions reads from --exclude (ID or ID..N, comma-separated; a malformed or backwards entry refused)": kept ("its exclusion list names (an id, or an id with a run to a later number ...)"); `test_the_seed_never_declares_an_excluded_id`, `test_an_exclusion_run_excludes_every_id_in_it_and_nothing_else`, `test_a_malformed_exclusion_is_refused`.
14. "and refuses when the census exists unless replace is given, refusing replace too once the census has landed in the checkout's history": kept ("unless a replacement is asked for"); `test_the_seed_declares_the_spent_ids_once` (a second seed refused), `test_the_census_is_replaced_only_before_it_lands`.
15. "missing_findings(marks, live, recorded, census) is pure and returns one finding naming, capped at ten, every id at or below a spine tier's mark in none of the three sets": kept ("The missing-record rule is pure over the tiers' marks and the live, recorded and declared ids"); `test_the_missing_rule_is_pure_over_its_four_sets`, `test_a_spent_id_without_a_record_is_reported`.
16. "edited_findings(root) reads in one git log, with renames split into a removal and an addition, the commit and blob with which each file under RETIRED_DIR was added, the oldest addition winning, then the current blob of each such file in one git hash-object, and reports each file removed after it landed or whose blob differs, naming the file and the landing commit": kept ("The edit report reads in one history query ... the commit and content ... then the current content hash of each such file in one more call ... whose content differs"); `test_a_record_changed_after_it_landed_is_reported`, `test_an_uncommitted_record_is_not_an_edit`.
17. "a file whose addition is read at a commit shallow_boundary names (the commits listed in the clone's shallow file) is reported instead as append-only status unverifiable": kept ("at a shallow clone's boundary commit"); `test_a_shallow_clone_says_the_record_is_unverifiable`.
18. "with no history it reports nothing": verbatim; `test_off_git_the_edit_report_is_silent`.
19. "retirement_findings(root) returns the unreadable-record and unreadable-census findings, the missing findings and the edited findings, which trace.py prints as advisories and counts in no exit code": kept ("The retirement findings are ...", "which the traceability check prints"); `test_the_reports_never_change_the_exit_code`, `test_trace_prints_the_reports_as_advisories`, `test_an_unreadable_record_is_reported`.
20. "records(root) lists each readable record in tier then number order with its landing commit's short hash as the deleting commit, or unknown when the record has not landed or its landing commit has no parent": kept ("The record listing gives ..."); TC-300 `test_records_come_in_tier_then_number_order`, `test_a_landed_record_reads_its_landing_commit`, `test_an_uncommitted_record_reads_unknown`, `test_a_record_in_a_root_commit_reads_unknown`, `test_a_shallow_clone_reads_unknown`.
21. "main is the command, retire.py <ID> --reason [--successor] [--date] [--root] or --seed [--exclude] [--replace] [--root]": kept, the forms in words ("The command retires one named row, taking a reason and optionally a successor, a date and a root, or seeds the census, taking optionally an exclusion list, a replacement and a root"); the TC-299 tests drive each form.
22. "printing a line starting retire: REFUSED and exiting 1 on any refusal, --exclude or --replace without --seed included": kept, "on standard error" and "writes nothing" added (what the code does); `test_each_refusal_writes_nothing`; "--exclude or --replace without --seed" had no test, now driven by `test_the_command_answers_on_one_line_and_a_usage_error_exits_2`.
- Added (IF-258): "otherwise it prints one line starting retire: on standard output and exits 0; a command line it cannot parse is a usage error and exits 2", and the refusal's line alone on standard error: `test_the_command_answers_on_one_line_and_a_usage_error_exits_2` (new).
- Rule 3: SR-226's criterion (the refusals with nothing written, the record, the census, the two warn-only reports, the deleting commit read from history); the exit and line clauses state the command's outcomes; nothing beyond.

**LLR-199** (SR-070; TC-195 by name in `tests/test_gen_components.py`; slice 1's re-cut row as sitting A accepted it). Every recorded word kept; one clause appended to the first sentence.
- Added (IF-142): "and no example row of those registries enters it": `test_the_example_rows_never_enter_the_view` (new: an example component, requirement, design row, interface and test case leave the view byte-identical). The existing "With no real component row and no view on disk, the generator exits 0 and writes nothing" already states the probe that reads past the example row (`test_a_repo_with_no_real_component_is_VACUOUS`). Rule 3: SR-070's "derive each artifact it produces from the tracked registries alone"; within it.

#### F3, the trajectory check, plan coverage, the architecture map and the code inventory

A test named bare sits in the row's own test case's module; "file level" is
that module's `Implements` tag.

**LLR-034** (SR-157; TC-037, `tests/test_trajectory.py`).
1. "Loads the WI registry - the docs/work/ spec folder, the ONE home since the CSV home retired at concurrency-restructure Phase 5": kept ("the spec folder that is its one home since the comma-separated registry home retired"; the design-history pointer "concurrency-restructure Phase 5" dropped, not an obligation); `test_valid_graph_passes`.
2. "(a stray work-items.csv is itself an integrity finding, never a second home)": kept ("a stray registry file in that retired form"); `tests/test_wi_folder_loaders.py::test_the_validator_fails_the_run_on_a_stray_csv` (exit 1, the finding printed), `::test_a_stray_csv_is_an_integrity_error_from_the_validator`; neither tagged TC-037 (section 6).
3. "validates WI ids": kept, "a malformed or duplicated id being a finding" spelling out what the validation refuses; `test_malformed_id_fails`, `test_duplicate_id_fails` (tagged).
4. "predecessor resolution": verbatim; `test_unresolved_predecessor_fails`.
5. "and hard-edge acyclicity": verbatim; `test_cycle_fails`.
6. "respects the absent/placeholder/opt-out vacuity rules": verbatim; `test_absent_registry_is_vacuously_clean`, `test_placeholder_only_is_vacuously_clean`, `test_opt_out_silences_even_a_broken_registry`.
7. "Findings name the offending row": verbatim; `test_unresolved_predecessor_fails` (WI-099), `test_duplicate_id_fails` (WI-001), `test_cycle_fails`.
8. "the declared opt-out home is docs/process.toml [checks] trajectory_check = false": kept ("the process configuration's trajectory-check dial in its checks section, set to false"); no test drove the declared home through the check, `test_opt_out_silences_even_a_broken_registry` extended (the legacy file removed, the cycle fails, the dial set false, exit 0 and the off line).
9. "with the legacy one-word docs/trajectory-check still read while the declared migration window stays open": kept ("the legacy one-word opt-out file"); `test_opt_out_silences_even_a_broken_registry`.
- Added (IF-009): "The check exits 1 when it reports an error and 0 when it reports none, its warnings included; a command line it does not accept exits 2": 1, `test_cycle_fails`; 0, `test_valid_graph_passes`; 0 beside a warning, `test_soft_only_cycle_warns_but_passes` (tagged); 2, `test_a_command_line_the_check_does_not_accept_exits_2` (new). Read in the code: the 2 is the argument parser's; an unreadable or unparseable registry exits 1 with its refusal (`test_malformed_need_registry_refuses_the_trajectory_check`), so IF-009's "2 on usage or environment" over-states the environment half (section 6).
- Rule 3: SR-157 asks the declared failure set gated and advisory classes never in the exit code; the exit sentence is that, for this check. Which findings are errors is each rule's own row (LLR-075, LLR-077, LLR-097 and the rest); the row says only that a reported error exits 1.

**LLR-035** (SR-168, SR-070; TC-038, by name).
1. "Renders one self-contained root HTML file — the root PROJECT_STATE.html": kept ("the root project-state view", the file name scrubbed); `tests/test_gen_trajectory.py::test_generates_self_contained_dashboard`.
2. "its status block via --status": kept ("through its status mode the status page's generated block"); no TC-038 test drove it, `tests/test_traj_status.py::test_status_splices_derived_facts` tagged.
3. "with completeness tiles, the spine hierarchy, and the WI roadmap DAG": kept ("work-item roadmap graph"); `test_generates_self_contained_dashboard`, `tests/test_traj_graph.py::test_dag_layers_by_dependency_rank`.
- Added (IF-056, IF-082, IF-083, IF-084): "It takes its inputs from the work-item check's own loaders rather than reading them a second way: the check's opt-out, the registry's rows and the work items parsed from them, the check's graph validation, the spine registries and the source scan's declared profile, the software top view with its bound, and the interface rows": `test_load_script_resolves_sibling_import_in_process` (tagged: the generator's check module carries the validation), and the outcomes below.
- Added: "With the check opted out it renders nothing and says so": `test_opt_out_silences` (tagged). "with no work item it renders nothing and says the registry is vacuously clean": `test_placeholder_only_renders_nothing` (tagged; the line asserted, new). "when the check's loader or graph validation reports a finding it prints each on its own error line and exits 1, writing no view": `tests/test_traj_views.py::test_cycle_refuses_to_render` (tagged; the error line asserted and a malformed id case added). "the software view counts the top view the check's right-sizing rule counts": `test_how_sw_collapses_above_component_threshold` (tagged; "Top view: 4 item", the count the right-sizing rule reads from the same join), `test_how_sw_view_renders_from_the_module_map` (tagged; the declared source profile scanned). "the status block counts the interface rows the check reads, the example row left out": `tests/test_traj_status.py::test_the_status_block_counts_the_interface_rows_the_check_reads` (new).
- Read in the code: a duplicated id cannot be planted through the spec-folder fixture (one file per id), so the refusal is driven with a malformed id and a cycle and the row says "a finding" rather than naming the kinds.
- Rule 3: SR-070 asks a view omitted where its sources are absent and SR-168 one state view; the outcomes are those, and a refused registry renders no view rather than a wrong one. Within both.

**LLR-160** (SR-157; TC-155, `tests/test_loop_order.py`, file level).
1. "Three signals over OPEN rows only": kept ("open rows"); `test_a_CLOSED_row_never_conflicts`.
2. "Jaccard over title token sets at a deliberately high threshold": verbatim; `test_two_open_rows_with_near_identical_titles_are_named`, `test_unrelated_open_rows_are_silent`.
3. "shared `SR-Refs`": kept ("a requirement id both rows' SR-Refs cells name", the cell name as vocabulary, its ticks dropped); `test_two_open_rows_answering_one_SR_are_named`, `test_each_conflicting_pair_is_reported_once_per_signal_not_per_direction`.
4. "and a shared `SpecRef`, where two SpecRefs share a spec when their files match and either their anchors are equal or one of them has none (two different sections of one document are two specs; a whole-document reference covers every section)": kept ("a shared spec of record, where two spec references share a spec ..."); `test_different_anchors_in_one_file_are_different_specs`, `test_the_same_anchor_in_one_file_is_one_spec`, `test_an_anchorless_reference_pairs_with_an_anchored_one_in_its_file`.
5. "each reported once per pair per signal with both ids, in sorted order": verbatim; `test_each_conflicting_pair_is_reported_once_per_signal_not_per_direction`.
6. "Printed on the warn-only line beside backlog staleness; never appended to `errors`": kept ("never counted as an error"); `test_queue_conflicts_NEVER_join_the_exit_code`.
7. "A shared stopword alone is never a signal": verbatim; `test_a_shared_stopword_is_not_a_signal`.
8. "and the findings stay out of the exit code even under --strict": kept ("under the strict mode"); `test_queue_conflicts_NEVER_join_the_exit_code`.
- Added (IF-177): "The same overlaps are given to a caller as data, computed from the rows it passes: one entry per pair per signal holding the first id, the second id and the finding, the list in sorted order": `test_the_overlaps_are_given_to_a_caller_as_sorted_pairs_of_ids_and_finding` (new). The census's reading of them as cluster seeds is LLR-210's statement (not touched; TC-208 names IF-177 for it and keeps the name, LLR-210 not constraining it).
- Rule 3: SR-157's work-registry rule reporting; the data form is the same derivation's other grain. Within.

**LLR-069** (SR-155, SR-236; TC-069, by name in `tests/test_plan_coverage.py` and four other modules).
Every recorded sentence verbatim but one name: "through finding_clauses" reads "through the shared finding-clause step" (a function name). The recorded clauses and their tests are TC-069's named tests as they stand (its evidence lists them clause by clause; none changed). The markers F#, F1..Fn, DISMISS and SUCCESSOR are the input's and the verdict's own tokens and stay.
- Added (IF-152): "A run takes exactly one goal, for a dual run, or one item, for a single run, and one or more plan files; a findings input is accepted only beside an item": `tests/test_plan_coverage_shapes.py::test_the_argument_shapes_an_absent_input_and_a_malformed_runs_report` (moved there in round 1) (new: both, neither, findings beside a goal each exit 2). "references resolve in the repository root the run is given": `test_unknown_clause_and_sr_refs_fail` (tagged). "and a report file it is given receives the report as well as the console": `test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` (tagged; the file is the report and the console the report then the FAIL lines).
- Added (IF-060, IF-152): "Another argument shape, an input file that does not exist, a goal declaring no clauses and a plan holding no plan table are malformed input too": the new test (an absent plan, exit 2 naming it), `test_goal_without_clauses_is_a_malformed_input`, `test_plan_without_table_is_a_malformed_input` (both tagged).
- Added (IF-060): "The run prints its report, then a FAIL line naming the plan for each finding, or one OK line counting the plans and the clauses, and it exits 0 when it reports no finding": `test_a_dual_gap_fails_naming_only_its_plan` (tagged), `test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail`, `test_two_plans_pass_with_coverage_diff` (tagged; the OK line's counts now asserted).
- Added (IF-153): "The report file holds the printed report without the FAIL, OK and note lines, and is written by a run that reports findings or none, not by a malformed run": `test_dual_report_bytes_unchanged_and_unexplained_dual_gaps_fail` (findings run, report bytes without the FAIL lines), `test_out_writes_the_report_file` (clean run, tagged), the new test (an absent input and a tableless plan each leave no report file).
- Rule 3: SR-155's mechanical coverage comparison and SR-236's refusal while a finding is neither covered nor excluded; the argument, exit and report clauses state the step's surface the round reads. Within both.

**LLR-023** (SR-070; TC-023, `tests/test_gen_arch_map.py`, file level).
1. "Regenerates the symbol map inside the BEGIN/END marker block": kept ("inside its generated begin and end marker pair in each map target a run names"); `test_files_mode_end_to_end_and_staleness`, the new refusal test (a run regenerates the pair).
2. "and fails --check when the committed map has drifted": kept ("its check mode fails when a committed map has drifted"); `test_files_mode_end_to_end_and_staleness` (exit 1, STALE).
3. "--check passes when the committed map is current": kept; `test_files_mode_end_to_end_and_staleness`, the new refusal test.
4. "regeneration rewrites only the marker block, leaving surrounding text untouched": verbatim; `test_splice_replaces_between_markers`.
5. "The architecture-map target surface is ruled to retire; the obligation moves with the flows/dashboard rendering": verbatim (a statement of the ruling; the scaffolded target retired, and the row keeps saying so).
- Added (IF-010, IF-150): the check mode writes nothing and names each stale target: `test_the_map_targets_are_refused_unless_present_and_marked` (new; the stale target's bytes unchanged, "STALE in"). A run naming no map target, an absent target and an unmarked target refused with a message and a nonzero exit: the same new test.
- Added (IF-025): the map read from each module's own syntax tree under the named roots, the source directory by default: `test_files_mode_end_to_end_and_staleness` (no root named, the default scanned); summary, public symbols with signatures, contract ids: `test_map_harvests_summaries_and_implements`, `test_contracts_and_if_edges`; the diagram's internal imports: `test_dependency_diagram_renders_absolute_imports`, `test_the_dependency_diagram_draws_imports_only`; a module carrying none left out, an undecodable module failing the regeneration and dropped by the data read: `test_an_empty_module_is_left_out_and_an_undecodable_one_fails_only_the_map` (new).
- Added (IF-010): the files mode, one row per file from its leading comment: `test_files_mode_end_to_end_and_staleness`, `test_first_comment_summary_variants`. The parse mode: `tests/test_registry_checks.py::test_strict_parse_cli_fails_only_with_flag` (tagged; the check passes over a baked-in parse error and the parse mode exits 1 naming the module).
- Added (IF-010, IF-150): the two reference targets as report modes, spliced, honouring the check mode, an absent one vacuous at exit 0, every named mode run and the worst code taken: `test_cli_doc_splices_and_check_reds_on_drift`, `test_cli_doc_is_vacuous_when_the_target_is_absent`, `test_contracts_doc_splices_and_check_reds_on_drift`, `test_contracts_doc_is_vacuous_when_the_target_is_absent`, `test_both_doc_targets_are_processed_on_one_invocation`. The back-link coverage report's warn-then-strict exit is LLR-204's (`test_backlink_cli_is_warn_first_and_strict_only_on_demand`) and the mapping-purpose report's LLR-276's; the row names them by id rather than restating them (answer 2).
- Rule 3: SR-070's freshness contract and derivation from tracked sources; the refusals keep a run from passing over a target it never wrote, and the parse mode keeps the map from certifying a tree it could not read. A sitting may read the parse mode as beyond SR-070 (section 6).

**LLR-038** (SR-158; TC-041, `tests/test_check_doc_refs.py`, file level; slice 2's row, re-accepted by the ninth sitting). Every recorded clause verbatim (its slice-2 accounting stands); one clause extended in place: "a module's tail name mapping to its public symbols" reads "a module's tail name mapping to its public top-level functions, so a class name is not in it; a module that does not parse contributes no name, costing only the references into it while the rest of the scan still answers".
- Read in the code: the inventory keeps rows with a signature, which only public top-level functions carry; a class row has none. "Public symbols" therefore said more than the code does (narrowed, a MEANING change). A module that does not parse is recorded with no rows rather than ending the walk.
- Driven: `test_the_inventory_holds_public_top_level_functions_and_a_broken_module_none` (new; a class reference dangles, a reference into the broken module names it absent from the map, a function reference beside them resolves).
- Rule 3: SR-158's dangling symbol reference; within.

**LLR-078** (SR-070; TC-078, by name).
1. "Renders software/component and OKF views only when their source bundles exist; omits each otherwise": verbatim; `test_how_sw_view_renders_from_the_module_map`, `tests/test_traj_panels.py::test_knowledge_tab_renders_from_bundle`, `::test_knowledge_tab_omitted_and_byte_identical_without_bundle`.
2. "A source-less repo remains byte-stable": verbatim; `test_no_cmp_renders_flat_view_byte_identical`, `test_knowledge_tab_omitted_and_byte_identical_without_bundle`.
- Added (IF-132): "The software view's modules are those the source scan under the declared source root finds carrying at least one public function, a module holding only a class or only private functions left out; under the declared files mode, or with the source root absent, the scan gives it no module and the view is omitted": `test_the_software_view_keeps_modules_with_a_public_function_and_files_mode_omits_it` (new), `test_how_sw_view_renders_from_the_module_map` (no source root, omitted).
- Rule 3: SR-070's omission of a view whose sources are absent; within.

**LLR-257** (SR-217; TC-250 `tests/test_check_test_first.py` file level, TC-468 to TC-471, TC-565; constrains IF-198 since slice 2). Every word verbatim but one sentence: "A requirement's implementation lands at the earliest first-parent commit adding a back-link line naming it or one of its design rows, read with the one back-link grammar the reverse back-link scan defines" reads "... adding, under the declared source root and in a file type the reverse back-link scan reads, a back-link line naming it or one of its design rows, read with the one back-link grammar that scan defines".
- The recorded sentence's clauses kept: the earliest first-parent commit and a design row's line, `test_first_implementation_commits_reads_each_id_at_its_earliest_line`, `test_the_landing_is_the_earlier_of_a_requirement_line_and_a_design_row_line`; the one grammar, the same test (only declared lines count).
- Added (IF-199): under the declared source root, already driven by the same test (docs and tests lines excluded); in the scan's file types, no test drove it, the test extended (a text file under the source root lands nothing).
- Rule 3: SR-217's "adds code declaring it implements"; the source root and file types are what "code" is read as. Within.

**LLR-397** (SR-159; TC-458). One token: "a README.md excluded as documentation" reads "a Markdown readme excluded as documentation" (a file name scrubbed). Every other word verbatim; TC-458's tests unchanged. It already states IF-316's component-header half: the closed scope over the declared source root and the listed headers, each in-scope file's declaration read and the census's findings, vacuous with no live component row, silenced by the components dial. Rule 3: unchanged meaning.

**LLR-016** (SR-006; TC-016, `tests/test_check_stubs.py`, file level; slice 2's row, re-accepted by the ninth sitting).
1. "Walks the syntax tree, at the declared gate, for public functions": verbatim, "and the public methods of public classes" added; `test_find_stubs_scope_and_skips` (`Service.handle` reported, `_Internal.skipped` not).
2. "whose body is only a pass statement, only raises the not-implemented error, or is only an ellipsis": kept, "after an optional docstring" added and the list completed to what the code flags, "or only a return of nothing, or holds the docstring alone"; `test_stub_kind_recognizes_every_shape` (every shape, the docstring-then-stub case).
3. "Under its strict mode a detected stub fails the run with exit 1": verbatim; `test_strict_gates_when_stubs_present`.
4. "without it each stub prints a warning line and the run exits 0": verbatim; `test_stub_flagged_but_warn_first`.
5. "Clean source passes": verbatim; `test_substantive_only_passes`.
- Added: "abstract and overloaded declarations are skipped": `test_skips_private_and_abstract_and_overload`, `test_find_stubs_scope_and_skips`.
- Read in the code: the recorded list named three of the five shapes the detector flags and no method; the row now says what it flags (a MEANING change, narrowing nothing).
- Rule 3: SR-006's step; the detector's own surface, within.

**LLR-365** (SR-157; TC-404 to TC-409, TC-411). Link only, the recorded text verbatim: "Every live id in a valid declaration maps to its test node. Each refusal names the repository-relative file, line and shape", with the shapes misplaced, malformed, unknown and unreadable named clause by clause, states the tag reader IF-131 carries (its answer: each test case's node ids, and findings carrying file, line, shape and detail). Driven by TC-409's named tests (`tests/test_trajectory_arch.py::test_tag_findings_warn_plain_and_error_under_strict` and its siblings) and the `tests/test_gen_arch_map.py` reader tests TC-404 to TC-408 name.

**LLR-367** (SR-241; TC-413 to TC-420, TC-563; slice 3's row, re-accepted by the tenth sitting). Review round 1 added one sentence (section 7, finding 5); the build's link-only reading follows, the recorded text verbatim: "unreadable or malformed registries ... or a test-declaration refusal refuse by name" and "The derivation reads the lane's own tree" state IF-310 (the requestor refuses on any tag-reader finding) and IF-311 (the lane's tiers read through the carrier, an absent or unparseable carrier a refusal). Driven by TC-416 `tests/test_review_set.py::test_the_tag_readers_refusal_passes_through`, `::test_each_unreadable_input_refuses_by_name`, `::test_a_lane_closed_in_its_own_tree_reads_its_closed_copy`.

#### F7, the perspective derivation (and the acceptance model, carried)

**LLR-183** (SR-161; TC-178, its tests named one by one, mostly in
`tests/test_trace_hats.py`, whose module tag is TC-245). Title and rationale
unchanged (both clean: the title's Hat-Refs is the cell's name, used as
vocabulary). The recorded `detail`, clause by clause:

1. "The row-level provenance part of perspective review, sited on the row rather than beside it": verbatim; `test_an_undeclared_hat_name_is_a_finding` (the cell on the row is what is resolved), `test_the_cell_is_an_optional_list_of_names_on_both_row_tiers` (new).
2. "spine_carrier declares hat_refs (column Hat-Refs) as an OPTIONAL key on the SR and LLR tiers, a typed array of hat roster NAMES": kept ("The requirement and design-row tiers each declare Hat-Refs as an OPTIONAL cell, a list of hat roster NAMES"; the carrier module, the key's spelling and "typed array" scrubbed); no TC-178 test drove the declaration, `test_the_cell_is_an_optional_list_of_names_on_both_row_tiers` added (a requirement and a design row carrying the cell load through the carrier with it, a design row without it loads with the cell absent).
3. "the roster name is the id space": verbatim; `test_an_undeclared_hat_name_is_a_finding`, `test_a_declared_name_is_silent` (tagged).
4. "and the C-###-style clause numbering that appears in eight rationale cells is prose that resolves against nothing": narrowed to "a clause number written in rationale prose is prose that resolves against nothing". Read in the registries: no requirement or design-row rationale carries a C-### number today (0 of either tier, counted with tomllib), so the count "eight" is dropped as stale; the clause it qualified holds (no rule reads such a number; a value in the cell that is no declared name is a finding, `test_an_undeclared_hat_name_is_a_finding`). The notation's spelling is dropped as a code-shaped token. A MEANING change for the sitting (a stale count removed, nothing the code enforces).
5. "Absence is NOT RECORDED and never no-perspective-applied, which is why no rule anywhere requires the cell to be present": verbatim; `test_a_spine_that_uses_the_cell_nowhere_gets_NO_advisories`, `test_coverage_is_one_advisory_and_never_a_finding`, the new declaration test (the row without the cell draws no finding).
6. "trace.load_hat_names reads the roster's table keys only": narrowed to what the code does, "The traceability check reads from the roster only the names it declares, its hat table's keys, beside the speaks-for values LLR-251 states": since LLR-251 the reader also returns each hat's speaks-for value (the code builds that map in the same read); `test_a_well_formed_roster_yields_its_names` (tagged; names and an empty map), LLR-251's `test_the_roster_read_returns_each_speaks_for_beside_the_names` (TC-245). A MEANING change (one reader, two answers, the second LLR-251's).
7. "hats.py stays the sole validator of roster CONTENT, and this reader answers the one question that module answers for nobody else, is this name declared": kept ("the roster's own module"); `test_the_roster_path_matches_the_hats_module` (the two readers pinned to one file), `test_an_unparseable_roster_is_vacuous_not_loud` (this reader does not validate); the module's own content refusals, `tests/test_hats.py::test_a_malformed_roster_refuses_loudly` (TC-162's, cited).
8. "degrading to the empty set for an absent or unparseable file so the whole rule goes vacuous rather than reporting every row as dangling": verbatim, "or one whose hat table is not a table" added (what the code does); `test_an_absent_roster_file_reads_as_no_names`, `test_an_unparseable_roster_is_vacuous_not_loud`, `test_the_rule_is_vacuous_without_a_roster`, `test_a_roster_whose_hat_table_is_not_a_table_is_vacuous` (tagged).
9. "trace.hat_findings splits severity the way the boundary rule does: a name the roster does not declare is a finding in the --strict failure set under its own class label": kept ("Its rule splits severity ...", "the strict check's failure set"); `test_an_undeclared_hat_name_is_a_finding`, `test_the_design_tier_is_checked_too_and_names_its_own_id`, `tests/test_trace_hats_driven.py::test_an_undeclared_hat_reds_a_real_run_under_strict` (`FINDING (hat)`, exit 1, and exit 0 once spelled right).
10. "while coverage and the roster's own unattributed hats are single advisory summary lines that never gate": verbatim; `test_coverage_is_one_advisory_and_never_a_finding`, `test_a_hat_no_row_is_attributable_to_is_reported`.
11. "trace.effective_hats derives a design row's effective set as its own refs unioned with its SR parents'": kept ("A design row's effective set is derived as its own names unioned with those of its system-requirement parents"); `test_effective_hats_unions_the_parents`.
12. "so the LLR cell holds only what its own decomposition raised": kept ("the design row's cell"); `test_a_parent_re_ruling_moves_the_child_with_no_child_cell_edited`.
13. "and a dangling parent contributes nothing rather than raising": verbatim; `test_a_dangling_parent_contributes_nothing_rather_than_raising`.
14. "check_trajectory classifies Hat-Refs TRACED at both tiers, which is what keeps the cell off the re-accept window and out of the snapshot drift basis": kept ("Hat-Refs is classed TRACED at both tiers"; the table now lives in the acceptance record's module, re-exported by the trajectory check, so no module is named); no TC-178 test drove it, `test_the_cell_is_traced_on_both_row_tiers_so_moving_it_drifts_nothing` added (the cell classes traced on both tiers, moving it alone on an accepted row is no drift against the recorded copy, an accepted cell moving the same way is); the re-accept warn's silence on a Hat-Refs-only edit, `tests/test_trajectory_staged.py::test_hat_refs_arm_is_silent_when_only_traced_cells_move` (TC-198's, cited).
15. "Per-decomposition coverage is discharged by the existing review path: applicability derives from the roster's predicates": verbatim; `tests/test_hats.py::test_selection_filters_on_the_declared_condition` (tagged TC-178).
16. "the decomposition brief presents every applicable hat's question": verbatim; `tests/test_hats.py::test_a_composed_brief_carries_every_applicable_hats_question_and_no_other` (tagged TC-178).
17. "and the sitting's review record names each outcome": verbatim; `tests/test_plan_briefs.py::test_the_round_block_asks_one_outcome_line_per_hat_in_a_non_ruling_form` (tagged TC-178 beside TC-399).
18. "Hat-Refs retain their narrower role of identifying the hats that raised a row; storing applicability or no-finding outcomes in this cell would duplicate review facts and let them go stale": verbatim; the cell holds names resolved against the roster and nothing else (`test_an_undeclared_hat_name_is_a_finding`, the new declaration test).
- Added (IF-141): "sorted and each name once": `test_multiple_parents_all_contribute_and_duplicates_collapse` (tagged TC-178; the row's own SECURITY and its parents' SECURITY and MAINTAINER answer `["MAINTAINER", "SECURITY"]`, which an own-first or reversed order fails).
- Added (IF-141): "the parents are the requirements its own requirements cell names or, where the requirement tree's upward relation is given, those its parent chain reaches, so a child design row inherits through the top-level row its chain ends at": the first half, `test_effective_hats_unions_the_parents` (no relation given, the row's own requirements); the chain, `tests/test_requirement_tree.py::test_a_grandchilds_effective_perspectives_include_its_chains_requirements` (tagged TC-178 beside TC-567; the grandchild, naming no requirement itself, answers its chain's SECURITY). The chain's reach is LLR-481's relation ("Up, from a design row, it returns the system requirements its chain reaches").
- Nothing cut. Rule 3: SR-161 (the perspective record on the row, resolved and derived); the sorted answer and the chain's reach are the derivation SR-161 already holds, through LLR-481's relation, which the stage and the checker share. Within the builder.

**LLR-484**: not touched (stop, above). **LLR-271**: not touched; no link
given (above).

#### The builder's joins on D1's rows

**LLR-058** (SR-148; TC-058, module tag on `tests/test_schedule.py`; F2's
amendment above, slice 3's row as the tenth sitting re-accepted it). One
sentence added after the open-item states' sentence, for IF-054's work-item
half (F1's proposal):
- Added: "A soft edge, a needs entry marked with a tilde, never blocks; and a work item whose declared safety class is absent or outside the vocabulary, or contradicts its dual plan mode or the kind its structural evidence implies, reads as unclassified and is never on the frontier, while the other work items stay schedulable": the soft edge, `test_soft_edge_does_not_block`; absent and unknown, and the others still ready, `test_missing_and_unknown_safetyclass_fail_closed_only_for_that_wi`; the dual plan mode, `test_planmode_dual_contradicting_safetyclass_quarantines`; the structural evidence, `test_ordinary_declaration_with_structural_spine_fails_closed` (all file level). Read in the code: the scheduler's one kind resolution returns no kind for a missing or unknown declaration, a dual plan mode contradicting a declared class, and an ordinary declaration contradicting a structural kind; each answers unclassified, and an unclassified item is excluded from the frontier for itself alone.
- IF-054's other parts: the open-item edge and its blocked reading are LLR-288's (linked); the priority, exclusive and token-estimate defaults are the scheduler's ordering rows (form, section 6, item 9); the ruling's update of each citing row is LLR-298's (not linked).
- Rule 3: SR-148, the readiness gate and its exclusion reasons; within it.

**LLR-035** (SR-168, SR-070; TC-038; F3's amendment above). One sentence
added after the first, for IF-024 (F1's proposal, its claims checked against
the code and the tests by the builder):
- Added: "The roadmap draws each work item by its id with its title and marks it with its own registry status, done, active, queued, draft, deferred and cancelled each reaching the page as itself, and ranks it by its hard needs edges, a soft edge drawn dashed and never deepening a rank": ids, titles and the dashed soft edge, `tests/test_gen_trajectory.py::test_generates_self_contained_dashboard` (each id present, `class="edge soft"` and its dash pattern); each status as itself, `tests/test_traj_views.py::test_wi272_deferred_and_blocked_are_never_rewritten_as_queued` (all six statuses in the page and in the detail record, and the hover title "WI-004 — Someday (deferred)" giving the id, the title and the item's own status; tagged TC-038 here); the ranks, `tests/test_traj_graph.py::test_dag_layers_by_dependency_rank` (the root left of its successors, and the soft edge leaving its target's rank unchanged).
- Rule 3: SR-168's one state view, SR-070's derived view; within both.

**LLR-069** (SR-155, SR-236; TC-069; F3's amendment above). A link only
beyond F3's amendment, for IF-057 (F1's proposal). The words: "Resolves
clause, SR, TC and interface references", "Findings (these gaps, and bad
references, plan graphs or exclusions) exit 1" and "an absent registry notes
without failing" state IF-057 read as a resolution surface: a cite matching
no interface row is a finding, an absent registry an honest note.
`tests/test_plan_coverage.py::test_unresolvable_if_and_rationale_less_proposed_fail`
(exit 1, "IF-042 which resolves to no interfaces.toml row"; tagged TC-069
here, an existing test) and `::test_absent_registries_degrade_to_notes_not_findings`.

**LLR-136** (SR-129; TC-129; F1's amendment above). A link only beyond F1's
amendment, for IF-078 and IF-092 (F2's proposal). The words: "The spec
writer is the format's single writer: the bulk conversion and the filing of
planned work items both go through it", "It writes one row as one spec file
under the row's status directory ... then re-reads and re-parses the file
before returning its path; a file that does not reconstruct its source row
cell-exact ... is refused naming the file and each mismatching cell and is
left where it was written, and no path is returned for it", "The converter
refuses an unknown status naming its row" and "The schema those rows are
keyed by is the converter's column list" state the filing call (IF-078: the
home from the row's status, an unrecognized status refused rather than filed
elsewhere, the self-verifying write) and the mint's (IF-092: the column
schema, the single writer, a row it cannot file refused). Driven by F1's
tests for the row (section 4, LLR-136), among them
`tests/test_wi_convert.py::test_a_written_spec_that_does_not_read_back_as_its_row_is_refused_and_kept`
and `tests/test_plan_artifacts.py::test_filing_writes_each_spec_through_the_formats_single_writer`.
IF-092's authoring-tags cell is LLR-360's statement (TC-399 names IF-092 for
it; not linked).

### D2

#### F4, the spine carrier, its converter and the vocabulary

**LLR-166** (SR-147; TC-160: `tests/test_trajectory_staged.py`, `tests/test_rule_sync.py`
by name, and now 21 `tests/test_spine_carrier.py` tests and one
`tests/test_gen_cases.py` test by name). Title unchanged (clean).
1. "PURE like trace_text (text in, rows out; no git, no argv) except resolve()'s existence check, because the dual-home refusal is the one rule that must not be duplicated": kept and narrowed to what the code does: "it runs no git command and reads no command line, and the only files it touches are the registries it resolves and reads" (the live loader, the need reader and the column reader read the file they resolve, beyond resolve's existence check; the comparison with another module dropped as a name). No test drove it: `test_the_reader_runs_no_git_reads_no_command_line_and_writes_nothing` added (the module's imports are the text, path and TOML modules and the shared kernel; no write, process or open call).
2. "rows_from_toml presents rows under TODAY'S COLUMN NAMES via SPINE_COLUMN - the exact inverse of migrate_carrier.KEY - so the carrier change is data plus a loader rather than a sixteen-module rename": kept ("through one column map, the exact inverse of the converter's key map"); `tests/test_rule_sync.py::test_the_readers_are_the_exact_inverse_of_the_writer`, `::test_the_two_spine_carrier_readers_agree` (both already TC-160), `test_a_ref_list_is_an_ARRAY_so_prose_cannot_become_an_orphan` (tagged).
3. "SPINE_TABLE is keyed on the ID COLUMN, not on a path, because a path carries a carrier suffix and therefore moves": kept ("The table a tier is read from is keyed on the tier's ID COLUMN"); `test_every_tier_schema_key_is_one_the_carrier_can_map` (tagged: every tier's id column keys the table).
4. "An absent key stays absent rather than becoming """: kept ("rather than becoming an empty cell"); `test_an_ABSENT_key_is_absent_and_reads_as_empty_downstream` (tagged).
5. "and a decode error returns None rather than {}": kept ("gives none at all, never an empty set, when TOML text does not parse"); `test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse` (new), `test_an_open_items_registry_that_does_not_parse_is_absent_never_empty` (tagged), TC-160's two `tests/test_trajectory_staged.py` tests.
6. "resolve() RAISES when both carriers exist rather than picking by precedence": kept ("is REFUSED, rather than picked by precedence, when both exist"); `test_BOTH_homes_at_once_is_refused_rather_than_resolved`, `test_both_carriers_at_once_is_refused_for_the_new_registries` (both tagged).
7. "and load() raises on a carrier that exists and will not parse": kept ("refuses, naming the file, when the file exists and will not parse"); `test_a_duplicate_id_is_a_PARSE_error_not_a_check` (tagged), `test_an_open_items_registry_that_does_not_parse_is_absent_never_empty` (extended: the file named).
8. "carriers() returns BOTH paths so an applicability test spans the cutover": kept; `test_resolve_names_the_live_carrier_under_either_suffix_or_none` (new; no test drove it).
- Added (IF-270): "every key a tier's declared schema names maps to a column, so a header built from a tier's schema keys names every cell, blank ones included": `test_every_tier_schema_key_is_one_the_carrier_can_map`, `tests/test_gen_cases.py::test_csv_format_stays_available_for_the_legacy_carrier` (tagged).
- Added (IF-107): "Each cell is written through the one cell text LLR-382 states, so a value the TOML carrier types, an integer phase among them, reads as the text the legacy carrier held": the new loader test (`Phase` reads `"5"`); the rule's own test is LLR-382's.
- Added (IF-104, IF-105, IF-110, IF-120, IF-133): resolution under either suffix, over the row carriers or, when asked, the need carriers, none when neither exists: `test_resolve_names_the_live_carrier_under_either_suffix_or_none` (new), `test_resolve_does_not_mangle_a_MULTI_DOT_filename` (tagged); "a registry's path less its carrier suffix": the same new test.
- Added (IF-102, IF-104, IF-108, IF-109, IF-110, IF-111, IF-114, IF-118): the live loader's rows in file order, the dictionary-reader shape, CSV duplicates kept, the examples unless asked left out, none when absent: `test_the_live_loader_keeps_file_order_and_the_examples_unless_asked_to_drop_them` (new), `test_the_live_loader_keeps_DUPLICATE_csv_ids_for_the_integrity_check`, `test_an_absent_registry_is_still_an_empty_list` (tagged).
- Added: in the TOML carrier an explicit empty string (named with its row) and a cell that is a table refused the same way, and a requirement tier's undeclared key as LLR-404 states: `test_an_EXPLICIT_empty_string_is_REFUSED_not_quietly_accepted`, `test_an_unquoted_dotted_id_is_refused_rather_than_read_as_a_table` (tagged); the undeclared key is LLR-404's (TC-481), cited not restated.
- Added (IF-102, IF-119): the text read at a revision, by id or as a sequence with duplicates kept, examples kept, none for TOML that does not parse, refusing nothing else: `test_status_cells_and_the_text_readers_answer_none_for_toml_that_does_not_parse` (new), the new loader test (the text reader keeps the example), `test_a_BASELINE_read_stays_permissive_about_empty_strings` (tagged).
- Added (IF-102): status cells across every table or the named ones, none when the text does not parse: the same new test.
- Added (IF-122, IF-133): the need tier through whichever carrier is live: `test_the_need_tier_reads_through_either_carrier_and_refuses_an_unreadable_one` (new).
- Added (IF-106, IF-107, IF-111, IF-133): the folded need and the folded needs: `test_the_folded_needs_are_the_core_four_in_id_order_without_examples_or_emphasis` (new); the markdown arm also `tests/test_rule_sync.py::test_sn_field_mapping_agrees_across_all_three_readers` (untagged; not edited, a shared module).
- Added (IF-112): the drafted predicate: `test_draft_need_ids_reads_STATUS_and_nothing_else` (tagged).
- Rationale: code names scrubbed ("None-vs-{}" read as "reading as none against reading as empty", "bootstrap --migrate-config" as "the scaffold's configuration migration"); every sentence kept.
- Rule 3: SR-147 asks one machine-parseable representation for every spine tier; the reader of it, its need tier and the off-spine registries the carrier holds, states nothing beyond.

**LLR-165** (SR-147; TC-159, `tests/test_migrate_carrier.py`, module-tagged). Title unchanged (clean).
1. "convert() walks the four tiers and returns (findings, written_paths), so the caller decides whether a lossy conversion writes": kept and narrowed. The conversion also walks the off-spine registries (file-level: `test_the_two_new_tiers_round_trip_cell_for_cell`, `test_comments_survive_byte_for_byte_and_in_place`), and its caller decides beforehand whether it writes at all: a writing run writes each registry as it converts it, before the loss is known, so "decides whether a lossy conversion writes" over-claimed. Now: "returns its findings and the files it wrote; it writes only when its caller asks it to, so its check mode converts and compares in memory and writes nothing", with the command sentence stating that a writing run that finds a loss has already written. The check mode had no test: `test_the_command_names_each_lost_cell_exits_1_and_its_check_mode_writes_nothing` added.
2. "rows_to_toml emits [<table>.<ID>] with the id PREFIX RETAINED and BARE - TOML allows - in a bare key - because ~6,400 hand-authored citations ... (TOML keys are always strings, and 001 and 1 are two legal DIFFERENT keys ...)": kept in words; `test_the_emitted_toml_parses_and_keys_on_the_prefixed_id`.
3. "cell_to_value types by COLUMN, not by guessing: REF_COLS become arrays, INT_COLS become ints, an empty cell becomes an absent key, and everything else stays a string - this is a carrier change, not a schema change": kept ("a reference column", "an integer column"); `test_refs_become_a_typed_array_and_phase_an_int`, `test_an_empty_cell_becomes_an_absent_key_not_an_empty_string`, `test_cell_whitespace_is_CONTENT_and_survives_the_conversion`.
4. "toml_scalar emits multi-line basic strings for anything long or newline-bearing (tomllib is read-only by design, so the kit emits its own, as it already does in wi_convert.toml_string and bootstrap.set_process_key)": kept ("as its work-item converter and its scaffold's policy writer already do"); the newline arm, `test_an_embedded_newline_survives_the_off_spine_branch`; the long arm had no assertion of the form, one added to `test_a_long_open_items_cell_round_trips_cell_for_cell`.
5. "sn_to_toml keeps the edge-case tier's own lifecycle/scenario/expected fields as THEMSELVES and writes kind= from the heading, retiring section-as-state": the edge cells kept verbatim in words; "writes kind= from the heading" narrowed to what the code does since the status unification: it writes each need's `status` from its heading (a draft heading Drafted, any other Accepted) and writes no `kind`; `test_sn_edge_rows_keep_their_native_fields` (asserts the status per heading and that no `kind` survives).
6. "compare() re-reads what was emitted and diffs it against an {id: {key: text}} projection built from either carrier, so ONE comparison serves both instead of a second copy that drifts": kept ("a projection of each row's cells built from the raw source under either carrier"; the raw source is what the code builds it from); `test_a_clean_conversion_reports_nothing`, `test_the_loss_detector_actually_bites`, `test_the_raw_oracle_bites_when_the_READER_goes_blind`.
- Added (IF-103): "A status word the converter does not recognise is copied, never mapped" (the contract's last sentence): the new command test (`Modified` stays `Modified`).
- Added (IF-103): the command's per-registry line, the LOSSY line on the error stream naming the registry, the row and the cell, the refusal line counting the lost cells and exit 1 with the converted files already written, the clean line and exit 0: the new command test.
- Rationale: one name scrubbed ("traj_parse._sn_fields"); its clause "so it stays in the exporters" reads "so it stays out of the conversion", since the fold now lives with the carrier's presentation projection and not in each exporter (a rationale, no obligation). The other two sentences verbatim.
- Rule 3: SR-147's migration proven cell for cell, refusing with exit 1 a lost cell named by registry, row and field; the command sentence is that criterion. Nothing beyond.

**LLR-407** (SR-036; TC-484). Link only, the recorded text verbatim: "Run over a repository's design-row registry, the migration removes the file, symbol and component cells from every design row in place ... It re-reads the result and refuses, writing nothing, unless it parses to the same rows less exactly those cells. A check mode reports the count ... an absent registry is reported and nothing is written" states IF-103's trace-cell arm; `tests/test_llr_trace_cells.py::test_the_migration_drops_the_three_cells_and_nothing_else`, `::test_the_migration_drops_a_multi_line_literal_value`, `::test_the_migration_keeps_crlf_line_ends`, `::test_a_migration_that_does_not_re_read_is_refused_and_writes_nothing`, `::test_an_absent_registry_is_reported_and_nothing_is_written`.

**LLR-531** (new, SR-036; TC-629, three `tests/test_migrate_carrier.py` tests tagged). Review round 1 bounded the row to the rows the migration rewrites, stated the example row's exclusion and the seeded channels, and added a fourth test (section 7, findings 9 and 10).
1. Rewrites in place each row carrying a retired cell or no channel, keeping comments, row order and every other cell; drops the provider, requirement-reference, signal and signal-note cells: `test_the_if_shape_converter_folds_the_owner_and_drops_the_four_retired_cells` (no retired cell survives, the header comment, the contract and the notes kept).
2. The owner: the stated provider, else a single-module owning design row's module: the same test (`IF-001` from its provider, `IF-002` from its design row).
3. A channel seeded from the owner's kind: the same test (each row's channel in the closed set, `IF-002` seeded `call`).
4. The report: a first line counting the rows rewritten, the underivable owner left and named, each dropped requirement reference, each seeded channel: the same test.
5. A contract cell kept and named on every run; a row in the current shape left, a second run rewriting nothing: `test_the_if_shape_converter_is_a_no_op_on_the_new_shape_and_check_writes_nothing`.
6. The check mode writes nothing: the same test.
7. As a command: each report line, whether it wrote, exit 0: `test_the_if_shape_cli_reports_and_honours_check`.
- Rule 3: SR-036, a re-sync preserving the adopter's filled registry; the row keeps every byte but the retired cells, the owner and the added channel, and names each call it does not make. Rule 2: one obligation (the earlier shape's rewrite); no unbounded absolute. TC-629's every observable is asserted in those three tests.

**LLR-393** (SR-168; TC-455, `tests/test_spine_rules.py` by name). Title unchanged (clean). The recorded text verbatim; one sentence pair appended, and review round 1 added the status sentence for IF-051 (section 7, finding 8).
- Added (IF-325): "The derivation's one loader returns, under the input names the table gives them, what each tier the table names holds, the need tier as its set of ids, except the evidence record, which the stage derivation supplies itself; with them come the need tier's drafted set and whether the boundary frame's registry and the component registry exist, and every example row is left out. Neither the table nor the loader writes anything": `test_the_loader_returns_every_tier_but_the_evidence_record_without_examples` (new). Read in the code: the loader does not return the requirements the need-coverage arm reads either (the derivation computes them), so the sentence names exactly the companions it returns, as the test's set equality asserts.
- Rule 3: SR-168, the one state view's per-tier completeness; the loader is what the lifecycle panel counts. Within it.

**LLR-369** (SR-247; TC-427). Link only, the recorded text verbatim: "Its report for the vocabulary check runs the steps in check mode with the record's copies left out ... and returns one line per owed item and per problem, worded as check mode words them; the vocabulary check reports the lines as findings at its own severity" and, for a record that refuses, "its report for the vocabulary check is those lines alone" state IF-312. That the report writes nothing rests on "check mode", which its parent SR-247 states writes nothing; `test_spellings_owed_names_what_check_names_less_the_records_copies` asserts the record left unmoved.

#### F5, the assumption rules, the frame and term rule libraries, the credential classes and authority

A test named bare sits in the row's own test case's module. "File level" is
the module's `Implements` tag (answer 3). "Verbatim" means the words are
unchanged; "kept" means kept in contract terms, code names removed.

**LLR-219** (SR-191; TC-217, `tests/test_assumptions_registry.py`, module-tagged).
1. "assumption_rules.assumption_row_findings(das, bifs) fails, in the frame class composed by trace.analyze": kept ("The assumption row rule fails, in the frame class the traceability check composes"); `test_each_defect_fails_the_strict_run_naming_the_row_and_the_cell`.
2. "on an assumption missing any DA_REQUIRED cell (effect_at, assumption, holds_when, obstacle, status, standing)": kept, the cells in words; same test.
3. "on a status outside the spine's closed vocabulary or a standing outside STANDING_VALUES = ("active", "falsified")": kept ("a standing other than active or falsified"); same test.
4. "and on an effect_at entry naming an undeclared crossing": kept ("landing on a crossing the frame does not declare"); same test.
5. "It runs outside --strict-schema, which only reaches the Impl rung, so the rows fail wherever the frame check runs": kept ("the strict schema check, which reaches only DevStg-Impl"); same test (the defects fail a plain `--strict` run).
6. "DA and SUR join trace.WATERMARK_SPACES and _offspine_ids, with lines in the live watermark and its template, so a spent id is never issued again": kept ("the id watermark's declared spaces and the off-spine ids it gathers"); `test_an_id_above_its_watermark_mark_is_refused`.
7. "Vacuous when no frame is declared": kept and stated as the code's condition, "when the frame declares no crossing, as when no frame is declared"; `test_a_project_with_no_frame_file_hears_nothing_from_the_registry`, `tests/test_assumption_rules.py::test_with_no_crossing_declared_the_whole_tier_is_vacuous` (tagged TC-217).
8. "or the registry holds only example rows": verbatim; `test_the_example_rows_are_inert_beside_a_declared_frame`.
- Added: "each failure naming the row and the cell" (SR-191's criterion): `test_each_defect_fails_the_strict_run_naming_the_row_and_the_cell`.
- Added (IF-190's applies-when): "with no crossing declared, the tier's other rules composed beside this one (the surrogate, classification, form, uncited-assumption and falsifier rules) report nothing either": `tests/test_assumption_rules.py::test_with_no_crossing_declared_the_whole_tier_is_vacuous` (the tier entry point returns three empty lists over a broken assumption, a broken surrogate, an undeclared citation and a bad form; tagged TC-217).
- Rule 3: SR-191 ("a project declaring no frame is vacuous"; its rationale, "the tier applies only where a frame is declared"); nothing beyond it.

**LLR-223** (SR-193; TC-220, `tests/test_assumption_rules.py`, file level).
1. "sr_classification_advisories(srs, das) returns (failures, advisories)": kept ("The classification rule returns failures and advisories"); `test_each_requirement_is_classified_by_its_citations_and_its_waiver`.
2. "A non-empty Delivered-With with one or more declared sibling requirements sharing at least one of the row's needs classifies the requirement joint": verbatim; `test_a_requirement_naming_declared_siblings_with_a_shared_need_is_joint`, `test_one_shared_sibling_makes_a_mixed_sibling_list_joint`.
3. "including when the row also carries DA-Refs; it imports no sibling assumptions": verbatim; `test_a_joint_requirement_may_also_cite_its_own_assumptions`.
4. "A non-empty DA-Refs whose every entry is a declared assumption otherwise classifies it bridged": verbatim; `test_each_requirement_is_classified_by_its_citations_and_its_waiver`.
5. "a non-empty Coincident classifies it coincident": verbatim; same test.
6. "none is an advisory naming it unclassified": verbatim; same test, `test_unclassified_advisory_explains_every_missing_classification`.
7. "A joint row with Coincident, or a non-joint row with both DA-Refs and Coincident, is an advisory naming the contradiction": verbatim; `test_a_joint_requirement_with_a_coincident_waiver_is_reported`, `test_each_requirement_is_classified_by_its_citations_and_its_waiver` (the both class).
8. "a sibling sharing no need is an advisory": verbatim; `test_a_joint_requirement_and_sibling_with_no_shared_need_are_reported`.
9. "an entry naming an undeclared assumption or requirement is a failure": verbatim; `test_a_citation_naming_an_undeclared_assumption_fails_naming_the_requirement`, `test_a_joint_requirement_naming_an_undeclared_sibling_fails`.
10. "An empty or whitespace-only list counts as absent": verbatim; `test_an_empty_or_whitespace_citation_counts_as_absent`, `test_an_empty_or_whitespace_joint_list_counts_as_absent`.
11. "da_citing_srs(srs) returns {DA id: [SR ids]}, the one derivation of an assumption's citing requirements": kept ("The one derivation of an assumption's citing requirements maps each assumption a requirement's DA-Refs cites to the requirements citing it"); `test_an_assumptions_needs_are_derived_from_the_requirements_citing_it`.
12. "from which its served needs are read through SN-Refs; nothing records needs on the assumption": verbatim but for the subject; same test (the served needs, the rows unchanged, no need cell on the assumption tier).
13. "Vacuous when the assumptions registry is absent": verbatim, now said of the classification ("The classification is vacuous when ..."), since the derivation reads requirement rows alone and is not vacuous (read in the code; a narrowing of the sentence's reach, not of the rule); `test_no_assumptions_registry_makes_every_call_vacuous`.
- Added (IF-201's form): "in row order and each requirement once, the template's example requirement contributing nothing and a requirement citing no assumption appearing nowhere": `test_the_citing_map_keeps_row_order_names_each_row_once_and_skips_the_example` (new), and `test_an_assumptions_needs_are_derived_from_the_requirements_citing_it` (SR-003, citing none, appears nowhere).
- Rule 3: SR-193 ("an assumption's needs are derived only from the requirements citing it"; "a project with no assumption registry is vacuous"); nothing beyond it.

**LLR-233** (SR-198; TC-228, `tests/test_assumption_rules.py`, file level; TC-276).
1. "is_observation_tc(tc) reads the Automated cell alone: a case whose Automated reads No is an observation test case": kept; `test_the_one_marker_is_the_automated_cell`.
2. "the one marker covering every judgment the harness cannot rerun, since the Level and Verification cells disagree across rows": verbatim; file level.
3. "An inputs entry is a repository path or a registry row id (a tier prefix, a hyphen and digits, as SR-184), the id standing for the row's cells as the observation writer's digest reads them": kept ("A declared input"); TC-276 `test_a_registry_row_id_is_a_legal_declared_input`, `tests/test_registry_id_inputs.py`.
4. "an id is inside the repository by construction and is never judged as an escaping path": verbatim; `test_a_registry_row_id_is_a_legal_declared_input`.
5. "observation_tc_findings(tcs) returns (failures, advisories)": kept ("The declaration rule returns failures and advisories"); `test_a_complete_observation_case_produces_nothing`.
6. "an observation case with no inputs, no max_age, or, when it carries Assumption-Refs, no sampling policy is an advisory naming the row": kept ("no declared inputs, no result lifetime"); `test_each_omission_is_one_advisory_naming_the_row`, `test_a_case_citing_no_assumption_is_not_asked_for_a_sampling_policy`.
7. "a max_age below MAX_AGE_FLOOR_DAYS or not a whole number": kept ("a lifetime below the seven-day floor"); `test_the_lifetime_is_a_whole_number_of_days_at_least_seven`, `test_the_vocabulary_and_the_floor_are_declared_in_the_schema_module`.
8. "an inputs entry naming a path outside the repository (input_escape: absolute, drive-qualified, or still climbing out with `..` once normalized, so `docs/../src` is inside)": kept ("still climbing out with a parent-directory step once normalized, ..., so a climb that ends inside the repository stays inside"), "in either separator style" added (TC-228's method states it); `test_an_input_outside_the_repository_fails_naming_the_row_and_input`, `test_an_input_inside_the_repository_passes`.
9. "a sampling value outside SAMPLING_VALUES": kept ("a sampling policy outside the pair of sampled and monitored"); `test_a_policy_outside_the_pair_fails_naming_the_row`, `test_both_sampling_policies_pass`.
10. "a sample_size that is not a whole number of at least one": kept; `test_a_sample_size_that_is_not_a_whole_number_of_at_least_one_fails`.
11. "an acceptance_rule that is empty or whitespace": kept; `test_a_whitespace_only_rule_fails_as_empty_with_or_without_a_size`, `test_an_empty_rule_beside_a_size_is_a_size_without_a_rule`.
12. "and one of the two model cells without the other": kept ("the sample size and the acceptance rule"); `test_a_size_without_a_rule_and_a_rule_without_a_size_fail`.
13. "are failures composed into the always-on integrity class naming the row": verbatim; the rule's failures, the tests above; the composition had no test (the module drives the rule alone), `test_a_malformed_observation_declaration_joins_the_integrity_floor` added (an under-floor lifetime in the integrity class and no other list, an omitted one on the warn pipe alone, composed through the checker's analysis in-process).
14. "an automated case carrying any of these cells is an advisory": verbatim; `test_an_automated_case_carrying_a_declaration_cell_is_an_advisory`.
15. "sampling_model_declared(tc) is true only for a sampled case carrying both model cells valid": kept ("A case declares a sampling model only when it is sampled and carries both model cells valid"); `test_a_sampled_case_with_a_size_and_a_rule_is_model_declared`, `test_a_sampled_case_with_no_model_is_valid_but_not_model_declared`, `test_an_empty_rule_alone_is_valid_and_declares_no_model`.
16. "whether the rule justifies the claim is judged when the case is accepted": verbatim; file level (no rule judges it).
- Added (IF-200's form): "An input inside the repository is read as the repository-relative path it names, in forward slashes with its inner climbs resolved, and an escaping input names no path": `test_an_inside_input_is_read_as_the_repository_relative_path_it_names` (new).
- Rule 3: SR-198 (an input path absolute or climbing out once normalized fails; declared inputs are what a changed input reads against); nothing beyond it.

**LLR-250** (SR-211; TC-244, `tests/test_trace_interfaces.py`, module-tagged).
1. "The interface tier gains bridged_by (a list of assumption ids, mapped to BridgedBy and listed in REF_COLS) and the shared coincident cell": kept ("carries a bridging cell, a list of assumption ids under the column BridgedBy, listed among the carrier converter's reference columns, and the coincident cell it shares with the requirement tier"); file level (the module's bridged and coincident cases).
2. "IF-000 ships both": kept ("the template's example interface row ships both"); file level.
3. "assumption_rules.interface_bridge_findings(ifs, das) reads only boundary interfaces, those with a from- or to-external tie-back": kept ("The bridging rule reads only ..."); `test_an_internal_interface_is_not_judged`.
4. "a BridgedBy entry naming an undeclared assumption is a failure composed into the interface class": verbatim; `test_an_undeclared_bridging_assumption_fails_the_strict_run_naming_the_interface`.
5. "one with neither cell is an advisory naming it": verbatim; `test_a_boundary_interface_with_neither_is_one_advisory_naming_it`, `test_a_bridged_and_a_coincident_boundary_interface_pass_silently`.
6. "Vacuous until the assumptions registry holds a real assumption row, the adoption predicate the requirement-side reports use": verbatim; file level (TC-244's method: no real row, or no registry, judges nothing).
7. "No requirement reference is added to the interface row": verbatim; `test_a_requirement_reference_on_an_interface_is_still_refused`.
8. "the requirement a seam answers stays derived through its owner": narrowed to "so the relation between a seam and the requirements it answers is never recorded on the interface". Since F-4 a requirement stating a seam's behaviour names the seam in its own constrains cell, so the relation is no longer derived through the owner alone; SR-211's rationale was re-cut to the same words at sitting A. What holds, and what the code does, is that no requirement reference is read or recorded on the interface row; driven by the same test as clause 7. A MEANING change for the sitting.
- Rule 3: SR-211 (bridged, coincident, neither reported, an undeclared assumption failing, internal out of scope, no requirement reference on the interface, vacuous with no real row); its re-cut rationale says the relation is never recorded on the interface. Nothing beyond it.

**LLR-252** (SR-214; TC-246, `tests/test_assumption_rules.py`, file level).
1. "obstacle_hat_findings(das, hat_names) reads each assumption's obstacle_hats": kept ("The obstacle-perspective rule reads each assumption's ObstacleHats"); `test_an_assumption_naming_declared_perspectives_passes`.
2. "a list kept distinct from hat_refs because hat_refs records attribution while this records which perspective raised the obstacle": kept (Hat-Refs, the column name); file level.
3. "trace passes the roster's names, read by load_hat_names, or an empty set when the project has no roster": kept ("The traceability check passes it the hats roster's names as it read them, or no name when the project has no roster"); TC-246's module drives the rule alone, so two checker tests are tagged TC-246: `tests/test_trace_interfaces.py::test_an_obstacle_perspective_with_no_roster_fails_and_is_counted` (no roster: the strict run fails naming the assumption and the name) and `tests/test_trace_hats.py::test_the_checker_passes_an_obstacle_perspective_the_roster_declares` (the roster's names reach the rule).
4. "A name absent from the roster, including every name when there is no roster, is a failure composed into the dangling-hat class naming the assumption and the name": verbatim; `test_an_undeclared_perspective_fails_naming_the_assumption_and_the_name`, `test_with_no_roster_every_named_perspective_is_undeclared`, and the tagged checker test (a `FINDING (hat)` line).
5. "an empty cell is valid and produces nothing": verbatim; `test_an_empty_cell_reads_as_not_recorded_and_produces_nothing`, `test_with_no_roster_an_empty_cell_still_produces_nothing`.
- Rule 3: SR-214; unchanged in meaning.

**LLR-238** (SR-201; TC-233, `tests/test_assumption_rules.py`, file level).
1. "falsification_worklist(das, srs, tcs, records) takes each assumption whose standing reads falsified, or whose latest observation record for any case that can falsify it failed": kept ("The falsification worklist takes ..."); `test_a_falsified_assumption_lists_each_relying_row_exactly_once`, `test_a_failing_latest_record_is_falsification_evidence_and_leaves_the_standing`.
2. "and lists the requirements citing it (da_citing_srs), the needs those requirements name, and the test cases citing it in Assumption-Refs, each row once": kept ("read through the one derivation of an assumption's citing requirements"); `test_a_falsified_assumption_lists_each_relying_row_exactly_once`.
3. "A failing record is reported as falsification evidence and never writes the standing cell": verbatim; `test_a_failing_latest_record_is_falsification_evidence_and_leaves_the_standing`.
4. "The list is advisory": verbatim; `test_a_failing_record_is_the_one_signal_reported` (through the observation results' composition, on its advisories).
5. "with the gate enabled, a falsified assumption fails through the boundary gate's not-active condition instead, so it is never counted twice": verbatim; `test_with_the_gate_on_a_falsified_assumption_is_not_listed_twice`.
- Nothing added. Rule 3: SR-201; unchanged.

**LLR-243** (SR-206; TC-238, TC-501). Link only, the recorded text verbatim (it names no code). For IF-216: "unless its accepted risk reads covered by the accepted-risk reading; each failure names ... either that it records no accepted risk or why its accepted risk does not cover it: that the risk has reopened, naming the triggers ...; that the assumption's risk was never accepted ...; or, where no act accepting it could be read, the reading's reason alone" and "an observation record reaches it only through an accepted risk's reading" state the accepted-risk reading IF-216 carries (covered or unproven with its reasons, the no-act reason saying whether the record read whole holds no accepting act or could not be read whole); `tests/test_assumption_rules.py::test_an_accepted_risk_reads_covered_or_unproven_and_never_evidenced`, `::test_a_falsified_assumption_under_a_reopened_risk_fails_naming_the_trigger`, TC-501 `::test_the_release_gate_words_an_unproven_risk_by_why_it_reads_unproven`. For IF-231: "The release gate fails each assumption that at least one requirement cites and whose standing reads falsified, unless ..." and "An active assumption passes whatever results it has or lacks" state its release rule; `::test_an_active_assumption_passes_release_whatever_its_results`, `::test_a_falsified_assumption_with_no_accepted_risk_fails_release`, `::test_a_falsified_assumption_under_a_standing_accepted_risk_passes`, `::test_an_uncited_falsified_assumption_is_not_judged_at_release`, `tests/test_assumption_gate.py` (TC-238).

**LLR-244** (SR-212; TC-239, TC-466, TC-564). Link only, the recorded text verbatim (its column and stage names are registry terms). "Each boundary interface ... reaches the requirements named in SR-Refs by the design rows realized in the one file stating its contract body, a child row's requirements being those of the top-level row its parent chain ends at", "the files realizing a design row are those the back-link index names for it", "Where no source is scanned, an interface instead reaches the requirements of the design rows placed in its owner component", "The architecture arm judges each requirement whose form is interface ..." and "The boundary arm judges the frame's crossings ..." state IF-231's reach and file-to-requirement readings and its two arms; TC-239 `tests/test_assumption_gate.py`, TC-466 `tests/test_if_owner_component.py::test_a_boundary_row_reaches_requirements_through_the_file_stating_its_body`, `::test_with_no_scanned_source_a_row_is_placed_by_the_interface_it_constrains`, TC-564 `tests/test_assumption_rules.py::test_a_boundary_interface_reaches_a_requirement_through_a_grandchild`, `::test_a_requirement_reached_through_a_grandchild_is_judged_as_through_a_top_row`.

**LLR-240** (SR-203; TC-235, `tests/test_trace_briefs.py`, module-tagged).
1. "assumption_rules.assumption_chain(da_id, reg) gathers an assumption's cells, its citing requirements with their text, the needs derived through them, each landing crossing with its entity": kept ("The assumption chain gathers ..."); `test_an_assumption_leads_with_its_citing_requirements_and_needs`.
2. "the test cases naming it in Assumption-Refs, rendered as the cases that can falsify it with no evidence level": verbatim; `test_no_assumption_shows_an_evidence_level`, `tests/test_assumption_rules.py::test_the_chain_names_the_cases_that_can_falsify_it_and_no_level`.
3. "its falsifier": verbatim; the same two tests.
4. "and, for a fidelity assumption, its surrogate with the emulated entities": verbatim; `test_a_fidelity_assumption_is_shown_beside_its_surrogate`.
5. "trace.assumption_brief_lines renders it before reaccept_lines' early return, citing requirements and needs first": kept ("The acceptance brief renders the assumptions owing acceptance ahead of the spine rows' sections, so they render even when no spine row is owed, citing requirements and needs first"); `test_a_batch_holding_only_assumptions_is_rendered_and_freshness_checked`, `test_an_assumption_leads_with_its_citing_requirements_and_needs`.
6. "--accept takes DA and SUR ids and a reserved `assumptions` scope": kept ("The acceptance view takes assumption and surrogate ids and a reserved assumptions scope"); `test_the_assumptions_scope_renders_every_assumption_owing_acceptance`, `test_an_assumption_id_scope_renders_the_named_rows`.
7. "acceptance_check counts an assumption owed acceptance as an open window, so a batch holding only assumptions is rendered and freshness-checked": kept ("the brief's freshness check"); `test_a_batch_holding_only_assumptions_is_rendered_and_freshness_checked`.
8. "A batch with none renders byte-identically to the stored no-assumption golden brief": verbatim; `test_a_brief_with_no_assumption_owing_is_byte_identical_to_the_golden`.
- Added (IF-226's form): "A surrogate's chain gives its cells, the entities it emulates and the assumptions naming it with their text": `test_a_lone_surrogate_is_shown_with_the_assumptions_naming_it`; "and an id the registries do not declare has no chain": `tests/test_assumption_rules.py::test_an_id_the_registries_do_not_declare_has_no_chain` (new, tagged TC-235).
- Rule 3: SR-203 ("a surrogate in the batch is shown with the assumptions naming it"); nothing beyond it.

**LLR-213** (SR-219; TC-213, `tests/test_frame_rules.py`, module-tagged).
1. "crossing_systems(bifs) maps each crossing id to its declared system, leaving out a crossing with none": kept ("A requirement's system of interest is derived from a map of each crossing to its declared system, which leaves out a crossing that declares none"); `test_crossing_systems_maps_each_declaring_crossing_and_leaves_out_the_rest`, `test_crossing_systems_of_no_frame_is_empty`.
2. "sr_system_advisories(srs, bifs) reads each requirement's Boundary-Refs through that map": kept ("The mixed-system advisory reads ..."); `test_a_requirement_naming_only_operation_crossings_is_placed_silently`.
3. "a requirement whose mapped systems include both values is one advisory naming it and one crossing from each system": verbatim; `test_a_requirement_spanning_both_systems_is_one_advisory_naming_a_crossing_of_each`.
4. "Crossings with no system contribute nothing, so the requirement is placed by its other crossings": verbatim; `test_a_crossing_with_no_system_places_nothing`, `test_with_no_crossings_at_all_every_requirement_produces_nothing`.
5. "Nothing is written back to a requirement cell: the placement is recomputed on every run": verbatim; `test_nothing_is_written_back_to_a_requirement_or_a_crossing`.
- Added (IF-180's form, read in the code): "and one whose value is outside the closed pair": `test_an_out_of_pair_crossing_places_nothing_and_makes_no_mixed_advisory`.
- Rule 3: SR-219 ("a crossing that declares no system places nothing"; never recorded on the requirement); the out-of-pair crossing, which the frame check fails, places nothing too. Within it.

**LLR-274** (SR-157; TC-273, `tests/test_absolute_terms.py`, module-tagged). Every clause kept, its tests TC-273's (the module's MATRIX, PREDICATE, TOKENIZATION, OUTPUT and CHECKER cases); `rationale` unchanged (it names no code).
1. "absolute_advisories(needs, srs, llrs) reads the tier matrix ABSOLUTE_CELLS": kept ("The absolute-term rule reads a fixed table of scanned cells"); the matrix cases.
2. The cells by tier (need and acceptance with why; Requirement and AcceptanceCriteria with Rationale; Detail with Rationale): verbatim; the matrix cases.
3. "The matrix carries no test-case tier and the function takes no test-case rows": kept ("The table ... the rule"); the matrix cases.
4. "A placeholder row ending -000 is skipped": verbatim; the matrix cases.
5. "and so is a row whose reason cell carries the waiver marker trace_text declares (`recorded waiver:`), whole": kept ("the waiver marker the text rules declare, "recorded waiver:""); the predicate cases.
6. "absolutes(cell) cuts the cell into clauses at a semicolon, colon, parenthesis, question or exclamation mark, en or em dash, or a full stop that ends a sentence": kept ("The rule cuts a cell into clauses ..."); the tokenization cases.
7. "A comma does not end a clause: it cuts the clause into segments, and the segments into lower-cased words joined by single hyphens, so a hyphenated compound is one word and names a mode": verbatim; the tokenization cases.
8. "A universal quantifier in UNIVERSAL_TERMS takes the next DOMAIN_WINDOW words (6) of its own segment as its domain": kept ("from the rule's universal-term list takes the next six words"); the six-word window case.
9. "while the idiom at all is emphasis rather than a quantifier": verbatim; the tokenization cases.
10. "A negative in NEGATIVE_TERMS counts only as the first word of the clause's first segment, so one inside a clause or after a comma is not read": kept ("from its negative-term list"); the negative cases.
11. "and not at all when it precedes a comparative in BOUND_WORDS": kept ("from its bound-word list"); the comparative case.
12. "A temporal absolute in TEMPORAL_TERMS takes its whole clause across its commas, whose subject is what it ranges over": kept ("from its temporal-term list"); the never and always cases.
13. "An absolute whose domain holds a CLOSED_DOMAIN_WORDS word (...), an adjacent CLOSED_DOMAIN_PAIRS pair (test case, work item) or a spine-id-shaped token is suppressed": kept ("a closed-domain word", "an adjacent closed-domain pair"); the predicate cases.
14. "the rest are reported with the words that follow them": verbatim; the output cases.
15. "The advisories come one per row and scanned cell, naming the tier, id and cell, the terms with their context, and the reason cell a waiver belongs in": verbatim; the output cases.
16. "absolute_summary gives the console one line counting them per tier": kept and narrowed to what the code does ("the console gets one line counting them per tier, or none when there are none"); the output case (no line for no advisories, one line otherwise). A MEANING change for the sitting, small.
17. "while absolute_report_lines renders the report's own section listing them, or a line saying there are none": kept ("the report gets its own section"); the output cases.
18. "and neither joins a failure set": verbatim; the checker case (exit 0 under `--strict`, `--strict-integrity` and no flag).
- Rule 3: SR-157 (advisory classes never change the exit code); unchanged.

**LLR-205** (SR-017, SR-176; TC-201, `tests/test_kitlib_secret_classes.py`, module-tagged).
1. "SECRET_CLASSES is a tuple of SecretClass(name, scan_pattern, redact_pattern) rows, one per credential class (private key header, github token, github fine-grained token, slack token, aws access key id, api secret key, generic bearer token)": kept ("The credential class table holds one entry per credential class (...), each a name, the pattern the commit floor scans for and the pattern the transcript redactor removes"); `test_every_class_has_a_driven_sample` (the seven names), `test_each_side_catches_the_class_it_claims`.
2. "either pattern may be None, a stated per-class decision rather than an omission": kept ("either pattern may be absent"); `test_wi508_driven_table_matches_the_recorded_decision` (the bearer token: floor none, redactor yes), `test_pre_wi520_redact_behavior_is_preserved_or_is_the_declared_addition`.
3. "check_privacy.py's KEY_RE and TOKEN_RES and agent_common.py's _SECRET_RES are DERIVED from this table by comprehension (filtering on scan_pattern / redact_pattern respectively) rather than each carrying its own literal": kept ("The privacy scan's patterns and the redactor's are derived from this table, each taking its own side's pattern from every class that declares one, rather than each carrying its own literal"); `test_each_side_catches_the_class_it_claims` (a class dropped from a reader's derivation fails).
4. "so LLR-017's Scanner/KEY_RE and LLR-177's redact_secrets/_SECRET_RES code symbols resolve unchanged": kept in contract terms ("and each keeps its pattern list as a view built from the table, so the rows stating the floor (LLR-017) and the redactor (LLR-177) read unchanged"); file level (the module drives both readers' public entry points).
5. "The table adds no exhaustiveness claim": verbatim; the new test below.
6. "redact_secrets is 'deliberately imperfect - unknown token shapes pass through' by its own docstring": kept ("the redactor stays deliberately imperfect, letting a token of an unknown shape pass through, as its own contract says"); no test drove it, `test_a_token_of_an_unknown_shape_passes_both_sides` added (two shapes, neither side catches them).
7. "the redactor's threshold is DELIBERATELY looser than the floor's on three classes": kept; read in the code, the github, github fine-grained and api secret key classes carry the looser length threshold (the aws class differs by a boundary, the bearer class is redact-only), so "three classes" is exact for the threshold; `test_wi508_driven_table_matches_the_recorded_decision` (a short github token and a short api key caught by the redactor alone), `test_pre_wi520_redact_behavior_is_preserved_or_is_the_declared_addition` (the threshold-straddling probes).
8. "(comments on the table's own rows state which and why)": kept ("the table recording beside each class which side leaves it alone or matches it more loosely, and why"); file level (the module).
9. "because a false-positive redaction costs a reader nothing while a false-positive commit refusal costs a contributor a lot": verbatim; file level.
- `rationale`: every sentence kept, its code names in contract terms ("the shared spine vocabulary module", "the traceability check and the spine rules", "the standard library's pattern and typing modules", "the stage ladder table (LLR-184)", "the shared helper package's modules", "the ladder and stage modules").
- Rule 3: SR-017 (the floor blocks the declared patterns) and SR-176 (the redaction seam holds for the credential classes); unchanged.

**LLR-249** (SR-210; TC-243, `tests/test_loop_provenance.py`, module-tagged).
1. "kitlib/authority.py holds a pure dial comparison": kept ("The shared authority package holds a pure dial comparison"); `test_the_dial_comparison_holds_every_rung_at_or_below_it`.
2. "dial_from_config(table) reads operator_accepts_through from a parsed policy table, an absent or legacy value reading as the most-held rung with no printed warning": kept, with what the code does written out ("a rung or DevStg-Below is taken as written, and an absent, wrong-typed, legacy or unrecognised value reads as the most-held rung, with no printed warning"); `test_the_dial_is_read_from_a_parsed_policy_and_fails_toward_most_held` (every rung and DevStg-Below read as written; no table, a non-table, an ordinal, a lower-cased rung, the retired key and none each the most held; nothing printed), `test_a_commit_with_no_dial_is_judged_most_held_and_warns_nothing`.
3. "holds_under(dial, rung) compares on the ladder": kept, written out ("holds a rung for an operator when the rung sits at or below the dial on the ladder, never under DevStg-Below, and always when the dial or the rung is not one it recognises"); `test_the_dial_comparison_holds_every_rung_at_or_below_it` (every pair on the ladder, DevStg-Below, an unknown rung, a lower-cased dial, no rung).
4. "ACCEPTANCE_RUNGS and the spine rung map move there and agent_common re-exports them": kept ("The off-spine and spine rung maps live beside the comparison, and the shared coordinator library re-exports those same tables rather than keeping a copy"); `test_the_rung_map_names_every_off_spine_status_registry` (the two tables identical objects).
5. "committed_status_moves(root, rev) lists status moves between rev and its first parent across the spine and off-spine registries": kept ("A commit's status moves are listed ..."); `test_each_loop_commit_that_changed_a_held_status_is_reported_once`; "the needs file's needs and stakeholders each once although both tiers are read from the one file" added (IF-196's form): `test_needs_and_stakeholder_statuses_are_held_at_the_needs_rung`.
6. "check_trajectory.loop_held_status_findings visits every non-merge commit reachable from trunk, lane commits included, once each": kept and narrowed to the code ("The trajectory check visits every non-merge commit the checked-out history reaches, lane commits merged into it included"; it walks the checked-out history, which on trunk is trunk's); `test_each_loop_commit_that_changed_a_held_status_is_reported_once` (the trunk commit and the merged lane commit each once).
7. "a merge commit is skipped because its changes are those of the commits it merges, each visited on its own": verbatim; same test (the merge commit not reported).
8. "and a root commit is diffed against the empty tree": verbatim; `test_a_root_commit_is_compared_with_the_empty_tree`.
9. "For each commit carrying the loop trailer it judges the moves against the dial in that commit's own policy file": verbatim; `test_raising_the_dial_later_does_not_change_an_earlier_verdict`, and the first test (a person's commit not reported).
10. "each hit is one advisory naming the commit, the row and the rung": verbatim; the first test.
- Added: "and the advisories leave the trajectory check's exit code unchanged": the first test (the check exits 0 with the advisories on its error stream).
- Rule 3: SR-210 (each trailer commit changing a held status one advisory naming commit, row and rung; judged against that commit's own dial); nothing beyond it.

#### F6, the acceptance record, the snapshot and re-acceptance model, and observations

A test named bare sits in the row's own test case's module; "file-level" is
the module's `Implements` tag (answer 3). "Verbatim" means the words are
unchanged; "kept" means kept in contract terms with code names removed.

**LLR-234** (SR-199; TC-229, `tests/test_observation_record.py`, module tag).
Title and rationale unchanged (clean).
1. "A kitlib module that imports no sibling script": kept ("one module of the shared helper package, which imports no sibling script, only the standard library and the package's own modules"); no test drove it, `test_the_record_module_imports_only_the_standard_library_and_its_package` added. "in the pattern of kitlib/evidence.py" dropped: a pointer to a sibling module, not an obligation.
2. "One TOML file per record under docs/test/observations/, named <TC id>.<observed-at in UTC, colon-free>.toml, so records written on different lanes never collide": kept ("in the observations directory beside the test-case registry, named by its test case's id and its observation instant in UTC with the colons removed"); `test_the_record_name_carries_the_case_and_a_colon_free_utc_instant`, `test_the_record_declares_its_six_fields_and_two_outcomes` (the directory).
3. "FIELDS = (tc, outcome, observed_at, provenance, expires, judged)": kept as the six fields named in words, "each written as text" added from the reader's rule; `test_the_record_declares_its_six_fields_and_two_outcomes`, `test_a_bare_toml_datetime_is_not_the_canonical_form` (a field not written as text is no record).
4. "OUTCOMES = (pass, fail)": kept ("the outcome is pass or fail"); `test_both_outcomes_parse`, `test_an_outcome_outside_pass_and_fail_parses_to_nothing`.
5. "`judged` is the inputs digest and is the empty string for a test case declaring no inputs": kept; `test_an_empty_judged_digest_is_valid`.
6. "parse_utc accepts only the canonical form YYYY-MM-DDTHH:MM:SSZ": kept ("Both instants are read only in the one canonical UTC form"); `test_parse_utc_accepts_only_the_canonical_form`.
7. "parse(text) returns None unless every field is present, observed_at and expires parse through parse_utc, expires is not earlier than observed_at, provenance is non-empty after trimming, and outcome is in OUTCOMES, so a truncated or hand-mangled file is never a result": kept ("A text is a record only when ..."); `test_a_record_missing_any_one_field_parses_to_nothing`, `test_a_record_cut_off_mid_file_parses_to_nothing`, the two canonical-form tests, `test_an_expiry_earlier_than_the_observation_parses_to_nothing`, `test_an_empty_or_whitespace_provenance_parses_to_nothing`.
8. "read_records(root) skips any name with a leading dot, which is the temporary name write_atomic writes before os.replace": kept ("The directory reader never reads a file whose name starts with a dot, which is the temporary name the atomic write uses before its replace"); `test_a_leading_dot_file_is_never_read`.
9. "write_atomic retries a Windows PermissionError on the replace a bounded number of times, then raises": kept ("a replace refused with a permission error, as Windows refuses one while another process holds the target, is retried a bounded number of times and then raised"); the two write tests.
10. "latest(records, tc) returns the newest record by observed_at": kept; `test_latest_returns_the_newest_record_by_observation_time`.
- Added (IF-214): "a file read from the directory is a record only under the name its own test case and instant give it, so a whole record saved under any other name is read but evidences nothing": `test_a_whole_record_under_any_other_name_is_never_a_result`, `test_the_name_a_record_must_carry_is_the_stated_reason`; "The reason a text is not a record, a wrong name included, is stated": `test_the_reason_a_text_is_not_a_record_is_stated`, `test_the_name_a_record_must_carry_is_the_stated_reason`; "each record read carries the name of its file": `test_a_file_that_does_not_parse_is_read_but_is_never_a_result` (the `file` cell); "no reader raises on a file that is not a record, and an absent directory reads as no records": the same test, `test_no_directory_reads_as_no_records`.
- Added (IF-315): "The atomic write judges nothing about the text it is given, so a writer of any file another process may read at any moment takes it: it writes the text as UTF-8 with LF line ends to that temporary name beside the target and puts it in place with one replace, so a reader sees the old file or the new one": `test_the_write_takes_any_text_as_utf8_with_lf_line_ends` (new), `test_the_write_retries_a_refused_replace_and_then_succeeds`; "the temporary file is removed whenever the write fails": an assertion added to `test_the_write_raises_after_its_bounded_retries_and_leaves_no_readable_record`.
- Rule 3: SR-199 asks a partly written record never read as a result and the fields recorded; the write's generality is a mechanism detail and adds no obligation beyond the record's.

**LLR-235** (SR-199; TC-230, `tests/test_observation_writer.py`, module tag, a slow module).
1. "record_observation.py --tc TC-### --outcome pass|fail --by <provenance> [--expires <UTC>]": kept ("one command taking the test case, the outcome (pass or fail) and the provenance, with an optional expiry", the optional root added from the command line); the module's command tests.
2. "resolves the test case from the registry and refuses an undeclared test case or one that is not an observation test case, an outcome outside OUTCOMES, a missing provenance": kept; `test_the_writer_refuses_and_writes_nothing` (undeclared, the template example, automated, outcome, no or blank provenance).
3. "and an expiry later than observed_at plus the case's max_age": kept ("the case's lifetime"); `test_an_expiry_later_than_the_lifetime_allows_is_refused`.
4. "with no --expires it writes observed_at plus max_age": kept; `test_with_no_expiry_given_the_record_expires_after_the_cases_lifetime`.
5. "inputs_digest(root, inputs) folds each declared input in declared order as name, NUL, SHA-256 of its LF-normalized bytes, the fold kitlib/stage uses": kept ("the fold the stage fingerprint uses"); `test_the_record_carries_the_digest_of_the_declared_inputs`, `test_the_inputs_digest_ignores_line_endings_and_follows_content`, `test_the_order_of_the_declared_inputs_is_part_of_the_digest`.
6. "a registry row id is digested as that row's cells as the carrier reads them": kept, widened in words to what the code reads ("of any tier a registry holds, the needs and the work items included, ... as its reader reads them"); `test_a_registry_row_id_is_digested_from_that_rows_cells`, `test_every_registry_tiers_row_id_is_digested_from_that_rows_cells`, `test_the_probes_are_exactly_the_tiers_the_writer_resolves`.
7. "The writer calls write_atomic and never opens the test-case registry for writing": kept ("puts the record in place through the record's atomic write ... and never opens the test-case registry for writing"); every command test (the `_record` helper asserts the registry's bytes unchanged).
8. "bootstrap.MAPPING ships the script and the kitlib module": kept ("The kit's scaffold ships the writer and the record's module"); `test_a_fresh_scaffold_receives_the_writer_and_the_record_module`.
9. "the directory is not a declared stage input, so recording a sample never makes the stage's fingerprint or the release evidence stale": verbatim; `test_recording_a_sample_leaves_the_fingerprint_and_the_binding_unchanged`.
- Added (IF-215): "a case declaring no usable lifetime" refused: the `no-lifetime` case; "it judges the record by the record's own reader before writing it, so an expiry not in the canonical form is refused too": `test_an_expiry_in_a_form_other_than_canonical_utc_is_refused`; "it refuses a case declaring an input outside the repository, naming the input": `tests/test_rejudge.py::test_an_input_outside_the_repository_is_never_hashed` (tagged TC-230); "Each refusal prints one line on standard error that opens with the writer's name and the word REFUSED, writes nothing and exits 1": `test_the_writer_refuses_and_writes_nothing` (assertions added: exit 1, the line's opening); "exits 0": the writing tests; the digest's "empty string for a case declaring none": `test_a_case_declaring_no_inputs_judges_the_empty_digest`; "a declared directory folding each file under it by its relative name": `tests/test_rejudge.py::test_a_directory_link_to_itself_is_harmless` (a file under the declared directory moves its digest; tagged); "a fixed token standing for a row the tier does not hold": `test_every_registry_tiers_row_id_is_digested_from_that_rows_cells` (the absent digest before the probe); "a link, or anything reached through one, and a path outside the repository are never read, so a change to a link's target or to that path moves nothing": `tests/test_rejudge.py::test_a_committed_link_is_not_content`, `::test_a_committed_symlink_leaving_the_repository_is_never_read`, `::test_a_checked_out_symlink_leaving_the_repository_is_never_read`, `::test_an_input_outside_the_repository_is_never_hashed` (all tagged TC-230).
- Rule 3: SR-199 asks a malformed or out-of-policy record refused when written, writing never editing the test case, and the digest of the declared inputs; the refusal line, the exit and the digest's cases decompose those.

**LLR-239** (SR-202; TC-234, `tests/test_accepted_risk.py`, module tag; TC-500). Every word verbatim but: "its accepted_risk is non-empty" reads "its accepted-risk cell is non-empty", and "other than status and accepted_risk" reads "other than its status and accepted-risk cells" (a registry key as a cell name in words); "History too shallow to find the act" gains "or no git history to read at all", and the advisory's could-not-be-read-whole case gains "or with no git to read".
- The recorded clauses keep their tests: the anchor, `test_the_act_that_accepted_it_is_the_anchor`, `test_two_identical_re_acceptances_on_one_day_are_two_acts`; unanchored, `test_a_risk_no_act_names_is_unanchored_and_no_history_is_walked`; the reading, `test_a_need_amended_then_re_accepted_on_its_own_still_reads_unproven`, `test_amending_the_assumptions_own_text_reads_unproven`; the failing record, `test_a_failing_record_added_after_the_act_reads_unproven_whatever_its_timestamp`, `test_a_failing_record_the_act_already_held_does_not_reopen_it`; no clock, `test_advancing_the_clock_by_a_year_changes_nothing`; shallow, `test_a_shallow_clone_missing_the_act_reads_unproven_with_the_reason`; the three wordings, TC-500's three tests.
- Added (IF-217's "or no git"): `test_with_no_git_to_read_there_is_no_anchor_and_the_reason_says_so` (new: no anchor, the reason naming git, the view not "unaccepted", the reading unproven worded as an act not found).
- Rule 3: SR-202's reading; no git is one more history that cannot be read whole.

**LLR-361** (SR-178; TC-400). Link only, the recorded text verbatim: "An act-ledger entry written by a snapshot records `copied` as the non-empty sorted distinct canonical paths of the snapshot registry files that act wrote, and `kept` as the sorted ids of the rows ... it left at a recorded text that differs from live", the legacy entry, the commit-bound and whole-ledger rules state IF-220's two fields (`copied`, `kept`, the field names the file carries, kept as the format's own words); TC-400's named tests.

**LLR-534** (new, SR-140; TC-633). Each clause and its test (all in `tests/test_baseline_snapshot.py` unless named):
- one entry per copying act, the seed included, none for an act copying nothing: `test_each_act_is_a_typed_ledger_entry_naming_what_it_accepted_and_re_accepted` (the seed's entry), `test_an_act_that_copies_nothing_adds_no_ledger_entry`;
- the number one above the highest, two same-day acts two entries: the first test (an assertion added: 1, 2, 3), `tests/test_accepted_risk.py::test_two_identical_re_acceptances_on_one_day_are_two_acts`;
- the ISO day: `test_a_malformed_act_ledger_is_refused_whole` (date missing, not a date, a datetime), `test_a_well_formed_act_ledger_parses_in_file_order`;
- the accepted ids, needs and stakeholders among them: the first test, `tests/test_snapshot_readers.py::test_an_accepted_stakeholder_is_recorded_by_the_act_that_accepts_it`;
- the re-accepted ids: the first test;
- the verdict only when named: `test_a_ledger_entry_may_name_the_verdict_that_ruled_it`;
- refused whole on any fault, no partial read: `test_a_malformed_act_ledger_is_refused_whole` (every defect case);
- the act refused naming the ledger before any byte moves: `test_a_malformed_ledger_refuses_the_act_before_the_record_moves`;
- the integrity check reports it: `test_a_malformed_ledger_REDS_A_REAL_STRICT_INTEGRITY_RUN`;
- no anchor through it: `tests/test_accepted_risk.py::test_a_malformed_act_ledger_in_history_refuses_rather_than_guesses`;
- the prose stamp nothing parses: the first test ("Nothing parses it").
- Rule 3: SR-140's acting reviewer is read from the act naming a row; the entry's id lists are that record, numbered so the latest act is the reader's. TC-633 verifies SR-140 and LLR-534 and promises only what those ten tests assert.

**LLR-173** (SR-140; TC-167, `tests/test_baseline_snapshot.py`, module tag). Every recorded word verbatim; one sentence added after the refusals.
- The recorded clauses keep TC-167's tests (its method's (a) to (f) arms, file level and by name).
- Added (IF-125's and IF-126's read-only promise): "No generated view writes the record: the views read it, so a regeneration never erases the lag between the record and live that they exist to show": `test_regenerating_every_view_leaves_the_record_byte_for_byte` (round 1's driven replacement of the grep pin) (new, a grep over every generator, the view renderers and the read models, as the seed pin is).
- Rule 3: SR-140's record rides only its act; within it.

**LLR-245** (SR-207, SR-228; TC-240, `tests/test_baseline_snapshot.py`, module tag). Every recorded clause verbatim but three edits:
1. "An act writes the copy of each registry in its scope from the previous copy and the live registry, row by row": verbatim, with ", and returns the paths of the copies it wrote" appended; `test_a_named_ref_copies_EXACTLY_its_registry` (the returned paths).
2. The routed trace cells' parenthesis (`SN-Refs`, `Boundary-Refs`, `Constrains`, `SR-Refs`, `Verifies`, in backticks) restated in words as the adjudicated links LLR-484 names them; `test_unclaimed_rows_and_silent_trace_cells_follow_live_but_a_routed_link_waits`, `test_a_row_whose_constrains_link_alone_moved_is_KEPT_until_an_act_names_it`.
3. "The re-accept option takes comma-separated row ids of the compared tiers": verbatim; `test_parse_reaccepts_reads_comma_joined_row_ids_of_compared_tiers`.
- Added (IF-123's scope): "Its scope is each registry its accepts option names, each registry holding a row its re-accept option names, and each registry in which a row moved into an acceptance claim or arrived already claiming one; a de-acceptance, or an amendment that moved no status, puts no registry in scope, and every registry outside the scope keeps its copy's bytes": `test_a_FLIP_authorises_ITS_OWN_row_and_no_other`, `test_an_explicit_ACCEPTS_ref_authorises_it_and_is_RECORDED`, `test_a_named_ref_copies_EXACTLY_its_registry`, `test_a_spine_flip_LEAVES_the_offspine_snapshot_bytes_UNTOUCHED`, `test_a_DEACCEPTANCE_cannot_authorise_an_unrelated_accepted_amendment`, `test_a_registry_WRITTEN_for_another_reason_keeps_its_unnamed_amendments`; "The seed, a re-seed over a standing record and the repair of a record that does not read each have every registry in their scope": `test_the_SEED_still_copies_the_WHOLE_tree`, `test_a_RESEED_over_a_standing_record_keeps_its_drifted_rows`, `test_an_UNREADABLE_record_takes_no_reaccepts_either` (the repair writes the copy from live).
- Added (IF-123's options): "The accepts option names one or more registries, each paired with the reference the act's stamp records for it": `test_accepts_format_and_parse_share_one_multi_registry_syntax`, `test_an_explicit_ACCEPTS_ref_authorises_it_and_is_RECORDED`; "before any copy an id that no live row of a compared tier carries and the record does not hold is refused, naming it, and so is any re-accepted id on the seed, a re-seed or a repair": `test_a_reaccepted_id_that_names_NO_row_is_refused`, `test_a_SEED_takes_no_reaccepts_and_names_no_phantom_row`, `test_an_UNREADABLE_record_takes_no_reaccepts_either`.
- Rule 3: SR-207 asks an act to write the rows it names and leave the rest as recorded; the scope and the refusals bound what an act may write. Within it.

**LLR-273** (SR-178, SR-146; TC-271, `tests/test_snapshot_readers.py`, `tests/test_adjudicate_brief.py`). Title and rationale unchanged (clean).
1. "baseline_snapshot.registry_stamps(root) returns (registry, short rev, date) for each registry the record holds a committed copy of, from stamp(root, registry)": kept ("The record's stamp read gives, for each registry the record holds a committed copy of, the registry, the short id of the commit that last wrote that copy and its date"); `test_the_operators_brief_and_open_items_name_each_registrys_own_copy`.
2. "The re-acceptance brief's baseline lines (trace._baseline_lines) name each such copy and its commit, every line carrying the derived-stamp prefix the freshness check drops": kept, the function unnamed; the same test (the `_Baseline:` lines).
3. "the open-items view lists the same pairs": kept ("the operator's open-items view"); the same test.
4. "reaccept_model's entries carry `baselines` (trace._spine_stamps), the stamp of each spine registry's own copy, with `baseline` the requirement registry's": kept ("each entry of the acceptance model carries the stamp of each spine registry's own copy, the requirement registry's standing as the entry's baseline"); the same test, the entry's own baseline by an assertion added (`entry["baseline"] == seeded`).
5. "the off-spine census counts rulings since each registry's own copy": verbatim; no test drove it, `test_the_off_spine_census_cites_the_rulings_since_each_registrys_own_copy` added (tagged TC-271).
6. "the first-acceptance brief's anchor (_copy_stamp_lines, shared with the amendment brief) names the commit of each registry the act copies": kept ("in the lines it shares with the amendment brief"); `tests/test_adjudicate_brief.py::test_the_first_acceptance_anchor_names_the_copied_registrys_own_copy`.
- Nothing added beyond the census test. Rule 3: unchanged meaning under SR-178 and SR-146.

**LLR-271** (SR-178; TC-269, TC-448). Link only, the recorded text verbatim: "The one owing rule returns, for each row of a tier owing an act, its id, why, its moved cells and the row ... its general form applies it to any ordered set of tiers" states IF-123's owing call and IF-126's needs read; "The operator's open-items page lists the same owing need and stakeholder rows as the re-acceptance brief" is IF-126's reader; TC-269's seven and TC-448's tests by name.

**LLR-158** (SR-178; TC-153, TC-331). Title unchanged. The recorded `detail`, clause by clause:
1. "An acceptance that records what it blessed by COPYING the registries needs no canonical text to hash, no separator ... and no second exclusion list, so no digest engine sits behind this row": kept ("so no digest engine sits behind the comparison basis", capitals dropped); the basis's shape: `tests/test_baseline_drift.py` (TC-153), `tests/test_record_rows.py` (the split by name).
2. "the comparison basis is discharged by split_changed_cells(csv_path, id_col, head, row) -> {accepted, traced}": kept ("one comparison of a row's two sides, which takes a registry, its id column and the row's before and after and returns the accepted cells and the traced cells that differ, each with its before and after"); `tests/test_baseline_drift.py::test_a_accepted_cell_moving_under_an_accepted_row_is_DRIFT`, `::test_a_TRACED_cell_moving_is_NOT_drift`.
3. "the id column and Status are excluded STRUCTURALLY - ... -": verbatim but "the status cell"; `tests/test_baseline_drift.py::test_status_itself_is_never_the_amendment`.
4. "the remainder is split by spine_cell_class, the SAME classifier the amend-without-flip guard reads, so the two can never disagree about what normative means": kept ("the one cell classifier"); `tests/test_acceptance_record.py::test_the_cell_split_tables_still_cover_both_halves` (tagged TC-153).
5. "It is PUBLIC for exactly one reason: baseline_snapshot.is_drifted reads it as the drift basis (LLR-173), so the snapshot comparison and the staged-amendment guard are one rule with one home rather than two rules that agree until they do not": NARROWED to what the code does (see section 6): "It is shared so that the record's drift read (LLR-173) and every other reader of what changed on a row apply the one rule the staged-amendment guard applies"; `tests/test_acceptance_record.py::test_the_checker_re_exports_the_same_objects_not_copies` (tagged TC-153), `tests/test_baseline_drift.py` (TC-153).
6. "_ACCEPTED_TEXT names the one Status value whose row TEXT is accepted (Accepted - ...) and requires the SAME value on both sides, so prose rewritten under an Accepted row is never invisible": kept ("A row is an amendment only when both its sides read the one status whose row text is accepted ... the same on both sides"), "a row whose status moved is a deliberate call the walk does not second-guess" made explicit from the code beside it; `tests/test_trajectory_staged.py::test_staged_spine_amend_without_flip_warns`, `::test_staged_spine_amend_with_a_status_move_is_silent` (both tagged), `tests/test_baseline_drift.py::test_a_row_below_acceptance_can_never_be_drifted`.
7. "It returns the before/after PAIRS a brief has to render anyway, which is why it replaced a hash rather than being wrapped by one": verbatim but capitals; `tests/test_trajectory_staged.py::test_staged_spine_amendments_expose_the_traced_half_for_adjudication` (tagged).
8. "Needs are compared row by row through the same basis, their accepted and traced cells split like every other tier's": verbatim; `tests/test_trajectory_staged.py::test_an_accepted_needs_amendment_is_recorded_and_warned` (TC-153).
9. "ONE TWO-TREE WALK feeds every reader that asks what a spine delta did: _spine_row_sides pairs each row's before and after side once, and four consumers read it - staged_spine_amendments (...), staged_acceptance_acts (...), staged_drafted_rows (...) and lane_acceptance_refusal (...)": kept, the four named as readers ("the amendment reader", "the acceptance-act reader", "the drafted-row reader", "the lane's acceptance refusal"), "a new row never among them" made explicit; `tests/test_trajectory_staged.py::test_staged_spine_new_row_and_status_only_flip_are_silent`, `::test_a_status_flip_into_accepted_is_read_as_an_acceptance_act`, `::test_a_row_born_accepted_is_read_as_an_acceptance_act`, `::test_born_and_withdrawn_drafted_rows_reach_first_acceptance_not_refusal`, `::test_the_lane_refusal_names_every_act_and_the_snapshot_write` (all tagged).
10. "The walk is shared rather than copied so that the set one reader EXEMPTS is the set another REPORTS, MINUS the de-acceptances: ...": kept (capitals, "Accepted to Drafted"); `test_born_and_withdrawn_drafted_rows_reach_first_acceptance_not_refusal`.
11. "Subject to that one subtraction, an acceptance act is invisible to the amendment reader by construction, and a row that no reader saw is unrepresentable": verbatim; `test_staged_spine_amend_with_a_status_move_is_silent`, `test_a_status_flip_into_accepted_is_read_as_an_acceptance_act`.
12. "The per-row judgement is stated once, in _acceptance_act, so the flip arm and the born arm are read side by side ...": kept, the function unnamed; the flip and born tests.
13. "UNREPRESENTABLE WITHIN A DECLARED BOUND, ... the walk's universe is a PARAMETER over two declared sets, not one set every reader shares": verbatim but capitals; `tests/test_acceptance_record.py::test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses` (TC-153).
14. "SPINE_CSVS is the THREE registries whose rows carry an id column and an accepted text - ... - and is the walk's default, so staged_drafted_rows, and the first-acceptance mint over it, read exactly it": kept ("The spine set", "the drafted-row reader"); the same test (the three, in order).
15. "ACCEPTANCE_ACT_CSVS is those three PLUS stakeholder-needs and the assumptions registry's two tiers ..., and staged_acceptance_acts passes it, so the merge slot requires each acceptance act, including one on a need, to have a recorded verdict that judges its own rows": kept ("The acceptance-act set is those three plus the needs registry's need tier and the assumptions registry's two tiers"); `tests/test_acceptance_record.py::test_no_snapshotted_tier_can_go_unseen_by_the_acceptance_rung` (tagged), TC-331 `tests/test_integrate_admission.py::test_an_in_lane_act_whose_verdict_judged_other_rows_is_refused`.
16. "The need tier is inside because it carries the same status vocabulary and every acceptance act requires the same independent verdict": verbatim; the same pin test.
17. "An unreadable claimed frontmatter is refused by name at the merge slot and at partial close rather than read as an unscoped lane; a lane that records no scope is judged only by its acted rows and copies, with no `Adjudicates` wording": verbatim but the backticks; TC-331 `tests/test_integrate_admission.py::test_unreadable_claimed_frontmatter_is_refused_at_the_acceptance_rung`, `tests/test_handback.py::test_an_unreadable_claim_is_never_closed_early`, `tests/test_integrate_admission.py::test_an_act_free_lane_with_an_empty_scope_is_admitted`, `::test_a_bounded_lane_writing_only_the_snapshot_is_refused`.
18. "AMENDMENT_CSVS is an alias of ACCEPTANCE_ACT_CSVS rather than a second list, and staged_spine_amendments passes it, so the amend-without-flip warn and the intake amendment mint ... cover the need, assumption and surrogate tiers beside the three; the warn's Hat-Refs arm stays structurally silent on those three tiers, none of which carries Hat-Refs": kept ("The amendment reader walks the acceptance-act set itself rather than a second list", "warning"); `test_the_amendment_walk_covers_every_tier_an_acceptance_act_blesses` (the alias), `tests/test_trajectory_staged.py::test_hat_refs_arm_is_silent_on_a_tier_that_carries_no_such_column` (tagged beside TC-198).
19. "The mint additionally drops records the merged range already settled under LLR-364, while the pre-commit warn reads the unfiltered walk because it runs before any act": verbatim ("warning"); the pointer is LLR-364's (TC-403's `tests/test_intake_settled.py`); the warning's unfiltered read, `test_staged_spine_amend_without_flip_warns`.
20. "The three registries a snapshot anchors that no acceptance reader walks - interfaces, external, components - are listed in OUTSIDE_THE_ACCEPTANCE_ACT: off-spine, ...": kept ("are listed apart as outside the acceptance act"); `tests/test_acceptance_record.py::test_an_off_spine_status_flip_is_not_the_act_this_rung_refuses`, `::test_no_snapshotted_tier_can_go_unseen_by_the_acceptance_rung` (both tagged).
21. "The two lists are pinned as one exhaustive, disjoint statement, SNAPSHOTTED == ACCEPTANCE_ACT_CSVS + OUTSIDE_THE_ACCEPTANCE_ACT, against baseline_snapshot.SNAPSHOTTED's eight": kept ("against the record's eight registries"); the pin test.
22. "A tier added to the snapshot therefore lands on one side or the other by a deliberate edit, and cannot reach no acceptance reader at all": verbatim ("the record"); the pin test.
- `rationale`: one phrase scrubbed, "a file a human can open and `git diff`" reads "a file a human can open and compare with live by any diff tool"; every other word verbatim.
- Added (IF-091): "between two trees its caller names, so the same walk answers the index against the checked-out commit and one commit against another": `tests/test_trajectory_staged.py::test_staged_spine_amendments_read_a_commit_range_not_only_the_index` (tagged); "Where git cannot answer, the walk yields nothing, so the three row readers return no rows rather than raising": `tests/test_trajectory_staged.py::test_the_walks_readers_return_no_rows_where_git_cannot_answer` (moved there in round 1) (new, tagged TC-153).
- Rule 3: SR-178's one definition of movement, the id and status excluded and the remainder split; the walk's readers and sets decompose it. Nothing beyond it.

**LLR-359** (SR-178, SR-208; TC-398, TC-461). Every recorded word verbatim; one phrase added to the first sentence: "and written as sha256: and the 16 lowercase hex characters the Done-when blessing's digest is cut to" (IF-129's form); TC-461 `tests/test_acceptance_record.py::test_the_text_digest_takes_its_width_from_the_done_when_digest`, TC-398 `tests/test_held_status.py::test_the_digest_has_the_done_when_shape`. Rule 3: the digest's shape; nothing beyond SR-178 or SR-208.

#### The builder's joins on D2's rows

**LLR-166** (SR-147; TC-160; F4's amendment above). One sentence added after
the table clause, for IF-021 and IF-161 (F1's proposal):
- Added: "In the TOML carrier each row is its own table inside the tier's table, keyed by the row's id, so an id written twice does not parse": `tests/test_spine_carrier.py::test_a_duplicate_id_is_a_PARSE_error_not_a_check` (tagged TC-160 by F4: a requirement table declared twice refuses the load with "does not parse"), with the row's existing "refuses, naming the file, when the file exists and will not parse".
- With it, the row states IF-021's and IF-161's reading: the id-keyed TOML, one table per row, rows handed back under the registries' own column names, an absent key absent rather than empty, the example rows left out where the caller asks, the legacy carrier resolved when no TOML file exists and both refused. Parts it does not state, each another row's: IF-021's typed reference list (LLR-382's cell text, which the row cites) and the tiers joined by id into the traceability graph (LLR-001's); IF-161's cell list (each tier's declared schema, LLR-404's refusal of an undeclared key) and "the report beside it is never part of the registry" (form).
- IF-178 (F3's proposal): F4's text already states it, "it resolves to none when neither exists, and is REFUSED, rather than picked by precedence, when both exist", driven by `test_resolve_names_the_live_carrier_under_either_suffix_or_none` and `test_BOTH_homes_at_once_is_refused_rather_than_resolved`. A link only.
- Rule 3: SR-147, the one carrier and its reader; within it.

**LLR-393** (SR-168; TC-455; F4's amendment above). A link only beyond F4's
amendment, for IF-051 (F1's proposal). The words: "maps every rung of the
stage ladder ... to the tiers whose in-work rows hold the repository at that
rung", "putting any one named tier in work returns the rung the table names
for it" and F4's loader sentence ("returns ... what each tier the table names
holds ...; with them come the need tier's drafted set and whether the
boundary frame's registry and the component registry exist, and every
example row is left out") state the registries read as maturity evidence:
each tier's rows, examples dropped, and an absent registry told apart from an
empty one. TC-455 `tests/test_spine_rules.py::test_the_loader_returns_every_tier_but_the_evidence_record_without_examples`,
`::test_each_tier_in_work_holds_the_rung_rung_tiers_names`,
`::test_rung_tiers_covers_the_ladder_and_every_input_spine_stage_reads`. The
status vocabulary's three predicates (Drafted, Accepted, Founded) are
LLR-197's (not linked). Review round 1 (section 7, finding 8) wrote into
LLR-393 how each status reads: Drafted in work, Accepted settled, Founded
settled on every tier but the boundary frame, in any letter case.

**LLR-358** (SR-246; TC-397). A link only, the recorded text verbatim (it
names no code; `the index:` and `commit <sha10>:` are the prefixes the
judgement prints). For IF-308, CMP-006's at the plan's measure and CMP-008's
since WI-1045 (section 6, item 3): "the commit judgement reads all four spine
tiers at both trees from the first listed carrier ..., compares the current
tree with each comparison parent, and returns a parent-first finding only
when its child or parent status moved against at least one parent", the two
prefixes, "It returns a refusal when it cannot list the relevant difference
or cannot read or parse a current-side carrier, counts every resulting status
as moved when a comparison-side carrier cannot be read or parsed, and treats
an absent current-side carrier as no rows ...", "no parent-first refusal for
a true first commit, a tree that changes no spine carrier, or a commit that
moves neither relevant status" and "The staged check applies it to the staged
tree against its current parent and the merge parent, the lane-commit walk
applies it to every lane commit against every commit parent" state the two
calls and the tiers they read. Driven by TC-397's tests by name
(`tests/test_parent_first.py::test_a_commit_side_registry_that_cannot_be_read_or_does_not_parse_is_refused_by_name`,
`::test_a_diff_git_cannot_produce_is_a_refusal_not_a_skip`,
`::test_a_parent_side_that_does_not_parse_counts_every_status_as_moved`,
`::test_a_tier_absent_on_the_commit_side_supplies_no_rows`,
`tests/test_parent_first_git.py::test_each_line_names_its_tree_before_the_relationship`,
`::test_a_lane_merge_commit_is_judged_against_every_parent`,
`::test_the_first_commit_is_not_judged`, `::test_a_commit_touching_no_registry_is_not_read`
and the rest). TC-397 names IF-308 and verifies SR-246 beside LLR-358, so the
name is no repeat. Rule 3: unchanged meaning under SR-246.

## 5. Acts owed to sittings D1 and D2

Amended accepted rows keep `Accepted` and show as drift; "routed" marks the
`constrains` cell (and, on two rows, the requirements cell), a routed traced
change. New rows are `Drafted` and owed a first acceptance. Brief size,
estimated against slice 3's 48 rows composing to 298K characters (the rows'
recorded and current text and about 1.1K characters for each linked
interface's form): D1 about 176K, D2 about 220K, both together about 396K,
at the limit of one sitting's 400K, so the two sittings the plan expects.

**Sitting D1**

| Row | Pass | Accepted cells amended | Routed traced change |
|---|---|---|---|
| LLR-288 | F1 | `detail` | `constrains` IF-054, IF-073, IF-265, beside slice 3's IF-264 |
| LLR-299 | F1 | `detail`, `rationale` | `constrains` IF-073 |
| LLR-388 | F1 | `detail` | `constrains` IF-023; `sr_refs` gains SR-157 |
| LLR-136 | F1 | `detail` | `constrains` IF-079, IF-159, IF-078, IF-092 |
| LLR-071 | F1 | `detail` | `constrains` IF-059 |
| LLR-039 | F1 | `detail` | `constrains` IF-033, beside slice 1's IF-012, IF-149 |
| LLR-033 | F1 | `detail` | `constrains` IF-034, beside slice 1's IF-018 |
| LLR-014 | F1 | `detail` | `constrains` IF-031, beside slice 2's IF-004, IF-147, IF-167 |
| LLR-001 | F2 | `detail` | `constrains` IF-001, IF-145, IF-146, IF-166, IF-089 |
| LLR-002 | F2 | `detail` | `constrains` IF-042, IF-145 |
| LLR-263 | F2 | `detail` | `constrains` IF-233 |
| LLR-058 | F2 | `detail` | `constrains` IF-176, IF-054, beside slice 3's IF-071, IF-085, IF-171, IF-172 |
| LLR-362 | F2 | none | `constrains` IF-101 |
| LLR-363 | F2 | none | `constrains` IF-101 |
| LLR-186 | F2 | `detail`, `rationale` | `constrains` IF-050, IF-165; `sr_refs` gains SR-049 |
| LLR-286 | F2 | `detail`, `rationale` | `constrains` IF-257, IF-258 |
| LLR-199 | F2 | `detail` | `constrains` IF-142, beside slice 1's IF-139, IF-140 |
| LLR-526 | F2 | first acceptance (new, `Drafted`) | `constrains` IF-101 |
| TC-624 | F2 | first acceptance (new, `Drafted`) | none |
| LLR-034 | F3 | `detail` | `constrains` IF-009 |
| LLR-035 | F3 | `detail` | `constrains` IF-056, IF-082, IF-083, IF-084, IF-024 |
| LLR-160 | F3 | `detail` | `constrains` IF-177 |
| LLR-069 | F3 | `detail` | `constrains` IF-060, IF-152, IF-153, IF-057 |
| LLR-023 | F3 | `detail` | `constrains` IF-010, IF-150, IF-025 |
| LLR-038 | F3 | `detail` | `constrains` IF-028, beside slice 2's IF-008, IF-072 |
| LLR-078 | F3 | `detail` | `constrains` IF-132 |
| LLR-257 | F3 | `detail` | `constrains` IF-199, beside slice 2's IF-198 |
| LLR-397 | F3 | `detail` | `constrains` IF-316 |
| LLR-016 | F3 | `detail` | `constrains` IF-026, beside slice 2's IF-006 |
| LLR-365 | F3 | none | `constrains` IF-131 |
| LLR-367 | F3 | `detail` (review round 1) | `constrains` IF-310, IF-311, beside slice 3's IF-309 |
| LLR-183 | F7 | `detail` | `constrains` IF-141 |

32 rows: 30 accepted design rows (27 with text amended, 3 link only, each with a routed `constrains` change) and 2 new `Drafted` rows.

**Sitting D2**

| Row | Pass | Accepted cells amended | Routed traced change |
|---|---|---|---|
| LLR-166 | F4 | `detail`, `rationale` | `constrains` IF-102, IF-104, IF-105, IF-106, IF-107, IF-108, IF-109, IF-110, IF-111, IF-112, IF-114, IF-118, IF-119, IF-120, IF-122, IF-133, IF-270, IF-178, IF-021, IF-161 |
| LLR-165 | F4 | `detail`, `rationale` | `constrains` IF-103 |
| LLR-407 | F4 | none | `constrains` IF-103 |
| LLR-393 | F4 | `detail` | `constrains` IF-325, IF-051 |
| LLR-369 | F4 | none | `constrains` IF-312 |
| LLR-531 | F4 | first acceptance (new, `Drafted`) | `constrains` IF-103 |
| TC-629 | F4 | first acceptance (new, `Drafted`) | none |
| LLR-219 | F5 | `detail` | `constrains` IF-190 |
| LLR-223 | F5 | `detail` | `constrains` IF-190, IF-201 |
| LLR-233 | F5 | `detail` | `constrains` IF-200 |
| LLR-250 | F5 | `detail` | `constrains` IF-208 |
| LLR-252 | F5 | `detail` | `constrains` IF-208 |
| LLR-238 | F5 | `detail` | `constrains` IF-216 |
| LLR-243 | F5 | none | `constrains` IF-216, IF-231 |
| LLR-244 | F5 | none | `constrains` IF-231 |
| LLR-240 | F5 | `detail` | `constrains` IF-226 |
| LLR-213 | F5 | `detail` | `constrains` IF-180 |
| LLR-274 | F5 | `detail` | `constrains` IF-252 |
| LLR-205 | F5 | `detail`, `rationale` | `constrains` IF-314 |
| LLR-249 | F5 | `detail` | `constrains` IF-195, IF-196 |
| LLR-234 | F6 | `detail` | `constrains` IF-214, IF-315 |
| LLR-235 | F6 | `detail` | `constrains` IF-215 |
| LLR-239 | F6 | `detail` | `constrains` IF-217 |
| LLR-361 | F6 | none | `constrains` IF-220 |
| LLR-173 | F6 | `detail` | `constrains` IF-123, IF-124, IF-125 |
| LLR-245 | F6 | `detail` | `constrains` IF-123 |
| LLR-273 | F6 | `detail` | `constrains` IF-126 |
| LLR-271 | F6 | none | `constrains` IF-123, IF-126 |
| LLR-158 | F6 | `detail`, `rationale` | `constrains` IF-091, IF-129 |
| LLR-359 | F6 | `detail` | `constrains` IF-129 |
| LLR-534 | F6 | first acceptance (new, `Drafted`) | `constrains` IF-220 |
| TC-633 | F6 | first acceptance (new, `Drafted`) | none |
| LLR-358 | builder | none | `constrains` IF-308 |

33 rows: 29 accepted design rows (22 with text amended, 7 link only, each with a routed `constrains` change) and 4 new `Drafted` rows.

The 25 accepted test cases whose `evidence` gained tests (section 2) changed a
traced cell only: no act owed. No accepted test case's `method` or `expected`
is amended (section 6, item 5).

Both sittings' total: 65 rows (59 accepted design rows and 6 new rows), each new to its sitting.

## 6. For the coordinator, before slice 5

1. **Item 10 answered: LLR-288 is IF-054's and IF-073's row, for their
   open-item half** (a routed link on a row F1 amended for IF-265). Its text
   states that a cited pending or unknown item holds the row blocked and that
   a ruling releases it, which is what both forms carry about open items.
   IF-054's work-item half (soft edges, the fail-closed safety class) is
   LLR-058's, now stated there (the builder's join, F1's proposal), and
   IF-073's citation-integrity rule is LLR-299's, amended by F1; each
   interface has two rows, each stating one part (slice 3's IF-269
   precedent).
2. **IF-075 carried: no row can state the re-accept model as worded.** Its
   two calls are the re-accept model and the assumption model. F7 judged
   LLR-484, the nearest row, and stopped: stating the model's
   first-acceptance arm (a chain listed when any row in it is `Drafted` or
   has no status), its no-record fallback and its empty answer would exceed
   SR-178, whose criterion leaves a row below acceptance unreported. LLR-271
   states the assumption call well (only each row's chain, LLR-240's, and the
   empty list are missing) but was not linked alone, since that would mark
   IF-075 reached while its main call has no row. IF-075 stays reached
   through its naming case TC-161 (verifying LLR-167). The coordinator's
   call, two options: (a) a new `Drafted` row under SR-146 (the briefs'
   evidence) or SR-140, stating the model as the one computation every
   renderer reads, linked to IF-075 beside LLR-271, its test case tagging the
   model tests in `tests/test_trace_briefs.py` and `tests/test_trace.py`; or
   (b) leave IF-075 reached through TC-161 into slice 5 and give it a row at
   LLR-484's or LLR-167's next amendment. Not built: the parent SR is the
   choice the plan leaves open.
3. **IF-308 fell between slices 3 and 4; linked here.** The plan's measure
   (`bba30552f`) counted it among CMP-006's 98 (tier 1, LLR-358). WI-1045
   (merged after slice 3's base `d7e3a57df`) moved the parent-first
   judgement to a CMP-008 module, so slice 3's measure did not see it and
   this slice's base counts it as CMP-008's. LLR-358's recorded text states
   both calls whole, so it is linked here, a link only (section 4); the brief
   asked for CMP-006's 97, and this one row is the builder's addition, owed to
   D2.
4. **The repeat check now reports five names**, all slice 5's strips:
   TC-301's IF-054, IF-073, IF-264 and IF-265 (TC-301 verifies only LLR-288,
   which constrains all four) and TC-253's IF-176 (TC-253 verifies only
   LLR-058). TC-253 and TC-301 are two of the plan's four strip cases (with
   TC-308 and TC-309). IF-176, IF-264 and IF-265 are each named by no other
   case and are not on OI-43's allowlist, so their strips wait for OI-43's
   retirement in slice 5, as the plan says; IF-054 and IF-073 stay named by
   TC-314 (and IF-073 by TC-430, TC-431), each verifying SR-148, which
   constrains nothing, so those names are no repeat.
5. **No accepted test case's text amended** (slice 3's build pattern: the
   new clauses' tests tagged to the row's test case, a traced change). The
   test cases whose `method` and `expected` now state fewer clauses than
   their row: TC-001, TC-002 (LLR-001, LLR-002), TC-014 (LLR-014's budget
   registry sentence), TC-033, TC-153, TC-160, TC-178, TC-181, TC-229,
   TC-230, TC-253, TC-271, TC-299. Several name code (TC-001 "the trace
   suite" and a flag, TC-033 the generator's file, TC-178 a function and a
   constant, TC-229 the atomic write's function). If the coordinator wants
   each case to state every observable, as slice 3's round 1 did for TC-028,
   each is one more amended row for its sitting.
6. **Clauses narrowed to what the code does; none cut.** Each is a MEANING
   change for its sitting, with its code evidence in section 4:
   - D1: LLR-001 does not claim the judging call reads nothing (item 11);
     LLR-136's verify mode reports a reason "when the bytes differ" and three
     design-document pointers drop ("Phase 2a", "§3.2", "Phase 4"); LLR-388's
     error sink "if any" (with none the reader skips silently); LLR-038's
     symbol inventory is public top-level functions, not every public symbol;
     LLR-016's stub list gains the two shapes and the methods the detector
     already flags; LLR-035's refusal is said generically ("a finding"),
     since a duplicated id cannot exist in the spec folder; LLR-183 drops a
     stale count of rationale cells carrying a clause number (eight then, none
     now) and its reader returns the speaks-for values beside the names
     (LLR-251's arm).
   - D2: LLR-166's reader reads the files it resolves, not only resolve's
     existence check; LLR-165 lets the caller choose before the conversion
     whether it writes (not after a loss), reads status from the heading and
     writes no kind; LLR-250's "the requirement a seam answers stays derived
     through its owner" becomes "the relation is never recorded on the
     interface" (SR-211's re-cut rationale's words); LLR-274's console prints
     one line per tier, or none with no advisory; LLR-249's history walk is
     every non-merge commit the checked-out history reaches, not commits
     "reachable from trunk"; LLR-219's vacuity is the code's condition (no
     crossing declared); LLR-223's vacuity sentence is said of the
     classification alone; LLR-158's "public for exactly one reason" reads as
     the record's drift read and every other reader of what changed applying
     one rule.
7. **Rule-3 calls a sitting may raise.**
   - LLR-186 gains SR-049 beside SR-139 (routed): its added exit clauses
     decompose SR-049's criterion ("the freshness check exits nonzero when a
     state change is not reflected in the cached derived value's basis") more
     than SR-139's. The decrease rule's arm of IF-165 is LLR-209's and the
     next phase's printed value LLR-148's, neither restated.
   - LLR-388 gains SR-157 beside SR-166 (routed): SR-166's one parse holds
     its recorded clauses, and the refusals written in for IF-023 report a
     malformed work-registry row naming the file, which is SR-157's
     "work-registry rule violation ... naming the at-fault row".
   - LLR-023's parse mode (exit 1 when a scanned module does not parse) sits
     under SR-070 as artifact integrity: a map that rendered a parse error as
     a summary would pass its freshness check over a tree it could not read.
     The alternative is SR-006 or SR-159 in its requirements cell, a routed
     change not made.
   - LLR-534 sits under SR-140 alone (the acting reviewer is the author of
     the latest act naming the row); SR-178 and SR-202 read the ledger, they
     do not oblige it.
   - LLR-034's added exit sentence says, for the work-item check, that
     warnings do not reach the exit code, which is part 3 of WI-1075's
     protocol, beside its exits 1 and 2, which no WI-1075 row states. Not a
     stop: IF-009's only sensible row is LLR-034. F2 likewise left IF-145's
     "without a strict flag a checking run exits 0" and IF-001's "an absent
     optional registry ... reports clean" to WI-1075's row rather than
     restating them in LLR-001.
8. **Overlaps a sitting may read as one decision** (none states one decision
   twice): LLR-001 and LLR-002 each state one arm of IF-145 (the strict
   check, the integrity floor); LLR-526 states the watermark's read refusal
   and bump, LLR-153 (not touched) that the mint counts from the larger of the
   mark and its sweep; LLR-186 leaves the decrease rule's exit to LLR-209;
   LLR-136 and LLR-388 both state the converter's refusal of a spec under the
   claimed directory, from the converter's row and from the one parse's (both
   before this slice); IF-103 has three rows, one per arm of the migration
   command (LLR-165, LLR-407, LLR-531); IF-123 three (LLR-173 the read side,
   LLR-245 the act's write, LLR-271 the owing rule); IF-190 two (LLR-219,
   LLR-223), IF-208 two (LLR-250, LLR-252), IF-216 and IF-231 share LLR-243
   (the release gate reads the accepted-risk reading); LLR-534 points at
   LLR-361 for the act ledger's copied and kept fields, both linked to
   IF-220.
9. **Parts of a form no linked row states, left to the form or to an
   unlinked row** (each would need a test before a row could say it, or is
   stated by a row not linked, as slice 3 left IF-175's halves):
   - D1: IF-073's table cells, brief-card rendering, ruling sync (LLR-298)
     and cover and follow-up cell (LLR-370); IF-054's priority, exclusive
     and token-estimate defaults; IF-023's frontmatter key list and the
     Deliverable's backward-only rule; IF-031's reference check and the
     default direction; IF-059's "verbatim" (a pipe is escaped, a newline
     flattened); IF-042's id-watermark integrity rules (TC-158 drives them
     against SR-174 directly); IF-050's record format and two reading
     postures (LLR-185's, not linked); IF-257's landing reader (LLR-363's
     use); IF-131's inventory scan (LLR-067), import resolver (LLR-374) and
     contract readers (LLR-398); IF-316's row loaders, implements index and
     dial (LLR-067, LLR-398, LLR-405); IF-177's census reading (LLR-210);
     IF-199's and IF-028's, IF-132's purity.
   - D2: IF-102's tier carrier choice and IF-112's refusing need-text reader
     (LLR-277's; TC-272 names IF-112 for it); each spine-carrier
     constituent's requestor-side handling (its own row's); IF-051's status
     vocabulary's predicates (LLR-197's; how each status reads at the rungs
     is LLR-393's since round 1); IF-190's surrogate, form, advisory, reach and gap rules (LLR-221,
     LLR-224, LLR-228, LLR-227, LLR-214); IF-216's observation-record
     findings (LLR-236, LLR-235) and the accepted risk's binding (LLR-239);
     IF-195's live dial of a chosen tree and IF-196's moves (LLR-246's);
     IF-314's looser-redact comment; IF-315's flush before the replace;
     IF-215's success line and existing-file refusal; IF-123's accepts pair
     refusal and the ledger's id order; IF-091's lane refusal on an
     unreadable record delta (LLR-278, LLR-364 and LLR-358 state the landing
     rules' uses).
10. **Interface rows found stale, not this slice's to amend:** IF-031's
    contract says a budget's references may name a module path, but only a
    requirement or design-row id resolves; IF-034's says each optional
    registry "simply contributes no section", but three sections are always
    written saying they have none; IF-059's "VERBATIM"; IF-001's "printed
    whole" and IF-145's "having still printed every finding" (the console
    cuts each gating class at ten lines and prints no gating finding without
    a strict flag); IF-089's "does no I/O" (item 11); IF-146 lists the status
    section both unconditionally and as flag-gated; IF-009's "2 on usage or
    environment" (an unreadable registry exits 1); IF-150's "hard refusals"
    (a refusal message raised as the exit, stated as "a nonzero exit").
11. **Design smells found, surfaced not fixed:** the traceability check's
    judging call reads the interface registry's header from disk (its
    retired-cell rule), although its contract and docstring say it does no
    I/O, so LLR-001 says only that judging returns the findings from what was
    loaded; the carrier migration's converting run writes each converted
    registry as it goes, so a writing run that finds a loss exits 1 with the
    lossy file already written (LLR-165 now says so; the check mode is the
    proof before a write).
12. **What slice 5's strictness will meet** (the coverage line at the tip,
    section 3.3): one interface unreached, IF-144 (CMP-007's), whose row
    WI-1075 writes; six reached only through a naming test case, none
    through a constraining row: IF-075 (CMP-006, item 2), IF-271, IF-274 and
    IF-275 (CMP-008, LLR-300 the only row, slice 3's item 3), IF-272 and
    IF-273 (CMP-008, LLR-270 the only row, slice 3's item 4, option (b)).
    Every other live interface is reached through a constraining design row.
    The derived check counts a naming case as reach, so slice 5's coverage
    finding meets only IF-144 unless WI-1075 lands first.
13. **Unassigned rows used** (on no pass's list; no two passes took the same
    one): F1's LLR-388, LLR-136, LLR-071, LLR-039, LLR-033, LLR-014; F3's
    LLR-035, LLR-023, LLR-078, LLR-038, LLR-016. LLR-014, LLR-016, LLR-033,
    LLR-038 and LLR-039 are CMP-007 or CMP-009 rows slices 1 and 2 linked,
    each gaining a CMP-006 link and a sentence (slice 3's LLR-040 precedent).
14. **Shared test modules.** Tags for two surfaces sit in
    `tests/test_traj_views.py`, `tests/test_traj_status.py` and
    `tests/test_gen_trajectory.py` (TC-038, TC-078 beside the modules' own),
    `tests/test_registry_checks.py` (TC-023), `tests/test_trace_interfaces.py`
    and `tests/test_trace_hats.py` (F5's and F7's), `tests/test_rejudge.py`
    and `tests/test_trajectory_staged.py` (F6's, docstrings only),
    `tests/test_hats.py` and `tests/test_plan_briefs.py` (F7's, docstrings
    only), `tests/test_gen_cases.py` and `tests/test_spine_rules.py` (F4's).
15. **The passes' breakage windows overlapped.** Each pass held a shipped
    file broken for one test run while others ran theirs; passes saw a
    shipped file shown modified by another pass's window (the work-item
    converter, the OKF generator, the observation writer, the registry
    kernel), each restored. The module run in section 2 ran after every
    window had closed, over the integrated tree.
16. **Ids:** minted LLR-526, LLR-531, LLR-534 and TC-624, TC-629, TC-633;
    `trace.py --bump-ids` raised the watermark to LLR 534 and TC 633. Unused
    from the brief's ranges: LLR-519 to LLR-525, LLR-527 to LLR-530,
    LLR-532, LLR-533, LLR-535; TC-617 to TC-623, TC-625 to TC-628, TC-630 to
    TC-632, TC-634, TC-635.
17. **The coordinator's answers (review round 1).** IF-075: option (b), it
    stays reached through its naming test case TC-161 into slice 5, as slice
    3's IF-271 to IF-275 do (item 2). The thirteen accepted test cases stating
    fewer clauses than their rows stay as they are, as in slice 3 (item 5).
    The two design smells (item 11), the migrator defect (item 19) and the
    stale interface rows (item 10) stay recorded here; the coordinator files
    the carrier-migration ones after the merge.
18. **Inherited code names left for each row's next amendment** (review
    round 1, finding 7, dismissed): four accepted test cases this slice
    changed in their regenerated `evidence` cell alone, a traced cell no
    sitting judges, still carry implementation names in their `method`, to be
    scrubbed by the next amendment that touches each: TC-153 (the three
    registry-list constants, the drift basis's module and function, the
    cell-split and staged-amendment functions, and seven test names), TC-160
    (the writer's key map, `KEY`), TC-229 (the atomic write's function and the
    instant field's name), TC-246 (the obstacle-perspective rule's function).
19. **A carrier-migration defect, measured, not fixed** (review round 1,
    finding 9; for the coordinator to file beside the lossy-write smell of
    item 11). The interface-shape arm rewrites a row that carries a channel
    and a retired cell as it rewrites a row with no channel: it inserts a
    seeded channel beside the row's own, so the rewrite carries the key twice
    and the whole registry's re-read refuses it. Measured on a scratch
    registry holding one row (`owner = "CMP-001"`, `provider =
    "scripts/a.py"`, `consumers = ["CMP-002"]`, `channel = "call"`, `data =
    "rows"`): the row's rewrite reads `owner = "scripts/a.py"`, `consumers =
    ["CMP-002"]`, `channel = "file"`, `channel = "call"`, `data = "rows"`, and
    the run raises `TOMLDecodeError: Cannot overwrite a value (at line 6,
    column 17)`, writing nothing (the registry's bytes unchanged). One such row
    stops the migration of every other row. LLR-531 is bounded to the rows the
    code rewrites correctly (no channel, or already in the current shape) and
    claims nothing for this row.
20. **LLR-393's status sentence under SR-168** (review round 1, finding 8): the
    row already stated the rung table and its "in-work rows" under SR-168, the
    one state view's per-tier completeness; the added sentence says what "in
    work" means, so it adds no obligation beyond the table the row states. A
    sitting reading it as the derived stage's own obligation would point at
    SR-049; not added (no routed change made).

## 7. Review record

**Round 1**, in five sessions over `b8e91e7cd..d7254fc3d`: Gemini Hydrogen
`APPROVE findings=0` on D1 and on D2; OpenAI Sol `CHANGES-REQUESTED`, ten
MINORs (the code half three, D1 three, D2 four). The coordinator adopted nine
and dismissed one; the nine are fixed in one commit, `166c072b8`, every
recorded clause kept and the three row rules held. Each new test or assertion
failed against a deliberate breakage of the code and passed restored, by a
scratch runner outside the repository (byte-exact replace, the module's
bytecode cleared, one test by node id, restore in the same process, `git
status` clean after each).

1. **Two tests that launch processes sat in the smoke tier** (code; adopted).
   The plan-coverage argument-shape test (five subprocess runs) moves to a new
   slow module, `tests/test_plan_coverage_shapes.py`, listed in the slow
   modules with its in-process family left in `tests/test_plan_coverage.py`;
   the walk's no-git readers test (each reader asks git) moves to its slow
   twin, `tests/test_trajectory_staged.py`, beside TC-153's other walk tests,
   with `tests/test_acceptance_record.py` the in-process pin. Their tags (TC-069,
   TC-153) moved with them and the `evidence` cells were regenerated. No row
   changed.
2. **LLR-166's read-only promise was only scanned** (code; adopted). Added
   `tests/test_spine_carrier.py::test_reading_a_populated_tree_changes_no_file_and_starts_no_process`
   (tagged TC-160): every carrier reader (the loader under both row carriers
   and over an absent registry, resolve, the column reader, the need-tier
   readers, the folded needs, the open-items load, the status cells) runs over
   a populated tree with every process start patched to fail, and the tree's
   listing and every file's bytes are unchanged. The scan test stays beside it.
3. **LLR-173's promise was grepped** (code; adopted). The grep pin is replaced
   by `tests/test_baseline_snapshot.py::test_regenerating_every_view_leaves_the_record_byte_for_byte`
   (tagged TC-167): a scaffold carrying one accepted requirement is seeded, its
   live text then drifts, the acceptance brief's file is laid down, and the
   trunk step regenerates every view (the step's trajectory, open-items and
   acceptance-brief lines asserted); the record's listing and bytes are what
   the seed wrote.
4. **LLR-526 misstated the reader's grammar and the bump's start** (D1;
   adopted). The row now says the reader skips a blank line as it skips a
   comment, and that a bump writes a line for every declared space, a space
   the watermark holds no line for starting from zero, as every space does
   when the bump creates it. `tests/test_id_watermark.py::test_a_blank_line_is_skipped_and_a_space_the_file_lacks_starts_from_zero`
   (tagged TC-624) is added, and TC-624's `method` and `expected` state the
   case (a new `Drafted` row, so no act changes kind).
5. **LLR-367 did not state the pass-through IF-310 carries** (D1; adopted).
   One sentence added: "A test-declaration refusal carries each of the tag
   reader's findings unchanged, one to a line: its file, its line in that
   file, its shape and its detail." `tests/test_review_set.py::test_the_tag_readers_refusal_passes_through`
   (TC-416) now stages the unknown tag below its file's first line and
   asserts the refusal's line for it starts with the file and that line and
   ends with the reader's detail. LLR-367 thereby moves from a link only to an
   amended `detail`, owed to D1 (section 5); TC-416's text is unchanged.
6. **The in-flight claim refusal had two homes** (D1; adopted). It stays in
   LLR-136 ("any in-flight claim under the claimed directory by name",
   driven by `tests/test_wi_convert.py::test_an_in_flight_claim_refuses_conversion_by_name`
   in TC-129's module-tagged file); LLR-388's clause 8 now reads "The
   converter's spec read, past the refusal of an in-flight claim that LLR-136
   states, calls the one parse ...", and the test's TC-443 tag, added for that
   clause, is removed. LLR-388's SR-157 still holds: it was added for the
   refusals written in for IF-023 (a malformed work-registry row named by its
   file), which stay.
7. **Four test cases keep implementation names in their `method`** (D2;
   dismissed): TC-153, TC-160, TC-229 and TC-246 changed in their regenerated
   `evidence` cell alone, a traced cell no sitting judges, so no act is owed
   and no sitting reads their text. Their inherited names are listed in
   section 6, item 18, for the next amendment that touches each.
8. **LLR-393 did not say how the statuses determine maturity** (D2; adopted).
   Of the two routes the ruling allowed, the clause is written into LLR-393
   and tested, since no clean row states it (LLR-197 states only the status
   predicates): "A row reading Drafted puts its tier in work and one reading
   Accepted settles it, the status read in any letter case with its padding
   ignored (the assumption, surrogate and stakeholder tiers are read only once
   one of their rows is accepted, as LLR-241 states); a row reading Founded
   settles every tier but the boundary frame, whose crossings know only
   Drafted and Accepted and read Founded as in work." Read in the code: the
   requirement, design-row and test-case tiers read Drafted alone as in work,
   and the component, assumption, surrogate and stakeholder tables know
   Founded while the boundary frame's does not.
   `tests/test_spine_rules.py::test_drafted_puts_a_tier_in_work_and_accepted_or_founded_settles_it_in_any_case`
   (tagged TC-455) is added. The rule-3 note is section 6, item 20.
9. **LLR-531 claimed rows the migration rewrites wrongly** (D2; adopted with
   care). The row now opens with its scope, a registry whose rows each carry no
   channel cell or are already in the current shape, rewrites each row of the
   first kind with the example row excepted, and names the seeded channel
   (bytes for an external party, file for an owner naming a directory or a
   file carrying an extension, call for any other). It claims nothing for a
   row carrying both a channel and a retired cell; that defect is measured in
   section 6, item 19, for the coordinator to file, and the migrator is not
   changed.
10. **TC-629's fixtures all seeded call** (D2; adopted).
    `tests/test_migrate_carrier.py::test_the_if_shape_converter_seeds_each_channel_from_the_owner_and_skips_the_example`
    (tagged TC-629) migrates rows whose stated providers are an external party,
    a directory, a file with an extension and a module, beside an example row,
    and asserts bytes, file, file and call, the seeded-file report line, the
    example row unchanged and the count of four; TC-629's `method` and
    `expected` state it.

**Breakage runs** (`1 failed` each; each test passed restored):

| Breakage | Test that caught it | Failing assertion |
|---|---|---|
| the loader writing a file beside the registry it read | the read-only carrier test | `assert ({'docs\\requ...ements.toml']) == ({'docs\\requ...l.seen', ...])`, `1 failed in 0.58s` |
| the loader starting a process | the same | `AssertionError: the carrier started a process: (['git', '--version'],)`, `1 failed in 0.39s` |
| the open-items view re-copying live into the record | the regeneration test | `assert {'acts.toml':...} == {'acts.toml':...}`, `1 failed in 15.93s` |
| a blank line refused by the reader | the watermark test | ``ValueError: docs/id-watermark:2: not a `<SPACE> = <int>` line: ''``, `1 failed in 0.74s` |
| a space the existing watermark lacks left unwritten | the same | `KeyError: 'SR'`, `1 failed in 0.50s` |
| the finding's line replaced in the refusal | the TC-416 test | `AssertionError: ('  tests/test_b.py:1: unknown: TC-404 is no live row of the test-case registry', 5)`, `1 failed in 14.86s` |
| the finding's detail dropped | the same | `tests/test_b.py:5: unknown: refused`, `1 failed in 16.44s` |
| a component reading Founded held in work | the status test | `AssertionError: Founded`, `assert 'DevStg-Arch' == 'DevStg-Release'`, `1 failed in 0.33s` |
| the boundary frame's crossings settled by Founded | the same | `assert 'DevStg-Release' == 'DevStg-Boundary'`, `1 failed in 0.21s` |
| a status read without its padding stripped | the same | `assert 'DevStg-Needs' == 'DevStg-Release'`, `1 failed in 0.19s` |
| every channel seeded call | the seeded-channel test | `assert {'IF-010': 'c...-013': 'call'} == {'IF-010': 'b...-013': 'call'}`, `1 failed in 0.26s` |
| an external party seeded file | the same | `assert {'IF-010': 'f...-013': 'call'} == {'IF-010': 'b...-013': 'call'}`, `1 failed in 0.21s` |
| the example row rewritten too | the same | `assert {'owner': 'sc...nnel': 'file'} == {'owner': 'CM...: ['CMP-000']}`, `1 failed in 0.26s` |

The first run of the TC-416 line breakage passed (`1 passed in 13.83s`): the
fixture's tag sat on its file's first line, so a refusal naming line 1 could
not be told from one that kept the line. The test now stages the tag on line
5, and the two breakages above are its reruns.

**Round 1's tests:** the modules holding the tests of every test case the
fixes touched (TC-069, TC-129, TC-153, TC-160, TC-167, TC-401, TC-416, TC-443,
TC-455, TC-624, TC-629), every test module the fix edited and the new slow
module, the four ratchet and sync modules, the smoke-budget ratchet and the
evidence check, 29 modules, `-n 6`, `--basetemp` outside the repository:
`929 passed, 1 skipped in 1080.98s (0:18:00)`. `trace.py --root . --strict`:
exit 0, `Traceability: SN=31 SR=141 LLR=375 TC=451 orphans=0 integrity=0 ...
interfaces=239 interface-findings=0`, the coverage and placement lines
unchanged (232, 0, 6, 0, 1; 176 placed). `check_trajectory.py --root .
--strict`: `check_trajectory: clean (1073 work item(s), 947 done (88%), 37
cancelled, graph acyclic).` The `evidence` cells (TC-069, TC-153, TC-160,
TC-167, TC-443, TC-455, TC-624, TC-629) and the views were regenerated before
the fix commit, which the hook passed. `run_menu.py smoke`, once, after it:
exit 0, `check_docs: OK - 3730 doc(s), 3854 intra-repo link(s), 0 broken.`,
`check_resync: OK, no shipped path changed`, the tier `4039 passed, 3 skipped,
17 warnings in 144.79s (0:02:24)` (membership 4042, under `max-tests =
4060`), and the known CPU-over-budget warning (`CPU 716.0 s vs 540 s`), which
the checks do not fail on.

**Round 2** (narrow, over `d7254fc3d..166c072b8`, round 1's findings and the
coordinator's rulings prepended): Gemini Hydrogen `APPROVE findings=0`;
OpenAI Sol `CHANGES-REQUESTED`, one MINOR, adopted by the coordinator as Sol
worded it and fixed in `42805ad4d`.

1. **The Founded case never reached three tiers' maturity lookup.** Round 1's
   status test turned every Accepted row Founded, which switched the
   assumption, surrogate and stakeholder tiers off: read in the code, a tier
   is active only once a row of it reads Accepted (case-insensitively, padding
   stripped; a Founded row does not count), and the tier rule asks a row's
   maturity only for an active tier, so the test passed whatever Founded meant
   there. Each of the three tiers now keeps its Accepted row and gains a
   separate Founded row, in the spellings `Founded`, ` FOUNDED ` and
   `  fOuNdEd`; the test asserts each tier active and the stage at its top
   rung, and keeps the boundary frame's case (a crossing reading Founded holds
   DevStg-Boundary). LLR-393's text promised nothing the activation rule makes
   unreachable, but its parenthesis said the three tiers are read "once one of
   their rows is accepted"; it now reads "once one of their rows reads
   Accepted, a row reading Founded not switching the tier on, as LLR-241
   states", which is what the code does. LLR-393 stays owed to D2 as an
   amended row.

| Breakage | Failing assertion (`1 failed` each; each test passed restored) |
|---|---|
| Founded removed from the assumption tier's maturity table, so a Founded row held it in work | `AssertionError: Founded`, `assert 'DevStg-Boundary' == 'DevStg-Release'`, `1 failed in 0.26s` |
| the same for the surrogate tier | `AssertionError: Founded`, `assert 'DevStg-Boundary' == 'DevStg-Release'`, `1 failed in 0.27s` |
| the same for the stakeholder tier | `AssertionError: Founded`, `assert 'DevStg-Needs' == 'DevStg-Release'`, `1 failed in 0.23s` |

**Round 2's tests:** the status test's module, the evidence check and the
dogfood sync, `-n 4`: `83 passed, 1 skipped in 45.59s`. `trace.py --root .
--strict`: exit 0, `Traceability: SN=31 SR=141 LLR=375 TC=451 orphans=0
integrity=0 ... interfaces=239 interface-findings=0`, the coverage line
unchanged (232, 0, 6, 0, 1); every `evidence` cell already current.
`check_trajectory.py --root . --strict`: `check_trajectory: clean (1073 work
item(s), 947 done (88%), 37 cancelled, graph acyclic).` The views were
regenerated before the fix commit, which the hook passed. No smoke rerun: the
changed test sits in a slow module, so the tier's membership is unchanged.

**Round 3** (narrow, Sol, over `a4f3b617c..42805ad4d`, the round-2 fix):
VERDICT: APPROVE findings=0. Hydrogen's round-2 APPROVE stands (round 3
changed one slow-module test and LLR-393's parenthesis).
