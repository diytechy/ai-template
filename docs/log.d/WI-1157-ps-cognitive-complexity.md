## 2026-12-12 — WI-1157: the complexity census measures PowerShell by Sonar's rules

Built on `maint/wi-1157`, cut from `1a8763869`, which holds WI-1153's
PowerShell reader. One builder wrote the single plan
(`docs/plans/WI-1157/plan.md`, `5f63b3fae`) and the build (`382562aa2`). The
spec's Deliverable holds the full record. A build review is owed before the
merge.

- **The operator's ruling.** On 2026-12-12 Peter asked, "Why would it fail
  if no ps files are found? Why not just skip as not applicable?" So
  PowerShell that cannot be read is a notice in every mode, never a failure.
  - A gating run compares only the rows it measured.
  - A re-stamp carries the unread files' stamped rows over unchanged.

  This replaces the spec's "a finding" and "refused" lines and that part of
  the 2026-12-11 critique disposition. The spec's Trust section, the effort
  doc and the `pwsh` ledger row record it.
- **The metrics.** `ps_helper.ps1` computes each function's cognitive score,
  SLOC and whether it is top-level, in the pass that parses it, so no second
  `pwsh` process runs. The finder and the census share
  `ps_reader.read_results` and `not_read`, and one cache.
- **The census.** It reads `.ps1` and `.psm1` files under the kit's scripts
  and `tests/`, one row per top-level function. No PowerShell function here
  is over 15 (the highest scores 10), so `docs/complexity-baseline` is
  unchanged.
- **Decisions.** D-001: a `switch` takes the nesting increment, as Sonar
  and the Python census's `match` do. D-002: the surface is the Python
  census's own, so `scripts/dev-setup.ps1` is outside it.
- **Rows.** New and Drafted: LLR-646, LLR-647, TC-768, TC-769 and TC-770.
  IF-188 (Drafted) is amended. LLR-206 (Accepted) is amended text-only and is
  owed to a sitting.
- **Checks.**
  - Each scoring rule and each not-read mode went red under a one-line
    breakage (13 in all), then was restored.
  - The named modules: `391 passed, 1 skipped`.
  - `trace.py --strict` and `check_trajectory.py --strict` are clean.
  - The step in enforce mode passes with `pwsh` present, and with it hidden
    (five notices, then OK).
  - `iterate` failed only on its known environmental reds.
  - CI's `gate` job runs this step at `DevStg-Impl`, on a runner that ships
    `pwsh`.
- **The effort doc is archived.** WI-1157 was the last open row citing
  it, so it is now `docs/archive/specs/modularity-port.2026-12-12.md`.
- **Outside the row.** `312f60920` joins one string in `test_prompts.py`.
  The base failed the hook's format step under ruff 0.15, which refused every
  commit.
- **Review, round 1.** An Opus-only build review
  (`docs/reviews/2026-12-12-wi-1157-review/001-REVIEW.md`) asked for
  changes: 9 findings, 1 MAJOR. Eight were fixed, each test-first, and the
  ninth (D-001's edit before review) needs no action if the operator
  confirms D-001. The census now takes a PowerShell file's line count from
  the helper, so a UTF-16 or ANSI file no longer crashes it. The helper
  charges a labelled jump and direct recursion as the Python census and
  Sonar do. Six more nesting and row rules are pinned. The cache is written
  atomically and ignores a file another user owns. Notices go to stderr. The
  spec's Deliverable holds the record; a cross-family pass is still owed.

Deferred open items: none — the work item raised no open decision; LLR-206's text amendment waits for a sitting.
