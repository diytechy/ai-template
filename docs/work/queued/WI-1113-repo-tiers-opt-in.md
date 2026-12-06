+++
id = "WI-1113"
title = "This repo's test tiers move onto the template's opt-in smoke marks, and the smoke budget's bookkeeping retires (B3)"
workstream = "process"
sr_refs = []
needs = ["WI-1111"]
specref = "project-trajectory/pytest.ini"
buildtier = "medium"
safety_class = "ordinary"
priority = 8
planmode = "single"
+++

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

- [ ] The root `pytest.ini` and `tests/conftest.py` mark tiers as the
      template does: a test is `smoke` only when marked, and an unmarked
      test runs in the full tier. `SLOW_MODULES` is gone.
- [ ] The plan's marking rule is applied and stated in `tests/conftest.py`
      or `pytest.ini` beside the marker; every accepted `Smoke`-tier test
      case keeps smoke-tier evidence, no `tier` cell changes, and the
      evidence-join guard passes.
- [ ] LLR-260 and TC-255 are amended to the new binding (text only, no
      code names) and listed in the Deliverable as owed to a sitting.
- [ ] `[smoke-budget]`, `scripts/check_smoke_budget.py` and its tests, the
      budget step in `[run] smoke`, and the CI smoke-budget job are removed;
      no reader of them remains (`git grep`, quoted).
- [ ] The unfiltered suite collects the same test identities before and
      after, except the tests of the three retired budget modules
      (`test_smoke_budget.py`, `test_check_smoke_budget.py`,
      `test_smoke_budget_meter.py`) and any test the partition guard's
      successor replaces, each listed; nothing else is lost. The smoke
      tier's new count is quoted.
- [ ] The instructions that re-stamp `max-tests` or name `SLOW_MODULES`
      (CLAUDE.md, the coordinator recipes, the queue-drill hand-off's §9)
      say what the tiers now are; the template's `pytest.ini` comment no
      longer describes an inverse pairing.
- [ ] `test_smoke_tier` (or its successor guard of the new partition),
      `test_evidence_join`, `test_dogfood_sync`, `test_import_layers` and
      `test_ci_tier_declaration` pass.
