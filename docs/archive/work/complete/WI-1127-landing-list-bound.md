+++
id = "WI-1127"
title = "LLR-615 and TC-731 state the landing refusal's ten-name bound, and TC-731 tests it at ten and eleven"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1126"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1127`, cut at `74ca39f8d` and
fast-forwarded to trunk's `9f8c863c1` (the scope critique), from this spec
alone (`planmode = "none"`), with the commit hooks on. No id was minted, no
status moved, no snapshot was taken, and there is no decisions record.

- `87a6b29e1`: LLR-615 and TC-731, the boundary tests in place of the
  twelve-file test, TC-731's evidence regenerated from the tags, the
  generated views.
- The commit after it: this close-out (the Deliverable, the move, the log
  fragment).

**Done-when 1: LLR-615** (`Drafted`; `detail` only, every other cell and
every other clause unchanged). Before -> after:

- "A long list of files is cut to its first names and a count with the
  total, and an untracked file is not refused." -> "Each list of files a
  refusal names, those that differ and those that cannot be read or
  compared, is named in full, with no count, when it holds ten files or
  fewer, and by its first ten files, then the count of the rest and the
  total, when it holds more than ten; an untracked file is not refused."

The bound is stated for both lists a refusal names, not for the differing
files alone: the old clause cut "a long list of files" whichever list it
was, and the landing step bounds both lists alike, so naming only the
differing files would have dropped half a clause the code still enforces
(row rule 3); the list of files that cannot be read or compared is
therefore driven at the bound too (row rule 2). The order of the first ten
is left unstated, as before.

**Done-when 2: TC-731** (`Drafted`). Before -> after:

- `method`: "Run it with twelve tracked files edited; with a tracked file
  whose read is denied before the run, ..." -> "Drive the bound on the
  files a refusal names in full, ten, at both sides: run it with ten,
  eleven and twelve tracked files edited, and with ten, eleven and twelve
  tracked files whose read is denied, each before the run. Run it with a
  tracked file whose read is denied before the run, ...".
- `expected`: "... naming the file as differing, and the twelve edited
  files are named as the first files and a count with the total; the
  denied read ..." -> "... naming the file as differing; the ten, eleven
  and twelve edited files and the ten, eleven and twelve files whose read
  is denied refuse before the suite runs, the edited files named as
  differing and the others as ones that cannot be read or compared, each
  list of ten named in full with no count, and each list of eleven or
  twelve by its first ten files, then the count of the rest and the total
  (1 more, 11 in all; 2 more, 12 in all); the denied read ...".
- `evidence`, regenerated (`trace.py --root . --regen-evidence`): lost
  `tests/test_landing_checks.py::test_a_long_list_of_differing_files_is_cut_to_a_count_with_its_total`;
  gained `tests/test_landing_checks.py::test_ten_files_of_a_kind_are_named_in_full_with_no_count`
  and
  `tests/test_landing_checks.py::test_past_ten_files_of_a_kind_the_first_ten_are_named_then_the_rest_and_total`.

