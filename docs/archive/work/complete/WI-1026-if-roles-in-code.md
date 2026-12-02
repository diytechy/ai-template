+++
id = "WI-1026"
title = "A file consuming or requesting an interface cites it with a role tag; each local side hands over from the row to code"
workstream = "process"
sr_refs = ["SR-159", "SR-157"]
specref = ""
needs = ["WI-1025"]
buildtier = "strong"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1026` from the plan committed at
`86d9a072f` ([plan.md](../../../plans/WI-1026/plan.md), written by the
Antigravity CLI planner, D1 to D8 answered by the coordinator), with trunk
(WI-1102 merged) merged in at `2b8b67295`, the base of every measurement
here; the RESYNC check's trunk base is `0a573bf9b`. The commit hooks were on
for every commit. Ids minted: IF-327 and IF-328, LLR-585 to LLR-588 and
TC-695 to TC-698, each `Drafted`, the watermark bumped after each mint. No
status moved, no snapshot was taken, and there is no decisions record: every
choice is a ruling in the spec, an answer in the plan, or stated in a row.

The four commits: `dc5712bec` (IF-327 and IF-328), `b92378011` (the
mechanism, its tests and the rows), `4e4c04bf4` (the migration) and the
close-out commit carrying this Deliverable.

**Done-when 1: the tag.** A line reading exactly `Consumes: IF-NNN[, ...]`
or `Requests: IF-NNN[, ...]` in the carrier the file's type declares its
`Component:` in (a module's docstring; the top `#` lines of a shell,
command, PowerShell, TOML, INI, CSV or extensionless file; the top `REM`
lines of a batch file; a Markdown file's opening comment), one keyword per
line, a line repeated to wrap a list (`gen_arch_map.role_tag_declarations`,
`text_role_tags`, `file_role_tags`; `text_component` and
`_docstring_text_lines` split out so a git blob reads through the same
carrier). One reader returns each file's tags over the scan surface
(`role_home.role_tags`). The five findings (`role_home.role_findings`): a
line opening `consumes:` or `requests:` in any case that is not exactly a
tag; tags in a file with no valid live component; a dead id (an example id
included); a self-citation; and a citation the row's matching side does not
name. `trace.py --strict` counts each as an interface finding;
`check_trajectory.py` prints each as a `WARN` plain and an `ERROR` under
`--strict`, beside the definition gate.

**Done-when 2: the hand-over per endpoint.** `role_home.effective_sides`
reads each endpoint of a row's two sides as generated from its citing files
or authored: an untaken local endpoint, an `external:` one and one naming
the owner's own component stay authored, each endpoint on its own. Per D2
(a) nothing rewrites a row from the tags; an authored edit dropping a
generated endpoint while a file still cites it is refused as `role-stale`
by the hand-over below.

**Done-when 3: losing a citation.** `role_home.judge_roles` over (parent,
commit) refuses a commit whose row still names a generated endpoint after
its last citing file lost the tag, was removed, or changed its `Component:`
(`role-lost-citation`, naming each file and its cause), a row dropping a
cited endpoint (`role-stale`, a retirement included) and a tag the row does
not name (`role-unnamed`); giving the tag to another file of the component,
dropping the endpoint with its last tag, retiring the row with it, keeping
one of two citations, and (D6) adding an endpoint and its tag in one commit
pass. It rides `contract_home._judged` over the blobs that judgement already
reads, so the commit hook's `contract-handover` step fails the commit
(`FAIL`, exit 1) and the merge slot's rider refuses the lane; WI-1102's
opt-out guards in `handover_lines`, `staged_handover_lines` and
`commit_lines` cover it unchanged (section 2.4's overlap points, re-read
after the merge: each reads the checkout the check runs in). The component
registry joins `_touches`; a commit-side one that will not parse is a
refusal naming it; a pair of trees either of which has no scan surface is
not judged. An untaken local endpoint is a warning: a `trace.py` advisory
and a `check_trajectory.py` `WARN`, plain and strict, never a failure.

**Done-when 4: the migration.** 68 files gained 105 tag lines (a docstring
edit only: each file's AST with docstrings stripped equals its parent's,
and all 241 contract forms read the same before and after), so each of the
154 local endpoints the rows name (the 152 at the base, IF-327's and
IF-328's) is taken by at least one file of its component: the untaken
warnings went 154 -> 0, no tag cites an endpoint its row does not name, and
the generated endpoints equal the authored ones. **None differs.** The 103
endpoints naming the owner's own component and the 74 `external:` ones stay
authored by rule (D3), as do the owners. How the files were chosen: a call
row at every importer of its home file in that component that uses a name
the home's binding paragraph gives that row (the per-reader rows of the
spine carrier and the trajectory check at the reader each paragraph names);
a command-line, exit-code, output, environment, git or bytes row at the
file that invokes or reads it; a file row at its named reader, and the
registries, settings, stage record, status page and act ledger read across
the kit at every file of a named component whose code names the artifact's
path or reads it through the kernel's own reader. A reader in a component a
row does not name is not tagged (the row would have to name it first). The
map:

| File | Component | Consumes | Requests |
|---|---|---|---|
| `acceptance_record.py` | CMP-006 | none | IF-175, IF-287, IF-326 |
| `check_trajectory.py` | CMP-006 | IF-037, IF-047, IF-163 | IF-077, IF-194, IF-269 |
| `gen_arch_map.py` | CMP-006 | IF-037, IF-072 | none |
| `held_status.py` | CMP-006 | none | IF-287 |
| `id_carrier.py` | CMP-006 | none | IF-194 |
| `kitlib/authority.py` | CMP-006 | IF-037 | none |
| `kitlib/config.py` | CMP-006 | IF-037 | none |
| `migrate_vocabulary.py` | CMP-006 | IF-037, IF-255 | none |
| `plan_coverage.py` | CMP-006 | none | IF-046, IF-242, IF-287, IF-290 |
| `trace.py` | CMP-006 | IF-072 | IF-224 |
| `check.py` | CMP-007 | IF-001, IF-009, IF-011, IF-012, IF-042, IF-050, IF-139, IF-145, IF-150, IF-165, IF-254, IF-295, IF-304 | IF-010, IF-101, IF-189, IF-194, IF-195, IF-196, IF-308 |
| `check_assumption_gate.py` | CMP-007 | IF-161 | IF-089, IF-215, IF-231 |
| `check_doc_refs.py` | CMP-007 | IF-161 | IF-028, IF-104 |
| `check_docs.py` | CMP-007 | IF-030, IF-163 | IF-112 |
| `check_flows.py` | CMP-007 | IF-029, IF-161 | IF-105 |
| `check_need_form.py` | CMP-007 | none | IF-122 |
| `check_perf.py` | CMP-007 | IF-031 | none |
| `check_privacy.py` | CMP-007 | IF-032, IF-037 | IF-314 |
| `check_readability.py` | CMP-007 | none | IF-189 |
| `check_stubs.py` | CMP-007 | IF-026 | none |
| `check_test_first.py` | CMP-007 | IF-220 | IF-102, IF-199 |
| `check_vendored.py` | CMP-007 | IF-036 | none |
| `check_vocab.py` | CMP-007 | IF-050 | IF-312 |
| `subagent_gate.py` | CMP-007 | IF-037, IF-038 | none |
| `adjudicate_act.py` | CMP-008 | none | IF-124, IF-129, IF-195 |
| `adjudicate_brief.py` | CMP-008 | none | IF-075, IF-114, IF-124 |
| `adoption_record.py` | CMP-008 | none | IF-091 |
| `agent_brief.py` | CMP-008 | IF-161 | IF-109 |
| `agent_common.py` | CMP-008 | IF-068 | IF-314 |
| `agent_loop.py` | CMP-008 | IF-170 | none |
| `agent_policy.py` | CMP-008 | IF-050 | IF-195, IF-196 |
| `agent_route.py` | CMP-008 | none | IF-119 |
| `agent_session.py` | CMP-008 | none | IF-041 |
| `amendment_brief.py` | CMP-008 | IF-161 | IF-075, IF-123, IF-124, IF-129 |
| `census.py` | CMP-008 | none | IF-089, IF-201 |
| `consolidate.py` | CMP-008 | IF-161 | IF-177, IF-178 |
| `coordinator_guard.py` | CMP-008 | IF-277 | IF-315, IF-327 |
| `dispatch.py` | CMP-008 | IF-050 | IF-088 |
| `hats.py` | CMP-008 | none | IF-133 |
| `intake.py` | CMP-008 | IF-050, IF-161, IF-220 | IF-091, IF-092, IF-101, IF-110, IF-123, IF-124 |
| `integrate.py` | CMP-008 | IF-161 | IF-091, IF-101 |
| `landing_rules.py` | CMP-008 | none | IF-091, IF-129 |
| `observation_cadence.py` | CMP-008 | none | IF-200 |
| `plan_artifacts.py` | CMP-008 | none | IF-078, IF-101 |
| `plan_briefs.py` | CMP-008 | IF-059 | IF-108 |
| `plan_coverage_step.py` | CMP-008 | IF-060, IF-153 | IF-152 |
| `rejudge.py` | CMP-008 | IF-161, IF-214 | IF-102, IF-200, IF-215 |
| `review_brief.py` | CMP-008 | IF-060, IF-153, IF-161 | IF-152, IF-328 |
| `review_set.py` | CMP-008 | IF-161 | IF-310, IF-311 |
| `schedule.py` | CMP-008 | IF-054, IF-265 | IF-176 |
| `text_then_act.py` | CMP-008 | none | IF-091, IF-196 |
| `trunk_step.py` | CMP-008 | IF-012, IF-050, IF-150, IF-164, IF-165 | IF-010, IF-120 |
| `gen_cases.py` | CMP-009 | none | IF-270 |
| `gen_components.py` | CMP-009 | IF-161 | IF-141, IF-142, IF-316 |
| `gen_okf.py` | CMP-009 | IF-033, IF-037, IF-161, IF-163 | IF-106 |
| `gen_open_items.py` | CMP-009 | IF-073, IF-220 | IF-075, IF-118, IF-126 |
| `gen_prompt_catalog.py` | CMP-009 | none | IF-098 |
| `gen_release_checklist.py` | CMP-009 | IF-034, IF-161 | IF-107, IF-200, IF-228 |
| `gen_trajectory.py` | CMP-009 | IF-024, IF-050, IF-257 | IF-056 |
| `gen_verdict_rollup.py` | CMP-009 | IF-047 | IF-046, IF-175, IF-179 |
| `kitlib/guard_hooks.py` | CMP-009 | none | IF-315 |
| `pending.py` | CMP-009 | IF-073, IF-255 | IF-125, IF-256 |
| `rendering/traj_panels.py` | CMP-009 | IF-264 | IF-071, IF-093, IF-094 |
| `rendering/traj_views.py` | CMP-009 | none | IF-083 |
| `run_menu.py` | CMP-009 | IF-049 | none |
| `traj_display.py` | CMP-009 | IF-050 | none |
| `traj_parse.py` | CMP-009 | IF-050, IF-161 | IF-082, IF-085, IF-111, IF-132, IF-190, IF-325 |
| `traj_status.py` | CMP-009 | IF-073, IF-163 | IF-071, IF-084, IF-102 |

