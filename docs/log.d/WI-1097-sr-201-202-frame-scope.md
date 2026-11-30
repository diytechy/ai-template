## 2026-11-30 — WI-1097: SR-201 and SR-202 state the assumption tier's frame condition that LLR-238, LLR-239 and their cases already state

Built on `maint/wi-1097` (cut from `refactor_again` at `09d0a5d4d`) with no
plan phase (`planmode = "none"`), from the eighteenth sitting's MEANING on
LLR-238, TC-233, LLR-239 and TC-234. The spec's Deliverable holds the
per-item record, the wording check, the rule 3 checks and the acts owed.

- **What changed.** SR-201's and SR-202's acceptance criteria each gain one
  closing clause: the report (for SR-202, the report of an unproven
  reading) is made only where the project's frame declares a crossing for
  an assumption to land on, and with none declared, as in a project
  declaring no frame, nothing is reported. The four rows' "only where the
  frame declares a crossing" is now their parents' own condition. SR-202's
  reading stays unconditioned, because the release gate reads it in every
  project. Text only: both rows stay `Accepted` and drift. No code or test
  changed.
- **The wording check.** The code is silent when the set of declared
  crossings is empty, whether no frame is declared or a frame declares no
  crossing. SR-191 names only the first case. The new wording keys on the
  crossing and names SR-191's case as one instance of none declared, so it
  covers both. No other row disagrees.
- **Red first.** The clause is driven by an existing test. With the
  composed observation rule's empty-crossings guard disabled, that test
  failed (`assert ([], ['assump...ce was read']) == ([], [])`): both reports
  were made with no crossing declared. The code was then restored.
- **Rows.** SR-201 and SR-202 (`Accepted`, `acceptance_criteria`) are owed
  re-acceptance. LLR-238, TC-233, LLR-239 and TC-234 are still owed from
  the eighteenth sitting, unchanged, to be sat with or after their parents.
- **Deviations from the spec:** none.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** the registry-reading, case and whole-tree modules gave `328
  passed, 1 skipped in 56.96s`. `trace.py --strict` exited 0, with output
  byte-identical to the base's. `check_trajectory.py --strict` exited 0.
  `check_resync` reported no shipped path changed. No smoke run, since no
  script or test changed. The unfiltered suite is the coordinator's, before
  the merge.

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1097/pt/modules tests/test_dogfood_sync.py tests/test_trace_briefs.py tests/test_trace_hats.py tests/test_assumption_rules.py tests/test_accepted_risk.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py" rev="the build tree committed as 7d36adcbf, 2026-11-30" -->
- Deferred open items: none. The operator owes no decision from this row,
  and the six rows go to the next sitting as owed acts.
- Reviewed by Sol and Neon low (both low effort): APPROVE, no findings.
