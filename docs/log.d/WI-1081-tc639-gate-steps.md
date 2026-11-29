## 2026-11-28 — WI-1081: TC-639 names the assumption gate's four steps and verifies the rows its tests drive

Built on `maint/wi-1081` (cut from `refactor_again` at `38c34ddcb`) under the
plan [`docs/plans/WI-1081/plan.md`](../plans/WI-1081/plan.md). The coordinator
approved it on 2026-11-28 before any build. D1 to D3 and D5 to D9 were
confirmed; D4's alternative was taken, amending LLR-242's first sentence;
D10 was moot. The spec's Deliverable holds the per-item record and the acts
owed.

- **What changed.** TC-639 (`Drafted`) now verifies LLR-242, LLR-516 and
  IF-230, the rows whose clauses its tests drive; LLR-243 and LLR-244 are
  not named, since no test drives a clause of either. Its method names the
  gate's four steps by their design rows' terms alone, not by their printed
  names. Every clause of its method and expected is stated by a
  verified row: the summary line's count, the root's default and "the summary
  line alone" were cut, and the tests still assert them. LLR-242
  (`Accepted`), first sentence of its `detail`, text only: "reports nothing"
  became "reports no finding" when the project declares no frame, the
  tension the eleventh sitting named.
- **Rows.** TC-639 is owed a first acceptance and LLR-242 a re-acceptance.
  IF-230's first acceptance is still owed from WI-1078.
- **Review round 1:** Hydrogen APPROVE, findings=0. Sol raised one MINOR,
  adopted: the method's descriptions of what the boundary arm's,
  architecture arm's and release half's steps check stated obligations of
  LLR-244 and LLR-243, rows TC-639 does not verify. Per the coordinator's
  ruling, all four steps are now named by their design-row terms alone
  (fix `2ec3650f2`), and `verifies` is unchanged. After the fix, TC-639's
  modules gave `42 passed in 22.66s`, and `trace.py --strict` and
  `check_trajectory.py --strict` exited 0.
- **Review round 2** (narrow, over the fix): Sol and Hydrogen APPROVE,
  findings=0.
- **Deviations from the spec:** none in scope. Done-when 1's parenthetical
  listed LLR-243 and LLR-244 "as the code confirms". Read strictly, no test
  drives either, so neither is named; IF-230, whose clauses the tests drive,
  is named instead (the coordinator's D2).
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** TC-639's modules and the four whole-tree modules `98 passed, 1
  skipped in 30.04s`; `trace.py --strict` exit 0, advisories byte-identical
  to the base; `check_trajectory.py --strict` exit 0; `run_menu.py smoke`
  exit 0, the smoke tier `4050 passed, 3 skipped, 17 warnings in 346.68s
  (0:05:46)` (CPU 1144.0 s over 540, reported only). No test changed. The
  unfiltered suite is the coordinator's, before the merge.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1081/pt/modules|r1 <TC-639's two modules and the four whole-tree modules (modules); TC-639's two modules (r1)>; python project-trajectory/scripts/run_menu.py smoke" rev="1ac58b6de's tree (modules), the close-out tree (smoke) and 2ec3650f2's tree (round 1's fix), 2026-11-28" -->
- Deferred open items: none — the operator owes no decision from this row;
  the amended and changed rows go to the next sitting as owed acts.
