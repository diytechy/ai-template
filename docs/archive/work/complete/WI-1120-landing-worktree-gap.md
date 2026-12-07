+++
id = "WI-1120"
title = "The landing step refuses a working tree that differs from the staged tree it records, line endings included"
workstream = "process"
sr_refs = ["SR-252"]
needs = ["WI-1119"]
specref = ""
buildtier = "medium"
safety_class = "gate"
priority = 7
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1120`, cut from `refactor_again`
at `3fd239e26`, from the confirmed [plan](../../../plans/WI-1120/plan.md)
(Method C, with the coordinator's answers D1 to D6), with the commit hooks
on. No id was minted, no status moved, no snapshot was taken, and there is
no decisions record. The [build record](../../../plans/WI-1120/record.md)
holds, per commit, what changed, the checks with their summary lines, the
red-first lines, every breakage proof, the Trust-state-to-test table, the
three row rules applied and the measurement, and where the build departs
from the plan and why.

- `aca9ae736`: the eight boolean-literal call sites (D4) and the branch's
  RESYNC entry.
- `bdb6034f1`: the comparison, before and after the run, its tests and the
  RESYNC entry rewritten for it.
- `0aa246e1b`: LLR-615 and TC-731 amended, text only; two tests grow their
  after-run case.
- `01f3b9c05`: the build record's verification before the close-out.
- The commit after it: this close-out (the Deliverable, the move, the log
  fragment).

**Done-when 1: the refusal, before and after the run.** The landing step
(`project-trajectory/scripts/landing_checks.py`) no longer asks `git diff
--name-only` alone. `worktree_diff` in `project-trajectory/scripts/kitlib/landing.py`
(D2) reads each tracked file's bytes without filters and hashes them as a
blob; a file whose hash differs from its staged blob, or that an attribute
or setting might convert on checkout, is checked out by git itself into a
scratch directory (one call, each path alone if it fails) and compared byte
for byte; `git diff`'s own list is unioned in, so nothing refused before
passes now (S2). Before the run the step refuses, before the staged tree is
read or the record cleared: `landing: REFUSED - the worktree is not the
staged tree (tracked files whose bytes differ from the staged tree's, line
endings included (lines.txt)): stage the landing tree, or restore each
file's checked-out form, first`; a file that cannot be read or checked out
is named under `tracked files git cannot read or compare (...)`, a git step
that fails outright under `git cannot compare the worktree with the staged
tree (...)`, and past ten names a list ends `and N more, M in all` (D3).
After the run the same comparison refuses inside `the suite moved the tree
it ran on (staged X -> Y; ...): no landing record`, with no record written.
A clean tree runs as before; untracked files are never read. Red first, the
new tests against the old code: `41 failed, 41 passed, 1 skipped in 85.51s
(0:01:25)`, of which twelve failed on behaviour with `AssertionError: assert
0 == 1` (the step passed, ran the suite, wrote a record) right after the test
had asserted that `git diff --name-only` printed nothing: the eight
line-ending-only cases before the run (CRLF where LF is declared, LF where
CRLF is declared, mixed under each, `core.autocrlf` true and false), the two
after it, and a file git cannot check out (a required filter that fails),
before and after.

**Done-when 2: every Trust input state has a test that a one-line breakage
turns red.** Each guard was broken by a byte-exact one-line replace, its
tests run, the file restored and the working tree checked equal to the index
(`git diff --quiet`), 26 breakages in all, every named test red under each,
run again on the row commit's tree (build record, commits 2 and 3). The
mapping:

