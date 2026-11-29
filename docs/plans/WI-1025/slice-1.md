# WI-1025 slice 1: the record

The first of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the mechanism, warn-first. Built on `maint/wi-1025` after trunk was
brought in (`6ca20f7ed`, merge base `a07e7ffac`, carrying WI-1083 and
WI-1089) and the coordinator's rulings were recorded (`f0b2a1784`, the plan's
"Revision 2"). The spec stays in `docs/work/queued/` until slice 5 (D8); this
file stands in for the Deliverable until then, as WI-1024's slice records did.
No row of WI-1088's (LLR-300, LLR-564, LLR-565, TC-317, TC-664, TC-665) and
none of its interfaces (IF-075, IF-271 to IF-275) is touched.

## 1. What changed, against the Done-when

| Done-when | Slice 1 |
|---|---|
| 1. One reader, one normalization | Met for the mechanism: `contract_home.effective_contracts(root)` (new module, CMP-006) returns `{IF id: Contract(form, home)}` for every live row through `kitlib.spine.effective_forms`, the one home selection; `kitlib.spine.normal_form` is the one normalization (LF, each line stripped, empty lines dropped, joined with single spaces). The body grammar keeps its line breaks (`gen_arch_map._contract_bodies`), and the generated cell keeps them (`trace.py --regen-forms`, through `arch_tags.write_cells`, the one cell writer the evidence column now shares; section 7, item 1). The interface reference gains "Forms on the row" (IF-179 at the tip) and renders each body as one paragraph, as before; the amendment brief's linked interface reads the reader (D3). No cell is regenerated yet: the migration slices write each cell as they shrink its body. |
| 2. Transitions, commit against parent | Built, warn-first: `contract_home.judge_handover` over two trees (the four states), `handover_lines` over git trees (each side's own scan profile, one batch blob read), `staged_handover_lines` for the new `contract-handover` step in the pre-commit hook's batched floor (`check.py --contract-handover`), and `commit_handover_lines` on the merge slot's lane-commit walk (`text_then_act.LANE_COMMIT_RIDERS`), which judges each lane commit, prints its lines as warnings and refuses nothing until the strict switch (`contract_home.HANDOVER_STRICT`; review round 1, finding 2). The standing stale report: the traceability check's report lists each stale cell (its console printing ten and a count of the rest), and `check_trajectory`'s warn-only loop prints one line counting them and naming that report (section 8). |
| 3. Every body is its form | Not in this slice (slices 2 to 4). |
| 4. The `call` form | Built, warn-first: `contract_home.call_form_findings` (the grammar and the no-symbol rule over the reader's forms), `trace.py`'s advisory; the name reader `gen_arch_map.defined_names` (WI-1028 reuses it). No form is rewritten yet. |
| 5. The `external:` far-side check | Met by the existing definition gate (LLR-398, D12); the reader returns a far-side body as any other (TC-691's test). |
| 6. The 160-character advisory retires | Met (D9): `trace.py`'s length arm and `IF_DATA_MAX` are deleted; the registry headers (live and template), `PROCESS.md` section 8, the machinery reference and the coordinator-cycle recipes (three copies) no longer state it. |
| 7. The discharge clause | Not in this slice (slice 5, D14). |
| 8. RESYNC | One entry, anchored at `a07e7ffac` ("An interface's contract has one home at a time ..."). |
| 9. Checks and tests | Section 4. |

**S5's LLR-080** is answered "no change needed" (D4, option (a)): nothing
renders a form on the dashboard.

**D1's condition did not arise.** `check_trajectory.py --root . --strict`
reports no uncovered cross-component import for the three new callers of
`contract_home` (`check.py`, CMP-007; `amendment_brief.py` and
`text_then_act.py`, CMP-008): IF-089, owned by CMP-006, names both CMP-007
and CMP-008 among its requestors. No interface id was minted.

## 2. What was built, by module

| Module | Change |
|---|---|
| `contract_home.py` (new, CMP-006) | the reader, the generated cell (`forms_regen`, `write_forms`, `forms_regen_report`), the stale report, the hand-over (`judge_handover`, `handover_lines`, `staged_handover_lines`, `commit_lines`, `commit_handover_lines`), the call form (`call_form_findings`); the traceability check's form advisories, the reader run once (`interface_form_advisories`: the stale cells, then the call forms); the console's cut for those two classes (`console_lines`) and the trajectory check's count line (`stale_summary`) |
| `kitlib/spine.py` | `Contract`, `form_text`, `normal_form`, `same_form`, `effective_forms`; `toml_text` (a multi-line basic string for a value holding a line break) |
| `gen_arch_map.py` | bodies keep line breaks; `header_text_lines`, `text_contracts`, `_declared_bodies` (path-free readers for a git blob); `defined_names`; the reference's row-home section and `rows` argument |
| `arch_interfaces.py` | the declaration sites keep each body's text (the reader's surface) |
| `arch_tags.py` | `write_cells`, the one TOML cell writer, extracted from `write_evidence` (which now calls it, behaviour unchanged) for any registry, key and column |
| `trace.py` | `--regen-forms`; the stale-cell and call-form advisories, joined to the data-cell advisories (`if_data_advisories`) so `analyze` stays inside its composer budget, and printed on the console through `contract_home.console_lines`; the length arm deleted; `contract_home` imported unguarded, as `check_trajectory` imports it |
| `check.py`, `hooks/pre-commit` | the `contract-handover` step, its mode and flag, in the batched floor |
| `text_then_act.py` | the lane-commit rider, importing `contract_home` only when the walk reaches it |
| `check_trajectory.py` | one line counting the stale form cells, in the warn-only connectivity loop |
| `amendment_brief.py` | `_stated_contracts` reads the reader (its private home selection retired) |
| `kitlib/bootstrap_manifest.py` | ships `contract_home.py` into a scaffold |

**Sizes.** `contract_home.py` stands at about 330 lines of code, under the
1000 threshold. Reviewed re-stamps, each with its reason in the baseline:
`trace.py` 3879 -> 3884 (D2), `check.py` 1339 -> 1371, `gen_arch_map.py` 1654
-> 1700 (D1), `check_trajectory.py` 1649 -> 1651. The commit hook's complexity
gate refused the first commit for two new functions over the cognitive bound
of 15 (`contract_home._state`, 21; `gen_arch_map.defined_names`, 16); each was
decomposed (`_introduced` split out; the module-level names read through
`_top_level_targets`), not stamped, and the breakage table below was rerun
over the decomposed code, every row still `1 failed`. The import-layer test's
deferred-import window 14..46 -> 14..47: `amendment_brief`'s two deferred
edges became one, and `check` and `text_then_act` gained one each into
`contract_home`, so a check.py step and a lane-commit walk that never reach the
hand-over load none of the contract scan; no cycle or layer edge grew.

**A deliberate change of behaviour.** A body now keeps its line breaks, so two
tests of `tests/test_gen_arch_map.py` that pinned the joined text of a
non-Python header's body (`test_a_non_python_owner_declares_through_its_comment_header`,
`test_a_slash_line_comment_header_declares`) now expect the line break. The
interface reference's bytes for every stated body are unchanged.

## 3. Red first, and the breakage runs

The in-process tests were written before `contract_home.py`, then run against
a stub module exporting the names and returning nothing:

    8 failed, 5 passed in 0.46s
<!-- fig: cmd="python -m pytest -q tests/test_contract_home.py (contract_home.py a stub)" rev="the worktree ahead of the slice-1 commit" -->

The five that passed exercised code written before its test (the order is
stated plainly): the kernel helpers, the body grammar's line breaks, the
reference's section and the name reader. Each was then shown red against the
base: with `gen_arch_map.py` restored from HEAD, the reference test failed
(`TypeError: build_contract_reference() takes from 1 to 2 positional arguments
but 3 were given`), the brief test failed (the form without its line breaks)
and the name-reader test failed (`AttributeError: module 'gen_arch_map' has no
attribute 'defined_names'`); with `kitlib/spine.py` restored too, the module
did not collect (`AttributeError: module 'kitlib.spine' has no attribute
'Contract'`, `1 error in 0.40s`).

The repository cases (`tests/test_contract_handover_git.py`) were written
after the git-tree reader, so each was proved by a deliberate breakage instead:
a byte-exact replace in the source, the module's bytecode cleared, one test by
node id, the source restored in the same process, `git status` unchanged after
each. Two first runs passed (the lane test read every tree from the index
without noticing, and the stale test could not tell a layout difference from a
stale cell); both tests were strengthened and the table is their reruns.

| Breakage | Test that caught it | Failing assertion |
|---|---|---|
| a stale body in both trees passes | `test_each_state_is_judged_over_the_index` | `AssertionError: []`, `1 failed` |
| the merge parent dropped from the staged judgement | `test_a_merge_in_progress_is_judged_against_both_parents` | one base where two were expected, `1 failed` |
| every tree read from the index | `test_each_lane_commit_is_judged_and_the_rider_waits_for_the_strict_switch` | `AssertionError: []`, `1 failed` |
| the hook step prints ok over its lines | `test_the_hook_step_prints_each_line_as_a_warning_and_admits_the_commit` | the `WARN ... IF-001 (stale)` line absent, `1 failed` |
| the stale report left out of the trajectory check | `test_the_regeneration_command_and_the_trajectory_checks_stale_warning` | the WARN line absent, `1 failed` |
| the removal rule dropped | `test_each_transition_state_is_judged_over_two_trees` | `assert [] == [('IF-1', 'removed-unmoved')]`, `1 failed` |
| an unchanged interface judged too | `test_the_hand_over_leaves_an_unchanged_or_twice_stated_interface_alone` | `assert [('IF-1', 'stale')] == []`, `1 failed` |
| the stale report reading a cell exactly | `test_a_stale_cell_is_reported_naming_the_interface_and_its_file` | a layout-only cell reported stale, `1 failed` |
<!-- fig: cmd="breakage.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the slice-1 commit" -->

## 4. The tests added and run

| Module | Tests | Test case |
|---|---|---|
| `tests/test_contract_home.py` (new, smoke) | the reader's homes; the normalization; the reference's two sections; the brief's form | TC-691 |
| same | the regeneration writes only the stale cells with their line breaks; refuses the legacy carrier and a rewrite that will not read back; the stale report, a layout-only difference and the opt-out | TC-692 |
| same | each transition state over two trees; an unchanged or twice-stated interface left alone; each line's tree, state and remedy; the step in the floor and the rider on the walk | TC-693 |
| same | the name reader; the grammar and the no-symbol rule, an internal row, an external far side, files mode | TC-694 |
| `tests/test_contract_handover_git.py` (new, `SLOW_MODULES`) | each state over the index; each lane commit and the waiting rider; the merge parent; the failed change list; the hook step | TC-693 |
| same | the regeneration command and the trajectory check's stale warning | TC-692 |
| `tests/test_trace_interfaces.py` | a long form cell draws no length line (replacing the 160-character test); a crossing call form off the grammar warns without failing | TC-694 |
| `tests/test_gen_arch_map.py` | the two grammar pins re-pinned to the kept line break | — |

**The runs** (builder rule 5: every test module importing a changed module,
205 modules found by grep for the changed modules' names, the four ratchet and
sync modules among them; `-n 6`, `--basetemp` outside the repository).

- The first launch was discarded: stopping its shell left its pytest workers
  running beside the relaunch, and the two together exhausted the box's
  process creation (`returncode=3221225794`, `0xC0000142`, in every case that
  starts a process): `2324 failed, 3657 passed, 15 skipped, 16 warnings, 809
  errors in 359.79s`. No test ran alone in it.
- The first clean run: `7 failed, 6792 passed, 6 skipped, 16 warnings in
  6130.99s (1:42:10)`. Three were a `.ruff_cache` the lint had left under
  `project-trajectory/scripts` (the delivery census found package files in no
  mapping; the cache was deleted, not mapped). Four were this slice's:
  the carrier purity pin (TC-160, section 7 item 1: the cell writer moved to
  `arch_tags`); the evidence writer's failed-replacement test patching
  `arch_tags.write_atomic` (green once the writer stayed in `arch_tags`);
  `analyze`'s composer budget, 241 lines against 240 (the call-form advisory
  joined `if_data_advisories` instead); and the off-spine golden report, which
  gained the call-form advisory's line twice (regenerated deliberately with
  `UPDATE_TRACE_GOLDEN=1`; its diff is those two lines).
