## 2026-12-06 — WI-1114: SR-139's criteria state that the top dial holds the terminal rung

Text only, on `maint/wi-1114`. SN-029 read first and quoted in the
Deliverable: "the highest tier an operator still accepts" names a tier the
operator accepts, so it supports the inclusive comparison and does not
require the strictly-less-than reading. SR-139's acceptance criteria now
state the comparison the code makes (every stage rung at or below the level,
the top level holding the terminal rung, the level below every rung holding
none); the end-of-run hold clause is kept (the final-review dial exists) and
restated on its own; the unreadable-stage clause is qualified to the levels
that hold a rung, as the code and TC-151 have it. TC-151's method and
expected lift WI-1104's "below the top one" narrowing and state the top
dial's clause, driven by the five tests WI-1104's record section 10.5 names,
each red under a one-line breakage of the comparison or the dial vocabulary.
No code or test changed.

Tests: ten modules (`test_acceptance_level`, `test_rule_sync`,
`test_dogfood_sync`, the import-layer and two ratchet modules, the two no-code
row text modules, `test_derive_stage`, `test_spine_rules`): `309 passed, 1
skipped in 74.36s (0:01:14)`; `trace.py --root . --strict` and
`check_trajectory.py --root . --strict` exit 0.

Acts owed for automated adjudication, one sitting: SR-139
(`acceptance_criteria`) and TC-151 (`method`, `expected`), amendments of
`Accepted` rows. Spec:
[WI-1114](../archive/work/complete/WI-1114-sr139-top-dial.md).

Deferred open items: none — the amendment rows are owed to a sitting, not
an open item.
- **Review round 1:** Neon low APPROVE; Sol one MINOR (the Deliverable said both comparison breakages failed all five tests; the read-back test is driven by the vocabulary breakage), corrected.
