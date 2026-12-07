# WI-1119: the build record

SR-252 and its returned rows answer the thirty-first sitting (WI-1118, the
verdict `docs/reviews/wi-1118-adjudicate-31st-sitting/001-ADJUDICATE-c8e48e2.md`).
Built on `maint/wi-1119` from the spec alone (`planmode = "none"`; its Context
settles the three open choices) at `8b308aecb`, with the commit hooks on. Every
row written or amended is `Drafted` and stays `Drafted`; no status moved, no
snapshot was taken, no id outside LLR 619 to 620 and TC 735 to 737 was used
(LLR-619 and TC-735 minted, `trace.py --bump-ids` run), and there is no
decisions record: every choice is the spec's, or stated in a row and argued in
section 3.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `f49aefa32` | The rows (SR-252, LLR-611, LLR-613, LLR-616 and TC-727 to TC-734 reworded in place; LLR-619 and TC-735 minted, `trace.py --bump-ids`), the new and rewritten tests, the two scaffold tests re-tagged to TC-735, the two `Implements:` lines in `project-trajectory/scripts/bootstrap.py` moved to LLR-619, the comment-only RESYNC entry, each case's evidence regenerated and the generated views (`trunk_step.py --regen`). |
| 2 | the commit after it | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` with its specref cleared, and the log fragment. |

## 2. The rows: the before and after text of each changed cell

Generated from the registries at `8b308aecb` (before) and at `f49aefa32`
(after). A list cell prints in its registry form; an `evidence` cell,
regenerated from the tests' `Implements:` tags, is given as the tests it
gained and lost.

#### SR-252

- **hat_refs**
  - before: ['TEST-ENGINEER']
  - after: ['TEST-ENGINEER', 'FIRST-RUN-ADOPTER']
- **requirement**
  - before: The delivered harness shall offer a commit check suite that runs the declared lints, the tests a change names and a fixed-size canary set, a change of records alone running the lints and no test and a stack with no change selector running its declared smoke tier and canary set; and shall run the landing suite a project declares once on the staged landing tree before the landing commit, recording a passing run against that tree's identity, refusing any landing that record does not cover, and counting each failing landing test outside the whole change's selection and the canary set as an escape in one named home.
  - after: The delivered harness shall offer a commit check suite that runs the declared lints, the tests a change names and a capped canary set, a change of records alone running the lints and no test and a stack with no change selector running its declared smoke tier and canary set; and shall run the landing suite a project declares once on the staged landing tree before the landing commit, recording a passing run against that tree's identity and counting each failing landing test outside the whole change's selection and the canary set as an escape in one named home. Wherever a landing suite is declared, the kit's landing routes, the landing step and the merge slot, shall refuse a landing no such record covers, the merge slot's one exemption being an adjudication branch, whose refresh runs no checks; the commit hook's report on a landing commit no such record covers shall be advisory, refusing nothing. A new scaffold of a stack with a change selector shall ship a starter canary set and name the commit check suite as its commit suite, and one of a stack with no change selector shall ship neither and keep its smoke suite as its commit suite.
- **rationale**
  - before: Realizes SN-004 and SN-008 at the commit and landing moments. A per-commit run sized to the change keeps the inner loop fast, and its pass claims only that the change works: the unfiltered suite still runs once per landing, on the exact tree that lands, which is where a dependency the selection missed is caught, so no selection ever stands in for the full verdict. The canary set is capped so it cannot grow back into the suite, an unusable canary list refuses rather than letting a commit pass without its floor, and a stack the selection cannot read falls back to its own smoke tier rather than an empty run. A passing landing run is evidence only for the tree it ran on, so the record names that tree and every landing route checks it the same way. A selector miss is counted where it is seen, as tuning evidence, never as a reason to widen the commit checks. The fan-out re-stamp is intentional: the eight design rows are the eight independently observable decisions of the two moments, the selection, the fallback without a selector, the canary list, the landing setting, the landing run and its record, the shared reader, the escape and the hook's report, and merging any two would put two obligations in one row.
  - after: Realizes SN-004 and SN-008 at the commit and landing moments. A per-commit run sized to the change keeps the inner loop fast, and its pass claims only that the change works: the unfiltered suite still runs once per landing, on the exact tree that lands, which is where a dependency the selection missed is caught, so no selection ever stands in for the full verdict. The canary set is capped so it cannot grow back into the suite, an unusable canary list refuses rather than letting a commit pass without its floor, and a stack the selection cannot read falls back to its own smoke tier rather than an empty run. A new scaffold's commit suite must pass as generated, as SR-010 asks of every scaffold, and an absent canary list refuses, so a scaffold whose commit suite is the commit check suite ships the starter canary set that suite reads, while a scaffold of a stack with no change selector, for which the kit has no starter test in the stack's own language, keeps the smoke suite it already passes. A passing landing run is evidence only for the tree it ran on, so the record names that tree and every landing route checks it the same way. The refusal is bounded to the landing step and the merge slot because they are the routes the kit runs a landing through: the commit hook sees a hand landing commit only when a merge or squash stops before committing, and never a fast-forward or a plain merge that commits at once, so its report warns and refuses nothing. An adjudication branch's refresh runs no checks, its change being records no product suite can speak to, so it has no landing run to verify. A selector miss is counted where it is seen, as tuning evidence, never as a reason to widen the commit checks. The fan-out re-stamp is intentional: the nine design rows are the nine independently observable decisions of the two moments and of the scaffold that starts them, the selection, the fallback without a selector, the canary list, the new scaffold's starter set, the landing setting, the landing run and its record, the shared reader, the escape and the hook's report, and merging any two would put two obligations in one row.
- **acceptance_criteria**
  - before: A change of records alone runs the lints and no test; a behaviour change runs the tests it names and the canary set; a change the selection cannot map runs the smoke tier and the canary set and says why; a stack with no change selector runs its smoke tier and canary set, never an empty run; an absent, empty, duplicated, over-cap or dangling canary list refuses; a landing setting that is empty or names an undeclared suite refuses before anything runs, and an absent one leaves the landing routes as they were; a red, interrupted or moved-tree landing run leaves no landing record; an absent, unreadable, malformed, red or other-tree record refuses the landing, and the commit hook reports it on a landing commit; a failing landing test outside the whole change's selection and the canary set is recorded as an escape before the refusal is reported.
  - after: A change of records alone runs the lints and no test; a behaviour change runs the tests it names and the canary set; a change the selection cannot map runs the smoke tier and the canary set and says why; a stack with no change selector runs its smoke tier and canary set, never an empty run; an absent, empty, duplicated, over-cap or dangling canary list refuses, except on a stack with no change selector that declares a stack-native canary command, which does not read the list; a new scaffold of a stack with a change selector ships a starter canary set its commit checks accept and names the commit check suite as its commit suite, and a new scaffold of a stack with no change selector ships no starter canary set and keeps its smoke suite as its commit suite; a landing setting that is empty or names an undeclared suite refuses before anything runs, and an absent one leaves the landing routes as they were; a red, interrupted or moved-tree landing run leaves no landing record; where a landing suite is declared, an absent, unreadable, malformed, red or other-tree record refuses the landing at the landing step and at the merge slot, save that the merge slot merges an adjudication branch, whose refresh ran no checks, with no landing record; the commit hook reports such a record on a landing commit as a warning and refuses nothing; a failing landing test outside the whole change's selection and the canary set is recorded as an escape before the refusal is reported.

#### LLR-611

- **detail**
  - before: The commit checks read the change since the comparison base, the index, the working tree and untracked files included, and run the declared lints, or, with none declared, the gate harness at the smoke tier with its test step left out, beside the tests the change selects. A change made only of records, lint-held state, declared generated views that are not source, or the canary list runs the lints and no test. Any other change runs, in one test invocation, the changed test files that exist, the tests that import, load or name a changed source module directly or through a shared test helper, the tests that name a changed non-source file, the tests the spine links to a changed source module, and the canary nodes outside those files; a non-source file named by more test files than the breadth limit keeps only the tests that name the repository's own copy, or none, reported as too broad. When the tests naming a source module hold more test functions than the hub threshold and the change touches only named definitions, the selection keeps the module's own test files, the tests mentioning a touched definition and the evidence of the test cases verifying a touched definition's design rows; a change outside every definition keeps them all. A change to the shared test harness configuration, a test-fixture hook or fixture code outside a named helper, an unavailable comparison base, or an explicit wide request runs the declared smoke tier and then the canary set, printing the reason. A changed behaviour file no test names is printed as unmapped and does not fail the run. A failing lint or test step fails the run.
  - after: The commit checks read the change since the comparison base, the index, the working tree and untracked files included, and run the declared lints, or, with none declared, the gate harness at the smoke tier with its test step left out, beside the tests the change selects. A change made only of records, lint-held state, declared generated views that are not source, or the canary list runs the lints and no test. Any other change runs, in one test invocation, the changed test files that exist, the tests that import, load or name a changed source module directly or through a shared test helper, the tests that name a changed non-source file, the tests the spine links to a changed source module, and the canary nodes outside those files. The breadth limit is twelve test files: a non-source file named by twelve or fewer keeps every one, and one named by more keeps only the tests that name the repository's own copy, or none, reported as too broad. The hub threshold is 150 test functions: when the tests selected for a changed source module hold more than 150 and the change touches only named definitions, the selection keeps the module's own test files, the tests mentioning a touched definition and the evidence of the test cases verifying a touched definition's design rows; when they hold 150 or fewer, or the change is outside every definition, it keeps them all. A change to the shared test harness configuration, a test-fixture hook or fixture code outside a named helper, an unavailable comparison base, or an explicit wide request runs the declared smoke tier and then the canary set, printing the reason. A changed behaviour file no test names is printed as unmapped and does not fail the run. A failing lint or test step fails the run.
- **rationale**
  - before: A per-commit run sized to the change keeps feedback proportional while the unfiltered suite at the landing carries the full claim. Narrowing a shared module by the definitions touched keeps a one-line change to a hub from running a quarter of the suite, and widening whenever the mapping cannot be trusted, with the reason printed, keeps a guessed subset from passing silently.
  - after: A per-commit run sized to the change keeps feedback proportional while the unfiltered suite at the landing carries the full claim. Narrowing a shared module by the definitions touched keeps a one-line change to a hub from running a quarter of the suite, and widening whenever the mapping cannot be trusted, with the reason printed, keeps a guessed subset from passing silently. The breadth limit and the hub threshold are fixed values of the commit checks, read from no declaration, so no declaration of either can be invalid: a file named by more than twelve test files is shared furniture, such as the toolchain profile every scaffolding test writes, and the hub threshold counts test functions rather than files because functions are what a run costs.

#### LLR-613

- **title**
  - before: The canary list is fixed-size and checked first, and a new scaffold ships a starter set
  - after: The canary list is capped and checked before any lint or test runs
- **detail**
  - before: The canary configuration reads the list's path and its inclusive cap from the toolchain profile, the shipped list path and twenty when undeclared, and refuses a cap that is not a positive whole number before anything runs. Every run of the commit checks reads the list before any lint or test starts, a change of records alone included, and refuses, naming the list and the cause, a list that is absent or holds no entry, an entry listed twice, more entries than the cap, or an entry naming a test file that does not exist or, with a change selector, an entry that is not a test node, names a test its file does not define, or names a parametrized case, its parameters included, that the test runner does not collect from its file; a list at its cap passes. With no change selector and a declared stack-native canary command, the list is not read. A new scaffold of a stack with a change selector ships a starter list naming a starter test marked as a canary, registers the canary marker in its shipped test configuration and names the commit checks as its commit suite; a scaffold of a stack with no selector ships neither starter, declares no selector and keeps the smoke suite as its commit suite.
  - after: The canary configuration reads the list's path and its inclusive cap from the toolchain profile, the shipped list path and twenty when undeclared, and refuses a cap that is not a positive whole number before anything runs. Every run of the commit checks reads the list before any lint or test starts, a change of records alone included, and refuses, naming the list and the cause, a list that is absent or holds no entry, an entry listed twice, more entries than the cap, or an entry naming a test file that does not exist or, with a change selector, an entry that is not a test node, names a test its file does not define, or names a parametrized case, its parameters included, that the test runner does not collect from its file; a list at its cap passes. With no change selector and a declared stack-native canary command, the list is not read.
- **rationale**
  - before: A fixed-size floor that every behaviour commit runs is only a floor while it stays small and real: a cap stops it growing back into the suite, and a list that is absent, empty or names a test that is gone would let a commit pass without its floor. Checking the list on every run, a change of records alone included, catches it at the commit that broke it.
  - after: A capped floor that every behaviour commit runs is only a floor while it stays small and real: a cap stops it growing back into the suite, and a list that is absent, empty or names a test that is gone would let a commit pass without its floor. Checking the list on every run, a change of records alone included, catches it at the commit that broke it.

#### LLR-616

- **detail**
  - before: One shared reader answers whether a worktree's landing record is a green run on an expected tree: it accepts a record that parses, holds every field with its type, exit status zero and the expected tree's identity, and otherwise refuses, naming the record and the cause, absent, unreadable, malformed, not green, or another tree, which says the tree moved after the run, never raising. The landing step's verification mode checks the staged tree, or a named tree, through it and prints the trailer line when the record holds. The merge slot's refresh, where the lane declares a landing suite, runs the landing step on the refreshed tree at the slot's tier, with the stage the work item pins its checks to when it pins one, and verifies the record it wrote against that tree. Before merging a branch whose tip records landing checks, the slot verifies the lane worktree's record against the tip's tree, merges nothing on a refusal, and gives the merge commit the landing commit's trailer line.
  - after: One shared reader answers whether a worktree's landing record is a green run on an expected tree, and answers every input with a verdict, an unreadable or malformed record included: it accepts a record that parses, holds every field with its type, exit status zero and the expected tree's identity, and refuses any other, naming the record and the cause, absent, unreadable, malformed, not green, or another tree, which says the tree moved after the run. The landing step's verification mode checks the staged tree, or a named tree, through it and prints the trailer line when the record holds. The merge slot refreshes a branch that is not merge-ready in the slot before merging it. A refresh where the lane declares a landing suite runs the landing step on the refreshed tree at the slot's tier, with the stage the work item pins its checks to when it pins one, and verifies the record it wrote against that tree. Before merging a branch whose lane declares a landing suite, the slot verifies the lane worktree's record against the tip's tree, merges nothing on a refusal, and gives the merge commit the landing commit's trailer line; the one exemption is an adjudication branch, whose refresh runs no checks and which merges with no landing record. So no other branch whose lane declares a landing suite merges without a verified record.
- **rationale**
  - before: A hand landing and the merge slot clear a tree by the same reading, so neither can land on a record the other would refuse. The trailer line puts the run's result on the landing commit as a durable record; it is never read as a gate, because a message can be copied onto a tree nobody checked.
  - after: A hand landing and the merge slot clear a tree by the same reading, so neither can land on a record the other would refuse. The slot's gate reads two records, each verified against what it names: the refresh's passed-checks record, which names its commit's own tree and parent and is checked against them, makes a branch merge-ready, and the landing record in the lane's worktree is checked against the tip's tree. The landing trailer a commit carries is never read as a gate: it puts the run's result on the landing commit as a durable record, and a message can be copied onto a tree nobody checked. An adjudication branch's refresh runs no checks, because its change is records no product suite can speak to, so it has no landing run to verify.

#### LLR-619 (new)

- sr_refs: ['SR-252']
- title: A new scaffold of a stack with a change selector ships a starter canary set, and one with no selector keeps its smoke suite
- detail: A new scaffold of a stack with a change selector ships a starter canary list its commit checks accept, naming a starter test marked as a canary that passes, registers the canary marker in its shipped test configuration, and names the commit check suite as its commit suite. A new scaffold of a stack with no change selector ships neither the starter list nor the starter test, declares no change selector in its toolchain profile, and keeps the smoke suite as its commit suite.
- rationale: A new scaffold's commit suite must pass as generated, as every scaffold must, and the commit checks refuse an absent canary list, so a scaffold whose commit suite is the commit checks ships the starter set they read, with the marker its starter test carries registered where its test runner reads markers. For a stack with no change selector the kit has no starter test in the stack's own language, so its scaffold keeps the smoke suite it already passes, and its profile says outright that no change selector applies.
- test_refs: TC-735
- status: Drafted
- phase: 6
- constrains: ['IF-014', 'IF-022', 'IF-037', 'IF-329']

#### TC-727

- **verifies**
  - before: ['SR-252', 'LLR-611', 'IF-022']
  - after: ['SR-252', 'LLR-611']
- **method**
  - before: Read the selection over in-memory test indexes: a changed and a deleted test file; records, lint-held state, a declared generated view and the canary list; a source module named by import, by load, by file name and through a shared helper; a non-source file named by a few tests and by more than the breadth limit; a module the spine links to a test file; a shared module past the hub threshold changed inside one definition and outside every definition; the harness configuration, a fixture helper, a fixture hook, unreadable fixture code and an unavailable base; and an unnamed source file. Then run the commit checks in a real repository over a staged one-module change, a change of records alone, an untracked unnamed file, a change with a failing lint, an explicit wide request and a harness configuration change, run the commit checks' command with a base revision that does not exist, and read the lints a profile declaring none would run.
  - after: Read the selection over in-memory test indexes: a changed and a deleted test file; records, lint-held state, a declared generated view and the canary list; a source module named by import, by load, by file name and through a shared helper; a non-source file named by a few tests, by more than the breadth limit with and without a test naming the repository's own copy, and by exactly twelve and by thirteen test files, one of them naming the repository's own copy; a module the spine links to a test file; a shared module past the hub threshold changed inside one definition and outside every definition, and one whose tests hold exactly 150 and then 151 test functions, changed inside one definition; the harness configuration, a fixture helper, a fixture hook, unreadable fixture code and an unavailable base; and an unnamed source file. Then run the commit checks in a real repository over a staged one-module change, a change of records alone, an untracked unnamed file, a change with a failing lint, a change whose selected test fails while the lint passes, an explicit wide request and a harness configuration change, run the commit checks' command with a base revision that does not exist, and read the lints a profile declaring none would run.
- **expected**
  - before: Satisfies SR-252 through LLR-611: the existing changed test file runs and the deleted one does not; records, lint-held state, the generated view and the canary list run the lints and no test; each naming route selects its tests, the helper's users included; the few tests naming the file are selected, and past the breadth limit only those naming the repository's own copy, or none, reported as too broad; the spine-linked test file is selected; the hub is narrowed to its own tests, the mentions of the touched definition and the tagged evidence, and kept whole when the change is outside every definition; each of the harness, the hook, the unreadable fixture code, the unavailable base (the command with the revision that does not exist included, which plans and runs rather than refusing) and the wide request runs the smoke tier and then the canary set with the reason printed, while the fixture helper selects its users; the unnamed file is reported unmapped and the run passes; the one-module change runs its test and the canary node in one invocation beside the lints, which run; the failing lint fails the run; and the default lints are the gate harness at the smoke tier with its test step left out.
  - after: Satisfies SR-252 through LLR-611: the existing changed test file runs and the deleted one does not; records, lint-held state, the generated view and the canary list run the lints and no test; each naming route selects its tests, the helper's users included; the few tests naming the file are selected, and past the breadth limit only those naming the repository's own copy, or none, reported as too broad; the file named by twelve test files keeps all twelve, and the file named by thirteen keeps only the one naming the repository's own copy; the spine-linked test file is selected; the hub is narrowed to its own tests, the mentions of the touched definition and the tagged evidence, and kept whole when the change is outside every definition; the tests holding 150 test functions are kept whole, and those holding 151 are narrowed to the module's own test file; each of the harness, the hook, the unreadable fixture code, the unavailable base (the command with the revision that does not exist included, which plans and runs rather than refusing) and the wide request runs the smoke tier and then the canary set with the reason printed, while the fixture helper selects its users; the unnamed file is reported unmapped and the run passes; the one-module change runs its test and the canary node in one invocation beside the lints, which run; the failing lint fails the run, and the failing selected test fails it while the lint passes; and the default lints are the gate harness at the smoke tier with its test step left out.
- **evidence** (regenerated from the tags): gained `tests/test_check_iterate.py::test_a_failing_selected_test_fails_the_run`, `tests/test_check_iterate.py::test_the_breadth_limit_is_twelve_test_files`, `tests/test_check_iterate.py::test_the_hub_threshold_is_150_test_functions`; lost none

#### TC-728

- **verifies**
  - before: ['SR-252', 'LLR-612', 'IF-022']
  - after: ['SR-252', 'LLR-612']

#### TC-729

- **verifies**
  - before: ['SR-252', 'LLR-613', 'IF-022', 'IF-329']
  - after: ['SR-252', 'LLR-613']
- **method**
  - before: Run the commit checks in a real repository over canary lists at their cap and one over it, with a duplicate entry, with entries naming a missing test file, a test the file does not define, a missing class and a file with no test node, with a class method and a parametrized case its file collects, with a parametrized case whose parameter the parametrization does not make and one on a test that takes no parameter, absent, empty and holding only a comment under a change of records alone, and over caps of zero and of a word; read a profile with no canary declaration, this repository's own list, and a profile declaring no selector and a canary command with no list. Scaffold a new project for the reference stack and for a stack with no selector.
  - after: Run the commit checks in a real repository over canary lists at their cap and one over it, with a duplicate entry, with entries naming a missing test file, a test the file does not define, a missing class and a file with no test node, with a class method and a parametrized case its file collects, with a parametrized case whose parameter the parametrization does not make and one on a test that takes no parameter, absent, empty and holding only a comment under a change of records alone, and over caps of zero and of a word; read a profile with no canary declaration, this repository's own list against its declared cap and the test runner's collection, and a profile declaring no selector and a canary command with no list.
- **tier**
  - before: Full
  - after: Smoke
- **expected**
  - before: Satisfies SR-252 through LLR-613: the list at its cap passes and the class method and the collected parametrized case are real tests, while both uncollected cases are refused, each named; every other list and both caps refuse, naming the list or the cap and the cause, before any lint runs, the change of records alone included; the undeclared profile reads the shipped list path and a cap of twenty; this repository's list holds sixteen real tests within its cap; the stack with no selector and a canary command passes without a list; the reference scaffold ships a starter list its commit checks accept, a starter test that passes as a canary, the canary marker and the commit checks as its commit suite; the scaffold with no selector ships neither starter, declares no selector and keeps the smoke suite.
  - after: Satisfies SR-252 through LLR-613: the list at its cap passes and the class method and the collected parametrized case are real tests, while both uncollected cases are refused, each named; every other list and both caps refuse, naming the list or the cap and the cause, before any lint runs, the change of records alone included; the undeclared profile reads the shipped list path and a cap of twenty; this repository's list is non-empty, within its declared cap, and every entry is a test the test runner collects; the stack with no selector and a canary command passes without a list.
- **evidence** (regenerated from the tags): gained none; lost `tests/test_profile.py::test_a_python_scaffold_ships_the_iterate_checks_with_a_starter_canary_set`, `tests/test_profile.py::test_node_scaffold_gates_python_artifacts_and_appends_checklist`

#### TC-730

- **verifies**
  - before: ['SR-252', 'LLR-614', 'IF-022', 'IF-037']
  - after: ['SR-252', 'LLR-614']

#### TC-731

- **verifies**
  - before: ['SR-252', 'LLR-615', 'IF-330', 'IF-315']
  - after: ['SR-252', 'LLR-615']

#### TC-732

- **verifies**
  - before: ['SR-252', 'LLR-616', 'IF-330', 'IF-332']
  - after: ['SR-252', 'LLR-616']
- **method**
  - before: Read the landing record through the shared reader and the landing step's verification mode when absent, not text, cut off mid-value, missing a field, red, and naming a tree before a late edit was staged, and through a named tree. Drive the merge slot over a lane declaring a landing suite whose line names the tier: refresh and merge it at the smoke tier; refresh a lane pinned to a stage through a declared gate line taking the stage, an unpinned one, and a pinned one whose line cannot take it; and refuse the merge of a refreshed lane whose record was then removed.
  - after: Read the landing record through the shared reader and the landing step's verification mode when absent, not text, cut off mid-value, missing a field, holding in turn each field with a value of the wrong type (a number for each text field, a text and a truth value for the exit status), red, and naming a tree before a late edit was staged, and through a named tree. Drive the merge slot over a lane declaring a landing suite whose line names the tier: refresh and merge it at the smoke tier; refresh a lane pinned to a stage through a declared gate line taking the stage, an unpinned one, and a pinned one whose line cannot take it; refuse the merge of a refreshed lane whose record was then removed; merge lanes never refreshed, one with a passing suite, one with a failing suite and one whose record is lost after the slot's own refresh; and merge a never-refreshed adjudication lane declaring a landing suite.
- **expected**
  - before: Satisfies SR-252 through LLR-616: each record is refused naming the record and its cause, absent, unreadable, malformed, not green, or the tree moved after the landing run, and the verification mode exits nonzero; the green record holds for its tree, named or staged, and the mode prints its trailer line; the refresh runs the landing step at the slot's tier and records its pass; the pinned stage reaches the gate, the unpinned refresh passes none, and the line that cannot take the pin refuses the refresh, naming it; the merge commit carries the trailer line, and the slot merges nothing when the record is gone, naming why.
  - after: Satisfies SR-252 through LLR-616: each record is refused naming the record and its cause, absent, unreadable, malformed, each wrong-typed field named, not green, or the tree moved after the landing run, and the verification mode exits nonzero; the green record holds for its tree, named or staged, and the mode prints its trailer line; the refresh runs the landing step at the slot's tier and records its pass; the pinned stage reaches the gate, the unpinned refresh passes none, and the line that cannot take the pin refuses the refresh, naming it; the merge commit carries the trailer line, and the slot merges nothing when the record is gone, naming why; the lane never refreshed is refreshed in the slot, its landing suite run and its record verified, and merges with the trailer line, while the failing suite's lane and the lane whose record was lost after the slot's refresh merge nothing, naming why; the adjudication lane's refresh runs no checks, and it merges with no landing record and no trailer line.
- **evidence** (regenerated from the tags): gained `tests/test_integrate_station.py::test_an_adjudication_lane_declaring_a_landing_suite_merges_with_no_landing_record`, `tests/test_integrate_station.py::test_an_unrefreshed_lane_is_refreshed_in_the_slot_and_its_record_verified_before_the_merge`, `tests/test_landing_checks.py::test_the_shared_reader_refuses_a_field_of_the_wrong_type`; lost none

#### TC-733

- **verifies**
  - before: ['SR-252', 'LLR-617', 'IF-331', 'IF-315']
  - after: ['SR-252', 'LLR-617']

#### TC-734

- **verifies**
  - before: ['SR-252', 'LLR-618', 'IF-330']
  - after: ['SR-252', 'LLR-618']
- **method**
  - before: Read the shipped commit hook's landing report line, then run the hook report on the declared trunk during a squash with no record, with a record for another tree and with a matching green record; after the landing commit; on another branch during a merge; and on a trunk whose landing setting is absent.
  - after: Read the shipped commit hook's landing report line, then run the hook report on the declared trunk during a squash with no record, with a record for another tree and with a matching green record; on the declared trunk during a merge stopped before its commit, with no record, with a record for another tree and with a matching green record; after the landing commit; on another branch during a merge; and on a trunk whose landing setting is absent.
- **expected**
  - before: Satisfies SR-252 through LLR-618: the hook runs the report without changing its exit; the missing and other-tree records each print a warning naming the cause and the landing step and the report exits zero; the matching record, the finished commit, the other branch and the absent setting print nothing.
  - after: Satisfies SR-252 through LLR-618: the hook runs the report without changing its exit; during the squash and during the merge on the declared trunk, the missing and other-tree records each print a warning naming the cause and the landing step and the report exits zero, and the matching record prints nothing; the finished commit, the other branch and the absent setting print nothing.
- **evidence** (regenerated from the tags): gained `tests/test_landing_checks.py::test_the_hook_reports_a_merge_on_the_declared_trunk_without_a_valid_record`; lost none

#### TC-735 (new)

- verifies: ['SR-252', 'LLR-619']
- level: Integration
- method: Scaffold a new project for the reference stack and read its commit suite, its test configuration's markers, the commit checks' plan over its starter list and a run of its tests marked as canaries; scaffold one for a stack with no change selector and read its starter list and test, its toolchain profile's selector and its commit suite.
- tier: Full
- expected: Satisfies SR-252 through LLR-619: the reference scaffold names the commit checks as its commit suite and registers the canary marker, its commit checks plan over its starter list without a refusal, and its one test marked as a canary passes; the scaffold with no selector holds neither the starter list nor the starter test, declares no selector and keeps the smoke suite as its commit suite.
- automated: Yes
- status: Drafted
- phase: 6
- evidence: tests/test_profile.py::test_a_python_scaffold_ships_the_iterate_checks_with_a_starter_canary_set; tests/test_profile.py::test_node_scaffold_gates_python_artifacts_and_appends_checklist

## 3. The choices the build made, and why

The spec's Context settles the three open choices (LLR-611's values, the
scaffold row's parent, LLR-616's trigger). What was left to the build:

- **LLR-611's values, confirmed in the code first.** The shipped iterate step
  holds both as module constants read from no declaration: the breadth limit
  is twelve (`len(hits) <= 12` keeps every file naming a non-source file; past
  it, only those whose naming line also spells the repository's own tree, if
  they are twelve or fewer, else none), and the hub threshold is 150 (the
  candidates' test functions `> 150` narrow). Nothing in `docs/stack.ini`,
  the template or the step's configuration reader names either. The code
  matched the coordinator's reading, so the build went on. The row states
  "twelve test files" and "150 test functions" and both boundaries (twelve or
  fewer kept, more trimmed; 150 or fewer kept whole, more narrowed); the
  rationale says they are fixed and read from no declaration (so no invalid
  declaration exists to refuse). The clause "or none, reported as too broad"
  is the accepted text unchanged; the case where the repository's own readers
  are themselves more than twelve is not stated, as before.
- **LLR-619's `constrains`: IF-014, IF-022, IF-037 and IF-329.** LLR-613
  constrained IF-022 and IF-329. Both stay on LLR-613: it reads the list's
  path, its cap and the stack-native canary command from the toolchain
  profile (IF-022) and validates the list in its format (IF-329). LLR-619
  crosses four interfaces already in the registry, each named by a clause of
  its detail: the files a scaffold writes into the destination (IF-014, the
  scaffolder's own output; the starter list and test are written or withheld
  there, and the shipped test configuration carries the marker); the
  toolchain profile (IF-022), where the scaffold of a stack with no selector
  declares no change selector; the process settings (IF-037), whose
  required-checks table names the commit suite, the commit check suite or
  the smoke suite; and the canary list (IF-329), the starter list the commit
  checks accept. So IF-022 and IF-329 belong to both rows, for different
  crossings (LLR-613 reads them, LLR-619 writes them into a new scaffold),
  and IF-014 and IF-037 to LLR-619 alone. No interface was added. TC-735
  names none (it verifies SR-252 and LLR-619 only).
- **The `Implements:` lines.** The two docstrings in
  `project-trajectory/scripts/bootstrap.py` that carried LLR-613 for the
  scaffold behaviour (the non-Python stack's selector and commit suite, and
  the copy pass's withholding of the canary starters) now cite LLR-619. The
  two in `iterate_checks.py` that cite LLR-613 (the configuration reader and
  the list's validation) stay: they are the canary configuration. The
  comment-only RESYNC entry, "The scaffolder's starter canary set cites the
  design row that now states it [since 8b308aecb]", follows WI-1104's
  precedent.
- **LLR-616's trigger, read from the merge slot before writing it.** The
  slot's merge ladder: the merge-ready check (trunk an ancestor, and the tip
  a refresh commit whose passed-checks record verifies against its own tree
  and parent, with checks `landing` or `none`, and the watermark fold); a
  branch not merge-ready is refreshed in the slot (the pessimistic sequence)
  and checked again; then the landing-record check, which returns nothing to
  verify when the tip's passed-checks record says `none` (the adjudication
  arm, whose refresh ran no checks), or when the lane worktree's landing
  setting is absent, refuses on an invalid setting, and otherwise verifies the
  lane worktree's record against the tip's tree and hands the trailer line
  to the merge commit. The refresh runs the landing step wherever the lane
  worktree declares a landing suite. The code matched the spec's reading, so
  no code changed. The row states the trigger as that policy condition, the
  in-slot refresh, and the adjudication exemption; "never raising" became
  "answers every input with a verdict, an unreadable or malformed record
  included"; the rationale names which record gates (the refresh's
  passed-checks record, verified against the tree and parent it names, and
  the landing record in the lane's worktree) and which never does (the
  landing trailer a commit carries).
- **TC-729's tier is now `Smoke`.** With the two scaffold tests moved to
  TC-735, every test TC-729 names is in `tests/test_check_iterate.py`, a
  smoke-tier module; a `Full` case with no slow evidence draws the tier
  advisory once accepted. TC-735 is `Full` (`tests/test_profile.py` is slow).
- **TC-729's "every entry collected".** The test now runs the test runner's
  collection over this repository's listed nodes (`pytest --collect-only -q`
  in a subprocess) and asserts it collects exactly the listed set, beside the
  non-empty, unique and within-cap checks and the shipped validation. The
  count of sixteen and the literal cap of twenty are gone (the cap is read
  from the declaration). It adds about 1.5 s to that one smoke test.
- **SR-252's wording.** "Capped" replaces "fixed-size" (LLR-613's title and
  rationale too). The refusal is bounded "wherever a landing suite is
  declared" to the landing step and the merge slot, with the merge slot's one
  exemption; the hook's report is advisory. The scaffold clause is a sentence
  of its own ("A new scaffold ... shall ship"), since the harness is not what
  scaffolds; `FIRST-RUN-ADOPTER` joins `hat_refs`; the rationale gives the
  scaffold's reason (SR-010's scaffold that passes as generated, and the
  canary list's refusal), the bound's reason (the routes the kit lands
  through; what the hook can and cannot see), the exemption's reason, and the
  fan-out as nine design rows.

## 4. Clause-to-test tables

Tests are in `tests/test_check_iterate.py` (TI), `tests/test_landing_checks.py`
(TL), `tests/test_integrate_station.py` (TS) and `tests/test_profile.py` (TP).
A breakage id names a run in section 5. **New** marks a test this branch added.

### TC-727 (LLR-611)

| Clause | Driving test | Breakage |
|---|---|---|
| the change since the base, index, working tree and untracked files included | TI `test_a_one_script_change_runs_the_tests_naming_it_and_the_canary_set` (staged), `test_an_unmapped_behaviour_file_is_reported_and_does_not_fail` (untracked) | |
| the declared lints, or the gate harness at the smoke tier with its test step left out, beside the tests | TI `test_this_repos_lints_are_its_declared_strict_lints`, `test_an_absent_iterate_section_reads_the_shipped_defaults`, `test_a_one_script_change_...` | |
| records, lint-held state, non-source generated views, the canary list: lints, no test | TI `test_a_change_of_records_and_lint_held_state_runs_no_test`, `test_a_declared_generated_view_runs_no_test_and_a_generated_test_file_does`, `test_a_change_of_records_alone_runs_the_lints_and_no_test` | |
| changed test files that exist; tests importing, loading or naming a module, directly or through a helper; tests naming a non-source file; spine-linked tests | TI `test_a_changed_test_file_selects_itself_and_a_deleted_one_does_not`, `test_a_test_names_a_module_by_import_by_load_and_by_file_name`, `test_a_helper_carries_what_it_names_and_conftest_carries_nothing`, `test_an_inventory_of_script_names_does_not_name_each_script`, `test_a_non_python_file_selects_the_tests_that_name_it`, `test_a_spine_linked_test_file_is_selected_for_its_module`, `test_a_spine_link_outside_the_index_is_skipped_and_only_test_files_can_run` | |
| the canary nodes outside those files, in one invocation | TI `test_the_one_run_names_the_focus_files_and_the_canary_nodes_outside_them`, `test_a_one_script_change_...` | |
| the breadth limit is twelve: a file named by twelve or fewer keeps every one | TI **new** `test_the_breadth_limit_is_twelve_test_files` (twelve files, the number stated as a literal) | B1 |
| named by more: only the tests naming the repository's own copy, or none, reported as too broad | TI **new** `test_the_breadth_limit_is_twelve_test_files` (thirteen), `test_a_broadly_named_file_keeps_only_the_readers_of_the_repos_own_copy` (with and without the own-copy reader) | B2 |
| the hub threshold is 150: more than 150 and only named definitions touched, narrowed to own tests, mentions, tagged evidence | TI **new** `test_the_hub_threshold_is_150_test_functions` (151, literal), `test_a_shared_module_is_narrowed_to_its_own_tests_mentions_and_tagged_evidence`, `test_a_changed_line_names_its_definition_and_that_definitions_requirements`, `test_a_definitions_design_rows_are_followed_before_its_system_requirement` | B4 |
| 150 or fewer, or a change outside every definition, keeps them all | TI **new** `test_the_hub_threshold_is_150_test_functions` (150), `test_a_shared_module_changed_outside_a_definition_keeps_every_test`, `test_comments_imports_and_the_docstring_touch_nothing_and_loose_code_is_whole` | B3 |
| harness configuration, fixture hook, fixture code outside a helper, unavailable base, wide request: smoke tier then canary set, reason printed | TI `test_what_no_selection_can_be_honest_about_widens`, `test_a_conftest_helper_selects_its_users_and_a_conftest_hook_widens`, `test_a_widened_run_is_the_smoke_tier_then_the_canary_set`, `test_a_harness_change_or_wide_widens_to_the_smoke_tier_and_says_why`, `test_an_unavailable_comparison_base_widens_and_says_so` | |
| an unmapped behaviour file is printed and does not fail | TI `test_an_unmapped_behaviour_file_is_reported_and_does_not_fail`, `test_an_unnamed_source_file_is_reported_unmapped_not_dropped` | |
| a failing lint fails the run | TI `test_a_failing_lint_fails_the_run` | |
| a failing test step fails the run (a real repository, the lint passing) | TI **new** `test_a_failing_selected_test_fails_the_run` | B5 |

How the values are pinned: the existing breadth and hub tests build their
fixtures from the step's own constants (`BROAD_MENTION + 1` files,
`HUB_FUNCTIONS // 4 + 1` functions per file), so they pass whatever the
constant holds; B1 to B4 show them passing under each changed value. The two
new tests state the numbers as literals (eleven files plus the own-copy
reader, then a thirteenth; 150 and then 151 test functions, each count also
asserted), so each fails when either value moves by one in either direction.

