# WI-1104: the build record

The re-cut of LLR-050, LLR-157 and LLR-159 with their cases, built on
`maint/wi-1104` from the confirmed plan ([plan.md](plan.md), the
coordinator's answers D1 to D5 at its end) under PROCESS.md §5 (retire and
mint, `retire.py`). Base: trunk `refactor_again` at `eb5560a34` (merged into
the branch at `34d85dcd7`). "Accepted text" below is the row at that base;
"new text" is the row as this branch leaves it.

The three commits, in S1's order: `620836999` (LLR-050, TC-050), `f91a1adc6`
(LLR-157, TC-151, LLR-186), and `4a3756a68` (the LLR-159 split: LLR-603, TC-719). A
breakage id in a table (`C1-...`, `F-...`, `P-...`, `D-...`, `J-...`) names
a run in section 8: the named test went red under that one-line breakage
and passed again once the file was restored byte for byte.

## 1. LLR-050: retired, successor LLR-186

**Accepted text** (under SR-049; test_refs `(see TC-050)`).

- title: The gate-axis computation this row named is retired; its SSOT principle survives in LLR-185/LLR-186
- detail: Retired content, recorded rather than deleted. This row originally named `compute` — the per-artifact gate rules (sr_gate/maturity_gate/sn_gate), the min-aggregation over in-scope artifacts, and the cached `docs/gate` (basis line + --check rot guard). The ruled stage unification deleted all of it: `compute`, `_raw_level`, `sr_bar`/`maturity_bar`/`sn_bar`, the BAR ordinals and `docs/gate` itself are gone (1,523 to 807 lines; `spine_rules.py:755-768` records the two-act deletion). No successor function occupies this row's identity — the module comment is the only trace of what stood here. The obligation this row actually served (SR-049: derive the per-phase readiness value from artifact states alone, never hand-set, cached for readability) is fully carried forward by its successors: LLR-185 (`kitlib/stage.py` — the declared-input carrier + fingerprint) and LLR-186 (`derive_stage.py` — the per-phase, draft-excluded, floored derivation that writes `docs/stage`). This row is kept rather than deleted so the retirement stays legible on the id that originally carried the claim; it asserts nothing live.
- rationale: Original rationale, kept for the record: SSOT applied to the gate itself — a hand-set marker can be bumped without the work; deriving it makes gate advancement mechanical (SN-004) and un-gameable (SN-008). The hybrid cache keeps the value readable on checkout; --check guards rot. That principle is exactly what LLR-185/LLR-186 now discharge for the stage axis; nothing about the SSOT argument was wrong, only the mechanism (the BAR/gate axis) it was pinned to, which the ruled stage unification deleted wholesale.

**Retirement.** `retire.py LLR-050 --successor LLR-186`, record
[docs/log.d/retired/LLR-050.md](../../log.d/retired/LLR-050.md). The row
asserted nothing live, so it has no clause to carry: its principle (the
stage derived from artifact states alone, never hand-set, cached and
freshness-checked) is LLR-186's and LLR-185's, which the reason names with
LLR-118, LLR-147 and LLR-148, its live siblings under SR-049. SR-049 keeps
its other children; no code cited LLR-050.

## 2. TC-050: re-pointed and amended (D1)

**Accepted text.** verifies `SR-049, LLR-050`; evidence
`tests/test_spine_rules.py` (the whole module, so the TC-141 and TC-455
tests sat under it).

- method: derive the stage from fixture states across every rung predicate and guard the cache; --print reports the derived current phase
- expected: spine_stage derives the correct RUNG per artifact state, walked end to end on the fixture: a Drafted SR reads DevStg-Reqs, an accepted-but-undecomposed SR DevStg-LLReqs, a decomposed SR with no test case DevStg-Tests, and a spine whose test cases are all authored and non-Drafted DevStg-Impl - never DevStg-Release, which is evidence-gated and has no producer. The derived current phase on the stage record is the highest phase over ACCEPTED rows (a Drafted row in a higher phase does not bump it; an unphased spine reads None), the meta-repo's own per-phase-live reading matches an INDEPENDENT re-derivation from the raw registry TOML, and the record carries no retired modified= counter.

