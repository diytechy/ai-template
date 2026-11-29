## 2026-11-29 — WI-1088: IF-075, IF-271, IF-274 and IF-275 each gain a constraining design row; IF-272 and IF-273 move to WI-1090

Built on `maint/wi-1088` (cut from `refactor_again` at `5c89676de`) under
the plan `docs/plans/WI-1088/plan.md`, revision 3. Revision 1 was written
and committed by an earlier builder (`54a0bc559`). The coordinator answered
it on 2026-11-29: D1's alternative moved cluster 1 (LLR-270 for IF-272 and
IF-273, an 81-clause rewrite with 36 new tests) to WI-1090, and D5 to D14
were confirmed. Revision 2 records that answer and narrows the spec. The
build met a blocker in cluster 2, and revision 3 records the ruling on it.
The spec's Deliverable holds the per-item record, the red-first lines and
the acts owed.

- **Cluster 2: LLR-300 re-cut.**
  - The blackout pause moves to a new `Drafted` LLR-564 under SR-237: the
    hooks' denials at every dial, the shell reading, the model-CLI names
    from every route row (enabled or not), the window check and the
    close-down cadence.
  - LLR-300 keeps its admission fact word for word. It gains IF-271's claim
    refusal answer, IF-274's one-event read with its parse-failure answer
    (reported on standard error, answered with nothing), and IF-275's
    one-line answer.
  - An accepted test case may not verify a `Drafted` row, so the plan's
    links from TC-317 and TC-339 to LLR-564 were refused. By the
    coordinator's ruling, a new `Drafted` TC-665 verifies SR-237 and
    LLR-564, TC-317 gains SR-237, and TC-339 is untouched.
- **Cluster 3: IF-075.** A new `Drafted` LLR-565, under SR-146 and SR-203,
  states the acceptance model as the one computation the judging briefs
  compose from, beside the assumption model. A new `Drafted` TC-664 is
  driven by `tests/test_acceptance_model.py` (four in-process tests) and 17
  existing drivers, re-tagged.
- **Coverage:** `interface coverage: 239 interface(s): 237 through a constraining design
  row, 0 through a constraining requirement, 2 through a naming test case, 0
  by observation alone, 0 unreached` (the two are IF-272 and IF-273,
  WI-1090's). The strict repeat check reports nothing, and no name was
  stripped.

  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="68ebf4226" -->
- **Acts owed** (one sitting):
  - LLR-300's re-acceptance (`detail`, MEANING) and its link (`constrains`);
  - TC-317's link (`verifies` gains SR-237);
  - first acceptance of LLR-564, TC-665, LLR-565 and TC-664.
  No status moved and no snapshot was taken. Ids minted: LLR-564, LLR-565,
  TC-664 and TC-665.
- **Deviations from the plan:**
  - revision 3's ruling;
  - four assertions and one test beyond N37 to N42 (N43 to N46, among them
    the coordinator's N45 for "enabled or not");
  - two LLR-565 phrasings narrowed to the code;
  - TC-664's level is Integration;
  - 17 existing drivers carry TC-664, not fourteen.
- **Byte deltas on budgeted files:** none.
- **Review round 1** (over 5c89676de..8d66458f9): OpenAI Sol (gpt-6.1-sol,
  low, via codex exec) VERDICT: CHANGES-REQUESTED findings=1 (the MINOR
  below, fixed in e6f866e0a); Gemini Hydrogen (prose) VERDICT: APPROVE
  findings=0.
  - **The finding:** the blackout code's implementing tags still named
    LLR-300.
  - **The fix:** the moved code now names SR-237 and LLR-564. The hook
    entry point and the blackout handler name both rows, and the rest of
    the guard keeps LLR-300. Only tags changed, no behaviour.
  - **What moved:** only the implements index. No registry cell,
    placement or act did.
  - **The RESYNC entry:** both files ship, so one entry is anchored
    `[since 5c89676de]`.
  - **Tests:** the importer, index, placement, ratchet and pack modules
    gave `902 passed, 18 skipped, 16 warnings in 257.86s (0:04:17)`; smoke
    gave `4073 passed, 3 skipped, 16 warnings in 150.63s (0:02:30)`.
- **Tests:** each new test or assertion was shown red against a one-line breakage,
  13 breakage runs, every node failing and every file restored. Cluster 2's
  modules gave `503 passed, 1 skipped, 16 warnings in 109.18s (0:01:49)`;
  cluster 3's gave `458 passed, 1 skipped, 16 warnings in 1767.28s
  (0:29:27)`. `trace.py --strict` and `check_trajectory.py --strict` exit 0.
  `run_menu.py smoke`: exit 0, the smoke tier `4073 passed, 3 skipped, 16
  warnings in 140.16s (0:02:20)` (CPU 713.4 s over 540, reported only). The smoke tier collects 4,076 of
  `max-tests = 4235`, so there is no re-stamp.

  <!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1088/bt-c2-mods|bt-c3-mods <the modules in the Deliverable>; python -m pytest -q -m smoke --collect-only; python project-trajectory/scripts/run_menu.py smoke" rev="6b2488058 and 68ebf4226's trees (modules), the close-out tree (smoke), 2026-11-29" -->
- **Found, not fixed:** seven items, listed in the Deliverable: the plan's
  six, and the optional LLR-564 links on TC-317 and TC-339.
- Deferred open items: none. The operator owes no decision from this row;
  the rows go to the next sitting as owed acts.
- **Review round 2** (narrow, over 8d66458f9..3c742f616): Sol and Hydrogen APPROVE, findings=0.
