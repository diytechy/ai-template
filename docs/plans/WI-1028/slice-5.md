# WI-1028 slice 5: the record

The fifth and last of the slices the plan ([plan.md](plan.md), section 4)
sets out: the design rows under the autonomy, lane, session and decision
requirements that the standing no-code list still names, each rewritten in
place to contract voice with every clause kept, each clause driven by a test
its verifying case names. Built on `maint/wi-1028` over trunk merged in at
`ba9257961` (slices 1 to 4 merged, the twenty-sixth sitting's act taken,
WI-1109). This is phase A, the rows; the close (the Deliverable, the spec's
move and the log fragment) waits for the coordinator's word after the held
rows are ruled, so the spec stays in `docs/work/queued/` and this file stands
in for the Deliverable, as [slice-4.md](slice-4.md) did. No row outside the
slice's list is touched, and none of LLR-050, LLR-157, LLR-159 (WI-1104's) or
LLR-187 (WI-1105's).

## 0. Re-measured at the base, and where the plan did not hold

At `ba9257961`, before any edit, the traceability check's standing list held
227 tokens over 50 design rows (206 defined names, 21 source files; detail
221, rationale 5, title 1), slice 4's merge count; no other tier holds one.
**All forty-six of the brief's rows are on it** (212 tokens); the other four
are LLR-050, LLR-157, LLR-159 and LLR-187 (15 tokens), which stay as they are.
The only standing row under the slice's parent SRs that is not on the list is
LLR-159 (SR-148), WI-1104's, so the plan's list and the standing list agree.
The parents are twenty-five SRs, not the plan's twenty-two: the plan's list
omits the second parents SR-006 (LLR-386), SR-215 (LLR-295) and SR-228
(LLR-153, LLR-278).
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts <base tree> LLR; python D:/rt1028/s5/partition.py" rev="ba9257961" -->

Every row went into its audit whole (title, detail and rationale), clause by
clause against the tests its verifying cases name, and every touched case
whole, under the five review lessons of slices 3 and 4 (a case states each
clause its tests assert; a breakage no other guard hides; a call checked with
what it is given; a fixture on each boundary value; no test tagged to a case
that no longer states its clause). The audit held ten of the forty-six: in
each, a clause is not what the code does (section 8). They are left exactly as
accepted for the coordinator's ruling, with their rewrites and tests drafted
outside the repository. **Thirty-six rows are rewritten.**

Where the plan's reading did not hold, the brief, the code and the
coordinator's rulings were followed:

1. **The clauses were not all driven.** The plan (section 3.1) expected the
   accepted clauses to be tested already; in thirty-five of the thirty-six
   rewritten rows at least one clause was not (LLR-163 alone was driven
   throughout). Each gap now has a test or a tag, red by a one-line breakage
   (section 7), and each case whose text must state it is amended (section
   12).
2. **Ten rows hold a clause the code does not do** (section 8): LLR-132,
   LLR-143, LLR-144, LLR-149, LLR-153, LLR-161, LLR-164, LLR-182, LLR-188 and
   LLR-189. The plan named none of them. The coordinator ruled on all ten
   on 2026-12-05, and on LLR-176's reading (section 13).
3. **WI-1018's cases** (plan section 7): LLR-150 (B2) and LLR-208 (B8) are
   rewritten with their code names scrubbed and their meaning kept, as the
   plan says. LLR-153 (B6) is held: beside B6's label, its trigger (b) clause
   is stale (section 8), so its code names are not yet scrubbed.
4. **The plan's sample for LLR-317** (section 3.3, row 12) is close to what
   landed, but the landed text was written from the accepted text and the
   code, keeping the accepted wording where the sample paraphrased it.

## 1. What changed, against the Done-when

| Done-when | Slice 5, phase A |
|---|---|
| 3. Every existing SN, SR, LLR, IF and CMP row passes the rule; each rewrite keeps every obligation | **LLR, all but the held rows**: thirty-six design rows leave the standing list (50 rows to 14, 227 tokens to 53; section 9), each rewrite clause by clause in sections 2 to 6, every clause driven by a named test. Ten rows held for a ruling (section 8). What stays: the ten held rows (38 tokens) and the four Done-when 4 rows, LLR-050, LLR-157, LLR-159 and LLR-187 (15 tokens). |
| 4. A row that no longer fits is left and filed on trunk | No new re-cut proposed by this slice. LLR-188's held clause is LLR-159's question (WI-1104's re-cut); section 8 offers folding it there as one option. |
| 6. WI-1018's B1 to B9 | B2 (LLR-150) and B8 (LLR-208) rewritten, code names scrubbed and meaning kept; B6 (LLR-153) held (section 8). The disposition across all five slices is phase B's. |
| 9. Red-before tests; importers green; `trace.py --strict` clean | No kit source changed. Eighty-seven new tests and eighteen existing tests newly tagged to the case that states their clause, each proved by a one-line breakage (165 runs, section 7); the runs in section 10. |
| 1, 2, 5, 7, 8 | Not in this slice (met in slices 1 to 3). The close (the Deliverable over all five slices, the spec's move, the log fragment) is phase B's. |

**The commits.** `41fc0c922` (the consolidation, session-runner and
decision-record rows), `980d5d879` (the ruled-cover and held-status rows),
`2aedd2a00` (the loop, dispute, blackout and station-bookkeeping rows),
`5bae78b0e` (the session-throttle, brief-egress, merge-station and rollup
rows), `56149fda8` (the review-routing, lane, Done-when and policy-home rows),
and the commit carrying this record. Each row commit carries its tests, the
cases it amends, the regenerated evidence and the regenerated views.

Each row is `Accepted`; each change is text only. In each table the left
column quotes the accepted clause, code names as written; "kept verbatim"
means its words are unchanged, "kept, X now Y" that a code name is reworded to
what it is, and the right column names the test that drives the clause (each
in a verifying case's evidence, by node or by its module). A clause marked
"(reason)" is the row's argument, riding with the clause it explains. Every
cell of every row and case this slice amended — every cell, not only the
cells edited, `parameters` included — was scanned by the no-code rule as a
design row (no token) and by a hand scan for backticks, underscores,
suffixes, flags, inner capitals, call parentheses, test paths, line
references, constants, dotted names and module stems. What the hand scan
still finds is vocabulary, each listed under a row's "Considered and kept":
registry cell and key names (`follow_up`, `wi_refs`, `held_by`, MaxAge,
SpecRef, BlockRef), the runners' own output fields and the OpenTelemetry
names whose reading is the obligation (LLR-267, LLR-268 and their cases),
boundary and document file names (`docs/stack.ini`, `docs/agents.toml`,
`docs/iteration_index.md`, `docs/log.md`), trailer text (`WI:`,
`Blocked-WI:`) and git's own authorship tokens, which LLR-176 sweeps for.

## 2. The consolidation, session-runner and decision-record rows under SR-220, SR-222 and SR-225 (`41fc0c922`)

### LLR-210 (SR-220; TC-208, TC-254, TC-442) — amended: detail; TC-208 amended: method

Tests: `test_consolidate` (smoke), `test_consolidate_close` (slow), `test_policy_one_home` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The consolidation census: which queued rows are one work item, and the memory that stops the question being re-asked" | kept verbatim | — |
| The queue-overlap pre-filter's judgement half, as a producer of one adjudication row rather than a warn | kept verbatim | `test_consolidate_close.py::test_the_census_mints_one_row_and_refuses_a_second_while_it_is_pending`; **newly tagged** `test_the_minted_draft_carries_the_scope_the_digests_and_the_evidence` (the draft is an adjudication) |
| `clusters` selects the candidate set from `check_trajectory.queue_conflict_pairs` — the same three signals reported at PAIR grain so a caller reads edges instead of parsing warn sentences | kept, now "The cluster selection selects the candidate set from the queue-conflict detector's pairs" | `test_a_pair_only_the_queue_conflict_detector_sees_seeds_a_cluster`, `test_two_disjoint_overlapping_pairs_make_one_candidate_set` |
| widened by two signals the pair producer cannot carry: rows commissioned by one open-item edge | kept verbatim | `test_a_shared_open_item_edge_is_a_commissioning_signal`, `test_the_open_item_edge_is_unchanged_by_section_awareness`; TC-442's `test_consolidate_finds_every_open_item_edge_split_pred_edges_finds` |
| and rows whose SR-Refs reach design rows one source file's back-link tags name, or whose own body names the same source file | kept verbatim | `test_the_module_signal_reads_both_the_llr_join_and_the_row_prose`, `test_the_module_signal_does_not_fire_on_a_bare_module_name`; **newly tagged** `test_the_module_signal_reads_the_spec_body_not_only_the_cells` |
| A pair's commissioning finding names every open-item edge the two rows share and the spec of record they share, if any | kept verbatim | **new** `test_a_commissioning_finding_names_every_shared_edge_and_the_shared_spec` (two shared edges and the shared spec in one finding) |
| Two specrefs name one spec of record under the shared-spec rule the validator reads (`kitlib.registry.shared_spec`): two sections of one document are two specs, and a specref with no section covers the whole document | kept, the function's name dropped | `test_two_sections_of_one_plan_are_two_commissioning_specs`, `test_one_section_or_a_whole_file_still_pairs_on_the_commissioning_signal` |
| That rule is also the pair producer's shared-SpecRef signal, so a shared spec of record adds its name to the finding and selects no pair the pair producer does not already select | kept verbatim | `test_the_commissioning_spec_half_is_the_shared_spec_rule` |
| The population is the queued work rows (`queued_work`): a judgement row is never a candidate, and the `-000` example row is never one either | kept, the function's name and backticks dropped | `test_a_judgement_row_is_never_a_candidate_and_never_moves_the_queue_digest`, `test_the_example_row_is_never_a_candidate` |
| `census_draft` returns the row that cluster would mint, carrying its scope in the typed `Adjudicates` cell and its recursion guard in the typed `Digests` cell | kept, now "The census draft returns ..." | **newly tagged** `test_the_minted_draft_carries_the_scope_the_digests_and_the_evidence` |
| (a queue sha over the sorted id/title/needs/safety_class of the queued work rows | kept, "id/title/needs/safety_class" now "id, title, needs and safety class" | `test_the_queue_digest_covers_the_four_fields_that_change_the_question` |
| and a spine sha over the three spine registries) | kept verbatim | **new** `test_each_of_the_three_spine_registries_moves_the_spine_digest`; `test_the_spine_digest_hashes_whichever_carrier_is_live` |
| none while a judgement is active, while another consolidation row is queued, while a queued judgement's Adjudicates names a row of the candidate set, or while a queued judgement sorts at or before the row this census would mint in `schedule.evaluate`'s own order (the would-be row at its priority, with an id above every id on file), each naming that judgement | kept, now "in the scheduler's own order" | `test_no_row_is_minted_while_a_judgement_is_in_progress`, `test_no_row_is_minted_beside_a_pending_consolidation`, `test_a_queued_judgement_naming_a_candidate_refuses_by_name`, `test_a_queued_judgement_that_would_run_first_refuses_by_name` (equal priority and above; a lower one passes) |
| and a queued judgement that does neither refuses nothing | kept verbatim | `test_a_queued_judgement_naming_no_candidate_holds_nothing_back` |
| none for a queue sha a consolidation row already carries in ANY status, terminal included | kept verbatim | `test_a_queue_state_that_has_been_judged_is_never_judged_again` (done); **new** `test_a_queue_state_a_cancelled_consolidation_carries_is_not_judged_again` (cancelled) |
| and a row an earlier consolidation judgement minted neither seeds a cluster nor may be re-absorbed | kept verbatim | `test_a_consolidations_own_successor_does_not_seed_the_next_census`, `test_re_absorbing_a_row_a_consolidation_minted_is_refused_by_name` |
| That row is read from the judgement that ENACTED the absorption (`enacted_absorbs`): a `done` consolidation row whose own spec records a `## Consolidation` outcome of `consolidate` (`parse_verdict`) and whose `## Dispositions` draft supersedes a `restructured` row (`absorbed_ids`); its successor is the row whose `Supersedes` names that row | kept, the function names now "read by the verdict parser" and "read by the absorbed-set reader", backticks dropped | `test_a_consolidations_own_successor_does_not_seed_the_next_census`, `test_a_judgement_that_enacted_no_consolidation_makes_no_successor` |
| A consolidation row that queued, edged or returned its rows, one cancelled, or one whose scope alone names them enacted nothing | kept verbatim | `test_a_judgement_that_enacted_no_consolidation_makes_no_successor`, `test_a_consolidation_scope_with_no_recorded_verdict_makes_no_successor` |
| and a hand consolidation leaves no such row, so neither makes a successor: the host seeds clusters and may be absorbed | kept verbatim | `test_a_hand_consolidations_host_is_not_read_as_judged` |
| The brief's prior-consolidation lines read every absorption from the successors' `Supersedes` (`prior_absorbs`), keeping an absorption after its successor is itself absorbed | kept, the function's name dropped | `test_prior_absorbs_reports_each_consolidations_absorbed_set`, `test_prior_keeps_an_absorption_after_its_successor_is_itself_absorbed` |
| and mark each absorbed row as judged, naming the judging row, or by hand (`prior_line`, `HAND_LABEL`), so a mixed absorption is marked row by row | kept, the names dropped | `test_prior_labels_a_hand_consolidation_as_unjudged`, `test_prior_keeps_an_absorption_after_its_successor_is_itself_absorbed` |
| `parse_verdict` and `close_refusal` read the verdict's typed outcome block and refuse by name for any row it moves that is not queued | kept, now "The verdict parser and the close refusal" | `test_a_malformed_verdict_block_refuses_and_never_defaults`, `test_the_close_refuses_a_row_that_left_the_queue_by_name`; `test_consolidate_close.py::test_the_close_refuses_by_name_when_an_absorbed_row_was_claimed` |
| `restructured_text`, `returned_text` and `edged_text` are the pure transforms the two call sites write back | kept, now "the restructured, returned and edged transforms" | `test_an_absorbed_rows_scope_text_is_byte_identical_and_specref_kept`, the edge-write tests (pure, text in and out); `test_consolidate_close.py::test_a_consolidate_verdict_absorbs_its_cluster_end_to_end`, `::test_queue_with_edge_writes_the_hard_needs_edge`, `::test_return_to_draft_moves_the_row_back_with_the_finding_quoted` (written back) |
| and `archive_absorbed` performs the absorbed rows' move to the fourth terminal folder at the mint, where the successor's id exists | kept, now "the absorbed-row archive" | `test_consolidate_close.py::test_a_consolidate_verdict_absorbs_its_cluster_end_to_end`, `::test_a_row_claimed_between_close_and_merge_refuses_the_whole_mint` |
| The queue-with-edge transform gives a waiter whose frontmatter carries no `needs` line one holding just the blocker, inserted at the top of the frontmatter, ahead of any table, with the rest of the specification byte-identical | kept, backticks dropped | `test_the_edge_write_inserts_a_missing_needs_line`, `test_the_inserted_needs_line_is_top_level_before_any_table`; `test_consolidate_close.py::test_queue_with_edge_gives_a_waiter_with_no_needs_line_one` |
| A row with a `needs` line is extended as before, idempotently: a row already waiting on the blocker, hard or soft, comes back unchanged | kept, backticks dropped | `test_the_edge_write_is_surgical_and_idempotent` |
| a specification whose frontmatter fence cannot be found, whose frontmatter does not parse, or whose `needs` list is not on one line is refused | kept, backticks dropped | `test_the_edge_write_refuses_a_frontmatter_it_cannot_read` |
| rationale: a census fires on a STATE ... the memory is the load-bearing part; the memory is a registry cell so it survives the judging row going terminal | kept verbatim (reason) | rides with the judged-state tests (done and cancelled) |
| rationale: the module is separate from the mint ...: the decision half is testable with no repository at all, and the one allocator ... so the arrow between the two modules runs one way and the effect lives with the allocator | kept verbatim (reason; its one checkable part driven) | **new** `test_the_census_module_never_reaches_back_to_the_allocator`; the in-process TC-208 tests run on no repository |

**Row rule 3.** Within SR-220: one judgement per overlapping set and per queue state, never while another judgement is in progress, queued over an item of the set or queued to run before it, each refusal naming it; never seeding from or re-absorbing an item an enacted consolidation created; an absorbed item closed in a terminal state naming its one successor, its scope text unchanged. The signals, digests and transforms are this row's design. TC-208 against LLR-210, IF-177 and IF-178: the added sentences are the row's clauses (IF-177's pair producer and IF-178's carrier resolver are as before). TC-254 and TC-442 are not amended.

**Considered and kept.** census, consolidate (the outcome word), registry (English and the outcome vocabulary); SR-Refs, SpecRef, Adjudicates, Digests, Supersedes (registry cells as vocabulary); ## Consolidation, ## Dispositions (spec headings); needs (the frontmatter key, as vocabulary); -000; PAIR, ANY, ENACTED, STATE (emphasis, accepted). None is a rule hit.

**Tests added.**
- `test_a_queue_state_a_cancelled_consolidation_carries_is_not_judged_again`; breakage: only a done consolidation's recorded queue digest refuses — red.
- `test_each_of_the_three_spine_registries_moves_the_spine_digest`; breakage: the test-case registry dropped from the spine digest — red.
- `test_a_commissioning_finding_names_every_shared_edge_and_the_shared_spec`; breakage: the finding names one shared edge only — red.
- `test_the_census_module_never_reaches_back_to_the_allocator`; breakage: the census module imports the allocator (under a never-taken branch) — red.
- Newly tagged (TC-208): `test_the_minted_draft_carries_the_scope_the_digests_and_the_evidence`; breakage: the draft's scope cell drops a candidate — red. `test_the_module_signal_reads_the_spec_body_not_only_the_cells`; breakage: the module signal blind to the spec body — red.

**Case amended.** TC-208 `method`: the three registries moving the spine digest, the finding naming every shared edge and spec, the module signal reading the spec body, the draft's scope and digests, the one-way arrow, and "a done consolidation row" widened to "a consolidation row ..., done or cancelled", each asserted by a test it names; the backticked `needs` and `~` now plain. Every cell scanned whole; no parameters cell.

**Left alone, naming code.** TC-442 (not amended; no clause of this row needs it) names code in its method and expected: "consolidate's commissioning-source reader", `kitlib.spine.split_pred_edges`, "agent_common's ref split", `kitlib.spine.refs`, "intake's owning-SR hint". It goes to no sitting from this slice unless amended; flagged for the builder.

### LLR-266 (SR-222; TC-262, TC-362) — amended: detail; TC-262 amended: method

Tests: `test_session_adapters` (smoke; the module is tagged TC-262 and TC-263 whole), `test_accounts` (TC-362).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "One adapter per provider runner captures its structured output" | kept verbatim | — |
| adapter_for(argv) picks the adapter by the basename prefix of the executable argv launches (claude, codex, opencode, case-insensitive), else a plain adapter that changes nothing | kept, now "The adapter selector ... the executable the argv launches" | `test_the_adapter_is_chosen_by_the_cli_actually_launched` |
| A stand-in gets the plain adapter, which leaves argv, final text and usage as the claude-shaped reader returns them | kept verbatim | **new** `test_claude_and_a_stand_in_launch_as_their_route_is_written` (argv unchanged, final text the stream as captured, claude-shaped usage read) |
| prepare(argv) adds the runner's structured-output flags once | kept, now "The adapter's launch preparation" | `test_codex_json_flag_is_not_doubled_when_the_template_carries_it`; **new** `test_opencode_format_flag_is_not_doubled_when_the_template_carries_it` |
| codex gets both --json and an -o/--output-last-message temp file | kept, the flags now "its JSON event-stream flag and a last-message temp file" | `test_codex_route_runs_exec_json_beside_the_last_message_file` |
| opencode gets --format json | kept, now "its JSON format flag" | `test_opencode_route_runs_format_json` |
| claude's route emits stream-json | kept verbatim | **new** `test_claude_and_a_stand_in_launch_as_their_route_is_written` (every claude route in this repository's roster asks for stream-json; the claude adapter adds nothing) |
| run_session captures the whole stream; the adapter, not the launch, reads the final text | kept, now "The headless launch captures the whole stream" | `test_a_successful_codex_call_keeps_its_usage_and_its_final_text`, `test_a_successful_opencode_call_keeps_its_usage_and_its_final_text` (through the service with an injected launch) |
| codex's is the last-message file on a zero exit and the stream otherwise | kept verbatim | `test_a_successful_codex_call_keeps_its_usage_and_its_final_text`; **new** `test_the_final_text_is_the_failed_codex_stream_and_opencodes_last_spoken_step` (a failed exit reads the stream) |
| opencode's is the text of the last step that spoke | kept verbatim | **new** same test (a later silent step does not blank it) |
| or the stream as it came when no JSON event parsed | kept verbatim | `test_opencode_output_with_no_json_event_passes_through_as_text` |
| raw_usage(stream) returns the usage-bearing events (codex's events carrying a usage object, opencode's step_finish events) as a JSON array whose members are the runner's own lines, byte for byte | kept, now "The raw-usage reader ... step-finish events" | `test_raw_usage_keeps_the_usage_line_byte_for_byte`, `test_a_usage_line_with_surrounding_whitespace_is_kept_as_written` |
| and the usage record stores it in the raw-usage column | kept verbatim | `test_the_usage_record_carries_the_verbatim_line_beside_the_parsed_counts` |
| An attached sitting keeps its argv as written | kept verbatim | **new** `test_an_attached_sitting_keeps_its_argv_as_written` |
| The adapter receives the call's composed environment and does not select, replace or infer an account home | kept verbatim | **new** `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` (the call's composed home is read, the ambient one is not); TC-362's account launches (`test_two_accounts_of_one_cli_launch_under_two_homes` and the rest) |
| rationale (three sentences) | kept verbatim (reason) | — |

**Row rule 3.** Within SR-222: the runner's raw usage kept verbatim, a successful call's usage surviving where its text is read from a separate file, and a stand-in carrying the same columns; the selection, flags and final-text rules are this row's design. TC-262 against LLR-266 and IF-245: every added sentence is a row clause; IF-245 names the same seam (the codex rollout read under the launch's home). TC-362 is not amended.

**Considered and kept.** claude, codex, opencode (the runners); stream-json (an output-format value, not a flag); "sitting" (a hands-on session, English); "raw-usage column" (the record's column name).

**Tests added.**
- `test_claude_and_a_stand_in_launch_as_their_route_is_written`; breakages: the plain adapter adds a flag to the argv — red; the plain adapter strips the final text — red; this repository's first claude route asks for plain json — red.
- `test_opencode_format_flag_is_not_doubled_when_the_template_carries_it`; breakage: the format flag appended whether or not the template carries it — red.
- `test_the_final_text_is_the_failed_codex_stream_and_opencodes_last_spoken_step`; breakages: codex reads its last-message file on a failed exit too — red; opencode's final text is the last step, spoken or not — red.
- `test_an_attached_sitting_keeps_its_argv_as_written`; breakage: an attached sitting given the launched runner's adapter — red (the JSON and last-message flags appear).
- `test_occupancy_reads_the_calls_composed_codex_home_and_no_other`; breakage: the adapter handed the ambient environment rather than the call's composed one — red.

**Case amended.** TC-262 `method`: the stand-in's unchanged argv, text and usage; the claude route and its adapter; the opencode flag once; the failed codex call's text; the last spoken step; the attached sitting; the composed environment. The flags it named (`--json`, `--format json`) and the event type `step_finish` are now in words. Every cell scanned whole; no parameters cell.

**For the coordinator (reading).** "claude's route emits stream-json" is true of this repository's roster (every claude route declares stream-json output), and the new test pins it there. The shipped roster template's claude route asks for plain JSON (`--output-format json`); the claude adapter reads either, so nothing breaks, but the clause describes this repository's route, not the template's. Kept as written; if the row should speak of the template too, that is a meaning change to rule.

### LLR-267 (SR-222; TC-263, TC-362) — amended: detail; TC-263 amended: method

Tests: `test_session_adapters` (smoke; the module is tagged TC-262 and TC-263 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Context occupancy is read from the latest request's prompt" | kept verbatim | — |
| context(stream, env, session_id) returns (session_id, used, window, pct) for the session's final model request, each field empty where the runner does not report it | kept, now "The occupancy reader returns the session id, used, window and percent ..." | `test_claude_occupancy_is_the_final_calls_prompt_not_the_cumulative_usage`, `test_an_unknown_cli_reports_no_occupancy` |
| claude: used is the last assistant event's message.usage input_tokens + cache_read_input_tokens + cache_creation_input_tokens | kept verbatim | `test_claude_occupancy_is_the_final_calls_prompt_not_the_cumulative_usage`, `test_claude_occupancy_docstring_names_its_source_field` |
| falling back to the result's last usage.iterations entry | kept verbatim | **new** `test_claude_occupancy_falls_back_to_the_results_last_iteration` |
| the window is the contextWindow of the modelUsage entry for the model that request named, so a background model's entry beside it is never taken | kept verbatim | `test_claude_occupancy_is_the_final_calls_prompt_not_the_cumulative_usage` (the live fixture carries a background model's entry); the new fallback test (no model named: no window guessed) |
| codex: the exec --json turn usage is cumulative over the thread and is never read as occupancy | kept, "exec --json" now "the exec event stream's" | `test_codex_exec_usage_is_cumulative_so_no_occupancy_is_read_from_it` |
| used is the last rollout token_count event's info.last_token_usage.input_tokens and the window its info.model_context_window | kept verbatim | `test_codex_occupancy_reads_the_last_request_from_its_rollout` |
| read from the rollout file named for exactly this thread id under the launch environment's CODEX_HOME or, when that is unset, under codex's own default home | kept verbatim | `test_codex_occupancy_reads_the_last_request_from_its_rollout`, `test_codex_occupancy_falls_back_to_codexs_default_home`, `test_an_explicit_codex_home_wins_over_the_default`, `test_codex_default_home_follows_the_launch_home_on_posix`, `test_codex_default_home_ignores_a_launch_home_override_on_windows` |
| and blank when no rollout for that thread id exists there | kept verbatim | `test_codex_occupancy_stays_blank_without_this_threads_rollout` |
| opencode: used is the last step_finish event's part.tokens input + cache.read + cache.write; opencode reports no window, so window and percent stay blank | kept verbatim | `test_opencode_occupancy_is_the_last_steps_prompt_and_no_window_is_guessed` |
| pct is the rounded percent when used and a positive window are both counts | kept verbatim | **new** `test_the_percent_needs_a_used_count_and_a_positive_window` (a zero window leaves it blank) |
| The session service writes the four fields to the session-id, context-used, context-window and context-pct columns for every call | kept verbatim | `test_claude_occupancy_through_the_invocation_boundary_stays_under_the_window`; **new** `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` (the session-id column carries the thread) |
| A qualified Codex call reads only its composed CODEX_HOME; no rollout from another account is considered | kept verbatim | **new** `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` (the ambient home holds another rollout of the same thread, which is not read) |
| rationale (three sentences) | kept verbatim (reason) | — |

**Row rule 3.** Within SR-222: "occupancy is the latest request's prompt over the model's window, blank where the runner reports no window, so no session reports occupancy above 100% because counts accumulated across its requests"; the fallback, percent rule and home read are this row's design. TC-263 against LLR-267: the added sentences are the row's clauses. TC-362 is not amended.

**Considered and kept.** message.usage, input_tokens, cache_read_input_tokens, cache_creation_input_tokens, usage.iterations, contextWindow, modelUsage, token_count, info.last_token_usage.input_tokens, info.model_context_window, step_finish, part.tokens, cache.read, cache.write (the runners' own output fields, not kit code: the row's obligation is which of them is read, so naming them is the clause); CODEX_HOME (codex's own environment variable); none is a rule hit.

**Tests added.**
- `test_claude_occupancy_falls_back_to_the_results_last_iteration`; breakage: the fallback reads the first iteration — red.
- `test_the_percent_needs_a_used_count_and_a_positive_window`; breakage: a zero window divided — red (division by zero).
- `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` (shared with LLR-266); breakages: the session-id column not written — red; a qualified codex call reads the ambient home — red.

**Case amended.** TC-263 `method`: the iteration fallback, the percent rule, the composed home and the session-id column stated; "docstring" now "own statement". Every cell scanned whole; no parameters cell.

### LLR-268 (SR-222; TC-264, TC-362) — amended: detail; TC-264 amended: method

Tests: `test_session_service` (smoke; the module is tagged TC-264 and TC-265 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Each adapter maps its runner's usage to the pinned OpenTelemetry names" | kept verbatim | — |
| usage(stream) returns one dict with exactly the USAGE_KEYS columns for every runner: cli, semconv (OTEL_SEMCONV, ... at commit e57c543...), gen_ai.provider.name, gen_ai.response.model, gen_ai.conversation.id, the five USAGE_COUNT_KEYS (...), fresh-input-tokens, cost-usd, usage-scope and raw-usage | kept, now "The usage mapping returns one record with exactly the usage record's columns ... (the pinned convention revision, ...) ... the five usage counts (...)" | `test_every_provider_row_carries_the_same_columns`; **new** `test_the_record_columns_the_pinned_revision_and_the_one_builder` (the fourteen columns in order, the revision) |
| usage_record is the one builder: input_tokens = fresh + cache read + cache write over the parts reported, fresh-input-tokens = input_tokens - cache read - cache write | kept, now "The usage-record builder is the one builder" | **new** same test (input over the parts reported); `test_claude_usage_is_mapped_to_the_pinned_otel_names`, `test_codex_usage_is_mapped_inclusive_with_fresh_input_derived` |
| and an unreported count is "" rather than 0 | kept verbatim | **new** same test; `test_gemini_usage_is_recorded_with_unread_values_empty` |
| claude (and a stand-in's claude-shaped result): fresh is usage.input_tokens, cache read and write are cache_read_input_tokens and cache_creation_input_tokens | kept verbatim | `test_claude_usage_is_mapped_to_the_pinned_otel_names` |
| reasoning is usage.output_tokens_details.thinking_tokens | kept verbatim | `test_claude_reasoning_tokens_are_read_from_the_field_the_cli_emits` |
| the response model is the last assistant event's message.model | kept verbatim | `test_claude_reported_model_survives_a_background_model_beside_it` |
| else the result's model | kept verbatim | **new** `test_claude_reported_model_falls_back_to_the_results_own_model` |
| else the one modelUsage entry whose input and output counts match | kept verbatim | `test_claude_reported_model_without_assistant_events_is_the_matching_entry` |
| and raw-usage is the whole result event line verbatim | kept verbatim | `test_claude_usage_is_mapped_to_the_pinned_otel_names` |
| That line carries the result text, so the log writer redacts header values (LLR-177) | kept verbatim | `test_a_credential_in_a_raw_usage_line_is_redacted_in_the_log_header` (in this module, tagged TC-264 with it) |
| ClaudeAdapter.provider names the claude runner's default provider, anthropic; the plain adapter names no provider | kept, now "The claude adapter's provider" | `test_claude_usage_is_mapped_to_the_pinned_otel_names`, `test_every_provider_row_carries_the_same_columns` (the stand-in's provider empty) |
| codex: the last event carrying usage (turn.completed) | kept verbatim | **new** `test_codex_reads_its_last_usage_event_and_leaves_unreported_values_empty` |
| whose input_tokens already includes cached_input_tokens, with cache writes taken as included too, as the codex usage shape implies but not yet verified live; fresh is input_tokens less cached_input_tokens and cache_write_input_tokens, clamped at zero | kept verbatim | `test_codex_usage_is_mapped_inclusive_with_fresh_input_derived`, `test_codex_cache_write_present_or_absent_inline_recording_variant` (4000 clamps at zero) |
| cache_write_input_tokens and reasoning_output_tokens are read when reported and stay empty when absent | kept verbatim | the cache-write variants above; **new** codex test above (reasoning absent stays empty) |
| no response model is reported; the conversation is thread.started.thread_id; scope thread | kept verbatim | **new** codex test above (no model, scope thread); `test_codex_usage_is_mapped_inclusive_with_fresh_input_derived` (the thread) |
| CodexAdapter.provider names the codex runner's default provider, openai | kept, now "the codex adapter's provider" | `test_codex_usage_is_mapped_inclusive_with_fresh_input_derived` |
| opencode: every step_finish part summed, fresh from tokens.input, cache from tokens.cache.read and write, output as tokens.output plus tokens.reasoning | kept, "step_finish" now "step-finish" | `test_opencode_usage_is_summed_over_its_steps_and_made_inclusive` |
| cost from part.cost | kept verbatim | **new** `test_opencode_cost_is_summed_from_its_steps_and_no_model_is_named` |
| no provider or response model is named | kept verbatim | `test_opencode_usage_is_summed_over_its_steps_and_made_inclusive` (provider); **new** opencode test above (model) |
| The provider constants do not detect a runner reconfigured to another provider | kept, now "The provider names" | `test_codex_provider_name_stays_at_its_default_when_reconfigured` |
| usage(stream) reads only the call's own captured stream; account-home telemetry is stated by LLR-267 | kept, now "The usage mapping reads only ..." | **new** `test_the_usage_mapping_reads_only_the_calls_own_stream` (no usage reader opens a file or reads the environment) |
| rationale (three sentences) | kept verbatim (reason) | — |

**Row rule 3.** Within SR-222: the vocabulary pinned to a named revision, inclusive input, one fresh-input formula, raw usage verbatim, unreported counts empty, provider names anthropic and openai even when reconfigured and empty for any other runner; the per-runner mapping is this row's design. TC-264 against LLR-268: every added sentence is a row clause. TC-362 is not amended.

**Considered and kept.** The OpenTelemetry generative-AI names (gen_ai.provider.name, gen_ai.usage.input_tokens and the rest: the published vocabulary the row pins, not kit code); the runners' own output fields (usage.input_tokens, cache_read_input_tokens, cache_creation_input_tokens, output_tokens_details.thinking_tokens, message.model, modelUsage, turn.completed, cached_input_tokens, cache_write_input_tokens, reasoning_output_tokens, thread.started.thread_id, tokens.input, tokens.cache.read, tokens.output, tokens.reasoning, part.cost: which field is read is the clause); the revision hash; the record's column names (fresh-input-tokens, cost-usd, usage-scope, raw-usage). None is a rule hit.

**Tests added.**
- `test_the_record_columns_the_pinned_revision_and_the_one_builder`; breakages: the usage-scope column dropped — red; the builder counts an unreported part as zero — red.
- `test_claude_reported_model_falls_back_to_the_results_own_model`; breakage: the result's own model skipped — red (the matching entry wins).
- `test_codex_reads_its_last_usage_event_and_leaves_unreported_values_empty`; breakages: codex reads its first usage event — red; its unreported reasoning read as zero — red; its scope recorded as the invocation — red.
- `test_opencode_cost_is_summed_from_its_steps_and_no_model_is_named`; breakage: opencode's cost not read — red.
- `test_the_usage_mapping_reads_only_the_calls_own_stream`; breakage: codex's usage reads the environment — red.

**Case amended.** TC-264 `method`: the fourteen columns and the revision, the builder's sum over reported parts, claude's result-model fallback, codex's last usage event, absent model and thread scope, opencode's summed cost and absent model, and the stream-only read stated; "a gemini --output-format json result" (a flag) now "a gemini JSON-format result". Every cell scanned whole; no parameters cell. The `expected` cell names output_tokens_details.thinking_tokens, a runner field, kept.

### LLR-282 (SR-225; TC-292) — amended: title, detail, rationale; TC-292 amended: method, expected

Tests: `test_decision_record` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The decision_recording dial reads off when undeclared and record when unrecognized" | kept, "decision_recording" now "decision-recording" | — |
| decision_recording(docs) reads [authority] decision_recording from the policy file through process_config | kept, now "The dial reader reads the decision-recording key of the policy file's [authority] section through the policy file's one reader" | **new** `test_the_dial_is_read_through_the_policy_files_one_reader` (the reader replaced, the dial follows it); `test_each_declared_value_reads_as_itself` |
| and returns one of DECISION_RECORDING_MODES, which is kitlib.decisions.MODES (off, record, escalate-first) | kept, now "one of the dial's modes, which are the decisions record's own alphabet (off, record, escalate-first)" | **new** `test_the_dial_alphabet_is_the_decisions_records_own` (the reader's modes are the record's alphabet itself) |
| off when the key is not declared | kept verbatim | `test_an_undeclared_dial_reads_off` |
| the value's mode_word when that is one of the modes | kept, "mode_word" now "normalized word" | `test_each_declared_value_reads_as_itself`, `test_a_padded_or_mixed_case_value_is_accepted_as_the_reader_reads_it` |
| and record for any other declared value, a wrong-typed one included | kept verbatim | `test_an_unrecognized_value_is_refused_and_read_as_record`, `test_a_wrong_typed_value_is_refused` |
| mode_word(value) is the one normalization, the value trimmed and lowercased, or None for a value that is not text | kept, now "The one normalization is ..., or nothing for a value that is not text" | `test_the_reader_and_the_validator_share_one_normalization` |
| The key is registered in PROCESS_ONLY_KEYS as a str | kept, now "registered among the policy file's own keys as text" | **new** `test_a_wrong_typed_value_is_refused_as_the_wrong_type` (a boolean is refused as the wrong type, "expected str") |
| and in PROCESS_KEY_VOCAB as the three modes | kept, now "in the policy file's key vocabulary as the three modes" | `test_an_unrecognized_value_is_refused_and_read_as_record` (one conflict naming the three); **new** `test_the_dial_alphabet_is_the_decisions_records_own` (the vocabulary is those three) |
| config_conflicts compares a named-mode dial's value through the same mode_word, so a padded or mixed-case value the reader honours is not refused and another value is | kept, now "the policy check compares ... through the same normalization" | `test_a_padded_or_mixed_case_value_is_accepted_as_the_reader_reads_it`, `test_an_unrecognized_value_is_refused_and_read_as_record` |
| the refusal listing that dial's own words rather than the acceptance rungs' message | kept verbatim | `test_an_unrecognized_value_is_refused_and_read_as_record` ("rung" absent) |
| rationale: undeclared reads off because the template ships off ... | kept verbatim (reason); the shipped value | `test_the_template_ships_off_and_this_repo_records` |
| rationale: unrecognized reads record ...; the loud refusal is config_conflicts' ... | kept, "config_conflicts'" now "the policy check's" (reason) | rides with the unrecognized-value test |
| rationale: one normalization serves the reader and the validator | kept verbatim (reason) | `test_the_reader_and_the_validator_share_one_normalization` |
| rationale: the alphabet is the record module's, so the reader, the merge-slot check and the session note cannot spell it three ways | kept verbatim (reason) | **new** `test_the_dial_alphabet_is_the_decisions_records_own` |

**Row rule 3.** Within SR-225: "A value of the dial outside its three, compared trimmed and case-folded, is refused where the policy file is checked" and an undeclared dial owes nothing; the row's reader, normalization and registration are the design of that, and say nothing beyond it. TC-292 against LLR-282: (f) and (g) are the row's alphabet and reader clauses; the wrong-type wording in (d) is the row's registration as text.

**Considered and kept.** [authority] (the policy file's section, a boundary file's vocabulary); off, record, escalate-first (the dial's values); "decisions" (the record's name in English).

**Tests added.**
- `test_a_wrong_typed_value_is_refused_as_the_wrong_type`; breakage: the dial registered as a boolean rather than text in the policy file's own-key table — red (the boolean is then refused only by the vocabulary line, which does not say "expected str").
- `test_the_dial_alphabet_is_the_decisions_records_own`; breakage: the reader's modes a literal copy of the three words instead of the record's own alphabet — red on the identity.
- `test_the_dial_is_read_through_the_policy_files_one_reader`; breakage: the reader reads the policy file itself instead of through the one reader — red (the replaced reader is bypassed).

**Case amended.** TC-292 `method`: (d) states the boolean refused as the wrong type for a key registered as text; (f) the one alphabet and (g) the one reader added; "mode_word" now "the one normalization". `expected`: "SR-225 AcceptanceCriteria" now "SR-225's acceptance criteria". Every cell scanned whole; no parameters cell.

### LLR-284 (SR-225; TC-294) — amended: detail; TC-294 amended: method, expected

Tests: `test_decision_record_merge` (slow), `test_decision_record` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The merge slot refuses a close that owes its decisions record and carries none" | kept verbatim | — |
| _decision_record_refusal(root, branch, outcomes) is a rung of _merge_refusal | kept, now "The decisions-record rung is a rung of the merge slot's refusal ladder" | `test_a_recording_dial_refuses_a_close_without_its_record` (the ladder's refusal names the record) |
| taken through _close_record_refusal directly after the per-close report rung | kept, now "taken through the close's owed-records rung directly after the per-close report rung" | **new** `test_the_record_rung_follows_the_per_close_report_rung` (a partial close missing both is refused for the report first, by the one owed-records rung) |
| It reads the dial through agent_common.decision_recording from the trunk's docs | kept, now "through the shared dial reader from the trunk's docs" | `test_a_recording_dial_refuses_a_close_without_its_record` (the dial is declared on the trunk only) |
| and returns None at once under off | kept, "None" now "nothing" | `test_the_off_dial_reads_nothing` |
| Otherwise it first returns the first config_conflicts finding, when there is one, as the refusal, so a dial value outside its alphabet is refused as configuration before the record is read | kept, now "the first finding of the policy-file check" | `test_a_dial_typo_is_refused_as_configuration_before_any_record` |
| It then reads record_path(branch) off the branch's tree with git show | kept, now "reads the branch's record path off the branch's tree with git show" | `test_a_lane_carrying_its_record_passes_the_rung` (the record lives on the branch only) |
| A branch name record_path refuses is treated as an absent record | kept, now "A branch name the record path refuses" | `test_a_branch_name_no_record_can_carry_is_refused` |
| When the record is absent and kitlib.decisions.owed holds for the branch's outcomes, it returns kitlib.decisions.missing_record_refusal | kept, now "the decisions record's owed rule ... the decisions record's missing-record refusal" | **new** `test_the_missing_record_refusal_names_the_branch_and_the_dial_and_only_when_owed` (no claimed row closed: nothing refused); the refusal tests above |
| for an absent path, a refusal naming the branch, path and dial | kept verbatim | **new** same test (branch, path and the declared escalate-first dial) |
| for a refused name, a refusal naming the branch and reason | kept verbatim | `test_a_branch_name_no_record_can_carry_is_refused` |
| When the path is present it prints one line per record_findings finding, naming the path, and returns None | kept, now "one line per finding of the record's format check ... returns nothing" | **new** `test_each_finding_of_a_present_record_is_one_line_naming_its_path` (two findings, two lines); `test_a_malformed_entry_is_reported_and_does_not_refuse`, `test_a_lane_carrying_its_record_passes_the_rung` |
| docs/decisions/ joins the surfaces an adjudication-only lane may touch without falling off the no-checks path, since an adjudicator writes its record there | kept verbatim | **new** `test_an_adjudication_lane_writing_its_record_keeps_the_no_checks_scope` |
| agent_loop.session_body appends session_note for the lane's branch, read under the same dial, to the body of a build or an adjudication session | kept, now "The loop's session body appends the decisions-record session note ..." | **newly tagged** `test_decision_record.py::test_a_build_session_is_handed_the_note_by_the_dial`, `::test_an_adjudication_session_is_handed_the_note_too` |
| a review session's brief is composed by reviewer_prompt, apart from that fork, and is not handed it | kept, now "composed by the review-brief composer" | **newly tagged** `test_decision_record.py::test_a_review_session_is_not_handed_the_note` |
| rationale (four sentences: read off the branch's tree like the report; the rung beside the report rung and before the checks rung; configuration judged first; the note appended at the one fork) | kept verbatim (reason) | ride with the order, configuration and note tests above |

**Row rule 3.** Within SR-225: under a recording dial a close without its record is refused naming the path, a present record is reported and does not refuse, an off dial reads nothing, a bad dial value is refused as configuration before the record is read, and a build or adjudication session is told the path while a review session is not; the rung's place in the ladder and the no-checks surface are this row's design. TC-294 against LLR-284 and IF-255: (g) to (j) are the row's clauses; IF-255's file and path are as before.

**Considered and kept.** "git show" (git's own command, not kit code); docs/decisions/ (the record folder, a boundary path in a design row); "no-checks path", "owed-records rung", "refusal ladder" (the merge slot's own vocabulary, as in slice 3); off, record, escalate-first.

**Tests added.**
- `test_each_finding_of_a_present_record_is_one_line_naming_its_path`; breakage: only the first finding printed — red (one line, not two).
- `test_the_missing_record_refusal_names_the_branch_and_the_dial_and_only_when_owed`; breakages: the refusal handed a fixed dial instead of the declared one — red; an absent record refused whether or not it is owed — red.
- `test_the_record_rung_follows_the_per_close_report_rung`; breakage: the owed-records rung takes the record before the report — red (the refusal names the record).
- `test_an_adjudication_lane_writing_its_record_keeps_the_no_checks_scope`; breakage: the decisions folder dropped from the adjudication surfaces — red.
- Newly tagged (TC-294) in `test_decision_record`: the build, adjudication and review session tests; breakages: the build body without the note — red; the adjudication body without the note — red; the review brief handed the note — red.
- Existing `test_a_recording_dial_refuses_a_close_without_its_record`, for the trunk's-docs clause; breakage: the dial read from a folder other than the trunk's docs — red.

**Case amended.** TC-294 `method`: (f)'s branch and file now in words (it named `operator#cleanup` and its file); (g) the rung's lines and refusal, (h) its place, (i) the no-checks path and (j) the session note added, each a clause its newly named tests assert. `expected`: "AcceptanceCriteria" now "acceptance criteria". Every cell scanned whole; no parameters cell.

### LLR-303 (SR-225; TC-319) — amended: detail; TC-319 amended: method

Tests: `test_decision_overrule` (smoke), `test_ruling_sync` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Commit-local overrule-to-work synchronization" | kept verbatim | — |
| git_paths reads every diff and tree path list from git with NUL delimiters as bytes, decoded as UTF-8 with surrogateescape, so a quoted or non-UTF-8 path is kept rather than replaced | kept, now "The path reader ... with surrogate escapes" | `test_a_record_path_git_would_quote_is_still_judged`, `test_a_citing_spec_path_git_would_quote_discharges_the_overrule`, `test_a_record_path_that_is_not_utf8_is_refused_never_read_as_absent` |
| git_show returns a path's text in one tree or None when that tree lacks it | kept, now "The blob reader ... or nothing when that tree lacks it" | **new** `test_a_record_new_in_the_commit_owes_every_overrule_it_carries` (the parent lacks the record: read as absent, not unreadable) |
| it raises UnreadableBlob when a listed blob cannot be read | kept, now "an unreadable-blob refusal" | `test_ruling_sync.py::test_a_parent_the_repository_cannot_read_is_refused_by_name` (a listed blob the store cannot read) |
| and, before asking git, for a non-UTF-8 path, naming its byte escaped | kept verbatim | `test_a_record_path_that_is_not_utf8_is_refused_never_read_as_absent` |
| ruling_sync_lines turns either into one refusal for both arms, so a record, open specification or citing row it reads with such a path is refused, while an unread non-UTF-8 path is not | kept, now "The ruling sync" | the not-UTF-8 test above; `test_a_path_that_is_not_utf8_and_never_read_is_not_refused` |
| _open_spec accepts a non-example work specification only under the queued or active work folders | kept, now "The open-work test" | `test_an_active_row_counts_and_a_terminal_one_does_not`, `test_an_example_spec_does_not_discharge_an_overrule` |
| _owed_overrules compares each changed decisions record between the parent and resulting tree, returning sorted citations for entries newly overruled by kitlib.decisions.newly_overruled | kept, now "The owed-overrule reader ... as the decisions record's newly-overruled reader reads them" | `test_an_overrule_with_no_citing_row_is_refused_at_the_commit`, `test_an_entry_already_overruled_owes_nothing_again`; **new** `test_the_owed_citations_come_in_entry_id_order` (D-10 written before D-9: owed D-9 then D-10) |
| and one refusal line for each record in the resulting tree that does not parse, naming the record and parse error | kept verbatim | `test_a_record_that_does_not_parse_is_refused_at_the_commit_and_the_merge_slot` |
| An unparseable parent side contributes no prior overrule, so a repair owes every overrule shown by its resulting record | kept verbatim | `test_a_repair_of_an_unparseable_parent_owes_every_overrule_it_shows` |
| overrule_sync_lines(changed, before, after) receives the diff paths and parent/resulting-tree readers; for every owed token docs/decisions/<run>.toml#D-<digits>, it reads the resulting text only of queued or active specifications changed in that diff | kept, now "The overrule sync receives the diff paths and the parent and resulting-tree readers" | `test_an_overrule_filed_with_a_new_citing_row_passes`, `test_an_overrule_amending_its_queued_row_passes_with_nothing_minted`, `test_a_citation_in_an_untouched_row_does_not_discharge_it` |
| and returns parse refusals before one missing-citer refusal line when none cites that exact token | kept verbatim | `test_an_unparseable_record_beside_a_cited_overrule_is_still_refused` |
| An unchanged specification, one under the archive, and a token whose id has following digits do not discharge the entry | kept verbatim | `test_a_citation_in_an_untouched_row_does_not_discharge_it`, `test_an_active_row_counts_and_a_terminal_one_does_not`, `test_a_citation_of_another_entry_does_not_match` |
| ruling_sync_lines includes these lines beside its open-item lines, so staged_ruling_sync_lines compares HEAD with the index and commit_ruling_sync_lines compares every lane commit with its first parent | kept, now "The ruling sync ..., so the staged ruling sync ... and the commit ruling sync ..." | the staged tests above; `test_a_no_verify_overrule_is_refused_at_the_merge_slot` (each lane commit against its own parent) |
| rationale (two sentences) | kept verbatim (reason) | — |

**Row rule 3.** Within SR-225: "a commit that newly overrules an entry is ... refused unless the same diff adds or changes a queued or active work specification whose new text cites docs/decisions/<run>.toml#D-NNN, while an untouched or archived specification and a token with following digits do not satisfy it", and an unparseable touched record is refused at staged and merge admission naming it; the readers and the id order are this row's design. TC-319 against LLR-303 and IF-255: the two added clauses are the row's.

**Considered and kept.** NUL, UTF-8, HEAD (git's and the encoding's own words); docs/decisions/<run>.toml#D-<digits> (the citation's shape, IF-255's data); "decisions" (English).

**Tests added.**
- `test_a_record_new_in_the_commit_owes_every_overrule_it_carries`; breakage: the blob reader raises for a path its tree does not list (absent read as unreadable) — red (the line is the unreadable refusal, not the owed citation).
- `test_the_owed_citations_come_in_entry_id_order`; breakage: the newly overruled ids sorted as text rather than by id — red (D-10 before D-9).

**Case amended.** TC-319 `method`: the new record and the id order stated (their tests assert them); "a no-verify overrule commit" (a flag's name) now "an overrule commit that bypassed the commit hook". Every cell scanned whole; no parameters cell.

### LLR-304 (SR-225; TC-320) — amended: detail; TC-320 amended: method

Tests: `test_decision_overrule` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Delegated-decisions retired-verdict migration" | kept verbatim | — |
| _retired_verdict recognizes the retired reviewed vocabulary only for migration | kept, now "The retired-verdict reading" | **new** `test_only_the_migrator_reads_the_retired_vocabulary` (an unmigrated `reviewed = true` reads as not yet seen; migrated, it is confirmed) |
| _verdict_action returns drop for a retired key beside an operator key or a recognized not-reviewed value, confirm for a recognized reviewed value, and keep otherwise | kept, now "The entry action" | `test_the_migrator_drops_a_retired_line_beside_an_existing_owner`, `test_the_migrator_rewrites_the_retired_key_keeping_each_note`, `test_the_migrator_reads_a_numeric_retired_value` |
| _string_end and _statements divide text into complete top-level statements, tracking basic, literal, multiline-basic and multiline-literal strings, comments and bracket depth, so a multiline value is one statement and text inside a string does not begin one | kept, now "The string-end and statement readers" | `test_the_migrator_never_rewrites_inside_a_multiline_note`, `test_the_migrator_rewrites_a_multiline_string_verdict_whole`, `test_the_migrator_reads_a_multiline_note_holding_a_lone_quote`, `test_the_migrator_reads_past_a_comment_holding_a_quote_or_bracket` |
| migrate_text tracks decision-table headers | kept, now "The migration tracks decision-table headers" | **new** `test_the_migrator_rewrites_only_inside_a_decision_table` (a retired line under another table is kept) |
| and _comment_start finds a trailing comment outside strings | kept, now "the comment finder" | `test_the_migrator_keeps_a_trailing_comment_on_the_line_it_rewrites` |
| _migrated_statement replaces a complete bare or quoted top-level reviewed assignment in a decision entry with operator = "confirmed" preserving its indent, spacing, trailing comment and line ending | kept, now "The statement rewrite" | `test_the_migrator_keeps_a_trailing_comment_on_the_line_it_rewrites`, `test_the_migrator_rewrites_a_quoted_retired_key` |
| when it drops an assignment, its trailing comment remains alone on the indented line | kept verbatim | **new** `test_the_migrator_keeps_a_dropped_lines_comment_at_its_indent`; `test_the_migrator_keeps_a_trailing_comment_on_the_line_it_rewrites` (unindented) |
| it never changes string contents | kept verbatim | `test_the_migrator_never_rewrites_inside_a_multiline_note` |
| _expected_parse gives the data expected when only verdict keys change, and _same compares parsed tables, arrays and scalar types recursively, treating a NaN as the same as a NaN | kept, now "The expected-parse step ... the comparison" | **new** `test_the_re_parse_comparison_holds_types_tables_arrays_and_nan`; `test_the_migrator_accepts_a_record_carrying_nan` |
| _checked re-parses the result and raises ValueError unless it is the same data | kept, now "the re-parse check ... raises a value error" | `test_the_migrator_refuses_what_it_cannot_rewrite_in_place` |
| migrate_text computes left ids from parsed data, is idempotent, and raises ValueError for either an unparseable input or a rewrite that fails re-parse equivalence | kept, now "The migration ... a value error" | `test_the_migrator_rewrites_the_retired_key_keeping_each_note` (left ids, idempotent), `test_the_migrator_refuses_what_it_cannot_rewrite_in_place`, `test_the_migrator_cli_names_what_it_leaves_and_fails_on_an_unparseable_record` |
| _migrate_one applies migrate_text to one UTF-8 record while preserving its line endings, or reports either ValueError as left untouched | kept, now "The per-record step ... reports either value error as left untouched" | `test_the_migrator_cli_keeps_a_records_line_endings`, `test_the_migrator_cli_names_what_it_leaves_and_fails_on_an_unparseable_record` |
| main visits the decisions directory in path order | kept, now "the migrator's run visits the decisions directory in path order" | **new** `test_the_migrator_cli_visits_the_records_in_path_order` |
| writes unless --check is selected, names retained unrecognized values, and returns nonzero when --check finds an owed rewrite or a record does not parse | kept, "--check" now "its check mode" | `test_the_migrator_cli_rewrites_the_records_and_check_reports_them`, `test_the_migrator_cli_names_what_it_leaves_and_fails_on_an_unparseable_record` |
| rationale (two sentences) | kept verbatim (reason) | — |

**Row rule 3.** Within SR-225: "The records under docs/decisions have their retired reviewed keys migrated to the operator vocabulary without altering string contents, preserving an unknown retired value for a person to resolve and refusing a rewrite whose result would change more than verdict keys", and a retired key reads as not yet seen; the parser, comparison and run order are this row's design. TC-320 against LLR-304: the five added sentences are the row's clauses.

**Considered and kept.** operator = "confirmed" (a decisions record's own line, IF-255's data); reviewed, operator (the record's keys); NaN, TOML, UTF-8; "decisions" (English).

**Tests added.**
- `test_only_the_migrator_reads_the_retired_vocabulary`; breakage: the review queue reads a recognized retired value as the operator's confirmation — red.
- `test_the_re_parse_comparison_holds_types_tables_arrays_and_nan`; breakage: the comparison's type check removed — red (1 and 1.0 compare the same).
- `test_the_migrator_rewrites_only_inside_a_decision_table`; breakage: a header that is not a decision table no longer ends the entry — red (the re-parse refuses the rewrite).
- `test_the_migrator_keeps_a_dropped_lines_comment_at_its_indent`; breakage: a dropped line's comment loses its indent — red.
- `test_the_migrator_cli_visits_the_records_in_path_order`; breakage: the records visited in reverse path order — red.

**Case amended.** TC-320 `method`: the five clauses above stated; "--check" (a flag's name) now "the check mode" in its three places. Every cell scanned whole; no parameters cell.

## 3. The ruled-cover and held-status rows under SR-148, SR-178 and SR-228 (`980d5d879`)

### LLR-370 (SR-148; TC-430, TC-431) — amended: detail; TC-430 amended: method; TC-431 amended: method

Tests: `test_ruled_open_item_cover` (smoke; the module is tagged TC-430 and TC-431 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "A ruled open item's action is planned, done or handed on" | kept verbatim | — |
| kitlib/spine.py holds the rule | kept, now "The shared spine vocabulary holds the rule" | (siting; every rule test below calls it through the report) |
| OPEN_ITEM_TOKEN matches OI- and a run of digits with no letter, digit or underscore on either side | kept, now "The open-item token matches ..." | `test_the_token_reads_a_whole_number` |
| and open_item_numbers reads the item numbers a text names, leading zeros ignored | kept, now "the open-item number reader reads ..." | same test (OI-036 is OI-36) |
| ruled_uncovered takes the open-item rows and a map from item number to the statuses of the work items whose text names it, and returns, in id order, each real ruled item that is not covered | kept, now "The ruled-cover rule takes ..." | **new** `test_the_findings_come_in_id_order_by_number` (a registry listing OI-10 before OI-9 is reported OI-9 first); every rule test (the uncovered ruled items, no others) |
| _open_item_states reads each real item's status trimmed and in lower case | kept, now "It reads each real item's status ..." | `test_a_status_is_read_trimmed_and_in_lower_case` |
| skipping a -000 example | kept verbatim | `test_an_example_row_is_never_judged_and_its_work_item_covers_nothing`, `test_an_example_row_hands_nothing_on` |
| and keeping the last row of a duplicated id | kept verbatim | **new** `test_a_duplicated_id_is_read_once_and_its_last_row_wins` |
| _earlier_items reads the numbers a row's cells name that are lower than the row's own, from every cell but its id and the historical wi_refs cell | kept, now "It reads the numbers a row's cells name ..." | `test_the_historical_cell_and_a_self_mention_cover_nothing`, `test_an_earlier_pending_item_covers_nothing` |
| so an item is handed on only to a later item, one with a higher number | kept verbatim | `test_an_earlier_pending_item_covers_nothing`, `test_an_earlier_covered_ruled_item_hands_nothing_on` |
| _covered_ruled first covers each ruled item that a work item with a status in COVERING_STATUSES names (draft, queued, active and deferred, and done for complete/) | kept, now "It first covers each ruled item that a work item with a covering status names (...)" | `test_a_row_in_an_open_or_complete_directory_covers_the_item` (six roots and statuses), `test_a_cancelled_partial_or_restructured_row_covers_nothing` |
| each whose follow_up cell is not blank after trimming | kept verbatim | `test_a_follow_up_cell_covers_the_item_and_a_blank_one_does_not` |
| and each that a later pending item names | kept verbatim | `test_an_item_handed_to_a_pending_item_is_covered` |
| it then covers each earlier ruled item that a covered ruled item names, until nothing changes | kept verbatim | `test_an_item_handed_through_a_covered_ruled_item_is_covered` (a chain of three), `test_a_ruled_citer_that_is_not_covered_hands_nothing_on` |
| so of two ruled items naming each other only the earlier is covered through the later | kept verbatim | `test_a_cycle_of_ruled_items_with_no_row_is_reported` |
| Any other status neither is judged nor covers | kept verbatim | `test_a_citer_outside_pending_and_ruled_covers_nothing` |
| pending.py does the read | kept, now "The pending-work read model does the read" | (siting; the tests below call it) |
| ruled_cover returns None when the repository carries no open-items registry | kept, now "the ruled-cover read answers nothing when ..." | `test_no_registry_is_vacuous` |
| and otherwise loads it through the carrier, which stops on a registry that does not parse | kept verbatim | `test_a_registry_that_does_not_parse_stops_the_report` |
| and applies the rule to work_item_naming | kept, now "applies the rule to the work-item naming map" | every rule test (the report reads the work items it builds) |
| work_item_naming reads the whole file of each WI-*.md under a status directory of docs/work and docs/archive/work through the registry reader, its status the directory's | kept, now "The work-item naming read reads ..." | `test_a_row_in_an_open_or_complete_directory_covers_the_item` (both work roots; the item named in the body, not the front matter) |
| skipping a file under any other directory and the -000 example | kept verbatim | `test_a_cancelled_partial_or_restructured_row_covers_nothing` (the handback directory), `test_an_example_row_is_never_judged_and_its_work_item_covers_nothing` |
| ruled_cover_lines renders the report: one WARN line per finding naming the item and its title, then the count, or one vacuous line with no registry | kept, now "The report's lines render the result: ..." | `test_a_finding_names_the_item_and_its_title_and_exits_zero`, `test_a_covered_registry_reports_no_finding`, `test_no_registry_is_vacuous` |
| gen_open_items.py's main, given --ruled-cover, prints those lines and returns 0 whatever they say | kept, now "The open-items generator, given its ruled-cover option, prints ..." | `test_a_finding_names_the_item_and_its_title_and_exits_zero` (a finding, exit 0) |
| it renders nothing | kept verbatim | **new** `test_the_report_renders_nothing` |
| rationale (four sentences: why a ruling needs a follow-on cover, why text not edges, what follow_up records, why warn-only) | kept verbatim | (reason); warn-only driven by the exit-0 test above; the follow_up cell by `test_the_template_and_this_registry_show_follow_up_on_their_example_row` |

**Row rule 3.** Within SR-148: the report keeps a ruled item's follow-on work derivable from the tracked registries alone (the open-items registry and the work items' text), warn-only, prose-free in the derivation (it reads tokens, not a prose surface's meaning). Nothing beyond the parent. TC-430 and TC-431 against LLR-370, IF-073 and IF-049: the added sentences (a duplicated id read once, the last winning; id order by number; the report writes no view) are LLR-370's own clauses; IF-073's notes state the same cover rule and IF-049's `[run]` grammar is untouched; neither interface says anything the new text contradicts.

**Considered and kept.** `follow_up` and `wi_refs` (open-items registry cell names, as IF-073 names them: vocabulary); "pending" and "registry" (plain words: the pending status, the registry); "the pending-work read model" (the module's role, not its stem); `WI-*.md`, `docs/work`, `docs/archive/work`, `complete/` (the work registry's file pattern and directories, the registry's layout as vocabulary); TC-431's `docs/stack.ini` (a boundary file, admitted in a case).

**Tests added.**
- `test_a_duplicated_id_is_read_once_and_its_last_row_wins` (the rule over two rows of one id, each order); breakage: the status table keeps the FIRST row of a duplicated id (`setdefault`) — red.
- `test_the_findings_come_in_id_order_by_number` (a registry listing OI-10 before OI-9); breakages: the findings sorted by the id's spelling — red; the findings in registry order — red.
- `test_the_report_renders_nothing` (no open-items view written beside the registry); breakage: the ruled-cover run falls through to the render — red.

**Case amended.** TC-430 `method`: "A duplicated id is read once, its last row winning. The findings come in id order by the item's number, whatever order the registry lists them in." (its expected already says "in id order"). TC-431 `method`: "gen_open_items --ruled-cover" now "the open-items generator's ruled-cover report" (rule 1), and "and it renders nothing, writing no open-items view" added. Both cases' other cells (expected; no parameters cell) scanned: only `follow_up`, a cell name.

### LLR-278 (SR-178, SR-228; TC-278, TC-331) — amended: detail

Tests: `test_snapshot_readers`, `test_held_status_git`, `test_integrate_admission` (all slow); `test_held_status` (smoke, unchanged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "An adjudication re-acceptance constrained at merge" | kept verbatim | — |
| acceptance_record.merge_acceptance_refusal applies the additional adjudication bounds whenever any claimed row records a scope, including a mixed lane | kept, now "The merge's acceptance rule applies ..." | `tests/test_integrate_admission.py::test_a_mixed_lane_keeps_its_adjudication_rows_scope`, `::test_a_brief_spelled_unlike_its_kind_still_bounds_the_lane` (TC-331) |
| and calls reaccept_scope_refusal for that scope-bound lane | kept, now "and applies the re-acceptance scope check to that scope-bound lane" | `tests/test_snapshot_readers.py::test_a_reacceptance_outside_the_amendment_scope_is_refused_by_name`, `::test_a_reacceptance_inside_the_amendment_scope_merges` |
| A malformed combined token is refused by name | kept verbatim | `tests/test_integrate_admission.py::test_a_combined_row_with_only_malformed_tokens_is_refused`, `::test_the_route_and_the_merge_read_one_scope_cell_alike` (TC-331) |
| an act-free delta has no scope refusal | kept verbatim | `tests/test_integrate_admission.py::test_an_act_free_lane_with_an_empty_scope_is_admitted` (TC-331) |
| reaccepted_between reads the ledger at the merge base and the head and takes the ids re-accepted by the entries whose seq the base does not hold | kept, now "The re-acceptance ledger reader reads ..." | `tests/test_held_status_git.py::test_an_act_already_on_trunk_is_not_re_read` |
| refusing by name when either side does not parse | kept verbatim | the head side: `tests/test_held_status_git.py::test_an_unparseable_act_ledger_at_the_head_is_refused_by_name`; the base side: **new** `::test_an_unparseable_act_ledger_at_the_base_is_refused_by_name` |
| Every such id outside amendment_scope - the union of the claimed amendment rows' own amendment scope, including their amendment:<id> tokens when a combined sitting claims them, empty when none is claimed - is refused by name | kept, now "outside the amendment scope" | `::test_a_reacceptance_outside_the_amendment_scope_is_refused_by_name`; the tokens: `::test_a_combined_sittings_sections_each_take_their_own_act`; empty when none claimed: `::test_a_reacceptance_inside_the_amendment_scope_merges` (the same act claimed by a first-acceptance row refused); `::test_a_retirement_outside_the_amendment_scope_is_refused` |
| before the first-acceptance judgement runs | kept verbatim | **new** `tests/test_snapshot_readers.py::test_the_reacceptance_scope_is_judged_before_the_first_acceptance` (both halves outside their scopes: the refusal names the re-accepted row, not the accepted one) |
| Every acceptance act in the lane's complete acted set - a live flip or born-accepted row, a ledger-only acceptance, or a re-acceptance - is refused when any row it accepts lacks an ACCEPT ruling in an accepted first-acceptance part | kept verbatim | a live flip: `tests/test_integrate_admission.py::test_an_in_lane_act_with_no_verdict_is_refused`, `::test_an_in_lane_act_whose_verdict_failed_is_refused`, `::test_an_in_lane_act_whose_verdict_judged_other_rows_is_refused` (TC-331); a born-accepted row: **newly tagged** `tests/test_integrate_admission.py::test_a_lane_that_mints_a_row_born_accepted_is_refused`; a ledger-only acceptance: `::test_an_unbacked_ledger_only_acceptance_is_refused_by_name`; `tests/test_snapshot_readers.py::test_a_recorded_sitting_over_other_rows_does_not_authorize_this_act`, `::test_a_single_kind_verdict_over_other_rows_does_not_authorize` |
| or any row it re-accepts lacks a CLARITY ruling, or a MEANING ruling carrying the bless mark, in an accepted amendment part among the branch's bindings | kept verbatim | `::test_a_released_plain_MEANING_reacceptance_is_refused_naming_the_row_and_the_mark`, `::test_a_released_MEANING_BLESS_reacceptance_merges`, `::test_a_released_row_tagged_two_ways_is_refused`, `::test_a_retirement_no_recorded_verdict_rules_is_refused` |
| whether or not the act names a verdict | kept verbatim | `::test_an_act_omitting_its_verdict_is_still_tied_to_a_recorded_one` |
| a named verdict must also authorize every row its act re-accepts in the same way | kept verbatim | `::test_a_named_verdict_must_judge_the_rows_it_reaccepts`, `::test_a_named_verdict_ruling_the_row_plain_MEANING_is_refused_naming_the_verdict`, `::test_a_named_verdict_blessing_the_row_merges`, `::test_a_released_tier_act_naming_an_unrecorded_verdict_is_refused`, `::test_a_first_acceptance_in_an_act_naming_an_unrecorded_verdict_is_refused` |
| and acts already on trunk are not re-read | kept verbatim | `tests/test_held_status_git.py::test_an_act_already_on_trunk_is_not_re_read` |
| An act that both accepts rows and re-accepts rows, claimed either by two single-kind rows or by one combined sitting's per-kind tokens, merges when each half lies inside its claiming row's own kind scope, whether their rows are in one registry or different ones | kept verbatim | two single-kind rows, one registry: `tests/test_snapshot_readers.py::test_a_mixed_acceptance_and_reacceptance_act_merges`, `::test_a_mixed_act_reaccepting_outside_its_amendment_scope_is_refused`; two single-kind rows, two registries: **new** `::test_two_single_kind_rows_acting_in_two_registries_merge`; one combined sitting, one registry: `::test_a_combined_sittings_sections_each_take_their_own_act`; two registries: `::test_a_combined_act_in_two_registries_merges`, `::test_a_combined_act_whose_first_acceptance_returned_everything_merges`, `::test_a_combined_act_with_a_blessed_reacceptance_merges`, `::test_a_combined_act_carrying_a_plain_MEANING_reacceptance_is_refused_whole` |
| an id under another combined kind authorizes neither half | kept verbatim | `::test_a_combined_sittings_act_outside_its_kinds_tokens_is_refused` |
| a snapshot is WIDENED only when the complete acted set holds no accepted or re-accepted row in that registry identity | kept verbatim | `::test_a_combined_act_copying_a_registry_neither_section_moved_is_widened`; a ledger-only acceptance keeps its copy: `tests/test_integrate_admission.py::test_a_backed_ledger_only_acceptance_on_an_ordinary_lane_is_admitted`, `::test_a_ledger_only_acceptance_outside_the_scope_is_refused`; `tests/test_integrate_admission.py::test_a_bounded_lane_writing_only_the_snapshot_is_refused` (TC-331) |
| a row the act ledger names being placed in the registry its id's tier names whether or not the row remains in the live registry at the head, so a retirement authorizes its own registry's copy | kept verbatim | `tests/test_snapshot_readers.py::test_the_acted_set_names_a_retired_rows_registry`, `::test_a_retirement_alone_in_its_registry_merges`, `::test_a_retirement_beside_another_act_in_its_registry_merges` |
| every carrier path of an authorized registry, including a deleted obsolete carrier copy, is authorized | kept verbatim | `::test_a_combined_act_on_a_csv_carrier_authorizes_the_copy_it_writes`, `::test_a_combined_act_on_a_markdown_needs_carrier_authorizes_its_copy`, `::test_a_combined_act_across_a_needs_carrier_conversion_merges`, `::test_a_plain_flip_across_a_needs_carrier_conversion_merges` |
| while an unauthorized registry's copy is WIDENED on every carrier path | kept verbatim | `::test_an_unauthorized_registrys_obsolete_copy_is_still_widened` |
| rationale (three sentences: the flips-only gap at merge, the act ledger as the record that makes the scope checkable, a lane claiming no amendment re-anchors none) | kept verbatim | (reason); the last sentence also by the first-acceptance half of `::test_a_reacceptance_inside_the_amendment_scope_merges` |

**Row rule 3.** Within SR-178: the merge refuses a re-acceptance that would re-anchor text its verdict never ruled, so moved text stays reported rather than silently re-blessed; nothing beyond the parent's reporting obligation (the row names how the merge keeps the record honest). Within SR-228: a re-acceptance is admitted only under a CLARITY ruling, or a MEANING ruling with the bless mark, in an accepted amendment part; the bless arm is a released-rung allowance the row does not extend to a held tier (the held rung is judged by the lane rule, TC-278's held-status tests), so it neither exceeds nor contradicts SR-228. Only code names changed; every clause is the accepted text's. TC-278 and TC-331 unchanged: TC-278's expected restates the row's clauses from "Every id re-accepted" on (both ledger sides, the order before the first-acceptance judgement, the born-accepted act and the two claim shapes across one registry or two), so each new or newly tagged test asserts a clause the case already states.

**Considered and kept.** "seq" (the act ledger's entry field, as vocabulary); "amendment:<id>" (the combined sitting's token grammar, a cell format); "WIDENED" (the refusal's word); "registry", "sitting" (plain words, also module stems); ACCEPT, CLARITY, MEANING (the verdict vocabulary).

**Tests added.**
- `tests/test_held_status_git.py::test_an_unparseable_act_ledger_at_the_base_is_refused_by_name` (a base whose ledger does not parse, a head whose ledger does); breakages: the reader judges only the head side — red (the base read as nothing, the reader fails on it); the refusal names the head for either side — red.
- `tests/test_snapshot_readers.py::test_the_reacceptance_scope_is_judged_before_the_first_acceptance` (both halves outside their scopes); breakage: the first-acceptance judgement answers before the re-acceptance scope refusal — red (the refusal names the accepted row).
- `tests/test_snapshot_readers.py::test_two_single_kind_rows_acting_in_two_registries_merge` (a first-acceptance row over a need and an amendment row over a requirement, one act; and the amendment row scoped elsewhere is refused); breakage: a single-kind row scopes nothing — red.
- **newly tagged** `tests/test_integrate_admission.py::test_a_lane_that_mints_a_row_born_accepted_is_refused` (TC-278; the module is tagged TC-132 and TC-241 whole); breakage: a row absent on the base side is never an act — red.

**Case amended.** None. TC-278's `method` still names code (`_bind_branch`, `--verdict`) and TC-331's `method` names fourteen test functions: neither case is amended here, so neither goes before the sitting; both are noted for the coordinator.

## 4. The loop, dispute, blackout and station-bookkeeping rows under SR-026, SR-040, SR-148, SR-170, SR-176, SR-234 and SR-237 (`2aedd2a00`)

### LLR-037 (SR-040; TC-040) — amended: detail; TC-040 amended: method

Tests: `test_agent_loop` (slow), `test_agent_loop_policy` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Per-phase cmd map and the reviewer dial" | kept verbatim | — |
| cmd_map parsed by parse_map (same KEY=value syntax | kept, "cmd_map parsed by parse_map" now "The per-phase command map is parsed by the shared phase-map parser" | **new** `test_agent_loop.py::test_cmd_map_entry_that_does_not_parse_fails_preflight` (a command-map entry the shared parser refuses exits preflight with its message); `test_model_map_entry_without_equals_fails_preflight` (the same parser on the model map) |
| templates may not contain , or ; | kept verbatim | **new** `test_agent_loop_policy.py::test_a_template_carrying_a_comma_or_semicolon_does_not_parse` (both separators split the entry); the preflight test above (a ';' inside a template, end to end) |
| — the dispatcher wrapper covers those) | kept verbatim | (reason: where such a template goes instead) |
| session_template(phase) falls back to AGENT_CMD | kept, now "the per-phase template falls back to the single default command template" | **newly tagged** `test_agent_loop_policy.py::test_session_template_seam` (a mapped phase's own template, the default for an unmapped one); **new** `test_agent_loop.py::test_a_mapped_phase_runs_its_own_template_and_not_the_default` (end to end: the mapped template runs, the default never fires) |
| every map entry preflighted (parse + executable) | kept verbatim | `test_cmd_map_broken_entry_fails_preflight` (executable); **new** `test_cmd_map_entry_that_does_not_parse_fails_preflight` (parse) |
| review-policy read via read_declared and printed in the banner | kept, "via read_declared" now "through the declared-value reader" | `test_review_policy_surfaced_in_banner` (the declared dial, read from its legacy one-word file, printed at run start) |

**Row rule 3.** Within SR-040: a mapped phase runs its own template and the
default does not fire; a broken map entry fails before iteration 1; the dial is
surfaced at run start and not enforced. The parse grammar and its separator
limit are this row's design, below the parent. TC-040 against LLR-037 and
SR-040: every sentence added is one of the row's clauses.

**Considered and kept.** KEY=value (the map's entry grammar, as written on the
command line); review-policy (the dial's declared name, as vocabulary); ", or ;"
(the two separator characters).

**Tests added.**
- `test_a_mapped_phase_runs_its_own_template_and_not_the_default` (subprocess, a second fake CLI on its own control directory mapped to the worker route's phase); breakage: the per-phase template seam returns the default always — red `(0, 1) == (1, 0)`.
- `test_cmd_map_entry_that_does_not_parse_fails_preflight`; breakage: the run's map parse takes the command map as empty — red (exit 0, not 2).
- `test_a_template_carrying_a_comma_or_semicolon_does_not_parse`; breakages: the parse stops folding ';' into ',' — red; the parse splits only on ", " — red.
- `test_session_template_seam` newly tagged TC-040; breakage: the seam looks the phase up lowercased — red.

**Case amended.** TC-040 `method`: it said "a REVIEW-B-mapped phase invokes
the second fake CLI and not the default", which no test drove (see the
reading). It now states the end-to-end mapped-phase run, the seam, the
separator refusal and the command-map parse preflight, beside the broken-entry,
model-map and banner tests it already named. No code name was in it.

**For the coordinator (reading).** On the plain worker route the in-process
phase is always the empty one (the legacy single-phase route; the run-phase
pointer retired), and the managed route takes each template from the model
registry, so a REVIEW-B command-map entry is preflighted but never routes a
session there. SR-040's requirement names PLAN/BUILD/REVIEW-A/REVIEW-B/... as
routed phases; the row's own clauses (parse, fallback, preflight, banner) hold
and are driven. The case now says "a mapped phase", not "REVIEW-B". Whether
SR-040's phase list is stale is outside this slice.

### LLR-060 (SR-148, SR-170; TC-060) — amended: detail; TC-060 amended: method

Tests: `test_trunk_step` (slow; tagged TC-060 whole), `test_gen_trajectory` (slow; whole), `test_traj_status` (slow), `test_check_lane` (slow), `test_bookkeeping`, `test_rule_sync`, `test_trunk_step_plan`.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "next-wi/run-phase retirement + generated status/run-state" | kept verbatim | — |
| next-wi/run-phase are gone from every surface | kept verbatim | **new** `test_trunk_step.py::test_no_retired_pointer_ships_and_the_upgrade_recipe_deletes_both` |
| the status snapshot is generated by gen_trajectory --status | kept, now "by the trajectory generator's status mode" | `test_traj_status.py::test_status_splices_derived_facts`, `::test_status_check_fresh_and_stale`, `::test_status_open_items_projection_and_ordering` |
| and re-derived by the trunk lane (trunk_step --regen) after each merge | kept, now "(the trunk step's regeneration)" | `test_trunk_step.py` (the regen), `test_trunk_step_plan.py::test_regen_runs_in_declared_dependency_order` |
| - never hand-copied, never written on a work branch | kept verbatim | `test_check_lane.py::test_freshness_step_is_skipped_with_notice_on_a_work_branch`, `::test_freshness_step_runs_when_not_on_a_work_branch`; `test_bookkeeping.py::test_an_operator_edit_while_the_regeneration_is_blocked_survives_and_refuses` |
| (The run-state generation half retired with the dispatcher at Phase 5.) | kept verbatim | (history: says what the title's second half no longer covers) |
| "Every surface" is BOTH directions of SR-148's restored deletion clause, and they discharge in different places | kept verbatim | (the clause's reading; its two halves below) |
| a FRESH scaffold never writes either file (bootstrap.py's MAPPING does not carry them) | kept, now "(the bootstrapper's shipped-file inventory does not carry them)" | **new** test above (neither pointer is an inventory destination) |
| and a MIGRATED repo deletes them under project-trajectory/RESYNC_PACK.md's upgrade recipe, which names both paths in its "delete local reliance on the retired surfaces" step | kept verbatim | **new** test above (that step names both) |
| The migrated half is the one that can silently fail, because it is the only one where the files exist to be kept | kept verbatim | (reason) |

**Row rule 3.** Within SR-148: no next-work or run-phase pointer shipped, an
upgraded repository carries neither after the migration, the status snapshot
generated and freshness-gated. Within SR-170: generated project-state
artifacts written only by the serial step, never on a work branch. Nothing
beyond either. TC-060 (it also verifies LLR-124): the added sentence is SR-148's
and this row's, and leaves LLR-124's status-block clauses as they were.

**Considered and kept.** next-wi/run-phase (the retired pointer files' names);
project-trajectory/RESYNC_PACK.md (the shipped upgrade recipe, a document);
Phase 5 (the restructure's phase name).

**Tests added.**
- `test_no_retired_pointer_ships_and_the_upgrade_recipe_deletes_both`; breakages: the inventory gains an entry writing docs/next-wi — red; the recipe's deletion step stops naming the two pointers — red.

**Case amended.** TC-060 `method`: "no retired next-item or run-phase surface
exists" now reads "... surface ships: the shipped-file inventory carries
neither pointer, and the upgrade recipe's step deleting the retired surfaces
names both" (lesson (a): the new test asserts both halves). No code name was in
it.

**For the coordinator (reading).** The title's "generated status/run-state"
names the run-state half the detail says retired; the title is kept verbatim,
as its accepted wording, since the detail says what it no longer covers.

### LLR-061 (SR-026; TC-061) — amended: detail; TC-061 amended: method

Tests: `test_agent_loop_worker` (slow; the module is tagged TC-061 whole), `test_dispatch::test_an_explicit_empty_assignment_is_refused_not_driven` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Explicit work-item/train/worktree worker assignment" | kept verbatim | — |
| Replaces internal --track assumptions with explicit --wi/--train/worktree assignment | kept, now "Replaces internal track-lane assumptions with an explicit work-item/train/worktree assignment" | `test_worker_builds_assignment_and_exits_done`, `test_wi_without_train_defaults_tag_to_the_branch`, `test_track_flag_is_gone` |
| assembles the worker prompt from AGENTS.md + WI row + SpecRef | kept verbatim | `test_the_one_row_prompt_renders_as_today` (the golden prompt: "Read AGENTS.md first", the row, its SpecRef) |
| + predecessor context + train diff + rework finding | kept verbatim | **new** `test_the_worker_prompt_carries_predecessors_the_branch_diff_and_rework` |
| (never the generated status surface) | kept verbatim | the golden prompt ("Do not resume from docs/status.md") |
| for exactly one assigned work item, its id, title and SpecRef | kept verbatim | `test_the_one_row_prompt_renders_as_today`, `test_the_worker_template_has_no_assignment_block_slot` |
| an empty, malformed, repeated or multi-item assignment refuses by name before any worker session starts | kept verbatim | `test_the_worker_refuses_any_assignment_but_one_id`, `test_a_list_assignment_exits_preflight_before_a_provider_launches`, `test_dispatch.py::test_an_explicit_empty_assignment_is_refused_not_driven` |
| collision-safe per-assignment logs/review evidence naming the exact reviewed commit | kept verbatim | `test_two_concurrent_workers_write_non_colliding_evidence`, `test_worker_review_evidence_names_exact_reviewed_commit` |
| the --track lane machinery is retired outright | kept, now "the track-lane machinery" | `test_track_flag_is_gone` |
| The assignment is the branch integrate.py's claim cut | kept, now "the branch the integrator's claim cut" | the golden prompt (the branch and its claim directory); `test_worker_on_detached_head_fails_closed`, `test_worker_unknown_or_done_wi_fails_closed` |
| and the session tag defaults to the branch name | kept verbatim | `test_wi_without_train_defaults_tag_to_the_branch` |
| the prompt never includes docs/status.md | kept verbatim | the golden prompt |
| a worker branch never edits root status, another branch's claims, the root log or generated artifacts | kept verbatim | the golden prompt (the brief's "NEVER edit root coordination truth" rule, byte for byte); see the reading |
| the result channel is committed trailer evidence (WI: / Blocked-WI: + BlockRef:) | kept verbatim | `test_worker_builds_assignment_and_exits_done`, `test_worker_blocked_trailer_exits_blocked`, `test_worker_resume_with_complete_evidence_spends_no_session`, the end-state tests |

**Row rule 3.** Within SR-026: a worker resumes from its explicit claimed
assignment plus committed trailer evidence, never the generated status surface.
Nothing beyond it. TC-061 against LLR-061 and SR-026: the added prompt clauses
are the row's.

**Considered and kept.** AGENTS.md, docs/status.md (boundary files);
SpecRef, BlockRef, "WI: / Blocked-WI: + BlockRef:" (registry cell and trailer
vocabulary); in TC-061, the backticked trailers (`WI:`, `Blocked-WI:`,
`BlockRef:`) as written in the accepted case, and reviews/<tag>/ (a path).

**Tests added.**
- `test_the_worker_prompt_carries_predecessors_the_branch_diff_and_rework` (a real repo with one commit past the integration base, a predecessor row and a rework text); breakages: the predecessor block dropped — red; the branch-diff block dropped — red; the rework block dropped — red.

**Case amended.** TC-061 `method`: the branch diff and the rework finding
stated (lesson (a)); every command-line flag in it ("--wi/--train", "--wi
alone", "--train tag", "--wi list", "--train without --wi", "--track") now in
words (a work-item and a train assignment, the retired track flag), since an
amended case goes before the sitting whole.

**For the coordinator (reading).** "a worker branch never edits root status,
another branch's claims, the root log or generated artifacts" is carried by the
worker brief's rule, which the golden test pins; no check on the branch itself
refuses such an edit in this row's mechanism (the trunk lane's regeneration and
the merge slot's refusals are other rows'). The clause reads as the
assignment's discipline, as accepted; kept.

### LLR-152 (SR-148; TC-146) — amended: detail; TC-146 amended: method

Tests: `test_schedule` (smoke; tagged TC-146 whole), `test_integrate_station` (slow; tagged TC-146 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The adjudication kind: rank-1 slot + no-checks arm + the checks-stage key" | kept verbatim | — |
| The `adjudication` kind (docs/concurrency-v2.md §A5.2) joins the declared SafetyClass vocabulary: exclusive on the concurrency axis, rank 1 on the order axis - the slot §A1 reserved, filled without renumbering the ruled table | kept (backticks dropped) | `test_schedule.py::test_rank_1_is_the_adjudication_kind` (rank 1, exclusive, in the vocabulary, the ranks otherwise unchanged) |
| The kind's lane runs NO product checks (integrate._lane_checks_directives + _refresh_checks: the refresh still merges trunk in, runs the trunk step and commits a verified passed-checks record, `checks=none`, whose summary says honestly that no checks ran) | kept, the two functions now "the integrator's lane-checks directive read and its refresh checks"; backticks dropped | `test_integrate_station.py::test_an_adjudication_lane_runs_no_checks`, `::test_the_adjudication_refresh_names_no_checks` |
| because its outputs are Status cells and the work registry, nothing a product checks can speak to | kept verbatim | (reason) |
| a lane whose one claimed row is any other kind | kept verbatim | `::test_a_lane_whose_one_row_is_ordinary_runs_the_checks` |
| or unreadable frontmatter, runs the checks | kept verbatim | **new** `::test_an_unreadable_claimed_frontmatter_runs_the_checks` |
| The optional `checks_stage = DevStg-Reqs|DevStg-Tests|DevStg-Impl` frontmatter key rides the same directive read: it pins the stage this row's landing checks run at | kept, now "The optional checks-stage frontmatter key (DevStg-Reqs, DevStg-Tests or DevStg-Impl)" | `::test_the_checks_stage_key_reaches_check_py`, `::test_without_a_checks_stage_key_the_refresh_passes_no_stage` |
| it never affects scheduling (load_wis deliberately does not parse it) | kept, now "(the scheduler's row load deliberately does not parse it)" | **new** `test_schedule.py::test_a_checks_stage_key_never_reaches_the_scheduler` |
| - the refresh passes that one row's declared value to check.py --stage | kept, now "to the gate harness as its stage" | `::test_the_checks_stage_key_reaches_check_py` |
| and refuses a malformed one loudly | kept verbatim | `::test_a_malformed_checks_stage_refuses_the_refresh` |
| rationale "Narrowing the amendment detector ... (docs/concurrency-v2.md §A5.2)." | kept verbatim | (reason) |

**Row rule 3.** Within SR-148: a ready adjudication row admits ahead of every
other class as a stable partition, the ruled rank table unchanged. The no-checks
arm and the stage key are this row's design. TC-146 against LLR-152 and SR-148:
the two added clauses are the row's.

**Considered and kept.** SafetyClass, Status (registry cells); DevStg-Reqs,
DevStg-Tests, DevStg-Impl (the stage labels); checks=none (the record's field
as written); docs/concurrency-v2.md §A5.2 and §A1 (the design document and its
sections); "registry" (an English word that is also a module stem).

**Tests added.**
- `test_an_unreadable_claimed_frontmatter_runs_the_checks` (an adjudication station first reads as no-checks, then its trunk claim's frontmatter is broken and committed); breakage: the unreadable branch answers "skip" — red.
- `test_a_checks_stage_key_never_reaches_the_scheduler` (two queued specs, one declaring the key, loaded through the scheduler's real read); breakage: the scheduler's row load carries the key — red.

**Case amended.** TC-146 `method`: the unreadable-frontmatter arm and the
scheduler's indifference stated (lesson (a)); "checks_stage" now "checks-stage
key" and the backticks around checks=none dropped, since the case goes before
the sitting whole.

### LLR-177 (SR-176; TC-172) — amended: detail; TC-172 amended: method

Tests: `test_agent_loop_support` (slow), `test_session_service` (smoke; unchanged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Transcript redaction: matched values never land in tracked history" | kept verbatim | — |
| write_session_log passes every transcript ... through redact_secrets before the tracked per-session log (docs/iteration/NNN-<stamp>.log) is written | kept, now "The session-log writer passes every transcript ... through the credential redaction" | `test_session_log_redacts_credential_shapes` |
| and every header value (a verbatim raw-usage line can carry a runner's result text) | kept verbatim | `test_session_log_redacts_credential_shapes_in_header_values`; `test_session_service.py::test_a_credential_in_a_raw_usage_line_is_redacted_in_the_log_header` |
| each declared credential shape in _SECRET_RES (API keys ... Bearer tokens ...) is substituted with [REDACTED] | kept, "in _SECRET_RES" now "in the redaction set" | `test_session_log_redacts_credential_shapes` (an API key, a Bearer token, an AWS key id) |
| (... GitHub tokens and PATs ... Slack tokens) | kept verbatim | **new** `test_session_log_redacts_github_and_slack_shapes_counting_both_paths` |
| the header reports the findings of both paths as class plus count ("# redacted: N credential-shaped token(s)") | kept verbatim | the two tests above; the new test plants in both paths and the count line sums them (2 + 1) |
| the matched value has no path into the committed file | kept verbatim | the planted-value assertions of all four tests |
| Deliberately imperfect by its own docstring: an unknown token shape passes through | kept, "by its own docstring" now "by its own statement" | **new** `test_session_log_passes_an_unknown_token_shape_through` |
| and the raw unredacted stream stays in gitignored out/run-logs/ for debugging - the untracked half SR-176's acceptance names | kept verbatim | **new** `test_the_raw_stream_keeps_its_text_only_in_the_ignored_run_logs` (the raw stream keeps the value, the log does not; the loop's raw directory is out/run-logs; the shipped ignore file excludes it) |
| THE GAP, stated as LLR-172 states its own: the set covers the always-on secrets classes only; the PII/identity classes check_privacy adds under the privacy gate are not in _SECRET_RES | kept, now "the privacy check adds", "not in the redaction set" | **new** `test_the_redaction_set_is_the_shared_tables_redact_side_and_no_more` (the set is exactly the shared credential-class table's redact side; the gate's identity class is not in it) |
| so the planted-value observable holds today for credential shapes and not yet for the gate's added classes - extending the set on this same seam is the row's build debt | kept verbatim | (the gap's consequence; held by the same test) |

**Row rule 3.** Within SR-176: a planted value appears 0 times in tracked
history, the durable trace names class and count, the raw stream stays
untracked, and the PII classes are the parent's own stated gap. Nothing beyond
it. TC-172 against LLR-177 and SR-176: each added sentence is a row clause; the
PII sentence still says their redaction is not tested.

**Considered and kept.** docs/iteration/NNN-<stamp>.log and out/run-logs/
(tracked and untracked paths, not source files); "# redacted: N
credential-shaped token(s)" (the header line's format); GitHub, PATs (the
credential classes' names).

**Tests added.**
- `test_session_log_redacts_github_and_slack_shapes_counting_both_paths` (planted values built from split literals so no whole shape sits in the test file); breakages: the GitHub, fine-grained GitHub and Slack redact patterns each made not to match — red each; the count line takes the larger path's count instead of the sum — red.
- `test_session_log_passes_an_unknown_token_shape_through`; breakage: the redactor gains a catch-all for that shape — red.
- `test_the_raw_stream_keeps_its_text_only_in_the_ignored_run_logs`; breakages: the raw stream redacted too — red; the loop's raw directory moved off out/run-logs — red; the shipped ignore file's out/run-logs/ line changed — red.
- `test_the_redaction_set_is_the_shared_tables_redact_side_and_no_more`; breakage: the redaction set gains the privacy gate's email pattern — red.

**Case amended.** TC-172 `method`: the GitHub, fine-grained GitHub and Slack
shapes, the summed count, the unknown-shape pass-through, the raw stream in
the ignored run-logs directory and the set's membership stated (lesson (a)).
The PII sentence is kept, reworded to say their REDACTION is not tested (the
new membership test reads the set, not a PII redaction). No code name was in
it.

**For the coordinator (reading).** The row's list of shapes omits the private
key header, which the set also redacts since WI-520; the list is not false
(every shape it names is redacted), only incomplete, so it is kept verbatim.

### LLR-315 (SR-234; TC-334) — amended: detail; TC-334 amended: method

Tests: `test_dispute` (slow), `test_coordinator_adjudicate`, `test_prompts` (unchanged).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Dispute brief assembly carries bounded findings to the adjudicator" | kept verbatim | — |
| dispute_values accepts exactly one findings-file reference from an adjudication row | kept, now "The dispute assembler accepts ..." | `test_a_malformed_findings_file_refuses_the_brief` (the empty and the two-file cells) |
| reads it through kitlib.dispute | kept, now "through the shared dispute grammar" | the same test (each malformed-file refusal is the grammar's: TOML, duplicate, unknown key, held_by, empty position, no finding, bad id, the four-key rule) |
| and refuses an unreadable or malformed file | kept verbatim | the same test (the missing file; the malformed bodies) |
| It accepts only a hexadecimal base..head range | kept verbatim | the same test (a range not shaped base..head); **new** `test_a_range_git_resolves_but_not_hexadecimal_refuses_the_brief` |
| that git resolves | kept verbatim | `test_a_malformed_findings_file_refuses_the_brief` ("git cannot resolve") |
| derives that range's commit and name-status facts | kept verbatim | `test_the_dispute_brief_carries_each_finding_its_position_range_and_scope_link` (the lane commit's subject and its file) |
| and fills the dispute template's range, commits, request, findings, and process-document values | kept verbatim | the same test (range, facts, request line, findings verbatim, the review threat model by link) |
| The request value carries, after the requested ids, the findings-file line naming the one reference the assembler read | kept verbatim | `test_the_dispute_brief_names_the_findings_file_it_was_composed_over` |
| _render_finding preserves each finding and held position between labelled delimiters | kept, now "The finding renderer preserves ..." | the carries test (verbatim); **new** `test_each_finding_and_its_position_sit_between_labelled_delimiters` |
| BRIEF_PROMPTS routes the dispute class to its shipped template | kept, now "The brief-to-template table routes ..." | `test_the_dispute_class_is_routed_and_its_template_ships` |
| so the existing strict fill refuses a partial brief | kept verbatim | **new** `test_a_dispute_brief_filled_in_part_is_refused` |
| rationale (two sentences: the reviewer's wording and the contested position as subjects; refusing an incomplete assembly) | kept verbatim | (reason) |

**Row rule 3.** Within SR-234: the composed adjudication carries each finding
and held position verbatim, the range facts and the scope link, and malformed
input refuses composition without a partial sitting. The hexadecimal range and
the delimiters are this row's design. TC-334 (it also verifies LLR-314, IF-290
and IF-322): the added sentences concern composition only, and contradict none
of the verdict-grammar or interface clauses.

**Considered and kept.** base..head (the range's written shape); held_by (a
findings-file key, as vocabulary, already in the accepted case text);
"dispute" (an English word that is also the grammar module's stem).

**Tests added.**
- `test_each_finding_and_its_position_sit_between_labelled_delimiters`; breakages: the reviewer's-text label dropped — red; the position's label stops naming who holds it — red.
- `test_a_range_git_resolves_but_not_hexadecimal_refuses_the_brief` (trunk~1..trunk, which git resolves); breakage: the range check admits any ref — red.
- `test_a_dispute_brief_filled_in_part_is_refused` (the assembler's findings value withheld); breakage: the fill stops being strict (a hole fills empty) — red.

**Case amended.** TC-334 `method`: the labelled delimiters, the non-hexadecimal
range and the partial-fill refusal stated (lesson (a)). No code name was in it;
held_by kept as above.

### LLR-317 (SR-237; TC-336) — amended: detail; TC-336 amended: method, expected

Tests: `test_blackout_window` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The shared session-service boundary admits only active-lane wrap-up adjudication during blackout" | kept verbatim | — |
| act reads the blackout decision before building, accounting, recording or launching a call | kept, "act" now "The session service's launch" | **new** `test_a_refused_call_builds_and_accounts_nothing` (building, accounting); `test_a_refused_call_records_nothing` (recording, launching) |
| During a window it admits only an ADJUDICATE call carrying a work item | kept verbatim | `test_a_non_adjudication_launch_is_refused_inside_the_window`, `test_an_adjudication_without_an_active_claim_is_refused` (no work item named), `test_a_wrap_up_adjudication_of_an_active_claim_launches`, `test_a_review_next_or_rework_launch_is_refused_for_an_active_claim` |
| whose primary-checkout registry claim is active | kept verbatim | **new** `test_the_wrap_up_exception_reads_the_primary_checkouts_claim`; `test_an_adjudication_without_an_active_claim_is_refused` |
| every other call raises BlackoutRefused | kept, now "is refused as blackout-refused" | the refusal tests above |
| and releases any retained lease | kept verbatim | `test_a_refused_retained_call_releases_its_lease` |
| through_blackout waits for a refusal's end and retries the caller's attempt | kept, now "The loop's blackout wrapper waits ..." | `test_the_loop_waits_out_a_refused_launch_and_resumes_after_it` |
| rationale "The one launch boundary keeps callers from bypassing the pause while retaining the wrap-up exception." | kept verbatim | (reason) |

**Row rule 3.** Within SR-237: a new ordinary call is refused in the interval,
an adjudication for an active claimed work item may run, and the loop waits and
retries; the primary-checkout read and the order of the check are this row's
design. TC-336 against LLR-317 and SR-237: the added sentences are the row's
clauses.

**Considered and kept.** ADJUDICATE (the call's role, a bare capitalised
word); "blackout-refused" (the refusal, in words); "registry" (the work
registry, an English word that is also a module stem).

**Tests added.**
- `test_the_wrap_up_exception_reads_the_primary_checkouts_claim` (the primary checkout's out directory redirected to a second tree: a claim only the lane's own checkout shows is refused, then the same call launches once the primary shows it); breakage: the claim read from the lane's own checkout — red (DID NOT RAISE).
- `test_a_refused_call_builds_and_accounts_nothing`; breakages: the command built before the window is read — red; the call accounted before the window is read — red.
- Also run: the accounting breakage against `test_a_refused_call_records_nothing` — red (an accounted call is recorded).

**Case amended.** TC-336 `method` and `expected`: the primary-checkout read and
"builds no command, accounts and records nothing" stated (lesson (a)); the
refusal's class name scrubbed to "the blackout refusal" in both cells.

### LLR-318 (SR-237; TC-337) — amended: detail

Tests: `test_blackout_window` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The unattended loop waits and retries at the blackout boundary" | kept verbatim | — |
| wait_out_blackout obtains its current interval from blackout_at | kept, now "The loop's pre-session wait obtains its current interval from the one window function" | `test_the_loops_pre_session_wait_asks_the_window_function` (the declared window and its end, read at the controlled clock) |
| waits exactly to the exclusive end when inside one | kept verbatim | the same test (5 h exactly from 14:00 to 19:00; red when the wait overshoots by a minute) |
| and otherwise returns | kept verbatim | **new** `test_the_loops_pre_session_wait_returns_at_once_outside_the_window` (after the window, and at its exclusive end) |
| Every loop launch, interactive call and recovery probe routes a blackout refusal through through_blackout | kept, now "through the loop's blackout wrapper" | `test_each_loop_route_waits_out_a_refused_launch_and_retries` |
| so a pre-window lane remains claimed and retries only after the window | kept verbatim | the same test (each route launches once, at the window's end); `test_the_loop_waits_out_a_refused_launch_and_resumes_after_it` (nothing releases the claim: the same attempt is retried) |
| rationale "The loop needs an explicit wait policy because a launch refusal alone would turn a temporary pause into a failed unattended run." | kept verbatim | (reason) |

**Row rule 3.** Within SR-237: the loop waits and retries after the interval,
the end exclusive. Nothing beyond the parent.

**Considered and kept.** None.

**Tests added.**
- `test_the_loops_pre_session_wait_returns_at_once_outside_the_window`; breakage: the wait's guard `<= 0` made `< 0` — red (a zero-length wait is called).
- Existing `test_the_loops_pre_session_wait_asks_the_window_function`, newly proved for "exactly": breakage: the wait passed sixty seconds past the end — red.

**Case amended.** None. TC-337's expected already states "The loop waits only
while inside the interval", which the new test asserts. **For the
coordinator:** TC-337's `method` (not amended, so not before the sitting) still
names three loop functions ("launch_session, run_interactive, and
probe_route"); it would be scrubbed to "a worker launch, the interactive
sitting and a recovery probe" if the case is ever amended.

### LLR-319 (SR-237; TC-338) — amended: detail; TC-338 amended: expected

Tests: `test_blackout_window` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The dispatcher retains an earlier claim while blackout blocks new work" | kept verbatim | — |
| claim_work refuses a new assignment while blackout_at reports an active window | kept, now "The dispatcher's claim refuses a new assignment while the one window function reports an active window" | `test_the_dispatchers_claim_is_refused_inside_the_window` (the dispatcher's route, the context guard never consulted) |
| naming its end | kept verbatim | the same test, **strengthened**: the refusal names "open until 2026-07-13 19:00 UTC" |
| run retains an assignment claimed before the interval | kept, now "The dispatcher's run retains ..." | `test_the_dispatcher_holds_its_claim_and_waits_out_an_idle_window` (lanes live: held, said once, nothing waited) |
| waits through an idle blackout without spinning or ending it | kept verbatim | the same test (idle: one wait of exactly 5 h, and the hold returns True) |
| and resumes the normal poll after the interval | kept verbatim | **new** `test_the_dispatcher_polls_normally_again_after_the_window` |
| rationale "A dispatcher pause must preserve already assigned work while preventing an assignment that can only sit idle." | kept verbatim | (reason) |

**Row rule 3.** Within SR-237: a new claim is refused during the interval, a
claimed lane is preserved, work resumes after it. Nothing beyond the parent.
TC-338's added sentence is the row's last clause and its end-naming clause.

**Considered and kept.** None.

**Tests added.**
- `test_the_dispatcher_polls_normally_again_after_the_window` (after the window the hold answers False, waits nothing and clears its said-once note); breakage: the hold answers True after the window — red.
- `test_the_dispatchers_claim_is_refused_inside_the_window` strengthened by one assertion (the end named); breakage: the window refusal names "later" for the end — red.

**Case amended.** TC-338 `expected`: "naming the window's end" and "after the
window the dispatcher polls normally again" stated (lesson (a)). No code name
was in it.

**For the coordinator (reading).** The accepted text named a function
`claim_work` that the code does not define: the dispatcher's claim is the
integrator's claim taken under the dispatch lock, whose blackout fence is the
coordinator guard's window refusal. The behaviour the clause states is what
that claim does (driven above); the rewrite names the behaviour, not a
function, so nothing stale remains.

## 5. The session-throttle, brief-egress, merge-station and rollup rows under SR-170 to SR-175, SR-177 and SR-209 (`5bae78b0e`)

### LLR-154 (SR-174; TC-148) — amended: detail; TC-148 amended: method

Tests: `test_integrate_station` (slow; its docstring tags TC-148 whole), `test_dispatch` (slow; tagged whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The merge slot's post-merge intake arm" | kept verbatim | — |
| integrate_one's post-merge arm is the intake's one honest hook point: the merge has landed, the slot is still held, trunk is serial | kept, "integrate_one's" now "The merge slot's" | `test_the_merge_slot_mints_the_adjudication_row_at_intake` (the mint is its own commit right after the merge, in the slot) |
| intake.intake_after_merge(root, pre-merge head, head, outcomes, branch) mints there as one trunk commit | kept, now "the intake's post-merge entry, handed the root, the pre-merge head, the merged head, the lane's outcomes and its branch, mints there as one trunk commit" | the same test; **new** `test_a_refused_post_merge_mint_stops_the_slot_and_the_merge_stands` (the range it is handed, read back off the refusal's sweep line) |
| through bookkeeping.commit (IF-186), which commits exactly what the mint changed inside its planned scope | kept, "bookkeeping.commit" now "the bookkeeping commit" | **new** `test_the_post_merge_mint_commits_its_scope_and_the_regeneration_only` |
| (docs/work/ whole, the id watermark, the open-items registry when a draft owes an open item, and a consolidation's archive moves) | kept verbatim | **new** `test_the_post_merge_mint_plans_its_commit_scope_before_any_write` (each entry, each only when owed; an archive refusal refuses the plan) |
| plus the regeneration's writes, and never a path outside it | kept verbatim | **new** `test_the_post_merge_mint_commits_its_scope_and_the_regeneration_only` (the commit holds the spec, the watermark and the regenerated artifacts; the operator's uncommitted edit and untracked file stay out) |
| and a mint refusal stops the run loudly while the merge stands | kept verbatim | **new** `test_a_refused_post_merge_mint_stops_the_slot_and_the_merge_stands` (a real refusal of the intake's amendment arm: the slot returns it, the merge commit stays on trunk, nothing minted); the dispatcher's arm: `test_the_census_mint_refusal_stops_the_run_loudly` |
| (recovery: fix trunk-side, then python intake.py sweep) | kept, "python intake.py sweep" now "the intake's sweep over the range" | the same new test (the refusal names the sweep over the pre-merge head to the merge) |
| The refresh's check directives (_lane_checks_directives, read off the same trunk claim the slot reads) | kept, the function name dropped | `test_a_lane_whose_one_row_is_ordinary_runs_the_checks` (the lane's own claimed row decides, not any row in the registry) |
| carry the adjudication no-checks arm | kept verbatim | `test_an_adjudication_lane_runs_no_checks`, `test_a_product_touching_adjudication_lane_fails_toward_the_checks` |
| and the checks-stage pin to _run_landing_checks's --stage | kept, now "to the stage the landing checks run at" | `test_the_checks_stage_key_reaches_check_py`, `test_without_a_checks_stage_key_the_refresh_passes_no_stage`, `test_a_malformed_checks_stage_refuses_the_refresh` |
| rationale (minting elsewhere re-opens the two-lanes-one-id collision; the slot is the only place trunk moves under a held lock) | unchanged | (reason) |

**Row rule 3.** Within SR-174: work items minted on the integration branch alone, serially, so no two actors get one identity; the commit's scope, the refusal and the checks directives are this row's design below that. TC-148 against LLR-154: every added sentence is one of its clauses; nothing beyond it.

**Considered and kept.** docs/work/, "id watermark", "open-items registry" (registry and record names); IF-186; "bookkeeping commit" (the kit's name for that commit kind, also on its subjects; the scan reads "bookkeeping" as a module stem); "checks-stage pin" (the claimed row's key, in words); in TC-148 "handback" (the close kind, English) and the unedited expected's "AcceptanceCriteria".

**Tests added** (all in `test_integrate_station`, beside the adjudication-row intake test; a helper `_amended_spine_lane` repeats that test's fixture so the existing test is untouched).
- `test_a_refused_post_merge_mint_stops_the_slot_and_the_merge_stands` — the amendment arm's verdict-record read planted to fail (one stub of the read, the arm itself real). Breakages: the slot dropping the mint's refusal (`return mint_refusal` to `pass`) — red; the intake handed the merged head as its pre-merge head — red (the sweep line names the wrong range).
- `test_the_post_merge_mint_plans_its_commit_scope_before_any_write` — the archive planner stubbed and its argument checked. Breakages: the watermark dropped from the plan — red; the open-items arm never taken (`if False:`) — red; the archive moves planned from no absorbed ids — red.
- `test_the_post_merge_mint_commits_its_scope_and_the_regeneration_only`. Breakages: the commit dropping one changed path (`_changed(...)[1:]`) — red; the regeneration's writes left out of the scope — red. No one-line breakage reaches a path outside the scope: the mint writes in a scratch worktree cut from trunk, so the checkout's edits never reach it; the test pins that they stay the operator's.

**Case amended.** TC-148 `method`: the commit's scope and the regeneration's writes, the planned scope, the slot's refusal with the merge standing and its sweep, and the refresh's checks-stage pin and no-checks arm stated (the last two were in its whole-tagged module but not in its text: lesson (a)). No code name was in it; none added.

### LLR-174 (SR-171; TC-168) — amended: detail; TC-168 amended: method

Tests: `test_agent_loop` (slow), `test_agent_loop_policy` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Rate-limit recognition + bounded, surfaced wait" | kept verbatim | — |
| A rate limit is recognized only on an error signal (the JSON result's is_error, | kept, "is_error" now "error flag" | `test_error_session_reads_error_not_no_commit`; **new** `test_a_plain_text_throttle_is_read_only_on_a_nonzero_exit` (a JSON result is judged by its error flag, never the exit code) |
| or a nonzero exit for a plain-text template) whose message carries a reset wording | kept verbatim | **new** `test_a_plain_text_throttle_is_read_only_on_a_nonzero_exit` (nonzero exit with reset wording reads the hint; a clean exit with the same words, and a nonzero exit with no reset wording, read none) |
| - a healthy transcript merely mentioning limits never reads as a throttle - | kept verbatim | `test_healthy_transcript_mentioning_limits_is_not_a_throttle` |
| and it wins the outcome ladder as WAITING, bypassing the stall guard | kept verbatim | `test_limit_hit_backs_off_without_counting_stall` (stall limit 1: WAITING, exit 5, never STALL) |
| With --wait-on-limit set, a parsed reset within that ceiling is slept and the session retried, the sleep printed with its reset time | kept, "--wait-on-limit set" now "the wait-on-limit ceiling set" | `test_parsed_reset_within_ceiling_sleeps_and_retries`; **newly tagged** `test_a_reset_landing_EXACTLY_on_the_ceiling_is_slept_not_abandoned` (the boundary value on the ceiling) |
| an unparseable wording sleeps min(--limit-retry-fallback, ceiling), printed, and retries | kept, "min(--limit-retry-fallback, ceiling)" now "the smaller of the limit-retry fallback and the ceiling" | `test_unparseable_reset_falls_back_and_retries`, `test_fallback_nap_is_capped_at_the_wait_ceiling` |
| Past the ceiling, or without the flag, the run stops at EXIT_WAITING (5) with a banner naming the resume time | kept, "without the flag" now "without the ceiling set", "EXIT_WAITING (5)" now "the waiting exit (5)" | past the ceiling: **newly tagged** `test_a_reset_ONE_SECOND_past_the_ceiling_abandons_the_run`; without the ceiling, the banner: `test_limit_hit_backs_off_without_counting_stall` ("3:45pm" in the banner) |
| Both dials are declared flags with declared defaults (0 / 3600), never in-line literals | kept verbatim | **new** `test_the_two_wait_dials_are_declared_flags_defaulting_to_0_and_3600`; `test_limit_retry_fallback_defaults_to_3600` (the 3600 served) |
| The outcome ladder itself (WAITING ahead of every other code) is LLR-028's home; this row owns the recognition gate, the two clocks and the wait/stop fork | kept verbatim | (scope statement: the ladder is LLR-028's, under its own case) |
| rationale (the wait/stop fork keys on the one ceiling consented to; fallback capped at the same ceiling; every arm prints what it waits for) | unchanged | (reason; the cap and the prints ride with the clauses above) |

**Row rule 3.** Within SR-171: a declared transient limit retried under a declared bounded wait, the wait visible, a limit past the ceiling or with no consent ending the run with its own outcome (5), the dials declared. Nothing beyond the parent; "a limit that is not declared transient ends the run" is the no-ceiling arm. TC-168 against LLR-174: each sentence added is one of its clauses (the plain-text gate, the boundary pair, the two defaults).

**Considered and kept.** WAITING, STALL (outcome words the run prints); "JSON result", "plain-text template" (the agent command's output kinds); "wait-on-limit ceiling", "limit-retry fallback" (the dials in words); in TC-168: "fake-agent CLI", "sleep-recording driver" (test instruments in words), "AcceptanceCriteria" in the unedited expected (the registry cell's name).

**Tests added.**
- `test_a_plain_text_throttle_is_read_only_on_a_nonzero_exit` (agent_loop_policy); breakage: the plain-text arm's `elif exit_code != 0:` to `elif True:` — red (a clean exit read as throttled).
- `test_the_two_wait_dials_are_declared_flags_defaulting_to_0_and_3600` (agent_loop_policy); breakages: the ceiling's default 0 to 600 — red; the fallback's default 3600 to 1800 — red.
- Newly tagged TC-168: `test_a_reset_landing_EXACTLY_on_the_ceiling_is_slept_not_abandoned` (breakage: `wait <= ceiling` to `<` — red) and `test_a_reset_ONE_SECOND_past_the_ceiling_abandons_the_run` (breakage: `<= ceiling` to `<= ceiling + 1` — red). Both sat untagged in the module, which the module docstring tags only to TC-026 to TC-030.

**Case amended.** TC-168 `method`: the flags and code names scrubbed (`--wait-on-limit`, `--limit-retry-fallback`, `--stall-limit`, `time.sleep`, `min()`), and the boundary pair, the two declared defaults and the plain-text/error-flag gate stated (lesson (a): its newly tagged and new tests assert them).

### LLR-175 (SR-172; TC-169) — amended: detail; TC-169 amended: method

Tests: `test_agent_loop` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Consecutive no-progress stall guard" | kept verbatim | — |
| Declared progress is a moved git HEAD: note_session resets the stall counter on a commit and increments it otherwise | kept, "note_session" now "the per-session fold" | `test_commit_resets_the_stall_counter`, `test_stall_guard_aborts_after_no_commit_sessions` |
| so the window is consecutive and interleaved progress is never ended by the limit | kept verbatim | `test_commit_resets_the_stall_counter`; `test_budget_ceiling` (a run committing every session reaches its budget) |
| a throttled (WAITING) session bypasses the counter entirely | kept verbatim | `test_limit_hit_backs_off_without_counting_stall` (the stopping throttle); **new** `test_a_napped_throttle_never_counts_and_the_stall_banner_points_at_the_log` (the napped throttle: stall limit 2 stops on the third session, not the second) |
| and a timed-out one counts (it produced no commit) | kept verbatim | `test_session_timeout_cannot_wedge_the_loop` |
| At --stall-limit consecutive no-commit sessions (a declared flag, default 3) the loop stops with EXIT_STALL (4) | kept, "--stall-limit" now "the stall limit of", "EXIT_STALL (4)" now "the stall exit (4)" | `test_stall_guard_aborts_after_no_commit_sessions`, `test_stall_limit_defaults_to_three_no_commit_sessions` (the boundary: 2 does not stop, 3 does) |
| its own exit code, distinct from success and from the error/config exits | kept verbatim | the exit-4 pins above (`returncode == 4`, where success is 0 and a preflight/config refusal 2) |
| under a STALL banner pointing at the latest iteration log | kept verbatim | **new** `test_a_napped_throttle_never_counts_and_the_stall_banner_points_at_the_log` (the banner names the count and "See the latest … log") |
| Which banner (the all-ERROR agent-unavailable wording vs the generic work stall) is stall_verdict's fork and LLR-028's home under SR-028; this row owns the counter, the declared limit and the distinct exit | kept, "stall_verdict's fork" now "the stall verdict's fork" | (scope statement); the two banners are driven anyway: `test_all_error_stall_names_an_agent_error`, `test_mixed_no_commit_and_error_stall_stays_generic` |
| rationale (the counter reads committed evidence, not prose; reset-on-commit keeps it a stall detector) | unchanged | (reason) |

**Row rule 3.** Within SR-172: a session with no declared progress inside the declared limit ends with its own outcome (4), distinct from success and an ordinary failure, the limit declared; progress is never ended. TC-169 against LLR-175: the added napped-throttle and banner sentences are the row's own clauses.

**Considered and kept.** "git HEAD" (the progress evidence); WAITING, STALL, ERROR; "error/config" (English; the scan reads "config" as a module stem); in TC-169 "fake-agent CLI" and the unedited expected's "AcceptanceCriteria".

**Tests added.**
- `test_a_napped_throttle_never_counts_and_the_stall_banner_points_at_the_log` (agent_loop, through the sleep-recording driver); breakages: the nap arm also folds the session into the stall counter (`print(limit.message); st.note_session(False, False)`) — red, stops at 2 sessions; the STALL banner's "See the latest {} " dropped — red.

**Case amended.** TC-169 `method`: `--stall-limit` and `EXIT_STALL` scrubbed; the napped throttle never counting and the banner pointing at the latest iteration log stated.

### LLR-176 (SR-175; TC-171) — amended: detail; TC-171 amended: method

Tests: `test_plan_briefs` (smoke), `test_brief_egress_conventions` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The push-channel inclusion conventions, pinned as they exist" | kept verbatim | — |
| The brief composers' inclusion rule as it exists today, pinned so the convention is falsifiable while SR-175's declared-set surface is unbuilt | kept verbatim | (frame; each pin below) |
| plan_briefs.build_surface reads ONLY the SR and IF registries (the two-file read IS the redaction boundary - status.md, log.md and every self-assessment are unreachable because the function never names them) | kept, "plan_briefs.build_surface" now "the planning surface" | `test_build_surface_reads_only_the_two_registries` (sentinel in status.md and log.md never reaches it) |
| adjudicate_brief.compose embeds oneline/name-status logs only, never commit bodies | kept, now "the adjudication brief's composer" | **new** `test_the_adjudication_evidence_is_one_line_logs_and_name_status_only` (the git reads and their arguments) |
| and excludes docs/log.md by name, as do plan_briefs and intake.context_block | kept, now "as do the planning surface and the intake's context block" | **new** `test_the_activity_log_is_named_by_no_composer_of_a_judged_brief` (no string in the three modules' code, docstrings aside, names docs/log.md) |
| agent_loop.worker_prompt clips predecessor Deliverables, an --oneline --no-decorate log and a --name-status diff at declared caps | kept, now "the worker prompt clips predecessor Deliverables, a one-line undecorated log and a name-status diff at declared caps" | **new** `test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps` (200 characters, 30 lines, 60 lines, each on and past its cap; the reads' arguments) |
| agent_loop.critique_brief embeds SR intent, TC Parameters and the rubric files | kept, now "the critique brief" | **new** `test_the_critique_brief_embeds_intent_recipe_and_rubric` |
| Across the whole composing path no authorship field is formatted into any prompt: a source sweep of the composing modules and the shipped prompt templates for the authorship tokens (%an, %ae, %ad, --author, git blame, git show) finds zero hits, and that sweep is a standing test rather than a one-time measurement | kept verbatim | `test_no_authorship_token_in_the_prompt_composing_path` |
| NOT BUILT YET, the same debt-stating pattern as LLR-172: the declared-set surface SR-175 requires (a per-row inclusion/exclusion field on docs/agents.toml, or a process.toml dial) and the planted-credential dispatch block do not exist - this row pins the conventions that declaration will state | kept verbatim | (the stated build gap; checked still true at the base: no inclusion field or dial, no dispatch block; TC-171 says it is deliberately not tested) |
| rationale (pinning before the declaration exists stops regression; the sweep asserts the absence class) | unchanged | (reason) |

**Row rule 3.** Within SR-175: the row pins today's conventions and states the declared-set surface and credential block as SR-175's own stated build gap ("the declared-set surface itself is the row's stated build gap"); nothing beyond the parent. TC-171 against LLR-176: the added pins are the row's own clauses; the caps it names (200, 30, 60) are the values the row calls declared caps.

**Considered and kept.** status.md, log.md, docs/log.md, docs/agents.toml, process.toml (documents and boundary files, as accepted); "--author" and the other authorship tokens (git's own author selector and format codes: the excluded class the sweep matches, not a kit flag); "TC Parameters" (the cell's name).

**Tests added** (all in `test_brief_egress_conventions`, smoke; the module had one test).
- `test_the_activity_log_is_named_by_no_composer_of_a_judged_brief`; breakage: the planning surface gains a slot naming docs/log.md — red.
- `test_the_adjudication_evidence_is_one_line_logs_and_name_status_only`; breakage: the log read with a body format (`--format=%h %s%n%b`) — red.
- `test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps`; breakages: the Deliverable cut at 250 — red; the log clip at 40 lines — red; the name-status clip at 90 lines — red.
- `test_the_critique_brief_embeds_intent_recipe_and_rubric`; breakages: the recipe read from Method instead of Parameters — red; the rubric files dropped — red.

**Reading, for the coordinator.** "excludes docs/log.md by name" is read as: no string the three composers' code reads or formats names the log (their docstrings name it to say it is excluded). If it means an explicit exclusion list naming the file, no such list exists; the clause would then be a held one.

**Case amended.** TC-171 `method`: `build_surface` and the five module stems scrubbed; the four pins above stated.

### LLR-196 (SR-177; TC-191) — amended: detail; TC-191 amended: method

Tests: `test_generated_newlines` (smoke), `test_agent_loop` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Per-session fan-out utilisation telemetry, unaggregated" | kept verbatim | — |
| write_session_log writes # wall-secs:, # api-secs:, # turns:, # tokens:, # cache-read: and # cache-create: headers to each docs/iteration/*.log | kept, now "The session-log writer writes ..." | `test_done_exit_writes_logs_and_index`, `test_stream_json_echo_and_result_parse` (tokens); **new** `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` (all six written as given) |
| The coordinator's own clock supplies wall time | kept verbatim | `test_done_exit_writes_logs_and_index` (wall-secs present though the fake CLI reports none) |
| agent_loop.parse_json_result reads the rest from the CLI's type: result JSON event into the meta dict at its session-close path | kept, now "the loop's result parser reads the rest ... into the session's metadata ..." | `test_done_exit_writes_logs_and_index` (api-secs 61, turns 7, cache values), `test_stream_json_echo_and_result_parse` (the result event, not a trailing one) |
| regenerate_index folds these headers into one row per session in docs/iteration_index.md | kept, now "The index regeneration folds ..." | `test_the_three_crash_paths_actually_run` (the table exists); **new** `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` (two logs, two rows, columns as written) |
| per_turn_pace and per_turn_context already derive the like-for-like speed and context-volume values SR-177 identifies as the existing telemetry to derive from | kept, now "its per-turn pace and per-turn context columns already derive ..." | **new** same test (60 s / 4 turns = 15.0; 80000 / 4 = 20k; a dash with no turns) |
| NOT DISCHARGED: docs/iteration_index.md is a flat session table with no RUN or LANE grouping, and nothing joins the lanes value agent_loop resolves at boot (CLI --lanes, AGENT_LANES, docs/stack.ini [agent-loop] lanes) against how many trains actually ran concurrently, so configured lanes, occupied lanes and work items integrated per wall-hour are all unmeasured today | kept, "agent_loop" now "the loop", "(CLI --lanes, AGENT_LANES, ...)" now "(its command-line lanes option, its lanes environment variable, docs/stack.ini [agent-loop] lanes)" | (the stated build gap; checked still true at the base: no grouping or utilisation reader exists; TC-191 says no test exercises it) |
| This row cites the real, already-collected columns and the real folding function the report would extend; the missing aggregation is the stated build gap and no aggregator exists | kept verbatim | (the row's argument) |
| rationale | unchanged | (reason) |

**Row rule 3.** Within SR-177: the row states the inputs the parent's report aggregates, and the aggregation as the parent's own stated build gap; no report, threshold or exit change claimed. TC-191 against LLR-196: inputs only, as before.

**Considered and kept.** wall-secs, api-secs, turns, tokens, cache-read, cache-create (the session log's header keys, a file format); docs/iteration/*.log, docs/iteration_index.md, docs/stack.ini [agent-loop] lanes (the artifacts and the declared cell); "type: result" (the CLI's own event, an external format); the unedited rationale's backticked C and B (priority letters) and its docs/iteration_index.md.

**Tests added.**
- `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` (agent_loop, pure: no loop run); breakages: pace computed as turns per API second — red; context per turn off by ten — red; the fold reading only the first log — red; the cache-create header key dropped from the writer — red.

**Case amended.** TC-191 `method`: rewritten without the two test paths, the `::` node names and the four function names it carried, keeping its three claims (the crash-path fold runs, the live sessions land the six headers, no grouping is tested) and stating the new fold-and-derive test.

### LLR-208 (SR-170; TC-206) — amended: detail; TC-206 amended: method

Tests: `test_verdict_record` (slow), `test_trunk_step` (slow), `test_generated_freshness_census` (smoke), `test_check_lane` (slow), `test_done_when_blessing` (slow). WI-1018 case B8: code names scrubbed, the meaning kept.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The per-review-scope verdict rollup: generated, checked, never an input" | kept verbatim | — |
| One file per review scope under docs/reviews/rollup/<train>.md, compiled from the round files that scope carries | kept verbatim | `test_the_rollup_is_generated_and_its_check_has_two_answers` |
| ordinal, phase, reviewed sha, parsed verdict word, finding count and filename, one row each | kept verbatim | **new** `test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict` (two round files, two rows, each cell) |
| The scope SET is the train field the round-file name parser itself returns, taken over every round file found under docs/reviews/ - not the directory layout | kept verbatim | the generated test's flat-layout arm |
| because a second notion ... enumerating directories skipped the flat pre-train layout that parser supports, which produced an empty rollup directory AND a --check calling it fresh against the same empty target set | kept, "a --check" now "a freshness check" | (reason; the flat-layout arm drives the fix) |
| That layout has no directory to be named after, so its rollup takes a reserved stem | kept verbatim | the flat-layout arm (the reserved stem's file) |
| and the one name collision that leaves is REFUSED by name on both the check and the write arm rather than resolved by a last write - two scopes sharing one output file leave the other permanently stale | kept verbatim | the generated test's collision arm (both arms exit 1) |
| The scope is the TRAIN and not the work item, because a traincar is one review scope ... | kept verbatim | (reason; the per-train file is driven above) |
| Declared in the toolchain file's generated section | kept verbatim | `test_every_declared_generated_artifact_has_an_enforcer` |
| freshness-gated by --check at the commit floor | kept, "--check" now "its check arm" | `test_every_wired_enforcer_is_a_real_step_and_runs_in_the_commit_floor` |
| and standing down on a work branch with the rest of the trunk-owned artifacts - the one member of that set whose SOURCE a branch necessarily writes, since the round files are a lane's own committed evidence | kept verbatim | `test_every_declared_freshness_step_is_skipped` (the stand-down set whole); the rest is reason |
| THE WRITER THAT CLOSES THAT CIRCLE IS THE TRUNK STEP'S REGEN SET, named by the id it carries there: the `verdict-rollup` row | kept, backticks dropped | `test_regen_really_writes_the_verdict_rollup` |
| armed by the presence of docs/reviews/ and skipped with a printed notice wherever that directory is absent | kept verbatim | **new** `test_regen_skips_the_verdict_rollup_naming_why_where_no_review_exists` |
| a LEAF whose position in the dependency order is therefore free | kept verbatim | (reason: nothing reads the rollup back; the gate's not reading it is driven by the header sentence below) |
| TWO mechanisms hold the exclusive-writer clause above and they hold DIFFERENT halves of it, so neither substitutes for the other | kept verbatim | (frame; each half below) |
| What ENFORCES it is `_off_trunk_refusal`: a direct write is refused with exit 2 whenever the checkout sits on a branch other than the trunk (the declared trunk (agent_common.trunk_name), in any worktree; | kept, now "the generator's off-trunk refusal", the reader's name dropped | `test_a_work_branch_cannot_write_the_rollup_but_the_trunk_step_can` (exit 2, no file; a linked worktree on the trunk writes) |
| with the trunk undeclared, the write is refused naming the declaration) | kept verbatim | `test_an_undeclared_trunk_refuses_each_caller_naming_the_key` |
| with exactly one caller exempt - the trunk step's own `--trunk-step`, because the station's refresh runs the trunk step INSIDE the lane worktree, where the branch is a work branch and the writer is still the trunk step | kept, "`--trunk-step`" now "invocation, which says so" | the work-branch test's trunk-step arm |
| --check never writes and is never refused | kept, now "The check arm never writes and is never refused" | **new** `test_the_check_arm_never_writes` (an absent rollup stays absent, an extra file stays); the work-branch test (the check answers on the lane, unrefused) |
| The refusal is load-bearing rather than belt-and-braces: without it the generator returned 0 ... | kept verbatim | (reason) |
| What keeps the artifact FRESH is membership in that regen set, which is part of THIS contract and not an implementation accident: a work branch stands the freshness check down ... | kept verbatim | `test_regen_really_writes_the_verdict_rollup`; the rest is reason |
| The generator OWNS that directory rather than only writing into it: --check reports an absent file, a diverged one and an EXTRA one - a retired review scope keeping its rollup is the same lie as an out-of-date one | kept, "--check" now "the check arm" | the generated test (absent, a new round, a retired scope's file, a nested file) |
| on normalized line endings | kept verbatim | **new** `test_a_crlf_checkout_of_a_fresh_rollup_is_not_stale` |
| and the WRITE path prunes the extra in the pass that writes the rest | kept verbatim | the generated test (retired, flat and nested files pruned) |
| Both halves or neither: reporting a file the regenerator would never touch made the remedy ... unable to clear the failure ... | kept verbatim | (reason) |
| It names NO governing verdict: governing is tree identity, a question about a branch's current tree that can only be answered against a repository at a moment, so every row here is a fact about a file | kept verbatim | **new** `test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict` (the header's six columns, none a governing verdict); the generated test (the file says the gate does not read it) |
| rationale | unchanged | (reason) |

**Row rule 3.** Within SR-170: the rollup is written only by the trunk step after the merge and never by a work branch (refused, exit 2), its freshness checked; nothing beyond the parent. TC-206 against LLR-208: each sentence added states a clause above.

**Considered and kept.** docs/reviews/rollup/<train>.md, docs/reviews/ (the artifact and its source directory); verdict-rollup (the regen row's id, printed on the trunk step's per-step line); "exit 2"; "sitting" (English; the scan reads it as a module stem); in the unedited rationale "authority" (English).

**Tests added.**
- `test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict` (verdict_record, pure); breakages: the finding count written as 0 — red; the verdict word not parsed — red; a governing column added to the table — red.
- `test_a_crlf_checkout_of_a_fresh_rollup_is_not_stale` (verdict_record, pure); breakage: the check compares the rollup's raw bytes, CRLF kept — red. (Dropping only the explicit replace stays green: the text read already normalizes line endings, so the line holds two normalizations; the breakage removes both.)
- `test_regen_skips_the_verdict_rollup_naming_why_where_no_review_exists` (trunk_step); breakage: the regen row's skip reason reworded — red.
- `test_the_check_arm_never_writes` (verdict_record, pure); breakage: the check arm writing (and pruning) before it answers — red.

**Case amended.** TC-206 `method`: `--check` (seven times), `--trunk-step`, the backticked step id and the test name `test_an_undeclared_trunk_refuses_each_caller_naming_the_key` scrubbed; the row cells, the CRLF freshness, the check writing nothing and the skip notice stated.

### LLR-248 (SR-209; TC-242) — amended: detail; TC-242 amended: method

Tests: `test_loop_provenance` (slow; its docstring tags TC-242 whole), `test_pre_commit_hook` (slow; tagged whole), `test_bootstrap` (one node).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Every loop writer carries the trailer, and the floor checks it" | kept verbatim | — |
| The claim, refresh, merge, bookkeeping, handback-close and telemetry writers append format_loop_trailer to their messages | kept, now "append the loop's provenance trailer" | `test_the_claim_refresh_merge_and_mint_writers_carry_the_trailer`, `test_the_handback_close_and_telemetry_writers_carry_the_trailer` |
| the claim and the mint do so through bookkeeping._commit_object, the commit helper both share | kept, now "through the bookkeeping commit's object writer" | **new** `test_the_claim_and_the_mint_take_their_trailer_from_the_one_commit_helper` (both commits built there; what it builds carries the trailer) |
| The commit-msg hook runs loop_trailer_refusal when the loop marker is set | kept, now "the trailer refusal" | the hook cases (marked: refused naming the subject, valid passes; unmarked passes) and `test_the_trailer_check_exits_1_printing_the_refusal_only_for_a_marked_bad_message` |
| integrate._loop_trailer_refusal, in the merge ladder, re-checks the commits of every loop lane whoever runs the slot | kept, now "The merge ladder's trailer rung re-checks" | `test_the_merge_ladder_refuses_a_lane_holding_an_unmarked_plumbing_commit`, `test_a_slot_run_by_a_person_judges_a_loop_lane_too` |
| since plumbing commits and --no-verify commits never reach the hook and hooks are opt-in per checkout | kept, "--no-verify commits" now "commits made with the hooks skipped" | (reason) |
| A lane is the loop's when its claim, or any commit one of the loop's own writers made in its range, carries the trailer (kitlib.provenance.loop_writer_commit: a well-formed trailer and a subject a loop writer composes) | kept, now "(a loop-writer commit: ...)" | `test_a_lane_the_loop_later_builds_is_judged_from_its_first_marked_loop_commit`, `test_a_person_s_own_lane_is_not_judged_whoever_merges_it`, `test_the_reclaim_subject_is_no_loop_writer_subject_and_no_claim_subject` |
| Every commit of a loop lane must carry a present, well-formed trailer, a person's commit included, which otherwise belongs in the person's own lane | kept verbatim | the later-built lane test (a person's commit after the mark refused) |
| the commits before the lane's first marked loop-writer commit are exempt from this rung only (kitlib.provenance.loop_lane_window) | kept, now "(the lane's trailer window)" | the later-built lane test |
| Lane commits are read oldest first, each with its parents and tree, and each parent outside the range is read for its tree | kept verbatim | `test_a_reclaim_closes_a_marked_claims_window_for_the_commits_after_it` (the re-claim's parent is the claim on trunk, outside the range, and its tree must be read for the re-claim to count), `test_a_reclaim_subject_on_a_commit_that_changes_the_tree_or_merges_is_refused_naming_it` |
| The window opens at a loop claim or a marked loop-writer commit and closes at an attended re-claim with exactly one parent, a tree equal to that parent's, this branch's re-claim subject exactly, and no provenance trailer at all | kept verbatim | the re-claim cases (closes; trailered, other branch, tree-changing, two-parent forms are not one) |
| A re-claim met while the window is closed changes nothing | kept verbatim | **new** `test_a_reclaim_met_while_the_window_is_closed_changes_nothing`; `test_a_lane_never_marked_stays_a_persons` |
| The commits after a re-claim are exempt from this rung until the next marked loop-writer commit re-opens the window; a lane never marked has no window | kept verbatim | `test_a_marked_loop_writer_commit_after_a_reclaim_reopens_the_window`, `test_a_lane_never_marked_stays_a_persons` |
| The re-claim subject has one composer, which the coordinator's procedure and the reader use | kept verbatim | `test_a_reclaim_written_literally_by_wi_917s_recipe_is_read_as_a_composed_one` (the procedure's literal equals the composed subject) |
| commit_telemetry reports a refused telemetry commit instead of swallowing it | kept, now "The telemetry commit reports ..." | `test_a_refused_telemetry_commit_is_reported` |
| At the merge slot, a lane's claim record that cannot be read is refused, naming the read, and nothing is merged; it is never read as a lane the loop did not claim | kept verbatim | `test_an_unreadable_claim_log_is_refused_by_the_trailer_rung_naming_the_read`, `test_an_unparseable_claim_record_is_unreadable_never_unclaimed` |

**Row rule 3.** Within SR-209: each clause is the parent's acceptance in design terms (the marker, the trailer rule wherever the floor runs, the lane rule at the merge, the window and the re-claim, the unreadable claim refused). TC-242 against LLR-248, LLR-247, IF-194 and IF-197: the two sentences added are LLR-248's clauses and say nothing of the others.

**Considered and kept.** commit-msg (git's hook name); "bookkeeping" (the commit kind, as in LLR-154), "provenance trailer" (English; the scan reads both as module stems); Loop-Session is not named.

**Tests added** (both in `test_loop_provenance`, after the re-open test).
- `test_a_reclaim_met_while_the_window_is_closed_changes_nothing`; breakage: the window rule's re-claim test toggling the window instead of only closing it (`elif _reclaim(...) and not (is_open := not is_open):`) — red, the second re-claim re-opens it and is itself refused.
- `test_the_claim_and_the_mint_take_their_trailer_from_the_one_commit_helper` (the helper spied, its result's message read); breakage: the helper builds its message without the trailer — red.

**Case amended.** TC-242 `method`: the claim's and the mint's commits built by the one object writer, and the second re-claim changing nothing, stated. No code name was in it; none added.

## 6. The review-routing, lane, Done-when and policy-home rows under SR-006, SR-146, SR-154, SR-156, SR-215 and SR-220 (`56149fda8`)

### LLR-045 (SR-154; TC-082) — amended: detail; TC-082 amended: method, expected

Tests: `test_agent_loop_review` (slow), `test_agent_loop_routing` (slow), `test_review_brief` (smoke), `test_verdict_record` (slow), `test_session_keep` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Managed review dispatch" | kept verbatim | — |
| Schedules review-policy sessions in managed mode, constructs redacted prompt-map briefs, parses verdicts, logs selections, and preserves unmanaged behavior | kept verbatim | `test_review_policy_1_dispatches_one_heterogeneous_reviewer` (the selection logged before launch; the verdict file read back), `test_reviewer_prompt_is_redacted_by_construction`, `test_absent_enable_list_keeps_legacy_behavior` |
| A declared review policy of N schedules N reviewer sessions (0/1/2 -> zero/one/two) | kept verbatim | `test_review_policy_0_schedules_no_reviewer`, `..._1_dispatches_one_...`, `..._2_schedules_two_providers` |
| a broken prompt map fails preflight before any session launches | kept verbatim | `test_prompt_map_missing_file_fails_preflight` |
| an absent enable-list keeps the legacy unmanaged behavior | kept verbatim | `test_absent_enable_list_keeps_legacy_behavior` |
| The queued phases are always NAMED by the caller and never defaulted: a fresh round names the declared span, a resume names exactly the phases the committed evidence still owes at the governing identity - so an empty list is an empty round | kept verbatim | `test_routingstate_schedule_review_round_by_policy`; **newly tagged** `test_a_stale_owed_marker_over_served_evidence_redraws_nothing` (the resume queues nothing over served evidence, then only the one phase a rework re-owes) |
| and the untracked owed-round marker contributes advisory fields only, never a round | kept verbatim | **newly tagged** the same test (a surviving marker over served evidence queues no round) |
| After a CHANGES-REQUESTED round, close_round_scope records its reviewed commit and round files, and review_round_brief draws the next NARROW round over that rework; a narrow APPROVE queues the declared phases again as a fresh FULL-LANE round, another verdict draws full next, and a resume draws full | kept, "close_round_scope" now "the round close", "review_round_brief" now "the round brief" | `test_the_loop_draws_narrow_rounds_and_then_the_fresh_full_lane_round`, `test_another_verdict_and_a_resume_draw_a_full_lane_round` |
| narrow_reviewer_prompt strictly fills the phase override or shipped reviewer template through prompts.fill with the round delta as its reading scope and round facts that state the shared narrow range sentence and name the findings file as a claim under judgement | kept, now "The narrow reviewer brief strictly fills ... through the strict prompt fill ..." | `test_the_loop_narrow_round_renders_its_delta_through_the_one_render`, `test_a_loop_narrow_round_refuses_an_override_that_cannot_carry_its_range` |
| reviewer_prompt is the full-lane brief, strictly filled through prompts.fill, with round facts stating the claim-base-to-reviewed-commit span, a reading scope ending at the reviewed commit, and the required Reviewed full-sha opener | kept, now "The full-lane reviewer brief is strictly filled through the same fill, ..." | `test_the_loop_full_lane_brief_states_its_range_and_binding`; **new** `test_the_loop_full_lane_brief_is_strict_and_leaves_the_recording_to_its_reviewer` (the strict fill) |
| review_round_brief expands the reviewed sha before recording each REVIEW session scope through format_scope as full or narrow base..sha | kept, now "The round brief expands ... through the scope formatter ..." | **new** `test_the_round_brief_expands_a_short_reviewed_sha_before_it_records`; `test_the_session_log_records_the_review_scope`; the narrow-then-full test (both scopes) |
| A template with missing or unknown slots refuses rather than yielding a full-lane or unfilled scope | kept verbatim | `test_a_loop_narrow_round_refuses_an_override_that_cannot_carry_its_range` (narrow); **new** the full-lane strictness test (an override missing its slots, and one naming an unknown slot) |
| preflight also refuses a prompt-map REVIEW template whose slots differ from the shipped reviewer template | kept verbatim | `test_a_review_template_that_cannot_carry_the_round_fails_preflight` |
| The rendered reviewer commits its own verdict and carries no attended recording facts | kept verbatim | narrow: `test_the_loop_narrow_round_renders_its_delta_through_the_one_render`; full: **new** the strictness test (the verdict path is the reviewer's to write; no attended recording fact) |
| review_template resolves a loop review template as the phase override text when wired | kept, now "The review-template resolver resolves ..." | **newly tagged** `tests/test_agent_loop_review.py::test_prompt_map_slots_a_custom_reviewer_template` (the wired template is the one rendered) |
| otherwise as freshly read shipped reviewer text | kept verbatim | **newly tagged** `tests/test_session_keep.py::test_an_edited_shipped_reviewer_template_reaches_the_next_rounds_brief` |
| review_round_templates resolves it once per round, and both the round brief and its retention identity use that same content | kept, now "the round's template resolution resolves it ..." | **newly tagged** `tests/test_session_keep.py::test_a_review_rounds_brief_and_identity_share_one_template_read` |
| review_round_brief passes the draw-settled keep stage to format_scope only for a full brief | kept, now "The round brief passes ... to the scope formatter ..." | **newly tagged** `tests/test_verdict_record.py::test_only_a_full_round_drawn_under_the_final_stage_records_the_final_kind` |

**Row rule 3.** Within SR-154 (N independent reviewer sessions from the declared policy, every selection logged before launch; iteration rounds review only rework and never clear integration; the full round over the whole lane): every clause is the parent's or its design; unchanged in meaning. TC-082 against LLR-045 and SR-154: each sentence added is one of LLR-045's clauses.

**Considered and kept.** CHANGES-REQUESTED, APPROVE, NARROW, FULL-LANE, REVIEW (the verdict labels and round kinds); "Reviewed" (the verdict file's required opener); base..sha (the recorded scope's grammar, as the coordinator records it); 0/1/2 (the dial's values).

**Tests added.**
- `test_the_round_brief_expands_a_short_reviewed_sha_before_it_records` (slow). Breakage: the short sha kept as given — red.
- `test_the_loop_full_lane_brief_is_strict_and_leaves_the_recording_to_its_reviewer` (smoke). Breakages: the attended recording fact added to the full brief's round facts — red; an override sent unfilled — red (`DID NOT RAISE`).
- Newly tagged TC-082 (each already tagged to another case, which keeps it): `test_prompt_map_slots_a_custom_reviewer_template` (was untagged), breakage: the wired override ignored — red; `test_an_edited_shipped_reviewer_template_reaches_the_next_rounds_brief` (TC-351), breakage: the shipped text read through the process-lifetime cache — red; `test_a_review_rounds_brief_and_identity_share_one_template_read` (TC-351, TC-322), breakage: the round's templates not resolved at the draw — red; `test_only_a_full_round_drawn_under_the_final_stage_records_the_final_kind` (TC-205), breakage: the full brief drops the stage — red; `test_a_stale_owed_marker_over_served_evidence_redraws_nothing` (TC-205), breakage: a surviving marker schedules the declared round — red.

**Case amended.** TC-082 `method` and `expected`: the resume over a stale marker, the full-lane brief's strictness and its lack of attended facts, the short sha's expansion, the wired override, the shipped template read fresh, the one read per round and the keep stage stated. No code name was in it; none added.

### LLR-138 (SR-156; TC-131) — amended: detail; TC-131 amended: method

Tests: `test_agent_loop_policy` (slow), `test_dispatch` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Tracked pause reader (dual-home)" | kept verbatim | — (see the reading below) |
| pause_reason reads the ONE tracked home docs/work/pause | kept, "pause_reason" now "The pause reader" | `test_pause_reason_reads_the_tracked_home` |
| via tracked_pause (TOML reason/since; | kept, "via tracked_pause" now "through the tracked-pause reader" | **newly tagged** `test_tracked_pause_reads_reason_and_since` (reason and since read; since optional) |
| malformation fails closed to the pinned loud placeholder) | kept verbatim | **newly tagged** `test_tracked_pause_fails_closed_on_malformation` (unparseable, reason missing, reason not a string: paused with the placeholder, through both readers) |
| The legacy untracked lane/pause half retired with the dispatcher at Phase 5 - a stray local file is inert, pinned by test | kept verbatim | `test_legacy_pause_file_no_longer_pauses` |
| A pause stops claiming only — everything in flight finishes and integrates to a merged stop | kept verbatim | **newly tagged** `tests/test_dispatch.py::test_drive_pause_appearing_mid_run_stops_the_next_claim` (the next claim stops, the lane in flight merges, the queued row stays queued, exit 8), **newly tagged** `::test_a_fresh_launch_under_a_pause_resumes_the_lane_in_flight` (a parked lane resumes and merges under the pause; nothing new is claimed) |
| pause_reason keeps the unchanged None/''/reason return contract | kept, "pause_reason" now "the pause reader" | `test_pause_reason_reads_the_tracked_home` (None absent, "" for an empty reason, the reason) |
| rationale "A broken pause file must still pause; two homes during the migration window, one meaning." | unchanged (not amended) | (reason; the first half rides the malformation test) |

**Row rule 3.** Within SR-156: "a declared pause stops claiming and drains in-flight lanes to a merged stop" is this row's last clause; the reader, its one home and its fail-closed reading are the design below it. Nothing beyond the parent. TC-131 against LLR-138: each added sentence is one of its clauses.

**Considered and kept.** docs/work/pause and lane/pause (the tracked declaration's path and the retired untracked one, data paths, not code); TOML reason/since (the declaration's two keys, as vocabulary); None/''/reason (the reader's three answers, the return contract the row states); "Phase 5" (the program phase).

**Reading for the coordinator.** The title's "(dual-home)" and the rationale's "two homes during the migration window" describe the migration window the detail says is over ("The legacy untracked lane/pause half retired ... at Phase 5"); the reader has one home. Neither cell is amended (the title and rationale carry no code name), so both stand as accepted; the sitting sees them, as the whole row goes before it. If the coordinator reads the title as a stale clause, the ruling is a one-word cut ("Tracked pause reader").

**Tests added.** None new; four newly tagged TC-131:
- `test_tracked_pause_reads_reason_and_since`; breakage: the since stamp read as absent — red.
- `test_tracked_pause_fails_closed_on_malformation`; breakage: a malformed file read as no pause — red.
- `test_drive_pause_appearing_mid_run_stops_the_next_claim`; breakage: the pause no longer gates the claim — red (`assert 1 == 8`).
- `test_a_fresh_launch_under_a_pause_resumes_the_lane_in_flight`; breakage: a pause stops the resume of a parked lane — red. (A first breakage, the paused stop skipping its drain, stayed green: the lane in flight merges through the tick's own drain before the paused stop; replaced.)

**Case amended.** TC-131 `method`: the pause reader named in words (it named `pause_reason`), the TOML reason and since stated, and the drain stated: a pause appearing mid-run stops the next claim while the lane in flight merges, and a fresh launch under a pause resumes the parked lane and merges it. TC-131 `expected` ("Satisfies SR-156 AcceptanceCriteria via the LLR-138 detail contract") unchanged; "AcceptanceCriteria" is the registry cell's name.

### LLR-150 (SR-156; TC-144; WI-1018's B2) — amended: detail, rationale; TC-144 amended: method

Tests: `test_dispatch` (slow; tagged TC-137, TC-144, TC-148 whole).

B2 (WI-1018) stays open: "specs moved out of active/<branch>/" is kept as written (from before one-item lanes); only code names are scrubbed.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Lane mechanics: worktree, worker subprocess, §A2 refresh subprocess" | kept verbatim | — |
| One lane's mechanics extracted from the dispatcher (docs/concurrency-v2.md §A4.2) | kept verbatim | (the row's frame) |
| ensure the lane worktree (integrate.lane_worktree, the one home both the worker and the refresh agree on) | kept, "integrate.lane_worktree" now "the integrator's lane-worktree home" | **new** `test_a_lane_finds_its_worktree_through_the_integrators_one_home` (the lane asks the integrator's home, with its root and branch, and returns its answer) |
| build the worker argv for the lane's one work item with the plain launch's session dials forwarded explicitly | kept verbatim | **new** `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials` (one work item, its branch and worktree; every dial as its flag and value) |
| launch the worker subprocess (spawn_worker non-blocking for the lane table and dispatch._launch's own default | kept, now "the non-blocking spawn for the lane table and the dispatcher launch's own default" | **new** `test_the_dispatchers_launch_spawns_and_the_blocking_form_is_a_declared_seam` (the launch's default spawns with its arguments and does not wait); `tests/test_session_stdin.py::test_the_dispatcher_launches_each_worker_with_stdin_closed` is TC-026's |
| run_worker its blocking form - a DECLARED SEAM with no in-kit caller, kept for a synchronous single-lane run, and the shape dispatch._launch's worker= injection substitutes) | kept, now "the blocking run its blocking form - ... and the shape the dispatcher launch's injected worker substitutes" | the same **new** test (it waits and returns the exit code; a refusal is printed and is the preflight exit; no kit script calls it; its parameters are the injected worker's) |
| and run the §A2 station refresh as the lane's OWN subprocess (spawn_refresh - the invoker's integrate.py refresh CLI under the harness interpreter) | kept, now "(the refresh spawn - the invoker's own station refresh command under the harness interpreter)" | **new** `test_the_station_refresh_is_the_lanes_own_subprocess` (the integrator's refresh for the branch and tier, under the harness interpreter, non-blocking, stdin closed) |
| so N lanes' checks overlap instead of queueing at the dispatcher (§A4.3) | kept verbatim | (reason) |
| A parked lane resumes only when its claim holds exactly one work item; a parked claim holding several stops the run by name before any mutation or relaunch | kept verbatim | `test_a_parked_lane_claimed_with_two_specs_stops_the_run` and the parked-resume tests (whole module) |
| Reports outcomes, decides none: the tree signal (specs moved out of active/<branch>/) plus exit codes are the whole protocol | kept verbatim (B2's wording kept) | the module's lane runs (a lane's close is read off the moved spec; its exit codes drive the handback, stall and crash paths) |
| - no state file, no back-channel | kept verbatim | **new** `test_the_lane_mechanics_write_no_state_file_and_open_no_back_channel` (no file write or read, no pipe, queue or socket in the lane mechanics) |
| rationale "The §A4.2 split keeps the deciding half (dispatch.py) apart from the running half, so at lanes=1 the dispatcher degenerates to the serial loop ..." | kept, "dispatch.py" now "the dispatcher" | (reason; the serial contracts at lanes=1 are the module's own tests) |

**Row rule 3.** Within SR-156 (exactly one work item per lane on bounded, isolated lanes; a parked multi-item claim refused before changing state): the lane's worktree, its one-item worker and its own refresh subprocess are the design under it; unchanged in meaning. TC-144 against LLR-150: the sentences added are its clauses.

**Considered and kept.** docs/concurrency-v2.md §A4.2, §A2, §A4.3 (the design document and its sections the row cites; a document, not code); argv (the worker's command line, as a word); active/<branch>/ (the claim folder); lanes=1 (the lane dial's value).

**Tests added** (all slow, in the module tagged TC-144 whole):
- `test_a_lane_finds_its_worktree_through_the_integrators_one_home`; breakage: the lane builds its own worktree path — red.
- `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials`; breakage: one dial (the tier map) dropped — red.
- `test_the_dispatchers_launch_spawns_and_the_blocking_form_is_a_declared_seam`; breakages: the launch's default blocks on the worker — red; the blocking form returns without waiting — red; a kit caller of the blocking form appears — red.
- `test_the_station_refresh_is_the_lanes_own_subprocess`; breakages: the refresh launches the gate harness instead of the station refresh — red; the refresh runs under this process's interpreter — red (the harness interpreter is stubbed, as the private copy has no .venv and would resolve to the same interpreter; a first draft that compared against the unstubbed one stayed green and was fixed).
- `test_the_lane_mechanics_write_no_state_file_and_open_no_back_channel`; breakage: the spawn writes a state file — red.

**Case amended.** TC-144 `method`: one sentence added stating the lane mechanics the new tests drive. No code name was in it; none added. `expected` unchanged.

### LLR-163 (SR-146; TC-157) — amended: detail; TC-157 amended: method

Tests: `test_routing_and_prompts` (smoke; tagged TC-157 whole), `test_prompts` (smoke; tagged TC-157 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Argv arrays, and the adjudicator as a routed phase" | kept verbatim | — |
| `split_cmd` recognises a JSON array ONLY when the value parses as a list, so no existing template can change meaning | kept, "`split_cmd`" now "The command-template splitter" | `test_a_json_array_template_is_the_argv_verbatim`, `test_an_array_survives_what_the_shell_split_has_to_guess_at`, `test_every_non_array_template_still_shell_splits` (a bracketed non-JSON value falls through) |
| a non-string token raises rather than being stringified | kept verbatim | `test_a_non_string_token_in_an_array_is_a_REFUSAL` |
| The prompt-transport decision reads the resulting TOKENS, so it is identical for both forms | kept verbatim | `test_an_array_template_takes_the_same_prompt_transport_decision` |
| Alongside it, `ADJUDICATE` joins `agent_route.WEIGHT_PHASES` | kept, now "ADJUDICATE joins the routing's weightable phases" | `test_adjudicate_is_a_weightable_phase` |
| and `agent_loop.DEFAULT_PHASE_TIER` | kept, now "the loop's default phase-tier table" | `test_adjudicate_defaults_strong` |
| with its own `route_intent` arm | kept, now "with its own arm in the routing-intent rule" | `test_the_implementer_s_escalation_overrides_do_NOT_reach_an_adjudicator` (the arm differs from both neighbours) |
| cross-family like the reviewers | kept verbatim | `test_an_adjudicator_never_shares_the_judged_party_s_family` |
| tier pinned by the row's measured estimate | kept verbatim | `test_the_row_s_measured_tier_pins_the_adjudication_draw` |
| and deliberately deaf to the implementer's escalation overrides | kept verbatim | `test_the_implementer_s_escalation_overrides_do_NOT_reach_an_adjudicator` |
| rationale (silent coercion; inherited escalation) | unchanged | (reason) |

Every clause was driven at the base; no test added.

**Row rule 3.** Within SR-146: the row is the registry template's argv form and the adjudicator's routing, the design under SR-146's reviewable-prompt files ("a launch that does not match its declaration"). Unchanged in meaning. TC-157 against LLR-162 and LLR-163: the sentences added are LLR-163's own clauses; LLR-162's are untouched.

**Considered and kept.** ADJUDICATE (the phase's name in the registry vocabulary, a declared phase key; the backticks dropped); JSON, TOKENS, ONLY (emphasis words).

**Case amended.** TC-157 `method`: it named the argv-array form and the ADJUDICATE phase's tier, cross-family rule and escalation deafness, but not two clauses its whole-module tests assert: the one prompt-transport decision for both forms, and the phase's place among the weightable phases (with its measured-tier pin). Both are now stated. No code name was in it; none added. `expected` ("Satisfies SR-146 AcceptanceCriteria") unchanged.

### LLR-295 (SR-146, SR-215; TC-308, TC-309) — amended: detail; TC-308 amended: method, expected

Tests: `test_assumption_observation_briefs` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Assumption-only observation cases in adjudicator briefs" | kept verbatim | — |
| Cases with Assumption-Refs and no Verifies render through trace.assumption_brief_lines, showing the assumption id, statement, falsifier and standing | kept, "trace.assumption_brief_lines" now "the traceability check's assumption brief renderer" | `test_first_acceptance_shows_assumption_only_case`, `test_rejudge_shows_assumption_only_case` (the chain's id, statement, falsifier and standing) |
| First acceptance applies the same Drafted, scope and authority intersection as SR chains | kept verbatim | **new** `test_first_acceptance_takes_the_sr_chains_intersection_for_a_case` (a case outside the scope is not shown beside an in-scope one; a rung held for the operator, and an accepted case, leave nothing to accept) |
| lists the case cells | kept verbatim | `test_first_acceptance_shows_assumption_only_case` (the Method) |
| and derives the test registry acceptance token without authorizing the assumption | kept verbatim | **new** `test_first_acceptance_derives_the_test_token_and_never_the_assumption` (the act's rows: the case under the test registry, nothing under the assumptions registry); `test_first_acceptance_shows_assumption_only_case` (the judging brief names no token: the act brief derives it from the committed verdict) |
| Re-judge validates Method, Expected and MaxAge | kept verbatim | `test_rejudge_refuses_an_unresolved_assumption_or_a_missing_cell` |
| and shows the observation instruction beneath its assumption chain | kept verbatim | `test_rejudge_shows_assumption_only_case` |
| An unresolved assumption refuses composition | kept verbatim | `test_rejudge_refuses_an_unresolved_assumption_or_a_missing_cell` |
| rationale | unchanged (no code name) | (reason) |

**Row rule 3.** Within SR-146 (a brief is a shipped, strictly filled file) and SR-215 (a due observation case is re-judged): the row's two briefs, the first acceptance and the re-judge, show the case under its premise; unchanged in meaning. TC-308 against LLR-295 and IF-115: the sentences added are LLR-295's clauses; IF-115 (the brief's data) is not contradicted.

**Considered and kept.** Assumption-Refs, Verifies, Method, Expected, MaxAge (the case registry's cell names, as vocabulary); "registry", "observation", "authority" (words).

**Tests added.**
- `test_first_acceptance_takes_the_sr_chains_intersection_for_a_case` (smoke). Breakages: the case's scope filter removed — red (TC-279 shown beside the in-scope case); the declared authority not asked — red; an accepted case read as Drafted — red. The scope arm is driven with a second, in-scope case beside the out-of-scope one: with no case in scope, the chain's own in-scope test (a second guard) hides the filter's removal.
- `test_first_acceptance_derives_the_test_token_and_never_the_assumption` (smoke). Breakages: the act also takes the assumptions registry — red; the case's token not derived — red.

**Case amended.** TC-308 `method` and `expected`: the intersection (out of scope, held rung, accepted case) and the act's rows (the case's only, none of the assumptions registry) stated. No code name was in it; none added. TC-309 not amended.

### LLR-308 (SR-156; TC-327) — amended: detail; TC-327 amended: method

Tests: `test_done_when_blessing` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Done-when adjudication brief binds its claim and context" | kept verbatim | — |
| The done-when class accepts exactly one work item in Adjudicates | kept verbatim | **new** `test_the_done_when_brief_takes_one_item_and_reads_its_claim_at_the_lanes_base` (no item and two items each refused) |
| reads its claim at the lane integration base while active | kept verbatim | the **new** test above (the anchor names the lane's base, and the claimed checklist is the base's) |
| or at the commit that added the active copy after closure | kept verbatim | `test_the_done_when_brief_reads_a_closed_rows_claim_from_its_claim_commit` |
| refuses an unreadable claim, missing Context, or unchanged checklist | kept verbatim | `test_the_done_when_brief_refuses_an_unreadable_claim`, `..._refuses_a_spec_with_no_context`, `..._refuses_an_unchanged_done_when` |
| and renders both item lists, their changes, the LLR-307 digest | kept verbatim | `test_the_done_when_brief_binds_the_digest_the_holds_compute` |
| and the spec Context | kept verbatim | `test_the_done_when_brief_carries_the_specs_context` |
| clipped at CANDIDATE_CLIP (120 lines), with any cut stated | kept, "CANDIDATE_CLIP" now "the candidate clip" | `test_the_done_when_brief_clips_a_long_context_at_its_stated_limit` (150 lines: line 120 kept, 121 cut, the cut stated); **new** `test_a_context_of_exactly_the_limit_is_briefed_whole` (120 lines: whole, no cut stated) |
| Its verdict grammar reads each physical line separately | kept verbatim | `test_a_malformed_machine_line_invalidates_the_verdict` |
| and requires exactly one complete DONE-WHEN line with one of CLARITY, BLESSED or SUCCESSOR and both changes and digest fields | kept verbatim | `test_the_done_when_verdict_grammar` (a missing digest); **new** `test_the_done_when_grammar_takes_each_outcome_on_exactly_one_line` (each of the three labels accepted, another label refused, a second complete line refused) |
| a split or bare line invalidates it | kept verbatim | `test_a_malformed_machine_line_invalidates_the_verdict` |
| The class is routed and retainable through BRIEF_PROMPTS | kept, "BRIEF_PROMPTS" now "the brief-prompt table" | `test_the_done_when_brief_binds_the_digest_the_holds_compute` (in the table and routed), `test_both_new_classes_are_accepted_by_the_coordinator_entry_point`, `test_this_repo_retains_both_new_classes` |
| rationale | unchanged (no code name) | (reason) |

**Row rule 3.** Within SR-156 ("its in-lane blessing binds the exact changed text"): the brief shows and binds the text the holds evaluate; unchanged in meaning. TC-327 against LLR-308, LLR-310, SR-232, IF-115 and IF-287: the sentences added are LLR-308's clauses, and the statements it gained in place of its test names (LLR-310's combined sitting, the dispute binding) are what those tests assert; none contradicts LLR-310.

**Considered and kept.** Adjudicates, Context, DONE-WHEN, CLARITY, BLESSED, SUCCESSOR (the row cell, the spec section, the verdict keyword and its labels, as vocabulary); LLR-307 (a row id).

**Tests added.**
- `test_the_done_when_brief_takes_one_item_and_reads_its_claim_at_the_lanes_base` (slow). Breakages: a row naming two items briefed on the first — red; an active claim read at HEAD — red ("no change to judge").
- `test_the_done_when_grammar_takes_each_outcome_on_exactly_one_line` (slow). Breakages: SUCCESSOR dropped from the outcomes — red; a second complete line accepted — red. The single-kind parser holds two guards on the line count (the one-line reader and the per-keyword count); dropping the one-line reader's count alone stayed green (run: `1 passed`), the keyword count holding it, so this breakage is one replace spanning both: the one-line reader's count and the keyword count removed together.
- `test_a_context_of_exactly_the_limit_is_briefed_whole` (slow; the fixture ON the boundary, 120 lines). Breakage: the clip's `<=` made `<` — red.

**Case amended.** TC-327 `method`: its 21 test names removed (it named each test it runs) and replaced by what they assert, in contract terms; the clauses the new tests drive stated (exactly one work item, the lane's base, each of the three outcomes on exactly one line, a 120-line Context shown whole); and the statements for the tests its evidence named but its method did not (a single-kind verdict carries no kind section, the one review-line reader, a call reporting an error, a refused reservation, the entry point's telemetry commit, the combined successor at merge, a keyword outside every section). `expected` unchanged.

### LLR-309 (SR-156; TC-325, TC-326) — amended: detail; TC-325 amended: method

Tests: `test_done_when_blessing` (slow), `test_done_when` (smoke), the shipped hook.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Changed Done-when text is held at every build, close and merge transition" | kept verbatim | — |
| After routed_session selects a build or rework session, build_hold asks LLR-307's lane_hold | kept, now "After routing selects a build or rework session, the build hold asks LLR-307's lane hold" | `test_an_edit_with_no_verdict_holds_the_dispatch_and_the_close`, `test_the_hold_points_share_one_predicate` |
| and returns the worker's HELD operator outcome when a blessing is owed | kept verbatim | `test_an_edit_with_no_verdict_holds_the_dispatch_and_the_close` (NEEDS-OPERATOR, HELD) |
| review sessions, critiques and adjudication rows are not held | kept verbatim | `test_a_review_session_is_never_held` (review and critique), `test_an_adjudication_row_is_never_held_at_dispatch` |
| and worker_endstate asks no hold | kept, now "the worker's end-state judgement asks no hold" | **new** `test_the_end_state_asks_no_hold_and_the_close_names_the_digest_and_changes` (a completed, clean lane over an unblessed change ends DONE) |
| The merge refusal ladder asks the same predicate after its close records and refuses an unblessed changed closed checklist | kept verbatim | `test_the_merge_refusal_names_the_digest_and_the_changes`, `test_a_hand_close_into_any_terminal_home_is_held` |
| The pre-commit done-when-blessed step invokes the staged-close arm, which refuses an index move out of active when the index contains no binding blessing | kept verbatim | `test_the_shipped_hooks_floor_holds_an_unblessed_hand_close`, `test_the_scaffold_hooks_floor_resolves_and_passes_on_a_clean_tree` |
| Each arm names the digest and changes | kept verbatim | dispatch: `test_an_edit_with_no_verdict_holds_the_dispatch_and_the_close`; merge: `test_the_merge_refusal_names_the_digest_and_the_changes`; staged close: **new** the test above (its refusal names the digest and both checklists' changes) |
| the commit that changes Done-when text itself and test execution are not held | kept verbatim | `test_the_edit_commit_itself_is_not_held_by_the_hook`, `test_a_test_run_is_never_held` |
| On the trunk, an ordinary commit that changes a claimed specification's Done-when is judged against its parent and refuses without a binding blessing | kept verbatim | `test_a_trunk_amendment_of_a_claimed_done_when_is_held_and_one_that_changes_none_is_not`, `test_a_two_commit_landing_is_held_at_its_first_commit_until_blessed` |
| The commit-time base and its owner-ruled residues are stated by LLR-307 | kept verbatim | (a pointer to LLR-307, no obligation of this row) |
| The exemption for the editing commit applies to a non-close change on the claim's own lane; off the trunk and the claim's own lane, only a close is judged | kept verbatim | `test_a_single_checkout_on_a_branch_not_named_for_its_claim_does_not_judge_a_non_close_change`, `test_a_linked_worktree_on_the_declared_trunk_holds_an_unblessed_done_when_change` |
| rationale | unchanged (no code name) | (reason) |

**Row rule 3.** Within SR-156 ("its in-lane blessing binds the exact changed text before any subsequent build or rework dispatch, staged terminal close, or serial landing, while a review or adjudication session and the change's own commit remain unheld"): every arm and exemption is the parent's; unchanged in meaning. TC-325 against LLR-307, LLR-309, SR-156 and IF-286: the method's test names are replaced by what they assert, and the two clauses the new test drives are added; nothing states more than LLR-307 and LLR-309.

**Considered and kept.** "done-when-blessed" (the commit floor's step name, as the hook declares it; a step identifier, not a flag or a symbol); HELD, NEEDS-OPERATOR (the worker's outcome labels); LLR-307 (a row id).

**Tests added.**
- `test_the_end_state_asks_no_hold_and_the_close_names_the_digest_and_changes` (slow). Breakages: the end-state judgement asks the hold — red (HELD instead of DONE); a hold naming the digest but not the changes — red.

**Case amended.** TC-325 `method`: its 34 test names and the code name `routed_session` removed and replaced by what they assert ("dispatch applies its hold once routing has selected the session"); the end-state judgement's not holding and each hold point naming the digest and the changes stated; the dirty-completed and resumed-blocked dispatch holds stated (their tests were named only). `expected` unchanged. TC-326 not amended: its method still names twenty-one test functions, a cell the standing list does not report.

### LLR-384 (SR-156, SR-220; TC-444) — amended: detail, rationale; TC-444 amended: method, expected

Tests: `test_policy_one_home` (smoke; tagged TC-439 to TC-447 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "An id's queued spec has one lookup, which refuses when several queued specs carry the id" | kept verbatim | — |
| queued_spec in kitlib/registry.py returns the one queued spec of an id under a work folder (a queued file named for the id) | kept, now "The queued-spec lookup in the shared registry library returns ..." | `test_the_queued_spec_lookup_refuses_two_specs_of_one_id` (one queued spec returned) |
| None when none is queued | kept, "None" now "no spec" | same test (an unqueued id and a missing folder) |
| and raises a ValueError naming the count and the files when several are | kept, "a ValueError" now "a value error" (the invalid-value category, not the symbol; review round 1 restored it from "an error", section 14) | same test (the count, raised as a value error); **new** `test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it` (both file names, raised as a value error) |
| integrate's claim and its Done-when notice, handback's edge and return writes, and the consolidation close's archive plan all find the spec through it | kept, "integrate's" now "The integrator's", "handback's" now "the hand-back's" | `test_every_act_on_a_queued_spec_refuses_two_of_one_id` (the claim, an edge write, the close); **new** the test above (the Done-when notice, a return write) |
| each refuses when none is queued, in its own words | kept verbatim | `test_every_act_on_a_queued_spec_refuses_two_of_one_id` (claim, edge write, close at an unqueued id) |
| and refuses with the lookup's reason when several are, writing nothing | kept verbatim | the same test and the **new** one (each refuses with "2 queued specs carry", plans nothing; the queued folder unchanged) |
| None of the three holds a lookup of its own | kept verbatim | `test_the_queued_spec_lookup_refuses_two_specs_of_one_id` (the hand-back holds none); the doubled-id refusals of the claim and the close (a private lookup acting on the first copy would not refuse) |
| rationale "... while handback and the consolidation close acted on the first ..." | kept, "handback" now "the hand-back" | (reason) |

**Row rule 3.** Within SR-156 (exactly one work item per claim; refusals before changing state) and SR-220 (an outcome over an item no longer queued is refused, naming it): the lookup's refusal on two specs of one id, at every act that writes the spec, refuses before any write; unchanged in meaning. TC-444 against LLR-384 (its one row): each sentence added is a clause of it.

**Considered and kept.** "registry", "hand-back", "Done-when" (the shared library's role, the process's own word for a worker's return, the spec section); "work folder", "queued" (the spec folders).

**Tests added.**
- `test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it` (smoke). Breakages: the lookup's refusal names "several" instead of the files — red; the claim's Done-when notice globs for the spec itself (taking the first) — red (`DID NOT RAISE`); the hand-back's return write skipped — red.

**Case amended.** TC-444 `method` and `expected`: the code names scrubbed (`kitlib.registry.queued_spec`, `handback`, `None`; `ValueError` now "a value error", the category kept, section 14), and the clauses the new test drives stated: the refusal names both files; the claim's Done-when notice and a hand-back return write refuse the doubled id.

### LLR-385 (SR-156; TC-445) — amended: detail; TC-445 amended: method, expected

Tests: `test_policy_one_home` (smoke; tagged TC-439 to TC-447 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Which copy of a work item's spec governs is one key, which the merge slot's verdict check and the Done-when hold both read" | kept verbatim | — |
| governing_spec in kitlib/registry.py names the one copy that governs among the repo-relative paths of one work item's spec in one tree, or None when there are none | kept, now "The governing-copy key in the shared registry library ... or none when there are none" | `test_one_key_says_which_copy_of_a_spec_governs` |
| Its key: a terminal-folder copy before a claimed copy under active/ before any other; then docs/archive/work before docs/work, before neither; then the path | kept verbatim | `test_one_key_says_which_copy_of_a_spec_governs` (five pairs, both orders, and no copy) |
| agent_policy's authoritative_spec is this function | kept, now "The loop policy's authoritative-spec reader is this function" | `test_one_key_says_which_copy_of_a_spec_governs` (same answers, no former rank); **new** `test_every_caller_reads_the_governing_copy_through_the_one_key` (identity, also through the loop's shared module) |
| which the merge slot's verdict-owed check, the worker brief and review_brief call | kept, "review_brief" now "the review brief" | **new** the test above: on a claimed copy beside a closed one under docs/work (where the path order and the key disagree), the worker brief's lane read, the review brief's spec path and, on the lane's branch, the merge slot's branch read each take the closed copy |
| kitlib/done_when.py's copy reader, behind spec_at and the claim-copy read, chooses among the copies it lists with it | kept, now "the Done-when library's copy reader, behind its read of a spec at a revision and the claim-copy read, chooses ..." | `test_the_done_when_hold_reads_the_governing_copy` (the read at a revision); **new** the test above (two claim copies: the claim-copy read takes the first by path) |
| adoption_record refuses when several specs carry one id and does not ask it | kept, "adoption_record" now "The adoption record" | **new** the test above (refuses two copies naming their count; its source holds no reference to the key) |
| rationale | unchanged (no code name) | (reason) |

**Row rule 3.** Within SR-156 (the serial seam's verdict check, the Done-when blessing held at landing): which copy every one of those readers takes is one key; unchanged in meaning. TC-445 against LLR-385: each sentence added is a clause of it.

**Considered and kept.** active/, docs/archive/work, docs/work, complete, partial, cancelled, restructured (the spec folders, data paths); "registry", "adoption record" (the library's role; the adoption record is the process's own term).

**Tests added.**
- `test_every_caller_reads_the_governing_copy_through_the_one_key` (smoke). Breakages: the loop policy's reader made its own function — red (identity); the worker brief, the review brief and the merge slot's branch read each taking the first copy by path — red, each; the Done-when copy reader taking the last listed copy — red (the claim-copy read); the adoption record asking the key — red (its source); the adoption record letting two copies past its refusal — red.

**Case amended.** TC-445 `method` and `expected`: the code names scrubbed (`kitlib.registry.governing_spec`, `agent_policy.authoritative_spec`, `kitlib.done_when.spec_at`, `agent_policy`, `None`), and the clauses the new test drives stated (the reader is the key itself; the three callers; the claim-copy read; the adoption record's refusal without the key).

### LLR-386 (SR-146, SR-006; TC-446) — amended: detail, rationale; TC-446 amended: method, expected

Tests: `test_policy_one_home` (smoke; tagged TC-439 to TC-447 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "A command template has one tokenizer, which the harness's step commands and the agent launch both read" | kept verbatim | — |
| split_cmd in kitlib/config.py splits a command template into its tokens | kept, now "The command tokenizer in the shared kit library" | `test_a_command_template_has_one_tokenizer` |
| A value that parses as a JSON list is its tokens | kept verbatim | `test_a_command_template_has_one_tokenizer` (the array through the step expansion) |
| and a non-string element raises | kept verbatim | **new** `test_the_tokenizer_splits_before_substituting_and_splits_the_test_command` |
| Anything else is split quote-aware, with backslash escaping off, so a Windows path keeps its separators | kept verbatim | `test_a_command_template_has_one_tokenizer` (the Windows path and the quoted argument) |
| and with no comment character, so a # is a word | kept verbatim | `test_a_command_template_has_one_tokenizer` (# through the step expansion and the tokenizer) |
| check.py's _expand splits every stack.ini step command through it before substituting the placeholders | kept, now "The gate harness's step-command expansion splits ..." | `test_a_command_template_has_one_tokenizer` (the # and the array through the expansion); **new** the test above (a placeholder value holding a space stays one token, which only split-then-substitute gives) |
| agent_session binds it under its own name for agent command templates and the product test command | kept, now "the agent session module binds it ..." | `test_a_command_template_has_one_tokenizer` (the agent session module's name is the tokenizer); **new** the test above (the product test command: the name the loop's shared module splits it by is the tokenizer, and a declared command keeps its backslashes, quoted argument and #) |
| Neither module holds a tokenizer of its own | kept verbatim | `test_a_command_template_has_one_tokenizer` (no former tokenizer in the harness; the session module's is the one) |
| rationale: the copies disagreed (#, JSON array); "shlex's comment character"; "since configparser strips no inline comment"; "The home sits in kitlib because check.py must stay runnable on kitlib alone" | kept, "check.py" now "the gate harness", "shlex" now "the shell lexer", "configparser" now "the stack-profile parser", "kitlib" now "the shared kit library" | (reason) |

**Row rule 3.** Within SR-006 (the harness runs the declared steps) and SR-146 (the launches match their declared templates): the step command the harness runs and the template the loop launches are split one way; unchanged in meaning. TC-446 against LLR-386: each sentence added is a clause of it.

**Considered and kept.** stack.ini (a boundary file, named at the design tier); JSON, #, Windows (as words).

**Tests added.**
- `test_the_tokenizer_splits_before_substituting_and_splits_the_test_command` (smoke). Breakages: the step expansion substitutes the interpreter before it splits — red; a non-string array element stringified — red (`DID NOT RAISE`); the product test command split on whitespace — red.

**Case amended.** TC-446 `method` and `expected`: the code names scrubbed (`check.py`, `kitlib.config.split_cmd`, `split_cmd`, `agent_session`), and the clauses the new test drives stated (a placeholder value holding a space stays one token; the non-string element refused; the product test command split by the one tokenizer).

## 7. Red first: the breakage runs

The behaviour existed, so each new or newly tagged test was proved by a
byte-exact breakage of one kit file (a script, or a registry, template or
stack profile where the clause is this repository's wiring), one test node,
the file restored in the same process and its digest checked (`git status` of
the broken files empty after each run). Each ran first as its test was
written, in a private copy of the base tree, and again over a copy of the
branch tip after the commit that landed it (the tip's tree extracted by `git
archive`, so the runs read the integrated tests and the regenerated
registries, never the worktree mid-test); the second run's lines, 165, each
`1 failed`. LLR-163 adds no test (every clause was driven at the base), so it
has no line here. Four first breakages stayed green in the private copies and
were replaced, each by one that mutates the clause itself: LLR-138's (skipping
the drain on a paused stop, which the tick's own drain hid: the parked resume
is broken instead), LLR-308's (one of the parser's two line-count guards: one
replace now removes both), LLR-176's (the clip's condition broken while the
slice still cut at the same width: the cut itself is moved instead) and
LLR-208's (the explicit line-ending fold dropped, which the text read already
does: the check now compares raw bytes, both folds gone).

| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-210 | only a done consolidation's queue digest refuses | `test_a_queue_state_a_cancelled_consolidation_carries_is_not_judged_again` | `AssertionError: assert ({'title': 'adjudicate queue overlap [6e75fef6c850]: WI-001;WI-002', 'kind': 'adjudi...` | 1 failed in 4.81s |
| LLR-210 | the test-case registry dropped from the spine digest | `test_each_of_the_three_spine_registries_moves_the_spine_digest` | `assert 'dbc46d6d49d7' != 'dbc46d6d49d7'` | 1 failed in 0.52s |
| LLR-210 | a commissioning finding names one shared edge only | `test_a_commissioning_finding_names_every_shared_edge_and_the_shared_spec` | `assert 'OI-078' in 'WI-001 and WI-002 were commissioned by the same OI-077;docs/plans/a.md'` | 1 failed in 0.70s |
| LLR-210 | the census module imports the allocator | `test_the_census_module_never_reaches_back_to_the_allocator` | `assert 'intake' not in {'__future__', 'agent_common', 'check_trajectory', 'hashlib', 'intake', 'kitlib', ...}` | 1 failed in 0.64s |
| LLR-210 | the draft's scope cell drops a candidate | `test_the_minted_draft_carries_the_scope_the_digests_and_the_evidence` | `AssertionError: assert ['WI-001'] == ['WI-001', 'WI-002']` | 1 failed in 0.62s |
| LLR-210 | the module signal blind to the spec body | `test_the_module_signal_reads_the_spec_body_not_only_the_cells` | `assert False` | 1 failed in 0.60s |
| LLR-266 | the plain adapter adds a flag to a stand-in's argv | `test_claude_and_a_stand_in_launch_as_their_route_is_written` | `AssertionError: assert (['claude', '...-json'], None) == (['claude', '...-json'], None)` | 1 failed in 2.59s |
| LLR-266 | the plain adapter rewrites a stand-in's final text | `test_claude_and_a_stand_in_launch_as_their_route_is_written` | `assert '{"type": "re..._tokens": 2}}' == ' {"type": "r...okens": 2}}\n'` | 1 failed in 0.57s |
| LLR-266 | this repository's first claude route asks for plain json | `test_claude_and_a_stand_in_launch_as_their_route_is_written` | `AssertionError: assert (['claude -p --model {model} --output-format json --verbose --dangerously-skip-permi...` | 1 failed in 0.51s |
| LLR-266 | opencode's format flag appended whether or not the template carries it | `test_opencode_format_flag_is_not_doubled_when_the_template_carries_it` | `AssertionError: assert 2 == 1` | 1 failed in 0.46s |
| LLR-266 | codex reads its last-message file on a failed exit too | `test_the_final_text_is_the_failed_codex_stream_and_opencodes_last_spoken_step` | `assert 'PINEAPPLE' == '{"type":"thr...tokens":0}}\n'` | 1 failed in 0.58s |
| LLR-266 | opencode's final text is the last step, spoken or not | `test_the_final_text_is_the_failed_codex_stream_and_opencodes_last_spoken_step` | `AssertionError: assert '' == 'the answer'` | 1 failed in 0.51s |
| LLR-266 | an attached sitting given the launched runner's adapter | `test_an_attached_sitting_keeps_its_argv_as_written` | `AssertionError: assert ['codex', 'ex...message', ...] == ['codex', 'ex...--model', 'm']` | 1 failed in 0.55s |
| LLR-266 | the adapter handed the ambient environment, not the call's composed one | `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` | `assert (20000, 258400) == (15224, 258400)` | 1 failed in 3.35s |
| LLR-267 | the claude fallback reads the first iteration | `test_claude_occupancy_falls_back_to_the_results_last_iteration` | `AssertionError: assert ('s', 3, '', '') == ('s', 16, '', '')` | 1 failed in 0.52s |
| LLR-267 | a zero window divides | `test_the_percent_needs_a_used_count_and_a_positive_window` | `ZeroDivisionError: division by zero` | 1 failed in 0.60s |
| LLR-267 | the session-id column not written | `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` | `KeyError: 'session-id'` | 1 failed in 0.54s |
| LLR-267 | a qualified codex call reads the ambient home | `test_occupancy_reads_the_calls_composed_codex_home_and_no_other` | `assert (20000, 258400) == (15224, 258400)` | 1 failed in 0.51s |
| LLR-268 | the usage-scope column dropped | `test_the_record_columns_the_pinned_revision_and_the_one_builder` | `AssertionError: assert ('cli', 'semc..._tokens', ...) == ('cli', 'semc..._tokens', ...)` | 1 failed in 1.39s |
| LLR-268 | the builder counts an unreported part as zero | `test_the_record_columns_the_pinned_revision_and_the_one_builder` | `AssertionError: assert 0 == ''` | 1 failed in 0.56s |
| LLR-268 | the result's own model skipped | `test_claude_reported_model_falls_back_to_the_results_own_model` | `AssertionError: assert 'claude-match' == 'claude-own'` | 1 failed in 0.54s |
| LLR-268 | codex reads its first usage event | `test_codex_reads_its_last_usage_event_and_leaves_unreported_values_empty` | `assert 1 == 50` | 1 failed in 0.62s |
| LLR-268 | codex's unreported reasoning read as zero | `test_codex_reads_its_last_usage_event_and_leaves_unreported_values_empty` | `AssertionError: assert 0 == ''` | 1 failed in 0.67s |
| LLR-268 | codex's scope recorded as the invocation | `test_codex_reads_its_last_usage_event_and_leaves_unreported_values_empty` | `AssertionError: assert 'invocation' == 'thread'` | 1 failed in 0.54s |
| LLR-268 | opencode's cost not read | `test_opencode_cost_is_summed_from_its_steps_and_no_model_is_named` | `AssertionError: assert '' == 0.046644 ± 4.7e-08` | 1 failed in 0.57s |
| LLR-268 | codex's usage reads the environment | `test_the_usage_mapping_reads_only_the_calls_own_stream` | `assert 'environ' not in ({'getenv', 'glob', 'iterdir', 'open', 'read_bytes', 'read_text', ...}` | {'environ'}) | 1 failed in 0.57s |
| LLR-282 | the dial registered as a boolean, not text | `test_a_wrong_typed_value_is_refused_as_the_wrong_type` | `assert (['docs/process.toml [authority] decision_recording = True is not one of 'escalate-first', 'off', 'r...` | 1 failed in 0.92s |
| LLR-282 | the reader's modes a copy of the alphabet, not the record's own | `test_the_dial_alphabet_is_the_decisions_records_own` | `AssertionError: assert ('off', 'record', 'escalate-first') is ('off', 'record', 'escalate-first')` | 1 failed in 0.55s |
| LLR-282 | the dial read by a file read of its own | `test_the_dial_is_read_through_the_policy_files_one_reader` | `AssertionError: assert 'off' == 'escalate-first'` | 1 failed in 0.68s |
| LLR-284 | only the first finding of a present record printed | `test_each_finding_of_a_present_record_is_one_line_naming_its_path` | `assert 1 == 2` | 1 failed in 20.43s |
| LLR-284 | the refusal names a fixed dial, not the declared one | `test_the_missing_record_refusal_names_the_branch_and_the_dial_and_only_when_owed` | `assert ('docs/decisions/wi-401.toml' in "wi-401 closed without its decisions record (docs/decisions/wi-401....` | 1 failed in 17.07s |
| LLR-284 | an absent record refused whether or not it is owed | `test_the_missing_record_refusal_names_the_branch_and_the_dial_and_only_when_owed` | `assert "wi-401 closed without its decisions record (docs/decisions/wi-401.toml): [authority] decision_recor...` | 1 failed in 17.55s |
| LLR-284 | the record rung taken before the per-close report rung | `test_the_record_rung_follows_the_per_close_report_rung` | `assert ("wi-401 closed without its decisions record (docs/decisions/wi-401.toml): [authority] decision_reco...` | 1 failed in 16.78s |
| LLR-284 | the decisions folder off the adjudication-only surfaces | `test_an_adjudication_lane_writing_its_record_keeps_the_no_checks_scope` | `AssertionError: assert False is True` | 1 failed in 12.90s |
| LLR-284 | the build session's body carries no note | `test_a_build_session_is_handed_the_note_by_the_dial` | `AssertionError: assert (True and 'docs/decisions/wi-9-x.toml' in 'BODY')` | 1 failed in 0.87s |
| LLR-284 | the adjudication session's body carries no note | `test_an_adjudication_session_is_handed_the_note_too` | `AssertionError: assert (True and 'docs/decisions/wi-9-x.toml' in 'ADJ')` | 1 failed in 1.65s |
| LLR-284 | the review brief handed the note | `test_a_review_session_is_not_handed_the_note` | `assert ('docs/decisions' not in 'REVIEW v.md...t the merge.'` | 1 failed in 4.39s |
| LLR-284 | the dial read from a folder other than the trunk's docs | `test_a_recording_dial_refuses_a_close_without_its_record` | `AssertionError: assert ('no [product] test declaration - the required checks are undeclared' is not None an...` | 1 failed in 13.58s |
| LLR-303 | a path its tree lacks read as unreadable, not absent | `test_a_record_new_in_the_commit_owes_every_overrule_it_carries` | `assert False` | 1 failed in 5.29s |
| LLR-303 | the newly overruled ids sorted as text, not by id | `test_the_owed_citations_come_in_entry_id_order` | `AssertionError: assert ['docs/decisi...050.toml#D-9'] == ['docs/decisi...50.toml#D-10']` | 1 failed in 0.91s |
| LLR-304 | the queue reads the retired value as the operator's verdict | `test_only_the_migrator_reads_the_retired_vocabulary` | `AssertionError: assert ([] == ['D-001']` | 1 failed in 0.37s |
| LLR-304 | the comparison blind to scalar type | `test_the_re_parse_comparison_holds_types_tables_arrays_and_nan` | `assert (not True)` | 1 failed in 0.38s |
| LLR-304 | a non-decision table header does not end the entry | `test_the_migrator_rewrites_only_inside_a_decision_table` | `ValueError: the rewrite's re-parse differs from the record in more than the verdict keys (a retired key the...` | 1 failed in 0.40s |
| LLR-304 | a dropped line's comment loses its indent | `test_the_migrator_keeps_a_dropped_lines_comment_at_its_indent` | `assert ('high_risk =...aiting\n', []) == ('high_risk =...aiting\n', [])` | 1 failed in 0.36s |
| LLR-304 | the records visited in reverse path order | `test_the_migrator_cli_visits_the_records_in_path_order` | `AssertionError: assert ['c.toml', 'b.toml', 'a.toml'] == ['a.toml', 'b.toml', 'c.toml']` | 1 failed in 0.70s |
| LLR-370 | dup: first row of a duplicated id kept | `test_a_duplicated_id_is_read_once_and_its_last_row_wins` | `AssertionError: assert [] == ['OI-5']` | 1 failed in 1.66s |
| LLR-370 | order: findings sorted by the id's spelling | `test_the_findings_come_in_id_order_by_number` | `AssertionError: assert ['OI-10', 'OI-9'] == ['OI-9', 'OI-10']` | 1 failed in 0.81s |
| LLR-370 | order: findings in registry order | `test_the_findings_come_in_id_order_by_number` | `AssertionError: assert ['OI-10', 'OI-9'] == ['OI-9', 'OI-10']` | 1 failed in 0.36s |
| LLR-370 | renders nothing: the ruled-cover run falls through to the render | `test_the_report_renders_nothing` | `AssertionError: assert not True` | 1 failed in 0.48s |
| LLR-278 | base side: the ledger reader judges only the head side | `test_an_unparseable_act_ledger_at_the_base_is_refused_by_name` | `TypeError: 'NoneType' object is not iterable` | 1 failed in 18.98s |
| LLR-278 | base side: the refusal names the head for either side | `test_an_unparseable_act_ledger_at_the_base_is_refused_by_name` | `assert 'does not parse at dded32a11873a229fdf1632de23728d434bd2092' in 'the act ledger docs/archive/last_ac...` | 1 failed in 12.38s |
| LLR-278 | order: the first-acceptance judgement answers before the re-acceptance scope | `test_the_reacceptance_scope_is_judged_before_the_first_acceptance` | `assert ("first-acceptance adjudication exceeds the acceptance act recorded on its 'Adjudicates' row: the me...` | 1 failed in 104.64s (0:01:44) |
| LLR-278 | two single-kind rows: a single-kind row scopes nothing | `test_two_single_kind_rows_acting_in_two_registries_merge` | `assert (None)` | 1 failed in 89.13s (0:01:29) |
| LLR-278 | born-accepted: a row absent at the base is never an act | `test_a_lane_that_mints_a_row_born_accepted_is_refused` | `AssertionError: assert 'SR-002 was minted born Accepted' in 'no [product] test declaration - the required c...` | 1 failed in 27.76s |
| LLR-037 | the per-phase template seam ignores the map (always the default) | `test_a_mapped_phase_runs_its_own_template_and_not_the_default` | `assert (0, 1) == (1, 0)` | 1 failed in 23.38s |
| LLR-037 | the seam misses a mapped phase (fallback only) | `test_session_template_seam` | `AssertionError: assert 'agent --default' == 'agent --review'` | 1 failed in 2.86s |
| LLR-037 | the map parse stops splitting on ';' | `test_a_template_carrying_a_comma_or_semicolon_does_not_parse` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.56s |
| LLR-037 | the map parse stops splitting on a bare ',' | `test_a_template_carrying_a_comma_or_semicolon_does_not_parse` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.62s |
| LLR-037 | the command map is not parsed at preflight (taken empty) | `test_cmd_map_entry_that_does_not_parse_fails_preflight` | `assert 0 == 2` | 1 failed in 13.43s |
| LLR-061 | the predecessor context is dropped from the prompt | `test_the_worker_prompt_carries_predecessors_the_branch_diff_and_rework` | `AssertionError: assert '  - WI-004 [done] the groundwork' in 'You are a worker session for a CLAIMED work i...` | 1 failed in 3.16s |
| LLR-061 | the branch diff is dropped from the prompt | `test_the_worker_prompt_carries_predecessors_the_branch_diff_and_rework` | `AssertionError: assert ('earlier work on the branch' in 'You are a worker session for a CLAIMED work item (...` | 1 failed in 3.78s |
| LLR-061 | the rework finding is dropped from the prompt | `test_the_worker_prompt_carries_predecessors_the_branch_diff_and_rework` | `AssertionError: assert ('REWORK FINDING' in 'You are a worker session for a CLAIMED work item (project-traj...` | 1 failed in 5.19s |
| LLR-315 | the reviewer's-text delimiter label is dropped | `test_each_finding_and_its_position_sit_between_labelled_delimiters` | `assert "=== FINDING F1 (the position is held by the builder) ===\n--- as the reviewer wrote it ---\n- [MAJO...` | 1 failed in 5.06s |
| LLR-315 | the position's delimiter stops naming who holds it | `test_each_finding_and_its_position_sit_between_labelled_delimiters` | `assert "=== FINDING F1 (the position is held by the builder) ===\n--- as the reviewer wrote it ---\n- [MAJO...` | 1 failed in 5.91s |
| LLR-315 | the range check admits any ref git resolves, not only hexadecimal ids | `test_a_range_git_resolves_but_not_hexadecimal_refuses_the_brief` | `assert ('You are an INDEPENDENT adjudicator launched by the coordinator. A review of a lane raised the find...` | 1 failed in 4.96s |
| LLR-315 | the fill stops being strict (a hole fills empty) | `test_a_dispute_brief_filled_in_part_is_refused` | `assert ('You are an INDEPENDENT adjudicator launched by the coordinator. A review of a lane raised the find...` | 1 failed in 4.04s |
| LLR-317 | the wrap-up exception reads the lane's own checkout, not the primary | `test_the_wrap_up_exception_reads_the_primary_checkouts_claim` | `Failed: DID NOT RAISE BlackoutRefused` | 1 failed in 1.58s |
| LLR-317 | the command is built before the window is read | `test_a_refused_call_builds_and_accounts_nothing` | `AssertionError: assert ([('claude -p... '')], {}, []) == ([], {}, [])` | 1 failed in 0.89s |
| LLR-317 | the call is accounted before the window is read | `test_a_refused_call_builds_and_accounts_nothing` | `AssertionError: assert ([], {'invoca... '', ...}, []) == ([], {}, [])` | 1 failed in 1.30s |
| LLR-317 | the call is accounted before the window is read (so it is recorded) | `test_a_refused_call_records_nothing` | `AssertionError: assert ([] == []` | 1 failed in 0.74s |
| LLR-318 | the pre-session wait runs outside the window too | `test_the_loops_pre_session_wait_returns_at_once_outside_the_window` | `AssertionError: assert [(0, '12:00-1...19:00', None)] == []` | 1 failed in 1.43s |
| LLR-318 | the pre-session wait overshoots the exclusive end by a minute | `test_the_loops_pre_session_wait_asks_the_window_function` | `AssertionError: assert [(18060, '12:..., 13, 19, 0))] == [(18000, '12:..., 13, 19, 0))]` | 1 failed in 0.68s |
| LLR-319 | the claim refusal stops naming the window's end | `test_the_dispatchers_claim_is_refused_inside_the_window` | `AssertionError: assert 'open until 2026-07-13 19:00 UTC' in 'integrate: REFUSED - coordinator guard: the bl...` | 1 failed in 2.24s |
| LLR-319 | the dispatcher keeps holding after the window | `test_the_dispatcher_polls_normally_again_after_the_window` | `AssertionError: assert True is False` | 1 failed in 1.39s |
| LLR-060 | the shipped-file inventory carries a retired pointer | `test_no_retired_pointer_ships_and_the_upgrade_recipe_deletes_both` | `AssertionError: assert 'docs/next-wi' not in {'.gitattributes', '.githooks/commit-msg', '.githooks/kit-pyth...` | 1 failed in 0.54s |
| LLR-060 | the upgrade recipe's deletion step stops naming the two pointers | `test_no_retired_pointer_ships_and_the_upgrade_recipe_deletes_both` | `AssertionError: assert 'docs/next-wi' in 'delete local reliance on the retired surfaces —\n'AGENT_JOBS', 'd...` | 1 failed in 0.34s |
| LLR-152 | an unreadable claimed frontmatter takes the no-checks arm | `test_an_unreadable_claimed_frontmatter_runs_the_checks` | `assert (True, None, None) == (False, None, None)` | 1 failed in 28.20s |
| LLR-152 | the scheduler's row load carries the checks-stage key | `test_a_checks_stage_key_never_reaches_the_scheduler` | `AssertionError: assert {'title': 'x'...eds': [], ...} == {'title': 'x'...eds': [], ...}` | 1 failed in 1.39s |
| LLR-177 | the GitHub token shape is no longer redacted | `test_session_log_redacts_github_and_slack_shapes_counting_both_paths` | `assert [1, 0, 0] == [0, 0, 0]` | 1 failed in 0.40s |
| LLR-177 | the fine-grained GitHub token (PAT) shape is no longer redacted | `test_session_log_redacts_github_and_slack_shapes_counting_both_paths` | `assert [0, 1, 0] == [0, 0, 0]` | 1 failed in 0.35s |
| LLR-177 | the Slack token shape is no longer redacted | `test_session_log_redacts_github_and_slack_shapes_counting_both_paths` | `assert [0, 0, 1] == [0, 0, 0]` | 1 failed in 0.43s |
| LLR-177 | the count line stops summing the transcript's and the header's findings | `test_session_log_redacts_github_and_slack_shapes_counting_both_paths` | `AssertionError: assert '# redacted: 3 credential-shaped token(s)' in '# agent session log — written by scri...` | 1 failed in 0.41s |
| LLR-177 | the redactor gains a catch-all for an unknown token shape | `test_session_log_passes_an_unknown_token_shape_through` | `AssertionError: assert ('tok_live_EEEEEEEEEEEEEEEEEEEEEEEEEEEEEE' in '# agent session log — written by scri...` | 1 failed in 0.34s |
| LLR-177 | the raw stream is redacted too (the untracked half loses the value) | `test_the_raw_stream_keeps_its_text_only_in_the_ignored_run_logs` | `AssertionError: assert '<the fake key-shaped value>' in 'leaked [REDACTED]\n'` | 1 failed in 0.80s |
| LLR-177 | the loop's raw dir moves off out/run-logs | `test_the_raw_stream_keeps_its_text_only_in_the_ignored_run_logs` | `assert 'raw_dir=root / "out" / "run-logs"' in '#!/usr/bin/env python3\n"""Headless session engine: one clai...` | 1 failed in 0.69s |
| LLR-177 | the shipped ignore file stops excluding out/run-logs/ | `test_the_raw_stream_keeps_its_text_only_in_the_ignored_run_logs` | `AssertionError: assert 'out/run-logs/' in ['# Local environment + tool caches (Python reference stack — ext...` | 1 failed in 1.20s |
| LLR-177 | the redaction set gains a privacy-gate identity class (email) | `test_the_redaction_set_is_the_shared_tables_redact_side_and_no_more` | `AssertionError: assert (re.compile('...]{20,}'), ...) == (re.compile('...]{20,}'), ...)` | 1 failed in 0.41s |
| LLR-208 | the finding count is not the round file's | `test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict` | `assert ['/ 3` | REVIE...ef5678.md` |'] == ['| 3 | REVIE...ef5678.md` |'] | 1 failed in 5.29s |
| LLR-208 | the verdict word is not parsed | `test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict` | `assert ['/ 3` | REVIE...ef5678.md` |'] == ['| 3 | REVIE...ef5678.md` |'] | 1 failed in 0.51s |
| LLR-208 | the table gains a governing column | `test_each_rollup_row_states_one_round_files_facts_and_no_governing_verdict` | `AssertionError: assert '/ #` | phase | reviewed | verdict | findings | file |' in ['<!-- GENERATED by scripts/gen_verdict_rollup.py — do not hand-edit.', '     Declared in docs/stack.ini [gener | 1 failed in 0.57s |
| LLR-208 | the check compares the rollup's raw bytes, CRLF kept | `test_a_crlf_checkout_of_a_fresh_rollup_is_not_stale` | `AssertionError: assert 1 == 0` | 1 failed in 0.95s |
| LLR-208 | the rollup's skip notice no longer says why | `test_regen_skips_the_verdict_rollup_naming_why_where_no_review_exists` | `assert 'skipping verdict-rollup (docs/reviews/ absent).' in 'trunk_step: regen — skipping okf (neither docs...` | 1 failed in 0.55s |
| LLR-208 | the check arm writes (and prunes) before it answers | `test_the_check_arm_never_writes` | `AssertionError: assert 0 == 1` | 1 failed in 0.92s |
| LLR-174 | plain-text arm reads a clean exit as a throttle | `test_a_plain_text_throttle_is_read_only_on_a_nonzero_exit` | `assert '3:45pm' is None` | 1 failed in 3.77s |
| LLR-174 | the wait ceiling defaults to 600, not 0 | `test_the_two_wait_dials_are_declared_flags_defaulting_to_0_and_3600` | `AssertionError: assert 600 == 0` | 1 failed in 0.68s |
| LLR-174 | the fallback defaults to 1800, not 3600 | `test_the_two_wait_dials_are_declared_flags_defaulting_to_0_and_3600` | `AssertionError: assert 1800 == 3600` | 1 failed in 0.53s |
| LLR-174 | a reset exactly on the ceiling is abandoned (<= to <) | `test_a_reset_landing_EXACTLY_on_the_ceiling_is_slept_not_abandoned` | `assert 5 == 0` | 1 failed in 14.43s |
| LLR-174 | a reset one second past the ceiling is slept | `test_a_reset_ONE_SECOND_past_the_ceiling_abandons_the_run` | `assert 0 == 5` | 1 failed in 13.75s |
| LLR-175 | a napped throttle counts toward the stall guard | `test_a_napped_throttle_never_counts_and_the_stall_banner_points_at_the_log` | `assert 2 == 3` | 1 failed in 23.34s |
| LLR-175 | the STALL banner no longer points at the latest log | `test_a_napped_throttle_never_counts_and_the_stall_banner_points_at_the_log` | `assert None` | 1 failed in 24.09s |
| LLR-154 | the slot swallows a refused post-merge mint | `test_a_refused_post_merge_mint_stops_the_slot_and_the_merge_stands` | `assert (None)` | 1 failed in 51.15s |
| LLR-154 | the intake is handed the merge head as its pre-merge head | `test_a_refused_post_merge_mint_stops_the_slot_and_the_merge_stands` | `AssertionError: assert 'intake.py sweep --before 091b557fdf1010a819a482e26926ba5436e05a09 --after 26d55d355...` | 1 failed in 41.40s |
| LLR-154 | the planned scope drops the id watermark | `test_the_post_merge_mint_plans_its_commit_scope_before_any_write` | `assert ['docs/work/'] == ['docs/work/'...id-watermark']` | 1 failed in 7.38s |
| LLR-154 | the planned scope never takes the open-items registry | `test_the_post_merge_mint_plans_its_commit_scope_before_any_write` | `assert ['docs/work/'...id-watermark'] == ['docs/work/'...n-items.toml']` | 1 failed in 5.33s |
| LLR-154 | the archive moves are planned from no absorbed ids | `test_the_post_merge_mint_plans_its_commit_scope_before_any_write` | `assert ['docs/work/'...id-watermark'] == ['docs/work/'...01-widget.md']` | 1 failed in 4.68s |
| LLR-154 | the commit drops one path the mint changed | `test_the_post_merge_mint_commits_its_scope_and_the_regeneration_only` | `assert 'PROJECT_STATE.html' in {'docs/okf/system-requirements/SR-001.md'}` | 1 failed in 41.62s |
| LLR-154 | the regeneration's writes leave the commit scope | `test_the_post_merge_mint_commits_its_scope_and_the_regeneration_only` | `assert 'PROJECT_STATE.html' in set()` | 1 failed in 37.14s |
| LLR-176 | the planning surface names the activity log | `test_the_activity_log_is_named_by_no_composer_of_a_judged_brief` | `assert not ['docs/log.md']` | 1 failed in 0.61s |
| LLR-176 | the adjudication evidence reads commit bodies | `test_the_adjudication_evidence_is_one_line_logs_and_name_status_only` | `AssertionError: assert [('log', '--f..., 'aaa..bbb')] == [('log', '--o..., 'aaa..bbb')]` | 1 failed in 0.48s |
| LLR-176 | the predecessor Deliverable is cut at 250, not 200 | `test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps` | `AssertionError: assert ((('d' * 200) + '…') in 'You are a worker session for a CLAIMED work item (project-t...` | 1 failed in 0.44s |
| LLR-176 | the branch log clip moves to 40 lines | `test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps` | `AssertionError: assert ('c29 subject' in 'You are a worker session for a CLAIMED work item (project-traject...` | 1 failed in 0.57s |
| LLR-176 | the name-status clip moves to 90 lines | `test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps` | `AssertionError: assert ('f59.py' in 'You are a worker session for a CLAIMED work item (project-trajectory/s...` | 1 failed in 0.42s |
| LLR-176 | the critique brief's recipe reads Method, not Parameters | `test_the_critique_brief_embeds_intent_recipe_and_rubric` | `assert 'TC-RECIPE' in '### SR-001 — Adder\nIntent (requirement): SR-INTENT\nIntent (rationale / SN link): S...` | 1 failed in 0.49s |
| LLR-176 | the critique brief drops the rubric files | `test_the_critique_brief_embeds_intent_recipe_and_rubric` | `assert 'RUBRIC-BODY' in '### SR-001 — Adder\nIntent (requirement): SR-INTENT\nIntent (rationale / SN link):...` | 1 failed in 0.37s |
| LLR-196 | pace derived as turns per API second | `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` | `assert ['90', '60', ... '0.1', '20k'] == ['90', '60', ...'15.0', '20k']` | 1 failed in 0.38s |
| LLR-196 | context per turn off by ten | `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` | `assert ['90', '60', ...15.0', '200k'] == ['90', '60', ...'15.0', '20k']` | 1 failed in 0.48s |
| LLR-196 | the index folds only the first session | `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` | `assert 1 == 2` | 1 failed in 0.71s |
| LLR-196 | the cache-create header is not written | `test_the_index_folds_each_session_log_into_one_row_with_its_derived_pace` | `assert '# cache-create: 9000\n' in '# agent session log — written by scripts/agent_common.py\n# session: 00...` | 1 failed in 0.44s |
| LLR-248 | a re-claim met while the window is closed re-opens it | `test_a_reclaim_met_while_the_window_is_closed_changes_nothing` | `assert "wi-401 holds 0ac879cfb6 - commit 'reclaim: wi-401 (attended)' carries no Loop-Session trailer - a c...` | 1 failed in 15.12s |
| LLR-248 | the commit helper drops the trailer | `test_the_claim_and_the_mint_take_their_trailer_from_the_one_commit_helper` | `AssertionError: assert None == '20260926T101500Z-a1b2c3'` | 1 failed in 16.88s |
| LLR-045 | the round brief records the short reviewed sha as given | `test_the_round_brief_expands_a_short_reviewed_sha_before_it_records` | `AssertionError: assert 'full 6a22804...dd5e..a505223' == 'full 6a22804...564e46ad4a2b2'` | 1 failed in 4.53s |
| LLR-045 | the full-lane brief carries the attended recording fact | `test_the_loop_full_lane_brief_is_strict_and_leaves_the_recording_to_its_reviewer` | `AssertionError: assert '- The launc...the verdict.' not in 'You are an ...the verdict.'` | 1 failed in 0.78s |
| LLR-045 | the full-lane brief sends an override unfilled | `test_the_loop_full_lane_brief_is_strict_and_leaves_the_recording_to_its_reviewer` | `Failed: DID NOT RAISE PromptError` | 1 failed in 0.70s |
| LLR-045 | the wired phase override is ignored | `test_prompt_map_slots_a_custom_reviewer_template` | `assert 'CUSTOM-REVIEW-MARKER' in "=== builda ===\nYou are a worker session for a CLAIMED work item (project...` | 1 failed in 18.15s |
| LLR-045 | the shipped reviewer text is read through the process-lifetime cache | `test_an_edited_shipped_reviewer_template_reaches_the_next_rounds_brief` | `assert 'eab588203c006329f5b0450130a32c3b41449bc7410b7248a6835af24e1f6908' != 'eab588203c006329f5b0450130a32...` | 1 failed in 1.45s |
| LLR-045 | the round's templates are not resolved once at the draw | `test_a_review_rounds_brief_and_identity_share_one_template_read` | `KeyError: 'REVIEW-A'` | 1 failed in 0.59s |
| LLR-045 | the full brief drops the draw-settled keep stage | `test_only_a_full_round_drawn_under_the_final_stage_records_the_final_kind` | `AssertionError: assert 'full 6a22804...564e46ad4a2b2' == 'final 6a2280...564e46ad4a2b2'` | 1 failed in 3.68s |
| LLR-045 | a surviving owed marker schedules the declared round over complete evidence | `test_a_stale_owed_marker_over_served_evidence_redraws_nothing` | `assert ['REVIEW-A', 'REVIEW-B'] == []` | 1 failed in 9.37s |
| LLR-138 | the tracked pause drops its since stamp | `test_tracked_pause_reads_reason_and_since` | `AssertionError: assert {'reason': 'd..., 'since': ''} == {'reason': 'd... '2026-07-29'}` | 1 failed in 0.41s |
| LLR-138 | a malformed pause file reads as no pause | `test_tracked_pause_fails_closed_on_malformation` | `AssertionError: assert None == {'reason': '<malformed docs/work/pause — fix or delete it>', 'since': ''}` | 1 failed in 0.26s |
| LLR-138 | the pause no longer stops the claim | `test_drive_pause_appearing_mid_run_stops_the_next_claim` | `assert 1 == 8` | 1 failed in 11.06s |
| LLR-138 | a pause stops the resume of a parked lane in flight | `test_a_fresh_launch_under_a_pause_resumes_the_lane_in_flight` | `assert [] == [('wi-402', 'WI-402')]` | 1 failed in 2.87s |
| LLR-150 | the lane builds its own worktree path | `test_a_lane_finds_its_worktree_through_the_integrators_one_home` | `AssertionError: assert (WindowsPath(...i-401'), None) == (WindowsPath(...-home'), None)` | 1 failed in 0.43s |
| LLR-150 | the worker argv drops the tier-map dial | `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials` | `assert None == 'BUILD=strong'` | 1 failed in 0.43s |
| LLR-150 | the dispatcher's own launch blocks on the worker | `test_the_dispatchers_launch_spawns_and_the_blocking_form_is_a_declared_seam` | `assert False` | 1 failed in 0.50s |
| LLR-150 | the blocking form returns without waiting | `test_the_dispatchers_launch_spawns_and_the_blocking_form_is_a_declared_seam` | `AssertionError: assert 0 == 5` | 1 failed in 0.51s |
| LLR-150 | a kit caller of the blocking form appears | `test_the_dispatchers_launch_spawns_and_the_blocking_form_is_a_declared_seam` | `AssertionError: assert ['dispatch.py'] == []` | 1 failed in 0.53s |
| LLR-150 | the refresh launches the gate harness instead of the station refresh | `test_the_station_refresh_is_the_lanes_own_subprocess` | `AssertionError: assert 'D:\\rt1028\\...pts\\check.py' == 'D:\\rt1028\\...\integrate.py'` | 1 failed in 0.49s |
| LLR-150 | the refresh runs under this process's interpreter, not the harness's | `test_the_station_refresh_is_the_lanes_own_subprocess` | `AssertionError: assert 'D:\\ai-templ...s\\python.exe' == 'HARNESS-PY'` | 1 failed in 0.49s |
| LLR-150 | the lane writes a state file | `test_the_lane_mechanics_write_no_state_file_and_open_no_back_channel` | `AssertionError: assert not ({'Path', 'Popen', 'ensure_worktree', 'format', 'harness_python', 'lane_worktree...` | 1 failed in 0.48s |
| LLR-295 | an assumption-only case outside the act's scope is rendered | `test_first_acceptance_takes_the_sr_chains_intersection_for_a_case` | `AssertionError: assert 'TC TC-279 [' not in 'You are an ...the verdict.'` | 1 failed in 0.50s |
| LLR-295 | the declared authority is not asked | `test_first_acceptance_takes_the_sr_chains_intersection_for_a_case` | `assert ('You are an INDEPENDENT adjudicator launched by the unattended coordinator, wearing a DIFFERENT hat...` | 1 failed in 0.43s |
| LLR-295 | an accepted case reads as Drafted | `test_first_acceptance_takes_the_sr_chains_intersection_for_a_case` | `assert ('You are an INDEPENDENT adjudicator launched by the unattended coordinator, wearing a DIFFERENT hat...` | 1 failed in 0.43s |
| LLR-295 | the act also takes the assumption registry | `test_first_acceptance_derives_the_test_token_and_never_the_assumption` | `AssertionError: assert {'docs/test/t...A-011': True}} == {'docs/test/t...C-279': True}}` | 1 failed in 0.37s |
| LLR-295 | the case's registry token is not derived | `test_first_acceptance_derives_the_test_token_and_never_the_assumption` | `AssertionError: assert {} == {'docs/test/t...C-279': True}}` | 1 failed in 0.37s |
| LLR-308 | a done-when row naming two work items is briefed on the first | `test_the_done_when_brief_takes_one_item_and_reads_its_claim_at_the_lanes_base` | `assert ("You are an INDEPENDENT adjudicator launched by the coordinator, wearing a DIFFERENT hat from the l...` | 1 failed in 3.07s |
| LLR-308 | an active claim is read at HEAD, not at the lane's base | `test_the_done_when_brief_takes_one_item_and_reads_its_claim_at_the_lanes_base` | `assert "the done-when brief cannot be filled: WI-007's Done-when at HEAD is the claimed one (ticks and evid...` | 1 failed in 2.69s |
| LLR-308 | SUCCESSOR leaves the done-when outcomes | `test_the_done_when_grammar_takes_each_outcome_on_exactly_one_line` | `assert 'D:\\rt1028\\s5\\bt_finF2\\test_the_done_when_grammar_tak0\\v.md says 'DONE-WHEN: SUCCESSOR' - its l...` | 1 failed in 0.60s |
| LLR-308 | a second complete done-when line is accepted (both line-count guards off: the one-line reader and the keyword count) | `test_the_done_when_grammar_takes_each_outcome_on_exactly_one_line` | `AssertionError: assert None` | 1 failed in 0.51s |
| LLR-308 | a context of exactly the limit is clipped | `test_a_context_of_exactly_the_limit_is_briefed_whole` | `assert ('line 120\n' in "You are an INDEPENDENT adjudicator launched by the coordinator, wearing a DIFFEREN...` | 1 failed in 3.74s |
| LLR-309 | the end state asks the Done-when hold | `test_the_end_state_asks_no_hold_and_the_close_names_the_digest_and_changes` | `assert ((7, 'HELD', "WI-007: its Done-when differs from the claimed one and no verdict or operator ruling b...` | 1 failed in 3.51s |
| LLR-309 | a hold names the digest but not the changes | `test_the_end_state_asks_no_hold_and_the_close_names_the_digest_and_changes` | `assert ('60 fps' in 'WI-007: its Done-when differs from the claimed one and no verdict or operator ruling b...` | 1 failed in 3.67s |
| LLR-384 | the lookup's refusal names the count but not the files | `test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it` | `AssertionError: assert 'WI-401-x.md, WI-401-y.md' in '2 queued specs carry WI-401 (several) - exactly one i...` | 1 failed in 0.65s |
| LLR-384 | the claim's Done-when notice globs for the spec itself | `test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.55s |
| LLR-384 | the handback return write is skipped | `test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it` | `TypeError: argument of type 'NoneType' is not iterable` | 1 failed in 0.53s |
| LLR-385 | the policy module ranks copies itself | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `assert <function <lambda> at 0x0000026F4FF00FE0> is <function governing_spec at 0x0000026F4F03A020>` | 1 failed in 0.53s |
| LLR-385 | the worker brief takes the first copy by path | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `AssertionError: assert 'docs/work/ac...1/WI-1-a.md\n' == 'docs/work/co...e/WI-1-a.md\n'` | 1 failed in 0.54s |
| LLR-385 | the review brief takes the first copy by path | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `AssertionError: assert 'docs/work/ac...e-1/WI-1-a.md' == 'docs/work/complete/WI-1-a.md'` | 1 failed in 0.53s |
| LLR-385 | the merge slot's verdict-owed read takes the first copy by path | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `AssertionError: assert 'docs/work/ac...e-1/WI-1-a.md' == 'docs/work/complete/WI-1-a.md'` | 1 failed in 1.53s |
| LLR-385 | the Done-when copy reader takes the last listed copy | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `AssertionError: assert ('docs/work/a...b.md\n', None) == ('docs/work/a...a.md\n', None)` | 1 failed in 1.53s |
| LLR-385 | the adoption record asks the key instead of refusing several | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `AssertionError: assert ('governing_spec' not in '#!/usr/bin/...it(main())\n'` | 1 failed in 1.60s |
| LLR-385 | the adoption record takes several copies past its refusal | `test_every_caller_reads_the_governing_copy_through_the_one_key` | `AssertionError: Regex pattern did not match.` | 1 failed in 1.56s |
| LLR-386 | the step expansion substitutes before it splits | `test_the_tokenizer_splits_before_substituting_and_splits_the_test_command` | `AssertionError: assert ['C:/Program'...-m', 'pytest'] == ['C:/Program ...-m', 'pytest']` | 1 failed in 0.59s |
| LLR-386 | a non-string array element is stringified | `test_the_tokenizer_splits_before_substituting_and_splits_the_test_command` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.62s |
| LLR-386 | the product test command is split on whitespace | `test_the_tokenizer_splits_before_substituting_and_splits_the_test_command` | `assert ['python3', '..., '#', 'fast'] == ['python3', '..., '#', 'fast']` | 1 failed in 0.60s |
<!-- fig: cmd="python D:/rt1028/s5/breakage.py D:/rt1028/s5/break_F1.json (and _F2 to _F5), each in a copy of the tip" rev="5bae78b0e (F1, F3, F4, F5); 56149fda8 (F2)" -->

## 8. The held rows: a clause the code does not do (for the coordinator's ruling)

The brief: where the code does not do what a clause says, hold the row and
report it, never cut it. Each row below is left exactly as accepted, so it
stays on the standing list and owes nothing yet. Each has a drafted rewrite
outside the repository (the code names scrubbed, every other word kept, the
stale clause kept as written), and the tests its other undriven clauses need,
each with its breakage run red in a private copy of the tree (scratch,
outside the repository: `D:/rt1028/s5/audit/LLR-NNN.draft.json`, `.test.py`,
`.draft.break.json` and `.draft.break.out.txt`, with this evidence in
`.stop.md`). No drafted test landed: each waits for its row's ruling, as
slices 3 and 4's did. Each proposal below is a meaning change the sitting
would judge, or a code change; the call is the coordinator's or the
operator's.

*Ruled 2026-12-05: each row is now corrected to the code (LLR-143's size
comparison dropped, LLR-164 to option (a)), its drafted tests landed; section
13. The entries below are the evidence as it stood when the rows were held.*

In brief:

| Row | The clause | What the code does | Proposed |
|---|---|---|---|
| LLR-132 (SR-155; TC-098) | a PAGE is handled "at both the dispatcher disposition and the --dual-plan single-shot round" | the page-action map has one caller, the dual-plan single-shot round; the dispatcher's arm retired with the serial driver | the one entry (TC-098, shared with LLR-096, amended with it) |
| LLR-143 (SR-026; TC-137) | rationale: "the driver is ~400 lines of composition against the 4,042-line dispatcher it replaces" | the dispatcher is 1,605 lines and its lane launcher 171 | drop the size comparison, or date it ("was ... replaced") |
| LLR-144 (SR-144; TC-138) | the outcome is read off the directory, "any open folder=handback" | an open folder names no outcome and the merge refuses it; partial/ is the third outcome | complete/, cancelled/, partial/; an open folder refused |
| LLR-149 (SR-148; TC-143) | acceptance/gate rows "surface under attended" | the retired level; the table keys on whether the tier is operator-held | "surface on an operator-held tier" (TC-143's method follows) |
| LLR-153 (SR-174, SR-228; TC-147) | trigger (b): "a merged spec carrying ## Handback", outcomes including re-queue | keyed on an early close's immutable report; re-queue retired with LLR-161; a complete close spot-checked | the trigger key and the outcome list as they ship (B6's label untouched) |
| LLR-161 (SR-144; TC-156, TC-331) | the disposition titled on the report PATH and nothing else, LOUD when a terminal spec has no report | a cancelled close with no report is titled on its spec path, quietly; only a partial close is loud | the report-less cancelled arm stated (SR-144's acceptance reads the same way: the coordinator's) |
| LLR-164 (SR-146; TC-192) | "the trunk lane owns it and a work branch never commits it" | the catalogue's step is not trunk-only; a work branch regenerates and commits it (this branch did, twice) | (a) the clause narrowed to what the declaration does, or (b) the code joins it to the trunk-only set |
| LLR-182 (SR-144; TC-177) | the outcome vocabulary "imports nothing" | it imports one helper of its own package (since WI-821) | "nothing outside the standard library and its own package" |
| LLR-188 (SR-148; TC-183) | the evidence-gap census "names a test case that is not accepted" | Drafted and Founded are exempt too, so the census is dead in a conformant repository (LLR-159's question, WI-1104's) | the exempt set stated, or the clause folded into WI-1104's re-cut |
| LLR-189 (SR-144; TC-184) | the frontmatter parse "calls the TOML reader directly" | it calls the package's own TOML helper (WI-821) | "calls the package's own TOML reader" (one ruling with LLR-182) |

### LLR-132 (SR-155; TC-098) — HELD: the dispatcher's PAGE arm no longer exists

**The clause.** Detail: "Applies the declared level's continuation semantics to a PAGE at both the dispatcher disposition and the --dual-plan single-shot round".

**The evidence in the code.**
- The page-action map has one caller: the dual-plan entry of the worker loop, `project-trajectory/scripts/agent_loop.py:3943` (`_dual_plan_entry`). `grep -n "page_action\|PAGE" project-trajectory/scripts/dispatch.py` finds nothing; `plan_round.page_action` is called nowhere else (`plan_round.py:323`, its definition; `plan_runner.py:337`, a docstring).
- The dispatcher does not run a dual-plan round: `agent_loop.py:3489-3490` ("The WI-209 serial dual-plan quiet-park guard retired with the serial driver, WI-210: a dual row runs through --dual-plan"), and the module docstring of `tests/test_dual_plan_round.py:10-13` says the dispatcher's frontier auto-dispatch tests "died with it".
- TC-098's four tests all drive the single-shot entry (`run_dualplan`, `tests/test_dual_plan_round.py:182`); none drives a dispatcher disposition. TC-098's own method ("at both the dispatcher and the --dual-plan single-shot entry") carries the same stale arm, and also names the dispatcher's SELECT, regeneration-failure and salvage cases, which are LLR-096's.

**Proposed.** "Applies the declared level's continuation semantics to a PAGE at the dual-plan single-shot round, the one entry that runs a round (the dispatcher's arm retired with the serial driver): ..." — a MEANING change (one entry, not two), the coordinator's to rule. SR-155's acceptance ("PAGE preserves the round's evidence and maps through the declared acceptance level") names no entry, so it is not touched. TC-098 is then amended with LLR-096's text, which shares it (its method's dispatcher arm and its code names, the keep-going key and the flag, scrubbed then). Until then the row stays as accepted.

**Draft.** `LLR-132.draft.json`: the code names scrubbed (the page-action call and its two arguments in words, `bool(None)` as "its bare truth value", the flag as "the dual-plan single-shot round"), the stale arm kept as written. No case amendment drafted (TC-098 is shared with LLR-096, outside this slice).

**Other clauses.**
- "an operator-held tier pages, a loop-held one STALLs" and "the operator-held cell exits NEEDS-OPERATOR and a loop-held one exits STALL with no human gate": `test_arbiter_disagreement_pages` (exit 7), `test_arbiter_disagreement_on_a_loop_held_tier_stalls_not_pages` and `test_arbiter_disagreement_with_keep_nondependent_stalls_not_pages` (exit 4, the loop-held and the keep-going actions).
- "the four cells": `tests/test_plan_round.py::test_page_action_maps_the_acceptance_level_and_fails_safe` drives all four, but it is tagged TC-070, not TC-098.
- UNDRIVEN, drafted (`LLR-132.test.py`, red by `LLR-132.draft.break.json`, outputs in `.draft.break.out.txt`):
  - "`None` normalizes to the strictest cell rather than to `bool(None)`'s most permissive one": the existing test passes `True` and the default, never `None`. Drafted `test_an_unresolved_operator_held_bit_takes_the_strictest_cell` (tests/test_plan_round.py, smoke, tag TC-098). Breakage: the two normalizing lines removed — red (`'design-check-session' == 'stop-needs-operator'`).
  - "A PAGE preserves the round's evidence": the PAGE test checks the exit and the message only. Drafted `test_a_paged_round_keeps_its_evidence` (tests/test_dual_plan_round.py, slow, tag TC-098): both plans, both critiques, both arbiter runs and a PAGE verdict record under the round's folder. Breakage: the PAGE verdict record not written — red.
  - If the four-cell test is to count, it is newly tagged TC-098 with the ruling.

### LLR-143 (SR-026; TC-137) — HELD: the rationale's size comparison is stale

**The clause.** Rationale: "Ordering only, no new authority: every refusal
stays where it already lives, and the driver is ~400 lines of composition
against the 4,042-line dispatcher it replaces."

**The evidence in the code.** The driver is not about 400 lines: at the base
the dispatcher module (`project-trajectory/scripts/dispatch.py`) is 1,605 lines
and the lane launcher it composes (`lane.py`) 171 (`wc -l`). The sentence was
true when the row was written (WI-374's driver); the station protocol,
lanes, handbacks, the gap census and the restart drain have grown it since.
The first half ("Ordering only, no new authority: every refusal stays where it
already lives") still holds: the dispatcher's refusals are the composed parts'
(the claim's, the merge slot's, the checks').

**Proposed.** Either (a) drop the size comparison, keeping "Ordering only, no
new authority: every refusal stays where it already lives, and the driver is
composition, not a second dispatcher" — a MEANING change to the rationale
only; or (b) date it: "... the driver was ~400 lines of composition against the
4,042-line dispatcher it replaced". The coordinator's call. Until then the row
stays as accepted (it stays on the standing list: its tokens are
`agent_loop.py` and `OPERATOR_ONLY_PATHS`).

**Draft.** `LLR-143.draft.json`: the detail with rule 1 applied
(`schedule.frontier` → "the shared schedule's frontier"; `agent_common.OPERATOR_ONLY_PATHS`
→ "the operator-only paths"; `integrate.claim` → "the integrator's claim";
"check-ref-format-validated" → "its branch name validated as a git branch
name"; "agent_loop.py --worktree --wi" → "the loop's worker mode on that
worktree and work item"; `integrate.integrate` → "the integrator's merge"; "a
plain agent_loop.py launch" → "a plain launch of the loop"), every other word
kept; the rationale not in the draft (kept as written until ruled). TC-137's
`method` drafted too: it names `agent_common.OPERATOR_ONLY_PATHS` and
`agent_loop.py`, scrubbed, and states the four drafted tests' clauses.

**Other clauses: four were undriven; tests drafted** (in
`tests/test_dispatch.py`, slow, module-tagged TC-137; kept out of the patch as
`LLR-143.test.py`, with `LLR-143.test.py.patch`; breakages in
`LLR-143.draft.break.json`, all red, output in `.draft.break.out.txt`):
- "serial at lanes=1 (the lanes dial admits more lanes at once)":
  `test_a_plain_launch_runs_serial_unless_the_lanes_dial_admits_more`;
  breakages: an undeclared dial answers 2 — red; a declared dial ignored —
  red.
- "branch name check-ref-format-validated":
  `test_a_spec_name_that_is_no_valid_branch_stops_the_run_before_a_claim` (a
  queued spec named `WI-401-bad..name.md`: the run stops at preflight naming
  the cause, no worker); breakage: the validation dropped — red (the claim's
  own refusal then stops it with exit 1 and another message, so the test
  asserts the dispatcher's own message).
- "launches one worker session on the claimed branch's worktree (... with the
  session dials forwarded)":
  `test_the_lane_worker_runs_on_the_claimed_worktree_with_the_dials_forwarded`
  (the lane launcher's argv: the worktree, the work item, the train, the agent
  command, model, command map, session timeout and stall limit); breakages:
  the worker run on the primary checkout — red; the command map not forwarded
  — red.
- "Never pushes": `test_a_run_that_claims_builds_and_merges_never_pushes` (a
  bare remote configured, a full claim-build-merge cycle, the remote holds no
  ref after); breakage: the drained run pushes — red.

**Driven already** (all in `tests/test_dispatch.py`, tagged TC-137 whole):
re-derived frontier each cycle and the tracked pause
(`test_drive_pause_appearing_mid_run_stops_the_next_claim`,
`test_a_fresh_launch_under_a_pause_resumes_the_lane_in_flight`,
`test_a_pause_with_nothing_in_flight_exits_paused_at_once`), the dirty trunk
and the scratchpad (`test_drive_refuses_a_dirty_trunk_before_resuming`,
`test_a_dirty_operator_scratchpad_does_not_stop_the_drive`), resume else claim
(`test_drive_resumes_a_parked_branch_and_stalls_on_no_progress`,
`test_drive_end_to_end_claims_builds_merges_and_drains`), counting the merged
(`test_residue_settled_at_barrier_open_is_counted_in_the_drained_banner`),
composed refusals and the stall (`test_drive_claim_refusal_stops_the_run`,
`test_drive_stops_on_failing_landing_checks`, the stall test), the empty
frontier (`test_drive_empty_frontier_drains_and_exits_zero`), NEEDS-OPERATOR
(`test_a_needs_operator_worker_hands_back_and_the_run_keeps_going`), residue
(`test_a_claim_dir_with_no_branch_ref_no_longer_stops_the_run`), the blocked
parked lane and the other parked lane
(`test_a_parked_blocked_lane_draws_no_worker_and_the_ready_row_is_claimed`,
`test_a_parked_lane_citing_a_ruled_item_still_resumes_first`), the
session-config preflight only when work needs a worker
(`test_drive_unwired_config_still_drains_an_empty_queue_to_zero`,
`test_drive_refuses_an_unwired_agent_command_before_claiming`).

### LLR-144 (SR-144; TC-138) — HELD: the open-folder outcome clause is stale

**The clause.** Detail, last sentence: "Both leave the branch finished, so integrate.branch_outcomes reads the outcome off the spec's DIRECTORY - complete/=merged, cancelled/=cancelled, any open folder=handback - and every lane ends in a merge."

**The evidence in the code.**
- An open folder names NO outcome and the merge refuses it. `project-trajectory/scripts/kitlib/station.py:110-125` (`OUTCOME_DIRS` holds exactly `complete`, `cancelled`, `partial`; its module docstring, `:10-17`: "a lane that closes into an open folder names NO outcome, and the merge refuses 'exactly ONE declared state directory'"); `project-trajectory/scripts/integrate.py:1055-1066` (`branch_outcomes` keeps only `OUTCOME_DIRS` folders; anything else goes to `unresolved`).
- The test that says so: `tests/test_integrate_admission.py::test_a_close_into_an_OPEN_folder_names_no_outcome_at_all` (`:145-163`): a close into `queued/`, `draft/` or `deferred/` reads `outcomes == {}`, the spec unresolved, and the merge refusal "exactly ONE declared state".
- The list also omits `partial/ = partial`, the arm the row's own first sentence closes into (`tests/test_integrate_admission.py::test_the_outcome_is_read_off_the_folder_the_specs_landed_in`).
- SR-144 already says every close is TERMINAL; the row's "any open folder=handback" is the pre-SR-144 contract (the station docstring calls it "Before SR-144").

**Proposed.** "... reads the outcome off the spec's DIRECTORY - complete/=merged, cancelled/=cancelled, partial/=partial; a close into an open folder names no outcome and the merge refuses it - and every lane ends in a merge." A MEANING change (the row would state the terminal-only contract SR-144 states), the coordinator's to rule. Until then the row stays as accepted. If ruled, TC-138 must state it and name the open-folder test (it lives in TC-132's/TC-241's module today, so it would be newly tagged TC-138).

**Draft.** `LLR-144.draft.json`: rule 1 only ("close_partial:" now "The partial close", "quarantine:" now "The quarantine is the failure arm", the `git diff --name-status -z` command now "git's NUL-separated name-status diff", `integrate.branch_outcomes` now "the merge coordinator's outcome read"), the stale clause kept as written.

**Other clauses, driven.** `tests/test_handback.py` is tagged TC-138 whole (its module docstring), so each of its 42 tests drives the case: the as-is commit, the terminal move and the immutable report naming outcome, reason, range and split (`test_the_partial_close_lands_terminal_with_its_report_and_finishes_the_branch`), the one-item refusal (`test_a_partial_close_of_a_two_spec_claim_refuses_before_any_report`), the second close refused without residue (`test_the_report_is_immutable_and_a_refused_close_leaves_no_residue`), the report restored on refusal (`test_a_partial_close_restores_the_single_report_after_move_refusal`), the terminal move as the anti-livelock property (`test_a_close_writes_no_blockref_because_the_folder_is_terminal`, `test_the_closed_spec_leaves_the_ready_frontier`), and the quarantine arm (`test_quarantine_reverts_the_product_and_keeps_the_failing_diff`, `test_quarantine_reverts_a_rename_and_keeps_the_failing_file`, `test_a_failed_revert_step_refuses_and_restores_rather_than_reporting`). No new test drafted.

**Case note.** TC-138's method names code ("the --name-status -z stream", "R-A"): scrub it when the row is ruled and the case amended.

### LLR-149 (SR-148; TC-143) — HELD: "surface under attended" names a retired acceptance level

**The clause.** Detail: "... and remaining spine rows wait for later exclusive turns, acceptance/gate rows surface under attended (drain, exit 0 naming the open-items cards); ..."

**The evidence in the code.**
- There is no `attended` level any more. The acceptance dial is an ordinal read against the stage ladder: `project-trajectory/scripts/agent_policy.py:404-440` ("THE DIAL, and why it replaces a three-value enum. `attended | single-approve | autonomous` answered 'who accepts' with three words ..."; the re-key, WI-493 and WI-498 slice 5). The admission table keys the surface arm on one boolean, whether the tier in process is operator-held: `project-trajectory/scripts/dispatch.py:348-398` (`_kind_action`: acceptance/gate `"surface" if (operator_held or acceptance_held) else "exclusive"`) and `:425-497` (`_admission`).
- The case's own tests read the dial the same way: `tests/test_dispatch_admission.py::test_the_kind_action_table_is_a8_verbatim` ("SN-029 replaced the three-value gate-policy enum with ONE BOOL ... The column that went (`single-approve`) was never a third ANSWER"), `::test_an_operator_held_tier_surfaces_an_acceptance_row_instead_of_dispatching`.
- The row's next clause already says the current thing ("an operator-held acceptance or gate row surfaces even under keep-nondependent"), so the stale clause duplicates it under the retired word. TC-143's method carries the same retired words ("attended surfaces acceptance/gate rows, single-approve keeps non-dependent work ..., autonomous dispatches them").

**Proposed.** "... acceptance/gate rows surface on an operator-held tier (drain, exit 0 naming the open-items cards); ..." — a MEANING change in wording only (the retired level's name replaced by the dial's current comparison), the coordinator's to rule; TC-143's method would follow ("an operator-held tier surfaces acceptance/gate rows, keep-nondependent keeps non-dependent work ..., a loop-held tier dispatches them exclusive one at a time"). Until then the row stays as accepted.

**Draft.** `LLR-149.draft.json`: rule 1 only — `schedule.kind_of` now "the scheduler's kind resolution", `_kind_action` now "The kind-action table", `agent_common.operator_holds` now "the shared operator-hold comparison", `keep_nondependent` now "the non-dependent continuation dial", `_admission` now "the admission decision", `_lane_count` now "the lane count", "CLI > AGENT_LANES > stack.ini" now "command line > the lanes environment variable > docs/stack.ini", `gap_census` now "the gap census", `trace.analyze` now "the traceability analysis"; the rationale's `safety_class` now "safety-class". The stale clause kept as written.

**Clauses undriven today, and the drafted tests** (scratch `LLR-149.test.py`; red-proved in a private copy):
- "(the template seeds 2)": **drafted** `test_the_template_seeds_two_lanes` (to land in `tests/test_dispatch_admission.py`, tagged TC-143 whole; smoke): the shipped stack profile's `[agent-loop] lanes` is 2. Breakage: the template seeds 3 — red. (The same fact is pinned in `tests/test_bootstrap.py` under another case.)
- "(drain, exit 0 naming the open-items cards)": driven by `tests/test_dispatch.py::test_attended_acceptance_row_drains_and_exits_zero_with_the_banner` and `::test_surface_banner_names_both_sources_and_never_sums_them`, tagged TC-137/TC-144/TC-148 (the module's tag), not TC-143: **newly tag** both TC-143 when ruled.
- "handed to the intake mint helper (docs/concurrency-v2.md §A5.2), never minted in the lane": driven by `tests/test_dispatch.py::test_empty_frontier_rung_one_mints_gap_rows_then_drives_them` and `::test_the_census_mint_refusal_stops_the_run_loudly`: **newly tag** both TC-143 when ruled.
- "consuming schedule.kind_of": the dispatcher's frontier kinds are read through the scheduler's kind resolution (`dispatch.py:1321`); TC-143's two kind tests drive the resolution's agreement with the classifier, not that the dispatcher consumes it. Flagged: a test that the frontier's kinds come from that resolution would land with the ruling.
- If ruled, TC-143's method must state the template's seed, the drain banner, and the census handed to the mint (lesson (a)).

**Other clauses, driven** (`tests/test_dispatch_admission.py`, tagged TC-143 whole): the §A8 table verbatim, the barrier (wait, then the first spine row alone, later spine rows on later turns), the operator-held surface even under keep-nondependent without releasing the hold, a delegated tier exclusive one at a time, the lanes ladder and its serial fall-backs, the census's three classes and its empty answer.

### LLR-153 (SR-174, SR-228; TC-147) — HELD: trigger (b)'s clause is stale

WI-1018 case B6 (the held-act trigger labelled (d) in the row and (f) in the code) stays as it is; this hold is a second, separate stale clause.

**The clause.** Detail: "(b) a merged spec carrying ## Handback -> the disposition row (outcomes cancel / defer / re-queue with drafted follow-up / surface an open item; NEVER minted for an adjudication row - no recursion, and handback.hand_back refuses the act itself)".

**The evidence in the code.**
- Trigger (b) does not read a `## Handback` section of a merged spec. It mints one disposition row per EARLY CLOSE (a `partial` or `cancelled` outcome in the landing), keyed off the close's own immutable per-close report under `docs/handbacks/`: `project-trajectory/scripts/intake.py:1195-1235` (`_close_drafts`: "Trigger (b): one disposition row per EARLY CLOSE, keyed off the close's own immutable report"), and `complete` closes are spot-checked at a declared rate instead (`_complete_spot_checks`, same function). TC-147's own method says so: "trigger (b) keys on the close's immutable REPORT PATH". The test fixture's docstring records the retirement: `tests/test_intake.py` `close_repo` ("The old fixture wrote a `## Handback` section into the spec and let the merge sha stand in for the event, which is the shape five successive dedup mechanisms leaked through").
- The outcome vocabulary no longer has re-queue: `intake.py:241-245` ("LLR-161 retired R3's `re-queue`: a terminal row is never put back on the frontier, so continuing the work means DRAFTING A SUCCESSOR"; `_DISPOSITION_OUTCOMES = "cancel / defer / draft a successor / surface an open item"`), and `handback.py:157` states the same. The module docstring's own trigger list (`intake.py:43-45`) still carries the old wording, so the code's prose is stale too.
- The no-recursion half is live and driven (`test_a_handed_back_adjudication_row_mints_no_second_disposition`; `intake.py:1225-1235`).

**Proposed.** "(b) a merged early close (a partial or cancelled outcome), keyed off the close's own immutable report -> the disposition row (outcomes cancel / defer / draft a successor / surface an open item; NEVER minted for an adjudication row - no recursion, and the hand-back act refuses itself); a complete close is spot-checked at the declared rate". A MEANING change (the trigger's key and the outcome list as they ship; LLR-161's retirement of re-queue carried into this row), the coordinator's or operator's to rule. The code's module docstring would want the same correction (a kit-prose fix, not this lane's). Until then the row stays as accepted.

**Draft.** `LLR-153.draft.json`: rule 1 only (the eight code names: the next-id function, the watermark reader, the staged spine-amendment walk, the hand-back act, the context block, the verified-flip step, the flip writer, the adjudication-action policy), the stale clause kept as written. No case amendment drafted; TC-147's `method` names `adjudication_action` (a code name) and would be scrubbed with the row.

**Other clauses: undriven by a test TC-147 names, drafted as tags (kept out of the patch; each red by its breakage in `LLR-153.draft.break.out.txt`).**
- "next id counts from max(the docs/id-watermark mark, ...) + 1 - never max(live) alone, so an id freed by a deleted spec is never re-issued" and "the watermark reader's refusal on an absent or malformed mark is deliberately NOT caught ... (TC-158, IF-101)": driven by `tests/test_id_watermark.py::test_the_mint_does_not_reissue_a_deleted_id` (TC-158, TC-624) and `::test_the_mint_refuses_when_the_mark_is_missing` (TC-624), which the row cites by case but TC-147 does not name. Draft: tag both TC-147 too, and TC-147's method states "the next id counts from the recorded mark, so an id freed by a deleted spec is not re-issued, and a mint with no mark refuses". Breakage (both): the next id counted from the live ids instead of the mark — red.
- "a WI id is created only by a trunk commit or this helper - lanes never mint": driven by `tests/test_integrate_admission.py::test_a_branch_that_mints_a_foreign_id_is_refused_at_the_merge_slot` (the module tags TC-132, TC-241). Draft: tag it TC-147 too, and TC-147 states "a lane that adds a work-item spec outside its claim is refused at the merge slot". Breakage: the slot's mint rung admitting a foreign added spec — red.
- Every other clause is driven within `tests/test_intake.py` and `tests/test_intake_held_act.py` (both tagged TC-147 whole): the sweep over every status directory and both roots, trigger (a)'s tiers and routed cells, (c)'s census dedup, (d)'s held-act operator rows and items, the non-TOML refusal, the latest-verdict and replay rules, the drafts-not-mints and `[open_item]` arms, the context block's joins and its advisory failure, the flip's held, released and unreadable arms, the adjudication-action policy, exact-title idempotence, the adopts-only and lineage rules, and the full-successor replay. "Three consumers" of the context block holds: the mint, the worker prompt and the knowledge-pack citation check (`intake.py:517-520`).

**Rule 3.** The proposed text stays within SR-174 (allocation on trunk alone) and SR-228 (the held-rung CLARITY re-acceptance the adjudication-action policy implements); it changes what trigger (b) keys on, not what the parent asks.

### LLR-161 (SR-144; TC-156, TC-331) — HELD: a cancelled close with no report is titled on its spec path, and is not loud

**The clause.** Detail: "`intake._close_drafts` titles the disposition on the report PATH and nothing else, and says so LOUDLY when a terminal spec has no report rather than minting zero rows quietly."

**The evidence in the code.**
- A CANCELLED close with no report is neither titled on a report path nor loud: it mints one disposition titled on the terminal SPEC path. `project-trajectory/scripts/intake.py:1236-1266` (`if not reports and outcome == "cancelled":` drafts "the cancellation recorded at {relpath}", `specref` the spec path, no brief; the comment: "A CANCELLED close needs no report ... the SPEC PATH is a sound event identity: a row cancels exactly once").
- The loud arm is the PARTIAL one only: `intake.py:1267-1280` (`if not reports:` after the cancelled arm has `continue`d).
- Tests that pin the cancelled arm: `tests/test_handback.py:755-765` (the report-less cancellation title "dispose: the cancellation recorded at docs/work/cancelled/WI-005-orig.md - ..."), `tests/test_disposition_adoption.py:47`.
- "Every partial and cancelled close earns exactly one disposition row" stays true (the cancelled arm mints one), so only the title-key and loud clauses are partly false: true for a partial close and a reported cancelled close, false for a report-less cancelled close.

**Proposed.** "The disposition sweep titles a reported close's disposition on the report PATH and nothing else, a cancelled close with no report on its terminal spec path (a row cancels once, and its Deliverable carries the reason), and says so LOUDLY when a terminal partial spec has no report rather than minting zero rows quietly." A MEANING change (the row gains the report-less cancelled arm the code ships), the coordinator's to rule. SR-144's acceptance ("a terminal spec with no report is LOUD") reads the same way and would want the same scope ("a terminal PARTIAL spec"); that SR wording is the coordinator's too. Until then the row stays as accepted.

**Draft.** `LLR-161.draft.json`: rule 1 only (`close_partial` now "The partial close", `intake._close_drafts` now "The disposition sweep", the rationale's `claimed_outcome` now "the report's claimed outcome"), the partly-false clause kept as written.

**Other clauses, driven.** `tests/test_handback.py` and `tests/test_intake.py` are each tagged TC-156 whole: report first and restored on any refusal (`test_a_partial_close_restores_the_single_report_after_move_refusal`, `test_the_report_is_immutable_and_a_refused_close_leaves_no_residue`); loud when a partial spec has no report (`test_a_terminal_spec_with_no_close_report_is_LOUD`); a re-sweep mints none, a second close a second row (`tests/test_intake.py::test_a_second_close_of_the_same_row_mints_a_second_disposition`, `::test_a_merged_handback_mints_the_disposition_row`); no disposition for a disposition, at both ends (`test_a_disposition_rows_own_handback_is_refused_structurally`, `tests/test_intake.py::test_a_handed_back_adjudication_row_mints_no_second_disposition`); a successor drafted or an already-filed superseding row adopted (the adoption tests TC-156's evidence names). A complete close spot-checked at the declared rate, every Nth id (`tests/test_intake.py::test_merged_needs_a_real_range_and_the_lane_branch`, `::test_a_sweep_after_a_hand_merge_runs_the_merge_checkpoint`); a successor carrying its lineage across the id change (`tests/test_intake.py::test_a_drafted_successor_keeps_its_supersedes_lineage_at_the_mint`). No test drafted.

**Case note.** TC-331's method names fourteen test functions by name (rule 1): if TC-331 is ever amended, every one is scrubbed. This slice does not amend it.

### LLR-164 (SR-146; TC-192) — HELD: a work branch does commit the prompt catalogue

**The clause.** Detail: "The file is declared in `docs/stack.ini [generated]` as kind `promptcatalog`, so the trunk lane owns it and a work branch never commits it."

**The evidence in the code.**
- The gate harness stands down the trunk-only freshness steps on a claimed work branch through `_TRUNK_FRESHNESS_STEPS` (`project-trajectory/scripts/check.py:1572-1575`): `derived-stage trajectory-map status-map open-items component-view okf acceptance-fresh cli-reference interface-reference verdict-rollup`. The `prompt-catalog` step is NOT in it, so on a work branch the catalogue's freshness step still runs and fails whenever a template or the composed home changed, and the branch must regenerate and commit the catalogue to pass its own commit floor.
- No rung refuses a branch commit of the file: the `[generated]` rows are read as trunk-only bookkeeping by the claim delta (`integrate.py:503`, a generated path is excused, not refused) and by the RULING-6 audit (`integrate.py:3672`, permitted in non-merge trunk commits); nothing refuses one on a lane.
- This branch itself did it: `git log --no-merges -- project-trajectory/prompts/CATALOG.md` on `maint/wi-1028` shows `1f85514c8` (WI-1028 slice 1, which edited `prompts/spine-questions.md`), and `d40bccd97` (WI-1024 slice 5), each a lane commit carrying the regenerated catalogue.
- `docs/stack.ini:1370-1376` and `check.py:1133-1135` state the rule for the trunk-only kinds ("a work branch never commits one"); the prompt catalogue is declared beside them (`docs/stack.ini:1425`) but is not one of them.

**Proposed.** Either (a) the clause narrowed to what the declaration does: "The file is declared in docs/stack.ini [generated] as kind promptcatalog, so its freshness step and the staged-divergence check hold it; unlike the trunk-only artifacts, a work branch that edits a template regenerates and commits it" — a MEANING change; or (b) the code joins the catalogue to the trunk-only set (its step stands down on a claimed branch, and the trunk step regenerates it after the merge), which makes the clause true and is a code change for a work item of its own. The coordinator's or the operator's call. Until then the row stays as accepted.

**Draft.** `LLR-164.draft.json`: the code names scrubbed (the render function as "the catalogue render", the render-refusal class as "a prompt-render refusal", `--check` as "the freshness check", the two sibling generators' checks in words), the stale clause kept as written; with TC-192's method drafted in contract terms, its test names, module names and flag removed and the five drafted tests stated. TC-192 also verifies LLR-162 (outside this slice); its drafted method keeps every assertion LLR-162's tests make.

**Other clauses.**
- Driven today (TC-192): every shipped prompt's key and digest in the render (`test_the_catalogue_lists_every_shipped_prompt_with_its_digest`); the committed catalogue fresh (`test_the_catalogue_on_disk_is_FRESH`); a fragment edit stales it and a fragment line-ending difference does not (`test_an_edit_to_the_composed_question_home_stales_the_catalogue`, `test_a_line_ending_difference_in_the_home_is_not_an_edit`); a fragment's render refusal fails generation and the check, the written catalogue unchanged (`test_an_unreadable_home_fails_generation_and_the_check`).
- UNDRIVEN, drafted (`LLR-164.test.py`, five tests for `tests/test_routing_and_prompts.py`, smoke, tag TC-192; each red by `LLR-164.draft.break.json`, outputs in `.draft.break.out.txt`):
  - "takes no arguments and reads only the shipped templates and composed fragments": `test_the_catalogue_render_takes_nothing_and_reads_only_its_two_sources` (the signature is empty; with both row readers stubbed the tables hold exactly their rows). Breakages: a parameter added — red; a third row source — red.
  - "a Composed fragments table with each fragment's file, digest and filled slot": `test_the_fragments_table_lists_each_fragments_file_digest_and_slot`. Breakage: the slot column dropped — red.
  - "a [render refusal] from EITHER source": only the fragment source was driven. `test_an_unreadable_template_fails_generation_and_the_check`. Breakage: an undecodable template digested instead of refused — red.
  - "--check compares on NORMALIZED line endings ... a CRLF checkout is not a stale catalogue": only the fragment's line endings were driven. `test_a_crlf_checkout_of_the_catalogue_is_not_stale`. The check reads the catalogue as text, which folds line endings before the explicit fold, so a one-line breakage of either alone stays green (run: `1 passed`); the breakage is one replace of the read and the compare together (raw bytes, raw compare) — red.
  - "declared in docs/stack.ini [generated] as kind promptcatalog": `test_the_catalogue_is_declared_generated_as_its_own_kind`. Breakage: the row's kind changed — red.
- Note for the drafts: `load_script` loads a fresh module per call, so a landed test must drive the module object the copy fixture patches (the module-level one in that file); a first draft that loaded its own wrote the live catalogue in the private tree, restored.

### LLR-182 (SR-144; TC-177) — HELD: the vocabulary module imports a sibling helper, not nothing

**The clause.** Detail: "this module holds only the decision, so it imports nothing and is exercisable without a repository."

**The evidence in the code.**
- `project-trajectory/scripts/kitlib/station.py:78-82` imports `enum`, `re`, `types.MappingProxyType` and `from . import config as _kitconfig`; `:338-345` (`read_toml_block`) calls `_kitconfig.read_toml_text`. Its own docstring (`:53-56`) says so: "The frontmatter read below parses through `kitlib.config.read_toml_text`, the package's one home for 'TOML text, or None' (WI-821) — a sibling inside the package". So the module imports the standard library and one sibling of its own package; "imports nothing" stopped being literally true at WI-821.
- What stays true: it imports nothing from the rest of the scripts directory, reads no file and calls no git (the decision is exercisable without a repository: `tests/test_kitlib_station.py::test_outcome_of_names_one_outcome_or_none` runs on strings alone).
- LLR-189 (the same module's report half) has the same staleness: see LLR-189.stop.md. One ruling would settle both.

**Proposed.** "... this module holds only the decision, so it imports nothing outside the standard library and its own package, and is exercisable without a repository." A MEANING change (narrow: the row would state what the module imports), the coordinator's to rule. Until then the row stays as accepted.

**Draft.** `LLR-182.draft.json`: rule 1 only — the enum class name now "a closed enumeration whose members are strings", `OUTCOME_DIRS` now "the outcome-directory table", `outcome_of` now "the single-outcome decision" ("answers None" now "answers no outcome"), `CHECKS_PASSED` now "the passed-checks label"; in the rationale the backticked `CMP-008` unquoted, "config/git/registry/ladder/stage" (module stems) now "the shared configuration, git, registry, ladder and stage helpers", "scripts/traj_panels" now "the dashboard's panel render". The stale clause kept as written. "Checks-Passed:" stays (the trailer's own text, not a code name).

**Clauses undriven today, and the drafted tests** (in scratch, `LLR-182.test.py`; each would land in `tests/test_kitlib_station.py`, tagged TC-177; red-proved in a private copy, `LLR-182.draft.break.json` and `.draft.break.out.txt`). TC-177's evidence names one test of the vocabulary (`test_outcome_of_names_one_outcome_or_none`); the module's other three tests are tagged TC-184 only, so they do not drive this row until tagged:
- "as a str-subclassing enum (Outcome)": **newly tagged** `test_the_outcomes_are_strings_so_no_caller_had_to_move` (TC-177).
- "(OUTCOME_DIRS, immutable)", and only terminal directories: **newly tagged** `test_the_table_is_immutable_and_holds_only_terminal_states` (TC-177).
- "The merge coordinator re-exports OUTCOME_DIRS and CHECKS_PASSED under their former names": **newly tagged** `test_the_merge_coordinator_still_exports_the_former_names` (TC-177).
- "the Checks-Passed: trailer label the station render draws": **drafted** `test_the_station_render_draws_the_passed_checks_label` (the label's value, and the station card draws it); breakage: the render's label a literal "Passed" instead of the vocabulary's — red.
- Rationale "the tag STAYS CMP-008, unmoved and NOT added to the declared shared-kernel surface ... exactly one real cross-component consumer ... its own declared, policed seam (IF-093)": **drafted** `test_the_vocabulary_has_one_cross_component_reader_through_its_seam` (the module's Component tag, its absence from the kernel list, the one importer outside CMP-008 being the station render, IF-093 owned by CMP-008 for CMP-009); breakages: the module's tag moved to CMP-006 — red; a second CMP-009 module importing the vocabulary — red.
- The tags need no import; none of the drafted tests is in the smoke tier's budget yet (`test_kitlib_station` is smoke: two new smoke tests if they land).

If the rows are ruled, TC-177's `method` must state the string enumeration, the immutable terminal-only table, the drawn label, the re-export and the single cross-component reader (lesson (a)).

**Other clauses, driven.** The single outcome and both None answers (`test_outcome_of_names_one_outcome_or_none`); the layer half (a view never imports a lifecycle service; the import graph sees function-body imports; no new cycle) by TC-177's three import-layer tests.

### LLR-188 (SR-148; TC-183) — HELD: the evidence-gap census does not name a test case merely "not accepted"

**The clause.** Detail: "evidence_gap_census names a test case that is not accepted while every requirement it verifies is cited by a work item recorded done, stated as exemptions rather than as a list of gap statuses so the rule fails toward naming a gap."

**The evidence in the code.**
- The census exempts three statuses, not one: `project-trajectory/scripts/census.py:134` (`_GAP_EXEMPT_STATUSES = frozenset({"accepted", "drafted", "founded"})`). A Drafted test case is "not accepted", yet the census never names it.
- With the status vocabulary closed to exactly those three values, the exemption covers the whole vocabulary and the census is structurally dead in a conformant repository; the code says so itself (`census.py:104-133`: "the census is structurally dead in any conformant repo ... whether the rung RETIRES or re-arms on a narrower exempt set is the operator's call, recorded as a judgement item"). Only an out-of-vocabulary status (a downstream repository still carrying `Modified`) reaches a finding.
- TC-183's own tests agree with the code, not the clause: `tests/test_loop_order.py::test_the_three_exempt_statuses_are_never_an_evidence_gap` (accepted, drafted and founded answer empty); the gap tests drive the census with an out-of-vocabulary `Failed`.
- This is the plan's LLR-159 question (section 5, item 3: the dead evidence-gap clause), now WI-1104's re-cut. LLR-188 restates the same census.

**Proposed.** Either (a) "names a test case whose status is outside the exempt set (accepted, drafted and founded) while every requirement it verifies is cited by a work item recorded done, stated as exemptions ..." — a MEANING change that states the census as it ships; or (b) leave the clause to WI-1104's re-cut, which decides whether the rung retires or re-arms, and fold LLR-188's evidence-gap sentence into that row. The coordinator's call (and, for whether the rung retires, the operator's judgement item). Until then the row stays as accepted.

**Draft.** `LLR-188.draft.json`: rule 1 only — `gap_census` now "The gap census", `trace.load_registries + trace.analyze (phase unfiltered, require_verified on)` now "the traceability check's registry load and analysis (phase unfiltered, verified evidence required)", `evidence_gap_census` now "The evidence-gap census", `_evidence_gap_line and parse_evidence_gap` now "The evidence-gap line writer and its parser", `_implemented_ids reads` now "The implemented-id read takes", the re-export list in words. The stale clause kept as written. The rationale names no code.

**Clauses undriven today, and the drafted tests** (scratch `LLR-188.test.py`, to land in `tests/test_loop_order.py`, tagged TC-183; red-proved in a private copy):
- "returns finding strings: orphan rows, status findings, draft needs, then the evidence-gap lines" (the ORDER): **drafted** `test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps`; breakage: the draft-need lines appended after the evidence-gap lines — red.
- "The dispatcher re-exports gap_census, evidence_gap_census, parse_evidence_gap and the prefix under their former names": today `test_the_evidence_gap_line_grammar_round_trips` checks the parser by behaviour and the two censuses only as callable; **drafted** `test_the_dispatcher_answers_to_the_census_names_as_the_census_own` (each name is the census module's own object); breakage: the dispatcher binds its own wrapper as the gap census — red.
- "this module carries no layout literal and ... no import of the minting module": **drafted** `test_the_census_imports_no_minting_module_and_names_no_work_layout` (the import graph holds no census-to-intake edge; no work-layout literal in the module); breakages: a deferred import of the minting module inside the census — red; a `"docs/work"` literal — red.
- "nothing else parses a census line": an authoring claim with no observable a test reads beyond the grammar's own round trip; flagged for the ruling.
- If ruled, TC-183's method must state the order, the identity of the re-exports and the absent edge and literal (lesson (a)).

**Other clauses, driven.** The census reuses the traceability analysis and names unverified requirements, orphan rows and draft needs (`tests/test_dispatch_admission.py::test_gap_census_names_the_three_gap_classes_mechanically`), empty with no registries (`::test_gap_census_is_empty_on_a_repo_with_no_registries`); the evidence-gap class under a done citer, the mixed-target and open-row exemptions (`tests/test_loop_order.py` tests in TC-183's evidence); the grammar's round trip and its refusal of other lines; the siting (`tests/test_import_layers.py::test_no_new_import_cycle`, `::test_a_view_never_imports_a_lifecycle_service`).

### LLR-189 (SR-144; TC-184) — HELD: the frontmatter parse calls the package's TOML helper, not the reader directly

**The clause.** Detail, last sentence: "Stdlib only, like every module of this package, which is why the frontmatter parse calls the TOML reader directly instead of the shared script helper."

**The evidence in the code.**
- `project-trajectory/scripts/kitlib/station.py:338-345` (`read_toml_block`): the frontmatter parse calls `_kitconfig.read_toml_text(match.group(1))`, the package's own helper (`from . import config as _kitconfig`, `:82`), not the TOML reader directly. The module docstring (`:53-56`) records the change: "parses through `kitlib.config.read_toml_text`, the package's one home for 'TOML text, or None' (WI-821)".
- What stays true: stdlib only, and it does not call the scripts directory's shared helper.
- Same cause as LLR-182's "imports nothing" (LLR-182.stop.md); one ruling would settle both.

**Proposed.** "... which is why the frontmatter parse calls the package's own TOML reader instead of the shared script helper." A MEANING change (narrow), the coordinator's to rule. Until then the row stays as accepted.

**Draft.** `LLR-189.draft.json`: rule 1 only — `report_path`, `render_report`, `read_report`, `report_refusal` now "The report path", "The report renderer", "The report reader" ("answers None" now "answers nothing"), "The report refusal". The stale clause kept as written. The rationale names no code.

**Clauses undriven today, and the drafted tests** (scratch `LLR-189.test.py`, each to land in `tests/test_kitlib_station.py`, whose module docstring tags TC-184 whole; red-proved in a private copy, `LLR-189.draft.break.json`, `.draft.break.out.txt`). TC-184's evidence names the handback module whole, so its report tests drive the writer's re-exported surface; the report half's own home is driven by none of them:
- "sited beside the outcome vocabulary", "re-exports every name above so no caller moved", and "report_path is the event identity - the work item and the branch": **drafted** `test_the_report_shape_lives_with_the_vocabulary_and_the_writer_re_exports_it` (each of the four names in the writer is the vocabulary module's own object; the path is `docs/handbacks/<wi>-<branch>.md` and differs per branch); breakages: the writer defines its own report path instead of re-exporting — red; the path drops the branch — red.
- "read_report ... answers None for all three ways it fails - no fence, unparseable, not a mapping": **drafted** `test_the_report_reader_answers_none_for_each_way_it_fails` (the third way is reached by a TOML helper answering a list, since TOML text always parses to a table); breakages: the not-a-mapping arm removed (the parse returned whatever it got) — red; the fence pattern made optional — red.
- "a close claiming an outcome outside the declared set is refused": **drafted** `test_a_report_claiming_an_outcome_outside_the_declared_set_is_refused`; breakage: the claimed-outcome check skipped — red.
- If ruled, TC-184's method already states the round trip, the outside-the-set refusal and the silent-split refusal; it must add "the reader answers None for no fence, an unparseable fence and a non-table parse" and "each name the writer exports is the vocabulary module's own" (lesson (a)).

**Other clauses, driven** (`tests/test_handback.py`, tagged TC-184 whole): typed frontmatter fields round-trip, a review tier read from its field (`test_the_partial_close_lands_terminal_with_its_report_and_finishes_the_branch`: `suggested_tier = "strong"`, read back by the reader); the silent-split refusal by name and the two actionable shapes (`test_a_partial_report_silent_about_the_keep_discard_split_refuses`); the writes stay in the closer (the close tests). The siting rationale's import-graph claims: `tests/test_import_layers.py::test_no_new_import_cycle`, `::test_the_graph_sees_imports_inside_function_bodies`. TC-184's "the merge coordinator no longer imports the closing module at all" is driven by `tests/test_import_layers.py::test_a_lifecycle_edge_never_points_up` (an edge from the merge coordinator up to the closer points up the declared rank), which carries no TC-184 tag today: newly tag it TC-184 when the row is ruled.

## 9. The standing list by tier, before and after

The traceability check's standing list (the no-code gate's standing findings
over the working tree, counted by tier, class and cell):

| Tier | At the base `ba9257961`: rows / tokens | Classes (source / name) | Cells | Now: rows / tokens | Classes | Cells |
|---|---:|---|---|---:|---|---|
| SN, SR, IF, CMP | 0 / 0 | — | — | 0 / 0 | — | — |
| LLR | 50 / 227 | 21 / 206 | detail 221, rationale 5, title 1 | **14 / 53** | 6 / 47 | detail 51, rationale 2 |
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts ." rev="ba9257961 (before); 56149fda8 (now)" -->

The thirty-six rewritten rows carried 174 tokens and none is on the list now.
What stays is the ten held rows (38 tokens: LLR-132 2, LLR-143 2, LLR-144 2,
LLR-149 7, LLR-153 8, LLR-161 2, LLR-164 2, LLR-182 3, LLR-188 6, LLR-189 4)
and the four Done-when 4 rows (15 tokens: LLR-050 3, LLR-157 3, LLR-159 6,
LLR-187 3). **The brief's target (only LLR-050, LLR-157, LLR-159 and LLR-187
left) is met once the ten held rows are ruled and rewritten**; at phase A's
record the count was 53 over 14 rows (after the rulings, 15 over 4: section
13.12). The count fell at each commit: 227 at the
base, 157 after the consolidation, session-runner and decision-record rows,
140 after the ruled-cover and held-status rows, 119 after the loop, dispute,
blackout and bookkeeping rows, 92 after the session-throttle, brief-egress,
merge-station and rollup rows, 53 after the review-routing, lane, Done-when
and policy-home rows. `trace.py --root . --strict` exited 0 before every
commit; `check_trajectory.py --root . --strict` read clean in every commit's
hook (and by hand before the first commit and at the tip); the hook's
`row-text-no-code` step read `ok` on each. At the tip: `WARNING (advisory):
... +43 more no-code advisory(ies) in the report (53 in all)`,
`Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0
verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 budgets=4
budget-findings=0 components=4 component-findings=0 interfaces=241
interface-findings=0 ac-advisories=1 paraphrase-advisories=1`, and
`check_trajectory: clean (1106 work item(s), 982 done (89%), 37 cancelled,
graph acyclic).`
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="56149fda8" -->

## 10. The tests run

`-n 6`, `--basetemp` under `D:/rt1028/s5/`. Each commit ran every module
holding the tests of the cases verifying its rows (the evidence modules of
every case naming one of them), the modules it added tests to, and the four
whole-tree modules (import layers, the size and complexity ratchets, dogfood
sync); the final union ran the plan's section 10.2 list over the tip.

- `41fc0c922` (the consolidation, session-runner and decision-record rows):
  accounts, consolidate and its close, decision overrule, the decision record
  and its merge, policy one-home, ruling sync, the session adapters and
  service and trace with the four: `645 passed, 2 skipped in 267.88s
  (0:04:27)`. (The hook's format step then reformatted one added test in the
  session-adapters module, layout only; the commit carries the formatted
  file.)
- `980d5d879` (the ruled-cover and held-status rows): handback, held status
  and its git module, integrate admission, the ruled-cover module and the
  snapshot readers with the four: `347 passed, 1 skipped in 1106.68s
  (0:18:26)`.
- `2aedd2a00` (the loop, dispute, blackout and bookkeeping rows): the agent
  loop and its policy, support and worker modules, the blackout window,
  bookkeeping, check lane, coordinator adjudicate, dispatch, dispute, the
  trajectory generator, integrate station, prompts, rule sync, schedule,
  session service, the status view and the trunk step and its plan with the
  four: `939 passed, 2 skipped in 769.85s (0:12:49)`.
- `5bae78b0e` (the session-throttle, brief-egress, merge-station and rollup
  rows): the agent loop and its policy, bootstrap, brief egress, check lane,
  dispatch, Done-when blessing, the freshness census, generated newlines,
  integrate station, loop provenance, plan briefs, the pre-commit hook, the
  trunk step and the verdict record with the four: `743 passed, 1 skipped in
  1354.33s (0:22:34)`.
- `56149fda8` (the review-routing, lane, Done-when and policy-home rows): the
  adjudicate brief, the agent loop's policy, review and routing modules, the
  observation briefs, coordinator adjudicate, dispatch, Done-when and its
  blessing, policy one-home, prompts, the review brief, routing and prompts,
  session keep and the verdict record with the four: `1093 passed, 1 skipped
  in 1152.13s (0:19:12)`.
- The final union at `56149fda8`: the plan's section 10.2 list (mapping
  purpose and its command line, bootstrap, dogfood sync, kit-path invariant,
  profile, RESYNC pack, trace, trace rules, trace interfaces, contract home,
  check harness, pre-commit hook, text then act, prompts, rule sync,
  decomposition rubric, guardrails payload), the stage ladder, both no-code
  modules, the smoke budget and the three whole-tree modules: `742 passed, 3
  skipped in 466.88s (0:07:46)`.
- `check_docs.py --root .`: `check_docs: OK - 3858 doc(s), 3907 intra-repo
  link(s), 0 broken.` (with this record in the tree).
- `run_menu.py smoke`, once, with this record in the tree over `56149fda8`:
  exit 0; the console's no-code line `... +43 more no-code advisory(ies) in
  the report (53 in all)`; the `Traceability:` line as in section 9;
  `check_trajectory: clean (1106 work item(s), 982 done (89%), 37 cancelled,
  graph acyclic).`; `check_docs: OK - 3858 doc(s), 3907 intra-repo link(s), 0
  broken.`; `check_resync: OK, no shipped path changed (base
  ba9257961829bd4b396378f16850f7d3243786be)`; the tier `4379 passed, 3
  skipped, 15 warnings in 145.28s (0:02:25)` (membership 4382, from slice 4's
  merge's 4338: the forty-four new smoke tests; under `max-tests = 4405`, no
  re-stamp) and the report-only CPU line (`smoke budget: CPU 800.4 s vs 540 s
  cpu-seconds; wall 146.6 s vs 600 s wall-seconds; meter windows-job; 24
  logical CPUs -> OVER`), which the checks do not fail on. The record's commit
  adds only this file.

New tests: eighty-seven, forty-four of them in the smoke tier (the
observation briefs 2, blackout window 4, brief egress 4, consolidate 4,
decision overrule 7, decision record 3, policy one-home 3, review brief 1,
ruled cover 3, schedule 1, session adapters 7, session service 5) and
forty-three in modules in the slow set. The held rows' drafted tests
(twenty, fifteen of them in smoke modules) are not in the tree; landed with
the rulings they would bring the tier near its stamp (section 11, item 13).
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>" rev="each commit's tree, as named; the union at 56149fda8" -->
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="56149fda8" -->

## 11. Found, not fixed, and for the coordinator

*As at `571d33e20`. The coordinator's rulings settle item 6 (section 13.10)
and item 12's rows (section 13); the readings in items 1 to 5 and 7 to 10
stand as noted, and so do the unamended cases of item 11.*

Readings the audit made and kept, each a clause left as written that the
coordinator may read otherwise; and the cases not amended that still name
code (not before the sitting, since an unamended case owes nothing).

1. **LLR-037 / TC-040 and SR-040's phase list.** On the plain worker route
   the in-process phase is always the empty one, and the managed route takes
   each template from the model registry, so a REVIEW-B command-map entry is
   preflighted but never routes a session. TC-040 said "a REVIEW-B-mapped
   phase invokes the second fake CLI", which no test drove; it now says "a
   mapped phase", driven end to end. The row's own clauses hold. Whether
   SR-040's list of routed phases (PLAN, BUILD, REVIEW-A, REVIEW-B, ...) is
   stale is outside this slice.
2. **LLR-060's title** says "generated status/run-state" while its detail
   says the run-state half is retired. Kept as written: the detail states the
   retirement, so the row does not claim a live run-state.
3. **LLR-061:** "a worker branch never edits root status" is carried by a
   rule in the worker prompt (pinned by the golden-prompt test), not by a
   refusal on the branch. The row says what the prompt instructs; kept.
4. **LLR-138:** the title's "(dual-home)" and the rationale's "two homes
   during the migration window" describe a window the detail says is over.
   Kept as written (the detail states the single home the code reads).
5. **LLR-150 (WI-1018's B2):** the stale "specs moved out of
   active/<branch>/" is kept as written, as the plan says; B2 stays open for
   WI-1018.
6. **LLR-176:** "excludes docs/log.md by name" is read as "no brief composer's
   code names the activity log", which a new test drives. There is no explicit
   exclusion list; if the clause means one, the row should be held instead.
7. **LLR-177:** its list of redacted credential shapes omits the private-key
   header, which is also redacted. The list is incomplete, not false; kept.
8. **LLR-266:** "claude's route emits stream-json" is true of this
   repository's roster (a new test pins every claude route in
   `docs/agents.toml` to it); the shipped roster template's claude route asks
   for plain JSON, which the adapter also reads. Kept as written; widening it
   is a meaning change.
9. **LLR-309:** "done-when-blessed" (the hook step's name) is kept as the
   step's vocabulary, not a flag.
10. **LLR-319:** the accepted text named a claim function the code does not
    define; the behaviour (the integrator's claim under the dispatch lock) is
    there and driven. The rewrite names the behaviour.
11. **Cases verifying rewritten rows, not amended, that still name code:**
    TC-278 (a private binding function, a verdict flag), TC-331 (fourteen test
    names), TC-326 (twenty-one test names), TC-337 (three loop functions),
    TC-442 (five reader and helper names), TC-254 (a backticked key). None
    needed a text change for the rows here, so none is amended; each would be
    scrubbed whole when it is next amended. The held rows' cases (TC-098,
    TC-137, TC-138, TC-143, TC-147, TC-177, TC-183, TC-184, TC-192) name code
    too, to be scrubbed with their rows' rulings (TC-137's and TC-192's
    methods are drafted already).
12. **Shared causes among the held rows.** LLR-182 and LLR-189 share one
    cause (WI-821's package helper); LLR-188 is LLR-159's question (WI-1104's
    re-cut); LLR-161's wording is SR-144's acceptance's too; LLR-164 may want
    a code change of its own (option b).
13. **The smoke tier after the rulings.** The tier's membership is 4382 against
    `max-tests = 4405`. The held rows' drafted tests hold fifteen in smoke
    modules (the plan round 1, dispatch admission 1, routing and prompts 5,
    the station vocabulary 5, loop order 3), which would leave eight of
    headroom if all land with their rulings; the coordinator's sibling
    reconciliation may want to know before WI-1104's and WI-1105's rows add
    more.

## 12. Rows amended, acts owed, and the sitting's size

*As at `571d33e20`, before the coordinator's rulings; section 13.12 gives
the list and the size now.*

- **Amended, `Accepted`, now drifting** (text only; the evidence cells the tags
  regenerate are traced and owe nothing):
  - design rows (36): LLR-037, LLR-045, LLR-060, LLR-061, LLR-138, LLR-152,
    LLR-154, LLR-163, LLR-174, LLR-175, LLR-176, LLR-177, LLR-196, LLR-208,
    LLR-210, LLR-248, LLR-266, LLR-267, LLR-268, LLR-278, LLR-284, LLR-295,
    LLR-303, LLR-304, LLR-308, LLR-309, LLR-315, LLR-317, LLR-318, LLR-319,
    LLR-370 and LLR-385 (`detail`); LLR-150, LLR-384 and LLR-386 (`detail`,
    `rationale`); LLR-282 (`title`, `detail`, `rationale`);
  - test cases (35): TC-040, TC-060, TC-061, TC-131, TC-144, TC-146, TC-148,
    TC-157, TC-168, TC-169, TC-171, TC-172, TC-191, TC-206, TC-208, TC-242,
    TC-262, TC-263, TC-264, TC-319, TC-320, TC-325, TC-327, TC-334, TC-430 and
    TC-431 (`method`); TC-338 (`expected`); TC-082, TC-292, TC-294, TC-308,
    TC-336, TC-444, TC-445 and TC-446 (`method`, `expected`).

  Owed: each one's re-acceptance (the amendment act), to automated
  adjudication. `docs/ratify/CURRENT.md` lists twenty-four chains, all
  "waiting for automated adjudication": SR-006, SR-026, SR-040, SR-146,
  SR-148, SR-154, SR-156, SR-170, SR-171, SR-172, SR-174, SR-175, SR-176,
  SR-177, SR-178, SR-209, SR-215, SR-220, SR-222, SR-225, SR-228, SR-232,
  SR-234 and SR-237 (SR-232 through TC-327, which also verifies a row under
  it). No SR is amended. TC-278 and TC-337 changed only in their evidence
  (regenerated), and owe nothing.
- **Not amended:** the ten held rows (section 8) and their cases; every
  other row. No id was minted; the watermark did not move. No status moved,
  no snapshot taken, no decision record written, and no Deliverable, spec
  move or log fragment (phase B).

**The sitting's size.** The amendment brief's evidence for these seventy-one
rows, assembled by the amendment brief's own assembler over this tree, is
205,089 characters (the rows' before and after 192,937, the tier questions
8,243, the identity lines 3,159, the rest 750), and the amendment template
14,667: about 220K, under the 400K ceiling, so no split is proposed. The ten
held rows, once ruled and amended with the cases their rulings reach (TC-098,
TC-137, TC-138, TC-143, TC-147, TC-177, TC-183, TC-184 and TC-192; TC-156 and
TC-331 if their wording must follow LLR-161's), would add about 60K at this
sitting's 2.9K an entry: about 280K, still under the ceiling.
<!-- fig: cmd="amendment_brief.amendment_values('.', {'Adjudicates': <the 36 design rows and 35 cases>}), each value's length; wc -c project-trajectory/prompts/adjudicate-amendment.template.md" rev="56149fda8" -->

## 13. The coordinator's rulings (2026-12-05)

Given on sections 8 and 11 over `571d33e20`; applied in `680577df9`. The
principle, as in slices 3 and 4: a clause that states what the code does not
do, and that no need or operator ruling requires, is corrected to what the
code does. **Each corrected row below is a MEANING change the sitting
judges**, said per row, and so is SR-144's acceptance. Each amended row went
before its audit whole again: every clause of title, detail and rationale is
tied to a test its verifying case names; every new or newly tagged test is red
by a one-line breakage (section 13.11); every case whose text must state a
clause is amended, and every cell of every amended row and case (not only the
cells edited, `parameters` included) was scanned by the no-code rule and the
hand scan of section 1. No kit source changed. SN-027, SR-144's one need, says
nothing on which closes carry a report, so no need is touched (ruling 6's
condition); LLR-096, which TC-098 also verifies, names no entry and states no
dispatcher arm, so it is left alone (ruling 1's condition).

The rulings in brief:

| Ruling | Row | Now |
|---|---|---|
| 1 | LLR-132 (TC-098) | one entry handles a PAGE, the dual-plan single-shot round |
| 2 | LLR-143 (TC-137) | the rationale's size comparison dropped; the detail's code names scrubbed |
| 3 | LLR-144 (TC-138) | the three outcome folders; a close into an open folder names no outcome and the merge refuses it |
| 4 | LLR-149 (TC-143) | acceptance and gate rows surface on an operator-held tier |
| 5 | LLR-153 (TC-147) | trigger (b) keyed on an early close's immutable report; re-queue retired; a complete close spot-checked; B6's label untouched |
| 6 | LLR-161 (TC-156) and SR-144's acceptance | a partial close with no report is loud; a cancelled close with no report mints its one disposition on its spec path; no terminal spec silently undisposed |
| 7 | LLR-164 (TC-192) | option (a): the catalogue's freshness step holds it on every branch, and a branch that edits a template commits the regenerated catalogue; the trunk-only enforcement is not built (section 13.12) |
| 8 | LLR-182 (TC-177), LLR-189 (TC-184) | nothing outside the standard library and its own package; the package's own TOML reader |
| 9 | LLR-188 (TC-183) | the exempt set stated: not accepted, drafted or founded |
| 10 | LLR-176 (TC-171) | the log's exclusion by name lives in the shipped templates; no brief composer's code reads or names it |

In each table the left column quotes the accepted clause; "kept verbatim" and
"kept, X now Y" read as in sections 2 to 6; **bold** marks the ruled change.

### 13.1 LLR-132: to the code, one entry handles a PAGE (ruling 1)

**LLR-132** (SR-155; TC-098) — amended: detail, rationale; TC-098 amended: method. **MEANING: one entry, the dual-plan single-shot round, handles a PAGE (the dispatcher's disposition arm is gone); the rationale's "second entry point that would otherwise drift" goes with it.** LLR-096, which TC-098 also verifies, is read whole and left alone: it states no entry ("Commits SELECT or PAGE as one docs-only disposition and regenerates validation. ... a PAGE preserves the round's evidence on disk and never surfaces silently"), so it states no retired arm and owes nothing.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "PAGE acceptance-level mapping" | kept verbatim | — |
| Applies the declared level's continuation semantics to a PAGE **at both the dispatcher disposition and the --dual-plan single-shot round** | **"at the dual-plan single-shot round, the one entry that runs a round and handles its PAGE"** | **new** `tests/test_plan_round.py::test_the_dual_plan_entry_is_the_one_caller_of_the_page_action_map` (the only kit caller of the map is the worker loop's dual-plan entry); the three PAGE runs below go through that entry |
| `page_action(operator_held, keep_nondependent)` over the four cells the retired enum's three words could not span | kept, now "the page-action map, keyed on the operator-held and keep-non-dependent bits, over the four cells ..." | **newly tagged** `tests/test_plan_round.py::test_page_action_maps_the_acceptance_level_and_fails_safe` (all four cells; it keeps TC-070) |
| an operator-held tier pages | kept verbatim | `tests/test_dual_plan_round.py::test_arbiter_disagreement_pages` |
| a loop-held one STALLs | kept verbatim | `::test_arbiter_disagreement_on_a_loop_held_tier_stalls_not_pages` |
| and `None` normalizes to the strictest cell rather than to `bool(None)`'s most permissive one | kept, now "an unset operator-held bit normalizes to the strictest cell rather than to the most permissive one its bare truth value gives" | **new** `tests/test_plan_round.py::test_an_unresolved_operator_held_bit_takes_the_strictest_cell` |
| A PAGE preserves the round's evidence | kept verbatim | **new** `tests/test_dual_plan_round.py::test_a_paged_round_keeps_its_evidence` (both plans, both critiques, both arbiter runs and the PAGE verdict record) |
| the operator-held cell exits NEEDS-OPERATOR | kept verbatim | `::test_arbiter_disagreement_pages` (exit 7) |
| and a loop-held one exits STALL with no human gate | kept verbatim | `::test_arbiter_disagreement_on_a_loop_held_tier_stalls_not_pages`, `::test_arbiter_disagreement_with_keep_nondependent_stalls_not_pages` (exit 4, the keep-going cell of an operator-held tier too) |
| rationale "Split from the disposition row: committing the outcome and deciding whether it stops an operator are independent" | kept verbatim | (reason) |
| rationale "**and the second is shared with a second entry point that would otherwise drift**" | **"and the second lives in one map the entry reads rather than restates, so no entry can drift from it"** | (reason; the one-caller test above) |

**Row rule 3.** Within SR-155 ("PAGE preserves the round's evidence and maps through the declared acceptance level"): the parent names no entry, so one entry neither exceeds nor contradicts it; every other clause is unchanged. TC-098 against LLR-132: its method states the one entry, the four cells, the unset bit, the paged evidence and the three exits, each a clause. TC-098 against LLR-096: the SELECT round filing children that pass the registry validator and the PAGE keeping its evidence are LLR-096's own clauses; nothing in TC-098 contradicts it. TC-098 against SR-155: within its acceptance.

**Tests landed.**
- `test_an_unresolved_operator_held_bit_takes_the_strictest_cell` (test_plan_round, smoke; TC-098, the module tagged TC-070 whole). Breakage: the two normalizing lines removed — red (`'design-check-session' == 'stop-needs-operator'`).
- `test_the_dual_plan_entry_is_the_one_caller_of_the_page_action_map` (test_plan_round, smoke; TC-098). Breakage: a second entry (the dispatcher) asks the map — red (`['agent_loop.py', 'dispatch.py'] == ['agent_loop.py']`).
- `test_a_paged_round_keeps_its_evidence` (test_dual_plan_round, slow; TC-098). Breakage: the PAGE verdict record not written — red.
- Newly tagged TC-098: `test_page_action_maps_the_acceptance_level_and_fails_safe` (test_plan_round, smoke; was TC-070 by its module). Breakage: the loop-held keep-going cell moved — red.

**Case amended.** TC-098 `method`, rewritten whole to the tests its evidence names: the one entry (it said "at both the dispatcher and the --dual-plan single-shot entry"), the SELECT round, the paged evidence, the three exits, the four cells, the unset bit and the one-caller census. Scrubbed: the flag, the keep-going key `keep_nondependent`, the dispatcher's arm. **Also dropped, for the coordinator:** the old method named "regeneration failure, and salvage cases" (LLR-096's), and no test runs either: TC-098's evidence and the dual-plan module hold none. The case no longer states cases it does not run; LLR-096's "validated atomically with their generated views" rests on the SELECT round's validator run only, with no failure-path test. That is a gap in LLR-096's coverage (LLR-096 is outside the slice and not amended), for found-not-fixed. `expected` ("Satisfies SR-155 AcceptanceCriteria via the LLR-096 and LLR-132 detail contracts") unchanged; the registry cell's name kept. TC-098 has no `parameters` cell.

**Considered and kept.** PAGE, SELECT, STALL, NEEDS-OPERATOR (the round's outcomes and the loop's exit labels); "keep-non-dependent" (the authority setting, in words); "registry".

### 13.2 LLR-143: the rationale's size comparison dropped (ruling 2)

**LLR-143** (SR-026; TC-137) — amended: detail, rationale; TC-137 amended:
method. **MEANING: the rationale no longer compares the driver's size with the
dispatcher it replaced (about 400 lines against 4,042); the dispatcher module is
1,605 lines at the base, so the comparison was history, not an obligation. The
detail's clauses are unchanged in meaning (rule 1 only).**

Tests: `test_dispatch` (slow; the module is tagged TC-137 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Plain-launch drive loop (claim->build->integrate)" | kept verbatim | — |
| The scheduling front end a plain agent_loop.py launch runs | kept, now "a plain launch of the loop" | `test_plain_agent_loop_launch_enters_the_drive_mode` |
| serial at lanes=1 (the lanes dial admits more lanes at once | kept verbatim | **landed** `test_a_plain_launch_runs_serial_unless_the_lanes_dial_admits_more` |
| each lane's mechanics are LLR-150's) | kept verbatim | (pointer to the sibling row) |
| each cycle re-derives the ready frontier (schedule.frontier) | kept, now "(the shared schedule's frontier)" | `test_drive_pause_appearing_mid_run_stops_the_next_claim` (the next cycle sees the new state); `test_a_parked_blocked_lane_draws_no_worker_and_the_ready_row_is_claimed` |
| stops claiming under the tracked pause (a parked or finished lane still resumes and merges, and the run exits 8 once nothing is in flight) | kept verbatim | `test_drive_pause_appearing_mid_run_stops_the_next_claim`, `test_a_fresh_launch_under_a_pause_resumes_the_lane_in_flight`, `test_a_pause_with_nothing_in_flight_exits_paused_at_once` |
| refuses on a dirty trunk at the cycle top while no lane is live | kept verbatim | `test_drive_refuses_a_dirty_trunk_before_resuming` |
| (a change confined to agent_common.OPERATOR_ONLY_PATHS, the operator's scratchpad, is not dirt) | kept, now "the operator-only paths" | `test_a_dirty_operator_scratchpad_does_not_stop_the_drive` |
| resumes a parked claimed branch else claims the next queued WI in build order (integrate.claim | kept, now "(the integrator's claim" | `test_drive_resumes_a_parked_branch_and_stalls_on_no_progress`, `test_drive_end_to_end_claims_builds_merges_and_drains` |
| branch name check-ref-format-validated) | kept, now "its branch name validated as a git branch name)" | **landed** `test_a_spec_name_that_is_no_valid_branch_stops_the_run_before_a_claim` |
| launches one worker session on the claimed branch's worktree (agent_loop.py --worktree --wi with the session dials forwarded) | kept, now "(the loop's worker mode on that worktree and work item, with the session dials forwarded)" | `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials` (landed by F2 in phase A; this ruling's two breakages prove it red) |
| merges each finished branch through the serial merge slot (integrate.integrate) counting the WIs merged | kept, now "(the integrator's merge)" | `test_drive_end_to_end_claims_builds_merges_and_drains`, `test_residue_settled_at_barrier_open_is_counted_in_the_drained_banner` ("5 WI(s) integrated this run.") |
| and stops loudly on any composed refusal once the live lanes drain - a stall aborts, an empty frontier drains to exit 0 | kept verbatim | `test_drive_claim_refusal_stops_the_run`, `test_drive_stops_on_failing_landing_checks`, `test_drive_resumes_a_parked_branch_and_stalls_on_no_progress`, `test_drive_empty_frontier_drains_and_exits_zero` |
| A NEEDS-OPERATOR worker does not stop the run: its lane hands back (the WI closes partial and merges) and the run drives on | kept verbatim | `test_a_needs_operator_worker_hands_back_and_the_run_keeps_going` |
| an active/ directory with no branch ref is residue, not a refusal | kept verbatim | `test_a_claim_dir_with_no_branch_ref_no_longer_stops_the_run` |
| A parked claimed branch whose claimed row reads blocked in the shared schedule is left out of resume: it launches no worker, keeps its claim, and the next ready row is claimed; the excluded lane does not count as a stall | kept verbatim | `test_a_parked_blocked_lane_draws_no_worker_and_the_ready_row_is_claimed` |
| A parked lane whose claimed row reads anything else resumes as before | kept verbatim | `test_a_parked_lane_citing_a_ruled_item_still_resumes_first` |
| The session-config preflight applies only when work needs a worker | kept verbatim | `test_drive_unwired_config_still_drains_an_empty_queue_to_zero`, `test_drive_refuses_an_unwired_agent_command_before_claiming` |
| Never pushes | kept verbatim | **landed** `test_a_run_that_claims_builds_and_merges_never_pushes` |
| rationale "Ordering only, no new authority: every refusal stays where it already lives" | kept verbatim | (reason; every refusal the run stops on is a composed part's, as the refusal tests show) |
| rationale ", and the driver is ~400 lines of composition against the 4,042-line dispatcher it replaces" | **dropped (ruling 2): history, not an obligation** | — |

**Row rule 3.** Within SR-026: the drive loop resumes headless from claimed
assignments and trunk history and never blocks on a prompt; its cycle order,
lanes dial, refusals, branch-name check and no-push are this row's design,
below the parent, and none contradicts it. TC-137 verifies SR-026 and LLR-143
only: each sentence added is one of the row's clauses; nothing in it exceeds
SR-026's acceptance (a worker reconciles from its assignment and committed
evidence, the integrator from trunk history, stdin closed).

**Tests landed** (in `tests/test_dispatch.py`, slow, the module tagged TC-137
whole; no new docstring tag needed):
- `test_a_plain_launch_runs_serial_unless_the_lanes_dial_admits_more` (after `test_drive_empty_frontier_drains_and_exits_zero`); breakages: an undeclared dial answers 2 — red; a declared dial ignored (always 1) — red.
- `test_a_spec_name_that_is_no_valid_branch_stops_the_run_before_a_claim` (after `test_drive_claim_refusal_stops_the_run`; a queued spec named `WI-401-bad..name.md`); breakage: the dispatcher's branch-name check dropped — red (the claim's own refusal then stops the run with exit 1 and a different message, so the test asserts the dispatcher's own preflight exit and message).
- `test_a_run_that_claims_builds_and_merges_never_pushes` with its helper `_build_and_close_in_the_lane` (after `test_a_decided_exit_after_the_lane_closed_merges_on_its_declared_outcome`; a bare remote outside the trunk, a full claim-build-merge cycle, the remote holds no ref after); breakage: the drained run pushes every branch to the remote — red.
- Not landed: the phase-A draft `test_the_lane_worker_runs_on_the_claimed_worktree_with_the_dials_forwarded`. F2's `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials` (landed in phase A, same module) asserts the same argv and more; the two drafted breakages were run against it instead: the worker run on the primary checkout — red; the command map not forwarded — red.

**Case amended.** TC-137 `method`: the serial-by-default lanes dial, the
branch-name refusal, the untouched remote and the worker's worktree, work item
and forwarded dials stated (lesson (a)); "agent_common.OPERATOR_ONLY_PATHS" now
"the operator-only paths" and "The plain agent_loop.py launch" now "The plain
launch of the loop" (rule 1, the case going before the sitting whole). Its
`expected` ("Satisfies SR-026 AcceptanceCriteria") is unedited and scanned: the
registry column name only. It has no `parameters` cell.

**Considered and kept.** lanes=1 (the dial's value as written); NEEDS-OPERATOR
(the worker's exit state); active/ (the claim folder); "authority" (an English
word that is also a module stem); TC-137's "AcceptanceCriteria" (the SR
registry's column, as in TC-045 in slice 4); "claim->build->merge->drained
banner" (the passing path, in words).

### 13.3 LLR-144: to the code (ruling 3)

**LLR-144** (SR-144; TC-138) — amended: detail; TC-138 amended: method. **MEANING: the outcome folders are complete/, cancelled/ and partial/, and a close into an open folder names no outcome and the merge refuses it (it no longer reads as a handback).**

Tests: `test_handback` (slow, tagged TC-138 whole), `test_integrate_admission` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "Terminal lane outcomes (handback + quarantine)" | kept verbatim | — |
| close_partial: commits the lane's work as-is | kept, now "The partial close commits ..." | `tests/test_handback.py::test_the_partial_close_lands_terminal_with_its_report_and_finishes_the_branch` (the work committed, the lane clean) |
| moves the one claimed spec to the TERMINAL partial/ (nothing re-claims it, so nothing strands) | kept verbatim | same test; `::test_the_closed_spec_leaves_the_ready_frontier` |
| and writes ONE IMMUTABLE per-close report under docs/handbacks/ naming the claimed outcome, the reason | kept verbatim | `::test_the_partial_close_lands_terminal_with_its_report_and_finishes_the_branch` (claimed outcome, reason, tier, keep list in the report) |
| the commit range | kept verbatim | **new** `::test_the_report_names_the_commit_range_of_the_work_so_far` |
| and the keep/discard split | kept verbatim | the first test (`keep_commits`); `::test_a_partial_report_silent_about_the_keep_discard_split_refuses` |
| A close whose claim holds no work item or more than one refuses before it writes any report or moves, commits or changes anything | kept verbatim | `::test_handback_refuses_a_branch_trunk_holds_no_claim_for`, `::test_a_partial_close_of_a_two_spec_claim_refuses_before_any_report` |
| The report is the close EVENT's identity — immutable so it never moves, unique so a second close is a second document — which is what dissolves the starvation class a mutable dedup proxy re-opens | kept verbatim | `::test_the_report_is_immutable_and_a_refused_close_leaves_no_residue` (the reason rides with it) |
| A second close is refused rather than overwriting the first | kept verbatim | same test |
| and any refusal restores the one report the call wrote | kept verbatim | `::test_a_partial_close_restores_the_single_report_after_move_refusal` |
| the terminal partial/ move alone is the anti-livelock property — the spec never returns to queued/, so the driver cannot claim, hand back and re-claim the same row forever | kept verbatim | `::test_a_close_writes_no_blockref_because_the_folder_is_terminal`, `::test_the_closed_spec_leaves_the_ready_frontier` |
| quarantine: the failure arm - reverts the product paths to the merge base and keeps the failing diff as a checks-inert .patch under docs/work/handback/ | kept, now "The quarantine is the failure arm: it reverts ..." | `::test_quarantine_reverts_the_product_and_keeps_the_failing_diff`, `::test_quarantine_leaves_the_handback_bookkeeping_alone` |
| reading `git diff --name-status -z` as three-field RECORDS so a rename cannot revert the wrong path | kept, the command now "git's NUL-separated name-status diff" | `::test_quarantine_reverts_a_rename_and_keeps_the_failing_file` |
| checking every git return code, and restoring rather than reporting when a revert step fails | kept verbatim | `::test_a_failed_revert_step_refuses_and_restores_rather_than_reporting` |
| Both leave the branch finished, so integrate.branch_outcomes reads the outcome off the spec's DIRECTORY | kept, now "the merge coordinator's outcome read takes the outcome off the spec's DIRECTORY" | `::test_the_partial_close_lands_terminal_with_its_report_and_finishes_the_branch` (finished, outcome partial) |
| - complete/=merged, cancelled/=cancelled, | kept verbatim | **newly tagged** `tests/test_integrate_admission.py::test_the_outcome_is_read_off_the_folder_the_specs_landed_in` |
| **any open folder=handback** - | **"partial/=partial; a close into an open folder names no outcome and the merge refuses it"** | same newly tagged test (partial/ partial); **newly tagged** `tests/test_integrate_admission.py::test_a_close_into_an_OPEN_folder_names_no_outcome_at_all` |
| and every lane ends in a merge | kept verbatim | the close tests (each closed branch is finished and merges) |
| rationale "Making the outcome the directory leaves no fourth answer and no state file that could hold one; partial work lands in trunk where a future WI can find it instead of on a branch nobody will look at." | kept verbatim | (reason) |

**Row rule 3.** Within SR-144 (as amended for ruling 6): every close is terminal and merges like any other branch; a close into an open folder now names no outcome and is refused, which is the terminal-only contract SR-144 states, so the correction brings the child into line with its parent. TC-138 against LLR-144 (the only row it verifies besides SR-144): each added sentence is a clause of the row; "LOUD when a partial close's terminal spec has no report" now matches SR-144's amended acceptance.

**Tests landed.**
- `tests/test_handback.py::test_the_report_names_the_commit_range_of_the_work_so_far` (the report's range runs from the branch's merge base with trunk to a commit on the lane); breakage: the report's commit range written empty — red.
- **newly tagged** TC-138: `tests/test_integrate_admission.py::test_the_outcome_is_read_off_the_folder_the_specs_landed_in`; breakage: partial/ read as the cancelled outcome — red.
- **newly tagged** TC-138: `tests/test_integrate_admission.py::test_a_close_into_an_OPEN_folder_names_no_outcome_at_all`; breakage: queued/ declares an outcome — red.

**Case amended.** TC-138 `method`: the report's four named fields stated; "R-A exempts partial" now "the terminal Deliverable rule exempts partial" and "the --name-status -z stream" now "git's NUL-separated name-status stream" (rule 1); "LOUD when a terminal spec has no report" now "when a partial close's terminal spec has no report" (SR-144's amended acceptance); a sentence added: "The merge reads each close's outcome off the folder its spec landed in - complete/ merged, cancelled/ cancelled, partial/ partial - and a close into an open folder (queued/, draft/ or deferred/) names no outcome and the merge refuses it." Its `expected` is unchanged; it has no `parameters` cell.

**Considered and kept.** docs/handbacks/, docs/work/handback/, partial/, queued/ and the other folders (the work registry's layout and the report home, as vocabulary); ".patch" (the artefact's file kind); "blockref" in TC-138 (a work-item frontmatter key, as vocabulary); "AcceptanceCriteria" in TC-138's expected (the requirement registry's column name, kept as slice 4 kept TC-045's); "handback" and "bookkeeping" (plain words).

### 13.4 LLR-149: to the code (ruling 4)

**LLR-149** (SR-148; TC-143) — amended: detail, rationale; TC-143 amended: method. **MEANING: acceptance/gate rows surface on an operator-held tier, not "under attended" (a retired acceptance level).**

Tests: `test_dispatch_admission` (smoke, tagged TC-143 whole), `test_dispatch` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "§A8 admission: the kind x acceptance-level table + the spine barrier" | kept verbatim | — |
| The dispatcher's one scheduling decision (docs/concurrency-v2.md §A4/§A8), consuming schedule.kind_of - the §A1 classification's enforcement point | kept, now "consuming the scheduler's kind resolution" | **newly tagged** `tests/test_dispatch.py::test_attended_acceptance_row_drains_and_exits_zero_with_the_banner` (the gate row's kind read through the resolution); `tests/test_dispatch_admission.py::test_kind_of_resolves_the_same_kind_classify_keys_its_tables_by`, `::test_kind_of_fails_closed_exactly_where_classify_quarantines` |
| _kind_action is the ruled §A8 table verbatim per kind x operator-held answer (`agent_common.operator_holds`) | kept, now "The kind-action table ... (the shared operator-hold comparison)" | `::test_the_kind_action_table_is_a8_verbatim`, `::test_no_kind_maps_to_a_batch_arm` |
| and an operator-held acceptance/gate row SURFACES even under keep_nondependent — that dial answers whether OTHER lanes keep running, never whether the machine may accept | kept, the dial now "the non-dependent continuation dial" | `::test_keep_nondependent_keeps_non_dependent_work_running` |
| _admission is the barrier as a pure decision: any exclusive-kind frontier row stops new admission (wait) until every lane is back | kept, now "the admission decision is the barrier ..." | `::test_an_exclusive_row_with_a_busy_lane_does_not_admit` |
| then the first spine row admits alone as one exclusive assignment, and remaining spine rows wait for later exclusive turns | kept verbatim | `::test_lanes_back_in_the_station_the_first_spine_row_admits_alone` |
| **acceptance/gate rows surface under attended** (drain, exit 0 naming the open-items cards) | **"acceptance/gate rows surface on an operator-held tier"** (drain, exit 0 naming the open-items cards) | `::test_an_operator_held_tier_surfaces_an_acceptance_row_instead_of_dispatching`; the drain and banner: **newly tagged** `tests/test_dispatch.py::test_attended_acceptance_row_drains_and_exits_zero_with_the_banner`, `::test_surface_banner_names_both_sources_and_never_sums_them` |
| an operator-held acceptance or gate row surfaces even under keep-nondependent, which governs other lanes rather than acceptance and never releases the row's hold | kept verbatim | `::test_keep_nondependent_keeps_non_dependent_work_running` |
| and a row whose acceptance tier is delegated admits one at a time, exclusive | kept verbatim | `::test_a_loop_held_tier_dispatches_gate_rows_exclusive` |
| _lane_count resolves the lanes dial CLI > AGENT_LANES > stack.ini [agent-loop] > 1 | kept, now "the lane count resolves the lanes dial command line > the lanes environment variable > docs/stack.ini [agent-loop] > 1" | `::test_lanes_ladder_cli_over_env_over_stack_ini`, `::test_lanes_malformed_or_sub_one_values_fall_to_serial` |
| (absent key = 1; | kept verbatim | `::test_lanes_absent_key_means_one` |
| the template seeds 2) | kept verbatim | **new** `tests/test_dispatch_admission.py::test_the_template_seeds_two_lanes` |
| gap_census is the empty-frontier ladder's rung-1 seam - unverified in-scope SRs, orphan rows and draft SNs from trace.analyze | kept, now "the gap census ... from the traceability analysis" | `::test_gap_census_names_the_three_gap_classes_mechanically`, `::test_gap_census_is_empty_on_a_repo_with_no_registries` |
| handed to the intake mint helper (docs/concurrency-v2.md §A5.2), never minted in the lane | kept verbatim | **newly tagged** `tests/test_dispatch.py::test_empty_frontier_rung_one_mints_gap_rows_then_drives_them`, `::test_the_census_mint_refusal_stops_the_run_loudly` |
| rationale "The §A4.1 authority flip: admission replaced the claim rung's deleted safety_class refusal, so the policy must live at ONE decision point and be driven as a pure function." | kept, "safety_class" now "safety-class" | (reason); the pure decision is driven by every table test above |

**Row rule 3.** Within SR-148: operator holds apply only from the declared acceptance level and nothing is admitted past an operator-held stop; the surface arm keyed on "operator-held" is that rule, so the correction states the parent's own term where the retired level name stood. TC-143 against LLR-149 (its one row): every added sentence is a clause of the row; the retired level names are gone from the case as from the row.

**Tests landed.**
- `tests/test_dispatch_admission.py::test_the_template_seeds_two_lanes` (smoke; the shipped stack profile's lanes dial is 2); breakage: the template seeds 3 — red.
- **newly tagged** TC-143 (the module is tagged TC-137, TC-144, TC-148; each test now also carries "Implements: TC-143"):
  - `tests/test_dispatch.py::test_attended_acceptance_row_drains_and_exits_zero_with_the_banner`; breakage: the frontier's kinds not read through the kind resolution (every row "ordinary") — red (the acceptance row dispatched).
  - `::test_surface_banner_names_both_sources_and_never_sums_them`; breakage: the banner's mixed arm dropped — red.
  - `::test_empty_frontier_rung_one_mints_gap_rows_then_drives_them`; breakage: the census not handed to the intake mint — red.
  - `::test_the_census_mint_refusal_stops_the_run_loudly`; breakage: the mint's refusal not said — red.
- The ruled clause's existing driver, `tests/test_dispatch_admission.py::test_an_operator_held_tier_surfaces_an_acceptance_row_instead_of_dispatching`; breakage: an operator-held tier dispatches acceptance/gate rows exclusive — red.

**Case amended.** TC-143 `method`: the retired levels ("attended surfaces ..., single-approve keeps ..., autonomous dispatches ...") now "an operator-held tier surfaces acceptance/gate rows, and under keep-nondependent keeps non-dependent work running while the held acceptance/gate rows drain and surface at its close without releasing their hold; a loop-held tier dispatches them exclusive one at a time"; "CLI > AGENT_LANES > stack.ini" now "the command line > the lanes environment variable > docs/stack.ini", with "the shipped stack profile seeds 2" added; `gap_census`, `kind_of`, `classify` and "[]" now "the gap census", "the kind resolution", "the classifier" and "empty" (rule 1); and the loop's sentence added: "Run the dispatch loop on real repositories: an operator-held acceptance row with ordinary work behind it drains and exits 0 with a banner naming the queued row and the open-items cards, dispatching nothing, its kind read through the kind resolution; the banner names cards and queued rows separately and never sums them; an empty frontier hands its census to the intake mint, whose gap rows the loop then drives, and a mint refusal stops the run loudly." Its `expected` is unchanged; it has no `parameters` cell.

**Considered and kept.** docs/concurrency-v2.md and §A1/§A4/§A5.2/§A8 (the ruled design document and its sections, cited as accepted); docs/stack.ini (a boundary file, admitted in a design row and a case); "keep-nondependent" (the dial's own name, hyphenated); "AcceptanceCriteria" in TC-143's expected (the column name); "authority" (a plain word in the rationale).

### 13.5 LLR-153: to the code (ruling 5)

**LLR-153** (SR-174, SR-228; TC-147) — amended: detail; TC-147 amended: method. **MEANING: trigger (b) is an early close in the landing (partial or cancelled), keyed off the close's own immutable report, no longer "a merged spec carrying ## Handback"; its outcome list loses the retired re-queue and reads "draft a successor"; a complete close is spot-checked at the declared rate; the report-less arms are pointed to LLR-161.** Everything else is rule 1 only (eight code names).

Tests: `test_intake` and `test_intake_held_act` (slow; both tag TC-147 whole); newly tagged TC-147: two in `test_id_watermark` (smoke), one in `test_integrate_admission` (slow).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The unified trunk-side intake mint + the context block + the acceptance-level arms" | kept verbatim | — |
| The mint invariant: a WI id is created only by a trunk commit or this helper - lanes never mint | kept verbatim | **newly tagged** `tests/test_integrate_admission.py::test_a_branch_that_mints_a_foreign_id_is_refused_at_the_merge_slot` |
| next_wi_id counts from max(the docs/id-watermark mark, the sweep of every spec FILENAME under docs/work/ and docs/archive/work/, active/<branch>/ included) + 1 | kept, "next_wi_id" now "The next id" | `test_the_id_is_max_plus_one_over_every_status_directory`; the archive root: the sweep test at `test_intake.py` "the mint sweeps both roots" |
| - never max(live) alone, so an id freed by a deleted spec is never re-issued - | kept verbatim | **newly tagged** `tests/test_id_watermark.py::test_the_mint_does_not_reissue_a_deleted_id` |
| and trace.read_watermark's refusal on an absent or malformed mark is deliberately NOT caught: a mint with no record of what has been allocated must not proceed on a guess (TC-158, IF-101) | kept, now "the watermark reader's refusal" | **newly tagged** `tests/test_id_watermark.py::test_the_mint_refuses_when_the_mark_is_missing` |
| Four triggers, serial by construction | kept verbatim | (frame) |
| (a) the accepted/routed-cell diff on the merged commit via check_trajectory.staged_spine_amendments, whose walk covers the SR, LLR, TC, SN, DA and SUR tiers -> one adjudication row listing each changed row/cell/before-after (routed traced cells: SR SN-Refs and Boundary-Refs, LLR SR-Refs and TC Verifies per the declared cell split) | kept, now "via the staged spine-amendment walk, which covers" | `test_a_accepted_cell_diff_mints_one_adjudication_row`, `test_a_routed_traced_repoint_mints_and_a_silent_traced_edit_does_not`, `test_an_amended_accepted_need_mints_one_amendment_row`, `test_amended_accepted_assumption_and_surrogate_mint_one_row` |
| **(b) a merged spec carrying ## Handback -> the disposition row (outcomes cancel / defer / re-queue with drafted follow-up / surface an open item;** | **"(b) an early close in the landing (a partial or cancelled outcome), keyed off the close's own immutable report -> the disposition row (outcomes cancel / defer / draft a successor / surface an open item - re-queue is retired;"** | `test_a_merged_handback_mints_the_disposition_row` (the four outcomes in the title, "re-queue" absent, the title keyed on the report path), `test_a_second_intake_for_the_same_handback_is_deduped`, `test_a_second_close_of_the_same_row_mints_a_second_disposition`, `test_a_merged_handback_mints_from_the_archive_home_too` |
| NEVER minted for an adjudication row - no recursion, and handback.hand_back refuses the act itself) | kept, "handback.hand_back refuses the act itself" now "the hand-back act refuses itself" | `test_a_handed_back_adjudication_row_mints_no_second_disposition` |
| **(new) while a complete close is spot-checked at the declared rate (the report-less arms are LLR-161's)** | **added, to the code** | the sweep tests that assert the spot-check of the sampled close (`test_intake.py`, "spot-check the clean close of WI-008") and its absence for an unsampled id (WI-007); the report-less arms are driven under LLR-161's case |
| (c) the dispatcher's gap census -> concrete gap-closure rows, deduped against every existing row | kept verbatim | `test_the_census_mints_gap_rows_and_dedupes_on_rerun` |
| (d) a recorded verdict in the merged range whose latest amendment ruling on a row is MEANING ... in the mint's one commit | kept verbatim (B6's label "(d)" untouched) | `test_intake_held_act.py` (whole) |
| The command re-accepts every row it names and never names a verdict, the act being the operator's, and the item's option (a) directs ... | kept verbatim | `test_intake_held_act.py` (the minted command run through the real act; the widened act of option (a)) |
| Every other non-refusing state writes nothing, and a row left over ... stays on the amendment row | kept verbatim | `test_intake_held_act.py` (CLARITY, released, equal to the copy, unrecorded verdict, off its bound text) |
| Where a landing owes an open item ... and the open-items registry is not the TOML carrier, the mint refuses by naming the carrier, writes nothing ... and the merge stands; recovery is converting the carrier and then sweeping the range | kept verbatim | `test_the_oi_mint_refuses_on_a_non_toml_registry`; `test_intake_held_act.py` (non-TOML arm) |
| A row sat more than once reads at its latest recorded verdict in the range. A replay mints no second item | kept verbatim | `test_intake_held_act.py` |
| Drafts-not-mints: a merged adjudication row's ## Dispositions fenced-toml drafts mint at ITS merge, validated loudly | kept verbatim | `test_a_merged_adjudication_rows_dispositions_are_minted_at_its_merge`, `test_a_malformed_disposition_block_refuses_and_mints_nothing`, `test_a_draft_declaring_the_adjudication_kind_is_refused` |
| a draft carrying an [open_item] table also mints a pending open item ... reads blocked until the ruling, and a draft with no SpecRef gets the item's own registry record as its SpecRef | kept verbatim | `test_the_close_mints_a_pending_oi_that_gates_the_successor`, `test_the_minted_open_item_carries_the_adjudicators_brief_verbatim` |
| Tier signals are measurable (rows touched, gate delta, handback reason class) | kept verbatim | `test_a_merged_handback_mints_the_disposition_row` (the report's typed tier routes strong) |
| context_block renders the registry joins (cancelled precedent WITH REASONS first, the pending OIs ..., the LLR/TC code map ... or the word unplaced, the CMP knowledge packs and IF seams ..., precedent reviews) - advisory-never-gating, three consumers; an open item's wi_refs joins nothing | kept, "context_block" now "The context block" | `test_the_context_block_renders_from_real_joins_in_failure_cost_order`, `test_the_context_block_is_advisory_never_gating`, `test_minted_rows_carry_the_context_block` |
| flip_verified resolves the hold from the acceptance dial: held prints a recommendation and writes nothing; released requests the flip, but _apply_flips skips an already Accepted row and refuses every other Status by name, so it writes nothing; an unreadable dial or stage reads as held | kept, now "The verified-flip step", "the flip writer" | `test_under_attended_adjudication_recommends_and_never_flips`, `test_below_the_operator_dial_a_NON_FLIPPABLE_row_is_NAMED_not_skipped`, `test_a_row_already_at_the_written_value_is_the_ONE_silent_skip`, `test_an_unreadable_dial_or_stage_fails_toward_recommend` |
| adjudication_action(operator_held, verdict) returns flip when released, reaccept when held with a CLARITY verdict, and recommend otherwise | kept, now "The adjudication-action policy, given whether the operator holds the rung and the verdict, returns ..." | the policy assertions in `test_intake.py` (flip, reaccept, recommend) |
| The mint commit mirrors the claim's bookkeeping shape; every derived title is deterministic, so the sweep CLI re-run is idempotent | kept verbatim | `test_a_range_sweep_run_twice_mints_nothing_the_second_time`, `test_the_amendment_mint_is_idempotent_across_a_rerun` |
| An adopts-only disposition block allocates no id; a standing row found by exact title whose lineage differs refuses the mint before any write, while one on the draft's own lineage stands; and every replay re-points to the full successor set | kept verbatim | the lineage and replay tests TC-147's evidence names |
| Trigger (a) excludes only records the merged range already settled under LLR-364 and the rows the operator row carries | kept verbatim | `test_intake_held_act.py` (rows the operator row carries leave the amendment row); the settled filter: LLR-364's tests in the same module |
| rationale | unchanged | (reason) |

**Row rule 3.** Within SR-174: work items allocated on trunk alone, from the recorded mark, never re-issued, a lane's own mint refused; trigger (b)'s new key is the same allocation rule applied to one more event. Within SR-228: the adjudication-action policy re-accepts on a held rung only with a CLARITY verdict, unchanged. **TC-147 against every row it verifies:** LLR-153 (each added sentence is one of its clauses); LLR-364 (the settled filter: nothing added touches it); SR-148, SR-178, IF-091, IF-224 (nothing added names their contracts); SR-174 (the foreign-id refusal and the mark are its acceptance: "allocation counts from the recorded high-water mark", "an identity freed by deleting its record is not re-issued").

**Tests landed.** No new function: three existing tests newly tagged TC-147.
- `test_the_mint_does_not_reissue_a_deleted_id` (`test_id_watermark`, smoke); breakage: the next id counted from the live ids instead of the mark — red.
- `test_the_mint_refuses_when_the_mark_is_missing` (`test_id_watermark`, smoke); breakage: the same — red (no refusal).
- `test_a_branch_that_mints_a_foreign_id_is_refused_at_the_merge_slot` (`test_integrate_admission`, slow); breakage: the slot's mint rung admitting a foreign added spec — red.

**Case amended.** TC-147 `method`: `adjudication_action` and the frontmatter key `checks_stage` scrubbed; "a merged handback" now "a merged early close", with its outcome list (no re-queue) and the clean-close spot-check stated; the foreign-id refusal, the mark-based next id and the no-mark refusal stated (the newly tagged tests assert them). Every cell scanned: the unedited `expected` keeps "AcceptanceCriteria" (the cell's name).

**WI-1018 B6.** Not closed. B6 is "LLR-153 labels its new trigger (d) where its module says (f)" (WI-1017's Deliverable, case B6): the row still lists the held-MEANING trigger as "(d)", while the module's docstring letters it "(f)" and gives "(d)" to drafts-not-mints, which the row states unlettered. What is left of B6 is exactly that label: the row's "(d)" on the held-act trigger. This ruling corrected trigger (b) only.

**Considered and kept.** docs/id-watermark, docs/work/, docs/archive/work/, active/<branch>/ (paths); SN-Refs, Boundary-Refs, SR-Refs, Verifies, SpecRef (registry cells); `[open_item]` and `wi_refs` (the draft table's and the open-items registry's names); "## Dispositions", "## Context" (spec sections); planmode=dual in TC-147 (a frontmatter key and value); "bookkeeping", "census", "handback", "pending", "registry" (English; the scan reads them as module stems).

### 13.6 LLR-161 and SR-144: to the code (ruling 6)

**LLR-161** (SR-144; TC-156, TC-331) — amended: detail, rationale; TC-156 amended: method. **SR-144** — amended: acceptance_criteria (its requirement untouched). **MEANING: a partial close's terminal spec with no report is loud; a cancelled close with no report mints its one disposition titled on its terminal spec path; the report-path title key applies to a reported close.** SN-027 (SR-144's one need) says nothing on reports or dispositions; no need was found that says otherwise.

Tests: `test_handback` and `test_intake` (both slow, each tagged TC-156 whole).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The close ritual and the disposition it owes" | kept verbatim | — |
| `close_partial` writes the report FIRST (it is the event's identity) | kept, now "The partial close writes ..." | `tests/test_handback.py::test_a_partial_close_restores_the_single_report_after_move_refusal` (the report is on disk when the move fails) |
| refuses when one already exists | kept verbatim | `::test_the_report_is_immutable_and_a_refused_close_leaves_no_residue` |
| and restores the one report it wrote on any refusal, so a refused close leaves no report behind | kept verbatim | `::test_a_partial_close_restores_the_single_report_after_move_refusal` |
| **`intake._close_drafts` titles the disposition on the report PATH and nothing else** | **"The disposition sweep titles a reported close's disposition on the report PATH and nothing else"** | `tests/test_intake.py::test_a_merged_handback_mints_the_disposition_row`, `::test_a_second_close_of_the_same_row_mints_a_second_disposition` |
| **and says so LOUDLY when a terminal spec has no report rather than minting zero rows quietly** | **"and says so LOUDLY when a partial close's terminal spec has no report rather than minting zero rows quietly"** | `tests/test_handback.py::test_a_terminal_spec_with_no_close_report_is_LOUD` (nothing minted); **new** `::test_a_partial_spec_with_no_report_says_so_on_the_error_stream` (the line names the row and the missing report) |
| — | **added: "a cancelled close with no report mints its one disposition titled on its terminal spec path, so no terminal spec is left silently undisposed"** | **new** `tests/test_handback.py::test_a_cancelled_close_with_no_report_mints_one_disposition_on_its_spec_path` |
| Every partial and cancelled close earns exactly one disposition row — a re-sweep mints none | kept verbatim | `tests/test_intake.py::test_a_merged_handback_mints_the_disposition_row` (one row), `::test_a_second_intake_for_the_same_handback_is_deduped`, `::test_a_range_sweep_run_twice_mints_nothing_the_second_time`; the new cancelled test (exactly one) |
| a genuinely second close is a second report and so a second row | kept verbatim | `tests/test_intake.py::test_a_second_close_of_the_same_row_mints_a_second_disposition` |
| and a disposition row never mints a disposition for itself (refused at both ends) | kept verbatim | `tests/test_handback.py::test_a_disposition_rows_own_handback_is_refused_structurally`, `tests/test_intake.py::test_a_handed_back_adjudication_row_mints_no_second_disposition` |
| a complete close is spot-checked at the declared rate rather than gated | kept verbatim | `tests/test_intake.py::test_merged_needs_a_real_range_and_the_lane_branch`, `::test_a_sweep_after_a_hand_merge_runs_the_merge_checkpoint` (every Nth id) |
| continuing partial work drafts a successor carrying explicit lineage that survives the id change, never re-opening a terminal row | kept verbatim | `tests/test_intake.py::test_a_drafted_successor_keeps_its_supersedes_lineage_at_the_mint` |
| A disposition that owes a successor drafts one or adopts an already-filed one that supersedes the disposed row | kept verbatim | `tests/test_handback.py::test_an_adoption_of_a_superseding_row_closes_and_writes_the_record`, `::test_a_drafted_successor_beside_an_adoption_still_mints`, `::test_the_refusal_invariant_stops_a_disposition_with_no_successor` |
| rationale "The path is the only token in the event's identity that cannot move. Folding the report's `claimed_outcome` in as well was rejected: ..." | kept, the backticked field now "the report's claimed outcome" | (reason) |

**SR-144's acceptance.** "a terminal spec with no report is LOUD rather than silently un-disposed" now reads "a partial close's terminal spec with no report is LOUD, and a cancelled close with no report mints its one disposition titled on its terminal spec path, so no terminal spec is left silently un-disposed"; every other clause unchanged.

**Row rule 3.** LLR-161 within SR-144 (as amended): the row now states the parent's split exactly (partial loud, cancelled disposed on its spec path), and its remaining clauses are the parent's refusals and the record's identity. SR-144 within SN-027: the need asks for parallel work whose failures leave a clean, reviewable state; a disposition for every early close is that, and nothing in SN-027 speaks to which closes carry a report. SR-144's other children: LLR-144 (amended, ruling 3, the folders), LLR-167 (already states "its report-less cancellation ... rows declare none" for the disposition brief, agreeing), LLR-182 and LLR-189 (the vocabulary and the report's shape, untouched by this clause): none contradicts the amended acceptance. TC-156 against LLR-161 (and SR-144, SR-148): the amended sentence is the row's clause and SR-144's acceptance. TC-331 is not amended (no LLR-161 clause it states moved), so it does not go before the sitting; TC-138 (LLR-144's) now says "a partial close's terminal spec", in line with the amended acceptance.

**Tests landed.**
- `tests/test_handback.py::test_a_partial_spec_with_no_report_says_so_on_the_error_stream` (the sweep mints nothing and names the row and "NO per-close report exists" on the error stream); breakage: the missing-report line printed on the output stream — red.
- `tests/test_handback.py::test_a_cancelled_close_with_no_report_mints_one_disposition_on_its_spec_path` (one disposition, titled "the cancellation recorded at docs/work/cancelled/WI-401-widget.md", and no missing-report line); breakage: the report-less cancelled arm removed — red (nothing minted).

**Case amended.** TC-156 `method`: "a terminal spec with no report is loud" now "a partial close's terminal spec with no report is loud on the error stream and mints nothing, a cancelled close with no report mints its one disposition titled on its terminal spec path". Its `expected` unchanged (it cites "SR-144 AcceptanceCriteria", the column name); no `parameters` cell. Every cell scanned: no code name.

**Considered and kept.** "LOUD", "PATH" (the accepted emphasis); "AcceptanceCriteria" in TC-156's expected (the column name); the SR cell scanned as a requirement row (no file, no code token).

### 13.7 LLR-164: option (a), the clause narrowed to what the declaration does (ruling 7)

**LLR-164** (SR-146; TC-192) — amended: detail, rationale; TC-192 amended: method. **MEANING: "so the trunk lane owns it and a work branch never commits it" becomes what the declaration does: the catalogue's freshness step holds it on every branch and does not stand down on a claimed work branch, so a branch that edits a template or a composed fragment commits the regenerated catalogue.** The trunk-only enforcement the accepted text promised is not built (the step is not in the trunk-only set, and no rung refuses a branch commit of the file); the coordinator's ruling cuts that unmet obligation rather than building it (F-5's LLR-124 precedent), for the record's found-not-fixed.

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The generated prompt catalogue and its freshness gate" | kept verbatim | — |
| `render` is PURE — it takes no arguments | kept, "`render`" now "The catalogue render" | **new** `test_the_catalogue_render_takes_nothing_and_reads_only_its_two_sources` (the signature is empty) |
| and reads only the shipped templates and composed fragments | kept verbatim | same **new** test (with both row readers stubbed, the tables are exactly their rows) |
| so `--check` and the write path cannot disagree about what "current" means | kept, "`--check`" now "the freshness check" | (reason) |
| The catalogue carries template rows | kept verbatim | `test_the_catalogue_lists_every_shipped_prompt_with_its_digest` |
| and a Composed fragments table with each fragment's file, digest and filled slot | kept verbatim | **new** `test_the_fragments_table_lists_each_fragments_file_digest_and_slot` |
| a `PromptError` from either source fails generation before any write and fails `--check`, leaving the previous catalogue in place and the gate failing | kept, now "a prompt-render refusal ... fails the freshness check ..." | fragments: `test_an_unreadable_home_fails_generation_and_the_check`; templates: **new** `test_an_unreadable_template_fails_generation_and_the_check` |
| `--check` compares on NORMALIZED line endings ... a CRLF checkout is not a stale catalogue | kept, "`--check`" now "The freshness check" | **new** `test_a_crlf_checkout_of_the_catalogue_is_not_stale`; the digest half `test_a_template_edit_moves_its_digest_and_so_the_catalogue`, `test_a_line_ending_difference_in_the_home_is_not_an_edit` |
| The file is declared in `docs/stack.ini [generated]` as kind `promptcatalog` | kept (backticks dropped) | **new** `test_the_catalogue_is_declared_generated_and_held_fresh_on_a_work_branch` (the stack profile's row and its kind) |
| **so the trunk lane owns it and a work branch never commits it** | **"and its freshness step holds it on every branch: unlike the trunk-only artifacts, the step does not stand down on a claimed work branch, so a branch that edits a template or a composed fragment commits the regenerated catalogue to pass its own commit floor"** | same **new** test (on a claimed work branch the catalogue's step is not skipped, while a trunk-only step is); `tests/test_generated_freshness_wiring.py::test_prompt_catalog_step_reds_when_a_template_changes` and `::..._when_the_composed_question_home_changes` (the commit-floor step fails on the edited source and passes once the catalogue is regenerated) |
| rationale "A generated artifact nobody re-generates is a document that lies ..." | kept verbatim | (reason) |
| rationale "Same contract `gen_arch_map --check` and `gen_skills_index --check` hold." | kept, now "Same contract the architecture map's and the skills index's freshness checks hold." | (reason) |

**Row rule 3.** Within SR-146 ("listed by digest in a freshness-gated generated catalogue"; "`--check` fails when stale; a line-ending difference is not a digest change"): the narrowed clause states how the catalogue's freshness gate applies on a work branch, which the parent leaves to design; it neither exceeds nor contradicts it. TC-192 against LLR-164: every sentence is one of its clauses. TC-192 against LLR-162 (outside the slice): LLR-162's clauses its tests assert are kept (every shipped key and digest in the catalogue, the fragments listed with file, slot and digest, a fragment absent, undecodable or empty refusing generation); nothing contradicts it. TC-192 against SR-146: within its acceptance.

**Tests landed** (all in `tests/test_routing_and_prompts.py`, smoke, after the unreadable-home test, each tagged TC-192; the module is tagged TC-157 whole; each drives the module-level catalogue object, the one the copy fixture patches):
- `test_the_catalogue_render_takes_nothing_and_reads_only_its_two_sources`. Breakages: the render takes a parameter — red; a third row source — red.
- `test_the_fragments_table_lists_each_fragments_file_digest_and_slot`. Breakage: the fragments table drops the filled slot — red.
- `test_an_unreadable_template_fails_generation_and_the_check`. Breakage: an undecodable template digested instead of refused — red.
- `test_a_crlf_checkout_of_the_catalogue_is_not_stale`. Breakage: the check reads the catalogue's raw bytes and compares raw line endings — red. (The text read folds line endings before the explicit fold, so dropping either alone stays green; the breakage is one replace of the read and the compare together.)
- `test_the_catalogue_is_declared_generated_and_held_fresh_on_a_work_branch`. Breakages: the catalogue declared under another kind — red; the catalogue's step added to the trunk-only set (it then stands down on a claimed branch) — red.

**Case amended.** TC-192 `method`, rewritten whole in contract terms: its test names, module names, function names (`gen_prompt_catalog.render`, `prompts.KIT_PROMPTS`, `prompts.catalog_rows()`, `catalog.main`), the flag and the step script removed; the clauses the new tests drive stated; "six declared slots" now "its declared slots" (the act brief carries seven since `scripts` joined; the test asserts the set). `expected` ("Satisfies the acceptance folded into LLR-164 (parent SR-146)") unchanged. TC-192 has no `parameters` cell.

**Considered and kept.** docs/stack.ini, [generated], promptcatalog (a boundary file named at the design tier, its section and the row's kind as the profile writes it); "Composed fragments" (the catalogue's table heading); NORMALIZED, PURE, CRLF (emphasis and the line-ending name).

**For the builder (found, not fixed).** The trunk-only enforcement of the catalogue is not built: the `prompt-catalog` step is not among the steps that stand down on a claimed branch, and no rung refuses a lane commit of the catalogue; lanes commit it (this branch's `1f85514c8`, WI-1024's `d40bccd97`). The ruling cuts the clause to what the code does rather than building the enforcement.

### 13.8 LLR-182 and LLR-189: to the code (ruling 8)

**LLR-182** (SR-144; TC-177) — amended: detail, rationale; TC-177 amended: method. **MEANING: the module imports nothing outside the standard library and its own package (not "nothing").**

Tests: `test_kitlib_station` (smoke; each test tags its own case), `test_import_layers` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The lane-close terminal-outcome vocabulary, one home below its readers" | kept verbatim | — |
| The three terminal states a lane can close into, as a str-subclassing enum (Outcome) | kept, now "as a closed enumeration whose members are strings" | **newly tagged** `tests/test_kitlib_station.py::test_the_outcomes_are_strings_so_no_caller_had_to_move` |
| the declaring docs/work/ status directory each one is named by (OUTCOME_DIRS, immutable) | kept, now "(the outcome-directory table, immutable)" | **newly tagged** `::test_the_table_is_immutable_and_holds_only_terminal_states`; `::test_outcome_of_names_one_outcome_or_none` |
| the Checks-Passed: trailer label the station render draws | kept verbatim | **new** `::test_the_station_render_draws_the_passed_checks_label` |
| and outcome_of, which answers which SINGLE outcome a set of status directories names and answers None for BOTH ways the set fails to name one - naming no declared directory, and naming two | kept, now "the single-outcome decision ... answers no outcome for BOTH ways ..." | `::test_outcome_of_names_one_outcome_or_none` |
| Reading a branch tree stays in the merge coordinator, which is where the effect belongs | kept verbatim | **new** `::test_the_module_imports_nothing_outside_the_standard_library_and_its_package` (no script, no git in the module); the decision run on strings alone |
| **this module holds only the decision, so it imports nothing** | **"so it imports nothing outside the standard library and its own package"** | same **new** test |
| and is exercisable without a repository | kept verbatim | `::test_outcome_of_names_one_outcome_or_none` (no repository) |
| The merge coordinator re-exports OUTCOME_DIRS and CHECKS_PASSED under their former names, so no caller had to move to gain the type | kept, now "re-exports the outcome-directory table and the passed-checks label" | **newly tagged** `::test_the_merge_coordinator_still_exports_the_former_names` |
| rationale: a vocabulary several layers read sits below them; the old home made the dashboard import a mutation coordinator, an edge of the strongly connected component; moving it down cut the edge and removed two modules from the cycle | kept verbatim | (reason); `tests/test_import_layers.py::test_a_view_never_imports_a_lifecycle_service`, `::test_the_graph_sees_imports_inside_function_bodies`, `::test_no_new_import_cycle` (TC-177's evidence) |
| rationale: the component tag is single deliberately | kept verbatim | **new** `::test_the_vocabulary_has_one_cross_component_reader_through_its_seam` |
| rationale: "the tag STAYS `CMP-008`, unmoved and NOT added to the declared shared-kernel surface" | kept, the backticks dropped | same **new** test |
| rationale: "Unlike config/git/registry/ladder/stage, this module has exactly one real cross-component consumer - scripts/traj_panels reading the render leaf's own vocabulary - and that single edge was already given its own declared, policed seam (IF-093)" | kept, now "Unlike the shared configuration, git, registry, ladder and stage helpers, ... - the dashboard's panel render reading ..." | same **new** test |
| rationale: folding it into the kernel declaration would silence an edge | kept verbatim | (reason) |

**Row rule 3.** Within SR-144: the vocabulary of the terminal outcomes every close is named by; the import correction concerns the module's dependencies, below the parent. TC-177 against LLR-182 (its one row): each added sentence is a clause of the row (detail or rationale).

**Tests landed** (all in `tests/test_kitlib_station.py`, smoke).
- `test_the_station_render_draws_the_passed_checks_label`; breakage: the render draws a literal label instead of the vocabulary's — red.
- `test_the_module_imports_nothing_outside_the_standard_library_and_its_package` (TC-177, TC-184); breakage: the vocabulary imports a script (the scheduler) — red.
- `test_the_vocabulary_has_one_cross_component_reader_through_its_seam`; breakages: the vocabulary's tag moved to CMP-006 — red; a second CMP-009 module imports the vocabulary — red.
- **newly tagged** TC-177: `test_the_outcomes_are_strings_so_no_caller_had_to_move` (breakage: the outcomes a plain enumeration — red), `test_the_table_is_immutable_and_holds_only_terminal_states` (breakage: the table a mutable dict — red), `test_the_merge_coordinator_still_exports_the_former_names` (breakage: the merge coordinator stops re-exporting the table — red).

**Case amended.** TC-177 `method`: `outcome_of` now "the single-outcome decision" (rule 1), and a sentence added: "The outcomes are a closed enumeration whose members are strings; the directory table is immutable and holds only the three terminal folders; the station render draws the vocabulary's own passed-checks label; the merge coordinator re-exports the table and the label as the vocabulary's own objects; the module imports nothing outside the standard library and its own package; its component tag is single and off the declared shared-kernel surface, and its one reader outside that component is the station render, across IF-093." Its `expected` names no code; no `parameters` cell.

**Considered and kept.** "Checks-Passed:" (the trailer's own text, not a code name); docs/work/ (the registry layout); CMP-008, IF-093 (row ids); "registry", "station" (plain words). The station-vocabulary test module tagged TC-184 whole, so its TC-177 tests also counted for TC-184, which states the report half only (review lesson (e)); the builder removed the module's whole tag, each test now naming its own case, and TC-184's evidence names its four tests by node.

**LLR-189** (SR-144; TC-184) — amended: detail; TC-184 amended: method. **MEANING: the frontmatter parse calls the package's own TOML reader (not "the TOML reader directly").**

Tests: `test_kitlib_station` (smoke; its TC-184 tests by node), `test_handback` (slow; tagged TC-184 whole), `test_import_layers` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The per-close report's shape, one home below the module that writes it and the one that refuses on it" | kept verbatim | — |
| The decision half of the immutable per-close record ..., sited beside the outcome vocabulary it belongs to | kept verbatim | **new** `tests/test_kitlib_station.py::test_the_report_shape_lives_with_the_vocabulary_and_the_writer_re_exports_it` |
| report_path is the event identity - the work item and the branch, a pair that cannot close twice | kept, now "The report path is ..." | same **new** test (the path is the work item and the branch, and differs per branch); `tests/test_handback.py::test_the_report_is_immutable_and_a_refused_close_leaves_no_residue` |
| and it is what lets a disposition dedupe on positive provenance instead of reconstructing the event | kept verbatim | (reason); `tests/test_handback.py` disposition tests |
| render_report writes TOML frontmatter carrying every field anything downstream keys off, typed rather than prose, so a review tier is read from a field and never from a substring of a reason | kept, now "The report renderer writes ..." | `tests/test_handback.py::test_the_partial_close_lands_terminal_with_its_report_and_finishes_the_branch` (typed fields, the tier read back) |
| read_report parses the first frontmatter fence and answers None for all three ways it fails - no fence, unparseable, not a mapping - because every caller refuses on any of them | kept, now "The report reader ... answers nothing for ..." | **new** `tests/test_kitlib_station.py::test_the_report_reader_answers_none_for_each_way_it_fails` |
| report_refusal is the merge slot's rung: a close claiming an outcome outside the declared set is refused | kept, now "The report refusal is the merge slot's rung" | **new** `::test_a_report_claiming_an_outcome_outside_the_declared_set_is_refused` |
| and a partial close silent about the keep and discard split is refused by name, since ... a hand cleanup | kept verbatim | `tests/test_handback.py::test_a_partial_report_silent_about_the_keep_discard_split_refuses` |
| WHAT STAYED WHERE THE EFFECT IS: writing the report, moving the specs and reverting a quarantined diff are worktree and git effects and remain in the module that performs them | kept verbatim | the close and quarantine tests in `tests/test_handback.py` |
| which re-exports every name above so no caller moved | kept verbatim | the first **new** test (each of the four names in the writer is the vocabulary module's own) |
| Stdlib only, like every module of this package | kept verbatim | **new** `tests/test_kitlib_station.py::test_the_module_imports_nothing_outside_the_standard_library_and_its_package` |
| **which is why the frontmatter parse calls the TOML reader directly instead of the shared script helper** | **"calls the package's own TOML reader instead of the shared script helper"** | the reader test (a stand-in for the package's reader is what the parse returns) |
| rationale (four sentences: the split across two modules, the back edge the merge coordinator's deferred import made, moving the shape down cut it, decision versus effect) | kept verbatim | (reason); **newly tagged** `tests/test_import_layers.py::test_a_lifecycle_edge_never_points_up` (the merge coordinator imports no closing module), `::test_no_new_import_cycle`, `::test_the_graph_sees_imports_inside_function_bodies` |

**Row rule 3.** Within SR-144: the record's shape, the refusal of an outcome outside the declared set and of a silent split; the reader correction concerns where the parse goes, below the parent. TC-184 against LLR-189 (its one row): each added sentence is a clause of the row.

**Tests landed** (in `tests/test_kitlib_station.py`, smoke).
- `test_the_report_shape_lives_with_the_vocabulary_and_the_writer_re_exports_it`; breakages: the writer wraps the report path instead of re-exporting it — red; the path drops the branch — red.
- `test_the_report_reader_answers_none_for_each_way_it_fails` (no fence, an unparseable fence, a non-table parse; a stand-in package reader's answer is returned); breakages: the not-a-mapping arm removed — red; the parse calls the TOML library directly — red (the unparseable fence raises instead of answering None).
- `test_a_report_claiming_an_outcome_outside_the_declared_set_is_refused`; breakage: the claimed-outcome check skipped — red.
- `test_the_module_imports_nothing_outside_the_standard_library_and_its_package` (shared with LLR-182); breakage: the vocabulary imports a script — red.
- **newly tagged** TC-184: `tests/test_import_layers.py::test_a_lifecycle_edge_never_points_up`; breakage: the merge coordinator imports the closing module — red.

**Case amended.** TC-184 `method`: added after the round trip: "the report's path is the work item and the branch, and each name the writer exports is the vocabulary module's own; the reader answers None for no fence, an unparseable fence and a parse that is not a table, the parse going through the package's own TOML reader, and the module imports nothing outside the standard library and its own package". Its other text names no code ("the merge coordinator no longer imports the closing module at all" is now driven by the newly tagged lifecycle test); `expected` names no code; no `parameters` cell.

**Considered and kept.** "TOML" (the format); docs/handbacks/ (the report home, in the test only); "provenance" (a plain word).

### 13.9 LLR-188: to the code (ruling 9)

**LLR-188** (SR-148; TC-183) — amended: detail; TC-183 amended: method. **MEANING: the evidence-gap census names a test case that is not accepted, drafted or founded (the exempt set stated), not any test case "not accepted".** (The census is structurally dead in a conformant repository; that is noted for the coordinator as a WI-1104 candidate, nothing folded.)

Tests: `test_loop_order` (smoke, per-function tags), `test_dispatch_admission` (smoke), `test_import_layers` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title "The registry-gap census as a read model, sited below every module that reads it" | kept verbatim | — |
| The empty-frontier ladder's rung-1 derivation, its evidence-gap class and the grammar that carries both, in one module that decides nothing about lanes and writes nothing | kept verbatim | (siting); **new** `tests/test_loop_order.py::test_the_census_imports_no_minting_module_and_names_no_work_layout` |
| gap_census re-uses trace.load_registries + trace.analyze (phase unfiltered, require_verified on) rather than re-deriving a second orphan/status engine | kept, now "The gap census re-uses the traceability check's registry load and analysis (phase unfiltered, verified evidence required)" | `tests/test_dispatch_admission.py::test_gap_census_names_the_three_gap_classes_mechanically` (an unverified requirement named) |
| and returns finding strings: orphan rows, status findings, draft needs, then the evidence-gap lines | kept verbatim | **new** `tests/test_loop_order.py::test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps`; `tests/test_dispatch_admission.py::test_gap_census_is_empty_on_a_repo_with_no_registries` |
| **evidence_gap_census names a test case that is not accepted** | **"The evidence-gap census names a test case that is not accepted, drafted or founded"** | `tests/test_loop_order.py::test_the_three_exempt_statuses_are_never_an_evidence_gap`, `::test_an_evidence_gap_under_a_closed_row_is_named` |
| while every requirement it verifies is cited by a work item recorded done | kept verbatim | `::test_an_evidence_gap_under_a_closed_row_is_named`, `::test_an_OPEN_row_never_makes_an_evidence_gap`, `::test_a_partial_close_never_makes_an_evidence_gap`, `::test_a_tc_verifying_a_MIX_of_claimed_and_unclaimed_is_no_evidence_gap` |
| stated as exemptions rather than as a list of gap statuses so the rule fails toward naming a gap | kept verbatim | `::test_the_three_exempt_statuses_are_never_an_evidence_gap` (an out-of-set status is named) |
| _evidence_gap_line and parse_evidence_gap are the two halves of the one structured line class and sit adjacent | kept, now "The evidence-gap line writer and its parser are the two halves ..." | `::test_the_evidence_gap_line_grammar_round_trips`, `::test_parse_evidence_gap_returns_None_for_every_other_census_line` |
| nothing else parses a census line | kept verbatim | **new** `::test_no_other_module_writes_a_census_line_prefix` |
| _implemented_ids reads the work registry through the one home that derives docs/work/ from the path its callers already declare, so this module carries no layout literal and, more to the point, no import of the minting module that used to supply one | kept, now "The implemented-id read takes the work registry ..." | **new** `::test_the_census_imports_no_minting_module_and_names_no_work_layout` |
| THE SITING IS THE ROW: three modules read the census ... a census defined in the dispatcher forced the mint to import the scheduling composer back | kept verbatim | (reason); `tests/test_import_layers.py::test_no_new_import_cycle`, `::test_a_view_never_imports_a_lifecycle_service`; `::test_the_evidence_gap_census_rides_the_gap_census_seam` |
| The dispatcher re-exports gap_census, evidence_gap_census, parse_evidence_gap and the prefix under their former names, so no caller moved to gain the layer | kept, the names now "the gap census, the evidence-gap census, the evidence-gap parser and the prefix" | **new** `::test_the_dispatcher_answers_to_the_census_names_as_the_census_own`; `::test_the_evidence_gap_line_grammar_round_trips` |
| rationale (four sentences: below every reader, the back edge it cut, no generic drawer, not the stdlib-only package) | kept verbatim | (reason) |

**Row rule 3.** Within SR-148: the census derives the empty frontier's gap rows from the tracked registries alone; the exempt set is a narrowing of when a test case counts as a gap, inside the parent. TC-183 against LLR-188 (its one row): each added sentence is a clause of the row.

**Tests landed** (in `tests/test_loop_order.py`, smoke; each tagged TC-183).
- `test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps`; breakage: the evidence-gap lines put first — red.
- `test_the_dispatcher_answers_to_the_census_names_as_the_census_own`; breakage: the dispatcher wraps the gap census — red.
- `test_the_census_imports_no_minting_module_and_names_no_work_layout`; breakages: a deferred import of the minting module in the census — red; a work-layout literal in the census — red.
- `test_no_other_module_writes_a_census_line_prefix` (no script but the census spells either census prefix); breakage: the minting module spells the evidence-gap prefix — red.
- The ruled clause's existing driver, `test_the_three_exempt_statuses_are_never_an_evidence_gap`; breakage: Drafted dropped from the exempt set — red.

**Case amended.** TC-183 `method`: added "its lines in the order orphan rows, status findings, draft needs, then the evidence-gap lines; no other script spells a census line's prefix", and "with the census's own object" and "and that the census imports no minting module and carries no work-layout literal" in the siting half. Its "the three exempt statuses" already states the exempt set. `expected` names no code; no `parameters` cell.

**Considered and kept.** "census" (a plain noun, also the module's stem: the row's subject in words); docs/work/ (the registry layout); "registry" (a plain word).

### 13.10 LLR-176: the log exclusion as the code has it (ruling 10)

**LLR-176** (SR-175; TC-171) — amended: detail; TC-171 amended: method. **MEANING: the accepted text said the adjudication composer "excludes docs/log.md by name, as do plan_briefs and intake.context_block". No composer's code reads or names the log, and no explicit exclusion list exists in any script or in kitlib; the by-name exclusion is carried by the shipped templates. The row now says exactly that.**

**What the code does, found.** An AST scan of every string constant (docstrings aside) in `project-trajectory/scripts/` and `kitlib/` for "log.md": none in any prompt-composing module (the worker and critique brief composers, the planning surface, the adjudication and amendment briefs, the intake, the prompt renderer). The hits elsewhere are not exclusions from a brief: the log's own writers and compiler (the trunk step's log compile, the plan artifacts' verdict summary, the stop banner), the merge audit's bookkeeping prefixes, the plan gate's lane-home paths, the doc-reference and vocabulary checks' file lists, the shipped-file inventory, and a dashboard label. The context block's docstring lists what it excludes (status.md, the knowledge bundle, self-assessments) and does not name the log. The exclusion by name lives in `project-trajectory/prompts/`: the dispatcher notes of the amendment, first-acceptance, disposition and Done-when adjudication templates, and of the dual and single planner and critique templates, name docs/log.md among what the brief leaves out; the critique, single-plan and reviewer prompts as sent tell the session not to read it; and the reviewer's diff scope carries `':(exclude)docs/log.md'`. The other adjudication templates (act, combined, consolidate, dispute, evidence gap, re-judge) and the dual-plan critic and arbiter do not mention it.

Tests: `test_plan_briefs` (smoke), `test_brief_egress_conventions` (smoke).

| Accepted clause | Now | Driving test |
|---|---|---|
| title | kept verbatim | — |
| The brief composers' inclusion rule as it exists today, pinned so the convention is falsifiable while SR-175's declared-set surface is unbuilt | kept verbatim | (frame) |
| plan_briefs.build_surface reads ONLY the SR and IF registries (the two-file read IS the redaction boundary - status.md, log.md and every self-assessment are unreachable because the function never names them) | as on the branch ("the planning surface") | `test_build_surface_reads_only_the_two_registries` |
| adjudicate_brief.compose embeds oneline/name-status logs only, never commit bodies | as on the branch | `test_the_adjudication_evidence_is_one_line_logs_and_name_status_only` |
| **and excludes docs/log.md by name, as do plan_briefs and intake.context_block** | **"no brief composer's code reads or names docs/log.md (the adjudication composer, the planning surface and the intake's context block included), and the exclusion by name is carried by the shipped templates: the amendment, first-acceptance, disposition and Done-when adjudication templates, the single and dual planner templates and the critique template each name docs/log.md among what the brief leaves out, the critique, single-plan and reviewer prompts as sent tell the session not to read it, and the reviewer's diff scope excludes it by path"** | `test_the_activity_log_is_named_by_no_composer_of_a_judged_brief` (now over every prompt-composing module); **new** `test_the_shipped_templates_name_the_activity_log_as_left_out` |
| agent_loop.worker_prompt clips predecessor Deliverables, an --oneline --no-decorate log and a --name-status diff at declared caps | as on the branch | `test_the_worker_prompt_clips_its_predecessors_log_and_diff_at_their_caps` |
| agent_loop.critique_brief embeds SR intent, TC Parameters and the rubric files | as on the branch | `test_the_critique_brief_embeds_intent_recipe_and_rubric` |
| the authorship sweep (zero hits, a standing test) | kept verbatim | `test_no_authorship_token_in_the_prompt_composing_path` |
| NOT BUILT YET ... the declared-set surface ... and the planted-credential dispatch block do not exist | kept verbatim | (the stated build gap; still true) |
| rationale | unchanged | (reason) |

**Row rule 3.** Within SR-175: its acceptance names "the composers' by-name exclusions" among today's conventions. Read with the composing path the row already sweeps (the composing modules and the shipped templates they fill), the by-name exclusions are the templates' and the row now says where; nothing beyond the parent. If the coordinator reads SR-175's phrase as the composers' code, the SR's wording is the one that no longer matches the code: a reading for the coordinator, no SR touched here. **TC-171 against LLR-176** (the only row it verifies besides SR-175): the replaced sentence states the two tests' assertions and nothing more.

**Tests landed** (both in `test_brief_egress_conventions`, smoke).
- `test_the_activity_log_is_named_by_no_composer_of_a_judged_brief` widened from three modules to every prompt-composing module the authorship sweep reads (no new function). Breakage: the worker-brief composer gains a constant naming docs/log.md — red (the three-module version stayed green on it).
- **new** `test_the_shipped_templates_name_the_activity_log_as_left_out`; breakages: the amendment template's notes stop naming the log among what is absent — red; the single-plan prompt as sent stops telling the planner not to read it — red; the reviewer's diff scope loses its log exclusion — red.

**Case amended.** TC-171 `method`: the sentence "no string in the code of the adjudication composer, the planning surface or the intake's context block names docs/log.md" replaced with the scan over every prompt-composing module and the templates' exclusion by name. Every cell scanned: no code name (git's `--author` kept as the swept token, as before).

**Considered and kept.** docs/log.md, status.md, docs/agents.toml, process.toml (documents and boundary files); "Done-when", "dual planner", "critique", "reviewer" (the templates by their role, not their file names); `--author` and the other authorship tokens (git's, the excluded class).

### 13.11 Red first: the rulings' breakage runs

As in section 7: each new or newly tagged test proved by a byte-exact breakage
of one kit file, one test node, the file restored in the same process and its
digest checked. Each ran first in a private copy of `571d33e20` as its test was
landed, and again over a copy of `680577df9`, the rulings' commit; the second
run's lines, fifty-five, each `1 failed` (LLR-188's exempt-set node is
parametrized over the exempt statuses, so its line reads `1 failed, 1 passed`:
the dropped status fails, the kept one passes). `git status` of the broken
files was clean after each run. LLR-189's "the parse calls the TOML library
directly" is red earlier than its stand-in reader's assertion (the
unparseable fence then raises instead of answering None); the stand-in, whose
answer the parse must return, is what drives "the package's own TOML reader".

| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-132 | the four cells: the loop-held keep-going cell moves | `test_page_action_maps_the_acceptance_level_and_fails_safe` | `AssertionError: assert 'surface-bloc...ntinue-others' == 'design-check-session'` | 1 failed in 0.27s |
| LLR-132 | an unresolved operator-held bit takes bool(None)'s cell | `test_an_unresolved_operator_held_bit_takes_the_strictest_cell` | `AssertionError: assert 'design-check-session' == 'stop-needs-operator'` | 1 failed in 0.19s |
| LLR-132 | a second entry asks the page-action map | `test_the_dual_plan_entry_is_the_one_caller_of_the_page_action_map` | `AssertionError: assert ['agent_loop....'dispatch.py'] == ['agent_loop.py']` | 1 failed in 0.22s |
| LLR-132 | a paged round writes no verdict record | `test_a_paged_round_keeps_its_evidence` | `assert {'critique-of...run2.md', ...} <= {'coverage-co...an-B.md', ...}` | 1 failed in 3.82s |
| LLR-143 | an undeclared lanes dial runs two lanes, not serial | `test_a_plain_launch_runs_serial_unless_the_lanes_dial_admits_more` | `AssertionError: assert 2 == 1` | 1 failed in 1.37s |
| LLR-143 | the declared lanes dial is ignored (always serial) | `test_a_plain_launch_runs_serial_unless_the_lanes_dial_admits_more` | `AssertionError: assert 1 == 2` | 1 failed in 1.18s |
| LLR-143 | the branch-name validation before the claim is dropped | `test_a_spec_name_that_is_no_valid_branch_stops_the_run_before_a_claim` | `AssertionError: assert 1 == 2` | 1 failed in 1.71s |
| LLR-143 | the drained run pushes its branches | `test_a_run_that_claims_builds_and_merges_never_pushes` | `AssertionError: assert '5a9947bb8cdc.../heads/main\n' == ''` | 1 failed in 11.01s |
| LLR-143 | the worker runs on the primary checkout, not the claimed worktree | `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials` | `AssertionError: assert 'D:\\rt1028\\...gv_names_the0' == 'D:\\rt1028\\...ames_the0\\wt'` | 1 failed in 0.40s |
| LLR-143 | the command map is not forwarded to the worker | `test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials` | `assert None == 'c'` | 1 failed in 0.32s |
| LLR-144 | the report's commit range written empty | `test_the_report_names_the_commit_range_of_the_work_so_far` | `assert '' == '86ae4d70a7'` | 1 failed in 4.08s |
| LLR-144 | partial/ read as the cancelled outcome | `test_the_outcome_is_read_off_the_folder_the_specs_landed_in` | `AssertionError: assert ({'WI-401': <...celled'>}, []) == ({'WI-401': 'partial'}, [])` | 1 failed in 11.56s |
| LLR-144 | queued/ declared an outcome (a handback) | `test_a_close_into_an_OPEN_folder_names_no_outcome_at_all` | `assert {'WI-401': <O...L: 'partial'>} == {}` | 1 failed in 4.62s |
| LLR-149 | an operator-held tier dispatches acceptance/gate rows | `test_an_operator_held_tier_surfaces_an_acceptance_row_instead_of_dispatching` | `AssertionError: assert 'admit-exclusive' == 'surface'` | 1 failed in 0.35s |
| LLR-149 | the template seeds 3 lanes | `test_the_template_seeds_two_lanes` | `AssertionError: assert '3' == '2'` | 1 failed in 0.29s |
| LLR-149 | the frontier's kinds not read through the kind resolution | `test_attended_acceptance_row_drains_and_exits_zero_with_the_banner` | `assert 4 == 0` | 1 failed in 4.08s |
| LLR-149 | the banner's mixed arm dropped (cards only) | `test_surface_banner_names_both_sources_and_never_sums_them` | `assert '2 queued acceptance row(s) on the frontier' in 'queue drained - 1 acceptance(s) waiting in open-ite...` | 1 failed in 1.02s |
| LLR-149 | the census not handed to the intake mint | `test_empty_frontier_rung_one_mints_gap_rows_then_drives_them` | `assert ('minted' in "integrate: no finished claimed branches - nothing to merge.\ndispatch: gap census: SR ...` | 1 failed in 1.90s |
| LLR-149 | a mint refusal not said | `test_the_census_mint_refusal_stops_the_run_loudly` | `AssertionError: assert 'the mint REFUSED (stub)' in ''` | 1 failed in 1.89s |
| LLR-153 | the mint counts from the live ids, not the mark: a deleted id re-issued | `test_the_mint_does_not_reissue_a_deleted_id` | `AssertionError: assert 'WI-001' == 'WI-006'` | 1 failed in 0.37s |
| LLR-153 | the mint proceeds with no mark | `test_the_mint_refuses_when_the_mark_is_missing` | `Failed: DID NOT RAISE ValueError` | 1 failed in 0.30s |
| LLR-153 | a lane's added spec outside its claim is admitted | `test_a_branch_that_mints_a_foreign_id_is_refused_at_the_merge_slot` | `AssertionError: assert 'WI-777' in 'no [product] test declaration - the required checks are undeclared'` | 1 failed in 4.83s |
| LLR-161 | the missing-report line on the output stream, not the error stream | `test_a_partial_spec_with_no_report_says_so_on_the_error_stream` | `assert ('WI-401' in '')` | 1 failed in 3.21s |
| LLR-161 | the report-less cancelled arm removed | `test_a_cancelled_close_with_no_report_mints_one_disposition_on_its_spec_path` | `assert 0 == 1` | 1 failed in 2.93s |
| LLR-164 | the render takes an argument | `test_the_catalogue_render_takes_nothing_and_reads_only_its_two_sources` | `AssertionError: assert ['extra'] == []` | 1 failed in 0.43s |
| LLR-164 | the render reads a third source | `test_the_catalogue_render_takes_nothing_and_reads_only_its_two_sources` | `AssertionError: assert ['/ 'K'` | [k....0` | `{x}` |'] == ['| `K` | [k....2` | `{s}` |'] | 1 failed in 0.33s |
| LLR-164 | the fragments table drops the filled slot | `test_the_fragments_table_lists_each_fragments_file_digest_and_slot` | `AssertionError: assert '/ [spine-questions.md](spine-questions.md)` | `sha256:e38846dc4208` | `{questions}` |' in '<!-- GENERATED by scripts/gen_prompt_catalog.py — do not hand-edit.\n      | 1 failed in 0.34s |
| LLR-164 | an undecodable template is digested instead of refused | `test_an_unreadable_template_fails_generation_and_the_check` | `assert 0 == 1` | 1 failed in 0.40s |
| LLR-164 | the check reads the catalogue's raw bytes and compares raw line endings (the text read folds them too) | `test_a_crlf_checkout_of_the_catalogue_is_not_stale` | `AssertionError: assert 1 == 0` | 1 failed in 0.41s |
| LLR-164 | the catalogue is declared under another kind | `test_the_catalogue_is_declared_generated_and_held_fresh_on_a_work_branch` | `AssertionError: assert 'skillsindex' == 'promptcatalog'` | 1 failed in 0.35s |
| LLR-164 | the catalogue's freshness step stands down on a claimed work branch | `test_the_catalogue_is_declared_generated_and_held_fresh_on_a_work_branch` | `assert ('SKIP', "work branch 'wi-1' — generated freshness is the trunk lane's, concurrency-restructure §5.2...` | 1 failed in 0.33s |
| LLR-182 | the outcomes a plain enumeration, not strings | `test_the_outcomes_are_strings_so_no_caller_had_to_move` | `AssertionError: assert <Outcome.MERGED: 'merged'> == 'merged'` | 1 failed in 0.19s |
| LLR-182 | the directory table a mutable dict | `test_the_table_is_immutable_and_holds_only_terminal_states` | `AssertionError: OUTCOME_DIRS must not be mutable` | 1 failed in 0.17s |
| LLR-182 | the merge coordinator stops re-exporting the table | `test_the_merge_coordinator_still_exports_the_former_names` | `AttributeError: module 'integrate' has no attribute 'OUTCOME_DIRS'` | 1 failed in 0.24s |
| LLR-182 | the station render draws a literal label | `test_the_station_render_draws_the_passed_checks_label` | `assert 'pass \u21d2 Checks-Passed @ branch tip' in '<svg class="stationsvg" viewBox="0 0 900 545" style="wi...` | 1 failed in 0.21s |
| LLR-182 | the vocabulary imports a script | `test_the_module_imports_nothing_outside_the_standard_library_and_its_package` | `assert ['schedule'] == []` | 1 failed in 0.17s |
| LLR-182 | the vocabulary's tag moved to CMP-006 | `test_the_vocabulary_has_one_cross_component_reader_through_its_seam` | `AssertionError: assert 'CMP-006' == 'CMP-008'` | 1 failed in 0.91s |
| LLR-182 | a second CMP-009 module imports the vocabulary | `test_the_vocabulary_has_one_cross_component_reader_through_its_seam` | `assert ['rendering.t...'traj_status'] == ['rendering.traj_panels']` | 1 failed in 0.87s |
| LLR-188 | Drafted dropped from the exempt set | `test_the_three_exempt_statuses_are_never_an_evidence_gap` | `AssertionError: assert ['evidence ga...ot accepted)'] == []` | 1 failed, 1 passed in 0.39s |
| LLR-188 | the evidence-gap lines put first | `test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps` | `assert ([3] and 'SN SN-002 is... (unaccepted)' == 'evidence gap X'` | 1 failed in 0.30s |
| LLR-188 | the dispatcher wraps the gap census | `test_the_dispatcher_answers_to_the_census_names_as_the_census_own` | `assert <function <lambda> at 0x000001E76DAAFEC0> is <function gap_census at 0x000001E76D55E520>` | 1 failed in 0.30s |
| LLR-188 | a deferred import of the minting module in the census | `test_the_census_imports_no_minting_module_and_names_no_work_layout` | `AssertionError: assert 'intake' not in {'agent_common': 'module', 'assumption_rules': 'module', 'schedule':...` | 1 failed in 1.05s |
| LLR-188 | a work-layout literal in the census | `test_the_census_imports_no_minting_module_and_names_no_work_layout` | `assert ('"docs/work' not in '"""census.p...rn claimed\n'` | 1 failed in 1.03s |
| LLR-188 | the minting module spells the evidence-gap prefix | `test_no_other_module_writes_a_census_line_prefix` | `assert ['intake.py'] == []` | 1 failed in 1.03s |
| LLR-189 | the writer wraps the report path | `test_the_report_shape_lives_with_the_vocabulary_and_the_writer_re_exports_it` | `assert <function <lambda> at 0x00000261F1C04400> is <function report_path at 0x00000261F137D4E0>` | 1 failed in 0.24s |
| LLR-189 | the report path drops the branch | `test_the_report_shape_lives_with_the_vocabulary_and_the_writer_re_exports_it` | `AssertionError: assert 'docs/handbacks/WI-401.md' == 'docs/handbac...401-wi-401.md'` | 1 failed in 0.24s |
| LLR-189 | the not-a-mapping arm removed | `test_the_report_reader_answers_none_for_each_way_it_fails` | `AssertionError: assert ['wi'] is None` | 1 failed in 0.20s |
| LLR-189 | the parse calls the TOML library directly | `test_the_report_reader_answers_none_for_each_way_it_fails` | `tomllib.TOMLDecodeError: Invalid value (at end of document)` | 1 failed in 0.22s |
| LLR-189 | the claimed-outcome check skipped | `test_a_report_claiming_an_outcome_outside_the_declared_set_is_refused` | `assert (None)` | 1 failed in 0.18s |
| LLR-189 | the vocabulary imports a script | `test_the_module_imports_nothing_outside_the_standard_library_and_its_package` | `assert ['schedule'] == []` | 1 failed in 0.17s |
| LLR-189 | the merge coordinator imports the closer | `test_a_lifecycle_edge_never_points_up` | `assert not ['integrate (rank 2) -> handback (rank 1) [module]']` | 1 failed in 0.90s |
| LLR-176 | (ruling 10) the worker-brief composer names the activity log | `test_the_activity_log_is_named_by_no_composer_of_a_judged_brief` | `assert not ['docs/log.md']` | 1 failed in 0.22s |
| LLR-176 | (ruling 10) the amendment template no longer names the log among what is absent | `test_the_shipped_templates_name_the_activity_log_as_left_out` | `assert False` | 1 failed in 0.18s |
| LLR-176 | (ruling 10) the single-plan prompt as sent no longer tells the planner not to read the log | `test_the_shipped_templates_name_the_activity_log_as_left_out` | `assert False` | 1 failed in 0.18s |
| LLR-176 | (ruling 10) the reviewer's diff scope no longer excludes the log by path | `test_the_shipped_templates_name_the_activity_log_as_left_out` | `assert "':(exclude)docs/log.md'" in "You are an INDEPENDENT reviewer launched by the unattended coordinator...` | 1 failed in 0.19s |
<!-- fig: cmd="python D:/rt1028/s5/breakage.py D:/rt1028/s5/break_RUL.json, in a copy of the tip" rev="680577df9" -->

### 13.12 The standing list, the tests run, found and not fixed, and the acts owed now

**The standing list.** After the rulings: **15 tokens over 4 rows**, the
four Done-when 4 rows only (LLR-050 3, LLR-157 3, LLR-159 6, LLR-187 3); SN,
SR, IF and CMP 0. The brief's target is met. At `680577df9`: `WARNING
(advisory): ... +5 more no-code advisory(ies) in the report (15 in all)`,
`Traceability: SN=31 SR=141 LLR=388 TC=466 orphans=0 integrity=0
verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 budgets=4
budget-findings=0 components=4 component-findings=0 interfaces=241
interface-findings=0 ac-advisories=1 paraphrase-advisories=1`, and
`check_trajectory: clean (1106 work item(s), 982 done (89%), 37 cancelled,
graph acyclic).`
<!-- fig: cmd="python D:/rt1028/s1/standing.py project-trajectory/scripts .; python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="680577df9" -->

**The tests.** Twenty-six new tests (nineteen in smoke modules: the station
vocabulary 6, loop order 4, dispatch admission 1, the plan round 2, routing
and prompts 5, brief egress 1; seven in slow modules: handback 3, dispatch 3,
dual-plan round 1) and fourteen existing tests newly tagged (the folder-read
and open-folder tests to TC-138; the drain banner, its two sources, the
census mint and its refusal to TC-143; three vocabulary tests to TC-177; the
lifecycle-edge test to TC-184; the four-cell page-action test to TC-098; the
two watermark tests and the foreign-id refusal to TC-147). Of the drafts in
section 8, LLR-143's worker-launch test did not land: phase A's
`test_the_worker_argv_names_the_lanes_one_item_and_forwards_the_dials`
(TC-137's module) already drives that clause, and both of the draft's
breakages turn it red. The station-vocabulary test module no longer tags
TC-184 whole: its TC-177 tests counted for TC-184, which states only the
report half (review lesson (e)); each test now names its own case, and
TC-184's evidence names its four tests by node.

`-n 6`, `--basetemp` under `D:/rt1028/s5/`:
- the modules holding the tests of every touched case (TC-070, TC-098,
  TC-137, TC-138, TC-143, TC-147, TC-156, TC-171, TC-177, TC-183, TC-184,
  TC-192, TC-331), with prompts, the freshness census, trace and disposition
  adoption and the four whole-tree modules, before `680577df9`: `868 passed,
  2 skipped in 915.59s (0:15:15)`;
- the plan's section 10.2 union, as in section 10, at `680577df9`:
  `742 passed, 3 skipped in 332.68s (0:05:32)`;
- `check_docs.py --root .`: `check_docs: OK - 3858 doc(s), 3907 intra-repo
  link(s), 0 broken.` (with this section in the tree);
- `run_menu.py smoke`, once, with this section in the tree over `680577df9`:
  exit 0; `... +5 more no-code advisory(ies) in the report (15 in all)`;
  `check_trajectory: clean (1106 work item(s), 982 done (89%), 37 cancelled,
  graph acyclic).`; `check_docs: OK - 3858 doc(s), 3907 intra-repo link(s), 0
  broken.`; `check_resync: OK, no shipped path changed (base
  ba9257961829bd4b396378f16850f7d3243786be)`; the tier `4398 passed, 3
  skipped, 14 warnings in 93.34s (0:01:33)` (membership 4401, from phase A's
  4382: the nineteen new smoke tests; under `max-tests = 4405`, four of
  headroom, so no re-stamp) and the report-only CPU line (`smoke budget: CPU
  644.8 s vs 540 s cpu-seconds; wall 93.9 s vs 600 s wall-seconds; meter
  windows-job; 24 logical CPUs -> OVER`). The tier is four tests under its
  stamp: the next lane adding smoke tests will cross it (rule 16).

**Found, not fixed.**
1. **LLR-164: the catalogue's trunk-only enforcement is not built** (ruling 7,
   option (a)). The accepted clause "the trunk lane owns it and a work branch
   never commits it" was an unmet obligation: the catalogue's freshness step
   is not among the steps that stand down on a claimed work branch, nothing
   refuses a lane that commits the file, and lanes do (`1f85514c8`,
   `d40bccd97`). The coordinator's ruling cut the clause to what the code
   does, as WI-1025's slice 2 cut LLR-124's branch rule (WI-1095); a later
   code row may build it. Named in the Deliverable under Done-when 3.
2. **LLR-188: the evidence-gap census finds nothing in a conformant
   repository.** With the exempt set (accepted, drafted, founded) covering
   the closed status vocabulary, only an out-of-vocabulary status reaches a
   finding. A candidate for WI-1104's re-cut beside LLR-159; not folded into
   it here.
3. **LLR-096's failure paths.** TC-098 named "regeneration failure, and
   salvage cases" that no test runs; its amended method no longer claims
   them, so LLR-096's "validated atomically with their generated views" is
   driven only by the SELECT round's validator run, with no failure-path
   test. LLR-096 is outside this slice and not amended.
4. **LLR-176 and SR-175.** SR-175's acceptance speaks of "the composers'
   by-name exclusions"; the code's exclusion by name is in the templates the
   composers fill, not in their code. Read as covering those templates,
   SR-175 is untouched; if it means the composers' code, SR-175's wording is
   what no longer matches.
5. **WI-1018's B6 is not closed.** LLR-153 still letters the held-act trigger
   "(d)" where its module letters it "(f)" (the module gives "(d)" to the
   drafts-not-mints rule, which the row states without a letter). Ruling 5
   left the label alone; that label is all that is left of B6.

**Acts owed now** (each `Accepted`, text only; to automated adjudication):
- design rows (46): the thirty-six of section 12 (LLR-176's `detail`
  amended again by ruling 10) and the ten ruled rows: LLR-144, LLR-153,
  LLR-188 and LLR-189 (`detail`); LLR-132, LLR-143, LLR-149, LLR-161, LLR-164
  and LLR-182 (`detail`, `rationale`);
- test cases (45): the thirty-five of section 12 and TC-098, TC-137, TC-138,
  TC-143, TC-147, TC-156, TC-177, TC-183, TC-184 and TC-192 (`method`; TC-171
  already owed);
- SR-144 (`acceptance_criteria`).

`docs/ratify/CURRENT.md` lists twenty-six chains, all waiting for automated
adjudication: section 12's twenty-four and SR-144 and SR-155. TC-070, TC-278
and TC-337 changed only in their regenerated evidence and owe nothing.

**The sitting's size.** The amendment brief's evidence for these ninety-two
rows, assembled by the amendment brief's own assembler over this tree, is
281,219 characters, and the template 14,667: about 296K, under the 400K
ceiling, so no split is proposed.
<!-- fig: cmd="amendment_brief.amendment_values('.', {'Adjudicates': <the 46 design rows, 45 cases and SR-144>}), each value's length; wc -c project-trajectory/prompts/adjudicate-amendment.template.md" rev="680577df9" -->

## 14. Review

Round 1 over `ba9257961..f72345ee1`: OpenAI Sol in two halves (the code, and
the registries and documents with this record) and Gemini Neon (low) on the
prose. The coordinator adopted four findings, all MINOR, and dismissed one.
The four were fixed on the branch in `50b0bc2eb`:

1. **LLR-384's error category** (Sol, documents half). The rewrite turned
   "raises a ValueError" into "raises an error", which dropped an obligation
   the code and its tests still hold: the lookup refuses a doubled id with
   the invalid-value error, and the lookup's test asserts that category.
   LLR-384's `detail` and TC-444's `expected` now say "raises a value error"
   (the category in contract voice, not the symbol), and section 6's clause
   accounting for LLR-384 says so. Both cells were already owed, so the acts
   are unchanged.
2. **The census order was not proved** (Sol, code half).
   `tests/test_loop_order.py::test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps`
   (TC-183) allowed status findings ahead of orphan rows. It now feeds
   distinct, nonempty findings of all four classes (two orphan rows, a status
   finding, a draft need, an evidence-gap line) and compares the whole
   census, so no two classes can trade places unseen.
3. **The report's range endpoint was loose** (Sol, code half).
   `tests/test_handback.py::test_the_report_names_the_commit_range_of_the_work_so_far`
   (TC-138) accepted any ten-character ancestor, the merge base included. It
   now asserts the endpoint is the as-is work commit (the close commit's
   parent, whose change is the lane's work) and neither the merge base nor
   the close commit.
4. **The drawn label could be a literal** (Sol, code half).
   `tests/test_kitlib_station.py::test_the_station_render_draws_the_passed_checks_label`
   (TC-177) compared fixed strings, so a render drawing a literal copy of the
   label passed. It now changes the vocabulary's label and asserts the
   render draws the changed label and not the old one.

**Dismissed:** Neon's finding that LLR-149's rationale still says
`safety_class`. At the tip it reads "safety-class" (ruling 4's rewrite,
section 13.4), so there is nothing to fix.

TC-138, TC-177 and TC-183 already state what the strengthened tests assert
(the commit range of the work so far; the station render draws the
vocabulary's own label; the census's lines in that order), so no case text
moved for items 2 to 4. No test was added or removed, so the smoke tier's
membership is unchanged; no tag moved, so no evidence cell changed.

**Breakage runs**, as in section 7 (one replace in a kit file, one node,
restored; `git status` of the broken files clean after), in the worktree at
`50b0bc2eb`:

| Row | Breakage (one replace in the kit, restored) | Test | First failing line | Result |
|---|---|---|---|---|
| LLR-384 | the doubled id raises another error category than a value error | `test_the_lookup_names_each_copy_and_the_notice_and_return_write_read_it` | `RuntimeError: 2 queued specs carry WI-401 (WI-401-x.md, WI-401-y.md) - exactly one is needed; remov...` | 1 failed in 0.34s |
| LLR-188 | the status findings listed ahead of the orphan rows | `test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps` | `AssertionError: assert ['status find...idence gap X'] == ['orphan row ...idence gap X']` | 1 failed in 0.30s |
| LLR-188 | the draft needs listed after the evidence-gap lines | `test_the_census_lists_orphans_then_status_then_draft_needs_then_evidence_gaps` | `AssertionError: assert ['orphan row ...(unaccepted)'] == ['orphan row ...idence gap X']` | 1 failed in 0.30s |
| LLR-144 | the report's range ends at the merge base, omitting the lane's work | `test_the_report_names_the_commit_range_of_the_work_so_far` | `assert '2db5b1d023' == 'd75f941507'` | 1 failed in 3.37s |
| LLR-182 | the render draws a literal copy of the label instead of reading the vocabulary | `test_the_station_render_draws_the_passed_checks_label` | `assert 'pass \u21d2 Probe-Label @ branch tip' in '<svg class="stationsvg" ...` | 1 failed in 0.28s |
<!-- fig: cmd="python D:/rt1028/s5/breakage.py D:/rt1028/s5/break_REV1.json (and _REV2 to _REV4)" rev="50b0bc2eb" -->

**Acts owed and the sitting's size.** Unchanged in membership: 46 design
rows, 45 cases and SR-144 (section 13.12); LLR-384's `detail` and TC-444's
`expected` were already among them. The sitting's evidence is 281,229
characters (from 281,219), about 296K with the template.

**Tests.** `-n 6`, `--basetemp` under `D:/rt1028/s5/`, before `50b0bc2eb`:
the four touched modules (policy one-home, loop order, handback, the station
vocabulary) with dogfood sync, import layers and the two ratchets: `183
passed, 1 skipped in 84.26s (0:01:24)`. `trace.py --root . --strict`: exit 0,
`(15 in all)`; `check_trajectory.py --root . --strict`: `check_trajectory:
clean (1106 work item(s), 983 done (89%), 37 cancelled, graph acyclic).`;
the hook passed. `check_docs.py --root .`: `check_docs: OK - 3859 doc(s), 3914 intra-repo link(s), 0
broken.` (with this section in
the tree). `run_menu.py smoke`, once, with this section in the tree over
`50b0bc2eb`: exit 0; `... +5 more no-code advisory(ies)
in the report (15 in all)`; `check_trajectory: clean (1106 work item(s), 983
done (89%), 37 cancelled, graph acyclic).`; `check_resync: OK, no shipped path
changed (base ba9257961829bd4b396378f16850f7d3243786be)`; the tier `4398
passed, 3 skipped, 14 warnings in 92.30s (0:01:32)` (membership 4401, under
`max-tests = 4405`, unchanged by the round: no re-stamp) and the report-only
CPU line (`smoke budget: CPU 640.2 s vs 540 s cpu-seconds; wall 92.9 s vs 600
s wall-seconds; meter windows-job; 24 logical CPUs -> OVER`). Round 2 is the
coordinator's.
<!-- fig: cmd="python -m pytest -q -n 6 <the modules named>; python project-trajectory/scripts/run_menu.py smoke" rev="50b0bc2eb" -->

Round 2, narrow, over `f72345ee1..67508bafd` (the fix range, with the touched
rows appended): OpenAI Sol (low) and Gemini Neon (low) each `APPROVE
findings=0`.