- The second clean run: `1 failed, 6798 passed, 6 skipped, 16 warnings in
  6499.72s (1:48:19)`: the composer (`trajectory_arch`) did not expose
  `arch_tags.write_cells`; it now does.
- After that fix, the 39 modules importing the composer, `check_trajectory` or
  `arch_tags`, with the four ratchet and sync modules: `1671 passed, 1 skipped in 1109.75s (0:18:29)`.
- The new modules alone, after the last change: `tests/test_contract_home.py`
  and `tests/test_contract_handover_git.py`, `19 passed`.
- `run_menu.py smoke`, once, after the slice's commit (`4bf383e55`): exit 0;
  `trace.py --strict` `orphans=0 integrity=0 ... interfaces=239
  interface-findings=0`; `check_trajectory: clean (1087 work item(s), 961 done
  (88%), 37 cancelled, graph acyclic).`; `check_docs: OK - 3784 doc(s), 3879
  intra-repo link(s), 0 broken.`; `check_resync: OK, 15 shipped path(s)
  changed; entry anchored at a07e7ffac...`; the tier `4088 passed, 3 skipped,
  16 warnings in 107.57s (0:01:47)` (membership 4091, under `max-tests =
  4235`, so no re-stamp), and the report-only CPU line (`CPU 650.8 s vs 540
  s`), which the checks do not fail on.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="4bf383e55" -->
