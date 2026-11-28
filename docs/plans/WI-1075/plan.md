# WI-1075 plan, revision 1: a census test holds every shipped checker to the advisory and absent-input parts of IF-144

Written in the worktree `D:/ai-template-wt-wi1075`, branch `maint/wi-1075`,
cut from `refactor_again` at `b8e91e7cd`. `planmode = "single"`: this commit
carries the plan alone, and nothing else changes until the coordinator's
go-ahead.

Read in full: the spec `docs/work/queued/WI-1075-checker-protocol-census.md`;
its scope critique `docs/reviews/2026-11-24-scope-critiques/WI-1075.md`;
WI-1024's slice 3 record, section 6 item 2 (`docs/plans/WI-1024/slice-3.md`,
the IF-144 measure and the coordinator's answer); the OI-64 census record
`docs/plans/2026-08-25-oi64-checker-uniformity.md` (axes 3, 4 and 6) and the
OI-64 row. Code read: every `check_*.py` in `project-trajectory/scripts/`
(docstring, argument parser, `main`, and each absence and severity branch);
`trace.py`'s `read_watermark`, `render_console`, `_print_gating` and
`exit_code`; `check.py`'s step plan (every checker it runs and the arguments
it passes) and its `Contract IF-144` body; the documented `[step:]` command
lines in `stack.ini.template` and in each checker's docstring. Rows read:
IF-144; SR-006 and its eight design rows; SR-183, LLR-206, TC-202, TC-203;
the ten rows OI-64 lists as restating a fragment of the protocol (SR-149,
SR-150, SR-157, SR-158, SR-159, SR-162, SR-163, SR-167, SR-181, SR-182; SR-180
no longer exists) and SR-217. Tests read: `test_check_complexity.py`,
`test_check_complexity_cli.py`, `test_smoke_budget.py`, the fixtures of
`test_assumption_gate.py` and `test_trajectory.py`, `tests/conftest.py`
(`SLOW_MODULES`, `run_py`, `augment_env`, the work-registry writers).

## Ids

LLR-516 (the design row) and TC-613 (the census test case). LLR-517, LLR-518
and TC-614 to TC-616 stay unminted. No SR, IF, DA, SUR or WI id.

## Measured (this branch's base, `b8e91e7cd`)

Read-only, the worktree's Python 3.11, every driver kept outside the
repository; each checker run as a subprocess in a fresh temp directory, git
discovery fenced at that directory.

<!-- fig: cmd="ls project-trajectory/scripts/check_*.py | wc -l" rev=b8e91e7cd -->
**The population is 18**: 17 `check_*.py` scripts at the top of
`project-trajectory/scripts/` (none in a subdirectory) and the traceability
check. The same 18 slice 3 counted; no checker shipped since.

<!-- fig: cmd="python scripts/check_smoke_budget.py count_smoke_tier, called in process (collect-only -m smoke from the repository root)" rev=b8e91e7cd -->
**The smoke tier collects 4,017** of its `max-tests = 4060`.

<!-- fig: cmd="python proto_census.py (scratch, outside the repository: the census of sections 1 to 3 below, every case a subprocess on a temp tree)" rev=b8e91e7cd -->
**A prototype of the census below, run on this base, is red on exactly the
two complexity-census defects** and green on every other case: 17
absent-input checkers (21 runs), 15 advisory checkers, three carve-outs (7
runs). About 50 subprocesses, 10.6 s wall run one after another on this box.

What else the drive found, each settled below:

- **The complexity census's two defects reproduce.** On a tree holding one
  function of cognitive 21 and no baseline, `--mode enforce` exits 1 printing
  `check_complexity: FAIL - tests/m.py::busy cognitive None -> 21`; on an
  empty tree it prints `OK - 0 row(s) over 15, unchanged from baseline.`, a
  baseline it does not have. With a baseline stamping that function at 16,
  the default warn mode prints `FAIL - tests/m.py::busy cognitive 16 -> 21`
  and exits 0.
- **SR-183 already states the absent-baseline case**, and the code deviates
  from it: "an unstamped repo reports the bare census", and "in gating mode
  a divergence in either direction exits nonzero". Today an unstamped repo
  reports every over-threshold function as a divergence from nothing, and
  enforce mode fails on it (D7).
- **The privacy scan's git-only modes are two, not four.** Outside a
  repository the staged-diff mode and the commit-range mode exit 2. The
  message mode reads a file and exits 0 on a readable one (2 only on an
  unreadable file); the author mode exits 0 with the privacy layer off and,
  with it on, reads the identity git resolves from its global configuration
  even outside a repository. Slice 3 listed all four (D3).
