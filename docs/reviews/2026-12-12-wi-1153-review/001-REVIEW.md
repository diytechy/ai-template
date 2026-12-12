# 001 — REVIEW (WI-1153, build review, round 1)

- **Work under review:** WI-1153, the duplicate finder's readers for
  PowerShell, the brace languages and shell, and the redefinition mode:
  `maint/wi-1153` at `5b9f9131e` (`1ab50de59..5b9f9131e`, based on
  `claude_online` at `79143a31e`).
- **Reviewer:** an independent Claude Opus 5.5 sub-agent, given the spec
  (`docs/archive/work/complete/WI-1153-finder-language-readers.md`, the
  effort doc's WI-1153 section) and the diff. It did not build the work.
- **Opus only.** This is one model family's pass. A cross-family review
  (agy, Codex) is still owed before the merge to `refactor_again`.
- **Handling:** each finding's disposition is in the spec's Deliverable,
  "Review, round 1".

The verdict, as the reviewer returned it:

- [MAJOR] duplicates/modes.py `redefinitions` (with shell_reader and ps_reader `_qualnames`, which qualify a name only by enclosing functions) -> alternative definitions in two branches of one conditional are reported as a redefinition with the note "only the later definition runs", which is false. Probe: `if command -v gdate ...; then now() {...} else now() {...} fi` gives `redefinition ['a.sh::now', 'a.sh::now#2'] defined at lines 2, 7`. PowerShell `if ($IsWindows) { function F {..} } else { function F {..} }` and `& { function F {} }` (a child scope) take the same path. declared.py refuses any reviewed answer, so this platform-shim idiom leaves a permanent finding that cannot be silenced -> group only definitions that share the same enclosing block or conditional branch (or the same unconditional top level), add a test for the if/else case, and state the rule in LLR-678; or record it as a known limit and let the reviewed file answer it.
- [MAJOR] duplicates/brace_units.py, keywordless declarations (java) -> an annotation with arguments before a method is read as the method. `@SuppressWarnings("x")\n  void m() {` gives the unit `J.SuppressWarnings` (lines 6-9) instead of `J.m`. `@GetMapping("/x")`, `@DisplayName(...)` and `@Test(expected=...)` hit the same bug, which reaches most Java code. It misnames members in every report and reviewed entry, and breaks direct-call and wrapper resolution by name -> skip `@Name(...)` annotations (and `@interface`) before recognizing a keywordless header, and add a TC-792 case.
- [MAJOR] duplicates/brace_lex.py for `.jsx`/`.tsx` (claimed by LLR-679) -> JSX element text is lexed as code. `return <div>Don't do it</div>;` raises `ReadError: string not closed`, so every React file with an apostrophe or quote in element text is not read. Neither the spec's known limits, LLR-672/679 nor the RESYNC entry mentions this -> add a JSX-text state for the js family, or record JSX text as a known limit in the spec, the rows and the RESYNC entry, with a test either way.
- [MINOR] duplicates/brace_units.py (c family) -> `template <typename T>\nT Foo<T>::get() const {` and `Foo<int>::Foo() : a_(1) {` give no unit and no notice. LLR-673 says "Generic parameter lists are skipped wherever they stand" and names `Foo::Bar` as a read form -> skip template arguments inside a qualified name and add a case, or narrow LLR-673's text.
- [MINOR] duplicates/brace_lex.py `_NUMBER` (c family) -> C++14 digit separators break the lexer: `int b = 1'000;` raises `ReadError: string not closed` and the whole file is skipped -> when the family is c, accept `'` between digits.
- [MINOR] LLR-671 detail (K1) -> it says the brace and shell readers' behaviour features include "the named arguments passed". Only ps_reader ever gives a token role `kwarg` (token_units._feature `kw:`), and brace_reader and shell_reader never emit one -> drop that clause from LLR-671 (LLR-676 already states it for PowerShell), or implement it for C# and Kotlin named arguments.
- [NIT] duplicates/ps_reader.py `prepare` -> the stamp is taken after the `pwsh` run (`fresh[rel] = {"stamp": _stamp(root, rel), ...}`). A file edited during the run (the timeout is up to 600 s) is cached with its new stamp and its old result, and is served stale -> take the stamps before `run_helper`.
- [NIT] LLR-672 detail -> it names preprocessor lines for C and C++ only, but the csharp Options set `preprocessor=True` and the brace_lex docstring says C# too -> add C# to the row.
- [NIT] Implements tags (K3) -> declared.py's new redefinition-entry problem (LLR-678) and check_duplicates.py `_read_file`/`_blanked` (LLR-677: blanking whether or not the units were read, and the "not scanned" notice) do not name those LLRs -> add LLR-678 to declared.py and LLR-677 to check_duplicates.py.
- [NIT] LLR-709 amendment -> it adds the bulk `prepare` step and the not-read-for-want-of-a-tool notice, but its test_refs stay TC-836 only, and TC-795/TC-796, which prove that behaviour, do not list LLR-709 in `verifies` -> add LLR-709 to TC-795 and TC-796.
- [NIT] one home: ps_helper.ps1 header and ps_reader.py docstring -> both state the helper's JSON output shape in full, so the two can drift -> keep the shape in the helper header and have ps_reader cite it.
- [NIT] docs/log.d/WI-1153-finder-language-readers.md, Checks bullet -> "`test_minimal_project_passes`, an anchor-history test that fails on the base too" reads as one test, and the second failure (`test_resync_pack.py::test_every_anchor_names_a_commit_that_really_exists`) is never named -> name both, as the Deliverable does.
- [NIT] spec known limits / brace_lex -> other lexer limits are reachable and not recorded: a regex literal after `)` (`if (s) /}'/.test(s)`, read as division, gives ReadError); C `#ifdef`/`#else` with alternative function headers (gives `unbalanced {`). Both skip the file with a notice -> add them to the spec's known limits.
- [NIT] duplicates/shell_reader.py features -> `case` patterns `a)` and `b|c)` count as calls (`call:a`, `call:b`, `call:c`), and `local x=$(cat <<EOF ...)` drops the `cat` call (`x=$(cat foo)` keeps it). This is behaviour-mode noise only -> do not read a word before `)` inside `case ... esac` as a command, and read a `$(` inside a declaring builtin's argument as a new command.
VERDICT: CHANGES-REQUESTED findings=14