| `## Trust` input state | Test (`tests/test_landing_checks.py`) | A breakage that turns it red |
|---|---|---|
| Line endings alone differ, before the run | `test_a_line_ending_only_difference_refuses_before_the_run` (8 cases) | `return "equal" if same else "unequal"` -> `return "equal"`: `3 failed in 9.49s` |
| Line endings alone differ, after the run, no record | `test_a_suite_leaving_a_line_ending_only_edit_refuses_and_writes_no_record` (2) | `if after != before or not drift.ok:` -> `if after != before:`: `10 failed in 26.11s` |
| Content differs, before the run | `test_tracked_changes_the_index_does_not_hold_refuse_before_the_run` (an edit, a deleted file) | `if not drift.ok:` -> `if False:`: `9 failed in 24.79s` |
| Content differs, after the run, no record | `test_a_suite_that_moves_the_tree_refuses_and_writes_no_record[dirty]` | the after-run row above |
| A file that cannot be read or compared, before the run | `test_a_tracked_file_that_cannot_be_read_refuses_before_the_run`; `test_a_tracked_file_git_cannot_compare_refuses_before_the_run`; `test_a_comparison_git_cannot_make_refuses_before_and_after_the_run[*-before]`; the real mode-bit case, skipped on Windows and as root (D6) | `return "unreadable"` -> `return "equal"`: `3 failed in 7.29s`; `unreadable.add(path)` -> `pass`: `2 failed in 6.50s`; `return TreeDiff(error=...)` -> `return TreeDiff()`: `2 failed in 4.98s` |
| A file that cannot be read or compared, after the run, no record | `test_a_suite_leaving_a_tracked_file_unreadable_refuses_and_writes_no_record` (`[denied]`, `[directory]`); `test_a_suite_leaving_a_file_git_cannot_compare_refuses_and_writes_no_record`; `test_a_comparison_git_cannot_make_refuses_before_and_after_the_run[*-after]` | the same rows, and the after-run row |
| A file marked binary or under no conversion: byte for byte | `test_a_file_git_never_converts_is_compared_byte_for_byte` (`[binary]`, `[unconverted]`); `test_a_legacy_crlf_blob_is_held_to_what_git_checks_out` | the before-run row (git's own comparison sees these bytes too, so the refusal itself is the one line) |
| An untracked file, before and after: not refused | `test_an_untracked_file_is_not_refused_before_or_after_the_run` | `["diff", "--name-only"]` -> `["ls-files", "--others"]`: `1 failed in 2.61s` |
| A clean tree runs as before | `test_a_clean_checkout_under_declared_line_endings_runs_and_records` (`[true]`, `[false]`) and every earlier green test | `if chunk != right.read(_CHUNK):` -> `==`: `2 failed in 4.79s` |

Each branch of the conversion decision is held against git's own checkout
(D1): `test_the_conversion_decision_agrees_with_git_s_own_checkout`, 21
cases, each "no conversion" branch checking an LF, a CRLF and a mixed staged
blob out byte for byte and each "might" branch a blob git converts, each
branch red under its one-line flip (ten breakages, `1 failed` to `4 failed`
each). Every change git's own comparison reports still refuses (a
submodule, before and after: `differing |= set(reported)` -> `differing |=
set()`, `1 failed in 4.02s`).

**Done-when 3: the eight call sites.** `verify_record` builds its eight
verdicts with the fields named (`Verdict(ok=False, refusal=...)`,
`Verdict(ok=True, record=data)`). `flag_axis.py --root .` on the base:
`project-trajectory/scripts/kitlib/landing.py above its stamped reading:
boolean-literal call sites 0 -> 8 (+8)`; at the tip it names neither landing
module nor the landing tests. The readability step as `[step:readability]`
declares it, run on each commit's staged change: `readability: OK - no
worsening (index against HEAD)`.

**Done-when 4: the rows and the RESYNC entry.** LLR-615 (`detail`,
`rationale`) and TC-731 (`method`, `expected`; `evidence` regenerated)
amended, text only, under the three row rules (build record, commit 3: no
code names, the repository's row-text checks finding none; every clause
driven by a test TC-731 names; both rows within SR-252, every earlier clause
kept). Both stay `Drafted`; SR-252 is untouched. The RESYNC entry, "The
landing step refuses a working tree whose bytes differ from the staged
tree's, line endings included [since 3fd239e26]", states what an adopter now
sees refused (CRLF saved where LF is declared; on `core.autocrlf = true` with
no attributes, a file rewritten LF; a sparse checkout's absent files) and how
to clear it; `scripts/check_resync.py`: `check_resync: OK, 2 shipped path(s)
changed; entry anchored at 3fd239e265459f28be5e8817ba05689ddc342261`;
`tests/test_resync_pack.py` in the whole-tree run below.

**Done-when 5: the strict checks.** `trace.py --root . --strict`:
`Traceability: SN=31 SR=142 LLR=395 TC=475 orphans=0 integrity=0 ...`;
`check_trajectory.py --root . --strict`: `check_trajectory: clean (1119
work item(s), 995 done (89%), 37 cancelled, graph acyclic).`

**Tests run** (real summary lines; the build record carries each per
commit):

- `tests/test_landing_checks.py` at `0aa246e1b`: `90 passed, 1 skipped in
  90.94s (0:01:30)`; with `tests/test_integrate_station.py` and
  `tests/test_integrate.py` (the modules importing the landing module or
  running the step): `201 passed, 1 skipped in 309.90s (0:05:09)`.
- `run_menu.py iterate` before each commit: `261 passed in 77.76s`
  (commit 1), `308 passed, 1 skipped in 136.15s` (commit 2), `164 passed, 1
  skipped in 52.34s` (commit 3), lints alone (commit 4).
- Whole-tree tests (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_dogfood_sync`, `test_resync_pack`): `68
  passed, 1 skipped in 6.94s`; `tests/test_no_code_row_text.py`: `20 passed
  in 2.15s`.

