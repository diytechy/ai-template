## 2026-12-09 — WI-1141: TC-751 drives the kit copy's precedence over an agent copy and states the brief's content as a closed condition

Built on `maint/wi-1141` (cut at `4f4c45e5c`) from the spec alone
(`planmode = "none"`), answering the forty-first sitting's return of TC-751
(WI-1140). The spec's Deliverable holds the per-item record and the row
owed; the build record,
[docs/plans/WI-1141/record.md](../plans/WI-1141/record.md), holds the tests
per point, the breakage runs, the changed cells' before and after text, the
check of the rows not named and the dry run.

- **What changed.** TC-751 (text only, `Drafted`) composes the brief with
  the kit's copy present beside the scripts and a distinct copy in each of
  the Claude, generic agents' and Gemini skill folders, expecting the kit's
  copy alone; states the brief's content as a condition on its text (the
  skill's text, verbatim, and in it the rubric's path and anchor ids, the
  ranking instruction and the spine rule, no run outcome); states that the
  brief asks for the skill's shared rules as well as its architecture
  procedure; and has the refusal name the kit's copy and each of the three
  agent copies. One new test drives the precedence; the arch-run test also
  asserts the anchor ids; the refusal test takes the three folders from its
  own fixed order. No code changed.
- **Rows.** Owed to the next sitting: TC-751 as a first acceptance, the
  last `Drafted` row of SR-253's chain. No other row changed.
- **Tests and breakages.** Each new test or assertion passed on the code as
  it is (`3 passed, 35 deselected in 10.44s`, after review round 1's fix);
  nine one-line breakages, each
  red, the file restored, among them the reorder that tries the agent
  folders before the kit's copy (`assert ['.claude/skills'] == []`).
- **RESYNC.** None: no shipped path changed (`check_resync: OK, no shipped
  path changed`).
- **Dry run.** In a throwaway clone, TC-751 flipped and the act's copy
  written by the kit's copy step: `trace.py --strict` exit 0, no finding.
- **Deviations from spec:** none.
- **Byte deltas on budgeted files:** none.
- **Tests:** `run_menu.py iterate` `54 passed in 49.95s`; the 54 modules
  (the 49 naming the unmapped test-case registry, the audit's other
  importer and the whole-tree modules) `2500 passed, 1 skipped, 7 warnings in
  3974.66s (1:06:14)`.
<!-- fig: derived="the build record's section 8 (docs/plans/WI-1141/record.md) carries each figure's command and revision" -->
- **Review:** round 1, Hydrogen high no findings; Sol one MINOR (the new
  test read the checkout's kit copy unpatched), fixed: the test writes a
  distinct kit copy into a temporary kit tree and patches the composer to
  it, point 1's breakage still red (`1 failed in 0.54s`); `tests/test_audit.py`
  `38 passed in 40.67s`.
- Deferred open items: none — the spec's Context settled each of the four
  points; the findings (point 2's clause proofs breaking the shipped skill,
  the duplicates census warning the base carries alike, TC-071 owed at the
  base) are the coordinator's to read, not decisions owed.
