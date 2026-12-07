# WI-1120 build record

- **Work item:** WI-1120, the landing step refuses a working tree that
  differs from the staged tree it records, line endings included.
- **Branch / base:** `maint/wi-1120`, cut from `refactor_again` at
  `3fd239e26`; the plan committed at `e08dbe144`
  ([plan.md](plan.md), with the coordinator's answers D1 to D6).
- **Builder:** Claude Opus 5.5 (a builder sub-agent of the queue drill).
- **Box:** Windows 11, Git 2.49.0.windows.1, the system git configuration
  carrying `core.autocrlf = true`, Python 3.11 (the worktree's `.venv`).

Every summary line below is quoted from a run on this box at the commit's
staged tree.

## Commit 1: the eight boolean-literal call sites (D4)

**What changed.** `project-trajectory/scripts/kitlib/landing.py`
`verify_record` builds its eight verdicts with the fields named
(`Verdict(ok=False, refusal=...)` seven times, `Verdict(ok=True,
record=data)` once). No behaviour changed. `RESYNC_PACK.md` gains the
branch's entry, anchored `[since 3fd239e26]` (rewritten in commit 2 to
cover the comparison).

**Checks.**

- The flag axis before (on `3fd239e26`), `flag_axis.py --root .`:
  `flag_axis: project-trajectory/scripts/kitlib/landing.py - 0 flag
  function(s); 8 boolean-literal call site(s): line 288 Verdict, line 290
  Verdict, line 298 Verdict, line 305 Verdict, line 311 Verdict, line 315
  Verdict, line 322 Verdict, line 329 Verdict` and `flag_axis: WARN -
  project-trajectory/scripts/kitlib/landing.py above its stamped reading:
  boolean-literal call sites 0 -> 8 (+8)`. After: no line names the module.
- The readability step as `[step:readability]` declares it
  (`check_readability.py --root .`, the index against HEAD, changes
  staged): `readability: OK - no worsening (index against HEAD)`.
- `run_menu.py iterate`: `iterate: ok 78.3s tests | 261 passed in 77.76s
  (0:01:17)`; `check_resync: OK, 1 shipped path(s) changed; entry anchored
  at 3fd239e265459f28be5e8817ba05689ddc342261`; `check_docs: OK - 3909
  doc(s), 3931 intra-repo link(s), 0 broken.`; trace and check_trajectory
  strict ok. Its focus held `tests/test_landing_checks.py` and
  `tests/test_integrate_station.py` (the two modules importing the landing
  module) and `tests/test_resync_pack.py`.
- Whole-tree tests (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_dogfood_sync`, `test_resync_pack`):
  `68 passed, 1 skipped in 5.74s` (the skip is
  `test_dogfood_sync.py:192: got empty parameter set`, as on the base).
- `trace.py --root . --strict`: `Traceability: SN=31 SR=142 LLR=395 TC=475
  orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  `check_trajectory: clean (1119 work item(s), 995 done (89%), 37
  cancelled, graph acyclic).`

## Commit 2: the comparison, before and after the run (D1, D2, D3, D6)

**What changed.**

- `project-trajectory/scripts/kitlib/landing.py` gains the comparison
  (D2: the landing module, beside the staged-tree reader; 690 raw lines
  after, well under the size ratchet's threshold, and every function at or
  under complexity 10). `worktree_diff(root)` answers a `TreeDiff`
  (`differing`, `unreadable`, `error`, `ok`):
  1. `git ls-files -z --stage` lists the index; each stage-0 regular file
     (`100644`, `100755`) is read without filters, in 64 KiB chunks, and
     hashed as a git blob (SHA-1 or SHA-256 by the id's length). Absent:
     differing. Any other read failure: unreadable. Links, submodules and
     unmerged paths are left to git's own comparison (no line-ending
     conversion touches them).
  2. `git diff --name-only` (the old check) is unioned in, so nothing the
     step refused before passes now (S2).
  3. A file whose hash differs from its staged blob, and a file whose hash
     matches but whose checkout might convert (`might_convert`, over `git
     check-attr` and `git config`), is checked out by git into a scratch
     directory, `git checkout-index --force --prefix=<tmp>/ -z --stdin`, in
     one call (each path alone when that call fails, since git stops at the
     first file it cannot write), and compared byte for byte. A file git
     cannot write cannot be compared: unreadable.
- `project-trajectory/scripts/landing_checks.py`: `_dirt` (`git diff
  --name-only`) is gone. `_preflight` refuses on `not drift.ok` before the
  staged tree is read or the record cleared; `_green` refuses, with no
  record, when the staged tree moved or `not drift.ok`. The wording (D3):
  `the worktree is not the staged tree (tracked files whose bytes differ from
  the staged tree's, line endings included (a, b); tracked files git cannot
  read or compare (c); git cannot compare the worktree with the staged tree
  (why)): stage the landing tree, or restore each file's checked-out form,
  first`, and after the run inside `the suite moved the tree it ran on
  (staged X -> Y; ...): no landing record`. Past ten names a list ends `and N
  more, M in all`.
- `tests/test_landing_checks.py`: the fixture pins `core.autocrlf` off in its
  own repository (`conftest.pin_autocrlf`), the new suite modes, and the new
  tests below; the two old assertions on the pre-run wording now read the new
  one.
- `RESYNC_PACK.md`: the branch's entry rewritten for the comparison (same
  heading anchor, `[since 3fd239e26]`).
- `docs/test/test-cases.toml`: TC-731's `evidence` cell regenerated
  (`trace.py --root . --regen-evidence`: `trace: evidence regenerated for
  TC-731`), and `trunk_step.py --root . --regen` staged what it changed
  (`PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md`,
  `docs/stage`).

**Where the build departs from the plan, and why** (each checked against
git 2.49.0 on this box, `D:/rt1120/build_probe1.py` to `build_probe3.py`):

1. *The decision reads the old `crlf` attribute.* Git consults `crlf` when
   `text` is unspecified (`crlf` set is text, `crlf=input` LF); the plan's
   predicate ignored it and would have answered "no conversion" for `crlf`
   under `core.eol = crlf`, where git converts (the D1 case `legacy-crlf`).
   Any value of `filter`, `ident`, `working-tree-encoding` or `crlf` other
   than unspecified or unset answers "might".
2. *The settings are read as git reads them.* The plan parsed `git config
   --list -z` and compared `core.autocrlf` with `"true"`, so `yes`, `on`, `1`
   or a valueless key (all true to git) would have answered "no conversion"
   for text with no `eol`. The build asks `git config
   --type=bool-or-str --default=false --get core.autocrlf` (probe: `yes`,
   `1` and a valueless key read `true`; `""`, `0`, `off` read `false`) and
   `git config --default= --get core.eol`; a setting git cannot answer reads
   "might".
3. *Links, submodules and unmerged paths go to git's own comparison,* not
   through the checkout (the plan checked links out). No line-ending
   conversion applies to a link's target, and `git diff` compares it
   exactly; `write-tree` refuses an unmerged index before any run.
4. *A file git cannot check out is named by retrying each path alone,* not
   by quoting git's stderr: the probe shows git's checkout stops at the first
   failure (`fatal: a.txt: smudge filter flaky failed`, exit 128, the later
   file unwritten), so without the retry every later file would be named too.
5. *Item 14's red claim does not hold at the step.* A staged blob missing
   from the object store is refused by today's step already: `git
   write-tree` checks every object, so `staged_tree` fails ("git cannot
   write the staged tree"). The build drives "git cannot compare" with a real
   in-bound state instead: a required smudge filter that fails (`test ! -f
   blocked && cat`), which `git diff` never runs on a stat-clean file, and
   which is red on the old code before and after the run.
6. *Item 10's red claim does not hold either.* Rewriting the legacy CRLF
   blob's file to LF is reported by `git diff` already (git does not
   normalize a working file against a CRLF blob); the test pins it, and the
   clean legacy file passing is the case Method A would have got wrong.
7. *The fixture pins `core.autocrlf` off.* The plan's helper defaulted to
   `autocrlf="true"`. Without the pin, this box's system `core.autocrlf =
   true` checks text out CRLF, so every LF file the old fixture writes is
   (correctly) refused; removing the one pin line gives `landing: REFUSED -
   the worktree is not the staged tree (tracked files whose bytes differ from
   the staged tree's, line endings included (.gitignore, docs/process.toml,
   docs/stack.ini, notes.txt, suite.py, tests/canary.txt, tests/test_a.py,
   tests/test_b.py, tests/test_c.py)): ...`. That is the adopter view S4
   asks for (a Windows checkout with `core.autocrlf = true` and no
   attributes), and it is in the RESYNC entry.
8. *A sparse checkout fails closed.* Not in the plan: a skip-worktree entry
   that is absent reads differing, and one present but not the blob's bytes
   cannot be checked out (git refuses a skip-worktree path), so it reads
   unreadable (`build_probe3.py`: `TreeDiff(differing=('a.txt',),
   unreadable=('b.txt',), error='')`, where `git diff` printed nothing).
   Outside the Trust bound (not a kit workflow), and a widening only.
9. Names: the plan's `WorktreeDiff` / `worktree_staged_diff` are
   `TreeDiff` / `worktree_diff`; its symlink test (item 11) is dropped with
   point 3, and its submodule test (item 12) is kept as the case only git's
   own comparison reports.

**Red first** (the new tests against the unchanged landing code,
`pytest tests/test_landing_checks.py`): `41 failed, 41 passed, 1 skipped in
85.51s (0:01:25)`. The twelve that fail on behaviour, each `AssertionError:
assert 0 == 1` (the step passed, ran its suite and wrote a record) after the
test had asserted that `git diff --name-only` prints nothing:

- `test_a_line_ending_only_difference_refuses_before_the_run`, all eight:
  `[crlf-where-lf-true]`, `[crlf-where-lf-false]`, `[lf-where-crlf-true]`,
  `[lf-where-crlf-false]`, `[mixed-where-lf-true]`, `[mixed-where-lf-false]`,
  `[mixed-where-crlf-true]`, `[mixed-where-crlf-false]`;
- `test_a_suite_leaving_a_line_ending_only_edit_refuses_and_writes_no_record`
  `[crlf-where-lf]` and `[lf-where-crlf]`;
- `test_a_tracked_file_git_cannot_compare_refuses_before_the_run` and
  `test_a_suite_leaving_a_file_git_cannot_compare_refuses_and_writes_no_record`.

The others failed on the new wording (the old step refused them too: a
content edit, the binary and unconverted files, the legacy blob, the long
list, the directory left by a suite) or on a name the old module lacks
(`AttributeError: module 'kitlib.landing' has no attribute
'checkout_settings'`, the D1 cases, and the read seam `_blob_id`).

**After** (the code in place): `tests/test_landing_checks.py`: `86 passed, 1
skipped in 84.29s (0:01:24)`, the skip `a mode bit cannot deny a read on
Windows: nothing to bite` (D6).

**Breakage proofs** (`D:/rt1120/breakage.py`: each a byte-exact one-line
replace, the named tests run, the file restored, and `git diff --quiet`
holding, the working tree equal to the staged index, after each):

| Guard | File | One line becomes | Tests run | Result |
|---|---|---|---|---|
| raw bytes against the staged blob | landing.py | `return "equal"` | line-ending `[crlf-where-lf-true]`, `[mixed-where-lf-false]`; after-run `[crlf-where-lf]` | `3 failed in 10.92s` |
| an `eol` other than `lf` might convert | landing.py | `return False` | `[lf-where-crlf-true]`; after-run `[lf-where-crlf]`; D1 `[eol-crlf]`, `[text-eol-crlf]`, `[unnamed-text-value]` | `5 failed in 8.55s` |
| sizes differ: not the same | landing.py | `return True` | `[lf-where-crlf-false]`, `[crlf-where-lf-true]` | `2 failed in 7.99s` |
| the chunks compared | landing.py | `if chunk == right.read(_CHUNK):` | clean checkout `[true]`, `[false]` | `2 failed in 5.86s` |
| the after-run comparison | landing_checks.py | `if after != before:` | after-run eol x2, moved-tree `[dirty]`, unreadable after `[denied]`, `[directory]`, git cannot compare after | `6 failed in 20.38s` |
| the before-run comparison | landing_checks.py | `if False:` | content edit, `[crlf-where-lf-false]`, binary, unconverted, legacy, unreadable, git cannot compare, submodule, `[ls-files]` | `9 failed in 30.64s` |
| a file that cannot be read | landing.py | `return "equal"` | unreadable before; after `[denied]`, `[directory]` | `3 failed in 9.32s` |
| each path alone after a failed checkout | landing.py | `if False:` | git cannot compare before | `1 failed in 3.06s` |
| a file git did not write | landing.py | `pass` | git cannot compare before, after | `2 failed in 7.85s` |
| an absent file differs | landing.py | `return "unreadable"` | content edit (with a deleted file) | `1 failed in 2.46s` |
| git's own comparison unioned in | landing.py | `differing \|= set()` | submodule | `1 failed in 5.53s` |
| a submodule is not read as a file | landing.py | `if stage != "0":` | submodule (its clean half) | `1 failed in 3.03s` |
| the index cannot be listed | landing.py | `return TreeDiff()` | git step fails `[ls-files]` | `1 failed in 2.93s` |
| git's own comparison fails | landing.py | `return _tree_diff(differing, unreadable, "")` | `[diff]` | `1 failed in 2.87s` |
| the attributes cannot be read | landing.py | `return [], None` | `[check-attr]` | `1 failed in 3.09s` |
| the name list cut | landing_checks.py | `if False:` | long list | `1 failed in 2.80s` |
| untracked files never read | landing.py | `reported = kgit.git_paths(root, ["ls-files", "--others"])` | untracked | `1 failed in 3.01s` |
| D1: filter, ident, re-encoding, `crlf` | landing.py | `return False` | D1 `[filter]`, `[ident]`, `[re-encoding]`, `[legacy-crlf]` | `4 failed in 2.03s` |
| D1: not text | landing.py | `return True` | `[binary]`, `[not-text]` | `2 failed in 1.51s` |
| D1: `eol=lf` | landing.py | `return True` | `[auto-eol-lf]`, `[text-eol-lf]`, `[eol-lf]` | `3 failed in 1.58s` |
| D1: `core.autocrlf = input` | landing.py | `return True` | `[input-alone]`, `[input-text]` | `2 failed in 1.50s` |
| D1: `core.autocrlf` true or unknown | landing.py | `return False` | `[autocrlf-alone]`, `[autocrlf-auto]` | `2 failed in 1.19s` |
| D1: no text attribute, `core.autocrlf = false` | landing.py | `return True` | `[no-conversion]` | `1 failed in 0.85s` |
| D1: `core.eol` names lf or crlf | landing.py | `return core_eol != "crlf"` | `[text-core-eol-crlf]`, `[auto-core-eol-lf]` | `2 failed in 1.33s` |
| D1: `core.eol` unread | landing.py | `return False` | `[core-eol-unread]` | `1 failed in 0.78s` |
| D1: `core.eol` native | landing.py | `return os.name != "nt"` | `[text-core-eol-native]` | `1 failed in 0.93s` |

Every row: `restored=True worktree==index=True`. The binary, unconverted and
legacy cases are guarded twice (the raw comparison and git's own both see a
byte change git does not normalize), so their one-line breakage is the
refusal itself, the before-run row.

**The Trust input states and their tests** (`tests/test_landing_checks.py`;
"D1" is `test_the_conversion_decision_agrees_with_git_s_own_checkout`):

| `## Trust` input state | Test(s) |
|---|---|
| Line endings alone differ, before the run (CRLF where LF is declared, LF where CRLF is declared, mixed under each; `core.autocrlf` true and false) | `test_a_line_ending_only_difference_refuses_before_the_run` (8 cases) |
| Line endings alone differ, after the run (a suite rewrote a tracked file's line endings), no record | `test_a_suite_leaving_a_line_ending_only_edit_refuses_and_writes_no_record` (2) |
| Content differs, before the run | `test_tracked_changes_the_index_does_not_hold_refuse_before_the_run` (an edit and a deleted file) |
| Content differs, after the run, no record | `test_a_suite_that_moves_the_tree_refuses_and_writes_no_record[dirty]` (and `[stage]`, the staged tree moved) |
| A file that cannot be read, before the run | `test_a_tracked_file_that_cannot_be_read_refuses_before_the_run` (the read denied); `test_a_tracked_file_the_box_denies_reading_refuses_before_the_run` (mode bits; skipped on Windows and as root, D6) |
| A file that cannot be read, after the run, no record | `test_a_suite_leaving_a_tracked_file_unreadable_refuses_and_writes_no_record` (`[denied]`, `[directory]`) |
| A file git cannot compare, before and after the run | `test_a_tracked_file_git_cannot_compare_refuses_before_the_run`; `test_a_suite_leaving_a_file_git_cannot_compare_refuses_and_writes_no_record`; a git step failing outright: `test_a_comparison_git_cannot_make_refuses_before_the_run` (3) |
| A file marked binary, or with no line-ending conversion: byte for byte | `test_a_file_git_never_converts_is_compared_byte_for_byte` (`[binary]`, `[unconverted]`: clean holding CRLF passes, line endings alone changed refuses); `test_a_legacy_crlf_blob_is_held_to_what_git_checks_out` |
| An untracked file, before and after the run: not refused | `test_an_untracked_file_is_not_refused_before_or_after_the_run` |
| A clean tree runs as before | `test_a_clean_checkout_under_declared_line_endings_runs_and_records` (`[true]`, `[false]`), and every pre-existing green-run test |
| (S2) every change git's own comparison reports still refuses | `test_a_change_only_git_s_own_comparison_reports_still_refuses_before_the_run` (a submodule) |
| (D3) a long list cut to a count with its total | `test_a_long_list_of_differing_files_is_cut_to_a_count_with_its_total` |
| (D1) each branch of the conversion decision against git's own checkout | D1 (21 cases: each "no conversion" branch with an LF, a CRLF and a mixed blob checked out byte for byte; each "might" branch with a blob git converts) |

**Checks.**

- `run_menu.py iterate`: `iterate: ok 137.0s tests | 308 passed, 1 skipped
  in 136.15s (0:02:16)`, its focus holding `tests/test_landing_checks.py`,
  `tests/test_integrate_station.py` and `tests/test_resync_pack.py`;
  `check_resync: OK, 2 shipped path(s) changed; entry anchored at
  3fd239e265459f28be5e8817ba05689ddc342261`; `check_docs: OK - 3910 doc(s),
  3932 intra-repo link(s), 0 broken.`; both strict lints ok.
- `tests/test_integrate_station.py` on its own (the merge slot runs the
  landing step): `54 passed in 224.05s (0:03:44)`.
- Whole-tree tests: `68 passed, 1 skipped in 8.39s`.
- `trace.py --root . --strict`: `Traceability: SN=31 SR=142 LLR=395 TC=475
  orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  `check_trajectory: clean (1119 work item(s), 995 done (89%), 37
  cancelled, graph acyclic).` (before the evidence regeneration it reported
  `check_trajectory: ERROR - TC-731: tag without evidence: ...`).
- Readability (`check_readability.py --root .`, staged): `readability: OK -
  no worsening (index against HEAD)`; `flag_axis.py --root .` prints no line
  for either landing module.
- The smoke tier's membership (`check_smoke_budget.count_smoke_tier()`):
  4274, under `[smoke-budget] max-tests = 4315`.
- `git ls-files --eol` on every changed file: `i/lf w/lf`.

## Commit 3: LLR-615 and TC-731 amended, text only (D5)

**What changed.**

- `docs/requirements/low-level-requirements.toml`, LLR-615: `detail` and
  `rationale` only. The pre-run clause ("refuses a working tree holding
  tracked changes its index does not") now says what "not the staged tree"
  means: a tracked file whose working bytes differ, by content or by line
  endings alone, from the bytes the checkout writes for its staged entry
  under the declared attributes and checkout settings (binary and
  unconverted files byte for byte); any other tracked change git's own
  comparison reports; a file that cannot be read or checked out; a
  comparison git cannot make at all; files named, a long list cut to its
  first names and a count with the total; an untracked file not refused.
  The post-run clause makes the same comparison and refuses without a
  record, naming as before. The rationale gains the line-ending reason and
  keeps both of its earlier sentences.
- `docs/test/test-cases.toml`, TC-731: `method` and `expected` only, every
  earlier clause kept, the new cases added as the tests drive them; its
  `evidence` cell regenerated.
- No `status`, `title`, link or id changed; both rows stay `Drafted`;
  nothing under `docs/archive/last_accepted/`; SR-252 untouched (D5); no id
  minted.
- `tests/test_landing_checks.py`: two tests grow the after-run case their
  rows' post-run clause states (rule 2): the submodule test gains a suite
  that moves the submodule (`move-sub`), and the failing-step test runs
  each step failing before the run and only after it. Both are renamed for
  it: `test_a_change_only_git_s_own_comparison_reports_refuses_before_and_after_the_run`
  and `test_a_comparison_git_cannot_make_refuses_before_and_after_the_run`
  (the commit 2 tables above use their earlier names).
- `trunk_step.py --root . --regen` staged its changes (`PROJECT_STATE.html`,
  `docs/open-items.html`, `docs/ratify/CURRENT.md`, `docs/stage`).

**The three row rules, applied.**

1. *No code names.* Neither row names a file, module, function, symbol,
   flag or test; "the version-control checkout", "the index", "a required
   filter", "a submodule" are vocabulary. The inherited "the gate's stage
   argument" describes the argument without naming the flag, as accepted.
   The repository's own checks over the amended text
   (`D:/rt1120/check_rows_build.py`, `trace_text` and `absolute_terms`):
   `no-code LLR-615: []`, no-code tokens `[]` for every cell of both rows,
   `provenance: []`, `form (read as Accepted): []`, `EARS advisories: []`,
   `absolute-term advisories: []`; `tests/test_no_code_row_text.py`: `20
   passed in 2.15s`.
2. *Every clause tested.* LLR-615's new clauses, each to the test that
   drives it: bytes differing by content (the content test, an edit and a
   deleted file; after the run, `[dirty]`); by line endings alone (the
   eight before-run cases, the two after-run cases); under the declared
   attributes and checkout settings (those, the clean checkouts under both
   `core.autocrlf` values, and D1); binary and unconverted byte for byte
   (`test_a_file_git_never_converts_is_compared_byte_for_byte`); any other
   change git reports (the submodule, before and after); cannot be read
   (denied before and after; a directory after); cannot be checked out (the
   required filter, before and after); a comparison git cannot make (each
   step, before and after); naming the files and the long list's cut (every
   refusal asserts the names; the twelve-file test); untracked not refused
   (before and after). The two after-run cases added in this commit close
   the only gaps (a git-reported change after the run, a failing step after
   the run). No boundary value is stated in either row (the cut's ten lives
   in the code and its test, not in the text). TC-731's method and expected
   name only the cases its evidence drives.
3. *Child within parent.* LLR-615 against SR-252: SR-252 runs the landing
   suite "once on the staged landing tree" and records a pass "against that
   tree's identity", a "moved-tree landing run" leaving no record; holding
   the working tree to the staged tree's checked-out bytes before and after
   the run is what "on the staged landing tree" asks, and refuses only, so
   it neither exceeds nor contradicts the parent. TC-731 against LLR-615 and
   SR-252: every case it states is a clause of LLR-615 (the D1 cases check
   the comparison "under the repository's declared file attributes and
   checkout settings"). Every clause either row stated before is kept: the
   pre-run tracked-change refusal and the post-run "working tree holds
   tracked changes" survive as "any other tracked change git's own
   comparison reports" and "the working tree is not the staged tree", and
   TC-731's earlier cases and outcomes are all still there.

**D5: owed to the next sitting.** LLR-615 and TC-731 go to the next
adjudication sitting either way. WI-1121's ACCEPT judged their earlier text,
so it no longer covers them; if the thirty-third sitting has accepted SR-252
and flipped them before this branch merges, they are amendments owed,
otherwise first acceptances again. The coordinator decides which at the
merge.

**Breakage proofs, again on this commit's staged tree** (the same 26 rows,
the renamed tests and their after-run cases added to the rows that reach
them): every row failed every test it ran and restored, the changed counts
being `post-run ... 10 failed in 26.11s` (the six of commit 2, the
submodule and the three after-run failing steps), `pre-run ... 9 failed in
24.79s`, `ls-files-fails ... 2 failed in 4.98s`, `diff-fails ... 2 failed
in 4.73s`, `check-attr-fails ... 2 failed in 4.86s`, `git-reports ... 1
failed in 4.02s`, `gitlink ... 1 failed in 2.53s`; each `restored=True
worktree==index=True`.

**Checks.**

- `run_menu.py iterate`: `iterate: ok 53.0s tests | 164 passed, 1 skipped
  in 52.34s` (focus `tests/test_landing_checks.py`,
  `tests/test_trace_rules.py`, the canary set); `check_resync: OK, 2 shipped
  path(s) changed; ...`; `check_docs: OK - 3910 doc(s), 3932 intra-repo
  link(s), 0 broken.`; both strict lints ok.
- Whole-tree tests: `68 passed, 1 skipped in 6.94s`.
- `trace.py --root . --strict`: `Traceability: SN=31 SR=142 LLR=395 TC=475
  orphans=0 integrity=0 ...`, no finding naming LLR-615 or TC-731;
  `check_trajectory.py --root . --strict`: `check_trajectory: clean (1119
  work item(s), 995 done (89%), 37 cancelled, graph acyclic).`
- Readability (staged): `readability: OK - no worsening (index against
  HEAD)`.

## Commit 4: the verification before the close-out

The branch so far: `aca9ae736` (commit 1), `bdb6034f1` (commit 2),
`0aa246e1b` (commit 3), each committed with the hooks on.

**The landing step's tests and every module that imports the landing module
or the landing step**, at `0aa246e1b`, the working tree clean:

- `tests/test_landing_checks.py` alone: `90 passed, 1 skipped in 90.94s
  (0:01:30)` (the skip: `a mode bit cannot deny a read on Windows: nothing
  to bite`).
- With `tests/test_integrate_station.py` (imports the landing module; the
  merge slot's refresh runs the landing step in a lane worktree) and
  `tests/test_integrate.py` (its subject, `integrate.py`, imports the
  landing module): `201 passed, 1 skipped in 309.90s (0:05:09)`.

**The measurement** (`D:/rt1120/measure_comparison.py`, a read-only scratch
driver calling `worktree_diff` on this worktree at `0aa246e1b`, three passes
in one fresh process; the working tree clean before and after, `git ls-files
--eol` reading `6293 i/lf w/lf`, `13 i/lf w/crlf` (the `*.ps1`, `*.cmd`,
`*.bat` files, CRLF by declaration) and `5 i/none w/none`):

| Pass | Seconds | Answer | Files git checked out |
|---|---|---|---|
| 1 (first in the process) | 1.36 | `ok=True differing=0 unreadable=0 error=''` | 13 |
| 2 (warm) | 1.29 | same | 13 |
| 3 (warm) | 1.40 | same | 13 |

The three timings, over 6311 tracked files (118.2 MiB), on Windows 11 with
Git 2.49.0.windows.1 and Python 3.11:
<!-- fig: cmd="python D:/rt1120/measure_comparison.py D:/ai-template-wt-wi1120 3" rev=0aa246e1b -->
1.36 s first, 1.29 s and 1.40 s warm.

The condition, stated rather than assumed: this session had read the
worktree's files before (earlier passes and test runs), so the "first" pass
is the first in its process, not a cold read of the disk; a cold read could
not be forced without administrator rights on this box. The plan's own cold
figure (38.0 s, its pass over the same tree) is its measurement, not
reproduced here. The step makes the comparison twice per landing: about 2.7
s warm against a landing run of about 33 minutes (1,980 s), some 0.14%; at
the plan's cold figure, about 2%. On a tree no attribute or setting converts
and whose files match their blobs, git's checkout never runs; this tree
checks out the 13 CRLF-declared files.

**Readability across the branch.** `flag_axis.py --root .` at the tip
prints no line naming either landing module or the landing tests (it named
`kitlib/landing.py` with `0 -> 8 (+8)` on the base); every function in both
modules is at or under complexity 10 (`ruff check --select C901`, max 10:
`All checks passed!`).
