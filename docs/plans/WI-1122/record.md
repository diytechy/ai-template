# WI-1122: the build record

SR-252 and TC-727 answer the thirty-second sitting (WI-1121, the verdict
`docs/reviews/wi-1121-adjudicate-32nd-sitting/001-ADJUDICATE-16e5bd2.md`).
Built on `maint/wi-1122` from the spec alone (`planmode = "none"`) at
`14036d681`, with the commit hooks on. Both rows stay `Drafted`; no status
moved, no snapshot was taken, no id was minted, and there is no decisions
record: every choice is the spec's, or stated in a row and argued in section
3. LLR-611 to LLR-619 and TC-728 to TC-735, which the sitting accepted, were
read and not changed.

## 1. The commits

| # | Commit | What changed |
|---|---|---|
| 1 | `6fdeb3972` | SR-252's `requirement`, `rationale` and `acceptance_criteria`; TC-727's `method`, `expected` and `evidence` (regenerated from the tags, `trace.py --root . --regen-evidence`); one new test and one added assertion in `tests/test_check_iterate.py`; the generated views (`trunk_step.py --root . --regen`). |
| 2 | `6e464b084` | This record, the spec's Deliverable, the spec moved to `docs/archive/work/complete/` with its specref cleared, and the log fragment. |
| 3 | the commit after it | Review round 1 (section 10): the widening tests that run assert both steps ran; the coordinator's rulings recorded. |

## 2. The rows: the before and after text of each changed cell

Read from the registries at `14036d681` (before) and `6fdeb3972` (after).
The `evidence` cell, regenerated from the tests' `Implements:` tags, is given
as the tests it gained and lost.

#### SR-252

- **requirement**
  - before: The delivered harness shall offer a commit check suite that runs the declared lints, the tests a change names and a capped canary set, a change of records alone running the lints and no test and a stack with no change selector running its declared smoke tier and canary set; and shall run the landing suite a project declares once on the staged landing tree before the landing commit, recording a passing run against that tree's identity and counting each failing landing test outside the whole change's selection and the canary set as an escape in one named home. Wherever a landing suite is declared, the kit's landing routes, the landing step and the merge slot, shall refuse a landing no such record covers, the merge slot's one exemption being an adjudication branch, whose refresh runs no checks; the commit hook's report on a landing commit no such record covers shall be advisory, refusing nothing. A new scaffold of a stack with a change selector shall ship a starter canary set and name the commit check suite as its commit suite, and one of a stack with no change selector shall ship neither and keep its smoke suite as its commit suite.
  - after: The delivered harness shall offer a commit check suite that runs the declared lints, the tests a change names and a capped canary set, a change of records alone running the lints and no test and a stack with no change selector running its declared smoke tier and canary set. On a stack with a change selector, when the selection cannot be trusted, the change touching the shared test harness configuration, a test-fixture hook or fixture code outside a named helper, or the comparison base being unavailable, or when a wide run is explicitly asked for, the commit check suite shall run the declared smoke tier and then the canary set and say why; a changed behaviour file no test names shall be reported as unmapped, neither widening the run nor failing it. The delivered harness shall run the landing suite a project declares once on the staged landing tree before the landing commit, recording a passing run against that tree's identity and counting each failing landing test outside the whole change's selection and the canary set as an escape in one named home. Where a landing suite is declared, the kit's landing routes, the landing step and the merge slot, shall refuse a landing no such record covers, the merge slot's one exemption being an adjudication branch, whose refresh runs no checks; the commit hook's report on a landing commit no such record covers shall be advisory, refusing nothing. A new scaffold of a stack with a change selector shall ship a starter canary set and name the commit check suite as its commit suite, and one of a stack with no change selector shall ship no starter canary set and keep its smoke suite as its commit suite.
