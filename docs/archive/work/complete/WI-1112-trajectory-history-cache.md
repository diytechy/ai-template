+++
id = "WI-1112"
title = "The trajectory check stops re-walking all history on every run, and scans the architecture once (test-tiers B2)"
workstream = "process"
sr_refs = ["SR-210"]
needs = []
specref = ""
buildtier = "medium"
safety_class = "gate"
priority = 10
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1112` (base `c60df3760`: trunk `1148d0316` plus the plan)
from the single plan ([plan](../../../plans/WI-1112/plan.md), by the
Antigravity CLI planner) and the coordinator's answers D1 to D6 at its end.
Commits: `9132fca29` (the code, the tests, the line-count re-stamp, the RESYNC
entry), `56ce69375` (LLR-249 and TC-243, text only), `1e870107f` (the
close) and `3e6b8ef9f` (review round 1).

**What changed, per Done-when item.**

1. *Measured before.* The planner's profile is in the plan (section 0). This
   build re-took the before on the base code, before its first code commit
   (HEAD `c60df3760`, the runs one at a time, each behind a `typeperf` sample
   of `\Processor(_Total)\% Processor Time`, a wait of 60 s when it read over
   25%): strict 95.79 s, 90.41 s, 94.59 s; the hook's `trajectory` step
   95.85 s (`PASS  trajectory       95.6s`); 1,200 processes a strict run.
2. *The per-commit answers are kept.* A loop commit's judgement (the dial its
   own tree declares and the held lines of its moves against its first
   parent) moved into the held-status module (`loop_commit_judgement`,
   `commit_dial`) and is kept by `kept_loop_judgements` in one untracked file,
   `<git-common-dir>/kit-held-status-cache.json`, shared by every linked
   worktree; the key is `<commit>:<first parent>` under a digest of every
   module of the judgement's import closure (`JUDGING_SOURCES`, 19 files), the
   `docs/kit-version` stamp and the layout version; four digests kept, read
   merged before each write, written through a unique temporary file and an
   atomic replace (a refused replace retried twice). The history check lists
   the loop commits with `%P` and words the advisories itself each run. Live:
   the warm run judges none of the 235 loop commits (41 processes, not 1,201);
   in tests a new loop commit is judged once and kept.
3. *The inventory once per run.* `arch_inputs.inventory_scope` (re-exported by
   `trajectory_arch`) shares `arch_inventory` within one block, one scan per
   root and a copy per reader; the check's `main` is decorated with it, so
   each call is one scope and nothing outlives it; outside a scope every call
   scans afresh. Profiled live: `scan_inventory` 3 calls, 9.57 s (base) ->
   1 call, 3.40 s.
4. *Identical output.* Byte for byte, `check_trajectory.py --root . --strict`
   stdout (91 bytes, sha256 `c577f68e9137...`), stderr (75,163 bytes, sha256
   `e78f35378f7c...`) and exit code 0 are the same in all three base runs at
   `c60df3760`, the three base-script runs on the built tree, the three cold
   runs (cache deleted through the path the code computes before each) and
   the three warm runs of the built code; the hook step's stderr is the same
   in all four of its runs (its stdout differs only in the seconds it prints).
   Each `## Trust` state is driven by a test (below), red first.
5. *Measured after* (the table below; the box carried desktop load, noted).
6. *Rows, RESYNC, ratchets.* LLR-249's `detail` and TC-243's `method` and
   `expected` amended (text only, `Accepted` kept, no copy touched); the
   RESYNC entry anchored at `1148d0316` (`check_resync: OK, 5 shipped path(s)
   changed`); `check_trajectory.py` re-stamped DOWN 1658 -> 1656; no
   complexity baseline moved (`check_complexity: OK - 165 row(s) over 15,
   unchanged from baseline.`).

**The paired measurement** (`D:/rt1112/time_run.py`: wall, the job object's
tree CPU, processes; `typeperf` max of the sample it ran after):