- **The traceability check prints its gate word at exit 0.** Without its
  strict flag, three finding classes (requirement form, spine stand-alone,
  acceptance record) print as `FINDING (<class>)` while the run exits 0: an
  Accepted requirement carrying two `shall` exits 0 printing `FINDING
  (requirement form): SR SR-001 Requirement carries 2 'shall'`. The other
  classes print only under the flag that gates them. The census as planned
  does not drive this (D5).
- **The assumption gate names its setting but not its absent registries**
  ("0 finding(s), the assumption gate is off ([checks] assumption_gate)"),
  slice 3's third item, which the spec did not carry (D6).
- **Three checkers name an absence only weakly**: the need-form check as a
  zero count ("0 need cell(s)"), the vocabulary check likewise ("0 live
  authored file(s)"), and the privacy scan's repository sweep by the layers
  it armed ("clean (repo sweep; secrets floor)", the privacy layer's absence
  read from its omission, which LLR-493 states as the design) (D2).
- **No row outside IF-144, SR-006 and the new rows states the protocol
  differently.** The ten restating rows agree with the census (warn by
  default, the strict flag promoting; the duplication census never gating,
  strict included; absent inventories vacuous). SR-181's silent degrade is
  the stage derivation's, which is not in the population. SR-183 is the one
  row the code disagrees with, and the fix brings the code to it (D7, D9).
  IF-144's notes are the only row that counts the checkers (14).

## 1. The population and its discovery (Done-when 1 and 2)

**Discovery.** A function of the census module returns the checkers in a
scripts directory: every `check_*.py` at its top level (a non-recursive glob,
since the kit runs scripts from that directory and none lives below it),
plus `trace` named. Run on conftest's `SCRIPTS` it returns the 18 above.

**Deny by default.** The census holds one case table keyed by checker. A
smoke-tier test compares the discovered set with the table's keys both ways:
a discovered checker with no case fails, naming it and what its case must
hold (an absent-input run or a carve-out, and an advisory plant or a
declared "no advisory class"); a case naming no shipped checker fails too, so
a retired checker cannot leave a stale case behind. A second test points the
same function at a temp scripts directory holding one extra `check_x.py` and
asserts the comparison reports it: the rule's teeth, shown without a real
checker.

**Coverage bound, in the Done-when's words.** The promise reaches the shipped
checkers the harness runs, on kit-produced or supported inputs
(`project-trajectory/PROCESS.md` §6, "Review threat model"); an adopter's own
checker outside the shipped scripts directory is outside it. In the census
that means: discovery reads only the kit's shipped scripts directory; every
case runs its checker as the harness runs it (section 2); and every tree is
one the kit produces or supports (an empty project tree, the pre-scaffold
state every checker documents; the scaffold's id watermark; planted rows,
documents and source in the kit's own formats).

**Which run the harness makes.** Ten checkers have a built-in step in
`check.py`'s plan, whose arguments the case copies (for the trajectory and
vocabulary checks, those of the top rung, which adds the strict flag). The
other seven run only as a step a project declares, and the case copies the
command line the kit documents for that step (`stack.ini.template`, or the
checker's own docstring). The vendored-drift check has no documented step;
its case runs it with its strict flag, its strongest run. The table is held
by hand, each entry commented with its source, rather than derived from
`check.py`'s plan: the plan reads a profile and a rung and holds none of the
declared steps, while a hand table names each run once, where the case pins
it.

## 2. Part 4, an absent optional input (Done-when 3)

Every case is a subprocess (the harness reads a checker's exit code from a
process, and `sys.exit` paths, argument errors and uncaught exceptions are
part of what it reads), on a fresh `tmp_path`, with `GIT_CEILING_DIRECTORIES`
set to the tree's parent so a temp root inside some repository can never
lend the checker a history.

**"Names the absence" means:** the run exits 0; its output (stdout and stderr
together) contains the phrase the table pins for that checker, the line it
prints about what it found absent; and no line carries a failure label, the
tokens `FAIL` or `ERROR` as whole words (D5). A pinned phrase avoids a path
separator wherever the checker prints an operating-system path.

| Checker | Run as (arguments after the script) | From | Tree | What is absent | Phrase pinned | Base |
|---|---|---|---|---|---|---|
| assumption gate | `--root . --step <each of the four steps>` | `check.py`'s four steps | empty | its setting; every registry | `the assumption gate is off` | green, four runs |
| complexity census | `--root . --mode enforce` | its documented step | one function of cognitive 21 under `tests/` | the baseline | `no baseline at docs/complexity-baseline` | **red**: exit 1, `FAIL`, no phrase |
| coverage-floor comparator | `--tier full --skip-tiers smoke` | the template's step | empty | the floors file; the coverage report | `no per-module coverage floors declared` | green |
| reference check | `--root . --strict` | its documented step | empty | the symbol inventory; the declared absences | `no symbol inventory` | green |
| documents check | the four `--ignore` globs and `--stale` | `check.py` | empty | every document; git | `no Markdown docs found` | green |
| duplication census | `--root .` | its documented step | empty | the scripts tree; its baseline | `no project-trajectory/scripts/ here` | green |
| figure check | `--root . --strict` | its documented step | empty | every declared figure | `no declared figures` | green |
| need-form check | `--root .` | `check.py` | empty | the needs registry; the exception list | `0 need cell(s)` | green |
| performance comparator | `--tier full` | `check.py` | empty | budgets, metrics, baseline | `no performance budgets to compare` | green |
| privacy scan | `--repo` | `check.py` | empty, no repository | the privacy policy (off); git | `secrets floor` | green |
| readability report | `--root .` | the template's step | empty | the declared measures; git | `nothing is measured` | green |
| stub detector | `--strict` | its documented step | empty | the source directory | `no source directory at src` | green |
| test-first report | `--src src` | `check.py` | empty, no repository | the history | `history unreadable` | green |
| trajectory check | `--strict` | `check.py`, top rung | empty | the work registry | `vacuously clean` | green |
| vendored-drift check | `--root . --strict` | its usage | empty | the manifest | `no manifest at docs/guardrails/UPSTREAM` | green |
| vocabulary check | `--root . --strict` | `check.py`, top rung | empty | every live authored file | `0 live authored file(s)` | green |
| traceability check | `--strict --no-placeholders --html`; `--strict-integrity` | `check.py`'s two steps | the scaffold's id watermark alone, no repository | every registry; the history | `no committed docs/id-watermark` | green, two runs |
| runtime-flows check | (carve-out 1) | | | | | |

**The three carve-outs**, each an input or mode the code argues is not
optional, each driven as its own case asserting the argued behaviour:

1. **The runtime-flows check's document.** Its contract (IF-003): "A missing
   doc and a doc whose section heading was deleted both fail ... so the step
   cannot pass by finding nothing to check"; the harness runs it from the
   tests rung on. It has no optional input left to absent: the registries it
   reads only resolve the ids the document cites. Case: an empty tree, run
   with `--no-placeholders`; exit 1 and `runtime-flows.md does not exist`.
2. **The traceability check's id watermark.** `read_watermark`: every other
   declared-file reader degrades to empty, but here empty "would mean 'no id
   is taken', which frees every space at once ... So this one fails LOUD";
   the scaffold writes one. Case: an empty tree, no repository; run plain,
   exit 0 with `integrity=1`; run with each strict flag the harness passes,
   exit 1 with `docs/id-watermark is missing`. This case is also the
   traceability check's strict promotion (section 3).
3. **The privacy scan's staged-diff and commit-range modes.** IF-032: "A git
   call that fails, no repository, a range it cannot resolve, is exit 2,
   the scan not performed, never a clean verdict over nothing"; IF-148: the
   repository sweep, the mode the harness runs, "cannot return 2". Case: an
   empty tree, no repository; the default mode exits 2 with `git diff
   --cached failed`, and `--range HEAD~1..HEAD` exits 2 with `git log failed
   for range`.

**Where the table lives.** LLR-516's detail states the three, each with its
reason (section 5). The test carries a mirror: its carve-out entries, each a
driven case. One smoke test reads LLR-516 from the design registry and
asserts each mirror entry's key phrase appears in its detail, so the test
cannot carry a carve-out the row does not state; the other direction (a row
carve-out with no case) is held at review, where rule 2 refuses a clause no
test drives (D3).

## 3. Part 3, advisories (Done-when 3)

**15 checkers have an advisory class** (a class reported without failing at
the default severity); the coverage-floor comparator, the runtime-flows check
and the privacy scan have none (every finding fails; an absence is a skip),
so they get no part-3 case and the table records "no advisory class" for
them.

**The case:** plant one finding of the class on a temp tree; run the default
command line: exit 0, the planted finding reported (its location or id
appears), and no failure label. Then, where the checker declares a strict
flag that promotes the class, the same run with that flag exits 1; where the
flag is declared to change nothing, it exits 0. Three checkers promote by a
project's declaration rather than a flag (the assumption gate's setting, a
budget row's gate cell, the readability report's gating list): a declaration
of a class's severity is the disposition IF-144 leaves to each requirement,
not a promotion, so their case asserts exit 0 at the default declaration and
has no strict run (D4).

| Checker | Plant | Default run | Strict run | Base |
|---|---|---|---|---|
| assumption gate | needs and frame registries, one requirement on a boundary with neither an assumption nor a coincident waiver; setting absent | `assumption-gate` step: 0, `SR-001` named | none (setting) | green |
| complexity census | one function of cognitive 21, a baseline stamping it at 16 | warn mode: 0, `tests/m.py::busy` named, no `FAIL` | enforce: 1 | **red**: `FAIL` at exit 0 |
| reference check | a README naming a missing path in backticks | 0, the path named | 1 | green |
| documents check | a README with its vision tag; one unlinked document | 0, the document named | orphans flag: 1 | green |
| duplication census | two identical function bodies under the scripts tree | 0, `1 group(s)` | 0 (declared inert) | green |
| figure check | a figure marker with a command and no revision | 0, `README.md:1` | 1 | green |
| need-form check | a need cell naming a repository path | 0, `SN-001` | 1 | green |
| performance comparator | a warn-gated budget its metric breaches | 0, `PB-001` | none (gate cell) | green |
| readability report | its measures naming an unknown measure | 0, the name | none (gating list) | green |
| stub detector | a function whose body raises not-implemented | 0, `src/m.py:1` | 1 | green |
| test-first report | no repository (its unreadable-history warning) | 0, `history unreadable` | 1 | green |
| trajectory check | a queued work item whose spec reference does not resolve | 0, `R-E WI-001` | 1 | green |
| vendored-drift check | a manifest naming a local copy that is absent | 0, the path | 1 | green |
| vocabulary check | a document holding a retired stage token, built at run time | 0, `docs/notes.md:1` | 1 | green |
| traceability check | the watermark tree, no repository (its history advisory) | 0, `WARNING (advisory)` | 0 (its advisory class never gates) | green |

Two plants are the cheap member of the class rather than its main one (D4):
the readability report's unknown measure (a non-gating worsening needs a
repository and a change), and the test-first report's unreadable history (an
out-of-order landing needs a history). The traceability check's strict flag
promotes its finding classes, not its advisories; that promotion is driven by
carve-out 2 (plain 0, strict 1).

