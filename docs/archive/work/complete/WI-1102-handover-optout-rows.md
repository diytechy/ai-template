+++
id = "WI-1102"
title = "The contract hand-over and the call-form rule stand down under the interfaces-check opt-out; five returned rows"
workstream = "process"
specref = ""
sr_refs = ["SR-157"]
needs = ["WI-1101"]
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1102`, cut from `refactor_again`
at `55cdbde83`, from the plan committed at `cef674657`
([plan.md](../../../plans/WI-1102/plan.md), written by the Antigravity CLI
planner, its D1 to D5 confirmed by the coordinator as recommended), with the
commit hooks on. No id was minted, no status moved, no snapshot was taken,
and there is no decisions record: every choice is a ruling in the spec, an
answer in the plan, or stated in a row. Each of the plan's claims about the
code was read against the code before it was relied on; none was wrong
about what the code does (where the build differs from the plan is under
"Deviations from the plan").

- `f10fd9c4c`: deliverable 1, the hand-over stands down under the opt-out;
  LLR-583 and TC-693.
- `81943cc87`: deliverable 2, the call-form rule stands down under the
  opt-out, the form-less row, the message; LLR-584 and TC-694.
- `9c44a5ed6`: deliverable 3, TC-692.
- `b27a6fd91`: the RESYNC entry and the companion documents (D3).
- The commit after it: the close-out.

**Done-when 1: the hand-over under the opt-out.** `handover_lines`,
`staged_handover_lines` and `commit_lines` in
`project-trajectory/scripts/contract_home.py` each return no line under the
interfaces-check opt-out of the checkout at their root, before asking git
anything (D1). So the commit hook's `contract-handover` step prints
`ok    contract-handover  no interface's contract changes home unlike its
transition rule` and exits 0 for a staged change it would otherwise refuse,
and the merge slot's rider (`text_then_act.commit_handover_lines`) returns
none, so the lane-commit walk admits the commit. The setting read is the
checkout's, not a lane commit's own (D5): from a checkout leaving the checks
on, a lane commit that turns them off inside itself is still refused.
`check.py` and `text_then_act.py` are unchanged. Tests:
`tests/test_contract_home.py::test_the_hand_over_stands_down_under_the_interfaces_check_opt_out`
(in-process, smoke tier: the three entries, the hook's step and the rider,
over a stub git whose change list and lane-commit parents cannot be read,
with interface checks on, then under `[checks] interfaces_check = false`
and under the legacy one-word file, asking git nothing) and
`tests/test_contract_handover_git.py::test_the_hand_over_stands_down_at_both_seams_under_the_opt_out`
(a real repository: the step as a subprocess refusing and then passing a
staged stale cell; the rider and the walk over a committed stale cell with
the checkout opted out and then not; a lane commit turning the checks off
inside itself refused from a checkout leaving them on). LLR-583 and TC-693
take the plan's text (sections 4.1 and 4.2) verbatim.

**Done-when 2: the call-form rule, the form-less row, the message.**
`interface_form_findings` reads the opt-out first and returns nothing under
it, so the traceability check reports neither a stale cell (as before) nor
either call-form finding (new). A live crossing `call` row with no form (no
`data` cell and no body; a body two files state, even beside a grammatical
cell) was already read as the empty form and reported as a grammar breach;
it is now stated and driven, and the definition gate's uniqueness finding
over the twice-stated body is checked apart from it. The name rule's
finding reads "a name the declared source defines" in place of "a name the
shipped scripts define" (D2), as the name reader reads the project's
declared source root. Tests in `tests/test_contract_home.py`: the
traceability check's form findings under the opt-out are none
(`test_the_traceability_check_lists_each_stale_cell_and_call_form`); the
strict check passes under the opt-out over a grammar breach and over a
defined name, each of which fails it with the checks on
(`test_the_interfaces_check_opt_out_silences_call_form_findings`); the
row with no form is one grammar line (`IF-13` in
`test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code`)
and one strict finding in both form-less states
(`test_a_form_less_crossing_call_row_is_a_grammar_breach`); the four code
shapes' strict findings name the declared source
(`test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes`).
The two call-form tests in `tests/test_trace_interfaces.py` passed only
because the rule ignored the scaffold's opt-out: after the guard they
failed (exit 0), and now turn the interface checks on and name their
fixture interfaces in TC-001's verifies cell; the helper's docstring says
so (D4). LLR-584 and TC-694 take the plan's text (sections 4.3 and 4.4)
verbatim.

**Done-when 3: TC-692 and TC-693's added-row refusal.** No code changed for
TC-692: the stale report already read the opt-out. Its two tests now run
the stale project again under the opt-out: the in-process stale count
gives no line, and the line returns once the opt-out is lifted
(`test_the_trajectory_check_counts_the_stale_cells_and_names_the_report`);
the real trajectory check, plain and strict, prints no stale-count line and
exits 0 on both
(`test_the_regeneration_command_and_the_trajectory_checks_stale_finding`).
TC-692 takes the plan's text (section 4.5); LLR-582 (`Accepted`) is
untouched. TC-693's added-row refusal is driven over two trees (an added
row with no data cell, beside the existing unlike-cell case, in
`test_each_transition_state_is_judged_over_two_trees`) and over the index
(a row added with its body unlike its new cell, with no data cell, and as
its new cell states it, in `test_each_state_is_judged_over_the_index`).

**Done-when 4: the rows, the RESYNC entry and the checks.** The five rows
stay `Drafted`, each with its `evidence` regenerated from the tags
(`trace.py --root . --regen-evidence`). The RESYNC entry, "The contract
hand-over and the crossing `call` form stand down under the
interfaces-check opt-out, and the name rule's finding names the declared
source [since 55cdbde83]", says what an adopter with the opt-out sees change
at the commit hook's step, the merge slot's rider and `trace.py --strict`,
that the checkout's setting governs, and the new wording with the checks
on. The companion documents (D3): `PROCESS.md` section 8 ("none is judged
under `interfaces_check = false`", +49 bytes), the hook's step comment, the
kit README's `contract_home.py` row, the machinery reference (the declared
source, the form-less row, the opt-out) and the enforcement audit.

**The three row rules.** Each of the five texts is the plan's, verbatim;
the code proved none wrong, so none was fixed.

- Rule 1: no text names a code file, module, function, flag or test;
  "the data cell", "the scan profile's files mode", "request:" and
  "answer:" are the registries' and the form's own vocabulary, and "git"
  the external party the rows already named.
- Rule 2: every clause is driven by a test its case names; the
  clause-to-test tables are the plan's section 4 and hold as built (the
  four new tests carry the plan's names).
- Rule 3, both ways:

| Check | Finding |
|---|---|
| LLR-583 against SR-157 | The new sentence is SR-157's "declared opt-outs are vacuous" for the hand-over, at both seams; which declaration counts (the checkout the check runs in) narrows nothing SR-157 states. Every earlier clause is kept. It now agrees with its siblings LLR-398, LLR-408, LLR-421 and LLR-582. |
| LLR-584 against SR-157 | The opt-out clause is the same vacuity; the form-less row is a breach reported naming its interface, SR-157's row-level attribution; "the source modules the project's scan profile reads" is the adopter's own source. It consumes LLR-581's no-form state without redefining it, and keeps its finding distinct from LLR-398's uniqueness finding. Every earlier clause is kept. |
| TC-692 against LLR-582 and SR-157 | It now verifies both halves of LLR-582's "neither check reports a stale interface under the process settings' interfaces-check opt-out", and states nothing LLR-582 does not. |
| TC-693 against LLR-583 and SR-157 | Each clause of LLR-583 is verified, the added row's refusal both ways (unlike its new cell, no data cell) and the opt-out at both seams and both polarities included. Its test also drives the legacy one-word opt-out file, a form of the same process setting; the case does not state it and exceeds nothing. |
| TC-694 against LLR-584 and SR-157 | Each clause of LLR-584 is verified, the opt-out (the form findings and the strict run) and both form-less states included. |

**Red first.** Each new behaviour's test was written and run before its
code:

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider tests/test_contract_home.py tests/test_contract_handover_git.py" rev="cef674657 with commit 1's tests, 2026-12-01" -->
- Deliverable 1, against the base code: `2 failed, 28 passed in 17.83s`.
  `test_the_hand_over_stands_down_under_the_interfaces_check_opt_out`:
  `AssertionError: ('docs/process.toml', [['the index: the paths it changes
  against bbbbbbbbbb cannot be listed; its contract hand-over w... hand-over
  was not judged']], ['commit 0123456789: its parents cannot be read; its
  contract hand-over was not judged'])`.
  `test_the_hand_over_stands_down_at_both_seams_under_the_opt_out`:
  `assert ['the index: ...the registry'] == []` (the staged stale cell
  refused under the opt-out). With the code: `30 passed in 17.24s`.
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider tests/test_contract_home.py" rev="f10fd9c4c with commit 2's tests, 2026-12-01" -->
- Deliverable 2, against the first commit: `3 failed, 20 passed in
  15.12s`. `test_the_traceability_check_lists_each_stale_cell_and_call_form`:
  `assert ['IF IF-001 c...n that order'] == []` ("Left contains 2 more
  items"); `test_the_interfaces_check_opt_out_silences_call_form_findings`:
  `AssertionError: request: a path` / `assert (1, ['FINDING... that order'])
  == (0, [])`;
  `test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes`:
  `AssertionError: ["FINDING (interface): IF IF-001 call form names
  'run_scan', a name the shipped scripts define, written as code
  (backticked); a crossing call row's form names no symbol"]`.
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider tests/test_contract_home.py tests/test_trace_interfaces.py; then the two call-form nodes" rev="f10fd9c4c with commit 2's code, before and after the fixture change, 2026-12-01" -->
- With the code, before the interface module's fixture change: `2 failed,
  70 passed in 146.32s (0:02:26)`, the two call-form tests of
  `tests/test_trace_interfaces.py` exiting 0 under the scaffold's opt-out;
  after it, `2 passed in 19.15s`.

**Tests added for clauses the code already met, and their breakages.** Each
proved by a byte-exact replace in the kit source, the bytecode cleared, one
test by node id, the source restored in the same process, `git status`
clean before and after (a scratch runner outside the repository).

<!-- fig: cmd="breakage.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="f10fd9c4c (rows 1 to 3), 81943cc87 (rows 4 to 6), 9c44a5ed6 (rows 7 and 8), 2026-12-01" -->
| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| an added row with no data cell is admitted (`unlike = cell1 is not None and not ...`) | `test_each_transition_state_is_judged_over_two_trees` | `assert [] == [('IF-2', 'in...unlike-cell')]` | 1 failed in 0.48s |
| the same | git `test_each_state_is_judged_over_the_index` | `AssertionError: (None, 'new', [])` | 1 failed in 5.90s |
| an added row whose body is unlike its new cell is admitted (that arm `return None`) | git `test_each_state_is_judged_over_the_index` | `AssertionError: ('new', 'newer', [])` | 1 failed in 5.07s |
| a crossing call row with no form is passed over (the row loop skips a contract with no form) | `test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` | `AssertionError: []` / `assert (0 == 1)` | 1 failed in 1.25s |
| the same | `test_a_form_less_crossing_call_row_is_a_grammar_breach` | `assert (0, []) == (1, ['FINDING... that order'])` | 1 failed in 1.35s |
| a body two files state reads as the row's data cell (the reader's twice-stated arm) | `test_a_form_less_crossing_call_row_is_a_grammar_breach` (its second state) | `assert (0, []) == (1, ['FINDING... that order'])` | 1 failed in 2.31s |
| the trajectory check's stale count ignores the opt-out (`stale_summary` reads the stale lines directly) | `test_the_trajectory_check_counts_the_stale_cells_and_names_the_report` | `assert ['1 interface... writes them'] == []` | 1 failed in 0.62s |
| the same | git `test_the_regeneration_command_and_the_trajectory_checks_stale_finding` | `AssertionError: []` / `assert 'data cell(s...not the form' not in 'check_traje...rites them\n'` (the plain run) | 1 failed in 2.83s |

**The tests run.**

| Run | Summary |
|---|---|
| Commit 1: the two contract modules, the rider, walk, hook, floor and admission modules, the four whole-tree modules (11) | `219 passed, 1 skipped in 424.03s (0:07:04)` |
| Commit 2: the contract-home, interface, golden, constrains, owner-component and trajectory-architecture modules, the four whole-tree modules (10) | `326 passed, 1 skipped in 328.82s (0:05:28)` |
| Commit 3: the two contract modules, the trajectory-architecture module, the four whole-tree modules (7) | `249 passed, 1 skipped in 49.16s` |
| Commit 4: the RESYNC, sync, doc-reference, shipped-tier, vocabulary, environment and hook modules (11) | `253 passed, 1 skipped in 103.83s (0:01:43)`; the byte caps `3 passed, 72 deselected in 0.29s` |
| The close-out set: every importer of `contract_home` (the two contract modules), the module `trace.py --tests-for contract_home` adds (the interface module), the golden, constrains, owner-component, trajectory-architecture and amendment-brief modules, the hand-over's rider, walk, hook, floor and admission modules, the evidence, census and membership modules, the four whole-tree modules and the RESYNC and sync modules (24) | `643 passed, 1 skipped in 610.95s (0:10:10)` |
| `run_menu.py smoke`, once, on the close-out tree | exit 0: the strict traceability and trajectory checks clean (`check_trajectory: clean (1099 work item(s), 976 done (89%), 37 cancelled, graph acyclic).`), `check_docs: OK - 3830 doc(s), 3894 intra-repo link(s), 0 broken.`, `check_resync: OK, 3 shipped path(s) changed; entry anchored at 55cdbde835a4...`, the tier `4238 passed, 3 skipped, 15 warnings in 148.93s (0:02:28)` (membership 4241, under `max-tests = 4405`, so no re-stamp) and the report-only CPU line (`CPU 882.6 s vs 540 s cpu-seconds`, the box loaded by other sessions), which the checks do not fail on |
<!-- fig: derived="each line's command and revision are in the commit it names; the close-out set ran at b27a6fd91, smoke (run_menu.py smoke) on the close-out tree over b27a6fd91, 2026-12-01" -->

`trace.py --root . --strict` exited 0 after each commit (`interfaces=239
interface-findings=0`, `orphans=0`), and `check_trajectory.py --root .
--strict` exited 0 (`check_trajectory: clean (1099 work item(s), 975 done
(89%), 37 cancelled, graph acyclic).`). `scripts/check_resync.py --root .`:
`check_resync: OK, 3 shipped path(s) changed; entry anchored at
55cdbde835a4bea562585e7823582d8c7a208473`. `check_docs.py --root .` on the
close-out tree: `check_docs: OK - 3830 doc(s), 3894 intra-repo link(s), 0
broken.`
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict; python scripts/check_resync.py --root .; python project-trajectory/scripts/check_docs.py --root ." rev="f10fd9c4c, 81943cc87, 9c44a5ed6, b27a6fd91 and the close-out tree, 2026-12-01" -->

**Deviations from the plan.**

- The in-process opt-out test stubs git (`_kitgit` on the module the step
  and the rider import) rather than mocking the change list alone, and
  drives the commit hook's step and the merge slot's rider in-process too,
  so the smoke tier pins both seams.
- The plan's breakage for the added-row refusal (`return None` in that arm)
  would fail the two-tree test at its existing unlike-cell assertion before
  the new one; the missing-cell arm is proved by a narrower breakage
  (row 1).
- The RESYNC entry's kit-owned list is the three paths the delivery
  inventory ships (`scripts/contract_home.py`, `hooks/pre-commit`,
  `PROCESS.md`): the kit README and the byte-budget skill changed too but
  are excluded from what an adopter receives.

**Found, not fixed.**

1. The hand-over's `introduced-unlike-cell` remedy reads "the form the
   row's data cell states at the parent" for a row the commit adds, which
   has no parent row. The line still names its tree, interface, state and
   a remedy that works (introduce the body as the cell states it).
2. TC-694's evidence names
   `tests/test_trace_interfaces.py::test_a_long_form_cell_draws_no_length_line`
   (the 160-character ceiling WI-1025 retired), which neither LLR-584 nor
   TC-694 states; tagged so since WI-1025. A test beyond its case's text,
   not a clause without a test.
3. The byte-budget skill's prose still says it has "about 10%" free; it now
   has about 7% (F-5 found the same).

**Review.** By the coordinator's reviewers on the branch at `3e78339e2`:
OpenAI Sol at low effort over the whole diff (the plan withheld), and Gemini
Neon at low effort over the prose and requirement text with SR-157, the
accepted siblings and the twenty-first sitting's verdict. Both `APPROVE
findings=0` in one round. The plan was written by the Antigravity CLI
planner (Gemini Neon at high effort) and answered by the coordinator.

**Acts owed to automated adjudication.** No `Accepted` row was amended, so
no re-acceptance is owed. All five rows are `Drafted` and go to the next
sitting together for a first acceptance:

| Row | Cells written | Act |
|---|---|---|
| LLR-583 (`Drafted`, SR-157) | `detail`, `rationale` | first acceptance |
| TC-693 (`Drafted`, SR-157, LLR-583) | `method`, `expected`, `evidence` | first acceptance |
| LLR-584 (`Drafted`, SR-157) | `detail`, `rationale` | first acceptance |
| TC-694 (`Drafted`, SR-157, LLR-584) | `method`, `expected`, `evidence` | first acceptance |
| TC-692 (`Drafted`, SR-157, LLR-582) | `method`, `expected` | first acceptance |

## Context

Filed on trunk on 2026-12-01 by the queue drill's coordinator, from the
twenty-first sitting (WI-1101, the specref). The sitting accepted LLR-581,
TC-691 and LLR-582 and returned the other five rows WI-1025 (F-5) minted
for the one-home mechanism, all `Drafted`, all under SR-157 (its
acceptance criteria: "declared opt-outs are vacuous", SN-012):

- **TC-692**: LLR-582 says neither the traceability check nor the
  trajectory check reports a stale interface under the process settings'
  interfaces-check opt-out; the case verifies the opt-out on the
  traceability check only.
- **LLR-583**: silent on the opt-out, while its siblings (LLR-398, LLR-408,
  LLR-421, LLR-582) each state that it silences them.
- **TC-693**: follows LLR-583, and verifies only the passing case of a row
  added with its body, not the refusal of an added row whose introduced
  body is not its new cell's form.
- **LLR-584**: silent on the opt-out; silent on a live crossing `call` row
  that has no form (no `data` cell and no body, or a body two files state);
  and it says "the shipped scripts" where an adopter's project has its own
  source.
- **TC-694**: follows LLR-584; verifies neither the opt-out nor the
  no-form case.

**What the code does today** (the coordinator read it at filing, trunk
`877c778bf`): the hand-over (`contract_home.handover_lines`, reached by the
commit hook's `contract-handover` step and the merge slot's lane-commit
rider) never reads the opt-out, so a project that turned interface checks
off still has commits refused by it. The call-form rule
(`contract_home.call_form_findings`, called from
`interface_form_findings`) never reads it either, though the stale report
beside it does. A crossing `call` row with no form is read as the empty
form, which breaks the grammar, so it is reported as a grammar breach. The
name rule's finding says "a name the shipped scripts define", though it
reads the project's declared source root.

**The coordinator's rulings (2026-12-01), settling the open choices:**
- Under the interfaces-check opt-out the hand-over judges nothing, at the
  commit hook and at the merge slot, and the call-form rule reports
  nothing; the stale report already stands down. One home: the opt-out
  silences every interface finding the one-home mechanism adds, as SR-157's
  "declared opt-outs are vacuous" asks and as the discharge rule's
  exemption (LLR-408) already does. The opt-out is read from the checkout
  the check runs in, as the stale report reads it.
- A live crossing `call` row with no form (no `data` cell and no body, or
  a body two files state) is a grammar breach, as the code reads it now;
  LLR-584 states it and TC-694 drives it. A body two files state is also
  the definition gate's own uniqueness finding; the two stay distinct.
- LLR-584's "the shipped scripts" becomes the declared source (the
  definitions in the source modules the project's scan profile reads), and
  the name rule's finding message says the same.

## Scope answers

- **S1.** Three deliverables, each able to land on its own, kept in one
  row because all five rows go to one sitting together and share SR-157's
  opt-out clause; on the branch they land in this order, each in its own
  commit: (1) the hand-over stands down under the opt-out, with LLR-583 and
  TC-693 (its added-row refusal included); (2) the call-form rule stands
  down under the opt-out, the form-less crossing row and the finding's
  message, with LLR-584 and TC-694; (3) TC-692's trajectory-check opt-out.
  The RESYNC entry and the close-out follow.
- **S2.** No new authority: SR-157's own opt-out clause.
- **S3.** The choices are ruled above; the build settles none.
- **S4.** `single`: the row adds behaviour over the opt-out's two states
  at two seams (the commit hook's step and the merge slot's lane-commit
  walk) and over the call-form rule's inputs (a form-less row, a twice-stated
  body), so the plan maps each state to its red-first test before the
  build.
- **S5.** No new id: the five rows are `Drafted` and are re-worded in
  place. A RESYNC entry is owed (a shipped script's behaviour changes under
  the opt-out, and a finding's message changes).
- **S6.** Needs WI-1101 (its verdict, the specref).

Critiqued 2026-12-01 (Neon low APPROVE; Sol two MAJORs, S1 and S4, both
adopted above; `docs/reviews/2026-12-01-scope-critiques/WI-1102.md`).

## Done-when

- [x] Under the process settings' interfaces-check opt-out, the commit
      hook's `contract-handover` step passes with no line and the merge
      slot's rider returns none, for a change that would otherwise be
      refused; red first. LLR-583 states it, and TC-693 states and drives
      it.
- [x] Under the opt-out, the traceability check reports no call-form
      finding; red first. A live crossing `call` row with no form (no
      `data` cell and no body; a body two files state) is reported as a
      grammar breach, and the name rule's finding names the declared
      source, not the kit's scripts. LLR-584 states all three in contract
      voice ("the source modules the project's scan profile reads" in place
      of "the shipped scripts"), and TC-694 states and drives each.
- [x] TC-692 states, and a test it names drives, that the trajectory
      check prints no stale-count line under the opt-out. TC-693 states,
      and a test it names drives, the refusal of a row added in a commit
      whose introduced body is not the form of the commit's new `data`
      cell.
- [x] The five rows stay `Drafted`, each checked against its parent
      (rule 3 both ways, SR-157) and listed in the Deliverable for a first
      acceptance at the next sitting. A RESYNC entry, anchored at the
      branch's base, says what an adopter with the opt-out sees change.
      `trace.py --strict`, `check_trajectory --strict` and the smoke tier
      are clean.
