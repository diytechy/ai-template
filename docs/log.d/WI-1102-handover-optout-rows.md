## 2026-12-01 — WI-1102: the contract hand-over and the call-form rule stand down under the interfaces-check opt-out; five returned rows

Built on `maint/wi-1102` (cut from `refactor_again` at `55cdbde83`) from the
plan committed at `cef674657` (`planmode = "single"`, the Antigravity CLI
planner's, D1 to D5 confirmed as recommended), from the twenty-first
sitting's five returned rows. The spec's Deliverable holds the per-item
record, the red-first lines, the breakages, the rule 3 checks and the acts
owed.

- **What changed.** Under the process settings' interfaces-check opt-out of
  the checkout a check runs in, the contract hand-over judges nothing (the
  commit hook's `contract-handover` step passes, the merge slot's rider
  returns none), and the traceability check reports no call-form finding,
  as it already reported no stale cell. The checkout's setting governs, not
  a lane commit's own. A live crossing `call` row with no form is a grammar
  breach (as the code already read it), now stated and driven. The name
  rule's finding names the declared source, not the kit's scripts. TC-692
  now drives the trajectory check's silence under the opt-out (no code
  change).
- **Rows.** LLR-583, TC-693, LLR-584, TC-694 and TC-692 take the plan's text
  verbatim and stay `Drafted`, each `evidence` regenerated; all five go to
  the next sitting for a first acceptance. No `Accepted` row changed, so no
  re-acceptance is owed.
- **Red first.** Deliverable 1's two opt-out tests failed against the base
  (`2 failed, 28 passed`); deliverable 2's three (the form findings and the
  strict run under the opt-out, the new wording) against the first commit
  (`3 failed, 20 passed`). Eight breakages prove the tests added for clauses
  the code already met (the added row's refusal, the form-less row, the
  trajectory check's silence).
- **RESYNC.** One entry anchored at `55cdbde83`: what an adopter with the
  opt-out sees change, and the name rule's new wording.
- **Plan and review:** the plan by the Antigravity CLI planner (Gemini Neon
  high), answered by the coordinator; built by a Claude builder; reviewed by
  Sol (low, the whole diff) and Neon low (the prose), both APPROVE in one
  round.
- **Deviations from the plan:** the in-process opt-out test stubs git and
  pins both seams in the smoke tier; a narrower breakage for the missing-cell
  arm; the RESYNC entry lists only the three shipped paths. From the spec:
  none.
- **Byte deltas on budgeted files:** `project-trajectory/PROCESS.md` +49
  (103,857 -> 103,906; section 8 says none of the hand-over or the form
  findings is judged under the opt-out), re-stamped in the byte-budget
  skill, whose own capped size went 4,714 -> 4,642.
- **Tests:** `643 passed, 1 skipped in 610.95s (0:10:10)` over the 24 modules of the close-out set (the importers of
  `contract_home`, the hand-over's seams, the evidence, census, membership,
  whole-tree, RESYNC and sync modules). `trace.py --strict` and
  `check_trajectory.py --strict` exited 0 after each commit; `check_resync`
  OK (3 shipped paths); `run_menu.py smoke` once on the close-out tree,
  exit 0, the tier `4238 passed, 3 skipped, 15 warnings in 148.93s
  (0:02:28)` (membership 4241 of 4405).
<!-- fig: derived="the Deliverable of docs/archive/work/complete/WI-1102-handover-optout-rows.md carries each figure's command and revision" -->
- Deferred open items: none — the coordinator's rulings and the plan's
  answers settled every choice this row carried.