**The measurement.** The comparison over this worktree's 6311 tracked files
(118.2 MiB), at `0aa246e1b`, one fresh process, three passes: 1.36 s first,
1.29 s and 1.40 s warm, `ok=True`, git's checkout run for the 13
CRLF-declared files.
<!-- fig: cmd="python D:/rt1120/measure_comparison.py D:/ai-template-wt-wi1120 3" rev=0aa246e1b -->
The first pass was not a cold disk read (this session had read the files);
none could be forced without administrator rights, so the plan's 38.0 s cold
reading stands unreproduced. Two passes per landing cost about 2.7 s warm
against a run of about 33 minutes.

**Acts owed.**

| Row | Cells written | Act |
|---|---|---|
| LLR-615 (`Drafted`) | `detail`, `rationale` | owed to the next sitting |
| TC-731 (`Drafted`) | `method`, `expected` (`evidence` regenerated) | owed to the next sitting |

D5: WI-1121's ACCEPT judged the earlier text of both rows, so it no longer
covers them. Their status at the merge decides how the next sitting sees
them: if the thirty-third sitting has accepted SR-252 and its act flipped
them by then, they are amendments owed; if not, they are first acceptances
again. The coordinator decides which when merging.

Also owed: the coordinator's review of the branch, and its landing, which
runs the changed step on the staged squash, so the landing tree must be in
its checked-out form (the `*.ps1`, `*.cmd` and `*.bat` files CRLF, the rest
LF). The branch staged what `trunk_step.py --regen` changed
(`PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md`,
`docs/stage`), which the merge regenerates on trunk.

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator, moved out of
WI-1119 at its scope critique (both critics: a code question does not
belong in a row that only answers a sitting's returns). Found at WI-1111's
landing on 2026-12-07.

**The gap.** The landing step binds its record to the staged tree's
identity but runs the landing suite on the working tree. LLR-615 refuses a
worktree holding unstaged tracked changes before the run, and the step reads
those changes with git's own comparison of working tree and index. That
comparison applies the repository's line-ending normalization first
(`.gitattributes`: `* text=auto eol=lf`), so a working copy that differs
from its staged blob only by line endings reads as unchanged. The suite then
runs on bytes that are not the staged tree's, and the record claims the
staged tree. WI-1111's first landing met it the other way round: a
coordinator edit had written WI-1113's spec with CRLF line endings, the
staged blob was LF, and a test reading the working copy failed
(`test_wi_convert.py`), so the landing was refused for a difference the
record would never show. Had the CRLF copy made a test pass that the LF
blob fails, the record would have claimed a green run for a tree no suite
ran on.

**Also here, from the same landing:** the readability step reported eight
new boolean-literal call sites in the landing module (`kitlib/landing.py`)
that WI-1111 added. They are in the module this row changes.

## Trust

PROCESS.md §3, "When a guard is owed". The landing record is authority over
a landing (SR-252, LLR-615, LLR-616); what the suite ran on decides whether
that authority is honest.

- **Producer.** The landing step alone writes the landing record, after its
  run, naming the staged tree's identity (LLR-615). This row changes what
  the step checks before and after it runs, not what it writes.
- **Bound** (PROCESS.md §6). Coverage reaches working trees produced by the
  supported workflows and the kit's own routes: a builder's or
  coordinator's edits, a merge, the regeneration step, and whatever the
  landing suite itself writes. It excludes hand-edited git internals (the
  index, the object store, the attributes file edited mid-run) and
  sub-second races with another process writing the tree during the
  comparison.
- **Every input state (fail closed).** One comparison, applied twice: before
  the suite runs, and again after it ends (the check that today refuses a
  suite that moved the tree or left unstaged tracked edits).
  - A tracked file whose working copy's bytes differ from the bytes its
    staged blob checks out to, by content or by line endings alone:
    refused before the run, naming the file, as an unstaged tracked change
    is today. After the run, the same difference (a suite that rewrote a
    tracked file, line endings alone included) refuses with no record
    written. The plan states how the step tells "differs" (for example,
    comparing each tracked path's working bytes, read without filters,
    against what the index's blob checks out to under the repository's
    attributes; or running the suite on an export of the staged tree) and
    argues its cost against a landing run of about 33 minutes.
  - A file git cannot read or compare, before or after the run: refused,
    naming it (never read as unchanged).
  - A file the attributes mark binary or with no line-ending conversion:
    compared byte for byte.
  - An untracked file: not refused by this check, unchanged from today (the
    record names the staged tree, which holds no untracked file; an
    untracked file a test reads is the suite's own fixture state, outside
    this row).
- **Consumers.** The comparison is made by the landing step,
  `project-trajectory/scripts/landing_checks.py`, in its pre-run check and
  its post-run check. The landing record's readers are unchanged and keep
  their existing rulings: the shared reader in
  `project-trajectory/scripts/kitlib/landing.py`, used by the landing
  step's verification mode, by the merge slot in
  `project-trajectory/scripts/integrate.py` (which runs the landing step
  and then verifies its record, LLR-616, so it inherits the comparison
  with no change of its own), and by the commit hook's advisory report
  (`project-trajectory/hooks/pre-commit`, through the landing step's hook
  mode, LLR-618).

## Scope answers

- **S1.** Two deliverables, kept together by decision: (1) the landing
  step's suite runs on the bytes the record names, or the step refuses,
  before and after the run; (2) the eight boolean-literal call sites in the
  landing module, a readability fix in the module (1) changes, made and
  reviewed with it. Both stay in this row; neither is moved out during the
  build.
- **S2.** The landing step's refusal widens (more working trees refused);
  nothing that was refused passes. No new authority.
- **S3.** Coverage is the input states of `## Trust`, within its bound. A
  line-ending-only difference and a content difference (each before the
  run, and each left by the suite after it), a binary file, an unreadable
  file, an untracked file (not refused), and a clean tree each get a test
  that fails on a one-line breakage.
- **S4.** `planmode = "single"`: the method of comparison is a design
  choice with a cost, and the adopter's view (a Windows checkout with
  `core.autocrlf = true`) needs stating.
- **S5.** No new component or interface. LLR-615 is amended (its
  unstaged-change refusal states what "differs" means) with TC-731; a new
  row, if the plan argues one, from LLR 624 to 626 and TC 744 to 746. A
  RESYNC entry if the shipped step's refusal changes what an adopter sees.
- **S6.** Needs WI-1119: LLR-615 waits on SR-252, which WI-1119 answers,
  and amending LLR-615 before its first acceptance would void the
  thirty-first sitting's ACCEPT of it.

## Done-when

- [x] The landing step refuses, naming the file, a tracked file whose
      working bytes differ from its staged blob's checked-out form, line
      endings included: before its run, and after it with no record
      written; a clean tree runs as before, and an untracked file is not
      refused.
- [x] Every input state of `## Trust` has a test that fails on a one-line
      breakage, quoted.
- [x] The eight boolean-literal call sites in the landing module are
      keyword arguments or named constants, and the readability step reports
      none new.
- [x] LLR-615 and TC-731 amended (text only, under the three row rules)
      and listed in the Deliverable as owed to a sitting; a RESYNC entry if
      the shipped refusal changed.
- [x] `trace.py --strict` and `check_trajectory.py --strict` pass.
