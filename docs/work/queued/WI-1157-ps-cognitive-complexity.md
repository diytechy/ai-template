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
- **The consumers:** `check_complexity.py`, in reporting and gating modes. Its
  gating mode fails a gate on divergence, as SR-183 states.
- **The ruling:** PowerShell rows are keyed `path::name` and compared under the
  same rules as Python rows. A tree with PowerShell files and no `pwsh`
  reports PowerShell as not measured, and that report is a finding in gating
  mode, never a silent pass. A repo with no PowerShell sees no change.

## Scope answers

- **S1.** One deliverable: PowerShell in the census and baseline.
- **S2.** It extends the gating mode's population. The Trust section states the
  ruling.
- **S3.** The scored constructs are enumerated in the effort doc. `.ps1` and
  `.psm1` are measured, and other extensions are not.
- **S4.** `planmode = "single"`: the row has a Trust section.
- **S5.** The census now depends on PowerShell sources, and on whether `pwsh`
  is present. The baseline gains rows of the existing shape.
- **S6.** Needs WI-1153 (its `pwsh` reader). `pwsh` is optional, as there.
- **S7.** No other PowerShell measure (nesting and parameter counts stay
  downstream).

## Done-when

- [ ] A `switch` of ten cases scores 1. Nested `if`, loops, `catch` and `trap`
      score 1 plus nesting. Logical-operator sequences score once per run.
      Script blocks nest. Each is proved by a test and a one-line breakage,
      quoted.
- [ ] PowerShell rows enter the census and the baseline. Reporting and gating
      modes treat them as Python rows. With `pwsh` absent, a PowerShell tree
      reports not measured.
- [ ] SR-183's rows are amended or drafted to name the languages measured,
      evidence regenerated, the RESYNC entry written, and `trace.py --strict`
      and `check_trajectory.py --strict` clean.