## 4. The red (Done-when 3)

**Red against today's code**, all on the complexity census:

| Test | Red today because |
|---|---|
| driven, absent input `[check_complexity]` | exit 1; `FAIL - tests/m.py::busy cognitive None -> 21`; no line names the baseline |
| driven, advisory `[check_complexity]` | `FAIL - tests/m.py::busy cognitive 16 -> 21` on a run that exits 0 |
| smoke pin, absent baseline named (`test_check_complexity.py`) | the same as the first, in process |
| smoke pin, warn mode labelled `WARN` (`test_check_complexity.py`) | the same as the second, in process |

The two smoke tests that read the new rows (the carve-out mirror) are red too
until the rows land, by the spec's order (census red first, the fixes, then
the rows).

**No other checker goes red** under the assertions above (the prototype).
Two near-misses are reported, not planned: the traceability check's
`FINDING` at exit 0 (D5) and the assumption gate's unnamed registries (D6).

**The fixes**, both in `check_complexity.py`'s `main` and its finding printer,
nowhere else (the readability report calls the census's reader and
comparison, IF-188, which do not change):

1. **An absent baseline is named, and the census reported bare.** Outside
   report and re-stamp modes, with no baseline file the run prints one line,
   `check_complexity: OK - no baseline at docs/complexity-baseline, so
   nothing is compared: <n> row(s) over <threshold>, reported bare below
   (re-stamp to stamp one).`, then the over-threshold rows (path, function,
   cognitive, source lines: the rows a re-stamp would write), and exits 0 in
   warn and enforce mode alike. That is SR-183's "an unstamped repo reports
   the bare census", with no divergence for enforce mode to fail on (D7). The
   line opens with `OK` so TC-203's vacuous case (no source, no baseline,
   asserting `OK`) stays as it is.
