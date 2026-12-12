+++
id = "WI-1153"
title = "The duplicate finder reads PowerShell, the brace languages and shell, and reports a function defined twice in one file"
workstream = "process"
sr_refs = ["SR-182", "SR-216"]
needs = ["WI-1152"]
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1153`, cut from `claude_online` at
`79143a31e` (which holds WI-1152's finder and WI-1156), from the single plan
`docs/plans/WI-1153/plan.md`, written by the builder (no external planner was
available), with the commit hooks on. No status moved to Accepted, no snapshot
was taken, no sitting was run and there is no decisions record. The spec of
record was `docs/specs/modularity-port.md`, "WI-1153: the finder's readers for
other languages" (the specref is cleared at close, as a terminal work item's
is).

**Review.** The builder did not review its own work. One Opus-only build
review has run ("Review, round 1", below); a cross-family pass (agy, Codex)
is still owed before this merges to `refactor_again`.

**`pwsh` was not installed on the build machine** and was not installed (the
operator has not said yes to that). Everything that needs real `pwsh` is owed
to a machine that has it, listed under "Owed to a machine with `pwsh`" below.

**Commits.**

- `1ab50de59`: the plan.
- `6223d16f0`: the readers, the redefinition mode, the tests and the `pwsh`
  stub, the shipping rows, the RESYNC entry, the rows and test cases with
  evidence regenerated and the marks raised, and the regenerated views.
- The commit after it: this close-out, the log fragment, the spec's move and
  the regenerated views.

**What shipped.** Nine modules beside WI-1152's in `scripts/duplicates/`, all
stdlib, all importing only the stdlib and the package:

- `token_units.py`: one unit from a classified token span, and the lexers'
  shared walk (`TextLexer`).
- `brace_lex.py`: the brace-language lexer, with one options table per family.
- `brace_units.py`: bracket matching and recognizing functions.
- `brace_reader.py`: the seven brace readers.
- `shell_reader.py`: the shell reader.
- `ps_scan.py`: the PowerShell comment scanner in Python.
- `ps_reader.py`: the PowerShell reader, its one `pwsh` run and its cache.
- `ps_helper.ps1`: the helper `pwsh` runs.
- `scan_only.py`: `.psd1`, `.cmd` and `.bat`.

The seam gains `Reader.prepare(root, rels)` (a no-op by default; the
PowerShell reader runs `pwsh` there, once per run) and `NotRead` (a file
unread for want of a tool, its message the whole notice). `read_units` blanks
a file for the rule scan whether or not its units could be read, and the
census reads only the Python reader's files (LLR-195 counts Python). The new
`redefinition` mode runs by default. The reviewed file never answers it: an
entry of that mode is a problem, and `--emit-suppressions` skips it. The
largest new module is `brace_units.py` at 582 lines. Every function is under
the cognitive-complexity threshold: `check_complexity: OK - 162 row(s) over
15, unchanged from baseline.` The census still reads `check_duplicates: OK - 5
group(s) / 5 redundant copy/copies / 45 redundant line(s), unchanged from
baseline.`; a first reading of 6/6/49 (the two lexers' identical `run`) was
consolidated into `TextLexer`, not re-stamped.

**Done-when 1 (per language; PowerShell's `$(...)`).**
`tests/test_duplicates_brace.py` (TC-791) covers JS, TS, C#, Java, Kotlin, Go,
Rust and C++. `tests/test_duplicates_shell_ps.py` covers shell (TC-793) and
PowerShell (TC-794). In each, a renamed copy has the original's key and a
changed operator or constant does not. A JS and a TS copy are one family's
pair. In PowerShell, a `$(...)` inside a string keeps its own tokens (its
call is counted, and the string's literal text is cut around it).
Breakages, each one line, then reverted:

- likely locals never renamed (`token_units._key_text`): `8 failed`,
  `AssertionError: assert '2a126ce56105...2c403e00db827' ==
  'eb863579d9de...4de225bc2ce11'`;
- the token's text dropped from the key: `8 failed`, `assert
  '6d2460f9b3a0...' != '6d2460f9b3a0...'`;
- shell variables never local: `AssertionError: assert
  '77bb7f893c1d...7d0eb7c1ae04e' == '3cac38db8648...9ea1e5cbde8ed'`;
- PowerShell variables never local: `AssertionError: assert
  '11a265227ae1...ceae3e93d3068' == '1f95c4f8a663...f3dd31c07bc24'`;
- the string's nested text not cut: `KeyError: 'const:"item  done"'`.

**Done-when 2 (the constructs).** `tests/test_duplicates_brace.py` (TC-792) and
`tests/test_duplicates_shell_ps.py` (TC-793, TC-794), one test each, with its
breakage:

- regex literals, `regex=False`: `ReadError: string not closed (line 2)`;
- nested template literals, `template=False`: `ReadError: unbalanced } (line
  2)`;
- Rust raw strings and macros, `rust=False`: `ReadError: string not closed
  (line 10)`;
- shell heredocs, the body never read: `ReadError: unbalanced } (line 10)`;
- C `void`, C++ `Foo::Bar` and initializer lists, `init_lists=False`: `assert
  (5, 5) == (5, 7)`;
- generic methods, `skip_generics` never closing: `3 failed`, `assert [] ==
  ['C.First']`;
- object-literal members, no object recognized: `assert ['post', 'put'] ==
  ['api.del', ...]`;
- typed and defaulted arrow functions, `_arrow` returning nothing: `assert []
  == ['add', 'scale']`;
- statements without semicolons, the shorthand trailer gate removed: `assert
  [('Counter.bu...ird', 23, 25)] == [...]`;
- empty PowerShell here-strings, the closing search starting one character
  late: `ReadError: here-string not closed (line 2)`.

**Done-when 3 (redefinition).** `tests/test_duplicates_shell_ps.py` (TC-797):
a shell file and a PowerShell file (its second definition in another case)
each give one finding naming both lines, and same-named inner functions of
two outers give none. A reviewed entry for it is a problem and the finding
stays. Breakages: the group floor raised to 3, `2 failed`, `assert [] ==
[['run.sh::se...sh::setup#2']]`; grouping by simple name, `2 failed`, `assert
[['run.sh::ou...sh::setup#2']] == [...]`.

**Done-when 4 (`.psd1`).** TC-798: a `.psd1` naming a fingerprint only in
comments (line, trailing and block) gives no rule finding, a `.cmd` naming it
in `REM` and `::` lines gives none, and a `.psd1` naming it in a string gives
one. Breakage: the data file not blanked, `assert [(['m.psd1'],...se.psd1'],
1)] == [(['use.psd1'], 1)]`.

**Done-when 5 (the extension table).** TC-799: every extension of the table,
in upper case, reads into its family, `.psd1`, `.cmd` and `.bat` read no
units, and `.txt`, `.rb`, `.php`, `.swift`, `.ps1xml` and `.md` are not read.
Breakage: the shell reader left out of `READERS`, `AssertionError: .sh`.

**PowerShell not read, and the cache** (TC-795, TC-796):

- `pwsh` absent gives each file the notice `PowerShell not read (pwsh not
  found)`; a failing run gives `(pwsh exited 3)` and `(pwsh wrote no readable
  output)`; a parse error gives `(parse error: ...)`.
- The rule scan blanks a `.ps1` without `pwsh`.
- One `pwsh` run reads every file; an unchanged file is read from the cache
  with `pwsh` absent; a changed file is read again; a corrupt cache is ignored.
- Breakages: the absent-`pwsh` branch skipped, `assert ['a.ps1:
  Powe...ot prepared)'] == ['a.ps1: Powe...h not found)']`; the cache never
  fresh, `assert (1 == 1 and ['a.ps1: Powe...h not found)'] == [])`.

