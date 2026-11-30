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

## 2. The discharge clause (commit 2)

Done-when 7 and D14: a design row constraining an interface is discharged only
while that interface's contract is stated in the component answering for it.

**The code.** `arch_interfaces.realized_interfaces(root)` returns the ids of
the interface rows whose body exactly one file on the scan surface states and
whose file's `Component:` header names the owner or, for an `external:`-owned
row, a component on its far side: the definition gate's own reading (its
`_external_body_findings` header rule, and one stating map,
`_stating`, now shared with `contract_homes`). It returns None, judging
nothing, with no surface (files mode, an absent source root) or under the
`[checks] interfaces_check` opt-out. `trace.load_registries` reads it into the
registries bag (`realized`), the scan surface being an input to load as the
allow file and the hats roster are, and the orphan pass
(`coherence.spine_orphan_findings`, its new keyword `realized`) reports, for
each design row past Drafted and each live interface its `Constrains` cell
names that is not in the set, `LLR <row> constrains <IF>, whose contract no
single file of the component answering for it states (its owner, or for an
external party a component on its far side)`, at fault the row. The finding
joins the orphans, so `--strict` fails on it and the rendered views mark the
row. A `Constrains` id naming no interface row is the cell's own finding and
is not reported again. The pass stays pure: the realization arrives as data.
To keep `analyze` inside its 240-line composer budget, its call to the pass
moves into `trace._orphan_pass(reg, sr_ids, llr_ids)` (`analyze` shrinks by
three lines).

