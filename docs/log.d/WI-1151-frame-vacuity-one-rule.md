## 2026-12-11 — WI-1151: the frame checks judge every reference once a frame declares anything; SR-159's carve-out keeps LLR-041's rules

Built on `maint/wi-1151` (at `0d404e86a`) from the coordinator's brief,
answering the forty-sixth sitting's Dispositions for SR-159, LLR-187 and
TC-182 as the spec's points 1 to 3 settle them; `planmode = "none"`. One
builder. The spec's Deliverable holds the per-item record and the rows
owed; the build record,
[docs/plans/WI-1151/record.md](../plans/WI-1151/record.md), holds each
changed cell's before and after text, the cell-by-cell identity check, the
red-first and breakage proofs, the strict trace diff, the dry run and every
run's command and tree.

- **Code.** The traceability check's tie-back resolver and requirement join
  judged only while the frame declared a crossing; both now read one
  condition, computed once: whether the frame declares any entity,
  crossing or relationship (SR-162's "a project declaring no frame"). A
  frame of entities alone no longer passes a tie-back or a boundary
  reference naming an undeclared crossing while its report section says
  every tie-back resolves. The frame resolver's guard and the report
  section are untouched. `trace.py`'s module size moves 3914 -> 3915 SLOC,
  re-stamped with that reason; `analyze` stays at its 240-line composer
  budget.
- **Tests.** Over S3's four frame states: (a) a frame of entities, where a
  requirement's reference and a tie-back each naming `B-99` are strict
  frame findings and the section prints no clean line, replacing the
  old-gate test that asserted the exemption; (b) a registry declaring no
  row and (c) an absent one, where a requirement naming a crossing, one
  naming none and a tie-back draw nothing from the frame and the strict
  run passes; (d) today's tests. (a) was red on the code before the
  change; six one-line breakages of the new gate each turned the tests
  red, the code restored.
- **Rows.** LLR-187's detail states SR-162's one condition in place of its
  three vacuity clauses. SR-159's carve-out keeps the 2026-08-15 split
  (SR-162's observable, SR-157's checker) and names the endpoint-form and
  both-or-neither far-side rules as its own, held by LLR-041. TC-182's
  vacuity claim follows the four states; its evidence is regenerated. Owed
  to one amendment-only sitting: SR-159, LLR-187 and TC-182, with SR-159's
  chain and SR-162 appended as accepted context.
- **Dry run.** In a throwaway clone, `intake.py snapshot --reaccepts
  SR-159,LLR-187,TC-182` then `trace.py --strict`: exit 0, the strict
  trace unchanged, the record copy equal to the live registries for the
  three rows.
- **RESYNC:** one entry, `scripts/trace.py`, anchored at `0d404e86a`: a
  frame declaring entities or relationships and no crossing now draws a
  strict finding for each tie-back or boundary reference naming a
  crossing.
- **Deviations from spec:** SR-159 says "the endpoint-form rule" where the
  spec says "each endpoint's form", which raised a warn-only absolute-term
  advisory and moved the strict trace. (a) runs each reference alone, and
  (b) and (c) also run a tie-back, so each gate is seen both ways; (b) and
  (c) include a requirement naming no crossing, so they assert the
  absence of the one advisory line a frame with no crossing could draw. (b)
  and (c) hold on the code before the change (today's behaviour), so they
  are proved by breakage, not red first. The report's frame section can
  still print for a project declaring no frame when another row's rule
  (the stakeholder list, a need's source) puts a finding in the frame
  class; LLR-187's report clause, unchanged, says so, and the coordinator
  corrected LLR-187's vacuity sentence and the RESYNC entry to claim only
  what the frame's own rules draw.
- **Byte deltas on budgeted files:** none.
- **Tests:** C1 `run_menu.py iterate` `1921 passed, 1 skipped, 7 warnings
  in 419.85s (0:06:59)` and the 41 modules `1550 passed, 2 skipped, 7
  warnings in 1218.11s (0:20:18)`; the breakage harness `1 failed, 2 passed
  in 16.35s` red first, `3 passed in 16.93s` green; C2 the focused set
  `145 passed, 1 skipped in 90.17s (0:01:30)` and iterate `74 passed in
  39.70s`; the close-out iterate `iterate: passed in 22.9s wall.` (records only, the four lints `ok`) and the focused set `145 passed, 1 skipped in 117.41s (0:01:57)`.
<!-- fig: derived="runs R1, M1, X0, X1, P2, R2, R3 and P3 in the build record's run table (docs/plans/WI-1151/record.md, section 10) carry each figure's command and revision" -->
- **Review:** round 1, Sol one MINOR and Hydrogen high two, all on
  prose (the RESYNC entry's no-frame sentence; the log's deviation
  clause), each fixed; round 2 (narrow), both approved with no findings.
- Deferred open items: none — the spec settled every call before claim
  (the coordinator chose the code over amending SR-162), no fact the spec
  relied on was found false, and the frame-section reading note is a
  finding for the coordinator, not an operator decision.