2. **A warn-mode divergence prints `WARN`.** The finding printer takes the
   label: `WARN` in warn mode, `FAIL` in enforce mode; the text after it and
   every exit code are unchanged (D8).

`main` scores cognitive 9 today; the absent-baseline arm goes in a helper,
so it stays under the threshold of 15 and the complexity baseline is not
touched.

## 5. The rows (Done-when 1, 4 and 5)

### LLR-516 (new, `Drafted`)

```toml
[design.LLR-516]
sr_refs = ["SR-006"]
title = "Every shipped checker exits 0 on an advisory finding and on an absent optional input, held by a census that admits no checker without its case"
detail = "The population is every checker the kit ships: each script at the top of its shipped scripts directory that is named as a checker, and the traceability check. The census finds them afresh on each run and fails on a found checker it holds no case for, so a new checker joins by adding its case. Each is run as the harness runs it or, for a checker the harness runs only as a step a project declares, as the kit documents that step; the promise covers those runs on project trees the kit produces or supports, and a checker an adopter adds outside the kit's scripts directory is outside it. Absent input: run on a project tree holding none of its optional inputs, each checker exits 0 and prints a line naming what it found absent, and no line of that run carries a failure label, the word a checker prints on a finding that fails its run. Advisory: for each checker with an advisory class, a planted finding of that class is reported, the run exits 0 and no line carries a failure label; where the checker declares a strict flag, the same run with it exits 1, save the duplication census, whose strict flag is declared to change nothing and exits 0. A checker with no advisory class, the coverage-floor comparator, the runtime-flows check and the privacy scan, has no advisory case. Three carve-outs, each an input or mode the checker argues is not optional: the runtime-flows check's document is what it checks, so its absence fails the run naming the document rather than passing over nothing; the traceability check's id watermark is the only record of which ids were ever allocated, and reading its absence as empty would free every id space at once, so under either strict flag the harness passes its absence is an integrity finding that fails the run, and the kit's scaffold writes one; and the privacy scan's staged-diff and commit-range modes read git, so outside a repository they exit 2, the scan not performed, never a clean verdict over nothing, while its repository sweep, the mode the harness runs, exits 0 there."
rationale = "The harness's verdict on a gate is its steps' exit codes, so a step whose advisory reached its exit code, or whose absent optional input failed it, would fail the gate for something the parent does not ask, and an absence passed in silence would be the silent pass it forbids; this row is the per-step protocol that makes the verdict mean what the parent says. The location and severity parts of the same protocol are judged at review, since a checker emits findings from many sites and one planted finding drives one of them. The census admits no checker without its case because a population found by name is otherwise unbounded the day a checker is added, and a carve-out stands only with its reason, so an exception is argued rather than assumed."
test_refs = "TC-613"
status = "Drafted"
phase = 6
constrains = ["IF-144"]
```

