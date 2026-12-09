## 2026-12-08 — WI-1134: SR-254's returned rows and LLR-071 answer the thirty-eighth sitting

Built on `maint/wi-1134` (cut at `122a91fe4`) from the spec alone
(`planmode = "none"`), answering every return line of the thirty-eighth
sitting's verdict (WI-1133) and LLR-071's unblessed amendment. The build
stopped once on two findings and resumed under the coordinator's rulings of
2026-12-08. The spec's Deliverable holds the per-item record and the acts
owed; the build record,
[docs/plans/WI-1134/record.md](../plans/WI-1134/record.md), holds each
changed cell's before and after text, the rulings, the clause-to-test tables,
the breakage runs and the dry run.

- **What changed.** LLR-071 names its whole allowlist as the code has it:
  the allowlisted requirement and interface cells and the round's own texts
  for the planner, critic and arbiter briefs, the planner's alone also the
  perspective block (LLR-168) and the component context (LLR-639), nothing
  else. LLR-635 states the held count (each of the work item's requirements
  at a reached interface, once, as the row it is) and numeric interface
  order. LLR-638 and LLR-639 drop the hats SR-254 carries. LLR-639 states
  the planner brief's degrade (the one line on unreadable headers or bodies)
  and the round's stop on any unreadable registry, and names the rows
  stating each brief. TC-071, TC-755 and TC-759 state and drive those cases.
  No kit script changed.
- **Rows.** Owed to one combined sitting: LLR-071 and TC-071 as amendments
  (both `Accepted`); LLR-635, LLR-638, LLR-639, TC-755 and TC-759 as first
  acceptances; TC-758 waiting on LLR-638, unchanged.
- **Tests and breakages.** Five new tests or parametrized widenings, each
  passing on the code first; one-line breakages for each, each red but one
  (the round's surface read alone, recorded as the stop's second guard), the
  file restored.
- **Deviations from spec:** two, each the coordinator's ruling (LLR-071's
  allowlist names the round's texts and the perspective block; LLR-639 states
  the round's stop for every registry and the planner's one line for headers
  and bodies only).
- **Byte deltas on budgeted files:** none.
- **Tests** (each a run of the build record's run table, by its id, with its command and tree there): commit 1, R2 `run_menu.py iterate` `103 passed in 45.19s` and R3, 51 modules, `2390 passed, 1 skipped, 7 warnings in 2731.98s (0:45:31)`; commit 2, R6 `run_menu.py iterate` `149 passed in 44.06s` and R5, 53 modules, `2494 passed, 1 skipped, 7 warnings in 6898.49s (1:54:58)`; `trace.py --strict` and `check_trajectory.py --strict` exit 0 (R6, R8); the docstring-stripped syntax trees of the kit scripts: `same 0 differs 0` (A2; none changed); the dry run with the six chain rows flipped, the act's copy and LLR-071 and TC-071 re-accepted: exit 0, no finding (D2).
<!-- fig: derived="runs R2, R3, R5, R6, R8, A2 and D2 in the build record's run table (docs/plans/WI-1134/record.md, section 'The runs: commands, revisions and figures')" -->
- **Review:** round 1, Sol (low, whole diff) APPROVE; Gemini Hydrogen (high, prose) one MINOR, adopted: the test figures pointed at a record that quoted other runs and gave no command or revision for the module runs; fixed in records only (the record's run table; the Deliverable and this fragment quote its runs by id).
- **Found, not fixed:** the planner's round exits uncaught at its
  round-directory allocation when the design-row, test-case or component
  registry cannot be read, leaving an empty round directory; the coordinator
  files it as its own work item.
- Deferred open items: none — both findings were ruled by the coordinator in
  the session, and the round's uncaught exit is a work item the coordinator
  files, not a decision owed.
