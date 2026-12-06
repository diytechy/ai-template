+++
id = "WI-1104"
title = "Re-cut the three design rows the no-code rewrite cannot keep: LLR-050, LLR-157 and LLR-159 with their cases"
workstream = "requirements"
specref = ""
sr_refs = ["SR-049", "SR-139", "SR-148"]
needs = ["WI-1028"]
buildtier = "medium"
safety_class = "spine"
priority = 3
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1104` (trunk `refactor_again` merged in at `34d85dcd7`,
base `eb5560a34`) from the single plan `docs/plans/WI-1104/plan.md` (by the
Antigravity CLI planner) and the coordinator's answers D1 to D5 at its end.
The build record, [docs/plans/WI-1104/record.md](../../../plans/WI-1104/record.md),
holds every row's accepted and new text, the clause-by-clause accounting
with each clause's driving test and breakage, the runs themselves, the
departures from the plan and the coordinator's ruling on the one clause
the build held.

Commits: `620836999` (LLR-050 and TC-050), `f91a1adc6` (LLR-157, TC-151 and
LLR-186), `4a3756a68` (LLR-159 and TC-154 split into LLR-603 and TC-719),
`a0a85c03f` (the record), then this close-out.

**Done-when 1.** `retire.py` retired LLR-050 with LLR-186 as successor, its
reason naming LLR-186 and LLR-185 as the rows carrying its principle and
LLR-118, LLR-147 and LLR-148 as its live siblings under SR-049. TC-050 (D1)
is re-pointed to SR-049 and LLR-186, its method and expected restated in
contract terms over the six stage-derivation tests now tagged to it per
function in `tests/test_spine_rules.py`; LLR-186 gained the three clauses
those tests drive (the loader's refusal of an unparseable needs registry,
the derived phase's rule, no modified counter).

**Done-when 2.** `retire.py` retired LLR-157 with LLR-186 as successor (D2).
Every obligation the code still enforces is stated in LLR-186 in rung
vocabulary: each hold and its rung, a missing or drafted child at its own
rung, a boundary hold over an architecture hold, the frame applies-when, an
unrecognized maturity read as drafted, a settled spine at DevStg-Impl
whatever its non-drafted statuses, and DevStg-Release only through the
harness's test-evidence verdict; LLR-157's reason for the missing-child rule
is in LLR-186's rationale. TC-151 verifies SR-139, LLR-155 and LLR-186 only,
its text restated to every clause its module's tests assert. LLR-157's
"returns the LOWEST unfinished tier", which the code does not do in one
corner, was held and then ruled to the code by the coordinator (record
§10.1); at review round 1 the rule became the order the code reads its holds
in: LLR-186 and TC-151 state that order (drafted or absent needs and no
requirement, then the boundary frame, a drafted requirement, an uncited
accepted need, the component partition, design rows, test cases; the first
that applies wins), driven by
`test_the_COVERAGE_hold_is_read_after_the_DRAFTED_REQUIREMENT_hold` and
`test_the_fall_through_reads_its_holds_in_ORDER` (one fixture per adjacent
pair), each red under its breakage. Two assertions were added to `tests/test_acceptance_level.py`
so LLR-186's empty-partition and no-requirement clauses are each driven.

**Done-when 3.** LLR-159's live admission partition is stated alone in
LLR-603 (minted `Drafted`, under SR-148) with its case TC-719 (minted
`Drafted`, verifying SR-148 and LLR-603, the four tests in
`tests/test_loop_order.py` tagged to it); `retire.py` retired LLR-159
(successor LLR-603) and TC-154 (successor TC-719). The dead evidence-gap
clause retired with LLR-159; the census's live half stays LLR-188's (D5).
D4: the `Implements:` lines in `dispatch.py` and `census.py` moved off
LLR-159 (comment-only RESYNC entry, `[since eb5560a34]`), and IF-124's notes
read LLR-167 for the slip.

**Done-when 4.** No row touched or minted carries a no-code token: the
standing list went 15 tokens over 4 rows (LLR-050, LLR-157, LLR-159, LLR-187)
to 3 over LLR-187 alone (WI-1105's). Each amended or minted row was checked
against the three row rules and the five review lessons (record §§2, 4, 5,
6). `trace.py --root . --strict` and `check_trajectory.py --root . --strict`
are clean (below).

**Red first.** Every clause of LLR-186, LLR-603, TC-050 and TC-719, and
each of TC-151's clause groups, was shown red by a one-line breakage of the
code its test drives, the file restored byte for byte after each run (80
runs, 77 red and the three below green, record §8; two of them for the
ruling and seven for review round 1). For example:

```
J-admits-ahead-of-spine [project-trajectory/scripts/dispatch.py] RED
    - ready_kinds = _judgement_first(ready_kinds)
    + ready_kinds = list(ready_kinds)
    FAILED tests/test_loop_order.py::test_an_adjudication_row_outranks_a_spine_work_item
    summary: 1 failed in 0.31s  (restored: True)