**Rule 1.** No file, module, function, flag or test name: "the traceability
check", "the duplication census", "the privacy scan's staged-diff and
commit-range modes", "either strict flag". **Rule 2.** One obligation, the
per-step protocol over one population, in two parts (the Done-when puts both
in one row); every clause is driven by a test TC-613 names: discovery and
deny by default (the smoke discovery tests), the harness's runs (every case's
pinned arguments), the bound (discovery reads only the shipped directory),
part 4 and its failure label (the absent-input cases), part 3 with its strict
runs and the inert flag (the advisory cases), the three checkers without an
advisory class (the table test, which classifies every checker), and each
carve-out (its case). **Rule 3, against SR-006.** SR-006 has the harness run
the gate's required steps and fail the gate on a required failure, never
passing silently. LLR-516 decomposes that verdict into what each step's exit
code may mean: it adds no gate condition (it removes two ways a step could
fail a gate SR-006 does not ask to fail), its naming of an absence is
SR-006's "rather than silently passing" at the step, and its carve-outs keep
a required input failing. SR-006's existing design rows include three
checkers' own rows (the budget comparator, the stub detector, the
coverage-floor comparator), so a checker's exit behaviour is already
decomposed here. SR-006 holds it; I do not stop.

### TC-613 (new, `Drafted`)

```toml
[test.TC-613]
verifies = ["SR-006", "LLR-516"]
level = "Integration"
method = "Find the shipped checkers afresh and compare them with the census's cases, and point the same finding at a scripts directory holding one extra checker; check that every case classifies its checker for both parts and that each carve-out the census drives is one the design row states. Run each checker as the harness runs it, as a process, on a project tree holding none of its optional inputs; plant one finding of each advisory class and run it at its default severity, then with its strict flag; drive each carve-out: the runtime-flows check with no document, the traceability check with no id watermark at its default severity and under each strict flag the harness passes, and the privacy scan's staged-diff and commit-range modes outside a repository."
expected = "Every found checker has a case and every case a checker, and the extra checker is reported uncovered; every checker is classified and every driven carve-out is stated by the design row. Each absent-input run exits 0, prints its checker's line naming what is absent and no failure label; each advisory run exits 0 reporting its planted finding with no failure label, its strict run exits 1, and the duplication census's strict run exits 0; the runtime-flows check exits 1 naming its document; the traceability check exits 0 at its default severity and 1 under each strict flag, naming the missing watermark; and the two privacy modes exit 2 naming the git call that failed."
tier = "Full"
automated = "Yes"
evidence = "tests/test_checker_census.py; tests/test_checker_census_driven.py; tests/test_check_complexity.py::test_an_absent_baseline_is_named_and_the_census_reported_bare; tests/test_check_complexity.py::test_warn_mode_labels_a_divergence_warn_and_enforce_labels_it_fail"
status = "Drafted"
phase = 6
```

