# WI-1111: the build record

The kit ships the iterate commit checks, the canary set and a landing that
runs the unfiltered suite once; this repository runs on them. Built on
`maint/wi-1111` from the confirmed plan ([plan.md](plan.md), the
coordinator's answers D1 to D9 at its end) at trunk `413eac308` plus the plan
commit `b341b028e`. "Accepted text" is a row at that base; "new text" is the
row as this branch leaves it. A breakage id (`B-...`) names a one-line
breakage run (section 6): the named test went red under that breakage and the
file was restored byte for byte.

## 1. The commits

The plan's four ordered commits (D9), each green on its own (the commit
hook, `trace.py --strict`, `check_trajectory.py --strict`, `check_docs.py
--stale`, `scripts/check_resync.py` and the test modules of section 7 at each
tip), then this record and the close-out as bookkeeping commits.

| # | Commit | What changed, and why |
|---|---|---|
| 1 | `13f0faab4` | The shipped iterate step `project-trajectory/scripts/iterate_checks.py` (CMP-007, `Requests: IF-102`): the prototype's selection carried unchanged, its layout read from `docs/stack.ini` (`[paths]`, the new `[iterate]`), the canary list checked first on every run, the stack-neutral fallback, the widened run as the smoke tier then the canary set. `check.py --skip-tests` (D8). `kitlib/git.changed_paths`. The scaffold's starter canary list and test, the `canary` marker, `commit = "iterate"` in the policy template (D2), the non-Python scaffold's `selector = none` and `commit = "smoke"`. This repo's `[iterate]` and `[run] iterate`; `scripts/check_iterate.py` deleted. IF-022's contract body takes `[iterate]`. The RESYNC entry begun. Ratchets: module size for `check.py` (+15) and `bootstrap.py` (+27), `copy_kit_files` complexity 17 to 16 (re-stamped down). |
| 2 | `fb7beb241` | The landing step `landing_checks.py` and the shared reader `kitlib/landing.py` (both CMP-007); the merge slot (`integrate.py`, `Requests: IF-332`, `Consumes: IF-330`) runs a declared suite through the step at its refresh and verifies the record before merging, writing the `Landing-Checks:` trailer; the hook's report-only line; the templates' and this repo's `landing` key and suite. All the spine rows: SR-252, LLR-611 to 618, TC-727 to 734, IF-329 to 332, the IF-022, IF-037 and IF-315 amendments, LLR-006 and TC-006 amended; `Implements:` tags; `trace.py --bump-ids`. Module size re-stamped for `integrate.py` (+65). |
| 3 | `e3c584ff0` | This repo's cutover: `[required-checks] commit = "iterate"`. The smoke-budget pin that read the commit key reads the smoke suite directly, and a new pin holds the commit suite is the iterate action, whose line runs no budget step. |
| 4 | `8d964a06f` | The shipped prose and this repo's instructions: `session-protocol` §3, the `coordinator-cycle` recipes §3 and §6 (three copies each), `PROCESS_OPTIONS.md`'s phase cadence (+370 bytes), `GLOSSARY.md`, `CLAUDE.md`'s self-test paragraph (-279 bytes, 7,773 of 8,500), `byte-budget-guard` re-stamped (three copies), `kit-builder.md`, the queue-drill hand-off's §4 step 6, §5 rule 5 and §7 steps 3 and 6, and the RESYNC entry's prose files. |

## 2. Rows minted and amended, with their full text