### TC-728 (LLR-612), TC-730 (LLR-614), TC-731 (LLR-615), TC-733 (LLR-617)

Only the `verifies` cell changed (the interfaces each design row constrains
removed); method, expected and evidence are unchanged, and their
clause-to-test tables are WI-1111's (`docs/plans/WI-1111/record.md` section 3,
as amended by its review rounds), which still hold.

### TC-729 (LLR-613)

| Clause | Driving test (TI) | Breakage |
|---|---|---|
| list path and cap from the profile, defaults the shipped path and twenty | `test_an_absent_iterate_section_reads_the_shipped_defaults` | |
| a cap that is not a positive whole number refuses before running | `test_an_unusable_iterate_declaration_refuses_before_running[zero-cap, word-cap]` | |
| read before any lint or test, records alone included | every canary case's `_refusal` (no lint ran); `test_an_absent_or_empty_canary_list_refuses_even_a_change_of_records` | |
| absent; no entry | `test_an_absent_or_empty_canary_list_refuses_even_a_change_of_records` (three cases) | |
| an entry listed twice | `test_a_canary_list_with_a_duplicate_refuses` | |
| more entries than the cap; at the cap passes | `test_a_canary_list_at_its_cap_passes_and_one_over_refuses` | |
| a missing file; not a test node; a test the file does not define; an uncollected parametrized case | `test_a_canary_entry_naming_no_test_refuses` (four cases), `test_a_canary_entry_names_a_class_method_and_a_real_parametrized_case` | |
| no selector with a canary command: the list is not read | `test_a_stack_with_no_selector_runs_its_smoke_tier_and_canary_command` (no list) | |
| this repository's list: non-empty, within its declared cap, every entry a test the runner collects (no count) | `test_this_repos_canary_set_is_capped_and_every_node_it_lists_is_a_real_test` (rewritten) | B6 |