- **rationale**
  - before: Realizes SN-004 and SN-008 at the commit and landing moments. A per-commit run sized to the change keeps the inner loop fast, and its pass claims only that the change works: the unfiltered suite still runs once per landing, on the exact tree that lands, which is where a dependency the selection missed is caught, so no selection ever stands in for the full verdict. The canary set is capped so it cannot grow back into the suite, an unusable canary list refuses rather than letting a commit pass without its floor, and a stack the selection cannot read falls back to its own smoke tier rather than an empty run. A new scaffold's commit suite must pass as generated, as SR-010 asks of every scaffold, and an absent canary list refuses, so a scaffold whose commit suite is the commit check suite ships the starter canary set that suite reads, while a scaffold of a stack with no change selector, for which the kit has no starter test in the stack's own language, keeps the smoke suite it already passes. A passing landing run is evidence only for the tree it ran on, so the record names that tree and every landing route checks it the same way. The refusal is bounded to the landing step and the merge slot because they are the routes the kit runs a landing through: the commit hook sees a hand landing commit only when a merge or squash stops before committing, and never a fast-forward or a plain merge that commits at once, so its report warns and refuses nothing. An adjudication branch's refresh runs no checks, its change being records no product suite can speak to, so it has no landing run to verify. A selector miss is counted where it is seen, as tuning evidence, never as a reason to widen the commit checks. The fan-out re-stamp is intentional: the nine design rows are the nine independently observable decisions of the two moments and of the scaffold that starts them, the selection, the fallback without a selector, the canary list, the new scaffold's starter set, the landing setting, the landing run and its record, the shared reader, the escape and the hook's report, and merging any two would put two obligations in one row.
  - after: Realizes SN-004 and SN-008 at the commit and landing moments. A per-commit run sized to the change keeps the inner loop fast, and its pass claims only that the change works: the unfiltered suite still runs once per landing, on the exact tree that lands, which is where a dependency the selection missed is caught, so no selection ever stands in for the full verdict. A selection that cannot be trusted widens and says why, so a guessed subset never passes silently, while a behaviour file no test names is reported rather than widened on, since widening would add no test that names it. The canary set is capped so it cannot grow back into the suite, an unusable canary list refuses rather than letting a commit pass without its floor, and a stack the selection cannot read falls back to its own smoke tier rather than an empty run. A new scaffold's commit suite must pass as generated, as SR-010 asks of every scaffold, and an absent canary list refuses, so a scaffold whose commit suite is the commit check suite ships the starter canary set that suite reads, while a scaffold of a stack with no change selector, for which the kit has no starter test in the stack's own language, keeps the smoke suite it already passes. A passing landing run is evidence only for the tree it ran on, so the record names that tree and every landing route checks it the same way. The refusal is bounded to the landing step and the merge slot because they are the routes the kit runs a landing through: the commit hook sees a hand landing commit only when a merge or squash stops before committing, and never a fast-forward or a plain merge that commits at once, so its report warns and refuses nothing. An adjudication branch's refresh runs no checks, its change being records no product suite can speak to, so it has no landing run to verify. A selector miss is counted where it is seen, as tuning evidence, never as a reason to widen the commit checks. fan-out re-stamp: the nine design rows are the nine independently observable decisions of the two moments and of the scaffold that starts them, the selection, the fallback without a selector, the canary list, the new scaffold's starter set, the landing setting, the landing run and its record, the shared reader, the escape and the hook's report, and merging any two would put two obligations in one row.
- **acceptance_criteria**
  - before: A change of records alone runs the lints and no test; a behaviour change runs the tests it names and the canary set; a change the selection cannot map runs the smoke tier and the canary set and says why; a stack with no change selector runs its smoke tier and canary set, never an empty run; an absent, empty, duplicated, over-cap or dangling canary list refuses, except on a stack with no change selector that declares a stack-native canary command, which does not read the list; a new scaffold of a stack with a change selector ships a starter canary set its commit checks accept and names the commit check suite as its commit suite, and a new scaffold of a stack with no change selector ships no starter canary set and keeps its smoke suite as its commit suite; a landing setting that is empty or names an undeclared suite refuses before anything runs, and an absent one leaves the landing routes as they were; a red, interrupted or moved-tree landing run leaves no landing record; where a landing suite is declared, an absent, unreadable, malformed, red or other-tree record refuses the landing at the landing step and at the merge slot, save that the merge slot merges an adjudication branch, whose refresh ran no checks, with no landing record; the commit hook reports such a record on a landing commit as a warning and refuses nothing; a failing landing test outside the whole change's selection and the canary set is recorded as an escape before the refusal is reported.
  - after: A change of records alone runs the lints and no test; a behaviour change runs the tests it names and the canary set; on a stack with a change selector, a change to the shared test harness configuration, a test-fixture hook or fixture code outside a named helper, an unavailable comparison base and an explicit wide request each run the smoke tier and then the canary set and say why, and a changed behaviour file no test names is reported as unmapped and neither widens the run nor fails it; a stack with no change selector runs its smoke tier and canary set, never an empty run; an absent, empty, duplicated, over-cap or dangling canary list refuses, except on a stack with no change selector that declares a stack-native canary command, which does not read the list, a dangling list being one with an entry naming a test file that does not exist or, on a stack with a change selector, an entry that is not a test node, names a test its file does not define or names a parametrized case the test runner does not collect; a new scaffold of a stack with a change selector ships a starter canary set its commit checks accept and names the commit check suite as its commit suite, and a new scaffold of a stack with no change selector ships no starter canary set and keeps its smoke suite as its commit suite; a landing setting or the suite line it names that cannot be read or is empty, a landing setting that is not text, and one naming an undeclared suite each refuse before anything runs, and an absent landing setting leaves the landing routes as they were; a red, interrupted or moved-tree landing run, or one that exits zero while its output reports a skipped step, leaves no landing record; where a landing suite is declared, an absent, unreadable, malformed, red or other-tree record refuses the landing at the landing step and at the merge slot, save that the merge slot merges an adjudication branch, whose refresh ran no checks, with no landing record; the commit hook reports such a record on a landing commit as a warning and refuses nothing; a failing landing test outside the whole change's selection and the canary set is recorded as an escape before the refusal is reported.

#### TC-727