F-arch-empty [project-trajectory/scripts/spine_rules.py] RED
    - return True
    + return False
    summary: 1 failed in 0.31s  (restored: True)
```

Three single-guard breakages stayed green and are recorded, not hidden: the
needs-registry refusal in each loader is guarded twice (the stakeholder tier
reads the same file), so removing one guard is invisible and removing both
is red; and TC-181's per-phase test cannot see a design row leave its
requirement's phase, which TC-050's meta-repository test does.

**Tests run** (`-n 6`, `--basetemp` under `D:/rt1104/pt`):

- Commit 1: `test_spine_rules`, `test_derive_stage`, `test_retire`,
  `test_no_code_row_text`, `test_no_code_row_text_git`, `test_trace`,
  `test_trace_rules`: `1 failed, 250 passed, 1 skipped in 139.24s` (the
  failure `test_this_repo_s_committed_stage_is_current`, the generated stage
  record before the regeneration), then after `trunk_step.py --regen`:
  `1 passed in 0.30s`.
- Commit 2: `test_acceptance_level`, `test_rule_sync`, `test_spine_rules`,
  `test_derive_stage`, `test_kitlib_ladder`, `test_kitlib_stage`,
  `test_stage_ladder`, `test_stage_ladder_driven`, `test_retire`,
  `test_no_code_row_text`, `test_no_code_row_text_git`, `test_trace`,
  `test_trace_rules`: `471 passed, 1 skipped in 261.78s`.
- Commit 3: `test_loop_order`, `test_dispatch_admission`, `test_dispatch`,
  `test_intake`, `test_retire`, `test_no_code_row_text`,
  `test_no_code_row_text_git`, `test_resync_pack`, `test_dogfood_sync`,
  `test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_smoke_budget`, `test_trace`,
  `test_check_resync`, `test_check_resync_git`, `test_spine_rules`,
  `test_derive_stage`, `test_acceptance_level`, and every other importer of
  `dispatch.py` and `census.py` (`test_agent_loop_review_gate`,
  `test_blackout_window`, `test_evidence_partition`,
  `test_expected_failure_lane`, `test_gen_trajectory_pending`,
  `test_id_landing`, `test_loop_provenance`, `test_process_config`,
  `test_requirement_tree`, `test_rule_sync`, `test_session_stdin`,
  `test_traj_panels`, `test_accounts`, `test_adjudicator_token`,
  `test_commit_check_failure_cap`, `test_coordinator_adjudicate`,
  `test_session_keep`): `1718 passed, 2 skipped in 1253.34s (0:20:53)`.
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=141 LLR=386
  TC=466 orphans=0 integrity=0 ... drafts=2 ...`.
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1107 work item(s), 985 done (89%), 37 cancelled, graph acyclic).`
- `scripts/check_resync.py`: `check_resync: OK, 2 shipped path(s) changed;
  entry anchored at eb5560a34a1552d20647db193862076925544560`.
- `check_docs.py --root .`: `check_docs: OK - ... 0 broken.`
- `run_menu.py smoke`, once, on the close-out tree: exit 0; `4145 passed, 3 skipped, 14 warnings in 62.60s (0:01:02)`, `smoke budget: CPU 490.2 s vs 540 s cpu-seconds; wall 63.5 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> within` (that run's membership was 4148). The coordinator's ruling and review round 1 then added one test function each to `tests/test_acceptance_level.py`; collect-only on the final tree: `4150/9466 tests collected (5316 deselected) in 6.86s`, 4150 of `max-tests = 4315`, no re-stamp owed.

**Acts owed for automated adjudication** (one sitting after the merge; every
row sits on a rung `operator_accepts_through` releases):

- Retirements, briefed as removals: LLR-050 (successor LLR-186), LLR-157
  (LLR-186), LLR-159 (LLR-603), TC-154 (TC-719).
- Amendments of `Accepted` rows: LLR-186 (Detail, Rationale; TestRefs
  traced), TC-050 (Verifies, Method, Expected; Evidence traced), TC-151
  (Verifies, Method, Expected).
- First acceptances, together under the parent-first rule: LLR-603 and
  TC-719.

A dry composition of that combined brief on this branch's tree measures
147,752 characters after review round 1 (147,378 after the ruling,
146,918 before it; record §12; the
plan estimated about 173K).

**Review round 1:** Sol three MINORs, Neon low three MINORs (the same as
Sol's third); fixed in `744b8aad4`. (1) LLR-186's lowest-rung claim had a
second exception (an empty boundary frame beside an uncited accepted need
reads DevStg-Boundary): LLR-186 and TC-151 now state the order the
fall-through reads its holds in, with one fixture per adjacent pair, each red
under its breakage. (2) TC-151's dial clause against SR-139: a dial naming
DevStg-Release is legal and holds that rung, against SR-139's criteria; ruled
by the coordinator: TC-151's dial clauses narrowed to the dials below the top
one, no claim on the top dial (`057e4f945`), the code and its five tests
unchanged as a known lesson-5 exception, and SR-139's amendment to the code
filed on trunk as WI-1114 (record §10.5). (3) The smoke-membership
prose is corrected (4150 of 4315 on the final tree). After the fix:
`tests/test_acceptance_level.py` with `tests/test_rule_sync.py`:
`162 passed in 4.48s`; `trace.py --root . --strict` exit 0;
`check_trajectory.py --root . --strict`: `check_trajectory: clean (1107 work
item(s), 986 done (89%), 37 cancelled, graph acyclic).`

**Review round 2** (narrow, over `dc67ccb76..057e4f945`): Sol one MINOR,
Neon low two, all the same stale account of the ruling above in this
Deliverable and the log fragment; fixed in the commit after `057e4f945`.

**Noted by the coordinator for later rows, not this row's** (record §10.2 to
§10.5): SR-049's pending-amendment count has no carrier on the stage record;
the evidence-gap routing has no live row and its six tests sit under TC-155's
module tag; module-wide tags claim other cases' tests, and one test in
TC-151's module asserts nothing; and a dial naming DevStg-Release holds that
rung against SR-139's terminal-rung clause, a separate row filed on trunk:
TC-151 states no clause on the top dial, and the five tests asserting the top
dial's holding stay under its module tag, a known lesson-5 exception until
that row rules.

## Context

Filed on trunk on 2026-12-02 by the queue drill's coordinator at the merge
of WI-1028's slice 1 (F-8), as that row's Done-when 4 and the coordinator's
answer D6 require: a row that no longer fits the design is left as it is by
F-8's rewrite and filed as its own re-cut row (PROCESS.md §5's re-cut: retire
and mint, `retire.py`). F-8's plan (the specref, section 5) found three:

- **LLR-050** (under SR-049, verified by TC-050) says it holds retired
  content "recorded rather than deleted ... it asserts nothing live". It
  predates `retire.py`, names deleted gate functions, and its obligation is
  carried by LLR-185 and LLR-186.
- **LLR-157** (under SR-139, verified with LLR-155 by TC-151) states three
  retired mechanisms: numeric stages, the retired `Modified` status checked
  first, and a regular expression in a deleted gate file. It cannot be
  rewritten keeping every obligation.
- **LLR-159** (under SR-148, verified by TC-154) joins a live admission
  partition to an evidence-gap census that names the retired `Modified`
  status and calls itself structurally dead in a conformant repository.

## Scope answers

- **S1.** Three re-cuts, each able to land on its own (LLR-050 with TC-050
  under SR-049; LLR-157 with TC-151 under SR-139; LLR-159 with TC-154 under
  SR-148), kept in one row on purpose: one plan reads the retired stage
  and gate machinery once, and one sitting judges the three together. On
  the branch they land in that order, each in its own commit.
- **S2.** No new authority.
- **S3.** The plan settles, per row: retire LLR-050 and re-point or retire
  TC-050; retire LLR-157, folding any surviving obligation (rung ordering)
  into the row that holds it (LLR-184 or LLR-186), and amend TC-151; split
  LLR-159 so its live admission partition stays in an accepted row and its
  dead census is retired, with TC-154 following. Each choice is checked
  against the code.
- **S4.** `single`: three re-cuts whose obligations must be traced into
  their surviving homes.
- **S5.** No new state or boundary. New design or case ids only if a split
  needs one (the build's range is set at its launch); retirements through
  `retire.py`. Every retired, minted or amended row goes to a sitting.
- **S6.** `needs` WI-1028: folding LLR-157's surviving obligation reaches
  LLR-184 or LLR-186, which F-8's later slices rewrite (their code names),
  so this row builds after F-8 closes, on the rewritten text.

Critiqued 2026-12-02 (Sol one MINOR, S1; Neon low a MAJOR, S6, and the same
MINOR; all adopted above; `docs/reviews/2026-12-02-scope-critiques/WI-1104.md`).

## Done-when

- [x] LLR-050 is retired with `retire.py`, naming the rows that carry its
      principle; TC-050 is retired or re-pointed to a row it verifies.
- [x] LLR-157 is retired; any obligation it still carried that the code
      enforces is stated in the row that holds it, and TC-151 verifies only
      live rows, its text matching.
- [x] LLR-159's live admission partition is stated in an accepted or
      `Drafted` row with its case, and its dead evidence-gap clause is
      retired; TC-154 follows.
- [x] Every row touched passes the no-code check and the three row rules;
      `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists each retirement, mint and amendment for the sitting.
