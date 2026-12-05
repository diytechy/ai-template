# WI-1028 slice 3: the record

The third of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the design rows under the spine, architecture, inventory and check
requirements that the standing no-code list names, each rewritten in place to
contract voice with every clause kept, each clause driven by a test its
verifying case names. Built on `maint/wi-1028` over trunk merged in at
`76037cb76` (slices 1 and 2 merged, the twenty-fourth sitting's acts taken).
The spec stays in `docs/work/queued/` until slice 5 (D8); this file stands in
for the Deliverable, as [slice-1.md](slice-1.md) and [slice-2.md](slice-2.md)
did. No row outside the slice's list is touched, and none of LLR-050, LLR-157
and LLR-159.

## 0. Re-measured at the base, and where the plan did not hold

At `76037cb76`, before any edit, the traceability check's standing list held
464 tokens over 121 design rows (406 defined names, 58 source files; detail
444, rationale 18, title 2), slice 2's tip count; no other tier holds one.
Of the plan's thirty-six rows, thirty-five are on it. **LLR-067 is not**: F-6
rewrote it, and both the rule and a hand scan (backticks, underscores,
suffixes, flags, inner capitals, module stems) read it clean, so it is not
touched. Under the plan's SRs the list also names LLR-050 and LLR-157 (D6's
re-cuts, left as they are) and LLR-386, under SR-146 and SR-006, which the
plan gives slice 5 (its other parent is that slice's); it is not touched here.
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts . LLR; python D:/rt1028/s3/partition.py" rev="76037cb76" -->

Every row went into its audit whole (title, detail and rationale), clause by
clause against the tests its verifying cases name, not just its code names.
The audit held eight of the thirty-five: in each, a clause is not what the code
does (section 7). They are left exactly as accepted for the coordinator's
ruling, with their rewrites drafted. **Twenty-seven rows are rewritten.**

Where the plan's reading did not hold, the brief, the code and the
coordinator's slice-1 and slice-2 rulings were followed:

1. **LLR-147 cannot be rewritten by dropping its history frame alone.** An
   aside it keeps names the orphan rule's strictness by a rung the harness no
   longer uses (section 7), so it is held with the two other rows carrying the
   same re-key.
2. **TC-166 is amended, closing WI-1018 B9's test-case half too.** The plan
   (its section 7) left that half to WI-1018. LLR-172's "CMP-006 holds this
   repository's record and CMP-007 to CMP-009 cite it" had no test, so a new
   one reads the live registry and TC-166 states it; amending TC-166 at all puts
   its whole text under row rule 1, which removes the stale symbol B9 names.
3. **LLR-172 keeps "the one home that already reads
   docs/requirements/components.toml".** The plan's sample replaced it with
   "the single reader of docs/requirements/components.toml", which is false
   (many modules read the component registry); the accepted phrase is kept and
   its literal breadth is section 10's.
4. **Many accepted clauses were undriven.** The plan expected F-8 to add no
   behaviour, so the accepted clauses would already be tested; in twenty-four of
   the twenty-seven rows at least one was not. Each gap now has a test, red by
   a one-line breakage (section 6), and each case whose text must state it is
   amended (section 11).

## 1. What changed, against the Done-when

| Done-when | Slice 3 |
|---|---|
| 3. Every existing SN, SR, LLR, IF and CMP row passes the rule; each rewrite keeps every obligation | **LLR, in part**: twenty-seven design rows leave the standing list (121 rows to 94, 464 tokens to 361; section 8), each rewrite clause by clause in sections 2 to 5, every clause driven by a named test. Eight rows held for a ruling (section 7). |
| 4. A row that no longer fits is left and filed on trunk | No new re-cut. The eight held rows fit the design; a clause in each is stale, and section 7 proposes the ruling for each. |
| 6. WI-1018's cases | B9 closed, both halves: LLR-172 and TC-166 no longer name the moved function (sections 4 and 11). |
| 9. Red-before tests; importers green; `trace.py --strict` clean | No kit source changed. Fifty new tests (fifty-one nodes), one existing test extended and nine existing tests newly tagged to the case that states their clause, each proved by a one-line breakage (65 runs, section 6); the runs in section 9. |
| 1, 2, 5, 7, 8 | Not in this slice (met in slices 1 and 2). |

**The commits.** `95f0938b4` and `3477f2229` (the SR-157 rows), `45b685a51`
and `97d4d34eb` (the stage, carrier and acceptance rows), `a4c4bc3e8` (the
architecture rows), `36aac6019` (the inventory and check rows), and the
commit carrying this record. Each row commit carries its tests, the cases it
amends, the regenerated evidence and the regenerated views.

## 2. The spine-rule rows under SR-157 (`95f0938b4`, `3477f2229`)

Each row is `Accepted`; each change is text only. In each table the left
column quotes the accepted clause, code names as written; "kept verbatim"
means its words are unchanged, "kept, X now Y" that a code name is reworded
to what it is, and the right column names the test that drives the clause
(each in a verifying case's evidence, by node or by its module). Every new
cell was scanned by the no-code rule as a design row (no token) and by a
hand scan for backticks, underscores, suffixes, flags, inner capitals, call
parentheses, test paths, line references, constants, dotted names and
module stems; each hit kept is under "Considered and kept". Amended case
text was scanned the same way and passes the requirement-form rules.

The second commit drives LLR-179's "the SR tier alone", which the first
left structural, and amends TC-174 to state it.

### LLR-003 (SR-157; TC-003) — amended: detail; TC-003 amended: method

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Placeholder + schema checks" | kept verbatim | — |
| -000 example-row scan ... over the real (non-placeholder) rows | kept verbatim | `tests/test_registry_checks.py::test_no_placeholders_flags_template_rows`; new `test_the_placeholder_sweep_reads_every_spine_tier_and_the_needs` (TC-003, module tag) |
| required-field + closed-vocabulary validation over the real (non-placeholder) rows | kept verbatim | `test_strict_schema_flags_empty_required_field`, `test_strict_schema_flags_bad_enum`; the real-rows half: new `test_strict_schema_judges_the_real_rows_and_the_tier_vocabulary` (an example row's empty field and unknown method pass) |
| the accepted-phase NUMERIC-ONLY rule (operator ruling 2026-08-01): once any spine row is phased (digit-parse arming), a non-Draft SR/LLR/TC whose Phase is not a full-cell bare integer is a --strict-schema finding | kept; the flag now "a finding of the strict schema run" | `tests/test_trace.py::test_phase_accepted_rule_arms_and_fires` (LLR and TC too, Drafted exempt), `test_accepted_blank_phase_fails_strict_schema` — both to gain `Implements: TC-003` (today TC-001's module only) |
| vacuous until armed | kept verbatim | `test_phase_accepted_rule_arms_and_fires` (nothing phased: none) — tag as above |
| a prefixed v2/P1 now fails | kept verbatim | `test_phase_accepted_rule_is_numeric_only`, `test_accepted_prefixed_phase_fails_strict_schema` — tag as above |
| the --phase/--accept filters and the phase-drop join match the cell literally, so a prefix disarms them silently | kept; the flags now "the phase and acceptance scope filters" | a reason for the rule, not an obligation of it |
| phase_num stays digit-extract for grandfathering | kept; the function now "the shared phase parse" | `test_phase_accepted_rule_is_numeric_only` (a v1/v2-only registry arms the rule: the parse extracts the digits) — tag as above |
| The -000 example-row scan spans SR/LLR/TC and the SN doc | kept verbatim | new `test_the_placeholder_sweep_reads_every_spine_tier_and_the_needs` (each tier and the needs); `test_no_placeholders_reads_need_rows_never_a_comment_quoting_one` (the needs) |
| and rides --no-placeholders | kept; "rides the no-placeholders run" | `test_fresh_scaffold_ignores_placeholders_by_default` (off without it), `test_no_placeholders_flags_template_rows` (on with it) |
| --strict-schema is the gate for the required-field and VerificationMethod/Tier closed-vocabulary rules | kept; "the strict schema run is the gate" | `test_strict_schema_flags_empty_required_field` (plain strict passes, strict schema fails), `test_strict_schema_flags_bad_enum` (method); Tier: new `test_strict_schema_judges_the_real_rows_and_the_tier_vocabulary` |

**Row rule 3.** Within SR-157: leftover placeholders and schema faults are
among its declared rule violations, each reported with its row and gating at
the strict schema run, its declared gate; nothing added. TC-003 against the
row: its new sentences (the -000 rows in each registry and the need tables, an
out-of-vocabulary Tier, an example row's cells unjudged) are each a clause
above; it states nothing the row does not.

**Considered and kept.** `VerificationMethod` (the requirement registry's cell
name, as vocabulary); "the SN doc" (not code; the needs registry); "registry"
in TC-003 (an English word, also a module stem: not written as code).

**Tests added.** In `tests/test_registry_checks.py` (tagged TC-003 by its
module docstring): `test_the_placeholder_sweep_reads_every_spine_tier_and_the_needs`
(breakage: the sweep over the requirement tier alone) and
`test_strict_schema_judges_the_real_rows_and_the_tier_vocabulary` (breakages:
the schema sweep over the raw rows; the test-case Tier vocabulary dropped).
Five existing `tests/test_trace.py` tests gain `Implements: TC-003`
(evidence regenerated; Evidence is a traced cell, no act).

**Case amended.** TC-003 `method`: it now states the scan's tiers, the Tier
vocabulary and that an example row is not validated, which the new tests
drive. It named no code; nothing else moved.

### LLR-097 (SR-157; TC-100) — amended: detail; TC-100 amended: method, expected

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Spec-lifecycle close-side findings" | kept verbatim | — |
| Emits R-F findings - done WI with non-empty SpecRef | kept verbatim | `tests/test_trajectory.py::test_rf_done_wi_with_specref_warns_plain_fails_strict` |
| live docs/specs file ... with no open-WI citer | kept verbatim | `test_rf_orphan_live_spec_warns_plain_fails_strict` |
| (README/-000 excluded, the spec_interface_findings idiom) | kept; the function now "the exclusion the spec-interface citation check applies" | `test_rf_scaffold_boilerplate_excluded` |
| message-only, riding main's warn-plain/error-under-strict tier with no new branch | kept; "main's" now "the trajectory check's", "with no new branch" now "with no tier of its own" | the two `..._warns_plain_fails_strict` tests (exit 0 plain, 1 strict) |
| An open-WI citer includes deferred and blocked rows — a shared doc cited by any of them stays clean | kept verbatim | deferred: `test_rf_shared_doc_lives_while_any_open_citer_remains`; blocked: new `test_rf_a_deferred_or_blocked_citer_keeps_a_shared_doc_live` (in process: a blocked row reaches no registry any more, so the rule's vocabulary is driven directly) |

**Row rule 3.** Within SR-157: a work-registry coherence contradiction,
attributed to the row (the WI) or the file, warn-first and gating at strict
checking; unchanged. The row says "done WI" where the code judges every
terminal state that must clear the cell (done and cancelled); it states less
than the code, not more. TC-100 against the row: its added in-process case is
the row's last clause.

**Considered and kept.** `SpecRef` (the work registry's cell name, as
vocabulary); "R-F" (the rule's published tag in its findings); "docs/specs" (a
directory, not code).

**Test added.** `tests/test_trajectory.py::test_rf_a_deferred_or_blocked_citer_keeps_a_shared_doc_live`
(`Implements: TC-100`); breakage: `blocked` taken out of the open statuses.

**Case amended.** TC-100 `method` and `expected`: the in-process case and its
outcomes stated; "check_trajectory" now "the trajectory check" and "--strict"
"strict checking" (inherited code names, scrubbed).

**Found.** A blocked status can no longer be written: the converter refuses
it ("status 'blocked' has no directory"), and the trajectory check's own
comment says no loader reaches it. The clause is true of the rule and
unreachable through any supported route; not a stale clause, noted only.

### LLR-134 (SR-157; TC-127) — amended: detail; TC-127 amended: method

Driving tests are `tests/test_trace_rules.py::test_a_requirement_states_one_testable_obligation`
(TC-127) unless named otherwise.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Requirement form rules" | kept verbatim | — |
| form_findings applies six rules | kept; the function now "The requirement-form check" | the six cases below |
| one obligation per requirement | kept verbatim | "x shall a. y shall b." flagged; the line names registry, row, cell, count |
| no non-obligation modal | kept verbatim | "should", "will" flagged |
| no actorless passive | kept verbatim | "shall be computed at each run" flagged; with a named actor, not |
| no unfalsifiable term | kept verbatim | "robust", "minimal" flagged |
| no open-ended clause | kept verbatim | "such as", "etc." flagged |
| no obligation keyword in an LLR Detail | kept verbatim | a design row's detail with the keyword flagged |
| skipping Draft rows | kept verbatim | a Drafted SR with "TBD" not flagged, the same row Accepted flagged |
| and joins the --strict failure set via exit_code | kept; "joins the strict failure set" (flag and function removed) | new `test_a_form_finding_fails_strict_checking_alone` (strict 1; the integrity floor and a plain run 0) |
| The negative set holds: a Draft row, a zero-obligation row, a project's own declared alternate obligation keyword, and a multi-clause AcceptanceCriteria are not findings | kept verbatim | Drafted; "x does a."; the alternate keyword; the multi-clause criteria |
| stated keyword-free here deliberately, since the rule cannot distinguish a mention from a use | kept verbatim | a reason |
| rationale (three sentences) | unchanged; names no code | reasons |

**Row rule 3.** Within SR-157: requirement-form findings are named there and
gate at strict checking, "the gating form ... findings" of its acceptance
criteria. TC-127 against the row: the added strict-exit case is the row's
"joins the strict failure set"; nothing beyond.

**Considered and kept.** `AcceptanceCriteria`, `Detail` (cell names as
vocabulary). TC-127's backticked `shall` and `must` are quoted obligation
keywords, not code (inherited; the row itself stays keyword-free).

**Test added.** `tests/test_trace_rules.py::test_a_form_finding_fails_strict_checking_alone`
(`Implements: TC-127`); breakage: the form findings taken out of the strict
exit.

**Case amended.** TC-127 `method`: adds the strict-exit case.

### LLR-179 (SR-157; TC-174) — amended: detail; TC-174 amended: method

Driving tests are `tests/test_trace_rules.py::test_a_condition_stated_outside_the_ears_patterns_warns_but_never_gates`
(TC-174) unless named otherwise.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "EARS statement-pattern advisory" | kept verbatim | — |
| ears_advisories reads the opening of each non-example SR Requirement cell | kept; the function now "The EARS advisory" | the example row SR-000 not flagged |
| reports the row when that opening is a condition dressed in a keyword outside the four EARS condition keywords (When / While / If / Where) | kept verbatim | "Before", "For", "During" flagged; the four keywords pass |
| a bare subject (the ubiquitous pattern) and an empty cell pass | kept verbatim | four determiners pass; "" passes |
| Reported in its own advisory pipe, which never joins a failure set | kept verbatim | new `test_the_ears_advisory_never_gates` (strict, integrity floor and plain: 0); the existing test's last line only checks the return is a list |
| the scan covers Drafted rows, unlike the gating form rules in the same module | kept verbatim | a Drafted row flagged; the form rules' skip is TC-127's test |
| and the SR tier alone | kept verbatim | new `test_the_ears_advisory_reads_the_requirement_tier_alone` (through the checker's analysis: a requirement, a design row and a test case each opening "Before ..."; only the requirement warns) |
| rationale (four sentences) | unchanged; names no code | reasons ("both rows this rule found at landing were Drafted" is history) |

**Row rule 3.** Within SR-157: an advisory class that never changes the exit
code; the parent's acceptance names the never-gating advisories. TC-174
against the row: its added clause (a design row and a test case do not warn) is
the row's "the SR tier alone", and its "the exit code is unchanged either way"
is now driven.

**Considered and kept.** `Requirement` (cell name); "EARS" (the pattern's
name); "the same module" (names none).

**Tests added** (`tests/test_trace_rules.py`, `Implements: TC-174`):
`test_the_ears_advisory_never_gates`, the EARS half of the never-gates test
drafted with LLR-135 (held, section 7), breakage: the EARS advisory joined to
the strict exit; and `test_the_ears_advisory_reads_the_requirement_tier_alone`, breakage: the advisory widened to design-row details.

**Case amended.** TC-174 `method`: adds "a design row and a test case opening
on such a keyword do not", the clause the new test drives; its never-gating
half was already stated. Its evidence gains both nodes (a traced cell).

### LLR-201 (SR-157; TC-197) — amended: detail, rationale; TC-197 amended: method

Driving tests are in `tests/test_trace_coherence.py` (TC-197).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Checker cross-row coherence module below its engine" | kept verbatim | — |
| Every rule of the checker that needs MORE THAN ONE ROW ..., in one module below the engine that runs them | kept verbatim | `test_the_coherence_rules_import_no_sibling_of_scripts`, `test_trace_re_exports_every_moved_name` (each definition lives here, the engine answers to it) |
| the four-tier orphan rules: an SR its LLR, TC and SN, an LLR its SR parent and TC, a TC a real spine id, an SN at least one citing SR | kept verbatim | `test_the_orphan_rules_emit_sr_then_llr_then_tc_then_sn` (each tier fires), `test_a_drafted_row_stands_the_child_rules_down_but_not_its_sn_link` (an SR's SN); new `test_each_join_reports_its_own_finding` (an SR with no design row, a design row with no SR parent and no test case, a test case naming an unknown id, an uncited need) |
| (seam ids supplement, never replace, a spine citation) | kept verbatim | new `test_each_join_reports_its_own_finding` (seam-only is a finding; a seam beside a spine id is not) |
| each tier now returns the same at-fault-id-and-finding pair, so the id set ... is collected in ONE place | kept verbatim | `test_the_orphan_rules_emit...` (the ids are exactly the findings' at-fault ids) |
| a PB row's Refs against SR ids and LLR ids | kept verbatim | `test_off_spine_backlinks_resolve_against_ids_only` |
| a REPO row's DelegatedSRs against SR ids | kept verbatim | `test_off_spine_backlinks_resolve_against_ids_only` (the delegation half) |
| a CMP row's PartOf and SupersededBy ... against the component registry | kept verbatim | new `test_each_join_reports_its_own_finding` |
| the Component tags on IF, PART and ASSET rows against the component registry | kept verbatim | `test_component_membership_is_checked_from_the_primitive_side` (PART; empty registry disarms); new `test_each_join_reports_its_own_finding` (IF, ASSET) |
| a CMP Knowledge cell's docs/knowledge prefix against a real pack file | kept verbatim | `test_the_knowledge_ref_resolves_only_the_pack_prefix` |
| which is this module's single filesystem read and is named as such | kept verbatim | new `test_the_knowledge_ref_is_the_rules_one_filesystem_read` (only that rule calls a filesystem read) |
| PhaseScope resolves the delivery filter once - the requested labels plus the foundation phase every filter includes | kept; the class now "The phase scope" | `test_the_phase_scope_always_covers_the_foundation_phase` |
| and the require-verified status criterion is scoped by it | kept verbatim | `test_the_status_criterion_defers_out_of_phase_and_stands_down_for_drafted` |
| Emission ORDER is load-bearing and belongs to the composer: SR, then LLR, then TC, then SN | kept verbatim | `test_the_orphan_rules_emit...`; `test_analyze_is_a_composer_and_stays_one` |
| rationale: the 553-line engine; the outward extraction; the siting rule; the plain sibling; the typed bags | kept; "getattr" now "an attribute lookup" | argument and history; the bags: `test_registries_is_frozen_and_total`, `test_findings_list_defaults_are_per_instance`, `test_the_two_post_analyze_fields_are_declared_not_conjured` |

**Row rule 3.** Within SR-157: broken joins reported with row attribution and
gating at strict checking; the row places those rules, it adds none.
TC-197 against the row: each added clause of its method is a clause of the
row's detail.

**Considered and kept.** `DelegatedSRs`, `PartOf`, `SupersededBy`, `Refs`,
`Knowledge`, `Component` (cell names as vocabulary); "coherence" (in the title
and "the checker's coherence half", the English word for what the module
holds, not written as code; the module's file is named after it); "census"
(a word); "docs/knowledge" (a directory).

**Tests added.** `tests/test_trace_coherence.py`:
`test_each_join_reports_its_own_finding` (breakages: the seam-only rule off;
the PartOf/SupersededBy loop empty; the IF tag sweep removed) and
`test_the_knowledge_ref_is_the_rules_one_filesystem_read` (breakage: a file
read added to the budget rule). Both `Implements: TC-197`, smoke tier (TC-197
is Smoke).

**Case amended.** TC-197 `method`: states each join's finding, the REPO and
CMP cells, the IF/PART/ASSET tags and the one filesystem read; its inherited
"a CLI namespace", "argparse", "config" and "no nested def" now "a
command-line namespace", "the argument parser", "configuration" and "no
nested function definition".

### LLR-260 (SR-157; TC-255) — amended: detail

Driving tests are in `tests/test_evidence_join.py` (TC-255).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "An accepted test case's tier agrees with where its evidence runs" | kept verbatim | — |
| evidence_items(cell) reads a test case's Evidence cell as (path, node) pairs | kept; the function now "The Evidence-cell reader" | `test_evidence_items_read_every_spelling_the_registry_uses` |
| items separated by `;` or whitespace outside a node's bracketed parametrization | kept; "`;`" now "a semicolon" | same; `test_a_spaced_parametrization_stays_one_node` |
| a `path::node` id kept whole with its parametrized suffix, spaces inside the brackets included | kept; "a node id (the path, two colons and the node)" | same two |
| a parenthetical note dropped and a `#anchor` read as its document | kept; "a path carrying an anchor after a hash mark" | `test_evidence_items_read_every_spelling...` |
| (empty or absent cell: none) | not in the row | (TC-255 states it; the row does not — within) |
| tier_findings(tcs, tier_of) judges only Accepted test cases | kept; "The tier rule" | `test_a_case_below_acceptance_is_not_judged` |
| taking the tier a path runs in from tier_of(path), which answers "smoke", "slow" or None for a path that is no test the harness runs | kept; "from a tier function its caller supplies", "or no tier" | every tier-rule test binds a literal table (`_tiers`) |
| a Smoke case none of whose evidence runs in the smoke tier is an error naming the case and its evidence paths | kept verbatim | `test_a_smoke_case_with_slow_only_evidence_is_reported`, `test_a_smoke_case_whose_evidence_is_no_test_is_reported`; negative `test_a_smoke_case_with_fast_evidence_is_not_reported` |
| a Full case none of whose evidence is slow is an advisory in the same shape, never an error | kept verbatim | `test_a_full_case_none_of_whose_evidence_is_slow_is_an_advisory` |
| a Release case and a case below acceptance are silent | kept verbatim | `test_a_full_case_with_slow_evidence_or_a_release_case_is_silent`, `test_a_case_below_acceptance_is_not_judged` |
| This repository binds tier_of to its test-module tiering in a test of the per-commit tier, so an error fails the commit checks | kept; "the tier function" | `test_every_accepted_smoke_case_has_evidence_in_the_smoke_tier` (in a smoke module) |
| rationale (five sentences) | unchanged; names no code | reasons |

**Row rule 3.** Within SR-157: a test case's Tier cell rule, attributed to
the case, gating at the commit checks and advisory on the Full side.
TC-255 against the row: unchanged; every case it names is a clause above.

**Considered and kept.** `Evidence`, `Tier` (cell names); "smoke", "slow"
(the tier function's answers as quoted values, not code names).

No test added; no case amended.

### LLR-272 (SR-157; TC-270) — amended: detail; TC-270 amended: method, expected

Driving tests are in `tests/test_snapshot_readers.py` (TC-270).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "A spine row missing its Status or Phase cell is an integrity finding and owes an act in the brief" | kept verbatim | — |
| kitlib.spine.missing_cell_findings(tiers) takes the SN, SR, LLR and TC rows and returns one line per row and missing cell | kept; "The shared spine vocabulary's missing-cell rule" | `test_each_tiers_missing_cell_is_named` |
| `<tier> <id> has no Status cell` for a row on any of the four tiers whose Status is absent or blank | kept verbatim | same (each tier's missing Status) |
| `<tier> <id> has no Phase cell` for an SR, LLR or TC row whose Phase is absent or blank once any row of those three tiers is phased (phase_num parses), the arming the numeric-phase rule uses | kept; "(its Phase cell digit-parses)" | same (each phased tier; none once no row is phased) |
| `-000` rows and rows with no id are skipped | kept verbatim | new `test_an_example_or_unnamed_row_is_skipped_and_an_assumption_with_no_status_owes` |
| trace.integrity_sweep appends the lines to the integrity findings, so they fail --strict-integrity at every stage | kept; "The traceability check appends the lines to its integrity findings, so they fail the strict integrity run at every stage" | `test_a_row_missing_its_status_or_phase_cell_is_an_integrity_finding` (three integrity lines, nonzero exit; written, it passes) |
| trace._owes_first reads a row with no Status cell as owing a first acceptance like a Drafted one, and reaccept_model uses it wherever it tested Drafted, so such a row's chain renders in the re-acceptance brief | kept; "Its first-acceptance rule ... its re-acceptance model uses that rule" | `test_a_row_missing_its_status...` (the requirement's chain shows the test case) |
| labelled as having no Status cell | kept verbatim | new `test_a_chained_row_with_no_status_is_labelled_in_the_brief` (the existing CLI test runs with no record, so the chained row renders as "current" and unlabelled; with a seeded record it is labelled) |
| baseline_snapshot.owing_rows does the same for the needs and assumption sections | kept; "the acceptance snapshot's owing-rows reader" | needs: `test_a_row_missing_its_status...` ("SN-002 — no Status cell, never accepted"); assumptions: new `test_an_example_or_unnamed_row_is_skipped_and_an_assumption_with_no_status_owes` |
| rationale (three sentences) | unchanged; names no code | reasons |

**Row rule 3.** Within SR-157: an integrity fault reported naming the row and
cell, on the always-on integrity floor. The brief half (owing an act) rides
the same row as accepted; unchanged. TC-270 against the row: each added case
is a clause above.

**Considered and kept.** The two backticked line templates (the lines'
observable format, no code name); "`-000`" (the example-row suffix).

**Tests added.** In `tests/test_snapshot_readers.py`, both `Implements:
TC-270`: `test_an_example_or_unnamed_row_is_skipped_and_an_assumption_with_no_status_owes`
(in process; breakages: the example/no-id skip removed; the no-Status arm of
the owing reader off) and `test_a_chained_row_with_no_status_is_labelled_in_the_brief`
(scaffold; breakage: the label always "Drafted").

**Case amended.** TC-270 `method` and `expected`: the seeded-record label case,
the skipped rows and the assumption's owed act; "the kit's bootstrap" now "the
kit's scaffolder" (a module stem, scrubbed).

### LLR-383 (SR-157; TC-440) — amended: detail; TC-440 amended: method, expected

Driving tests are in `tests/test_policy_one_home.py` (TC-440, module tag).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "An id's number has one reading, the digits after its last dash, which every ordering and match by number takes" | kept verbatim | — |
| id_number in kitlib/spine.py reads the number of an id as the digits after its last dash, and 0 when that tail is not all digits | kept; "The shared spine vocabulary's id-number reader" | `test_an_id_number_is_the_digits_after_the_last_dash` |
| OI-98 reads 98, D-0012 reads 12, X2-5 reads 5 and D-12a reads 0 | kept verbatim | same (OI-98, X2-5; the test spells the other two WI-0012 and WI-12a, the same rule) |
| The open-item queue and coverage rules in kitlib/spine.py ... read an id's number through it | kept; "beside it" | same test: the shared module holds no private reader (the old private name absent), so its rules read the one |
| the decisions record's review queue and overrule listing in kitlib/decisions.py | kept; the path dropped | same (no reader of its own); new `test_the_decisions_record_reads_the_one_id_number` (its binding is the shared reader) |
| the spec folder's registry order in kitlib/registry.py's read_spec_rows | kept; "as the work-registry reader reads the folder" | `test_both_spec_folder_orderings_read_the_one_id_number` |
| and wi_convert's read_specs | kept; "the work-item converter's own read of the folder" | same |
| None of those modules holds a copy. | kept verbatim | `test_an_id_number_is_the_digits...` (four names absent) |
| rationale (four sentences) | unchanged; names no code | history and reason |

**Row rule 3.** Within SR-157: the row's place there (one reading of an id's
number under every ordering the checkers use) is as accepted; unchanged.
TC-440 against the row: the added identity case is the row's decisions
clause.

**Considered and kept.** "decisions" and "registry" (English words, also
module stems, not written as code); the example ids (data).

**Test added.** `tests/test_policy_one_home.py::test_the_decisions_record_reads_the_one_id_number`
(module tag; smoke); breakage: the decisions module wraps its own reader.

**Case amended.** TC-440 `method` and `expected`: the identity case added;
every inherited code name (the shared module, the registry, decisions and
converter modules and their two readers) now named by what it is.

## 3. The stage, carrier and acceptance rows (`45b685a51`, `97d4d34eb`)

Each row is `Accepted`; each change is text only. In each table the left
column quotes the accepted clause, code names as written; "kept verbatim"
means its words are unchanged, "kept, X now Y" that a code name is reworded
to what it is, and the right column names the test that drives the clause
(each in a verifying case's evidence, by node or by its module). Every new
cell was scanned by the no-code rule as a design row (no token) and by a
hand scan for backticks, underscores, suffixes, flags, inner capitals, call
parentheses, test paths, line references, constants, dotted names and
module stems; each hit kept is under "Considered and kept". Amended case
text was scanned the same way and passes the requirement-form rules.

The second commit tags the test TC-179's "the labels are asserted not to
alphabetize" rests on, which carried no tag.

### LLR-156 (SR-138; TC-152) — amended: detail; TC-152 amended: method

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The legacy converter, and the one word that is not a rename" | unchanged | (title) |
| "`set_process_key` retains an in-place edit only when the TOML parse of the edited text equals the old parse with exactly that key set" | kept, the function now "the in-place policy writer" | `tests/test_bootstrap.py::test_an_ordinary_policy_file_still_migrates_and_sets_in_place` (the confirmed edit), `test_migration_writes_the_real_key_never_a_line_inside_a_string` |
| "every other candidate — including an inline table, dotted key, key-like line inside a multi-line string, or unparseable file — is refused and writes nothing" | kept verbatim | `test_bootstrap.py::test_set_process_key_refuses_a_dial_it_cannot_edit_in_place`, `test_the_writer_refuses_a_policy_file_that_does_not_parse`, `test_migration_writes_the_real_key_never_a_line_inside_a_string`, `test_a_scaffold_flag_refuses_an_inline_policies_table` |
| "A scaffold flag ends with that refusal and prints its value only when written." | kept verbatim | `test_bootstrap.py::test_a_scaffold_flag_refuses_an_inline_policies_table`, `test_a_scaffold_flag_names_a_key_the_file_does_not_declare` |
| "A refused legacy migration keeps its legacy file; it deletes one only when the parse of the written policy declaration holds its value." | kept verbatim | `test_bootstrap.py::test_migration_keeps_the_legacy_file_when_its_write_is_refused`; `tests/test_process_config.py::test_migration_never_deletes_a_file_it_could_not_write`, `test_migration_leaves_an_unparseable_value_in_place` |
| "`gate-policy` gets its own arm because its single word expands to three dials, so it cannot be a one-key `LEGACY_CONFIG` row" | kept, "the gate-policy word", "a row of the one-key legacy-file table" | `test_process_config.py::test_migration_folds_every_dial_in_and_deletes_the_file` (one word, three dials) |
| "`GATE_POLICY_DIALS` is the one statement of the three dials each word means" | kept, "the gate-policy dials table" | `tests/test_rule_sync.py::test_each_gate_policy_word_lands_the_three_dials_it_always_meant` |
| "the `--gate-policy` preset writes them and the fold of a `docs/gate-policy` file writes them" | kept, "the scaffolder's gate-policy preset", "a docs/gate-policy file" | **new** `test_rule_sync.py::test_the_preset_and_the_fold_write_the_one_tables_three_dials` (the preset was driven only by `tests/test_gate_policy.py`, TC-031's) |
| "and no other script holds a copy" | kept verbatim | **new** `test_rule_sync.py::test_no_other_script_holds_a_copy_of_the_gate_policy_dials` (no other mapping keyed by all three words in any kit script) |
| "Exposed as bootstrap.py --migrate-config, the pass both scaffolding and the documented re-sync run" | kept, "the scaffolder's migrate-config mode" | **new** `test_bootstrap.py::test_the_migration_is_the_scaffolders_own_mode_and_its_scaffold_pass_runs_it` (the mode, and a scaffold over a repository holding a legacy file) |
| "the destination home is docs/process.toml" | kept verbatim (a boundary file, admitted in a design row) | `test_process_config.py::test_migration_folds_every_dial_in_and_deletes_the_file` |
| rationale (one table for preset and fold; a copy that could disagree about what `single-approve` meant) | unchanged | — (argument; its claim is the two new tests') |

**Row rule 3.** *LLR-156 within SR-138:* the writer's refusal and the legacy file
kept on a refused write are SR-138's "never deleting a file whose value it did not
manage to write"; the gate-policy arm and its one table are "the retired
gate-authority word expands to all three dials"; the mode and the scaffold pass
are "run by both scaffolding and the documented re-sync". Nothing beyond it.
*TC-152 within LLR-156:* each added sentence (the preset and the fold from one
table, no copy, the mode and the scaffold pass) is a row clause.

**Considered and kept.** The rationale's backticked `single-approve` (a value of
the gate-policy setting, not a name the code defines; the rule admits it);
"docs/process.toml" and "docs/gate-policy" (a boundary file and the retired legacy
file's path, neither code); "TOML".

**Tests added.** Three, each "Implements: TC-152" : two in the
rule-sync module (smoke, +2), one in the bootstrap module (slow). Breakages: the
preset reads the attended word's dials; a second three-word table planted in
another script; the scaffold pass's migration call emptied, and the mode's.

**Case amended.** TC-152 method: "bootstrap writer cases" now "the scaffolder's
writer cases"; adds the mode and scaffold-pass run and the two assertions (the
preset and the fold write one table's dials; no other script holds a copy).
Expected unchanged; evidence gains three nodes at `--regen-evidence`.

### LLR-170 (SR-150; TC-164) — amended: detail; TC-164 amended: method, expected

"Need form" is `tests/test_check_need_form.py`, which TC-164's evidence names whole.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Need-form checker" | unchanged | (title) |
| "Reads the needs registry through spine_carrier.load_needs (either carrier answers;" | kept, "the spine carrier's shared needs loader" | **new** need form `test_an_unreadable_needs_registry_refuses_and_either_carrier_is_read` (a markdown registry's cell is scanned; every other test reads TOML) |
| "an unreadable registry REFUSES loudly rather than scanning as empty)" | kept verbatim | **new** same test (exit nonzero, the file named, "does not parse") |
| "A registry that is PRESENT but yields zero scannable need cells ... is reported VACUOUS rather than clean" | kept verbatim | need form `test_a_present_but_vacuous_registry_is_reported_not_clean` |
| "an absent registry stays the pre-scaffold clean skip and a -000-only scaffold registry stays a blank form" | kept verbatim | `test_an_absent_needs_registry_is_a_clean_skip`, `test_an_example_only_registry_is_a_blank_form_not_a_vacuous_tier` |
| "The three token classes are data (CLASSES), labelled with SN-033's own vocabulary so a finding names the class the acceptance names" | kept, "(CLASSES)" now "one declared class table" | **new** `test_each_finding_names_its_class_in_sn033s_words` (only the internal-path label was asserted, by `test_a_one_level_dot_free_token_that_resolves_on_disk_is_a_path`) |
| "SN-### is NOT a process citation" | kept verbatim | `test_example_rows_and_stakeholder_tier_cross_refs_are_ignored` |
| "a single-slash, dot-free token is a path only when it RESOLVES in the scanned tree" | kept verbatim | `test_a_one_level_dot_free_token_that_resolves_on_disk_is_a_path`, `test_english_either_or_pairs_are_not_paths` |
| "URL spans ... are suppressed whole"; "the span stops at prose delimiters ... and the www. form requires a multi-label host" | kept verbatim | `test_a_url_is_suppressed_whole_however_path_shaped_its_tail`, `test_a_scheme_less_www_address_is_suppressed_like_a_url`, `test_a_url_span_stops_at_prose_delimiters`, `test_a_single_label_www_token_is_a_path_not_an_address` |
| "A sentence-final token's trailing full stop is stripped before the phrase is judged or reported" | kept verbatim | `test_a_sentence_final_path_names_the_exact_phrase_so_its_exception_matches` |
| "One finding per token" | kept verbatim | `test_dirty_need_cell_names_the_row_and_each_offending_phrase` ("5 finding(s)", the inner filename not a second) |
| "The exception list ... requires the ' — <reason>' separator per entry, the literal em-dash with spaces (ALLOW_SEP)" | kept, "(ALLOW_SEP)" now "the one declared-file separator" | `test_a_user_facing_interface_name_on_the_exception_list_passes` |
| "a line authored with a plain hyphen, or with no separator at all, declares nothing, so a malformed entry can only ever fail LOUD" | kept verbatim | `test_an_allow_line_with_no_reason_separator_declares_nothing`, `test_a_malformed_allow_line_is_reported_by_name_and_line`; **new** `test_an_allow_line_with_a_plain_hyphen_declares_nothing` |
| "Wired as check.py's need-form step at every stage with NO --strict promotion, deliberately unlike check_vocab's severity ladder" | kept, "the gate harness's need-form step", "NO strict promotion", "the retired-vocabulary check's severity ladder" | **new** `test_the_harness_runs_the_need_form_step_at_every_stage_and_never_strict` |
| "promotion is an operator ruling, and the wiring says so" | kept verbatim | (reason) |
| rationale | the row has none | — |

**Row rule 3.** *LLR-170 within SR-150:* the classes, the exemptions, the
reviewed list and the warn-first severity are SR-150's. The vacuous-registry
finding reports a state beyond SR-150's need-cell findings (pre-existing, kept: it
is the same report's fail-loud read, and the sitting accepted it). *TC-164 within
LLR-170:* each added case (the class names, the unreadable and markdown
registries, the plain hyphen, the harness wiring) is a row clause; its expected's
"under --strict" is now "on a strict run".

**Considered and kept.** "DevStg-Reqs" (a ladder label); "docs/archive",
"docs/need-form-allow" (directory and boundary-file paths, admitted in a design
row); the example address "www.assets/logo.png" (a test input, no kit file);
"scheme://"; "docs/status.md" and "operator_accepts_through" in the drafted test
only (test code). "documented in the docstring" kept (no name).

**Tests added.** Four, in the need-form module (slow; tagged TC-164 whole)
; breakages: a class label renamed; the needs loader replaced by
an empty list; the declared-file separator made a plain hyphen; `--strict` added to
the step's command.

**Case amended.** TC-164: method's "run check_need_form.py" now "run the need-form
check"; adds the plain-hyphen entry, the unparseable and markdown registries and
the harness step; expected adds the class names, the plain hyphen, the refusal,
the markdown read and the wiring, and "under --strict" becomes "on a strict run".

### LLR-184 (SR-139; TC-179) — amended: detail, rationale; TC-179 amended: method

"Ladder" is `tests/test_kitlib_ladder.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The stage ladder as one enum home below every axis that reads it" | unchanged | (title) |
| "The eight-rung DevStg vocabulary as pure data below its readers: the rung labels in the ruled order (STAGE_ORDER)" | kept, the constant's name dropped | ladder `test_the_ladder_is_the_ruled_EIGHT_RUNGS_in_the_ruled_ORDER` |
| "the same set for the is-this-a-rung-I-recognize question (LADDER_RUNGS)" | kept, name dropped | same test (`LADDER_RUNGS == frozenset(STAGE_ORDER)`) |
| "the derived size (STAGE_OF, computed from the order and never authored)" | kept, name dropped | same test (`STAGE_OF == len(...) == 8`) |
| "the one-line description per rung for renderers (STAGE_DESC)" | kept, name dropped | ladder `test_every_rung_has_a_description_and_nothing_else_does`, **re-tagged TC-179** (it carried no tag, so TC-179's evidence did not name it though TC-179's method states it) |
| "and stage_ord, the ONLY legal comparison, which RAISES on an unknown label rather than defaulting because ... LESS operator involvement" | kept, "the position lookup" | ladder `test_stage_ord_is_the_position_and_RAISES_on_an_unknown_label` |
| "The module imports nothing at all, not even stdlib, ... a kitlib module stays import-clean of the rest of scripts" | kept, "a module of the shared helper package ... of the rest of the scripts" | ladder `test_the_module_imports_NOTHING` |
| "spine_rules re-exports every name under its former spelling" | kept, "The stage-rule library re-exports ..." | ladder `test_every_reader_resolves_to_this_one_object` (the order, the descriptions, the lookup); **new** `test_the_stage_rule_library_re_exports_every_ladder_name_it_held` (the eight labels too, and the size) |
| "and agent_common's LADDER_RUNGS and traj_status's _STAGE_LABELS bind to these objects, so no caller had to move" | kept, "the shared coordinator primitives' rung set and the status snapshot's stage-label map" | ladder `test_every_reader_resolves_to_this_one_object` |
| "the two equality pins ... retired with the restatements, replaced by identity assertions that warrant the deletion" | kept verbatim | same test (the identity assertions) |
| rationale: "DEFINED in four places - spine_rules ..., agent_common as a literal frozenset ..., traj_status as a byte-identical copy ..." | kept, the three module names now "the stage-rule library", "the shared coordinator primitives" ("a literal frozen set"), "the status snapshot" | — (history) |
| the rest of the rationale (pins contain, never shrink; the single component tag; CMP-006; the kernel allowlist) | unchanged | — (argument) |

**Row rule 3.** *LLR-184 within SR-139:* the ladder is SR-139's "declared,
auditable rung ordering", and the lookup's raise on an unknown label is its "every
unreadable ... input resolving toward MORE operator involvement". *TC-179 within
LLR-184:* its shape, ordering, import and identity claims are row clauses; its
"the labels are asserted NOT to alphabetize" is an argument of the row (why the
lookup is the only legal comparison), driven by
`test_the_labels_do_NOT_alphabetize_which_is_why_the_lookup_exists`, which is
untagged before this slice; it is now tagged to TC-179 (section 6).

**Considered and kept.** "DevStg" (the ladder's own label prefix); "F5" (a
retired rule's label); "CMP-006", "LLR-181", "LLR-182" (ids);
"docs/kernel-modules-allow" (a declared file, admitted in a design row).

**Test added / re-tagged.** The re-export test (smoke, +1);
breakage: one label rebound to an equal string that is not the ladder's object.
The description-map test re-tagged; breakage: the release rung's description keyed
by another label.

**Case amended.** TC-179 method: the code names (the order, the size, the lookup,
the three modules, `is`) in words, and the re-export claim added; evidence gains two
nodes at `--regen-evidence`. Expected unchanged.

### LLR-277 (SR-147; TC-272, TC-297) — amended: detail; TC-272 amended: method, expected

"Carrier" is `tests/test_spine_carrier.py`, "readers" `tests/test_snapshot_readers.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Every reader of the needs file takes its carrier from the file" | unchanged | (title) |
| "spine_carrier.needs_from_text(text, carrier) reads .toml text as its need tables only and .md text as the legacy tables, and raises on a .toml text that does not parse or on a carrier the need tier does not have" | kept, "The need-text reader, given a text and its carrier," | carrier `test_needs_from_text_takes_the_carrier_from_the_file_not_the_text` (TC-272) |
| "needs_or_refuse(path, text) takes the carrier from the path's suffix and turns that into a refusal naming the file" | kept, "the refusing reader, given a path and its text," | carrier `test_needs_or_refuse_names_the_file_it_cannot_read` (TC-272) |
| "The README floor and the acceptance view's need prose read through them with the file they resolved" | kept verbatim | carrier `test_every_needs_text_caller_takes_the_carrier_from_the_file` (TC-272) |
| "and baseline_snapshot._needs_at, the record's history reader, names the commit and the file" | kept, "the acceptance record's history reader names the commit and the file" | readers `test_the_snapshot_history_reader_takes_the_needs_carrier_from_the_file` (TC-297) |
| "load_need_tier(path, id_col) is the one need-tier row loader: it resolves the needs file under NEED_CARRIERS, returns the TOML file's tier through load" | kept, "The one need-tier row loader, given a path and an id column, resolves the needs file under the need carriers, returns the TOML file's tier through the shared row loader" | **new** carrier `test_the_one_need_tier_loader_reads_each_tier_under_its_own_carriers` (TC-272); end to end, readers `test_a_markdown_needs_file_is_compared_like_a_toml_one` (TC-297) |
| "and under markdown returns the needs as rows keyed SN-ID under today's column names (status read off the section) and no stakeholders" | kept verbatim | **new** test above (the markdown rows' ids, statuses and need cells; no stakeholder tier); readers `test_a_markdown_needs_file_is_compared_like_a_toml_one` (drift named by cell "Need") |
| "tier_carriers chooses the supported carriers for every tier (need carriers for SN-ID and STK-ID, row carriers otherwise)" | kept, "The tier-carrier chooser chooses" | **new** test above (both need tiers take the need carriers; a row tier the row carriers) |
| "and tier_rows_from_text reads one tier's registry text under the carrier its file was read from: TOML, CSV, or the legacy markdown needs carrier" | kept, "the tier text reader" | **new** test above (each of the three carriers' texts) |
| "baseline_snapshot._tier_rows reads every NEED_TIERS tier through load_need_tier, on the live side and the recorded side alike" | kept, "The acceptance record's tier reader reads every tier the needs file holds through the need-tier loader, on the live side and the recorded side alike" | readers `test_a_markdown_needs_file_is_compared_like_a_toml_one` (an amended markdown need reported drifted against its recorded copy) |
| "and _copy_file finds the needs registry or its copy under either carrier" | kept, "its file copier" | readers `test_a_markdown_needs_file_is_compared_like_a_toml_one` (the act's copy written as the markdown file, byte-equal) |
| rationale (sniffing misread TOML; the row loader knew TOML and CSV alone) | unchanged | — (history and argument) |

**Row rule 3.** *LLR-277 within SR-147:* reading every tier under its own carrier,
refusing an unparseable one by name, serves SR-147's one machine-parseable carrier
and its refusal naming the registry. The row's support for the legacy markdown
needs carrier is pre-existing (accepted) and reads as a migration-era reader, not a
second representation; kept. *TC-272 within LLR-277:* the added sentence (the
loader, the text reader and the chooser) is the row's; TC-297 unchanged.

**Considered and kept.** ".toml", ".md" (carrier suffixes as notation, not file
names); "SN-ID", "STK-ID" (registry id columns as vocabulary); "TOML", "CSV";
"README floor" (a check's name in words); the scanner's "registry" (English).

**Test added.** carrier `test_the_one_need_tier_loader_reads_each_tier_under_its_own_carriers`
"Implements: TC-272" (smoke, +1); breakage: the chooser gives
every tier the row carriers.

**Case amended.** TC-272 method adds the loader, text-reader and chooser cases;
expected adds that each reads a tier under its own carriers; evidence gains the new
node at `--regen-evidence`.

### LLR-302 (SR-140; TC-173) — amended: detail, rationale

"Tta" is `tests/test_text_then_act.py`; every node below is in TC-173's evidence.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Acceptance-record text is committed before the acceptance act" | unchanged | (title) |
| "text_then_act_lines judges a tree that writes under the acceptance record against its parent trees and reports every acceptance-act row in it whose cell other than Status changed, a traced cell included, or which was added or removed" | kept, "The text-then-act check judges" | tta `test_a_mixed_commit_is_refused_at_pre_commit`, `test_a_traced_cell_beside_the_act_is_text_too`, `test_a_row_added_or_removed_beside_the_act_is_refused`, `test_the_two_commit_form_is_accepted` |
| "a tree that writes no record is not judged" | kept verbatim | tta `test_a_commit_that_writes_no_record_is_never_judged` |
| "A record path, cell or row counts only when it differs from every parent, so a merge, a refresh merge included, reports only what neither parent carried" | kept verbatim | tta `test_a_refresh_merge_is_judged_by_what_neither_side_carried`, `test_a_row_only_one_parent_carried_is_judged_by_its_cell_values`, `test_a_refresh_merge_combining_two_text_commits_beside_trunks_act_passes` |
| "and a diff git cannot read is reported rather than skipped" | kept verbatim | tta `test_a_diff_git_cannot_read_is_reported_not_skipped` |
| "commit_text_then_act_lines judges one commit against every parent its commit object names; a parent the repository cannot read is reported by name, and a root commit has no preceding text and passes" | kept, "Its commit form judges" | tta `test_a_commit_whose_parent_cannot_be_read_is_refused_by_name`, `test_a_first_commit_has_nothing_before_it` (the root commit) |
| "staged_text_then_act_lines judges the index against HEAD, and against MERGE_HEAD as well while a merge is in progress; before the first commit nothing is judged" | kept, "Its index form judges the index against its parent commit and, during a merge, against the commit being merged in too" | tta `test_a_mixed_commit_is_refused_at_pre_commit`, `test_a_refresh_merge_is_judged_by_what_neither_side_carried` (its merge in progress), `test_a_first_commit_has_nothing_before_it` (the index before the first commit) |
| "While git's SQUASH_MSG names a squashed tip, the index is exempt only when HEAD is an ancestor of that tip and the acceptance-act registries and record in the index are byte-equal to the tip's; then each commit HEAD..tip is judged against its parents and the index is not" | kept, "git's squash message", "the current commit", "each commit from the current commit to that tip" | tta `test_a_squash_landing_is_admitted_only_when_its_lane_commits_pass`, `test_a_refreshed_lanes_squash_is_admitted`, `test_a_squash_landing_is_judged_through_the_shared_walk` |
| "Otherwise the index is judged like any commit, and a refusal tells the operator to rebase the lane onto trunk first" | kept verbatim | tta `test_a_squash_of_a_lane_not_containing_head_is_refused_with_the_rebase_hint`, `test_a_squash_combining_two_judged_cells_into_a_third_is_refused` |
| "Git keeps no other squash state, so a SQUASH_MSG that an abandoned squash left behind grants the same exemption, on the same conditions, to at most the next commit, since git deletes the message when that commit is made" | kept, "a squash message" | tta `test_a_stale_squash_message_exempts_no_other_commit` |
| "The pre-commit step refuses any reported line" | kept verbatim | tta `test_the_pre_commit_hook_runs_the_text_then_act_step`, `test_a_mixed_commit_is_refused_at_pre_commit` |
| "The merge slot judges each lane commit not yet on trunk and refuses the lane, naming a reported commit, so a commit made without the hook cannot land the mixed change" | kept verbatim | tta `test_a_no_verify_lane_commit_is_refused_at_the_landing`, `test_the_merge_ladder_consults_the_text_then_act_rung` |
| rationale: "and every commit HEAD..tip was judged" | kept, "every commit from the current commit to that tip" | — (argument) |
| rest of the rationale | unchanged | — (argument) |

**Row rule 3.** *LLR-302 within SR-140:* the copy riding its own reviewed commit,
with the text committed before it, is SR-140's distinguishability of the text's
author from the act's reviewer by query; the hook and the slot are its enforcement
points. *TC-173 within LLR-302:* its part (f) states each clause above; nothing in
it exceeds the row (parts (a) to (e) are LLR-178's). TC-173 is not amended.

**Considered and kept.** "Status" (the registry cell's name); "git", "trunk",
"pre-commit step", "merge slot" (vocabulary); the scanner's "provenance" (English).

No test added; no case amended.

### LLR-382 (SR-147; TC-438) — amended: detail; TC-438 amended: method, expected

The test is `tests/test_rule_sync.py::test_the_carrier_value_cell_has_one_home_and_reads_none_as_empty` (TC-438's one node).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "A TOML value has one cell text, which the carrier's reader and the migration's round-trip check both write" | unchanged | (title) |
| "value_to_cell in kitlib/spine.py turns one TOML value into the cell text the CSV carrier held" | kept, "The shared spine vocabulary's value-to-cell conversion" | the test (its seven cases) |
| "None, the value of an absent key, is the empty cell" | kept verbatim | the test (`None -> ""`) |
| "A list joins its elements on ; with each element written as text" | kept verbatim | the test (`[] -> ""`, `["a","b","c"]`, `["a", 2, "c"]`) |
| "Any other value is written as text" | kept verbatim | the test (`5 -> "5"`, strings) |
| "spine_carrier's rows_from_toml ... write[s] every cell through it" | kept, "The spine carrier's TOML row reader" | the test (a ref array read joined on semicolons) |
| "and its need reader write every cell through it" | kept verbatim | **extended** the same test: a need's list joined on semicolons and its integer written as text through the need reader (it was undriven) |
| "and migrate_carrier's compare re-derives each converted cell through it" | kept, "the carrier migration's round-trip comparison" | the test (the dropped key reported as changing to the empty cell) |
| "Neither module holds a copy." | kept verbatim | the test (neither module has its own conversion) |
| rationale (the two copies disagreed on None; the empty cell kept) | unchanged | — (history) |

**Row rule 3.** *LLR-382 within SR-147:* one cell text for a TOML value is what the
migration's cell-for-cell round-trip compares, and what the reader then reads.
*TC-438 within LLR-382:* the added need-reader case is the row's clause.

**Considered and kept.** "None" (the value the row is about, not a name the kit
defines); "TOML", "CSV".

**Test extended.** Four lines appended to the existing node (no
new node, so TC-438's evidence does not change); breakage: the need reader writes
`str(v)`.

**Case amended.** TC-438 method and expected rewritten in words (the conversion,
the migration's cell-to-value conversion and round-trip comparison, the TOML row
reader, the need reader), with the need-reader case added.

## 4. The architecture rows (`a4c4bc3e8`)

Each row is `Accepted`; each change is text only. In each table the left
column quotes the accepted clause, code names as written; "kept verbatim"
means its words are unchanged, "kept, X now Y" that a code name is reworded
to what it is, and the right column names the test that drives the clause
(each in a verifying case's evidence, by node or by its module). Every new
cell was scanned by the no-code rule as a design row (no token) and by a
hand scan for backticks, underscores, suffixes, flags, inner capitals, call
parentheses, test paths, line references, constants, dotted names and
module stems; each hit kept is under "Considered and kept". Amended case
text was scanned the same way and passes the requirement-form rules.

### LLR-049 (SR-159; TC-049) — amended: detail; TC-049 amended: method

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Bounded software top view" | kept verbatim | — |
| "Derives component roots and uncontained modules" | kept verbatim | `tests/test_trajectory_arch.py::test_top_view_over_bound_warns_plain_fails_strict` (12 uncontained modules counted), `::test_nested_cmp_counts_only_at_top_level_root` (roots) (TC-049) |
| "enforces TOP_VIEW_MAX — 10 uncontained top-level modules —" | kept, the constant now "the declared top-view bound" | `::test_ten_module_inventory_is_vacuous` (10 passes), `::test_top_view_over_bound_warns_plain_fails_strict` (12 fails) (TC-049) |
| "with nesting, opt-out ([checks] components_check = false), and vacuity rules" | kept, the key now "the process settings' components-check opt-out" | nesting `::test_nested_cmp_counts_only_at_top_level_root`; opt-out **`::test_the_process_settings_opt_out_silences_the_top_view` (new)** and `::test_top_view_off_switch_silences` (the older single-file form); vacuity `::test_ten_module_inventory_is_vacuous`, `::test_absent_inventory_top_view_is_vacuous` (TC-049) |
| "An oversized uncontained view warns plain and fails --strict" | kept, as "warns on a plain run and fails strict checking" | `::test_top_view_over_bound_warns_plain_fails_strict` (TC-049) |
| "valid containment clears it" | kept verbatim | `::test_declaring_components_below_bound_clears_it` (TC-049) |
| "nested components count only at their top-level roots" | kept verbatim | `::test_nested_cmp_counts_only_at_top_level_root` (TC-049) |

**Row rule 3.** *LLR-049 within SR-159:* SR-159 asks for a top view past its
declared bound, warn plain and failing a strict run, with declared opt-outs and
small or absent inventories vacuous; the row states that bound, its
right-sizing by containment and nesting, the opt-out and the vacuity, nothing
more. *TC-049 within LLR-049:* its cases are the row's clauses; the older
single-file form of the opt-out is the same dial's earlier carrier, which the
one reader still honours.

**Test added.** `tests/test_trajectory_arch.py::test_the_process_settings_opt_out_silences_the_top_view`
(TC-049): the accepted clause named the process-settings key, while TC-049's
only opt-out test wrote the older single file (`docs/components-check`), so the
key the row names was undriven. Breakage: in the shared opt-out reader,
`    declared = _process_check(root, "components_check")` to
`    declared = None` (the settings ignored, the view fails strict checking).

**Case amended.** TC-049 `method`: "Run TOP_VIEW_MAX, containment, ..." now
"Run the declared top-view bound, containment, nesting, opt-out (the process
settings' components-check opt-out, and its older single-file form), and
vacuity cases": the constant scrubbed and the opt-out stated as the two
carriers its tests drive. Its evidence gains the new node; `expected` is
unchanged.

### LLR-141 (SR-006, SR-170; TC-134) — amended: detail

TC-134's evidence is the module `tests/test_check_lane.py` whole.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Work-branch lane signal + freshness skip" | kept verbatim | — |
| "On a claimed work branch the _TRUNK_FRESHNESS_STEPS set SKIPs with a §5.2 notice" | kept, the constant now "the declared set of trunk-lane freshness steps" | `tests/test_check_lane.py::test_freshness_step_is_skipped_with_notice_on_a_work_branch` (the notice, exact), `::test_every_declared_freshness_step_is_skipped` (the whole set) |
| "exit code untouched" | kept verbatim | `::test_run_steps_end_to_end_reports_the_skip_and_exits_zero` |
| "the plan listing still names every step" | kept verbatim | `::test_branch_edit_gates_still_run_in_the_g3_plan` (the freshness set is a subset of the plan's names) |
| "The claim signal answers in two stages - docs/work/active/<branch>/ on disk (the fast path)" | kept verbatim | `::test_claimed_branch_is_detected`, `::test_slashed_branch_name_maps_to_its_nested_claim_dir` |
| "else the branch's own committed history (git log -1 -- docs/work/active/<branch>)" | kept, the git command line now "(the latest commit in it that touched docs/work/active/<branch>)" | `::test_the_closing_commit_does_not_un_claim_its_own_branch` (no claim on disk, the claim in history) |
| "so the closing commit that archives the claim, and every commit after it, keep the skip" | kept verbatim | `::test_the_closing_commit_does_not_un_claim_its_own_branch`, `::test_a_commit_after_the_close_still_reads_as_a_work_branch` |
| "No git, a failing git, or an empty answer all read as the trunk lane" | kept verbatim | no git `::test_off_git_is_not_a_work_branch`; a failing git `::test_detached_head_is_not_a_work_branch` (the branch query fails); an empty answer `::test_trunk_branch_without_a_claim_is_not_a_work_branch`, `::test_trunk_history_full_of_other_branches_claims_is_still_the_trunk` |
| "a false work-branch positive would switch the freshness gates off on the one branch that owns regenerating them" | kept verbatim (a reason) | — |
| rationale (a false positive relaxes the trunk's checks, so ambiguity resolves to the trunk lane) | unchanged (a reason) | — |

**Row rule 3.** *LLR-141 within SR-006:* SR-006 asks that a claimed work
branch, one whose history holds the claim record, skip its freshness steps with
a stated trunk-lane reason and an untouched exit code, the closing commit and
its successors keeping the skip, the trunk never skipping; the row states that
skip, its notice, the two-stage history-derived signal and the trunk-lane
default. *Within SR-170:* SR-170's acceptance says the freshness skip is
SR-006's clause and is not restated there, so this row, which cites SR-170 too,
adds nothing to SR-170's own obligation (the serial actor alone writes the
generated records) and contradicts none of it; the double citation is the
accepted row's, unchanged here. *TC-134 within LLR-141:* unchanged, every case
one of the row's clauses; it names no code.

**Considered and kept.** `docs/work/active/<branch>/` (twice): the claim
directory, a path the process defines and every lane writes, not a code file.
"§5.2": a section of the concurrency design the notice cites.

No test added; no case amended.

### LLR-172 (SR-165; TC-166) — amended: detail, rationale; TC-166 amended: method, expected

WI-1018's case B9, LLR half: the accepted detail named the component pass by
the module it had moved out of (`trajectory_arch.component_findings`; the pass
now lives in the component-rules module, re-exported). The pass is now named by
what it is, which closes that half.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Component derivation record: element completeness + the ranking recompute" | kept verbatim | — |
| "Extends the existing component pass (trajectory_arch.component_findings, run by check_trajectory.py)" | kept, the function and script now "the component conformance pass the trajectory check runs" | `tests/test_trajectory_arch.py::test_a_derivation_finding_warns_plain_and_fails_strict` (the trajectory check reports a derivation finding); every other TC-166 test drives the rules through the pass itself (TC-166) |
| "the one home that already reads docs/requirements/components.toml and already emits CMP findings, with the derivation-record rules SR-165 states, rather than adding a second reader of the same registry" | kept verbatim | placement, not behaviour: no test can drive it (see **For the coordinator** below) |
| "derivation_record_findings: each live CMP row either holds the record (...) or cites, with `derivation`, the one live row that holds it" | kept, the function label now "Under its derivation-record rules", the backticked cell now "through its derivation cell" | `::test_a_complete_derivation_record_passes_silently`, `::test_each_malformed_derivation_is_reported` (TC-166) |
| "An absent record, a missing element (one finding naming the row and the element) and a malformed cell are each reported" | kept verbatim | `::test_an_absent_record_is_reported_once_on_the_row_its_citers_name`, `::test_each_omitted_record_element_is_reported_once`, `::test_each_malformed_record_cell_is_reported` (TC-166) |
| "a finding against a held record is reported once, on the holding row, naming the rows that cite it" | kept verbatim | `::test_each_omitted_record_element_is_reported_once` (the holding-row prefix naming CMP-002 and CMP-003), `::test_an_absent_record_is_reported_once_on_the_row_its_citers_name` (TC-166) |
| "Two derived rules run only on a complete, well-formed record, because presence alone is satisfiable by a record that says nothing" | kept verbatim | `::test_the_ranking_runs_only_on_a_complete_well_formed_record`, `::test_each_malformed_record_cell_is_reported` (one finding, no ranking) (TC-166) |
| "(1) THE RANKING RECOMPUTES: a feasible candidate ranks above every infeasible one, then by score in the objective's direction, and an order the recompute contradicts is a finding" | kept verbatim | `::test_a_ranking_that_does_not_recompute_is_reported` (misordered, reversed direction, feasible first, ties) (TC-166) |
| "(2) A SELECTION THE SCORES DO NOT RANK FIRST is a finding unless the record carries an override naming that choice, and an override where the selection does rank first is also a finding" | kept verbatim | `::test_a_selection_not_ranked_first_needs_an_override_naming_it` (unexplained, overridden, override naming another, needless override) (TC-166) |
| "Findings warn plain and fail under --strict" | kept, as "warn on a plain run and fail strict checking" | `::test_a_derivation_finding_warns_plain_and_fails_strict` (TC-166) |
| "`[checks] components_check = false` turns the pass off" | kept, the key now "the process settings' components-check opt-out" | `::test_no_components_and_the_example_row_are_vacuous` (its last assertion writes the process settings' key) (TC-166) |
| "Vacuous on a project declaring no components and on the example -000 rows" | kept verbatim | `::test_no_components_and_the_example_row_are_vacuous` (TC-166) |
| "CMP-006 holds this repository's record and CMP-007 to CMP-009 cite it" | kept verbatim | **`::test_this_repository_holds_its_record_on_one_row_and_the_others_cite_it` (new)**: no test read the live registry (TC-166) |
| rationale "The check belongs where component_findings already is ..." | kept, the function now "the component conformance pass"; the rest verbatim (a reason) | — |

**Row rule 3.** *LLR-172 within SR-165:* SR-165 asks for the record's six
elements in the tracked component registry, a finding naming a missing element,
a finding for a selection the scores do not rank first without a recorded
override, and a ranking that recomputes from the record alone; the row states
those, with the design's own decomposition (the citing rows, malformed cells,
the needless override, warn plain and fail strict, the opt-out and vacuity),
none contradicting the parent; the live-registry clause is the parent's "leave,
with every component partition it produces, a ... record in the tracked
component registry" applied to this repository. *TC-166 within LLR-172:* each
lettered case, the new (i) included, is one of the row's clauses.

**Considered and kept.** `docs/requirements/components.toml` (detail) and
`components.toml` (rationale): the component registry, a boundary file, which
a design row may name. "the census" (rationale): the accepted row's word for
the kit's one-home census, not a module. CMP-006 to CMP-009: row ids.

**Test added.** `tests/test_trajectory_arch.py::test_this_repository_holds_its_record_on_one_row_and_the_others_cite_it`
(TC-166): reads the live component registry, asserts CMP-006 carries every
record element, CMP-007 to CMP-009 cite it and no other row does, and the
derivation rules report nothing over it. Breakage (a registry line, restored):
`selected = "P5"` to `selected = "P9"` in `docs/requirements/components.toml`.

**Case amended.** TC-166 `method`: its code names scrubbed (the module, the two
functions, the script, the backticked cell and the strict flag, "Run the
component conformance pass, as the trajectory check runs it, over fixture
component registries and over this repository's own"), and case (i) added for
the live registry; `expected`: "SR-165 AcceptanceCriteria" now "SR-165's
acceptance criteria" (a CamelCase cell name). Its evidence gains the new node.
**This closes WI-1018 B9's TC half as well**, which the plan (its section 7) left
to WI-1018: amending TC-166 at all puts its whole text under row rule 1. If the
coordinator wants B9's TC half left to WI-1018, the live-registry clause has no
driving test in TC-166 and is the coordinator's to rule (keep the clause
undriven, or file it).

**For the coordinator.** "the one home that already reads
docs/requirements/components.toml and already emits CMP findings" is broader
than the code today, read literally: many kit modules read the component
registry (the scaffolder, the record checks, the dashboard, the component
view), and the traceability check reports its own component integrity
findings. What the clause carried at its acceptance holds: the derivation
record's cells are judged only in the component conformance pass (beyond it,
only the spine's generic loaders and the carrier migration name them). It is kept
verbatim, not narrowed (a narrowing is a meaning change and a ruling). If the
sitting returns it, the narrowed wording would be "the one home of the
component registry's conformance rules".

### LLR-287 (SR-226; TC-300) — amended: detail; TC-300 amended: method, expected, parameters

"Unit" below is `tests/test_retire_dashboard.py`; every node is TC-300's.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The dashboard lists the retirement records with their deleting commit, and its freshness compare ignores that commit" | kept verbatim | — |
| "retired_panel(rows, before) returns None when there is no record, so a repository that has retired nothing renders as before" | kept, the function and its arguments now "The retired panel, given the records and the count of ids retired before the record began, returns nothing" | `::test_no_record_renders_no_tab`, `::test_the_dashboard_carries_the_tab_only_when_a_record_exists` |
| "and otherwise a Retired tab and its panel: a table of id, date, successor (a dash when none), reason and deleting commit, one row per record" | kept verbatim | `::test_the_panel_renders_one_escaped_row_per_record` (tab, two rows, cells, the dash) |
| "in the order retire.records gives" | kept, as "in the order the record reader gives" | **`::test_the_panel_keeps_the_given_order_and_says_when_the_commit_is_read` (new)** (rows given out of tier order stay in that order); the reader's own order `::test_records_come_in_tier_then_number_order` |
| "every cell escaped and the commit inside a code element of class retcommit carrying the record's id as data-id" | kept verbatim | `::test_the_panel_renders_one_escaped_row_per_record` |
| "under a caption saying the records are for lookup" | kept verbatim | `::test_the_panel_renders_one_escaped_row_per_record` ("lookup") |
| "and the commit is read from git at render time" | kept verbatim | **`::test_the_panel_keeps_the_given_order_and_says_when_the_commit_is_read` (new)**: no test read that part of the caption |
| "and, when before is positive, how many ids were retired before the record began" | kept, the argument now "that count" | `::test_the_caption_counts_the_ids_retired_before_the_record` (108), `::test_the_panel_renders_one_escaped_row_per_record` (zero: no sentence) |
| "_retired_view(root) builds it from retire.records(root) and the number of ids retire.read_census declares" | kept, as "The dashboard's retired view builds it from the records the record reader returns and the number of ids the census of ids retired before the record declares" | **`::test_the_view_is_empty_until_a_record_exists_and_counts_the_census` (new)** (a census declaring three ids reaches the caption); no test fed the census to the view |
| "returned as one-element lists or empty ones" | kept verbatim | **same new test** (empty lists with no record, one tab and one panel with one) |
| "and build_html extends its tab and panel lists with them after the Process tab" | kept, the function now "the page builder" | **`::test_the_retired_tab_follows_the_process_tab` (new)** (tab and panel after the Process tab's); `::test_the_dashboard_carries_the_tab_only_when_a_record_exists` (on the page) |
| "so the view adds no branch to the page's composition" | kept verbatim (a consequence of the empty lists) | the empty-lists assertion of the census test above |
| "fresh_view(text, unresolved) is what the --check compare reads: the as-of stamp removed" | kept, as "The freshness view is what the freshness check's compare reads" | **`::test_the_freshness_view_drops_the_stamp_and_only_unresolved_commits` (new)**: the stamp's exclusion was driven only by a dashboard test TC-079 names |
| "and the content emptied of the retcommit elements whose id is in unresolved" | kept, as "whose id is unresolved" | same new test (the unresolved id's commit emptied, the other kept); `::test_a_checkout_that_cannot_resolve_the_commit_accepts_the_page` |
| "which _unresolved(root) gives as the records retire.records reads as unknown in the checking checkout" | kept, as "the unresolved ids being those of the records the record reader reads as unknown in the checking checkout" | `::test_a_checkout_that_cannot_resolve_the_commit_accepts_the_page` (the depth-one clone reads unknown, and the page passes) |
| "every other deleting commit must match exactly" | kept verbatim | `::test_a_fabricated_deleting_commit_is_stale_where_history_answers`, `::test_any_other_change_to_a_record_is_stale` |
| rationale | unchanged (reasons) | — |

**Row rule 3.** *LLR-287 within SR-226:* SR-226 asks that the commit that
deleted a row be read from history when the record is shown, reading unknown
where history cannot answer, and that neither report fail a check; the row
states the one surface that shows the records, reading the commit at render
time, and a freshness compare that ignores the commit only where the checkout
cannot resolve it. Nothing contradicts the parent; the panel's shape is the
design's own. *TC-300 within LLR-287 (and LLR-286, IF-257, unchanged):* every
added case is one of LLR-287's clauses above.

**Considered and kept.** `retcommit` and `data-id` (detail): the class and the
attribute the rendered page carries, which the freshness compare finds the
commit by; the page's markup, its observable output, as a report line's format
is, and no name the code defines. "the census" here is the record of ids
retired before the record began, the row's own word.

**Tests added**, all in `tests/test_retire_dashboard.py`, TC-300 (each red by a
one-line breakage, section 6):
- `test_the_panel_keeps_the_given_order_and_says_when_the_commit_is_read`:
  breakages `for r in rows` to `for r in reversed(rows)` in the panel; the
  caption's "from git when this page is rendered" to "from git".
- `test_the_view_is_empty_until_a_record_exists_and_counts_the_census`:
  breakages the count to `0`; the empty-lists return to `None`.
- `test_the_retired_tab_follows_the_process_tab`: breakage the tab appended
  first (`extra_tabs[:0] = tabs`).
- `test_the_freshness_view_drops_the_stamp_and_only_unresolved_commits`:
  breakage the as-of stamp kept in the compared view.

**Case amended.** TC-300 `method`: (b) gains the order, the caption's
render-time clause and the view's lists and census count; (c) gains the
placement after the Process tab and the compared view; "--check" now "the
freshness check". `expected`: "SR-226 AcceptanceCriteria" now "SR-226's
acceptance criteria". `parameters`: its fixture file and function names
(`tests/traj_fixtures.py make_repo ...`, `_rendered_history`) now the fixtures
described ("the shared fixture project": a first draft's "minimal" failed the requirement-form rules as unfalsifiable). Its evidence gains the four nodes. TC-300 also verifies LLR-286 and
IF-257, which stay unchanged; their clauses are untouched by the additions.

### LLR-373 (SR-159, SR-169; TC-435, TC-459) — amended: detail, rationale; TC-435 amended: method, expected

"Headers" is `tests/test_component_headers.py`, "registry" is
`tests/test_components_registry.py`, "view" is `tests/test_gen_components.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The module-to-component join has one home, which the architecture checks read and the component view does not need" | kept verbatim | — |
| "module_components in kitlib/spine.py joins the file declarations its caller passes in, each a file path and the component that file's Component header declares, and does not read a file itself" | kept, the function and module now "The module-to-component join in the shared spine vocabulary" | registry `::test_module_components_keys_each_declared_file_by_its_module` (a mapping in, files that do not exist on disk) (TC-435) |
| "It normalizes each path with norm_module and adds the component to the map under the non-empty key" | kept, the function now "to its module key with the shared module-key normalization" | same test (kit-prefixed and bare spellings, a package's initialisation file, a configuration file) (TC-435) |
| "dropping a value that does not start with CMP-" | kept verbatim | same test (lower-case and non-id values) (TC-435) |
| "Two files can share a key, so a key keeps every component its files declare" | kept verbatim | same test (the shared key keeps both) (TC-435) |
| "The components are not filtered against the component registry" | kept verbatim | same test (the dangling id kept) (TC-435) |
| "trajectory_arch reads membership from the map in three places: its How-SW top view ..., and its cross-component scan ..., and its per-component connectivity warns" | kept, the module now "The trajectory architecture pass" | top view headers `::test_the_top_view_reads_the_headers_and_not_the_design_rows`, scan `::test_a_key_two_files_share_silences_no_edge` (TC-459); that each of the three reads the one join, the connectivity warns included: **headers `::test_every_membership_reader_reads_the_one_join` (new)** (TC-435) |
| "which the right-sizing rule and the containment render share" | kept verbatim | **headers `::test_the_containment_render_and_the_bound_share_one_top_view` (new)** (TC-435) |
| "each of which intersects the map with the ids it declares" | kept verbatim | **headers `::test_every_membership_reader_reads_the_one_join` (new)**: the join answering an id no row declares, the top view leaves both modules uncontained and the scan reports the edge unclassified (TC-435); no test reached the intersection, since the header census already drops such an id |
| "gen_components reads no map" | kept, the module now "The component view's generator" | view `::test_seam_placement_reads_the_endpoint_cells_and_no_join` (no join bound) (TC-435) |
| "it lists each component's modules from the declarations themselves, each file under the component its header names" | kept verbatim | **view `::test_the_modules_are_listed_from_the_declarations_and_no_join` (new)** (TC-435); driven before only by TC-460's test |
| "and places each seam from its endpoint cells alone, as LLR-199 states, so a map that answered nothing would move no seam" | kept verbatim | view `::test_seam_placement_reads_the_endpoint_cells_and_no_join` (TC-435) |
| "Neither module holds a join of its own" | kept verbatim | view `::test_seam_placement_reads_the_endpoint_cells_and_no_join` (`not hasattr`); the architecture pass's three readers following a stubbed join, headers `::test_every_membership_reader_reads_the_one_join` (new) (TC-435) |
| rationale "The join had two copies, in gen_components and in trajectory_arch, ..." | kept, the two modules now "the component view's generator" and "the trajectory architecture pass"; the rest verbatim (reasons) | — |

**Row rule 3.** *LLR-373 within SR-159:* the join is the membership the
cross-component rule and the top view's bound read (SR-159's uncovered edge
and top view past its bound); the row states where that membership comes from
and that the gate-bearing rules read only declared ids, exceeding no SR-159
observable. *Within SR-169:* the containment render and the component view are
the state view's parts; the row says they read one top view or no join, which
SR-169's rendering acceptance rests on and does not contradict. *TC-435 within
LLR-373:* every added case is one of the clauses above. *TC-459 within
LLR-373:* unchanged; its top-view and edge cases are this row's and LLR-067's.

**Considered and kept.** "Component header", "How-SW": the header grammar's
and the dashboard view's names, vocabulary. "CMP-": the id prefix. "the
component registry", "the strict trace check": plain words.

**Tests added** (TC-435; each red by a one-line breakage, section 6):
- headers `test_every_membership_reader_reads_the_one_join`: breakages the
  scan's intersection dropped (the edge then internal and silent); the top
  view's intersection dropped (a KeyError, the node errors); the connectivity
  warns reading an empty map.
- view `test_the_modules_are_listed_from_the_declarations_and_no_join`:
  breakage the module listing routed through the join.
- headers `test_the_containment_render_and_the_bound_share_one_top_view`: an
  identity pin; breakage the trajectory check's binding wrapped in a lambda.
  It also fails on a behaviour-preserving wrapper, which is the cost of the
  cheapest drive of "share" (section 10).

**Case amended.** TC-435 `method` and `expected`, rewritten whole: the code
names scrubbed (the join's module-qualified name, the generator's module name,
a package's initialisation file name, the bound name) and the three new cases
stated. Its evidence gains the three nodes. TC-459 is not amended (it verifies
LLR-067 too, which this slice leaves).

### LLR-374 (SR-159; TC-436) — amended: detail; TC-436 amended: method, expected

TC-436's evidence is the module `tests/test_seam_import_forms.py` whole;
`RESOLVED` and `SKIPPED` are its parametrized tables.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "An internal import reaches the cross-component rule as the one module it names, or is skipped" | kept verbatim | — |
| "resolve_import in gen_arch_map.py takes one token internal_imports wrote, the importer's module path, the inventory's module paths and the paths package_paths reads from the __init__.py files, and returns one module or None" | kept: the function and module now "The architecture-map tool's import resolver", the scan "the tool's internal-import scan", the package reader "the tool's package reader" reading "the packages' initialisation files", "None" now "none" | `::test_an_import_form_reaches_the_cross_component_rule_as_its_module` (every `RESOLVED` form), `::test_an_unknown_or_ambiguous_import_is_skipped` |
| "An absolute token tries its dotted prefixes longest first, each as a path, against the modules equal to it or ending in / plus it; the first prefix that matches decides" | kept verbatim | `RESOLVED` "dotted import", "from a module, a symbol", "from a module, a symbol sharing another module's stem" |
| "and two matches return None, so a one-segment token is the unique-stem match" | kept, "None" now "none" | `SKIPPED` "bare stem, ambiguous", "dotted, ambiguous"; `RESOLVED` "bare stem, as today" |
| "A relative token starts from the importer's package, which is the importer itself when its file is a package's __init__.py and its parent otherwise" | kept, the file name now "a package's initialisation file" | `RESOLVED` "relative, from a sibling module", "relative, in the package's own __init__", "relative, in a package's __init__ with nothing inventoried under it" |
| "climbs one level for each dot past the first, returns None for a climb past the top, and matches exactly, trimming its tail back to the package" | kept, "None" now "none" | `RESOLVED` "relative, two levels", "relative, from the package itself"; `SKIPPED` "relative, climbing past the top", "relative, resolving to the importer itself" (the tail trimmed back to the package) |
| "_classifiable_edges in arch_seams.py resolves every token of the live inventory through it and skips an import that resolves to None or to the importing module itself" | kept, the function and module now "The cross-component rule's edge reader", "None" now "none" | `::test_an_unknown_or_ambiguous_import_is_skipped` (`SKIPPED`, the self-import last) |
| "a gen_arch_map without resolve_import or package_paths leaves the rule silent" | kept, as "an architecture-map tool without the resolver or the package reader" | `::test_an_older_generator_without_the_resolver_leaves_the_rule_silent` (both missing); **`::test_a_generator_lacking_either_entry_leaves_the_rule_silent` (new)** (each missing alone) |
| "The dependency diagram draws its arrows through the same function" | kept verbatim | `::test_the_dependency_diagram_resolves_through_the_same_resolver` |
| rationale | unchanged (history and reasons) | — |

**Row rule 3.** *LLR-374 within SR-159:* the row states how an import reaches
the cross-component rule, the rule SR-159's "a cross-component import no
declared interface covers" names, and that an unresolvable import is skipped
rather than guessed; it adds no finding class. *TC-436 within LLR-374:* each
case, the new single-entry ones included, is one of the clauses above.

**Considered and kept.** "/" and "ending in / plus it": the path separator the
module paths use. "a one-segment token", "dotted prefixes": the token's form.

**Test added.** `tests/test_seam_import_forms.py::test_a_generator_lacking_either_entry_leaves_the_rule_silent`
(parametrized: only the resolver kept, only the package reader kept): the
clause's "or" was driven only by a generator lacking both. Breakage: the
guard's `or` to `(resolve is None and package_paths is None)` (each case then
calls the missing entry: an error). The module is tagged TC-436 whole, so the
evidence cell does not move.

**Case amended.** TC-436 `method`: "__init__.py" (four times) now "the
initialisation file", and the generator case now "a generator lacking the
resolver and the package reader, then with one lacking only the resolver and
one lacking only the package reader"; `expected`: "the generator without the
resolver leaves the rule silent" now "each generator lacking the resolver, the
package reader or both leaves the rule silent".

**Optional.** The single-entry gap is the narrowest in this group; if the
coordinator prefers no test for it, the clause would need "without either" read
as "without both", which is a meaning change and so a ruling.

### LLR-387 (SR-158; TC-447) — amended: detail; TC-447 amended: method, expected

"Policy" is `tests/test_policy_one_home.py` (tagged TC-439 to TC-447 whole, its
two TC-447 nodes also listed by name).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "A declared file's lines have one walk, and the declared-absences file one reading, which every reader of either calls" | kept verbatim | — |
| "declared_entries in kitlib/config.py reads a key-and-reason declared file" | kept, the function and module now "The kit's one declared-file walk, among its shared configuration helpers" | policy `::test_every_declared_file_reader_strips_the_mark_and_refuses_a_hyphen`; **`::test_the_one_walk_returns_each_entry_whole_and_each_other_line_by_number` (new)** |
| "it decodes UTF-8 with a byte-order mark stripped and an undecodable byte replaced" | kept verbatim | `::test_the_declared_absences_file_is_read_one_way_by_both_readers` (the first entry read past the mark; the bad byte replaced) |
| "splits on newlines, passes over blank lines and # comments" | kept verbatim | both TC-447 tests (the comment on line 2 is neither entry nor unparsed; the empty line after the last newline is not unparsed) |
| "returns each line carrying the separator (an em dash with a space each side, DECLARED_SEP) as its line number, stripped key, stripped reason and text" | kept, the constant's name dropped from the parenthesis | **new test** (the entry as `(1, key, reason, whole line)`); before it, the readers' keys and reasons only, the line's text undriven |
| "and returns every other line as unparsed with its number" | kept verbatim | both TC-447 tests (lines 3 and 4); the new test (each with its text) |
| "An absent file yields nothing." | kept verbatim | `::test_every_declared_file_reader_strips_the_mark_and_refuses_a_hyphen` (last assertion) |
| "declared_absences reads the declared-absences file through it, with a trailing / stripped from each path" | kept, the function now "The one declared-absences reading" | `::test_the_declared_absences_file_is_read_one_way_by_both_readers` (`docs/dir/` read as `docs/dir`) |
| "check_need_form's need-form allow list, trace's provenance allow list and arch_seams' kernel-modules allow list (re-exported by trajectory_arch) each keep only their own key rule over declared_entries" | kept, each module now named by what it is: "the need-form check's", "the traceability check's", "the cross-component rule's ... (which the trajectory architecture pass re-exports)", "over that walk" | `::test_every_declared_file_reader_strips_the_mark_and_refuses_a_hyphen` (each reads its first entry by its own key rule, refuses the hyphen and unspaced lines the same way) |
| "check_doc_refs' read_declared_absences and trace's declared-absence reader both call declared_absences" | kept, as "the documentation reference check's declared-absences reader and the traceability check's declared-absence reader both call that reading" | `::test_the_declared_absences_file_is_read_one_way_by_both_readers` (both declare the same paths) |
| "None of them walks a file of its own." | kept verbatim | the two TC-447 tests: every reader shows the one walk's behaviour on the inputs the five old walks disagreed on |
| rationale | unchanged (history and reasons) | — |

**Row rule 3.** *LLR-387 within SR-158:* the declared-absences file is one of
SR-158's declared carve-outs for the reference check (a dangling path a
project declares absent stays silent), and the row states how it is read. The
row also states the need-form, provenance and kernel-modules allow lists'
readers, whose rules are SR-157's and SR-159's, not SR-158's; this placement is
the accepted row's, unchanged here, and a sitting may read it as reaching
beyond SR-158. *TC-447 within LLR-387:* every case, the new walk case included,
is one of the row's clauses.

**Considered and kept.** "# comments", "/": the file grammar's characters.
"provenance", "need-form", "kernel-modules": the allow lists' names, plain
words. "UTF-8": the encoding.

**Test added.** `tests/test_policy_one_home.py::test_the_one_walk_returns_each_entry_whole_and_each_other_line_by_number`
(TC-447): the walk's own return, which no test read whole (the line's text in
an entry). Breakage: the entry's text element replaced by `""`.

**Case amended.** TC-447 `method`: the two readers and the walk named by what
they are (`check_doc_refs.read_declared_absences`, `trace`,
`kitlib.config.declared_entries` scrubbed), and the walk read directly; its
`expected` gains the walk's return. Its evidence gains the node by name.

## 5. The inventory and check rows (`36aac6019`)

Each row is `Accepted`; each change is text only. In each table the left
column quotes the accepted clause, code names as written; "kept verbatim"
means its words are unchanged, "kept, X now Y" that a code name is reworded
to what it is, and the right column names the test that drives the clause
(each in a verifying case's evidence, by node or by its module). Every new
cell was scanned by the no-code rule as a design row (no token) and by a
hand scan for backticks, underscores, suffixes, flags, inner capitals, call
parentheses, test paths, line references, constants, dotted names and
module stems; each hit kept is under "Considered and kept". Amended case
text was scanned the same way and passes the requirement-form rules.

### LLR-181 (SR-166; TC-176, TC-331) — amended: detail, rationale; TC-176 amended: method

"Bootstrap" below is `tests/test_bootstrap.py`, "rule sync"
`tests/test_rule_sync.py`, "admission" `tests/test_integrate_admission.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title: "The shared helper package, and its complete arrival in a scaffold" | kept verbatim | (the detail's clauses) |
| `kitlib` is the kit's one home for behaviours that were previously copied per script | kept, "The kit's shared helper package is its one home" | rule sync `test_the_toml_text_read_is_one_home`, `test_the_plan_table_walk_is_one_home`; **new** `test_the_shared_package_is_themed_and_holds_its_readers_alone` |
| `config.first_declared_line` with its two adapters (`read_declared` substituting a caller default, `read_declared_lower` lowercasing to a `""` sentinel) | kept, "its configuration module's declared-line reader with its two adapters (one substituting a caller default, one lowercasing to an empty-text sentinel)" | rule sync `test_the_five_declared_line_names_are_one_function` (every former holder names the one function; the caller default), `test_the_subagent_copy_diverges_only_where_its_docstring_now_says` (lowercased, empty text when undeclared): both existing, **tagged TC-176 now** |
| `registry`'s docs/work/ spec-folder reader (the row shape, the frontmatter/status/body parse and the ordered read) | kept, "its work-registry module's docs/work/ spec-folder reader (...)" | **new** rule sync `test_the_shared_package_is_themed_and_holds_its_readers_alone` (no script outside the package defines the reader, its row parse or its frontmatter parse); bootstrap `test_the_common_package_ships_complete` (the module imports and answers in a scaffold). The reader's own behaviour is LLR-388's |
| `git.git_out`, the best-effort-off-git subprocess pattern that answers `None` on any failure and leaves the fail-direction to its caller | kept, "its git module's best-effort-off-git subprocess read, which answers no value on any failure and leaves the fail-direction to its caller" | **new** rule sync `test_the_git_read_answers_no_value_on_any_failure` (a refused command, an absent directory, git missing: no value and no exception; the output when git answers); `test_the_shared_package_is_themed_and_holds_its_readers_alone` (no copy outside) |
| `registry.adjudicates_tokens` is the one raw scope-cell reader | kept, "The work-registry module's scope-cell reader is the one raw scope-cell reader" | admission `test_the_route_and_the_merge_read_one_scope_cell_alike` (TC-331); **new** `test_the_shared_package_is_themed_and_holds_its_readers_alone` (no copy) |
| the cell is absent or a TOML list of non-empty, semicolon-free strings after trimming | kept verbatim | admission `test_the_route_and_the_merge_read_one_scope_cell_alike` (a list, trimmed); **new** rule sync `test_the_scope_cell_reader_admits_a_list_of_plain_tokens_alone` (absent reads empty; an empty and a semicolon-bearing element refused) |
| every other shape is refused without coercion by both the route and merge readers | kept verbatim | admission `test_the_route_and_the_merge_read_one_scope_cell_alike` (a non-string element, a bare string, a table: refused on both paths), `test_a_combined_row_with_only_malformed_tokens_is_refused`; **new** `test_the_scope_cell_reader_admits_a_list_of_plain_tokens_alone` |
| Themed modules, never one generic common file | kept verbatim | **new** rule sync `test_the_shared_package_is_themed_and_holds_its_readers_alone` |
| every module of the package is a `bootstrap.MAPPING` row, so a scaffold receives it whole | kept, "an entry of the scaffolder's shipped-file inventory" | bootstrap `test_the_common_package_ships_complete`, `test_every_sibling_imported_module_is_shipped_by_mapping` |
| `bootstrap.py` imports it and imports no other sibling, and the package imports no sibling at all | kept, "the scaffolder" | bootstrap `test_bootstrap_imports_only_the_common_package` |
| the completeness of that manifest is asked of a REAL SCAFFOLD, not of this repo, because this repo's `scripts/` holds every file and a partial copy would pass here and fail with `ImportError` on an adopter's first check | kept, "this repo's scripts directory", "fail to import" | bootstrap `test_the_common_package_ships_complete` (a real scaffold's copy, imported there) |

**The rationale**, reworded only where it named code: `is_example` is "the
example-row predicate" and its `None` "an absent value"; `bootstrap.py` "the
scaffolder", `MAPPING` "its own shipped-file inventory", `ModuleNotFoundError`
"fail to import", `schedule.py` "the scheduler"; `registry.py` "the
work-registry module"; "special-cased to kitlib" "to the package". It is the
row's history and argument (D-8's inversion of F5, the census that measured
the copies, why the scaffolder imports from the package, the component
ownership), stating no behaviour beyond the detail's; docs/kernel-modules-allow
stays (a declared file, admitted in a design row).

**Row rule 3.** *LLR-181 within SR-166:* SR-166 asks that every file the
manifest names materialize in a fresh scaffold, a missing destination
failing; the row's arrival clauses (every package module an inventory entry,
the scaffolder importing only the package, completeness asked of a real
scaffold) are that, for the package. Its one-home clauses say what the
package holds, the content whose arrival is asked for; the scope-cell
reader's refusals are pre-existing content accepted under SR-166 (the
sitting may read them as the work-registry's rather than the delivery
requirement's; not new with this rewording). *TC-176 against the row:* each
added sentence is a row clause (themed modules and no copies outside; the
declared-line reader's identity and both adapters; the git read's no value;
the scope-cell reader's shapes); its kept sentences, in words now, are the
arrival clauses. *TC-331 against the row:* unchanged; its scope-cell arms are
the row's scope-reader clause.

**Considered and kept.** "TOML": the format's name. "census" (module stem):
English. docs/work/ and docs/kernel-modules-allow: a registry folder and a
declared file, admitted in a design row. D-8, OI-16, F5: ruling ids, as
cited.

**Tests** (tests/test_rule_sync.py; each `Implements: TC-176`, the evidence
cell regenerated):
- Tagged (existing): `test_the_five_declared_line_names_are_one_function`
  (breakage: the subagent gate's reader bound to the default-substituting
  adapter instead of the lowercasing one) and
  `test_the_subagent_copy_diverges_only_where_its_docstring_now_says`
  (breakage: the lowercasing adapter returns the token unlowered).
- Added: `test_the_git_read_answers_no_value_on_any_failure` (breakage: the
  git read returns its output whatever the exit code);
  `test_the_scope_cell_reader_admits_a_list_of_plain_tokens_alone`
  (breakage: the semicolon test dropped from the element rule);
  `test_the_shared_package_is_themed_and_holds_its_readers_alone`
  (breakage: a one-line copy of the spec-folder reader appended to a script
  outside the package).

**Case amended.** TC-176, `method`: the package's copy, its inventory entry,
the scaffolder and the package's sibling rule named in words (rule 1 over the
whole case), and one paragraph stating the new and newly tagged arms.

### LLR-195 (SR-182; TC-190, TC-304) — amended: detail, rationale; TC-190 amended: method

"Census" below is `tests/test_check_dupes_census.py` (tagged TC-190 whole);
"trigger" is `tests/test_step_path_trigger.py` (tagged TC-304 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: "Standing duplicated-function-body census, warn-first forever" | kept verbatim | (the detail's clauses) |
| `measure()` walks `project-trajectory/scripts/**/*.py` | kept, "The census walks every Python file under the kit's script tree" | census `test_no_baseline_reports_the_reading_and_passes` (a group found across two script files) |
| (excluding `__pycache__`) | kept, "bytecode cache directories excluded" | **new** census `test_a_bytecode_cache_directory_is_not_walked` |
| hashes each function's AST-dumped body (docstring stripped ...) and groups identical hashes | kept verbatim | census `test_no_baseline_reports_the_reading_and_passes` ("1 group(s)"); `tests/test_rule_sync.py::test_the_leading_docstring_test_is_the_stdlibs` (the leading docstring stripped, a later string kept) |
| (... bodies under 4 lines excluded) | kept verbatim | **new** census `test_a_body_under_four_lines_is_not_counted` |
| one named function computing what used to be a `python -c` one-liner re-typed into every measurement that needed it | kept, "a one-line interpreter command" (the interpreter's flag in words) | — (its history) |
| `main()` reads the stamped baseline from docs/stack.ini `[dupes-census]` (groups/copies/lines) via `configparser` | kept, "Its command reads the stamped baseline (groups, copies, lines) from the duplicate-census section of docs/stack.ini"; the parser library's name dropped (how it parses, not what it reads) | census `test_unchanged_reading_passes_ok` (a stamped section read) |
| and prints OK/WARN accordingly | kept verbatim | census `test_unchanged_reading_passes_ok` (OK), `test_a_regression_warns_but_never_gates_even_under_strict` (WARN), `test_an_improvement_asks_for_a_downward_restamp` |
| a missing baseline is reported as a bare reading, never a finding | kept verbatim | census `test_no_baseline_reports_the_reading_and_passes` |
| `--strict` is accepted (for the `[step:]` convention's uniform command shape) but never changes the exit code — `main()` always returns 0 | kept, "The strict flag ... the declared-step convention's ... the command always exits 0" | census `test_a_regression_warns_but_never_gates_even_under_strict` (exit 0 with and without it), and every census test's exit 0 |
| which is what makes this check warn-first FOREVER rather than warn-first-until-`--strict` like `check_figures.py` beside it | kept, "warn-first-until-strict like the figures check beside it" | — (the contrast with another row's check; this row's half is the always-0 exit above) |
| Wired as `[step:dupes-census]` (layer=product, from-stage=DevStg-Impl) in docs/stack.ini | kept, "Wired as the declared dupes-census step (product layer, from DevStg-Impl) in docs/stack.ini" | **new** census `test_this_repository_runs_the_census_as_a_product_step_from_impl` |
| a step with declared paths runs at or above its from-stage rung OR when a changed path matches a declared pattern | kept verbatim | trigger `test_matching_change_below_rung`, `test_unrelated_change_below_rung`, `test_at_rung_with_no_change` |
| an unknown change (failed reads, or no staged diff and no usable lane-base diff) runs it | kept verbatim | trigger `test_unknown_change_runs_below_rung`, `test_no_staged_diff_is_unknown`, `test_lane_range_or_unknown` |
| without paths, selection remains rung-only | kept verbatim | trigger `test_no_paths_remains_rung_only` |
| patterns are per stack and include the baseline, script and config | kept verbatim | trigger `test_repo_sensors_include_their_inputs` (the census's script, the stack profile holding its baseline, the shared configuration reader) |
| rationale: the always-0 exit ... a future edit that added a real `--strict-gates` branch would be reopening the boundary | kept, "a real strict-gating branch" | — (the reason; the exit itself is driven above) |

**Row rule 3.** *LLR-195 within SR-182:* SR-182 reports the duplicated-body
count over the kit's scripts against a stamped baseline (the stack profile's
duplicate-census section), a rise a finding naming the delta, a fall an
invitation to re-stamp, no baseline the bare reading, exit 0 in every case
and on a strict run; each is a row clause above. The wiring and the
path-trigger clauses say when the step runs, not what it gates, so they add
no failing obligation. *TC-190 against the row:* the added sentences (short
bodies, cache directories, the declared product step from DevStg-Impl run
without the strict flag) are row clauses; the rest is unchanged in meaning.
*TC-304 against the row:* unchanged, its path-trigger cases are the row's
last four sentences.

**Considered and kept.** docs/stack.ini: a boundary file, admitted in a
design row. "dupes-census": the step's declared name in that profile, as
vocabulary. "AST": the general term. "DevStg": ladder labels. "census",
"config" (module stems): English words.

**Tests added** (tests/test_check_dupes_census.py, tagged TC-190 whole; each
new test also carries its own tag, so TC-190's evidence cell gains its three
nodes; the conftest import line gains `ROOT` and
`load_script`, and a `SHORT_FN` fixture constant joins the module's):
- `test_a_body_under_four_lines_is_not_counted`. Breakage: the census's
  `MIN_BODY_LINES = 4` set to 1.
- `test_a_bytecode_cache_directory_is_not_walked`. Breakage: the walk's
  `if PYCACHE in path.parts:` becomes `if False:`.
- `test_this_repository_runs_the_census_as_a_product_step_from_impl`.
  Breakage: the step's `layer = product` in docs/stack.ini set to `process`.

**Case amended.** TC-190, `method`: the three new arms stated; the fixture
directory, the script file and the strict flag named in words (rule 1 over
the whole case).

### LLR-202 (SR-161; TC-198) — amended: detail; TC-198 amended: method

"Staged" below is `tests/test_trajectory_staged.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title: "Staged Hat-Refs amendment guard" | kept verbatim | (the detail's clauses) |
| LLR-183 resolves the perspective record and derives its effective set | kept verbatim (LLR-183's, cited) | (LLR-183's own cases) |
| `staged_hat_refs_findings(root)` checks whether that record stayed TRUE | kept, the function now "the staged perspective-record check asks" | staged `test_amending_accepted_cells_without_moving_hat_refs_warns` |
| as a Hat-Refs arm of the amend-without-flip guard rather than a new mechanism, it reuses the amendment set `staged_spine_amendments` already computes | kept, "the amendment set that guard already computes" | staged `test_amending_accepted_cells_without_moving_hat_refs_warns` (the guard's amendment arm fires on the same row), `test_hat_refs_arm_is_vacuous_where_a_row_has_no_baseline` (the vacuities inherited from that set) |
| and reports each row whose accepted half is non-empty while Hat-Refs is absent from its traced half | kept verbatim | staged `test_amending_accepted_cells_without_moving_hat_refs_warns` (one finding naming SR-001 and the moved Requirement) |
| THE COMPARISON IS BY CELL CLASS: a line-based comparison cannot distinguish an accepted-cell amendment from an informative-cell edit that re-dates the row | kept verbatim (the reason) | — |
| so this arm keys off `split_changed_cells`' A5.1 split and stays silent on a traced-only edit - the perspective backfill's own shape | kept, "the A5.1 split of a row's changed cells into accepted and traced" | staged `test_hat_refs_arm_is_silent_when_only_traced_cells_move` (the Hat-Refs backfill and an SN-Refs re-point), `test_hat_refs_arm_is_silent_when_the_cell_moves_with_the_amendment` |
| Scope is STRUCTURAL, not an allowlist: `traced_cells`, extracted from `spine_cell_class`, answers whether a registry declares the column at all, so the test-case tier is silent because it carries no such cell and a third registry that gains one is guarded with no edit here | kept, "the registry's declared traced-cell set, extracted from the per-column cell classification" | staged `test_hat_refs_arm_is_silent_on_a_tier_that_carries_no_such_column` (the design tier, declaring the column, fires; the test-case tier, declaring none, is silent; one rule over the declared sets) |
| Its baseline is the guard's own - HEAD versus the index over rows reading the same accepted-text Status on both sides | kept, HEAD now "the current commit" | staged `test_amending_accepted_cells_without_moving_hat_refs_warns`, `test_hat_refs_arm_is_vacuous_where_a_row_has_no_baseline` |
| two honest vacuities: a row minted in the same commit has nothing to compare, and a row below acceptance has blessed nothing to amend | kept verbatim | staged `test_hat_refs_arm_is_vacuous_where_a_row_has_no_baseline` (both shapes) |
| Warn-first and never an exit code | kept verbatim | staged `test_amending_accepted_cells_without_moving_hat_refs_warns` (the staged run exits 0 with the warning) |
| printed only under `--staged` | kept, "printed only by the trajectory check's staged run" | **new** staged `test_the_hat_refs_arm_warns_only_on_the_staged_run` (the plain run over the same staged change prints nothing of it) |
| NOT DISCHARGED: the warn fires once, at the commit that earns it, where a `last_accepted` snapshot would make the finding STAND until answered; that baseline was declined on the timing argument this row exists to serve, and promoting the arm to a drift-tier finding is the next rung if the warn is measured to be ignored | kept, "the accepted-text snapshot as its baseline" for the snapshot's name | the once-at-the-commit half is the staged-only baseline above; the rest is the row's record of a declined design and its next rung, stating no behaviour |

The rationale is unchanged and names no code: it argues why a derived view
needs its source rows checked, why an arm of the existing guard, and why
warn-first.

**Row rule 3.** *LLR-202 within SR-161:* SR-161 resolves each decomposition
round's applicable perspectives from the declared hats roster and asks the
brief and the review record to cover each; the perspective record this arm
guards is what that resolution reads (LLR-183), and the arm only warns, never
an exit code, so it adds no failing obligation SR-161 does not carry and
contradicts none. (That a commit-time warning on the record sits under a
review requirement is the accepted placement; it is not new with this
rewording.) *TC-198 against the row:* the added clause (prints on the staged
run, exits zero, silent on the plain run) is the row's "warn-first, printed
only by the staged run"; the rest of TC-198 is unchanged and states only row
clauses.

**Considered and kept.** "registry" (module stem): the English word.
"Hat-Refs", "SN-Refs", "Status": registry cells as vocabulary. "A5.1": the
cell-class ruling's section label, as the accepted row has it. "LLR-183": a
spine id.

**Test added** (tests/test_trajectory_staged.py, `Implements: TC-198`, the
evidence cell regenerated): `test_the_hat_refs_arm_warns_only_on_the_staged_run`.
Breakage: the trajectory check's `if args.staged:` before the staged warnings
becomes `if True:`, so every run prints them.

**Case amended.** TC-198, `method`: "whose HEAD holds" becomes "whose current
commit holds", and the fire sentence gains "the staged run prints it and exits
zero, and the plain trajectory check over the same staged change prints
nothing of it".

### LLR-206 (SR-183; TC-202, TC-203, TC-304) — amended: detail; TC-202 and TC-203 amended: method

"Metric" below is `tests/test_check_complexity.py` (tagged TC-202 whole);
"CLI" is `tests/test_check_complexity_cli.py` (tagged TC-203 whole);
"trigger" is `tests/test_step_path_trigger.py` (tagged TC-304 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title: "Per-function cognitive-complexity and SLOC census against a central TSV baseline, both directions" | kept verbatim | (the detail's clauses) |
| `cognitive()` walks one function's body by recursive descent carrying a nesting level (not `ast.walk`, which loses depth) | kept, "The cognitive score", "a flat walk of the syntax tree" | metric `test_nesting_increments_spec_my_method`, `test_elif_body_still_nests_its_children` |
| adding 1 + nesting for each If/For/AsyncFor/While/ExceptHandler/IfExp/Match | kept, the node kinds in words ("each if, for, asynchronous for, while, except handler, conditional expression and match statement") | metric `test_nesting_increments_spec_my_method` (if, for, while), `test_each_except_is_one_increment_however_many_types`, `test_ternary_is_one_increment_and_nests`, `test_match_is_one_increment_for_the_whole_switch`; **new** `test_async_loops_and_nested_async_defs_score_like_their_plain_forms` (asynchronous for) |
| 1 flat for a real else | kept verbatim | metric `test_else_is_plus_one_without_nesting`, `test_loop_else_is_plus_one` |
| a nesting increment with no base increment for a nested FunctionDef/AsyncFunctionDef/Lambda | kept, "a nested function, asynchronous function or lambda" | metric `test_nested_def_is_charged_to_the_enclosing_function`, `test_lambda_nests_without_incrementing`; **new** `test_async_loops_and_nested_async_defs_score_like_their_plain_forms` (asynchronous function) |
| one per RUN of like operators inside a BoolOp | kept, "a boolean operation" | metric `test_boolean_operator_runs`, `test_boolean_run_inside_a_condition_adds_to_the_if` |
| and 1 for a recursive call | kept verbatim | metric `test_direct_recursion_adds_one`, `test_method_recursion_through_self_adds_one`, `test_delegation_to_a_same_named_function_elsewhere_is_not_recursion` |
| an elif chain is FLATTENED before descent: the parser nests it inside orelse, so a naive recursion both double-counts and over-nests every ladder | kept verbatim | metric `test_elif_ladder_is_flat`, `test_written_out_else_if_is_nested_not_flattened` |
| `census()` walks the declared source paths (excluding `__pycache__`) | kept, "The census ... (bytecode cache directories excluded)" | metric `test_census_scores_and_sorts`; CLI `test_include_globs_are_repeatable`; **new** metric `test_the_census_does_not_read_a_bytecode_cache_directory` |
| keying each function on (relative path, qualified name) so a module move is spelled rather than double-counted | kept verbatim | metric `test_method_rows_are_qualified_by_class`, `test_baseline_round_trip_preserves_the_reason_column` (the key read back); CLI `test_enforce_fails_when_a_baselined_function_vanishes` (a key gone is spelled) |
| returns every source-function row plus a per-module public-symbol count that is emitted and never compared | kept verbatim | metric `test_census_scores_and_sorts` (every row, the module's count), `test_public_symbol_count_ignores_underscored_names`, `test_restamp_writes_lf_only_debt_headed_tsv` (the baseline's columns hold no symbol count to compare) |
| `main()` selects only rows strictly over the threshold for baseline comparison | kept, "Its command selects" | metric `test_threshold_boundary_is_exclusive`, `test_threshold_is_a_dial` |
| reads docs/complexity-baseline as tab-separated rows, compares by exact equality in both directions | kept verbatim | metric `test_restamp_writes_lf_only_debt_headed_tsv`, `test_baseline_round_trip_preserves_the_reason_column`; CLI `test_enforce_fails_on_growth`, `test_enforce_fails_on_unstamped_improvement`, `test_enforce_fails_when_a_baselined_function_vanishes` |
| prints the three sanctioned remedies on a finding | kept verbatim | CLI `test_enforce_fails_on_growth` (one of them); **new** CLI `test_a_growth_finding_names_the_three_sanctioned_remedies` (all three) |
| and honours no per-site suppression token from the scanned source | kept verbatim | CLI `test_a_suppression_shaped_comment_changes_nothing` |
| `--report` always exits 0 | kept, "the report mode" | CLI `test_report_mode_exits_zero_and_prints_every_function` |
| `--restamp` rewrites the baseline and compares nothing | kept, "a re-stamp" | metric `test_restamp_writes_lf_only_debt_headed_tsv`; **new** CLI `test_a_restamp_rewrites_the_baseline_and_compares_nothing` (over a grown function, in enforce mode) |
| `--mode warn` (the default) reports a divergence but still exits 0 | kept, "warn mode (the default)" | metric `test_warn_mode_reports_without_failing`, `test_warn_mode_labels_a_divergence_warn_and_enforce_labels_it_fail` (no mode given: WARN, exit 0) |
| `--mode enforce` returns nonzero on a divergence in either direction | kept, "enforce mode" | metric `test_warn_mode_labels_a_divergence_warn_and_enforce_labels_it_fail`; CLI `test_enforce_fails_on_growth`, `test_enforce_fails_on_unstamped_improvement` |
| Standard library only | kept verbatim | **new** metric `test_the_checker_imports_the_standard_library_alone` |
| the shipped downstream template remains REPORT-ONLY: it wires no `[step:complexity]`, so its enforce capability is exercised by this module's own tests until an adopter opts in | kept, "it declares no complexity step" | **new** metric `test_the_shipped_stack_profile_arms_no_complexity_step`; the enforce tests above |
| this repository has made that separate opt-in: its `[step:complexity]` in docs/stack.ini is layer=product, from-stage=DevStg-Impl, and runs `--mode enforce` over project-trajectory/scripts/ and tests/ | kept, "its complexity step in docs/stack.ini is in the product layer from DevStg-Impl, and runs in enforce mode over the kit's script tree and the tests directory" | **new** metric `test_this_repository_arms_the_census_in_enforce_mode_over_scripts_and_tests` |
| ARMED means selected by the rung OR path trigger, including below DevStg-Impl; a step with declared paths runs at or above its from-stage rung OR when a changed path matches a declared pattern | kept verbatim | trigger `test_matching_change_below_rung`, `test_unrelated_change_below_rung`, `test_at_rung_with_no_change` |
| an unknown change (failed reads, or no staged diff and no usable lane-base diff) runs it | kept verbatim | trigger `test_unknown_change_runs_below_rung`, `test_no_staged_diff_is_unknown`, `test_lane_range_or_unknown` |
| without paths, selection remains rung-only; patterns are per stack and include the baseline, script and config | kept verbatim | trigger `test_no_paths_remains_rung_only`, `test_repo_sensors_include_their_inputs` (the complexity step's baseline, script and profile) |

The rationale is unchanged and names no code: it argues the pinned counting
rules, the (path, qualified name) key and the absent suppression token.

**Row rule 3.** *LLR-206 within SR-183:* SR-183 reports every function
strictly over the threshold with its complexity and source-line count and a
never-graded per-module public-symbol count; compares against the stamped
tab-separated baseline both ways; reports the bare census when unstamped;
exits zero in reporting mode and nonzero on either direction in gating mode,
naming the three sanctioned remedies; re-stamps writing nothing else; honours
no per-site suppression. Each is a row clause above; the metric, the
standard-library clause and the wiring clauses say how and where, gating only
where this repository opts in, as SR-183's title says. *TC-202 and TC-203
against the row:* each added sentence (the asynchronous forms, the cache
directory, the standard library, the shipped and this repository's profile;
the three remedies named, the re-stamp comparing nothing) states a row
clause; neither case states anything the row does not.

**Considered and kept.** docs/stack.ini, docs/complexity-baseline: boundary
files, admitted in a design row. "DevStg": ladder labels. "census", "config"
(module stems): English words. "else:-if", "def", "a and b or c" in TC-202:
the Python constructs the metric scores, not kit code. "SLOC", "TSV": the
general terms.

**For the coordinator (a reading, not a stop).** "prints the three sanctioned
remedies on a finding": the command prints the three named escapes
(decompose outward, a data table, define the error out of existence) on a
growth finding; an improvement finding instead names its own remedy,
re-stamp downward or delete the row. TC-203 already reads the clause that way
("a function pushed above its entry is reported with the delta and the three
sanctioned remedies"), and SR-183 says the gating message "names the three
sanctioned remedies". Kept verbatim; the new test drives the growth reading.
If the sitting reads "a finding" as every divergence, the row is returned.

**Tests added.**
- metric (`Implements: TC-202`, tagged whole): `test_async_loops_and_nested_async_defs_score_like_their_plain_forms`
  (breakage: the loop kinds lose the asynchronous for);
  `test_the_census_does_not_read_a_bytecode_cache_directory` (breakage: the
  walk's cache test dropped); `test_the_checker_imports_the_standard_library_alone`
  (breakage: the checker gains a third-party import);
  `test_the_shipped_stack_profile_arms_no_complexity_step` (breakage: the
  template's commented complexity section uncommented);
  `test_this_repository_arms_the_census_in_enforce_mode_over_scripts_and_tests`
  (breakage: the profile's step command in warn mode). The module's conftest
  import gains `ROOT`, and `configparser`, `sys` and `Path` are imported.
- CLI (`Implements: TC-203`, tagged whole, a slow module):
  `test_a_growth_finding_names_the_three_sanctioned_remedies` (breakage: the
  third escape cut from the remedies text);
  `test_a_restamp_rewrites_the_baseline_and_compares_nothing` (breakage: the
  re-stamp taken only when no baseline exists).

**Cases amended.** TC-202, `method`: the added arms stated; the boolean
operation, the white paper's three examples (by score), the strict boundary
and the container kinds in words. TC-203, `method`: the three remedies named,
the re-stamp arm added; the fixture directory, the script, the modes and the
include glob in words.

### LLR-209 (SR-181; TC-207) — amended: detail; TC-207 amended: method

"Phase rule" below is `tests/test_phase_rule.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title: "The authoring-time stage-decrease rule: a lowering edit must carry an off-phase tag" | kept verbatim | (the detail's clauses) |
| the predicate that reads a registry edit as a scope change | kept verbatim | (the clauses below) |
| loads the live spine and the same spine at HEAD, derives the effective stage on both sides through the module's own producer | kept, HEAD now "the current commit", the producer "the stage derivation's own" | phase rule `test_a_lowering_edit_in_the_STANDING_phase_FIRES` (the decrease it reports is the two derived stages), `test_the_committed_baseline_is_a_settled_IMPL_spine` |
| returns nothing at all unless the live stage is strictly LOWER than the committed one - so the rule costs a comparison on every ordinary edit and only walks rows on a decrease | kept verbatim | `test_the_committed_baseline_is_a_settled_IMPL_spine` (no edit), `test_a_NEW_DRAFT_cannot_lower_the_effective_stage_AT_ALL` (an edit with an equal stage: nothing); the cost clause is its consequence |
| the one permitted decrease is the exact ordered pair DevStg-LLReqs -> DevStg-Arch (`_EXEMPT_DECREASE`), the decomposition cycle, matched as a pair and not as a destination: a two-rung drop that merely ENDS at Arch still fires | kept, the constant's name dropped (the pair is stated in words already) | `test_the_LLREQS_to_ARCH_decrease_is_EXEMPT`, `test_a_TWO_RUNG_decrease_that_merely_ENDS_at_Arch_is_NOT_exempt` |
| the attributed set is every stage-affecting input (`_ATTRIBUTED_ROWS`), not the spine tiers alone, so a component-only or boundary-only edit that lowers the reading is attributed | kept, the table's name dropped | `test_a_COMPONENT_ONLY_decrease_FIRES`, `test_a_BOUNDARY_ONLY_decrease_FIRES` |
| a row is attributed when it is NEW on the live side or when one of its stage-affecting cells moved | kept verbatim | `test_a_lowering_edit_in_the_STANDING_phase_FIRES` (new), `test_a_REDRAFTED_child_in_the_standing_phase_FIRES` (a Status moved), `test_a_COMPONENT_ONLY_decrease_FIRES` (a Standing moved) |
| compared case-insensitively on the stripped cell | kept verbatim | **new** `test_a_cell_moved_only_in_case_or_spacing_is_not_attributed` |
| the phase a new tag must differ from is the STANDING phase, derived as max(Phase) over the non-Drafted rows of the BEFORE side | kept, "the largest Phase" for the pseudo-call | `test_an_ALREADY_OPEN_LOWER_phase_also_satisfies_the_rule` (the largest of two phases); **new** `test_the_standing_phase_is_the_recorded_phase_of_the_settled_rows` (a Drafted row in a later phase left out) |
| the same basis the recorded `phase =` field is derived from, so the rule and the field cannot come to mean different things | kept, "the stage record's phase field" | **new** `test_the_standing_phase_is_the_recorded_phase_of_the_settled_rows` (the record's phase and the rule's remedy, one more than it, on one fixture) |
| a row carrying that standing phase is the finding; a row carrying any other phase - a new higher one, or an already-open lower one - satisfies the rule | kept verbatim | `test_a_lowering_edit_in_the_STANDING_phase_FIRES`, `test_the_same_edit_with_a_NEW_phase_tag_PASSES`, `test_an_ALREADY_OPEN_LOWER_phase_also_satisfies_the_rule` |
| a FRAME row (`_PHASELESS_KEYS`: the boundary and partition rungs, repo-global and dropping every phase at once) has no phase cell to tag, so its finding reports the decrease and names its cause | kept, the set's name now "a row of the boundary or partition registry, whose rungs are repo-global and drop every phase at once" | `test_a_COMPONENT_ONLY_decrease_FIRES` (the row and the drop), `test_a_TWO_RUNG_decrease_that_merely_ENDS_at_Arch_is_NOT_exempt` (the cell that moved), `test_a_BOUNDARY_ONLY_decrease_FIRES` |
| off git there is no before-state and the function returns the empty list rather than a complaint | kept verbatim | `test_without_git_the_rule_has_NOTHING_TO_SAY` |
| the carrier is `main`'s `--phase-rule` mode: findings print as WARN and exit 0, and `--strict` alone promotes them to FAIL | kept, "the stage derivation's phase-rule mode", "strict checking alone" | `test_the_CLI_is_WARN_FIRST_and_STRICT_promotes` |
| the rule is deliberately not wired into any gate's strict trio, so the promotion is one call-site edit and no predicate change | kept verbatim | **new** `test_no_gate_runs_the_phase_rule` (the harness runs the derivation only for freshness; no declared step, the shipped profile, CI workflow or commit hook runs the mode) |

The rationale is unchanged: it argues authoring-time checking against a
stored counter, the one-permutation exemption and warn-first arming, and
states no behaviour beyond the detail's.

**Row rule 3.** *LLR-209 within SR-181:* SR-181 requires a decrease to carry
an off-standing phase on every row it added or moved a stage-affecting cell
on, exempts exactly DevStg-LLReqs to DevStg-Arch, reports a frame row with its
cause, degrades silently with no committed state and is warn-tier, wired into
no strict exit; each is a clause above, the new tests drive the last and the
two attribution details, and the row adds no class SR-181 does not state.
*TC-207 against the row:* its added sentences state the case-and-spacing
comparison, the standing phase's basis and the unwired mode, each a row
clause; the rest is unchanged and the row states each of its claims.

**Considered and kept.** "DevStg" (inner capital): ladder labels, the rung
vocabulary. "registry" (module stem): the English word ("the boundary or
partition registry"), no module named. "Phase", "Drafted": a registry cell and
a status value, as vocabulary.

**Tests added** (tests/test_phase_rule.py, a slow module; each
`Implements: TC-207`, the evidence cell regenerated):
- `test_a_cell_moved_only_in_case_or_spacing_is_not_attributed`. Breakage:
  the before side's cell compared raw (`if (was.get(c) or "").strip().lower()`
  becomes `if (was.get(c) or "")`).
- `test_the_standing_phase_is_the_recorded_phase_of_the_settled_rows`.
  Breakage: the standing phase read over every before-side row (the
  comprehension's `if not spine_rules.is_drafted(r)` becomes `if r`).
- `test_no_gate_runs_the_phase_rule`. Breakage: the harness's derived-stage
  step command gains the phase-rule flag.

**Case amended.** TC-207, `method`: two sentences state the new arms (the
re-cased and re-spaced cell not attributed; the standing phase the record's,
a later Drafted row moving neither) and the CLI sentence gains "no gate runs
that mode" with where it was looked for; the strict and phase-rule flags and
HEAD are named in words (rule 1 over the whole case).

### LLR-275 (SR-163; TC-204) — amended: detail

"Mapping" below is `tests/test_mapping_purpose.py`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title: "The delivered package's physical universe, enumerated apart from the inventory it grades" | kept verbatim | (the detail's clauses) |
| `delivery_inventory()` returns (sources, exclusions, conditional, generated) | kept, the function now "the delivery census", the four parts named as before | mapping `test_delivery_census_classifies_every_physical_package_source` (unpacks the four) |
| the universe SR-163's checker compares `MAPPING` against | kept, `MAPPING` now "the shipped-file inventory" | mapping `test_real_mapping_has_no_gate_class_findings` (the checker over the real census, through the one delivered path) |
| built without reading `MAPPING` | kept, "without reading the inventory" | **new** mapping `test_the_delivery_census_walks_the_package_tree_and_not_the_inventory` (the inventory emptied, the sources unchanged) |
| sources is the set of physical files under the kit tree, bytecode caches excluded | kept ("Its sources are") | mapping `test_delivery_census_classifies_every_physical_package_source` (sources equal to the classified set, so an unclassified file fails it); **new** `test_the_delivery_census_walks_the_package_tree_and_not_the_inventory` (no cache file among them) |
| exclusions maps a reasoned kit-only source to its reason | kept ("Its exclusions map") | mapping `test_delivery_census_classifies_every_physical_package_source` (the keys); **new** `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator` (every reason non-empty) |
| a skill whose frontmatter scope is this-repo entered with that scope as its reason | kept verbatim | **new** `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator` (the coordinator-cycle skill's files, reason opening "scope: this-repo") |
| conditional lists the (source, destination) copies that materialize only under a profile: the agent hooks, the kit-scope skills once per agent's skills directory, and the knowledge packs | kept ("Its conditional part lists") | mapping `test_delivery_census_classifies_every_physical_package_source` (the sources); **new** `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator` (each agent's hook pair, a kit-scope skill once per agent's skills directory, a knowledge pack) |
| generated lists the (generator source, destination) outputs a fresh scaffold writes with no `MAPPING` row of their own: the license and version stamps, the traceability report, the open-items page and the directories kept by a generated .gitkeep | kept, "with no inventory entry of their own" | **new** `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator` (each named output with its generator source, every kept directory) |
| which name the generator source whose `MAPPING` reference they inherit | kept, "whose inventory reference they inherit" | mapping `test_generated_output_inherits_its_generator_mapping`; **new** `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator` (each generator source is a physical source) |

The rationale is unchanged: it argues the independent walk, the reasoned
exclusions and the generator's inherited reference, and states no further
behaviour.

**Row rule 3.** *LLR-275 within SR-163:* the census is the universe the
mapping is graded over; enumerating it apart from the inventory is what lets
SR-163's "a shipped file absent from it" be reported, and its exclusion,
conditional and generated parts are SR-163's "recorded exclusions" and
"generated outputs mapping through their generator". It states no finding
class or policy of its own, so it neither exceeds nor contradicts SR-163.
*TC-204 against the row:* TC-204's "independent universe" sentence states
the walk of every physical source, its three classifications and the
separately enumerated generator outputs inheriting their generator's
reference; it states nothing the row does not. (Its reader sentence, three
elements where the reader now yields four, is LLR-203's and LLR-276's,
slice 1's ruling 3; not this row's.)

**Considered and kept.** "census" (the scanner's module-stem hit): the
English word, "the delivery census", as the trajectory rows already use it;
no module is named. ".gitkeep": the file name git conventionally keeps an
empty directory with, written by the scaffold; not a kit code file.

**Tests added** (tests/test_mapping_purpose.py, both `Implements: TC-204`,
the evidence cell regenerated, a traced cell):
- `test_the_delivery_census_walks_the_package_tree_and_not_the_inventory`.
  Breakage: in the scaffolder, the census's source filter
  `if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"`
  replaced by `if p.relative_to(KIT).as_posix() in {e.src for e in mapping_entries()}`.
- `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator`.
  Breakage: the open-items page's generated pair deleted from the census.

**Case amended.** None: TC-204's method already states the independent
walk, the classification and the generated outputs the new tests drive.

## 6. Red first: the breakage runs

The behaviour existed, so each new or newly tagged test was proved by a
byte-exact breakage of one kit file (a registry or a stack profile where the
clause is this repository's wiring), one test node, the file restored in the
same process and its digest checked (`git status` of the broken files empty
after each run). Run first as each test was added, and again over the
committed tests at `97d4d34eb`; the second run's lines:

| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-003 | placeholder sweep over the requirement tier alone | `test_the_placeholder_sweep_reads_every_spine_tier_and_the_needs` | `AssertionError: assert ['SR placehol...older SN-000'] == ['SR placehol...older SN-000']` | 1 failed in 0.33s |
| LLR-003 | schema sweep over the example rows too | `test_strict_schema_judges_the_real_rows_and_the_tier_vocabulary` | `assert 1 == 0` | 1 failed in 7.37s |
| LLR-003 | the test-case Tier vocabulary dropped | `test_strict_schema_judges_the_real_rows_and_the_tier_vocabulary` | `assert 0 == 1` | 1 failed in 8.47s |
| LLR-003 | an accepted phase read by digit search (the tagged test) | `test_phase_accepted_rule_is_numeric_only` | `assert 0 == 2` | 1 failed in 0.47s |
| LLR-097 | a blocked row not open | `test_rf_a_deferred_or_blocked_citer_keeps_a_shared_doc_live` | `assert ['docs/specs/...ecRef at it)'] == []` | 1 failed in 0.32s |
| LLR-134 | form findings out of the strict failure set | `test_a_form_finding_fails_strict_checking_alone` | `AssertionError: assert 0 == 1` | 1 failed in 0.38s |
| LLR-179 | the EARS advisory joined to the strict exit | `test_the_ears_advisory_never_gates` | `AssertionError: assert 1 == 0` | 1 failed in 0.35s |
| LLR-201 | a seam id beside a spine id not a supplement | `test_each_join_reports_its_own_finding` | `assert False` | 1 failed in 0.27s |
| LLR-201 | the component part-of and superseded-by joins dropped | `test_each_join_reports_its_own_finding` | `AssertionError: assert ['IF IF-001 C...nown CMP-407'] == ['CMP CMP-001...nown CMP-407']` | 1 failed in 0.26s |
| LLR-201 | the interface component tag not joined | `test_each_join_reports_its_own_finding` | `AssertionError: assert ['CMP CMP-001...nown CMP-407'] == ['CMP CMP-001...nown CMP-407']` | 1 failed in 0.26s |
| LLR-201 | a second filesystem read in the rules | `test_the_knowledge_ref_is_the_rules_one_filesystem_read` | `assert {'budget_back...k_advisories'} == {'knowledge_pack_advisories'}` | 1 failed in 0.26s |
| LLR-272 | example and unnamed rows judged | `test_an_example_or_unnamed_row_is_skipped_and_an_assumption_with_no_status_owes` | `assert ['SR SR-000 h...delivered in'] == []` | 1 failed in 0.42s |
| LLR-272 | an assumption with no status owes nothing | `test_an_example_or_unnamed_row_is_skipped_and_an_assumption_with_no_status_owes` | `AssertionError: assert [] == [('DA-001', '...ccepted', [])]` | 1 failed in 0.34s |
| LLR-272 | a chained row with no status labelled Drafted | `test_a_chained_row_with_no_status_is_labelled_in_the_brief` | `assert None` | 1 failed in 7.96s |
| LLR-383 | the decisions record wraps its own id-number reader | `test_the_decisions_record_reads_the_one_id_number` | `assert <function id_number at 0x0000017FBB6BF1A0> is <function id_number at 0x0000017FBB6728E0>` | 1 failed in 0.60s |
| LLR-179 | the EARS advisory widened to design-row details | `test_the_ears_advisory_reads_the_requirement_tier_alone` | `assert (2 == 1)` | 1 failed in 0.36s |
| LLR-156 | the preset writes the attended dials whatever the word | `test_the_preset_and_the_fold_write_the_one_tables_three_dials` | `assert {'operator_ac...ew': 'always'} == {'operator_ac...eview': 'off'}` | 1 failed in 0.49s |
| LLR-156 | a second script holds a copy of the dials | `test_no_other_script_holds_a_copy_of_the_gate_policy_dials` | `assert ['agent_polic...bootstrap.py'] == ['bootstrap.py']` | 1 failed in 1.46s |
| LLR-156 | the scaffold pass runs no migration | `test_the_migration_is_the_scaffolders_own_mode_and_its_scaffold_pass_runs_it` | `assert not True` | 1 failed in 5.84s |
| LLR-156 | the migrate-config mode folds nothing | `test_the_migration_is_the_scaffolders_own_mode_and_its_scaffold_pass_runs_it` | `assert not True` | 1 failed in 0.72s |
| LLR-170 | a class label not in SN-033's words | `test_each_finding_names_its_class_in_sn033s_words` | `assert "SN-050 need cell carries a process citation: 'SR-137'" in "check_need_form: WARN - SN-050 need cell...` | 1 failed in 0.50s |
| LLR-170 | the needs registry not read through the shared loader | `test_an_unreadable_needs_registry_refuses_and_either_carrier_is_read` | `assert 0 != 0` | 1 failed in 0.51s |
| LLR-170 | a plain hyphen separates a declared entry | `test_an_allow_line_with_a_plain_hyphen_declares_nothing` | `assert "carries an implementation identifier: 'PROJECT_STATE.html'" in 'check_need_form: clean (1 need cell...` | 1 failed in 0.53s |
| LLR-170 | the harness runs the need-form step strict | `test_the_harness_runs_the_need_form_step_at_every_stage_and_never_strict` | `assert '--strict' not in ['D:\\ai-template-wt-wi1028\\.venv\\Scripts\\python.exe', 'D:\\ai-template-wt-wi10...` | 1 failed in 0.25s |
| LLR-184 | a description keyed by a label off the ladder (the tagged test) | `test_every_rung_has_a_description_and_nothing_else_does` | `AssertionError: assert {'DevStg-Arch...g-Needs', ...} == {'DevStg-Arch...Release', ...}` | 1 failed in 0.24s |
| LLR-184 | the stage-rule library re-spells a label as a new object | `test_the_stage_rule_library_re_exports_every_ladder_name_it_held` | `assert 'DevStg-Needs' is 'DevStg-Needs'` | 1 failed in 0.24s |
| LLR-277 | the needs file's tiers take the row carriers | `test_the_one_need_tier_loader_reads_each_tier_under_its_own_carriers` | `AssertionError: assert ['docs/requir...er-needs.csv'] == ['docs/requir...der-needs.md']` | 1 failed in 0.27s |
| LLR-382 | the need reader writes its cells as plain text | `test_the_carrier_value_cell_has_one_home_and_reads_none_as_empty` | `assert "['STK-01', 'STK-02']" == 'STK-01;STK-02'` | 1 failed in 0.39s |
| LLR-184 | the ladder's order alphabetized (the tagged test) | `test_the_labels_do_NOT_alphabetize_which_is_why_the_lookup_exists` | `AssertionError: assert ['DevStg-Arch', 'DevStg-Boundary', 'DevStg-Impl', 'DevStg-LLReqs', 'DevStg-Needs', '...` | 1 failed in 0.26s |
| LLR-049 | the process settings' opt-out ignored | `test_the_process_settings_opt_out_silences_the_top_view` | `assert 1 == 0` | 1 failed in 0.81s |
| LLR-172 | the live record's selection no candidate | `test_this_repository_holds_its_record_on_one_row_and_the_others_cite_it` | `AssertionError: assert ['docs/requir... a candidate'] == []` | 1 failed in 0.34s |
| LLR-287 | the panel reverses the given order | `test_the_panel_keeps_the_given_order_and_says_when_the_commit_is_read` | `assert 120 < 8` | 1 failed in 0.29s |
| LLR-287 | the caption's render-time clause dropped | `test_the_panel_keeps_the_given_order_and_says_when_the_commit_is_read` | `assert 'read from git when this page is rendered' in '<section id="retired" class="panel" role="tabpanel" a...` | 1 failed in 0.31s |
| LLR-287 | the census count not passed | `test_the_view_is_empty_until_a_record_exists_and_counts_the_census` | `assert '3 ids retired before the record began' in '<section id="retired" class="panel" role="tabpanel" aria...` | 1 failed in 0.37s |
| LLR-287 | no empty lists with no record | `test_the_view_is_empty_until_a_record_exists_and_counts_the_census` | `AssertionError: assert None == ([], [])` | 1 failed in 0.33s |
| LLR-287 | the retired tab placed first | `test_the_retired_tab_follows_the_process_tab` | `assert 19451 < 19313` | 1 failed in 0.83s |
| LLR-287 | the as-of stamp kept in the compared view | `test_the_freshness_view_drops_the_stamp_and_only_unresolved_commits` | `assert '<p class="as...02"></code>\n' == '\n<code clas...02"></code>\n'` | 1 failed in 0.29s |
| LLR-373 | the scan keeps an id no row declares | `test_every_membership_reader_reads_the_one_join` | `assert (0 == 1)` | 1 failed in 0.34s |
| LLR-373 | the top view keeps an id no row declares | `test_every_membership_reader_reads_the_one_join` | `KeyError: 'CMP-404'` | 1 failed in 0.32s |
| LLR-373 | the connectivity warns stop reading the join | `test_every_membership_reader_reads_the_one_join` | `assert False` | 1 failed in 0.30s |
| LLR-373 | the component view lists modules through the join | `test_the_modules_are_listed_from_the_declarations_and_no_join` | `AssertionError: assert [] == ['project-tra...pts/alpha.py']` | 1 failed in 0.33s |
| LLR-373 | the render's top view a wrapper | `test_the_containment_render_and_the_bound_share_one_top_view` | `AssertionError: assert <function <lambda> at 0x000002BD77AE4180> is <function component_top_view at 0x00000...` | 1 failed in 0.29s |
| LLR-374 | a generator lacking one entry reaches the rule | `test_a_generator_lacking_either_entry_leaves_the_rule_silent` | `TypeError: 'NoneType' object is not callable` | 1 failed in 0.31s |
| LLR-387 | the walk drops an entry's whole line | `test_the_one_walk_returns_each_entry_whole_and_each_other_line_by_number` | `AssertionError: assert [(1, 'first',...t entry', '')] == [(1, 'first',...first entry')]` | 1 failed in 0.55s |
| LLR-181 | a script's declared-line reader not the lowercasing adapter (tagged test) | `test_the_five_declared_line_names_are_one_function` | `assert <function read_declared at 0x0000022B24032F20> is <function read_declared_lower at 0x0000022B24032FC0>` | 1 failed in 0.39s |
| LLR-181 | the lowercasing adapter keeps case (tagged test) | `test_the_subagent_copy_diverges_only_where_its_docstring_now_says` | `assert 'DeNy' == 'deny'` | 1 failed in 0.40s |
| LLR-181 | the git read answers a refused command's output | `test_the_git_read_answers_no_value_on_any_failure` | `AssertionError: assert '' is None` | 1 failed in 0.47s |
| LLR-181 | the scope-cell reader admits a semicolon | `test_the_scope_cell_reader_admits_a_list_of_plain_tokens_alone` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.38s |
| LLR-181 | a script outside the package defines the spec-folder reader | `test_the_shared_package_is_themed_and_holds_its_readers_alone` | `assert [('schedule.p...d_spec_rows')] == []` | 1 failed in 1.14s |
| LLR-195 | a body under four lines counted | `test_a_body_under_four_lines_is_not_counted` | `AssertionError: assert '0 group(s)' in 'check_dupes_census: 1 group(s) / 1 redundant copy/copies / 3 redund...` | 1 failed in 0.52s |
| LLR-195 | a bytecode cache directory walked | `test_a_bytecode_cache_directory_is_not_walked` | `AssertionError: assert '0 group(s)' in 'check_dupes_census: 1 group(s) / 1 redundant copy/copies / 5 redund...` | 1 failed in 0.51s |
| LLR-195 | the census step declared in the process layer | `test_this_repository_runs_the_census_as_a_product_step_from_impl` | `AssertionError: assert 'process' == 'product'` | 1 failed in 0.25s |
| LLR-202 | every run takes the staged branch | `test_the_hat_refs_arm_warns_only_on_the_staged_run` | `AssertionError: assert 'perspective record did not' not in 'check_traje... say which\n'` | 1 failed in 3.12s |
| LLR-206 | an asynchronous loop no loop | `test_async_loops_and_nested_async_defs_score_like_their_plain_forms` | `AssertionError: assert 3 == 5` | 1 failed in 0.28s |
| LLR-206 | the census reads a bytecode cache directory | `test_the_census_does_not_read_a_bytecode_cache_directory` | `AssertionError: assert 'cached' not in ['cached', 'simple', 'tangled']` | 1 failed in 0.29s |
| LLR-206 | the checker imports a third-party package | `test_the_checker_imports_the_standard_library_alone` | `assert {'argparse', ...ytest', 'sys'} <= {'__future__'..._bisect', ...}` | 1 failed in 0.28s |
| LLR-206 | the shipped profile declares a complexity step | `test_the_shipped_stack_profile_arms_no_complexity_step` | `AssertionError: assert not True` | 1 failed in 0.28s |
| LLR-206 | this repository's step runs in warn mode | `test_this_repository_arms_the_census_in_enforce_mode_over_scripts_and_tests` | `AssertionError: assert 'warn' == 'enforce'` | 1 failed in 0.28s |
| LLR-206 | a growth finding names two remedies | `test_a_growth_finding_names_the_three_sanctioned_remedies` | `assert 'define the error out of existence' in 'check_complexity: FAIL - project-trajectory/scripts/mod.py::...` | 1 failed in 0.68s |
| LLR-206 | a re-stamp over a baseline compares | `test_a_restamp_rewrites_the_baseline_and_compares_nothing` | `assert 1 == 0` | 1 failed in 0.68s |
| LLR-209 | a re-cased cell attributed | `test_a_cell_moved_only_in_case_or_spacing_is_not_attributed` | `assert 4 == 1` | 1 failed in 2.22s |
| LLR-209 | a Drafted row moves the standing phase | `test_the_standing_phase_is_the_recorded_phase_of_the_settled_rows` | `assert 0 == 1` | 1 failed in 1.78s |
| LLR-209 | the harness runs the phase rule | `test_no_gate_runs_the_phase_rule` | `assert '--phase-rule' not in '#!/usr/bin/...    main()\n'` | 1 failed in 0.30s |
| LLR-275 | the census sources read from the inventory | `test_the_delivery_census_walks_the_package_tree_and_not_the_inventory` | `AssertionError: assert set() == {'AGENTS.temp...late.md', ...}` | 1 failed in 0.54s |
| LLR-275 | the open-items page not named with its generator | `test_the_census_reasons_each_exclusion_and_names_each_outputs_generator` | `assert ('scripts/gen_open_items.py', 'docs/open-items.html') in (('LICENSE', 'docs/kit-license'), ('scripts...` | 1 failed in 0.34s |
<!-- fig: cmd="python D:/rt1028/s3/breakage.py D:/rt1028/s3/break_<A|A2|B|B2|C|D>.json (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="97d4d34eb" -->

## 7. The held rows: a clause the code does not do (for the coordinator's ruling)

The brief: where the code does not do what a clause says, stop and report it,
never cut it. Each row below is left exactly as accepted, so it stays on the
standing list and owes nothing yet. Each has a drafted rewrite outside the
repository (the code names scrubbed, every other word kept, the stale clause
kept as written) for the ruling to finish, and the tests its other undriven
clauses need, each with its breakage (scratch, outside the repository:
`D:/rt1028/s3/audit/LLR-NNN.json`, `.draft.json` for LLR-187, LLR-194 and
LLR-204, with the evidence in `.stop.md` and the tests in `.test.py` beside
them). Three of the eight are one re-key, so one ruling can serve them.

**The rung the strict promotion moved to (LLR-147, LLR-169, LLR-204).** The
gate harness's comment beside the traceability step records it: "the retired
tag said 'from the DevStg-Tests BAR on', which under the bar's min-fold meant a
fully decomposed spine — the same repo, named by its rung instead of by the bar
that implied it"; the threshold is now the implementation rung.

- **LLR-169** (SR-149; TC-163): "Wired into [the gate harness] at EVERY stage
  with [the strict flag] added from DevStg-Tests on". The harness adds it from
  DevStg-Impl on: read over every rung, the vocabulary step runs warn-only at
  DevStg-Tests and strict at DevStg-Impl and DevStg-Release. Also undriven, the
  code doing it: the text-suffix filter, one finding per offending line, and
  the wiring itself (two tests drafted).
- **LLR-204** (SR-163; TC-200): "failing only when the caller asks for the
  strict arm, which the harness appends from the tests rung onward". The
  harness runs the step, and appends the strict arm, only from the
  implementation rung; the test that pins it (tagged TC-006 and TC-237, not
  TC-200) says the threshold moved there. Its second stale clause: "its four
  finding classes", five since slice 1 added the malformed entry (slice 1
  changed LLR-203's "the four finding classes" for the same reason).
- **LLR-147** (SR-049; TC-141), in the aside its live obligation keeps: "the
  itemized 'SN has no SR' listing remains [the traceability check's] orphan
  rule at DevStg-Tests strictness". The orphan rule gates where the harness
  runs the traceability step strict, from DevStg-Impl. The brief's rewrite
  (the dead history frame dropped, the coverage-rung obligation kept whole) is
  drafted, the phrase kept verbatim. TC-141's method also names a pin "between
  [the traceability check] and [the stage-rule library] across the
  separator/empty/absent-cell battery (in the rule-sync tests)" that no longer
  exists (the parse has one home, and the pin retired with the copy, as the
  row itself says), so TC-141 is owed an amendment with the row.

Proposed, for all three: the rung label reworded to DevStg-Impl (the same
repositories, by the harness's own comment), a MEANING change each sitting
judges, with the harness tests that pin the rung tagged to TC-163, TC-200 and
TC-141; LLR-204's "four" becomes "its finding classes". The alternative is the
rows filed with WI-1018's stale-meaning cases.

**LLR-197** (SR-157 and SR-049; TC-193, TC-439): the shared spine
vocabulary's own row. Three clauses no longer hold. (1) "The module imports
only csv and re and no sibling of scripts/": it also imports the standard
library's io, collections and pathlib and its own package's configuration
module; the second half holds. (2) "NOT CLAIMED: is_example still has a third
home in [the release-checklist generator], pinned by [a rule-sync test] rather
than consolidated": consolidated at WI-448's slice 4, the generator now binding
the shared predicate and the test asserting identity. (3) The rationale's "the
readers straddle nothing today (every consumer is CMP-006), so no kernel
declaration is warranted yet, and the multi-membership advisory keeps surfacing
the module if that changes": the module is on the declared shared-kernel list,
its readers span four components, and the advisory is retired (TC-459's
expected says so). Proposed: (1) "imports only the standard library and its
own package, and no sibling of the scripts directory"; (2) the NOT CLAIMED
sentence restated as the generator binding the same placeholder test; (3)
"its component header names CMP-006, and it is declared on the shared-kernel
list because its readers span every component". Each is a meaning change for
the sitting. Two existing tests drive the emitter and schema clauses and want
tagging to TC-193. TC-439 states more than the row (the module-key folding),
before this slice.

**LLR-135** (SR-157; TC-128): "the significant words are alphabetic runs of
four characters or more, lowercased". The paraphrase advisory's word pattern
is letters and underscores (`[a-z_]{4,}` over the lowercased text), so a token
joined by an underscore is one word to the code and two to the clause. Small,
but the clause and the code disagree on such input. Proposed: reworded to
"runs of four or more letters or underscores, lowercased" (a meaning change),
or the code changed to the clause in a later row. Three tests are drafted (the
child's share of its long words, lowercase and the four-letter floor; the
advisory never gating, shared with LLR-179, whose half landed; the warning and
report line), and the clause's "the declared threshold" holds two literals
(0.55 for an SR rationale against its requirement, 0.6 for a design row),
which is not false.

**LLR-185** (SR-139; TC-180): "It holds the DECLARED derivation input set as
one list (the spine registries by logical name with their carrier
alternatives, plus the declared dials)". The input list holds no dials file:
its comment records the operator's ruling of 2026-08-21 that the process
settings are deliberately not an input (dials govern who may accept, not what
stage is derived), and an existing test asserts that a process-settings edit
does not move the fingerprint. Proposed: "plus the declared dials" removed (a
removal, PROCESS.md section 5's, the coordinator's), or reworded to the code
(the spine registries, the external, component and assumption registries and
the test-evidence record; no process dial, by that ruling), with that test
tagged to TC-180. One new test and nine tags of existing untagged tests are
drafted.

**LLR-187** (SR-162; TC-182): "At the IF entries in this module's
required-field and closed-vocabulary tables, endpoint pairs and the closed
discrete/variable signal vocabulary are declared as this row's observables".
The interface entries hold the id, owner, channel, version and status cells and
close the channel and status vocabularies; the signal and endpoint-pair cells
left the interface registry (the endpoint pair at WI-455, the signal at variant
F). TC-182's signal arm is as stale: its evidence test drives the channel
vocabulary. This is WI-1105's ground (SR-162's retired `signal` clause, whose
Done-when reads SR-162's design rows). Proposed: left to WI-1105.

**LLR-194** (SR-164; TC-189): "NOT DISCHARGED: SN carries no [required-field]
or [closed-vocabulary] entry, ...". The closed-vocabulary table has carried a
need-tier Status entry since 2026-08-17 (`01da655ec`), a week before this
row's text first appeared, read by the always-on integrity check (not by the
strict schema sweep, so the sentence's last half holds). The row's point (no
scope entry, no scope checker) is true. Proposed: "SN carries no scope entry
in the required-field or closed-vocabulary tables (its one closed-vocabulary
entry, Status, is read by the always-on integrity check)", a meaning change.
Also: TC-189's method says a missing required interface column is "gated only
under [the strict flag]", while its own test asserts exit 0 on a strict run
(the interface tier's required fields are advisory at every gate).

## 8. The standing list by tier, before and after

The traceability check's standing list (`row_text_gate.standing_findings` over
the working tree, counted by tier, class and cell):

| Tier | At the base `76037cb76`: rows / tokens | Classes (source / name) | Cells | Now: rows / tokens | Classes | Cells |
|---|---:|---|---|---:|---|---|
| SN, SR, IF, CMP | 0 / 0 | — | — | 0 / 0 | — | — |
| LLR | 121 / 464 | 58 / 406 | detail 444, rationale 18, title 2 | **94 / 361** | 41 / 320 | detail 346, rationale 13, title 2 |
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts ." rev="76037cb76 (before); 97d4d34eb (now)" -->

The twenty-seven rewritten rows carried 103 tokens and none is on the list now.
What stays from this slice's list is the eight held rows (38 tokens: LLR-135 1,
LLR-147 6, LLR-169 2, LLR-185 2, LLR-187 3, LLR-194 5, LLR-197 15, LLR-204 4);
the rest are slices 4 and 5's, LLR-386 among them, and D6's re-cuts. `trace.py
--root . --strict` and `check_trajectory.py --root . --strict` exited 0 before
every commit, and the hook's `row-text-no-code` step read `ok` on each. At the
tip: `WARNING (advisory): ... +351 more no-code advisory(ies) in the report
(361 in all)`, `Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0
integrity=0 verified-mechanized=134 verified-demonstrated=7 verified-vouched=0
budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=241
interface-findings=0 ac-advisories=1 paraphrase-advisories=1`, and
`check_trajectory: clean (1104 work item(s), 980 done (89%), 37 cancelled,
graph acyclic).` (its one WARN, WI-910 and WI-964 sharing a spec of record, is
the base's).
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="97d4d34eb" -->

## 9. The tests run

`-n 6`, `--basetemp` under `D:/rt1028/s3/`. Each commit ran every module
holding the tests of the cases verifying its rows (the evidence modules of
every case naming one of them), the modules it added tests to, and the four
whole-tree modules (import layers, the size and complexity ratchets, dogfood
sync); the final union ran those and the plan's section 10.2 list together
over the last tree.

- `95f0938b4` (the SR-157 rows): the registry checks, trace, trajectory, trace
  rules, coherence, snapshot readers, policy one-home and evidence-join
  modules with the four: `419 passed, 2 skipped, 15 warnings in 839.32s
  (0:13:59)`. The first commit attempt failed the hook's complexity ratchet on
  one new test (cognitive 20 over 15); it was decomposed into helpers, re-run
  (`25 passed in 16.67s`) and re-proved by its breakage, and the commit passed.
- `3477f2229` (LLR-179's tier clause): trace rules with the four: `106 passed,
  1 skipped in 31.26s`.
- `45b685a51` (the stage, carrier and acceptance rows): the baseline snapshot,
  bootstrap, need-form, kitlib ladder, process config, rule sync, snapshot
  readers, spine carrier and text-then-act modules with the four: `661 passed,
  1 skipped in 845.68s (0:14:05)`. One new rule-sync test was decomposed
  before it for the same ratchet.
- `97d4d34eb` (TC-179's tag): the kitlib ladder with the four: `63 passed, 1
  skipped in 5.99s`.
- `a4c4bc3e8` (the architecture rows): check lane, component headers, the
  component registry, the component view, policy one-home, the retired
  dashboard, seam import forms and the trajectory architecture modules with
  the four: `359 passed, 1 skipped in 85.18s (0:01:25)`.
- `36aac6019` (the inventory and check rows): bootstrap, the complexity
  checker and its command line, the duplicate census, handback, integrate
  admission, mapping purpose, phase rule, rule sync, step path trigger and
  the trajectory staged modules with the four: `512 passed, 1 skipped in
  405.24s (0:06:45)`.
- The final union at `97d4d34eb`, fifty-one modules: every module above, the
  plan's section 10.2 list (mapping purpose and its command line, bootstrap,
  dogfood sync, kit-path invariant, profile, RESYNC pack, trace, trace rules,
  trace interfaces, contract home, check harness, pre-commit hook, text then
  act, prompts, rule sync, decomposition rubric, guardrails payload), the
  stage ladder, both no-code modules and the smoke budget:
  `1937 passed, 3 skipped, 15 warnings in 2162.38s (0:36:02)`.
- `check_docs.py --root .`: `check_docs: OK - 3850 doc(s), 3903 intra-repo
  link(s), 0 broken.` (with this record in the tree).
- `run_menu.py smoke`, once, at `97d4d34eb`: exit 0; the console's no-code
  line `... +351 more no-code advisory(ies) in the report (361 in all)`;
  `Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0 ...
  components=4 component-findings=0 interfaces=241 interface-findings=0
  ac-advisories=1 paraphrase-advisories=1`; `check_trajectory: clean (1104
  work item(s), 980 done (89%), 37 cancelled, graph acyclic).`; `check_docs:
  OK - 3849 doc(s), 3900 intra-repo link(s), 0 broken.`; `check_resync: OK, no
  shipped path changed (base 76037cb7699a17c91bfa383571e3c1b0972fef81)`; the
  tier `4311 passed, 3 skipped, 15 warnings in 129.52s (0:02:09)` (membership
  4314, from slice 2's 4288, under `max-tests = 4405`: no re-stamp) and the
  report-only CPU line (`smoke budget: CPU 879.2 s vs 540 s cpu-seconds; wall
  130.4 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`),
  which the checks do not fail on. The record's commit adds only this file.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="each commit's tree, as named; the union at 97d4d34eb" -->
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="97d4d34eb" -->

## 10. Found, not fixed, and for the coordinator

1. **The eight held rows** (section 7): a ruling on each, or on the rung
   re-key for three of them at once, before their rewrites can land. Each
   draft keeps the stale clause as written; with a ruling, applying one is a
   text edit, the tests already drafted, and the case amendments that
   follow (TC-141, TC-163, TC-180, TC-200 and, for LLR-197, the tags of two
   tests to TC-193).
2. **LLR-172's "the one home that already reads
   docs/requirements/components.toml and already emits CMP findings"** is
   broader than the code read literally: the scaffolder, the record checks,
   the dashboard and the component view read the component registry too, and
   the traceability check reports its own component integrity findings. What
   it carried at its acceptance holds: the derivation record's cells are
   judged only in the component conformance pass, so there is no second answer
   to "is this partition recorded". Kept verbatim (narrowing it is a meaning
   change); if the sitting returns it, the narrowed wording would be "the one
   home of the component registry's conformance rules".
3. **LLR-206's "prints the three sanctioned remedies on a finding"** holds for
   a growth finding, which is how TC-203 reads it and what the new test
   drives; an improvement finding tells the author to re-stamp downward or
   delete the row instead. Kept verbatim; a sitting reading "a finding" as any
   divergence will return it.
4. **LLR-373's "which the right-sizing rule and the containment render
   share"** is driven by an identity pin (the render's top-view derivation is
   the bound's object). It also fails on a wrapper that changes no behaviour;
   the alternative reading is that the clause is descriptive.
5. **LLR-097's blocked citer** is driven in process: a blocked status can no
   longer be written (the converter refuses it, and the trajectory check's
   comment says no loader reaches it). The clause is true of the rule and
   unreachable through any supported route.
6. **Titles and words kept that are also module stems.** LLR-201's title
   "Checker cross-row coherence module below its engine", LLR-383's and
   LLR-170's "decisions", and "registry", "census" and "config" in several
   rows are English words for what the text describes, never written as code;
   the check admits them and row rule 1 reads them as words. A sitting may
   read "coherence module" in LLR-201's title as naming the module; its
   rewording ("the checker's cross-row rules in one module below its engine")
   would be a title change.
7. **Parent-fit readings a sitting may raise, none new with this slice's
   rewording:** LLR-141 cites SR-170, whose acceptance gives the freshness skip
   to SR-006 (it cites both); LLR-387 describes the provenance and
   kernel-modules allow-list readers under SR-158; LLR-202's commit-time
   warning sits under SR-161, a review requirement; LLR-181's scope-cell
   reader's refusals sit under SR-166, a delivery requirement. Each row's
   rule-3 paragraph says why it neither exceeds nor contradicts its parent.
8. **Cases that state more than their rows, before this slice:** TC-439 (the
   module-key folding, which LLR-197 does not mention) and TC-189 (a missing
   required interface column "gated only under" the strict flag, while its
   own test asserts exit 0 on a strict run). Neither is amended here.
   TC-204's stale three-part reader sentence (slice 1's ruling 3) is
   unchanged; its evidence gains LLR-275's two tests (a traced cell).
9. **Stale code comments outside the slice's rows:** the traceability check's
   module description ("orphans are a DevStg-Tests+ gate criterion") and two
   need-form docstrings ("not wired into" the gate harness "at any stage")
   carry the re-key of section 7. Not edited: no kit source is in this
   slice's scope.
10. **Two non-gating warnings at the commits.** The duplicate census reads 3
    groups, 3 copies, 37 lines against the stamped 2, 2, 32 at every commit of
    this slice, the base included (no kit source changed here). The
    readability check's flag axis reports boolean-literal call sites the new
    tests add (`False` and `True` arguments to the scaffolder's preset and the
    snapshot's seed); its own line says no gating measure moved.
11. **A lint finding outside the slice.** `ruff check` over the tests reports
    an unused import in `tests/test_migrate_vocabulary_record.py`, a module
    this slice does not touch; it is in the base tree. Neither the hook (its
    format check only) nor the smoke run (which declares no lint step) reads
    it.

## 11. Rows amended, acts owed, and the sitting's size

- **Amended, `Accepted`, now drifting** (text only; the evidence cells the tags
  regenerate are traced and owe nothing):
  - design rows (27): LLR-003, LLR-097, LLR-134, LLR-179, LLR-260, LLR-272,
    LLR-383, LLR-049, LLR-141, LLR-156, LLR-170, LLR-277, LLR-287, LLR-374,
    LLR-382, LLR-387, LLR-202, LLR-206, LLR-209 and LLR-275 (`detail`);
    LLR-172, LLR-181, LLR-184, LLR-195, LLR-201, LLR-302 and LLR-373
    (`detail`, `rationale`);
  - test cases (24): TC-003, TC-049, TC-127, TC-152, TC-174, TC-176, TC-179,
    TC-190, TC-197, TC-198, TC-202, TC-203 and TC-207 (`method`); TC-100,
    TC-164, TC-166, TC-270, TC-272, TC-435, TC-436, TC-438, TC-440 and TC-447
    (`method`, `expected`); TC-300 (`method`, `expected`, `parameters`).

  Owed: each one's re-acceptance (the amendment act), to automated
  adjudication. `docs/ratify/CURRENT.md` lists nineteen chains, all
  "waiting for automated adjudication": SR-006, SR-138, SR-139, SR-140,
  SR-147, SR-150, SR-157, SR-158, SR-159, SR-161, SR-163, SR-165, SR-166,
  SR-169, SR-170, SR-181, SR-182, SR-183 and SR-226. No SR is amended.
- **WI-1018:** B9 closed, both halves (LLR-172 and TC-166); the coordinator
  narrows WI-1018 at the merge.
- **Not amended:** the eight held rows (section 7) and their cases; every
  other row. No id was minted; the watermark did not move. No status moved,
  no snapshot taken, no decision record written.

**The sitting's size.** The amendment brief's evidence for these fifty-one
rows, assembled by the amendment brief's own assembler over this tree, is
143,775 characters (the rows' before and after 132,512, the tier questions
8,243, the identity lines 2,270), and the amendment template 14,709: about
158K, under the 400K ceiling. The eight held rows, once ruled and amended
with the cases their rulings reach (TC-141, TC-163, TC-180, TC-193, TC-200
and perhaps TC-128, TC-182 and TC-189), would add about 50K by the brief's
3.7K a row.
<!-- fig: cmd="amendment_brief.amendment_values('.', {'Adjudicates': <the 27 design rows and 24 cases>}), each value's length; wc -c project-trajectory/prompts/adjudicate-amendment.template.md" rev="36aac6019" -->

## 12. The coordinator's rulings (2026-12-02)

Given on sections 7 and 10 over `8e5b74904`; applied in `679c25078`. The
principle: a clause that states what the code does not do, and that no need
or operator ruling requires, is a false statement, not a live obligation, so it
is corrected to what the code does. **Each corrected row below is a MEANING
change the sitting judges**, said per row. Each amended row went before its
audit whole again: every clause of title, detail and rationale is tied to a test
its verifying case names; every new or newly tagged test is red by a one-line
breakage (section 12.10); every case whose text must state a clause is amended,
its code names scrubbed. No parent SR names DevStg-Tests (SR-049, SR-149 and
SR-163 checked), so no SR is touched.

### 12.1 The rung: LLR-169, LLR-204 and LLR-147 (ruling 1)

The gate harness promotes the strict arm, and selects the orphan listing's
strict run, from DevStg-Impl; each row now says so.

**LLR-169** (SR-149; TC-163) — amended: detail; TC-163 amended: method,
expected. **MEANING: the rung the strict flag is added from, DevStg-Tests to
DevStg-Impl.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Retired-vocabulary enforcer" | unchanged | — |
| "Walks the tree, classifies each file through in_scope (declared carve-out globs for historical, generated and acceptance-quoting surfaces" | kept, the function now "the scope classifier" | `tests/test_stage_ladder.py::test_the_ruled_carve_outs_are_never_reported`, `::test_a_deep_path_under_a_carved_out_directory_is_still_exempt` |
| "plus a text-suffix filter)" | kept verbatim | **new** `::test_a_file_off_the_text_suffixes_is_not_read` |
| "reports one finding per offending LINE - not per tag, since a line naming three tags is one sentence to rewrite" | kept verbatim | **new** `::test_a_line_naming_several_tags_is_one_finding` |
| "Matching is TAG-SCOPED (a whole-word alternation over the retired G tags), never the word 'gate'" | kept verbatim | `::test_the_WORD_gate_survives_wherever_it_means_a_check_that_can_fail`, `::test_a_retired_tag_in_a_live_surface_is_reported` |
| "Declaration sites opt out through an explicit in-file marker rather than a heuristic" | kept verbatim | `::test_the_allow_markers_exempt_a_declaration_site` |
| "Wired into check.py at EVERY stage with --strict added from DevStg-Tests on" | **"Wired into the gate harness at EVERY stage with strict checking added from DevStg-Impl on"** | **new** `::test_the_harness_runs_the_step_at_every_rung_strict_from_impl` (selected at every rung; strict exactly from DevStg-Impl); the command's two severities `::test_severity_is_WARN_FIRST_and_promotes_under_strict` |
| "mirroring check_trajectory's severity ladder" | kept, "the trajectory check's" | the same new test (the trajectory step promoted at the same rungs) |
| "the surfaces the tags regrow into are authored hardest at the lowest stage" | kept verbatim | (reason) |

All of TC-163's tests sit in the stage-ladder module, which its evidence names
whole. *Row rule 3:* SR-149 asks a severity that warns by default and fails
under strict; which rung the harness promotes at is the design's, and the row
now states the code's. *TC-163 within LLR-169:* its added cases (the suffix
filter, the three-tag line, the step's wiring at every rung) are row clauses;
"check_vocab.py" and "--strict" are now the check and a strict run.

**LLR-204** (SR-163; TC-200) — amended: detail; TC-200 amended: method.
**MEANING: the rung the harness appends the strict arm from (the tests rung to
the implementation rung), and the mapping checker's class count (four to five,
each named).**

| Accepted clause | Now | Driving test |
|---|---|---|
| title | unchanged | — |
| "backlink_ids is the ONE definition of a purpose declaration ... an Implements token OPENING a line ... a line whose token is preceded by prose declaring nothing" | kept, "The back-link grammar" | `tests/test_gen_arch_map.py::test_backlink_ids_is_the_one_definition_of_a_declaration` |
| "scan_backlinks runs that grammar over the declared source roots and implements_report joins its result against the live design rows" | kept, "The back-link scan", "the coverage report" | `::test_backlink_cli_is_warn_first_and_strict_only_on_demand` (a real scaffold's design row, its source unscanned) |
| "read_backlink_min reads the threshold from the one policy home, and the report WARNS at exit zero below that threshold, failing only when the caller asks for the strict arm" | kept, "the dial reader" | `::test_backlink_cli_is_warn_first_and_strict_only_on_demand`; **newly tagged** `::test_the_report_is_vacuous_without_llr_rows_and_gates_only_above_the_dial` |
| "which the harness appends from the tests rung onward" | **"from the implementation rung onward"** | **newly tagged** `tests/test_check_harness.py::test_backlink_coverage_step_is_wired_at_the_right_stages` (selected from DevStg-Impl, not below; the strict arm at DevStg-Impl and DevStg-Release) |
| "delivered and driven end to end on a real scaffold" | kept verbatim | the command-line test above |
| "and shipped at a threshold that costs a repository declaring nothing" | kept verbatim | **new** `tests/test_gen_arch_map.py::test_the_kit_ships_the_dial_at_zero`; the tagged vacuity test (a zero dial reports and gates nothing) |
| NOT DISCHARGED: the DIRECTION and UNIVERSE gaps | kept verbatim | (the row's argument, bounding this mechanism) |
| "AND THE PARENT DID NOT COME THIS WAY ... its four finding classes are graded against a separate policy table" | **"its five finding classes - a missing file, a stale entry, an unmapped file, an unresolved reference and a malformed entry - are graded against a separate policy table"** | (the row's argument; the five classes and their policy are LLR-276's, driven under TC-204 and TC-718, which a case of this row's cannot claim: TC-200's expected says SR-163's join is not covered here) |
| rationale | unchanged | (argument) |

*Row rule 3:* within SR-163, the dial is the warning-to-gating shape SR-163's
fourth clause asks for; the rung and the count are facts about the harness and
the sibling checker, asking nothing more of SR-163. *TC-200 within LLR-204:* its
added WIRING AND SHIPPED DIAL paragraph states the rung clause and the shipped
threshold, both row clauses.

**LLR-147** (SR-049; TC-141) — amended: title, detail, rationale; TC-141
amended: method. **MEANING: the orphan rule's strictness rung (DevStg-Tests to
DevStg-Impl); the dead history frame dropped, as the brief allowed.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title "SN-coverage stage rung, folded into spine_stage" | "SN-coverage stage rung, folded into the stage derivation" | — |
| "Narrowed: this row named a standalone `sn_gate` function ... no field carrying an uncovered COUNT survives." | **dropped: the dead history frame** (the brief's allowance) | — |
| "What the row actually served ... is still enforced, folded directly into `spine_stage` (`spine_rules.py:711-715`)" | "What the row serves ... is enforced by the stage derivation's need-coverage rung" | `tests/test_spine_rules.py::test_uncovered_accepted_sn_holds_the_NEEDS_rung` |
| "`spine_stage` reads the cited set `sn_cited_ids` builds from SR SN-Refs (ONE home — `kitlib/spine.py`, re-exported by both modules; ...)" | "it reads the cited set built from SR SN-Refs (ONE home, the shared spine vocabulary, which the stage derivation and the traceability check both read, so their agreement cannot break rather than being detected)" | `::test_covering_the_sn_releases_the_NEEDS_rung`; **new** `::test_the_coverage_rung_and_the_orphan_listing_read_one_cited_set` (both readers bind the one home) |
| "it was a duplicate of trace.py's parse held equal by a test_rule_sync pin, and the pin retired with the copy" | **dropped: dead history frame** | — |
| "returns `DevStg-Needs` for an ACCEPTED SN cited by zero SRs — an accepted-but-unanswered need has not earned the next rung" | kept (the label's backticks dropped) | `::test_uncovered_accepted_sn_holds_the_NEEDS_rung` |
| "while a Draft SN stays exempt from the coverage check and rides the existing draft rung" | kept verbatim | `::test_each_tier_in_work_holds_the_rung_rung_tiers_names` |
| "the itemized 'SN has no SR' listing remains trace.py's orphan rule at DevStg-Tests strictness, reading the SAME cited set" | **"... remains the traceability check's orphan rule at DevStg-Impl strictness, reading the SAME cited set"** | the new one-cited-set test (an uncited accepted need holds the rung and is listed; citing it clears both); **new** `tests/test_check_harness.py::test_the_orphan_listing_gates_from_the_implementation_rung` (the strict traceability step is selected from DevStg-Impl, not DevStg-Tests) |
| "The per-phase call passes the repo's whole settled SR set as `cited_srs` so a phase's own rows are never read as the coverage scope (spine_stage's own docstring, `:685-693`)" | kept, "as the cited requirements", the pointer dropped | **new** `tests/test_derive_stage.py::test_phases_answering_their_own_needs_read_no_need_uncovered`; the existing `::test_the_need_coverage_rung_stays_REPO_GLOBAL_across_phases`, newly tagged, but it passes under that breakage (both its phases cite one need), so the new test is the driver |
| "The uncovered COUNT this row also claimed is not carried forward ... recorded here as dropped" | **dropped: the dropped-count note** (the brief's allowance) | — |
| rationale: "orphaning only at DevStg-Tests strictness, which is the ruled boundary" | **"orphaning only where the traceability check runs strict, which is the ruled boundary"** (history of the state before the rung, now naming no rung) | (argument) |
| rest of the rationale (the census before landing) | unchanged | — |

*TC-141* is corrected where it named a pin "between [the traceability check]
and [the stage rules] across the separator/empty/absent-cell battery (in the
rule-sync tests)", which no longer exists: it now states what its tests drive,
the one-reader agreement on one registry state, the listing's rung and the
per-phase scope. *Row rule 3:* SR-049 asks the stage derived from artifact
states alone; the rung's reader, its scope and its sibling listing state how,
nothing more.

### 12.2 LLR-197: the three stale clauses (ruling 2)

**LLR-197** (SR-157 and SR-049; TC-193, TC-439) — amended: detail, rationale;
TC-193 amended: method. **MEANING: what the module imports (a cut), the
placeholder test's home, and the module's shared-kernel standing.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title | unchanged | — |
| the three Status predicates, the LLR-exemption set and predicate ("which is the direction review 017 caught"), the Phase digit extraction, the SN id scrape and SN-Refs citation set, the ref split, the -000 placeholder test and the registry CSV loader | kept; "review 017" now "an earlier adversarial review" | `tests/test_rule_sync.py::test_the_spine_row_vocabulary_is_one_home` (identity), `::test_the_status_predicates_answer_by_value`, `::test_the_llr_exemption_answers_by_value`, `::test_the_sn_scrapes_answer_by_value`, `::test_the_list_cell_split_is_one_home` |
| "The module imports only csv and re and no sibling of scripts/, which is the package rule that keeps the scaffolder's import graph small." | **"The module imports no sibling of the scripts directory, which is the package rule ..." — CUT: "only csv and re"**, a code-structure fact (the module's import list) that is false (it also imports the standard library's io, collections and pathlib and its own package's configuration module), that no test drives and no SR needs | **newly tagged** `tests/test_bootstrap.py::test_bootstrap_imports_only_the_common_package` (no module of the package imports a script sibling) |
| "sn_draft_ids is DELIBERATELY NOT HERE ... both former holders bind that sibling function directly" | kept, "The need tier's draft-id reader", "the spine carrier" | the identity test |
| "TWO ROW-WHOLE STATEMENTS ... The per-tier SCHEMA OF RECORD (`REGISTRY_KEYS` ...) ... the TOML value/line emitter (`toml_string`/...) ...; both former holders now bind them" | kept, the names now "the registry key table", "the TOML value and line emitter (a string, a value and a run of fields)", "the spine carrier", "the work-item converter" | **newly tagged** `::test_the_toml_emitter_is_one_home` |
| "The reader is `bootstrap.py`, which may import this package and NO other sibling" | kept, "the scaffolder" | the newly tagged scaffolder-imports test |
| "Both pins are now deleted, because both copies are" | kept verbatim | (history; the identity tests are the warrant) |
| "The emitter move also settled a real disagreement ... a cell carrying a control character emitted a basic string tomllib then REFUSES to read back" | kept, "the standard TOML reader" | **newly tagged** `tests/test_wi_convert.py::test_the_toml_emitter_escapes_what_tomllib_must_read_back` |
| "NOT CLAIMED: that these are the only shared row rules - is_example still has a third home in gen_release_checklist.py, pinned by test_rule_sync rather than consolidated." | **"NOT CLAIMED: that these are the only shared row rules. The -000 placeholder test has no other home: the release-checklist generator binds this one rather than holding a copy."** | **newly tagged** `::test_the_cell_shape_rules_are_one_home` (the generator's binding is the vocabulary's object) |
| rationale: the nine pins, the policy duplication, the F5 rule, the frozen-set type, its own module rather than the work-registry module | kept, code names reworded | (argument; the type: `::test_the_llr_exemption_answers_by_value`) |
| rationale: "The component tag is single for LLR-184's reason: the readers straddle nothing today (every consumer is CMP-006), so no kernel declaration is warranted yet, and the multi-membership advisory keeps surfacing the module if that changes." | **"Its component header names CMP-006 alone, and it is declared on the shared-kernel list because its readers span every component."** (the retired advisory removed) | **new** `::test_the_row_vocabulary_is_a_declared_shared_kernel_module` (the header, the list entry, and readers in CMP-006 to CMP-009) |

**The cut, listed (ruling 2):** "only csv and re" (the module's import list).
Nothing else is cut; the NOT CLAIMED disclaimer stays, its stale example
corrected. *TC-193* is rewritten whole (it named test functions, modules,
`is`, a review number and the inventory constant): it states each identity,
value, shipping and standing case its tests drive. *TC-439* still states more
than the row (section 10, item 8). *Row rule 3:* one home for the cell rules
the checker (SR-157) and the stage derivation (SR-049) both read; the standing
sentence is a fact about the module, asking nothing of either SR.

### 12.3 LLR-135: the word rule (ruling 3)

**LLR-135** (SR-157; TC-128) — amended: detail; TC-128 amended: method.
**MEANING: "alphabetic runs" becomes the code's rule, runs of letters and
underscores.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Paraphrase advisory" | unchanged | — |
| "paraphrase_advisories compares a child cell's significant words ... against its parent's" | kept, "The paraphrase advisory" | `tests/test_trace_rules.py::test_a_child_that_rewords_its_parent_warns_but_never_gates` |
| "(alphabetic runs of four characters or more, lowercased)" | **"(runs of four or more letters and underscores, lowercased)"** | **new** `::test_the_overlap_is_the_childs_share_of_its_long_words` (a shouted echo warns; an overlap only in words under four characters is none; an underscore-joined token is one word, so a child that would share three of four words split shares one of three whole) |
| "reports when the share of the CHILD's words that also appear in the parent exceeds the declared threshold — the child is the denominator" | kept verbatim | the new overlap test (a short echo of a long parent warns; a long child holding a short parent whole does not) |
| "Reported in its own advisory pipe, which never joins a failure set" | kept verbatim | **new** `::test_the_paraphrase_advisory_never_gates` (strict, the integrity floor and plain: 0) |
| the two watched relationships | kept verbatim | `::test_a_child_that_rewords_its_parent_warns_but_never_gates` |
| "each finding emits a stdout WARNING plus a report line with the exit code unchanged" | kept verbatim | **new** `tests/test_trace.py::test_a_paraphrase_prints_a_warning_and_a_report_line_and_keeps_the_exit` |
| rationale | unchanged | (reasons) |

The existing test's never-gates half set an attribute and asserted it truthy;
the new test calls the exit. "the declared threshold" holds two literals (0.55
for an SR rationale, 0.6 for a design row), one per relationship; kept.
*Row rule 3:* within SR-157, a never-gating advisory, as its acceptance names.

### 12.4 LLR-185: the dials removed (ruling 4)

**LLR-185** (SR-139; TC-180) — amended: detail, rationale; TC-180 amended:
method. **MEANING: "plus the declared dials" removed from the declared input
set.** The operator's ruling of 2026-08-21 (recorded beside the input list in
the stage carrier, amending the stage-unification plan's §2 list) keeps the
process settings out of the stage inputs: dials govern who may accept, not
what stage is derived, and a dial edit must not stale the committed
fingerprint. `tests/test_kitlib_stage.py::test_process_toml_is_NOT_an_input`
asserts it and is now tagged TC-180.

| Accepted clause | Now | Driving test (stage = `tests/test_kitlib_stage.py`) |
|---|---|---|
| title; "The stage axis's carrier, one rung above the ladder vocabulary and below every consumer of it" | unchanged | `::test_the_module_imports_no_sibling` (newly tagged) |
| "the DECLARED derivation input set as one list (the spine registries by logical name with their carrier alternatives, plus the declared dials)" | **"... with their carrier alternatives)" — "plus the declared dials" removed** | `::test_the_declared_input_set_is_stated_once_and_resolves_by_carrier`, `::test_process_toml_is_NOT_an_input` (both newly tagged) |
| the fingerprint: SHA-256 of LF-normalized content, folded with the declared name and the answering carrier, so a carrier migration and an absent registry both move it | kept verbatim | `::test_the_fingerprint_is_INVARIANT_under_CRLF_working_tree_churn`; newly tagged `::test_content_still_moves_the_fingerprint`, `::test_an_ABSENT_input_is_a_fingerprint_VALUE_not_a_gap` |
| the ordering admitting the per-phase DevStg-Below sentinel without letting it reach the headline | kept verbatim | `::test_DevStg_Below_participates_in_ordering_without_raising`; newly tagged `::test_the_sentinel_is_refused_as_a_HEADLINE_but_legal_per_phase` |
| "the require_rung guard that REFUSES rather than truncating" | kept, "the rung guard" | `::test_a_hyphenated_label_is_REFUSED_not_truncated_to_a_valid_rung`, `::test_a_token_that_is_not_a_rung_is_refused_by_the_stage_reader` |
| the selection FLOOR, the per-phase fold | kept verbatim | `::test_an_empty_fold_is_the_FLOOR_and_never_raises`, `::test_a_phase_with_nothing_settled_does_not_lower_the_fold`; newly tagged `::test_the_fold_is_a_MIN_over_the_phases_that_earned_something`, `::test_a_reading_below_the_floor_is_floored_and_SAYS_SO` |
| the docs/stage key=value format | kept verbatim (a boundary file) | newly tagged `::test_render_parse_round_trips_every_compared_field` |
| "read_stage: the one function every consumer of the current stage calls" | kept, "the common reader" | **new** `::test_every_reader_of_the_current_stage_calls_the_one_reader` (every kit script naming the stage record calls it, the producer, the dashboard's committed-record readers and the act's past-revision read aside, none a consumer of the current stage) |
| the reader recomputes, returns the record on a match with no parse, derives fresh in memory otherwise; never writes | kept, "The reader" | `::test_the_fingerprint_FAST_PATH_actually_skips_the_derivation`, `::test_the_reader_returns_FRESH_values_when_an_input_changes_mid_process`, `::test_READERS_NEVER_WRITE`; a hand-edited record: newly tagged `::test_a_hand_edited_record_RAISES_rather_than_healing_silently` |
| "The derivation is passed IN as an argument rather than imported" | kept verbatim | newly tagged `::test_the_module_imports_no_sibling` |
| rationale | kept, "kitlib" now "the shared helper package", "ladder" "the ladder vocabulary" | (argument) |

Ten existing tests are newly tagged TC-180 (nine the audit found untagged,
and the dials test); one test is new. *Row rule 3:* within SR-139, the carrier
holds the derived stage SR-139 compares against, and the guard's refusal of
an unknown label is its "unreadable input resolving toward MORE operator
involvement"; removing the dials claims less, never more.

### 12.5 LLR-187: not this slice's (ruling 5)

Left exactly as accepted; the coordinator adds it to WI-1105's scope on
trunk. Its three standing tokens stay on the list until WI-1105.

### 12.6 LLR-194: the needs tier's Status entry (ruling 6)

**LLR-194** (SR-164; TC-189) — amended: detail, rationale; TC-189 amended:
method. **MEANING: "SN carries no REQUIRED_FIELDS or ENUM_FIELDS entry"
becomes the code's: no scope entry in those tables, its one entry there a
closed Status vocabulary (since 2026-08-17) read by the always-on integrity
check.**

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Scope's schema-tier seam, not yet extended to SN" | unchanged | — |
| "schema_findings scans the real, non-placeholder rows of one labelled table. A column listed in REQUIRED_FIELDS[label] left empty reports its row and column" | kept, "The schema check", "that table's required-field list" | `tests/test_trace_interfaces.py::test_missing_required_if_field_is_a_warn` |
| "a value present but outside ENUM_FIELDS[label]'s closed set reports its row, the offending value and the allowed set" | kept, "that table's closed vocabulary" | `tests/test_trace.py::test_out_of_vocabulary_aspect_is_a_schema_finding` |
| "SN-039 designates this mechanism as scope's home" | kept verbatim | (the row's citation of its need) |
| "NOT DISCHARGED: SN carries no REQUIRED_FIELDS or ENUM_FIELDS entry" | **"NOT DISCHARGED: SN carries no scope entry in the required-field or closed-vocabulary tables (its one entry there, a closed Status vocabulary, is read by the always-on integrity check)"** | **new** `tests/test_trace_rules.py::test_the_needs_tier_has_only_its_status_vocabulary` (the needs tier has no required-field entry and one closed-vocabulary column, Status; no tier's table names a scope column; a need's out-of-vocabulary Status is an integrity finding) |
| "no dict, checker branch or test in the shipped scripts names scope" | kept, "no table, checker branch or test" | the new test's tables half: the schema check's branches are its table entries, so no scope entry is no scope branch; that no shipped script holds a scope checker of another shape is an absence no test can enumerate (section 12.9) |
| "and the whole-registry schema tier does not run over the needs registry at all" | kept verbatim | the new test (the strict schema run reports nothing for the need whose Status the integrity check refuses) |
| "This row records the seam ...; a module or symbol implementing scope-checking does not exist to cite" | kept verbatim | (the row's argument) |
| rationale | kept, code names reworded | (argument) |

**TC-189, amended beyond ruling 9's letter** (section 12.9): it must state the
new test's clauses, and once amended its whole text is judged. Its accepted
method was false in two places its own tests show: "(IF today, since no SN
entry exists yet)" (the needs tier has had its Status entry since 2026-08-17,
and the out-of-vocabulary test drives the requirement tier, not the interface
tier) and "gated only under --strict and never by the bare read" (its test
asserts exit 0 on a strict run: the interface tier's required columns are
advisory at every gate). Both are now what the tests drive. *Row rule 3:*
SR-164 asks scope checked; the row still says it is not, and why.

### 12.7 The rows a sitting might return (ruling 7)

- **LLR-172** (SR-165; TC-166) — detail; TC-166 method. **MEANING (narrowing):**
  "the one home that already reads docs/requirements/components.toml and
  already emits CMP findings, ... rather than adding a second reader" now reads
  "which already reads docs/requirements/components.toml and already emits CMP
  findings, ... so those rules have that one home rather than a second reader
  of the same registry": many modules read the component registry, and the
  one home is the derivation-record rules'. **New**
  `tests/test_trajectory_arch.py::test_the_derivation_record_rules_have_one_home`
  (defined once, in the component conformance pass; the architecture pass binds
  that pass's functions); TC-166 gains case (j) stating it.
- **LLR-206** (SR-183; TC-202, TC-203) — detail. **MEANING (narrowing):** "prints
  the three sanctioned remedies on a finding" now "on a growth finding", which
  is exactly what the command does (an improvement finding says to re-stamp
  downward or delete the row). Driven by
  `tests/test_check_complexity_cli.py::test_a_growth_finding_names_the_three_sanctioned_remedies`;
  TC-203 already states the growth reading, so no case moves.
- **LLR-201** (SR-157; TC-197) — title: "Checker cross-row coherence module below
  its engine" now "The checker's cross-row rules, in one module below its
  engine" (row rule 1: the old title named the module by its stem). A
  clarity change, no meaning moved.
- **LLR-373's** identity pin: accepted as built.

### 12.8 TC-166 and the base-tree items (rulings 8 and 9)

TC-166's amendment closing WI-1018 B9's test-case half: accepted; the
coordinator narrows WI-1018 at F-8's close. The duplicate census's 3/3/37
against the stamped 2/2/32, the unused import and TC-439 stay in section 10;
TC-189 is the exception section 12.6 explains.

### 12.9 Found while applying, for the coordinator

1. **TC-189 is amended against ruling 9's letter.** Ruling 6 makes LLR-194 state
   a clause only a new test drives, so TC-189 must state it (the brief's
   rule); a re-acceptance is per row, so its two false sentences are corrected
   to its tests under the rulings' principle rather than left for the sitting
   to return. Revert to a TC-189 carrying only the added sentence if the
   coordinator prefers the letter.
2. **Two absences in LLR-194 are bounded, not enumerated:** "no ... checker
   branch or test in the shipped scripts names scope" is driven for the schema
   mechanism (no table names a scope column) but not for a scope checker of
   any other shape, which no test can list. The sitting reads it as the row's
   NOT DISCHARGED argument.
3. **LLR-204's five classes are the sibling checker's, not this row's case's.**
   They sit in the row's argument for why the parent did not come this way;
   TC-200 cannot claim them (its expected excludes SR-163's join), and TC-204
   and TC-718 drive them under LLR-276.
4. **The shipped process settings template still says the back-link step runs
   "from DevStg-Tests on"** (its comment beside the dial), and the back-link
   command-line test's docstring repeats it. Both are code comments, not rows;
   the template is a shipped file outside this slice. A later row should
   correct them with the harness test's own account.
5. **One existing test that was to drive LLR-147's per-phase clause did not**:
   `test_the_need_coverage_rung_stays_REPO_GLOBAL_across_phases` passes with the
   per-phase scope removed (both its phases cite one need). It stays tagged,
   and the new test drives the clause.
6. **One breakage is a block, not a line**: the absent-input tag's proof
   replaces the fingerprint's per-input fold (present and absent) with nothing,
   since any fold of a present file's content already moves on absence.

### 12.10 The breakage runs for the rulings

Each new or newly tagged test, one byte-exact replace, one node, restored (the
broken files' `git status` empty after each):

| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-135 | the paraphrase advisory joined to the strict exit | `test_the_paraphrase_advisory_never_gates` | `AssertionError: assert 1 == 0` | 1 failed in 0.39s |
| LLR-135 | the parent's words as the denominator | `test_the_overlap_is_the_childs_share_of_its_long_words` | `AssertionError: assert []` | 1 failed in 0.43s |
| LLR-135 | words compared as written, not lowercased | `test_the_overlap_is_the_childs_share_of_its_long_words` | `AssertionError: assert []` | 1 failed in 0.34s |
| LLR-135 | a word of any length counted | `test_the_overlap_is_the_childs_share_of_its_long_words` | `AssertionError: assert not ['LLR LLR-103 Detail mostly re-words SR-103 — a child adds detail (module, mecha...` | 1 failed in 0.32s |
| LLR-135 | an underscore splits a word | `test_the_overlap_is_the_childs_share_of_its_long_words` | `AssertionError: assert not ['LLR LLR-104 Detail mostly re-words SR-104 — a child adds detail (module, mecha...` | 1 failed in 0.33s |
| LLR-135 | the advisory left out of the console and report | `test_a_paraphrase_prints_a_warning_and_a_report_line_and_keeps_the_exit` | `assert False` | 1 failed in 7.88s |
| LLR-147 | the orphan listing's step selected from DevStg-Tests | `test_the_orphan_listing_gates_from_the_implementation_rung` | `AssertionError: assert 'DevStg-Tests' == 'DevStg-Impl'` | 1 failed in 0.37s |
| LLR-147 | the stage rules wrap the cited-set reader | `test_the_coverage_rung_and_the_orphan_listing_read_one_cited_set` | `AssertionError: assert <function <lambda> at 0x0000015E411F5F80> is <function sn_cited_ids at 0x0000015E412...` | 1 failed in 5.45s |
| LLR-147 | the per-phase call scoped to its own rows | `test_phases_answering_their_own_needs_read_no_need_uncovered` | `assert 'DevStg-Needs' not in dict_values(['DevStg-Needs', 'DevStg-Needs'])` | 1 failed in 6.78s |
| LLR-169 | every file read whatever its suffix | `test_a_file_off_the_text_suffixes_is_not_read` | `assert ['docs/blob.b...docs/live.md'] == ['docs/live.md']` | 1 failed in 0.45s |
| LLR-169 | one finding per tag | `test_a_line_naming_several_tags_is_one_finding` | `ValueError: too many values to unpack (expected 1)` | 1 failed in 0.26s |
| LLR-169 | the step never promoted | `test_the_harness_runs_the_step_at_every_rung_strict_from_impl` | `assert ('--strict' in ['D:\\ai-template-wt-wi1028\\.venv\\Scripts\\python.exe', 'D:\\ai-template-wt-wi1028\...` | 1 failed in 0.29s |
| LLR-172 | a second home for the derivation-record rules | `test_the_derivation_record_rules_have_one_home` | `assert ['arch_compon...'schedule.py'] == ['arch_components.py']` | 1 failed in 0.44s |
| LLR-185 | the sentinel admitted as a headline (tagged) | `test_the_sentinel_is_refused_as_a_HEADLINE_but_legal_per_phase` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.32s |
| LLR-185 | the fold a max (tagged) | `test_the_fold_is_a_MIN_over_the_phases_that_earned_something` | `AssertionError: assert 'DevStg-Impl' == 'DevStg-LLReqs'` | 1 failed in 0.33s |
| LLR-185 | no floor (tagged) | `test_a_reading_below_the_floor_is_floored_and_SAYS_SO` | `AssertionError: assert ('DevStg-Needs', False) == ('DevStg-Reqs', True)` | 1 failed in 0.32s |
| LLR-185 | the fingerprint field not parsed back (tagged) | `test_render_parse_round_trips_every_compared_field` | `assert 'fingerprint' in {'stage': 'DevStg-Tests', 'stage-ord': 5, 'stage-of': 8, 'floored': False, ...}` | 1 failed in 0.38s |
| LLR-185 | one carrier per input (tagged) | `test_the_declared_input_set_is_stated_once_and_resolves_by_carrier` | `AttributeError: 'NoneType' object has no attribute 'name'` | 1 failed in 0.35s |
| LLR-185 | an input's presence or absence not folded (tagged) | `test_an_ABSENT_input_is_a_fingerprint_VALUE_not_a_gap` | `AssertionError: assert 'sha256:e4f2f2a530c8f754f2140fa48aef2d499435420c01f00a9fedcebf4c0c3e2b8e' != 'sha256...` | 1 failed in 0.34s |
| LLR-185 | content not digested (tagged) | `test_content_still_moves_the_fingerprint` | `AssertionError: assert 'sha256:446582450f03c8fdfb066654a4788841f5da98c50c8e4c8134dcc0d80f521e8b' != 'sha256...` | 1 failed in 0.38s |
| LLR-185 | a hand-edited record not refused (tagged) | `test_a_hand_edited_record_RAISES_rather_than_healing_silently` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.35s |
| LLR-185 | the carrier imports a sibling (tagged) | `test_the_module_imports_no_sibling` | `assert not ({'hashlib', 'pathlib', 're', 'spine_carrier', 'subprocess', 'sys'} & {'absolute_terms', 'accept...` | 1 failed in 0.34s |
| LLR-185 | the process settings made an input (tagged) | `test_process_toml_is_NOT_an_input` | `AssertionError: assert 'sha256:21b62...4bae42c7475dd' == 'sha256:3197e...5a6ea6dd50840'` | 1 failed in 0.34s |
| LLR-185 | the harness reads the record around the one reader | `test_every_reader_of_the_current_stage_calls_the_one_reader` | `assert '.read_stage(' in '#!/usr/bin/env python3\n"""The check harness — one command that runs every qualit...` | 1 failed in 0.38s |
| LLR-194 | a need's Status vocabulary not checked | `test_the_needs_tier_has_only_its_status_vocabulary` | `assert []` | 1 failed in 0.39s |
| LLR-194 | the strict schema run reads the needs | `test_the_needs_tier_has_only_its_status_vocabulary` | `KeyError: 'SN'` | 1 failed in 0.57s |
| LLR-194 | a scope column in the needs tier's table | `test_the_needs_tier_has_only_its_status_vocabulary` | `AssertionError: assert {'Scope', 'Status'} == {'Status'}` | 1 failed in 0.35s |
| LLR-197 | the converter wraps the emitter (tagged) | `test_the_toml_emitter_is_one_home` | `AssertionError: assert <function <lambda> at 0x000001E86A1D5F80> is <function toml_value at 0x000001E8685A9...` | 1 failed in 0.41s |
| LLR-197 | the release generator wraps the placeholder test (tagged) | `test_the_cell_shape_rules_are_one_home` | `AssertionError: assert <function <lambda> at 0x000002627E645440> is <function is_example at 0x000002627D983...` | 1 failed in 0.46s |
| LLR-197 | the vocabulary imports a script sibling (tagged) | `test_bootstrap_imports_only_the_common_package` | `assert not ({'trace'} & ({'absolute_terms', 'acceptance_record', 'adjudicate_act', 'adjudicate_brief', 'ado...` | 1 failed in 0.46s |
| LLR-197 | a control character left unescaped (tagged) | `test_the_toml_emitter_escapes_what_tomllib_must_read_back` | `tomllib.TOMLDecodeError: Illegal character '\x07' (at line 1, column 10)` | 1 failed in 0.32s |
| LLR-197 | the vocabulary off the shared-kernel list | `test_the_row_vocabulary_is_a_declared_shared_kernel_module` | `assert 'scripts/kitlib/spine' in {'scripts/kitlib': 'WI-448/OI-48(d): the package root; a bare 'import kitl...` | 1 failed in 0.43s |
| LLR-204 | the back-link step selected from DevStg-Tests (tagged) | `test_backlink_coverage_step_is_wired_at_the_right_stages` | `assert 'DevStg-Tests' == 'DevStg-Impl'` | 1 failed in 0.32s |
| LLR-204 | a zero dial not report-only (tagged) | `test_the_report_is_vacuous_without_llr_rows_and_gates_only_above_the_dial` | `IndexError: list index out of range` | 1 failed in 0.36s |
| LLR-204 | the kit ships a nonzero dial | `test_the_kit_ships_the_dial_at_zero` | `assert 50 == 0` | 1 failed in 0.35s |
<!-- fig: cmd="python D:/rt1028/s3/breakage.py D:/rt1028/s3/break_R.json (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="679c25078" -->

### 12.11 The runs, the standing list, the sitting's size and the acts owed

`-n 6`, `--basetemp` under `D:/rt1028/s3/`, at `679c25078`'s tree:

- Every module holding the tests of each touched case (TC-128, TC-141,
  TC-163, TC-166, TC-180, TC-189, TC-193, TC-200 and the cases of LLR-172,
  LLR-201 and LLR-206), every module a test was added to or tagged in, and the
  four whole-tree modules (import layers, the size and complexity ratchets,
  dogfood sync); 22 modules: `955 passed, 3 skipped in 399.00s (0:06:39)`.
- Fourteen new tests and seventeen newly tagged existing tests (the commit
  message's "twenty" for each is loose; these are the counts), each proved by
  one breakage: 35 runs, every one `1 failed` (section 12.10).
- `trace.py --root . --strict`: exit 0, `WARNING (advisory): ... +316 more
  no-code advisory(ies) in the report (326 in all)`, `Traceability: SN=31
  SR=141 LLR=388 TC=466 orphans=0 integrity=0 verified-mechanized=134
  verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0
  components=4 component-findings=0 interfaces=241 interface-findings=0
  ac-advisories=1 paraphrase-advisories=1`; `check_trajectory.py --root .
  --strict`: exit 0, `check_trajectory: clean (1104 work item(s), 980 done
  (89%), 37 cancelled, graph acyclic).`; the hook's `row-text-no-code` step
  `ok` on `679c25078`.
- `check_docs.py --root .`: `check_docs: OK - 3850 doc(s), 3903 intra-repo
  link(s), 0 broken.` (with this section
  in the tree).
- `run_menu.py smoke`, once, at `679c25078`: exit 0; `... (326 in all)`; the
  same traceability and trajectory lines; `check_docs: OK - 3850 doc(s), 3903
  intra-repo link(s), 0 broken.`; `check_resync: OK, no shipped path changed
  (base 76037cb7699a17c91bfa383571e3c1b0972fef81)`; the tier `4316 passed, 3
  skipped, 15 warnings in 136.10s (0:02:16)` (membership 4319, under
  `max-tests = 4405`: no re-stamp) and the report-only CPU line (`smoke
  budget: CPU 881.3 s vs 540 s cpu-seconds; wall 136.9 s vs 600 s
  wall-seconds; meter windows-job; 24 logical CPUs -> OVER`), which the checks
  do not fail on.
<!-- fig: cmd="python -m pytest -q -n 6 <the 22 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict; run_menu.py smoke" rev="679c25078" -->
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts .; amendment_brief.amendment_values('.', {'Adjudicates': <the 34 design rows and 31 cases>}), each value's length" rev="679c25078" -->

**Standing list:** 464 tokens over 121 design rows at the base, 361 over 94 at
section 8, **326 over 87 now** (the seven corrected rows' 35 tokens gone;
LLR-187's three stay, WI-1105's).

**The sitting's size:** the amendment brief's assembler over this tree, for
the 34 design rows and 31 cases below: 188,074 characters of evidence (the
rows' before and after 176,188, the tier questions 8,243, the identity lines
2,893), with the 14,709-character template about **203K**, under the 400K
ceiling. `docs/ratify/CURRENT.md` lists **22 chains**, all "waiting for
automated adjudication": SR-006, SR-049, SR-138, SR-139, SR-140, SR-147,
SR-149, SR-150, SR-157, SR-158, SR-159, SR-161, SR-163, SR-164, SR-165, SR-166,
SR-169, SR-170, SR-181, SR-182, SR-183 and SR-226.

**Acts owed, replacing section 11's lists** (each `Accepted`, text only, its
re-acceptance owed to automated adjudication; evidence cells are traced):

- design rows (34): LLR-003, LLR-049, LLR-097, LLR-134, LLR-135, LLR-141,
  LLR-156, LLR-169, LLR-170, LLR-179, LLR-202, LLR-204, LLR-206, LLR-209,
  LLR-260, LLR-272, LLR-275, LLR-277, LLR-287, LLR-374, LLR-382, LLR-383 and
  LLR-387 (`detail`); LLR-172, LLR-181, LLR-184, LLR-185, LLR-194, LLR-195,
  LLR-197, LLR-302 and LLR-373 (`detail`, `rationale`); LLR-201 (`title`,
  `detail`, `rationale`); LLR-147 (`title`, `detail`, `rationale`);
- test cases (31): TC-003, TC-049, TC-127, TC-128, TC-141, TC-152, TC-174,
  TC-176, TC-179, TC-180, TC-189, TC-190, TC-193, TC-197, TC-198, TC-200,
  TC-202, TC-203 and TC-207 (`method`); TC-100, TC-163, TC-164, TC-166,
  TC-270, TC-272, TC-435, TC-436, TC-438, TC-440 and TC-447 (`method`,
  `expected`); TC-300 (`method`, `expected`, `parameters`).

No SR, no id, no status moved; no snapshot taken.

## 13. Review

Round 1 over `76037cb76..3b889b793`: OpenAI Sol (low) in two halves (the
code with this record appended; the registries and this record with the 22
SRs the rewritten rows cite) and Gemini Neon (low) on the prose and
requirement text with the same SRs. Each returned one finding; the
coordinator confirmed all three by reading and fixed them on the branch:

- Sol, registries half, MINOR: TC-166 did not state two clauses its named
  tests assert (an override where the selection already ranks first is a
  finding; the process settings' components-check opt-out turns the pass
  off). TC-166's (f) and (h) now state them, with (f) also stating the
  override naming another choice, which the same test drives.
- Sol, code half, MINOR: the census's cache exclusion was not driven
  deterministically (no cache file was planted, and the `.pyc` suffix guard
  alone hid the directory guard's removal). The cache assertion moved out
  of `test_the_delivery_census_walks_the_package_tree_and_not_the_inventory`
  into a new `test_the_delivery_census_excludes_bytecode_caches` (TC-204),
  over a planted kit tree holding a file in a cache directory and a loose
  compiled file. Breakages: the census's walk without the cache-directory
  guard (`AssertionError: assert {'scripts/__p...ipts/tool.py'} ==
  {'scripts/tool.py'}`, 1 failed) and without the suffix guard (`assert
  {'scripts/loo...ipts/tool.py'} == {'scripts/tool.py'}`, 1 failed).
  TC-204's evidence cell gains the node; its text is unchanged.
- Neon low, NIT: section 5's LLR-195 entry said TC-190's evidence cell does
  not change; it gains the three new nodes. Corrected.

Round 2, narrow, over `3b889b793..8de7ef942` (the fix range, with LLR-172,
TC-166, LLR-275 and TC-204 appended): Sol and Neon low each `APPROVE
findings=0`.

The plan was written by the Antigravity CLI planner (Gemini Neon at high
effort) and answered by the coordinator; the build was a Claude builder's.