The full text of every minted and amended row follows (generated from the
registries at this branch's tip). The clause accounting is in section 3.

#### SR-252 (minted, Drafted)

- title: A commit passes checks whose cost follows its change, and a landing passes the declared landing suite once on the tree that lands
- sn_refs: ['SN-004', 'SN-008']
- boundary_refs: ['B-09']
- hat_refs: ['TEST-ENGINEER']
- requirement: The delivered harness shall offer a commit check suite that runs the declared lints, the tests a change names and a fixed-size canary set, a change of records alone running the lints and no test and a stack with no change selector running its declared smoke tier and canary set; and shall run the landing suite a project declares once on the staged landing tree before the landing commit, recording a passing run against that tree's identity, refusing any landing that record does not cover, and counting each failing landing test outside the whole change's selection and the canary set as an escape in one named home.
- rationale: Realizes SN-004 and SN-008 at the commit and landing moments. A per-commit run sized to the change keeps the inner loop fast, and its pass claims only that the change works: the unfiltered suite still runs once per landing, on the exact tree that lands, which is where a dependency the selection missed is caught, so no selection ever stands in for the full verdict. The canary set is capped so it cannot grow back into the suite, an unusable canary list refuses rather than letting a commit pass without its floor, and a stack the selection cannot read falls back to its own smoke tier rather than an empty run. A passing landing run is evidence only for the tree it ran on, so the record names that tree and every landing route checks it the same way. A selector miss is counted where it is seen, as tuning evidence, never as a reason to widen the commit checks. The fan-out re-stamp is intentional: the eight design rows are the eight independently observable decisions of the two moments, the selection, the fallback without a selector, the canary list, the landing setting, the landing run and its record, the shared reader, the escape and the hook's report, and merging any two would put two obligations in one row.
- acceptance_criteria: A change of records alone runs the lints and no test; a behaviour change runs the tests it names and the canary set; a change the selection cannot map runs the smoke tier and the canary set and says why; a stack with no change selector runs its smoke tier and canary set, never an empty run; an absent, empty, duplicated, over-cap or dangling canary list refuses; a landing setting that is empty or names an undeclared suite refuses before anything runs, and an absent one leaves the landing routes as they were; a red, interrupted or moved-tree landing run leaves no landing record; an absent, unreadable, malformed, red or other-tree record refuses the landing, and the commit hook reports it on a landing commit; a failing landing test outside the whole change's selection and the canary set is recorded as an escape before the refusal is reported.
- priority: M
- verification_method: Test
- status: Drafted
- phase: 6
- form: interface
- coincident: The needs ask for a gate that passes only when its standard is met and a pass verdict that hides no skipped check; a landing record bound to the tree that lands, read the same way by every landing route, is that verdict as the reader receives it.

#### LLR-611 (minted, Drafted)

- sr_refs: ['SR-252']
- title: The commit checks run the lints, the tests a change names and the canary set, or widen and say why
- detail: The commit checks read the change since the comparison base, the index, the working tree and untracked files included, and run the declared lints, or, with none declared, the gate harness at the smoke tier with its test step left out, beside the tests the change selects. A change made only of records, lint-held state, declared generated views that are not source, or the canary list runs the lints and no test. Any other change runs, in one test invocation, the changed test files that exist, the tests that import, load or name a changed source module directly or through a shared test helper, the tests that name a changed non-source file, the tests the spine links to a changed source module, and the canary nodes outside those files; a non-source file named by more test files than the breadth limit keeps only the tests that name the repository's own copy, or none, reported as too broad. When the tests naming a source module hold more test functions than the hub threshold and the change touches only named definitions, the selection keeps the module's own test files, the tests mentioning a touched definition and the evidence of the test cases verifying a touched definition's design rows; a change outside every definition keeps them all. A change to the shared test harness configuration, a test-fixture hook or fixture code outside a named helper, an unavailable comparison base, or an explicit wide request runs the declared smoke tier and then the canary set, printing the reason. A changed behaviour file no test names is printed as unmapped and does not fail the run. A failing lint or test step fails the run.
- rationale: A per-commit run sized to the change keeps feedback proportional while the unfiltered suite at the landing carries the full claim. Narrowing a shared module by the definitions touched keeps a one-line change to a hub from running a quarter of the suite, and widening whenever the mapping cannot be trusted, with the reason printed, keeps a guessed subset from passing silently.
- test_refs: TC-727
- status: Drafted
- phase: 6
- constrains: ['IF-022']

#### LLR-612 (minted, Drafted)

- sr_refs: ['SR-252']
- title: A stack with no change selector runs its declared smoke tier and canary set, never an empty run
- detail: The commit checks read whether the stack has a change selector from the toolchain profile's selector mode: the explicit reference mode or none, or, under the automatic mode, a selector unless the architecture map is in its file mode or the declared test command does not run the reference test runner. An unrecognised mode, or the explicit reference mode with a test command that does not run that runner, refuses before anything runs. With no selector, a change of records alone runs the declared lints alone, and any other change prints that no change selector applies and runs the lints, the declared smoke tier, the declared test command with the smoke tier's selector, and then the canary set, the declared stack-native canary command or else the canary list's entries handed to the test command. An absent or empty test command, or an absent smoke tier, refuses before anything runs.
- rationale: The selection reads Python imports and script loads, so it serves the reference stack only; every other stack still runs the smoke tier and the canary set it declares, in its own commands, so no commit check passes on a test run that ran nothing.
- test_refs: TC-728
- status: Drafted
- phase: 6
- constrains: ['IF-022']

#### LLR-613 (minted, Drafted)

- sr_refs: ['SR-252']
- title: The canary list is fixed-size and checked first, and a new scaffold ships a starter set
- detail: The canary configuration reads the list's path and its inclusive cap from the toolchain profile, the shipped list path and twenty when undeclared, and refuses a cap that is not a positive whole number before anything runs. Every run of the commit checks reads the list before any lint or test starts, a change of records alone included, and refuses, naming the list and the cause, a list that is absent or holds no entry, an entry listed twice, more entries than the cap, or an entry naming a test file that does not exist or, with a change selector, an entry that is not a test node or names a test its file does not define; a list at its cap passes. With no change selector and a declared stack-native canary command, the list is not read. A new scaffold of a stack with a change selector ships a starter list naming a starter test marked as a canary, registers the canary marker in its shipped test configuration and names the commit checks as its commit suite; a scaffold of a stack with no selector ships neither starter, declares no selector and keeps the smoke suite as its commit suite.
- rationale: A fixed-size floor that every behaviour commit runs is only a floor while it stays small and real: a cap stops it growing back into the suite, and a list that is absent, empty or names a test that is gone would let a commit pass without its floor. Checking the list on every run, a change of records alone included, catches it at the commit that broke it.
- test_refs: TC-729
- status: Drafted
- phase: 6
- constrains: ['IF-022', 'IF-329']

#### LLR-614 (minted, Drafted)

- sr_refs: ['SR-252']
- title: The landing setting names a declared suite, refuses an unusable one, and leaves an absent one as it was
- detail: The landing setting is read from the policy file's required-checks table and its suite's shell line from the toolchain profile's check-suites table. A policy file that does not parse, a required-checks entry that is not a table, a landing value that is not a non-blank text, or a toolchain profile that is absent, does not parse, or lacks the check-suites section, the suite's key or a non-empty line, refuses before any suite runs, naming the file, the section, the key and the cause. An absent policy file, table or landing key leaves each landing route as it was before the setting existed: the merge slot's refresh runs the full gate, the commit hook reports nothing, and the landing step refuses, naming the key to declare.
- rationale: What a landing must pass is project policy, so it is declared beside what a commit must pass and read the same fail-closed way; a project whose policy file predates the key keeps its landing unchanged rather than being refused on a re-sync.
- test_refs: TC-730
- status: Drafted
- phase: 6
- constrains: ['IF-022', 'IF-037']

#### LLR-615 (minted, Drafted)

- sr_refs: ['SR-252']
- title: The landing step runs the declared suite once on the staged tree and records only a green run on a tree that did not move
- detail: The landing step refuses a working tree holding tracked changes its index does not, before anything runs. It reads the staged tree's identity, deletes the worktree's landing record, and runs the declared suite once in the working tree, a tier placeholder in its line standing for the tier the route names or the full tier when none is named, streaming its output. On a nonzero exit, or when interrupted, it writes no record and refuses. On exit zero it reads the staged tree again and refuses without a record when that tree moved or the working tree holds tracked changes; otherwise it writes, all at once, an untracked record in the worktree's own version-control directory carrying the work item, the staged tree's identity, the suite, the run's last output line as its summary, exit status zero, the escape log's location and the time, and prints the pass and the landing commit's trailer line, the tree's identity, the suite and the summary, read from the record it wrote.
- rationale: Deleting the record before the run means a red, killed or unfinished run can never leave an earlier green record behind, and re-reading the tree after the run means a suite that edits what it tests cannot record a pass for a tree it did not run on. Keeping the record under the version-control directory leaves the working tree clean and gives each parallel worktree its own.
- test_refs: TC-731
- status: Drafted
- phase: 6
- constrains: ['IF-330', 'IF-315']

#### LLR-616 (minted, Drafted)

- sr_refs: ['SR-252']
- title: One shared reader verifies the landing record for the landing step and the merge slot
- detail: One shared reader answers whether a worktree's landing record is a green run on an expected tree: it accepts a record that parses, holds every field with its type, exit status zero and the expected tree's identity, and otherwise refuses, naming the record and the cause, absent, unreadable, malformed, not green, or another tree, which says the tree moved after the run, never raising. The landing step's verification mode checks the staged tree, or a named tree, through it and prints the trailer line when the record holds. The merge slot's refresh, where the lane declares a landing suite, runs the landing step on the refreshed tree at the slot's tier and verifies the record it wrote against that tree. Before merging a branch whose tip records landing checks, the slot verifies the lane worktree's record against the tip's tree, merges nothing on a refusal, and gives the merge commit the landing commit's trailer line.
- rationale: A hand landing and the merge slot clear a tree by the same reading, so neither can land on a record the other would refuse. The trailer line puts the run's result on the landing commit as a durable record; it is never read as a gate, because a message can be copied onto a tree nobody checked.
- test_refs: TC-732
- status: Drafted
- phase: 6
- constrains: ['IF-330', 'IF-332']

#### LLR-617 (minted, Drafted)

- sr_refs: ['SR-252']
- title: A failing landing test outside the whole change's selection and the canary set is recorded as an escape
- detail: When the landing suite fails, the landing step reads the failing tests the runner names and computes one selection with the landing tree's own commit-check selector over the work's whole change, from its merge base with the given base to the given tip, with the canary set. A failing test is inside when its file is selected, its node is in the canary set, or, when the selection widens, the smoke tier collects it; every other failing test is an escape. With one or more escapes the step appends one entry, the work item, the suite, the time, the failing and escaped tests, the changed paths, the selected test files, the widening reason and the canary set, to the one escape log in the repository's shared version-control directory before it reports the refusal; with none, or when the runner names no failing test, it appends nothing. Every landing run prints the log's location and running count, and the listing mode prints the count and each entry.
- rationale: The selection the landing tree would make for the whole change is the one source of truth an escape is judged against: no record of what each earlier commit ran is kept, so a test an earlier commit's narrower selection skipped but the whole change selects is not counted. The log lives under the shared version-control directory so it survives the reset a refused landing makes and every worktree counts the same entries; an escape tunes the selector or the canary list and never widens the commit checks.
- test_refs: TC-733
- status: Drafted
- phase: 6
- constrains: ['IF-331', 'IF-315']

#### LLR-618 (minted, Drafted)

- sr_refs: ['SR-252']
- title: The commit hook reports a landing commit whose landing record does not hold, and never refuses it
- detail: The commit hook runs the landing step's hook report. During a merge or a squash on the declared trunk, with the landing setting declared, the report checks the staged tree through the shared reader and, when the record does not hold, prints a warning naming the cause and the landing step; the hook's exit is unchanged. It prints nothing when the record holds, off the declared trunk, on a commit that is neither a merge nor a squash, or when the setting is absent.
- rationale: A hand landing that skipped its landing run is visible at the moment it is committed, while the hook's own floor stays unchanged; the landing step and the merge slot are what refuse. A fast-forward, a plain merge that commits without stopping, a bypassed hook or a hand-written record is outside what the hook can see.
- test_refs: TC-734
- status: Drafted
- phase: 6
- constrains: ['IF-330']

#### TC-727 (minted, Drafted)

- verifies: ['SR-252', 'LLR-611', 'IF-022']
- level: Integration
- tier: Smoke
- method: Read the selection over in-memory test indexes: a changed and a deleted test file; records, lint-held state, a declared generated view and the canary list; a source module named by import, by load, by file name and through a shared helper; a non-source file named by a few tests and by more than the breadth limit; a module the spine links to a test file; a shared module past the hub threshold changed inside one definition and outside every definition; the harness configuration, a fixture helper, a fixture hook, unreadable fixture code and an unavailable base; and an unnamed source file. Then run the commit checks in a real repository over a staged one-module change, a change of records alone, an untracked unnamed file, a change with a failing lint, an explicit wide request and a harness configuration change, and read the lints a profile declaring none would run.
- expected: Satisfies SR-252 through LLR-611: the existing changed test file runs and the deleted one does not; records, lint-held state, the generated view and the canary list run the lints and no test; each naming route selects its tests, the helper's users included; the few tests naming the file are selected, and past the breadth limit only those naming the repository's own copy, or none, reported as too broad; the spine-linked test file is selected; the hub is narrowed to its own tests, the mentions of the touched definition and the tagged evidence, and kept whole when the change is outside every definition; each of the harness, the hook, the unreadable fixture code, the unavailable base and the wide request runs the smoke tier and then the canary set with the reason printed, while the fixture helper selects its users; the unnamed file is reported unmapped and the run passes; the one-module change runs its test and the canary node in one invocation beside the lints, which run; the failing lint fails the run; and the default lints are the gate harness at the smoke tier with its test step left out.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_check_iterate.py::test_a_broadly_named_file_keeps_only_the_readers_of_the_repos_own_copy; tests/test_check_iterate.py::test_a_change_of_records_alone_runs_the_lints_and_no_test; tests/test_check_iterate.py::test_a_change_of_records_and_lint_held_state_runs_no_test; tests/test_check_iterate.py::test_a_changed_line_names_its_definition_and_that_definitions_requirements; tests/test_check_iterate.py::test_a_changed_test_file_selects_itself_and_a_deleted_one_does_not; tests/test_check_iterate.py::test_a_conftest_helper_selects_its_users_and_a_conftest_hook_widens; tests/test_check_iterate.py::test_a_declared_generated_view_runs_no_test_and_a_generated_test_file_does; tests/test_check_iterate.py::test_a_definitions_design_rows_are_followed_before_its_system_requirement; tests/test_check_iterate.py::test_a_failing_lint_fails_the_run; tests/test_check_iterate.py::test_a_handful_runs_serially_and_a_large_run_never_takes_the_whole_machine; tests/test_check_iterate.py::test_a_harness_change_or_wide_widens_to_the_smoke_tier_and_says_why; tests/test_check_iterate.py::test_a_helper_carries_what_it_names_and_conftest_carries_nothing; tests/test_check_iterate.py::test_a_non_python_file_selects_the_tests_that_name_it; tests/test_check_iterate.py::test_a_one_script_change_runs_the_tests_naming_it_and_the_canary_set; tests/test_check_iterate.py::test_a_shared_module_changed_outside_a_definition_keeps_every_test; tests/test_check_iterate.py::test_a_shared_module_is_narrowed_to_its_own_tests_mentions_and_tagged_evidence; tests/test_check_iterate.py::test_a_source_path_reads_as_its_importable_module; tests/test_check_iterate.py::test_a_spine_link_outside_the_index_is_skipped_and_only_test_files_can_run; tests/test_check_iterate.py::test_a_spine_linked_test_file_is_selected_for_its_module; tests/test_check_iterate.py::test_a_test_names_a_module_by_import_by_load_and_by_file_name; tests/test_check_iterate.py::test_a_widened_run_is_the_smoke_tier_then_the_canary_set; tests/test_check_iterate.py::test_an_absent_iterate_section_reads_the_shipped_defaults; tests/test_check_iterate.py::test_an_inventory_of_script_names_does_not_name_each_script; tests/test_check_iterate.py::test_an_unmapped_behaviour_file_is_reported_and_does_not_fail; tests/test_check_iterate.py::test_an_unnamed_source_file_is_reported_unmapped_not_dropped; tests/test_check_iterate.py::test_comments_imports_and_the_docstring_touch_nothing_and_loose_code_is_whole; tests/test_check_iterate.py::test_hunk_ranges_read_the_new_side_and_a_pure_removal_touches_one_line; tests/test_check_iterate.py::test_the_one_run_names_the_focus_files_and_the_canary_nodes_outside_them; tests/test_check_iterate.py::test_the_step_runs_as_a_script_from_the_project_root; tests/test_check_iterate.py::test_this_repos_lints_are_its_declared_strict_lints; tests/test_check_iterate.py::test_what_no_selection_can_be_honest_about_widens

#### TC-728 (minted, Drafted)

- verifies: ['SR-252', 'LLR-612', 'IF-022']
- level: Integration
- tier: Smoke
- method: Read the selector mode from profiles declaring an unrecognised mode, the explicit reference mode over a test command that does not run the reference runner, and the automatic mode over that command and over an architecture map in its file mode. In a real repository declaring no selector, run the commit checks over a change of records alone, over a behaviour change with a declared smoke tier and a stack-native canary command, over one with a canary list and no canary command, and over a behaviour change with the smoke tier absent, the test command absent, and the test command empty.
- expected: Satisfies SR-252 through LLR-612: the unrecognised mode and the reference mode over the other runner refuse before running; the automatic mode reads no selector for the other runner and for the file-mode map; the change of records alone runs the lints alone; each behaviour change prints that no change selector applies and runs the lints, the smoke tier and then the canary set, the canary command where declared and else the list's entries through the test command; the absent smoke tier, the absent test command and the empty one each refuse before anything runs.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_check_iterate.py::test_a_stack_with_no_selector_and_no_smoke_tier_refuses_before_running; tests/test_check_iterate.py::test_a_stack_with_no_selector_hands_the_canary_list_to_its_test_command; tests/test_check_iterate.py::test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command; tests/test_check_iterate.py::test_a_stack_with_no_selector_runs_lints_alone_on_a_change_of_records; tests/test_check_iterate.py::test_an_unusable_iterate_declaration_refuses_before_running; tests/test_check_iterate.py::test_auto_reads_a_non_pytest_runner_as_a_stack_with_no_selector

#### TC-729 (minted, Drafted)

- verifies: ['SR-252', 'LLR-613', 'IF-022', 'IF-329']
- level: Integration
- tier: Full
- method: Run the commit checks in a real repository over canary lists at their cap and one over it, with a duplicate entry, with entries naming a missing test file, a test the file does not define, a missing class and a file with no test node, with a class method and a parametrized case, absent, empty and holding only a comment under a change of records alone, and over caps of zero and of a word; read a profile with no canary declaration, this repository's own list, and a profile declaring no selector and a canary command with no list. Scaffold a new project for the reference stack and for a stack with no selector.
- expected: Satisfies SR-252 through LLR-613: the list at its cap passes and the class method and parametrized case are real tests; every other list and both caps refuse, naming the list or the cap and the cause, before any lint runs, the change of records alone included; the undeclared profile reads the shipped list path and a cap of twenty; this repository's list holds sixteen real tests within its cap; the stack with no selector and a canary command passes without a list; the reference scaffold ships a starter list its commit checks accept, a starter test that passes as a canary, the canary marker and the commit checks as its commit suite; the scaffold with no selector ships neither starter, declares no selector and keeps the smoke suite.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_check_iterate.py::test_a_canary_entry_names_a_class_method_and_a_parametrized_case; tests/test_check_iterate.py::test_a_canary_entry_naming_no_test_refuses; tests/test_check_iterate.py::test_a_canary_list_at_its_cap_passes_and_one_over_refuses; tests/test_check_iterate.py::test_a_canary_list_with_a_duplicate_refuses; tests/test_check_iterate.py::test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command; tests/test_check_iterate.py::test_an_absent_iterate_section_reads_the_shipped_defaults; tests/test_check_iterate.py::test_an_absent_or_empty_canary_list_refuses_even_a_change_of_records; tests/test_check_iterate.py::test_an_unusable_iterate_declaration_refuses_before_running; tests/test_check_iterate.py::test_the_template_and_this_repo_declare_the_iterate_suite; tests/test_check_iterate.py::test_this_repos_canary_set_is_capped_and_every_node_it_lists_is_a_real_test; tests/test_profile.py::test_a_python_scaffold_ships_the_iterate_checks_with_a_starter_canary_set; tests/test_profile.py::test_node_scaffold_gates_python_artifacts_and_appends_checklist

#### TC-730 (minted, Drafted)

- verifies: ['SR-252', 'LLR-614', 'IF-022', 'IF-037']
- level: Integration
- tier: Smoke
- method: Read the landing setting, and run the landing step, over a declared suite; a policy file that does not parse; a required-checks entry that is not a table; landing values empty, blank and a number; a toolchain profile absent, unparseable, without the check-suites section, without the suite's key and with an empty line; and a policy file, table or key that is absent, reading the merge slot's refresh checks and the commit hook's report over the absent key.
- expected: Satisfies SR-252 through LLR-614: the declared suite reads its name and shell line; each unusable state refuses before the suite runs, naming the file, the section, the key and the cause; the absent policy file, table and key read as absent, the landing step refuses naming the key to declare, the merge slot's refresh runs the full gate, and the hook reports nothing.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_landing_checks.py::test_a_declared_landing_suite_reads_its_name_and_line; tests/test_landing_checks.py::test_an_absent_landing_key_refuses_the_step_and_keeps_the_merge_slot_gate; tests/test_landing_checks.py::test_an_undeclared_or_empty_landing_suite_refuses_before_running; tests/test_landing_checks.py::test_an_unusable_landing_value_refuses_before_running_anything

#### TC-731 (minted, Drafted)

- verifies: ['SR-252', 'LLR-615', 'IF-330', 'IF-315']
- level: Integration
- tier: Smoke
- method: On a squash landing staged in a real repository, run the landing step with a passing suite whose line names the tier, unnamed and named; with failing suites, one naming its failing test and one naming none, after an earlier green record was written; with a run killed mid-suite; with suites that stage an edit and that leave an unstaged edit; with an unstaged tracked edit before the run; and with a record write whose final replace fails.
- expected: Satisfies SR-252 through LLR-615: the passing run writes one untracked record carrying the work item, the staged tree, the suite, the summary line, exit status zero, the escape log's location and the time, prints the suite's output, the pass and the trailer line the record gives, the suite having run at the full tier unless another was named; each failing run, the killed run and both tree-moving suites leave no record and refuse; the earlier green record is gone; the unstaged edit refuses before the suite runs; and the failed write leaves no record.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_landing_checks.py::test_a_green_run_writes_the_record_bound_to_the_staged_tree; tests/test_landing_checks.py::test_a_record_write_cut_short_leaves_no_record; tests/test_landing_checks.py::test_a_red_run_writes_no_record_and_clears_an_earlier_green_one; tests/test_landing_checks.py::test_a_suite_that_moves_the_tree_refuses_and_writes_no_record; tests/test_landing_checks.py::test_an_interrupted_run_leaves_no_record; tests/test_landing_checks.py::test_tracked_changes_the_index_does_not_hold_refuse_before_the_run; tests/test_landing_checks.py::test_the_suite_line_s_tier_is_the_full_tier_unless_the_route_names_one

#### TC-732 (minted, Drafted)

- verifies: ['SR-252', 'LLR-616', 'IF-330', 'IF-332']
- level: Integration
- tier: Full
- method: Read the landing record through the shared reader and the landing step's verification mode when absent, not text, cut off mid-value, missing a field, red, and naming a tree before a late edit was staged, and through a named tree. Drive the merge slot over a lane declaring a landing suite whose line names the tier: refresh and merge it at the smoke tier, and refuse the merge of a refreshed lane whose record was then removed.
- expected: Satisfies SR-252 through LLR-616: each record is refused naming the record and its cause, absent, unreadable, malformed, not green, or the tree moved after the landing run, and the verification mode exits nonzero; the green record holds for its tree, named or staged, and the mode prints its trailer line; the refresh runs the landing step at the slot's tier and records its pass, the merge commit carries the trailer line, and the slot merges nothing when the record is gone, naming why.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_integrate_station.py::test_a_declared_landing_suite_runs_at_the_refresh_and_its_trailer_rides_the_merge; tests/test_integrate_station.py::test_the_slot_merges_nothing_when_the_landing_record_no_longer_holds; tests/test_landing_checks.py::test_a_record_for_another_tree_is_refused_after_the_tree_moves; tests/test_landing_checks.py::test_the_shared_reader_refuses_a_corrupt_or_red_record; tests/test_landing_checks.py::test_the_shared_reader_refuses_an_absent_record_in_every_route

#### TC-733 (minted, Drafted)

- verifies: ['SR-252', 'LLR-617', 'IF-331', 'IF-315']
- level: Integration
- tier: Smoke
- method: On a squash landing staged in a real repository, run the landing step with a suite failing a test outside the whole change's selection and the canary set, reset the landing, land again green and list the log; then with a suite failing a selected test, one failing a canary test, one naming no failing test, and, over a change that widens the selection, one failing a test the smoke tier collects and one failing a test it does not.
- expected: Satisfies SR-252 through LLR-617: the test outside appends one entry naming the work item, the suite, the failing and escaped test, the changed path, the selected test file, no widening reason and the canary node, which survives the reset; the later green record points at the same log, every run prints the running count and the listing names the escape; the selected, canary and smoke-collected failures and the unnamed failure append nothing; the failure the widened smoke tier does not collect is an escape carrying the widening reason.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_landing_checks.py::test_a_red_test_inside_the_selection_or_the_canary_set_is_no_escape; tests/test_landing_checks.py::test_a_red_test_outside_the_selection_is_an_escape_that_survives_the_reset; tests/test_landing_checks.py::test_over_a_widened_change_a_red_test_the_smoke_tier_collects_is_no_escape

#### TC-734 (minted, Drafted)

- verifies: ['SR-252', 'LLR-618', 'IF-330']
- level: Integration
- tier: Smoke
- method: Read the shipped commit hook's landing report line, then run the hook report on the declared trunk during a squash with no record, with a record for another tree and with a matching green record; after the landing commit; on another branch during a merge; and on a trunk whose landing setting is absent.
- expected: Satisfies SR-252 through LLR-618: the hook runs the report without changing its exit; the missing and other-tree records each print a warning naming the cause and the landing step and the report exits zero; the matching record, the finished commit, the other branch and the absent setting print nothing.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_landing_checks.py::test_the_hook_is_silent_off_a_landing_commit_or_without_the_setting; tests/test_landing_checks.py::test_the_hook_reports_a_landing_commit_without_a_valid_record; tests/test_landing_checks.py::test_the_shipped_hook_runs_the_report_and_keeps_its_exit

#### IF-329 (minted, Drafted)

- owner: CMP-007
- consumers: ['CMP-007', 'external:downstream adopter']
- channel: file
- data: the canary list: UTF-8 text, one test node identifier per line, a
hash mark opening a comment and blank lines ignored; each identifier once,
from one entry up to the declared inclusive cap
- version: v1
- status: Drafted
- interface_to_external: B-05
- coincident: The list is what the adopter writes and every reader parses; a list read as this format declares is the whole of what the seam delivers, and what the rows say is judged at their own tiers.
- rationale: A fixed-size canary set is one human-edited, diff-reviewable list, so the commit checks that run it, the landing step that classifies a red test against it and this repository's test collection that marks it read one file rather than three copies.

#### IF-330 (minted, Drafted)

- owner: CMP-007
- consumers: ['CMP-007', 'CMP-008']
- channel: file
- data: the landing record: one untracked TOML file in a worktree's own
version-control directory, holding the work item, the staged tree's object
identity, the landing suite's name, the run's summary line, its exit status
of zero, the escape log's location and the time it was written
- version: v1
- status: Drafted
- rationale: A passing landing run is evidence only for the tree it ran on, so its record names that tree by value and lives outside the working tree: a tracked file would change the tree it names, and one shared path would let a parallel lane read another's run.

#### IF-331 (minted, Drafted)

- owner: CMP-007
- consumers: ['CMP-007']
- channel: file
- data: the escape log: one untracked append-only TOML file in the
repository's shared version-control directory, one entry per red landing
with escapes, each holding the work item, the suite, the time, the failing
tests, the escaped tests, the changed paths, the selected test files, the
widening reason or an empty one, and the canary list's entries
- version: v1
- status: Drafted
- rationale: An escape is written by a refused landing just before its tree is reset, so its home must survive the reset and be shared by every worktree: an untracked log under the shared version-control directory does both and never dirties a checkout.

#### IF-332 (minted, Drafted)

- owner: CMP-007
- requestors: ['CMP-008']
- channel: call
- data: request: a worktree root, with an expected tree object identity
for a verification; answer: the landing setting's state, absent, declared
with the suite's name and shell line, or refused naming the file, the key
and the cause; the staged tree's identity; the verdict on the worktree's
landing record, accepted with the record or refused naming the cause; or,
for an accepted record, the trailer line its landing commit carries
- version: v1
- status: Drafted
- rationale: The landing step, the merge slot and a hand landing must clear a tree by one reading of the landing setting and the record, so the merge slot calls the landing package's reader rather than keeping a parse of its own.

#### IF-022 (Drafted, its data cell regenerated from its contract body)

- before: the stack profile, INI: [paths] the source and test roots; [product] the format, lint and test commands and expected_failure_marker, the expected-failure marker's text; [coverage] the global floor and the coverage arguments; [tiers] one test selector per tier; [arch-map] mode, symbols or files, and headers, the whitespace-separated files outside the source root; [readability] measures, the measure names to run, and gating, the declared ones that gate; [check-suites] one <name> = <shell line> per named set of checks; and one [step:<name>] section per project step, with its command, its from-stage rung and an optional layer and lane; a command may carry the placeholders {py}, {src}, {tests}, {coverage} and {tier}
- after: the stack profile, INI: [paths] the source and test roots; [product] the format, lint and test commands and expected_failure_marker, the expected-failure marker's text; [coverage] the global floor and the coverage arguments; [tiers] one test selector per tier; [arch-map] mode, symbols or files, and headers, the whitespace-separated files outside the source root; [readability] measures, the measure names to run, and gating, the declared ones that gate; [iterate] selector, auto, python-pytest or none, canary_list, the canary list's path, canary_max, its inclusive positive cap, and the optional extra_src, the source roots beside the declared one, lints, one lint line per line, and canary_command, a stack-native canary command; [check-suites] one <name> = <shell line> per named set of checks; and one [step:<name>] section per project step, with its command, its from-stage rung and an optional layer and lane; a command may carry the placeholders {py}, {src}, {tests}, {coverage} and {tier}

#### IF-037 (Drafted, its data cell regenerated from its contract body)

- before: the process settings, TOML: [authority] the operator-acceptance rung and the review holds; [policies] the push, review-round, privacy and secrets dials; [checks] the check-enablement toggles; [required-checks] the check suite a commit must pass, by the name the stack profile's check suites give it; [build] the commit-check failure cap
- after: the process settings, TOML: [authority] the operator-acceptance rung and the review holds; [policies] the push, review-round, privacy and secrets dials; [checks] the check-enablement toggles; [required-checks] the check suite a commit must pass, by the name the stack profile's check suites give it, and the optional landing, the check suite a landing must pass once on its staged tree; [build] the commit-check failure cap

#### IF-315 (Drafted)

- requestors before: ['CMP-008', 'CMP-009']
- requestors after: ['CMP-008', 'CMP-009', 'CMP-007']

#### LLR-006 (Accepted; detail amended)

- accepted detail: Builds the required-step plan per gate and tier. A required tool that is absent fails its step, naming the tool, and only the lenient mode reads it as a skip; the plan listing still names every step. A gate run reports each step's result and exits 0, ending on its RESULT: PASS line, when no step fails, and nonzero, ending on its RESULT: FAIL line, when any step fails. Run over named steps, as the commit floor runs it, each named step runs leniently: its result is reported, a missing tool reads as a SKIP that does not fail the run, the run exits nonzero when any named step fails and 0 otherwise, and a name no step carries fails the run naming it. A named-step run builds its steps at the rung it is given, and at every rung when it is given none. The work-branch lane skip is LLR-141, which decomposes from this same row.
- new detail: Builds the required-step plan per gate and tier. A required tool that is absent fails its step, naming the tool, and only the lenient mode reads it as a skip; the plan listing still names every step. A gate run reports each step's result and exits 0, ending on its RESULT: PASS line, when no step fails, and nonzero, ending on its RESULT: FAIL line, when any step fails. Run over named steps, as the commit floor runs it, each named step runs leniently: its result is reported, a missing tool reads as a SKIP that does not fail the run, the run exits nonzero when any named step fails and 0 otherwise, and a name no step carries fails the run naming it. A named-step run builds its steps at the rung it is given, and at every rung when it is given none. Under the test-omitting mode, the plan leaves out the test step and every project step serialized onto its lane, and every other step runs as before and governs the exit status. The work-branch lane skip is LLR-141, which decomposes from this same row.

#### TC-006 (Accepted; method and expected amended)

- accepted method: Run a gate over a project whose steps pass and over one with a failing test, reading the exit code and the result line; run a step whose declared tool is absent, strictly and leniently, and list the plan with that tool absent; run named steps over a clean project, over two failing steps, with an absent tool and with a name no step carries; and build a named-step run's rung with a rung given and with none.
- new method: Run a gate over a project whose steps pass and over one with a failing test, reading the exit code and the result line; run a step whose declared tool is absent, strictly and leniently, and list the plan with that tool absent; run named steps over a clean project, over two failing steps, with an absent tool and with a name no step carries; and build a named-step run's rung with a rung given and with none; and list and run a gate under the test-omitting mode over a project declaring a step serialized onto the test step's lane, another project step that fails, and a failing test.
- accepted expected: Satisfies SR-006 AcceptanceCriteria: the passing gate exits 0 on its RESULT: PASS line and the failing one exits nonzero on its RESULT: FAIL line; the absent tool fails its step naming the tool, reads as a skip only when lenient, and its step still appears in the listing; the named-step run reports every step's result, exits nonzero when a named step fails and 0 otherwise, an absent tool skipping without failing it, and an unknown name fails the run naming it; a named-step run is built at the rung given, else at every rung.
- new expected: Satisfies SR-006 AcceptanceCriteria: the passing gate exits 0 on its RESULT: PASS line and the failing one exits nonzero on its RESULT: FAIL line; the absent tool fails its step naming the tool, reads as a skip only when lenient, and its step still appears in the listing; the named-step run reports every step's result, exits nonzero when a named step fails and 0 otherwise, an absent tool skipping without failing it, and an unknown name fails the run naming it; a named-step run is built at the rung given, else at every rung; under the test-omitting mode the test step and the step on its lane leave the plan while every other step stays, the failing test does not run, and the failing project step fails the run.

## 3. Clause accounting

Every clause each row states, with the test that drives it. Tests are in
`tests/test_check_iterate.py` (TI), `tests/test_landing_checks.py` (TL),
`tests/test_profile.py` (TP), `tests/test_integrate_station.py` (TS) and
`tests/test_check_harness.py` (TH).

### SR-252

The parent: each acceptance clause is the union of its children's, driven by
the tests below. Row rule 3 holds by construction: every LLR-611 to 618 clause
is one of SR-252's acceptance clauses made specific (the selection's routes
under "a behaviour change runs the tests it names", the fallback's refusals
under "never an empty run", the record's fields and the escape's entry under
"recording a passing run" and "counting each failing landing test"), and no
child states a moment SR-252 does not (commit, landing, the hook's report).

| SR-252 clause | Child | Driving tests |
|---|---|---|
| records alone run the lints and no test | LLR-611 | TI `test_a_change_of_records_alone_runs_the_lints_and_no_test`, `test_a_change_of_records_and_lint_held_state_runs_no_test` |
| a behaviour change runs the tests it names and the canary set | LLR-611 | TI `test_a_one_script_change_runs_the_tests_naming_it_and_the_canary_set` |
| an unmappable change runs the smoke tier and the canary set and says why | LLR-611 | TI `test_a_harness_change_or_wide_widens_to_the_smoke_tier_and_says_why` |
| no selector: smoke tier and canary set, never an empty run | LLR-612 | TI `test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command`, `..._refuses_before_running` |
| an unusable canary list refuses | LLR-613 | TI the canary-list tests |
| empty or undeclared landing setting refuses; absent leaves the routes as they were | LLR-614 | TL the setting tests |
| a red, interrupted or moved-tree run leaves no record | LLR-615 | TL the run tests |
| an unusable or other-tree record refuses the landing; the hook reports it | LLR-616, LLR-618 | TL the reader and hook tests, TS the slot tests |
| an escape is recorded before the refusal | LLR-617 | TL the escape tests |

### LLR-611 (TC-727)

| Clause | Driving test (TI) | Breakage |
|---|---|---|
| the change since the base, index, working tree and untracked files included | `test_a_one_script_change_...` (a staged change), `test_an_unmapped_behaviour_file_is_reported_and_does_not_fail` (an untracked file) | |
| the declared lints, or the gate harness at the smoke tier with its test step left out | `test_this_repos_lints_are_its_declared_strict_lints`, `test_an_absent_iterate_section_reads_the_shipped_defaults` | |
| beside the tests (one run, lints run) | `test_a_one_script_change_...` (the lint's marker file) | |
| records, lint-held state, generated non-source views, the canary list: lints, no test | `test_a_change_of_records_and_lint_held_state_runs_no_test`, `test_a_declared_generated_view_runs_no_test_and_a_generated_test_file_does`, `test_a_change_of_records_alone_runs_the_lints_and_no_test` | B-records-run-tests |
| changed test files that exist | `test_a_changed_test_file_selects_itself_and_a_deleted_one_does_not` | |
| tests importing, loading or naming a module, directly or through a helper | `test_a_test_names_a_module_by_import_by_load_and_by_file_name`, `test_a_helper_carries_what_it_names_and_conftest_carries_nothing`, `test_an_inventory_of_script_names_does_not_name_each_script` | |
| tests naming a non-source file; the breadth limit | `test_a_non_python_file_selects_the_tests_that_name_it`, `test_a_broadly_named_file_keeps_only_the_readers_of_the_repos_own_copy` | |
| spine-linked tests | `test_a_spine_linked_test_file_is_selected_for_its_module`, `test_a_spine_link_outside_the_index_is_skipped_and_only_test_files_can_run` | |
| the canary nodes outside those files, in one invocation | `test_the_one_run_names_the_focus_files_and_the_canary_nodes_outside_them`, `test_a_one_script_change_...` | B-no-canary-in-focus |
| hub narrowing to own tests, mentions, tagged evidence; whole module kept outside a definition | `test_a_shared_module_is_narrowed_to_its_own_tests_mentions_and_tagged_evidence`, `test_a_shared_module_changed_outside_a_definition_keeps_every_test`, `test_a_changed_line_names_its_definition_and_that_definitions_requirements`, `test_comments_imports_and_the_docstring_touch_nothing_and_loose_code_is_whole`, `test_hunk_ranges_...`, `test_a_definitions_design_rows_are_followed_before_its_system_requirement` | |
| harness configuration, fixture hook, fixture code outside a helper, unavailable base, wide request: smoke tier then canary set, reason printed | `test_what_no_selection_can_be_honest_about_widens`, `test_a_conftest_helper_selects_its_users_and_a_conftest_hook_widens`, `test_a_widened_run_is_the_smoke_tier_then_the_canary_set`, `test_a_harness_change_or_wide_widens_to_the_smoke_tier_and_says_why` | B-no-widen |
| an unmapped behaviour file is printed and does not fail | `test_an_unmapped_behaviour_file_is_reported_and_does_not_fail`, `test_an_unnamed_source_file_is_reported_unmapped_not_dropped` | |
| a failing lint or test step fails the run | `test_a_failing_lint_fails_the_run`, `test_a_harness_change_or_wide_...` (the empty smoke tier's exit 5 fails) | B-lint-ignored |

### LLR-612 (TC-728)

| Clause | Driving test (TI) | Breakage |
|---|---|---|
| explicit modes; automatic: no selector in files mode or with another runner | `test_auto_reads_a_non_pytest_runner_as_a_stack_with_no_selector` | |
| an unrecognised mode refuses before running | `test_an_unusable_iterate_declaration_refuses_before_running[unknown-selector]` | B-unknown-selector |
| the reference mode over another runner refuses | `test_auto_reads_a_non_pytest_runner_...` (the raise) | |
| no selector, records alone: lints alone | `test_a_stack_with_no_selector_runs_lints_alone_on_a_change_of_records` | |
| any other change: announced, lints, smoke tier, then the canary command | `test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command` | B-fallback-empty |
| else the list's entries handed to the test command | `test_a_stack_with_no_selector_hands_the_canary_list_to_its_test_command` | |
| absent or empty test command, absent smoke tier: refused before running | `test_a_stack_with_no_selector_and_no_smoke_tier_refuses_before_running` (three cases) | B-fallback-no-refusal |

### LLR-613 (TC-729)

| Clause | Driving test | Breakage |
|---|---|---|
| list path and cap from the profile, defaults tests/canary.txt and 20 | TI `test_an_absent_iterate_section_reads_the_shipped_defaults`, `test_this_repos_canary_set_...` | |
| a cap that is not a positive whole number refuses before running | TI `test_an_unusable_iterate_declaration_refuses_before_running[zero-cap, word-cap]` | |
| read before any lint or test, records alone included | TI `_refusal` (no lint ran) in every canary case; `test_an_absent_or_empty_canary_list_refuses_even_a_change_of_records` | B-validate-skipped |
| absent; holds no entry | TI `test_an_absent_or_empty_canary_list_...` | B-absent-list, B-empty-list |
| an entry listed twice | TI `test_a_canary_list_with_a_duplicate_refuses` | B-duplicate |
| more entries than the cap; at the cap passes | TI `test_a_canary_list_at_its_cap_passes_and_one_over_refuses` | B-cap-off-by-one, B-cap-unchecked |
| a missing test file; not a test node; a test the file does not define | TI `test_a_canary_entry_naming_no_test_refuses` (four cases), `test_a_canary_entry_names_a_class_method_and_a_parametrized_case` | B-dangling-file, B-dangling-test |
| no selector with a canary command: the list is not read | TI `test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command` (no list) | |
| the selectable scaffold's starter list, starter canary test, marker, commit suite | TP `test_a_python_scaffold_ships_the_iterate_checks_with_a_starter_canary_set`; TI `test_the_template_and_this_repo_declare_the_iterate_suite` | |
| the scaffold with no selector: neither starter, no selector, the smoke suite | TP `test_node_scaffold_gates_python_artifacts_and_appends_checklist` | |

### LLR-614 (TC-730)

| Clause | Driving test (TL) | Breakage |
|---|---|---|
| read from the policy table, line from check-suites | `test_a_declared_landing_suite_reads_its_name_and_line` | |
| unparseable policy, non-table, non-blank-text value refuse before running, naming file, section, key, cause | `test_an_unusable_landing_value_refuses_before_running_anything` (five cases) | B-landing-empty |
| profile absent, unparseable, no section, no key, empty line refuse before running | `test_an_undeclared_or_empty_landing_suite_refuses_before_running` (five cases) | B-landing-undeclared |
| absent file, table or key: absent | `test_an_absent_landing_key_refuses_the_step_and_keeps_the_merge_slot_gate` | |
| the merge slot runs the full gate | same (the slot's argv) | B-landing-absent-legacy |
| the hook reports nothing | `test_the_hook_is_silent_off_a_landing_commit_or_without_the_setting` | |
| the landing step refuses naming the key | `test_an_absent_landing_key_...` | B-landing-absent-runs |

### LLR-615 (TC-731)

| Clause | Driving test (TL) | Breakage |
|---|---|---|
| tracked changes the index does not hold refuse before anything runs | `test_tracked_changes_the_index_does_not_hold_refuse_before_the_run` | B-dirt-before |
| the earlier record deleted before the run | `test_a_red_run_writes_no_record_and_clears_an_earlier_green_one`, `test_an_interrupted_run_leaves_no_record` | B-no-clear |
| the suite runs once, the tier placeholder the route's tier or the full tier | `test_the_suite_line_s_tier_is_the_full_tier_unless_the_route_names_one` | B-tier-ignored |
| streaming its output | `test_a_green_run_writes_the_record_bound_to_the_staged_tree` (the output precedes the pass) | |
| nonzero exit or interrupt: no record, refused | `test_a_red_run_...` (named and unnamed failures), `test_an_interrupted_run_leaves_no_record` | B-red-writes |
| exit zero but the tree moved or tracked changes: refused, no record | `test_a_suite_that_moves_the_tree_refuses_and_writes_no_record` (stage, dirty) | B-tree-moved |
| the record written all at once, untracked, in the worktree's git directory, with its seven fields | `test_a_green_run_writes_the_record_bound_to_the_staged_tree`, `test_a_record_write_cut_short_leaves_no_record` | |
| prints the pass and the trailer line read from the record | `test_a_green_run_...` (the line equals the record's) | |

### LLR-616 (TC-732)

| Clause | Driving test | Breakage |
|---|---|---|
| accepts a parsed record with every field, exit zero and the expected tree | TL `test_a_record_for_another_tree_is_refused_after_the_tree_moves` (holds, named tree) | |
| refuses absent | TL `test_the_shared_reader_refuses_an_absent_record_in_every_route` | B-reader-absent |
| refuses unreadable, malformed (cut off, missing field), not green, naming the record | TL `test_the_shared_reader_refuses_a_corrupt_or_red_record` (four cases) | B-reader-red |
| refuses another tree, saying the tree moved | TL `test_a_record_for_another_tree_is_refused_after_the_tree_moves` | B-reader-tree |
| the verification mode: staged or named tree, trailer printed | same | |
| the refresh runs the step at the slot's tier and verifies | TS `test_a_declared_landing_suite_runs_at_the_refresh_and_its_trailer_rides_the_merge` | |
| before a merge: verified against the tip's tree, nothing merged on refusal | TS `test_the_slot_merges_nothing_when_the_landing_record_no_longer_holds` | B-slot-unverified |
| the merge commit carries the trailer line | TS `test_a_declared_landing_suite_runs_at_the_refresh_...` | B-trailer-dropped |

### LLR-617 (TC-733)

| Clause | Driving test (TL) | Breakage |
|---|---|---|
| the runner's failing tests; one selection over the whole change, merge base to tip, with the canary set | `test_a_red_test_outside_the_selection_is_an_escape_that_survives_the_reset` (changed paths and selection in the entry) | |
| inside: a selected file | `test_a_red_test_inside_the_selection_or_the_canary_set_is_no_escape[in-selection]` | |
| inside: a canary node | same `[in-canary]` | B-escape-canary-ignored |
| inside: the widened smoke tier collects it; otherwise an escape with the reason | `test_over_a_widened_change_a_red_test_the_smoke_tier_collects_is_no_escape` | |
| one entry with its nine fields, appended before the refusal, in the shared git directory | `test_a_red_test_outside_...` (survives `git reset --hard`) | B-escape-unrecorded |
| none appended when inside, or when the runner names no failing test | `[in-selection]`, `[in-canary]`, `test_a_red_run_...[silent-red]` | |
| every run prints the location and running count; the listing mode | `test_a_green_run_...`, `test_a_red_test_outside_...` (count 1, then `--escapes`) | |

### LLR-618 (TC-734)

| Clause | Driving test (TL) | Breakage |
|---|---|---|
| the hook runs the report and keeps its exit | `test_the_shipped_hook_runs_the_report_and_keeps_its_exit` | |
| a merge or squash on the trunk with the setting declared: a warning when the record does not hold (absent, other tree) | `test_the_hook_reports_a_landing_commit_without_a_valid_record` | B-hook-silent |
| nothing when it holds, off the trunk, off a merge or squash, or with the setting absent | `test_the_hook_reports_...` (the holding record), `test_the_hook_is_silent_off_a_landing_commit_or_without_the_setting` | B-hook-off-trunk |

### TC-727 to TC-734

Each case's method and expected restate its design row's clauses as the
tests drive them (the tables above), and verify SR-252, its design row and
the interfaces that row constrains; no case names a clause its row does not
state. Their evidence cells are generated from the tests' `Implements:` tags
(`trace.py --regen-evidence`).

### IF-329 to IF-332, IF-022, IF-037, IF-315

The interface rows state forms; their behaviour is the constraining design
rows' (IF-329 by LLR-613, IF-330 by LLR-615, 616 and 618, IF-331 by LLR-617,
IF-332 by LLR-616, IF-022 by LLR-611 to 614, IF-037 by LLR-614, IF-315 by
LLR-615 and 617). IF-022's and IF-037's data cells are regenerated from their
contract bodies in `docs/stack.ini` and `docs/process.toml`
(`trace.py --regen-forms`); IF-315 takes CMP-007 as a requestor beside the
`Requests: IF-315` tag on `kitlib/landing.py`, and `integrate.py` takes
`Requests: IF-332` and `Consumes: IF-330`.

### LLR-006 and TC-006 (Accepted, text amended, D8)

LLR-006 keeps every accepted clause verbatim and gains one, inside SR-006's
"a tier selection runs exactly the declared step subset": under the
test-omitting mode the plan leaves out the test step and every project step
serialized onto its lane, and every other step runs as before and governs
the exit status. TC-006 keeps its method and expected verbatim and appends
the case that drives the clause. Driven by TH
`test_skip_tests_leaves_out_the_test_step_and_its_lane_and_keeps_the_rest`
(the listing loses exactly the test step and the laned step; the run skips
the failing test and fails on the failing project step); breakage
B-skip-tests-lane. No inherited code name needed scrubbing: the rows' output
tokens (`RESULT: PASS`, SKIP) are what the harness prints, not code.

## 4. `## Trust`: every input state, its test and its red line

| Trust state | Driving test | Red line |
|---|---|---|
| `commit` absent, empty, or naming an undeclared suite: refused by the existing reader, naming file and key | `tests/test_expected_failure.py::test_each_undeclared_state_names_the_key_and_the_cause` and `tests/test_integrate_record_checks.py::test_record_checks_refuses_a_missing_commit_checks_key_naming_it` (existing); the templates' and this repo's `iterate` resolve: `test_expected_failure.py::test_the_shipped_templates_name_a_suite_they_declare` | B-commit-empty: `2 failed, 63 passed` |
| `landing` absent: the routes behave as today (the merge slot's full gate, no hook report); the landing step itself refuses naming the key | TL `test_an_absent_landing_key_refuses_the_step_and_keeps_the_merge_slot_gate`, `test_the_hook_is_silent_off_a_landing_commit_or_without_the_setting`; the station suite's fixtures (no key) pass unchanged | B-landing-absent-legacy: `1 failed`; B-landing-absent-runs: `1 failed` |
| `landing` empty, blank, not text, unparseable, not a table: refused before running, naming file and key | TL `test_an_unusable_landing_value_refuses_before_running_anything` | B-landing-empty: `2 failed, 3 passed` |
| `landing` naming an undeclared or empty suite (profile absent or unparseable too) | TL `test_an_undeclared_or_empty_landing_suite_refuses_before_running` | B-landing-undeclared: `1 failed, 4 passed` |
| the run red: no green record, refused | TL `test_a_red_run_writes_no_record_and_clears_an_earlier_green_one` | B-red-writes: `2 failed`; B-no-clear: `3 failed` |
| the run interrupted or not finished: no record | TL `test_an_interrupted_run_leaves_no_record` (the step killed mid-suite) | B-no-clear: `3 failed` |
| the tree moved during the run, or tracked changes before it | TL `test_a_suite_that_moves_the_tree_refuses_and_writes_no_record`, `test_tracked_changes_the_index_does_not_hold_refuse_before_the_run` | B-tree-moved: `1 failed, 1 passed`; B-dirt-before: `1 failed` |
| a record naming another tree (moved after the run) | TL `test_a_record_for_another_tree_is_refused_after_the_tree_moves`; TS (the slot) | B-reader-tree: `2 failed` |
| a record unreadable, malformed or not green | TL `test_the_shared_reader_refuses_a_corrupt_or_red_record` | B-reader-red: `1 failed, 3 passed` |
| a record absent: refused by every consumer | TL `test_the_shared_reader_refuses_an_absent_record_in_every_route`; TS `test_the_slot_merges_nothing_when_the_landing_record_no_longer_holds` | B-reader-absent: `1 failed`; B-slot-unverified: `1 failed` |
| a red landing test outside the whole change's selection and the canary set: recorded before the refusal, surviving the reset | TL `test_a_red_test_outside_the_selection_is_an_escape_that_survives_the_reset`, `test_over_a_widened_change_a_red_test_the_smoke_tier_collects_is_no_escape` | B-escape-unrecorded: `1 failed` |
| a red test inside the selection or the canary set: no escape | TL `test_a_red_test_inside_the_selection_or_the_canary_set_is_no_escape` | B-escape-canary-ignored: `1 failed, 1 passed` |
| the canary list over its cap (at the cap passes) | TI `test_a_canary_list_at_its_cap_passes_and_one_over_refuses` | B-cap-off-by-one: `1 failed`; B-cap-unchecked: `1 failed` |
| the canary list naming a test that does not exist | TI `test_a_canary_entry_naming_no_test_refuses` | B-dangling-file: `1 failed, 3 passed`; B-dangling-test: `2 failed, 2 passed` |
| a duplicate entry | TI `test_a_canary_list_with_a_duplicate_refuses` | B-duplicate: `1 failed` |
| the canary list absent or empty while the suite is `iterate` | TI `test_an_absent_or_empty_canary_list_refuses_even_a_change_of_records` | B-absent-list: `1 failed, 2 passed`; B-empty-list: `2 failed, 1 passed`; B-validate-skipped: `4 failed` |
| a new scaffold ships a starter list; an adopter on `commit = "smoke"` is unaffected | TP `test_a_python_scaffold_ships_the_iterate_checks_with_a_starter_canary_set`, `test_node_scaffold_gates_python_artifacts_and_appends_checklist`; an existing adopter's `docs/process.toml` is never rewritten (bootstrap writes only on the run that created the file) | none run: the smoke route has no canary read to break |
| the bound: the hook sees a landing commit lacking its record and reports it | TL `test_the_hook_reports_a_landing_commit_without_a_valid_record`, `test_the_shipped_hook_runs_the_report_and_keeps_its_exit` | B-hook-silent: `1 failed`; B-hook-off-trunk: `1 failed` |

**Red first.** The tests were written in the same sittings as the code they
drive, not each strictly before it, so each Trust state's red line is a
one-line breakage run against the finished code (section 6), every one red
and every file restored byte for byte. The commit key's state is an existing
reader's, so its red line is a breakage of that reader.

## 5. The two live test pins, and the others a change moved

- `tests/test_check_smoke_budget.py::_route_budget_argv` read the commit key
  and asserted it resolves to `run_menu.py smoke`. After the cutover (commit
  3) the commit suite is `iterate`, whose line runs no budget step: the route
  is renamed `smoke-suite` and asserts `[check-suites] smoke` directly (the
  plan's §4), and the new
  `test_this_repos_commit_suite_is_the_iterate_checks_which_run_no_budget_step`
  pins the commit suite and that its `[run] iterate` line runs no budget step.
- `tests/test_prompts.py` (the hand landing's order): the third anchor was
  the recipe's `**Run the commit checks, "$PY" "$SCRIPTS/run_menu.py" smoke`
  bullet; it now reads `**Run the landing checks on the staged squash before
  the landing commit**`, the expected-failure step's order kept (commit 4).
- Moved by a scaffold that now ships its starter canary (commit 1):
  `tests/test_check_harness.py::test_unmarked_test_runs_in_full_tier` (2 to 3
  passed) and `::test_smoke_tier_runs_only_smoke_and_skips_coverage_gate` (1
  to 2 passed): the starter test is marked smoke.
- Moved by a scaffold that now declares its landing suite (commit 2):
  `tests/test_integrate_station.py::test_claim_build_and_integrate_end_to_end`
  read the full gate's step count from the refresh summary; it now reads the
  landing step's pass and the merge commit's `Landing-Checks:` line.

## 6. The breakage runs

Each: plant one line in the named file, run the named tests under
`-p no:xdist`, restore the file byte for byte (script `D:/rt1111/scr/breakage.py`,
outside the repo). Every run was red.

- `B-commit-empty`: red, `2 failed, 63 passed in 3.58s`
- `B-cap-off-by-one`: red, `1 failed in 1.38s`
- `B-cap-unchecked`: red, `1 failed in 1.55s`
- `B-duplicate`: red, `1 failed in 1.65s`
- `B-dangling-file`: red, `1 failed, 3 passed in 4.01s`
- `B-dangling-test`: red, `2 failed, 2 passed in 4.96s`
- `B-absent-list`: red, `1 failed, 2 passed in 3.30s`
- `B-empty-list`: red, `2 failed, 1 passed in 3.55s`
- `B-validate-skipped`: red, `4 failed in 5.28s`
- `B-records-run-tests`: red, `1 failed in 1.41s`
- `B-no-canary-in-focus`: red, `1 failed in 1.51s`
- `B-no-widen`: red, `1 failed in 1.50s`
- `B-lint-ignored`: red, `1 failed in 2.04s`
- `B-fallback-empty`: red, `1 failed in 1.50s`
- `B-fallback-no-refusal`: red, `1 failed, 2 passed in 3.98s`
- `B-unknown-selector`: red, `1 failed, 2 passed in 3.78s`
- `B-skip-tests-lane`: red, `1 failed in 6.37s`
- `B-landing-empty`: red, `2 failed, 3 passed in 8.05s`
- `B-landing-undeclared`: red, `1 failed, 4 passed in 8.19s`
- `B-landing-absent-runs`: red, `1 failed in 2.31s`
- `B-red-writes`: red, `2 failed in 4.53s`
- `B-no-clear`: red, `3 failed in 6.43s`
- `B-tree-moved`: red, `1 failed, 1 passed in 4.49s`
- `B-dirt-before`: red, `1 failed in 2.21s`
- `B-reader-tree`: red, `2 failed in 4.43s`
- `B-reader-red`: red, `1 failed, 3 passed in 6.93s`
- `B-reader-absent`: red, `1 failed in 2.10s`
- `B-slot-unverified`: red, `1 failed in 9.94s`
- `B-escape-unrecorded`: red, `1 failed in 2.45s`
- `B-escape-canary-ignored`: red, `1 failed, 1 passed in 4.41s`
- `B-hook-silent`: red, `1 failed in 1.94s`
- `B-hook-off-trunk`: red, `1 failed in 2.72s`
- `B-landing-absent-legacy`: red, `1 failed in 1.91s`
- `B-tier-ignored`: red, `1 failed in 2.84s`
- `B-trailer-dropped`: red, `1 failed in 9.72s`

## 7. The tests run, with their summary lines

All under `.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider -n 6`
(or fewer) with a `--basetemp` under `D:/rt1111/pt/`. Never the unfiltered
suite.

- **Commit 1**, every module importing a changed module or reading a changed
  template or declaration (87 modules, listed in `D:/rt1111/c1-set.txt`):
  `2 failed, 3361 passed, 21 skipped in 1588.26s (0:26:28)`. Both were the
  scaffold's new starter canary moving `test_check_harness.py`'s pass counts
  (section 5); after the fix, those two: `2 passed in 24.95s`;
  `test_check_iterate.py`, `test_module_size_ratchet.py`,
  `test_complexity_ratchet.py`, `test_profile.py`: `83 passed in 68.89s`.
- **Commit 2**, the importers of `integrate.py`, `landing_checks.py`,
  `iterate_checks.py`, `kitlib/landing.py`, `bootstrap.py`, `check.py` and the
  hook's readers, with the whole-tree tests (98 modules,
  `D:/rt1111/c2-set.txt`): `5 failed, 3538 passed, 6 skipped in 3936.10s
  (1:05:36)`. Four were scaffolds whose new declared landing suite ran the
  full tier where the slot asked for smoke (section 8, item 8), one the
  `integrate.py` size ratchet. After the fixes: `test_expected_failure_lane.py`,
  `test_integrate_unload.py` and the station end-to-end case: `67 passed, 2
  skipped in 285.85s`; `test_integrate_station.py`,
  `test_integrate_record_checks.py`, `test_hooks_on_routes.py`,
  `test_import_layers.py`, `test_dogfood_sync.py`, `test_bootstrap.py`,
  `test_mapping_purpose.py`, `test_check_iterate.py`,
  `test_expected_failure.py`: `384 passed, 1 skipped in 441.52s`;
  `test_landing_checks.py`: `34 passed in 45.39s`;
  `test_module_size_ratchet.py`, `test_complexity_ratchet.py`: `5 passed`.
- **Commit 3**, every reader of this repo's `docs/process.toml` with the
  smoke-budget, expected-failure, record-checks, CI-tier and whole-tree tests
  (17 modules): `979 passed, 1 skipped in 213.61s (0:03:33)`.
- **Commit 4**, the readers of the edited prose and skills (22 modules):
  `1169 passed, 1 skipped in 155.93s (0:02:35)`; `test_skills_sync.py`,
  `test_prompts.py`, `test_skills_index.py`, `test_resync_pack.py`,
  `test_check_resync.py`: `174 passed in 7.83s`; the byte caps:
  `3 passed, 201 deselected`.
- **The rebuilt commit 2** (section 8, item 12): `test_frame_context.py`:
  `4 passed in 0.18s`.
- **At the tip, before the close-out:** the whole-tree tests (`test_dogfood_sync`, `test_import_layers`,
  `test_module_size_ratchet`, `test_complexity_ratchet`,
  `test_ci_tier_declaration`, `test_resync_pack`, `test_skills_sync`), every
  module holding a case this branch mints or amends (`test_check_iterate`,
  `test_landing_checks`, `test_profile`, `test_integrate_station`,
  `test_check_harness`, `test_stack_profile`) and `test_frame_context`,
  `test_check_smoke_budget`, `test_check_resync`, `test_expected_failure`,
  `test_prompts` (18 modules): `732 passed, 2 skipped in 387.83s (0:06:27)`;
  the byte caps: `3 passed, 73 deselected`; `trace.py --root . --strict`:
  `Traceability: SN=31 SR=142 LLR=394 TC=474 orphans=0 integrity=0 ...
  interfaces=245 interface-findings=0`; `check_trajectory.py --root .
  --strict`: `check_trajectory: clean (1113 work item(s), 989 done (89%), 37
  cancelled, graph acyclic).`; `check_docs.py --root .`: `check_docs: OK -
  3887 doc(s), 3920 intra-repo link(s), 0 broken.`; `scripts/check_resync.py`:
  `check_resync: OK, 16 shipped path(s) changed; entry anchored at
  413eac308622568ca393476800f81ab22608d71b`.

## 8. Where this branch departs from the plan

1. **The spine rows are in commit 2, not commit 3.** The merge slot's import
   of the shared reader is a cross-component edge (CMP-008 to CMP-007) that
   `check_trajectory.py --strict` refuses without IF-332 and an importing
   file's `Requests:` tag, and `trace.py --strict` refuses an interface no
   design row constrains; so IF-332 needs LLR-616, and the rows land with the
   code that realizes them. Commit 3 is the repo's cutover alone.
2. **This repo's `landing` key is in commit 2, not 3.** The dogfood test
   holds this repo's `docs/process.toml` to the template's keys section by
   section, so the template's new key and this repo's land together.
3. **`[iterate]` and `[run] iterate` in this repo are in commit 1**, since the
   prototype they pointed at is deleted there and the dogfood test holds this
   repo's stack file to the template's sections.
4. **The lints run beside the tests, not before them.** The plan's §1 carries
   the prototype "unchanged" and its LLR-611 text says lints first, stopping on
   a lint failure; the prototype runs them concurrently, which is where its
   cost follows the change. The code keeps the prototype's order and LLR-611
   says "beside"; a failing lint still fails the run.
5. **The default comparison base stays `HEAD`** (the uncommitted change, the
   prototype's), not the merge base with the declared trunk: `kitlib.git`
   has no `declared_trunk` (the plan's claim does not hold), and a commit
   check's change is the commit's. `--base REV` reads the merge base.
6. **A widened run is two runs** (the smoke tier, then the canary nodes),
   not one `-m "smoke or canary"` run: a scaffold has no conftest applying the
   `canary` marker to listed nodes, so marker selection would skip them.
7. **The canary list is not validated at test collection.** The plan's §3
   added the validator to `tests/conftest.py`; a refused list would then stop
   the whole suite's collection, which no spec clause asks for. This repo's
   list is held by `test_this_repos_canary_set_is_capped_and_every_node_it_lists_is_a_real_test`,
   which reads the cap through the shipped reader; `CANARY_MAX` is gone from
   the conftest.
8. **The shipped landing line is `check.py --jobs 0 --tier {tier}
   --trunk-lane`**, not `--tier all`: the merge slot's `--tier` is an
   operator dial its refresh honoured before the setting, and a scaffold's
   station end-to-end test failed coverage at the full tier. The landing step
   reads `--tier` (default `all`) for the placeholder.
9. **The manifest rows carry no requirement reference** (the plan wrote
   `SR-006`): the shipped script rows beside them carry none, and SR-006 is
   not these scripts' parent (D6).
10. **The recipe's smoke `max-tests` re-stamp bullet stays** (the plan
    deleted it): the smoke tier and its ratchet remain until B3, and a build
    can still take the tier past `max-tests`.
11. **This record and the close-out are two bookkeeping commits after the
    four**, so the Done-when 6 timings were taken on a clean tree at commit 4.
12. **Commits 2 to 4 were rebuilt once.** The smoke tier at the first
    commit 4 (`58666fb69`, during the measurement) failed one case,
    `tests/test_frame_context.py::test_frame_context_reads_this_repo_s_own_locked_frame`:
    IF-331 named `external:coordinator` as a consumer, and the frame's pin of
    the untied external rows does not list it. Only the kit reads the escape
    log (the landing step and its listing mode), as with the act ledger's
    row before it, so IF-331's consumers are now `CMP-007` alone. To keep
    each commit green on its own (D9), the branch was reset to commit 1 and
    commits 2 to 4 were re-made, each with its hook, carrying that one cell
    from commit 2 on: `2e6af6a60`, `d972aef7c` and `58666fb69` became
    `fb7beb241`, `e3c584ff0` and `8d964a06f`, whose trees differ from them
    only by that cell and the views regenerated from it.

## 9. Held, unsettled, or worth the coordinator's eye

- **Ruled and fixed in review round 1 (§12):** the declared landing route
  now carries the work item's `checks_stage` pin into the suite through a
  `{stage}` placeholder, refusing a pinned landing whose line cannot take it;
  and a landing run whose output reports a skipped step is refused, by the
  full gate's own reading. Neither is held any more.
- The dupes census warned at commit 1 (3 groups against a stamped 2); the
  third group, `contract_home._changed_paths` and `row_text_gate._changed`,
  is in files this branch does not touch.
- `ruff check` reports one unused import in
  `tests/test_migrate_vocabulary_record.py`, a file this branch does not
  touch.
- An escape needs a runner that names failing tests as pytest does; a stack
  whose runner does not records nothing (the step says so). No per-commit
  iterate record is kept, so a test an earlier commit's narrower selection
  skipped but the whole change selects is not an escape.

## 10. The sitting's shape

First acceptances, parent first: **SR-252**; then **LLR-611 to LLR-618**;
then **TC-727 to TC-734**; and the interfaces **IF-329, IF-330, IF-331,
IF-332** (Drafted, as every interface row here). Amended `Accepted` rows
(text only, owed to the sitting as amendments): **LLR-006** (`detail`) and
**TC-006** (`method`, `expected`). Amended `Drafted` rows (no act owed):
IF-022 (`data`), IF-037 (`data`), IF-315 (`requestors`). SR-006 is not
amended.

## 11. The measurement (Done-when 6)

Taken one run at a time on this box (24 cores, Windows 11, Python 3.11.9), at
`58666fb69`, the first build of commit 4, by `D:/rt1111/scr/measure.sh`: for
each change, sample the load (`typeperf "\Processor(_Total)\% Processor Time"
-sc 3`), time `run_menu.py iterate`, sample again, time `run_menu.py smoke`,
then revert the change byte for byte. No commit hook, test run or other run of
this branch was in flight; every sample was under 25%, so no wait was owed.
Wall time is the launcher's whole run (lints included). `58666fb69` was
rebuilt as `8d964a06f` (section 8, item 12): the two differ by one registry
cell and the regenerated views, none of which any timed step reads
differently.

| Change | Load samples (%) | iterate: wall, tests | smoke: wall, tests |
|---|---|---|---|
| records alone: a blank line appended to `docs/work/queued/WI-1111-commit-checks-iterate.md` | 11.6, 8.6, 6.7 / 6.5, 7.2, 6.0 | **25.8 s**, 0 tests (the four strict lints alone, 22.4 s) | **111.8 s**, 4,216 collected (`1 failed, 4212 passed, 3 skipped ... in 59.91s`) |
| one script: a comment line appended to `project-trajectory/scripts/flag_axis.py` | 11.0, 12.6, 8.6 / 10.1, 9.1, 21.0 | **33.0 s**, 37 tests (`tests/test_flag_axis.py` and the 16 canary nodes, `37 passed in 27.97s`) | **113.3 s**, 4,216 (`1 failed, 4212 passed, 3 skipped ... in 60.50s`) |
| shared module: one statement added inside `acquire_lock` in `project-trajectory/scripts/agent_common.py` (47 test files name the module; narrowed to 3 for the changed definition) | 9.2, 8.6, 8.5 / 8.3, 8.0, 7.6 | **58.1 s**, 114 tests (`114 passed, 1 skipped in 52.93s`) | **113.7 s**, 4,216 (`2 failed, 4211 passed, 3 skipped ... in 60.57s`) |

<!-- fig: cmd="sh D:/rt1111/scr/measure.sh (run_menu.py iterate, run_menu.py smoke per change)" rev=8d964a06f -->

The iterate run took 23%, 29% and 51% of the smoke checks' wall time for the
three changes, and ran 0, 37 and 114 tests against the tier's 4,216. The
smoke tier's one failure in all three runs was
`tests/test_frame_context.py::test_frame_context_reads_this_repo_s_own_locked_frame`
(IF-331 named an `external:` consumer the frame's pin does not list), which
this measurement found and the rebuilt commit 2 fixes (section 8, item 12);
the shared-module run's second was the module-size ratchet reading the timing
touch itself. Neither iterate run selected the frame test: a miss of the kind
the landing run exists to catch, here caught by the smoke tier first.

## 12. Review round 1

Review round 1: Sol (code) two MAJORs and two MINORs, Sol (registries) the same two MAJORs and one MINOR, Neon low the same MAJOR; fixed in `8fd4819e2`, `bfb072616`, `ca4f7b182`, `54c49973a` and `2437eae1f`. One commit per ruling, each green on its own (its hook,
`trace.py --strict`, `check_trajectory.py --strict`, and the tests below).

| Ruling | Commit | What changed | Red line |
|---|---|---|---|
| 1. MAJOR: the declared landing route dropped the `checks_stage` pin | `2437eae1f` | The merge slot hands the pin to the landing step (`--stage`); a `{stage}` in the suite's line stands for `--stage <rung>`, nothing when unpinned; a pinned work item whose line has no `{stage}` is refused before its suite runs, naming the pin and the line. The shipped landing line takes `{stage}`. LLR-615, LLR-616, TC-731, TC-732, the RESYNC entry and GLOSSARY.md. | Both new tests red on the code before (`1 failed` each); R1-pin-dropped `1 failed`, R1-pin-unrefused `1 failed`, R1-slot-pin-dropped `1 failed` |
| 2. MAJOR: an exit-zero declared suite printing SKIP lines got a green record | `54c49973a` | The full gate's SKIP reading moves unchanged into the shared reader (`skip_lines`); the merge slot's full gate and the landing step both read it, the step refusing such a run before it writes a record. LLR-615, TC-731, IF-332's form. | The declared-route test red on the code before (`1 failed`); R1-skip-unread `2 failed`, R1-skip-not-refused `1 failed` |
| 3. MINOR: a widened run's escapes were judged against focus files it never ran | `ca4f7b182` | On a widened selection only the smoke tier's tests and the canary nodes are inside; the entry records no selected file. The widened test now needs the smoke collection (an unchanged smoke test inside, a focused unmarked one an escape). LLR-617, TC-733. | The rewritten test red on the code before (`1 failed`); R1-widen-focus-counted `1 failed`, R1-smoke-collection-removed `1 failed` |
| 4. MINOR: a parametrize suffix was stripped before the canary check | `bfb072616` | With a selector, each parametrized entry is checked against the node ids pytest collects from its file, parameters included. The test names a real case and refuses a case the parametrization does not make and a parameter on an unparametrized test. LLR-613, TC-729. | Red on the code before (`1 failed`); R1-param-uncollected `1 failed` |
| 5. MINOR: an unavailable base exited 2 where LLR-611 promises a widened run | `8fd4819e2` | The command prints that no merge base exists and plans with no comparison, which widens. TC-727 names the command-line case. | Red on the code before (`1 failed`); R1-base-refused `1 failed` |

Every breakage run restored its file byte for byte (`D:/rt1111/scr/breakage_r1.py`).

**Tests.** `tests/test_check_iterate.py`: `54 passed` after rulings 5 and
4; `tests/test_landing_checks.py`: `35 passed` after ruling 2; before
ruling 1's commit, `integrate.py`'s importers, the landing step's and the
iterate step's importers and readers of the stack template, with the
whole-tree tests (55 modules, `D:/rt1111/r1-set.txt`): `2389 passed, 3
skipped in 2519.52s (0:41:59)`; the byte caps: `3 passed, 73 deselected`;
`trace.py --strict`, `check_trajectory.py --strict` and `check_resync.py`
clean. `run_menu.py iterate --base fb45ffd61` over the round's range: 20
changed paths, `integrate.py` narrowed to 8 test files for
`_run_landing_checks` and `_run_landing_step`, `docs/test/test-cases.toml`
unmapped (too broad), every lint ok, `1147 passed, 2 skipped in 299.48s`,
`iterate: passed in 300.2s wall`.
