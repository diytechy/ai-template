# WI-1025 slice 5: the record

The last of the five slices the plan ([plan.md](plan.md), section 4) sets out:
the strictness, the discharge clause, the new rows' strict wording and the
work item's close-out. Built on `maint/wi-1025`, fast-forwarded by the
coordinator to trunk at `5e31dceb7` (slice 4 merged and the twentieth
sitting's act taken). This record is kept current with each of the slice's
commits; until the close-out it stands in for the Deliverable, as slices 1 to
4's records did.

## 1. The strict switch (commit 1)

**What became strict, and where.**

| Finding | Warn-first (slice 1) | Strict (this slice) |
|---|---|---|
| A hand-over refusal over the index (a stale cell, a body introduced unlike the parent's cell or beside a cell change, a body removed with no move or retirement, a change list git cannot produce) | the commit hook's `contract-handover` step printed `WARN` and exited 0 | the step prints `FAIL` and exits 1, so the hook refuses the commit; with no refusal it prints `ok` and exits 0 |
| The same over each lane commit | the merge slot's rider printed each line as a warning and returned none | the rider returns the lines, so the lane-commit walk refuses the lane at that commit |
| A stale form cell over the working tree | a `trace.py` advisory (its console cut at ten) and one `check_trajectory` WARN line counting them | a `trace.py` interface finding, joining the `--strict` failure set; the `check_trajectory` count line moves beside the definition gate: WARN on a plain run, ERROR under `--strict` |
| A crossing `call` form off the grammar, or writing a defined name as code | a `trace.py` advisory (its console cut at ten) | a `trace.py` interface finding, joining the `--strict` failure set |

**How.** No constant is flipped: the warn-first branches are deleted. The
plan's switch (`contract_home.HANDOVER_STRICT`, D5) set to true would leave a
constant nothing else reads and a branch nothing takes, and D5 gives no
adopter dial. The step prints each line as `FAIL` and exits 1 on any line; the
merge slot's rider (`text_then_act.commit_handover_lines`) returns
`contract_home.commit_lines` directly, and the warn-first wrapper
`contract_home.commit_handover_lines` is gone. The form findings
(`contract_home.interface_form_findings`, renamed from `..._advisories`) are
called from `trace.interface_findings`, whose findings are the interface class
of the strict failure set, rather than from `if_data_advisories`; the console
cut slice 1 added for the two advisory classes (`contract_home.console_lines`)
is gone with them, since the gating printer already cuts each failing class at
ten lines and one line counting the rest. In `check_trajectory` the stale count
line leaves the warn-only connectivity loop for the definition gate's block
(WARN plain, ERROR under `--strict`).

The hand-over findings are commit findings over two trees: `trace.py --strict`
reads one tree and cannot see a body introduced or removed, so they fail the
hook's step and the merge slot, as the plan's slice 5 row says; the standing
stale report is the working-tree reading of the same stale state, and it
fails both strict lints.

**Trunk stays clean.** At the base the registry held no call-form advisory and
no stale form cell (slice 4's record, section 24.5); with the switch,
`trace.py --root . --strict` exits 0 with `interfaces=239
interface-findings=0`, and `check_trajectory.py --root . --strict` exits 0.
No finding appeared, so none was suppressed.

**The documents.** `PROCESS.md` section 8 (the hand-over refuses; a stale cell
and a call-form breach fail `--strict`), the live interface registry's header,
the pre-commit hook's step comment, `check.py`'s step comment and flag help,
the kit README's `contract_home.py` row, the machinery reference and the
enforcement audit now state the strict severities. The shipped
`INTERFACES.template.md`'s `Data` row still said "≤160 characters" and "not the
definition", which slice 1's retirement of the length rule (Done-when 6) had
left behind; it now states the form, the call grammar and the one home.

### 1.1 Red first

The new and changed tests were written against the warn-first code at
`5e31dceb7` and run before any code changed:

    FAILED tests/test_contract_home.py::test_the_traceability_check_lists_each_stale_cell_and_call_form
      AttributeError: module 'contract_home' has no attribute 'interface_form_findings'
    FAILED tests/test_contract_home.py::test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes
      AssertionError: ('answer: its rows; request: a path', [])   assert 0 == 1
    FAILED tests/test_contract_home.py::test_a_stale_cell_fails_the_strict_check_and_a_current_one_passes
      assert 0 == 1
    FAILED tests/test_contract_home.py::test_the_commit_step_and_the_lane_rider_refuse_on_each_hand_over_line
      assert 0 == 1
    FAILED tests/test_contract_handover_git.py::test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane
      assert [] == [('1e41e66084...e registry'])]
    FAILED tests/test_contract_handover_git.py::test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one
      AssertionError:   WARN  contract-handover  the index: IF-001 (stale): ...   assert 0 == 1
    FAILED tests/test_contract_handover_git.py::test_each_state_fails_the_commit_step_and_its_passing_twin_passes
      AssertionError: ('stale', "  WARN  contract-handover  the index: IF-001 (stale): ...   assert 0 == 1
    FAILED tests/test_contract_handover_git.py::test_the_regeneration_command_and_the_trajectory_checks_stale_finding
      AssertionError: check_trajectory: clean (no work items ...) ... WARN - 1 interface data cell(s) ...   assert 0 == 1
    8 failed, 18 passed in 16.04s
<!-- fig: cmd="python -m pytest -q tests/test_contract_home.py tests/test_contract_handover_git.py (the tests changed, the code at 5e31dceb7)" rev="5e31dceb7 with the slice's tests" -->

With the code: `26 passed in 25.54s` over the same two modules.

**Each transition state and each call-form failure, both sides.**
`test_each_state_fails_the_commit_step_and_its_passing_twin_passes` stages
each of the four refusing states over one base (stale; introduced unlike the
cell; introduced beside a cell change; removed with no move) and asserts the
step's one `FAIL` line naming the state and exit 1, then stages its passing
twin (the cell regenerated; the body introduced as the cell states it; the
cell change alone, a commit ahead of the body; the row retired) and asserts
`ok` and exit 0. `test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes`
runs the strict traceability check over a project whose one crossing call
row's body (its owner's file) is in turn the typed form (exit 0, no finding),
each of the three grammar breaches (reversed, no answer, an empty request) and
each of the four code shapes of a defined name (backticked, an underscore, an
inner capital, followed by a parenthesis): exit 1 and one interface finding
naming the rule, and the token and its shape.

### 1.2 Fixtures the strictness reached

Every one of these held a crossing call row in plain words, or a body beside a
cell that was not its form, inside a test asserting a clean strict run; each
now states its clean row in the form the rule asks for, and none changes what
its test is about.

| Module | Fixture | Change |
|---|---|---|
| `tests/test_trace_interfaces.py` | the clean row (`CLEAN_IF`), `_if_row`, `_bridge_if`, the integrity test's seam, the retired-cell and carrier tests' clean rows | `data` reads `request: ...; answer: ...` (the existing replacements of "reads the ref state" keep working on the answer half); the two call-form tests now assert the strict finding and exit 1, and the twelve-row test the gating printer's ten lines and `... +2 more interface finding(s) in the report` |
| `tests/test_trajectory_arch.py` | `_gate_repo` and two tests rewriting its registry | each cell is its body's text (`a states it.`, `b states it.`, `a.`, `our reading of git.`) |
| `tests/test_if_owner_component.py` | two endpoint-form fixtures calling `trace.interface_findings` over a tree | the rows that carry no endpoint finding are `exit-code` rows, not `call`: the subject is the endpoint forms |
| `tests/golden/offspine.txt` | the off-spine golden report | regenerated deliberately (`UPDATE_TRACE_GOLDEN=1`): the call-form line moves from the advisories to the interface findings, and the counts read `interface-findings=2` |
| `docs/test/test-cases.toml` | TC-692, TC-693, TC-694 `evidence` | regenerated from the tests' tags (`trace.py --regen-evidence`) |

**Sizes.** `trace.py` 3884 -> 3885, `check_trajectory.py` 1651 -> 1654 and
`check.py` 1371 -> 1370, each re-stamped in the size ratchet with its reason;
`contract_home.py` shrank (the console cut and the warn-first wrapper gone).

### 1.3 The runs

- The modules holding an interface-registry fixture (`grep` for
  `interfaces.toml`, `interfaces.csv` and `[interface.`), the hand-over's
  step, hook, floor and lane-walk modules (`test_pre_commit_hook`,
  `test_commit_floor_census`, `test_text_then_act`, `test_kitlib_lane_walk`,
  `test_parent_first`, `test_parent_first_git`, `test_held_status`,
  `test_held_status_git`, `test_adoption_record`, `test_plan_gate`,
  `test_integrate_admission`), `test_trace`, `test_trace_coherence`,
  `test_gen_arch_map` and the four ratchet and sync modules, 68 modules,
  `-n 6`, before the fixture fixes: `8 failed, 2535 passed, 2 skipped in
  2681.89s (0:44:41)`. The eight were section 1.2's fixtures (four in
  `test_trajectory_arch`, one in `test_if_owner_component`), the golden
  report, the evidence cells and the size ratchet.
- After the fixes, the failed modules with the contract modules and the
  ratchet and sync modules: `329 passed, 1 skipped in 119.44s (0:01:59)`.
- `trace.py --root . --strict`: exit 0, `interfaces=239 interface-findings=0`.
  `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1096 work item(s), 972 done (89%), 37 cancelled, graph acyclic).`
<!-- fig: cmd="python -m pytest -q -n 6 <the 68 modules>; python -m pytest -q -n 6 <the 11 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict" rev="the worktree at 5e31dceb7 with commit 1's changes" -->

The importer set of builder rule 5 for `trace`, `check` and
`check_trajectory` is 140 modules; the slice runs the unfiltered suite at its
end (the brief's override), which holds every one of them.

### 1.4 Fail-opens the strict switch leaves (for the coordinator)

Not stated as obligations, and not fixed here. The hand-over refuses a change
list git cannot produce and a lane commit whose parents git cannot read, but
it reads every other git answer through readers that return nothing on any
failure, and takes nothing as empty: a batch blob read that fails
(`contract_home._blobs`) reads as no file and no registry on that side; a
surface listing that fails (`_surface_files`) reads as no file; a stack
profile that cannot be read reads as the defaults; and a staged judgement
whose `HEAD` git cannot resolve reads as a first commit and judges nothing.
Where both sides read empty the commit passes unjudged; where one side does,
the judgement can refuse the wrong state; and a head-side body whose row
cannot be read passes as the connectivity check's. LLR-583 states only the
change-list refusal, and its strict wording adds none of these.
