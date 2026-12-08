## 2026-12-07 — WI-1120: the landing step refuses a working tree that differs from the staged tree it records, line endings included

Built on `maint/wi-1120` (cut from `refactor_again` at `3fd239e26`) from the
confirmed single plan ([docs/plans/WI-1120/plan.md](../plans/WI-1120/plan.md),
Method C, the coordinator's answers D1 to D6), with the commit hooks on. The
spec's Deliverable holds the per-item record and the acts owed; the build
record, [docs/plans/WI-1120/record.md](../plans/WI-1120/record.md), holds
the red-first lines, all 26 breakage proofs, the Trust-state-to-test table,
the three row rules applied, the measurement, and each departure from the
plan with its reason.

- **What changed.** The landing step (`landing_checks.py`) compared the
  working tree with the index through `git diff --name-only`, which
  normalizes line endings first, so a working copy differing from its staged
  blob by line endings alone read as unchanged and the suite could run on
  bytes the record does not name. `worktree_diff` (`kitlib/landing.py`)
  hashes each tracked file's raw bytes against its staged blob, has git
  check out into a scratch directory every file that differs or that an
  attribute or setting might convert, compares byte for byte, and unions in
  `git diff`'s own list. The step refuses on it before the run (naming each
  file as differing, or as one git cannot read or compare, or the failed
  comparison; a long list cut with its total) and after the run, with no
  record. Untracked files are never read. `verify_record`'s eight verdicts
  name their fields (the readability step's eight boolean-literal call
  sites).
- **Rows.** LLR-615 (`detail`, `rationale`) and TC-731 (`method`,
  `expected`, `evidence` regenerated) amended, text only, both `Drafted`,
  owed to the next sitting: amendments if the thirty-third sitting has
  flipped them by the merge, first acceptances otherwise (D5); WI-1121's
  ACCEPT judged their earlier text. SR-252 untouched; no id minted.
- **Tests and breakages.** Red first: on the old code the eight
  line-ending-only cases before the run, the two after it, and a file a
  failing required filter keeps git from checking out, before and after,
  each passed (`assert 0 == 1`). 26 one-line breakages, each turning every
  test it names red, the file restored and the working tree equal to the
  index after each; the conversion decision's every branch held against
  git's own checkout (21 cases).
- **RESYNC.** One entry anchored at `3fd239e26`: what a landing now refuses
  (CRLF saved where LF is declared; with `core.autocrlf = true` and no
  attributes, a file rewritten LF; a sparse checkout's absent files) and how
  to clear it.
- **Deviations from spec:** none. From the plan (each checked against git
  2.49, reasons in the build record): the conversion decision also reads the
  old `crlf` attribute and reads `core.autocrlf` as git does; links,
  submodules and unmerged paths stay with git's own comparison; a failed
  checkout is retried path by path to name its file; the plan's missing-blob
  and legacy-rewrite cases were not red at the step (write-tree and git's
  own comparison already refuse them), so a failing required filter drives
  "git cannot compare"; the test fixture pins `core.autocrlf` off.
- **Byte deltas on budgeted files:** none (`RESYNC_PACK.md` is unbudgeted).
- **Tests:** `tests/test_landing_checks.py` `90 passed, 1 skipped in 90.94s
  (0:01:30)`; with `tests/test_integrate_station.py` and
  `tests/test_integrate.py` `201 passed, 1 skipped in 309.90s (0:05:09)`;
  whole-tree tests `68 passed, 1 skipped in 6.94s`; `run_menu.py iterate`
  passed before every commit; `trace.py --strict` and `check_trajectory.py
  --strict` exit 0. The comparison over this worktree's 6311 tracked files:
  1.36 s first in its process, 1.29 s and 1.40 s warm, not a cold read.
<!-- fig: derived="the build record's commit 4 section (docs/plans/WI-1120/record.md) carries each figure's command and revision" -->
- Deferred open items: none — the plan's answers settled every choice this
  row carried; the sparse-checkout refusal and the unreproduced cold timing
  are notes for the coordinator's review, not decisions owed.
