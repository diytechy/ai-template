## 2026-12-11 — WI-1159: TC-182 states what the requirement join's finding names and drives each arm of the frame's no-entity guard

Built on `maint/wi-1159` (at `f74cee659`) from the coordinator's brief,
answering the forty-seventh sitting's Disposition for TC-182 (points 1 to
3) as the spec's D1 and D2 settle it; `planmode = "none"`. One builder. The
spec's Deliverable holds the per-item record and the row owed; the build
record, [docs/plans/WI-1159/record.md](../plans/WI-1159/record.md), holds
TC-182's changed cells before and after, the cell-by-cell identity check,
the breakage proofs, the strict trace, the dry run and every run's command
and tree.

- **Code:** none. No shipped script or template changed.
- **Tests.** Two new tests beside the no-entity guard's existing one drive
  the guard alone over a frame of one crossing (no entity, no
  relationship) and over a frame of one relationship (no entity, no
  crossing). Each asserts the finding, strict exit 1, the finding in the
  report's frame section and no clean line over it. The code already fires
  on either arm, so there was no red first; three one-line breakages of the
  guard's condition (`and`, the crossings alone, the relationships alone)
  each turned the matching arm red, the code restored. The requirement
  join's two tests already asserted the line naming the requirement and
  the crossing; two one-line breakages of the finding's text (the crossing
  dropped, the requirement dropped) each turned both red.
- **Row.** TC-182's method: the requirement join's HARD finding now names
  the requirement and the crossing (LLR-187's words), and the guard claim
  names its three frames (crossings alone, relationships alone, both),
  each with no entity. Its evidence is regenerated, 19 parts to 21. Owed
  to one amendment-only sitting: TC-182, shown whole, with SR-162 and
  LLR-187 beside it as accepted context.
- **Dry run.** In a throwaway clone at `916919ecd`, `intake.py snapshot
  --reaccepts TC-182` then `trace.py --strict`: exit 0, the strict trace
  unchanged, only TC-182 moved in the record copy, and the test-case copy
  equal to the live registry.
- **RESYNC:** none; nothing shipped changed.
- **Deviations from spec:** the arms are worded "crossings but NO entity
  and no relationship" and "relationships but NO entity and no crossing"
  where the spec says "crossings and no entity" and "relationships and no
  entity", so that a frame declaring both cannot stand in for either arm.
  D1 is proved by two breakages, one per name the finding carries, where
  the brief asks for one. The verdict allowed the entities-only frame's
  requirement-boundary finding to share D1's assertion; its test already
  asserts the naming line, but the VACUITY THAT IS REAL claim keeps its
  words, as the brief directs.
- **Byte deltas on budgeted files:** none.
- **Tests:** C1 `run_menu.py iterate` `42 passed in 50.83s` and the
  focused set with the whole-tree tests `143 passed, 1 skipped in 101.30s
  (0:01:41)`; the breakage harness `5 passed in 10.25s` on the base, then
  `2 failed, 3 passed` under each D1 breakage and the guard's `and`, and
  `1 failed, 4 passed` under the crossings-alone and relationships-alone
  conditions; the close-out iterate `iterate: passed in 15.9s wall.`
  (records only, the four lints `ok`) and the focused set `143 passed, 1
  skipped in 106.94s (0:01:46)`.
<!-- fig: derived="runs R1, P1, X0, J1, J2, G1 to G3, R2 and P2 in the build record's run table (docs/plans/WI-1159/record.md, section 9) carry each figure's command and revision" -->
- **Review:** round 1, Sol and Hydrogen high each approved with no
  findings.
- Deferred open items: none — the spec settled every call before claim,
  no fact it relied on was found false, LLR-187's guard wording was found
  right, and the interface registry's stale record copy seen in the dry
  run is standing state for the coordinator, not an operator decision.