**Readers in components the row does not name.** A file is tagged only when its component is one the row's side names; a reader in a component the row does not name is an under-declared side and is not tagged here (a tag the row does not name is a strict finding, so the row must name the component first). The coordinator accepted this reading (2026-12-01); the list is for a later row, noted in the queue-drill hand-off. The same tests the migration used for the tagged readers, run over the tree at `bce6607f6`, find 67 candidates over 38 interfaces: 30 by the `call` test (an importer using a name the home's binding paragraph gives the row, or any importer of a home stating one `call` row), 7 by the file-row test (code naming the artifact's path: all seven read the open-items registry, IF-073, in CMP-007 and CMP-008) and 30 by the script test (code naming a script's file). By interface: IF-001 (1), IF-005 (1), IF-009 (1), IF-011 (2), IF-013 (2), IF-028 (1), IF-040 (2), IF-042 (1), IF-043 (1), IF-073 (7), IF-075 (1), IF-080 (1), IF-089 (1), IF-123 (3), IF-124 (3), IF-125 (5), IF-126 (5), IF-131 (3), IF-132 (1), IF-139 (1), IF-144 (2), IF-145 (1), IF-148 (1), IF-154 (1), IF-176 (1), IF-190 (1), IF-197 (2), IF-216 (1), IF-233 (2), IF-267 (2), IF-274 (1), IF-275 (1), IF-279 (1), IF-280 (1), IF-281 (1), IF-298 (1), IF-315 (1), IF-316 (3). The first: IF-316 (the architecture inputs' call row, naming CMP-006 and CMP-009) is read by `check_assumption_gate.py` (CMP-007), `intake.py` and `observation_cadence.py` (CMP-008); IF-073 by `check_docs.py`, `check_vocab.py` (CMP-007), `intake.py`, `integrate.py`, `landing_rules.py`, `schedule.py` and `trunk_step.py` (CMP-008). Where a home's binding paragraphs share a name (the baseline snapshot's IF-123 to IF-126), the candidates are not settled by hand as the tagged readers were. The full table, with each test stated: [readers-unnamed.md](../../../plans/WI-1026/readers-unnamed.md).

**Done-when 5: cover at the file.** `arch_seams._cover` splits the call
rows' requestor endpoints into authored pairs (no file has taken the
endpoint, the interfaces check is off, or there is no scan surface: the row
covers any file of the component, WI-1022's cover) and file triples (a file
carrying the `Requests:` tag of a taken endpoint: the row covers an import
only from that file, `_covered`). An untagged sibling's import reads `...
has no declared IF-### seam at the importing file ...`. No check compares a
tag with the import graph (WI-1015 item 3 not built). The two imports the
plan found would lose cover (`coordinator_guard.py` -> `kitlib/guard_hooks.py`,
`review_brief.py` -> `plan_coverage.py`) take IF-327 and IF-328 (D1 (a));
after the migration the cross-component rule reports nothing over the
repository. LLR-067 and TC-067 are reworded (below).

**Done-when 6: the RESYNC entry.** Variant F's sixth entry, after WI-1025's
five and WI-1102's, anchored at `0a573bf9b`: the grammar, the five
findings, the per-endpoint hand-over and its refusals, cover at the file,
the stand-downs, and the adopter's three steps.

**Done-when 7: the checks.** Over the close-out tree, after the spec moved: `trace.py --root . --strict` exits 0, `interfaces=241 interface-findings=0` and no untaken advisory; `check_trajectory.py --root . --strict` exits 0, `check_trajectory: clean (1099 work item(s), 977 done (89%), 37 cancelled, graph acyclic).`; `scripts/check_resync.py --root .` `OK, 76 shipped path(s) changed; entry anchored at 0a573bf9be477dd7638ad6b99f4471d48802648e`; `check_docs.py --root .` `OK - 3832 doc(s), 3895 intra-repo link(s), 0 broken.` Red-before tests drive each finding, the mixed side and each way of losing a citation (below), and every importer of a changed module ran green (below).
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict; python scripts/check_resync.py --root .; python project-trajectory/scripts/check_docs.py --root ." rev="the close-out tree over 4e4c04bf4, 2026-12-01" -->

**Each new rule under the opt-out, in files mode and with the source root
absent** (each stated in its row and driven by a test):

| Rule | Interfaces-check opt-out | Files mode | Source root absent |
|---|---|---|---|
| The reader (LLR-585) | read regardless; each rule applies the opt-out | nothing | nothing |
| The five findings (LLR-586) | none | none | none |
| The hand-over (LLR-587) | not judged | not judged | not judged |
| The untaken warning (LLR-588) | none | none | none |
| Cover at the file (LLR-067) | the row's cover holds | no import to judge | no import to judge |

**Red first.** The new and changed tests ran against the code without the
change (the scripts stashed, a stub `role_home.py` exposing the API and
answering nothing), before the code was restored and committed:

    FAILED tests/test_role_home.py::test_each_carrier_reads_its_role_tags_and_the_lines_union_per_role
      AttributeError: module 'gen_arch_map' has no attribute 'file_role_tags'
    FAILED tests/test_role_home.py::test_each_role_tag_fault_is_a_finding_naming_its_file
      assert [] == ['scripts/bad...the tag', ...]
    FAILED tests/test_role_home.py::test_a_role_tag_fault_fails_both_strict_checks_and_warns_a_plain_run
      assert (0, []) == (1, ['FINDING...rfaces.toml'])
    FAILED tests/test_role_home.py::test_each_role_transition_is_judged_over_two_trees
      AssertionError: tag deleted   assert [] == [('IF-001', '...st-citation')]
    FAILED tests/test_role_home.py::test_only_an_untaken_local_endpoint_warns
      assert ([], []) == ([], ['IF IF-...il one does'])
    FAILED tests/test_role_handover_git.py::test_each_role_state_fails_the_commit_step_and_its_passing_twin_passes
      AssertionError: ('role-lost-citation', "  ok    contract-handover  no interface's contract changes home ...
    FAILED tests/test_if_owner_component.py::test_a_taken_requestor_endpoint_covers_only_the_importing_files_carrying_its_tag
      assert 0 == 1
    FAILED tests/test_trajectory_arch.py::test_an_untagged_importer_of_a_taken_requestor_warns_plain_fails_strict
    ... (20 in all)
    20 failed, 5 passed in 7.76s
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider tests/test_role_home.py tests/test_role_handover_git.py and the eight new or tagged nodes of test_if_owner_component and test_trajectory_arch" rev="b92378011's tests over dc5712bec's scripts with a stub role_home.py, 2026-12-01" -->

With the code: `316 passed in 177.89s (0:02:57)` over those modules with the
contract, component-header, seam, interface and ratchet modules.
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider tests/test_role_home.py tests/test_role_handover_git.py tests/test_if_owner_component.py tests/test_trajectory_arch.py tests/test_complexity_ratchet.py tests/test_module_size_ratchet.py tests/test_contract_home.py tests/test_contract_handover_git.py tests/test_component_headers.py tests/test_seam_import_forms.py tests/test_trace_interfaces.py tests/test_import_layers.py" rev="b92378011's tree before its commit, 2026-12-01" -->

**Tests for clauses the code already met, and their breakages.** The five
that passed red, each proved by one byte-exact replace, the one test run,
the file restored and `git status` clean:

| Test (TC) | Breakage | Result |
|---|---|---|
| `test_an_unchanged_interface_is_not_judged` (TC-697) | `role_home.judge_roles`: `if sides[0] != sides[1] or sides[2] != sides[3]:` -> `if True:` | fails: `('IF-002', 'CMP-001', 'role-unnamed')` |
| `test_a_requestor_tag_without_an_import_draws_no_finding` (TC-067) | `role_home._file_findings`: `elif cid not in _side(row, role):` -> `elif cid in ...` | fails: a finding on the tagged file |
| `test_a_project_with_no_live_component_row_draws_no_import_finding` (TC-067) | `arch_seams._classifiable_edges`: `if not cmp_ids:` -> `if False:` | fails: an unclassified edge |
| `test_intra_cmp_import_is_silent` (TC-067, tagged here) | `arch_seams._cross_component_scan`: the one-component `continue` guard -> `if False:` | fails: the edge inside CMP-001 reported |
| `test_cross_cmp_no_imports_lines_is_vacuous` (TC-067, tagged here) | `arch_seams._classifiable_edges`: the inventory's imports replaced by every module importing every other | fails: two edges reported |
<!-- fig: cmd="sh breakage.sh (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore, git status" rev="b92378011, 2026-12-01" -->

**Fixtures the change reached.** Two `test_trajectory_arch.py` tests assert
that no trajectory line names a fixture row (`IF-002`, `IF IF-001`); their
rows name a far-side component no file has taken, so the new warning names
them. Each now sets that warning class aside (`_without_untaken`), its
subject unchanged. `docs/stage` was regenerated for the new rows.

**The spine rows** (the three row rules applied to every text written or
amended; clause-to-test tables in the plan, sections 6.2 and 6.3, as
amended here):

- **New, `Drafted`, owed a first acceptance:** LLR-585 (SR-159, the grammar
  and the reader) with TC-695; LLR-586 (SR-157, the five findings) with
  TC-696; LLR-587 (SR-157, the hand-over) with TC-697; LLR-588 (SR-159, the
  untaken warning) with TC-698; and the interface rows IF-327 and IF-328.
  The plan's texts were rewritten: LLR-585 states the reader's indifference
  to the opt-out, LLR-587 states the no-surface stand-down and the
  component-registry refusal, and each clause the tests do not drive was
  cut.
- **Amended `Accepted` rows (text only, drifting):** LLR-067 `detail` (cover
  at the file, the opt-out restoring the row's cover, no reverse check, the
  files-mode and absent-root silence; the inherited code names scrubbed:
  the kernel allow-file path, the source-root key, the scan function, the
  strict flag); TC-067 `method` and `expected` (the new cases; the
  components-check key scrubbed). Every clause LLR-067 stated is kept; two
  of its silent cases (an internal edge, absent imports) gained their TC-067
  tags on existing tests, and a test now drives no live component row.
- **Routed links on `Accepted` rows:** LLR-322 `constrains` gains IF-327,
  LLR-069 `constrains` gains IF-328 (D1 (a)).
- **D4's condition, the three rows left as written.** LLR-374 stays true:
  the import resolution and the edge enumeration it states
  (`resolve_import`, `_classifiable_edges`) are untouched; cover is judged
  after an edge is classified. LLR-042 stays true: the connectivity warnings
  it lists are unchanged and still never change an exit status; the
  untaken-endpoint warning is a class of its own in the same warn-only loop,
  stated by LLR-588. LLR-041 stays true: the endpoint cells are still
  authored text held to the two forms exactly as before; no tag writes a
  cell (D2 (a)), and the role findings join the interface findings without
  altering the integrity rules LLR-041 states. WI-1102's LLR-583, LLR-584,
  TC-692, TC-693 and TC-694 stay true and were not edited: the contract
  judgement is unchanged, and the role lines are appended after it.
- `evidence` regenerated from the tags for TC-067 and TC-695 to TC-698
  (`trace.py --regen-evidence`).

**The tests run.**

- Red: `20 failed, 5 passed in 7.76s` (above).
- The importers of every module the mechanism changed (`gen_arch_map`,
  `contract_home`, `arch_seams`, `trace`, `check_trajectory`, `role_home`,
  `trajectory_arch`, `arch_components`, `bootstrap_manifest`) with the four
  ratchet and sync modules and the new modules, 98 modules, before the
  first commit attempt: `3 failed, 3336 passed, 2 skipped, 15 warnings in
  3402.19s (0:56:42)`; the three were `docs/stage` not yet regenerated for
  the new rows and the two fixtures above, each fixed.
- After the complexity refactor, the core twelve modules: `316 passed in
  177.89s (0:02:57)`.
- The close-out set, the 98 with every module reading a document this
  branch edits (the RESYNC pack, `PROCESS.md`, the interface templates, the
  byte-budget skill, the hook, the reference docs) and the `check.py`
  importers, 120 modules, over the close-out tree before the spec moved:
  `1 failed, 4011 passed, 2 skipped, 15 warnings in 4372.65s (1:12:52)`. The
  one was `test_generated_newlines.py`'s pinned line in
  `gen_open_items.py`, which the migration's two tag lines moved 1638 ->
  1640, re-pinned with its reason: `10 passed in 2.40s`.
- The commit 3 migration's own importer set is nearly the whole suite (68
  modules' docstrings); it is a docstring-only edit (each file's AST with
  docstrings stripped equals its parent's), carried by the smoke tier below
  and the close-out set above. The unfiltered suite was not run (builder
  rule 5).
- `run_menu.py smoke` once at the end, over the close-out tree: both strict lints, the docs and RESYNC checks pass, then the tier `4256 passed, 3 skipped, 15 warnings in 130.66s (0:02:10)`, exit 0. Its CPU line reads `CPU 853.5 s vs 540 s cpu-seconds ... -> OVER`, a warning the audit judges, never the checks (the smoke budget's rule); the tier's 4259 tests stay under `max-tests = 4405`, so no re-stamp.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="the close-out tree over 4e4c04bf4, 2026-12-01" -->
<!-- fig: derived="each line's command and revision as stated in it; the batches ran with python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1026/..., the 98-module set over b92378011's tree before its commit and the 120-module set over the close-out tree before the spec move, 2026-12-01" -->

**Deviations from the plan, and where it was wrong about the code.**

- `arch_inputs._component_scope`, which the plan's reader walked to decide
  "no scan surface", does not look at the files mode; the reader asks
  `arch_interfaces._no_surface_reason`, the contract scan's own test.
- The spine carrier's binding paragraphs give `load()` and `resolve()` to
  nearly every per-reader row, so a name match would tag every importer
  with all of them; each per-reader row is tagged at the reader its
  paragraph names, and the general read surface (IF-102) at the three
  readers its paragraph lists in named components. The same for the
  trajectory check's four per-reader rows, the baseline snapshot's and the
  work-item converter's.
- The plan has IF-264's CMP-009 consumer at `traj_parse.py`; that file only
  holds the guarded scheduler import (IF-085). The reader of the open-items
  key is `rendering/traj_panels.py`. `rejudge.py`'s import of the
  observation module reads the records (IF-214), not the atomic writer
  (IF-315), as IF-315's notes say.
- One `role_findings` returns both the findings and the warnings over one
  scan, in place of the plan's two functions; the hand-over judges no pair
  of trees either of which has no scan surface (not in the plan); a retired
  row whose tag stays is `role-stale`; finding and line wordings differ from
  the plan's drafts.
- The kit README is `project-trajectory/README.md` (the plan said
  `scripts/README.md`).
- The cognitive-complexity floor refused the first commit attempt
  (`_cover`, `_cross_component_scan`, `_judged_interface` over 15, and
  `trace.interface_findings` 24 -> 25); each was decomposed outward, so no
  complexity baseline moved.

**Byte deltas on budgeted files:** `project-trajectory/PROCESS.md` +562
(103,906 -> 104,468, section 8), re-stamped in the three byte-budget skill
copies, whose own capped size went 4,642 -> 4,623. Size ratchet re-stamps:
`trace.py` 3898 -> 3902, `check_trajectory.py` 1654 -> 1658,
`gen_arch_map.py` 1700 -> 1731 (SLOC), each with its reason.

**Acts owed to automated adjudication.** First acceptances: LLR-585,
LLR-586, LLR-587, LLR-588, TC-695, TC-696, TC-697, TC-698 (and the interface
rows IF-327 and IF-328, `Drafted`). Re-acceptances of amended `Accepted`
rows: LLR-067 (`detail`), TC-067 (`method`, `expected`), LLR-322
(`constrains`, routed link), LLR-069 (`constrains`, routed link). WI-1102's
LLR-583, LLR-584, TC-692, TC-693 and TC-694 are owed their first acceptance
at the same sitting, untouched here. Per D7 one sitting; dry-compose it
after the merge.

**Review round 1.** Sol (`gpt-6.1-sol`, low) in two halves on the code and
Neon (low, via agy) on the prose, over `0a573bf9b..191a4ca37`; the
coordinator adopted all six findings, fixed in `3ad3510cc` (code, red first)
and the commit recording this round (documents).

**Review round 2** (narrow, over `191a4ca37..61b46aeaf`, the round-1
findings and the coordinator's rulings prepended): Sol (low) and Neon low
each `APPROVE findings=0`. The plan was written by the Antigravity CLI
planner (Gemini Neon at high effort) and answered by the coordinator; the
build was a Claude builder's.

1. [MAJOR] A git blob keeps a module's byte-order mark, which the disk read
   strips: the role reader got no component and no tags from a marked
   module's blob, so its transitions were skipped and adding a mark falsely
   lost its citations. `gen_arch_map._docstring_text_lines` now drops a
   leading mark. WI-1025's contract-body blob path had the same fault
   (`ast.parse` refused the marked module, so its bodies vanished on that
   side): `text_contracts`, the one place both paths share, drops it too,
   pinned by an untagged regression test in `test_contract_handover_git.py`
   (TC-693 is WI-1102's row and was not edited). LLR-585 states the mark;
   TC-695 and TC-697 drive it (a marked text's tags, a tag deleted under the
   mark refused, the mark added or removed alone passing).
2. [MINOR] A failed read of the component registry read as an absent one.
   With `unreadable=True` (the component registry's read alone) it is now
   `<path> cannot be read`: on the commit's side a refusal line, as an
   unparseable one already was; on the parent's side, unreadable or
   unparseable, every exact `Component:` declaration there counts as valid.
   That is safe because it only over-counts the parent's citations: a
   counted citation turns a pass into a lost-citation refusal, or an
   unnamed refusal into a stale one, and never a refusal into a pass, while
   a commit repairing a broken parent registry is not blocked. WI-1025's
   recorded fail-open reads (the interface registry's, the bodies', the
   surface listing, the profile) are untouched. LLR-587 and TC-697 state and
   drive it.
3. [MAJOR] The RESYNC entry promised passing strict checks without saying
   where the kit's tags are read. Established from the code: the scaffolder
   maps the kit's scripts to `scripts/`, the shipped profile sets
   `[paths] src = src` and lists no `[arch-map] headers`, and the role reader,
   the cover and the hand-over read only that scan surface; F-1's entry
   handles the kit's `Component:` lines on a surface that covers them (the
   scaffolded launchers' line changed), and F-5's say nothing of it. The
   entry now says the kit scripts' tags are inert off the surface, and its
   step 1 has an adopter whose `[paths] src` or headers reach a kit script
   delete that file's tag lines. No registry migration is needed.
4. [MINOR] The machinery reference's sentence on what counts as cover is
   qualified for cover at the importing file.
5. [NIT] IF-073's inline reader list above gains `trunk_step.py`.
6. [NIT] The RESYNC entry's carrier list gains command files.

Red first: `5 failed, 4 passed in 12.97s` against `191a4ca37`'s code, e.g.
`AssertionError: assert 'the index: I...le of CMP-001' == 'the index:
d...as not judged'` (an unreadable commit-side registry read as empty
membership: `... scripts/a.py (component changed)`), `assert
['the index: ...tire the row'] == []` (a mark added to a body's module
refused as `removed-unmoved`), and `ValueError: not enough values to
unpack` (a lost citation passing under an unreadable parent registry).
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider tests/test_role_handover_git.py tests/test_role_home.py::test_a_byte_order_mark_opening_a_text_is_not_part_of_its_carrier tests/test_contract_handover_git.py::test_a_byte_order_mark_neither_hides_nor_removes_a_body" rev="191a4ca37 with the round's tests, 2026-12-01" -->

The round's tests: every module importing `gen_arch_map`, `contract_home`
or `role_home`, the modules `trace.py --tests-for` lists for each, the
RESYNC, rule-sync, doc-reference and ratchet modules, 23 modules:
`667 passed, 1 skipped in 196.74s (0:03:16)`. Over the round's final tree: `trace.py --root . --strict` exits 0, `interfaces=241 interface-findings=0`; `check_trajectory.py --root . --strict` exits 0, `clean (1099 work item(s), 977 done (89%), 37 cancelled, graph acyclic).`; `check_resync` `OK, 76 shipped path(s) changed`; `check_docs.py --root .` `OK - 3833 doc(s), 3896 intra-repo link(s), 0 broken.`; `run_menu.py smoke` once, exit 0, the tier `4257 passed, 3 skipped, 15 warnings in 107.06s (0:01:47)` (its CPU line `732.0 s vs 540 s ... -> OVER`, warn-only; 4260 tests under `max-tests = 4405`).
<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider <the 23 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; check_docs.py --root .; run_menu.py smoke" rev="3ad3510cc with the round's documents, 2026-12-01" -->

**Found, not fixed.** The hook step's passing line still reads `no interface's contract changes home unlike its transition rule` while it now judges the role tags too; it stays as is (D5, the coordinator's ruling of 2026-12-01). A commit deleting every file under the source root passes the role hand-over unjudged, as the no-surface stand-down states, and the working-tree checks then read every endpoint as authored; the coordinator accepted this (2026-12-01). Nothing checks that a tag's file really consumes or calls what it cites beyond its row (the operator's ruling of 2026-12-01).

## Context

Variant F's sixth row (F-6), filed on trunk on 2026-11-21 (queue-drill
HANDOFF §3.3). Ruled in the review-churn plan: consumers and requestors
follow the form's hand-over (revision 35), side by side (revision 36). An
interface's local consumer or requestor endpoint is an authored component
id on the row (WI-1022) until a file whose `Component:` header declares
that component takes the interface with a role tag; from then on that
endpoint is generated from the code. An `external:` endpoint has no file to
cite it and stays authored, as an `external:` owner does. The owner stays
authored permanently (F-call 1 (i)), for its independent over-claim check.

The role tag is its own grammar, never a `Contract IF-NNN:` body, so exactly
one file still states each contract (WI-1022's uniqueness rule).

**WI-1015 under F.** WI-1022 made the cross-component rule's cover a `call`
row naming the importer's component as a requestor. Once that requestor
endpoint is handed over, cover binds at the file: the importing file must
carry the tag itself. WI-1015's item 3 (each requestor imports the owner)
is retired as stated (HANDOFF §3.1 Q1): a citation is checked against the
row, not against the import graph.

**The operator's ruling (2026-12-01, the queue-drill hand-off §3.6, its
third question): tags for every channel, as filed.** No hybrid reading of
requestors from imports, and no reverse check that a `Requests` tag's file
imports the owner: the cover-at-the-file rule (Done-when 5) already refuses
a cross-component import whose file lacks the tag, and a reverse check would
need carve-outs for `external:` owners and for functions handed in as
arguments.

## Scope answers

- **S1.** One deliverable: the tag grammar, the per-endpoint hand-over and
  its transition check, and the tags written where code already consumes
  or requests a local interface. The tags land with the check, or the
  check reports every endpoint.
- **S2.** No new authority: findings over files and registries.
- **S3.** The grammar and every state are closed in Done-when 1 to 3: a
  malformed tag, a tag in a file with no valid `Component:` header, a
  self-citation, a dead id, or a citation the row does not name is a
  finding. Bounded to supported workflows and kit routes (PROCESS.md §6).
- **S4.** `single`: a grammar, a generator and every file that consumes a
  local interface.
- **S5.** No new state or boundary; an endpoint's home moves from row to
  code. Re-cut LLRs (text only, drifting): LLR-067 and LLR-374 (the
  cross-component rule and its import resolution), LLR-042 and LLR-041 (the
  endpoint cells' checks); the lane's plan completes the list.
- **S6.** `needs` WI-1025: the hand-over reuses its transition machinery.
  WI-1021 and WI-1022 are ancestors through it (headers, component
  endpoints). No new package, tool or service.

## Done-when

- [x] **The tag.** A line `Consumes: IF-NNN[, IF-NNN …]` or
      `Requests: IF-NNN[, IF-NNN …]` in the file's header, placed as
      WI-1021's grammar places `Component:` for that file type; only these
      two keywords are tags. One reader returns each file's tags. A
      finding: a tag line that does not parse; a tag in a file with no
      valid `Component:` header; a cited interface the file's own
      component owns; a dead id; a (interface, role, component) the row's
      side does not name, authored or generated (the design adds the
      endpoint first).
- [x] **Hand-over per endpoint.** Each (interface, role, component) endpoint
      hands over on its own: once a file of that component carries the
      matching tag, the endpoint is generated from the tags, and an
      authored edit removing it is refused as stale. Other local endpoints
      on the same side stay authored until taken; `external:` endpoints
      and the owner stay authored.
- [x] **Losing a citation.** Over (parent, commit): when a handed-over
      endpoint loses its last matching citation (the tag deleted, the file
      removed, or its `Component:` changed), the same commit must remove
      that endpoint from the row, or another file of that component must
      take the tag; otherwise a finding, failing `--strict`. A local
      endpoint the row names that no file has taken yet is reported as a
      warning.
- [x] Every file that today imports or reads a local interface it does not
      own carries the matching tag, so the generated endpoints equal the
      authored ones they replace; the Deliverable lists any that differ and
      why.
- [x] **Cover at the file.** For a handed-over requestor endpoint, the
      cross-component rule counts cover for an import from a file of that
      component only if that file carries the matching `Requests` tag; an
      endpoint not yet handed over keeps WI-1022's authored cover. No check
      compares a requestor with the import graph (WI-1015 item 3 is not
      built). The S5 LLRs are amended (drifting, listed for adjudication).
- [x] A RESYNC entry (variant F, after WI-1025's) gives adopters the tag
      grammar and the hand-over.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean;
      red-before tests for each finding, the mixed side and each way of
      losing a citation; every importer of a changed module runs green.