**The opt-out (for the coordinator to confirm).** The plan exempts only "no
scan surface". The build also exempts the interfaces-check opt-out, because
under it the definition gate, the stale report and interface coverage are all
off: judging where a contract is stated there would fail the strict check of a
project that declared it keeps no interface checks, against SN-012 ("opt-in
layers cost a repo that doesn't use them nothing"). LLR-408 and SR-248 state
the exemption and a test drives it. SR-248 cites SN-002 alone; the exemption
rests on SN-012, which SR-248 does not cite. Adding SN-012 to its `sn_refs`
(a traced cell) is offered, not made.

**Trunk.** All 239 live interfaces have their contract stated in their
component, so the 262 `constrains` links of the live design rows owe nothing:
`trace.py --root . --strict` exits 0 with `orphans=0`. Read before the change
(`realize.py`, a scratch driver over `arch_interfaces._declaration_sites` and
the registries): 239 of 239 realized, no `constrains` id unknown; and after,
`arch_interfaces.realized_interfaces` returns 239 ids. No unrealized row is
hidden.

**The cost.** The realization reads the declaration sites a second time per
traceability run (the form findings read them through the reader): about 1.2 s
on this tree under load (`declaration sites: 1.21s, 108 files`), and the
strict check took 13 s against 12.8 s at the base on the same loaded box. One
scan shared between the two would mean handing the reader's sites through
`interface_findings`; not done.
<!-- fig: cmd="realize.py and a timing driver over arch_interfaces._declaration_sites; trace.py --root . --strict" rev="5e31dceb7, then the worktree with commit 2's changes" -->

### 2.1 Red first

The three TC-485 tests were written before the code and run against commit 1:

    E       TypeError: spine_orphan_findings() got an unexpected keyword argument 'realized'
    E       AttributeError: module 'arch_interfaces' has no attribute 'realized_interfaces'
    E       AssertionError: assert (0, []) == (1, ['FINDING...s far side)'])
    3 failed, 1 passed, 24 deselected in 1.01s
<!-- fig: cmd="python -m pytest -q tests/test_llr_trace_cells.py -k 'constrained_contract or contract_is_stated or discharged'" rev="8c89f9ce1 with the TC-485 tests" -->

With the code, the module: `27 passed, 1 failed` (the failure the repository's
evidence cells, regenerated for TC-485 next: `trace: evidence regenerated for
TC-485`).

### 2.2 The rows amended (text only, each `Accepted`, drifting, owed to a sitting)

**LLR-408** (`title`, `detail`, `rationale`). Its `detail` now reads:

> A design row is discharged when a live test case's verifies cell names it,
> whatever that case's verification kind, and while the contract of each live
> interface its constrains cell names is stated in the component answering for
> that interface: exactly one file on the declared scan surface states the
> interface's contract body, and that file's component declaration names the
> interface's owner or, for an interface an external party owns, a component
> the interface lists on its far side. This is what the design tier requires
> in the cross-row orphan pass LLR-201 places ('an LLR its SR parent and TC'):
> the pass reports a design row past Drafted that no live case verifies,
> naming the row, and, naming the row and the interface, each live interface a
> design row past Drafted constrains whose contract is not so stated; the
> strict check fails on either, and a Drafted design row is reported for
> neither while it stays Drafted. Where there is no scan surface (the scan
> profile in its files mode, or the declared source root absent), or the
> process settings turn the interface checks off, where a contract is stated
> is not judged and no row is reported for it.

Title: "A design row past Drafted is discharged by a test case verifying it and
by each constrained interface's contract stated in its component; a Drafted
one owes neither yet". The rationale keeps its sentences and adds two: the
evidence of a row stating behaviour across an interface includes that
interface's contract stated in the component answering for it, where the
process mints a seam's contract before its code; and with no scan surface, or
the interface checks off, nothing reads where a contract is stated.

The word "realized" (the plan's) is not used in the row: SR-248 already says
"which files realize it" of SR-250's back-link reading, a different relation.

| Clause | Kept or added | Test (`tests/test_llr_trace_cells.py` unless named) |
|---|---|---|
| discharged when a live case verifies it, any kind | kept | `test_a_design_row_is_discharged_by_a_case_of_any_kind` |
| and while each live constrained interface's contract is stated in its component | added | `test_a_design_row_is_discharged_only_while_each_constrained_contract_is_stated` |
| stated: exactly one file on the scan surface (none, or two, is not) | added | `test_a_contract_is_stated_by_one_file_of_the_component_answering_for_it` (IF-002, IF-004) |
| that file's component is the owner (another's is not) | added | same (IF-001; IF-003) |
| for an external party's interface, a component on its far side (one off it is not) | added | same (IF-005; IF-006) |
| the pass reports a design row past Drafted no case verifies, naming it | kept | `test_a_design_row_is_discharged_by_a_case_of_any_kind`; `tests/test_trace.py::test_draft_llr_is_exempt_from_tc_rule` |
| and each live interface a row past Drafted constrains whose contract is not so stated, naming the row and the interface | added | `test_a_design_row_is_discharged_only_while_each_constrained_contract_is_stated` (LLR-002; IF-404 is not live and not reported); `test_the_strict_check_fails_on_a_constrained_contract_no_file_states` |
| the strict check fails on either | kept, extended | `tests/test_trace.py::test_draft_llr_is_exempt_from_tc_rule`; `test_the_strict_check_fails_on_a_constrained_contract_no_file_states` |
| a Drafted row is reported for neither | kept, extended | `test_a_design_row_is_discharged_by_a_case_of_any_kind`; `test_a_design_row_is_discharged_only_while_each_constrained_contract_is_stated` (LLR-004) |
| not judged with no scan surface (files mode; the source root absent) | added | `test_a_contract_is_stated_by_one_file_of_the_component_answering_for_it`; `test_the_strict_check_fails_on_a_constrained_contract_no_file_states` (files mode) |
| not judged under the interfaces-check opt-out | added | the same two |

**SR-248** (`title`, `requirement`, `acceptance_criteria`, `rationale`; rule 3).
The requirement now ends "... that no live test case verifies, or that
constrains an interface whose contract is not stated by exactly one of the
files the project's scan profile reads, a file of the component answering
for that interface." The acceptance criteria keep their three clauses, the
first now "... is discharged and is not reported, unless it constrains an
interface whose contract is not stated as the next sentence requires", and add:
"A design row past Drafted that constrains a live interface is reported,
naming the row and the interface, unless, of the files the project's scan
profile reads, exactly one states that interface's contract and that file
belongs to the interface's owner component or, for an interface an external
party owns, to a component on its far side; the strict check exits nonzero for
it; a Drafted row is not reported for it, and a project whose scan profile
reads no source, or whose process settings turn the interface checks off, is
not judged for it." The rationale adds the delivered-claim sentence and the
two exemptions. Title: "A design row past Drafted is discharged by a test
case verifying it and by the contracts of the interfaces it constrains".

Rule 3, both ways. LLR-408 and SR-248 now state the same rule: one file of
those the profile reads (LLR-408's scan surface, which is what the profile
reads), in the owner's or a far-side component, reported naming row and
interface, strict nonzero, Drafted exempt, files mode and the opt-out not
judged. An earlier draft of SR-248 said "exactly one file of the owner
component", which a body quoted in a second component's file would satisfy
while LLR-408 reports it; the text above closes that gap. LLR-408 is
SR-248's one design row; TC-485 and TC-566 verify both, and TC-566's
parent-row scenarios constrain no interface, so its text holds unchanged and
is not amended. Up the chain: SN-002
("mechanically verified ... zero orphans") is SR-248's need; the realization
findings are orphan findings, so the need's acceptance still reads as the
goal, and the two exemptions narrow only the clause this slice adds, not
anything SN-002 states. The opt-out's grounds are SN-012's (above).

**TC-485** (`method`, `expected`). Both keep their text and gain the three new
tests' scenarios: the orphan rules over rows constraining a stated, an
unstated and an unknown interface, a Drafted row, and nothing to judge; which
interfaces a six-interface project states (owner's file; none; another
component's file; two owner files; a far-side component; a component off the
far side), then files mode, no source root and the opt-out; and the strict
check over a project failing on one unstated interface, then passing with it
stated, in files mode and under the opt-out. Its `evidence` is regenerated
from the tags.

### 2.3 The runs

- The modules importing `coherence`, `arch_interfaces`, the composer
  (`trajectory_arch`) or the assumption gate, those holding a `constrains`
  fixture, `test_trace`, `test_trace_golden`, `test_trace_briefs`,
  `test_bootstrap`, `test_kitlib_stage`, `test_checker_census` and the four
  ratchet and sync modules, 29 modules, `-n 6`: `1 failed, 1262 passed, 2
  skipped in 515.39s (0:08:35)`. The one was the composer's own pin
  (`test_the_composer_exposes_every_public_name_of_the_modules_it_composes`):
  `trajectory_arch` now re-exports `realized_interfaces`, as slice 1's
  `write_cells` had to be.
- After it, `test_trajectory_arch`, `test_llr_trace_cells`, `test_bootstrap`
  and the four ratchet and sync modules: `320 passed, 1 skipped in 112.87s
  (0:01:52)`.
- `trace.py --root . --strict`: exit 0, `orphans=0`, `interfaces=239
  interface-findings=0`; `check_trajectory.py --root . --strict`: exit 0.
  The amended rows' text was scanned for the requirement-form rules' words by
  the strict check itself: no form finding.
- `PROCESS.md` 103,592 -> 103,855 bytes (+263 over commits 1 and 2: the
  strict severities, and the discharge sentence after "A row no file states
  yet is valid"), re-stamped in the byte-budget skill (all three copies; the
  skill's own size 4,648 -> 4,714, under its 5,000 cap). `trace.py` 3885 ->
  3898, re-stamped with its reason.
<!-- fig: cmd="python -m pytest -q -n 6 <the 29 modules>; python -m pytest -q -n 6 <the 7 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict; wc -c PROCESS.md" rev="8c89f9ce1 with commit 2's changes" -->

## 3. The new rows' strict wording (commit 3)

LLR-581 to LLR-584 and TC-691 to TC-694 stay `Drafted`, phase 6; the
coordinator's sitting after the merge takes their first acceptance with their
parents' chain (SR-159 for LLR-581, SR-157 for the other three). Each is
restated for what this slice builds; each clause is driven by a test its case
names, in `tests/test_contract_home.py` unless another module is named ("git"
is `tests/test_contract_handover_git.py`). No text names a code file, module,
function, flag or test (scanned for backticks, underscores, file suffixes,
flags and inner capitals: none).

**What changed in each.**

- **LLR-581**: its last clause read "the adjudication brief shows a linked
  interface's form as read", which is false for an interface two files state
  (the brief then shows the row's data cell, LLR-167's selection, while the
  reader gives no form). It now reads "for a linked interface whose body one
  file states the adjudication brief shows the form read from that body", the
  clause its test drives. Nothing else changed; the body's extent ("to the next
  opener, a blank line or the end of the header") gained a driving test.
- **LLR-582**: the stale interface is an interface finding of the traceability
  check, naming it and its file, failing its strict run; the trajectory
  check's count line warns plain and is an error failing its strict run;
  neither reports one under the interfaces-check opt-out. The console cut is
  no longer this row's (the gating printer's).
- **LLR-583**: "Each refusal fails the commit hook's step, which passes a
  commit with none, and the merge slot refuses the lane at a lane commit with
  one" replaces the warn-first sentence.
- **LLR-584**: each breach is an interface finding of the traceability check,
  listed in its report naming the interface and the rule, and for the second
  rule the token and its shape, and the strict run fails on it.
- **TC-691 to TC-694**: `method` and `expected` restated for the scenarios the
  tests now drive (the console share and the warn-first exits gone; each
  state's refusal and passing twin through the hook's step, the rider's
  refusal, an index with no commit, a merge commit's two parents, the strict
  runs over each call-form breach and over a stale cell, the files-mode form
  findings, the body's extent). Their `evidence` is regenerated from the tags.

### LLR-581 (SR-159), TC-691

| Clause | Test |
|---|---|
| no body: the form is the row's data cell | `test_the_reader_takes_the_row_until_one_file_states_the_body` (IF-001) |
| no body and no data cell: no form | same (IF-002) |
| one file states the body: the whole body, line breaks kept, each line stripped | same (IF-003) |
| the body runs from its opener to the next opener, a blank line or the end of the header | same (IF-003 to a blank line; IF-008 to the next opener; IF-009 to the header's end) |
| an external party's interface is read the same way from its far-side file | same (IF-004) |
| two or more files: no form | same (IF-005) |
| no scan surface: every form is the data cell | same (files mode) |
| the one normalization | `test_two_texts_are_one_form_when_only_their_layout_differs` |
| the reference lists each body under its file and each cell-homed interface in its own section | `test_the_reference_lists_each_body_and_each_cell_homed_interface` |
| the brief shows, for a linked interface one file states, the form read from that body | `test_the_brief_shows_a_linked_interface_form_as_read` |

The last clause is narrowed from "the adjudication brief shows a linked
interface's form as read": the brief takes the reader's form only where one
file states the body, and its data cell otherwise, two bodies included, which
is LLR-167's selection and its own case's to drive; the test asserts exactly
the narrower clause.

### LLR-582 (SR-157), TC-692

| Clause | Test |
|---|---|
| the regeneration writes the cell as the body's form with its line breaks | `test_the_regeneration_writes_only_the_stale_cells_with_their_line_breaks`; `tests/test_contract_handover_git.py::test_the_regeneration_command_and_the_trajectory_checks_stale_finding` (the command) |
| it writes no other cell, row or byte (a comment and a byte-order mark kept) | `test_the_regeneration_writes_only_the_stale_cells_with_their_line_breaks` |
| a cell already the body's form is left unwritten | same (IF-006) |
| it prints the interfaces written, or that every cell is current | same; the git test (the command's line) |
| it refuses, writing nothing, a registry in another carrier | `test_the_regeneration_refuses_the_legacy_carrier_and_a_rewrite_that_will_not_read_back` |
| it refuses, writing nothing, a rewrite that does not read back | same |
| a body whose cell is not the same form is stale; a layout-only difference is not | `test_a_stale_cell_is_reported_naming_the_interface_and_its_file`; `test_a_stale_cell_fails_the_strict_check_and_a_current_one_passes` |
| the traceability check reports each stale interface as an interface finding naming it and its file | `test_the_traceability_check_lists_each_stale_cell_and_call_form`; `test_a_stale_cell_fails_the_strict_check_and_a_current_one_passes` |
| its strict run fails on it | `test_a_stale_cell_fails_the_strict_check_and_a_current_one_passes` |
| the trajectory check prints one line counting them and naming the report | `test_the_trajectory_check_counts_the_stale_cells_and_names_the_report`; the git test |
| as a warning on a plain run, as an error failing its strict run | the git test (plain: `WARN`, exit 0; strict: `ERROR`, exit 1; regenerated: exit 0) |
| neither reports a stale interface under the interfaces-check opt-out | `test_a_stale_cell_is_reported_naming_the_interface_and_its_file`; `test_the_traceability_check_lists_each_stale_cell_and_call_form` |

### LLR-583 (SR-157), TC-693

| Clause | Test |
|---|---|
| an interface is judged when its body, body presence or any row cell differs, a row added or retired included | `test_a_row_edit_to_a_cell_other_than_data_is_judged`; `test_the_hand_over_leaves_an_unchanged_or_twice_stated_interface_alone` (an unchanged one is not) |
| a body exists in a tree when exactly one file on that tree's surface states it; a twice-stated interface is not judged | `test_the_hand_over_leaves_an_unchanged_or_twice_stated_interface_alone` |
| no body in either: authored, not judged | `test_each_transition_state_is_judged_over_two_trees`; git `test_each_state_is_judged_over_the_index` |
| a body in both: the cell is the body's form or stale | same; git `test_each_state_fails_the_commit_step_and_its_passing_twin_passes` |
| a body introduced: the parent's cell's form, or the new cell's for an added row | same |
| a cell's form changed while the body is introduced: refused | same |
| a body removed: stated by another file, or the row retired, else refused | same (the move, the retirement, the unmoved removal) |
| each refusal names the tree, the interface and its state, with its remedy | `test_each_hand_over_line_names_its_tree_interface_state_and_remedy`; git `test_each_state_is_judged_over_the_index` |
| the hook judges the index against its parent, and the merge parent during a merge | git `test_each_state_is_judged_over_the_index`; git `test_a_merge_in_progress_is_judged_against_both_parents` |
| the merge slot judges every lane commit against each of its parents | git `test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane`; git `test_a_merge_in_progress_is_judged_against_both_parents` (the merge commit) |
| a tree with no parent is not judged | git `test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane` (the root commit); git `test_an_index_with_no_commit_yet_is_not_judged` |
| a change list git cannot produce is a refusal naming it | git `test_a_change_list_git_cannot_produce_is_a_refusal_naming_it` |
| each refusal fails the hook's step, which passes a commit with none | `test_the_commit_step_and_the_lane_rider_refuse_on_each_hand_over_line`; git `test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one`; git `test_each_state_fails_the_commit_step_and_its_passing_twin_passes` |
| the merge slot refuses the lane at a lane commit with one | `test_the_commit_step_and_the_lane_rider_refuse_on_each_hand_over_line`; git `test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane` |

### LLR-584 (SR-157), TC-694

| Clause | Test |
|---|---|
| judged: a call row whose far side names another component or an external party | `test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` (IF-1 judged, IF-11 external judged, IF-12 another channel not) |
| the grammar: `request:` then `; answer:`, both parts non-empty, in that order | same (IF-2 reversed, IF-3 no answer, IF-4 empty request) |
| a defined name written as code: backticked, an underscore, an inner capital, followed by `(` | same (IF-5 to IF-8) |
| a code-shaped word no script defines is admitted | same (IF-9, `Some_word`) |
| defined: module- and class-level function and class definitions, module-level bindings; a nested function is not | `test_the_name_reader_takes_module_and_class_definitions_and_bindings`; IF-9 (`inner_helper`) |
| an interface finding, listed in the report naming the interface, the rule, the token and its shape | `test_the_traceability_check_lists_each_stale_cell_and_call_form`; `test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes` (the token and its shape); `tests/test_trace_interfaces.py::test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all` (all twelve in the report) |
| its strict run fails on it | `test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes`; `tests/test_trace_interfaces.py::test_a_crossing_call_form_off_the_grammar_fails_the_strict_check` |
| an internal call row is not judged | `test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` (IF-10) |
| no scan surface: the name rule is not judged | same (names None); `test_in_files_mode_only_the_call_grammar_is_judged` |

### 3.1 The tests added for clauses no test drove, and their breakages

Four clauses had no driving test: the body's extent to the next opener and to
the end of its header (LLR-581), the name rule off in files mode as the
traceability check wires it (LLR-584), a merge commit judged against both its
parents, and an index with no commit yet not judged (LLR-583). The tests
were written after the code they drive (slice 1's), so each was proved by a
deliberate breakage: a byte-exact replace in the kit source, the bytecode
cleared, one test by node id, the source restored in the same process,
`git status` clean after.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a body runs past the next opener | `test_the_reader_takes_the_row_until_one_file_states_the_body` | `AssertionError: assert Contract(form...scripts/d.py') == Contract(form...scripts/d.py')` | 1 failed in 0.52s |
| files mode still judges the name rule | `test_in_files_mode_only_the_call_grammar_is_judged` | `AssertionError: ["IF IF-010 call form names 'run_scan', ...` | 1 failed in 0.50s |
| a merge commit judged against its first parent alone | git `test_a_merge_in_progress_is_judged_against_both_parents` | `AssertionError: [['cd04704741...', 'bfbd0b2541...'], ['cd0...` | 1 failed in 2.74s |
| an index with no commit judged against the empty tree | git `test_an_index_with_no_commit_yet_is_not_judged` | `assert ['the index: ...rlier commit'] == []` | 1 failed in 1.29s |
<!-- fig: cmd="breakage3.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="2aa45bf5d with commit 3's tests" -->

### 3.2 The runs

The modules holding TC-691 to TC-694's tests, the reader's other readers
(`test_gen_arch_map`, `test_amendment_brief_links`), `test_llr_trace_cells`
(the evidence column over this repository) and the four ratchet and sync
modules, `-n 6`: `307 passed, 1 skipped in 135.71s (0:02:15)`.
`trace.py --root . --strict` exit 0 with no form finding on the eight rows;
`check_trajectory.py --root . --strict` exit 0.
<!-- fig: cmd="python -m pytest -q -n 6 <the 10 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict" rev="2aa45bf5d with commit 3's changes" -->

## 4. The second RESYNC entry (commit 4)

"The contract hand-over, the stale cell and the crossing `call` form fail
their checks, and a design row constraining an interface is discharged only
while its contract is stated in its component [since 5e31dceb7]", after slice
4's entry in the kit's RESYNC pack (Done-when 8's second part; slice 1's entry
gave the one-home rule and the migration steps). It says what becomes strict
(the hook's step and its exit, the merge slot's lane refusal, `trace.py
--strict`'s interface findings and their report section and console cut,
`check_trajectory.py`'s count line as an `ERROR` under `--strict`, and the
discharge rule with its three exemptions), what an adopter must have done
first (the first part's steps; each accepted constraining row's interface
stated in one file of its owner, or the row kept `Drafted`), how to find what
fails (`trace.py --strict` and the report's "Interface seams" and "Orphans"
sections, `check_trajectory.py --strict`, `check.py --contract-handover`), and
the commit habits that keep it passing. Each claim was read against the code:
the step's `FAIL`/`ok` lines and exits (`check._contract_handover_mode`), the
merge slot's first refusal ending the walk with "nothing was merged"
(`integrate._text_then_act_refusal`), the report's section names
(`trace.render_report`), the gating printer's cut (`trace._print_gating`),
the definition gate's block for the count line, and `realized_interfaces`'
three exemptions. `scripts/check_resync.py --root .`: `check_resync: OK, 11
shipped path(s) changed; entry anchored at
5e31dceb7167b7f62b93918b4e38490726b760b7`.
<!-- fig: cmd="python scripts/check_resync.py --root ." rev="5af9bca93 with the entry" -->

## 5. The unfiltered suite, and the smoke tier's membership

The unfiltered suite on the branch at `f998ae8a0` (the brief's override of
the shared rule), `-n 6`: `1 failed, 9109 passed, 31 skipped, 15 warnings in
7175.10s (1:59:35)`. The one failure is the smoke tier's membership ratchet,
`tests/test_smoke_budget.py::test_smoke_tier_stays_within_its_membership_budget`:
`smoke tier collects 4238 tests, over its 4235-test membership budget`.
Slice 4 left three places (4232 of 4235); commit 1 took two (4234), so
commits 2 to 4 (`2aa45bf5d`, `5af9bca93`, `f998ae8a0`) carry this one ratchet
red: the re-stamp belonged in commit 2 (builder rule 16) and was found by the
suite. The re-stamp commit sets `max-tests = 4405`, about 4% over the measured
4238, with its reason in `docs/stack.ini`; the ratchet then passes (`48
passed, 1 skipped` with the dogfood sync). No other module failed, so no
module needed a re-run at the base.
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1025/s5/full; python -m pytest -q -m smoke --collect-only" rev="f998ae8a0" -->
