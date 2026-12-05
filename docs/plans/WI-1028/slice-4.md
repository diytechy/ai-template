# WI-1028 slice 4: the record

The fourth of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the design rows under the frame, assumption, dashboard and launcher
requirements that the standing no-code list names, each rewritten in place to
contract voice with every clause kept, each clause driven by a test its
verifying case names; and the twenty-fifth sitting's five returned rows
(WI-1108), which the coordinator gave back to this slice. Built on
`maint/wi-1028` over trunk merged in at `494d57a95` (slices 1 to 3 merged, the
twenty-fifth sitting's act taken). The spec stays in `docs/work/queued/` until
slice 5 (D8); this file stands in for the Deliverable, as
[slice-3.md](slice-3.md) did. No row outside the slice's list is touched, and
none of LLR-050, LLR-157, LLR-159 (WI-1104's) or LLR-187 (WI-1105's).

## 0. Re-measured at the base, and where the plan did not hold

At `494d57a95`, before any edit, the traceability check's standing list held
326 tokens over 87 design rows (296 defined names, 30 source files; detail
318, rationale 7, title 1), slice 3's tip count; no other tier holds one. **All
thirty-seven of the plan's rows are on it** (99 tokens), and no other standing
row sits under their twenty-three parent SRs (SR-052 to SR-054, SR-112,
SR-160, SR-168, SR-169, SR-187 to SR-198, SR-204, SR-211, SR-213, SR-214), so
the plan's list and the standing list agree. The five returned rows (LLR-197
with TC-193, LLR-185 with TC-180, LLR-206) are not on it: slice 3 cleared
their tokens, and the sitting returned them for mechanism narrated in words.
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts . LLR; python D:/rt1028/s4/partition.py" rev="494d57a95" -->

Every row went into its audit whole (title, detail and rationale), clause by
clause against the tests its verifying cases name. The audit held seven of the
thirty-seven: in each, a clause is not what the code does (section 8). They are
left exactly as accepted for the coordinator's ruling, with their rewrites
drafted outside the repository. **Thirty rows are rewritten**, and the three
returned rows rewritten to the sitting's dispositions (section 6).

Where the plan's reading did not hold, the brief, the code and the
coordinator's rulings were followed:

1. **The rows are short, but their clauses were not all driven.** The plan
   (section 3.1) expected the accepted clauses to be tested already; in
   twenty-seven of the thirty rewritten rows at least one clause was not
   (LLR-105, LLR-109 and LLR-120 were driven throughout). Each
   gap now has a test, red by a one-line breakage (section 7), and each case
   whose text must state it is amended (section 12).
2. **Seven rows hold a clause the code does not do** (section 8): LLR-051,
   LLR-086, LLR-099, LLR-110, LLR-119, LLR-216 and LLR-220. The plan named none.
   The coordinator ruled on all seven on 2026-12-05 (section 13).
3. **The plan's samples for LLR-043, LLR-102 and LLR-224** (section 3.3)
   are close to what landed, but each landed text was written from its
   accepted text and the code, keeping the accepted wording wherever the
   sample paraphrased it, so each table below quotes the accepted text, not
   the sample.
4. **The smoke tier.** The base's stamp is `max-tests = 4405`; slice 3's
   merge ran 4319 members. This slice adds fifty-one test functions, sixteen
   in the smoke tier; the tier stays under the stamp (section 10).

## 1. What changed, against the Done-when