**New text.** verifies `SR-049, LLR-186`; level, tier (Full) and phase
unchanged; evidence regenerated from the per-function tags on its six tests
in `tests/test_spine_rules.py` (the module tag is now TC-141's alone).

- method: Walk a fixture project up the ladder through the stage derivation: a drafted requirement with no children, which the strict traceability check accepts; that requirement accepted with no design row; then decomposed with no test case; then with every test case authored and not drafted. Beside a settled test case, add a drafted test case citing only its design row and read the requirement's phase. Derive the current phase on a fixture whose requirements sit at phases 1, 3 and a drafted 4, and on one with no phase column. Load a stakeholder-needs registry that does not parse through the stage loader and through the traceability check's loader. Re-derive this repository's per-phase live readings independently from its raw registry files, placing each design row in the phase of the requirement it decomposes, and compare them with its stage record, then read the record's derived phase and its fields.
- expected: Satisfies SR-049 through LLR-186: the climb reads DevStg-Reqs, DevStg-LLReqs, DevStg-Tests and DevStg-Impl in turn, and never DevStg-Release, which no registry state reaches without a passing test-evidence verdict; the drafted test case citing only its design row drops its requirement's phase live reading from DevStg-Impl to DevStg-Tests, as it drops the repository-wide reading; the derived phase is 3, the drafted phase 4 excluded, and none when no row carries a phase; both loaders refuse the unparseable needs registry, naming the file, rather than deriving from it; and this repository's per-phase live readings equal the independent re-derivation, its derived phase is 6 and its record carries no modified counter.

**Why.** The accepted cells named code (`--print`, `spine_stage`,
`modified=`), claimed a cache guard that moved to TC-181, said DevStg-Release
"has no producer" (it has one now, the harness's test-evidence verdict), and
did not state two clauses its tests assert (a case citing only its design
row; the unparseable needs registry). The new cells state exactly what the
six tests drive.

| Clause (new text) | Driving test (`tests/test_spine_rules.py`) | Breakage |
|---|---|---|
| the climb reads DevStg-Reqs, then DevStg-LLReqs, then DevStg-Tests, then DevStg-Impl | `test_requirement_first_lifecycle_end_to_end` | C1-reqs, C1-llreqs-own-rung, C1-tests, C1-impl-not-release |
| never DevStg-Release without a passing test-evidence verdict | `test_requirement_first_lifecycle_end_to_end` | C1-impl-not-release |
| the drafted fixture is one the strict traceability check accepts (a precondition the test asserts, stated in the method, not a clause of LLR-186) | `test_requirement_first_lifecycle_end_to_end` | none run: the orphan rule's exemption is another row's |
| a drafted case citing only its design row drops its requirement's phase reading, as it drops the global one | `test_per_phase_resolves_tc_citing_only_its_llr` | C1-tc-through-llr |
| derived phase 3 with the drafted phase 4 excluded | `test_derived_current_phase` | C1-phase-non-drafted |
| none when no row carries a phase | `test_derived_phase_none_when_unphased` | C1-phase-none |
| both loaders refuse the unparseable needs registry, naming the file | `test_a_needs_file_that_does_not_parse_refuses_rather_than_derives` | C1-refuse and C1-trace-loader (GREEN, see 8.1), C1-refuse-both, C1-trace-loader-both |
| this repository's per-phase live readings equal the independent re-derivation, which places a design row in its requirement's phase | `test_meta_repo_phases_match_an_independent_derivation` | C1-impl-not-release, P-llr-joins-sr-phase-wide |
| its derived phase is 6 | same | C1-phase-snapshot |
| its record carries no modified counter | same | C1-no-modified |

## 3. LLR-157: retired, successor LLR-186 (D2)

**Accepted text** (under SR-139; test_refs `TC-151`).

- title: The second axis: which tier is in process
- detail: `spine_stage` returns the LOWEST unfinished tier, where a MISSING artifact belongs to its own tier rather than to its parent (an SR with no LLR yet is stage 2, because what is being written is an LLR), `Modified` is the SR's own tier and is checked FIRST, and any other not-yet-Accepted SR is checked LAST because a child in flight is the honest answer while it is in flight. The stage-to-bar crossing this row once named (`stage_to_gate`) was deleted with the bar axis itself; the value now rides `docs/stage` directly through `derive_stage.py` (LLR-186), with no crossing table to a second axis.
- rationale: Reading a missing child as the parent's tier made stages 2 and 3 unreachable during exactly the period they describe, leaving the axis unable to express the distinction it exists for. Appending rather than inserting the basis field is required: `check.py`'s basis regex depends on the existing field order.

**Retirement.** `retire.py LLR-157 --successor LLR-186`, record
[docs/log.d/retired/LLR-157.md](../../log.d/retired/LLR-157.md). No code
cited LLR-157.

| Accepted clause | Live in the code? | Fate |
|---|---|---|
| the stage function returns the LOWEST unfinished tier | **Not as stated.** The arms are not a flat ladder: the need-coverage hold (an accepted need no requirement cites) is read after the drafted-requirement hold, so a drafted requirement beside an unanswered need reads DevStg-Reqs, not DevStg-Needs (driven in memory at the base: `spine_stage([drafted SR], [LLR], [TC], {SN-001, SN-002}, set())` returns `DevStg-Reqs`). The rung-table comment in the spine rules says so ("the coverage arm sits after the Reqs arm"). | **Ruled to the code by the coordinator** (section 10.1), then restated at review round 1: LLR-186 states the order in which the fall-through reads its holds, the first that applies winning (the need-coverage hold sits after both the boundary and the drafted-requirement holds), rather than the lowest rung with exceptions (R-coverage-after-drafted-requirement, the O- runs, F-boundary-outranks-arch). |
| a MISSING artifact belongs to its own tier, not its parent's ("an SR with no LLR yet is stage 2") | Live, in rungs: a missing or drafted design row holds DevStg-LLReqs, a missing or drafted test case DevStg-Tests | Carried into LLR-186 in rung vocabulary (F-child-own-rung, F-llreqs-missing, F-tests-missing, C1-llreqs-own-rung) |
| `Modified` is the SR's own tier and is checked FIRST | Dead: the status and its arm retired | Retired. The live remainder, an out-of-vocabulary status (Modified included) falling through to DevStg-Impl, is in LLR-186 (F-nondrafted-falls-to-impl) |
| any other not-yet-Accepted SR is checked LAST | Dead as stated: a drafted requirement holds DevStg-Reqs before any child is read; the old "not yet blessed" arm was deleted | Retired. The live remainder, that a non-drafted requirement status holds no rung of its own, is LLR-186's "lands on DevStg-Impl whatever non-drafted status" (F-nondrafted-falls-to-impl, F-settled-is-impl) |
| the stage-to-bar crossing was deleted; the value rides the stage record through the stage producer (LLR-186) | Historical: no crossing exists | Retired; LLR-186 is that producer |
| rationale: reading a missing child as the parent's tier made stages 2 and 3 unreachable | Live reason | Carried into LLR-186's rationale in rung terms |
| rationale: appending the basis field is required by the gate check's regular expression | Dead: the gate file and its basis line are deleted | Retired |

## 4. LLR-186: amended (D1, D2)

**Accepted text** (sr_refs `SR-139, SR-049`, test_refs `(see TC-181)`).

- detail: The producer that turns registry rows into the stage record. It loads the spine through the spine rules' own loader and re-uses their rung predicates and fall-through rather than restating them, groups the rows into phases by REFERENCE (a design row belongs to the phase of the system requirement it decomposes, and a test case citing only its design row resolves back through it), and derives each phase's stage twice: once over all rows (the honest live reading) and once over the settled subset with every Drafted row removed, off-spine rows included. The headline effective stage is the min over the phases that have EARNED a rung - a phase with nothing settled carries the sentinel and contributes no opinion - then floored. The file records the effective value, its derived position, the floored flag, the settled and live readings, the derived phase, both per-phase breakdowns, the draft count and the input fingerprint; the freshness check recomputes and compares the whole field block, and treats the comment-only scaffold placeholder as not-yet-derived rather than stale. The freshness check exits 1, saying why on standard error, when the record is absent or the recompute no longer reproduces its field block, and 0 when it does or the file is that placeholder; the write run, the run printing the record without writing it and the run printing the next phase each exit 0.
- rationale: Three defects were driven against the previous single stage field and all three are answered here. It had no draft counterfactual, so ONE ordinary Drafted row dropped a mature repo to exactly what a fresh scaffold reads, and the depth of the drop was set by which tier the draft happened to land in; the existing ex-draft field could not be reused because it carries a BAR, which would type-check against the stage ladder and return a wrong ordinal. It had no floor, so ord 0 was reachable - below every runnable rung, where an at-or-above selector runs nothing and the run passes because of it. And it had no per-phase reading at all, so the single global value was already a min over phases and no consumer could ask what the current phase had earned. The draft-excluded reading is shown BESIDE the honest live one rather than instead of it, which is the standing rule for any derived reading of a deliberately non-monotonic ladder. The derivation stays OUT of the shared helper package because it needs the registry carrier, and out of the spine rules module because that module is being emptied rather than grown; keeping the rung fall-through in one place is what lets the ladder be re-discriminated later by editing one function.

**New text** (title, sr_refs, status, phase and constrains unchanged; test_refs `TC-050; TC-151; TC-181`).

- detail: The producer that turns registry rows into the stage record. It loads the spine through the spine rules' own loader, which refuses, naming the file, a stakeholder-needs registry that does not parse rather than deriving from it, and reads every stage through the spine rules' one rung fall-through. That fall-through reads its holds in this order, the first that applies naming the rung: DevStg-Needs while a need is drafted, or there is no need or no real requirement; then DevStg-Boundary while an adopted boundary frame is empty or holds a drafted crossing, gating on the crossings' acceptance and not on whether anything realizes them; then DevStg-Reqs while a requirement is drafted; then DevStg-Needs while an accepted need is cited by no requirement; then DevStg-Arch while an adopted component partition is empty or holds a component that is not settled or whose standing records a gap or a value it does not recognize; then DevStg-LLReqs while a requirement not exempt from design rows has none, or a design row is drafted; and then DevStg-Tests while a requirement has no test case, or a test case is drafted. So a missing or drafted child holds its own rung rather than its requirement's. A frame registry the repository does not carry skips its rung, and a frame row's maturity value the ladder does not recognize reads as drafted. A spine no rung holds lands on DevStg-Impl whatever non-drafted status its requirements carry, an out-of-vocabulary spelling included, and DevStg-Release is reached only when a passing test-evidence verdict from the harness is supplied, never from status cells. The producer groups the rows into phases by REFERENCE (a design row belongs to the phase of the system requirement it decomposes, and a test case citing only its design row resolves back through it), and derives each phase's stage twice: once over all rows (the honest live reading) and once over the settled subset with every Drafted row removed, off-spine rows included. The headline effective stage is the min over the phases that have EARNED a rung - a phase with nothing settled carries the sentinel and contributes no opinion - then floored. The file records the effective value, its derived position, the floored flag, the settled and live readings, the derived phase (the highest phase over rows that are not drafted, or none when no row carries a phase), both per-phase breakdowns, the draft count and the input fingerprint, and no modified counter; the freshness check recomputes and compares the whole field block, and treats the comment-only scaffold placeholder as not-yet-derived rather than stale. The freshness check exits 1, saying why on standard error, when the record is absent or the recompute no longer reproduces its field block, and 0 when it does or the file is that placeholder; the write run, the run printing the record without writing it and the run printing the next phase each exit 0.
- rationale: Three defects were driven against the previous single stage field and all three are answered here. It had no draft counterfactual, so ONE ordinary Drafted row dropped a mature repo to exactly what a fresh scaffold reads, and the depth of the drop was set by which tier the draft happened to land in; the existing ex-draft field could not be reused because it carries a BAR, which would type-check against the stage ladder and return a wrong ordinal. It had no floor, so ord 0 was reachable - below every runnable rung, where an at-or-above selector runs nothing and the run passes because of it. And it had no per-phase reading at all, so the single global value was already a min over phases and no consumer could ask what the current phase had earned. Holding a missing or drafted child at its own rung rather than its parent's keeps DevStg-LLReqs and DevStg-Tests reachable during exactly the periods they describe, so the acceptance dial can tell held design rows from held test cases; read as the parent's rung, both were unreachable while design rows and test cases were being written. The draft-excluded reading is shown BESIDE the honest live one rather than instead of it, which is the standing rule for any derived reading of a deliberately non-monotonic ladder. The derivation stays OUT of the shared helper package because it needs the registry carrier, and out of the spine rules module because that module is being emptied rather than grown; keeping the rung fall-through in one place is what lets the ladder be re-discriminated later by editing one function.

| Clause | Origin | Driving test (case) | Breakage |
|---|---|---|---|
| loads the spine through the spine rules' loader, which refuses, naming the file, a needs registry that does not parse | new (TC-050's test) | `test_spine_rules.py::test_a_needs_file_that_does_not_parse_refuses_rather_than_derives` (TC-050) | C1-refuse-both |
| reads every stage through the spine rules' one rung fall-through | kept ("re-uses ... rather than restating them", see 9) | `test_spine_rules.py::test_meta_repo_phases_match_an_independent_derivation` (TC-050) | C1-impl-not-release |
| DevStg-Needs while a need is drafted | LLR-157 | `test_acceptance_level.py::test_a_draft_need_or_an_empty_spine_is_the_NEEDS_rung` (TC-151) | F-need-drafted |
| ... while there is no need | LLR-157 | same | F-no-need |
| ... while there is no real requirement | LLR-157 | same, with the assertion this branch adds (beside an empty boundary frame) | F-no-requirement |
| ... while an accepted need is cited by no requirement | LLR-157 | `::test_a_accepted_but_UNCITED_need_is_the_NEEDS_rung` (TC-151) | F-uncited-need |
| DevStg-Boundary while an adopted frame is empty | LLR-157 | `::test_a_DECLARED_but_EMPTY_boundary_inventory_is_honestly_INCOMPLETE` (TC-151) | F-boundary-empty |
| ... or holds a drafted crossing | LLR-157 | `::test_a_DRAFT_crossing_holds_the_BOUNDARY_rung_open` (TC-151) | F-boundary-drafted |
| gating on acceptance, not realization | LLR-157 | `::test_rung_1_gates_on_ACCEPTANCE_and_NOT_on_realization_coverage` (TC-151) | F-boundary-acceptance-not-realization |
| DevStg-Reqs while a requirement is drafted | LLR-157 | `::test_an_unverified_SR_over_AUTHORED_tests_is_the_IMPL_rung` (TC-151); lifecycle (TC-050) | F-reqs, C1-reqs |
| DevStg-Arch while an adopted partition is empty | LLR-157 | `::test_a_PLANNED_component_holds_the_ARCH_rung_open`, with the assertion this branch adds (TC-151) | F-arch-empty |
| ... or holds a component not settled | LLR-157 | same | F-arch-unsettled |
| ... or one whose standing records a gap | LLR-157 | `::test_a_recorded_GAP_holds_the_ARCH_rung_open_however_mature_the_row_reads` (TC-151) | F-arch-gap |
| ... or a standing value it does not recognize | LLR-157 | same | F-arch-unrecognized-standing |
| DevStg-LLReqs while a non-exempt requirement has no design row | LLR-157 | `::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung` (TC-151) | F-llreqs-missing |
| ... or a design row is drafted | LLR-157 | same | F-llreqs-drafted |
| (an exempt requirement needs none) | LLR-157 | `::test_an_LLR_EXEMPT_requirement_needs_no_LLR` (TC-151) | F-llr-exempt |
| DevStg-Tests while a requirement has no test case | LLR-157 | `::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung` (TC-151); lifecycle (TC-050) | F-tests-missing, C1-tests |
| ... or a test case is drafted | LLR-157 | same | F-tests-drafted |
| a missing or drafted child holds its own rung, not its requirement's | LLR-157 | same; lifecycle (TC-050) | F-child-own-rung, C1-llreqs-own-rung |
| the holds are read in this order, the first that applies naming the rung: drafted or absent needs and no requirement; the boundary frame; a drafted requirement; an uncited accepted need; the component partition; design rows; test cases | LLR-157's "lowest", ruled to the code (10.1) and restated at review round 1 | `::test_the_fall_through_reads_its_holds_in_ORDER` (one fixture per adjacent pair, added at review round 1), `::test_the_COVERAGE_hold_is_read_after_the_DRAFTED_REQUIREMENT_hold` (added by the ruling), `::test_BOUNDARY_outranks_ARCH_because_the_fold_takes_the_LOWEST_rung`, and the no-requirement-beside-an-empty-frame assertion (TC-151) | O-needs-before-boundary, O-boundary-before-drafted-requirement, O-boundary-before-need-coverage, R-coverage-after-drafted-requirement, O-need-coverage-before-partition, F-boundary-outranks-arch, O-partition-before-design-rows, O-design-rows-before-test-cases-missing, O-design-rows-before-test-cases-drafted, F-no-requirement |
| an unadopted frame registry skips its rung | LLR-157 | `::test_the_two_INSERTED_rungs_are_FREE_for_a_repo_that_adopts_neither_registry` (TC-151) | F-unadopted-skips |
| an unrecognized maturity value reads as drafted | LLR-157 | `::test_an_UNRECOGNIZED_maturity_value_reads_DRAFTED`, `::test_every_declared_registry_enum_value_has_a_maturity_mapping` (TC-151) | F-maturity-unrecognized, F-maturity-every-enum |
| a spine no rung holds lands on DevStg-Impl whatever non-drafted status, out-of-vocabulary included | LLR-157 | `::test_the_MODIFIED_rung_RETIRED_and_took_no_successor`, `::test_NO_status_combination_reaches_the_RELEASE_rung`, `::test_a_settled_spine_is_the_IMPL_rung_and_the_top_rung_is_NOT_DERIVED` (TC-151) | F-nondrafted-falls-to-impl, F-settled-is-impl |
| DevStg-Release only through a passing test-evidence verdict, never from status cells | LLR-157 | `::test_the_RELEASE_rung_has_EXACTLY_ONE_PRODUCER_and_it_is_the_EVIDENCE_VERDICT`, `::test_NO_status_combination_reaches_the_RELEASE_rung` (TC-151); lifecycle (TC-050) | F-release-only-evidence, F-settled-is-impl, C1-impl-not-release |
| groups rows into phases by reference: a design row in its requirement's phase | kept | meta test (TC-050) | P-llr-joins-sr-phase-wide (TC-181's per-phase test stayed GREEN: section 8.2) |
| ... a case citing only its design row resolves back through it | kept | `test_spine_rules.py::test_per_phase_resolves_tc_citing_only_its_llr` (TC-050) | C1-tc-through-llr |
| two readings, the settled one with every Drafted row removed | kept | `test_derive_stage.py::test_ONE_drafted_row_does_not_drop_the_effective_stage` (TC-181) | P-settled-excludes-drafts |
| headline min over earned phases | kept | `::test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them` (TC-181) | P-min-over-phases |
| a phase with nothing settled carries the sentinel, no opinion | kept | `::test_a_draft_that_OPENS_A_NEW_PHASE_does_not_drop_it_either` (TC-181) | P-sentinel-no-opinion |
| then floored | kept | `::test_a_fresh_scaffold_reads_a_DEFINED_non_raising_selection_value` (TC-181) | P-floored |
| derived phase: highest over non-drafted rows, none when unphased | new (TC-050's tests) | `test_spine_rules.py::test_derived_current_phase`, `::test_derived_phase_none_when_unphased` (TC-050) | C1-phase-non-drafted, C1-phase-none |
| no modified counter | new (TC-050's test) | meta test (TC-050) | C1-no-modified |
| the freshness check recomputes and compares the whole field block; exits 1 when the recompute no longer reproduces it | kept | `test_derive_stage.py::test_check_detects_state_drift` (TC-181) | P-check-drift |
| ... saying why on standard error | kept | same | P-stale-says-why-on-stderr |
| ... exits 1 when the record is absent | kept | `::test_check_on_an_ABSENT_file_asks_for_the_first_generation` (TC-181) | P-check-absent |
| ... the placeholder is not-yet-derived, exit 0 | kept | `::test_a_freshly_scaffolded_repo_PASSES_on_the_placeholder` (TC-181) | P-placeholder-not-stale |
| the print run writes nothing, exit 0 | kept | `::test_print_answers_the_record_and_writes_nothing` (TC-181) | P-print-writes-nothing |
| the next-phase run, exit 0 | kept | `::test_next_phase_prints_max_plus_one` (TC-181) | P-next-phase |
| the write run, exit 0, and a current record exits 0 | kept | `::test_write_then_check_roundtrips` (TC-181) | P-write-run-exit-0, P-current-record-exit-0 |

The record's other fields (effective value, derived position, floored flag,
settled and live readings, both breakdowns, draft count, fingerprint) are
the accepted text's and TC-181's, unchanged; the inherited exits were broken
one at a time above.

## 5. TC-151: re-pointed and amended (D2)

**Accepted text.** verifies `SR-139, LLR-155, LLR-157`.

- method: Run the acceptance-level suite: the full level x stage matrix against the ladder the shipped template documents, every malformed input (negative, out-of-range, a bare integer (refused naming the vocabulary migrator), string, float, bool, absent, unparseable), and the spine-stage corners (draft need, empty spine, uncited need, Modified SR, missing child, LLR-exempt SR).
- expected: Satisfies SR-139 AcceptanceCriteria

**New text.** verifies `SR-139, LLR-155, LLR-186`; level, tier (Smoke), evidence
and phase unchanged (the module tag covers every test in
`tests/test_acceptance_level.py`, plus the rule-sync agreement test).

- method: Drive the acceptance dial over the eight-rung ladder and its below sentinel: each legal dial below the top one holds exactly the rungs at or below it and reads back as itself with no refusal, and the below dial holds none, even against an unreadable stage; each retired level below the top holds what it held before the ladder, its four acceptance rungs answering as they did, no retired level below the top holds either of the top two rungs, and a dial at DevStg-Impl holds that rung and not DevStg-Release; an unreadable stage (absent, numeric, unknown or empty) is held; and where a stage advance is held, a gate row surfaces at admission. Drive every malformed dial (negative, out of range, a bare integer, which is refused naming the vocabulary migrator and never translated, a numeric string, an unknown rung, refused naming the vocabulary, a rung spelled in another case, a float, a boolean, a list, an inline table, empty) and an absent one, and a retired policy word in its file or its key with no dial declared. Check that both shipped policy homes declare the dial once as a rung string, the template at DevStg-Release; that the dial's vocabulary is exactly the ladder plus the sentinel, taken from the ladder's one home, and the retired level table is gone; and that the ladder's position lookup answers each rung's position and refuses an unknown label, its labels carrying their ruled spellings, no position digit, and an alphabetical order that is not the ladder's. Check the final-review and complete-review dials, their defaults and the sampling denominator, independent of the acceptance dial; that the off-spine acceptance-rung map holds the boundary frame and the assumptions at DevStg-Boundary and the interfaces and components at DevStg-Arch, and the spine map holds requirements, design rows and test cases at their own rungs, keyed by registry stem with no second copy and the retired registry list declared in neither policy home; that both maps resolve through the one dial, the off-spine map matching a name across case and spacing and the spine map across carrier suffix, map the needs registry in any spelling to DevStg-Needs, and hold an unmapped registry; that the writer-side and reader-side held-status predicates agree by value over every registry spelling at every dial; that the dispatcher surfaces an acceptance or gate row on either hold and leaves every other kind's action unchanged; and that no shipped loop script writes an acceptance cell, the one exemption bound to its file and line. Drive the stage rung fall-through: a drafted need, no need, no requirement (also beside an empty boundary frame), an uncited accepted need; an unadopted, empty or drafted boundary frame and an accepted crossing nothing realizes; a drafted requirement; an unadopted, empty, drafted or unsettled component partition, one recording a gap or an unrecognized standing, an unrecognized maturity value, and every maturity value the schema admits; every adjacent pair of holds applying together, in the fall-through's order (a drafted need with an empty boundary frame, an empty boundary frame with a drafted requirement and with an uncited accepted need, a drafted requirement with an uncited accepted need, an uncited accepted need with an empty component partition, an empty boundary frame with an empty partition, an empty partition with a missing design row, a missing design row with a missing test case, and a drafted design row with a drafted test case); a missing or drafted design row, a requirement exempt from design rows, and a missing or drafted test case; non-drafted requirement statuses including an out-of-vocabulary one; every status combination of the three spine tiers under both verification shapes; and the returns of the fall-through itself.
- expected: Satisfies SR-139 through LLR-155 and LLR-186: every legal dial below the top one holds exactly the rungs at or below it, and DevStg-Below none; every malformed, wrong-typed or absent dial reads as DevStg-Release and an unreadable stage is held, the most operator involvement either way, a malformed declaration refused exactly once and an absent one silently, and a retired policy word is never read as a dial; the review dials and the acceptance-rung maps answer as declared and hold what they do not recognize; and the fall-through holds each corner at the rung LLR-186 names and reads its holds in LLR-186's order, the first that applies winning: drafted or absent needs and no requirement, then the boundary frame, then a drafted requirement, then an uncited accepted need, then the component partition, then design rows, then test cases, so each adjacent pair applying together reads the earlier hold's rung, a spine with no requirement reads DevStg-Needs even beside an empty boundary frame, and a missing or drafted child holds its own rung; an unrecognized frame value reads as drafted, and a settled spine reads DevStg-Impl whatever its non-drafted statuses, while no status combination reaches DevStg-Release, which only the one return guarded by the harness's test-evidence verdict yields.

**Why.** It verified LLR-157, now retired; it named the retired `Modified`
corner; and its expected cell ("Satisfies SR-139 AcceptanceCriteria") stated
nothing, while its module's tests assert many clauses its method did not
state (the review dials, the acceptance-rung maps, the writer guard, the
dispatcher seam, the ladder lookup). The new cells state every clause the
module's tests assert except one test that asserts nothing (section 10.4).

| Clause group | Driving tests (`tests/test_acceptance_level.py` unless named) | Breakage |
|---|---|---|
| each legal dial below the top one holds exactly the rungs at or below it (no clause on the top dial, section 10.5) | `test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it` | D-holds-at-or-below |
| the below dial holds none, even against an unreadable stage | `test_the_BELOW_dial_is_absolute_even_against_an_unreadable_stage` | D-below-holds-none |
| an unreadable stage is held | `test_an_unreadable_stage_is_operator_held` | D-unreadable-stage-held |
| every malformed dial falls back to DevStg-Release | `test_every_malformed_dial_falls_back_to_the_conservative_end` (and the refusal tests) | D-malformed-falls-back |
| a bare integer is refused naming the vocabulary migrator, never translated | `test_a_retired_ORDINAL_is_refused_and_held_never_translated` | D-bare-integer-names-migrator |
| the shipped default holds a stage advance; a gate row surfaces | `test_the_shipped_default_holds_a_stage_advance` | D-shipped-default-surfaces-gate |
| final-review and complete-review dials and the sampling denominator | `test_final_review_defaults_to_HOLDING_and_reads_off`, `test_complete_review_modes_and_the_sampling_denominator` | D-final-review, D-complete-review-rate |
| an unmapped registry is held; the spine map matches across carrier suffix; the needs registry maps to DevStg-Needs | `test_operator_accepts_UNMAPPED_is_HELD_fail_safe`, `test_operator_accepts_spine_is_DERIVED_and_fails_safe`, `test_the_needs_file_is_accepted_at_the_needs_rung_by_both_predicates` | D-unmapped-held, D-spine-suffix-stem, D-needs-at-needs-rung |
| the writer-side and reader-side predicates agree by value | `tests/test_rule_sync.py::test_the_two_held_status_predicates_agree_by_value` | D-predicates-agree |
| the dispatcher surfaces an acceptance or gate row on either hold | `test_the_dispatcher_seam_surfaces_on_EITHER_hold` | D-dispatcher-surfaces-on-either-hold |
| the stage rung fall-through corners | as section 4's LLR-157 rows | every F- run |

The remaining stated clauses (the retired levels, the shipped homes, the
vocabulary, the ladder lookup, the off-spine map's values, the writer guard)
are each asserted by the test the method names for them; they were carried
from the accepted case's scope, not added by this branch, and no breakage
was run for them.

## 6. LLR-159 and TC-154: retired, successors LLR-603 and TC-719 (D3, D4)

**Accepted LLR-159** (under SR-148; test_refs `TC-154`).

- title: Admission order and the evidence-gap census
- detail: `_judgement_first` is a STABLE PARTITION over the frontier, applied inside `_admission` before the surface/dispatch split so it can never move work past an operator-held stop. `evidence_gap_census` rides the existing finding-string seam with a distinct prefix; `_evidence_gap_line` and `parse_evidence_gap` sit adjacent because the grammar is a contract between two modules, and `intake` routes on the parser rather than re-splitting prose. evidence_gap_census names, as its own class, a test case that is not accepted while every requirement it verifies is cited by a work item recorded done — Accepted, Drafted and Modified test cases are exempt, which under the narrowed enum is the whole closed vocabulary, so the census is structurally dead in a conformant repo; an open, partial or cancelled citer makes no evidence gap, and a test case verifying a mix of claimed and unclaimed targets is not one; each named line routes to an adjudication row whose suggested tier is estimated from measured breadth, never defaulted; the census line's grammar has exactly one reader (parse_evidence_gap).
- rationale: The alternative to the partition — renumbering `schedule._KIND_RANK` — would change ordering for every downstream repo for a rung that belongs to admission. The alternative to the parser is prose carrying control flow, which is the exact defect the typed `suggested_tier` field replaced.

**Accepted TC-154.** verifies `SR-148, LLR-159`; level
`Integration`; evidence `tests/test_loop_order.py; tests/test_loop_order.py::test_an_adjudication_row_outranks_a_spine_work_item`.

- method: Run the loop-order suite: an adjudication row admits ahead of a ready spine work item while the ruled rank table is unchanged; the partition is stable and cannot move work past an operator-held stop; an evidence gap is named only under a `done` citer, with the three exempt statuses and the mixed-target case driven; the census grammar round-trips and matches nothing else.
- expected: Satisfies SR-148 AcceptanceCriteria via the LLR-159 detail contract

**Retirements.** `retire.py LLR-159 --successor LLR-603` and `retire.py
TC-154 --successor TC-719`, run after LLR-603 and TC-719 were live (the
successor must be a live row); records
[LLR-159.md](../../log.d/retired/LLR-159.md) and
[TC-154.md](../../log.d/retired/TC-154.md).

| LLR-159 clause | Live? | Fate |
|---|---|---|
| the judgement-first step is a STABLE PARTITION over the frontier | Live | LLR-603 (J-adjudication-first, J-stable-not-a-sort, J-adjudication-order-kept) |
| applied inside admission before the surface/dispatch split, so it can never move work past an operator-held stop | Live | LLR-603, stated by what it does ("reorders and never changes what may run ...") rather than where it sits (J-never-past-a-held-stop) |
| rationale: renumbering the ruled rank table would change every downstream repository's ordering | Live | LLR-603's rationale; the unchanged table is a clause (J-rank-table-not-renumbered) |
| the evidence-gap census rides the finding-string seam with a distinct prefix; its line writer and parser sit adjacent; the grammar has exactly one reader | Live | Already LLR-188's (accepted at the twenty-seventh sitting); TC-183's tests. Not restated |
| the census names a case not accepted while every requirement it verifies is cited by a done work item; open, partial or cancelled citers and mixed targets make none | Live | LLR-188's; TC-183's |
| Accepted, Drafted and Modified cases are exempt, so the census is structurally dead in a conformant repository | Dead (Modified retired; the live exempt set is accepted, drafted and founded, LLR-188's) | Retired |
| each named line routes to an adjudication row whose suggested tier is estimated from measured breadth, never defaulted; the mint routes on the parser, not on prose | Live code, unreachable in a conformant repository (it needs a census line, which the closed vocabulary never produces) | **Retired with no live home** (section 10.3): the evidence-gap rung's fate is D5's later row |
| rationale: the parser rather than prose carrying control flow | as above | Retired with it |

TC-154's clauses: the admission and rank-table clauses are TC-719's; the
census clauses (done citer, exempt statuses, mixed target, grammar) are
TC-183's.

### 6.1 LLR-603 (minted, Drafted, under SR-148, phase 6)

- title: Judgement first: ready adjudication rows admit ahead of other ready work, as a stable partition
- detail: At admission, the ready frontier is reordered by a stable partition that moves every ready adjudication row ahead of all other ready rows, keeping the adjudication rows in their frontier order and every other row in its frontier order. With no operator hold, a ready adjudication row therefore admits ahead of a ready spine work item, which the scheduler's ruled rank table orders first. The partition reorders and never changes what may run: under an operator hold, an operator-held acceptance row still surfaces and the adjudication row waits behind the stop. The ruled rank table is not renumbered to achieve it: spine stays at rank 0 and adjudication at rank 1.
- rationale: An adjudication row exists because a lane claimed an outcome nothing has judged, while a spine work item accepts requirements; running the spine work first would accept a spine on a premise the pending judgement may overturn, and an acceptance is not cheaply taken back. Renumbering the ruled rank table instead would change the ordering of every downstream repository for a preference that belongs to admission alone, and the unchanged table keeps giving the explained total order.

| Clause | Driving test (`tests/test_loop_order.py`, TC-719) | Breakage |
|---|---|---|
| a stable partition moves every ready adjudication row ahead of all other ready rows | `test_judgement_first_is_a_STABLE_partition_not_a_sort` | J-adjudication-first |
| keeping the adjudication rows in their frontier order | same (two adjudication rows) | J-adjudication-order-kept |
| and every other row in its frontier order | same | J-stable-not-a-sort |
| with no hold, an adjudication row admits ahead of a ready spine work item | `test_an_adjudication_row_outranks_a_spine_work_item` | J-admits-ahead-of-spine |
| never changes what may run: an operator-held acceptance row still surfaces, the adjudication row waits | `test_judgement_first_does_not_smuggle_work_past_an_operator_held_stop` | J-never-past-a-held-stop |
| the ruled rank table is not renumbered: spine 0, adjudication 1 | `test_the_ruled_rank_table_is_NOT_renumbered_to_achieve_it` | J-rank-table-not-renumbered |

Against SR-148: its requirement names "ready adjudication rows first, as a
stable partition applied at admission rather than by renumbering the ruled
rank table" and "nothing admitted past an operator-held stop"; its
acceptance criteria name the non-adjudication order and the held acceptance
row surfacing with the adjudication row behind the stop. LLR-603 states
those and nothing beyond them.

### 6.2 TC-719 (minted, Drafted, verifies SR-148 and LLR-603, Unit, Smoke, phase 6)

- method: Call the admission decision and its partition on in-memory frontiers: a ready spine row ahead of a ready adjudication row with no operator hold; a frontier of a spine row, an acceptance row, two adjudication rows and two ordinary rows, interleaved; and an acceptance row ahead of an adjudication row under an operator hold. Read the scheduler's ruled rank table.
- expected: Satisfies SR-148 through LLR-603: the adjudication row admits alone, ahead of the spine row; the partition returns both adjudication rows first, in their frontier order, then the spine, acceptance and ordinary rows in theirs; under the hold the acceptance row surfaces alone and the adjudication row is not admitted; and the rank table still reads spine at rank 0 and adjudication at rank 1.
- evidence: tests/test_loop_order.py::test_an_adjudication_row_outranks_a_spine_work_item; tests/test_loop_order.py::test_judgement_first_does_not_smuggle_work_past_an_operator_held_stop; tests/test_loop_order.py::test_judgement_first_is_a_STABLE_partition_not_a_sort; tests/test_loop_order.py::test_the_ruled_rank_table_is_NOT_renumbered_to_achieve_it

Each expected clause is one of LLR-603's, driven by the test the table above
names. TC-719 is Drafted, not a re-pointed TC-154, because the parent-first
rule refuses an accepted case verifying a Drafted design row.

### 6.3 The back-links (D4)

`project-trajectory/scripts/dispatch.py`: the admission decision's
`Implements:` line cites LLR-603 in place of LLR-159.
`project-trajectory/scripts/census.py`: the module's line drops LLR-159
(LLR-188 stays) and the evidence-gap census's line cites LLR-188 in place of
LLR-159. A comment-only RESYNC entry anchored `[since eb5560a34]` names the
two files. `docs/requirements/interfaces.toml` IF-124's notes (a Drafted
row) read `(LLR-167)` for the slip `(LLR-159)`. Prose mentions of LLR-159 in
comments of `census.py` and `intake.py` stay: they are history a reader
resolves through the retirement record, and D4 scoped the three tag lines.

## 7. Cases amended, and why

- **TC-050**: re-pointed from the retired LLR-050 to LLR-186 (D1); its cells
  named code, claimed a guard another case holds and a "no producer" that is
  no longer true, and missed two clauses its tests assert; now tagged per
  function on its six tests.
- **TC-151**: re-pointed from the retired LLR-157 to LLR-186 (D2); its
  method named the retired `Modified` corner and its expected cell stated
  nothing; now states every clause its module asserts.
- **TC-154**: retired into TC-719 (D3).
- Not amended: TC-181 (LLR-186's other case; its text is unaffected), TC-141
  and TC-155 (whose module-wide tags now cover tests the retired cases also
  claimed, section 10.4), TC-183 (D5).

Tests changed: `tests/test_spine_rules.py` (tags only),
`tests/test_loop_order.py` (tags only), `tests/test_acceptance_level.py`
(two assertions inside existing tests, section 9, and two new test
functions: `test_the_COVERAGE_hold_is_read_after_the_DRAFTED_REQUIREMENT_hold`
for the coordinator's ruling and `test_the_fall_through_reads_its_holds_in_ORDER`
for review round 1).

## 8. The breakage runs

Each run applied the edit shown to a clean tree, ran the named tests, and
restored the file (the runner's hash check prints `restored: True`). Driver:
`D:/rt1104/mutate.py` with the mutation lists beside it.

### 8.1 Commit 1 (TC-050 and the clauses it added to LLR-186)

C1-refuse (the stage loader) and C1-trace-loader (the traceability
check's loader) are single-guard breakages and stayed GREEN: each loader
reads the same needs file a second time, for its stakeholder tier, and
refuses there too (review lesson 2, a guard hiding another's breakage).
C1-refuse-both and C1-trace-loader-both remove both reads' refusals and go
red; the behaviour the clause states is held by either guard of each
loader. The first log's runs are in the order they were made.

```
C1-refuse [project-trajectory/scripts/spine_rules.py] GREEN(!)
    - sn_draft = spine_carrier.draft_ids_or_refuse(sn_md, text)
    + sn_draft = set()
    summary: 1 passed in 0.17s  (restored: True)
C1-reqs [project-trajectory/scripts/spine_rules.py] RED
    - return STAGE_REQS
    + return STAGE_LLREQS
    FAILED tests/test_spine_rules.py::test_requirement_first_lifecycle_end_to_end
    summary: 1 failed in 5.70s  (restored: True)
C1-llreqs-own-rung [project-trajectory/scripts/spine_rules.py] RED
    - return STAGE_LLREQS
    + return STAGE_REQS
    FAILED tests/test_spine_rules.py::test_requirement_first_lifecycle_end_to_end
    summary: 1 failed in 5.42s  (restored: True)
C1-tests [project-trajectory/scripts/spine_rules.py] RED
    - if any(sr.get("SR-ID") not in tc_refs for sr in srs) or any(
    + if any(False for sr in srs) or any(
    FAILED tests/test_spine_rules.py::test_requirement_first_lifecycle_end_to_end
    summary: 1 failed in 5.38s  (restored: True)
C1-impl-not-release [project-trajectory/scripts/spine_rules.py] RED
    - return STAGE_IMPL
    + return STAGE_RELEASE
    FAILED tests/test_spine_rules.py::test_requirement_first_lifecycle_end_to_end
    FAILED tests/test_spine_rules.py::test_meta_repo_phases_match_an_independent_derivation
    summary: 2 failed in 6.12s  (restored: True)
C1-tc-through-llr [project-trajectory/scripts/derive_stage.py] RED
    - for s in llr_srs.get(ref, [ref]):
    + for s in [ref]:
    FAILED tests/test_spine_rules.py::test_per_phase_resolves_tc_citing_only_its_llr
    summary: 1 failed in 4.87s  (restored: True)
C1-phase-non-drafted [project-trajectory/scripts/derive_stage.py] RED
    - phases = [spine_rules.phase_num(r) for r in rows if not spine_rules.is_drafted(r)]
    + phases = [spine_rules.phase_num(r) for r in rows]
    FAILED tests/test_spine_rules.py::test_derived_current_phase - assert 4 == 3
    summary: 1 failed in 5.08s  (restored: True)
C1-phase-none [project-trajectory/scripts/derive_stage.py] RED
    - "phase": max(phases) if phases else None,
    + "phase": max(phases) if phases else 0,
    FAILED tests/test_spine_rules.py::test_derived_phase_none_when_unphased - ass...
    summary: 1 failed in 4.82s  (restored: True)
C1-no-modified [project-trajectory/scripts/derive_stage.py] RED
    - "drafted": drafted,
    + "drafted": drafted, "modified": 0,
    FAILED tests/test_spine_rules.py::test_meta_repo_phases_match_an_independent_derivation
    summary: 1 failed in 1.33s  (restored: True)
C1-refuse-both [project-trajectory/scripts/spine_rules.py] RED
    - sn_draft = spine_carrier.draft_ids_or_refuse(sn_md, text)
    + sn_draft = set()
    - stks = spine_carrier.load(
    + stks = []
    - docs / "requirements" / "stakeholder-needs.toml", "STK-ID", keep_examples=False
    + 
    - )
    + 
    FAILED tests/test_spine_rules.py::test_a_needs_file_that_does_not_parse_refuses_rather_than_derives
    summary: 1 failed in 0.20s  (restored: True)
C1-trace-loader [project-trajectory/scripts/trace.py] GREEN(!)
    - sn_draft = spine_carrier.draft_ids_or_refuse(sn_md, sn_text)
    + sn_draft = set()
    summary: 1 passed in 0.26s  (restored: True)
C1-phase-snapshot [project-trajectory/scripts/derive_stage.py] RED
    - "phase": max(phases) if phases else None,
    + "phase": max(phases) - 1 if phases else None,
    FAILED tests/test_spine_rules.py::test_meta_repo_phases_match_an_independent_derivation
    summary: 1 failed in 1.54s  (restored: True)
C1-trace-loader-both [project-trajectory/scripts/trace.py] RED
    - sn_draft = spine_carrier.draft_ids_or_refuse(sn_md, sn_text)
    + sn_draft = set()
    - raw_stks = spine_carrier.load(
    + raw_stks = []
    - docs / "requirements" / "stakeholder-needs.toml", "STK-ID"
    + 
    - )
    + 
    FAILED tests/test_spine_rules.py::test_a_needs_file_that_does_not_parse_refuses_rather_than_derives
    summary: 1 failed in 0.54s  (restored: True)
```

### 8.2 Commit 2 (LLR-186's fall-through and inherited clauses, TC-151)

P-llr-joins-sr-phase stayed GREEN against TC-181's per-phase test, whose
fixture gives each design row its requirement's phase; the clause is driven
by TC-050's meta-repository test instead (P-llr-joins-sr-phase-wide, where
the stage-currency failure is the uncommitted working tree's, not the
breakage's).

```
F-need-drafted [project-trajectory/scripts/spine_rules.py] RED
    - if any(u in sn_draft for u in sn_ids) or not sn_ids:
    + if not sn_ids:
    FAILED tests/test_acceptance_level.py::test_a_draft_need_or_an_empty_spine_is_the_NEEDS_rung
    summary: 1 failed in 0.46s  (restored: True)
F-no-need [project-trajectory/scripts/spine_rules.py] RED
    - if any(u in sn_draft for u in sn_ids) or not sn_ids:
    + if any(u in sn_draft for u in sn_ids):
    FAILED tests/test_acceptance_level.py::test_a_draft_need_or_an_empty_spine_is_the_NEEDS_rung
    summary: 1 failed in 0.33s  (restored: True)
F-no-requirement [project-trajectory/scripts/spine_rules.py] RED
    - if not srs or stakeholders_incomplete(stks):
    + if stakeholders_incomplete(stks):
    FAILED tests/test_acceptance_level.py::test_a_draft_need_or_an_empty_spine_is_the_NEEDS_rung
    summary: 1 failed in 0.32s  (restored: True)
F-uncited-need [project-trajectory/scripts/spine_rules.py] RED
    - for u in sn_ids
    + for u in ()
    FAILED tests/test_acceptance_level.py::test_a_accepted_but_UNCITED_need_is_the_NEEDS_rung
    summary: 1 failed in 0.32s  (restored: True)
F-boundary-empty [project-trajectory/scripts/spine_rules.py] RED
    - return True
    + return False
    FAILED tests/test_acceptance_level.py::test_a_DECLARED_but_EMPTY_boundary_inventory_is_honestly_INCOMPLETE
    summary: 1 failed in 0.32s  (restored: True)
F-boundary-drafted [project-trajectory/scripts/spine_rules.py] RED
    - return any(_caps(_maturity(r.get("Status"), BIF_MATURITY)) for r in bifs)
    + return False
    FAILED tests/test_acceptance_level.py::test_a_DRAFT_crossing_holds_the_BOUNDARY_rung_open
    summary: 1 failed in 0.32s  (restored: True)
F-boundary-acceptance-not-realization [project-trajectory/scripts/spine_rules.py] RED
    - return any(_caps(_maturity(r.get("Status"), BIF_MATURITY)) for r in bifs)
    + return True
    FAILED tests/test_acceptance_level.py::test_rung_1_gates_on_ACCEPTANCE_and_NOT_on_realization_coverage
    summary: 1 failed in 0.31s  (restored: True)
F-unadopted-skips [project-trajectory/scripts/spine_rules.py] RED
    - if not have_registry:
    + if False:
    FAILED tests/test_acceptance_level.py::test_the_two_INSERTED_rungs_are_FREE_for_a_repo_that_adopts_neither_registry
    summary: 1 failed in 0.31s  (restored: True)
F-reqs [project-trajectory/scripts/spine_rules.py] RED
    - if any(is_drafted(r) for r in srs):
    + if False:
    FAILED tests/test_acceptance_level.py::test_an_unverified_SR_over_AUTHORED_tests_is_the_IMPL_rung
    summary: 1 failed in 0.32s  (restored: True)
F-arch-empty [project-trajectory/scripts/spine_rules.py] RED
    - return True
    + return False
    FAILED tests/test_acceptance_level.py::test_a_PLANNED_component_holds_the_ARCH_rung_open
    summary: 1 failed in 0.31s  (restored: True)
F-arch-unsettled [project-trajectory/scripts/spine_rules.py] RED
    - _caps(_maturity(r.get("Status"), CMP_MATURITY))
    + False
    FAILED tests/test_acceptance_level.py::test_a_PLANNED_component_holds_the_ARCH_rung_open
    summary: 1 failed in 0.31s  (restored: True)
F-arch-gap [project-trajectory/scripts/spine_rules.py] RED
    - or _standing_holds_rung(r.get("Standing"))
    + or False
    FAILED tests/test_acceptance_level.py::test_a_recorded_GAP_holds_the_ARCH_rung_open_however_mature_the_row_reads
    summary: 1 failed in 0.34s  (restored: True)
F-arch-unrecognized-standing [project-trajectory/scripts/spine_rules.py] RED
    - return text not in CMP_STANDING_CLEARS
    + return text == "has-gap"
    FAILED tests/test_acceptance_level.py::test_a_recorded_GAP_holds_the_ARCH_rung_open_however_mature_the_row_reads
    summary: 1 failed in 0.33s  (restored: True)
F-maturity-unrecognized [project-trajectory/scripts/spine_rules.py] RED
    - def _maturity(value, table, default=DRAFTED):
    + def _maturity(value, table, default=ACCEPTED):
    FAILED tests/test_acceptance_level.py::test_an_UNRECOGNIZED_maturity_value_reads_DRAFTED
    summary: 1 failed in 0.32s  (restored: True)
F-llreqs-missing [project-trajectory/scripts/spine_rules.py] RED
    - not llr_exempt(sr) and sr.get("SR-ID") not in llr_sr_refs for sr in srs
    + False for sr in srs
    FAILED tests/test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung
    summary: 1 failed in 0.32s  (restored: True)
F-llreqs-drafted [project-trajectory/scripts/spine_rules.py] RED
    - ) or any(is_drafted(r) for r in llrs):
    + ):
    FAILED tests/test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung
    summary: 1 failed in 0.32s  (restored: True)
F-llr-exempt [project-trajectory/scripts/spine_rules.py] RED
    - not llr_exempt(sr) and sr.get("SR-ID") not in llr_sr_refs for sr in srs
    + sr.get("SR-ID") not in llr_sr_refs for sr in srs
    FAILED tests/test_acceptance_level.py::test_an_LLR_EXEMPT_requirement_needs_no_LLR
    summary: 1 failed in 0.30s  (restored: True)
F-tests-missing [project-trajectory/scripts/spine_rules.py] RED
    - if any(sr.get("SR-ID") not in tc_refs for sr in srs) or any(
    + if any(False for sr in srs) or any(
    FAILED tests/test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung
    summary: 1 failed in 0.32s  (restored: True)
F-tests-drafted [project-trajectory/scripts/spine_rules.py] RED
    - is_drafted(r) for r in tcs
    + False for r in tcs
    FAILED tests/test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung
    summary: 1 failed in 0.33s  (restored: True)
F-child-own-rung [project-trajectory/scripts/spine_rules.py] RED
    - return STAGE_LLREQS
    + return STAGE_REQS
    FAILED tests/test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung
    summary: 1 failed in 0.34s  (restored: True)
F-boundary-outranks-arch [project-trajectory/scripts/spine_rules.py] RED
    - if boundary_incomplete(bifs, have_bifs) or assumption_incomplete(das, surs):
    + if (boundary_incomplete(bifs, have_bifs) and not arch_incomplete(cmps, have_cmps)) or assumption_incomplete(das, surs):
    FAILED tests/test_acceptance_level.py::test_BOUNDARY_outranks_ARCH_because_the_fold_takes_the_LOWEST_rung
    summary: 1 failed in 0.36s  (restored: True)
F-nondrafted-falls-to-impl [project-trajectory/scripts/spine_rules.py] RED
    - if evidence_passed:
    + if evidence_passed or any(str(r.get("Status")).lower() == "modified" for r in srs):
    FAILED tests/test_acceptance_level.py::test_the_MODIFIED_rung_RETIRED_and_took_no_successor
    FAILED tests/test_acceptance_level.py::test_NO_status_combination_reaches_the_RELEASE_rung
    summary: 2 failed in 0.38s  (restored: True)
F-release-only-evidence [project-trajectory/scripts/spine_rules.py] RED
    - if evidence_passed:
    + if evidence_passed or all(r.get("Status") == "Founded" for r in srs):
    FAILED tests/test_acceptance_level.py::test_the_RELEASE_rung_has_EXACTLY_ONE_PRODUCER_and_it_is_the_EVIDENCE_VERDICT
    summary: 1 failed in 0.33s  (restored: True)
F-settled-is-impl [project-trajectory/scripts/spine_rules.py] RED
    - return STAGE_IMPL
    + return STAGE_RELEASE
    FAILED tests/test_acceptance_level.py::test_a_settled_spine_is_the_IMPL_rung_and_the_top_rung_is_NOT_DERIVED
    FAILED tests/test_acceptance_level.py::test_NO_status_combination_reaches_the_RELEASE_rung
    summary: 2 failed in 0.38s  (restored: True)
F-maturity-every-enum: SKIPPED - an `old` does not occur exactly once in project-trajectory/scripts/spine_rules.py
P-llr-joins-sr-phase [project-trajectory/scripts/derive_stage.py] GREEN(!)
    - for label in {sr_phase[s] for s in cited if s in sr_phase}:
    + for label in {_phase_label(row)}:
    summary: 1 passed in 6.66s  (restored: True)
P-settled-excludes-drafts [project-trajectory/scripts/derive_stage.py] RED
    - _, settled_per_phase = _stage_map(spine, settled=True, evidence_passed=passed)
    + _, settled_per_phase = _stage_map(spine, settled=False, evidence_passed=passed)
    FAILED tests/test_derive_stage.py::test_ONE_drafted_row_does_not_drop_the_effective_stage
    summary: 1 failed in 6.33s  (restored: True)
P-sentinel-no-opinion [project-trajectory/scripts/kitlib/stage.py] RED
    - earned = [v for v in per_phase.values() if v != BELOW]
    + earned = [v for v in per_phase.values()]
    FAILED tests/test_derive_stage.py::test_a_draft_that_OPENS_A_NEW_PHASE_does_not_drop_it_either
    summary: 1 failed in 6.38s  (restored: True)
P-min-over-phases [project-trajectory/scripts/kitlib/stage.py] RED
    - low = min(earned, key=order)
    + low = max(earned, key=order)
    FAILED tests/test_derive_stage.py::test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them
    summary: 1 failed in 6.50s  (restored: True)
P-floored [project-trajectory/scripts/kitlib/stage.py] RED
    - return FLOOR, True
    + return BELOW, True
    FAILED tests/test_derive_stage.py::test_a_fresh_scaffold_reads_a_DEFINED_non_raising_selection_value
    summary: 1 failed in 5.49s  (restored: True)
P-check-drift [project-trajectory/scripts/derive_stage.py] RED
    - if cached_block == block:
    + if True:
    FAILED tests/test_derive_stage.py::test_check_detects_state_drift - Assertion...
    summary: 1 failed in 6.80s  (restored: True)
P-check-absent [project-trajectory/scripts/derive_stage.py] RED
    - return 1
    + return 0
    FAILED tests/test_derive_stage.py::test_check_on_an_ABSENT_file_asks_for_the_first_generation
    summary: 1 failed in 5.71s  (restored: True)
P-placeholder-not-stale [project-trajectory/scripts/derive_stage.py] RED
    - return 0
    + return 1
    FAILED tests/test_derive_stage.py::test_a_freshly_scaffolded_repo_PASSES_on_the_placeholder
    summary: 1 failed in 5.97s  (restored: True)
P-print-writes-nothing [project-trajectory/scripts/derive_stage.py] RED
    - return 0
    + return 1
    FAILED tests/test_derive_stage.py::test_print_answers_the_record_and_writes_nothing
    summary: 1 failed in 5.76s  (restored: True)
P-next-phase [project-trajectory/scripts/derive_stage.py] RED
    - return 0
    + return 1
    FAILED tests/test_derive_stage.py::test_next_phase_prints_max_plus_one - Asse...
    summary: 1 failed in 6.62s  (restored: True)
P-stale-says-why-on-stderr [project-trajectory/scripts/derive_stage.py] RED
    - file=sys.stderr,
    + file=sys.stdout,
    FAILED tests/test_derive_stage.py::test_check_detects_state_drift - Assertion...
    summary: 1 failed in 6.84s  (restored: True)
D-holds-at-or-below [project-trajectory/scripts/kitlib/authority.py] RED
    - return ladder.stage_ord(rung) <= ladder.stage_ord(dial)
    + return ladder.stage_ord(rung) < ladder.stage_ord(dial)
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Needs]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Boundary]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Reqs]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Arch]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-LLReqs]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Tests]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Impl]
    FAILED tests/test_acceptance_level.py::test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it[DevStg-Release]
    summary: 8 failed, 1 passed in 0.98s  (restored: True)
D-below-holds-none [project-trajectory/scripts/kitlib/authority.py] RED
    - return False
    + return True
    FAILED tests/test_acceptance_level.py::test_the_BELOW_dial_is_absolute_even_against_an_unreadable_stage
    summary: 1 failed in 0.37s  (restored: True)
D-unreadable-stage-held [project-trajectory/scripts/kitlib/authority.py] RED
    - return True
    + return False
    FAILED tests/test_acceptance_level.py::test_an_unreadable_stage_is_operator_held
    summary: 1 failed in 0.36s  (restored: True)
D-malformed-falls-back [project-trajectory/scripts/kitlib/authority.py] RED
    - return value.strip() if _is_dial(value) else MOST_HELD
    + return value.strip() if _is_dial(value) else stage.BELOW
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[-1]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[7]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[True]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[2]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[2.0]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[4]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[DevStg-Nope]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[arch]
    FAILED tests/test_acceptance_level.py::test_every_malformed_dial_falls_back_to_the_conservative_end[devstg-arch]
    summary: 10 failed in 0.92s  (restored: True)
D-final-review [project-trajectory/scripts/agent_policy.py] RED
    - return not isinstance(value, str) or value.strip().lower() != "off"
    + return isinstance(value, str) and value.strip().lower() == "always"
    FAILED tests/test_acceptance_level.py::test_final_review_defaults_to_HOLDING_and_reads_off
    summary: 1 failed in 0.42s  (restored: True)
D-complete-review-rate [project-trajectory/scripts/agent_policy.py] RED
    - if isinstance(n, int) and not isinstance(n, bool) and n > 0:
    + if isinstance(n, int) and not isinstance(n, bool):
    FAILED tests/test_acceptance_level.py::test_complete_review_modes_and_the_sampling_denominator
    summary: 1 failed in 0.43s  (restored: True)
D-unmapped-held [project-trajectory/scripts/agent_policy.py] RED
    - return True
    + return False
    FAILED tests/test_acceptance_level.py::test_operator_accepts_UNMAPPED_is_HELD_fail_safe
    summary: 1 failed in 0.38s  (restored: True)
D-spine-suffix-stem [project-trajectory/scripts/kitlib/authority.py] RED
    - stem = stem[: -len(".csv")] if stem.endswith(".csv") else stem
    + stem = stem
    FAILED tests/test_acceptance_level.py::test_operator_accepts_spine_is_DERIVED_and_fails_safe
    summary: 1 failed in 0.45s  (restored: True)
D-needs-at-needs-rung [project-trajectory/scripts/kitlib/authority.py] RED
    - return ladder.STAGE_NEEDS
    + return ladder.STAGE_REQS
    FAILED tests/test_acceptance_level.py::test_the_needs_file_is_accepted_at_the_needs_rung_by_both_predicates
    summary: 1 failed in 0.38s  (restored: True)
D-predicates-agree [project-trajectory/scripts/agent_policy.py] RED
    - return True
    + return registry != "assets"
    FAILED tests/test_rule_sync.py::test_the_two_held_status_predicates_agree_by_value
    summary: 1 failed in 0.61s  (restored: True)
P-llr-joins-sr-phase-wide [project-trajectory/scripts/derive_stage.py] RED
    - for label in {sr_phase[s] for s in cited if s in sr_phase}:
    + for label in {_phase_label(row)}:
    FAILED tests/test_derive_stage.py::test_this_repo_s_committed_stage_is_current
    FAILED tests/test_derive_stage.py::test_the_stage_map_places_the_case_itself
    FAILED tests/test_spine_rules.py::test_meta_repo_phases_match_an_independent_derivation
    summary: 3 failed, 100 passed in 177.11s (0:02:57)  (restored: True)
F-maturity-every-enum [project-trajectory/scripts/spine_rules.py] RED
    - "founded": FOUNDED,
    + }
    - }
    + 
    FAILED tests/test_acceptance_level.py::test_every_declared_registry_enum_value_has_a_maturity_mapping
    summary: 1 failed in 0.39s  (restored: True)
D-dispatcher-surfaces-on-either-hold [project-trajectory/scripts/dispatch.py] RED
    - return "surface" if (operator_held or acceptance_held) else "exclusive"
    + return "surface" if operator_held else "exclusive"
    FAILED tests/test_acceptance_level.py::test_the_dispatcher_seam_surfaces_on_EITHER_hold
    summary: 1 failed in 0.45s  (restored: True)
D-bare-integer-names-migrator [project-trajectory/scripts/agent_policy.py] RED
    - ordinal = type(value) is int and 0 <= value <= 4
    + ordinal = False
    FAILED tests/test_acceptance_level.py::test_a_retired_ORDINAL_is_refused_and_held_never_translated[0]
    FAILED tests/test_acceptance_level.py::test_a_retired_ORDINAL_is_refused_and_held_never_translated[1]
    FAILED tests/test_acceptance_level.py::test_a_retired_ORDINAL_is_refused_and_held_never_translated[2]
    FAILED tests/test_acceptance_level.py::test_a_retired_ORDINAL_is_refused_and_held_never_translated[3]
    FAILED tests/test_acceptance_level.py::test_a_retired_ORDINAL_is_refused_and_held_never_translated[4]
    summary: 5 failed in 0.66s  (restored: True)
D-shipped-default-surfaces-gate [project-trajectory/scripts/dispatch.py] RED
    - if kind in ("acceptance", "gate"):
    + if kind in ("acceptance",):
    FAILED tests/test_acceptance_level.py::test_the_shipped_default_holds_a_stage_advance
    summary: 1 failed in 0.52s  (restored: True)
P-write-run-exit-0 [project-trajectory/scripts/derive_stage.py] RED
    - return 0
    + return 1
    FAILED tests/test_derive_stage.py::test_write_then_check_roundtrips - Asserti...
    summary: 1 failed in 7.01s  (restored: True)
P-current-record-exit-0 [project-trajectory/scripts/derive_stage.py] RED
    - return 0
    + return 1
    FAILED tests/test_derive_stage.py::test_write_then_check_roundtrips - Asserti...
    summary: 1 failed in 7.39s  (restored: True)
```

### 8.3 Commit 3 (LLR-603 and TC-719)

```
J-adjudication-first [project-trajectory/scripts/dispatch.py] RED
    - return sorted(ready_kinds, key=lambda wk: wk[1] != "adjudication")
    + return list(ready_kinds)
    FAILED tests/test_loop_order.py::test_judgement_first_is_a_STABLE_partition_not_a_sort
    summary: 1 failed in 0.33s  (restored: True)
J-stable-not-a-sort [project-trajectory/scripts/dispatch.py] RED
    - return sorted(ready_kinds, key=lambda wk: wk[1] != "adjudication")
    + return sorted(ready_kinds, key=lambda wk: (wk[1] != "adjudication", wk[1]))
    FAILED tests/test_loop_order.py::test_judgement_first_is_a_STABLE_partition_not_a_sort
    summary: 1 failed in 0.31s  (restored: True)
J-adjudication-order-kept [project-trajectory/scripts/dispatch.py] RED
    - return sorted(ready_kinds, key=lambda wk: wk[1] != "adjudication")
    + return sorted(ready_kinds, key=lambda wk: (wk[1] != "adjudication", wk[1] == "adjudication" and -int(wk[0][3:])))
    FAILED tests/test_loop_order.py::test_judgement_first_is_a_STABLE_partition_not_a_sort
    summary: 1 failed in 0.32s  (restored: True)
J-admits-ahead-of-spine [project-trajectory/scripts/dispatch.py] RED
    - ready_kinds = _judgement_first(ready_kinds)
    + ready_kinds = list(ready_kinds)
    FAILED tests/test_loop_order.py::test_an_adjudication_row_outranks_a_spine_work_item
    summary: 1 failed in 0.31s  (restored: True)
J-never-past-a-held-stop [project-trajectory/scripts/dispatch.py] RED
    - if surfaced and not keep_nondependent:
    + if surfaced and not keep_nondependent and ready_kinds[0][1] != "adjudication":
    FAILED tests/test_loop_order.py::test_judgement_first_does_not_smuggle_work_past_an_operator_held_stop
    summary: 1 failed in 0.31s  (restored: True)
J-rank-table-not-renumbered [project-trajectory/scripts/schedule.py] RED
    - "spine": 0,
    + "spine": 1,
    - "adjudication": 1,
    + "adjudication": 0,
    FAILED tests/test_loop_order.py::test_the_ruled_rank_table_is_NOT_renumbered_to_achieve_it
    summary: 1 failed in 0.31s  (restored: True)
```

### 8.4 The coordinator's ruling (section 10.1)

The breakage reads the drafted-requirement hold only when every need is
cited, which moves the need-coverage hold ahead of it; it was run twice
(before and after the test's docstring changed), red both times.

```
R-coverage-after-drafted-requirement [project-trajectory/scripts/spine_rules.py] RED
    - if any(is_drafted(r) for r in srs):
    + if any(is_drafted(r) for r in srs) and all(u in sn_cited_ids(srs) for u in sn_ids):
    FAILED tests/test_acceptance_level.py::test_the_COVERAGE_hold_is_read_after_the_DRAFTED_REQUIREMENT_hold
    summary: 1 failed in 0.55s  (restored: True)
R-coverage-after-drafted-requirement [project-trajectory/scripts/spine_rules.py] RED
    - if any(is_drafted(r) for r in srs):
    + if any(is_drafted(r) for r in srs) and all(u in sn_cited_ids(srs) for u in sn_ids):
    FAILED tests/test_acceptance_level.py::test_the_COVERAGE_hold_is_read_after_the_DRAFTED_REQUIREMENT_hold
    summary: 1 failed in 0.37s  (restored: True)
```

### 8.5 Review round 1: the fall-through's order

One breakage per adjacent pair of holds, each letting the later hold win
where both apply.

```
O-needs-before-boundary [project-trajectory/scripts/spine_rules.py] RED
    - if any(u in sn_draft for u in sn_ids) or not sn_ids:
    + if (any(u in sn_draft for u in sn_ids) or not sn_ids) and not boundary_incomplete(bifs, have_bifs):
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.33s  (restored: True)
O-boundary-before-drafted-requirement [project-trajectory/scripts/spine_rules.py] RED
    - if boundary_incomplete(bifs, have_bifs) or assumption_incomplete(das, surs):
    + if (boundary_incomplete(bifs, have_bifs) and not any(is_drafted(r) for r in srs)) or assumption_incomplete(das, surs):
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.33s  (restored: True)
O-boundary-before-need-coverage [project-trajectory/scripts/spine_rules.py] RED
    - if boundary_incomplete(bifs, have_bifs) or assumption_incomplete(das, surs):
    + if (boundary_incomplete(bifs, have_bifs) and all(u in sn_cited_ids(srs) for u in sn_ids)) or assumption_incomplete(das, surs):
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.32s  (restored: True)
O-need-coverage-before-partition [project-trajectory/scripts/spine_rules.py] RED
    - u not in sn_cited_ids(cited_srs if cited_srs is not None else srs)
    + u not in sn_cited_ids(cited_srs if cited_srs is not None else srs) and not arch_incomplete(cmps, have_cmps)
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.34s  (restored: True)
O-partition-before-design-rows [project-trajectory/scripts/spine_rules.py] RED
    - if arch_incomplete(cmps, have_cmps):
    + if arch_incomplete(cmps, have_cmps) and llrs:
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.36s  (restored: True)
O-design-rows-before-test-cases-missing [project-trajectory/scripts/spine_rules.py] RED
    - not llr_exempt(sr) and sr.get("SR-ID") not in llr_sr_refs for sr in srs
    + not llr_exempt(sr) and sr.get("SR-ID") not in llr_sr_refs and tcs for sr in srs
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.36s  (restored: True)
O-design-rows-before-test-cases-drafted [project-trajectory/scripts/spine_rules.py] RED
    - ) or any(is_drafted(r) for r in llrs):
    + ) or (any(is_drafted(r) for r in llrs) and not any(is_drafted(r) for r in tcs)):
    FAILED tests/test_acceptance_level.py::test_the_fall_through_reads_its_holds_in_ORDER
    summary: 1 failed in 0.36s  (restored: True)
```

## 9. Where this build departs from the plan

1. **LLR-186's texts are this build's, not the plan's §4.3.** The plan's
   "the fall-through returns the lowest unfinished rung" is not what the
   code does in one corner (section 3; ruled to the code in 10.1, so
   LLR-186 states the rule with its exception); its arch clause claimed an empty
   partition with no test driving it, and its needs clause claimed "no
   real requirements" where the coverage arm hid that hold's breakage. Two
   assertions were added to `tests/test_acceptance_level.py` so both
   clauses are driven (F-arch-empty, F-no-requirement); they passed on the
   unchanged code, as an assertion over existing behaviour does, and the
   breakages show them red.
2. **LLR-186 changed in commit 1 as well as commit 2.** TC-050's tests
   drive three clauses LLR-186 did not state (the loader's refusal, the
   derived phase's rule, no modified counter); they went into LLR-186 in
   the commit that re-pointed TC-050, so the case never exceeded its row at
   any commit. Commit 2 added the fall-through.
3. **"Re-uses their rung predicates and fall-through rather than restating
   them"** became "reads every stage through the spine rules' one rung
   fall-through": by D2 the row now states the fall-through, so the "rather
   than restating" half would contradict the row's own text; the
   one-place-in-code reason stays in the rationale ("keeping the rung
   fall-through in one place").
4. **TC-050, TC-151, LLR-603 and TC-719 texts are this build's.** The plan's
   TC-151 missed clauses its module asserts (review lesson 1); its LLR-603
   stated where the partition sits ("before the surface-versus-dispatch
   split"), which no test can observe, rather than what it does.
5. **The RESYNC entry is in §3/§4's run, anchored at `eb5560a34`** (the
   branch's base after the WI-1039 merge), not at the plan's `21be081b9`;
   the check requires the change's base.
6. **The smoke tier** is 4148 at the base (WI-1039), not the plan's 4401.
   The build's three commits added no test function (two assertions inside
   existing tests); the coordinator's ruling and review round 1 each added
   one, so the final tree's tier is 4150 of `max-tests = 4315`, no re-stamp
   owed. Collect-only on the final tree:
   `4150/9466 tests collected (5316 deselected) in 6.86s`.
   <!-- fig: cmd="python -m pytest -q -m smoke --collect-only -p no:cacheprovider" rev="the review-round-1 fix commit's tree" -->

## 10. The coordinator's rulings, and findings outside this row

### 10.1 LLR-157's "lowest unfinished rung": ruled to the code

**Ruled to the code by the coordinator, applied in `dc67ccb76`.** LLR-186 now
states the rule with its exception ("Where several holds apply, the
fall-through returns the lowest rung any of them names, so a boundary hold
outranks an architecture hold, except that the need-coverage hold is read
only after the drafted-requirement hold: a drafted requirement beside an
accepted need that no requirement cites reads DevStg-Reqs."), TC-151's
method and expected state the corner, and the drafted test below is in
`tests/test_acceptance_level.py` (TC-151 by the module tag), red under
R-coverage-after-drafted-requirement (section 8.4). The coordinator's
reason: SR-139's fallback rule covers unreadable or out-of-range inputs, not
this valid state, so no requirement demands the lowest rung here. It is a
MEANING change for the sitting, inside LLR-186's amendment already owed.

As held before the ruling: the clause the plan carries into LLR-186 is one
the code does not do in one corner. Drafted text: *"Where several holds apply, the
fall-through returns the lowest rung any of them names, save that the
need-coverage hold is read only after the drafted-requirement hold, so a
drafted requirement beside an accepted need no requirement cites reads
DevStg-Reqs."* Drafted test, not in the repository (for
`tests/test_acceptance_level.py`, TC-151):

```python
def test_the_COVERAGE_hold_is_read_after_the_DRAFTED_REQUIREMENT_hold():
    drafted = dict(SR, Status="Drafted")
    assert _stage(srs=(drafted,), sn_ids=("SN-001", "SN-002")) == dg.STAGE_REQS
    assert _stage(sn_ids=("SN-001", "SN-002")) == dg.STAGE_NEEDS
```

The other way was to move the coverage arm in the code, a behaviour change
outside this row; the coordinator ruled the text to the code instead.

**Review round 1 (Sol) found a second exception**: the boundary hold is also
read before the need-coverage hold, so an adopted, empty boundary frame
beside an uncited accepted need reads DevStg-Boundary with no drafted
requirement. The coordinator ruled that LLR-186 state the order in which the
fall-through reads its holds, the first that applies winning, as the code
does, instead of "the lowest rung, except ...". LLR-186 and TC-151 now state
that order; `test_the_fall_through_reads_its_holds_in_ORDER` holds one
fixture per adjacent pair (Sol's corner among them), each red under its
breakage (section 8.5). The order covers the holds LLR-186 states; the
first-acceptance tiers' holds (stakeholders with the needs, assumptions and
surrogates with the boundary) are LLR-241's and read at those two steps.

Sections 10.2 to 10.4 are noted by the coordinator for later rows, not this
row's.

### 10.2 SR-049's pending-amendment count (noted for later rows, not this row's)

SR-049 asks for "the pending-amendment count carried beside the draft count";
the stage record carries a draft count and, since the retired status went,
no amendment count (TC-050's meta test asserts the record has no modified
counter, and LLR-186 now says so). Pending amendments surface as snapshot
drift on the acceptance brief and the open-items page instead. Whether
SR-049's clause is met by that, or is a gap, is a requirement question this
row does not settle.

### 10.3 The evidence-gap routing has no live row (noted for later rows, not this row's)

LLR-159's clause that a census line routes to an adjudication row with a
breadth-estimated tier retires with no successor: LLR-188 states the census,
not the mint. The code still ships it and six tests in
`tests/test_loop_order.py` drive it; after TC-154's retirement those tests
are tagged only by TC-155's module-wide tag, which states the queue-conflict
check (review lesson 5). D5 leaves the evidence-gap rung to a later row; that
row should take these six tests.

### 10.4 Module-wide tags that claim other cases' tests (noted for later rows, not this row's)

TC-141 (module tag in `tests/test_spine_rules.py`) and TC-155 (in
`tests/test_loop_order.py`) still claim every test of their modules,
including TC-050's, TC-455's, TC-719's and TC-183's. They were left
untouched so they do not churn, as the plan chose. In TC-151's module,
`test_the_clean_close_sample_is_DETERMINISTIC` asserts nothing about the
code (its call ends `== [] or True` and its set is computed in the test), so
TC-151 states no clause for it (review lesson 2).

### 10.5 A dial naming the terminal rung holds it, against SR-139 (ruled by the coordinator: a separate row)

Review round 1 (Sol) set TC-151's "every dial holds exactly the rungs at or
below it" against SR-139's acceptance criteria ("cumulative, strictly-less-than
the stage"; "the terminal stage rung is held by no level, the end-of-run hold
being its own dial"). The code: a dial naming DevStg-Release is legal (no
refusal), reads back as itself, and holds DevStg-Release and every rung
below; the shipped template declares exactly that dial. Driven in memory on
this branch: with `operator_accepts_through = "DevStg-Release"`, the dial
reads `DevStg-Release`, the configuration refusals are `[]`, and the held
answer is `True` for DevStg-Release and for DevStg-Impl. The tests asserting
it are `test_every_legal_dial_reads_back_as_ITSELF` (every ladder rung,
DevStg-Release included), `test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it`
and `test_the_top_two_rungs_are_held_by_the_TOP_OF_THE_RETIRED_DIAL_ALONE`.
So the code holds the terminal rung at the top dial, which SR-139's criteria
say no level does.

**Ruled by the coordinator: TC-151 states no clause on the top dial. The code
against SR-139's terminal-rung clause is a separate row filed on trunk. The
three tests stay under TC-151's module tag, a known lesson-5 exception until
that row rules.** The three are `test_every_legal_dial_reads_back_as_ITSELF`,
`test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it` and
`test_the_top_two_rungs_are_held_by_the_TOP_OF_THE_RETIRED_DIAL_ALONE`.
Applying the ruling found two more tests in the module that assert the top
dial's holding, and they stand in the same exception:
`test_each_RETIRED_level_holds_exactly_what_DIAL_HOLDS_held` (its level 4 is
the top dial, holding DevStg-Impl and DevStg-Release) and
`test_the_shipped_default_holds_a_stage_advance` (the top dial holds
DevStg-Release, so a gate row surfaces). TC-151's dial clauses now read "each
legal dial below the top one", "each retired level below the top", "no
retired level below the top holds either of the top two rungs, and a dial at
DevStg-Impl holds that rung and not DevStg-Release" and "where a stage advance
is held, a gate row surfaces at admission"; the code and all five tests are
unchanged.

## 11. The standing no-code list

Before (at `eb5560a34`): 15 tokens over 4 rows. LLR-050 (3), LLR-157 (3),
LLR-159 (6), LLR-187 (3). After each commit: 12 (LLR-157, LLR-159,
LLR-187), 9 (LLR-159, LLR-187), 3 (LLR-187 alone, WI-1105's). No row this
branch touched or minted carries one; LLR-187, LLR-188 and TC-183 were not
touched.

## 12. The sitting

One automated adjudication sitting after the merge, every row on a released
rung (`operator_accepts_through` holds DevStg-Boundary and below):

- **Retirements (4):** LLR-050 (successor LLR-186), LLR-157 (LLR-186),
  LLR-159 (LLR-603), TC-154 (TC-719).
- **Amendments (3):** LLR-186 (detail, rationale; test_refs traced), TC-050
  (verifies, method, expected; evidence traced), TC-151 (verifies, method,
  expected).
- **First acceptances (2):** LLR-603 and TC-719, together (parent-first).

**A dry measure of its size.** The combined brief composed in process on
this branch's final tree (`adjudicate_brief.compose` over a stand-in row
whose `Adjudicates` names the nine rows above as `amendment:` and
`first-acceptance:` scopes; nothing written to the repository) is
147,752 characters after review round 1 (147,378 after the coordinator's
ruling, 146,918 before it), one
sitting well under the plan's estimate of about
173K; the amendment section lists LLR-050, LLR-157, LLR-159 and TC-154 as
removed from the live registry. The sitting itself composes
on trunk after the merge, so its count may differ by what trunk carries
then.
<!-- fig: cmd="python D:/rt1104/dry_brief.py (adjudicate_brief.compose, brief=combined, the nine scopes)" rev="the review-round-1 fix commit's tree" -->