- **method**
  - before: Read the selection over in-memory test indexes: a changed and a deleted test file; records, lint-held state, a declared generated view and the canary list; a source module named by import, by load, by file name and through a shared helper; a non-source file named by a few tests, by more than the breadth limit with and without a test naming the repository's own copy, and by exactly twelve and by thirteen test files, one of them naming the repository's own copy; a module the spine links to a test file; a shared module past the hub threshold changed inside one definition and outside every definition, and one whose tests hold exactly 150 and then 151 test functions, changed inside one definition; the harness configuration, a fixture helper, a fixture hook, unreadable fixture code and an unavailable base; and an unnamed source file. Then run the commit checks in a real repository over a staged one-module change, a change of records alone, an untracked unnamed file, a change with a failing lint, a change whose selected test fails while the lint passes, an explicit wide request and a harness configuration change, run the commit checks' command with a base revision that does not exist, and read the lints a profile declaring none would run.
  - after: Read the selection over in-memory test indexes: a changed and a deleted test file; records, lint-held state, a declared generated view and the canary list; a source module named by import, by load, by file name and through a shared helper; a non-source file named by a few tests, by more than the breadth limit with and without a test naming the repository's own copy, and by exactly twelve and by thirteen test files, one of them naming the repository's own copy; a module the spine links to a test file; a shared module past the hub threshold changed inside one definition and outside every definition, and one whose tests hold exactly 150 and then 151 test functions, changed inside one definition; the harness configuration, a fixture helper, a fixture hook, unreadable fixture code and an unavailable base; and an unnamed source file. Then run the commit checks in a real repository over a staged one-module change, a change of records alone, an untracked unnamed file, a change with a failing lint, a change whose selected test fails while the lint passes, an explicit wide request, a harness configuration change, and a committed fixture file that parses, changed first inside a fixture's definition and then in its module-level code outside every named helper; run the commit checks' command with a base revision that does not exist; and read the lints a profile declaring none would run.
- **expected**
  - before: Satisfies SR-252 through LLR-611: the existing changed test file runs and the deleted one does not; records, lint-held state, the generated view and the canary list run the lints and no test; each naming route selects its tests, the helper's users included; the few tests naming the file are selected, and past the breadth limit only those naming the repository's own copy, or none, reported as too broad; the file named by twelve test files keeps all twelve, and the file named by thirteen keeps only the one naming the repository's own copy; the spine-linked test file is selected; the hub is narrowed to its own tests, the mentions of the touched definition and the tagged evidence, and kept whole when the change is outside every definition; the tests holding 150 test functions are kept whole, and those holding 151 are narrowed to the module's own test file; each of the harness, the hook, the unreadable fixture code, the unavailable base (the command with the revision that does not exist included, which plans and runs rather than refusing) and the wide request runs the smoke tier and then the canary set with the reason printed, while the fixture helper selects its users; the unnamed file is reported unmapped and the run passes; the one-module change runs its test and the canary node in one invocation beside the lints, which run; the failing lint fails the run, and the failing selected test fails it while the lint passes; and the default lints are the gate harness at the smoke tier with its test step left out.
  - after: Satisfies SR-252 through LLR-611: the existing changed test file runs and the deleted one does not; records, lint-held state, the generated view and the canary list run the lints and no test; each naming route selects its tests, the helper's users included; the few tests naming the file are selected, and past the breadth limit only those naming the repository's own copy, or none, reported as too broad; the file named by twelve test files keeps all twelve, and the file named by thirteen keeps only the one naming the repository's own copy; the spine-linked test file is selected; the hub is narrowed to its own tests, the mentions of the touched definition and the tagged evidence, and kept whole when the change is outside every definition; the tests holding 150 test functions are kept whole, and those holding 151 are narrowed to the module's own test file; each of the harness, the hook, the unreadable fixture code, the parseable fixture code outside every named helper, the unavailable base (the command with the revision that does not exist included, which plans and runs rather than refusing) and the wide request runs the smoke tier and then the canary set with the reason printed, while the fixture helper and the fixture's definition, each a named helper, select the tests that name them; the unnamed file is reported unmapped, and the run neither widens nor fails; the one-module change runs its test and the canary node in one invocation beside the lints, which run; the failing lint fails the run, and the failing selected test fails it while the lint passes; and the default lints are the gate harness at the smoke tier with its test step left out.
- **evidence** (regenerated from the tags)
  - gained: `tests/test_check_iterate.py::test_a_named_fixture_selects_its_users_and_fixture_code_outside_one_widens`
  - lost: none

## 3. The choices the build made, and why