| Done-when | Slice 4 |
|---|---|
| 3. Every existing SN, SR, LLR, IF and CMP row passes the rule; each rewrite keeps every obligation | **LLR, in part**: thirty design rows leave the standing list (87 rows to 57, 326 tokens to 238; section 9), each rewrite clause by clause in sections 2 to 5, every clause driven by a named test. Seven rows held for a ruling (section 8). The twenty-fifth sitting's three returned rows (and their two cases) rewritten to its dispositions (section 6). |
| 4. A row that no longer fits is left and filed on trunk | No new re-cut. The seven held rows fit the design; a clause in each is stale, and section 8 proposes the ruling for each. |
| 9. Red-before tests; importers green; `trace.py --strict` clean | No kit source changed. Fifty-one new tests and seventeen existing tests newly tagged to the case that states their clause, each proved by a one-line breakage (94 runs, section 7); the runs in section 10. |
| 1, 2, 5, 6, 7, 8 | Not in this slice (met in slices 1 to 3, or slice 5's). |

**The commits.** `beca368d8` (the frame rows), `f5afc55c2` (the
assumption-tier rows), `3872dd3f3` (the state-view rows), `262b737ee` (the
skill-sync, launcher, stage-input and roster rows), `b86ccce0a` (the three
returned rows), and the commit carrying this record. Each row commit carries
its tests, the cases it amends, the regenerated evidence and the regenerated
views.

Each row is `Accepted`; each change is text only. In each table the left
column quotes the accepted clause, code names as written; "kept verbatim"
means its words are unchanged, "kept, X now Y" that a code name is reworded to
what it is, and the right column names the test that drives the clause (each
in a verifying case's evidence, by node or by its module). Every new cell was
scanned by the no-code rule as a design row (no token) and by a hand scan for
backticks, underscores, suffixes, flags, inner capitals, call parentheses,
test paths, line references, constants, dotted names and module stems; each
hit kept is under "Considered and kept". The case cells this slice edited
were scanned the same way and pass the requirement-form rules; the other
cells of an amended case were not scanned until review round 1, which found
four `parameters` cells naming test files and fixtures (section 14).

## 2. The frame rows under SR-187 to SR-193 (`beca368d8`)

### LLR-211 (SR-187; TC-212) — amended: detail; TC-212 amended: method

Tests: `test_frame_system` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The crossing's system cell: schema, carrier and template" | kept verbatim | — |
| kitlib/spine.py declares SYSTEM_VALUES = ("operation", "delivery") once | kept, "kitlib/spine.py declares SYSTEM_VALUES = (...)" now "The spine vocabulary declares the closed pair of systems of interest, operation and delivery, once" | **new** `test_the_system_pair_is_declared_once_and_the_frame_rules_read_that_one` (value, and the frame rules hold that very declaration) |
| and adds `system` to OFFSPINE_KEYS["B-ID"] | kept, now "the crossing tier's schema carries a system key" | same **new** test; also `test_the_three_leg_key_comparison_passes_with_the_key_on_every_leg` (schema leg) |
| spine_carrier.OFFSPINE_COLUMN maps system -> System | kept, now "the carrier maps the system key to the System column" | **new** `test_the_system_key_and_its_column_map_both_ways` |
| and migrate_carrier.KEY carries the exact inverse, so the carrier's reader and writer maps stay a bijection | kept, now "the carrier migration's column-to-key map carries the exact inverse, so ..." | same **new** test |
| The template's B-000 example row carries `system = "operation"` | kept (backticks dropped) | `test_the_shipped_example_crossing_carries_the_cell` |
| so the dogfood key rule sees the key shipped on every leg | kept verbatim | `test_the_three_leg_key_comparison_passes_with_the_key_on_every_leg` |
| A live frame carries the cell on its crossings only in the reviewed commit that also updates the frame's pinning test, because the frame changes by ruling | kept verbatim | **new** `test_the_live_frames_system_cells_move_only_with_this_pin` (the live frame's system cell per crossing, pinned) |

**Row rule 3.** Within SR-187: the closed pair, its carrier and its shipped
example are what let each crossing carry one value from the pair; nothing
beyond the parent. TC-212 against LLR-211 and LLR-212: each sentence added is
one of their clauses.

**Considered and kept.** `system`, System, B-000 (a registry key, its column
and the template's example id, as vocabulary); "dogfood key rule" (the
kit's registry key comparison, by its working name); `system = "operation"`
(the template's cell as written, a boundary file's content).

**Tests added.**
- `test_the_system_pair_is_declared_once_and_the_frame_rules_read_that_one`; breakages: the frame rules declaring their own copy of the pair (`SYSTEM_VALUES = ("operation", "delivery")` after the stakeholder required-cells line) — red on the identity; `system` dropped from the crossing tier's schema keys — red.
- `test_the_system_key_and_its_column_map_both_ways`; breakages: the reader map's `"system": "System"` to `"Systems"` — red; the migration's `"System": "system"` to `"systems"` — red.
- `test_the_live_frames_system_cells_move_only_with_this_pin`; breakage: the live frame's one `system = "delivery"` (B-05) to `"operation"` — red.

**Case amended.** TC-212 `method`: the declared-once pair, the schema key,
the two-way map and the live-frame pin stated (with LLR-212's two clauses,
see there). No code name was in it; none added.

**For the coordinator (reading).** The "frame's pinning test" did not pin
the cell before this slice: the external-frame pin test pins counts and spent
ids only. The new pin lives in TC-212's module, beside the cell's other
tests, not in the external-frame module. If the row's "the frame's pinning
test" means that module's test only, the pin moves there (its case is
TC-182's, not this row's).

### LLR-212 (SR-187; TC-212) — amended: detail; TC-212 amended: method (with LLR-211)

Tests: `test_frame_system` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Crossing system findings: an unknown value fails the frame check, a missing one is advisory" | kept verbatim | — |
| frame_rules.py is a pure join module beside coherence.py for the frame and need-tier rules | kept, now "The frame and need-tier rules live in a pure join module beside the checker's cross-row rules" | **new** `test_the_frame_rules_module_reads_no_file` |
| it reads no file | kept verbatim | same **new** test |
| and trace.analyze composes its producers, so trace.py grows only by the composition lines | kept, now "the traceability check's analysis composes its producers, so the check grows only by the composition lines" | the scaffold runs: `test_a_value_outside_the_pair_fails_the_strict_run_naming_the_crossing`, `test_a_crossing_declaring_nothing_is_one_advisory_and_the_strict_exit_stays_0` (the rule's output reaches the check's own report); the reason clause rides with the no-file-read test |
| frame_system_findings(bifs) returns (failures, advisories) | kept, now "The crossing-system rule returns failures and advisories" | the two tests above (one failure line, one advisory line) |
| a `system` value outside SYSTEM_VALUES is a failure naming the crossing and joins the frame class that fails --strict | kept, now "outside the closed pair ... fails the strict run" | `test_a_value_outside_the_pair_fails_the_strict_run_naming_the_crossing` |
| a crossing carrying no value is an advisory naming it and joins the warn pipe | kept verbatim | `test_a_crossing_declaring_nothing_is_one_advisory_and_the_strict_exit_stays_0` |
| The frame schema tier stays warn-only, so the vocabulary is judged here and nowhere else | kept verbatim | **new** `test_the_crossing_tiers_schema_judges_no_system_value` |
| Vacuous when the frame declares no crossing | kept verbatim | `test_a_frame_file_with_no_crossing_is_vacuous`, `test_a_project_with_no_frame_file_is_vacuous` |

**Row rule 3.** Within SR-187: an out-of-pair value fails naming the
crossing, a missing one is reported without failing, no crossing is
vacuous; the module boundary is this row's design, below the parent.

**Considered and kept.** "the checker's cross-row rules" (the cross-row
coherence rules, in contract terms); "frame class", "warn pipe", "strict
run" (the check's own finding classes and run, as in slice 3); `system` as
the registry key.

**Tests added.**
- `test_the_frame_rules_module_reads_no_file` (no call in the module opens, stats or lists a file); breakage: `; open(__file__).close()` appended to the crossing-system rule's first line — red, naming line 93.
- `test_the_crossing_tiers_schema_judges_no_system_value` (the crossing tier's required and closed-value tables hold no System); breakage: `"System": {"operation", "delivery"}` added to the crossing tier's closed-value table — red.

**Case amended.** TC-212 `method` (one amendment with LLR-211's): the
module's no-file-read and the schema tables' silence stated.

### LLR-214 (SR-188; TC-214) — amended: detail; TC-214 amended: method

Tests: `test_assumption_rules` (smoke, tagged whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The need-frame gap advisory" | kept verbatim | — |
| need_frame_gap_advisories(needs, stks, srs, bifs, das) | kept, now "The need-frame gap advisory, over the needs, the stakeholders, the requirements, the crossings and the assumptions," | the gap tests, each called with in-memory rows of the five kinds |
| reads only Accepted stakeholder rows | kept verbatim (see the reading below) | `test_a_drafted_stakeholder_is_not_read` |
| A need is in scope when the party of one of its accepted stakeholders is itself the entity of an operation crossing | kept verbatim | `test_a_need_met_in_operation_with_no_operation_crossing_is_reported` |
| a party that only mediates for such an entity does not bring the need into scope | kept verbatim | `test_a_need_reached_only_through_a_mediator_is_out_of_scope` |
| It is reported when none of the requirements naming it in SN-Refs references an operation crossing and none of the assumptions those requirements cite in DA-Refs lands on one | kept verbatim | `test_a_need_met_in_operation_with_no_operation_crossing_is_reported`, `test_a_requirement_on_an_operation_crossing_clears_the_gap`, `test_an_assumption_landing_on_an_operation_crossing_clears_the_gap` |
| The module is a pure sibling of coherence.py: it joins rows, reads no file | kept, now "Its module is a pure sibling of the checker's cross-row rules" | **new** `test_the_need_frame_gap_rules_module_reads_no_file` |
| and is composed by trace.analyze into the warn pipe | kept, now "composed by the traceability check's analysis into the warn pipe" | `test_both_reach_reports_ride_the_warn_pipe_alone` (now stated in the case) |
| Vacuous when the frame, the stakeholder list or every system value is absent | kept verbatim | `test_each_vacuous_input_produces_nothing` |

**Row rule 3.** Within SR-188 clause for clause (only accepted stakeholders;
reported without failing; either condition clears; vacuous states); the
module boundary is this row's design.

**Considered and kept.** SN-Refs, DA-Refs (cell names); "warn pipe".

**Test added.** `test_the_need_frame_gap_rules_module_reads_no_file`;
breakage: `; open(__file__).close()` appended to the advisory's line
binding the operation crossings — red.

**Case amended.** TC-214 `method`: "need_frame_gap_advisories called on"
now "The need-frame gap advisory called on" (inherited code name); the
module's no-file-read stated; and the pipe test the module already ran
under TC-214 (the advisory rides the warn pipe and no other list, through
the check's analysis on an empty registry) stated, which it was not.

**For the coordinator (reading).** "reads only Accepted stakeholder rows":
the advisory reads a stakeholder whose status is Accepted or Founded
(`assumption_rules.py:716-725`, Founded being the step above Accepted on the
one ladder). Kept verbatim, read as "accepted, or above": SR-188 says "only
accepted stakeholders are read", and the row's obligation (a draft
stakeholder is never read) holds. If "Accepted" is read as the one status,
the clause is partly false and the row is a hold.

### LLR-215 (SR-189; TC-215, TC-441) — amended: detail; TC-215 amended: method

Tests: `test_stakeholders` (slow, tagged whole); `test_dogfood_sync` (one test newly tagged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The stakeholder tier and the need's stakeholder references: schema, carrier, template and id space" | kept verbatim | — |
| spine_carrier.OFFSPINE_TABLE gains "STK-ID": "stakeholder" | kept, now "The carrier reads the stakeholder tier from the needs file's stakeholder table under its own STK-ID column" | **new** `test_the_stakeholder_tier_rides_its_own_table_and_columns` |
| and kitlib/spine.OFFSPINE_KEYS["STK-ID"] = (name, description, party, status) | kept, now "with the schema keys name, description, party and status" | `test_the_dogfood_key_comparison_covers_the_stakeholder_table` (schema equals the four) |
| the need tier's SPINE_TIER_KEYS["SN-ID"] gains stakeholder_refs | kept, now "the need tier gains stakeholder_refs" | same dogfood test (the need tier's schema and template carry the key) |
| mapped to Stakeholder-Refs and listed in migrate_carrier.REF_COLS | kept, now "listed among the carrier migration's reference-list columns" | **new** `test_the_stakeholder_tier_rides_its_own_table_and_columns` |
| with party mapped to Party | kept verbatim | same **new** test (both ways) |
| The template ships an STK-000 row and an SN-000 row citing it | kept verbatim | `test_the_shipped_template_cites_its_example_stakeholder` |
| The STK space joins trace.WATERMARK_SPACES and _offspine_ids | kept, now "joins the id spaces the watermark rules read and the off-spine rows whose ids they count" | `test_a_stakeholder_id_above_the_watermark_is_refused_as_unallocated` (needs both); **new** `test_the_stakeholder_space_is_watermarked_live_and_in_the_template` (the space) |
| with lines in the live watermark and its template | kept verbatim | same **new** test |
| and the dogfood registry list gains the stakeholder table on the needs path | kept verbatim | `test_the_dogfood_key_comparison_covers_the_stakeholder_table` |
| with its floor | kept verbatim | **newly tagged** `tests/test_dogfood_sync.py::test_the_live_registries_carry_more_than_the_template_example` (`Implements: TC-215, TC-217`) |
| sn_all_ids scrapes need ids from the need tables only, so a need id quoted in a stakeholder's prose never joins the need universe | kept, now "The one need-universe reader takes need ids from the need tables only, so ..." | `test_a_need_id_quoted_in_a_stakeholder_description_is_not_a_need`; TC-441's three nodes |

**Row rule 3.** Within SR-189: the tier, its references and its id space
are what the parent's resolution reads; nothing beyond it. TC-215 against
LLR-215 and LLR-216: the sentences added are LLR-215's clauses; LLR-216 is
held unchanged and the amendment states nothing about it. TC-441 is not
amended: it needs no change for this row. Its method still names code
(the docs and flow checkers, the carrier's need loader, the need-universe
reader by their code names); the standing list does not report it, so it is
noted for the builder, not touched.

**Considered and kept.** stakeholder_refs, party, Party, Stakeholder-Refs,
STK-ID, STK-000, SN-000 (registry keys, columns and example ids);
"registry" (the word, not the stem).

**Tests added.**
- `test_the_stakeholder_tier_rides_its_own_table_and_columns`; breakages: the stakeholder table name `"stakeholder"` to `"stakeholders"`; `"stakeholder_refs": "Stakeholder-Refs"` to `"StakeholderRefs"`; `Stakeholder-Refs` taken out of the reference-list columns; `"party": "Party"` to `"Parties"` — each red.
- `test_the_stakeholder_space_is_watermarked_live_and_in_the_template`; breakages: `"STK"` taken out of the watermark spaces; the live watermark's `STK = 4` line removed; the template's `STK = 0` line removed — each red.
- Newly tagged floor test; breakage: the live stakeholder rows STK-02 to STK-04 removed (a block, the floor being a count) — red, `assert 1 > 1`.

**Case amended.** TC-215 `method`: the own-table read, the reference-list
column and the two-way party map, the watermark space and its two lines,
and the floor check (stated as the test asserts it: every live registry
above its template example, the stakeholder table among them).

### LLR-217 (SR-190; TC-216) — amended: detail; TC-216 amended: method

Tests: `test_trace_rules` (slow, tagged whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The need's source pointer: cell, resolution and its place outside the provenance rule" | kept verbatim | — |
| The need tier gains `source`, a list of repository-relative targets written path#anchor and mapped to Source | kept (backticks dropped) | **new** `test_the_source_cell_is_the_need_tiers_source_column`; `test_a_target_escaping_the_repository_fails_naming_the_need_and_entry`, `test_a_source_with_no_anchor_fails_naming_the_need_and_entry` (repository-relative, path#anchor) |
| trace.main reads each named document's anchors once, through the kit's one markdown anchor reader | kept, now "The traceability check reads ..." | **new** `test_each_source_document_is_read_once_through_the_one_anchor_reader` |
| and passes them to frame_rules.need_source_findings, which fails --strict naming the need and the entry when the file does not exist or the anchor is not among its anchors | kept, now "to the need-source rule, which fails the strict run ..." | `test_a_source_naming_a_missing_file_fails_naming_the_need_and_entry`, `test_a_source_naming_a_missing_anchor_fails_naming_the_need_and_entry`, `test_an_anchor_into_a_non_markdown_file_fails_naming_the_need_and_entry`, `test_a_resolving_source_passes` |
| entries split on ';' only, because a target never holds one | kept verbatim | **new** `test_a_source_cell_splits_on_semicolons_only` |
| The cell is left out of trace_text's scanned need cells (PROVENANCE_ADVISORY_COLS keeps need, why and acceptance only) | kept, now "left out of the provenance advisory's scanned need cells, which keep need, why and acceptance only" | `test_the_source_cell_is_a_pointer_outside_the_provenance_rule`, `test_a_citation_in_each_prose_cell_of_a_need_is_still_reported` |
| and named in the pointer-column comment beside TestRefs and Evidence | kept, now "named in the checker's own pointer-column note beside TestRefs and Evidence" | **new** `test_the_written_provenance_rule_lists_the_source_cell_as_a_pointer` |
| the kit's written provenance rule lists it among the pointer columns too | kept verbatim | same **new** test |
| The need-form check keeps scanning the need cell alone | kept verbatim | `test_a_path_in_the_need_cell_is_still_reported_by_the_need_form_check`; **new** `test_the_need_form_check_reads_the_need_cell_alone` |

**Row rule 3.** Within SR-190: an unresolving file or anchor fails naming the
need and the pointer, a resolving one passes, no pointer is valid, the
pointer cell is outside the provenance rule while the need's other cells
stay under it and under the need-form rule. The read-once and split
clauses are this row's design, below the parent.

**Considered and kept.** source, Source, TestRefs, Evidence (registry keys and
columns as vocabulary); "provenance" (the word, not the stem); path#anchor
(the cell's written form).

**Tests added.**
- `test_the_source_cell_is_the_need_tiers_source_column`; breakage: `"source": "Source"` to `"Sources"` — red.
- `test_each_source_document_is_read_once_through_the_one_anchor_reader` (two needs into one document at two anchors: one read each, through the kit's anchor reader, counted); breakages: the loop over each distinct document replaced by one over every entry — red, `['a.md', 'a.md', 'b.md']`; the anchor reader's call replaced by a fixed set — red, no read.
- `test_a_source_cell_splits_on_semicolons_only` (a target holding a space and a comma is one entry); breakage: the frame rules' entry split bound to the general id split (`;`, `,` or space) — red.
- `test_the_written_provenance_rule_lists_the_source_cell_as_a_pointer`; breakages: "a need's `source`" removed from the process doc's pointer columns — red; removed from the checker's pointer-column note — red.
- `test_the_need_form_check_reads_the_need_cell_alone` (a path in why, acceptance or source raises nothing; one in need does); breakage: the scanned cell widened to need and why — red.

**Case amended.** TC-216 `method`: the source column, the read-once
anchor read, the `;`-only split, the two pointer listings and the need-form
check's one cell stated; and the three failure arms the module already ran
(an entry with no anchor, an anchor into a non-markdown file, a target
climbing out of the repository) stated, which it did not.

**For the coordinator (reading).** "named in the checker's own pointer-column
note beside TestRefs and Evidence" is an obligation on a code comment
(`trace_text.py:583-586`). It is true, kept, and now driven by a text check
of the note; cutting it would be a removal, not mine. Flagged as a candidate
for a ruling, not changed.

### LLR-218 (SR-191, SR-192; TC-217) — amended: detail; TC-217 amended: method

Tests: `test_assumptions_registry` (slow, tagged whole); `test_dogfood_sync` (one test newly tagged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The assumptions registry: tiers, schema, carrier, template and scaffold" | kept verbatim | — |
| A new registry at docs/requirements/assumptions.toml with two tiers keyed by their own id columns | kept verbatim | the scaffold tests (rows planted at that path under their own tables, e.g. `test_each_defect_fails_the_strict_run_naming_the_row_and_the_cell`); **new** `test_the_two_tiers_ride_their_own_tables_keys_and_list_columns` |
| OFFSPINE_TABLE["DA-ID"] = "assumption" with keys effect_at (a list of crossing ids), assumption, holds_when, obstacle, falsifier, accepted_risk, realized_by, obstacle_hats, status and standing | kept, now "the assumption table, for DA ids, with keys ..." | **new** `test_the_two_tiers_ride_their_own_tables_keys_and_list_columns` |
| OFFSPINE_TABLE["SUR-ID"] = "surrogate" with name, emulates (a list of entity ids), description and status | kept, now "the surrogate table, for SUR ids, with ..." | same **new** test |
| List keys join migrate_carrier.REF_COLS | kept, now "join the carrier migration's reference-list columns" | same **new** test (effect_at, obstacle_hats, emulates) |
| The template carries a DA-000 row landing on B-000 and a SUR-000 row emulating EXT-000, every key present | kept verbatim | **new** `test_the_template_ships_every_key_on_its_example_rows` |
| so the dogfood rule sees each one shipped | kept verbatim | same **new** test (every schema key on the example rows) |
| bootstrap.MAPPING scaffolds it for every profile that scaffolds the frame | kept, now "the scaffolder's shipped-file inventory scaffolds it for every profile that scaffolds the frame" | **new** `test_every_scaffold_receives_the_registry_and_its_layout_names_it` (an unconditional entry, as the frame's); `test_a_fresh_scaffold_receives_the_blank_form_and_passes_strict` |
| and its docstring list names it | kept, now "the scaffold layout its help prints names it" | same **new** test (the help output) |
| The dogfood registry list gains both tiers on the one path with their floors | kept verbatim | **newly tagged** `tests/test_dogfood_sync.py::test_the_live_registries_carry_more_than_the_template_example` (every listed tier has a floor; each tier read from the one path) |

**Row rule 3.** Within SR-191 and SR-192: the registry and its two tiers are
what the parents' rows are held in; the scaffold and the dogfood checks keep
it shipped. TC-217 against LLR-218, LLR-219 (untouched) and IF-190: the
sentences added state LLR-218's clauses only; nothing in them reaches
LLR-219's findings or IF-190's seam.

**Considered and kept.** docs/requirements/assumptions.toml (a boundary
file); effect_at, holds_when, accepted_risk, realized_by, obstacle_hats and
the other keys (registry keys, as vocabulary); DA-000, SUR-000, B-000,
EXT-000 (example ids); "registry" (the word).

**Tests added.**
- `test_the_two_tiers_ride_their_own_tables_keys_and_list_columns`; breakages: the surrogate table name to `"surrogates"`; Emulates taken out of the reference-list columns — each red.
- `test_the_template_ships_every_key_on_its_example_rows`; breakages: the example surrogate emulating EXT-001; the example assumption's `standing` line removed — each red.
- `test_every_scaffold_receives_the_registry_and_its_layout_names_it`; breakages: the inventory entry's source misspelt; the layout line removed from the scaffolder's printed layout — each red.
- Newly tagged floor test; breakages: the live surrogates SUR-002 to SUR-004 removed; the live assumptions DA-002 to DA-028 removed (blocks: the floor is a count) — each red, `assert 1 > 1`.

**Case amended.** TC-217 `method`: the two tables, keys and list columns,
the example rows' every key and landings, the inventory and the printed
layout, the dogfood list and its floor check (stated as the test asserts it,
every live registry above its example).

### LLR-221 (SR-192; TC-219) — amended: detail; TC-219 amended: method

Tests: `test_assumption_rules` (smoke, tagged whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Surrogate findings: required cells, emulated parties, fidelity naming, an unnamed surrogate" | kept verbatim | — |
| surrogate_findings(surs, das, exts, bifs) returns (failures, advisories) | kept, now "The surrogate rule, over the surrogates, the assumptions, the entities and the crossings, returns failures and advisories" | every TC-219 test (each reads the pair) |
| A surrogate missing any SUR_REQUIRED cell (name, emulates, description, status) | kept, now "missing any of its required cells (name, emulates, description, status)" | `test_a_surrogate_missing_a_required_cell_fails_naming_it`, `test_the_surrogate_required_cells_are_the_stated_four` |
| with an empty emulates list | kept verbatim | `test_an_empty_emulates_list_fails_naming_the_surrogate` |
| with a status outside the closed vocabulary | kept verbatim | `test_a_surrogate_status_outside_the_vocabulary_fails_the_integrity_floor` |
| or with an emulates entry naming an undeclared entity is a failure | kept verbatim | `test_an_undeclared_or_non_entity_party_fails_naming_the_surrogate` |
| so is an assumption whose realized_by names an undeclared surrogate | kept verbatim | `test_a_fidelity_assumption_naming_an_undeclared_surrogate_fails_naming_it` |
| and a fidelity assumption none of whose effect_at crossings belongs to an entity its surrogate emulates | kept verbatim | `test_a_fidelity_assumption_landing_off_its_surrogates_parties_fails`, `test_a_fidelity_assumption_landing_on_an_emulated_partys_crossing_passes`; **new** `test_a_fidelity_assumption_with_one_emulated_landing_among_several_passes` ("none of", not "any off") |
| A surrogate no assumption names in realized_by is an advisory | kept verbatim | `test_a_surrogate_no_assumption_names_is_one_advisory` |
| Component and interface ids are not accepted in emulates, because only entity ids resolve there | kept verbatim | `test_an_undeclared_or_non_entity_party_fails_naming_the_surrogate` (CMP-001, IF-001) |

**Row rule 3.** Within SR-192: parties resolve to declared entities, a
fidelity assumption lands on an emulated party's crossing, an unnamed
surrogate is reported without failing, a closed maturity. TC-219 against
SR-192 and LLR-221: the added "one naming two surrogates fails" is SR-192's
"names exactly one surrogate", already asserted by the module and stated in
the case's expected cell.

**Considered and kept.** emulates, realized_by, effect_at (registry keys);
CMP/IF ids (id spaces).

**Test added.** `test_a_fidelity_assumption_with_one_emulated_landing_among_several_passes`
(lands on B-01, emulated, and B-02, not: passes); breakage: the landing test
`parties & emulated` (any) tightened to `parties <= emulated` (every) — red.

**Case amended.** TC-219 `method`: "surrogate_findings called on" now "The
surrogate rule called on" (inherited code name); the several-landings pass
stated; and two arms the module already asserted under TC-219 stated, which
the method did not: the required cells are exactly the four, and a fidelity
assumption naming two surrogates fails naming it.

### LLR-222 (SR-193; TC-220) — amended: detail; TC-220 amended: method

Tests: `test_assumption_rules` (smoke, tagged whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The requirement's assumption citations, joint-delivery siblings and coincident waiver: schema, carrier and template" | kept verbatim | — |
| The requirement tier carries da_refs (a list, mapped to DA-Refs and listed in migrate_carrier.REF_COLS) | kept, now "listed among the carrier migration's reference-list columns" | `test_the_template_example_requirement_carries_both_new_keys` (tier keys); **new** `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells` |
| delivered_with (a list, mapped to Delivered-With and listed in REF_COLS) | kept, now "listed there too" | same two tests |
| and coincident (free text, mapped to Coincident) | kept verbatim | same **new** test (mapped, and not a list column) |
| Delivered-With is accepted content in acceptance_record.SPINE_ACCEPTED_CELLS, so changing the joint-delivery argument re-opens acceptance | kept, now "accepted content, listed among the requirement tier's accepted cells, so ..." | **new** `test_the_joint_delivery_argument_is_accepted_content_and_citations_traced` |
| DA-Refs remains traced | kept verbatim | same **new** test |
| coincident is declared once in the column map and shared with the interface tier, as the one-key-one-column rule requires | kept verbatim | **new** `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells` (one key maps to Coincident; the interface tier carries it) |
| The template's SR-000 row carries all three keys so the dogfood rule sees them shipped | kept verbatim | `test_the_template_example_requirement_carries_both_new_keys` |

**Row rule 3.** Within SR-193: "changing assumption citations re-opens no
acceptance, while declaring or changing Delivered-With or the waiver re-opens
the requirement's" is exactly the accepted/traced split stated. TC-220
against SR-193, LLR-222 and LLR-223 (untouched): the sentences added state
LLR-222's clauses; the derivation sentences keep LLR-223's wording with the
code name scrubbed.

**Considered and kept.** da_refs, delivered_with, coincident, DA-Refs,
Delivered-With, Coincident, SR-000 (registry keys, columns, example id);
"one-key-one-column rule" (the carrier's naming rule, by its name).

**Tests added.**
- `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells`; breakages: `"da_refs": "DA-Refs"` to `"DARefs"`; Delivered-With taken out of the reference-list columns; a second key `interface_waiver` mapped to Coincident; coincident taken off the interface tier's keys — each red.
- `test_the_joint_delivery_argument_is_accepted_content_and_citations_traced`; breakages: Delivered-With taken out of the requirement tier's accepted cells — red; DA-Refs taken out of its traced cells — red. (A first draft asserted only the classifier's answer: it stayed green with Delivered-With unlisted, since an unlisted column reads as accepted by default; the test now asserts the listing.)

**Case amended.** TC-220 `method`: "sr_classification_advisories and
da_citing_srs called on" now "The classification rule and the
citing-requirements derivation called on", "da_citing_srs returns" now "The
derivation returns" (inherited code names); the column map, list columns,
the waiver's one key shared with the interface tier, and the accepted/traced
split stated.

## 3. The assumption-tier rows under SR-194 to SR-198 (`f5afc55c2`)

### LLR-224 (SR-194; TC-221) — amended: detail; TC-221 amended: method

Tests: `test_assumption_rules` (tagged whole by TC-221).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: The requirement's form cell and its findings | kept verbatim | (the clauses below) |
| `kitlib/spine.py` declares `FORM_VALUES = ("interface", "assumption", "cross-cutting")` | kept, now "The shared spine vocabulary declares the closed form set (interface, assumption, cross-cutting)" | `test_the_three_forms_are_declared_once_in_the_schema_module` |
| and the requirement tier gains `form`, mapped to Form | kept, now "gains a form key, read as the Form column" | **new** `test_the_form_key_is_the_form_column_and_ships_on_the_example_requirement` |
| and shipped on SR-000 | kept verbatim | **new** `test_the_form_key_is_the_form_column_and_ships_on_the_example_requirement`; `test_the_template_example_requirement_carries_both_new_keys` |
| `assumption_rules.sr_form_findings(srs)` makes a value outside `FORM_VALUES` a failure composed into the always-on integrity class, naming the row | kept, now "The form rule makes a value outside that set a failure ..." | `test_a_form_outside_the_three_fails_the_integrity_class_naming_the_row` (the rule); **new** `test_the_checker_routes_a_bad_form_to_the_floor_and_the_rest_to_the_warn_pipe` (composed into the always-on integrity class by the checker, and only there) |
| and a requirement with no form an advisory naming it | kept verbatim | `test_a_requirement_with_no_form_is_one_advisory_naming_it`; **new** `test_the_checker_routes_a_bad_form_...` (it rides the warn pipe alone); `test_each_of_the_three_forms_passes` (the three pass) |
| Vacuous when the assumptions registry holds no real assumption row, so a repo that never adopts the tier is never asked for a form | kept verbatim | `test_with_no_assumptions_registry_no_form_is_asked_for` |

**Row rule 3.** SR-194: the three forms pass, none is reported without failing, an out-of-set value fails naming the row, no registry is vacuous; the row states exactly these plus the cell's carriage. Its re-acceptance clause ("declaring or changing the form re-opens the requirement's acceptance") is LLR-225's (Form is an accepted cell), not stated here. No excess, no contradiction. TC-221 (amended) against SR-194 and LLR-224: every sentence is a clause of one or the other (carrier mapping and SR-000 shipping are LLR-224's; the composition into the integrity class and the warn pipe is LLR-224's "composed into the always-on integrity class" and SR-194's "reported without failing").

**Considered and kept.** Scan `hand:` hit "registry" (module stem) — the English word ("the assumptions registry"), kept. "Form column", "form key" are registry vocabulary.

**Tests added.**
- `test_the_form_key_is_the_form_column_and_ships_on_the_example_requirement` — red when the template's SR-000 `form` line is commented out (`assert None in ('interface', 'assumption', 'cross-cutting')`, 1 failed).
- `test_the_checker_routes_a_bad_form_to_the_floor_and_the_rest_to_the_warn_pipe` — red when the checker composes the always-on integrity class from the observation failures alone, dropping the tier's integrity list (`assert 0 == 1`, 1 failed). It plants a bad form with a real assumption cited, so the form rule is the only source of the line.

**Case amended.** TC-221 method: `sr_form_findings` → "The form rule" (rule 1); two sentences added stating what the two new tests assert (slice 3 lesson (a)): the carrier reads the form key as the Form column and writes it back, the template's example requirement carries one of the three forms; composed by the traceability check, an out-of-set form is one failure in the always-on integrity class alone and a missing form one warn-only advisory line. `expected` unchanged.

### LLR-225 (SR-189, SR-190, SR-193, SR-194, SR-197, SR-198, SR-211, SR-214; TC-222) — amended: detail; TC-222 amended: method

Tests: `test_cell_classes` (tagged whole by TC-222); one test of `test_trajectory_staged` **newly tagged** TC-222.

| Accepted clause | Now | Driving test |
|---|---|---|
| title: Each new cell's class: traced or accepted content | kept verbatim | (the clauses below) |
| `SPINE_TRACED_CELLS` gains the pointers: DA-Refs on requirements, Assumption-Refs on test cases, and Stakeholder-Refs and Source on needs | kept, now "The spine's declared traced cells gain the pointers: ..." | `test_each_new_cell_is_classed_traced_or_accepted` (traced, by the declared classes); the git-driven amendment-classifier tests (no drift on change) |
| `SPINE_ACCEPTED_CELLS` gains the statements: Coincident and Form on requirements, and Inputs, MaxAge, Sampling, SampleSize and AcceptanceRule on test cases | kept, now "The spine's declared accepted cells gain the statements: ..." | `test_each_new_cell_is_classed_traced_or_accepted`; **newly tagged** `test_trajectory_staged.py::test_spine_cell_split_classifies_every_shipped_column` (each must be declared explicitly, not ride the residual) |
| A new `OFFSPINE_TRACED_CELLS` gives off-spine registries the split they lack today, where every cell counts as accepted: BridgedBy on interfaces and ObstacleHats on assumptions are traced | kept, now "A new declared traced half for off-spine registries gives them the split ..." | `test_off_spine_registries_have_a_traced_half_now`; `test_each_new_cell_is_classed_traced_or_accepted` |
| Every other new off-spine cell stays accepted content — an interface's Coincident, a stakeholder's name, description and party, a crossing's System, an entity's Mediates — | kept verbatim | `test_each_new_cell_is_classed_traced_or_accepted`; the git-driven amendment-classifier tests (drift owed a re-acceptance) |
| — and every other assumption and surrogate cell — | kept verbatim | **new** `test_every_other_assumption_and_surrogate_cell_is_accepted_content` |
| because each states something the row asserts rather than pointing at another row | kept verbatim (the reason; not a separate obligation) | — |
| The registry machinery reference's traced-versus-accepted table mirrors these classes | kept verbatim | **new** `test_the_reference_split_table_lists_each_new_cell_in_its_class` |
| and the staged-trajectory test that requires every live and template column to be classified covers them | kept, the test named as an obligation: "every column of the live and template spine registries, other than the id and Status, is classified in one half or the other" | **newly tagged** `test_trajectory_staged.py::test_spine_cell_split_classifies_every_shipped_column` |

**Row rule 3.** Each parent SR's cell-class clause: SR-189 (stakeholder references re-open nothing; a stakeholder's name, description, party re-open its own), SR-190 (Source re-opens nothing), SR-193 (DA-Refs re-open nothing; Delivered-With and the waiver re-open), SR-194 (Form re-opens), SR-197 (Assumption-Refs re-open nothing), SR-198 (the declaration cells re-open), SR-211 (BridgedBy re-opens nothing; the waiver re-opens), SR-214 (ObstacleHats re-opens nothing). The row's classes match each; "every other assumption and surrogate cell" is accepted, which no parent contradicts (SR-214 names only ObstacleHats as non-re-opening). The new final clause is the obligation the named test already enforced, not a wider one. TC-222 (amended) against the eight SRs and LLR-225: the added sentences state only LLR-225's clauses (the class of the other assumption and surrogate cells, the whole-column classification, the reference's mirror).

**Considered and kept.** Scan `hand:` hits: inner capitals MaxAge, SampleSize, AcceptanceRule, BridgedBy, ObstacleHats — registry cell names used as vocabulary; "registry" — the English word. "lack today, where every cell counts as accepted" kept: it is the observable residual (an off-spine cell not declared traced is accepted), not history.

**Tests added.**
- `test_every_other_assumption_and_surrogate_cell_is_accepted_content` (slow module) — red when the assumptions' declared traced half gains Falsifier (1 failed).
- `test_the_reference_split_table_lists_each_new_cell_in_its_class` (slow module) — red when the reference's SR row drops `Form` (1 failed), and red again when the residual paragraph drops `Mediates` (1 failed).
- **Newly tagged** `test_spine_cell_split_classifies_every_shipped_column` (`test_trajectory_staged`, slow) — red when the spine's declared accepted cells drop `Form` (1 failed: the column rides the residual unclassified).

**Case amended.** TC-222 method: three sentences added stating what the three tests assert (slice 3 lesson (a)): every assumption and surrogate cell other than ObstacleHats is accepted content; every column of the live and template spine registries, other than the id and Status, is classified in one half or the other; the reference's table lists each cell in its class and the paragraph under it names the off-spine statements read as accepted. The rest kept verbatim (no code names). `expected` unchanged. After tagging, `trace.py --regen-evidence` in my tree gives TC-222's evidence `tests/test_cell_classes.py; tests/test_trajectory_staged.py::test_spine_cell_split_classifies_every_shipped_column`.

### LLR-226 (SR-195; TC-223) — amended: detail; TC-223 amended: method (one amendment, shared with LLR-227)

Tests: `test_assumption_rules` (tagged whole by TC-223).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: The mediates cell on frame entities | kept verbatim | (the clauses below) |
| The entity tier gains an optional `mediates`, | kept, now "an optional mediates key" | `test_an_empty_mediation_is_no_mediation`; `test_the_example_entitys_mediation_is_inert` |
| one entity id, | kept verbatim | **new** `test_a_mediation_holds_one_entity_id` |
| mapped to Mediates and shipped on EXT-000 | kept, now "read as the Mediates column and shipped on EXT-000" | `test_the_entity_tier_ships_its_mediates_cell` |
| `frame_rules.mediation_findings(exts)` fails, in the frame class, when it names an undeclared entity or the entity itself | kept, now "The mediation rule fails, ..." | `test_a_mediation_naming_an_undeclared_entity_fails_naming_both`; `test_a_mediation_naming_the_entity_itself_fails_naming_it`; `test_a_mediation_naming_a_declared_other_entity_passes`; `test_a_bad_mediation_joins_the_frame_class` |
| The cell grants no authority and moves no sign-off: its one reader is the reach check | kept verbatim | **new** `test_a_mediation_is_read_by_its_own_rule_and_the_reach_check_alone` |
| It is accepted content of the entity row, like the frame's other cells | kept verbatim | **new** `test_a_mediation_is_accepted_content_of_the_entity_row`; TC-222's classifier tests also drive it under LLR-225 |

**Row rule 3.** SR-195: "a party that mediates for it" reaches its need; "a recorded mediation naming an undeclared entity fails the check naming the party". The row states the cell, its one-id shape, the failure (undeclared or itself — the self-case is a narrowing SR-195 does not contradict) and that the reach check is its reader. No excess, no contradiction. TC-223 (amended): see below.

**Considered and kept.** Scan `hand:` hit "authority" (module stem) — the English word, kept. "its one reader is the reach check": the test reads it as "outside the schema's key declaration, the carrier's two name maps and the rule judging the cell, only the reach check's party map names the column" — the mediation rule validates the cell but gives it no meaning, so the clause is true as written; kept verbatim, and the case says so ("beyond the rule judging it and the spine vocabulary and carrier that declare it").

**Tests added.**
- `test_a_mediation_holds_one_entity_id` — red when the carrier's list columns gain Mediates (1 failed).
- `test_a_mediation_is_accepted_content_of_the_entity_row` — red when the off-spine declared traced half gains the frame registry with Mediates (1 failed).
- `test_a_mediation_is_read_by_its_own_rule_and_the_reach_check_alone` — red when the agreed-party helper of the reach check also reads Mediates (a new reader appears; 1 failed).

**Case amended.** TC-223 method: `mediation_findings, reaching_parties and assumption_reach_advisories` → "The mediation rule, the reach check's party map and the reach advisories"; "A mediates" → "A Mediates" (rule 1). Added (lesson (a)): the cell holds one entity id, carried as text, so two ids name no entity and fail naming the entity; it is accepted content of the entity row; beyond the rule judging it and the vocabulary and carrier declaring it, its one reader is the reach check's party map. LLR-227's addition to the same cell is recorded under LLR-227. Rule 3 for the case: against SR-195, LLR-226, LLR-227 — every added sentence restates one of LLR-226's or LLR-227's clauses; the failure "naming the entity" is SR-195's "naming the party" (the entity row is the party). `expected` unchanged.

### LLR-227 (SR-195; TC-223) — amended: detail; TC-223 amended: method (one amendment, shared with LLR-226)

Tests: `test_assumption_rules` (tagged whole by TC-223).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: The reach check, need by need | kept verbatim | (the clauses below) |
| `reaching_parties(needs, stks, exts)` returns, per need, the parties of its Accepted stakeholders plus every entity whose `mediates` names one of them | kept, now "The reach check's party map returns, ... whose Mediates names one of them" | `test_reaching_parties_holds_each_needs_parties_and_their_mediators`; `test_landing_on_the_served_needs_stakeholders_party_passes`; `test_landing_on_a_party_that_mediates_for_it_passes`; `test_a_drafted_stakeholders_party_is_not_read` |
| For each assumption cited by at least one requirement, `assumption_reach_advisories` derives its served needs through `da_citing_srs` and SN-Refs and evaluates every (served need, landing crossing) pair | kept, now "the reach advisories derive its served needs through the requirements citing it and their SN-Refs and evaluate every ... pair" | `test_a_served_need_no_landing_reaches_is_reported_naming_it` (two served needs, one reached) |
| a served need that no landing crossing reaches is reported naming the assumption and the need | kept verbatim | `test_a_served_need_no_landing_reaches_is_reported_naming_it` |
| and a landing crossing that reaches none of the served needs is reported naming the assumption and the crossing | kept verbatim | `test_a_landing_crossing_reaching_no_served_need_is_reported_naming_it` |
| A fidelity assumption, one with `realized_by`, is judged against its surrogate's `emulates` list instead of the needs' parties | kept, now "one with a RealizedBy surrogate, ... its surrogate's Emulates list" | `test_a_fidelity_assumption_on_an_emulated_partys_crossing_passes`; `test_a_fidelity_assumption_landing_elsewhere_is_reported` |
| A served need with no party-bearing accepted stakeholder is reported as unreachable | kept verbatim | `test_a_served_need_with_no_party_bearing_stakeholder_is_unreachable` |
| Uncited assumptions are skipped | kept verbatim | `test_an_uncited_assumption_is_not_judged` |
| `held_until_agreed(lines, stks, what)` passes the reach-caused lines through unchanged once a stakeholder is agreed (Accepted or Founded, with a Party) | kept, now "The held-lines rule passes ..." | `test_with_no_agreed_stakeholder_the_reach_lines_fold_into_one_count` (Accepted with a party); **new** `test_the_reach_lines_wait_for_a_stakeholder_agreed_with_a_party` (Founded with a party; Accepted without one) |
| while none is, it returns one line in their place giving the count and asking for the stakeholders to be accepted | kept verbatim | `test_with_no_agreed_stakeholder_the_reach_lines_fold_into_one_count`; **new** `test_the_reach_lines_wait_for_a_stakeholder_agreed_with_a_party` |
| `assumption_reach_advisories` returns its lines through it | kept, now "The reach advisories return their lines through it" | `test_with_no_agreed_stakeholder_the_reach_lines_fold_into_one_count` (driven through the advisories) |

**Row rule 3.** SR-195: served needs derived from the citing requirements; direct and mediated landings pass; unreached need and unreaching crossing each reported; fidelity against emulated parties; unreachable reported; uncited not judged; lines folded into one count while no stakeholder is agreed "(accepted, or founded, with a party)". The row states each and nothing beyond. No contradiction.

**Considered and kept.** Scan `hand:` hit RealizedBy (inner capital) — a registry cell name used as vocabulary (the assumption's surrogate pointer), kept. **Reading for the coordinator (not held):** the first sentence says "the parties of its Accepted stakeholders", while the code's party map reads stakeholders that are Accepted or Founded with a party (Founded sits above Accepted on the maturity ladder, and the row's own later sentence and SR-195 define agreed as "Accepted or Founded"). Read as "Accepted (or further)", the clause holds; kept verbatim, as LLR-214's is (section 2). If the coordinator reads "Accepted" strictly, it is a stale clause to rule on, not one I cut.

**Tests added.**
- `test_the_reach_lines_wait_for_a_stakeholder_agreed_with_a_party` — red when the held-lines rule releases on any Accepted stakeholder, party or not (1 failed: the partyless Accepted stakeholder lets the lines through).

**Case amended.** TC-223 method (shared with LLR-226; see there for the rule-1 scrub and LLR-226's additions). LLR-227's addition (lesson (a)): "a Founded stakeholder with a party releases them too, while an Accepted stakeholder with no party leaves them folded into the one line." Rule 3: SR-195's "(accepted, or founded, with a party)" and this row's own clause.

### LLR-228 (SR-196; TC-224) — amended: detail; TC-224 amended: method

Tests: `test_assumption_rules` (tagged whole by TC-224).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: Uncited-assumption and missing-falsifier advisories | kept verbatim | (the clauses below) |
| `uncited_assumption_advisories(das, srs)` names each assumption absent from `da_citing_srs` | kept, now "The uncited-assumption advisory names each assumption that no requirement cites" | `test_an_assumption_no_requirement_cites_is_reported_once` |
| `no_falsifier_advisories(das)` names each assumption whose falsifier is empty | kept, now "the missing-falsifier advisory names ..." | `test_an_assumption_with_no_falsifier_is_reported_once`; `test_a_cited_assumption_with_a_falsifier_produces_nothing` |
| Both read Drafted and Accepted rows alike | kept verbatim | the three tests above, each parametrized over Drafted and Accepted |
| and return advisories only, composed into the warn pipe | kept verbatim | **new** `test_the_checker_routes_a_bad_form_to_the_floor_and_the_rest_to_the_warn_pipe` (each is one line in the checker's warn-only advisories and in no failure list) |

**Row rule 3.** SR-196: uncited reported naming it; no falsifier reported naming it; Drafted as Accepted; neither fails the check. The row states exactly these. No excess.

**Considered and kept.** No `hand:` hit.

**Tests added.**
- The checker-routing test (shared with LLR-224, written there) — red for this row when the checker composes the warn-only advisories without the tier's advisory list (`assert 0 == 1`, 1 failed: the tier's advisory lines are missing from the warn-only list).

**Case amended.** TC-224 method: the two function names → "The uncited-assumption and missing-falsifier advisories" (rule 1); one sentence added stating what the routing test asserts for this row (lesson (a)): "Composed by the traceability check, each report is one warn-only advisory line and sits in no failure list." Rule 3 against SR-196 and LLR-228: the sentence is LLR-228's "composed into the warn pipe" and SR-196's "neither report fails the check". `expected` unchanged.

### LLR-229 (SR-197; TC-225) — amended: detail; TC-225 amended: method

Tests: `test_trace_coherence` (tagged whole by TC-225).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: The test case's assumption references and the conditional Verifies | kept verbatim | (the clauses below) |
| The test-case tier gains `assumption_refs`, a list mapped to Assumption-Refs, listed in `REF_COLS` and shipped on TC-000 | kept, now "gains an assumption-references key, a list read as the Assumption-Refs column, carried as a list of references and shipped on TC-000" | `test_the_template_example_case_carries_the_assumption_reference` (the column, the list carriage, TC-000) |
| Verifies leaves `REQUIRED_FIELDS` and becomes conditionally required through `_tc_verifies_required`, | kept, now "Verifies is no longer unconditionally required and becomes conditionally required," | `test_the_schema_rule_requires_verifies_only_without_assumption_refs` |
| beside the existing rule that an automated case names its evidence | kept verbatim | **new** `test_the_verifies_rule_is_a_conditional_rule_beside_the_evidence_rule` |
| it is required unless Assumption-Refs is non-empty | kept verbatim | `test_the_schema_rule_requires_verifies_only_without_assumption_refs` |
| `coherence.tc_citation_findings` takes the declared assumption ids and reports a case as verifying nothing only when both cells are empty | kept, now "The citation rule takes ..." | `test_a_case_naming_only_assumptions_is_valid_and_not_an_orphan` |
| an Assumption-Refs entry naming an undeclared assumption is a failure there | kept verbatim | `test_a_case_naming_an_undeclared_assumption_fails_naming_the_case` |

**Row rule 3.** SR-197: an assumption-only case is valid and not an orphan; a case naming nothing is an orphan; an undeclared assumption fails naming the case. The schema-rule and evidence-rule clauses are the mechanism of "valid"; nothing contradicts the SR. TC-225 (amended) against SR-197 and LLR-229: the added sentence is LLR-229's "beside the existing rule that an automated case names its evidence".

**Considered and kept.** No `hand:` hit.

**Tests added.**
- `test_the_verifies_rule_is_a_conditional_rule_beside_the_evidence_rule` — red when the schema check's evidence rule never fires (its automated marker compared against a value no case carries): the automated case citing no evidence then draws only the Verifies finding (`assert (1 == 2)`, 1 failed).

**Case amended.** TC-225 method: one sentence added (lesson (a)): "Beside that refusal, an automated case citing no evidence is refused by the evidence rule whether or not it names an assumption." The rest kept verbatim (no code names). `expected` unchanged.

### LLR-230 (SR-197; TC-226) — amended: detail; TC-226 amended: method

Tests: `test_derive_stage` (tagged whole by TC-226; a SLOW module).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: Assumption-only test cases join the phases of the requirements citing their assumptions | kept verbatim | (the clauses below) |
| `_phase_groups(srs, llrs, tcs, da_srs=None)` takes the `da_citing_srs` map | kept, now "The stage derivation's per-phase grouping takes the map from each assumption to the requirements citing it" | `test_an_assumption_only_case_joins_each_phase_citing_its_assumption` |
| a test case with Assumption-Refs joins each phase label of every requirement citing any assumption it names, so one case can sit in several phases | kept verbatim | `test_an_assumption_only_case_joins_each_phase_citing_its_assumption` (phases 5 and 6; an uncited assumption joins none) |
| as a case citing several requirements already can | kept verbatim | **new** `test_a_case_citing_requirements_of_two_phases_sits_in_both` |
| `_ATTRIBUTED_ROWS` adds Assumption-Refs to the test case's attributed cells, so a change to it is attributed to a phase like a change to Verifies | kept, now "Assumption-Refs joins the test case's phase-attributed cells, so ..." | `test_a_moved_assumption_reference_is_attributed_to_the_case_s_phases` |

**Row rule 3.** SR-197: "an assumption-only test case belongs to each phase of the requirements citing its assumptions". The row states that and its attribution; nothing beyond, nothing contrary. TC-226 (amended) against SR-197, LLR-230 and IF-201 (the citing requirements derived in one place, read by the stage derivation): the added clause is LLR-230's own; IF-201 is not contradicted.

**Considered and kept.** No `hand:` hit.

**Tests added.**
- `test_a_case_citing_requirements_of_two_phases_sits_in_both` (slow module) — red when the grouping places each case in its first phase label only (1 failed).

**Case amended.** TC-226 method: `_phase_groups` → "The stage derivation's per-phase grouping" (rule 1); added (lesson (a)): "as a case whose Verifies names one requirement of each phase does." `expected` unchanged.

### LLR-231 (SR-197; TC-227) — amended: detail

Tests: `test_evidence_partition` (tagged whole by TC-227).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: Assumption evidence counted apart in the forest, the census and the report | kept verbatim | (the clauses below) |
| `assumption_evidence_rows(tcs)` partitions test cases into requirement evidence and assumption evidence; a case citing both is counted once in each | kept, now "The evidence partition splits test cases ..." | `test_the_partition_counts_a_case_citing_both_once_in_each` |
| `build_forest` renders assumption-only cases under an 'assumption evidence' group instead of the verifying-nothing bucket | kept, now "The traceability outline renders ..." | `test_the_forest_lists_an_assumption_only_case_under_its_own_group` |
| `census.evidence_gap_census` counts them apart | kept, now "the evidence-gap census counts them apart" | `test_the_census_counts_assumption_evidence_apart`; `test_the_census_names_no_assumption_case_whose_argument_is_not_claimed` |
| the report's metric block gains an assumption-evidence count beside the requirement-evidence count | kept verbatim | `test_the_report_counts_assumption_evidence_beside_requirement_evidence` (the row helper); **new** `test_the_report_metric_table_carries_both_evidence_counts` (the written report) |
| The verified-requirement join, the matrix and the triangle rule keep reading Verifies alone | kept verbatim | `test_the_requirement_readers_ignore_assumption_references` |

**Row rule 3.** SR-197: "wherever evidence is counted, the test cases that can falsify an assumption are counted apart from requirement evidence". The row names where (outline, census, report) and that the requirement readers are unchanged. No excess, no contradiction.

**Considered and kept.** Scan `hand:` hit "census" (module stem) — the English word naming the evidence-gap census, the behaviour; kept.

**Tests added.**
- `test_the_report_metric_table_carries_both_evidence_counts` — red when the report's metric table stops appending the evidence-count rows (1 failed). The existing helper test passes under that breakage, which is why the written-report test was needed.

**Case amended.** None. TC-227 already states "the census and the report count assumption evidence apart from requirement evidence, with the both-citing case counted once in each", which is what the new test asserts. (TC-227's method still names the partition helper by its code name; it is not amended, so it stays on the standing list for the builder to decide.)

### LLR-232 (SR-198; TC-228) — amended: detail; TC-228 amended: method

Tests: `test_assumption_rules` (tagged whole by TC-228).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: The observation test case's declaration cells | kept verbatim | (the clauses below) |
| `kitlib/spine.py` declares `SAMPLING_VALUES = ("sampled", "monitored")` and `MAX_AGE_FLOOR_DAYS = 7` | kept, now "The shared spine vocabulary declares the closed sampling pair (sampled, monitored) and the seven-day lifetime floor" | `test_the_vocabulary_and_the_floor_are_declared_in_the_schema_module`; `test_both_sampling_policies_pass`; `test_the_lifetime_is_a_whole_number_of_days_at_least_seven` |
| The test-case tier gains `inputs` (a list of repository paths or registry row ids the judgment reads, mapped to Inputs and listed in `REF_COLS`) | kept, now "gains Inputs (a list ..., carried as a list of references)" | **new** `test_the_declaration_cells_are_a_list_and_two_whole_numbers`; `test_a_registry_row_id_is_a_legal_declared_input`; `test_an_input_inside_the_repository_passes` |
| `max_age` (whole days, mapped to MaxAge and listed in `INT_COLS`) | kept, now "MaxAge (whole days, carried as a whole number)" | **new** `test_the_declaration_cells_are_a_list_and_two_whole_numbers` |
| `sampling` (mapped to Sampling) | kept, now "Sampling" | **new** `test_the_declaration_cells_are_a_list_and_two_whole_numbers`; `test_the_template_example_case_ships_every_declaration_key` |
| and the sampling model as two flat cells, since the carrier refuses nested tables | kept verbatim | **new** `test_the_carrier_refuses_a_sampling_model_written_as_a_nested_table` |
| `sample_size` (a whole number, mapped to SampleSize and listed in `INT_COLS`) | kept, now "SampleSize (a whole number, carried as one)" | **new** `test_the_declaration_cells_are_a_list_and_two_whole_numbers` |
| and `acceptance_rule` (text, mapped to AcceptanceRule) | kept, now "AcceptanceRule (text)" | **new** `test_the_declaration_cells_are_a_list_and_two_whole_numbers` |
| TC-000 ships every key | kept verbatim | `test_the_template_example_case_ships_every_declaration_key` |

**Row rule 3.** SR-198: inputs, a lifetime in days, a sampling policy of sampled or monitored, a sampling model of a whole-number sample size and a non-empty acceptance rule, the seven-day floor. The row declares those cells and their carriage; nothing beyond, nothing contrary. TC-228 (amended) against SR-198, LLR-232, LLR-233 and IF-200: the added sentence is LLR-232's carriage clauses; LLR-233 (which judges these cells) and IF-200 (the declaration rules' contract) are not contradicted — the sentence speaks of the carrier, not of the declaration rule.

**Considered and kept.** Scan `hand:` hits: MaxAge, SampleSize, AcceptanceRule (inner capitals) — registry cell names as vocabulary; "registry" — the English word ("registry row ids"); "observation" in TC-228 — the English word, unchanged text. The key-to-column spellings (`max_age` → MaxAge, ...) are dropped as code spellings; the cells are named by their columns, which is the obligation they carried.

**Tests added.**
- `test_the_declaration_cells_are_a_list_and_two_whole_numbers` — red when the carrier's whole-number columns drop SampleSize (1 failed), and red when its list columns drop Inputs (1 failed).
- `test_the_carrier_refuses_a_sampling_model_written_as_a_nested_table` — red when the carrier's read collects no nested-table finding (1 failed). The planted key is a declared one, so the nested-table rule is the only guard that can refuse it (lesson (b)).

**Case amended.** TC-228 method: one sentence added after "it ships every key" (lesson (a)): "The carrier reads Inputs as a list, MaxAge and SampleSize as whole numbers and Sampling and AcceptanceRule as text, and refuses a sampling model written as a nested table." The rest kept verbatim (no code names). `expected` unchanged.

## 4. The state-view rows under SR-052 to SR-054 and SR-168 (`3872dd3f3`)

### LLR-101 (SR-052; TC-104) — amended: detail; TC-104 amended: method, expected, parameters

Tests: `test_traj_render` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Non-pruning SVG container roles (A2 core)" | kept verbatim | the row |
| The mechanized core of accessibility anchor A2 (docs/rubrics/dashboard-accessibility.md) | kept verbatim (a rubric file, admitted in a design row) | — (framing) |
| no emitted <svg> declares the CHILDREN-PRESENTATIONAL role=img over a FOCUSABLE descendant | kept verbatim | `test_a2_no_focusable_node_sits_inside_a_children_presentational_svg` (tiered fixture), `test_a2_the_repos_own_shipped_dashboard_holds_the_invariant` (the shipped page) |
| and any svg that does declare role=img carries its own accessible name (aria-label, or a first-direct-child <title> — per SVG-AAM a <title> nested in a <g> names the <g>, not the svg) | kept verbatim | the fixture walk's naming arm (`test_a2_no_focusable_node_sits_inside_a_children_presentational_svg`; breakage 2 below turns it red on that arm alone) |
| Focusable means tabindex in any quoting OR a native SVG <a href>, which is tab-ordered without a tabindex | kept verbatim | `test_a2_role_predicate_counts_native_links_as_focusable` |
| The role is chosen from the emitted BODY by _svg_role. | kept, "by the role predicate" | **new** `test_a2_every_emitted_svg_takes_its_role_from_its_own_body` (every svg-writing site in the dashboard emitters takes its role from the predicate over the body it wraps; none writes img or group by hand) |
| SCOPE — and no wider: the container-role invariant as PROVEN by TC-104, over the artifact this repo ships plus the tiered fixture plus the predicate's own unit cases | kept verbatim | the three walks above |
| it is NOT a proof over every reachable emitter configuration, so an emitter no rendered artifact exercises is unguarded | kept verbatim | — (a stated limit; the new source check guards the role's derivation at every site, not the invariant over an unrendered configuration, so the limit still holds) |
| Name QUALITY belongs to LLR-108/TC-113. | kept verbatim | — (pointer) |
| rationale (role=img prunes; the predicate must count a native <a href>; per-call-site roles rejected) | unchanged; names no code | the predicate's unit test for the <a href> arm; the new source check for "deriving it from the body is what stops a future emitter silently reintroducing the conflict" |

**Row rule 3.** Within SR-052: SR-052's acceptance asks that no focusable
element be hidden inside a container assistive technology skips, over the
full sweep of every emitted view; the row is that invariant for the svg
containers, and its stated limit narrows the proof, not the obligation.
TC-104 against LLR-101 (its only design row): the added source check is the
row's "the role is chosen from the emitted BODY by the role predicate"; the
expected cell now scopes its "must not pin an implementation" remark to the
walks, since the row does pin the derivation (not the role value).

**Considered and kept.** `docs/rubrics/dashboard-accessibility.md` (a rubric
file, admitted in a design row); `<svg>`, `<title>`, `<g>`, `<a href>`,
role=img, aria-label, tabindex, SVG-AAM (markup and accessibility-standard
vocabulary, not names the code defines); "registry" in TC-104 (the scan's
module-stem heuristic: a plain word here, "a tiered registry").

**Tests added.**
- `test_a2_every_emitted_svg_takes_its_role_from_its_own_body` (with helpers
  `_svg_emission_sites`, `_close_paren`); breakage: the context diagram's svg
  role argument changed from the predicate over its body to a fixed `"group"`
  — red (`assert ('role="{' in ...`), the walks stay green because group is
  not children-presentational, so this test is the only guard.
- Breakage on the existing naming arm (no new test): the drill's descend
  containers lose their `tabindex="0"` (a role=img layer with no name of its
  own) — `test_a2_no_focusable_node_sits_inside_a_children_presentational_svg`
  red (`assert False`, the naming arm).

**Case amended.** TC-104 `method`: "Three" now "Four complementary checks";
`_svg_role` now "the role predicate"; "PROJECT_STATE.html" now "dashboard
page"; (4) the source check stated (the new test asserts it, slice 3's
lesson (a)). `expected`: the "must not pin an implementation" remark scoped
to the walks, and the source check's outcome stated. `parameters`: the
fixture's file, function and constant names now "a tiered fixture registry
carrying the union of work-item tier shapes".

### LLR-102 (SR-053; TC-105) — amended: detail, rationale

Tests: `test_traj_render` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "One-concept-per-colour de-collision (U5 core)" | kept verbatim | the row |
| The mechanized core of uniformity anchor U5 (docs/rubrics/dashboard-uniformity.md) | kept verbatim | — (framing) |
| no hex value is reused across STATUS_FILL/TIER_FILL/OKF_TYPE_FILL/SW_NODE_FILL/PHASE_ACCENTS for an unrelated concept | kept, the five constants now "the five declared palettes (status fill, tier fill, knowledge-type fill, software-node fill and phase accents)" | `test_u5_no_hex_reused_across_unrelated_colour_vocabularies` |
| (the intentional TIER_FILL<->OKF_TYPE_FILL SN/SR/LLR/TC mirror is the one exception, asserted as a bijection rather than a set match) | kept, "the intentional tier-fill to knowledge-type-fill SN/SR/LLR/TC mirror" | same test (the per-concept pairing loop) |
| no PHASE_ACCENTS entry equals the CSS --accent token | kept, "no phase-accent entry equals the stylesheet's accent colour token" | **new** `test_u5_no_phase_accent_equals_the_emitted_accent_token_in_either_theme` (reads both theme values from the emitted stylesheet; the existing test compares against a hand copy of the two values, which a token change would not reach) |
| and PHASE_ACCENTS clears a PAIRWISE (not merely adjacent) deltaE floor of 15 | kept, "the phase accents clear" | `test_u5_phase_accents_clear_a_pairwise_deltae_floor` |
| SCOPE: hex-identity and deltaE across these five declared palettes; the near-duplicate residue across vocabularies belongs to LLR-109/TC-114. | kept verbatim | — (scope and pointer) |
| rationale "a phase sharing the --accent token makes that phase's focus and hover ring invisible" | kept, "the accent colour token" | the new test (why the equality is barred) |
| rationale (one hex, two concepts; adjacent-only comparison rejected) | kept verbatim | reasons; the pairwise test |

**Row rule 3.** Within SR-053: "no colour reused across unrelated
vocabularies" is the hex half; the accent-token and pairwise-floor clauses
keep one colour to one concept within the declared vocabulary. Nothing
beyond the parent. TC-105 unchanged; it already states the accent clause
("no PHASE_ACCENTS entry equals the light or dark --accent token") — the new
test drives that stated clause against the emitted token.

**Considered and kept.** deltaE (the colour-difference measure, a science
term, not a code name); the rubric path (admitted in a design row).

**Tests added.**
- `test_u5_no_phase_accent_equals_the_emitted_accent_token_in_either_theme`;
  breakage: the dark theme's accent token set to a phase accent
  (`--accent:#818cf8` to `#7e22ce`) — red; the existing hard-copied check
  stays green under it.

**Case amended.** None. (TC-105 names constants in its accepted text; it
needed no change to state any clause, so it is not touched — protocol 4.)

### LLR-105 (SR-054; TC-108) — amended: detail; TC-108 amended: method, parameters

Tests: `test_traj_render` (slow). No new test.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Interactive-control contrast in both themes (T5 core)" | kept verbatim | the row |
| The mechanized core of usability anchor T5 (docs/rubrics/dashboard-usability.md) | kept verbatim | — (framing) |
| EVERY control painted over a node's own fill clears the WCAG 3:1 UI-boundary floor against EVERY node fill declared in STATUS_FILL/TIER_FILL/OKF_TYPE_FILL/SW_NODE_FILL/PHASE_ACCENTS, in BOTH themes | kept, the constants now "the status, tier, knowledge-type, software-node and phase-accent palettes" | `test_a4_ring_ink_clears_the_3to1_floor_against_every_node_fill` (every declared fill); `test_t5_containment_arrow_clears_the_3to1_floor_against_every_host_fill` (both themes) |
| computed per fill (white or near-black, whichever contrasts more), never a single fixed hue | kept verbatim | `test_a4_ring_ink_...` (the computed ink per fill) |
| Covers the descend/hover/focus ring AND the containment/descend arrow (.cedge shaft plus its marker head), which derives from the same per-fill --ring token | kept, "(its shaft plus its marker head)", "the same per-fill ring token" | `test_t5_containment_arrow_...` (shaft and head resolved per host fill, through the block's own ring token) |
| its marker head takes a per-ink marker because marker content is rendered from the defs tree and cannot see the referencing node's custom properties | kept verbatim | `test_t5_containment_arrow_...` (on the rendered artifact every arrow's marker carries its own ring equal to its host's) |
| (a constraint recorded in _arrow_markers) | kept, "(a constraint recorded where the markers are built)" | — (where the reason is recorded; states no behaviour beyond the clause before it, which the rendered check drives) |
| and RING_INKS is the closed ink set that makes that emission total | kept, "the ring inks are the closed ink set" | `test_a4_ring_ink_...` (every computed ink is a member of the closed set) |
| SCOPE: a control's contrast against its host fill, arithmetic like the sibling A4 tests. Whether the affordance otherwise reads as inviting stays perceptual under LLR-055/TC-055. | kept verbatim | — (scope and pointer) |
| rationale (fixed hue invisible at 1.00:1; the arrow at 1.06:1 / 1.99:1) | unchanged; names no code | — (history and reasons) |

**Row rule 3.** Within SR-054 (labels and controls readable at default
zoom; the reviewer can find how to descend): the row floors the contrast of
the controls a reader must find. TC-108 against LLR-105 (its only design
row): the closed-ink-set check it now states is the row's "the ring inks
are the closed ink set"; nothing else added.

**Considered and kept.** "defs tree", "custom properties", "marker" (SVG
and CSS vocabulary); WCAG; the rubric path.

**Tests added.** None.

**Case amended.** TC-108 `method`: `_ring_ink` now "the ring ink"; the five
constants now the palettes in words; the closed-set membership the first
test asserts (`ink in` the ring-ink set) now stated (slice 3's lesson (a):
the case did not state it); `.cedge`/`.cedgehead`, `var()`, `--ring`,
`--accent`, `var(--surface)` now "its stroke"/"its fill", "the stylesheet's
custom-property fallback", "ring token", "accent token", "surface-token".
`parameters`: the test file name dropped. `expected` unchanged (names no
code).

### LLR-109 (SR-053; TC-114) — amended: detail

Tests: `test_traj_render` (slow). No new test.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Pairwise deltaE floor across every vocabulary (U5 residue)" | kept verbatim | the row |
| Mechanizes what LLR-102 leaves perceptual: a PAIRWISE deltaE floor across every declared vocabulary, not only within PHASE_ACCENTS | kept, "not only within the phase accents" | `test_u5_pairwise_deltae_holds_within_and_across_every_vocabulary` |
| Two floors, each a recorded judgement — 15 WITHIN a vocabulary (every member can sit beside every other in one legend) and 12 ACROSS (two vocabularies share no legend, so the floor is lower rather than absent) | kept verbatim | same test (both floors) |
| The declared tier<->okf mirror is exempt BY DESIGN and is asserted BYTE-EQUAL, so 'exempt' cannot drift into 'nearly equal' | kept verbatim | same test (the mirrored pair skipped and asserted byte-equal) |
| SCOPE: perceptual SEPARATION of the declared palettes. Whether a given hue suits its concept is not asserted. | kept verbatim | — (scope) |
| rationale (the formula widened; cross floor of zero rejected; three conflations at the binding) | unchanged; names no code | — (history and reasons) |

**Row rule 3.** Within SR-053 (one colour vocabulary, no colour reused
across unrelated vocabularies): the floors keep near-duplicates from
reading as one colour; nothing beyond the parent. TC-114 unchanged.

**Considered and kept.** deltaE (colour-science term); "tier<->okf" (the
two vocabularies by their working names, no symbol).

**Tests added.** None.

**Case amended.** None.

### LLR-113 (SR-052; TC-118, TC-508) — amended: detail; TC-118 amended: method, expected, parameters

Tests: `test_traj_render_sweeps`, `test_traj_render` (both slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "No information by colour alone (A3 core)" | kept verbatim | the row |
| The mechanized core of accessibility anchor A3: for every declared colour vocabulary, every member that actually PAINTS in a rendered document resolves to a legend swatch labelled in words in that same document, with CSS tokens resolved | kept verbatim | `test_a3_every_painted_vocabulary_member_is_explained_in_words` (TC-118); for the flat interface graph's node kinds, `test_the_flat_graph_legend_names_every_node_kind_it_draws` (TC-508) |
| (enumerated from the module constants, the U5/U2 closure, so a new vocabulary enters by existing) | kept verbatim | **new** `test_a3_the_painted_vocabulary_sweep_covers_every_declared_fill_vocabulary` (the swept vocabularies equal those every rendering module declares, by reflection; before it, the sweep walked a hand list and the A4 closure reflected only over the generator's re-exports, so neither held the A3 set) |
| Status members additionally pair a per-status glyph. | kept verbatim | **newly tagged** `test_a3_status_glyph_pairs_every_status_fill` (one distinct glyph per status; drill work-item labels glyph-prefixed) and `test_a3_flat_dag_fallback_also_prefixes_the_status_glyph` (the flat fallback's labels) |
| The emitted JS detail-badge maps are SUBSTITUTED from TIER_FILL/STATUS_FILL rather than hand-copied | kept, "from the tier and status fill palettes" | **new** `test_a3_the_page_template_holds_no_copy_of_the_detail_badge_maps` (the template declares both maps with no colour of its own); `test_a3_js_detail_maps_mirror_the_declared_palettes` (every emitted copy equals the palettes) |
| and three drift guards hold every copy equal to the constants: the emitted JS maps byte-match the Python palettes | kept verbatim | same test |
| the CSS status tokens match STATUS_FILL and are asserted theme-invariant | kept, "match the status fill palette" | `test_a3_css_status_tokens_mirror_status_fill` |
| and the tier-legend bijection derives its expectation from the TIER_FILL dict, so a member dropped from the legend also fails | kept, "from the tier fill palette's own mapping" | `test_a3_icicle_tier_legend_swatches_are_the_painted_tier_palette` |
| SCOPE and its narrowing: the worded cue must exist in the same document — that it sits within eyeshot of the painted element is layout this does not re-assert. | kept verbatim | the painted-member sweep (same-document) |
| The JS detail-panel badge stays out of the LEGEND rule because its background carries its concept as the badge's own visible text. | kept verbatim | — (a scope exclusion, stating no behaviour) |
| rationale (colour alone excludes; raw hex scan rejected; hand copies the recurring defect; same-document narrowing) | unchanged; names no code | reasons and history |

**Row rule 3.** Within SR-052 ("no information is encoded by color alone
(status/phase/type encodings carry a text or shape cue)"): the worded
swatch is the text cue, the status glyph the shape cue; the closure keeps
the sweep "the full sweep of every emitted view". TC-118 against LLR-113
(its only design row): each sentence added is a clause of the row (the
closure, the glyph). TC-508 unchanged.

**Considered and kept.** "JS", "CSS", "Python" (languages, not names);
"U5/U2 closure" (rubric anchors); "the rendering modules" in TC-118 (the
scan does not flag it: the package's plain description).

**Tests added.**
- `test_a3_the_painted_vocabulary_sweep_covers_every_declared_fill_vocabulary`
  (helpers `_hex_members`, `_declared_fill_vocabularies`; imports
  `importlib` and `pathlib.Path` added to the module); breakage: a sixth
  fill vocabulary (`HALO_FILL = {"halo": "#123456"}`) declared in the
  render primitives and nowhere else — red; the A4 closure stays green
  because the generator does not re-export it.
- `test_a3_the_page_template_holds_no_copy_of_the_detail_badge_maps`;
  breakage: the page template's tier colour map written as a literal copy
  of today's palette — red; control: under the same breakage the rendered
  map check (`test_a3_js_detail_maps_mirror_the_declared_palettes`) stays
  green (an equal hand copy is invisible in the artifact), so the new test
  is the only guard of "SUBSTITUTED rather than hand-copied".
- Newly tagged `test_a3_status_glyph_pairs_every_status_fill`; breakage:
  the drill's work-item label drops its glyph — red (`assert 'W' in {...}`).
- Newly tagged `test_a3_flat_dag_fallback_also_prefixes_the_status_glyph`;
  breakage: the flat work-item graph's id label drops its glyph — red.

**Case amended.** TC-118 `method`: the closure, the status glyph and the
template holding no copy of the badge maps stated
(the new and newly tagged tests assert them, slice 3's lesson (a));
"var() resolved" now "custom-property references resolved"; TIER_FILL now
"the tier fill palette". `expected`: the closure, glyph and no-copy outcomes added;
TIER_FILL/STATUS_FILL and the script's `tierColor`/`statusColor` map names
now words. `parameters`: the test file name dropped.

### LLR-116 (SR-054; TC-121) — amended: detail; TC-121 amended: method, expected, parameters

Tests: `test_traj_views` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Viewport-fit by scale-to-fit with a legibility floor (T7 core)" | kept verbatim | the row |
| The mechanized core of usability anchor T7 (docs/rubrics/dashboard-usability.md) | kept verbatim | — (framing) |
| Every emitted SVG carries width:100% + max-width:<natural> + min-width:<ceil(natural x 9 / smallest emitted node type token in px)> instead of a FIXED pixel width | kept verbatim | `test_t7_every_emitted_svg_scales_to_fit` (responsive style on every emitted svg, no bare fixed width); `test_t7_shrink_floor_keeps_labels_legible` (the minimum width against the tokens) |
| so a diagram fills its container and scales down until its smallest rendered node label reaches 9 px | kept verbatim | `test_t7_shrink_floor_keeps_labels_legible` |
| The node type tokens are emitted from NODE_TYPE_PX (12 px labels, 10.5 px sub-labels, 13 px headlines) | kept, "from the one declared node type table" | **new** `test_t7_node_type_tokens_are_the_one_declared_type_table` (emitted tokens equal the declared table, headline 13 px; the existing test asserted 12 and 10.5 only) |
| The minimum width is rounded up to a whole pixel so no node label renders below 9 px; it is derived from the smallest emitted token, not a hand-set ratio | kept verbatim | `test_t7_shrink_floor_keeps_labels_legible` (floor holds at the emitted minimum; one pixel less crosses it) |
| A view whose minimum width exceeds its container scrolls horizontally WITH its cue | kept verbatim | **new** `test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue` (every emitted svg, across the shipped page and a fixture per emitter, sits in a region the stylesheet lets scroll, led directly by the scroll cue, which the page reveals on actual overflow) |
| Closing that remainder needs a narrow-width re-layout (stacked columns), which is not this row. | kept verbatim | — (scope) |
| rationale (fixed width pins size; viewBox alone; the floor trades T7 for T4) | unchanged; names no code | — (history and reasons) |

**Row rule 3.** Within SR-054 ("labels stay readable at default zoom with no
clipped ... text"; no truncation without affordance): the floor keeps
labels legible as a view scales, and the scroll region with its cue is the
affordance for what does not fit. TC-121 against LLR-116 (its only design
row): each sentence added states a row clause (the type table, the scroll
region and cue).

**Considered and kept.** width:100%, max-width, min-width, px (CSS
property vocabulary in the accepted text; the scan's ":100" is the CSS
value); the rubric path.

**Tests added.**
- `test_t7_node_type_tokens_are_the_one_declared_type_table`; breakages:
  the declared headline size 13 to 14 — red (emitted and declared agree,
  the 13 px pin fails); the page emitting a headline size the table does not
  declare (the emission loop over the table with the headline overridden to
  14) — red on the equality with the table.
- `test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue` (helper
  `_enclosing_scroll_region`); breakages: the architecture drill's scroll
  region loses its cue (the cue dropped before that region) — red
  (`assert None`); the overflow-revealed cue rule set to display:none —
  red; the view region's overflow set to hidden — red; the page's
  overflow toggle passing false instead of the measured overflow — red.

**Case amended.** TC-121 `method`: the type-table equality and the 13 px
headline (the new test asserts them) and the scroll sweep stated.
`expected`: their outcomes added. `parameters`: the test file name dropped,
the scroll sweep's documents named in words.

### LLR-120 (SR-054; TC-125) — amended: detail, rationale

Tests: `test_traj_graph` (slow). No new test.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "No edge through an unrelated node box (T8 objective floor)" | kept verbatim | the row |
| The mechanized floor of usability anchor T8 (docs/rubrics/dashboard-usability.md). T8 is two clauses and this row claims only the first: NO EDGE PASSES THROUGH AN UNRELATED NODE BOX. | kept verbatim | `test_t8_no_wire_passes_through_an_unrelated_node_box` |
| SCOPE — PROVEN: across the shipped dashboard plus one fixture per emitter, every emitted wire, sampled as the polyline a reader's eye follows, clears every node rect that is not its own source or target | kept verbatim | same test (the union of emitter documents; every wire sampled; endpoint rects dropped; non-vacuous with a detour present) |
| MEASURED at the binding: 264 shipped wires, 0 through a box. | kept verbatim | — (a measurement at the binding, history; the zero is what the sweep asserts today) |
| DELIBERATELY NOT: crossing count, lane separation, or where a crossing falls — that residue stays under LLR-055/TC-055, which is why T8 remains a live critique anchor. | kept verbatim | — (scope) |
| Separately and NOT claimed here: at the router's own 3px clearance rather than the bare box, one wire does graze, so _detour_d exhausting its lane candidates and returning the least-bad fallback is a reachable state rather than a theoretical one; that wire's identity and the lane-separation work belong to the open work item. | kept, "the router's detour step exhausting its lane candidates" | — (explicitly not claimed; a disclosure) |
| rationale "A wire crossing an unrelated box reads as a connection that is not there ..." | kept verbatim | — (reason) |
| rationale "_detour_d returns a LEAST-BAD fallback when no candidate lane clears, so 'the algorithm detours' does not imply 'nothing shipped through a box', and the artifact-level claim had only ever been hand-verified once" | kept, "the router's detour step returns" | — (reason and history: why the artifact-level sweep exists) |

**Row rule 3.** Within SR-054 ("no label is clipped, overflows its own box,
or crosses an unrelated element"): no wire through an unrelated box is
that clause for edges. TC-125 unchanged.

**Considered and kept.** "3px", "polyline", "rect" (geometry vocabulary);
the rubric path.

**Tests added.** None.

**Case amended.** None. (TC-125's parameters cell names a test file and a
fixture function in its accepted text; the case needed no change to state a
clause, so it is not touched — protocol 4.)

### LLR-057 (SR-168; TC-057) — amended: detail; TC-057 amended: method, expected

Tests: `tests/test_traj_views.py` (slow; module tag TC-251 only, tests function-tagged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Decomposition render polish (columns, arrows, persistent hover)" | kept verbatim | — |
| each tier column is sized no wider than its content within a declared bound (a per-tier max-width cap MAX_TIER_COL, not the current uniform column) | kept, "a per-tier maximum-width cap" | `test_tier_column_honors_declared_width_bound` |
| one horizontal parent->child arrow per containment edge | kept verbatim | `test_decomposition_one_arrow_per_containment_edge` |
| the hover/focus highlight persists ... keyed to the last-hovered node id, killing the flash-on-exit | kept verbatim | `test_persistent_hover_highlight_keyed_to_last_node` |
| Self-contained | kept verbatim | **new** `test_the_polished_decomposition_page_is_self_contained` |
| byte-deterministic | kept verbatim | **newly tagged** `test_when_view_is_deterministic_and_check_stable` |
| --check unchanged | kept, "the freshness check unchanged" | **newly tagged** `test_when_view_is_deterministic_and_check_stable` (passes fresh); **new** `test_the_freshness_check_trips_on_a_stale_polished_page` (trips stale) |
| Composes with LLR-052's tiering without changing its >3 thresholds | kept verbatim | **newly tagged** `test_when_view_tiers_by_phase_above_threshold` (4 phases tier), `test_when_view_below_thresholds_returns_none_flat_dag` (≤3 stays flat) |
| A data-less repo renders byte-identically | kept verbatim | **new** `test_a_repo_below_the_tiering_thresholds_renders_byte_identically_without_polish` |
| the polished views are part of the generated project-state view, ... read by the person (EXT-006) across B-09 | kept verbatim | every test above renders the project-state page |

**Row rule 3.** Within SR-168: the decomposition is read in the one state view; the polish is how it is read, nothing beyond. TC-057 against the row: its new sentences (self-contained, the freshness check tripping stale output, the >3 thresholds both ways, the below-threshold page byte-identical and unpolished) are each a clause above.

**Considered and kept.** "LLR-052", "EXT-006", "B-09" (ids). "A data-less repo" is read as a repository with no tiered decomposition to draw (at or below the thresholds): the new test renders the fixture repository (its flat roadmap) and compares it with the stored golden page (the same golden the assumption view's vacuity test uses); a coordinator may read "data-less" more narrowly (no work items at all) — the test holds either way for that repository. TC-057's expected keeps "(a named constant = the widest member label + a fixed padding ...)" with the constant's name dropped; its test drives "never wider than the bound, narrower where content allows", not the exact padding sum (the accepted case's wording, kept).

**Tests added.** `test_the_polished_decomposition_page_is_self_contained` (breakage: the drill controller loads a remote script — red); `test_the_freshness_check_trips_on_a_stale_polished_page` (breakage: the freshness check returns success on stale output — red); `test_a_repo_below_the_tiering_thresholds_renders_byte_identically_without_polish` (breakage: the polish style emitted beside the flat roadmap — red). Newly tagged, with breakages: `test_when_view_is_deterministic_and_check_stable` (a clock stamped into the When view — red), `test_when_view_tiers_by_phase_above_threshold` (threshold raised to 4 — red), `test_when_view_below_thresholds_returns_none_flat_dag` (threshold lowered to 1 — red). Runs in `LLR-057.break.out.txt`.

**Case amended.** TC-057 `method`, `expected`: they named the constant and the flag; they now state self-containment, the freshness check (it claimed "--check trips" with no test tripping it: now driven), the thresholds and the below-threshold byte identity.

### LLR-200 (SR-168; TC-196) — amended: detail; TC-196 amended: method

Tests: `tests/test_frame_context.py` (smoke, function-tagged) and `tests/test_traj_views.py` (slow; module tag TC-251 only, tests function-tagged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "State view depth-0 frame renderer" | kept verbatim | — |
| Renders the declared external frame - entities, crossings, relationships - | kept verbatim | `test_context_view_renders_the_declared_frame` |
| as a self-contained block | kept verbatim | **new** `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` (every marker the diagram references is defined inside it) |
| spliced into the state view's architecture tab ABOVE the derived structure | kept verbatim | `test_context_view_renders_above_the_derived_structure` |
| from the read model traj_parse.frame_context | kept, "from the frame read model" | `test_frame_context_*` (four) |
| One lane per crossing so a party holding several keeps one card spanning them | kept verbatim | **new** (two wires on two lanes; one EXT-001 card spanning both) |
| the system opposite | kept verbatim | **new** (the system card right of the party card) |
| each crossing a directed wire whose heading is read from the system's own point of view | kept verbatim | `test_context_view_renders_the_declared_frame` |
| the relationships bowed clear of the system card entirely, carrying no interface vocabulary | kept verbatim | **new** (control point on the parties' far side; no IF id on the relationship) |
| The realizing IF-### rows are JOINED ... a crossing nothing realizes renders dashed and says so | kept verbatim | `test_context_view_renders_the_declared_frame`, `test_frame_context_joins_the_tie_backs_and_keeps_id_order` |
| an interface row whose endpoint is outside the tree but which ties back to no crossing is listed with the reason its own row records | kept verbatim | `test_context_view_states_an_untied_external_endpoint_with_its_reason` |
| Three tables carry every cell the diagram truncates | kept verbatim | **new** (a cut name whole in the tables; each description, carries, kind and flow) |
| Vacuous when ... no frame or only the blank form's -000 example rows: omitted, byte-identical | kept verbatim | `test_context_view_omitted_and_byte_identical_without_a_frame`, `test_a_template_only_frame_renders_the_vacuous_view`, `test_frame_context_is_none_without_a_declared_frame`, `test_frame_context_drops_the_blank_form_s_example_rows` |
| Fixed geometry, id-sorted inputs, no clocks, so the freshness byte-compare stays stable | kept verbatim | `test_context_view_renders_the_declared_frame` (re-render identical), `test_frame_context_joins_the_tie_backs_and_keeps_id_order` |
| rationale (derived view, realization join, unrealized drawn, own module) | kept verbatim | reasons, not obligations |

**Row rule 3.** Within SR-168: the frame is part of the one state view, read without a second surface; nothing beyond it. TC-196 against the row: its new THE LAYOUT sentence is clauses above.

**Considered and kept.** "IF-###", "-000" (id spaces); "registry", "census" (plain words); "the views module" in the rationale (prose, no name).

**Tests added.** `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` in `test_traj_views.py` (slow; with three small helpers; one import line added: `FRAME` from the fixtures). Breakages, each red: the diagram's own marker definitions removed; a party's crossings put on one lane; the card no longer spanning its lanes; the system card moved onto the parties' side; the relationship bowed toward the system; the description cell dropped from the parties table; the carries cell dropped from the crossings table. Runs in `LLR-200.break.out.txt`.

**Case amended.** TC-196 `method`: THE LAYOUT sentence added (lanes and spanning card, system opposite, relationship bowed clear with no interface id, markers inside, truncation and the tables), each asserted by the new test. It named no code; nothing else moved.

## 5. The skill-sync, launcher, stage-input and roster rows (`262b737ee`)

### LLR-043 (SR-112; TC-045) — amended: detail; TC-045 amended: method

Tests: `tests/test_skills_sync.py` (slow; no module tag — each test tagged by its own docstring).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Cross-agent skill fan-out drift check" | kept verbatim | — |
| gen_skills_index.check_agent_sync byte-compares each per-agent <agent>/skills/<name>/ file (.claude/.gemini/.agents) to the neutral project-trajectory/skills/<name>/ source | kept, "The skill-sync drift check byte-compares ..." | **new** `test_check_agents_compares_each_of_the_three_agent_dirs`; **newly tagged** `test_check_agents_passes_on_identical_copies`, `test_check_agents_is_byte_exact_crlf_is_drift` |
| a copy that diverges is a --check-agents finding | kept, "a drift-check finding" | `test_drifted_copy_fails_and_sync_restores`; **newly tagged** `test_check_agents_fails_on_drift`, `test_sync_deletes_dest_files_absent_from_source` (a stray file fails) |
| with a one-command fix | kept verbatim | **new** `test_check_agents_drift_names_the_one_command_fix`; `test_drifted_copy_fails_and_sync_restores` (the one command restores) |
| an orphan copy (no source) a non-failing warn | kept verbatim | **newly tagged** `test_check_agents_orphan_warns_not_fails` |
| a source skill missing from a subset dir no finding | kept verbatim | **newly tagged** `test_check_agents_subset_is_fine` |
| Vacuous without a source or per-agent dir | kept verbatim | **newly tagged** `test_check_agents_vacuous_without_source`, `test_check_agents_vacuous_without_per_agent_dirs` |
| wired as the check.py skills-sync step + pre-commit floor | kept, "the gate harness's skills-sync step + pre-commit floor" | **new** `test_skills_sync_is_a_harness_step_and_a_no_op_without_the_generator`, **new** `test_the_pre_commit_floor_runs_the_skills_sync_step` |
| (kit-only generator, so a scaffold no-ops) | kept verbatim | **new** `test_skills_sync_is_a_harness_step_and_a_no_op_without_the_generator` |
| bootstrap.sync_agent_skills (--sync) force-refreshes only the <agent>/skills/<name>/ subtree from source | kept, "The scaffolder's sync mode force-refreshes ..." | `test_drifted_copy_fails_and_sync_restores`; **newly tagged** `test_sync_refreshes_only_skills_subtree`, `test_sync_deletes_dest_files_absent_from_source` |

**Row rule 3.** Within SR-112: the per-agent copies a checked, generated fan-out of the one source, a byte divergence detectable and refreshed by one command. TC-045 against the row: every sentence is a clause above, except "selecting the codex agent populates .agents/skills from source", which the accepted case already stated and which sits within SR-112's "generated fan-out" but is not stated by LLR-043 — kept (a case sentence that predates this slice), its test now tagged so the case's evidence holds what it states; flagged for the coordinator.

**Considered and kept.** `.claude/.gemini/.agents`, `project-trajectory/skills/<name>/` (the fan-out's boundary paths); "skills-sync step" (the harness step's name, vocabulary as "the trajectory-map step" elsewhere). Not tagged: `test_sync_is_vacuous_without_per_agent_dirs` (sync vacuity, which the row does not state), `test_sync_deletes_after_source_file_removed` (includes the dry-run mode, which the row does not state), `test_codex_is_a_first_class_agent_target` (the scaffolder's agent table). The existing scaffold-side `test_hook_skills_sync_step` (pre-commit-hook suite) passes with the step removed from the hook's step list because the hook's comments also name it — the new hook test reads the step list itself (lesson (b)).

**Tests added.** `test_check_agents_compares_each_of_the_three_agent_dirs` (breakage: the `.gemini` dir dropped from the compared set — red `assert (0 == 1)`); `test_check_agents_drift_names_the_one_command_fix` (breakage: the fix line loses its sync command — red); `test_skills_sync_is_a_harness_step_and_a_no_op_without_the_generator` (breakages: the step drops the drift-check mode — red; the scaffold fallback runs a command instead of a no-op — red); `test_the_pre_commit_floor_runs_the_skills_sync_step` (breakage: the step dropped from the hook's step list, its comments untouched — red). Ten existing tests newly tagged TC-045. Runs in `LLR-043.break.out.txt`.

**Case amended.** TC-045 `method`: it named code (the generator's and the scaffolder's file names, three flags); it now says the drift check, the sync refresh, the three dirs, the line-ending and stray-file drift, the named fix, the orphan warning, the subset, vacuity, the stray deletion and the wiring, each asserted by a tagged test.

### LLR-193 (SR-160; TC-188) — amended: detail, rationale; TC-188 amended: method

Tests: `tests/test_launcher_interpreter.py` (slow; each test tagged TC-188 by its own docstring).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Loop-resume launcher interpreter selector" | kept verbatim | — |
| pick_py distinguishes found from usable: it first runs each candidate, then checks that its sys.version_info meets the 3.11 floor every kit script's tomllib import needs | kept, "agent-resume.sh's interpreter selector ... the interpreter's reported version ... TOML-reader import" | `test_sh_refuses_a_below_floor_interpreter_and_names_what_it_rejected`, **new** `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub` (runs first: a stub is "not runnable", an old one "older than") |
| This rejects a Windows python3 on PATH that is the Microsoft-Store alias stub, which exists and executes nothing | kept verbatim | **new** `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub`; `test_cmd_walks_past_an_alias_stub_to_the_py_launcher` |
| It tries both .venv layouts, bin/ for POSIX and Scripts/ for a Windows-created venv, before python3 and python on PATH | kept verbatim | **new** `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub` (the order read from the refusal) |
| so the pinned toolchain a contributor built wins over whatever ambient interpreter PATH resolves | kept verbatim | `test_sh_prefers_the_project_venv_over_a_below_floor_ambient_python`, `test_cmd_prefers_...` |
| On refusal it names every rejected candidate and its PYWHY reason rather than reporting a bare 'not found' | kept, "its reason" | `test_sh_refuses_...`, `test_cmd_refuses_...`, both new order tests (every candidate listed) |
| so the front door reports clearly instead of dying deep inside the engine at an obscure import | kept verbatim | the refusal tests (nonzero exit, the engine never reached) |
| agent-resume.cmd's :pickpy label runs the identical two-stage probe for cmd.exe | kept, "agent-resume.cmd runs the identical two-stage probe" | `test_cmd_refuses_...`, `test_cmd_walks_past_an_alias_stub_to_the_py_launcher`, **new** `test_cmd_tries_both_venv_layouts_then_python_then_the_py_launcher` |
| trying .venv\Scripts\python.exe, .venv\bin\python, python, then the py launcher | kept verbatim | **new** `test_cmd_tries_both_venv_layouts_then_python_then_the_py_launcher` |
| agent-resume.command carries no probe of its own; its whole body delegates (exec ./agent-resume.sh) and inherits the policy | kept, "delegates to agent-resume.sh" | `test_the_command_wrapper_inherits_the_venv_preference`, `test_the_command_wrapper_declares_the_inheritance_and_holds_no_copy` |
| Together the three root files realize, on Windows, macOS and Linux alike, the loop-resume half of SN-034's two universal contributor actions | kept verbatim | the live-launcher cases on each file |
| NOT DISCHARGED: ... onboard.sh, dev-setup.sh materialize under scripts/ ... (bootstrap.py's MAPPING; README.md's own 'Still owed' ledger states the gap) ... | kept, "the scaffolder's shipped-file inventory" | a recorded residual, not an obligation (see Considered) |
| rationale: ... asking sys.version_info makes the floor an observable ... | kept, "asking the interpreter its version" | reasons, not obligations |

**Row rule 3.** Within SR-160: locating a working interpreter by RUNNING a candidate and reporting clearly when none resolves or a Store alias exits nonzero; the order and the two stages are how the launchers do it. The NOT DISCHARGED residual records the half SR-160 names that this row does not realize; it claims nothing beyond the SR. TC-188 against the row: its new sentence (the order and the two stages on each launcher) is clauses above; "Eleven" is now "Thirteen" (two cases added).

**Considered and kept.** The launchers, `onboard.sh`, `dev-setup.sh`, `README.md`, `.venv\Scripts\python.exe` and `cmd.exe` (boundary files and interpreter paths a contributor sees; `hand:` suffix and dotted hits); "macOS". The NOT DISCHARGED residual is still true at this base (both scripts ship under scripts/, the README's "Still owed" ledger names it); it is a recorded finding, not a behaviour a test drives — the coordinator may read it otherwise. Registry note: the detail keeps `\\` escapes in the registry's multi-line string; the shared cell writer refuses backslashes, so this cell was written by hand in the registry's own escapes and re-parsed equal.

**Tests added.** `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub` (parametrized live/template; breakages on the live launcher: the POSIX layout's line dropped; the Windows-created layout's line dropped; the runnability probe skipped, so the stub is judged "older than" — each red). `test_cmd_tries_both_venv_layouts_then_python_then_the_py_launcher` (Windows only, live/template; breakage: the `.venv\bin\python` candidate dropped — red). Runs in `LLR-193.break.out.txt`.

**Case amended.** TC-188 `method`: the order-and-two-stages sentence added for the two new cases; the count updated; `sys.version_info` now "its reported version". Nothing else moved.

### LLR-241 (SR-204; TC-236) — amended: detail; TC-236 amended: method

Tests: `tests/test_derive_stage.py` (slow; tagged TC-142, TC-226, TC-236 by its module docstring).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The stage reads the assumption, surrogate and stakeholder tiers from their first acceptance" | kept verbatim | — |
| load_spine loads each tier by its own id column, so stakeholder rows never share the needs' draft set | kept, "The spine load reads each tier by its own id column ..." | `test_a_stakeholder_s_status_never_answers_for_a_need` |
| and returns das, surs and stks | kept, "returns the assumption, surrogate and stakeholder rows" | `test_derive_counts_the_three_tiers_drafts` (DA and SUR rows read), `test_a_stakeholder_s_status_never_answers_for_a_need` (STK rows read), `test_the_scaffold_s_template_rows_hold_nothing` |
| tier_active(rows) is true once any row reads Accepted; no setting exists | kept, "A tier is active once any of its rows reads Accepted; no setting exists" | `test_no_setting_turns_a_tier_on` |
| spine_stage gains das, surs and stks (keyword, default empty) | kept, "The stage reading takes the three tiers as optional named inputs that default to empty" | **new** `test_a_stage_caller_passing_none_of_the_three_tiers_reads_them_as_empty` |
| at the needs check, an active stakeholder tier with a Drafted row holds DevStg-Needs | kept verbatim | `test_after_the_first_acceptance_a_draft_holds_its_rung_in_the_live_reading_only`, `test_a_stakeholder_s_status_never_answers_for_a_need` |
| at the boundary check, an active assumption or surrogate tier with a Drafted row holds DevStg-Boundary | kept verbatim | `test_after_the_first_acceptance_a_draft_holds_its_rung_in_the_live_reading_only` |
| A tier with no accepted row is not active and holds nothing | kept verbatim | `test_a_tier_holding_only_drafted_rows_moves_neither_reading`, `test_the_two_tiers_sharing_the_assumptions_file_stay_apart` |
| derive_stage's settled branch filters the three tiers' drafts as it does every tier's | kept, "The stage derivation's settled reading filters ..." | `test_after_the_first_acceptance_a_draft_holds_its_rung_in_the_live_reading_only` (settled = Impl) |
| and counts them in `drafted` | kept, "counts them in the stage record's drafted count" | `test_derive_counts_the_three_tiers_drafts` |
| kitlib/stage.DECLARED_INPUTS gains the assumptions registry | kept, "The stage fingerprint's declared inputs gain the assumptions registry" | `test_the_derivation_reads_the_assumptions_registry_as_a_declared_input` |
| the needs file is already declared | kept verbatim | same test (every file the load opens under docs/, the needs file among them, is declared) |
| The maturity tables equal trace's enum vocabulary | kept, "equal the traceability check's status vocabulary" | `test_the_new_maturity_tables_equal_the_check_s_enum_vocabulary` |
| as the acceptance-level test pins for the existing ones | kept, "compared case-normalized as the existing tiers' tables are" | the case-normalized compare: same test; the existing tiers' own pin is outside this case (see Considered) |

**Row rule 3.** Within SR-204: each tier read at its rung once it holds an accepted row, a draft holding it in the live reading only, no setting, one tier's status never answering for another's; the default-empty inputs and the declared-input entry are how the derivation reads them, nothing beyond the SR. TC-236 against the row: its new sentences (the default-empty reading, the drafted count) are each a clause above.

**Considered and kept.** DevStg-Needs / DevStg-Boundary (stage vocabulary, the `docs/stage` values; `hand:inner capital`); "registry" (plain word). The trailing comparison ("as the existing tiers' tables are") names how the compare is made; the existing boundary and component tables' own equality is pinned by the acceptance-level suite under its own case, not by TC-236 — kept as a comparison, not an obligation of this row. If the coordinator reads it as an obligation, it is undriven by TC-236.

**Tests added.** `test_a_stage_caller_passing_none_of_the_three_tiers_reads_them_as_empty` (slow; breakages: the assumption tier's default empty changed to none, then the stakeholder tier's — both red `TypeError: 'NoneType' object is not iterable`).

**Case amended.** TC-236 `method`: it now states the default-empty reading and the drafted count, both asserted by tests in its module (the count test predates this slice; lesson (a)). It named no code; nothing else moved.

### LLR-251 (SR-213; TC-245) — amended: detail; TC-245 amended: method

Tests: `tests/test_hats.py` (smoke; tagged TC-162, TC-245 by its module docstring) and `tests/test_trace_hats.py` (smoke; tagged TC-245 by its module docstring).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "A review perspective's speaks_for, validated and resolved" | kept verbatim | — |
| hats.OPTIONAL_KEYS gains speaks_for | kept, "the review perspective roster's optional keys include speaks_for" | `test_a_well_formed_speaks_for_loads_and_is_surfaced`, `test_a_hat_with_no_speaks_for_carries_no_such_key`, `test_an_unknown_key_beside_speaks_for_is_still_refused` |
| validated by _validate_speaks_for as one STK id | kept, "which the roster's loader validates as one STK id" | `test_a_malformed_speaks_for_is_refused_by_the_loader_naming_the_key` (7 values), `test_the_file_loader_reads_speaks_for_through_the_same_validator` |
| trace cannot import hats | kept, "the traceability check cannot import the roster's loader" | **new** `test_the_checker_reads_the_roster_itself_and_imports_no_roster_loader` |
| so load_hat_names also returns the speaks_for map | kept, "its own read of the roster also returns the speaks_for map" | `test_the_roster_read_returns_each_speaks_for_beside_the_names` |
| hat_findings reports a speaks_for naming an undeclared stakeholder in the dangling-hat class | kept, "its hat rule reports ..." | `test_an_undeclared_stakeholder_fails_naming_the_hat_and_the_stakeholder`, `test_a_declared_stakeholder_passes`, `test_a_hat_with_no_speaks_for_passes`, `test_with_no_stakeholder_list_the_speaks_for_rule_produces_nothing` |
| that fails --strict | kept, "that fails a strict run" | `test_the_checker_loads_and_fails_an_undeclared_speaks_for` (load, analyze, gate: exit 1, counted in the report) |
| naming the perspective and the stakeholder | kept verbatim | `test_an_undeclared_stakeholder_fails_naming_the_hat_and_the_stakeholder`, `test_the_checker_loads_and_fails_an_undeclared_speaks_for` |
| The template shows the key on one commented example | kept verbatim | **new** `test_the_shipped_template_shows_speaks_for_on_one_commented_example_only` |

**Row rule 3.** Within SR-213: a perspective's recorded stakeholder resolved against the declared list, an undeclared one failing naming both, none valid, no list vacuous; the loader's shape check and the template example are how the record is kept, nothing beyond the SR. TC-245 against the row: its new sentences (the second read returning the map, no import of the loader, the strict exit and report count, the template's one commented example) are each a clause above.

**Considered and kept.** `speaks_for` (the roster's key name, a registry cell name used as vocabulary; the scan's `hand:underscore word`); "STK id" (the id space); "the dangling-hat class" (the finding class's prose name, not a symbol).

**Tests added.** `test_the_shipped_template_shows_speaks_for_on_one_commented_example_only` in `test_hats.py` (smoke, +1; breakage: the template's line uncommented, so the key is declared on a live hat — red `assert 0 == 1`). `test_the_checker_reads_the_roster_itself_and_imports_no_roster_loader` in `test_trace_hats.py` (smoke, +1; breakage: the checker gains an import of the roster loader — red). Both runs in `LLR-251.break.out.txt`.

**Case amended.** TC-245 `method`: it now states the second read returning the map beside the names, the no-import check, the strict exit and report count driven through the checker's own load (that test was already in the module the case tags but the case did not state it), and the template's one commented example. It named no code; nothing else moved.

## 6. The twenty-fifth sitting's returned rows (`b86ccce0a`)

WI-1108 returned these five rows (three design rows and two cases) to this slice: each meaning change sound, each row still narrating mechanism. Each is rewritten to its disposition; no test is added, every clause kept being driven by a test already in its cases' evidence.

### LLR-197 (SR-157, SR-049; TC-193, TC-439) — amended: detail, rationale; TC-193 amended: method

The twenty-fifth sitting's line: "[MEANING] LLR-197 Detail,Rationale -> ... not
blessed because Detail still narrates refactor history and internal
local-name/re-export binding mechanics rather than observable contract voice
(§0, §3) and Rationale dictates file component-header placement (§3)." Its
disposition: state only the observable obligations (the row-cell predicates,
the closed vocabularies, the TOML control-character escaping, the single home
of the -000 placeholder rule, the no-sibling-import package boundary), without
the refactor history, the former holders' re-export bindings or the
component-header placement. Slice 3's meaning changes (section 12.2) stand:
the import cut, the placeholder test's one home, the shared-kernel standing.

"Rule sync" below is `tests/test_rule_sync.py`; "bootstrap" is
`tests/test_bootstrap.py`.

| Accepted clause (as re-sat at the twenty-fifth sitting) | Now | Driving test |
|---|---|---|
| title "The spine ROW vocabulary as one home below both modules that judge a row" | kept verbatim | — |
| "What one registry row's cells MEAN, stated once below every reader: the three Status predicates of the closed {Drafted, Accepted, Founded} vocabulary (each matching case-insensitively on the stripped cell, the one Status-casing rule)" | kept verbatim | rule sync `test_the_status_predicates_answer_by_value` |
| "the LLR-exemption set and its predicate (matched on the STRIPPED cell, which is the direction an earlier adversarial review caught the two copies disagreeing on)" | kept, "(matched on the stripped cell; the set is immutable)": the review's history moves to the rationale, which already tells it; "the set is immutable" is the rationale's frozen-set clause stated as the observable it is | rule sync `test_the_llr_exemption_answers_by_value` (the padded method; the type pinned) |
| "the digit extraction a free-form Phase cell parses through, the whole-text SN id scrape and the SN-Refs citation set the coverage rung and the orphan listing must read identically, plus the ref split, the -000 placeholder test and the registry CSV loader those rules are written on" | kept verbatim | rule sync `test_the_spine_row_vocabulary_is_one_home` (each one object across the checker, its text rules and the stage rules), `test_the_sn_scrapes_answer_by_value` (the scrape's values) |
| (stated once below every reader) | **now explicit**: "Each has this one home: the traceability check, its text rules and the stage rules hold no copy of their own, and no other kit script holds a copy of the -000 placeholder test (the release-checklist generator reads this one)" — the single-home obligation the disposition names, said as the observable it is rather than as bindings | rule sync `test_the_spine_row_vocabulary_is_one_home`, `test_the_cell_shape_rules_are_one_home` (the release-checklist generator's placeholder test is the vocabulary's) |
| "The module imports no sibling of the scripts directory, which is the package rule that keeps the scaffolder's import graph small." | kept verbatim | bootstrap `test_bootstrap_imports_only_the_common_package` (no module of the package imports a script) |
| "The need tier's draft-id reader is DELIBERATELY NOT HERE and the omission is part of the design: it was the tenth duplicate of the same pair, but its body is a delegation to the spine carrier, which this package may not import, so both former holders bind the carrier's function directly under the same local name and the wrapper disappears rather than relocating." | **"The need tier's draft-id reader is deliberately not part of it: that reader belongs to the spine carrier, which this package may not import."** CUT, per the disposition: the history ("the tenth duplicate") and the bindings ("both former holders bind ... the wrapper disappears"). The design obligation (the reader's home and why) kept | rule sync `test_the_spine_row_vocabulary_is_one_home` (the draft-id reader the checker and the stage rules use is the carrier's); bootstrap's import test (the package imports no script) |
| "TWO ROW-WHOLE STATEMENTS OF THE SAME KIND ALSO LIVE HERE, and they arrived by a different route ...: neither was DUPLICATED by accident, both had exactly one home, and both had a reader that home could not serve." | **CUT** (refactor history, per the disposition); the two statements themselves kept in the next row | — |
| "The per-tier SCHEMA OF RECORD (the registry key table and its two halves) came down from the spine carrier and the TOML value and line emitter (a string, a value and a run of fields) came down from the work-item converter; both former holders now bind them, so every consumer is unmoved." | **"The same home holds the per-tier SCHEMA OF RECORD (the registry key table and its two halves) and the TOML value and line emitter (a string, a value and a run of fields); the spine carrier, the work-item converter and the scaffolder read them from here and restate neither."** CUT: "came down from", "both former holders now bind them" (history and bindings) | rule sync `test_the_toml_emitter_is_one_home` (the carrier's key tables, the converter's and the scaffolder's emitter: one object each) |
| "The reader is the scaffolder, which may import this package and NO other sibling" | kept, "the scaffolder may import this package and NO other sibling" (joined to the package-rule sentence) | bootstrap `test_bootstrap_imports_only_the_common_package` |
| "while those two lived in peer modules the scaffolder could only RESTATE them - ... - as DECLARED duplicates with rule-sync equality pins holding the restatements equal. Both pins are now deleted, because both copies are." | **CUT** (history, per the disposition); its observable, that the scaffolder restates neither, is in the "restate neither" clause above | (the one-home test above) |
| "The emitter move also settled a real disagreement ...: the scaffolder's copy escaped the backslash and the quote only, so a cell carrying a control character emitted a basic string the standard TOML reader then REFUSES to read back - a scaffolder writing a file it cannot parse." | **"The emitter escapes control characters as well as the backslash and the quote, so a cell carrying a control character is written as a string the standard TOML reader reads back unchanged."** The disposition's "TOML control-character escaping", as the observable; the history cut | `tests/test_wi_convert.py::test_the_toml_emitter_escapes_what_tomllib_must_read_back` |
| "NOT CLAIMED: that these are the only shared row rules. The -000 placeholder test has no other home: the release-checklist generator binds this one rather than holding a copy." | the disclaimer kept verbatim; the placeholder sentence folded into the one-home clause above ("the release-checklist generator reads this one") | rule sync `test_the_cell_shape_rules_are_one_home` |
| rationale: "The traceability check ENFORCES ... a false pass or a false failure AT A GATE - the exact failure class an adversarial review caught in the wild, the LLR-exemption copies differing on a whitespace-padded method." | kept, its words as before ("so every question either asks ... is asked twice, and a disagreement between the two is ...") | (argument) |
| rationale: "nine duplicated function bodies held equal by nine rule-sync equality pins. That is POLICY duplication, not plumbing" | the count history cut; "That is POLICY duplication, not plumbing" kept | (argument) |
| rationale: "Under the retired F5 rule a pin was the most a test could do: it could CONTAIN the drift and never remove it. The standing rule that replaced F5 is why the rules move to one home and the pins retire - drift made unrepresentable rather than detected, the declared-line precedent applied to the pair the census scored highest." | kept as the argument without the rule's history: "An equality pin between two copies can CONTAIN such drift and never remove it ...; one home makes the drift unrepresentable rather than detected" | (argument) |
| rationale: "The extraction also settled a divergence every one of those batteries was structurally blind to: the LLR-exemption set was a tuple in one copy and a set in the other ...; the one home is a frozen set, because a mutable closed vocabulary handed out by a shared kernel can be moved by any caller for every other reader in the process." | kept as argument: the pin's blindness ("a closed set held as a tuple in one copy and a set in the other compares equal as sets") and "The LLR-exemption set is immutable because a mutable closed vocabulary ..." | rule sync `test_the_llr_exemption_answers_by_value` (the type) |
| rationale: "Its OWN module rather than the shared package's work-registry module: ... (H-09) forbids." | kept verbatim but for "It is its OWN module rather than part of", "would grow" | (argument) |
| rationale: "Its component header names CMP-006 alone, and it is declared on the shared-kernel list because its readers span every component." | **"It is owned by CMP-006 and declared on the shared-kernel list, because its readers span every component."** The component-header placement cut (the disposition); the ownership said as LLR-181 and LLR-184 (re-accepted at the same sitting) say theirs | rule sync `test_the_row_vocabulary_is_a_declared_shared_kernel_module` (owned by CMP-006, on the list, readers in CMP-006 to CMP-009) |

**What the tests assert that the row no longer states (the brief's question).**
- `test_the_spine_row_vocabulary_is_one_home` asserts, besides the one-home
  identities the row states, that the checker's and the stage rules'
  draft-id readers are the spine carrier's function: the row now states that
  reader's home ("belongs to the spine carrier"), so the lines still drive a
  stated clause, not a binding.
- `test_the_toml_emitter_is_one_home` asserts identities only; each drives
  "the spine carrier, the work-item converter and the scaffolder read them
  from here and restate neither".
- `test_the_sn_scrapes_answer_by_value` ends with the spine carrier's
  section-as-state draft scrape battery (a Drafted heading's ids, -000
  excluded, reset at the next heading). The row states only where that reader
  lives, not its semantics, so those lines drive no clause of this row; the
  rest of the test drives the SN scrapes. **Reported, not deleted** (the
  brief): the battery belongs with whichever row states the carrier's draft
  scrape.
- `test_the_list_cell_split_is_one_home` and `test_the_one_line_clip_is_one_home`
  (in TC-193's evidence since before this slice) assert two more one-home
  rules of the same module (the semicolon list-cell split and the one-line
  clip) that neither the row nor TC-193 states; the row's NOT CLAIMED leaves
  room for them. Neither is changed (section 10).

**Row rule 3.** *Within SR-157 and SR-049:* one home for the cell rules the
checker (SR-157) and the stage derivation (SR-049) both read, so their
answers cannot differ; the emitter, the schema and the package boundary state
how that home is shared, nothing more of either SR. *TC-193 within LLR-197:*
each sentence now states a row clause (one home, the values, the escaping,
the scaffold's copy and the import boundary, the ownership); the draft-id
reader's binding is said as the row's "belongs to the spine carrier".

**Considered and kept.** "registry" (also a module stem): the English word.
"SN-Refs", "Status", "Phase": registry cells as vocabulary. "(H-09)": a
recorded constraint's label, not code.

**Tests added.** None: every clause the row keeps is driven by a test already
in TC-193's evidence.

**Case amended.** TC-193 `method`: "IDENTITY ... re-export" becomes ONE HOME,
the same checks stated as the single-home obligation; "both former holders of
the need tier's draft-id reader bind the carrier function each itself
imported" becomes "the need tier's draft-id reader the traceability check and
the stage rules use is the spine carrier's alone"; "an earlier review's
whitespace-padded case and the frozen-set TYPE" becomes "a whitespace-padded
method included, and the set is pinned immutable"; "the vocabulary's
component header names CMP-006" becomes "the vocabulary is owned by CMP-006".
The values, round-trip, scaffold and import-boundary checks are kept
(the disposition).

### LLR-185 (SR-139; TC-180) — amended: detail; TC-180 amended: method

The twenty-fifth sitting's line: "[MEANING] LLR-185 Detail,Rationale -> ...
Removes the declared dials from the declared derivation input set ... not
blessed because Detail still narrates Python parameter-passing mechanism
("passed IN as an argument rather than imported") instead of stating the
observable read-only and no-sibling-import contract (§0, §3)." Its
disposition: keep the input set without the dials; replace the final sentence
with the observable no-sibling-import and read-only obligation. The dials'
removal (slice 3's section 12.4, the operator's 2026-08-21 ruling) stands.

"Stage" below is `tests/test_kitlib_stage.py` (each test in TC-180's
evidence by node).

| Accepted clause (as re-sat at the twenty-fifth sitting) | Now | Driving test |
|---|---|---|
| title, and every sentence of the detail up to "It never writes." | kept verbatim (slice 3's table, section 12.4, maps each to its test) | stage, as slice 3's table |
| "It never writes." | kept, "It never writes, on any path" (TC-180's own words for what its test drives) | stage `test_READERS_NEVER_WRITE` |
| "The derivation is passed IN as an argument rather than imported, because the registry parse needs a sibling this package may not import." | **"and the carrier imports no sibling of the scripts directory."** The disposition's observable contract: the parameter-passing mechanism and the reason it gave (which named the parse's dependency, not an obligation) cut; the obligation it carried, the package boundary, kept | stage `test_the_module_imports_no_sibling` |
| rationale | unchanged (slice 3's, re-sat; the sitting raised nothing in it) | (argument) |

The read-only caching obligation the disposition names is the detail's
existing "The reader recomputes the fingerprint, returns the recorded record on
a match with no registry parse, and derives fresh IN MEMORY otherwise. It
never writes", driven by `test_the_fingerprint_FAST_PATH_actually_skips_the_derivation`,
`test_the_reader_returns_FRESH_values_when_an_input_changes_mid_process` and
`test_READERS_NEVER_WRITE`; it is kept as it was.

**Row rule 3.** *Within SR-139:* the carrier holds the derived stage SR-139
compares against; the package boundary states where it sits, nothing more of
the parent. *TC-180 within LLR-185:* THE PACKAGE RULE now states the no-sibling
import and the one-reader rule, both row clauses; nothing it states exceeds
the row.

**Considered and kept.** "DevStg-Below": a ladder label. "registry": the
word. docs/stage: a boundary file.

**Tests added.** None.

**Case amended.** TC-180 `method`: "its caller passing the derivation in"
removed from THE PACKAGE RULE (the disposition); the dial exclusion, the
format, the sentinel and the no-sibling-import checks are unchanged.

### LLR-206 (SR-183; TC-202, TC-203, TC-304) — amended: detail

The twenty-fifth sitting's line: "[MEANING] LLR-206 Detail -> ... Narrows
printing the three sanctioned remedies from "on a finding" to "on a growth
finding" ... not blessed because Detail still names a Python AST symbol
("orelse") and narrates traversal/flattening implementation mechanism ("walks
one function's body by recursive descent... not a flat walk of the syntax
tree... the parser nests it inside orelse") rather than contract voice (§0,
§3)." Its disposition: keep the growth-finding narrowing; remove the field
name; state the observable increments, an elif arm's flat 1 against an if
inside an else's 1 + nesting. The narrowing (slice 3's section 12.7) stands.

"Metric" below is `tests/test_check_complexity.py` (TC-202, tagged whole).

| Accepted clause (as re-sat at the twenty-fifth sitting) | Now | Driving test |
|---|---|---|
| "The cognitive score walks one function's body by recursive descent carrying a nesting level (not a flat walk of the syntax tree, which loses depth)" | **"The cognitive score of one function adds 1 + nesting for each [construct], where nesting is the depth at which it stands and the code inside each of them stands one level deeper"**: the traversal narration cut, its observable (the depth is kept, so a deeper construct costs more) stated | metric `test_nesting_increments_spec_my_method` (the spec's nested example, 9) |
| "adding 1 + nesting for each if, for, asynchronous for, while, except handler, conditional expression and match statement" | kept verbatim | metric `test_nesting_increments_spec_my_method`, `test_each_except_is_one_increment_however_many_types`, `test_ternary_is_one_increment_and_nests`, `test_match_is_one_increment_for_the_whole_switch`, `test_async_loops_and_nested_async_defs_score_like_their_plain_forms` |
| "1 flat for a real else, a nesting increment with no base increment for a nested function, asynchronous function or lambda, one per RUN of like operators inside a boolean operation, and 1 for a recursive call" | kept verbatim (commas now semicolons) | metric `test_else_is_plus_one_without_nesting`, `test_loop_else_is_plus_one`, `test_nested_def_is_charged_to_the_enclosing_function`, `test_lambda_nests_without_incrementing`, `test_boolean_operator_runs`, `test_direct_recursion_adds_one`, `test_method_recursion_through_self_adds_one` |
| "An elif chain is FLATTENED before descent: the parser nests it inside orelse, so a naive recursion both double-counts and over-nests every ladder." | **"Each elif arm of a ladder adds a flat 1, with no nesting increment, while an if written inside an else block is a nested if and adds 1 + nesting."** The field name and the parser narration cut; the observable increments stated, as the disposition asks | metric `test_elif_ladder_is_flat` (an if, two elif arms and an else: 4), `test_written_out_else_if_is_nested_not_flattened` (an if-else whose else holds an if-else: 5), `test_elif_body_still_nests_its_children` |
| every later sentence (the census, the command, the modes, the remedies on a growth finding, the standard library, the shipped and this repository's profiles, the arming) | kept verbatim | slice 3's table (section 5), unchanged |

The rationale is unchanged: it argues the pinned counting rules, the (path,
qualified name) key and the absent suppression token.

**Row rule 3.** *Within SR-183:* the counting rules are how the census
scores each function; stating the increments instead of the traversal claims
nothing more of SR-183. TC-202 (re-accepted at the twenty-fifth sitting)
already states the ladder and the written-out else-if ("an elif ladder of n
arms scores n ..., a written-out else:-if genuinely nests and scores strictly
more"), so no case moves.

**Considered and kept.** docs/stack.ini, docs/complexity-baseline: boundary
files. "DevStg": ladder labels. "census", "config": English words. "elif",
"else", "if": the Python constructs the metric scores, not kit code.

**Tests added.** None. **Case amended.** None.

## 7. Red first: the breakage runs

The behaviour existed, so each new or newly tagged test was proved by a
byte-exact breakage of one kit file (a registry, a template or a stack profile
where the clause is this repository's wiring), one test node, the file
restored in the same process and its digest checked (`git status` of the
broken files empty after each run). Each ran first as its test was written, in
a private copy of the tree, and again in this worktree over each family's
tests just before its commit; the second run's lines, ninety-four, each
`1 failed`. The three returned rows add no test (section 6), so they have no
line here.
| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-211 | pair redeclared | `test_the_system_pair_is_declared_once_and_the_frame_rules_read_that_one` | `AssertionError: assert ('operation', 'delivery') is ('operation', 'delivery')` | 1 failed in 0.55s |
| LLR-211 | key dropped | `test_the_system_pair_is_declared_once_and_the_frame_rules_read_that_one` | `AssertionError: assert 'system' in ('entity', 'direction', 'carries', 'status', 'absorbs', 'notes')` | 1 failed in 0.31s |
| LLR-211 | reader map | `test_the_system_key_and_its_column_map_both_ways` | `AssertionError: assert 'Systems' == 'System'` | 1 failed in 0.32s |
| LLR-211 | writer map | `test_the_system_key_and_its_column_map_both_ways` | `AssertionError: assert 'systems' == 'system'` | 1 failed in 0.33s |
| LLR-211 | live frame moved | `test_the_live_frames_system_cells_move_only_with_this_pin` | `AssertionError: assert {'B-01': 'ope...eration', ...} == {'B-01': 'ope...elivery', ...}` | 1 failed in 0.33s |
| LLR-212 | frame rules reads a file | `test_the_frame_rules_module_reads_no_file` | `AssertionError: assert [(93, 'open')] == []` | 1 failed in 0.33s |
| LLR-212 | schema judges system | `test_the_crossing_tiers_schema_judges_no_system_value` | `AssertionError: assert 'System' not in {'Direction': {'in', 'inout', 'out'}, 'System': {'delivery', 'operat...` | 1 failed in 0.35s |
| LLR-214 | gap module reads a file | `test_the_need_frame_gap_rules_module_reads_no_file` | `AssertionError: assert ['open'] == []` | 1 failed in 0.58s |
| LLR-215 | stk table | `test_the_stakeholder_tier_rides_its_own_table_and_columns` | `AssertionError: assert 'stakeholders' == 'stakeholder'` | 1 failed in 0.43s |
| LLR-215 | refs column | `test_the_stakeholder_tier_rides_its_own_table_and_columns` | `AssertionError: assert 'StakeholderRefs' == 'Stakeholder-Refs'` | 1 failed in 0.32s |
| LLR-215 | refs not a list | `test_the_stakeholder_tier_rides_its_own_table_and_columns` | `AssertionError: assert 'Stakeholder-Refs' in {'Assumption-Refs', 'Boundary-Refs', 'BridgedBy', 'Constrains'...` | 1 failed in 0.33s |
| LLR-215 | party column | `test_the_stakeholder_tier_rides_its_own_table_and_columns` | `AssertionError: assert 'Parties' == 'Party'` | 1 failed in 0.33s |
| LLR-215 | space unwatermarked | `test_the_stakeholder_space_is_watermarked_live_and_in_the_template` | `AssertionError: assert 'STK' in ('ASSET', 'B', 'CMP', 'DA', 'DP', 'EXT', ...)` | 1 failed in 0.37s |
| LLR-215 | live mark line | `test_the_stakeholder_space_is_watermarked_live_and_in_the_template` | `assert None` | 1 failed in 0.37s |
| LLR-215 | template mark line | `test_the_stakeholder_space_is_watermarked_live_and_in_the_template` | `assert None` | 1 failed in 0.34s |
| LLR-215 | floor stakeholders shrink to one | `test_the_live_registries_carry_more_than_the_template_example` | `assert 1 > 1` | 1 failed in 0.71s |
| LLR-217 | source column | `test_the_source_cell_is_the_need_tiers_source_column` | `AssertionError: assert 'Sources' == 'Source'` | 1 failed in 0.50s |
| LLR-217 | read per entry | `test_each_source_document_is_read_once_through_the_one_anchor_reader` | `assert ['a.md', 'a.md', 'b.md'] == ['a.md', 'b.md']` | 1 failed in 0.44s |
| LLR-217 | own anchor reader | `test_each_source_document_is_read_once_through_the_one_anchor_reader` | `assert [] == ['a.md', 'b.md']` | 1 failed in 0.39s |
| LLR-217 | split on refs | `test_a_source_cell_splits_on_semicolons_only` | `AssertionError: assert ['docs/origin...tes', 'v2.md'] == ['docs/origin...notes, v2.md']` | 1 failed in 0.29s |
| LLR-217 | process doc | `test_the_written_provenance_rule_lists_the_source_cell_as_a_pointer` | `assert "pointer columns ('TestRefs', 'Evidence', a need's 'source')" in '# Development Process (template)\n...` | 1 failed in 0.31s |
| LLR-217 | pointer note | `test_the_written_provenance_rule_lists_the_source_cell_as_a_pointer` | `assert "'TestRefs',\n# 'Evidence', a need's 'source'" in '#!/usr/bin/env python3\n"""Spine-row TEXT rules a...` | 1 failed in 0.29s |
| LLR-217 | need form reads why | `test_the_need_form_check_reads_the_need_cell_alone` | `AssertionError: assert [('SN-001', '...s/status.md')] == []` | 1 failed in 0.29s |
| LLR-218 | sur table | `test_the_two_tiers_ride_their_own_tables_keys_and_list_columns` | `AssertionError: assert 'surrogates' == 'surrogate'` | 1 failed in 0.29s |
| LLR-218 | emulates not a list | `test_the_two_tiers_ride_their_own_tables_keys_and_list_columns` | `assert 'Emulates' in {'Assumption-Refs', 'Boundary-Refs', 'BridgedBy', 'Constrains', 'Consumers', 'DA-Refs'...` | 1 failed in 0.27s |
| LLR-218 | template example off entity | `test_the_template_ships_every_key_on_its_example_rows` | `AssertionError: assert ({'description...me', 'status'} == {'description...me', 'status'}` | 1 failed in 0.29s |
| LLR-218 | template drops a key | `test_the_template_ships_every_key_on_its_example_rows` | `AssertionError: assert ({'accepted_ri...bstacle', ...} == {'accepted_ri...bstacle', ...}` | 1 failed in 0.27s |
| LLR-218 | inventory drops it | `test_every_scaffold_receives_the_registry_and_its_layout_names_it` | `AssertionError: assert 'registries/a...template.toml' == 'registries/a...template.toml'` | 1 failed in 0.31s |
| LLR-218 | layout drops it | `test_every_scaffold_receives_the_registry_and_its_layout_names_it` | `assert None` | 1 failed in 0.59s |
| LLR-218 | floor surrogates shrink to one | `test_the_live_registries_carry_more_than_the_template_example` | `assert 1 > 1` | 1 failed in 0.74s |
| LLR-218 | floor assumptions shrink to one | `test_the_live_registries_carry_more_than_the_template_example` | `assert 1 > 1` | 1 failed in 0.65s |
| LLR-221 | every landing must be emulated | `test_a_fidelity_assumption_with_one_emulated_landing_among_several_passes` | `assert (['assumption...ers for'], []) == ([], [])` | 1 failed in 0.35s |
| LLR-222 | da refs column | `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells` | `AssertionError: assert 'DARefs' == 'DA-Refs'` | 1 failed in 0.32s |
| LLR-222 | siblings not a list | `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells` | `AssertionError: assert {'DA-Refs', 'Delivered-With'} <= {'Assumption-...DA-Refs', ...}` | 1 failed in 0.32s |
| LLR-222 | waiver second key | `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells` | `assert ['coincident'...rface_waiver'] == ['coincident']` | 1 failed in 0.35s |
| LLR-222 | if tier drops waiver | `test_the_requirements_citation_keys_map_to_their_columns_and_list_cells` | `AssertionError: assert 'coincident' in ('owner', 'requestors', 'consumers', 'channel', 'data', 'rationale',...` | 1 failed in 0.34s |
| LLR-222 | siblings traced | `test_the_joint_delivery_argument_is_accepted_content_and_citations_traced` | `AssertionError: assert {'Coincident'...livered-With'} <= frozenset({'A...ionale', ...})` | 1 failed in 0.35s |
| LLR-222 | citations untraced | `test_the_joint_delivery_argument_is_accepted_content_and_citations_traced` | `AssertionError: assert 'DA-Refs' in frozenset({'Aspect', 'Boundary-Refs', 'Constrains', 'Hat-Refs', 'Lifecy...` | 1 failed in 0.35s |
| LLR-224 | the example requirement ships no form | `test_the_form_key_is_the_form_column_and_ships_on_the_example_requirement` | `AssertionError: assert None in ('interface', 'assumption', 'cross-cutting')` | 1 failed in 0.57s |
| LLR-224 | the checker drops the tier's integrity list | `test_the_checker_routes_a_bad_form_to_the_floor_and_the_rest_to_the_warn_pipe` | `assert 0 == 1` | 1 failed in 0.44s |
| LLR-225 | a falsifier classed traced | `test_every_other_assumption_and_surrogate_cell_is_accepted_content` | `assert 'traced' == 'accepted'` | 1 failed in 0.32s |
| LLR-225 | the reference's table drops Form | `test_the_reference_split_table_lists_each_new_cell_in_its_class` | `assert ({'DA-Refs'} <= {'Aspect', 'Boundary-Refs', 'Constrains', 'DA-Refs', 'Hat-Refs', 'Lifecycle', ...} a...` | 1 failed in 0.30s |
| LLR-225 | the reference's residual drops the mediation | `test_the_reference_split_table_lists_each_new_cell_in_its_class` | `assert ''Mediates'' in " is accepted content through the residual � a\nstakeholder's 'Name', 'Description' ...` | 1 failed in 0.29s |
| LLR-225 | Form in neither declared half (tagged) | `test_spine_cell_split_classifies_every_shipped_column` | `assert not {'Form'}` | 1 failed in 0.50s |
| LLR-226 | the mediation cell carried as a list | `test_a_mediation_holds_one_entity_id` | `AssertionError: assert 'Mediates' not in {'Assumption-Refs', 'Boundary-Refs', 'BridgedBy', 'Constrains', 'C...` | 1 failed in 0.36s |
| LLR-226 | the mediation cell classed traced | `test_a_mediation_is_accepted_content_of_the_entity_row` | `AssertionError: assert frozenset({'Mediates'}) == frozenset()` | 1 failed in 0.36s |
| LLR-226 | the agreed-party rule reads the mediation | `test_a_mediation_is_read_by_its_own_rule_and_the_reach_check_alone` | `assert {('assumption...er.py', None)} == {('assumption...er.py', None)}` | 1 failed in 1.61s |
| LLR-227 | any accepted stakeholder releases the held lines | `test_the_reach_lines_wait_for_a_stakeholder_agreed_with_a_party` | `AssertionError: assert ['1 reach lin...to list them'] == ['assumption ... unreachable']` | 1 failed in 0.36s |
| LLR-228 | the checker drops the tier's advisories from the warn pipe | `test_the_checker_routes_a_bad_form_to_the_floor_and_the_rest_to_the_warn_pipe` | `assert 0 == 1` | 1 failed in 0.44s |
| LLR-229 | the schema check drops its evidence rule | `test_the_verifies_rule_is_a_conditional_rule_beside_the_evidence_rule` | `assert (1 == 2)` | 1 failed in 0.42s |
| LLR-230 | a case placed in its first phase only | `test_a_case_citing_requirements_of_two_phases_sits_in_both` | `AssertionError: assert ['5'] == ['5', '6']` | 1 failed in 0.41s |
| LLR-231 | the report's metric table drops the evidence counts | `test_the_report_metric_table_carries_both_evidence_counts` | `AssertionError: assert ['/ Orphans /...ndings` | 0 |'] == ['| Test case...idence | 2 |'] | 1 failed in 0.41s |
| LLR-232 | the sample size not a whole-number column | `test_the_declaration_cells_are_a_list_and_two_whole_numbers` | `AssertionError: assert '5' == 5` | 1 failed in 0.34s |
| LLR-232 | the inputs cell not a list column | `test_the_declaration_cells_are_a_list_and_two_whole_numbers` | `AssertionError: assert 'docs/a.md;SR-001' == ['docs/a.md', 'SR-001']` | 1 failed in 0.36s |
| LLR-232 | the carrier reads a nested table | `test_the_carrier_refuses_a_sampling_model_written_as_a_nested_table` | `Failed: DID NOT RAISE SystemExit` | 1 failed in 0.39s |
| LLR-101 | one emitter writes its svg role by hand | `test_a2_every_emitted_svg_takes_its_role_from_its_own_body` | `assert ('role="{' in '\'<svg class="ctxsvg" viewBox="0 0 {:.0f} {:.0f}" style="{}" \'\n        \'preserveAs...` | 1 failed in 0.32s |
| LLR-101 | the drill's descend containers lose their tab stop (a role=img layer with no name of its own) | `test_a2_no_focusable_node_sits_inside_a_children_presentational_svg` | `assert False` | 1 failed in 0.70s |
| LLR-102 | the dark theme's accent token set to a phase accent | `test_u5_no_phase_accent_equals_the_emitted_accent_token_in_either_theme` | `assert not ({'#0369a1', '#134e4a', '#1e40af', '#4d7c0f', '#7e22ce', '#991b1b', ...} & {'#4f46e5', '#7e22ce'})` | 1 failed in 0.31s |
| LLR-113 | a sixth fill vocabulary declared in the render primitives but not swept | `test_a3_the_painted_vocabulary_sweep_covers_every_declared_fill_vocabulary` | `AssertionError: assert {frozenset({'..., '#9a3412'})} == {frozenset({'..., '#9a3412'})}` | 1 failed in 0.32s |
| LLR-113 | the drill's work-item label drops its status glyph | `test_a3_status_glyph_pairs_every_status_fill` | `assert 'W' in {'\u21e5', '\u2297', '\u2298', '\u25cb', '\u25cc', '\u25cf', ...}` | 1 failed in 0.74s |
| LLR-113 | the flat work-item graph's id label drops its status glyph | `test_a3_flat_dag_fallback_also_prefixes_the_status_glyph` | `assert 'W' in {'\u21e5', '\u2297', '\u2298', '\u25cb', '\u25cc', '\u25cf', ...}` | 1 failed in 0.70s |
| LLR-113 | the page template carries a hand copy of the tier colour map | `test_a3_the_page_template_holds_no_copy_of_the_detail_badge_maps` | `assert not <re.Match object; span=(8, 15), match='#4338ca'>` | 1 failed in 0.25s |
| LLR-116 | the headline token declared at 14 px | `test_t7_node_type_tokens_are_the_one_declared_type_table` | `AssertionError: assert {'nlabel': 12...'nhead': 14.0} == {'nlabel': 12..., 'nhead': 13}` | 1 failed in 0.94s |
| LLR-116 | the page emits a headline size the type table does not declare | `test_t7_node_type_tokens_are_the_one_declared_type_table` | `AssertionError: assert {'nlabel': 12...'nhead': 14.0} == {'nlabel': 12...'nhead': 13.0}` | 1 failed in 0.73s |
| LLR-116 | the architecture drill's scroll region loses its cue | `test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue` | `assert None` | 1 failed in 3.32s |
| LLR-116 | the cue is no longer revealed on actual overflow | `test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue` | `assert '.scrollcue.cued { display:block; }' in '<!doctype html>\n<html lang="en"><head><meta charset="utf-8...` | 1 failed in 3.03s |
| LLR-116 | the view region stops scrolling | `test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue` | `assert '.view { overflow:auto;' in '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n<meta na...` | 1 failed in 3.20s |
| LLR-116 | the page stops marking an overflowing region's cue | `test_t7_every_svg_scrolls_in_a_region_led_by_the_scroll_cue` | `assert "cue.classList.toggle('cued', over)" in '<!doctype html>\n<html lang="en"><head><meta charset="utf-8...` | 1 failed in 3.13s |
| LLR-057 | the When view stamps a clock into its output | `test_when_view_is_deterministic_and_check_stable` | `AssertionError: assert (0 == 0 and 'already up to date' in 'gen_trajectory: wrote PROJECT_STATE.html\n')` | 1 failed in 1.04s |
| LLR-057 | the freshness check passes stale output | `test_the_freshness_check_trips_on_a_stale_polished_page` | `assert 0 == 1` | 1 failed in 1.13s |
| LLR-057 | the tiering threshold moves up (4 phases no longer tier) | `test_when_view_tiers_by_phase_above_threshold` | `assert 'Tiered roadmap: 4 phase(s), 4 workstream(s)' in '<!doctype html>\n<html lang="en"><head><meta chars...` | 1 failed in 0.75s |
| LLR-057 | the tiering threshold moves down (2 workstreams tier) | `test_when_view_below_thresholds_returns_none_flat_dag` | `assert 'class="drill"' not in '<!doctype h...dy></html>\n'` | 1 failed in 0.90s |
| LLR-057 | the drill controller loads a remote script | `test_the_polished_decomposition_page_is_self_contained` | `assert ('http://' not in '<!doctype h...dy></html>\n'` | 1 failed in 0.76s |
| LLR-057 | the polish style leaks into a below-threshold page | `test_a_repo_below_the_tiering_thresholds_renders_byte_identically_without_polish` | `assert b'.block.hl' not in b'<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n<meta name="vie...` | 1 failed in 0.68s |
| LLR-200 | the diagram stops defining its own arrow markers | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert 'id="ctxarrow"' in '<svg class="ctxsvg" viewBox="0 0 900 320" style="width:100%;max-width:900px;min-...` | 1 failed in 0.70s |
| LLR-200 | a party's crossings share one lane | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert 52.0 != 52.0` | 1 failed in 0.68s |
| LLR-200 | a party's card no longer spans its lanes | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert (26.0 < 52.0 and (26.0 + 52.0) > 126.0)` | 1 failed in 0.68s |
| LLR-200 | the system card moves onto the parties' side | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert 160.0 > (150.0 + 214.0)` | 1 failed in 0.69s |
| LLR-200 | the relationship bows toward the system | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert 640.0 < 150.0` | 1 failed in 0.68s |
| LLR-200 | the parties table drops the description cell | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert 'The team that adopts the package.' in '</svg></div></div>\n<div class="legend"><span><i class="ctxk...` | 1 failed in 0.71s |
| LLR-200 | the crossings table drops the carries cell | `test_the_context_view_spans_a_partys_card_over_its_lanes_and_tables_every_cell` | `assert 'adopter feedback' in '</svg></div></div>\n<div class="legend"><span><i class="ctxkey sys"></i>the s...` | 1 failed in 0.69s |
| LLR-043 | the .gemini copies are no longer compared | `test_check_agents_compares_each_of_the_three_agent_dirs` | `assert (0 == 1)` | 1 failed in 0.30s |
| LLR-043 | the drift finding drops its one-command fix | `test_check_agents_drift_names_the_one_command_fix` | `assert 'bootstrap.py --dest . --sync' in 'gen_skills_index: STALE - per-agent skill copy(ies) drifted from ...` | 1 failed in 0.40s |
| LLR-043 | the harness step stops running the drift check | `test_skills_sync_is_a_harness_step_and_a_no_op_without_the_generator` | `assert ['D:\\ai-temp...lls_index.py'] == ['D:\\ai-temp...check-agents']` | 1 failed in 0.21s |
| LLR-043 | the scaffold step runs a command instead of a no-op | `test_skills_sync_is_a_harness_step_and_a_no_op_without_the_generator` | `AssertionError: assert ['D:\\rt1028\...check-agents'] == ['-c', 'pass']` | 1 failed in 0.20s |
| LLR-043 | the pre-commit floor drops the step (its comments still name it) | `test_the_pre_commit_floor_runs_the_skills_sync_step` | `assert 'skills-sync' in ['okf', 'trajectory-map', 'status-map', 'open-items', 'component-view', 'cli-refere...` | 1 failed in 0.21s |
| LLR-193 | sh drops the POSIX venv layout | `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub[live]` | `assert ['.venv/Scrip... Python 3.11'] == ['.venv/bin/p... Python 3.11']` | 1 failed in 0.68s |
| LLR-193 | sh drops the Windows-created venv layout | `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub[live]` | `assert ['.venv/bin/p... Python 3.11'] == ['.venv/bin/p... Python 3.11']` | 1 failed in 0.63s |
| LLR-193 | sh skips the runnability probe (found taken as usable) | `test_sh_tries_both_venv_layouts_then_path_and_rejects_a_store_alias_stub[live]` | `assert ['.venv/bin/p... Python 3.11'] == ['.venv/bin/p... Python 3.11']` | 1 failed in 0.55s |
| LLR-193 | cmd drops the POSIX venv layout | `test_cmd_tries_both_venv_layouts_then_python_then_the_py_launcher[live]` | `assert ['.venv\\Scri... Python 3.11'] == ['.venv\\Scri... Python 3.11']` | 1 failed in 0.54s |
| LLR-241 | the assumption tier loses its empty default | `test_a_stage_caller_passing_none_of_the_three_tiers_reads_them_as_empty` | `TypeError: 'NoneType' object is not iterable` | 1 failed in 0.34s |
| LLR-241 | the stakeholder tier loses its empty default | `test_a_stage_caller_passing_none_of_the_three_tiers_reads_them_as_empty` | `TypeError: 'NoneType' object is not iterable` | 1 failed in 0.25s |
| LLR-251 | template declares speaks_for on a live hat (comment dropped) | `test_the_shipped_template_shows_speaks_for_on_one_commented_example_only` | `assert 0 == 1` | 1 failed in 0.48s |
| LLR-251 | the checker imports the roster loader | `test_the_checker_reads_the_roster_itself_and_imports_no_roster_loader` | `assert 'hats' not in {'absolute_terms', 'agent_common', 'arch_interfaces', 'argparse', 'assumption_rules', ...` | 1 failed in 0.37s |
<!-- fig: cmd="python D:/rt1028/s4/breakage.py D:/rt1028/s4/break_A.json (and _B, _C, _D)" rev="each family's tree before its commit" -->

## 8. The held rows: a clause the code does not do (for the coordinator's ruling)

The brief: where the code does not do what a clause says, stop and report it,
never cut it. Each row below is left exactly as accepted, so it stays on the
standing list and owes nothing yet. Each has a drafted rewrite outside the
repository (the code names scrubbed, every other word kept, the stale clause
kept as written), and the tests its other undriven clauses need (LLR-220 needs none), each with its
breakage run red in a private copy of the tree (scratch, outside the
repository: `D:/rt1028/s4/audit/LLR-NNN.draft.json`, `.test.py`,
`.draft.break.json` and `.draft.break.out.txt`, with this evidence in
`.stop.md`). No drafted test landed: each waits for its row's ruling, as slice
3's did. Each proposal below is a meaning change the sitting would judge, or a
code change; the call is the coordinator's or the operator's.

*Ruled 2026-12-05: each row is now corrected to the code (LLR-086 to option
(a), LLR-110 to "Thirteen"), its drafted tests landed; section 13. The
entries below are the evidence as it stood when the rows were held.*

In brief:

| Row | The clause | What the code does | Proposed |
|---|---|---|---|
| LLR-051 (SR-168; TC-051) | the Process tab's panel 2 is "the resume-loop panel", panel 3 "slices -> phase -> stage" | panel 2 is the station cycle (the case's own test asserts the resume loop is absent); panel 3 is "Slices -> phase -> the checks" | the two panels as they ship |
| LLR-086 (SR-169; TC-088) | the render "bounds the visible top level" by the declared top-view bound | the render states the bound in its caption; the right-sizing rule (LLR-049's) enforces it | "states the declared bound (the right-sizing rule enforces it)", or the case names that rule's test |
| LLR-099 (SR-054; TC-102) | How-SW collapses only above the component threshold ('>3') and stays flat at or below | How-SW collapses whenever a component contains a module (two components collapse) | the containment trigger, or the code gains the '>3' floor |
| LLR-110 (SR-053; TC-115) | "Fourteen CSS tokens" | thirteen since WI-701 removed one | "Thirteen", or the count dropped |
| LLR-119 (SR-054; TC-124) | the full string's homes are the block's title, aria-label and data-summary | title and aria-label carry the id; only data-summary carries the string | the homes it has, or the code gives the block the string's title |
| LLR-216 (SR-189; TC-215) | "Vacuous when the needs file declares no stakeholder table" | a need citing a stakeholder still fails with no table (SR-189's acceptance has the same wording) | the vacuity narrowed to needs citing none |
| LLR-220 (SR-191, SR-192; TC-218) | the assumptions registry's first copy is "never seeded earlier" than its acceptance commit | a seed after scaffolding copies the live registry | the clause scoped to records signed before the registry existed, or the seed skips it |

### LLR-051 (SR-168; TC-051) — HELD: two panel clauses are stale

**The clauses.** Detail: "(2) the resume-loop panel (the managed agent_loop flow with its escalation edges)" and "(3) the slices -> phase -> stage panel derived from the WI registry".

**The evidence in the code.**
- Panel 2 is no longer the resume loop. `project-trajectory/scripts/rendering/traj_panels.py` renders "The station cycle" as panel 2 (WI-389's concurrency-v2 flow). The case's own evidence test asserts the old panel is GONE: `tests/test_traj_panels.py:257-258` (`test_process_tab_renders_three_panels_from_live_data`): `assert "The resume loop" not in text` and `assert "Page the operator" not in text`, and `:244` asserts "The station cycle" is present.
- Panel 3 is titled "Slices → phase → the checks" (`tests/test_traj_panels.py:245`; re-keyed at WI-498 slice 5 onto the commit and gate checks), not "slices -> phase -> stage". It still joins the WI registry (`test_process_wi_counts_join_work_items`).

**Proposed.** (2) becomes "the station-cycle panel (the station flow the coordinator runs, with its handback outcomes)", and (3) "the slices -> phase -> checks panel derived from the WI registry (docs/work/), stating the commit and gate checks". A MEANING change (the row would describe the panels that ship); the coordinator's or operator's to rule. Until then the row stays as accepted.

**Draft.** `LLR-051.draft.json`: the detail with only rule 1 applied (`build_html` → "the state view's page assembly"; "agent_loop flow" → "resume-loop flow"; "--check unchanged" → "the freshness check unchanged") and both stale clauses kept as written. No case amendment drafted (TC-051 names `--check`; scrub it with the row when ruled).

**Other clauses, driven:** registered tab with nav button and section (`test_process_tab_renders_three_panels_from_live_data`), panel 1's live counts and stage highlight (`test_process_current_stage_highlight_follows_docs_stage`), link-outs resolve (`test_process_link_outs_prefer_the_scaffolded_docs`, `test_meta_process_tab_smoke`), data-less byte-identical (`test_process_tab_omitted_and_byte_identical_without_stage`), deterministic and the freshness check passing fresh and tripping stale (`test_process_tab_is_byte_deterministic_and_check_stable`).

**Drafted test for the undriven clause "fully self-contained":** `test_the_process_tab_is_self_contained_with_relative_link_outs` in `tests/test_traj_panels.py` (slow; drafted in scratch as `LLR-051.test.py`, tagged TC-051). Breakage: the tab pulls a remote stylesheet — red (`LLR-051.draft.break.json`, `.draft.break.out.txt`). If it lands, TC-051's method must state it (lesson (a)): "the tab references no remote resource, script or stylesheet, and its link-outs are relative paths".

**Not drivable as written:** "bounded in-view restatement only where no single doc states the relationship" — an authoring rule for the panel's prose, not an observable a test reads; flagged for the ruling.

### LLR-086 (SR-169; TC-088) — HELD: the render states the top-view bound but does not enforce it

**The clause.** Detail: "bounds the visible top level by TOP_VIEW_MAX".

**The evidence in the code.**
- The render does not bound anything: `project-trajectory/scripts/rendering/traj_views.py:957-968` only writes the caption "Top view: N item(s) — … bounded at {TOP_VIEW_MAX}"; in the render the constant appears only there and in a comment (`:691`), so no render path caps the item count.
- The bound is enforced elsewhere, as a check finding: `project-trajectory/scripts/arch_components.py:408-418` (the How-SW top-view right-sizing rule, `len(view["inventory"]) > TOP_VIEW_MAX and view["count"] > TOP_VIEW_MAX` → "exceeds the bound of …; declare CMP-### components …"), which is LLR-049's rule, not this row's.
- TC-088's evidence holds no test of the bound: `test_tier_column_honors_declared_width_bound` is about the tier column's width bound (LLR-057's), not the top-view count; `test_how_sw_collapses_above_component_threshold` asserts "Top view: 4 item".

**Proposed.** Either (a) "… and states the declared top-view bound on the visible top level (the right-sizing rule enforces it)" — a MEANING change (the render states, a sibling rule bounds), or (b) the reading that "bounds" means the hierarchy is held within the bound by the right-sizing finding, in which case the case must name a test of that finding (it lives under LLR-049's case today). The coordinator's call. Until then the row stays as accepted.

**Draft.** `LLR-086.draft.json`: `TOP_VIEW_MAX` → "the declared top-view bound", the clause otherwise as written. No case amendment drafted.

**Other clauses:** "Tiers component containment to modules" — the descent to modules was not asserted by any TC-088 test (the collapse test checks the four component blocks only). Drafted `test_each_component_block_descends_to_the_modules_it_contains` in `tests/test_traj_views.py` (slow; drafted in scratch as `LLR-086.test.py`, tagged TC-088): each component's descend layer holds exactly the modules it contains. Breakage: a component's layer drops its own modules — red (`LLR-086.draft.break.json`, `.draft.break.out.txt`). TC-088's expected already states "descend to modules". "Uncontained inventories retain the flat view" — `test_no_cmp_renders_flat_view_byte_identical`.

### LLR-099 (SR-054; TC-102) — HELD

**The clause.** "a view whose scale EARNS tiering — a bundle spanning more
than 3 OKF types, a module set above the component threshold (the LLR-052
'>3' rule) — renders START-COLLAPSED as the shared type-tiered drill, one
block per type or container, rather than a flat wall of nodes; at or below
the threshold it stays flat." The How-SW half ("a module set above the
component threshold ... at or below the threshold it stays flat") is not
what the code does.

**The code.** How-SW collapses whenever any component contains a module;
there is no count threshold on that side.
- `project-trajectory/scripts/rendering/traj_views.py:800-817`
  (`sw_containment`): "or None when no `CMP-###` component contains an
  arch-map module"; it returns None only when the component top view has no
  top-level roots, whatever their count.
- `project-trajectory/scripts/gen_trajectory.py:975-979`: "when a CMP layer
  contains modules, the How-SW panel becomes the containerized top view
  (<= TOP_VIEW_MAX items, expandable); otherwise it keeps today's flat
  graph/table". The only number on that path is the top view's upper bound
  (`arch_components.py:50`, ten items), not a '>3' floor.
- `tests/test_traj_views.py:641` `test_how_sw_containerizes_when_components_contain_modules`:
  two top-level components render the collapsed drill ("Top view: 2
  item"). Under the row's '>3' rule that view would stay flat.
- TC-102's How-SW test (`test_how_sw_collapses_above_component_threshold`)
  asserts only the four-component direction, so nothing red-flags the
  mismatch; TC-102's method ("the How-SW view collapses above the component
  threshold on the same rule") carries the same reading.

The Knowledge and What halves hold: Knowledge tiers above 3 OKF types and
stays flat at or below (`rendering/traj_panels.py:241`, `if len(groups) <=
3`), What start-collapses above 3 SNs and stays flat at or below
(`rendering/traj_views.py`, the icicle's SN count; TC-102's two What tests).

**Proposed.** "a bundle spanning more than 3 OKF types, or (How-SW) a
component layer that contains modules, renders START-COLLAPSED ...; a bundle
of at most 3 types, or a module set no component contains, stays flat." A
MEANING CHANGE (the How-SW trigger becomes containment, not a count above
3). SR-054's "start-collapsed per the greater-than-3 rule" is the parent's
wording; whether How-SW's containment trigger satisfies it (a module set
that earns components is past the flat scale) or the code should gain the
'>3' floor is the coordinator's call. TC-102's How-SW sentence moves with
whichever way the row goes.

**Everything else in the row.** The draft (`LLR-099.draft.json`) keeps the
stale clause as written and scrubs the one code name pair:
"reusing _drill_layer_svg/_render_drill" now "reusing the shared drill's
layer emitter and renderer". Clause drivers (TC-102's evidence):
- Knowledge above 3 types collapses: `test_traj_panels.py::test_knowledge_graph_collapses_above_type_threshold`.
- Knowledge at or below 3 stays flat: **to be newly tagged**
  `test_traj_panels.py::test_knowledge_graph_stays_flat_at_or_below_type_threshold`
  (TC-102 already states it; its evidence lacks the test). Draft in
  `LLR-099.test.py`; breakage (`LLR-099.draft.break.json`): the Knowledge
  flat branch never taken (`if len(groups) <= 3:` to `< 1`) — red. Note: the
  fixture spans 2 types, so the test drives "stays flat below", not the
  exact boundary at 3 (a `<= 2` breakage stays green).
- How-SW above: `test_traj_views.py::test_how_sw_collapses_above_component_threshold`.
- What above 3 SNs, no leaf cell in the opening layer, descend-on-click:
  `test_t2_what_icicle_starts_collapsed_above_the_sn_threshold`; at or
  below, flat and byte-identical: `test_t2_small_spine_keeps_the_flat_icicle`.
- "reusing the shared drill ... single-sourced": the What test's
  drill/descend attribute assertions and the Knowledge test's drill class.
- SCOPE and rationale: no behaviour beyond the above (perceptual residue;
  history of the depth-cap rejection).

### LLR-110 (SR-053; TC-115) — HELD

**The clause.** "Fourteen CSS tokens plus SVG_RX name one step per role for
stroke-width, opacity and corner radius".

**The code.** The stylesheet declares thirteen such tokens, not fourteen:
`--w-hair --w-node --w-line --w-emph` (4), `--o-wash --o-dim --o-soft
--o-muted --o-full` (5), `--r-chip --r-ctl --r-card --r-pill` (4).
- `project-trajectory/scripts/gen_trajectory.py:387-400` (the page
  template's token block; measured: the set of `--w-`/`--o-`/`--r-`
  declarations in the template is those thirteen).
- History: WI-310 (`18355b227`) declared fourteen, with `--o-ghost:.35`
  among the opacities; WI-701 (`500be4c9d`, "Clear TC-055's cross-family T5
  findings with one de-emphasis token") removed `--o-ghost`. The row was
  not amended.
- TC-115's tests hold the thirteen (`tests/test_traj_render.py`
  `WEIGHT_TOKENS`, each defined exactly once), but nothing asserts the
  count, so the stale "Fourteen" went unnoticed.

**Proposed.** "Thirteen CSS tokens plus the declared SVG corner-radius
scale name one step per role ...". A correction of a stated count: the
coordinator rules whether that is a meaning change (the obligation "one
declared step per role" is unchanged; the count is what the code says
since WI-701). Alternative: drop the count ("The declared CSS tokens plus
...").

**Everything else in the row.** The draft (`LLR-110.draft.json`) keeps
"Fourteen" as written and scrubs `SVG_RX` (twice): "plus the declared SVG
corner-radius scale" and "That scale is enforced against both". Clause
drivers (TC-115's evidence):
- every emitted stroke-width, opacity (stroke-opacity under the opacity
  scale) and border-radius resolves to a declared token, over paint
  surfaces only: `test_u3_every_weight_value_resolves_to_a_declared_token`.
- the rx scale enforced against the source literals and every render:
  `test_u3_svg_corner_radii_match_the_declared_scale`.
- the count: **drafted** `test_u3_the_declared_weight_tokens_are_exactly_the_role_scales`
  (`LLR-110.test.py`): the stylesheet's declared token set equals the role
  scales, thirteen in all. Breakage (`LLR-110.draft.break.json`): a
  fourteenth opacity token declared outside the scales — red. Against the
  accepted "Fourteen" it would assert 13 and contradict the row, which is
  why it waits for the ruling.
- "near-duplicates merged into the role's step": the resolve-to-a-token
  test (a raw value fails) — the merge itself is history.
- rationale: history and reasons (the measured drift before WI-310).

If the ruling keeps the count, TC-115 needs no amendment for the drafted
test beyond stating it: "assert the declared token set is exactly the role
scales (thirteen)". If the count is dropped, the test drops its `== 13`
line and keeps the set equality.

### LLR-119 (SR-054; TC-124) — HELD

**The clause.** "the full string keeps its homes in the block's title,
aria-label and data-summary." (the end of the DELIBERATELY NOT sentence)

**The code.** A drill block's title and aria-label carry its id, not the
full string; only data-summary carries the whole sub-label.
- `project-trajectory/scripts/rendering/traj_render.py:965-972` (the drill
  layer emitter): a descend block's `aria-label` is "Descend into " + the
  block's label (the id).
- `traj_render.py:1013-1018`: the block's `<title>` is
  `b.get("title", b["label"])`; the What drill's SN blocks set no title, so
  it is the id.
- `traj_render.py:996-997`: `data-summary` is the block's whole sub-label.
- Measured on TC-124's fixture (SN-001 with the 138-character need): the
  block reads `aria-label="Descend into SN-001"`, `<title>SN-001</title>`,
  `data-summary="A team can drop the kit ... the tooling."`. The need's
  other homes in the page are the icicle cell's `<title>` ("SN-001 — <need>")
  and the detail panel's data (`archDetails`), not the block.
- The test that names the clause asserts only `_LONG_NEED in text`
  (`tests/test_traj_views.py:1697`, `test_t4_a_sentence_length_sub_label_wraps_and_ellipsizes`,
  whose comment repeats "<title>, aria-label, data-summary"): the string
  anywhere in the page, which the icicle cell satisfies.

**Proposed.** "the full string keeps its home in the block's data-summary
(the detail panel's source) and in the page's detail data." A MEANING
CHANGE (two of three named homes do not exist). The alternative, a code
change giving the block a full-string title, is the coordinator's or
operator's call (it touches T4's perceptual residue under LLR-055/TC-055).

**Everything else in the row.** The draft (`LLR-119.draft.json`) keeps the
clause as written and scrubs: `row_h` now "the block's row height";
`_NEXT_WORK_TITLE` ("the declared bound _NEXT_WORK_TITLE caps") now "the
declared bound caps"; rationale `MAX_TIER_COL` now "the declared column
bound". Clause drivers (all TC-124's evidence):
- no ink outside its block, every drill block of the emitted document,
  declared widths and font sizes, entities as one glyph:
  `test_t4_no_block_label_renders_outside_its_own_box`.
- the fit: a second line broken on a word, then an ellipsis, three lines the
  ceiling: `test_t4_a_sentence_length_sub_label_wraps_and_ellipsizes`,
  `test_fit_lines_breaks_on_words_then_ellipsizes`.
- a sub-label that fits renders byte-identically on the two-line grid:
  `test_t4_a_short_sub_label_keeps_the_two_line_grid`.
- next-work title whole, not budgeted: `test_t4_next_work_title_is_not_budgeted_by_character_count`;
  the bound caps one item's height and discloses through a native details
  cut at a word, rejoining continuously: `test_t4_an_over_bound_next_work_title_discloses_operably`.
- the part of the held clause that holds (data-summary): **drafted**
  `test_t4_a_truncated_block_keeps_the_whole_need_in_its_summary`
  (`LLR-119.test.py`; breakage in `LLR-119.draft.break.json`: the summary
  cut to 40 characters — red). If the ruling keeps title and aria-label as
  homes (a code change), the drafted test grows those two assertions.
- rationale: the 172 px column bound, the rejected fixed budget, native
  details, the 320-row measurement — reasons and history.

### LLR-216 (SR-189; TC-215) — HELD

**The clause.** "Vacuous when the needs file declares no stakeholder table."

**The code.** The stakeholder rule is vacuous only for the advisory: with no
stakeholder declared it advises nothing, but a need that CITES a stakeholder
still fails naming it, table or no table.
- `project-trajectory/scripts/frame_rules.py:205-208` (its own docstring:
  "VACUOUS when the needs file declares no stakeholder ... nothing is
  advised. A need that CITES a stakeholder is still held to the list, so a
  reference written before its row fails naming both.")
- `frame_rules.py:219-232`: the failure for an undeclared reference is
  computed for every need whatever `declared` holds; only the advisory is
  guarded by `if declared and not cited`.
- `tests/test_stakeholders.py::test_a_need_citing_a_stakeholder_with_no_list_at_all_fails_naming_it`
  (TC-215's module) asserts exactly that failure. TC-215's text does not
  state it ("A needs file with no stakeholder table produces none of
  these", driven by a test that also drops the reference).

**Proposed.** "Vacuous when the needs file declares no stakeholder table and
no need cites one: with no table, a need naming no stakeholder raises no
advisory, while a need citing a stakeholder still fails naming it." A
MEANING CHANGE (narrows the vacuity to what the code does). The same tension
sits in the parent: SR-189's acceptance ends "a project declaring no
stakeholder list is vacuous", and TC-215 would state the citing-need failure
only after the coordinator rules which way the row and the SR go (the code,
or the clause).

**Everything else in the row.** The draft (`LLR-216.draft.json`) keeps the
stale clause as written and scrubs the code names (`stakeholder_findings(...)`
now "The stakeholder rule, over the needs, the stakeholders and the
entities"; STK_REQUIRED now "its required cells"; `--strict-schema` now
"the strict schema run"). Clause drivers, all in `test_stakeholders` (slow,
TC-215 whole) unless noted:
- returns failures and advisories; missing required cell; undeclared STK id;
  undeclared party EXT id; composed into the frame class (fails
  `--strict`, not only the schema run); status outside the vocabulary not
  among them but the integrity floor's; a need naming no stakeholder an
  advisory — the existing scaffold tests (`..._missing_a_required_cell_...`,
  `..._citing_an_undeclared_stakeholder_...`, `..._party_naming_an_undeclared_entity_...`,
  `..._status_outside_the_vocabulary_is_one_integrity_finding`,
  `..._citing_no_stakeholder_is_one_advisory_and_never_fails`).
- **undriven, drafted** (`LLR-216.test.py`, kept out of the patch):
  - "split on ';'": `test_a_stakeholder_reference_cell_splits_on_semicolons_only`
    (`STK-01;STK-09` fails on STK-09 alone; `STK-01,STK-01` is one entry and
    fails); breakage: the frame rules' entry split bound to the general id
    split — red (`LLR-216.draft.break.json`, output in
    `LLR-216.draft.break.out.txt`).
  - "loaded by their own id column, so their status never mixes with the
    needs' draft state": `test_stakeholder_rows_load_by_their_own_id_column_apart_from_the_needs`
    (the live needs file: its stakeholder rows read as stakeholders alone,
    none read as a need); breakage: the stakeholder table name pointed at the
    need table — red.
  Both pass green in the copy. Their home once ruled: `tests/test_stakeholders.py`
  (module tagged TC-215 whole; it would need `RULES = load_script("frame_rules")`
  and `ROOT` from conftest), and TC-215 then states them.

### LLR-220 (SR-191, SR-192; TC-218) — HELD

**The clause.** "The first copy is written only in that acceptance commit,
never seeded earlier, so the unanchored-record rule never reads the registry
as missing from its record."

**The code.** A seed copies every snapshotted registry that is live,
the assumptions registry included, and every fresh scaffold ships that
registry (the scaffold inventory holds it unconditionally). So on any project
seeding its record after scaffolding, the first copy is the seed's, not an
acceptance commit's.
- `project-trajectory/scripts/baseline_snapshot.py:1326-1340`
  (`_seed_targets` returns the whole snapshotted set: "the seed blesses the
  whole tree, once"); `:1290-1314` copies each live registry of that set.
- `baseline_snapshot.py:279-282` scopes the "not seeded early" claim to "a
  record signed before the registry existed"; `:296-302` (the first-copy
  exception) excuses the registry's ABSENCE from a record while no live row
  claims acceptance; it does not stop a seed writing it.
- `tests/test_baseline_snapshot.py::test_a_reseed_records_every_registry_it_copied`
  removes the registry before seeding precisely so the seed does not copy it.
- Run in the copy (a throwaway test, deleted after): a seed on the test
  tree with the registry live recorded it among the copied registries and
  wrote its copy (`COPIED True True`).

**Proposed.** "The first copy is written by the act that first records the
registry: on a record signed before the registry existed, only the
acceptance commit that accepts its first row, never an earlier refresh; and
while no live row claims acceptance, the unanchored-record rule does not
read the registry's absence from such a record as a hole." A MEANING CHANGE
(scopes "never seeded earlier" to records that predate the registry, and
states the absence excuse the code actually implements). Alternatively the
coordinator may rule the seed should skip the registry (a code change).

**Everything else in the row.** All other clauses are driven by
`tests/test_baseline_snapshot.py::test_an_assumption_tier_row_is_accepted_only_inside_the_acceptance_act`
(TC-218, parametrized DA/SUR): the snapshot-tier and act-pair membership,
the compared copy and its drift, the lane refusal at the merge slot, the act
in its own commit, no unanchored finding before the first acceptance. The
draft (`LLR-220.draft.json`) keeps the stale clause and scrubs the code
names (SNAPSHOTTED now "the acceptance record's snapshotted registries",
SNAPSHOT_TIERS "its compared tiers", ACCEPTANCE_ACT_CSVS "the acceptance
act's registry pairs"). No test drafted: nothing else is undriven. TC-218
needs no amendment for the draft (it names no code); its "Before the first
acceptance the registry has no copy" holds on the test's record, signed
before the registry.

## 9. The standing list by tier, before and after

The traceability check's standing list (`row_text_gate.standing_findings` over
the working tree, counted by tier, class and cell):

| Tier | At the base `494d57a95`: rows / tokens | Classes (source / name) | Cells | Now: rows / tokens | Classes | Cells |
|---|---:|---|---|---:|---|---|
| SN, SR, IF, CMP | 0 / 0 | — | — | 0 / 0 | — | — |
| LLR | 87 / 326 | 30 / 296 | detail 318, rationale 7, title 1 | **57 / 238** | 21 / 217 | detail 231, rationale 6, title 1 |
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts ." rev="494d57a95 (before); b86ccce0a (now)" -->

The thirty rewritten rows carried 88 tokens and none is on the list now. What
stays from this slice's list is the seven held rows (11 tokens: LLR-051 1,
LLR-086 1, LLR-099 2, LLR-110 1, LLR-119 2, LLR-216 2, LLR-220 2); the rest
are slice 5's rows and D6's re-cuts (LLR-050, LLR-157, LLR-159, WI-1104's) and
LLR-187 (WI-1105's). The count fell at each commit: 326 at the base, 300 after
the frame rows, 271 after the assumption-tier rows, 250 after the state-view
rows, 238 after the four singletons; the returned rows carried none.
`trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exited 0 before every commit, and the hook's `row-text-no-code` step read `ok`
on each. At the tip: `WARNING (advisory): ... +228 more no-code advisory(ies)
in the report (238 in all)`, `Traceability: SN=31 SR=141 LLR=388 TC=466
orphans=0 integrity=0 verified-mechanized=134 verified-demonstrated=7
verified-vouched=0 budgets=4 budget-findings=0 components=4
component-findings=0 interfaces=241 interface-findings=0 ac-advisories=1
paraphrase-advisories=1`, and `check_trajectory: clean (1105 work item(s), 981
done (89%), 37 cancelled, graph acyclic).`
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="b86ccce0a" -->

## 10. The tests run

`-n 6`, `--basetemp` under `D:/rt1028/s4/`. Each commit ran every module
holding the tests of the cases verifying its rows (the evidence modules of
every case naming one of them), the modules it added tests to, and the four
whole-tree modules (import layers, the size and complexity ratchets, dogfood
sync); the final union ran those and the plan's section 10.2 list together
over the last tree.

- `beca368d8` (the frame rows): assumption rules, the assumptions registry,
  frame system, policy one-home, rule sync, stakeholders and trace rules with
  the four: `425 passed, 1 skipped in 95.41s (0:01:35)`.
- `f5afc55c2` (the assumption-tier rows): assumption rules, cell classes,
  derive stage, evidence partition, trace coherence and the trajectory staged
  modules with the four: `392 passed, 1 skipped in 103.90s (0:01:43)`.
- `3872dd3f3` (the state-view rows): frame context, the trajectory graph, its
  render and render sweeps, and the trajectory views with the four:
  `216 passed, 1 skipped in 65.65s (0:01:05)`.
- `262b737ee` (the four singletons): derive stage, hats, the launcher
  interpreter, skills sync and trace hats with the four: `269 passed, 1
  skipped in 59.28s`.
- `b86ccce0a` (the three returned rows): bootstrap, the complexity checker and
  its command line, the kitlib stage, policy one-home, rule sync, step path
  trigger and the work-item converter with the four: `369 passed, 1 skipped in
  114.48s (0:01:54)`.
- The final union at `b86ccce0a`, forty-nine modules: every module above, the
  plan's section 10.2 list (mapping purpose and its command line, bootstrap,
  dogfood sync, kit-path invariant, profile, RESYNC pack, trace, trace rules,
  trace interfaces, contract home, check harness, pre-commit hook, text then
  act, prompts, rule sync, decomposition rubric, guardrails payload), the
  stage ladder, both no-code modules and the smoke budget: `1633 passed, 3 skipped in
  543.21s (0:09:03)`.
- `check_docs.py --root .`: `check_docs: OK - 3854 doc(s), 3905 intra-repo
  link(s), 0 broken.` (with this record in the tree).
- `run_menu.py smoke`, once, with this record in the tree over `b86ccce0a`:
  exit 0; the console's no-code line `... +228 more no-code advisory(ies) in
  the report (238 in all)`; `Traceability: SN=31 SR=141 LLR=388 TC=466
  orphans=0 integrity=0 ... components=4 component-findings=0 interfaces=241
  interface-findings=0 ac-advisories=1 paraphrase-advisories=1`;
  `check_trajectory: clean (1105 work item(s), 981 done (89%), 37 cancelled,
  graph acyclic).`; `check_docs: OK - 3854 doc(s), 3905 intra-repo link(s), 0
  broken.`; `check_resync: OK, no shipped path changed (base
  494d57a95d862b1915030eba0b957d61e7c99369)`; the tier `4333 passed, 3
  skipped, 15 warnings in 125.16s (0:02:05)` (membership 4336, from the
  base's 4319, under `max-tests = 4405`: no re-stamp) and the report-only CPU
  line (`smoke budget: CPU 829.8 s vs 540 s cpu-seconds; wall 126.2 s vs 600 s
  wall-seconds; meter windows-job; 24 logical CPUs -> OVER`), which the checks
  do not fail on. The record's commit adds only this file.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="each commit's tree, as named; the union at b86ccce0a" -->
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="b86ccce0a" -->

## 11. Found, not fixed, and for the coordinator

1. **The seven held rows** (section 8): a ruling on each before its rewrite
   can land. Each draft keeps the stale clause as written; with a ruling,
   applying one is a text edit, the tests already drafted, and the cases that
   follow (TC-051, TC-088, TC-102, TC-115, TC-124, TC-215 and TC-218 as each
   ruling reaches them). LLR-216's stale vacuity is SR-189's acceptance
   wording too, so its ruling may reach the parent. *Ruled 2026-12-05 and
   applied (section 13).*
2. **"Accepted" read as the acceptance family, kept verbatim, not held.**
   LLR-214 ("reads only Accepted stakeholder rows") and LLR-227 ("the parties
   of its Accepted stakeholders"): the code reads a stakeholder that is
   Accepted or Founded (the status above it; the gap advisory's own docstring
   says so, and SR-195 defines an agreed stakeholder as either). The clause's
   point, that a Drafted stakeholder is not read, holds. If the sitting reads
   "Accepted" as that one status, both rows return; the new LLR-227 test
   already drives the Founded case. *Ruled 2026-12-05: both corrected to
   "agreed" (Accepted or Founded), section 13.8.*
3. **Readings kept, a sitting may raise:**
   - LLR-226's "its one reader is the reach check": besides its declaration
     and the carrier's maps, the mediation rule reads the cell to validate it;
     the new test shows those two readers and no third. Read as the one reader
     of its meaning; TC-223 says the same.
   - LLR-217 keeps a clause that the source cell is named in the checker's own
     pointer-column note, a code comment; a text check now drives it. Cutting
     it would remove an accepted clause, which is the coordinator's.
   - LLR-057's "a data-less repo renders byte-identically" is read as a
     repository below the tiering thresholds (the new test renders one against
     its stored page and finds no polish).
   - LLR-241's "as the acceptance-level test pins for the existing ones" named
     a test; it now states the comparison that test pins ("compared
     case-normalized as the existing tiers' tables are").
   - LLR-193's "NOT DISCHARGED" residual is kept with only its code names
     removed: true at this base, and an absence no test can drive.
   - LLR-251 keeps "the traceability check cannot import the roster's loader,
     so its own read of the roster also returns the speaks-for map": an
     import boundary stated as the row's obligation, driven by a new test.
   - LLR-200's rationale says "a seventh section of the views module": prose
     about where the view lives, no module named; unchanged (the row's detail
     alone is amended).
4. **LLR-197: what its tests assert beyond the row** (section 6): the SN
   scrape test's closing battery pins the spine carrier's section-as-state
   draft scrape, which the row now places but does not describe; and TC-193's
   evidence names two tests (the semicolon list-cell split and the one-line
   clip, each one home in the same module) that neither the row nor the case
   states, the row's NOT CLAIMED leaving room for them. Reported, not deleted
   or untagged: stating them in TC-193 would make the case exceed its row.
   *Ruled 2026-12-05: untagged and split out of TC-193's evidence, section
   13.9.*
5. **Cases that state more than their rows, before this slice:** TC-045's
   "selecting the codex agent populates its skills directory" (SR-112's, not
   LLR-043's; kept, its test tagged); TC-057's expected "the widest member
   label + a fixed padding" (its test checks only the bound and the narrower
   column; kept as accepted).
6. **Cases still naming code, not amended** (no clause of a touched row needed
   them, and the standing list does not judge cases): TC-105, TC-114, TC-125,
   TC-227 and TC-441. Each moves only with its row. (The held rows' TC-115
   and TC-124 were listed here; section 13 amended both, and review round 1
   put their `parameters` into contract terms, section 14.)
7. **Breakages that are blocks, not lines:** the dogfood floor test's (a count
   floor has no one-line breakage): the live stakeholder, surrogate and
   assumption rows each cut to one.
8. **One new test reads kit source:** LLR-101's svg-role test walks every
   place the emitters write an svg; an emitter that built its tag without the
   string format the walk keys on would escape it.
9. **LLR-193's detail holds backslashes** (a Windows path); the scratch cell
   writer refuses them, so that cell was written with the registry's own
   escapes and re-parsed equal.
10. **Two non-gating warnings at the commits, both the base's.** The duplicate
    census reads 3 groups, 3 copies, 37 lines against the stamped 2, 2, 32
    (no kit source changed here). The trajectory check warns that each amended
    design row moved an accepted cell while its Hat-Refs stayed put; this
    slice's rewrites keep each row's substance, so its perspective record
    stands.
11. **How-SW below the right-sizing bound, with no component (ruling 3).** A
    How-SW module set of 4 to 10 modules that no component contains stays
    flat: the How-SW view start-collapses only on containment (LLR-099 now
    says so), and the right-sizing rule asks for components only above ten
    (LLR-049). SR-054's "every view whose element count exceeds the declared
    threshold starts collapsed" does not excuse that band. Found, not fixed:
    for a later code row.
12. **TC-088's evidence names a test of another row's clause.**
    `test_tier_column_honors_declared_width_bound` drives the tier column's
    width bound (LLR-057's, under TC-057), no clause of LLR-086; TC-088's old
    method named it as "top-width-bound cases". *Closed in review round 1:
    the TC-088 tag removed, its TC-057 tag kept (section 14, finding 2).*

## 12. Rows amended, acts owed, and the sitting's size

*As at `b86ccce0a`, before the coordinator's rulings; section 13.11 gives
the list and the size now.*

- **Amended, `Accepted`, now drifting** (text only; the evidence cells the tags
  regenerate are traced and owe nothing):
  - design rows (33): LLR-211, LLR-212, LLR-214, LLR-215, LLR-217, LLR-218,
    LLR-221, LLR-222, LLR-224, LLR-225, LLR-226, LLR-227, LLR-228, LLR-229,
    LLR-230, LLR-231, LLR-232, LLR-101, LLR-105, LLR-109, LLR-113, LLR-116,
    LLR-057, LLR-200, LLR-043, LLR-241, LLR-251, LLR-185 and LLR-206
    (`detail`); LLR-102, LLR-120, LLR-193 and LLR-197 (`detail`,
    `rationale`);
  - test cases (26): TC-045, TC-180, TC-188, TC-193, TC-196, TC-212, TC-214,
    TC-215, TC-216, TC-217, TC-219, TC-220, TC-221, TC-222, TC-223, TC-224,
    TC-225, TC-226, TC-228, TC-236 and TC-245 (`method`); TC-108 (`method`,
    `parameters`); TC-057 (`method`, `expected`); TC-104, TC-118 and TC-121
    (`method`, `expected`, `parameters`).

  Owed: each one's re-acceptance (the amendment act), to automated
  adjudication. `docs/ratify/CURRENT.md` lists twenty-six chains, all
  "waiting for automated adjudication": SR-049, SR-052, SR-053, SR-054,
  SR-112, SR-139, SR-157, SR-160, SR-168, SR-183, SR-187, SR-188, SR-189,
  SR-190, SR-191, SR-192, SR-193, SR-194, SR-195, SR-196, SR-197, SR-198,
  SR-204, SR-211, SR-213 and SR-214 (SR-049, SR-139, SR-157 and SR-183 carry
  the three returned rows). No SR is amended.
- **WI-1108's five owed rows:** LLR-197 with TC-193, LLR-185 with TC-180, and
  LLR-206 are rewritten to the verdict's dispositions (section 6); each owes
  its re-acceptance with the rest.
- **Not amended:** the seven held rows (section 8) and their cases; every
  other row. No id was minted; the watermark did not move. No status moved,
  no snapshot taken, no decision record written, and no Deliverable, spec
  move or log fragment (D8).

**The sitting's size.** The amendment brief's evidence for these fifty-nine
rows, assembled by the amendment brief's own assembler over this tree, is
133,736 characters (the rows' before and after 122,115, the tier questions
8,243, the identity lines 2,628, the rest 750), and the amendment template
14,667: about 148K, under the 400K ceiling. The seven held rows, once ruled
and amended with the cases their rulings reach (TC-051, TC-088, TC-102,
TC-115, TC-124, TC-215 and TC-218, TC-215 already in this sitting), would add
about 27K at this sitting's 2.1K an entry.
<!-- fig: cmd="amendment_brief.amendment_values('.', {'Adjudicates': <the 33 design rows and 26 cases>}), each value's length; wc -c project-trajectory/prompts/adjudicate-amendment.template.md" rev="b86ccce0a" -->

## 13. The coordinator's rulings (2026-12-05)

Given on sections 8 and 11 over `b805b6051`; applied in `905f1359a`. **Each
corrected row below is a MEANING change the sitting judges**, said per row, and
so is SR-189's acceptance. Each amended row went before its audit whole again:
every clause of title, detail and rationale is tied to a test its verifying
case names; every new or newly tagged test is red by a one-line breakage
(section 13.10); every case whose text must state a clause is amended, and the
code names in the cells it edits are scrubbed (the cells it left alone were not
scanned here: section 14, finding 1). No kit source changed. SN-044's acceptance ("A need naming no
stakeholder, or one that is not declared, is reported") already agrees with
ruling 6, so no need is touched.

In each table the left column quotes the accepted clause; "kept verbatim" and
"kept, X now Y" read as in sections 2 to 6; **bold** marks the ruled change.
Every new cell was scanned by the no-code rule as its tier (no token) and by
the hand scan of section 1.

### 13.1 LLR-051: to the code (ruling 1)

**LLR-051** (SR-168; TC-051) — amended: detail, rationale (new); TC-051
amended: method, expected. **MEANING: panel 2 is the station-cycle panel and
panel 3 slices -> phase -> the checks, as they ship; the restatement bound
moves to the rationale as design intent.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Process reference tab" | unchanged | — |
| "Renders the Process tab as a fully self-contained conditional panel" | kept verbatim | **new** `tests/test_traj_panels.py::test_the_process_tab_is_self_contained_with_relative_link_outs` (no remote resource, script or stylesheet; relative link-outs); `::test_process_tab_omitted_and_byte_identical_without_stage` (conditional) |
| "registered in build_html (the Knowledge-tab pattern: nav button + section id=process)" | kept, "the state view's page assembly" | `::test_process_tab_renders_three_panels_from_live_data` |
| "(1) the artifact-lifecycle x stage panel derived from the live registries + docs/stage (current-stage highlight; per-tier counts from the spine)" | kept verbatim | `::test_process_tab_renders_three_panels_from_live_data`, `::test_process_current_stage_highlight_follows_docs_stage` |
| "(2) the resume-loop panel (the managed agent_loop flow with its escalation edges)" | **"(2) the station-cycle panel"** | `::test_process_tab_renders_three_panels_from_live_data` (the station cycle present; the resume loop and its paging edge absent) |
| "(3) the slices -> phase -> stage panel derived from the WI registry (docs/work/)" | **"(3) the slices -> phase -> the checks panel derived from the WI registry (docs/work/)"** | the same test (the panel's title), `::test_process_wi_counts_join_work_items` |
| "links out to the process masters wherever a canonical home exists" | kept verbatim | `::test_process_link_outs_prefer_the_scaffolded_docs`, `::test_meta_process_tab_smoke` |
| "(bounded in-view restatement only where no single doc states the relationship)" | **moved, not cut, to the new rationale**: "Design intent for the tab's prose: bounded in-view restatement only where no single doc states the relationship; wherever one does, the tab links out to it instead." | (design intent: an authoring rule for the panel's prose, which no test reads) |
| "sorted inputs, no clocks" | kept verbatim | `::test_process_tab_is_byte_deterministic_and_check_stable` |
| "a data-less repo renders byte-identically" | kept verbatim | `::test_process_tab_omitted_and_byte_identical_without_stage` |
| "--check unchanged (the trajectory-map step)" | kept, "the freshness check unchanged" | `::test_process_tab_is_byte_deterministic_and_check_stable` (passes fresh, trips stale) |
| "Process-doc link-outs resolve" | kept verbatim | `::test_process_link_outs_prefer_the_scaffolded_docs` |
| "the tab is part of the generated project-state view, an output of the kit in operation read by the person (EXT-006) across B-09" | kept verbatim | (the row's place in the frame, the crossing it rides) |

*Row rule 3:* SR-168 asks the state view to show progress and next work; the
panels the tab carries are the design's, and the row now names the ones that
ship. *TC-051 within LLR-051:* its method now states the two panels, the
self-contained check and the freshness check (its `--check` scrubbed); its
expected adds "self-contained".

### 13.2 LLR-086: option (a) (ruling 2)

**LLR-086** (SR-169; TC-088) — amended: detail; TC-088 amended: method,
expected. **MEANING: the render states the declared top-view bound; the
right-sizing rule (LLR-049's) enforces it.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Tiered How-SW hierarchy" | unchanged | — |
| "Tiers component containment to modules" | kept verbatim | **landed** `tests/test_traj_views.py::test_each_component_block_descends_to_the_modules_it_contains` (each component's layer holds exactly its modules); `::test_how_sw_collapses_above_component_threshold` |
| "and bounds the visible top level by TOP_VIEW_MAX" | **"and states the declared top-view bound on the visible top level; the right-sizing rule (LLR-049's) enforces that bound"** | **new** `::test_the_how_sw_top_view_states_the_declared_bound` (the caption carries the declared bound's value); the enforcing half is LLR-049's, driven under TC-049 (`tests/test_trajectory_arch.py::test_top_view_over_bound_warns_plain_fails_strict`), which a case of this row's does not claim |
| "Uncontained inventories retain the flat view." | kept verbatim | `::test_no_cmp_renders_flat_view_byte_identical` |

*Row rule 3:* within SR-169 the top view's bound is the seam graph's legibility
floor; stating it on the view and enforcing it in the sibling rule asks nothing
more of SR-169. *TC-088 within LLR-086:* its method ("Run component-to-module
How-SW tier and top-width-bound cases") now states the descent, the caption
and the flat view; its expected drops "bounded component tiers" for "the top
view stating the declared bound". TC-088's evidence still names
`test_tier_column_honors_declared_width_bound`, a test of the tier column's
width bound (LLR-057's); it drives no clause of this row and was left tagged
(not ruled here; section 11, item 12) until review round 1 untagged it
(section 14).

### 13.3 LLR-099: to the code (ruling 3)

**LLR-099** (SR-054; TC-102) — amended: detail; TC-102 amended: method,
expected. **MEANING: How-SW start-collapses when a component layer contains
modules, not above a count; a module set no component contains stays flat.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title | unchanged | — |
| "a view whose scale EARNS tiering — a bundle spanning more than 3 OKF types" ... "(the LLR-052 '>3' rule)" ... "renders START-COLLAPSED as the shared type-tiered drill, one block per type or container, rather than a flat wall of nodes" | kept verbatim | `tests/test_traj_panels.py::test_knowledge_graph_collapses_above_type_threshold` |
| "a module set above the component threshold" | **"or a How-SW module set a component layer contains"** | **newly tagged** `tests/test_traj_views.py::test_how_sw_containerizes_when_components_contain_modules` (two top-level components collapse); `::test_how_sw_collapses_above_component_threshold` (four) |
| "at or below the threshold it stays flat" | **"a bundle of at most 3 types, a spine of at most 3 SNs, or a module set no component contains stays flat"** | **newly tagged** `tests/test_traj_panels.py::test_knowledge_graph_stays_flat_at_or_below_type_threshold`; `tests/test_traj_views.py::test_t2_small_spine_keeps_the_flat_icicle`; **newly tagged** `::test_no_cmp_renders_flat_view_byte_identical` |
| (the What icicle's threshold, implicit in "the threshold") | made explicit: "or a spine of more than 3 SNs" in the '>3' clause | `::test_t2_what_icicle_starts_collapsed_above_the_sn_threshold` |
| "Covers the Knowledge, How-SW and landing What views; the What icicle start-collapses to one block per SN with descend-on-click" | kept verbatim | the What test above |
| "reusing _drill_layer_svg/_render_drill so the interaction idiom is single-sourced" | kept, "the shared drill's layer emitter and renderer" | the What test's drill and descend attributes; the Knowledge test's drill class |
| SCOPE; rationale | unchanged | (perceptual residue; history of the depth-cap rejection) |

The Knowledge flat test's fixture spans two types, so it drives "stays flat
below", not the boundary at three (section 8's note). *Row rule 3:* SR-054
asks start-collapse "per the greater-than-3 rule"; for How-SW the row now
states containment, and the gap that leaves is recorded as found, not fixed
(section 11, item 11). *TC-102 within LLR-099:* its How-SW sentence now
follows the row (containment, two components as well as four, and the flat
view without it), its code names scrubbed ("the Knowledge view's tiering").

### 13.4 LLR-110: "Thirteen" (ruling 4)

**LLR-110** (SR-053; TC-115) — amended: detail; TC-115 amended: method.
**MEANING: the declared count, fourteen to thirteen (WI-701 retired one).**

| Accepted clause | Now | Driving test |
|---|---|---|
| "Fourteen CSS tokens plus SVG_RX name one step per role for stroke-width, opacity and corner radius" | **"Thirteen CSS tokens plus the declared SVG corner-radius scale ..."** | **landed** `tests/test_traj_render.py::test_u3_the_declared_weight_tokens_are_exactly_the_role_scales` (the declared set is exactly the role scales, thirteen) |
| "near-duplicates merged into the role's step, and every emitted value must resolve to a declared token" | kept verbatim | `::test_u3_every_weight_value_resolves_to_a_declared_token` |
| "stroke-opacity is checked under the opacity scale deliberately" | kept verbatim | the same test |
| "SVG_RX is enforced against both the source literals and every render" | kept, "That scale" | `::test_u3_svg_corner_radii_match_the_declared_scale` |
| SCOPE (paint surfaces only); rationale | unchanged | the resolve test's surfaces; (history) |

*TC-115 within LLR-110:* its method states the exact declared set, thirteen,
and its token globs and the scale's constant name are scrubbed.

### 13.5 LLR-119: to the code (ruling 5)

**LLR-119** (SR-054; TC-124) — amended: detail, rationale; TC-124 amended:
method. **MEANING: the full string's homes are the block's data-summary and
the page's detail data, not the block's title and aria-label.**

| Accepted clause | Now | Driving test |
|---|---|---|
| "the full string keeps its homes in the block's title, aria-label and data-summary" | **"the full string keeps its home in the block's data-summary (the detail panel's source) and in the page's detail data"** | **landed** `tests/test_traj_views.py::test_t4_a_truncated_block_keeps_the_whole_need_in_its_summary` (the truncated block's summary is the whole need, and so is the need's detail record) |
| "reusing the grid the id/name wrap idiom already proved fits row_h" | kept, "the block's row height" | `::test_t4_a_short_sub_label_keeps_the_two_line_grid` |
| "the declared bound _NEXT_WORK_TITLE caps ONE item's HEIGHT" | kept, "the declared bound" | `tests/test_traj_panels.py::test_t4_an_over_bound_next_work_title_discloses_operably` |
| rationale "right-sizing clamps at MAX_TIER_COL" | kept, "the declared column bound" | (reason) |
| every other clause | kept verbatim | as section 8 lists (all in TC-124's evidence) |

No code change: T4's perceptual residue stays LLR-055's. The sentence-length
test's comment, which repeated the three homes, now names the two.
*TC-124 within LLR-119:* "with the full string still reachable" now names the
two homes; "_NW_LONG" scrubbed.

### 13.6 LLR-216 and SR-189: to the code (ruling 6)

**LLR-216** (SR-189; TC-215) — amended: detail; TC-215 amended: method,
expected. **SR-189** — amended: acceptance_criteria (its requirement
untouched). **MEANING, both: the vacuity narrows to no stakeholder table and
no need citing one.**

| Accepted clause | Now | Driving test |
|---|---|---|
| "stakeholder_findings(sn_needs, stks, exts) returns (failures, advisories)" | kept, "The stakeholder rule, over the needs, the stakeholders and the entities, returns failures and advisories" | `tests/test_stakeholders.py` (TC-215 whole) |
| "A stakeholder missing any STK_REQUIRED cell (name, description, status)" | kept, "any of its required cells" | `::test_a_stakeholder_missing_a_required_cell_fails_naming_it` |
| "a need's stakeholder_refs entry, split on ';', naming an undeclared STK id" | kept verbatim | `::test_a_need_citing_an_undeclared_stakeholder_fails_naming_the_need`; **landed** `::test_a_stakeholder_reference_cell_splits_on_semicolons_only` |
| "a stakeholder party naming an undeclared EXT id" | kept verbatim | `::test_a_party_naming_an_undeclared_entity_fails_naming_the_stakeholder` |
| "composed into the frame class ... not only under --strict-schema" | kept, "the strict schema run" | the failing scaffold tests (the strict run, not the schema run) |
| "A stakeholder status outside the spine's closed vocabulary is not among them ..." | kept verbatim | `::test_a_status_outside_the_vocabulary_is_one_integrity_finding` |
| "A need naming no stakeholder is an advisory." | kept verbatim | `::test_a_need_citing_no_stakeholder_is_one_advisory_and_never_fails` |
| "Stakeholder rows are loaded by their own id column, so their status never mixes with the needs' draft state." | kept verbatim | **landed** `::test_stakeholder_rows_load_by_their_own_id_column_apart_from_the_needs` |
| "Vacuous when the needs file declares no stakeholder table." | **"Vacuous when the needs file declares no stakeholder table and no need cites one: with no table, a need naming no stakeholder raises no advisory, while a need citing a stakeholder still fails naming it."** | `::test_a_needs_file_with_no_stakeholder_table_produces_none_of_these`; `::test_a_need_citing_a_stakeholder_with_no_list_at_all_fails_naming_it` (each newly stated, each proved by breakage) |

SR-189's acceptance, its last clause: "a project declaring no stakeholder list
is vacuous" becomes **"a project declaring no stakeholder list, whose needs
cite none, is vacuous"**; every other word unchanged. *Row rule 3:* LLR-216's
vacuity is now exactly its parent's. *TC-215 within LLR-216 and SR-189:* its
method adds the ';' split, the live file's stakeholder rows read apart from the
needs, and the citing need failing with no table; its expected's last clause
follows SR-189.

### 13.7 LLR-220: to the code (ruling 7)

**LLR-220** (SR-191, SR-192; TC-218) — amended: detail; TC-218 amended:
method. **MEANING: "never seeded earlier" scoped to a record signed before the
registry existed; the absence excuse stated.**

| Accepted clause | Now | Driving test |
|---|---|---|
| "baseline_snapshot.SNAPSHOTTED gains the assumptions registry and SNAPSHOT_TIERS its two (path, id column) pairs" | kept, "The acceptance record's snapshotted registries gain ..., and its compared tiers the registry's two ..." | `tests/test_baseline_snapshot.py::test_an_assumption_tier_row_is_accepted_only_inside_the_acceptance_act` (both tiers) |
| "so an accepted assumption or surrogate is compared with its recorded copy like every other recorded row" | kept verbatim | the same test (the amended row is drift from its copy) |
| "acceptance_record.ACCEPTANCE_ACT_CSVS gains the same pairs: ... a lane's merge is refused ... the act that does accept one rides its own reviewed commit" | kept, "The acceptance act's registry pairs gain the same pairs" | the same test (the lane refused at the merge slot; the act in its own commit passes the mirror) |
| "The first copy is written only in that acceptance commit, never seeded earlier" | **"The first copy is written by the act that first records the registry: on a record signed before the registry existed, only the acceptance commit that accepts its first row, never an earlier refresh"** | the same test, **extended**: before the acceptance a refresh writes nothing and leaves the registry with no copy; the acceptance commit writes the first one |
| "so the unanchored-record rule never reads the registry as missing from its record" | **"and while no live row claims acceptance, the unanchored-record rule does not read the registry's absence from such a record as a hole"** | the same test (nothing reported before the acceptance; the hole reported once a row claims acceptance with no copy) |

A seed after scaffolding copies the live registry (section 8); the row now
claims nothing of a seed. *TC-218 within LLR-220:* one clause it states moved
("never an earlier refresh" is new), so its method adds "a refresh then writes
none"; nothing else.

### 13.8 LLR-214 and LLR-227: what the code reads (ruling 8)

**LLR-214** (SR-188; TC-214) and **LLR-227** (SR-195; TC-223) — amended:
detail; TC-214 amended: method, expected; TC-223 amended: method. **MEANING,
both: an agreed stakeholder is Accepted or Founded.**

| Accepted clause | Now | Driving test |
|---|---|---|
| LLR-214 "reads only Accepted stakeholder rows" | **"reads only agreed stakeholder rows: Accepted, or Founded, which reads above it"** | **new** `tests/test_assumption_rules.py::test_a_founded_stakeholder_is_read_as_an_accepted_one`; `::test_a_drafted_stakeholder_is_not_read` |
| LLR-214 "the party of one of its accepted stakeholders" | **"agreed"** | `::test_a_need_met_in_operation_with_no_operation_crossing_is_reported` |
| LLR-227 "the parties of its Accepted stakeholders" | **"the parties of its agreed stakeholders (Accepted, or Founded, which reads above it)"** | `::test_landing_on_the_served_needs_stakeholders_party_passes[Accepted]` and `[Founded]` (the Founded half proved by breakage) |
| LLR-227 "A served need with no party-bearing accepted stakeholder" | **"agreed"** | the module's unreachable test, as in section 3 |

Every other clause of both rows stands as sections 2 and 3 account for it.
*TC-214:* "A Drafted stakeholder is not read; a Founded one is read as an
Accepted one is", its expected "only agreed stakeholders (Accepted or
Founded) read". *TC-223:* the direct landing passes "the stakeholder Accepted
or Founded"; "agreed" in the unreachable sentence.

### 13.9 TC-193's evidence (ruling 9)

- `tests/test_rule_sync.py::test_the_list_cell_split_is_one_home` and
  `::test_the_one_line_clip_is_one_home`: the TC-193 tag removed; neither
  carried another, so both are **now untagged** tests, unchanged otherwise.
- `::test_the_sn_scrapes_answer_by_value` keeps its tag: TC-193 states the SN
  scrapes' values. Its closing battery (the spine carrier's section-as-state
  draft scrape) is **split out** whole into
  `::test_the_carrier_draft_scrape_reads_sections_as_state`, **untagged**.
- Evidence regenerated: TC-193 now names ten tests. No clause of LLR-197 or
  TC-193 changed.

### 13.10 Red first: the rulings' breakage runs

As section 7: one byte-exact replace in a kit file, one node, restored and its
digest checked (`git status` of the broken files clean after); run over the
committed tests, sixteen lines, each `1 failed`.

| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-051 | the Process tab pulls a remote stylesheet | `test_the_process_tab_is_self_contained_with_relative_link_outs` | `assert ('http://' not in ' class="pan...</li></ol>\n'` | 1 failed in 0.79s |
| LLR-086 | a component's layer drops the modules it contains | `test_each_component_block_descends_to_the_modules_it_contains` | `assert set() == {'mod_a'}` | 1 failed in 0.90s |
| LLR-086 | the caption states a bound one above the declared one | `test_the_how_sw_top_view_states_the_declared_bound` | `assert 'bounded at 10 ' in ' class="panel" role="tabpanel" aria-labelledby="tab-sw" hidden>\n<h2>Software a...` | 1 failed in 0.90s |
| LLR-099 | any bundle with a type tiers (Knowledge) | `test_knowledge_graph_stays_flat_at_or_below_type_threshold` | `assert ('<div class="drill" data-drill="know" data-root="know-2" data-root-crumb="Concepts"><nav class="cru...` | 1 failed in 0.38s |
| LLR-099 | How-SW gains the '>3' floor (two components stay flat) | `test_how_sw_containerizes_when_components_contain_modules` | `assert ('class="cmptree"' in ' class="panel" role="tabpanel" aria-labelledby="tab-sw" hidden>\n<h2>Software...` | 1 failed in 0.86s |
| LLR-099 | How-SW containerizes with no component | `test_no_cmp_renders_flat_view_byte_identical` | `assert b'class="cmptree"' not in b'<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n<meta nam...` | 1 failed in 0.85s |
| LLR-110 | a fourteenth weight token declared outside the role scales | `test_u3_the_declared_weight_tokens_are_exactly_the_role_scales` | `AssertionError: assert {'--o-dim', '...-o-wash', ...} == {'--o-dim', '...-r-card', ...}` | 1 failed in 0.32s |
| LLR-119 | the block summary carries a cut need | `test_t4_a_truncated_block_keeps_the_whole_need_in_its_summary` | `assert (<re.Match object; span=(182, 237), match='data-summary="A team can drop the kit into a new > and 'A...` | 1 failed in 0.86s |
| LLR-119 | the page's detail data carries a cut need | `test_t4_a_truncated_block_keeps_the_whole_need_in_its_summary` | `assert 'A team can drop the kit into a new or existing repo and get a working gated, requirement-traced pro...` | 1 failed in 0.84s |
| LLR-216 | the reference cell split on every separator | `test_a_stakeholder_reference_cell_splits_on_semicolons_only` | `assert (0 == 1)` | 1 failed in 0.34s |
| LLR-216 | stakeholders read from the need table | `test_stakeholder_rows_load_by_their_own_id_column_apart_from_the_needs` | `assert ([{'STK-ID': 'SN-001', 'Status': 'Accepted', 'Stakeholder-Refs': 'STK-02', 'Tags': 'templates;script...` | 1 failed in 0.34s |
| LLR-216 | with no table a need naming nobody is advised | `test_a_needs_file_with_no_stakeholder_table_produces_none_of_these` | `assert ['WARNING (ad...still wanted'] == []` | 1 failed in 7.81s |
| LLR-216 | with no table a citing need passes | `test_a_need_citing_a_stakeholder_with_no_list_at_all_fails_naming_it` | `assert []` | 1 failed in 7.86s |
| LLR-220 | a refresh copies every registry | `test_an_assumption_tier_row_is_accepted_only_inside_the_acceptance_act[DA-ID]` | `AssertionError: assert ['docs/archiv...ds.toml', ...] == []` | 1 failed in 12.42s |
| LLR-214 | a Founded stakeholder is not read | `test_a_founded_stakeholder_is_read_as_an_accepted_one` | `assert (0 == 1)` | 1 failed in 0.40s |
| LLR-227 | a Founded stakeholder's party is not read | `test_landing_on_the_served_needs_stakeholders_party_passes[Founded]` | `AssertionError: assert ['assumption ...ves (SN-001)'] == []` | 1 failed in 0.36s |
<!-- fig: cmd="python D:/rt1028/s4/breakage.py D:/rt1028/s4/r13/break_R.json" rev="905f1359a's tree" -->

### 13.11 The standing list, the tests run, and the acts owed now

**Standing list.** 238 tokens over 57 rows before the rulings, **227 over 50**
after (name 206, source 21; detail 221, rationale 5, title 1): the seven held
rows' 11 tokens are gone, and no row of this slice's list stands on it.
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts ." rev="905f1359a" -->

**Tests.** `-n 6`, `--basetemp` under `D:/rt1028/s4/`.
- `905f1359a`, before its commit: the three state-view modules and the
  render sweeps, stakeholders, dogfood sync, baseline snapshot, assumption
  rules, rule sync, bootstrap, the work-item converter, the trajectory
  architecture and evidence-join modules, with import layers and the two
  ratchets: `971 passed, 1 skipped, 15 warnings in 448.42s (0:07:28)`. The
  hook passed (`row-text-no-code` ok); its non-gating warnings were the base's
  duplicate census (3/3/37 against 2/2/32) and a readability note on the
  rule-sync module (boolean-literal call sites 2 to 3, from the split).
- `trace.py --root . --strict`: exit 0, `... +217 more no-code advisory(ies)
  in the report (227 in all)`, `Traceability: SN=31 SR=141 LLR=388 TC=466
  orphans=0 integrity=0 ...`; `check_trajectory.py --root . --strict`:
  `check_trajectory: clean (1105 work item(s), 981 done (89%), 37 cancelled,
  graph acyclic).`
- The final union at `905f1359a`, fifty-three modules (section 10's
  forty-nine plus baseline snapshot, stakeholders, the trajectory
  architecture and evidence-join modules): `2047 passed, 3 skipped, 15
  warnings in 1105.62s (0:18:25)`.
- `check_docs.py --root .`: `check_docs: OK - 3854 doc(s), 3905 intra-repo
  link(s), 0 broken.` (with this record in the tree).
- `run_menu.py smoke`, once, with this record in the tree over `905f1359a`:
  exit 0; `... +217 more no-code advisory(ies) in the report (227 in all)`;
  the `Traceability:` line as above; `check_trajectory: clean (1105 work
  item(s), 981 done (89%), 37 cancelled, graph acyclic).`; `check_docs: OK -
  3854 doc(s), 3905 intra-repo link(s), 0 broken.`; `check_resync: OK, no
  shipped path changed (base 494d57a95d862b1915030eba0b957d61e7c99369)`; the
  tier `4335 passed, 3 skipped, 15 warnings in 106.42s (0:01:46)` (membership
  4338, from section 10's 4336, under `max-tests = 4405`: no re-stamp) and the
  report-only CPU line (`smoke budget: CPU 777.0 s vs 540 s cpu-seconds; wall
  107.4 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`).
  The record's commit adds only this file.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="905f1359a" -->
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="905f1359a" -->

**Acts owed, replacing section 12's list** (each to automated adjudication;
text only):
- design rows (40): section 12's thirty-three, plus LLR-051 (`detail`,
  `rationale`), LLR-086, LLR-099, LLR-110, LLR-216 and LLR-220 (`detail`),
  LLR-119 (`detail`, `rationale`); LLR-214 and LLR-227 were already among
  them.
- system requirement (1): **SR-189** (`acceptance_criteria`).
- test cases (32): section 12's twenty-six, plus TC-051 (`method`,
  `expected`), TC-088 (`method`, `expected`), TC-102 (`method`, `expected`),
  TC-115, TC-124 and TC-218 (`method`); TC-214 (`method`, `expected`, was
  `method`), TC-215 (`method`, `expected`, was `method`) and TC-223 (`method`)
  were already among them.

`docs/ratify/CURRENT.md` now lists twenty-seven chains, all "waiting for
automated adjudication": section 12's twenty-six and SR-169 (LLR-086's
parent); SR-189's own amendment rides its chain. No status moved, no id
minted, no snapshot taken.

**The sitting's size.** The amendment brief's evidence for these seventy-three rows
(40 design rows, 1 requirement, 32 cases), by its own assembler over this
tree, is 169,699 characters (the rows' before and after 147,474, the tier
questions 18,128, the identity lines 3,251, the rest 846), and the template
14,667: about 184K, under the 400K ceiling.
<!-- fig: cmd="amendment_brief.amendment_values('.', {'Adjudicates': <the 40 design rows, SR-189 and the 32 cases>}), each value's length; wc -c project-trajectory/prompts/adjudicate-amendment.template.md" rev="905f1359a" -->

## 14. Review

Round 1 over `494d57a95..60d38bba6`: OpenAI Sol in two halves (the code, and
the registries and documents with this record) and Gemini Neon (low) on the
prose. Every finding was MINOR. The coordinator adopted all five, and they
were fixed on the branch in `6a72bd1f4`:

1. **The `parameters` of four amended cases still named code** (Sol, both
   halves, and Neon). TC-051, TC-102, TC-115 and TC-124 were amended in
   section 13, so each goes to the sitting whole, but their `parameters`
   still named a test file (`tests/test_gen_trajectory.py`, which no longer
   holds these tests) and test fixtures (`tiered_repo`, `_flat_bundle`,
   `_spine_with_a_long_need`, `NW_HEADER`, `_NW_LONG`). Each is now in
   contract terms, as TC-104, TC-108, TC-118 and TC-121 were; the locations
   stay in the evidence:
   - TC-051: "a scaffolded repository at a declared stage with a work-item
     registry, and the same repository with no stage declared".
   - TC-102: "knowledge bundles spanning four, three and two concept types;
     component fixtures with two and with four top-level components, and an
     inventory no component contains; spines above and at or below 3 SNs".
   - TC-115: "the shipped dashboard and the seven-fixture emitter sweep".
   - TC-124: "an 8-SN spine whose SN-001 carries the real 138-character
     need; next-work registries whose leading clause is the 109-character
     title clause, and one past the declared bound".

   Every cell of every row and case this slice amended (40 design rows,
   SR-189 and 32 cases, every cell, not only the cells amended) was then
   scanned again as in section 1. No other code name stands: what remains
   are hits already kept as vocabulary (registry cell and key names such as
   `stakeholder_refs`, `speaks_for`, `MaxAge` and TC-045's
   "AcceptanceCriteria", the launcher and rubric file names, the stage
   labels, contrast ratios read as line references). The record's claim was
   too broad: sections 1 and 13 said the amended case text was scanned and
   its code names scrubbed, but only the cells being edited had been. Both
   now say so, and section 11's item 6 no longer lists TC-115 and TC-124 as
   unamended.
2. **TC-088's evidence named another row's test** (all three reviewers).
   `test_tier_column_honors_declared_width_bound` drives LLR-057's width
   bound, not a clause of LLR-086. Its TC-088 tag is removed and its TC-057
   tag kept; the evidence is regenerated. Section 11's item 12 is closed.
3. **TC-102's three-type boundary was not driven** (Sol, both halves). The
   Knowledge tests ran two types flat and four collapsed, so moving the cutoff
   from three to two stayed green. The new
   `tests/test_traj_panels.py::test_knowledge_graph_stays_flat_at_exactly_three_types`
   (TC-102) renders a three-type bundle flat. It is red on that mutation (the
   breakage below). TC-102's parameters name the three-type bundle; its
   method's "a <= 3-type bundle" already states it.
4. **The svg-role source check did not drive "the markup it wraps"** (Sol,
   code half). `test_a2_every_emitted_svg_takes_its_role_from_its_own_body`
   (TC-104) checked only that the predicate call appears in each emission
   site, so an empty or unrelated argument still passed. It now also requires
   that each site's role predicate receives the same value the format call
   passes, right after it, as the markup the tag wraps. Two breakages prove
   it: the drill's predicate passed an empty body, and the icicle's passed
   the width instead of the body. Each is red, and the second would have
   passed the old check. No code change was needed. TC-104's text ("takes
   its role from the role predicate over the body that tag wraps") is
   unchanged; the test now drives it.
5. **TC-218's method omitted ruling 7's scope** (Sol, documents half). "Before
   the first acceptance the registry has no copy" now reads "On a record
   signed before the registry existed, before the first acceptance the
   registry has no copy, a refresh then writes none, ...", as LLR-220 states
   and as the test's record is signed.

**Breakage runs**, as in section 7 (one replace in a kit file, one node,
restored; `git status` of the broken files clean after):

| Case | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| TC-102 | the Knowledge cutoff moved from three to two types | `test_knowledge_graph_stays_flat_at_exactly_three_types` | `assert ('<div class="drill" data-drill="know" data-root="know-3" data-root-crumb="Concepts"><nav class="cru...` | 1 failed in 0.36s |
| TC-104 | the drill's role predicate is passed an empty body | `test_a2_every_emitted_svg_takes_its_role_from_its_own_body` | `assert (None)` | 1 failed in 0.30s |
| TC-104 | the icicle's role predicate is passed an unrelated value | `test_a2_every_emitted_svg_takes_its_role_from_its_own_body` | `assert (<re.Match object; span=(194, 230), match='_svg_role(width), body\n            )'> and 'width' == 'b...` | 1 failed in 0.28s |
<!-- fig: cmd="python D:/rt1028/s4/breakage.py D:/rt1028/s4/r14/break_V.json" rev="6a72bd1f4's tree" -->

**Acts owed and the sitting's size.** No row and no case joins or leaves the
list in section 13.11. TC-051, TC-102, TC-115 and TC-124 now also owe their
`parameters`, and TC-218 its `method`, which it already owed. The sitting's
evidence is 170,865 characters (from 169,699: the four parameters
cells and TC-218's scope), and with the 14,667-character template about
186K, under the 400K ceiling.

**Tests.** `-n 6`, `--basetemp` under `D:/rt1028/s4/`, before `6a72bd1f4`:
the three state-view modules and the render sweeps, baseline snapshot,
evidence join, with dogfood sync, import layers and the two ratchets:
`427 passed, 1 skipped, 15 warnings in 254.00s (0:04:14)`. The hook passed
(`row-text-no-code` ok; the duplicate census's base reading again).
`trace.py --root . --strict`: exit 0, `... (227 in all)`, `Traceability:
SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0 ...`;
`check_trajectory.py --root . --strict`: `check_trajectory: clean (1105 work
item(s), 981 done (89%), 37 cancelled, graph acyclic).` `check_docs.py --root .`: `check_docs: OK - 3854
doc(s), 3905 intra-repo link(s), 0 broken.` (this record in the tree).
`run_menu.py smoke`, once, with this record in the tree over `6a72bd1f4`:
exit 0; `... (227 in all)`; `check_trajectory: clean (1105 work item(s), 981
done (89%), 37 cancelled, graph acyclic).`; `check_docs: OK - 3854 doc(s),
3905 intra-repo link(s), 0 broken.`; `check_resync: OK, no shipped path
changed (base 494d57a95d862b1915030eba0b957d61e7c99369)`; the tier `4335
passed, 3 skipped, 15 warnings in 122.01s (0:02:02)` (membership 4338, the
new test in a slow module; under `max-tests = 4405`, no re-stamp) and the
report-only CPU line (`smoke budget: CPU 804.9 s vs 540 s cpu-seconds; wall
123.0 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`).
The record's commit adds only this file.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>; python project-trajectory/scripts/run_menu.py smoke" rev="6a72bd1f4" -->

Round 2, narrow, over `60d38bba6..5eed90b49` (the fix range, with the touched
cases and the design rows they verify appended): OpenAI Sol (low) and Gemini
Neon (low) each `APPROVE findings=0`. The plan was written by the Antigravity
CLI planner (Gemini Neon at high effort) and answered by the coordinator; the
build was a Claude builder's.
