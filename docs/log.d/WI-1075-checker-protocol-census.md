## 2026-11-28 — WI-1075: a census test holds every shipped checker to IF-144's advisory and absent-input parts

Built on `maint/wi-1075` (cut from `refactor_again` at `b8e91e7cd`) under the
plan `docs/plans/WI-1075/plan.md`, which the coordinator approved on
2026-11-28 before any build, with rulings on D4 (a clause saying why a
project's severity declaration is not a promotion), D5 and D6 (not folded
in), D7 (option A) and D10 (the census holds IF-144's count). The spec's
Deliverable holds the per-item record, the red-first lines, the two items
found and not fixed, and the acts owed.

- **What changed.** A census finds the 18 shipped checkers (17 checker
  scripts and the traceability check) afresh and admits none without its
  case. It runs each checker as the harness runs it on a tree with no
  optional input (exit 0, the absence named, no failure label), plants one
  finding per advisory class (exit 0 by default; the strict flag promotes,
  save the duplication census's and the traceability check's), and drives
  three carve-outs with their reasons. Red first on the complexity census
  alone, which now names an absent baseline and reports the bare census
  with exit 0 in every mode, as SR-183 states for an unstamped repository,
  and prints `WARN`, not `FAIL`, for a warn-mode divergence.
- **Rows.** New and `Drafted`, each owed a first acceptance: LLR-516 (under
  SR-006, constraining IF-144) and TC-613. IF-144 (`Drafted`) rewritten in
  `rationale` and `notes`, owed a first acceptance. No `Accepted` row
  amended.
- **Deviations from the plan:** LLR-516 gained the D4 clause and the
  traceability check's strict-run exception; TC-613 verifies IF-144 too
  (D10); the complexity census's docstring gained two sentences.
  `check_complexity.py` 522 -> 548 lines.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first `6 failed, 82 passed in 8.40s` (the four complexity
  reds and the two row reads); after the fix and the rows `97 passed in
  8.54s`; the importers of `check_complexity`, the new modules and the
  ratchets `298 passed, 1 skipped in 127.05s (0:02:07)`; `trace.py
  --strict` and `check_trajectory.py --strict` clean; `run_menu.py smoke`
  exit 0, the smoke tier `4020 passed, 3 skipped, 17 warnings in 129.09s
  (0:02:09)` (4,023 collected of 4,060; CPU 617.1 s over 540, reported
  only). The unfiltered suite is the coordinator's, before the merge.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1075/pt/red|green <the census modules and test_check_complexity.py>; python -m pytest -q -n auto -p no:cacheprovider --basetemp D:/rt1075/pt/set <the 15 modules>; python project-trajectory/scripts/run_menu.py smoke" rev="30a7ad4b4 plus the uncommitted tests (red), 2a1bff341's tree (after, modules) and the close-out tree (smoke), 2026-11-28" -->
- **Found, not fixed** (the coordinator files them): the traceability check
  prints `FINDING (requirement form)`, `FINDING (spine stand-alone)` and
  `FINDING (acceptance record)` on a run that exits 0 without its strict
  flag; the assumption gate names its absent setting but not its absent
  registries.
- Deferred open items: none — the operator owes no decision from this row;
  the new and rewritten rows go to the next sitting as owed acts.
- **Review round 1** (`b8e91e7cd..ee1be9177`): Gemini Hydrogen (prose)
  APPROVE findings=0; OpenAI Sol (code and prose) one MINOR, adopted: the
  traceability case lacked the flags the harness adds from the Impl rung on.
  Fixed in `8a63738f7`, with every other case checked for argument sets
  that change with the rung, the tier or the documented form (eight more
  runs across six cases); no row or code changed. After: `88 passed in 6.13s`; `trace.py
  --strict` clean.
- **Review round 2** (narrow, over `8a63738f7`): Sol one MINOR, adopted:
  the reference check ran only its strict form, though the template
  documents a warn-first run. Fixed in `e43af72e2` with a re-sweep from the
  kit's documents and skills: 13 runs added across seven cases (the sweep's
  table is in the Deliverable); no row or code changed. After: `88 passed
  in 10.36s`; `trace.py --strict` clean.
- **Review round 3** (narrow, over `e43af72e2`): Sol APPROVE, findings=0.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1075/pt/round1 tests/test_checker_census.py tests/test_checker_census_driven.py tests/test_check_complexity.py; python project-trajectory/scripts/trace.py --root . --strict" rev="8a63738f7's tree, 2026-11-28" -->
