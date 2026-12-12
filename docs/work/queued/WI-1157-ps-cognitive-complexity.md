+++
id = "WI-1157"
title = "check_complexity measures PowerShell functions by SonarSource's cognitive-complexity rules, in the same census and baseline"
workstream = "process"
sr_refs = ["SR-183"]
needs = ["WI-1153"]
specref = "docs/specs/modularity-port.md#wi-1157-cognitive-complexity-for-powershell"
buildtier = "medium"
safety_class = "ordinary"
priority = 1
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-11 at the operator's word. `check_complexity.py`
(SR-183) measures Python only, and adopters with PowerShell get no complexity
census. This row measures PowerShell functions by SonarSource's rules, read
through WI-1153's `pwsh` reader, in the same census and baseline as Python.

A downstream build first used McCabe's cyclomatic count. It charged a
table-driven `switch` once per case, against the skill's own advice to turn a
ladder of cases into a table. The Sonar rules charge a `switch` once, so this
row uses them.

## Trust

- **The file:** the stamped baseline, `docs/complexity-baseline`. It is written
  only by the existing re-stamp mode. A failed write leaves the previous stamp.
  PROCESS.md §3, "When a guard is owed", governs the rest.
- **The consumers:** `check_complexity.py` in its reporting, gating and re-stamp
  modes, and through IF-188 the census's other callers (`check_readability.py`,
  `flag_axis.py`).
- **The ruling.** PowerShell rows are keyed `path::name` and compared under
  the same rules as Python rows. "PowerShell not read" covers any of these:
  - `pwsh` absent;
  - `pwsh` failing;
  - a PowerShell file failing to parse.

  Each mode treats it as follows, by the operator's ruling (Peter, 2026-12-12,
  in the session that briefed this build: "Ideally it checks powershell
  files. Why would it fail if no ps files are found? Why not just skip as not
  applicable?"):
  - **reporting:** a notice;
  - **gating:** a notice naming each file not read, and no failure: only the
    rows it measured are compared, and the stamped rows of the unread files
    are left out of the comparison;
  - **re-stamp:** the stamped rows of the unread files are carried over
    exactly as they are, so an incomplete census never drops stamped
    PowerShell rows.

  A repo with no PowerShell sees no change and no notice. The ruling replaces
  the earlier lines "gating: a finding, never a silent pass" and "re-stamp:
  refused, leaving `docs/complexity-baseline` unchanged", and supersedes that
  part of the 2026-12-11 critique disposition (its S2 entry).

## Scope answers

- **S1.** One deliverable: PowerShell in the census and baseline.
- **S2.** It extends the gating mode's population. The Trust section states the
  ruling.
- **S3.** The scored constructs are enumerated in the effort doc. `.ps1` and
  `.psm1` are measured, and other extensions are not.
  - **Nesting:** a nested PowerShell function gets no row of its own. It is
    scored into its enclosing function with the nesting increment, as
    `check_complexity.py` scores a nested Python `def`.
  - **Census rows:** one per top-level function in a file.
- **S4.** `planmode = "single"`: the row has a Trust section.
- **S5.** The census now depends on PowerShell sources, and on whether `pwsh`
  reads them. The baseline gains rows of the existing shape.
  - **Measures:** a PowerShell row carries its cognitive complexity and its
    SLOC (the body's code lines). The per-module public-symbol count counts a
    file's top-level functions, reported and never graded, as SR-183 states.
  - **Metrics source:** WI-1153's `pwsh` helper is extended to emit each
    function's metrics in the same pass. No second PowerShell process runs.
  - **The rows:** LLR-206, the census row, is re-cut to name both languages.
    IF-188's contract gains the PowerShell rows its callers receive. Both are
    amended accepted rows, so the Deliverable lists them as owed to a sitting.
- **S6.** Needs WI-1153 (its `pwsh` reader). The `docs/dependencies.md` `pwsh`
  row that lands before WI-1153's build also covers this row's gating-mode
  use.
- **S7.** No other PowerShell measure (nesting and parameter counts stay
  downstream).

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both
CHANGES-REQUESTED. Every finding was adopted:
- a failed and an unparsed read, and re-stamp, in the Trust section;
- nested functions and SLOC in S3 and S5;
- LLR-206, IF-188 and the helper in S5;
- the ledger row in S6.

The record is `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [ ] Scoring: a `switch` of ten cases scores 1. Nested `if`, loops, `catch`
      and `trap` score 1 plus nesting. Logical-operator sequences score once
      per run. Script blocks and nested functions nest into their enclosing
      function. Each is proved by a test and a one-line breakage, quoted.
- [ ] Census: PowerShell rows enter the census and the baseline, with SLOC.
      Reporting and gating modes treat them as Python rows.
- [ ] Unread PowerShell: with `pwsh` absent or failing, or a file failing to
      parse, every mode notes it; gating compares only the rows it measured
      and does not fail on the unread files; re-stamp carries their stamped
      rows over unchanged (the operator's ruling, Trust). Each case is proved
      by a test.
- [ ] Rows: LLR-206 and IF-188 are re-cut and new TC rows drafted, with evidence
      regenerated. The Deliverable lists the amended accepted rows as owed to
      a sitting. The RESYNC entry is written, and `trace.py --strict` and
      `check_trajectory.py --strict` are clean.