<!-- fig: cmd="python -m pytest -q -n 6 <the 205 importer modules, then the 39 of the composer, check_trajectory and arch_tags>" rev="the worktree ahead of the slice-1 commit" -->

## 5. Rows added and amended; acts owed

New, `Drafted`, phase 6, held out of sittings until slice 5 (D8): LLR-581
(SR-159), LLR-582, LLR-583, LLR-584 (SR-157), each in its warn-first wording
from the plan (section 7.2), and TC-691 to TC-694, each verifying its SR and
LLR and naming no interface, their `evidence` generated from the test files'
tags. `trace.py --root . --bump-ids` raised the watermark to LLR 584 and TC
694. No accepted row is amended, no status moved, no snapshot taken.

**Acts owed for slice 1: none.** The new rows wait for slice 5's sitting.

## 6. The measure at the tip

- `trace.py --root . --strict`: exit 0; the coverage line unchanged (233, 0,
  6, 0, 0); no length line; the call-form advisory names all 76 crossing
  `call` rows for the grammar and writes 457 code-name lines over 75 of them,
  the migration's worklist for slices 2 to 4.
- `check_trajectory.py --root . --strict`: exit 0; 238 stale cells, since no
  cell equals its body at the base (plan section 0), now one count line (section
  8); each migration slice clears its own.

    interface coverage: 239 interface(s): 233 through a constraining design row, 0 through a constraining requirement, 6 through a naming test case, 0 by observation alone, 0 unreached
    Traceability: SN=31 SR=141 LLR=380 TC=457 orphans=0 integrity=0 verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=9 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=239 interface-findings=0 ac-advisories=1 paraphrase-advisories=1. Report -> docs\test\report.md
    check_trajectory: clean (1087 work item(s), 961 done (88%), 37 cancelled, graph acyclic).
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="the worktree ahead of the slice-1 commit" -->