`test_the_template_and_this_repo_declare_the_iterate_suite` stays tagged
TC-729 (the template's shipped list path and cap of twenty); it scaffolds
nothing.

### TC-732 (LLR-616)

| Clause | Driving test | Breakage |
|---|---|---|
| accepts a parsed record with every field and its type, exit zero, the expected tree | TL `test_a_record_for_another_tree_is_refused_after_the_tree_moves` (holds, staged and named), **new** `test_the_shared_reader_refuses_a_field_of_the_wrong_type` (the green control) | |
| refuses absent, naming the record | TL `test_the_shared_reader_refuses_an_absent_record_in_every_route` | |
| refuses unreadable, malformed (cut off, a missing field), not green | TL `test_the_shared_reader_refuses_a_corrupt_or_red_record` (four cases) | |
| malformed: a field holding the wrong type, each of the seven, a truth value as the exit status included | TL **new** `test_the_shared_reader_refuses_a_field_of_the_wrong_type` | B7, B8 |
| answers every input with a verdict | the reader tests above, each asserting a refusal returned (B7 shows the reader raising when the type check is dropped) | B7 |
| refuses another tree, saying the tree moved | TL `test_a_record_for_another_tree_is_refused_after_the_tree_moves` | |
| the verification mode: staged or named tree, trailer printed; exits nonzero on a refusal | TL `test_a_record_for_another_tree_...`, `test_the_shared_reader_refuses_an_absent_record_in_every_route` | |
| a branch not merge-ready is refreshed in the slot before it merges | TS **new** `test_an_unrefreshed_lane_is_refreshed_in_the_slot_and_its_record_verified_before_the_merge` (never refreshed, not merge-ready, merged) | B9 |
| the refresh runs the landing step at the slot's tier, with the pinned stage, and verifies its record | TS `test_a_declared_landing_suite_runs_at_the_refresh_and_its_trailer_rides_the_merge`, `test_the_refresh_carries_the_checks_stage_pin_into_the_declared_landing_suite`, **new** the in-slot test (green: the refresh's summary `landing PASS (landing: 7 passed in 0.10s (smoke))`; red: nothing merged, no record) | |
| before merging where the lane declares a suite: the lane worktree's record verified against the tip's tree, nothing merged on a refusal | TS `test_the_slot_merges_nothing_when_the_landing_record_no_longer_holds`, **new** the in-slot test (the record lost after the slot's own refresh) | B10 |
| the merge commit carries the trailer line | TS `test_a_declared_landing_suite_runs_at_the_refresh_...`, **new** the in-slot test | |
| the one exemption: an adjudication branch, its refresh running no checks, merges with no landing record | TS **new** `test_an_adjudication_lane_declaring_a_landing_suite_merges_with_no_landing_record` | B11 |

The in-slot test's red half is guarded twice in the code (the landing step's
nonzero exit refuses the refresh, and the record check after it would refuse
it too), so no one-line breakage turns it green; its assertion names the
first refusal.