- **The widening rule, read from the code before it was written.** In the
  shipped iterate step a changed fixture file (the root's or the tests
  root's) is read for the definitions the change touches: a change touching
  only named definitions, none of them a test-runner hook, selects the tests
  that mention those names; a hook among them, a change outside every
  definition (module-level code), and a change that cannot be read each
  widen, the reason "<path> changed outside a named helper". The shared
  harness configuration files widen ("<path> is shared by every test"), an
  unavailable comparison base widens, and the explicit wide request widens.
  An unmapped behaviour file is appended to the unmapped list and never sets
  the widening reason. This is LLR-611's text exactly, so SR-252 states the
  same four conditions in its `requirement` and its `acceptance_criteria`:
  the requirement as the rule ("when the selection cannot be trusted, the
  change touching ..., or the comparison base being unavailable, or when a
  wide run is explicitly asked for"), the criteria as the four observable
  cases.
- **The widening sentence is scoped to a stack with a change selector.** A
  probe in a scratch repository (`D:/rt1122/wide_records.py`, outside the
  repository) ran the commit checks' plan over a change of records alone,
  with and without the wide request: with the reference selector the wide
  request ran `['smoke tier', 'canary set']`; with no selector it ran `[]`
  (the lints alone), its widening reason still set. LLR-612 says that with no
  selector a change of records alone runs the lints alone, and the code
  follows it. An unscoped SR-252 sentence ("when a wide run is explicitly
  asked for, the commit check suite shall run the declared smoke tier") would
  state more than the code does on a stack with no selector, so the sentence
  opens "On a stack with a change selector", where LLR-611 governs; a stack
  with no selector keeps the first sentence's clause, which LLR-612 states.
  The corner itself is reported (section 9).
- **Which parseable fixture code is "outside a named helper".** A fixture's
  definition is a named definition, so a change inside it selects the tests
  that name it and does not widen: in the code it is a named helper, as the
  accepted text's "the fixture helper selects its users" already says. The
  parseable case LLR-611 widens on is a change to code outside every named
  definition, such as the module-level code of the fixture file. The
  sitting's two examples ("a fixture definition or module-level code in the
  fixture file") were therefore driven as the code treats them: the new test
  commits a fixture file holding a fixture and a module-level statement,
  changes a line inside the fixture (the plan selects the one test naming
  it, no widening), then changes the module-level statement (the plan widens
  with "tests/conftest.py changed outside a named helper", runs the smoke
  tier and then the canary set, and the run prints the `WIDE` line). TC-727
  states both halves; the first is one more instance of its existing "the
  fixture helper selects its users".
- **No existing test drove the parseable case.** The fixture tests before
  this row drove a named helper (an assignment), a hook and unreadable code,
  each over an in-memory index with a hand-built change; the loose-code test
  drives the parser's "outside every definition" flag on a source module, not
  a fixture file. So one test was added (section 5, B1) rather than named.
- **"Neither widens" is now asserted.** SR-252 now says an unmapped behaviour
  file neither widens the run nor fails it. The real-repository unmapped
  test asserted the report and the passing exit; it now also asserts that the
  plan's widening reason is none (one line), and B2 shows it red when an
  unmapped file sets a widening reason. TC-727's expected says "the run
  neither widens nor fails".
- **The rationale gains the rule's reason** in one sentence, drawn from
  LLR-611's rationale (a guessed subset never passes silently) and from what
  the step prints for an unmapped file: widening would add no test that names
  it.
- **The two audit edits to SR-252's criteria** (section 6): the dangling
  canary list stated as LLR-613 checks it, and the landing setting's refusals
  as LLR-614 makes them. Both are SR-252 wrong against an accepted child, so
  SR-252 changed and the children did not.

## 4. Clause-to-test table, TC-727's changed clauses

Tests are in `tests/test_check_iterate.py`. **New** marks the test this branch
added; a breakage id names a run in section 5. Every other clause of TC-727 is
unchanged and keeps its test (WI-1119's record, section 4).

| Clause | Driving test | Breakage |
|---|---|---|
| a committed fixture file that parses, changed inside a fixture's definition, a named helper: selects the tests that name it, no widening | **new** `test_a_named_fixture_selects_its_users_and_fixture_code_outside_one_widens` (first half: focus is the one test naming the fixture, widening reason none) | |
| the same file changed in its module-level code outside every named helper: the smoke tier and then the canary set, the reason printed | **new**, the same test (second half: the reason, the two runs in order, the printed `WIDE` line) | B1 |
| the unnamed file is reported unmapped, and the run neither widens nor fails | `test_an_unmapped_behaviour_file_is_reported_and_does_not_fail` (the added assertion: the widening reason is none; the exit is zero), `test_an_unnamed_source_file_is_reported_unmapped_not_dropped` | B2 |

## 5. The breakage runs

Each run is a byte-exact replace of one line of the shipped iterate step (the
old line occurring exactly once), the module's bytecode cleared and none
written, the one test run by node id with `--basetemp D:/rt1122/pt/brk`, the
file restored byte for byte in the same process, and `git status
--porcelain` compared before and after: empty before, unchanged after, both
runs. The runner is `D:/rt1122/breakage.py`, outside the repository; it ran
at `6fdeb3972`. Both tests passed on the code first.

<!-- fig: cmd="python -I D:/rt1122/breakage.py . (one byte-exact replace per row, one pytest node, restore)" rev="6fdeb3972, 2026-12-07" -->
| Id | Line before -> after | Test (red) | Failing assertion | Result | Still green |
|---|---|---|---|---|---|
| B1 | `if not names or any(n.startswith("pytest_") for n in names):` -> `if change is None or any(n.startswith("pytest_") for n in names):` (parseable fixture code outside every named helper no longer widens; unreadable code and a hook still do) | the new test | `assert (None == 'tests/conftest.py changed outside a named helper')` | `1 failed in 1.84s` | `test_a_conftest_helper_selects_its_users_and_a_conftest_hook_widens`: `1 passed in 0.15s` |
| B2 | `elif not hits:` -> `elif not hits and not setattr(self, "widen", path + " is unmapped"):` (an unmapped file widens) | `test_an_unmapped_behaviour_file_is_reported_and_does_not_fail` | `assert 'notes.cfg is unmapped' is None` | `1 failed in 1.28s` | |

B1's still-green test is the fixture test that existed before this row: it
passes under the breakage, which is why the parseable case needed its own.

## 6. The audit: SR-252 against LLR-611 to LLR-619, both ways

Read on `6fdeb3972`. "States" means the child says what the SR clause says,
within it; "refines" means the child states how an SR clause is met (a value,
a default, a reading, a message) without adding an obligation the SR does not
ask for. A mismatch found in an accepted child is reported (section 9), not
fixed.

### 6.1 Each SR-252 clause, and the child that states it

| # | SR-252 clause | Child stating it | Finding |
|---|---|---|---|
| R1 | a commit check suite running the declared lints, the tests a change names and a capped canary set | LLR-611 (the lints beside the selected tests and the canary nodes, in one invocation), LLR-613 (the cap) | states |
| R2 | a change of records alone running the lints and no test | LLR-611 (records, lint-held state, non-source generated views, the canary list), LLR-612 (with no selector, the lints alone) | states |
| R3 | a stack with no change selector running its declared smoke tier and canary set | LLR-612 | states |
| R4 | on a stack with a change selector, an untrusted selection (the harness configuration, a fixture hook or fixture code outside a named helper, an unavailable base) or an explicit wide request: the smoke tier and then the canary set, saying why | LLR-611 (the same four conditions, "printing the reason") | states; new (return point 1), scoped (section 3) |
| R5 | an unmapped behaviour file reported, neither widening nor failing | LLR-611 ("printed as unmapped and does not fail the run"; it is none of the four widening conditions, so it runs the selection) | states; new (return point 1) |
| R6 | the declared landing suite run once on the staged landing tree before the landing commit | LLR-614 (which suite), LLR-615 (run once; tracked changes the index does not hold refused first) | states |
| R7 | a passing run recorded against that tree's identity | LLR-615 (the record carries the staged tree's identity, written only for a green run on a tree that did not move) | states |
| R8 | each failing landing test outside the whole change's selection and the canary set counted as an escape in one named home | LLR-617 | states |
| R9 | where a landing suite is declared, the landing step and the merge slot refuse a landing no record covers; the adjudication exemption | LLR-616 (the shared reader, the verification mode, the slot's check before the merge, the exemption), LLR-615 | states; "Where" (return point 4) |
| R10 | the commit hook's report advisory, refusing nothing | LLR-618 | states |
| R11 | a new scaffold with a selector: a starter canary set, the commit check suite as its commit suite | LLR-619 | states |
| R12 | a new scaffold with no selector: no starter canary set, the smoke suite kept | LLR-619 ("ships neither the starter list nor the starter test") | states; "no starter canary set" (return point 3) |
| A1 | records alone: the lints, no test | LLR-611, LLR-612 | states |
| A2 | a behaviour change: the tests it names and the canary set | LLR-611 | states |
| A3 | on a stack with a selector, the four widening conditions each: the smoke tier then the canary set, saying why | LLR-611 | states; was "a change the selection cannot map", which LLR-611 contradicts (return point 1) |
| A4 | an unmapped behaviour file: reported, neither widens nor fails | LLR-611 | states (return point 1) |
| A5 | no selector: the smoke tier and the canary set, never an empty run | LLR-612 (an absent or empty test command and an absent smoke tier refuse) | states |
| A6 | the canary list's refusals, the stack-native exemption, and "dangling" | LLR-613 | **SR-252 changed.** "Dangling" stood unqualified, while LLR-613, and the code, check an entry on a stack with no selector only for a test file that does not exist: an entry naming a test its existing file does not define is not refused there. SR-252 now defines a dangling list as LLR-613 checks it, the three node checks on a stack with a selector only. |
| A7, A8 | the two scaffolds | LLR-619 | states |
| A9 | the landing setting's refusals; an absent setting | LLR-614 | **SR-252 changed.** The criteria listed an empty setting and an undeclared suite; LLR-614 also refuses a policy file that does not parse, a required-checks entry that is not a table, a value that is not text, a toolchain profile that does not parse and an empty suite line, each before any suite runs (TC-730 drives each). The list was narrower than the child's for the same outcome, the shape the sitting returned in the no-record list, so it now reads "a landing setting or the suite line it names that cannot be read or is empty, a landing setting that is not text, and one naming an undeclared suite each refuse before anything runs". |
| A10 | red, interrupted, moved-tree and skipped-step runs leave no record | LLR-615 | states; the skipped step added (return point 2) |
| A11 | the record's refusals at both routes; the exemption | LLR-616 (absent, unreadable, malformed, not green, another tree: the same five) | states |
| A12 | the hook warns and refuses nothing | LLR-618 | states |
| A13 | the escape recorded before the refusal | LLR-617 | states |

Every SR-252 clause has a child that states it; none of the nine children
exceeds or contradicts SR-252 as now written.

### 6.2 Each child clause, and the SR-252 clause that asks for it

| Child | Clause | SR-252 clause | Finding |
|---|---|---|---|
| LLR-611 | the change since the base, index, working tree and untracked files included | R1 ("the tests a change names") | refines |
| | the declared lints, or with none declared the gate harness at the smoke tier without its test step | R1 ("the declared lints") | refines (the default for a profile declaring none) |
| | records, lint-held state, non-source generated views, the canary list: lints, no test | R2, A1 | states |
| | the selection routes, the canary nodes outside them, one invocation | R1, A2 | refines |
| | the breadth limit, twelve test files; the hub threshold, 150 test functions | R1 | refines (fixed values of "the tests a change names") |
| | the four widening conditions, the reason printed | R4, A3 | states |
| | an unmapped behaviour file printed, not failing | R5, A4 | states |
| | a failing lint or test step fails the run | R1 ("a commit check suite") | refines; not written into the criteria (section 9, item 4) |
| LLR-612 | the selector mode read from the profile (reference, none, automatic) | R3 ("a stack with no change selector") | refines |
| | an unrecognised mode, or the reference mode over another runner, refuses before running | R3, A5 | refines (a declaration the step cannot honour refuses rather than guessing) |
| | no selector, records alone: the lints alone | R2, A1 | states |
| | no selector, otherwise: says so, the lints, the smoke tier, then the canary command or the list through the test command | R3, A5 | states |
| | an absent or empty test command, or an absent smoke tier, refuses before running | A5 ("never an empty run") | states |
| LLR-613 | the list's path and inclusive cap from the profile, defaults the shipped path and twenty | R1 ("capped") | refines |
| | a cap that is not a positive whole number refuses before anything runs | R1 ("capped") | refines; not written into the criteria (section 9, item 4) |
| | the list read on every run before any lint or test, records alone included | A6 | refines (when the refusal falls) |
| | absent, no entry, listed twice, over the cap, a missing test file; with a selector, not a node, an undefined test, an uncollected case; at the cap passes | A6 | states (after the edit) |
| | no selector with a canary command: the list not read | A6 | states |
| LLR-614 | the setting from the policy file's required-checks table, the line from the profile's check-suites table | R6 ("the landing suite a project declares") | refines |
| | the unusable states refuse before any suite runs, naming file, section, key and cause | A9 | states (after the edit); the naming refines |
| | an absent policy file, table or key: each route as before the setting existed | A9 | states |
| LLR-615 | tracked changes the index does not hold refuse before anything runs | R6 ("on the staged landing tree") | refines |
| | the staged tree's identity read, the record deleted first | R7, A10 | refines (no earlier green record survives a failed run) |
| | the suite run once, its tier and stage placeholders expanded, the rest as declared, its output streamed | R6 | refines |
| | a pinned stage the line has no placeholder for refuses before the suite starts, writing no record | R6 | refines; not in A10's list (section 9, item 4) |
| | a nonzero exit, an interruption: no record, refused | A10 | states |
| | exit zero with a skipped step reported: no record, refused, by the merge slot's own reading | A10 | states (return point 2) |
| | the tree moved, or tracked changes left, after the run: no record | A10 ("moved-tree") | states |
| | the record written all at once, its fields, the pass and trailer line printed | R7 | refines (the record's content; the trailer carries it onto the landing commit) |
| LLR-616 | one shared reader, a verdict for every input, its acceptances and refusals | R9, A11 | states |
| | the landing step's verification mode through it | R9 | states |
| | the merge slot's in-slot refresh, at its tier with the pinned stage, verified | R9 | refines (how the slot comes to hold the record it checks) |
| | the record checked against the tip's tree before the merge, nothing merged on a refusal, the trailer on the merge commit | R9, A11 | states; the trailer refines R7 |
| | the adjudication exemption | R9, A11 | states |
| LLR-617 | the failing tests classified against one selection over the whole change with the canary set | R8, A13 | states |
| | one entry appended before the refusal; none when there is no escape or no failing test named | A13 | states |
| | the log's location and running count printed; the listing mode | R8 ("counting ... in one named home") | refines |
| LLR-618 | the hook runs the report; a merge or squash on the declared trunk with the setting declared warns, naming cause and step, its exit unchanged | R10, A12 | states |
| | silent when the record holds, off the trunk, off a merge or squash, or with the setting absent | R10 ("on a landing commit"), A9 | refines |
| LLR-619 | a scaffold with a selector: an accepted starter list naming a passing canary-marked starter test, the marker registered, the commit check suite | R11, A7 | states; the marker refines ("its commit checks accept", SR-010's scaffold that passes) |
| | a scaffold with no selector: neither starter, no selector declared, the smoke suite kept | R12, A8 | states; the declaration refines |

No child states an obligation SR-252 does not ask for. Two child clauses
are judged against their siblings or their case rather than SR-252, and are
reported (section 9, items 1 and 2).

## 7. The three row rules over SR-252 and TC-727

- **Rule 1, no code names.** Neither row names a file, module, function,
  symbol, flag or test. The new text uses contract vocabulary ("the shared
  test harness configuration", "a test-fixture hook", "fixture code outside
  a named helper", "a fixture file", "a fixture's definition", "module-level
  code", "a test node", "a parametrized case", "the policy file's", "the
  suite line"); the inherited cells were read again and carry none (the
  wide request is "an explicit wide request", never its flag). The commit
  hook's `row-text-no-code` step passed on the staged rows.
- **Rule 2, every clause tested.** SR-252's new clauses: the four widening
  conditions (TC-727: the harness change and the wide request in a real
  repository, the hook and the unreadable code in memory, the parseable
  fixture code in a real repository, the unavailable base both ways); the
  unmapped file neither widening nor failing (TC-727, B2); the skipped step
  (TC-731's skipped-step run); the dangling list's checks (TC-729's four
  dangling entries and two uncollected cases; on a stack with no selector,
  the missing file); the landing setting's refusals (TC-730's unparseable
  policy file, non-table entry, empty, blank and numeric values, absent,
  unparseable and sectionless profile, missing key and empty line). TC-727's
  new clauses are driven by the new test and the added assertion (section 4).
- **Rule 3, a child within its parent.** Section 6. TC-727 against its rows:
  the parseable fixture code outside every named helper is LLR-611's
  widening condition; the fixture's definition selecting the tests that name
  it is an instance of TC-727's existing "the fixture helper selects its
  users" (section 9, item 2, on LLR-611's side of it); "neither widens nor
  fails" is SR-252's new clause and LLR-611's. Every clause either row stated
  before is kept: SR-252's "dangling" and "empty or names an undeclared
  suite" are kept inside their wider statements, and "a change the selection
  cannot map" is replaced as the sitting asked.

## 8. The tests run, with their summary lines

All under `.venv/Scripts/python.exe` (Python 3.11.9), `-p no:cacheprovider`,
`-n 6` at most, `--basetemp` under `D:/rt1122/pt/`. The unfiltered suite and
the smoke tier were not run: the landing runs the one.

| Run | Summary |
|---|---|
| The new test and the amended unmapped test, on the code as it stands (before any row text changed) | `2 passed in 15.96s` |
| The commit set: `tests/test_check_iterate.py` (TC-727's module, and TC-729's), the whole-tree modules (`test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`, `test_dogfood_sync`, `test_resync_pack`), `test_no_code_row_text`, `test_smoke_budget`, and TC-730's four tests in `test_landing_checks` (the landing setting clauses written into SR-252) | `162 passed, 1 skipped in 99.05s (0:01:39)` |
| `run_menu.py iterate` on the tree commit 1 recorded (7 changed paths; focus the changed test module, the canary set's 16 nodes; both registries reported too broad to focus) | the four lints `ok` (`check_resync: OK, no shipped path changed`, `check_docs: OK - 3908 doc(s), 3931 intra-repo link(s), 0 broken.`, `trace.py --strict`, `check_trajectory: clean (1119 work item(s), 995 done (89%), 37 cancelled, graph acyclic).`); tests `74 passed in 35.55s`; `iterate: passed in 36.1s wall.` |
| The commit hook on commit 1 | `RESULT: PASS`, its `row-text-no-code` step `ok` |
| `trace.py --root . --strict` | exit 0: `Traceability: SN=31 SR=142 LLR=395 TC=475 orphans=0 integrity=0 ... drafts=19 ... interfaces=245 interface-findings=0 ac-advisories=1 paraphrase-advisories=1` (both advisory counts as at the base) |
| `check_trajectory.py --root . --strict` | exit 0: `check_trajectory: clean (1119 work item(s), 995 done (89%), 37 cancelled, graph acyclic).` |
| The smoke tier's membership (`pytest --collect-only -q -m smoke`) | `4227/9580 tests collected (5353 deselected) in 4.82s`, under `[smoke-budget] max-tests = 4315`: no re-stamp |
| The syntax trees (`ast_same.py . 14036d681 HEAD project-trajectory/scripts`) | `same 0 differs 0`: no kit script changed |
<!-- fig: derived="each line's command is in its row; the first two runs on the working tree before commit 1, the iterate run on the tree commit 1 recorded, the hook, trace, trajectory, membership and syntax-tree lines at or on 6fdeb3972, 2026-12-07" -->

## 9. Reported to the coordinator, not fixed

1. **LLR-611 and LLR-612 disagree on a wide request over a change of
   records alone on a stack with no selector** (accepted rows, so reported).
   LLR-611 says an explicit wide request runs the declared smoke tier and
   then the canary set; LLR-612 says that with no selector a change of
   records alone runs the lints alone. The code follows LLR-612 and still
   prints the widening reason: the probe's plan over such a change with the
   wide request has the reason "--wide was asked for" and no run, so the
   step prints `WIDE` and runs the lints alone. With a selector the wide
   request wins over LLR-611's own records clause, which LLR-611 does not
   order either. SR-252 states neither corner (its widening sentence is
   scoped to a stack with a selector). A ruling would amend LLR-611 or
   LLR-612 (voiding its ACCEPT), or the code.
   **Ruled by the coordinator (review round 1):** LLR-611 is the row of the
   selection, which exists only on a stack with a change selector, and
   LLR-612 owns the stack with none, so they do not conflict. LLR-611
   leaves unstated whether a wide request or a change of records alone wins
   on a stack with a selector, and SR-252 is equally silent, so they agree;
   on a stack with no selector a wide request over a change of records alone
   prints a widening line while running the lints alone. Both are noted for
   a later row, not fixed: fixing LLR-611 would void its ACCEPT.
2. **LLR-611 does not state what a change inside a named fixture helper
   runs.** It widens on fixture code outside a named helper, and its
   selection routes name changed source modules, non-source files and the
   spine; a fixture file is neither, so the selection of the tests that name
   a changed named helper (the code's behaviour) is stated only in TC-727,
   whose "the fixture helper selects its users" predates this row and whose
   new "the fixture's definition" is one more instance of it. If the
   coordinator reads that as TC-727 exceeding LLR-611, the fix is LLR-611's
   (voiding its ACCEPT) or TC-727's two mentions cut back to "does not
   widen".
   **Ruled by the coordinator (review round 1):** TC-727's "the fixture
   helper selects its users" reads as within LLR-611's "through a shared
   test helper": no change.
3. **The old widening wording survives in live and shipped prose**: "a
   change the selection cannot map" (or close to it) in `CLAUDE.md`,
   `project-trajectory/GLOSSARY.md`, `project-trajectory/RESYNC_PACK.md` and
   the `session-protocol` skill (three copies). Out of this row's scope (S3);
   a prose row could align them with SR-252.
4. **Child clauses judged as refinements, not written into SR-252's
   criteria**: a failing lint or test fails the run (LLR-611, driven by
   TC-727); a cap that is not a positive whole number refuses (LLR-613,
   TC-729); the selector mode's refusals (LLR-612, TC-728); a suite line that
   cannot take the work item's pinned stage refuses and writes no record, and
   the record is written all at once (LLR-615, TC-731); the landing trailer
   (LLR-615, LLR-616; TC-731, TC-732); the escape listing (LLR-617, TC-733).
   Each is how an obligation SR-252 states is met, and each is driven by its
   case. The pinned-stage refusal could not join A10's list cleanly: the
   other refusal before the suite starts (tracked changes the index does not
   hold) comes before the record is cleared, so "leaves no landing record"
   would be false for it. If the coordinator wants any in the criteria, it is
   SR-252 text only.

## 10. Review round 1

Over `14036d681..6e464b084`. Gemini Neon at low effort (`gemini-4-neon-low`
via `agy`): APPROVE, no findings. OpenAI Sol at low effort (`gpt-6.1-sol` via
`codex exec`): one MINOR. The new test's smoke selector matched no test in its
fixture repository, so pytest exited 5, the iterate step stopped before the
canary step, and the test discarded the exit status, leaving the claimed
two-step run unverified. The coordinator ruled to adopt it: give the fixture
repository a passing smoke-marked test (its canary, the shipped project's
one alive test, already runs), assert the run's exit status and that the
smoke step and then the canary step ran after the widening line; read the
existing widening tests for the same gap and fix any that have it; prove the
strengthened assertion by a one-line breakage. The two reports of section 9
were ruled in the same message (recorded there).

Fixed in the commit that records this section ("WI-1122: review round 1: the
fixture-code widening test asserts both steps ran"), in
`tests/test_check_iterate.py` only:

- `_smoke_test(repo)` writes a passing test the smoke tier's marker selects;
  `_assert_wide_run(code, out, why)` asserts the run passed and that, after
  the line `iterate: WIDE - <why>`, the smoke tier and then the canary set
  each reported `iterate: ok`, in that order.
- The fixture-code test commits the smoke test with its fixture file and
  asserts the widened run with both.

The existing widening tests, read for the same gap:

| Test | Before | Same gap? | Now |
|---|---|---|---|
| `test_a_harness_change_or_wide_widens_to_the_smoke_tier_and_says_why` | ran the harness-widened run and asserted the `WIDE` line and a nonzero exit (the smoke tier selecting nothing is a failing step) | yes: the canary step never ran | the nonzero-exit run kept; a second run with the smoke test asserts both steps |
| `test_an_unavailable_comparison_base_widens_and_says_so` | ran the widened run and asserted the `WIDE` line and an exit that is not a refusal's | yes: the smoke tier selected nothing and the canary step never ran | the smoke test written first; the run asserts both steps |
| the wide request (in the harness test), `test_what_no_selection_can_be_honest_about_widens`, `test_a_conftest_helper_selects_its_users_and_a_conftest_hook_widens` | the plan only: the widening reason and the two runs' labels, or the selection's reason | no: no run is claimed or discarded | unchanged; their runs are the same widened runs the three tests now execute |
| `test_a_widened_run_is_the_smoke_tier_then_the_canary_set` | the two commands the widened run is built from, in order | no: a command check, no run | unchanged |

TC-727's text is unchanged (its expected already says each case "runs the
smoke tier and then the canary set"; the runs now show it), its evidence is
unchanged, and no test function was added.

The breakage, run by `D:/rt1122/breakage.py` (section 5's procedure) on
`6e464b084` with the round's uncommitted test edit, `git status
--porcelain` the same before and after (that edit alone):

<!-- fig: cmd="python -I D:/rt1122/breakage.py . B3 (one byte-exact replace, three pytest nodes, restore)" rev="6e464b084 plus the round's test edit, 2026-12-07" -->
| Id | Line before -> after | Test (red) | Failing assertion | Result |
|---|---|---|---|---|
| B3 | `if code:` -> `if code or label == "smoke tier":` (the iterate step's ordered runs stop after the smoke step, so the canary step is skipped while the run still passes) | the fixture-code test; the harness test; the unavailable-base test | `assert ['smoke tier'] == ['smoke tier', 'canary set']`, each | `1 failed in 4.15s`; `1 failed in 6.79s`; `1 failed in 3.38s` |

The round's tests, under section 8's conditions:

| Run | Summary |
|---|---|
| The three strengthened tests, on the code as it stands | `3 passed in 28.62s` |
| `tests/test_check_iterate.py`, the five whole-tree modules, `test_no_code_row_text`, `test_smoke_budget` | `150 passed, 1 skipped in 66.79s (0:01:06)` |
| `run_menu.py iterate` on the round's test change, before these records were written | the four lints `ok`; `74 passed in 34.79s`; `iterate: passed in 35.4s wall.` |
<!-- fig: derived="each line's command is in its row; run on the working tree over 6e464b084 with the round's test edit, 2026-12-07" -->

The harness test now takes two widened runs, about 16 s on this machine
(one data point), against one before.