Rule 3 against LLR-516: every clause of the method and expected text is one
LLR-516 states; nothing beyond it. Against SR-006: it verifies the step
protocol that decomposes SR-006's verdict, no more.

### IF-144 (`Drafted`; `rationale` and `notes` rewritten, other cells unchanged)

`rationale`, the first paragraph unchanged, the second keeping both absent
clauses with the label count dropped, and a third added:

> The PROTOCOL is fixed here, never the DISPOSITION: per-class severity stays
> each requirement's own declaration, and fixing it here would over-constrain
> rows whose needs differ.
>
> Two clauses are deliberately absent. "Every degrade is named, never silent"
> is not stated: SR-181's acceptance permits a silent degrade where no prior
> committed state exists while SN-008 forbids one, so stating it would fail an
> Accepted row on the day this one landed. And the closed set is four
> DISPOSITIONS, not exact tokens: the delivered checkers spell those four with
> labels of their own, several to a disposition, and this row states the
> contract they already honour, not a rename they do not.
>
> Two of the four parts are held by test and two are judged at review. An
> advisory that never reaches the exit code, a declared strict flag its only
> promotion, and an absent optional input that exits zero and is named, are
> each driven on every checker with one planted case. A finding that names its
> location unless it is population-level, and one that carries one of the four
> severities, are not: a checker emits findings from many sites and one planted
> finding drives one of them, so a test of every site needs a fixture per site
> or a static scan with a hand-kept exception list, which is a ratchet rather
> than a drive; and testing the severity would freeze the labels, which the
> paragraph above declines.

`notes`, rewritten:

> Covers 18 shipped checkers: every checker script at the top of the kit's
> shipped scripts directory, 17 of them, and the traceability check. The
> design row that names this interface holds the advisory and absent-input
> parts over all 18 with one census, which admits no checker without its case
> and lists three carve-outs with their reasons; the location and severity
> parts are judged at review. This row states a delivered property, not new
> work.

Dropped from `notes`: the 14-checker census figures (430 sites, 141 of 158
located, 12 of 14 naming an absence), a measurement of a population that has
since grown, whose record is the OI-64 plan document. Dropped from
`rationale`: the count "twelve labels", which slice 3 found was thirteen in
the census's own table (D10). Neither is an obligation. Rule 1 holds (no code
name; "checker script" is vocabulary). `check.py`'s `Contract IF-144` body,
the interface's definition, is unchanged, so the generated interface
reference does not move (D10).

### Other rows

None amended. SR-183 already states the unstamped case the fix delivers;
LLR-206 says nothing about an absent baseline and stays true (warn mode
still exits 0 on a divergence, enforce still exits nonzero on one); TC-202
and TC-203 stay true, TC-203's vacuous case staying green (section 4). No
other row counts or describes the checkers.

## 6. The tests (Done-when 1 to 3), red first

Every test carries `Implements: TC-613`.

| Module | Test, one line | Done-when | Red? |
|---|---|---|---|
| `tests/test_checker_census.py` (new; in process; smoke) | `test_every_shipped_checker_has_a_census_case_and_every_case_a_checker`: discovery on the shipped directory equals the table's keys, both ways | 1, 2 | green |
| same | `test_a_checker_without_a_census_case_fails_the_census`: the discovery on a temp scripts directory with an extra `check_x.py` reports it uncovered | 1 | green |
| same | `test_every_case_classifies_its_checker_for_both_parts`: each checker has an absent-input run or a carve-out, and an advisory plant or "no advisory class"; three carve-outs | 1 | green |
| same | `test_the_carve_outs_are_the_ones_the_design_row_states`: each mirror entry's key phrase appears in LLR-516's detail | 1 | red until the rows |
| `tests/test_checker_census_driven.py` (new; subprocess; `SLOW_MODULES`) | `test_an_absent_optional_input_exits_zero_and_is_named[<17 checkers>]`: section 2's table | 3 | red for the complexity census |
| same | `test_an_advisory_finding_leaves_the_exit_code_alone[<15 checkers>]`: section 3's table, default run then strict run | 3 | red for the complexity census |
| same | `test_a_carve_out_fails_as_its_reason_argues[<3 carve-outs>]`: section 2's carve-out cases | 1, 3 | green |
| `tests/test_check_complexity.py` (two cases; in process through `main`; smoke) | `test_an_absent_baseline_is_named_and_the_census_reported_bare`: enforce mode, one over-threshold function, no baseline: 0, the baseline named, its row printed, no `FAIL` | 3 | red |
| same | `test_warn_mode_labels_a_divergence_warn_and_enforce_labels_it_fail`: a baseline below the function; warn mode prints `WARN` and exits 0, enforce prints `FAIL` and exits 1 | 3 | red |

