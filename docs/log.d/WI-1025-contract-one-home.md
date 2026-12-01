## 2026-11-30 — WI-1025: a contract has one home at a time, the hand-over strict and a constraining design row discharged only while its interface's contract is stated in its component

Deferred open items: none. The acts owed go to automated adjudication. The
coordinator ruled on slice 5's section 9 (its section 11): the discharge
clause's interfaces-check exemption is accepted and SR-248 cites SN-012 for
it; the hand-over's fail-open git reads are not obligations, recorded in the
queue-drill hand-off for a later fail-closed row.

Variant F's fifth row (F-5), built in five slices on the maintenance branch
`maint/wi-1025`, each merged in turn and judged by the seventeenth to
twentieth sittings (WI-1095, WI-1096, WI-1098, WI-1099). The record is the
row's Deliverable (`../archive/work/complete/WI-1025-contract-one-home.md`)
and the five slice records under `../plans/WI-1025/`.

- **Slice 1** (the mechanism, warn-first): the effective-contract reader and
  the one normalization, the body grammar keeping its line breaks, the
  generated cell (`trace.py --regen-forms`), the hand-over (the pre-commit
  `contract-handover` step and the merge slot's rider), the standing stale
  report, the name reader and the crossing `call`-form rule; the 160-character
  ceiling retired; LLR-581 to LLR-584 and TC-691 to TC-694 minted.
- **Slices 2 to 4** (the migration): 238 bodies shrunk to their forms across
  CMP-007, CMP-009, the `external:` rows, CMP-006 and CMP-008, each moved
  sentence deleted as stated or added with a test to its constraining row;
  IF-179 given its body; 76 crossing `call` forms rewritten.
- **Slice 5** (the strictness): the hand-over refuses the commit and the lane;
  a stale cell and a `call`-form breach fail `trace.py --strict`, the stale
  count `check_trajectory.py --strict`; LLR-408 gains the discharge clause,
  SR-248 amended and TC-485 extended; the new rows take their strict wording;
  the second RESYNC entry.
- **Deviation**: the warn-first branches are deleted rather than a constant
  flipped (D5's switch would leave a constant nothing reads); the discharge
  clause also exempts the interfaces-check opt-out, beyond the plan's "no scan
  surface" (accepted by the coordinator; SR-248 cites SN-012 for it).
- **Acts owed**: LLR-408 (`title`, `detail`, `rationale`), SR-248 (`title`,
  `sn_refs`, `requirement`, `acceptance_criteria`, `rationale`) and TC-485 (`method`,
  `expected`) amended; LLR-581 to LLR-584 and TC-691 to TC-694 owe a first
  acceptance. Still owed from slice 4: SR-154, LLR-044 and TC-046 (WI-1100).
- **Size ratchet**: `trace.py` 3884 -> 3898, `check_trajectory.py` 1651 ->
  1654, `check.py` 1371 -> 1370.
- **Tests**: slice 5's red first, `8 failed, 18 passed in 16.04s` (the strict
  switch) and `3 failed, 1 passed, 24 deselected in 1.01s` (TC-485); the
  unfiltered suite at `f998ae8a0` `1 failed, 9109 passed, 31 skipped, 15
  warnings in 7175.10s (1:59:35)`, the one the smoke membership ratchet,
  re-stamped 4235 -> 4405 (the tier 4238); `trace.py --strict` and
  `check_trajectory.py --strict` clean after every commit; `run_menu.py
  smoke` exit 0: the strict traceability and trajectory checks clean, `check_docs: OK - 3820 doc(s), 3893 intra-repo link(s), 0 broken.`, `check_resync: OK, 11 shipped path(s) changed; entry anchored at 5e31dceb7...`, the tier `4235 passed, 3 skipped, 15 warnings in 133.93s (0:02:13)` (membership 4238, under `max-tests = 4405`) and the report-only CPU line (`CPU 856.4 s vs 540 s`, the box loaded by other sessions), which the checks do not fail on.
  <!-- fig: derived="the totals are those slice 5's record (../plans/WI-1025/slice-5.md sections 1.1, 2.1, 5 and 8) declares, each with its command and revision" -->
- **Review** (slice 5): Sol (low, two halves) and Neon low; round 1 Neon low
  APPROVE, Sol three MINORs adopted in `5bc1135ab` (the definition gate reads
  the one stating map; the far-side owner and the absent scan root stated in
  the RESYNC step, the template and `PROCESS.md`); round 2 both APPROVE.
- **Byte deltas**: `PROCESS.md` 103,592 -> 103,857 (+265); the byte-budget
  skill 4,648 -> 4,714 (+66), under its 5,000 cap.
