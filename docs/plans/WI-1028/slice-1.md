# WI-1028 slice 1: the record

The first of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the mechanism, refusing an added token from this slice on, with the
standing list warn-only so trunk stays green while slices 2 to 5 rewrite the
existing rows. Built on `maint/wi-1028` over trunk merged in at `a54937c7f`
(F-6, WI-1102 and the twenty-second sitting's acts on it; trunk base
`597e0dcaf`), with the coordinator's answers to D1 to D12 at the plan's end.
The spec stays in `docs/work/queued/` until slice 5 (D8); this file stands in
for the Deliverable until then, as WI-1025's slice records did. No row other
than the three S5 rows and the five new ones is touched.

## 0. Re-measured at the base, and where the plan was wrong about the code

At `a54937c7f`: `trace.py --root . --strict` exit 0 (`Traceability: SN=31
SR=141 LLR=386 TC=463 orphans=0 integrity=0 ... interfaces=241
interface-findings=0 ac-advisories=1 paraphrase-advisories=1`, 12.9 s wall);
`check_trajectory.py --root . --strict` exit 0 (`check_trajectory: clean (1100
work item(s), 978 done (89%), 37 cancelled, graph acyclic).`). The inventory
held 223 entries (F-6's `role_home.py` the newest), 78 of them D1's boundary
set. The planner's driver, re-run at this base, counted refused rows SN 0,
SR 8, LLR 124 and IF 36 (data and notes only); the delivered rule's own count
is section 6. F-6's new rows (LLR-585 to LLR-588, TC-695 to TC-698, IF-327,
IF-328) and WI-1102's (LLR-583, LLR-584) carry no token, nor does LLR-067
as F-6 rewrote it; LLR-374 still does (slice 3's).
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict; python D:/rt1028/measure_exact.py" rev="a54937c7f" -->

Where the plan's reading of the code did not hold, the code and the spec were
followed, each said again in section 7 where the coordinator may rule:

1. **A static import of the inventory from the new shell is a
   cross-component edge** (CMP-006 to CMP-009) that no interface row covers.
   The plan's consumers reached the inventory only through the
   architecture-map tool's dynamic import of the scaffolder, which the seam
   rule cannot see. With no interface id in this lane's ranges, the inventory
   module joins `docs/kernel-modules-allow` with its reason.
2. **D3's glue exclusion applies inside a backticked phrase only**, as D3
   states it. Built first to apply outside backticks too, it admitted 19
   genuine code names over the live rows (slash-joined lists: the dashboard
   palettes' constants, four agent-route readers, two specification
   readers) and removed no false finding, so outside backticks a name joined
   to a slash is judged like any other.
3. **The opt-outs and the scan profile are read from the checkout the check
   runs in**, as the contract hand-over reads its opt-out, not from the
   judged tree's settings (plan section 2.4): the shared readers handle the
   legacy files and a broken settings file, and no further git read can
   fail. The universe under that profile (the files, their names, the
   inventory) is the judged tree's.
4. **An entry the judged tree's inventory refuses is refused only when the
   commit changes the inventory** (against every parent), the same
   added-only reading the rows get; the mapping-purpose report gates such an
   entry whenever it runs.
5. **Accepted test cases left as they are.** TC-204's method still says the
   reader normalizes each entry to source, destination and reference; it now
   yields a fourth element (D7 kept TC-199 and TC-204 out).

## 1. What changed, against the Done-when

| Done-when | Slice 1 |
|---|---|
| 1. The `boundary` class on each inventory entry; every registry, template, configuration file and launcher carries it | **Met.** 78 of the 224 entries (D1's set; the new shell's own entry is code). The one reader (`parse_mapping`, with `mapping_entries`, `manifest_findings`, `boundary_destinations`, `boundary_sources`) yields `MappingEntry(src, dst, ref, file_class)`; the Trust ruling: no class or an unknown one is not a boundary file, an unknown class a finding with its entry kept, a malformed entry a finding left out; the mapping-purpose checker gates both as `malformed_entry`; the scaffolder's copy pass reads through the same reader. |
| 2. The commit check | **Met** for added tokens: the pure rule in `trace_text` (`no_code_tokens`, `no_code_findings`, `added_no_code_findings`) and its shell, `row_text_gate.py` (new, CMP-006): the hook's `row-text-no-code` step and the merge slot's sixth rider. |
| 3. Every existing row passes the same rule | **Not in this slice** (slices 2 to 5). The standing list (section 6) is the worklist: 558 tokens over 169 rows at the tip. The three S5 rows are rewritten and clean. |
| 4. Re-cut rows filed on trunk | **For the coordinator at this slice's merge** (D6): LLR-050, LLR-157, LLR-159 left as they are; SR-162's retired `signal` clause (section 7, item 9). |
| 5. The recipe line amended; PROCESS.md §5 cited | **Met** (commit 3). |
| 6. WI-1018's B1 to B9 | Not in this slice (slice 5's Deliverable). |
| 7. Contract voice for every requirement tier, once, with a pointer from `spine-questions.md` | **Met** (commit 3): §0 of the spine questions states it once and every sitting brief composes it; §1(e), §2(b) and §3 point at it; the spine-authoring skill's frame states it and points at the spine questions. |
| 8. A RESYNC entry | **Met**: one entry, anchored at `597e0dcaf` (commit 5; its scaffolder path corrected in commit 6). |
| 9. Red-before tests; importers green; `trace.py --strict` clean | Section 3 and section 4; `trace.py --strict` exit 0 at every commit. |