The twelve-file test became the boundary pair, each test parametrized over
the two lists (files edited; files whose read is denied, the denied-read
helper now taking several names): ten files named in full, with no "more"
and no "in all" in the refusal; eleven and twelve named by the first ten,
then "and 1 more, 11 in all" and "and 2 more, 12 in all" (the twelve case
keeps the old test's assertion). Each also asserts that the suite did not
run. Both passed on the code first (`6 passed in 10.81s`), then went red
under a one-line breakage of the bound in the landing step (byte-exact
replace, the one test function run, the file restored, `git status
--porcelain` empty before and after each):

<!-- fig: cmd="python -I D:/rt1127/breakage.py . (one byte-exact replace per row, each of the two test functions, restore)" rev="87a6b29e1, 2026-12-07" -->
- B1: `    if len(paths) > NAMED:` -> `    if len(paths) >= NAMED:`: the ten
  test `2 failed in 3.88s` (`assert "tracked files whose bytes differ from
  the staged tree's, line endings included (many/f00.txt, ...,
  many/f09.txt)" in "landing: REFUSED - the worktree is not the staged tree
  ..."`, and the same for "tracked files git cannot read or compare"); the
  past-ten test `4 passed in 7.32s`.
- B2: `NAMED = 10` -> `NAMED = 11`: the past-ten test `4 failed in 7.57s`
  (`assert "... many/f09.txt, and 1 more, 11 in all)" in "landing: REFUSED
  - ..."`, for both lists); the ten test `2 passed in 3.99s`.

**Done-when 3: the checks and the rows owed.** No kit source changed:
`git diff --stat 9f8c863c1 HEAD -- project-trajectory/` is empty.
`trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exit 0 (below).

| Row | Cells written | Act |
|---|---|---|
| LLR-615 (`Drafted`, returned by the thirty-fourth sitting) | `detail` | first acceptance |
| TC-731 (`Drafted`, returned by the thirty-fourth sitting) | `method`, `expected`, `evidence` | first acceptance |

Both go to one sitting, LLR-615 first (TC-731 verifies it); with them
SR-252's chain is whole. No `Accepted` row was amended, so no re-acceptance
is owed.

**The tests run.** The new tests on the code first: `6 passed in 10.81s`.
`run_menu.py iterate` before `87a6b29e1`: the four lints `ok`, `169 passed,
1 skipped in 55.60s`, `iterate: passed in 56.3s wall.` The commit set
(`tests/test_landing_checks.py`, TC-731's one module; the five whole-tree
modules; `test_no_code_row_text.py`, `test_no_code_row_text_git.py`, and
`test_trace_rules.py`, which names the design registry), with `-n 6`:
`262 passed, 2 skipped in 152.38s (0:02:32)`. `trace.py --root . --strict`
exit 0 (`Traceability: SN=31 SR=142 LLR=395 TC=475 orphans=0 integrity=0
... drafts=2 ... interface-findings=0 ...`); `check_trajectory.py --root .
--strict` exit 0 (`check_trajectory: clean (1124 work item(s), 1002 done
(89%), 37 cancelled, graph acyclic).`). The commit hook passed.
<!-- fig: cmd="run_menu.py iterate; pytest -q -n 6 --basetemp D:/rt1127/pt/set <the nine modules named>; trace.py --root . --strict; check_trajectory.py --root . --strict" rev="87a6b29e1 (its staged tree), 2026-12-07" -->
Before the close-out's commit (records only), `run_menu.py iterate` ran the
four lints alone, each `ok`, `iterate: passed in 13.9s wall.`, and after the
move `check_trajectory.py --root . --strict` exit 0
(`check_trajectory: clean (1124 work item(s), 1003 done (89%), 37
cancelled, graph acyclic).`).
<!-- fig: cmd="run_menu.py iterate; check_trajectory.py --root . --strict" rev="the close-out's staged tree on 87a6b29e1, 2026-12-07" -->

**Deviations from the spec:** none. Within it: the bound is stated and
driven for both lists a refusal names (above), and the twelve-file case is
kept beside the eleven.

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-fourth sitting (WI-1126; the specref is its verdict). That
sitting blessed nineteen amendments and accepted LLR-611, after which the
rest of SR-252's chain was accepted; it returned LLR-615 and TC-731, the
last two `Drafted` rows of the chain.

- **LLR-615** says "A long list of files is cut to its first names and a
  count with the total" without stating how long is long or how many names
  are shown. The code (the landing step, read at filing): a refusal names
  up to ten differing files in full; with more than ten it names the first
  ten, then the count of the rest and the total ("and N more, T in all").
  State that bound in the row.
- **TC-731** checks the cut only at twelve files, states no bound, and
  checks no boundary. State the bound and drive it at the boundary: ten
  differing files named in full with no count; eleven named as the first
  ten and "1 more, 11 in all".

## Scope answers

- **S1.** One deliverable: the two rows closed so the next sitting can
  accept them, completing SR-252's chain.
- **S2.** No behaviour change: the bound is the code's.
- **S3.** LLR-615's truncation clause and TC-731's matching cells only; any
  other cell stays as the thirty-fourth sitting read it.
- **S4.** `planmode = "none"`: the return names the change and the code
  fixes the number.
- **S5.** No new row, component or interface.
- **S6.** Needs WI-1126 (the verdict).

## Done-when

- [x] LLR-615 states the bound: up to ten differing files named in full;
      more than ten, the first ten named, then the count of the rest and
      the total. No other cell changes.
- [x] TC-731 states the same bound in its method and expected and drives
      both sides of it (ten files, eleven files), each test failing on a
      one-line breakage of the bound, quoted.
- [x] `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists LLR-615 and TC-731 as owed to one sitting (first
      acceptances).