## 7. Found, not fixed, and for the coordinator

1. **The one cell writer lives in `arch_tags`, not `spine_carrier`
   (confirmed by the coordinator, below).** The evidence column and the
   generated forms both write registry cells generated from what the code
   declares (test-file tags, contract bodies), which is the `arch_tags`
   family's job, while the carrier only reads. Built first
   as `spine_carrier.write_cells`, it failed
   `tests/test_spine_carrier.py::test_the_reader_runs_no_git_reads_no_command_line_and_writes_nothing`
   (TC-160, pinning LLR-166, an accepted row: "the carrier's reader is pure
   ... the only files it touches are the registries it resolves and reads"),
   which forbids any write or `open` in the carrier module. Moving a writer
   there would need LLR-166 amended. So the writer stays where the evidence
   column's TOML rewrite already lived, `arch_tags.write_cells`, generalized to
   any registry, key and column; `arch_tags.write_evidence` and
   `contract_home.write_forms` both call it, which keeps D2's substance (one
   writer serving both) without amending an accepted row.
2. **The warnings were loud; they are now cut** (the coordinator's ruling,
   section 8).
3. **A bare single-word class name passes the no-symbol rule** (confirmed as
   the spec defines it; recorded for WI-1028 to weigh). The rule, which WI-1028
   shares, counts a token as code when it is backticked, contains an underscore,
   carries a capital after its first letter, or is followed by `(`; so a
   one-word class name written bare, such as `Contract` or `Tree`, is admitted,
   while `RowLoader` (an internal capital) and `` `Contract` `` (backticked) are
   not.