| Run | strict 1 | strict 2 | strict 3 | hook step |
|---|---:|---:|---:|---:|
| before, base code at `c60df3760` (16:36-16:49) | 95.79 s / 93.3 CPU (22.2%) | 90.41 / 87.2 (21.4%) | 94.59 / 93.0 (19.8%, after 2 waits; one sample 59.8%) | 95.85 / 93.8 (18.0%, after 3 waits) |
| before, base scripts on the built tree (17:54-18:01) | 81.59 / 80.2 (16.8%) | 81.22 / 80.0 (19.6%) | 81.76 / 79.9 (21.8%) | 80.98 / 79.6 (16.9%), `80.8s` |
| after, cold (18:01-18:06) | 92.62 / 91.8 (21.3%) | 92.90 / 92.3 (15.9%) | 92.68 / 91.6 (18.0%) | 95.91 / 95.0 (18.0%, after 2 waits; one sample 97%), `95.7s` |
| after, warm (18:06-18:16) | 25.38 / 24.9 (19.0%) | 25.01 / 24.5 (22.5%) | 24.91 / 24.5 (15.6%) | 25.70 / 25.4 (29.6%, carried on after 3 waits), `25.5s` |

The two back-to-back series disagree on the cold cost (cold 11 s slower than
the base scripts run minutes before it), so the two were alternated, one at a
time, on the same tree (18:20-18:35, the box loaded: the first pair carried on
after 3 waits at 47.9% and 25.9%): base 99.04 s, cold 88.40 s, base 97.54 s,
cold 85.27 s (CPU 97.9, 86.0, 90.7, 75.9). Read together: a cold run costs what
the base did, within this box's drift (the walk is unchanged: 89.0 s against
89.4 s profiled), less the inventory's two saved scans; the warm run is the
gain, about 25 s against 81 to 99 s, and the hook's `trajectory` step about
25 s against 81 to 96 s (the second commit's hook printed
`PASS  trajectory       25.4s`).

**Red first.** The 26 new cases run on the base code: `26 failed, 2 passed
in 33.30s` (the two passing are older tests the `-k` filter matched). The
inventory case failed on its behaviour (three scans in one run:
`AssertionError: [[...scripts], [...scripts], [...scripts]]`); the cache cases
on the missing engine (`AttributeError: ... has no attribute
'history_cache_path'`). So each guard was also broken by one line on the built
code, the guarding test run, and the file restored byte for byte
(`D:/rt1112/breakages.py`), all 18 red:

