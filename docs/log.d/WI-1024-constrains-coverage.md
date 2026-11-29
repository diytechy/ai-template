## 2026-11-28 — WI-1024: a requirement names the interface it constrains, and every interface reaches a run test case under the strict check

Deferred open items: none. The operator's warn-first ruling on the missing
companion cells (2026-11-21) stands: the line stays a warning, and whether the
cells become required is the operator's later call on the counts the
Deliverable records. The acts owed go to automated adjudication.

Review: slice 5's round 1, Gemini Hydrogen (prose) APPROVE; OpenAI GPT-6 Luna
(code, standing in for Sol, whose usage was exhausted; operator, 2026-11-28)
four findings, all adopted by the coordinator (the first re-graded MINOR, the
last two widened) and fixed in `d40bccd97`: LLR-042 names SR-159's
connectivity-undeclared class and says its findings print as warnings under
the strict flag (SR-159's strict-failing undeclared endpoints are LLR-041's);
TC-301 drops three promises LLR-288 does not state; and plan section 12's
remaining documents are carried (the spine questions' question for a
`constrains` link, the spine-authoring and registry-hygiene skills, the root
README's interfaces row).

Variant F's fourth row (F-4), built in five slices on the maintenance branch
`maint/wi-1024`, each merged in turn and judged by sittings A to D2 (WI-1068,
WI-1074, WI-1076, WI-1079, WI-1080). The record is the row's Deliverable
(`../archive/work/complete/WI-1024-constrains-coverage.md`) and the five slice
records under `../plans/WI-1024/`.

- **Slice 1** (the mechanism): the `constrains`, `dimensions` and
  `out_of_domain` cells, their findings and the warn-first missing-cell line;
  the grammar's one parser in `kitlib.spine`; placement and the readers
  through `constrains`; `interface_reach`, the coverage and repeat reports
  warn-first; the re-cuts; CMP-009's and the four `external:` interfaces.
- **Slices 2 to 4** (the population): CMP-007's, CMP-008's and CMP-006's
  interfaces, each named by the design row whose text states its behaviour,
  every kept clause tested and code names scrubbed.
- **Slice 5** (the strictness): an interface reaching no run test case, one
  reached by observation alone and a repeated interface name each fail
  `trace.py --strict`, red first; OI-43's direct interface-to-test-case check
  and `docs/if-tc-coverage-allow` retired, OI-43's record pointing here;
  LLR-042 and TC-080 re-cut; LLR-421, LLR-422, TC-531 and TC-532 take their
  strict wording; TC-253 and TC-301 drop the five repeated names;
  `PROCESS.md` §8 states the derived rule; the second RESYNC entry.
- **Deviation** (the coordinator's ruling): six interfaces (IF-075, IF-271 to
  IF-275) are reached through a naming test case alone, with no constraining
  row; each waits for a named row's next amendment. No design row carries
  `dimensions` or `out_of_domain`.
- **Acts owed** (slice 5): LLR-042, TC-080, TC-253 and TC-301 amended (the
  two test cases' `verifies` routed); LLR-421, LLR-422, TC-531 and TC-532 owe
  a first acceptance.
- **Size ratchet**: `check_trajectory.py` re-stamped down, 1664 -> 1649. The
  complexity baseline loses `if_tc_allow_hygiene_findings` and
  `interface_findings`.
- **Tests**: slice 5's red first, `7 failed, 19 passed in 22.97s` against the
  warn-first build, then `26 passed in 24.55s`; the 107 importer and
  strict-fixture modules `29 failed, 3550 passed, 2 skipped, 17 warnings in
  6105.89s (1:41:45)`, the 29 the strictness meeting interface fixtures
  (`tests/test_trace_interfaces.py`, whose builder now sets the coverage dial
  off, and the off-spine golden, regenerated), rerun `51 passed in 94.78s
  (0:01:34)`; `trace.py --strict` exit 0 with no interface finding;
  `check_trajectory.py --strict` clean; `run_menu.py smoke` exit 0, the tier `4052 passed, 3 skipped, 17
  warnings in 163.00s (0:02:43)`.
  <!-- fig: derived="the totals are those slice 5's record (../plans/WI-1024/slice-5.md section 2) declares, each with its command, at a10902a64" -->
- **Byte deltas**: `PROCESS.md` 102,865 -> 103,059 (+194);
  `PROCESS_OPTIONS.md` 202,580 -> 202,221 (-359); the byte-budget skill
  4,644 -> 4,668 (cap 5,000).
- **Review round 2** (narrow, over the fix): GPT-6 Luna and Hydrogen
  APPROVE, findings=0.