The driven module imports the case table from the smoke module (the
`test_coordinator_guard_e2e` pattern), so the table has one home and deny by
default runs at every commit. Every helper stays under the complexity
threshold (the tests tree is in this repository's armed census).

**Cost.** Six in-process tests join the smoke tier: 4,017 to 4,023, under
`max-tests = 4060`, so no re-stamp. The driven module (35 cases, about 50
subprocesses, about 10 s on one core) goes into `tests/conftest.py`
`SLOW_MODULES` with the comment `every case runs a shipped checker as a
subprocess; its in-process pin is test_checker_census`. `test_check_complexity.py`
stays in smoke.

Run at the build (builder rule 5): every module importing `check_complexity`
(`test_check_complexity.py`, `test_check_complexity_cli.py`,
`test_check_readability.py`, `test_flag_axis.py`, `test_bootstrap.py`,
`test_mapping_purpose_cli.py`, `test_step_path_trigger.py`,
`test_module_size_ratchet.py`), the two new modules, `test_import_layers.py`,
`test_complexity_ratchet.py`, `test_dogfood_sync.py`, `test_smoke_budget.py`,
`test_smoke_tier.py`; `trace.py --root . --strict`, `check_trajectory.py
--root . --strict`; `run_menu.py smoke` once at the end.

## 7. The RESYNC entry (Done-when 5)

`check_complexity.py` ships, so `project-trajectory/RESYNC_PACK.md` gains,
after the last entry:

> ### The complexity census names an absent baseline, and a warn-mode divergence prints WARN [since b8e91e7cd]
>
> *(Anchored at the preceding commit: the change lands in the commits after it.)*
>
> **What changed.** Run with no `docs/complexity-baseline` (outside
> `--report` and `--restamp`), `scripts/check_complexity.py` now prints one
> `OK` line naming the absent baseline, then the functions over the
> threshold with their cognitive score and source lines, and exits 0 in
> `warn` and `enforce` mode alike: an unstamped repository reports the bare
> census, as SR-183 states. Before, it compared against an empty baseline,
> printed each over-threshold function as `FAIL ... cognitive None -> N`,
> and `--mode enforce` exited 1. Separately, in the default `warn` mode a
> divergence from a stamped baseline now prints `WARN` where it printed
> `FAIL`; its exit code is unchanged (0), and `--mode enforce` still prints
> `FAIL` and exits 1.
>
> **What to do.** Nothing with a stamped baseline. A repository running
> `--mode enforce` with no baseline stops failing on every function over the
> threshold: stamp one (`--restamp`) to arm the ratchet. A script that
> matched `FAIL` in warn-mode output matches `WARN` now.
>
> **Kit-owned files — overwrite:** `scripts/check_complexity.py`.
>
> **Project-owned files — edit:** none.

## 8. Close-out and acts owed

Per the brief: the spec's `## Deliverable`, the spec moved to
`docs/archive/work/complete/` with `spec_move.py` and its `specref` cleared,
`check_docs.py --root .`, the log fragment
`docs/log.d/WI-1075-checker-protocol-census.md`, `trace.py --root .
--bump-ids` after minting, `trunk_step.py --root . --regen` before the
commit that changes the registries.

Acts owed to a sitting: **LLR-516** and **TC-613**, new `Drafted` rows, each
owed a first acceptance; **IF-144**, a rewritten `Drafted` row (`rationale`,
`notes`), owed a first acceptance. No `Accepted` row is amended and no routed
traced change is made. No decisions record (`docs/decisions/maint-wi-1075.toml`):
every choice above is stated by LLR-516, SR-183 or IF-144.

## 9. Decisions for the coordinator

- **D1. Population and discovery**: every `check_*.py` at the top of the
  shipped scripts directory plus the traceability check by name, 18 at this
  base; the discovered set must equal the case table both ways (a stale case
  fails too); the discovery tests run in process in the smoke tier, so deny
  by default bites at every commit.
- **D2. Part 4's assertion**: each checker run with the harness's arguments
  (its built-in step, else the kit's documented step, the vendored-drift
  check with its strict flag), as a subprocess on an empty temp tree (the
  traceability check's holding the scaffold's watermark), git discovery
  fenced at the tree; "names the absence" is exit 0, the per-checker phrase
  pinned in the table, and no failure label. The three weak namings (the
  need-form and vocabulary checks' zero counts, the privacy sweep's armed
  layers) are accepted as naming; tightening any is a further defect, not
  this row's.
- **D3. The carve-outs**: three, each driven as a case asserting the argued
  behaviour; the privacy carve-out is the staged-diff and commit-range modes
  only (the message and author modes do not exit 2 outside a repository, a
  correction to slice 3's list). The table lives in LLR-516's detail; the
  test carries a mirror, kept equal one way by a smoke test reading LLR-516
  (the mirror cannot exceed the row) and the other way at review (rule 2).
  The alternative is review alone, with no registry read in a test.
- **D4. Part 3's scope**: 15 checkers with an advisory class; the three that
  promote by a project's declaration (the assumption gate's setting, a
  budget's gate cell, the readability report's gating list) are asserted
  at the default declaration with no strict run, reading such a declaration
  as the disposition IF-144 leaves to each requirement rather than a
  promotion; the duplication census's flag asserted inert; the cheap plants
  for the readability report (an unknown measure) and the test-first report
  (unreadable history); the traceability check's plant is its advisory
  class, with its strict promotion driven by carve-out 2.
- **D5. The failure label is `FAIL` or `ERROR`**, the gate words the
  complexity defect needs. The traceability check's `FINDING` is left out,
  and with it the measured near-miss: without its strict flag that check
  prints three finding classes as `FINDING (<class>)` on a run exiting 0,
  the same mismatch as the complexity census's warn mode (the harness never
  runs it without a strict flag). Not planned; fold it in (print those
  classes only under the flag that gates them, as the others are, and add
  `FINDING` to the label set), file it, or leave it: your call.