**Done-when 6 (rows and checks).** New Drafted rows: LLR-671 to LLR-679 under
SR-182, and TC-791 to TC-799, their evidence regenerated by `trace.py
--regen-evidence`, the marks raised by `trace.py --bump-ids`. LLR-709
(Drafted) is amended text-only: the family table and the bulk read step. No
Accepted row changed, and no SR or IF was minted. SR-182 now has 18 LLR
children, over the advisory fan-out bound of 7 (`trace.py --strict` warns,
never fails). A split or a `fan-out re-stamp` in SR-182's Rationale is the
operator's, since SR-182 is Accepted. The RESYNC entry is anchored at
`79143a31e` and says `pwsh` is optional. The shipping rows add the nine files,
and `tests/test_mapping_purpose.py` classes the `.ps1` helper as code.

Check output:

- `trace.py --strict`: exit 0, `Traceability: SN=31 SR=146 LLR=436 TC=518
  orphans=0 integrity=0 ...`.
- `check_trajectory.py --strict`: `check_trajectory: clean (1157 work
  item(s), 1036 done (90%), 37 cancelled, graph acyclic).`
- `check_resync.run(root, "79143a31e")`: `[]`, `18 shipped path(s) changed;
  entry anchored at 79143a31e...`.
- The new and finder tests: `81 passed, 6 skipped`.
- The ratchets (`test_import_layers`, `test_module_size_ratchet`,
  `test_dogfood_sync`, `test_dependency_ledger`, `test_bootstrap`): `136
  passed, 1 skipped`.

