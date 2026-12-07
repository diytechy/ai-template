## 2026-12-06 — WI-1112: the trajectory check keeps each loop commit's judgement under the git directory, and scans the architecture once per run

Built on `maint/wi-1112` (base `c60df3760`, trunk `1148d0316` plus the plan)
from the single plan (`../plans/WI-1112/plan.md`, by the Antigravity CLI
planner) and the coordinator's answers D1 to D6 at its end. The spec's
Deliverable (`../archive/work/complete/WI-1112-trajectory-history-cache.md`)
holds the paired measurement table, the eighteen breakage runs and every
test line.

Deferred open items: none — the cache's home was the operator's ruling (S3),
and D1 to D6 were the coordinator's; nothing here waits on the operator.

- **The kept judgements.** A loop commit's held-status judgement (its own
  dial and its held lines) moved into the held-status module and is kept in
  one untracked file, `<git-common-dir>/kit-held-status-cache.json`, shared
  by linked worktrees, under its commit, first parent and a digest of the
  judgement's whole import closure (19 kit modules, a test guarding the list),
  the kit version stamp and the layout. Every state of the file reads as a
  fresh judgement; a judgement that met a failed git read is never kept
  (`kitlib/git.py` gained a failed-read log for it).
- **One inventory per run.** The check's `main` runs inside a scope that
  shares the architecture inventory: three scans became one.
- **Identity.** `check_trajectory.py --root . --strict`: stdout, stderr and
  exit code byte-identical across the base code, the base scripts on the
  built tree, and the built code cold and warm (twelve runs).
- **Timing** (this box, desktop load noted per run in the Deliverable):
  strict about 81 to 99 s before, cold about the same, warm about 25 s; the
  hook's `trajectory` step 81 to 96 s before, 25.4 s on this branch's second
  commit.
  <!-- fig: cmd="python D:/rt1112/time_run.py --save ... check_trajectory.py --root . --strict (and check.py --run-step trajectory)" rev="9132fca29" -->
- **Rows.** LLR-249 (`detail`) and TC-243 (`method`, `expected`) amended in
  text; both owed a re-acceptance at the next automated sitting. No id used.
- **Ratchets.** `check_trajectory.py` re-stamped DOWN 1658 -> 1656 (the dial
  read moved to the held-status module); complexity unchanged; RESYNC entry
  anchored at `1148d0316`.
- **Tests.** Every importer of a changed module plus the whole-tree checks,
  74 modules: `2645 passed, 2 skipped, 14 warnings in 2972.20s (0:49:32)`.
  Smoke: exit 0; `4147 passed, 3 skipped, 14 warnings in 118.06s (0:01:58)`, `smoke budget: CPU 600.2 s vs 540 s cpu-seconds; wall 118.8 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` (warn mode, the box loaded; the strict lint in it: `check_trajectory: clean (1112 work item(s), 988 done (89%), 37 cancelled, graph acyclic).`).
- **Review round 1: Neon low APPROVE; Sol one MINOR (replacement refs),
  fixed in `3e6b8ef9f`.** While object replacements could apply (a
  replacement ref, unless replacements are disabled for the run, or a grafts
  file), no kept answer is read or written; red first `3 failed, 1 passed`,
  its one-line breakage `3 failed, 1 passed`, then `723 passed, 1 skipped in
  1464.43s (0:24:24)`; LLR-249 and TC-243 gained the clause.
- **Review round 2** (narrow, over `1e870107f..444daff06`): Sol and Neon
  low APPROVE, no findings.
- **Deviations from the plan:** the digest list is the judgement's import
  closure (19 files, not the plan's 11); a fifth shipped module
  (`kitlib/git.py`) carries D3(b)'s failed-read log; the line count fell
  rather than rose; the scope is a decorator on `main`; no in-process pins in
  `tests/test_held_status.py`.
