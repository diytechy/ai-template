+++
id = "WI-1113"
title = "This repo's test tiers move onto the template's opt-in smoke marks, and the smoke budget's bookkeeping retires (B3)"
workstream = "process"
sr_refs = []
needs = ["WI-1111"]
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 8
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1113` from `c1c09f8e3` in the plan's four ordered commits,
each green on its own with the hooks on: `5526177b2` (the opt-in marks, the
static tier reader, both `pytest.ini` files, the guards, the tier rule's
`full` token with its RESYNC entry, LLR-260 and TC-255), `3ab3e8d5d` (the
retirements, TC-374 with its moved test, the twelve `Full` cases and TC-431,
the comment cleanup), `fddf94006` (the prose and the byte re-stamps), and
this close-out. The [build record](../../../plans/WI-1113/record.md) holds the
checks per commit with their summary lines, the red-first run, the breakage
proofs, the collection diff and the grep; the departures from the
[plan](../../../plans/WI-1113/plan.md) are its first section.

**Done-when, item by item.**

1. *Tiers as the template's.* The root `pytest.ini` keeps the shipped
   template's four markers (`slow` retired, D3); `tests/conftest.py` has no
   `SLOW_MODULES` and no tier marking: `smoke_tier_for` reads a module's
   module-level `pytestmark` statically and answers `smoke` or `full`, and the
   collection hook adds only the `canary` mark. A test is `smoke` only when
   its module is marked; an unmarked test runs in the full tier.
2. *The rule, applied and stated.* D1's rule, in its forward wording, is
   stated beside the marker in the root `pytest.ini`. It was applied from the
   live registry by a script (`D:/rt1113/mark_smoke.py`, quoted in the
   record): live `Smoke` cases cite 121 test modules; 88 light ones are
   marked, plus the partition guard, 89 in all; 33 stay unmarked as heavy (the
   list below). Every accepted `Smoke` case keeps smoke-tier evidence: the
   evidence-join guard passes over the live registry, its seven `Full`
   advisories being TC-024, TC-025, TC-035, TC-036, TC-055, TC-059 and TC-091.
   No `tier` cell changed.
3. *LLR-260 and TC-255 amended* to the opt-in binding and the tier names
   smoke and full, text only, with no code names; listed below for the
   sitting.
4. *The bookkeeping is gone, and no reader remains.* Deleted:
   `scripts/check_smoke_budget.py`, `tests/test_smoke_budget.py`,
   `tests/test_check_smoke_budget.py`, `tests/test_smoke_budget_meter.py`;
   `docs/stack.ini` `[smoke-budget]` (its history stays in git at
   `c1c09f8e3`); the budget step in `[run] smoke` (now the lints, then
   `python -m pytest -q -n auto -m smoke`) and in `[run] audit` (now the
   ruled-cover report alone); the CI `smoke-budget` job; and, at review
   round 1 by the coordinator's ruling, the shipped job module's two
   accounting helpers (`create_joined_job`, `job_cpu_seconds`), whose only
   caller was the budget step, with their two tests. `git grep -n -E
   "SLOW_MODULES|smoke-budget|smoke_budget|max-tests|check_smoke_budget" --
   tests/ scripts/ project-trajectory/scripts/ conftest.py pytest.ini
   project-trajectory/pytest.ini docs/stack.ini docs/process.toml .github/
   CLAUDE.md .claude/ .agents/ project-trajectory/skills/` prints nothing
   (exit 1). Over the whole tree, with history excluded (archives, reviews,
   logs, decisions, iteration logs, hand-backs, dated hand-offs and plans,
   `docs/specs/`, `docs/status.md`, `open-items.toml`, `RESYNC_PACK.md`), four
   files still match, none a reader: the generated `docs/open-items.html`
   (TC-374's accepted text, shown struck through on its re-accept card until
   the sitting), WI-1030 and WI-1032 (stale lines named below, D7), and
   `project-trajectory/prompts/worker.template.md:35` (a past-tense dispatcher
   note, left by D8).
5. *The same identities, except the retired.* Before (`c1c09f8e3`) 9,572
   node ids, after 9,483 (`--collect-only -q`, after review round 1): 96
   removed, 7 added, every one in the plan's section 6 or the review round's
   ruling, and none other. Removed: the three retired budget modules (73 + 4
   + 4), the old partition guard's 3 tests, the stack-profile table's 9
   budget-reader cells, 2 renamed tests' old names, and (review round 1)
   `tests/test_kitlib_winjob.py::test_the_cpu_reader_sums_user_and_kernel_time`.
   Added: the successor guard's 5 tests and the 2 renames
   (`test_the_audit_runs_the_ruled_cover_report`,
   `test_the_ruled_read_changes_move_exactly_sixteen_cells`). The joined-job
   case the plan moved into `tests/test_kitlib_winjob.py` (present at
   `fddf94006`, 9,485 then) retired at review round 1 with the helpers it
   tested, so it is among the meter module's 4 removed. **The smoke tier
   collects 3,140 tests in 89 modules** (4,221 before). <!-- fig: cmd="python -m pytest --collect-only -q -p no:cacheprovider -p no:xdist [-m smoke]; python D:/rt1113/coll_diff.py before_all.txt after2_all.txt" rev="99d2d80b5 plus the review round 1 commit's tree" -->
6. *The instructions say what the tiers now are.* `CLAUDE.md`, the
   `session-protocol` skill and the `coordinator-cycle` recipes (three copies
   each), the queue-drill hand-off's §9, the registry machinery reference and
   the process settings' comment; the template's `pytest.ini` comment no
   longer describes an inverse pairing (RESYNC entry "The tier rule's
   non-smoke token is `full`, and `pytest.ini` no longer describes the kit's
   own tiering [since c1c09f8e3]"). Byte deltas: `CLAUDE.md` 7,773 -> 7,759
   (cap 8,500); the `byte-budget-guard` skill 4,655 -> 4,607 (cap 5,000), both
   rows re-stamped. <!-- fig: cmd="wc -c CLAUDE.md project-trajectory/skills/byte-budget-guard/SKILL.md" rev=fddf94006 -->
7. *The tests pass.* `test_smoke_tier` (the successor guard), `test_evidence_join`,
   `test_dogfood_sync`, `test_import_layers` and `test_ci_tier_declaration`
   pass at every commit; per commit, the modules importing a changed module,
   holding a touched case's tests, or whole-tree: commit 1, 53 modules, `1890
   passed, 2 skipped in 2473.49s`; commit 2, 51 modules, `2345 passed, 4
   skipped in 2424.45s`; commit 3, the iterate selection `1464 passed, 1
   skipped in 170.00s` and 11 more modules `294 passed in 135.17s`; the smoke
   tier `3140 passed` at commits 1 and 2 (the widened iterate checks) and at
   the close (`run.cmd smoke`). Each new test was shown red by a
   one-line breakage (record). The unfiltered suite was not run: the landing
   runs it. <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 <modules per record>; run_menu.py iterate" rev=fddf94006 -->

**Departure from the spec's S5 (D4-A).** S5 says no kit script changes. The
shipped tier rule (`kitlib/spine.py`) compared against `slow`, a marker the
shipped `pytest.ini` never declared, so `slow` was this repository's leak into
the kit, and LLR-260 is amended to "smoke, full or no tier" anyway: the rule's
non-smoke token is now `full`, its Full advisory reads "full-only", and the
RESYNC entry tells an adopter who binds the rule to answer `full`.

**Other departures from the plan, with the coordinator's rulings** (record,
first section and commit 2; ruled 2026-12-07 on the builder's report):

1. *TC-431 amended* (it stated the audit's budget step; the plan missed it).
   **Coordinator's ruling: confirmed**, D5's reason applies; 16 rows go to
   the sitting.
2. *`[step:smoke]` kept, running the smoke tier directly*, rather than
   deleted. **Coordinator's ruling: confirmed**, for the builder's reason:
   TC-304 states four sensors, and WI-1032 plans the step's shape.
3. *The twelve `Full` cases' retired phrase cut rather than reworded, and the
   inherited code names scrubbed from TC-238 and TC-254.* **Coordinator's
   ruling: confirmed** (row rules 1 and 2).
4. *Six marked modules call the hooked-checkout or claimed-lane helpers*
   (listed below beside the 33 heavy modules). **Coordinator's ruling:
   accepted as light under the initial application**, since the smoke tier
   held them under the retired classification. The rule's sentence beside
   the marker now says what the guard checks (the heavy fixtures as a test
   parameter) and leaves the rest to the author's judgement.
5. *D6's subprocess check not added* (15 marked modules import the
   subprocess module). **Coordinator's ruling: confirmed**, as the answer
   allowed.

Also: `tests/test_cpu_cap.py`'s probe collected the retired module and now
collects the partition guard (the plan missed it).

**The 33 heavy cited modules**, unmarked because the retired opt-out list
classed them heavy (D1's record of the initial application):
`test_adjudicate_act_git`, `test_agent_loop_review`, `test_baseline_drift`,
`test_baseline_snapshot`, `test_bootstrap`, `test_components_registry`,
`test_constrains_git`, `test_contract_handover_git`, `test_coordinator_act`,
`test_coordinator_adjudicate`, `test_coordinator_guard_e2e`,
`test_decision_overrule_git`, `test_dispatch`, `test_gen_trajectory`,
`test_gen_trajectory_pending`, `test_handback`, `test_id_watermark_driven`,
`test_intake`, `test_integrate_admission`, `test_migrate_vocabulary_record`,
`test_observation_writer`, `test_ruling_sync`, `test_run_devsetup`,
`test_session_service_git`, `test_stage_ladder_driven`, `test_trace`,
`test_trace_interfaces`, `test_traj_views`, `test_trajectory`,
`test_trajectory_arch`, `test_trajectory_staged`, `test_wi_convert`,
`test_wi_folder_loaders`. Every live `Smoke` case citing one also cites a
marked light module.

**The six marked modules that call the hooked-checkout or claimed-lane
helpers**, light under the initial application because the smoke tier held
them under the retired classification (the coordinator's ruling 4): they take
no heavy fixture as a parameter, which the partition guard checks, but some of
their tests call a helper that builds a hooked checkout or a claimed lane.
`test_accounts`, `test_adjudicator_token`, `test_blackout_window`,
`test_coordinator_guard` and `test_session_service` call `hooked_checkout`;
`test_session_keep` calls `claimed_lane`.

**Stale lines for the coordinator (D7; not edited here).** WI-1032
(`docs/work/queued/WI-1032-stack-ini-into-process-toml.md`): line 21 lists
`[smoke-budget]` among the sections, line 24 sizes it, line 39 moves its
history into the lane's log fragment, and the Done-when at line 74 asks for
that history; the section is retired and its history is in git at
`c1c09f8e3`. (Its `[step:smoke]` line still holds: the step stays.) WI-1030
(`docs/work/queued/WI-1030-arch-audit-builds.md`) line 37: the audit "then
the smoke-budget judgement"; the audit is now the ruled-cover report alone.

**Found, not fixed.** TC-205's `method` still says "the cited set includes
slow modules, including test_integrate_admission", beside many other legacy
code names; it belongs to its own no-code rewrite row.
`tests/test_migrate_vocabulary_record.py` carries an unused `import pytest`
(ruff F401), present at `c1c09f8e3`. (The docstrings that said an unmarked
module kept a test "in the per-commit smoke tier" were found at the report
and fixed at the coordinator's direction: 24 modules, listed in the record.)

**Review round 1** (range `c1c09f8e3..99d2d80b5`): Sol (`gpt-6.1-sol`,
low, via `codex exec`, in two halves) code half APPROVE; Neon
(`gemini-4-neon-low`, via `agy`) APPROVE; Sol docs half two MINORs. (1) The
coordinator-cycle recipe said a TC's tier is "the cheapest tier at which
every cited arm runs", contradicting LLR-260 (one smoke item suffices).
**Coordinator's ruling:** restate it as LLR-260's rule, naming that row as
its home: a `Smoke` TC needs at least one evidence test in a smoke-marked
module (an error otherwise), and a TC citing only tests in unmarked modules is
`Full`; keep the check-the-marks advice. Done in all three copies. (2)
TC-374's CPU-time summation and exited-descendant accounting exceeded its
parents SR-238 and LLR-026. **Coordinator's ruling:** the shipped job
module's CPU reader and joined-job maker had no caller but tests once the
budget meter retired, so by the standing ruling that code and tests serving
no requirement are cut (B5) both are removed with their two tests, the
shared accounting query staying for the active-process reader; TC-374 is
scoped to SR-238 and LLR-026; the RESYNC entry names the removal. `git grep`
finds no other caller (only history: decisions, a dated hand-off, plans, an
older RESYNC entry). Fixed in the commit that records this paragraph
("WI-1113: review round 1: the recipe states LLR-260's tier rule; the unused
job accounting helpers retire with the budget").

**Rows owed to ONE sitting (Accepted, text only, status unchanged).**

- LLR-260: `detail`, `rationale`.
- TC-255: `method`, `expected`.
- TC-374: `method`, `expected` (its `evidence` regenerated from the tags),
  scoped at review round 1 to SR-238 and LLR-026: the helpers import without
  the kernel library, the session reaches the shared declarations, the
  active-process reader governs the tree-end bound; evidence, the two
  job-helper tests and the two tree-end tests.
- The twelve `Full` cases, `method` each: TC-212, TC-230, TC-231, TC-234,
  TC-238, TC-239, TC-243, TC-249, TC-250, TC-252, TC-254, TC-257.
- TC-431: `method`, `expected` (added by this build, the plan having missed
  it; confirmed by the coordinator).

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator at the
operator's direction, after WI-1111 (test-tiers B1) was re-scoped to ship in
the kit: "I would expect the canary semantics and test sequences, the
'iterate' semantics and the test segregation to apply to both this repo and
the template it provides. Almost everything developed in this repo should be
based on its own template." It is B3 of the test-tiers review
(`docs/plans/2026-11-11-test-tiers/HANDOFF.md` §6; README §9 item 4).

**The divergence.** The shipped template's `project-trajectory/pytest.ini`
is opt-in: a test runs in the `smoke` tier only when marked
`@pytest.mark.smoke`, and an unmarked test runs in the full tier. This
repository's root `pytest.ini` and `tests/conftest.py` are the inverse,
opt-out: every in-process test is marked `smoke` unless its module is listed
in `SLOW_MODULES` (WI-122, WI-281). The template's own `pytest.ini` comment
records the pairing ("the INVERSE of the meta-repo's root pytest.ini").

**Why it was opt-out, and why that reason ends with WI-1111.** WI-122's
reason, still in `tests/conftest.py`: "a NEW test is in the commit checks by
default ('never a false pass' by omission)". While the smoke tier is what a
commit must pass, an opt-in tier would leave a new unmarked test unrun
until a landing. After WI-1111, a commit passes the iterate checks, which
always run a changed test file (it selects itself), and every landing runs
the unfiltered suite; the smoke tier is only the widening fallback. The
reason no longer holds, so this row needs WI-1111 landed first.

**The bookkeeping it retires.** `SLOW_MODULES` and its per-entry comments in
`tests/conftest.py`; `docs/stack.ini` `[smoke-budget]` (`max-tests`,
`cpu-seconds`, `wall-seconds` and 1,028 lines of stamp history; 73 commits
had changed `max-tests` by 2026-11-11, and WI-1039 re-stamped it again on
2026-12-06); `scripts/check_smoke_budget.py` and its tests
(`test_smoke_budget.py` with its nested whole-tree collection,
`test_check_smoke_budget.py`, `test_smoke_budget_meter.py`); the budget
step at the end of `docs/stack.ini` `[run] smoke`; the CI workflow's
smoke-budget job (`.github/workflows/test.yml`); and the instructions that
re-stamp `max-tests` (the coordinator recipes, CLAUDE.md).

## Scope answers

- **S1.** One deliverable: this repository's test segregation is the
  template's (opt-in `smoke` marks, unmarked tests in the full tier), and
  the opt-out machinery and the budget bookkeeping that existed only to keep
  the opt-out tier small are retired with it.
- **S2.** No authority moves: by then a commit passes the iterate checks
  (WI-1111), not the smoke tier. The test-evidence guard keeps its
  authority (below).
- **S3.** Coverage. **Which tests carry `smoke`:** the plan states one rule
  and applies it (for example: the in-process tests of each script family's
  named pin, and every test an accepted `Smoke`-tier test case cites as
  evidence), not a hand pick. **Accepted `Smoke`-tier test cases**
  (LLR-260; the evidence-join guard, TC-255): every one keeps smoke-tier
  evidence under the rule; this row changes no test case's `tier` cell (a
  `Smoke` to `Full` move, if one is ever wanted, is its own row). **Every
  test still runs:** the unfiltered suite collects the same test
  identities before and after, except the retired budget tests named in
  the Done-when, and nothing else is lost. **The shipped
  template** changes only where it describes this repository (its
  `pytest.ini` comment on the inverse pairing), with a comment-only RESYNC
  entry if that file is shipped text.
- **S4.** `planmode = "single"`: the marking rule is a selection over the
  suite and the accepted cases' evidence.
- **S5.** **The architectural delta:** repo-local only. Removed:
  `scripts/check_smoke_budget.py`, its tests, `[smoke-budget]`, the budget
  step, the CI job, `SLOW_MODULES`; changed: the root `pytest.ini`, the
  tier function in `tests/conftest.py`, the `smoke` marks on the chosen
  tests. No kit script, component or interface changes. **Rows amended:**
  LLR-260 (under SR-157) says "this repository binds the tier function to
  its test-module tiering" and names the tiers "smoke" and "slow"; TC-255's
  live check is "bound to this repository's module tiering". Both are
  amended (text only) to the new binding and tier names, owed to a sitting
  after the merge. Any other design row or case the plan finds stating the
  opt-out tier or the budget is named as a decision; a new row, if one is
  needed, from LLR 621 to 623 and TC 741 to 743.
- **S6.** Needs WI-1111 (the iterate checks must be what a commit passes
  before the tier is opt-in). Supersedes the re-tier rows WI-281's line
  started; WI-1032 (which moves `[smoke-budget]`) is re-read against it.

## Done-when

- [x] The root `pytest.ini` and `tests/conftest.py` mark tiers as the
      template does: a test is `smoke` only when marked, and an unmarked
      test runs in the full tier. `SLOW_MODULES` is gone.
- [x] The plan's marking rule is applied and stated in `tests/conftest.py`
      or `pytest.ini` beside the marker; every accepted `Smoke`-tier test
      case keeps smoke-tier evidence, no `tier` cell changes, and the
      evidence-join guard passes.
- [x] LLR-260 and TC-255 are amended to the new binding (text only, no
      code names) and listed in the Deliverable as owed to a sitting.
- [x] `[smoke-budget]`, `scripts/check_smoke_budget.py` and its tests, the
      budget step in `[run] smoke`, and the CI smoke-budget job are removed;
      no reader of them remains (`git grep`, quoted).
- [x] The unfiltered suite collects the same test identities before and
      after, except the tests of the three retired budget modules
      (`test_smoke_budget.py`, `test_check_smoke_budget.py`,
      `test_smoke_budget_meter.py`) and any test the partition guard's
      successor replaces, each listed; nothing else is lost. The smoke
      tier's new count is quoted.
- [x] The instructions that re-stamp `max-tests` or name `SLOW_MODULES`
      (CLAUDE.md, the coordinator recipes, the queue-drill hand-off's §9)
      say what the tiers now are; the template's `pytest.ini` comment no
      longer describes an inverse pairing.
- [x] `test_smoke_tier` (or its successor guard of the new partition),
      `test_evidence_join`, `test_dogfood_sync`, `test_import_layers` and
      `test_ci_tier_declaration` pass.