**`run_menu.py iterate`.** `2 failed, 462 passed, 7 skipped`; both failures
are environmental and fail on the base too:

- `test_check_harness.py::test_minimal_project_passes`: the venv lacks
  pytest-cov and ruff.
- `test_resync_pack.py::test_every_anchor_names_a_commit_that_really_exists`:
  older entries' anchors (3ea00aa5 and others) are not in this clone's
  history.

Its `check_resync.py` lint measures from this box's local `refactor_again`
(`956e3f678`), so it reads the five entries already on `claude_online` as
unanchored (as WI-1156 recorded). Measured from this branch's base it passes,
as above.

`ruff` 0.16.9 formatted the new files; the repo pins 0.15.x, so a format
difference between the two versions is possible. Under 0.16.9, `ruff check`
reports `UP032` (`.format` over f-strings) across the package, the existing
modules included, and nothing else in the new files.

**Owed to a machine with `pwsh`.**

- The six real-`pwsh` cases of `tests/test_duplicates_shell_ps.py`, skipped
  here with "pwsh not installed": the renamed copy, the subexpression, the
  nested name, the empty here-strings, the parse error and the redefinition.
- Through them, `ps_helper.ps1` itself, never run here: it parses, its JSON
  has the documented shape, and PowerShell's token kinds and flags match what
  `ps_reader` reads.
- A real-`pwsh` timing and cache check over this repo's own `.ps1` files.

Without them, the PowerShell reader is proved only against the test-only stub
`tests/fake_pwsh.py`. The stub writes the documented shape; it is not
PowerShell's parser.

**Left as recorded limits:**

- the effort doc's known limits: its three, and the two round 1 added;
- PowerShell class methods, which are not units (the helper lists function
  definitions only);
- a C++ initializer-list member, such as `a_(a)`, counts as a call;
- the finder's own advisory pairs inside the new package: `_ansi` and
  `_backtick` (similar); `_cpp_raw` and `_rust_raw`, `_go_raw` and
  `_template`, and the two `blank` functions (behaviour). They are warn-only,
  and this repo keeps no reviewed file.

**Review, round 1.** An independent Claude Opus 5.5 sub-agent reviewed the
spec and the diff at `5b9f9131e`: CHANGES-REQUESTED, 14 findings (3 MAJOR,
3 MINOR, 8 NIT), recorded in
`docs/reviews/2026-12-12-wi-1153-review/001-REVIEW.md`. Opus only: the
cross-family pass (agy, Codex) is still owed. Every probe was reproduced
first. Each fix went test-first; the red line before the fix is quoted.