- **D6. The assumption gate's absent registries**: its case is green on
  naming its absent setting; that it does not name the absent registries
  (slice 3's third item, not carried by the spec) stays out. Fold in or
  file if you want it held.
- **D7. The complexity census's absent baseline, option A**: an `OK` line
  naming it, the over-threshold rows reported bare, exit 0 in warn and
  enforce mode, as SR-183 states ("an unstamped repo reports the bare
  census"; enforce fails only on a divergence). This loosens enforce mode for
  an unstamped repository (exit 1 to 0), and the RESYNC entry says so.
  Option B keeps comparing against an empty baseline (each function "new",
  named, enforce still failing); it leaves the code at odds with SR-183,
  which would then be routed, and part 4 would hold only in warn mode, so the
  census case would run the default mode instead of the documented step.
  **D7b**: "the bare census" printed as the over-threshold rows (the rows a
  re-stamp writes) rather than the whole report-mode output (every function
  and each module's public-symbol count), which would print the full census
  on every unstamped run.
- **D8. The warn-mode label is `WARN`**; enforce keeps `FAIL`; no exit code
  changes.
- **D9. SR-006 holds LLR-516** (section 5, rule 3); no `Accepted` row is
  amended: SR-183, LLR-206, TC-202 and TC-203 stay as they are, and TC-203's
  vacuous case stays green because the absent-baseline line opens with
  `OK`.
- **D10. IF-144**: `rationale` and `notes` rewritten as in section 5,
  dropping the label count and the 14-checker census figures as stale
  measurements; the notes' count (18) is stated, not held by a test (the
  alternative: a smoke test asserting the count equals the discovered
  population, with TC-613 then also verifying IF-144); `check.py`'s
  `Contract IF-144` body unchanged.
- **D11. Tests and tiers**: one in-process module for the table and
  discovery (four tests, smoke), one subprocess module for the 35 driven
  cases (`SLOW_MODULES`), two in-process complexity pins (smoke); smoke goes
  from 4,017 to 4,023 of 4,060, so no re-stamp.
- **D12. Ids**: LLR-516 and TC-613 only.
- **D13. Outside the population**, as the spec bounds it: the other scripts
  that print findings (the generators' freshness checks, the stage
  derivation's phase-change rule, the flag-axis count, the back-link
  coverage) are not census cases; IF-144's notes count the 18.
