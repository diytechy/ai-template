+++
id = "WI-1157"
title = "check_complexity measures PowerShell functions by SonarSource's cognitive-complexity rules, in the same census and baseline"
workstream = "process"
sr_refs = ["SR-183"]
needs = ["WI-1153"]
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 1
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1157`, cut from `1a8763869` (which
holds WI-1153's PowerShell reader), from the single plan
`docs/plans/WI-1157/plan.md`, written by the builder, with the commit hooks
on. No status moved to Accepted, no snapshot was taken and no sitting was
run. The spec of record was `docs/specs/modularity-port.md`, "WI-1157:
cognitive complexity for PowerShell" (the specref is cleared at close, as a
terminal work item's is). WI-1157 was the last open row citing it, so the
close archives it, as `docs/archive/specs/modularity-port.2026-12-12.md`,
since `check_trajectory.py --strict` refuses a live spec no open row cites.

**The operator's ruling.** Peter ruled on 2026-12-12, in the session that
briefed this build, that PowerShell which cannot be read is not applicable
rather than a failure. The Trust section above records his words. It
replaces the spec's gating and re-stamp lines and the third Done-when item's
wording, and supersedes that part of the 2026-12-11 critique disposition
(S2). The effort doc and the `pwsh` row of `docs/dependencies.md` now say the
same.

**Review.** The builder did not review its own work. An Opus-only build
review has run ("Review, round 1", below); a cross-family pass (agy, Codex)
is still owed before the merge.

**Commits.**

- `312f60920`: outside this row's scope. The base fails the commit hook's
  format step under ruff 0.15: `Would reformat: tests/test_prompts.py`. Every
  commit was refused until one implicit string concatenation was joined. The
  string is the same text.
- `5f63b3fae`: the plan.
- `382562aa2`: the build. It holds the helper's metrics, the census, the
  tests, the stub's fields, the rows and test cases with evidence
  regenerated, the spec's Trust section, the effort doc, the ledger row, the
  `stack.ini` comment, the RESYNC entry, the decisions record and the
  regenerated views.
- The commit after it: this close-out, the log fragment, the spec's move,
  the effort doc's archival and the regenerated views.

**What shipped.**

- **`duplicates/ps_helper.ps1`.** Each function record gains `top`,
  `cognitive` and `sloc`, computed over the parse the helper already makes,
  so no second `pwsh` process runs. Its header states the scoring rules.
  The reader's cache is keyed on the helper's digest, so the changed helper
  reads every file again once. The helper's functions are in the census
  themselves, and the highest scores 7 (`Add-Token`, which calls itself,
  since review round 1 charges recursion).
- **`duplicates/ps_reader.py`.** It gains `read_results` (the cache, then one
  run, which `prepare` did) and `not_read`, the one statement of when a file
  is not read and why. The finder and the census both call them.
- **`check_complexity.py`.** A `.ps1` or `.psm1` file is read as
  PowerShell, with one row per top-level function. `POWERSHELL_INCLUDE`
  holds the PowerShell surface, the Python census's own folders. The
  command's default is `DEFAULT_INCLUDE` plus `POWERSHELL_INCLUDE`.
  `DEFAULT_INCLUDE` stays Python, so `flag_axis.py` is unchanged.
  `census(root, includes, unread=None)` reports each file not read. A notice
  prints in every mode; gating compares only what it measured, and
  `--restamp` carries the unread files' stamped rows over.
- **The census on this repository.** The default surface holds five
  PowerShell files. The highest PowerShell function scores 10
  (`dev-setup.template.ps1::HooksReading` and `OfferGh`), so no PowerShell
  row is over 15. `docs/complexity-baseline` is unchanged:
  `check_complexity: OK - 162 row(s) over 15, unchanged from baseline.` A
  re-stamp would only refresh the SLOC column of 26 Python rows, which have
  drifted on the base and which the comparison does not read. That is not
  this row's change, so it was not committed.

**Done-when 1 (scoring).** `tests/test_check_complexity_ps.py` (TC-768) runs
the scoring through real `pwsh` 7.7.1. Each rule was broken by one line, its
test run, and the line restored:

- a `switch` scored per case: `AssertionError: assert {'F': 10} == {'F': 1}`;
- no nesting increment: `AssertionError: assert 2 == 3`;
- `elseif` and `else` not counted: `AssertionError: assert 1 == 4`;
- logical operators counted per operator, not per run: `AssertionError:
  assert 3 == 2`;
- script blocks not nesting: `AssertionError: assert {'F': 3} == {'F': 4}`;
- nested functions not nesting: `AssertionError: assert {'F': 3} == {'F':
  4}`;
- a nested function given a row: `AssertionError: assert {'F': 4, 'G': 1} ==
  {'F': 4}`;
- `catch` and `trap` not scored: `AssertionError: assert 1 == 3`;
- `try` scored like a `catch`: `AssertionError: assert 3 == 2`;
- comments counted as SLOC: `AssertionError: assert {'F': 10} == {'F': 5}`.

**Done-when 2 (census).** TC-769 runs through the stub and through real
`pwsh`, with one expectation for both. Top-level functions are rows keyed by
path and name, with SLOC. A nested function has no row, and the file's
top-level functions are its public symbols. The command reads PowerShell by
default. A re-stamp, then enforce, passes; a growth fails with `FAIL -
project-trajectory/scripts/mod.ps1::Get-Tangled cognitive 21 -> 22`.
Breakage: PowerShell files read as Python, `File "<unknown>", line 1` (a
syntax error).

**Done-when 3 (PowerShell not read, under the ruling).** TC-770 runs through
the stub, with the cache removed first. It makes the file not read three
ways: `pwsh` absent, a failing run, and a parse error. Then:

- reporting notes the file;
- warn and enforce note it and pass;
- a Python growth still fails enforce, and the finding names only the Python
  function;
- a re-stamp keeps the PowerShell row with its score, SLOC and reason;
- an unstamped tree notes the file and reports bare;
- a tree with no PowerShell prints no word of PowerShell in any mode.

Breakages:

- no notice: `AssertionError: assert 'check_complexity: NOTICE -
  project-trajectory/scripts/mod.ps1: PowerShell not read (pwsh not found'
  in '# path...`;
- gating comparing the unread rows: `AssertionError: assert 'unchanged from
  baseline' in 'check_complexity: NOTICE - ...'`;
- a re-stamp dropping them: `KeyError: ('project-trajectory/scripts/mod.ps1',
  'Get-Tangled')`.

Before any code, the new module ran red: `46 failed, 4 passed`, first
`AttributeError: module 'check_complexity' has no attribute
'POWERSHELL_INCLUDE'`. The four that passed are the no-PowerShell cases,
which hold the old behaviour.

**This repository's step, both ways** (`check_complexity.py --root . --mode
enforce`, cache cleared):

- with `pwsh` on the path: `check_complexity: OK - 162 row(s) over 15,
  unchanged from baseline.` (exit 0);
- with `pwsh` hidden from the path: five lines of `check_complexity: NOTICE
  - project-trajectory/scripts/<file>.ps1: PowerShell not read (pwsh not
  found); its rows are not measured`, then `check_complexity: OK - 162 row(s)
  over 15, unchanged from baseline.` (exit 0).

**CI.** The `gate` job of `.github/workflows/test.yml` runs `check.py --jobs
0` at the derived stage, `DevStg-Impl`. `check.py --list` there shows
`complexity [product] [>=DevStg-Impl] ... check_complexity.py --root . --mode
enforce`, so CI runs this step, on `ubuntu-latest`, which ships `pwsh`. The
`test` matrix's runners ship `pwsh` too, so the real-`pwsh` cases run there.
CI is unchanged.

**Done-when 4 (rows).**

- **New, Drafted:** LLR-646 (the helper's metrics and scoring rules), LLR-647
  (the census's PowerShell rows and the not-read modes), and TC-768, TC-769
  and TC-770, with evidence regenerated.
- **Amended, text only, Accepted, owed to a sitting:** LLR-206. Its title
  names Python and PowerShell. Its detail says a PowerShell function is
  scored as LLR-646 states, and that the census reads `.ps1` and `.psm1`
  files as PowerShell, with one row per top-level function. It says this
  repository's step covers both languages, and that an unread PowerShell
  file is noted and never failed (LLR-647).
- **Amended, Drafted:** IF-188. Its answer gains a PowerShell file's
  top-level functions and each PowerShell file not read. Its notes name the
  PowerShell reader it consumes, inside its own component. The module's
  `Contract IF-188:` body matches.
- **Test cases amended:** two in `tests/test_check_complexity.py`, both
  under TC-202. The standard-library check admits the `duplicates` package
  beside `kitlib`. The repository-arming check pins `POWERSHELL_INCLUDE`.
- **No new id outside the brief's ranges.** `trace.py --bump-ids` raised no
  mark.
- **Checks:** `trace.py --strict`: `orphans=0 integrity=0`.
  `check_trajectory.py --strict`: `clean`.
- **RESYNC:** the entry is anchored `[since 1a8763869]`. `check_resync.py`,
  measured from `1a8763869`, reads `OK, 3 shipped path(s) changed`.

**Decisions** (`docs/decisions/maint-wi-1157.toml`):

- D-001: a `switch` takes the nesting increment, as Sonar's rules and the
  Python census's `match` do. The effort doc's list had it flat. Both
  readings score a top-level `switch` 1.
- D-002: the PowerShell surface is the Python census's own.
  `scripts/dev-setup.ps1` sits outside it, as `scripts/*.py` does. Measured
  by hand, its highest function scores 10.

**Checks.**

- The new module: `50 passed`.
- The named modules: `391 passed, 1 skipped in 14.52s`. They are the
  complexity, CLI and PowerShell census modules, the duplicate finder's six,
  readability, flag axis, the checker census (both), the module-size and
  complexity ratchets, import layers, dogfood sync, the dependency ledger
  and environment gates. The one skip, in `test_dogfood_sync.py`, is an
  empty parameter set on the base.
- `run_menu.py iterate`: `1 failed, 583 passed, 1 skipped`, and
  `check_resync.py` refused. Both are known environmental reds that also fail
  on the base:
  - `test_resync_pack.py::test_every_anchor_names_a_commit_that_really_exists`;
  - `check_resync.py`, measured from the stale local trunk, refuses the
    earlier entries' anchors.

  The strict lints, `trace.py --strict`, `check_trajectory.py --strict` and
  `check_docs.py --stale`, passed.
- **Outside this row:** `ruff check` reports one F401 (`pytest` imported but
  unused) in `tests/test_migrate_vocabulary_record.py`. It is unchanged from
  the base, and it is left alone.

**Not in this row.** The readability report still measures only touched
Python functions (its `.py` filter), so a PowerShell change gets no
per-change complexity line. Class methods (`FunctionMemberAst`) get no row.
Neither was asked for.

**Review, round 1.** An independent Claude Opus 5.5 sub-agent reviewed the
spec and the diff at `7c5e11860` (`1a8763869..7c5e11860`):
CHANGES-REQUESTED, 9 findings (1 MAJOR, 3 MINOR, 5 NIT), recorded in
`docs/reviews/2026-12-12-wi-1157-review/001-REVIEW.md`. Opus only: the
cross-family pass (agy, Codex) is still owed. Every probe was reproduced
first. Each fix went test-first, and the red line before it is quoted. The
fixes are one commit after `7c5e11860`.

- **MAJOR, a UTF-16 or ANSI file crashed every mode: fixed as preferred.**
  `_powershell` decoded each file in Python, as UTF-8, to count its lines.
  The helper now records each file's `lines` from its own parse: the end of
  input's line, less one after a final line break, and 0 for an empty file.
  The census reads that count and never decodes PowerShell. The stub emits
  `lines` too. TC-769 gains a real-`pwsh` case for a UTF-16 LE file with a
  byte-order mark and CRLF, and for a cp1252 file with `é`. Each gives one
  row scoring 1 over 3 SLOC, a module row of 3 lines, and exit 0 in report
  and enforce mode. Red before the fix: `UnicodeDecodeError: 'utf-8' codec
  can't decode byte 0xff in position 0: invalid start byte`, and for cp1252
  `... byte 0xe9 in position 36: invalid continuation byte`. The reviewer's
  probe tree now reports exit 0. This repository's module line counts are
  the same as before. LLR-646 and LLR-647 say where the count comes from.
- **MINOR, half the nesting rules unpinned: fixed.** TC-768 gains six
  parametrized cases, each scoring 3: an `if` inside a switch clause, a
  switch default, a catch body and a trap body, and a ternary inside each
  arm of a ternary. It also gains a class whose method holds an `if`
  (beside a function `F`) and a here-string with a blank line. Each of the
  reviewer's six mutations now fails, and each was restored:
  - switch body not nested: `AssertionError: assert 2 == 3`
    (`[switch-clause]`);
  - catch body not nested: `AssertionError: assert 2 == 3` (`[catch]`);
  - trap body not nested: `AssertionError: assert 2 == 3` (`[trap]`);
  - ternary arms not nested: `AssertionError: assert 2 == 3`
    (`[ternary-true]`);
  - `FunctionMemberAst` dropped from `Test-TopLevel`: `AssertionError: assert
    {'F': 0, 'M': 1} == {'F': 0}`. A method is a `FunctionDefinitionAst`
    under a `FunctionMemberAst`, so the clause is what keeps a method out;
  - a token spanning lines counted on its first line only: `AssertionError:
    assert {'F': 4} == {'F': 7}`.
- **MINOR, no two-file case: fixed.** TC-770 gains a tree of two
  PowerShell files, both stamped, through the stub. `a.ps1` then grows from 3
  to 6 and `b.ps1` stops parsing. Enforce notes `b.ps1` alone and fails
  naming only `a.ps1::A cognitive 3 -> 6`. A re-stamp writes `A` at 6,
  carries `B` unchanged, and says `re-stamped 1 row(s)` and `1 row(s) of
  PowerShell not read carried over`. The behaviour was already right, so
  these cases pin it. A mutation that leaves every PowerShell row out once
  any file is unread passes every earlier case but fails this one:
  `AssertionError: assert (('FAIL - ' + 'project-trajectory/scripts/a.ps1') +
  '::A cognitive 3 -> 6') in ...`.
- **MINOR, the parity claim overstated: fixed by adding both increments, so
  no D-003.** The helper charges 1 flat for a `break` or `continue` that
  names a label (Sonar's rule) and for each direct recursive call. A
  recursive call is a command whose name equals the measured function's,
  compared without regard to case, as the Python census's `_h_call` charges
  a bare call of the row's own name. A method call is not one. TC-768
  gains:
  - `Rec`, `rec`, `Get-Rec` and `$n.Rec()` calls, scoring 2, 2, 1 and 1.
    Red before the fix: `AssertionError: assert {'Rec': 1} == {'Rec': 2}`;
  - labelled and unlabelled `break` and `continue` in two loops and an
    `if`, scoring 7 and 6. Red before the fix: `AssertionError: assert 6 ==
    7`.

  One-line breakages after the fix: recursion returning 0, `assert {'Rec':
  1} == {'Rec': 2}`; the label ignored, `assert 6 == 7`. LLR-646 now states
  both; its "a labelled jump and recursion add nothing" is gone. The claims
  at `check_complexity.py:23` and in LLR-206 now hold as written, so they
  are unchanged. The reviewer's probes score 2 and 7. In this repository
  only `ps_helper.ps1::Add-Token` moves, 6 to 7, being recursive.
- **NIT 5, SLOC counted blank lines inside a here-string: fixed.** A token
  spanning lines counts only those of its lines that are not blank, as the
  Python census's line rule reads a multi-line string. Red: `AssertionError:
  assert {'F': 8} == {'F': 7}`. Breakage, blank lines counted again: the
  same line. One gap stays, stated here rather than copied: the Python rule
  is textual, so a string line starting with `#` is not code there, while
  the helper counts it.
- **NIT 6, `POWERSHELL` duplicated `ps_reader.EXTENSIONS`: fixed.** The
  census uses `ps_reader.EXTENSIONS`, and the constant is gone.
- **NIT 7, report-mode notices among the TSV rows: fixed.** The notice goes
  to stderr in every mode, so the report's stdout is rows and `#` lines. The
  TC-770 tests read it there, and the report case checks every stdout line.
  Red: `AssertionError: assert 'check_complexity: NOTICE - ...: PowerShell
  not read (pwsh not found' in ''`. `check.py` merges a step's stderr into
  its captured output, so the step's log is unchanged. LLR-647 says
  "on the error stream".
- **NIT 8, the shared-temp cache: fixed.** `save_cache` writes a new file
  beside the cache and moves it into place with `os.replace`. A failed
  write removes the new file and leaves the old cache whole. `load_cache`
  ignores a cache file another user owns, where `os.getuid` exists. TC-796
  gains both cases. Red: `AssertionError: assert {'a.ps1': {...}} == {}`,
  and `assert b'{"helper": ...esult": {}}}}' == b'{"helper":
  ...ive": 0}]}}}}'`. LLR-676 (Drafted) states both.
- **NIT 9, the effort doc's switch line edited to match D-001 before
  review: no action.** It stands if the operator accepts D-001, which the
  reviewer agreed with. The operator's confirmation of D-001 is owed.

The changed helper's digest changes the reader's cache key, so every file is
read again once. Checks after the fixes are in the log fragment.

## Context

Filed on trunk on 2026-12-11 at the operator's word. `check_complexity.py`
(SR-183) measures Python only, and adopters with PowerShell get no complexity
census. This row measures PowerShell functions by SonarSource's rules, read
through WI-1153's `pwsh` reader, in the same census and baseline as Python.

A downstream build first used McCabe's cyclomatic count. It charged a
table-driven `switch` once per case, against the skill's own advice to turn a
ladder of cases into a table. The Sonar rules charge a `switch` once, so this
row uses them.

## Trust

- **The file:** the stamped baseline, `docs/complexity-baseline`. It is written
  only by the existing re-stamp mode. A failed write leaves the previous stamp.
  PROCESS.md §3, "When a guard is owed", governs the rest.
- **The consumers:** `check_complexity.py` in its reporting, gating and re-stamp
  modes, and through IF-188 the census's other callers (`check_readability.py`,
  `flag_axis.py`).
- **The ruling.** PowerShell rows are keyed `path::name` and compared under
  the same rules as Python rows. "PowerShell not read" covers any of these:
  - `pwsh` absent;
  - `pwsh` failing;
  - a PowerShell file failing to parse.

  Each mode treats it as follows, by the operator's ruling (Peter, 2026-12-12,
  in the session that briefed this build: "Ideally it checks powershell
  files. Why would it fail if no ps files are found? Why not just skip as not
  applicable?"):
  - **reporting:** a notice;
  - **gating:** a notice naming each file not read, and no failure: only the
    rows it measured are compared, and the stamped rows of the unread files
    are left out of the comparison;
  - **re-stamp:** the stamped rows of the unread files are carried over
    exactly as they are, so an incomplete census never drops stamped
    PowerShell rows.

  A repo with no PowerShell sees no change and no notice. The ruling replaces
  the earlier lines "gating: a finding, never a silent pass" and "re-stamp:
  refused, leaving `docs/complexity-baseline` unchanged", and supersedes that
  part of the 2026-12-11 critique disposition (its S2 entry).

## Scope answers

- **S1.** One deliverable: PowerShell in the census and baseline.
- **S2.** It extends the gating mode's population. The Trust section states the
  ruling.
- **S3.** The scored constructs are enumerated in the effort doc. `.ps1` and
  `.psm1` are measured, and other extensions are not.
  - **Nesting:** a nested PowerShell function gets no row of its own. It is
    scored into its enclosing function with the nesting increment, as
    `check_complexity.py` scores a nested Python `def`.
  - **Census rows:** one per top-level function in a file.
- **S4.** `planmode = "single"`: the row has a Trust section.
- **S5.** The census now depends on PowerShell sources, and on whether `pwsh`
  reads them. The baseline gains rows of the existing shape.
  - **Measures:** a PowerShell row carries its cognitive complexity and its
    SLOC (the body's code lines). The per-module public-symbol count counts a
    file's top-level functions, reported and never graded, as SR-183 states.
  - **Metrics source:** WI-1153's `pwsh` helper is extended to emit each
    function's metrics in the same pass. No second PowerShell process runs.
  - **The rows:** LLR-206, the census row, is re-cut to name both languages.
    IF-188's contract gains the PowerShell rows its callers receive. Both are
    amended accepted rows, so the Deliverable lists them as owed to a sitting.
- **S6.** Needs WI-1153 (its `pwsh` reader). The `docs/dependencies.md` `pwsh`
  row that lands before WI-1153's build also covers this row's gating-mode
  use.
- **S7.** No other PowerShell measure (nesting and parameter counts stay
  downstream).

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both
CHANGES-REQUESTED. Every finding was adopted:
- a failed and an unparsed read, and re-stamp, in the Trust section;
- nested functions and SLOC in S3 and S5;
- LLR-206, IF-188 and the helper in S5;
- the ledger row in S6.

The record is `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [x] Scoring: a `switch` of ten cases scores 1. Nested `if`, loops, `catch`
      and `trap` score 1 plus nesting. Logical-operator sequences score once
      per run. Script blocks and nested functions nest into their enclosing
      function. Each is proved by a test and a one-line breakage, quoted.
- [x] Census: PowerShell rows enter the census and the baseline, with SLOC.
      Reporting and gating modes treat them as Python rows.
- [x] Unread PowerShell: with `pwsh` absent or failing, or a file failing to
      parse, every mode notes it; gating compares only the rows it measured
      and does not fail on the unread files; re-stamp carries their stamped
      rows over unchanged (the operator's ruling, Trust). Each case is proved
      by a test.
- [x] Rows: LLR-206 and IF-188 are re-cut and new TC rows drafted, with evidence
      regenerated. The Deliverable lists the amended accepted rows as owed to
      a sitting. The RESYNC entry is written, and `trace.py --strict` and
      `check_trajectory.py --strict` are clean.
