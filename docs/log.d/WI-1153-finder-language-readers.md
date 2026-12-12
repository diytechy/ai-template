## 2026-12-12 — WI-1153: the duplicate finder reads PowerShell, the brace languages and shell

Built on `maint/wi-1153`, cut from `claude_online` at `79143a31e` (which holds
WI-1152's finder and WI-1156). The builder wrote the single plan
(`docs/plans/WI-1153/plan.md`, `1ab50de59`) and the build (`6223d16f0`). One
builder. The spec's Deliverable holds the per-item record. Reviewed once,
Opus only (round 1, below); a cross-family pass (agy, Codex) is still owed
before the merge.

- **The readers.** JS/TS (one family), C#, Java, Kotlin, Go, Rust and C/C++
  through one lexer with per-family options. Shell and PowerShell each have
  their own reader. PowerShell goes through `pwsh`: one run per finder run, a
  per-file cache under the system temp folder, and "PowerShell not read" for
  each file when `pwsh` is absent or fails. `.psd1`, `.cmd` and `.bat` are
  read for the rule scan only.
- **The seam.** `Reader.prepare` reads a reader's files in bulk once, and
  `NotRead` makes a notice. The rule scan blanks a file whether or not its
  units were read. The census reads Python only, so it still reads 5/5/45; an
  identical pair between the two new lexers was consolidated into
  `token_units.TextLexer` rather than re-stamped.
- **Redefinition.** A new default mode: a function defined twice in one
  PowerShell or shell file is reported with both lines. It is never
  suppressed.
- **Rows.** LLR-671 to LLR-679 and TC-791 to TC-799, all Drafted. LLR-709 is
  amended text-only. SR-182's LLR fan-out (18) is over the advisory bound;
  splitting it or re-stamping its fan-out is the operator's.
- **Checks.** The new and finder tests: `81 passed, 6 skipped`. The six
  skips are real-`pwsh` cases ("pwsh not installed"). `trace.py --strict` and
  `check_trajectory.py --strict` are clean. Complexity and the census are
  unchanged from baseline. Each Done-when test went red under a one-line
  breakage, 21 in all, then was restored. `iterate` failed only on two
  known environmental tests that fail on the base too,
  `test_check_harness.py::test_minimal_project_passes` and
  `test_resync_pack.py::test_every_anchor_names_a_commit_that_really_exists`,
  and on the `check_resync.py` lint, which measures from the stale local
  `refactor_again`. Measured from the branch base,
  `check_resync.py` passes.
- **Review, round 1.** An Opus-only build review
  (`docs/reviews/2026-12-12-wi-1153-review/001-REVIEW.md`) asked for
  changes: 14 findings, 3 MAJOR. All were handled, each fix test-first; the
  spec's Deliverable gives each one. Redefinition now counts only
  definitions in one block, so a platform shim's `if`/`else` is no finding.
  Java annotations are no longer read as the method, and JSX element text
  is read. Two lexer limits were recorded rather than fixed. The
  cross-family pass (agy, Codex) is still owed.
- **After the merge.** The whole suite on the combined branch found one red
  of this item's: `test_env_gates.py` refused `test_duplicates_shell_ps.py` for
  probing `pwsh` without importing a declared-gate helper. The module now
  imports one, the exemption the guard gives an ungated tool.
- **Owed to a machine with `pwsh`.** The six real-`pwsh` test cases, and with
  them the first run of `ps_helper.ps1`. Here the PowerShell side is proved
  only against the test-only stub `tests/fake_pwsh.py`.

Deferred open items: none — the work item raised no open decision.