**The commits.** `a48a87d90` (the class and its reader), `d328c797b` (the
check, its step, its rider and the standing list), `1f85514c8` (layer 3 and
the recipe), `40ca071f7` (the rows), `d946c762c` (the RESYNC entry),
`6fbec85e6` (the entry's scaffolder path), and the commit carrying this
record.

## 2. What was built, by module

| Module | Change |
|---|---|
| `kitlib/bootstrap_manifest.py` | the fourth element on 78 entries; `BOUNDARY`, `FILE_CLASSES`, `MappingEntry`; `parse_mapping` (the one reader and the Trust ruling) with `mapping_entries`, `manifest_findings`, `boundary_destinations`, `boundary_sources`; the new shell's entry (code) |
| `bootstrap.py` | the copy pass reads `mapping_entries()`; `manifest_findings` re-exported |
| `gen_arch_map.py` | `malformed_entry` in the policy table (gate), `mapping_purpose_findings(manifest_findings=...)`, four-element entries read, the report mode's help; `defined_names_from_texts`, the one name reader over module texts, which `defined_names` now calls over the files |
| `trace_text.py` | the rule (`NO_CODE_COLS`, `NoCodeUniverse`, `path_tails`, `no_code_tokens`, `no_code_findings`, `added_no_code_findings`, `no_code_advisory`, `no_code_refusal`); the SR and SN artifact advisories' remedy (D10) |
| `row_text_gate.py` (new, CMP-006) | `judged_tiers`, `universe`, the standing view (`standing_findings`, `standing_lines`, `console_lines`, `report_lines`), the commit check (`judge`, `staged_lines`, `commit_lines`) and its `--staged` command |
| `check.py`, `hooks/pre-commit` | the `row-text-no-code` step (the shell's `--staged` as a subprocess, so `check.py` imports nothing new) in the batched floor |
| `text_then_act.py` | `commit_no_code_lines`, the sixth rider, importing the shell when the walk reaches it |
| `trace.py` | the standing list: the import, the findings bag's field, one line in `analyze`, one in the report and one in the console |
| `prompts/spine-questions.md`, `skills/spine-authoring/SKILL.md`, `skills/coordinator-cycle/references/recipes.md` | layer 3's text and the recipe (commit 3); per-agent copies synced, `prompts/CATALOG.md` regenerated |
| `docs/kernel-modules-allow` | the inventory module declared a shared kernel module (section 7, item 1) |
| `project-trajectory/README.md`, `docs/enforcement-audit.md`, `RESYNC_PACK.md` | the manifest's and the shell's rows; the audit row; the entry |

**Sizes.** `row_text_gate.py` 284 lines of code and `trace_text.py` 668, both
under the 1000 threshold. Reviewed re-stamps, each with its reason in the
baseline: `gen_arch_map.py` 1733 -> 1742 -> 1750, `bootstrap.py` 1531 -> 1532,
`trace.py` 3902 -> 3908 (`analyze` stays inside its 240-line composer
budget), `check.py` 1370 -> 1378; the import-layer test's deferred-import
window 47 -> 48 (`text_then_act` -> `row_text_gate`, the rider's deferred
import; no cycle or layer edge grew). The commit hook's complexity gate
refused the second commit's first attempt (`trace_text._no_code_cells`,
cognitive 17); the live-row read was split out, not stamped. The three trace
goldens gained the new report section and one console line each
(regenerated deliberately: their fixture's acceptance criterion writes
`add(1,2)`, a name the fixture's source defines).

## 3. Red first, and the breakage runs

**The class and its reader (commit 1).** The two changed entry-shape tests
and five new inventory tests, before the reader, then the sixth new test
(the copy pass):

    7 failed, 17 passed in 7.42s
    1 failed, 24 deselected in 6.47s
<!-- fig: cmd="python -m pytest -q tests/test_mapping_purpose.py; then -k copy_pass" rev="a54937c7f with the tests added" -->

The second line is the copy-pass test: its first form passed against the
old copy pass, because it asserted only destinations the real inventory
also ships; it was strengthened to plant a destination the real inventory
lacks before the code changed.

**The check (commit 2).** The two test modules were written before
`row_text_gate.py` and the rule, then run against stubs exporting the
names and returning nothing:

    26 failed, 5 passed in 19.86s
<!-- fig: cmd="python -m pytest -q tests/test_no_code_row_text.py tests/test_no_code_row_text_git.py (row_text_gate.py and the trace_text rule stubs)" rev="a48a87d90 with the tests added" -->

The five that passed are negatives a stub satisfies (admitted text, pointer
cells, an index before the first commit, a folder outside git, a merge
commit's inherited token). Four of them, and the tests written after the
code they drive, were proved by a deliberate breakage: a byte-exact replace
in the kit source, the bytecode cleared, one test by node id, the source
restored in the same process, `git status` and the file's hash unchanged
after each. The off-git case is held by two guards (the work-tree probe and
the empty head) and was not broken separately.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the glue rule applied outside backticks | `test_a_slash_joined_list_of_names_is_code_and_a_glued_name_in_a_phrase_is_not` | `assert [] == [('name', 'ru... 'RowLoader')]` | 1 failed in 0.21s |
| an internal capital read as any capital after the first letter | `test_text_outside_the_three_classes_is_admitted` | `AssertionError: ('a Tree of rows', 'SN')` | 1 failed in 0.48s |
| a need's pointer cell scanned | `test_pointer_cells_and_example_rows_are_not_judged` | `assert [('SN', 'SN-0...g/engine.py')] == []` | 1 failed in 0.22s |
| a failed batch read read as no text | git `test_a_blob_or_a_commit_git_cannot_read_is_a_refusal_naming_it` | `KeyError: 'scripts/engine.py'` | 1 failed in 2.61s |
| the components-check opt-out ignored | git `test_the_checkouts_opt_outs_stand_down_their_tiers` | `assert 2 == 1` | 1 failed in 5.73s |
| no boundary class without a source root | git `test_an_absent_source_root_judges_the_boundary_class_alone` | `AssertionError: []` | 1 failed in 5.01s |
| a merge commit judged against its first parent alone | git `test_a_merge_commit_inherits_each_parents_tokens` | `assert ['commit 648f...ming no code'] == []` | 1 failed in 6.40s |
| an index with no commit judged against the empty tree | git `test_nothing_is_judged_before_the_first_commit_or_on_a_root_commit` | `assert ['the index: ...s not judged'] == []` | 1 failed in 1.30s |
| each occurrence reported, not each distinct token | `test_the_standing_view_reports_each_distinct_token_once` | `assert [('name', 'ru... 'engine.py')] == [...]` | 1 failed in 0.22s |
<!-- fig: cmd="breakage.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="a48a87d90 with commit 2's changes" -->

The name-reader test against the committed reader (before
`defined_names_from_texts`): `AttributeError: module 'gen_arch_map' has no
attribute 'defined_names_from_texts'`, `1 failed in 0.24s`.

**The layer-3 text and the recipe (commit 3).** The two new prompt tests,
before the text: `2 failed, 108 deselected in 0.41s`.

**A demonstration on this repository** after the rows commit (staged, then
restored, nothing committed): a design row's title given a script's name, a
backticked function name and `docs/stack.ini` drew

    FAIL  row-text-no-code  the index: LLR LLR-602 Title adds the code file 'trace.py' (project-trajectory/scripts/trace.py), which is not a boundary file; state the obligation in contract terms, naming no code
    FAIL  row-text-no-code  the index: LLR LLR-602 Title adds 'standing_lines', a name the scanned code defines, written as code (backticked); state the obligation in contract terms, naming no code

and exit 1; the boundary file in a design row is admitted. The hook ran the
step on every commit from commit 2 on; on the rows commit it judged the
amended and minted rows: `ok    row-text-no-code  no requirement or
architecture row adds a code token or a file name its tier may not name`.
<!-- fig: cmd="python project-trajectory/scripts/row_text_gate.py --staged (a planted LLR-602 title, then restored)" rev="40ca071f7" -->

## 4. The tests added and run

| Module | Tests | Case |
|---|---|---|
| `tests/test_mapping_purpose.py` (smoke) | the entry shape (two tests changed), the boundary class and its set, an unknown class, a malformed entry, the checker's gate and report, the live inventory's classes, the copy pass | TC-718 |
| `tests/test_no_code_row_text.py` (new, smoke) | the five tiers' cells, each class in every tier, the code shapes and the glue rule, the name reader over texts, admitted text, pointer cells and example rows, files mode and no source root, the added-only rule, each distinct token once, each line's parts, the universe and the Trust ruling, the standing view and each opt-out, the wiring, the console cut, the strict exit unchanged | TC-716, TC-717 |
| `tests/test_no_code_row_text_git.py` (new, `SLOW_MODULES`) | sixteen repository cases | TC-716 |
| `tests/test_prompts.py` | contract voice in every tier's brief, the pointers, the skill's frame; the recipe's in-place rewrite and its §5 citation | — |
| `tests/test_kit_path_invariant.py`, `test_guardrails_payload.py`, `test_architecture_decomposition_rubric.py` | the four-element entry read; the kit-path test now reads the inventory as a literal (section 7, item 7) | — |
| `tests/test_trace_golden.py` | the three goldens regenerated | — |

**The runs.** Every module importing a changed module is 157 modules, past
the brief's bound of about 120, so the importers were not run whole: each
commit ran the modules its change reaches, and the final run took the union
of those sets (112 modules), with the four ratchet and sync modules. `-n 6`,
`--basetemp` under `D:/rt1028/s1/`.

- Commit 1: `tests/test_mapping_purpose.py` and its command-line twin, `28
  passed in 1.72s`; with the three consumer tests and `test_profile`, `67
  passed in 46.78s`; the size ratchet after the re-stamps, `4 passed`.
- Commit 2: the two new modules, `35 passed in 37.00s`; 27 modules reaching
  the change (the floor and freshness censuses, the hook, the harness, the
  lane rules, the contract home, the trace goldens and rules, bootstrap,
  dogfood sync, the mapping tests, the four ratchets, the smoke budget):
  `1 failed, 951 passed, 2 skipped in 312.28s (0:05:12)`. The one failure,
  `tests/test_trace_rules.py::test_a_need_with_no_source_produces_nothing`,
  asserts the word "source" absent from a strict run's output, and the
  advisory said "a name the declared source defines"; the advisory now says
  "a name the scanned code defines" and "the code file", the goldens were
  regenerated, and the affected modules ran `118 passed in 44.74s`.
- Commit 3: the 12 modules reading the prompts, briefs, skills or recipes,
  with the skills-sync, skills-index and dogfood modules, `622 passed, 1
  skipped in 149.53s (0:02:29)`.
- Commit 4: the tagged modules, the trace-cells, stage, derive-stage,
  trajectory-staged, baseline-snapshot and trace-rules modules and the four
  ratchets, `476 passed, 1 skipped in 329.83s (0:05:29)`.
- Commit 5: `tests/test_resync_pack.py`, `tests/test_check_resync.py`, `38
  passed in 6.89s`.
- The union at the RESYNC commit (`d946c762c`), the 112 modules those sets
  name: `1 failed, 3834 passed, 21 skipped in 3443.35s (0:57:23)`. The one
  failure was the RESYNC entry's own:
  `tests/test_kit_path_invariant.py::test_strict_surfaces_never_use_a_bare_scaffold_relative_bootstrap_path`
  (the entry said `python scripts/bootstrap.py`, a path only the kit's own
  tree has). Fixed in `6fbec85e6`; that module with the two RESYNC modules,
  `16 passed in 5.48s`, and `check_resync: OK, 11 shipped path(s) changed;
  entry anchored at 597e0dcaf3f18c93fcf6615b04513a294cd15996`.
- `run_menu.py smoke`, once, at `6fbec85e6` (the record's commit adds only
  this file): exit 0; the console's no-code count line `... +548 more no-code
  advisory(ies) in the report (558 in all)`; `Traceability: SN=31 SR=141
  LLR=388 TC=466 orphans=0 integrity=0 ... interfaces=241
  interface-findings=0 ac-advisories=1 paraphrase-advisories=1`;
  `check_trajectory: clean (1100 work item(s), 978 done (89%), 37
  cancelled, graph acyclic).`; `check_docs: OK - 3837 doc(s), 3896
  intra-repo link(s), 0 broken.`; `check_resync: OK, 11 shipped path(s)
  changed; entry anchored at 597e0dcaf3f18c93fcf6615b04513a294cd15996`; the
  tier `4284 passed, 3 skipped, 15 warnings in 103.01s (0:01:43)`
  (membership 4287, under `max-tests = 4405`, so no re-stamp) and the
  report-only CPU line (`CPU 697.8 s vs 540 s`), which the checks do not
  fail on.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="each commit's tree, as named" -->
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="6fbec85e6" -->

## 5. The rows: S5 amended, five minted, each clause to its test

Every cell below was scanned by the rule itself (0 tokens) and for
backticks, underscores, file suffixes, flags and inner capitals by hand;
test cases are not scanned by the rule, and theirs name none either. "In
process" is `tests/test_no_code_row_text.py`, "git" is
`tests/test_no_code_row_text_git.py`, "mapping" is
`tests/test_mapping_purpose.py`.

### LLR-133 (SR-157; verified by TC-126, unchanged) — amended, detail only

Clause by clause against the accepted text:

| Accepted clause | Now |
|---|---|
| `provenance_findings` flags a WI id or a process-doc citation across the normative cells of all three spine registries | kept, the function named as "the spine provenance check" |
| joining the `--strict` failure set via `exit_code` | kept as "joining the strict failure set" (a flag and a function removed) |
| the normative cells: SR Title/Requirement/Rationale/AcceptanceCriteria, LLR Title/Detail/Rationale, TC Method/Expected/Parameters | kept, each cell named in words |
| pointer columns out of scope; each finding names the registry, row and cell | kept verbatim |
| not a finding: an artifact path, a rubric, a sibling spine id, a port-script name | kept, as "not provenance findings" (a script name is now the no-code rule's finding) |
| "the ten declared external ports (ten script names) — the script-name carve-out reaching no wider than that set" | **dropped because nothing enforces it** (a MEANING change for the sitting to judge): the provenance check reports no script name at all, inside the ten or outside them (TC-126's negative half drives one outside the ten as no finding), and the kit declares no external-port set any more; the ten names were code names besides |

The rationale is unchanged. TC-126's method and expected already state every
kept clause and name no code.

### LLR-203 (SR-157 and SR-163; TC-199 and TC-718) — amended: sr_refs, title, detail, rationale

Every accepted clause is kept, its code names replaced by what they are: the
inventory for `MAPPING`, "the inventory's one reader" for `mapping_entries`,
"the shared declared-absences reader" for its function, "the delivery census"
for its function, "the mapping-source-exclusions file" for the exclusions
carrier; "the four finding classes" in the consumers sentence and the
rationale becomes "the finding classes" (the checker now has five; "all four
of the parent's finding classes" stays, true of SR-163's four). Added, each
driven by TC-718:

| Added clause | Test |
|---|---|
| an optional fourth element naming the entry's file class, whose one value, boundary, every registry, template, configuration file and launcher entry carries | mapping `test_every_registry_template_configuration_and_launcher_entry_is_a_boundary_file`; `test_an_entry_reads_with_its_boundary_class_and_the_set_is_its_destinations` |
| the one reader normalizes every entry to its source, destination, reference and class, a bare pair with no reference | mapping `test_mapping_entries_reads_pairs_and_triples_tolerantly`, `test_mapping_entries_matches_the_raw_mapping_rows`, `test_an_entry_reads_with_its_boundary_class_and_the_set_is_its_destinations` |
| the same reader decides the class for every consumer, the scaffolder's copy pass among them | mapping `test_the_copy_pass_reads_the_inventory_through_its_reader`; in process `test_the_universe_takes_the_boundary_class_from_the_inventory` (the no-code check) |
| an entry with no class, or a class the reader does not know, is not a boundary file | mapping `test_an_unknown_class_is_a_finding_and_the_entry_is_not_a_boundary_file`; in process `test_an_entry_with_no_class_or_an_invalid_one_is_not_a_boundary_file` |
| an unknown class is a finding with its entry kept | mapping `test_an_unknown_class_is_a_finding_and_the_entry_is_not_a_boundary_file`; the copy pass copying it |
| an entry it cannot read (not a sequence, the wrong number of elements, an empty source or destination, a reference that is not an id) is a finding and left out, so the copy pass never copies it | mapping `test_a_malformed_entry_is_a_finding_and_is_left_out`, `test_the_copy_pass_reads_the_inventory_through_its_reader` |

The kept clauses stay driven by TC-199's tests, which this slice did not
change. The rationale gains one sentence: the class rides the one inventory
rather than a second list, and an absent or unknown class reads as code.

### LLR-276 (SR-163; TC-204, TC-274 and TC-718) — amended: title, detail, rationale

Every accepted clause is kept: the checker's injected facts are named in words
rather than by its signature; the class names (`missing_file`,
`stale_entry`, `unmapped_file`, `unresolved_reference`) become prose; the
resolver, the policy table, the report function and the command are named by
what they are. Added, each driven by TC-718:

| Added clause | Test |
|---|---|
| the entries the inventory's reader refused are among the injected facts | mapping `test_the_checker_gates_a_malformed_entry` |
| each refused entry, an unknown class or one the reader cannot read, is a malformed entry | same; `test_an_unknown_class_is_a_finding_and_the_entry_is_not_a_boundary_file`, `test_a_malformed_entry_is_a_finding_and_is_left_out` |
| the policy maps malformed entry to gate; the report counts it and fails | `test_the_checker_gates_a_malformed_entry` (the policy row, the count line, the finding line, `ok` false) |

The title drops "four"; the rationale gains the malformed entry beside the
missing and stale ones, with the argument against SR-163 (section 7, item 3).

### LLR-601 (SR-157), TC-716 — new, Drafted, phase 6

| Clause | Test |
|---|---|
| the hook judges the index against its parent | git `test_the_index_is_judged_against_head_and_only_its_additions_refused` |
| and, during a merge, against the commit being merged in | git `test_a_merge_in_progress_is_judged_against_both_parents` |
| the merge slot judges each lane commit against every parent | git `test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane`, `test_a_merge_commit_inherits_each_parents_tokens` |
| a token is added when the cell carries it more often than every parent; inherited, second occurrence, moved, added row | in process `test_only_a_token_the_commit_adds_is_refused`; git `test_the_index_is_judged...` (inherited), `test_a_merge_in_progress...` (second occurrence) |
| the five tiers' text cells | in process `test_the_rule_judges_the_five_tiers_text_cells` and each class test over all five |
| pointer cells and example rows are not judged | in process `test_pointer_cells_and_example_rows_are_not_judged` |
| a source file: full path, trailing part, basename with a suffix | in process `test_a_source_file_that_is_not_a_boundary_file_is_refused_in_every_tier` |
| a defined name: what defines one | in process `test_the_name_reader_reads_a_trees_texts_as_it_reads_files`; git `test_a_name_only_the_index_defines_is_code` |
| written as code: backticked identifier or dotted identifier, underscore, internal capital, opening parenthesis | in process `test_a_defined_name_written_as_code_is_refused_in_every_tier_by_each_shape`, `test_a_slash_joined_list_of_names_is_code...` |
| inside a backticked phrase only a shaped name, not one joined to a hyphen, slash or angle bracket | in process `test_a_defined_name...` (the phrase case), `test_a_slash_joined_list_of_names_is_code_and_a_glued_name_in_a_phrase_is_not` |
| a boundary file in every tier but the design row: path, trailing part, basename with a dot or hyphen; a shared basename as the boundary file | in process `test_a_boundary_file_is_refused_except_in_a_design_row` |
| any other text is admitted | in process `test_text_outside_the_three_classes_is_admitted` |
| the universe is the judged tree's files and names | git `test_a_name_only_the_index_defines_is_code` |
| the class from the tree's own inventory where its source root holds one, else the running kit's | git `test_the_trees_own_inventory_decides_the_boundary_class` (and every other git case, whose trees hold none) |
| an entry with no class or an unknown one is not a boundary file | in process `test_an_entry_with_no_class_or_an_invalid_one_is_not_a_boundary_file`; git `test_the_trees_own_inventory...` |
| an entry the reader refuses is a refusal when the commit changes the inventory | git `test_the_trees_own_inventory_decides_the_boundary_class` |
| each refusal names the tree, row, cell and token with what it is | in process `test_each_line_names_the_row_cell_token_and_what_it_is`; git `test_the_index_is_judged...` |
| it fails the hook's step, which passes a commit with none | git `test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one` (both) |
| at the merge slot it refuses the lane | git `test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane`; in process `test_the_step_rides_the_commit_hooks_floor_and_the_rider_the_merge_slot` |
| a change list, a blob, a commit git cannot read is a refusal naming it | git `test_a_change_list_git_cannot_produce_is_a_refusal_naming_it`, `test_a_blob_or_a_commit_git_cannot_read_is_a_refusal_naming_it` |
| a commit-side registry git cannot read or that does not parse is a refusal | git `test_a_commit_side_registry_that_does_not_parse_is_a_refusal` (an unreadable registry blob takes the same branch; not driven separately) |
| a parent-side registry that does not parse holds no row | git `test_a_parent_side_registry_that_does_not_parse_holds_no_row` |
| nothing judged outside a repository, before the first commit, on a root commit | git `test_nothing_is_judged_off_git`, `test_nothing_is_judged_before_the_first_commit_or_on_a_root_commit` |
| the interfaces-check and components-check opt-outs stand down their tiers, read from the checkout | git `test_the_checkouts_opt_outs_stand_down_their_tiers` |
| files mode: no defined name | git `test_files_mode_reads_no_name_and_keeps_the_paths`; in process `test_no_names_and_no_sources_judge_only_the_boundary_class` |
| an absent source root: no source file and no defined name, the boundary class still judged | git `test_an_absent_source_root_judges_the_boundary_class_alone`; in process the same pure test |

### LLR-602 (SR-157), TC-717 — new, Drafted, phase 6

| Clause | Test |
|---|---|
| LLR-601's classes, cells and opt-outs over every live row of the working tree | in process `test_the_standing_view_reads_the_working_tree`, `test_each_opt_out_stands_down_only_what_it_names`, and the class tests (tagged to both cases) |
| its universe: the files under the source root on disk, their names, the running kit's inventory | `test_the_standing_view_reads_the_working_tree` |
| each distinct token a cell carries | `test_the_standing_view_reports_each_distinct_token_once` |
| an advisory naming the tier, row, cell and token with what it is | `test_each_line_names_the_row_cell_token_and_what_it_is`; `test_the_traceability_check_warns_and_never_changes_its_exit` |
| the console prints ten and a line counting the rest; the report lists every one | `test_the_console_prints_ten_lines_and_counts_the_rest`; `test_the_traceability_check_warns_and_never_changes_its_exit` |
| never joins the failure set: a strict run exits as it would without it | `test_the_traceability_check_warns_and_never_changes_its_exit` |

### TC-718 (SR-163, LLR-203, LLR-276) — new, Drafted, phase 6

Its method and expected state only what LLR-203's and LLR-276's added
clauses state; its tests are the eight mapping tests above.

**Parents.** LLR-601 and LLR-602 sit under SR-157, whose acceptance takes a
rule added at a declared site into its scope by default; each reports a named,
row-and-cell-attributed finding, the commit check gating at its declared gate
(the commit and the merge slot) and the standing list advisory. SR-157 and
SR-163 are `Accepted` and unchanged.

## 6. The measure at the tip: the standing list by tier

The traceability check's standing list over the working tree at the RESYNC
commit (`d946c762c`): 558 tokens over 169 rows, every one warn-only.

| Tier | Rows | Tokens | Source file | Defined name | Boundary file | Cells |
|---|---:|---:|---:|---:|---:|---|
| SN | 0 | 0 | 0 | 0 | 0 | — |
| SR | 8 | 10 | 3 | 1 | 6 | rationale 8, acceptance criteria 2 |
| LLR | 121 | 464 | 58 | 406 | (admitted) | detail 444, rationale 18, title 2 |
| IF | 39 | 72 | 8 | 56 | 8 | notes 66, rationale 4, data 2 |
| CMP | 1 | 12 | 12 | 0 | 0 | notes 12 |
<!-- fig: cmd="row_text_gate.standing_findings('.') counted by tier, class and cell (D:/rt1028/s1/standing.py)" rev="d946c762c" -->

LLR-133, LLR-203 and LLR-276 left the list with this slice (124 refused
design rows at the base, 121 now). LLR-050, LLR-157 and LLR-159, left as
they are for their re-cut on trunk (D6), stay on it until then. `trace.py
--root . --strict`: exit 0, the console's tenth no-code line followed by
`... +548 more no-code
advisory(ies) in the report (558 in all)`, and `Traceability: SN=31 SR=141
LLR=388 TC=466 orphans=0 integrity=0 verified-mechanized=134
verified-demonstrated=7 verified-vouched=0 drafts=5 budgets=4
budget-findings=0 components=4 component-findings=0 interfaces=241
interface-findings=0 ac-advisories=1 paraphrase-advisories=1`.
`check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
(1100 work item(s), 978 done (89%), 37 cancelled, graph acyclic).` The
derived stage reads `live-stage = DevStg-LLReqs` with `drafted = 5` while the
five new rows wait for their sitting, as F-5's slices did.
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="40ca071f7" -->

## 7. Found, not fixed, and for the coordinator

1. **The inventory declared a shared kernel module** (section 0, item 1).
   `scripts/row_text_gate.py` (CMP-006) imports `kitlib/bootstrap_manifest.py`
   (CMP-009), and no `call` row owned by CMP-009 names CMP-006 among its
   requestors, so the seam rule reported the edge. With no interface id in
   this lane's ranges, the module joins `docs/kernel-modules-allow` with its
   reason (data and a pure reader importing nothing, read by CMP-006 and
   CMP-009 by design). The alternative is a `call` row owned by CMP-009,
   requested by CMP-006, which needs an IF id: the coordinator's to choose.
   (The mapping-purpose report already reached the inventory from CMP-006,
   through a dynamic import of the scaffolder the seam rule cannot see.)
2. **TC-204's method is now partly stale.** It says the reader normalizes
   each row to "(source, destination, reference)"; the reader now yields the
   class as a fourth element. Its tests still pass (they read the first three
   by name or by unpacking with the class), and D7 kept TC-204 and TC-199 out
   of this slice. Owed: TC-204's method to read "source, destination,
   reference and class", text only, when the coordinator chooses (an
   `Accepted` TC, so an amendment act).
3. **LLR-276 gains a fifth class SR-163 does not name, and LLR-203 carries
   the boundary class SR-157's rule reads** (row rule 3). SR-163 names four
   finding classes; a malformed entry is argued in LLR-276's rationale as an
   inventory declaration that maps nothing, so the parent's mapping fails
   where the declaration is read. LLR-203 states the class as an element of
   the inventory (the spec's S5 names LLR-203 for it) and LLR-601, under
   SR-157, states what the class admits. A sitting may read either as
   exceeding SR-163; the spec placed both there.
4. **PROCESS.md section 3 still tells an author that a concrete file name
   lives in an SR's acceptance criteria as current-carrier evidence.** That
   contradicts ruling 5 as the spine questions' §0 has stated it since WI-911
   (no SN or SR cell names a file), and the commit check now refuses such a
   name added to an SR's acceptance criteria. Not edited: PROCESS.md is
   byte-budgeted and outside this slice's named surfaces. The spine-authoring
   skill no longer repeats it, and the trace advisories' remedy no longer
   sends a name there (D10).
5. **Lanes in flight when slice 1 lands.** The merge slot's rider judges
   every lane commit against its own parents, so a lane cut before slice 1
   whose commit added a code token to a row is refused at the slot after
   slice 1 merges, even when a later commit of the lane removed it. Before
   merging another lane after this one, run its commits through the rider
   (`row_text_gate.commit_lines`), or fold them.
6. **Two more recipe bullets were brought in line** with the amended one, so
   the recipe file does not contradict itself: the bullet on a move making a
   module-qualified name false (it said keep the accepted symbol) and the
   mechanical verbatim check (it now excepts a contract-voice rewrite, checked
   sentence by sentence).
7. **The kit-path invariant test was reading 198 of the inventory's 223
   rows.** Its pattern dropped every wrapped row with a trailing comma; it now
   reads the list as a literal (all 224 with this slice's new row).
8. **The commit check's cost.** On a commit that changes a judged registry
   it reads every Python source of the judged tree in one batch and parses it
   (about 1.3 s here); a commit touching no registry and no inventory exits at
   the change list. The standing list adds about 0.2 s to `trace.py --strict`
   (12.9 s to 13.1 s, one machine).
9. **The re-cut rows to file on trunk at this slice's merge** (D6): LLR-050
   (with TC-050), LLR-157 (with TC-151) and LLR-159 (with TC-154) stay as they
   are; SR-162's retired `signal` clause is filed then too, while slice 2
   scrubs the file name from its rationale.

## 8. Rows amended and acts owed

- **Amended, `Accepted`, now drifting** (commit 4, and `03a8fed81` for
  LLR-203's parent): LLR-133 (`detail`); LLR-203 (`sr_refs`, SR-157 joining
  SR-163, and `title`, `detail`, `rationale`); LLR-276 (`title`, `detail`,
  `rationale`). Owed: their re-acceptance (the amendment act); LLR-203's new
  parent puts it, and the unchanged TC-199 that verifies it, in SR-157's
  chain as well as SR-163's.
- **First acceptance, `Drafted`, phase 6** (commit 4): LLR-601, LLR-602,
  TC-716, TC-717, TC-718 (which verifies SR-157 too since `03a8fed81`), with
  their parents' chain (SR-157 and SR-163, both `Accepted` and unchanged).
  Owed: their first acceptance.
- `docs/ratify/CURRENT.md` lists those eight, "waiting for automated
  adjudication": under SR-157 LLR-133, LLR-203, LLR-601, LLR-602, TC-716,
  TC-717 and TC-718, with TC-199 shown unchanged as the chain's new member;
  under SR-163 LLR-203, LLR-276 and TC-718.
- **Not amended**: TC-126 (its text already states LLR-133's kept clauses and
  names no code), TC-199, TC-204 and TC-274 (section 7, item 2).

`trace.py --root . --bump-ids` raised the watermark to LLR 602 and TC 718;
no id outside LLR 601 to 615 and TC 716 to 730 was used. No status moved, no
snapshot taken, no decision record written: every choice is stated in a row
or in this record for the coordinator.

## 9. The coordinator's rulings (2026-12-02)

Given on section 7 and section 0's deviations, over `c8aa6fd21`; applied in
`03a8fed81`.

1. **The kernel-allow entry for the inventory module: accepted as written**
   (the kitlib precedent: the ladder, stage, evidence and spine modules sit
   on that list as data and pure readers for the same reason). No interface
   row.
2. **The four deviations: accepted.** D3's glue rule inside a backticked
   phrase only; the opt-outs and the scan profile read from the checkout the
   check runs in, as the hand-over reads them; an entry the inventory
   refuses refused only when the commit changes the inventory; and LLR-133's
   "ten declared external ports" clause dropped because nothing enforces it,
   which the sitting will judge as a MEANING change (section 5's LLR-133 row
   says so).
3. **TC-204's partly stale method: not amended here** (D7); the coordinator
   records it in the hand-off with section 3.8's R6 group.
4. **Parent fit.** The boundary class serves the no-code rule, which is
   SR-157's, not SR-163's mapping rule: LLR-203's `sr_refs` now read SR-157
   and SR-163, and its rationale gains one sentence ("The class itself
   exists for SR-157's rule on what requirement and architecture text may
   name; this row declares it, and LLR-601 states what it admits."). TC-718,
   which verifies LLR-203, cites SR-157 too. LLR-276 stays under SR-163
   alone: its malformed-entry class is inventory integrity, within SR-163's
   stale-entry reporting. The rule-3 checks, both ways:
   - *LLR-203 within SR-163:* its inventory, reference, dogfood and package
     arms, exclusion carriers and burn-down are SR-163's mapping through the
     declared inventory and its recorded exclusions, as before; the class
     clauses no longer lean on SR-163, which they never served. *SR-163
     within its children:* unchanged; LLR-203, LLR-275 and LLR-276 decompose
     it as they did.
   - *LLR-203 within SR-157:* the row declares the class and the reader's
     ruling an SR-157 rule reads (SR-157's acceptance takes a rule added at a
     declared site into its scope, recorded there), and reports nothing at a
     row and cell itself, so it states no violation class SR-157 does not;
     nothing in it contradicts SR-157. *SR-157 within its children:* the
     no-code rule is now decomposed into its input (LLR-203's class), its
     commit refusal (LLR-601) and its standing list (LLR-602).
   - *TC-718 within LLR-203 (and LLR-276):* each clause of its method and
     expected (the four-part entry, the bare pair, the boundary set, the
     unknown class kept and not a boundary file, the malformed entry left
     out, the live inventory's classes, the copy pass) is an LLR-203 clause,
     the gating malformed entry and its report line LLR-276's; it states
     nothing beyond them, and citing SR-157 claims only the class those
     clauses already state.
   - The views regenerated: the acceptance brief now shows LLR-203 and the
     unchanged TC-199 in SR-157's chain as well (section 8).
5. **PROCESS.md section 3** no longer sends a concrete file name to an SR's
   acceptance criteria as current-carrier evidence: the clause now reads
   "and which tier may name a file at all is `prompts/spine-questions.md`
   §0's" (104,468 -> 104,372 bytes, -96). The byte-budget skill's watched
   PROCESS.md row and its own capped row (4,623 -> 4,607) are re-stamped,
   its three copies byte-equal. No test pins the replaced sentence (the one
   "current-carrier evidence" pin asserts the phrase absent from every
   tier's questions). The bullet's lead and its waiver paragraph are
   unchanged: the waiver they describe is the artifact advisories' valve,
   which the spine questions' §2(d) already limits to an accepted cell's
   kept name.
6. **Lanes in flight:** none in this repository. The RESYNC entry's step 4
   now reads: a lane cut before the upgrade is judged commit by commit at
   the merge slot, so a commit that added a code token is refused even if a
   later commit removed it; squash or rewrite such a lane before landing
   it. PROCESS.md joined the entry's kit-owned files.

**The runs** (no code changed, so no smoke rerun). `check_docs: OK - 3838
doc(s), 3897 intra-repo link(s), 0 broken.`; `trace.py --root . --strict`
exit 0 (`Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0
... interfaces=241 interface-findings=0`, the standing list unchanged at 558
in all); `check_trajectory: clean (1100 work item(s), 978 done (89%), 37
cancelled, graph acyclic).`; `check_resync: OK, 12 shipped path(s) changed;
entry anchored at 597e0dcaf3f18c93fcf6615b04513a294cd15996`; the hook's
`row-text-no-code` step `ok` on `03a8fed81`. The modules holding TC-718,
the skills-sync, prompts, rule-sync, kit-path, RESYNC, check-resync and
trace-rules tests with the two byte-cap nodes: `296 passed in 37.92s`; the
three byte-budget nodes (`test_agents_template_stays_within_size_budget`,
`test_always_loaded_docs_stay_within_byte_caps`,
`test_capped_doc_baselines_match_the_real_sizes`): `3 passed, 72
deselected in 0.13s`.
<!-- fig: cmd="check_docs.py --root .; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; python -m pytest -q -n 6 <the modules named>" rev="03a8fed81" -->

## 10. Review round 1

Over `a54937c7f..aff44c8ba`: OpenAI Sol in two halves (code, documents) and
Gemini Neon (low), `VERDICT: APPROVE`. The coordinator adopted all five of
Sol's findings; the fixes are `bd64d153a` (code) and `61dd001ce`
(documents).

1. **[MAJOR] A source root spelled `.` or `./scripts` matched no path.**
   The shell compared git's and the disk's repository paths with the raw
   `[paths] src`, so under either spelling no file was under the root and an
   added source-file or defined-name token passed. The root is now read in one
   place (`row_text_gate.source_root`: a backslash read as a slash, a leading
   `./` and a trailing slash dropped, the repository root the empty path), and
   the file filter shares the name reader's hidden-path rule
   (`kitlib.spine.hidden_rel`). The standing view had the same fault: it now
   walks the disk with hidden and cache directories pruned, and reads the
   names from those files through the one name reader (`gen_arch_map`'s
   reader over texts), so both views take one file list and the repository
   root never makes it walk an environment directory. The name reader itself
   was sound (it takes a path, which `Path` normalizes). Not in this slice:
   the contract hand-over's own surface filter (`contract_home._on_surface`)
   compares the raw root the same way; it is WI-1025's, noted here for the
   coordinator.
2. **An unreadable source blob was refused without naming it.** The batch
   reader now returns the first path git could not read (the first of all
   when the batch itself fails), and the refusal reads `<tree>: <path>
   cannot be read; its row text was not judged`.
3. **A reference that is not an id passed the reader.** LLR-203 says the
   reader refuses "a reference that is not an id", so the reader now checks
   the shape (an id such as `SR-163`); such an entry is a malformed entry,
   left out and no boundary file. A well-formed id that resolves to nothing
   stays the checker's warn-class unresolved reference. LLR-203's text was
   already right and is unchanged; TC-718's method and expected name the
   case. The live inventory's 41 references are all well-formed (its reader reports
   no finding).
4. **The recipe let a clause go because code no longer enforces it.** The
   in-place rewrite now keeps every obligation, each accepted clause
   restated; removing an obligation, like a row that no longer fits, goes to
   `docs/process.md` §5's design replacement, cited. LLR-133's dropped clause
   stays as ruled (section 9, item 2); the recipe does not generalize it.
5. **The skill restated §0.** The spine-authoring skill's frame now points
   at the spine questions' §0 in one sentence of orientation, its heading
   retitled ("The frame: one voice rule, held in the spine questions"; the
   old heading shared a five-word run with §0's bullet), keeping the
   trace-fields guidance and the published-bodies note. No byte budget
   moved (the skill is not budgeted). The RESYNC entry now says the skill
   points at §0.

**Red first.** The source-root and blob tests, against `aff44c8ba`'s shell:

    4 failed, 2 passed in 5.40s

(the trailing-slash spelling was already read; `./scripts`, `.`, the
`source_root` reading and the named blob failed). The reference case:
`AssertionError: assert ['docs/w', 'docs/z', 'docs/v'] == ['docs/z',
'docs/v']` (the bad entry kept). The two prompt pins: the skill sharing 16
five-word runs with §0's contract-voice bullet, and the recipe bullet
holding "no longer enforces".
<!-- fig: cmd="python -m pytest -q <the new and changed tests named>" rev="aff44c8ba with the tests added" -->

**The tests added or changed.** In process:
`test_the_declared_source_root_reads_as_a_repository_relative_path`
(TC-716, TC-717). Git: `test_a_source_root_spelled_with_a_dot_or_a_slash_is_judged`
(three spellings) and `test_a_blob_or_a_commit_git_cannot_read_is_a_refusal_naming_it`
(the batch failing whole and one blob among several) (TC-716). Mapping:
`test_a_malformed_entry_is_a_finding_and_is_left_out` (a reference that is
not an id, and an id that resolves to nothing, kept) (TC-718). Prompts: the
two pins above. TC-716's and TC-717's method and expected name the root's
spellings and the named blob; TC-718's the malformed reference; the
evidence cells regenerated from the tags.

**The runs.** The modules holding TC-716 to TC-718, every test module naming
the shell or the inventory module, and the modules reaching them (bootstrap,
the mapping command, the rubric and guardrails consumers, profile, dogfood
sync, text then act, the contract home, the trace goldens and rules, the
hook, the floor census, skills-sync and skills-index, prompts, rule-sync,
the RESYNC and check-resync modules, trace cells, the three ratchets), 27
modules, `-n 6`: `809 passed, 1 skipped in 393.59s (0:06:33)`; the three
byte-budget nodes, `3 passed, 72 deselected in 0.12s`; the complexity gate
`check_complexity: OK - 165 row(s) over 15, unchanged from baseline.`
`run_menu.py smoke`, once, at `61dd001ce`: exit 0; `Traceability: SN=31
SR=141 LLR=388 TC=466 orphans=0 integrity=0 ... interfaces=241
interface-findings=0`, the standing list unchanged at 558;
`check_trajectory: clean (1100 work item(s), 978 done (89%), 37 cancelled,
graph acyclic).`; `check_docs: OK - 3838 doc(s), 3897 intra-repo link(s), 0
broken.`; `check_resync: OK, 12 shipped path(s) changed; entry anchored at
597e0dcaf3f18c93fcf6615b04513a294cd15996`; the tier `4285 passed, 3
skipped, 15 warnings in 96.62s (0:01:36)` (membership 4288, under
`max-tests = 4405`) and the report-only CPU line (`CPU 688.0 s vs 540 s`).
<!-- fig: cmd="python -m pytest -q -n 6 <the 27 modules>; run_menu.py smoke" rev="61dd001ce" -->

### 10.1 Review round 2

Narrow, over `aff44c8ba..b085a357a`, with round 1's findings and the coordinator's rulings prepended: OpenAI Sol (low) and Gemini Neon (low) each `APPROVE findings=0`. The plan was written by the Antigravity CLI planner (Gemini Neon at high effort) and answered by the coordinator; the build was a Claude builder's.