4. **The hand-over judges what a commit changes, not the standing debt.** A
   commit that edits a module without changing a body draws no hand-over line
   even though every bodied interface is stale at the base (the standing report
   names those); a body edited in slices 2 to 4 is judged and must carry its
   regenerated cell in the same commit, or its commit prints a warning now and
   is refused after slice 5.
5. **The test-first order** is stated in section 3: the kernel helpers, the
   grammar change, the reference section, the name reader and the git-tree
   reader were written before their tests, each then shown red against the
   base or by a breakage.

## 8. The coordinator's rulings on slice 1, and the change they asked for

Given on 2026-11-29 over `15c923cd5`.

1. **The cell writer: `arch_tags.write_cells` is confirmed.** The plan's
   `spine_carrier` home missed LLR-166 (the carrier writes nothing, pinned by
   the accepted TC-160); LLR-166 is not amended. Section 7, item 1, gives the
   reason the writer lives in `arch_tags`.
2. **The warning volume is cut with the machinery the console already has.**
   The traceability check's console caps each gating class at ten lines and
   one `... +N more <class> finding(s) in the report` line (`_print_gating`,
   the cut WI-1083 touched), and its report lists every advisory whole. The two
   new classes now print the same way: `contract_home.console_lines` filters
   the interface advisories the console prints (one call in `render_console`),
   each class keeping its first ten lines and one line counting the rest,
   while the report keeps every line. The stale cells, which only the
   trajectory check reported, are now computed beside the call forms in the
   traceability check (`interface_form_advisories`, the reader run once), so
   its report lists them; `check_trajectory` has no such cut, so it prints one
   count line naming that report (`stale_summary`) instead of 238 lines. No new
   machinery beyond the filter and the count line. LLR-582 and LLR-584, and
   TC-692 and TC-694, are amended to match (all `Drafted`, out of sittings);
   every clause they gained is driven by a test below.
3. **PascalCase: confirmed as the spec defines it**, recorded in section 7,
   item 3.
4. **The re-stamps and the deferred-import window: confirmed**, each with its
   reason (section 2).

**The new console lines** (`trace.py --root . --strict`, exit 0):

    WARNING (advisory): IF IF-028 call form is not a typed request and answer: a crossing call row's form reads `request: <what is passed>; answer: <what returns>`, in that order
    WARNING (advisory): IF IF-028 call form names 'scan_inventory', a name the shipped scripts define, written as code (backticked); a crossing call row's form names no symbol
    ...
    WARNING (advisory): IF IF-046 call form names 'record_round', a name the shipped scripts define, written as code (backticked); a crossing call row's form names no symbol
    WARNING (advisory): ... +523 more call-form advisory(ies) in the report (533 in all)
    WARNING (advisory): IF IF-001's data cell is not the form its body in 'project-trajectory/scripts/trace.py' states; the cell is generated from the body: run `trace.py --regen-forms`
    ...
    WARNING (advisory): IF IF-011's data cell is not the form its body in 'project-trajectory/scripts/gen_trajectory.py' states; the cell is generated from the body: run `trace.py --regen-forms`
    WARNING (advisory): ... +228 more stale form cell(s) in the report (238 in all)
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="the worktree ahead of the rulings commit" -->

Ten lines of each class print, then the count; `docs/test/report.md` holds all
533 call-form lines and all 238 stale lines. `check_trajectory.py --root .
--strict`, exit 0, prints one line for the stale cells:

    check_trajectory: WARN - 238 interface data cell(s) are not the form the body one file states for each; `trace.py --strict` lists every one in docs/test/report.md, and `trace.py --regen-forms` writes them
    check_trajectory: clean (1087 work item(s), 961 done (88%), 37 cancelled, graph acyclic).
<!-- fig: cmd="python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="the worktree ahead of the rulings commit" -->