- B1 kept answers never read: `1 failed` (`assert ['3e5f3482b02...'] == []`);
- B2 an unreadable file raises: `2 failed` (`PermissionError: [Errno 13]`);
- B3 a corrupt file raises: `2 failed, 3 passed` (`JSONDecodeError`);
- B4 an entry's shape unchecked: `1 failed, 4 passed`;
- B5 another digest's entries read: `1 failed`;
- B6 the first parent ignored: `1 failed`;
- B7a a failed write raises: `2 failed` (`PermissionError: read-only`);
- B7b the temporary file left: `2 failed` (`assert ['.kit-held-s...tmp'] == []`);
- B8 a tainted judgement kept (D3(b)): `1 failed` (the commit's key kept);
- B9 an absent registry side counted a failed read: `1 failed`;
- B10 a judging module left off the digest list (D3(a)): `1 failed`
  (`judging modules not in the digest list: ['kitlib/station.py']`);
- B11 the kit version left out of the digest: `1 failed`;
- B12 the per-worktree git directory used: `1 failed`;
- B13 no read-merge before a write: `1 failed`;
- B14 a refused replace not retried: `1 failed` (`assert (1 == 2)`);
- B15 the run enters no scope: `1 failed` (three scans);
- B16 the readers share one copy: `1 failed`;
- B17 the scope outlives the run: `1 failed`.

The unreachable-commit case is guarded by construction (an answer is looked
up only for a commit the run's own listing names); its red is the base code's.

**The `## Trust` states and their tests** (all in TC-243's module,
`tests/test_loop_provenance.py`, slow tier): absent and warm reuse
(`test_the_judgements_are_kept_reused_and_a_new_loop_commit_is_judged_once`),
unreadable (`test_an_unreadable_file_reads_as_a_fresh_judgement`, a directory
in its place and a refused read), corrupt or partly written
(`test_a_corrupt_or_partly_written_file_reads_as_fresh_and_is_rewritten`, five
cases; `test_a_malformed_entry_is_judged_afresh`, five), another digest or
first parent (`test_an_entry_under_another_digest_or_first_parent_is_never_read`;
the digest moves: `test_the_digest_moves_with_every_judging_source_and_the_kit_version`),
a failed write (`test_a_failed_write_never_fails_the_check_or_moves_its_output`),
an unreachable commit, D3(a)
(`test_the_digest_list_holds_the_judgements_whole_import_closure`), D3(b)
(`test_a_judgement_that_met_a_failed_read_is_reported_and_never_kept`, a real
blob hidden from the object store, then restored;
`test_a_root_commit_and_an_absent_registry_side_are_no_failed_read`), linked
worktrees (`test_linked_worktrees_share_one_file`), D6's concurrency, forced
deterministically (`test_a_write_landing_between_another_writers_read_and_replace_loses_nothing_true`:
the other writer's whole write runs inside the first writer's replace call,
between its read and its replace), and the command line cold and warm
(`test_cold_and_warm_runs_print_byte_identical_output`). The inventory:
`tests/test_trajectory_arch.py::test_the_inventory_is_scanned_once_per_run_and_never_kept_after_it`
and `test_inside_one_scope_each_reader_gets_its_own_copy`.

**Tests run** (the worktree's Python 3.11, `--basetemp` under `D:/rt1112/pt`):

- the new cases, built: `28 passed in 41.25s`;
- the four nearest modules (`test_loop_provenance`, `test_held_status`,
  `test_trajectory_arch`, `test_held_status_git`): `316 passed in 293.08s (0:04:53)`;
- every test module importing a changed module (`held_status`,
  `arch_inputs`, `check_trajectory`, `trajectory_arch`, `kitlib.git`: 69
  modules) plus `test_resync_pack`, `test_check_resync`, `test_import_layers`,
  `test_complexity_ratchet` and `test_dogfood_sync`, 74 modules, `-n 6`:
  `2645 passed, 2 skipped, 14 warnings in 2972.20s (0:49:32)`;
- after the rows: `test_loop_provenance`, `test_held_status`,
  `test_dogfood_sync`: `146 passed, 1 skipped in 113.68s (0:01:53)`;
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=141 LLR=386
  TC=466 orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  `check_trajectory: clean (1112 work item(s), 987 done (89%), 37 cancelled,
  graph acyclic).`; `check_docs.py --root .`: `check_docs: OK - 3882 doc(s),
  3920 intra-repo link(s), 0 broken.`;
- `run_menu.py smoke`, once at the end: exit 0; `4147 passed, 3 skipped, 14 warnings in 118.06s (0:01:58)`, `smoke budget: CPU 600.2 s vs 540 s cpu-seconds; wall 118.8 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` (warn mode, the box loaded; the strict lint in it: `check_trajectory: clean (1112 work item(s), 988 done (89%), 37 cancelled, graph acyclic).`).

**Deviations from the plan, and its claims checked.**

- *The digest list.* The plan's eleven files were the modules its profile saw
  run; the judgement's import closure within the kit (D3(a)'s test) holds
  more. The judgement moved into the held-status module and the cache keeps
  the dial and held lines, not the worded advisory, so the history check and
  the provenance parser (both run afresh every run) leave the digest, and the
  list is the held-status module's whole closure: 19 files, ten of them
  missing from the plan's (`kitlib/__init__.py`, `decisions`, `done_when`,
  `evidence`, `observation`, `registry`, `sitting`, `station`, `verdict`,
  `record_rows.py`).
- *D3(b) needs a fifth shipped module.* The judgement's reads return None
  both for a failure and for an absent path, so a judgement cannot tell from
  its answers whether a read failed. `kitlib/git.py` gained `failed_reads`, a
  context-scoped log of the reads git could not answer (no answer changes);
  a failed read is an answer only when it is the first-parent read of a
  commit with none or a blob read of a path the tree does not list (one
  `ls-tree` asks). The plan's section 2.3 proposed keeping such answers.
- *The line count fell*, 1658 -> 1656 (the plan expected a rise), re-stamped
  down; the scope is entered by decorating `main` (no re-indent, complexity
  unchanged), not a `with` around its body.
- *Tests* are in TC-243's module only, none added to `tests/test_held_status.py`,
  so the smoke tier's membership is unchanged.
- *The plan's figures held*: `arch_inventory` three times a run, 1,198 git
  processes (1,200 a run, 1,201 cold built, 41 warm); its warm estimate,
  20.8 s, measured about 25 s.

**Review round 1: Neon low APPROVE; Sol one MINOR (replacement refs), fixed
in `3e6b8ef9f`.** Sol: a replacement ref changes what a judgement reads
without changing its key, so a warm run could reuse a kept answer and hide a
finding a fresh judgement reports. The coordinator's ruling, built: while
object replacements could apply (a ref under the replace namespace,
`GIT_REPLACE_REF_BASE` or `refs/replace/`, found by one `git for-each-ref
--count=1` a run, unless `GIT_NO_REPLACE_OBJECTS` is set; or a grafts file,
the common directory's `info/grafts` or any `GIT_GRAFT_FILE`), no kept answer
is read or written and every loop commit is judged afresh, as before. The
variables are read from the check's own environment, which every git read of
the judgement inherits. A grafts file turns the file off even under
`GIT_NO_REPLACE_OBJECTS` (the conservative reading). This repository has no
replacement ref and no grafts file, so its runs stay cached.

**Review round 2** (narrow, over `1e870107f..444daff06`): Sol APPROVE,
Neon low APPROVE, no findings.

- Red first, on `1e870107f`: `3 failed, 1 passed in 7.97s` (the replaced
  first-parent tree under the default and a configured namespace:
  `assert ['loop commit... an operator'] == []`; the grafts file:
  `assert [] == ['81ae7bc61f3...']`; the disabled case passes, as it should).
- The one-line breakage (the check replaced by `if False:`, restored byte for
  byte): `R1 replacements never looked for: tests/test_loop_provenance.py -k
  replacements or grafts -> 3 failed, 1 passed in 5.82s`.
- Built: `4 passed, 74 deselected in 9.13s`; the held-status module's
  importers, the four nearest modules and the whole-tree and resync checks
  (17 modules): `723 passed, 1 skipped in 1464.43s (0:24:24)`;
  `trace.py --root . --strict` exit 0; `check_trajectory.py --root . --strict`:
  `check_trajectory: clean (1112 work item(s), 988 done (89%), 37 cancelled,
  graph acyclic).`; `check_resync: OK, 5 shipped path(s) changed; entry
  anchored at 1148d0316...`; the commit's hook `PASS  trajectory       28.1s`.
- LLR-249's `detail` gains "While object replacements could apply to the
  repository, a replacement ref or a grafts file being present, no kept answer
  is read or written and every loop commit is judged afresh; replacements
  disabled for the run leave the kept judgements in use."; TC-243's `method`
  names the three tests. The RESYNC entry says a checkout using replacements
  runs uncached. The acts owed are unchanged: LLR-249 (`detail`) and TC-243
  (`method`, `expected`).

**Acts owed to automated adjudication.** Two `Accepted` rows amended in text,
each owed a re-acceptance: **LLR-249** (`detail`) and **TC-243** (`method`,
`expected`). No row minted, retired or flipped; no id used.

**Left for later.** `arch_seams` keeps a process-wide per-root cache of its own
(`_SCAN_CACHE`, predating this item); this build left it. The commit hook's
readability step reported one advisory flag-axis worsening in
`tests/test_trajectory_arch.py` (report-only).

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator at the
operator's direction ("file it now, it sounds like that might be a very high
priority item, reading whole commit history is substantial"), as the next
work item after WI-1104, ahead of WI-1111. It is B2 of the test-tiers review
(`docs/plans/2026-11-11-test-tiers/HANDOFF.md` §6; README §7), never filed
until now.

**The cost.** The trajectory check (`project-trajectory/scripts/check_trajectory.py`,
CMP-006) runs twice on every commit: as the commit hook's `trajectory` step,
and again in the commit checks (`run_menu.py smoke`, and the iterate checks'
lints, WI-1111). The hook's step read 64.0 to 65.2 s on each of today's five
trunk and branch commits (2026-12-06, the box loaded by a builder), the
longest step of the hook's 29 by more than double. The review's profile of a
159 s `--strict` run (README §7) found:

| Share | What |
|---:|---|
| 56% | the held-status walk: every loop commit in history, about five git calls and two registry parses each |
| 14% | the architecture inventory: the same scan of every module, run several times |
| 10% | the test-tag findings: every test file parsed |

With the walk stubbed and the inventory computed once, the same run took
12.9 s.

**Why the walk can be cached.** LLR-249 (accepted, under SR-210, verified by
TC-243) says the trajectory check visits every non-merge commit the history
reaches, once each, judges each loop commit's status moves "against the dial
in that commit's own policy file", and reports each hit as an advisory that
leaves the exit code unchanged. A commit's answer depends only on that
commit and its first parent, which never change, and on the judging code. So
it can be computed once per commit and per version of the judging code, and
read back after that. The walk still grows with every loop commit; the
cached walk only reads the new ones.

**Why the inventory can be shared.** The architecture inventory
(`arch_inputs.arch_inventory`) is a pure function of the working tree within
one run, and its callers (the component, interface and seam findings, and
others `git grep` finds) each call it again.

**Shipped.** Both are kit scripts in CMP-006; an adopter's checks run the
same code, so the change reaches every adopter through re-sync.

## Scope answers

- **S1.** One deliverable: the trajectory check's run time, by two
  behaviour-preserving changes judged by one before-and-after measurement:
  (a) the held-status walk's per-commit answer is kept and reused; (b) the
  architecture inventory is computed once per run. They land together.
- **S2.** No authority moves. Every finding, advisory and exit code is the
  same before and after, on every input; the held-status advisory stays an
  advisory.
- **S3.** The shipped trajectory check and the modules it calls, in this
  repository and for every adopter. Coverage: identical output on every
  history, cold or warm, with the kept answers present, absent, unreadable,
  corrupt, or written by another version of the judging code (`## Trust`).
  **The operator's ruling (2026-12-06; README §7 named the cache's home
  "the owner's call"):** the per-commit answers are kept in an untracked
  file under the git directory (shared by worktrees), keyed by commit id
  and the judging code's digest ("WI-1112: Can try your recommendation",
  the coordinator having recommended this over moving the advisory to the
  run menu's audit). The advisory stays in the per-commit check.
- **S4.** `planmode = "single"`: the key, the invalidation rule and the
  sharing of the inventory are design; identity of output must be shown
  over the input space.
- **S5.** **The architectural delta:** one new piece of local, untracked
  state (the kept answers) owned by the trajectory check, in CMP-006, read
  and written by it alone; no interface, no tracked file, no new component.
  The inventory change adds no state beyond one run's memory. If
  LLR-249's text no longer states the behaviour (it says the check "visits
  every ... commit ... once each"), the plan writes its amendment, and any
  new design row and case it needs, from the ranges below; TC-243 follows.
- **S6.** Nothing waits on it; WI-1111's iterate checks run this lint, so
  they benefit.

## Trust

The held-status advisory never changes the exit code (LLR-249), so the kept
answers carry no authority over a commit; they must still never hide a
finding.

- **Producer.** Only the trajectory check writes the kept answers, after it
  has judged a commit, keyed by the commit id and the digest of the code
  that judged it.
- **A failed or missing write, and every input state.** Absent, unreadable,
  corrupt or partly written answers, an entry for another digest, or a
  failed write: the check judges that commit afresh, exactly as it does
  today, and reports the same advisories. A write failure never fails the
  check or changes its output. A kept answer is used only for the exact
  commit id and digest that produced it.
- **Consumers.** The trajectory check alone (the hook's step, the commit
  checks, the strict lint run); the plan names each call site by path.
- **Bound.** A hand-edited cache file is outside the promise; the file is
  never tracked and never shipped.

## Ids

Only if the plan proves it needs them: LLR 608 to 610, TC 724 to 726. No SR,
IF or WI id.

## Done-when

- [x] Measured before, on a quiet box: `check_trajectory.py --strict`
      three times and the hook's `trajectory` step once, with a profile of
      one run naming the top costs, quoted in the plan.
- [x] The per-commit answers are kept (S3's ruling): a second run over an
      unchanged history reads every kept answer and judges no commit
      afresh; a new loop commit is judged once and kept.
- [x] The architecture inventory is computed once per trajectory-check run,
      every consumer reading the same result.
- [x] Identical output, shown: the full output of `check_trajectory.py
      --strict` on this repository before and after is byte-identical
      (advisories, findings, exit code), with a cold and a warm cache, and
      each input state of `## Trust` (absent, unreadable, corrupt, another
      digest, a failed write) is driven by a test that fails on the code
      before it or by a one-line breakage.
- [x] Measured after, on the same quiet box: three `--strict` runs and the
      hook step, cold and warm, quoted beside the before figures in the
      Deliverable.
- [x] LLR-249 and TC-243 amended if their text no longer states the
      behaviour (owed to a sitting); a RESYNC entry says what an adopter's
      checkout gains (the untracked cache's location, and that it may be
      deleted at any time). `test_dogfood_sync`, `test_import_layers`,
      `test_module_size_ratchet` (the trajectory check is in the exact
      line-count ratchet), `test_complexity_ratchet` and every module that
      imports a changed module pass.
