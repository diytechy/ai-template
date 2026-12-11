## 2026-12-10 — WI-1105: SR-162 and SN-037 stop requiring an interface signal type, and LLR-187 names no code

Built on `maint/wi-1105` (at `5f6de1146`: trunk `ce0cf371c` plus the
approved plan) from [the plan](../plans/WI-1105/plan.md) and the
coordinator's answers D1 to D10, every decision as recommended (D3 is (b)),
under the operator's ruling of 2026-12-10, choice (a): signal typing is
retired as a need, no carrier is restored, the rest of SN-037 stands. One
builder. The spec's Deliverable holds the per-item record and the rows
owed; the build record,
[docs/plans/WI-1105/record.md](../plans/WI-1105/record.md), holds each
changed cell's before and after text, the cell-by-cell identity check, the
strict trace diff, the breakage proofs, the AST proof, the dry run and
every run's command and tree.

- **What changed.** SN-037's acceptance loses its two signal-typing
  clauses, every other word kept. SR-162's requirement, acceptance criteria
  and rationale state the code: the interface tie-back resolved against the
  frame's crossings (strict), an interface naming no owner or no far side
  reported, the vacuity scoped to the frame's resolution and coverage, the
  named residual carried by SR-185. SR-159's carve-out sentence names the
  owner and the far side as SR-162's observables instead of the retired
  vocabulary (D3 (b); the spec's `sr_refs` gains SR-159). LLR-187's title
  and detail name no code and claim no signal typing; four clauses cut,
  each argued in the Deliverable. Every other cell of the five rows is
  byte-identical.
- **Tests.** TC-182's method states five claims over the amended rows,
  `expected` unchanged, evidence regenerated from the tags. Two new tests
  (two crossings no requirement names and none realizes, one advisory line
  each; a relationship's from party and a from-external tie-back), two
  tightened assertions (the tie-back read off the frame class's own line;
  the report listing the no-entity finding), three tags (the no-crossing
  tie-back vacuity, the missing owner, the far side) and the channel test
  untagged. Each new test and tightened assertion passed on the code as it
  is and went red on the plan's one-line breakage, the code restored.
- **Code.** Three comments and one docstring in the traceability script
  stop describing the retired typing; its AST with docstrings stripped is
  unchanged. The retired-cell refusal and the older-shape converter stay
  (D6: they refuse or drop a stray cell and carry nothing).
- **Rows.** Owed to one amendment-only sitting: SN-037, SR-162, SR-159,
  LLR-187 and TC-182, each a MEANING amendment; SN-037 holds at its MEANING
  verdict for the operator's signature. Each amended row's chain, and
  SN-037's seven other system requirements, go with the brief as accepted
  context.
- **Dry run.** In a throwaway clone, `intake.py snapshot --reaccepts
  SR-162,SR-159,LLR-187,TC-182` then `trace.py --strict`, then `--reaccepts
  SN-037` and the strict trace again: exit 0 both times, the record copy
  equal to the live registries with only those rows moved.
- **RESYNC:** one entry, `scripts/trace.py`, comments only, anchored at
  `ce0cf371c`.
- **Deviations from spec:** SR-159 joins (D3); S3's removal reads as D6;
  the spec's history (the signal cell left at OI-67, not variant F) and
  S1's endpoint half (rewritten, not cut) are corrected by the plan. One
  phrase of the RESYNC entry's anchor note differs from the plan's text
  ("the branch's base", its true anchor).
- **Byte deltas on budgeted files:** none.
- **Tests:** C1 `run_menu.py iterate` `193 passed in 66.18s (0:01:06)` and
  the 66 modules `2571 passed, 2 skipped in 2753.37s (0:45:53)`; C2
  `tests/test_external_frame.py` `22 passed in 26.09s`,
  `tests/test_trace_interfaces.py` `49 passed in 77.45s (0:01:17)`, iterate
  `87 passed in 82.48s (0:01:22)` and the 56 modules `2546 passed, 1
  skipped, 7 warnings in 2130.68s (0:35:30)`; C3 iterate `511 passed, 1
  skipped in 141.44s (0:02:21)` and the 41 modules `1548 passed, 2 skipped,
  7 warnings in 1361.22s (0:22:41)`; the close-out iterate `iterate: passed in 15.0s wall.` (records only, the four lints `ok`) and P4, the three focused modules and the five whole-tree tests, `143 passed, 1 skipped in 88.47s (0:01:28)`.
<!-- fig: derived="runs R1, M1, P2, R2, M2, R3, M3, R4 and P4 in the build record's run table (docs/plans/WI-1105/record.md, section 9) carry each figure's command and revision" -->
- **Review:** round 1, Sol (the whole diff) and Hydrogen high (the
  prose) each approved with no findings.
- Deferred open items: none — the operator ruled SN-037's choice before
  claim, the coordinator answered D1 to D10, and no code fact the plan
  relied on was found false; SN-037's signature is the sitting's
  operator-held step, not an open item.
