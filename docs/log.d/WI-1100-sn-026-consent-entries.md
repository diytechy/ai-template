## 2026-12-01 — WI-1100: SN-026 says a consent surface holding at least one entry turns managed selection on, and LLR-044 stops contradicting itself

Built on `maint/wi-1100` (cut from `refactor_again` at `aa22cb7a0`) with no
plan phase (`planmode = "none"`), from the twentieth sitting's MEANING on
SR-154, LLR-044 and TC-046 and the operator's ruling of option (a). The
spec's Deliverable holds the per-item record, the rule 3 checks and the
acts owed.

- **What changed.** SN-026's acceptance now says the consent surface turns
  managed selection on when it is present and holds at least one entry, and
  that absent, or holding none, managed selection stays off, in place of
  "whose presence turns managed selection on". LLR-044's "the consent
  surface whose presence turns managed selection on is the enable list"
  now reads "the consent surface that turns managed selection on when it
  holds at least one entry is the enable list", so it agrees with the row's
  next sentence. Every other clause and cell is unchanged. Text only: both
  rows stay `Accepted` and drift. No code or test behaviour changed.
- **Rule 3.** SR-154, LLR-044 and TC-046 agree with the amended need, and
  SN-026's other SRs (SR-040, SR-155, SR-175, SR-222, SR-223, SR-243,
  SR-244) still serve it. One disagreement the builder described, SR-154's
  rationale saying the surface's "presence turns managed selection on", is
  amended by the coordinator's ruling (below); its two file names stay for
  F-8.
- **Red first.** The condition is driven by an existing test. With the
  routing setup's managed flag keyed on the enable list's presence, that
  test failed (`assert not True`): an empty enable list turned managed
  selection on. The code was then restored.
- **Rows.** SN-026 (`acceptance`) and LLR-044 (`detail`) are owed
  re-acceptance; SR-154 and TC-046 are still owed from the twentieth
  sitting; SR-154's `rationale` now states the same condition (the
  coordinator's ruling). All four go to the next sitting together.
- **The coordinator's rulings.** SR-154's rationale says the surface turns
  managed selection on when present and holding at least one entry; the
  routing docstrings (two shipped scripts and one test module) say an entry,
  not presence, is the switch, with a RESYNC entry anchored at `aa22cb7a0`
  (docstrings only, nothing to do).
- **Review:** Sol (low, the whole diff) and Neon low (the prose, with the
  four rows and the twentieth sitting's lines), both APPROVE in one round.
- **Deviations from the spec:** none.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** the registry-reading, TC-046 and whole-tree modules gave `466
  passed, 1 skipped in 369.94s (0:06:09)`. `trace.py --strict` exited 0,
  with output byte-identical to the base's. `check_trajectory.py --strict`
  exited 0. After the coordinator's rulings, `203 passed, 1 skipped in
  319.93s (0:05:19)` (the routing, RESYNC and whole-tree modules) and
  `check_resync` OK with the entry. No smoke run on the branch (docstrings
  only). The unfiltered suite is the
  coordinator's, before the merge.
- Deferred open items: none — the operator ruled the one choice this row
  carried.