### TC-734 (LLR-618)

| Clause | Driving test (TL) | Breakage |
|---|---|---|
| the hook runs the report and keeps its exit | `test_the_shipped_hook_runs_the_report_and_keeps_its_exit` | |
| a squash on the declared trunk, the setting declared: a warning when the record is absent or names another tree; nothing when it holds | `test_the_hook_reports_a_landing_commit_without_a_valid_record` | |
| a merge on the declared trunk, stopped before its commit: the same three | **new** `test_the_hook_reports_a_merge_on_the_declared_trunk_without_a_valid_record` | B12 |
| nothing off the trunk, off a merge or squash, or with the setting absent | `test_the_hook_is_silent_off_a_landing_commit_or_without_the_setting`, **new** the merge test (silent before the merge starts) | |

### TC-735 (LLR-619)

| Clause | Driving test (TP) |
|---|---|
| a stack with a change selector: a starter canary list its commit checks accept | `test_a_python_scaffold_ships_the_iterate_checks_with_a_starter_canary_set` (the commit checks' plan over the fresh scaffold exits 0; the list is read and validated first) |
| naming a starter test marked as a canary that passes | same (`-m canary`: `1 passed`) |
| registers the canary marker in its shipped test configuration | same (the scaffold's `pytest.ini` holds `canary:`) |
| names the commit check suite as its commit suite | same (`[required-checks] commit = "iterate"`) |
| a stack with no change selector: neither starter | `test_node_scaffold_gates_python_artifacts_and_appends_checklist` (no `tests/canary.txt`, no `tests/test_canary.py`) |
| declares no change selector in its toolchain profile | same (`selector = none`, not `auto`) |
| keeps the smoke suite as its commit suite | same (`commit = "smoke"`) |

Both tests are TC-729's, re-tagged unchanged; neither is new, so neither owes
a breakage.

## 5. The breakage runs

Each new test passed on the code as it stands first (it drives behaviour the
code already has), then went red under a one-line breakage of the code it
guards: a byte-exact replace (the old line occurring exactly once), the
module's bytecode cleared and none written, the one test run by node id with
`--basetemp D:/rt1119/pt/brk`, the file restored byte for byte in the same
process, and `git status --porcelain` compared before and after (empty
before, unchanged after, every run). The runner is
`D:/rt1119/breakage.py`, outside the repository; it ran at `f49aefa32`.
Where a "still green" test is named, it is an existing test run under the
same breakage, to show what the new test pins that the old one did not.

<!-- fig: cmd="python -I D:/rt1119/breakage.py . (one byte-exact replace per row, one pytest node, restore)" rev="f49aefa32, 2026-12-07" -->
| Id | File: line before -> after | Test (red) | Failing assertion | Result | Still green |
|---|---|---|---|---|---|
| B1 | `iterate_checks.py`: `BROAD_MENTION = 12` -> `BROAD_MENTION = 11` | TI `test_the_breadth_limit_is_twelve_test_files` | `assert (1 == 12)` (twelve files trimmed to the own-copy reader) | `1 failed in 0.40s` | `test_a_broadly_named_file_keeps_only_the_readers_of_the_repos_own_copy`: `1 passed in 0.13s` |
| B2 | the same -> `BROAD_MENTION = 13` | TI `test_the_breadth_limit_is_twelve_test_files` | `assert ([...] == ['tests/test_live.py']`, "Left contains 12 more items" (thirteen kept) | `1 failed in 0.22s` | the same: `1 passed in 0.12s` |
| B3 | `iterate_checks.py`: `HUB_FUNCTIONS = 150` -> `HUB_FUNCTIONS = 149` | TI `test_the_hub_threshold_is_150_test_functions` | `assert (1 == 2)` (150 functions narrowed) | `1 failed in 0.21s` | `test_a_shared_module_is_narrowed_to_its_own_tests_mentions_and_tagged_evidence`: `1 passed in 0.14s` |
| B4 | the same -> `HUB_FUNCTIONS = 151` | TI `test_the_hub_threshold_is_150_test_functions` | `assert ['tests/test_...st_filler.py'] == ['tests/test_...n_harness.py']` (151 kept whole) | `1 failed in 0.30s` | the same: `1 passed in 0.13s` |
| B5 | `iterate_checks.py`: `worst = worst or code` -> `worst = worst or (0 if label == "tests" else code)` (a failing test step ignored) | TI `test_a_failing_selected_test_fails_the_run` | `assert code == 1` fails: the run exits 0 and prints `iterate: passed` | `1 failed in 7.04s` | `test_a_failing_lint_fails_the_run`: `1 passed in 6.48s` |
| B6 | `tests/canary.txt`: `tests/test_dogfood_sync.py::test_stack_ini_declares_every_template_section` -> `tests/test_dogfood_sync.py::stack_section_drift` (a helper the module defines, not a test) | TI `test_this_repos_canary_set_is_capped_and_every_node_it_lists_is_a_real_test` | the collection's exit is nonzero, `15 tests collected` of the 16 listed (the shipped validation and the definition check both pass the helper) | `1 failed in 1.70s` | |
| B7 | `kitlib/landing.py`: `if not isinstance(value, kind) or isinstance(value, bool):` -> `if value is None or isinstance(value, bool):` (the type check dropped) | TL `test_the_shared_reader_refuses_a_field_of_the_wrong_type` | `AttributeError: 'int' object has no attribute 'strip'` (the reader raises instead of answering) | `1 failed in 10.03s` | |
| B8 | the same line -> `if not isinstance(value, kind):` (a truth value taken for an exit status) | TL `test_the_shared_reader_refuses_a_field_of_the_wrong_type` | `AssertionError: ('exit_status', False)`, `assert not True` (the record accepted) | `1 failed in 11.11s` | `test_the_shared_reader_refuses_a_corrupt_or_red_record`: `4 passed in 44.28s` |
| B9 | `integrate.py`: `_sha, refusal = refresh(root, branch, tier)` -> `_sha, refusal = None, None` (no in-slot refresh) | TS `test_an_unrefreshed_lane_is_refreshed_in_the_slot_and_its_record_verified_before_the_merge` | `assert 'wi-401 is still not merge-ready after its in-slot refresh ...' is None` | `1 failed in 25.86s` | |
| B10 | `integrate.py`: `landing_line, refusal = _landing_record_refusal(root, branch)` -> `landing_line, refusal = _landing_record_refusal(root, branch)[0], None` (the pre-merge refusal dropped, the trailer kept) | TS the same test (its lost-record half) | `assert (None)`: the lane whose record was lost after the slot's refresh merged | `1 failed in 76.06s (0:01:16)` | |
| B11 | `integrate.py`: `if passed is None or passed.checks != "landing":` -> `if passed is None:` (no adjudication exemption) | TS `test_an_adjudication_lane_declaring_a_landing_suite_merges_with_no_landing_record` | `assert 'the landing record of wi-401 does not hold (no landing record at ...' is None` | `1 failed in 22.75s` | |
| B12 | `kitlib/landing.py`: `for name in ("MERGE_HEAD", "SQUASH_MSG"):` -> `for name in ("SQUASH_MSG",):` (a merge not seen) | TL `test_the_hook_reports_a_merge_on_the_declared_trunk_without_a_valid_record` | `assert 'WARN: this landing commit has no valid landing record' in ''` | `1 failed in 7.88s` | `test_the_hook_reports_a_landing_commit_without_a_valid_record` (the squash): `1 passed in 6.19s` |

B6 breaks this repository's own list rather than kit code: the rewritten
TC-729 test guards the list, and the helper entry is the case the earlier
checks (the shipped validation and the top-level definition check) both let
through and only the collection refuses.

## 6. The five accepted rows against the new SR-252 (rule 3)

The sitting accepted LLR-612, LLR-614, LLR-615, LLR-617 and LLR-618, waiting
on SR-252. Each was read against SR-252 as rewritten; none exceeds or
contradicts it, so none was touched, and none is named for judging again.

| Row | Against the new SR-252 | Changed? |
|---|---|---|
| LLR-612 (the fallback with no selector) | Its runs (lints, the declared smoke tier, then the stack-native canary command or the list's entries through the test command) are SR-252's "a stack with no change selector running its declared smoke tier and canary set". The acceptance criteria's new qualification (a stack with no selector declaring a stack-native canary command does not read the list) now agrees with it, where the old absolute contradicted LLR-613's exemption. Its mode reading and refusals sit under "never an empty run". | No |
| LLR-614 (the landing setting) | Its refusals of an unusable setting are SR-252's "a landing setting that is empty or names an undeclared suite refuses before anything runs"; its absent setting (the slot runs the full gate, the hook says nothing, the landing step refuses naming the key) is "an absent one leaves the landing routes as they were", and the new bound "wherever a landing suite is declared" leaves an absent setting outside the record refusal, as it reads. | No |
| LLR-615 (the landing run and its record) | "Run the landing suite ... once on the staged landing tree ..., recording a passing run against that tree's identity" and "a red, interrupted or moved-tree landing run leaves no landing record". Its refusals before and after the run (unstaged tracked changes, a stage pin with no placeholder, a skipped step) are the landing step refusing a landing no green record covers, the step being one of the two routes the new bound names. | No |
| LLR-617 (the escape) | Unchanged in SR-252: "counting each failing landing test outside the whole change's selection and the canary set as an escape in one named home", recorded before the refusal. | No |
| LLR-618 (the hook's report) | The old SR-252 said "refusing any landing that record does not cover", which this row's "the hook's exit is unchanged" contradicted for a hand landing commit; the new SR-252 says the hook's report "shall be advisory, refusing nothing" and bounds the refusal to the landing step and the merge slot, which is the row's own rationale. Its scope (a merge or squash on the declared trunk, the setting declared) is SR-252's "a landing commit" where a landing suite is declared. | No |

## 7. The three row rules over every row written or amended

- **Rule 1, no code names.** No cell of SR-252, LLR-611, LLR-613, LLR-616,
  LLR-619 or TC-727 to TC-735 names a file, module, function, symbol, flag or
  test. The amended rows carried none before either (the inherited cells were
  read for one: "the toolchain profile", "the canary list", "the landing
  step", "the merge slot", "the commit hook" are contract vocabulary; "SR-010"
  is a row id). The commit hook's `row-text-no-code` step passed on the
  staged rows.
- **Rule 2, every clause tested.** Section 4 maps every clause of each
  amended or new row to a test its case names; each stated boundary value
  (twelve, 150) has a fixture on it and one past it. Clauses with no test
  were not added: "the repository's own readers, more than twelve themselves,
  give none" is not stated (the accepted "or none" stands), and LLR-619 does
  not state that a re-sync leaves an adopter's commit suite alone.
- **Rule 3, a child within its parent.** LLR-611, LLR-613, LLR-616 and
  LLR-619 against SR-252: LLR-611's values make "the tests a change names"
  exact without adding a moment; LLR-613 now states only the canary list's
  configuration and checks, which SR-252's "capped canary set" and the
  acceptance criteria's refusals (with the stack-native exemption) carry;
  LLR-616's trigger, in-slot refresh and adjudication exemption are SR-252's
  new bound made specific; LLR-619 is SR-252's new scaffold sentence, with
  the marker it registers and the selector it declares as the means. Each
  TC against its rows: TC-727, TC-729, TC-732 and TC-734 add only cases for
  clauses their rows state; TC-735 states LLR-619's clauses and nothing past
  them. Every clause the amended rows stated before is kept, except LLR-613's
  scaffold sentence, which moved whole to LLR-619 ("names the commit checks"
  became "names the commit check suite"), and LLR-616's "whose tip records
  landing checks" and "never raising", replaced as the sitting asked.

## 8. The tests run, with their summary lines

All under `.venv/Scripts/python.exe` (Python 3.11), `-p no:cacheprovider`,
`-n 6` at most, `--basetemp` under `D:/rt1119/pt/`. The unfiltered suite and
the smoke tier were not run: the landing runs the one.

| Run | Summary |
|---|---|
| The eight new and rewritten tests, first run on the code as it stands (before any row text changed) | `8 passed in 38.88s` |
| The commit set, 31 modules: the modules holding the tests of every case touched (`test_check_iterate`, `test_landing_checks`, `test_integrate_station`, `test_profile`); every module importing `bootstrap` (`test_architecture_decomposition_rubric`, `test_bootstrap`, `test_dogfood_sync`, `test_gate_policy`, `test_guardrails_payload`, `test_mapping_purpose`, `test_plan_pass`, `test_process_config`, `test_resync_pack`, `test_rule_sync`, `test_skill_materialization`, `test_skills_index`, `test_skills_sync`); the modules `trace.py --tests-for bootstrap` adds (`test_agent_loop_review`, `test_check_readability`, `test_done_when_blessing`, `test_id_watermark_driven`, `test_review_brief`, `test_step_path_trigger`, `test_trunk_name`); the whole-tree modules (`test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`); and `test_check_resync`, `test_check_resync_git`, `test_no_code_row_text`, `test_smoke_budget` | `954 passed, 1 skipped in 915.90s (0:15:15)` |
| `run_menu.py iterate` on the committed tree (16 changed paths; focus 17 files, the bootstrap module narrowed from 51 test files to 3 by the definitions touched, the canary set's 16 nodes) | the four lints `ok` (`check_resync: OK, 1 shipped path(s) changed; entry anchored at 8b308aecb030...`, `check_docs: OK - 3900 doc(s), 3929 intra-repo link(s), 0 broken.`, `trace.py --strict`, `check_trajectory: clean (1117 work item(s), 993 done (89%), 37 cancelled, graph acyclic).`); tests `617 passed in 168.91s (0:02:48)`; `iterate: passed in 169.5s wall.` |
| The commit hook on commit 1 | `RESULT: PASS`, its `row-text-no-code`, `trajectory`, `registry-integrity`, `contract-handover` and `format` steps among the passes |
| `trace.py --root . --strict` | exit 0: `Traceability: SN=31 SR=142 LLR=395 TC=475 orphans=0 integrity=0 ... drafts=19 ... interfaces=245 interface-findings=0`; `interface coverage: 245 interface(s): 245 through a constraining design row` |
| `check_trajectory.py --root . --strict` | exit 0: `check_trajectory: clean (1117 work item(s), 993 done (89%), 37 cancelled, graph acyclic).` |
| The smoke tier's membership (`pytest --collect-only -q -m smoke`) | `4226/9579 tests collected (5353 deselected) in 23.97s`, under `[smoke-budget] max-tests = 4315`: no re-stamp |
| The syntax trees (`ast_same.py . 8b308aecb HEAD project-trajectory/scripts`) | `same 1 differs 0` (the one changed kit script, `bootstrap.py`) |
<!-- fig: derived="each line's command is in its row; the eight new tests and the commit set ran on the working tree before commit 1, the iterate run, hook, trace, trajectory, membership and syntax-tree lines at or on f49aefa32, 2026-12-07" -->

Two edits followed the commit set's run and were not under it, neither one
a test's input: SR-252's requirement took "no such record covers" for "that
record does not cover", and the hook's format step (ruff) asked for one blank
line after a new test's docstring. The iterate checks ran again after each,
the second time on the exact committed tree (the line above); the first, on
the tree before the format fix, read `617 passed in 185.40s (0:03:05)`.

## 9. Found, not fixed, or worth the coordinator's eye

1. **The merge slot's second reading needs a lane worktree.** The
   landing-record check before a merge looks for the worktree holding the
   branch, and when none holds it, verifies nothing. The refresh always runs
   in a lane worktree (it adds one when nothing holds the branch), and its
   landing step verifies the record it wrote, so a branch refreshed with
   landing checks was verified once; but a merge-ready branch whose lane
   worktree was removed by hand after its refresh merges on that refresh's
   verification alone, without the second reading against the tip's tree.
   LLR-616 states "the lane worktree's record", which such a branch has none
   of, so the row and the code agree; the case is outside the kit's routes (a
   hand removal). Not this row's (no behaviour change); a candidate for a
   later row if the coordinator wants the slot to refuse it.
2. **"Fixed-size" survives in shipped and live prose.** SR-252, LLR-613's
   title and its rationale now say "capped". "Fixed-size" still stands in
   IF-329's rationale, in the shipped `process.toml.template`,
   `stack.ini.template`, `canary.template.txt`, `PROCESS_OPTIONS.md`,
   `GLOSSARY.md` and the `session-protocol` skill (three copies), and in this
   repository's `CLAUDE.md` and `tests/canary.txt`. Out of this row's scope
   (S3: the rows named and nothing else); the sitting judged the word in
   SR-252 only. A prose row could align them.
3. **The record reader's type check is what keeps it from raising.** With
   the type check dropped (B7) the reader raises on a text field holding a
   number, because it strips the value next; the check stands as it is, and
   TC-732's new case now pins it.

## 10. Review round 1

Over `8b308aecb..400bbefc6`. Gemini Neon at low effort (`gemini-4-neon-low`
via `agy`): APPROVE, no findings. OpenAI Sol at low effort (`gpt-6.1-sol` via
`codex exec`): one MINOR. TC-732's method and expected said the wrong-typed
records were read through the shared reader and the verification mode, which
exits nonzero; the new test drives the shared reader alone, and the
verification mode is driven only for the absent record and the green,
moved-tree and named-tree records. The coordinator ruled to narrow the two
cells to that evidence, adding no test. Section 2 above keeps the text as at
`f49aefa32`; the fix commit ("WI-1119: review round 1: TC-732 states the
wrong-typed records' evidence as the shared reader's") changes the opening of
each cell, the rest unchanged:

- **method**, before: "Read the landing record through the shared reader and
  the landing step's verification mode when absent, not text, cut off
  mid-value, missing a field, holding in turn each field with a value of the
  wrong type (a number for each text field, a text and a truth value for the
  exit status), red, and naming a tree before a late edit was staged, and
  through a named tree."
- **method**, after: "Read the landing record through the shared reader when
  absent, not text, cut off mid-value, missing a field, holding in turn each
  field with a value of the wrong type (a number for each text field, a text
  and a truth value for the exit status), and red; and through the landing
  step's verification mode, which reads it through that reader, when absent,
  when green for the staged tree, when naming a tree before a late edit was
  staged, and for a named tree."
- **expected**, before: "Satisfies SR-252 through LLR-616: each record is
  refused naming the record and its cause, absent, unreadable, malformed,
  each wrong-typed field named, not green, or the tree moved after the
  landing run, and the verification mode exits nonzero; the green record
  holds for its tree, named or staged, and the mode prints its trailer line;"
- **expected**, after: "Satisfies SR-252 through LLR-616: the shared reader
  refuses each record, naming the record and its cause, absent, unreadable,
  malformed, each wrong-typed field named, or not green; the verification
  mode exits nonzero, naming the cause, for the absent record and for the
  record whose tree moved after the landing run, and the green record holds
  for its tree, staged or named, the mode printing its trailer line;"

Rule 2 over LLR-616 after the change: the reader's verdicts (absent,
unreadable, malformed with each wrong-typed field, not green) are the shared
reader's tests; acceptance of a green record for the staged or named tree,
the trailer line, and the refusal of another tree ("the tree moved after the
run") are the verification mode's test, which reads through the reader; the
merge slot's clauses are unchanged. One gap the narrowing makes visible, not
new: for the other-tree refusal the test asserts the cause and not the
record's path (the path is asserted for the absent, corrupt, red and
wrong-typed refusals), so the expected cell says "naming the cause" there.
Rule 1: the cells name no code.