- **MAJOR, redefinition across branches or a child scope: fixed.** A unit
  gains a `scope`, and two definitions are one redefinition only within one
  scope. In shell, the scope is the frames around the definition: each `if`
  branch, `case` clause, loop body, brace group, subshell and substitution,
  plus a definition after `&&`, `||` or `|`. In PowerShell, it is the
  innermost brace block (an `if` or `else` branch, a script block, a
  function body). LLR-678 states the rule. TC-797 gains two tests: the
  platform-shim file in shell, red `AssertionError: assert
  [['alt.sh::cl...t.sh::sub#2']] == [['alt.sh::du...t.sh::dup#2']]`, and in
  PowerShell `if`/`else` and `& { }`, red `AssertionError: assert
  [['alt.ps1::G...ps1::Pair#2']] == [['alt.ps1::P...ps1::Pair#2']]`. The
  PowerShell scope is computed in Python from the helper's brace tokens, so it
  is proved against the stub only; the real-`pwsh` case is owed with the
  others.
- **MAJOR, Java annotations with arguments read as the method: fixed.** An
  `@`-prefixed name is never a declaration's. The C family's `not_names`
  also gains `__attribute__` and `__declspec`, the same defect for a
  method under a GCC attribute in a class body (found while checking the
  other families; C#, TypeScript and Kotlin were already safe). TC-792
  case: red `AssertionError: assert ['Api.GetMapp...', 'Api.Test'] ==
  ['Api.fails',...', 'Api.load']`, and for the attribute `assert
  ['Fast.__attr...get', 'total'] == ['Fast.now', ...get', 'total']`.
- **MAJOR, JSX text: fixed with a JSX state, not recorded as a limit.** It
  is contained and safe. It runs only where a `/` would open a regex (an
  operand's start) and a name or `>` follows the `<`. It is enabled only for
  `.js`, `.mjs`, `.cjs`, `.jsx` and `.tsx`; a new `TS` reader of the same
  family reads `.ts`, `.mts` and `.cts` without it, since `<T>x` is a type
  assertion there. An element that does not close restores the lexer and
  reads the `<` as before, so the change can only turn a failed read into a
  read. Text and attribute strings are strings, and `{...}` is nested code
  between the template markers (the shared `_nested_code`, extracted from
  `_interpolation`). LLR-672, LLR-674 and the RESYNC entry say where JSX is
  read. TC-792 case: red `duplicates.units.ReadError: string not closed
  (line 5)`.
- **MINOR, C++ `Foo<T>::get`: fixed.** A qualifier's template arguments are
  skipped, so LLR-673's "wherever they stand" holds (its text now names the
  form). Red: `AssertionError: assert ['total'] == ['Foo.Foo', '...get',
  'total']`.
- **MINOR, C++14 digit separators: fixed** for the c family (a quote between
  two hex digits). Red: `duplicates.units.ReadError: string not closed (line
  10)`.
- **MINOR, LLR-671's named arguments: text fixed.** The clause is dropped;
  LLR-676 states it for PowerShell.
- **NIT, the cache stamp: fixed.** The stamps are taken before `run_helper`.
  TC-796 case: red `AssertionError: assert 1 == 2`.
- **NIT, LLR-672's preprocessor lines** now name C#.
- **NIT, Implements tags:** `declared.py` names LLR-678 and
  `check_duplicates.py` names LLR-677.
- **NIT, LLR-709's verifiers:** TC-795 and TC-796 now verify LLR-709.
- **NIT, one home of the helper's output:** `ps_reader.py` cites
  `ps_helper.ps1`'s header and no longer restates the shape. The helper is
  unchanged, so its digest and the cache key are too.
- **NIT, the log's Checks bullet:** it names both environmental failures.
- **NIT, unrecorded lexer limits: recorded**, not fixed, in the effort doc's
  known limits: a regex literal straight after `)` (`if (s) /}'/.test(s)`),
  and alternative C function headers under `#ifdef` / `#else`. Both still
  skip the file with a notice.
- **NIT, shell `case` patterns and `local x=$(...)`: fixed.** A `case`
  clause's patterns are text, and a substitution resets the declaring
  state. TC-793 case: red `assert not ({'call:a', 'call:b', 'call:c'} &
  {...})`, and, for the substitution under a one-line breakage, `assert 1 ==
  2`.

`_Lexer._settle` reached cognitive complexity 18 with the `case` state; it
was decomposed outward (`_expected_word`, `_case_word`), not bumped. The
finder's own advisory pairs and the census are unchanged.

## Context

Filed on trunk on 2026-12-11 with WI-1152, at the operator's word. Adopters
write PowerShell, TypeScript, C#, Go, Rust, Java/Kotlin, C/C++ and shell, and
WI-1152's finder reads Python only. The effort doc's section for this row
states each reader's normalization, its extensions and comparison families,
and its recorded known limits. A downstream review found and fixed many lexer
defects over five rounds; the section lists the constructs the reader must
handle. PowerShell is read through `pwsh` when it is present and reported as
not read when it is absent.

## Scope answers

- **S1.** One deliverable: the readers and the redefinition report. PowerShell
  complexity is WI-1157.
- **S2.** No authority moves: the finder stays report-only.
- **S3.** The language set is enumerated in the effort doc's extension table,
  with each language's comparison family. Every finder mode applies to every
  language's units, and units compare only within one family.
  - `.psd1`, `.cmd` and `.bat` are scanned for rule fingerprints and hold no
    units.
  - Any other extension is not read.
  - Units in a file whose lexing fails are skipped, with a notice.
  - The known limits are named in the spec and stay outside the promise.
- **S4.** `planmode = "single"`: it touches several readers and promises
  behaviour over each language's units.
- **S5.** New reader modules behind the finder's unit interface, one `pwsh`
  helper script, and a per-repo cache under the system temp folder. The cache
  is a new state, keyed on each file's modification time and size, and
  disposable at any time.
- **S6.** Needs WI-1152 (the finder these readers feed). `pwsh` is a system tool,
  used only when present; its row in `docs/dependencies.md` (tier `system`,
  optional) lands with this critique's dispositions, before the build. Absent,
  PowerShell is reported as not read. No new package.
- **S7.** No block-level mode. That is deferred, per the effort doc.

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both
CHANGES-REQUESTED. Every finding was adopted:
- the `pwsh` ledger row;
- the extension and family table, with the modes stated, in S3 and the
  effort doc.

The record is `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [x] For each language, a test proves that identical and renamed copies match,
      and that a changed operator or constant does not. For PowerShell, a test
      also proves that a `$(...)` inside a string keeps its tokens.
- [x] Each construct the spec lists is read correctly, with a test for each:
      - regex literals;
      - nested template literals;
      - Rust raw strings and macros;
      - shell heredocs;
      - C `void` functions, C++ `Foo::Bar` and initializer lists;
      - generic methods;
      - object-literal members;
      - typed and defaulted arrow functions;
      - statements without semicolons;
      - empty PowerShell here-strings.

      Each test is proved by a one-line breakage, quoted.
- [x] A function defined twice in one PowerShell or shell file is reported with
      both lines. Nested functions of the same name in different outers are
      not reported.
- [x] `.psd1` comments are blanked before the rule scan.
- [x] Every extension in the effort doc's table is read into its family, and an
      extension outside it is not read.
- [x] The rows stating this are drafted, evidence regenerated, the RESYNC entry
      written (it says `pwsh` is optional), and `trace.py --strict` and
      `check_trajectory.py --strict` clean.
