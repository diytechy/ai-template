## 2026-11-28 — WI-1084: the spec move leaves a link that resolves only from the destination as written

Built on `maint/wi-1084` (cut from `refactor_again` at `11b29c30f`) under the
plan `docs/plans/WI-1084/plan.md`, which the coordinator approved on
2026-11-28 before any build, its eleven decisions confirmed as proposed. The
spec's Deliverable holds the per-item record, the red-first lines and the
acts owed.

- **What changed.** A closing session writes its Deliverable for the spec's
  final location, one directory deeper than `docs/work/queued/`; the spec
  move's rebase resolved such a link from the old directory and pushed it
  one deeper still, broken from both places (WI-1077's close). The rebase now
  leaves as written a link that does not resolve from the old directory but
  does from the new one; a link resolving from the old directory, or from
  neither, is rebased as before. "Resolves" asks the tree the move runs on,
  the fragment set aside, a path the same move vacates counting as existing,
  so a link to the moved file itself or to a sibling it moves still ends at
  that file's new path. The rebase oracle takes the same predicate; without
  one it is the old rule, which the log compile keeps. The inbound half is
  unchanged.
- **Rows.** `Accepted`, amended in text: LLR-145 (`detail`, `rationale`),
  every code name scrubbed and every clause kept; TC-139 (`method`; `evidence`
  regenerated, gaining four existing call-site tests now tagged TC-139, in
  the slow modules `tests/test_integrate.py` and `tests/test_handback.py`).
  No id minted; no status moved.
- **Deviation from the plan:** the vacated case's oracle check moved from the
  vacated test into the oracle test, so the former stays green on head and
  is shown to bite by its mutation.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first `2 failed, 29 passed in 16.61s`; after the rule
  `87 passed in 11.50s` (`tests/test_spec_move.py`, `tests/test_rule_sync.py`);
  three mutations each failing exactly its test; the 52-module importer run
  `2133 passed, 3 skipped in 4380.47s (1:13:00)`; `trace.py --strict` and `check_trajectory.py --strict`
  clean; `run_menu.py smoke` exit 0, the smoke tier `4054 passed, 3 skipped, 16
  warnings in 217.66s (0:03:37)` (4,057 collected of 4,060, no re-stamp;
  CPU 836.7 s over 540, reported only).
- **Review round 1:** Hydrogen (prose) and GPT-6 Luna (code, standing in
  for Sol while Sol's usage was exhausted) both APPROVE, findings=0.

<!-- fig: cmd="python -m pytest -q -p no:cacheprovider --basetemp D:/rt1084/pt/red|green tests/test_spec_move.py [tests/test_rule_sync.py -n 6]; python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1084/pt/imp <the 52 modules>; python project-trajectory/scripts/run_menu.py smoke" rev="6623e34e0 plus the uncommitted tests (red), the uncommitted build (green, modules), the close-out tree (smoke), 2026-11-28" -->
- Deferred open items: none — the operator owes no decision from this row;
  the two amended rows go to the next sitting as owed acts.