**The rows amended** (text only, `Drafted`, no act): LLR-582's last sentence
("The traceability check's report lists each stale interface, naming it and
the file stating its body, while its console prints the first ten such lines
and one line counting the rest; the trajectory check prints one line counting
the stale interfaces and naming that report; and none of these changes an exit
code, nor appears under the process settings' interfaces-check opt-out");
LLR-584's reporting sentence (listed in the report, the console printing ten
and a count of the rest); TC-692's and TC-694's `method` and `expected`, for
the new cases.

**The tests added** (written after the code; each proved by a breakage):
`test_the_trajectory_check_counts_the_stale_cells_and_names_the_report`
(TC-692), `test_the_traceability_check_lists_each_stale_cell_and_call_form`
(TC-692, TC-694) and
`test_the_console_prints_ten_of_each_long_class_and_counts_the_rest` (TC-692,
TC-694) in `tests/test_contract_home.py`;
`test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all`
(TC-694) in `tests/test_trace_interfaces.py`; and the trajectory check's
assertion in `tests/test_contract_handover_git.py` now expects the count line
and no per-interface line.

| Breakage | Test that caught it | Result |
|---|---|---|
| the console prints every line of both classes | `test_the_console_prints_ten_of_each_long_class_and_counts_the_rest` | `1 failed` |
| the traceability console bypasses the cut | `test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all` | `1 failed` |
| the trajectory check prints a line per stale cell | `test_the_regeneration_command_and_the_trajectory_checks_stale_warning` | `1 failed` |
| the traceability check's stale lines dropped | `test_the_traceability_check_lists_each_stale_cell_and_call_form` | `1 failed` |
<!-- fig: cmd="breakage2.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the rulings commit" -->

**The runs.** The tests touching the console and the advisory rows (every `tests/test_trace*.py` and `tests/test_trajectory*.py` module, the two contract modules, `test_constrains`, `test_if_owner_component`, `test_gen_arch_map`, `test_llr_trace_cells`) with the four ratchet and sync modules, `-n 6`: `840 passed, 2 skipped in 220.31s (0:03:40)`. `run_menu.py smoke`, once, after this change's commit (`05e3bf2a1`): exit 0; the console's two count lines (`... +523 more call-form advisory(ies) in the report (533 in all)`, `... +228 more stale form cell(s) in the report (238 in all)`) and the trajectory check's one stale line; `check_trajectory: clean (1087 work item(s), 961 done (88%), 37 cancelled, graph acyclic).`; `check_docs: OK - 3784 doc(s), 3879 intra-repo link(s), 0 broken.`; `check_resync: OK, 15 shipped path(s) changed; entry anchored at a07e7ffac...`; the tier `4091 passed, 3 skipped, 16 warnings in 100.82s (0:01:40)` (membership 4094, under `max-tests = 4235`), and the report-only CPU line (`CPU 641.2 s vs 540 s`).
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="the worktree ahead of the rulings commit" -->

## 9. Review round 1

Over `a07e7ffac..6ac33ab45`, Sol in two halves (code, documents) and Hydrogen.
Hydrogen: `VERDICT: APPROVE findings=0`. Sol, code half: `CHANGES-REQUESTED
findings=3`; document half: `CHANGES-REQUESTED findings=2`. The coordinator's
rulings, and the fix in the commit carrying this section:

1. **Duplicate bodies** (both halves: `kitlib.spine.effective_forms` returns no
   form for an interface two files state, where a fallback to the row's cell
   was expected). **Dismissed.** The fallback was the review brief's paraphrase,
   not the spec: two bodies is the error state WI-1022's uniqueness scan
   already reports; a body exists, so the cell is not the contract's home, and
   showing the cell would hide the conflict. The row (LLR-581), TC-691 and the
   code agree and are kept. The prose was checked against the code: the
   interface reference's "Forms on the row" section lists only interfaces no
   file states (an interface two files state is left out); this record says
   "has no form" (sections 1 and 7.2's row); the machinery reference said "else
   its `Data` cell" and now says the cell where no file states the body and no
   form where two or more do; the RESYNC entry now says the same. The builder's
   own report of slice 1 said "otherwise the row's data cell", which was wrong
   for this case.
2. **The merge rider** (code half: `commit_handover_lines` returned nothing
   without judging while the rules are warn-first, though LLR-583 and the
   shipped prose promise warn-first reporting; document half: the RESYNC
   entry, `PROCESS.md`, the registry header and the machinery reference say
   the rider judges). **Adopted, the code half's way.** The rider now judges
   every lane commit and, while warn-first, prints each line as a warning
   (`  WARN  contract-handover  commit <sha10>: ...`, the commit step's shape)
   and returns none, so the landing goes on; once strict it returns the lines
   and the walk refuses the lane. Every shipped sentence about the rider was
   reread and is now true: `PROCESS.md` section 8 and the live registry header
   ("the merge slot report ..."), the hook's step comment and `check.py`'s
   ("the merge slot asks the same of each lane commit"), the enforcement audit
   and the README row, the machinery reference and the RESYNC entry (each now
   saying the rider prints its lines as warnings and refuses nothing), and
   LLR-583 ("Each refusal is printed as a warning and admits the commit and
   the lane"). TC-693's `expected` states the rider's warning.
3. **Affected interfaces** (code half: `_affected` compared an existing row on
   its data cell alone, so an edit to its requestors or another cell left the
   interface unjudged, against LLR-583's "row differs"). **Adopted.** An
   interface is selected when any cell of its row differs between the parent
   and the commit (a row added or retired included). LLR-583's opening now
   reads "whose body, body presence or any cell of its row differs ... a row
   added or retired included", and TC-693's `method` and `expected` state the
   requestors-only edit.

**Red first.** Two tests, written before the fix:
`tests/test_contract_home.py::test_a_row_edit_to_a_cell_other_than_data_is_judged`
(a requestors-only edit over a stale cell is judged; over a fresh one it
passes) and, in `tests/test_contract_handover_git.py`,
`test_each_lane_commit_is_judged_and_the_rider_warns_until_the_strict_switch`
(renamed from `..._waits_...`: a lane commit carrying a stale hand-over, run
through `kitlib.git.lane_commit_walk` with the rider, yields no refusal and
prints the warning). Against the round's base code:

    E       AssertionError: assert [] == [('IF-1', 'stale')]
    E       AssertionError: assert 'WARN  contract-handover  commit 3769d32936: IF-001 (stale)' in ''
    2 failed in 2.18s

With the fix: `2 passed in 2.89s`.
<!-- fig: cmd="python -m pytest -q <the two tests named>" rev="6ac33ab45 with the tests added, then with the fix" -->

**The runs.** The contract modules, the merge-slot and hook tests covering the rider (`test_adoption_record`, `test_held_status`, `test_held_status_git`, `test_kitlib_lane_walk`, `test_parent_first`, `test_parent_first_git`, `test_plan_gate`, `test_text_then_act`, `test_pre_commit_hook`, `test_commit_floor_census`, `test_integrate_admission`), `test_trace_interfaces` and the four ratchet and sync modules, `-n 6`: `458 passed, 1 skipped in 640.94s (0:10:40)`. `trace.py --root . --strict`: exit 0, the two count lines unchanged (`... +523 more call-form advisory(ies) in the report (533 in all)`, `... +228 more stale form cell(s) in the report (238 in all)`), `orphans=0 integrity=0 ... interfaces=239 interface-findings=0`. `check_trajectory.py --root . --strict`: exit 0, the one stale count line, `check_trajectory: clean (1087 work item(s), 961 done (88%), 37 cancelled, graph acyclic).` `run_menu.py smoke`, once, before the commit: exit 0; `check_docs: OK - 3784 doc(s), 3879 intra-repo link(s), 0 broken.`; `check_resync: OK, 15 shipped path(s) changed; entry anchored at a07e7ffac...`; the tier `4092 passed, 3 skipped, 16 warnings in 107.30s (0:01:47)` (membership 4095, under `max-tests = 4235`), and the report-only CPU line (`CPU 650.5 s vs 540 s`). No size baseline moved.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>; trace.py --strict; check_trajectory.py --strict; run_menu.py smoke" rev="6ac33ab45 with the round's fix" -->

**Review round 2** (narrow, over `6ac33ab45..f7f6df8ce`): OpenAI Sol (`gpt-6.1-sol`, low, via `codex exec`) `VERDICT: APPROVE findings=0`; Gemini Hydrogen (prose) `VERDICT: APPROVE findings=0`. Slice 1 is ready to merge.
