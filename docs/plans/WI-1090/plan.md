# WI-1090 plan, revision 2: LLR-270 rewritten under the row rules, constraining IF-272 and IF-273

Written in the worktree `D:/ai-template-wt-wi1090`, branch `maint/wi-1090`,
cut from `refactor_again` at `87131a323`. `planmode = "single"`: this
revision is the plan alone, written before any build. Nothing below is built
until the coordinator answers §10.

**Revision 2 (2026-11-29): approved as proposed, D1 to D13.** The
coordinator's answer to revision 1 (`efbb4037a`): build as planned. On D7,
IF-247 and IF-248 stay unlinked; IF-248's stale body goes in "Found, not
fixed" for F-5's migration, and the Deliverable notes that IF-247 could be
linked in a later row. "Found, not fixed" items 1 to 4 go into the
Deliverable as written.

**Starting material.** WI-1088's plan, §1 (`docs/plans/WI-1088/plan.md`,
measured at `5c89676de`): IF-272's and IF-273's contracts, the shapes
considered, LLR-270 amended in full, the clause accounting C1 to C81 and I1
to I5, and the tests N1 to N36. Its decisions D2, D3, D4 and D15 were left
unruled by the split and are settled again here, against this base.

**Read in full:** the spec `docs/work/queued/WI-1090-llr270-keep-row-rules.md`
and its scope critique; WI-1088's plan (§1, §4, §8 and "Found, not fixed")
and its closed spec `docs/archive/work/complete/WI-1088-six-naming-case-ifs.md`;
the fourteenth sitting's verdict
`docs/reviews/wi-1091-adjudicate-fourteenth-sitting/001-ADJUDICATE-e7b262c.md`
and WI-1092's spec (the RETURN of LLR-564 and TC-665).

**Rows read:** LLR-270; its parents SR-227, SR-238 and SR-239; its eight
test cases TC-266, TC-267, TC-268, TC-322, TC-329, TC-341, TC-351 and TC-364
(each one's `verifies`, `method`, `expected` and `evidence`); TC-330, which
LLR-270's test-refs cell names but which verifies LLR-305, not LLR-270;
IF-272, IF-273, IF-247 and IF-248; LLR-290, LLR-305, LLR-269, LLR-336 and
LLR-300; TC-317, TC-303 and TC-384.

**Code read:** `session_keep.py`: the module contract and the four
`Contract IF-NNN:` bodies (read, not edited); the configuration, the
coverage check, the output directory, the store and directory locks, the
record names and reader, the stale-lease and blackout retirements, the
pre-launch rules, the keep, the bookkeeping and its landing rule, the
abandonment, the scoped records, the scope retirement, the review retention
and every keep-warm function. `session_service.py`: the adjudication
request, the keep planning it calls, `KeepWarmer` (tick, the once-said
lines, preparation, start, ping, recording, run's end), the warm routes and
the warmer's builder. `dispatch.py`: the keep-warm tick in the run loop.
`adjudicate_brief.py`: the governing templates and the act template.
`kitlib/config.py`: the reviewer table's reader. `coherence.py`: the
repeat check, the constrains cell checks, the companion advisory and the
interface coverage routes.

**Measured with scratch drivers outside the repository** (`D:/rt1090`):
`show.py` prints registry rows, `clauses.py` splits a row into sentences,
and `tagidx.py` lists the tests carrying each test case's tag. Two
read-only passes split the eight test cases' method and expected texts into
clauses (TC-266, TC-267, TC-329 and TC-364 in one; TC-268, TC-322, TC-341
and TC-351 in the other) and, for each clause, found the row that owns it
and the named test that asserts it, citing the assert line. I spot-checked
their findings against the code: the lease-only record writes the account
(`session_keep.py` lines 1341 to 1344); the keep-warm's refused preparation
returns before any lease (lines 1804 to 1806) and its leased skip names the
holder (line 1803); the reviewer reader turns off for a final reviewer of
another word (`kitlib/config.py` lines 365 to 369); no test changes a review
round's phase alone; and the run's-end test does not force a ping to be in
flight. The worktree was never patched, and `git status` was clean before
this commit.

## Measured at the base, `87131a323`

    interface coverage: 239 interface(s): 237 through a constraining design row, 0 through a constraining requirement, 2 through a naming test case, 0 by observation alone, 0 unreached
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="87131a323" -->

`trace.py --root . --strict` exits 0 with `interfaces=239
interface-findings=0` and reports no repeated name. The two interfaces on a
naming case alone are IF-272 (named by TC-317) and IF-273 (named by TC-267
and TC-317). LLR-270 constrains nothing; no requirement constrains anything.

**The code did not move since WI-1088's measurement.** Between `5c89676de`
and `87131a323`, `git diff --stat` over `session_keep.py`,
`session_service.py`, `dispatch.py`, `adjudicate_brief.py`, `agent_loop.py`,
`kitlib/config.py` and the test modules `test_session_keep.py`,
`test_adjudicator_token.py`, `test_accounts.py`,
`test_coordinator_adjudicate.py` and `test_dispatch.py` is empty. The one
module that changed is `tests/test_blackout_window.py` (47 insertions, 15
deletions): TC-665's tags on the guard's blackout tests and two new guard
tests, none of them a keep test. So WI-1088's §1.4 drivers still hold, and
so do its gaps; I re-checked seven gaps (N1, N3, N6, N9, N20, N21 and N32)
and found each still open.

**The smoke tier.** `[smoke-budget] max-tests = 4235`; the base collects

    4084/8816 tests collected (4732 deselected)
<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="87131a323" -->

**What changed since WI-1088's plan: the fourteenth sitting's rules.** The
sitting returned LLR-564 because its only test case's text did not state a
clause the row states, and returned TC-665 for that gap and for carrying
clauses LLR-300 owns. It judged a row's coverage by its test cases'
**method and expected text**, not by the tests' tags: TC-665's tests already
drove the denial reasons it was returned for. Measured against that rule,
LLR-270's eight test cases:

- **leave 11 of LLR-270's 81 clauses stated in no test case's text**: C2,
  C7, C8, C9, C11, C14, C20, C44, C52 and C59, and C78, whose outcome is
  only driven, never stated. IF-272's fallback (I1) is stated nowhere either.
  About 25 more are stated only in part (for example C36's process
  configuration and questions home, C67's lock and family check, C68's
  prompt and wall);
- **state things no row they verify states, or the opposite of the row**:
  - TC-266: the shipped dials' values, and that this repository declares
    the template's keys;
  - TC-267: an unretained codex call's occupancy under the inherited home
    (LLR-290's, which TC-267 does not verify), and the generation numbers;
  - TC-268: the leased skip naming its holder; a skip said once; "releases
    its lease" where the row says no lease is taken; which dirty check is
    read;
  - TC-329: "only the minting call's family, route id and lease", where the
    record also holds the account;
  - TC-351: that the empty scope keeps the adjudicator's file name;
  - TC-322: the environment and the configuration as request fields, and
    three identity rules;
- **state clauses no test they name asserts**:
  - TC-266: an unreadable reviewer dial;
  - TC-267: about 30 clauses asserted only by tests in
    `tests/test_session_keep.py` that carry the module tag (TC-266, TC-268,
    TC-303) and not TC-267's;
  - TC-268: a ping in flight at the run's end; the unended-tree call "to
    the spool"; the ping's declared environment;
  - TC-322: the configuration;
  - TC-351: a change of phase alone or claim alone.

This is why §3 amends five test cases' texts rather than re-tagging alone.

---

## 1. LLR-270 stays whole (D1)

**The choice: one row, amended in place.** A split is worse on every count
measured at this base.

- **The parent-first rule.** A split's new rows would be `Drafted`, and an
  `Accepted` test case may not verify a `Drafted` row (WI-1088 met it at
  revision 3). Every clause moved to a new row would need a new `Drafted`
  test case. The eight accepted cases would keep stating the moved clauses,
  which is the duplication the fourteenth sitting flagged in TC-339, unless
  each was also amended to drop them. That makes more acts than the whole
  row, plus new rows.
- **Precedent.** The same sitting blessed LLR-300 re-cut as one row in
  labelled parts (occupancy, lease, drain latch, claim refusal, hook
  framing): "closed, carrier-free, states the behaviour of all three
  constrained interfaces".
- **The rationale's argument holds.** "Retention is one more thing a call
  does, not a second launch path." The configuration, store, markers,
  lease, blackout, pre-launch rules, launch, bookkeeping, contention,
  keep-warm and review parts are the stages of one keep.

**How the text reads as one obligation.** The `detail` opens with the
obligation, and the labelled parts follow as its stages:

> The keep operation retains a covered call's session as one more step of
> that call, through the session service's ordinary launch and recording
> steps: the call resumes or mints its retained session, the store, its lock
> and the record's lease keep one call on a session and one writer on a
> record at a time, and at a reset percent of 0 the layer is inert. The
> parts below are the stages of that one keep.

**The half-closed check.** A sitting returns an obligation that states an
exit or answer on one side only. Each conditional in the rewrite was read
for its other side. Five were open, and each gains it, with a test:

- the lock: a younger lock file holds (N9);
- the same-artifact reset: off, the session is not retired for it (driven
  today);
- the drain before a launch: otherwise the session stays active (driven
  today);
- the runner version: an unknown version drains nothing (N37);
- the crest: below the dial the session stays active (driven today).

The keep-warm's due rule gains "only".

**Rejected:**
- carving the store and lock into a new row (the parent-first cost above,
  and LLR-270 is touched anyway);
- a new row beside an untouched LLR-270 (states the lock twice: WI-1024's
  answer 2 barred it);
- leaving IF-272 and IF-273 on their naming cases (the deferral this item
  ends).

---

## 2. LLR-270's clause accounting, at this base

C1 to C81 are the live row's clauses, numbered as in WI-1088 §1.4 (the list
is the scratch file `D:/rt1090/llr270_clauses.md`). I1, I3 and I4 are what
IF-272 and IF-273 carry and the row lacked. C82 to C85 are clauses the code
enforces and a test case already states, which no row stated (§3's rule 3
check found them).

Abbreviations: SK `tests/test_session_keep.py` (module tag TC-266, TC-268,
TC-303, so every test in it is named by TC-266 and TC-268), TOK
`tests/test_adjudicator_token.py`, BW `tests/test_blackout_window.py`, ACC
`tests/test_accounts.py`, CA `tests/test_coordinator_adjudicate.py`, DSP
`tests/test_dispatch.py`. "+267" marks a test that gains TC-267's tag (§3.4).
**New** marks a new test or assertion, numbered in §7. The last column names
the test case whose amended text states the clause (§3).

| Clause | Kept as | Driven by | Stated in |
|---|---|---|---|
| C82 the kit ships the layer off | **gained**: the template declares both reset percents 0 and a fresh final reviewer | SK `test_the_shipped_dial_is_off_and_this_repo_shares_its_structure`, `test_the_shipped_reviewer_dial_is_off_and_fresh` | TC-266 |
| C1 reads the four settings | kept | SK shipped-dial test (percent, classes); **new** N1 (each setting from the table) | TC-266 |
| C2 malformed setting reads default | kept, "outside its type or range" (the dial reader refuses a boolean and an out-of-range value) | SK `test_a_missing_or_malformed_table_reads_as_the_off_dial`; **new** N2 | TC-266 |
| C3 adjudication coverage | kept, **gains** "with no review scope" (the code's `not scope`) | SK `test_only_a_retained_adjudication_class_is_kept`, `test_with_the_review_dial_off_nothing_changes`; **new** N3 (no named route) | TC-266 |
| C4 not covered: nothing read or written, fresh launch | kept | SK `test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session`, `test_the_loop_retains_nothing_at_the_shipped_dial`; **new** N4 (the store not read) | TC-266 |
| C5 no keep-warm at dial 0 | kept | SK `test_the_dispatcher_keeps_nothing_warm_at_dial_zero` | TC-266, TC-268 |
| C6 review coverage, either phase | kept | SK `test_with_the_review_dial_off_nothing_changes`; **new** N3 (the second phase; no named route) | TC-266 |
| C7 prepared before the keep; refusal takes no lease, makes no home | kept | TOK `test_a_route_declaring_a_competing_credential_is_refused_before_launch`, `test_a_token_that_cannot_be_read_refuses_before_launch` (+267) | TC-267 |
| C8 hands route, family and launch; none built without it | kept | TOK `test_a_retained_call_launches_its_prepared_route_not_the_callers`, `test_the_probe_and_the_launch_run_the_one_prepared_executable` (+267); **new** N5 | TC-267 |
| C9 output directory from the git common directory | kept | SK `test_one_store_operation_resolves_the_primary_checkout_at_most_once` (+267) | TC-267 |
| I1 fallback to the root given | **gained** | **new** N6 | TC-267 |
| C10 one record per route, outlives a lane | **narrowed** to "one record per family, route, account and scope", **gains** "an empty scope naming the route's adjudicator record" (the record's name hashes all four, and an empty scope adds nothing to it) | SK primary-checkout test, `test_the_empty_scope_keeps_the_adjudicators_file_name` (+267) | TC-267, TC-351 |
| C11 the shared lock; the store lock applies it | kept | SK access-refusal tests (a lock on any directory); **new** N7 (the store lock is that lock on the store) | TC-267 |
| I3 creates the directory, deletes the file | **gained** | SK `test_a_lock_create_refused_once_as_access_denied_is_retried_and_taken` (the directory did not exist; no lock file after) | TC-267 |
| C12 every record write holds the store lock | kept | SK contention tests (TC-267); **new** N8 (the keep-warm lease) | TC-267 |
| C13 created exclusively | kept | SK `test_the_store_lock_excludes_a_second_holder` (+267) | TC-267 |
| C14 stale after two minutes | kept, **gains** "a younger one is held" | **new** N9 | TC-267 |
| C15 access denied retried | kept | SK access-refusal test (TC-267) | TC-267, TC-329 |
| C16 busy, naming the access refusal | kept | SK busy test (TC-267) | TC-267 |
| I4 busy names the lock file | **gained** | the same test (asserts the lock path) | TC-267 |
| C17 other refusal raised at once | kept | SK `test_any_other_lock_create_refusal_is_raised_at_once` (TC-267) | TC-267 |
| C18 temporary file and replace | kept | SK `test_records_are_written_through_their_own_temporary_file` (+267); **new** N10 | TC-267 |
| C19 published first | **narrowed** to "a lease release, a bookkeeping, an abandonment and a scope retirement": the retirements decided under the lock are written directly | SK contention tests (TC-267) | TC-267 |
| C20 marker name; fresh scope-retirement id | kept | SK `test_a_reader_never_deletes_a_marker_it_did_not_apply` (TC-267); **new** N11 | TC-267 |
| C21 what a marker names | kept | SK scope-retirement contention test (TC-267); ACC `test_a_marker_names_its_account_and_another_accounts_read_ignores_it` (+267); **new** N11 (time and kind) | TC-267 |
| C22 applied within a bounded wait, or stands | kept | SK contention tests (TC-267) | TC-267 |
| C23 failed publication raises, leaves no marker | kept | SK `test_a_failed_publication_raises_to_the_caller` (TC-267) | TC-267 |
| C24 lease for the deadline plus 300 s | kept ("the call's wall deadline") | CA `test_the_loop_composes_the_same_keep_request_as_before` (+267) | TC-267 |
| C25 waits, then unretained, saying why | kept, **gains** "saying what holds it" (the code names the holder, the store lock, or an unreadable marker) | SK `test_an_adjudication_waits_out_a_keep_warm_lease_then_runs_unretained` (+267); TC-329's tests | TC-267, TC-329 |
| C26 bookkeeping and abandonment release | kept | SK `test_a_first_adjudication_mints_and_the_next_resumes`, `test_a_raising_retained_launch_retires_the_session` (+267) | TC-267 |
| C27 lease-only record before launch | kept, "holding the record's identity and the lease" (a scoped one holds its scope too) | SK `test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained` (TC-329); **new** N40 | TC-329 |
| C28 completed, or removed on a raising first mint | kept | SK `test_a_first_mint_that_raises_removes_its_lease_only_record` (TC-329) | TC-329 |
| C29 expired lease retired by a keep and a keep-warm lease | kept | SK `test_an_expired_unreleased_lease_retires_the_session_rather_than_reusing_it` (+267); **new** N12 | TC-267, TC-329 |
| C30 crashed first call's lease-only record | kept | SK `test_a_crashed_first_calls_lease_expires_and_is_retired` (TC-329) | TC-329 |
| C31 blackout retirement first | kept | BW predicate and chain tests (TC-267, TC-341); **new** N13 (before the same-artifact and drain rules) | TC-267, TC-341 |
| C32 no ping inside a window | kept | BW `test_no_keep_warm_ping_fires_inside_the_window` (TC-267, TC-341) | TC-267, TC-341 |
| C33 keep-warm retires before a lease | **narrowed** to "a due session", plus the leased-session exception (only a due record, which has a last use, is retired) | BW `test_a_keep_warm_tick_first_after_the_window_retires_and_never_refreshes` (TC-267, TC-341) | TC-267, TC-341 |
| C34 which records mint or resume | kept | SK first-adjudication and draining tests (+267) | TC-267 |
| C35 same-artifact reset | kept ("an adjudicator session"), **gains** the off side | SK `test_the_same_artifact_guard_retires_before_rejudging` (+267); off: SK first-adjudication test (same work item, guard off, resumes) | TC-267 |
| C36 governing inputs drain | kept, **gains** the act brief's template for a class that acts, "otherwise it stays active", and "a call of any retained class judges under one identity and a class with no template adds nothing" | SK `test_changed_governing_inputs_drain_the_session`, `test_a_changed_loaded_skill_drains_the_session`, `test_the_loop_folds_the_adjudication_template_into_the_governing_inputs` (+267); CA identity, switching, editing and override tests (+267); **new** N14 (the other two guides, the process configuration, a skill in the second tool's directory), N15 (the questions home for the first-acceptance and combined classes) | TC-267 |
| C37 runner version drains | **narrowed** to both versions known; **gains** "an unknown version drains nothing" | SK `test_cli_version_drift_drains_the_session`, `test_the_runner_version_is_read_for_a_retained_launch` (+267); **new** N37 | TC-267 |
| C38 clear point | kept | SK draining tests (+267); **new** N16 | TC-267 |
| C39 lineage | kept | SK lineage and re-adjudication tests (+267) | TC-267 |
| C40 resume and mint forms | kept, scrubbed | SK first-adjudication test, `test_codex_resume_drops_a_working_directory_and_ephemeral_flag` (+267) | TC-267 |
| C41 launch environment | kept | SK `test_a_retained_codex_route_runs_under_its_dedicated_home_and_reads_occupancy` (+267); **new** N17 | TC-267 |
| C42 one runner from the prepared launch | kept | TOK three prepared-route tests (+267); **new** N18 (family and tier) | TC-267 |
| C43 identity; account | kept | ACC `test_a_record_written_before_accounts_is_not_its_own_and_mints_once`, `test_another_accounts_record_is_never_resumed` (TC-364); SK `test_a_record_naming_another_scope_reads_as_no_record` (TC-351) | TC-364, TC-351 |
| C44 unqualified: no account home | kept | **new** N17 | TC-267 |
| C45 what bookkeeping folds | kept ("reported occupancy and window") | SK first-adjudication test (+267); **new** N19 (the window) | TC-267 |
| C83 a mint's generation | **gained**: one more than the record's last, so the first is 1 (the code's `prior + 1`) | SK first-adjudication test (1), `test_a_draining_session_retires_at_a_clear_point` (2) (+267); TC-329's tests | TC-267, TC-329 |
| C46 exit, timeout or error retires | kept | SK `test_an_errored_session_retires_at_once` (+267); **new** N20 (a timeout at exit 0) | TC-267 |
| C47 authentication failure | kept | TOK auth-failure tests (TC-267) | TC-267 |
| C48 crest drains, codex capped | kept ("at the dial or above"), **gains** "one below the dial leaves it active" | SK `test_cresting_the_dial_drains_and_does_not_retire`, `test_the_codex_dial_is_clamped_to_its_own_compaction_limit`, `test_a_session_under_the_dial_stays_active` (+267); **new** N21 (exactly at the dial) | TC-267 |
| C49 lands only on its own lease and generation | kept | SK overrun test (TC-267); **new** N22 | TC-267, TC-329 |
| C50 taken-over record left alone | kept | SK `test_a_late_first_mint_never_replaces_the_session_that_took_its_lease_over` (TC-329), overrun test (TC-267) | TC-267, TC-329 |
| C51 accounting columns | kept | SK first-adjudication test (+267) | TC-267 |
| C52 never busy; deferred reports pending | kept | SK `test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes` (TC-267); **new** N23 (a deferred mint's own generation) | TC-267 |
| C53 a raising launch | kept | SK raising-launch tests (+267), first-mint test (TC-329) | TC-267, TC-329 |
| C54 clock, markers in order, stale rule | kept | SK release-before-expiry test (TC-267); **new** N24 | TC-267 |
| C55 release drops its publisher's lease | kept | SK release and replay tests (TC-267) | TC-267 |
| C56 retirement's reach | kept | SK retire-marker and replay tests (TC-267) | TC-267 |
| C57 a bookkeeping that no longer lands releases its lease | kept | SK replayed-bookkeep test (TC-267); **new** N25 | TC-267 |
| C58 at most once, inert replay | kept | SK replay tests (TC-267); **new** N26 (a lockless read) | TC-267 |
| C59 leaseless lease-only removed | **narrowed** to "a lease-only record a fold leaves without a lease" | TOK `test_an_auth_failure_on_a_first_mint_leaves_no_record` (TC-267) | TC-267 |
| C60 deleted by its own name | kept | SK `test_a_reader_never_deletes_a_marker_it_did_not_apply` (TC-267) | TC-267 |
| C61 unreadable marker stays | kept | SK unreadable-marker test (TC-267) | TC-267 |
| C62 malformed marker deleted, one line | kept ("on standard error") | SK malformed-marker test (TC-267) | TC-267 |
| C63 lockless readers fold, never delete | kept | SK release-marker test (TC-267); **new** N27 (a pending bookkeeping) | TC-267 |
| C64 built when minutes on; ticked per poll | **narrowed** "once per dispatcher poll" to "on its polls" (the loop skips the tick while a fatal event drains) | SK dial-0 and registry tests; **new** N28 | TC-268 |
| C65 when a ping is due | kept, "due only for" | SK `test_keep_warm_is_due_only_for_an_active_anthropic_session_with_work` | TC-268 |
| C66 one-turn runner only | kept | SK `test_keep_warm_pings_only_a_route_whose_adapter_bounds_one_turn` | TC-268 |
| C67 prepared under the lock; skips; carries family and home | kept, **gains** "saying why and leaving the record as it was" and "resumes the record's session" | TOK `test_a_keep_warm_ping_passes_the_token_or_skips_and_keeps_the_session` (TC-268), `test_keep_warm_never_warms_a_record_of_another_family` (+268); SK bounded-turn test (resume); **new** N29 | TC-268 |
| C84 a leased due session is skipped, naming the holder | **gained** | SK `test_keep_warm_skips_a_session_an_adjudication_holds` | TC-268 |
| C68 the ping's properties | kept | SK `test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it`; **new** N30 (prompt, wall) | TC-268 |
| C69 one at a time | kept | the same test | TC-268 |
| C85 each skip or hold said once while it stays true | **gained** | SK `test_keep_warm_skips_with_its_reason_when_an_adjudication_holds_the_lease`, `test_a_finished_ping_waits_for_a_clean_trunk_to_be_recorded` | TC-268 |
| C70 log recorded between polls, clean trunk | **narrowed**: "never committed" becomes "as any call is recorded, to the primary-checkout spool when the dispatcher runs from the primary checkout" | SK bounded-turn test (the tick's thread), `test_a_keep_warm_ping_from_the_primary_checkout_spools_its_log`, dirty-trunk and shared-check tests; TOK `test_a_keep_warm_ping_launches_one_route_snapshot` (+268: the row's declared environment) | TC-268 |
| C71 run's end | kept | SK run's-end tests; **new** N31 (no log over a dirty trunk), N39 (a ping still in flight is waited out) | TC-268 |
| C72 unended process tree raised | kept | SK three unended-tree tests (TC-268); **new** N31 | TC-268 |
| C73 other ping failure recorded | kept | SK `test_an_ordinary_ping_failure_is_still_recorded_and_swallowed` (TC-268) | TC-268 |
| C74 reviewer table's one reader | kept, **gains** "a final reviewer other than fresh or persisted" (the reader's word check) | SK three malformed-reviewer tests, `test_a_malformed_final_reviewer_turns_retention_off_through_the_draw`; **new** N32 | TC-266 |
| C75 no scope cases | kept | SK review-dial-off, no-claim-base and loop-draw tests | TC-266, TC-351 |
| C76 narrow round's stage | kept | SK `test_review_retention_names_the_stage_it_settled` (TC-351) | TC-351 |
| C77 full round | kept | SK gating-round, persisted and scope-retirement tests (TC-351) | TC-351 |
| C78 the pin | kept | SK `test_an_unavailable_final_route_falls_back_and_mints` (TC-351) | TC-351 |
| C79 scoped record's rules | kept | SK `test_keep_warm_never_pings_a_reviewer_record`, `test_a_changed_reviewer_template_drains_the_retained_reviewer` (TC-351); **new** N33, N34 | TC-351 |
| C80 the one record reader | kept ("first-call-retired") | SK variant, wrong-shape, misfiled, missing-field and mistyped tests (TC-351); **new** N35 | TC-351 |
| C81 the loop's routing state | kept | SK loop-draw and template-read tests (TC-351); CA keep-request test (+351: the scope only for a review); **new** N36 (the stage) | TC-351 |

**Not added:** IF-272's lookup caching (once per root, WI-874) is a
performance property outside its contract, and its test stays as it is.
WI-1088's I5 (the coordinator's lease among the lock's users) is dropped
(D4): the `Contract IF-273:` body does not carry it, and the lease's locking
is LLR-300's and TC-317's ("a lane worktree reads and locks the primary
checkout's lease"). Stating it here would be the duplication the fourteenth
sitting flagged.

**Totals.** 81 clauses kept, none cut:
- 7 narrowed (C10, C19, C33, C37, C59, C64, C70);
- 3 gained from the interfaces (I1, I3, I4);
- 4 gained as new clauses (C82 to C85);
- 9 kept clauses gain a qualifier or their other side (C3, C14, C25, C35,
  C36, C48, C65, C67, C74).

Every clause is stated in the text of at least one of LLR-270's test cases
(§3) and driven by a test that case names. The tests: 40 new tests or
assertions (N1 to N40, §7), and re-tags (§3.4).

---

## 3. The test cases

### 3.1 Which takes which clauses (D5)

| Test case | Clauses | Change |
|---|---|---|
| TC-266 | configuration, coverage, the off dials, the reviewer reader: C82, C1 to C6, C74, C75 | **text amended** |
| TC-267 | planning, store, lock, markers, lease, blackout, pre-launch rules, launch, bookkeeping, contention: C7 to C63, I1, I3, I4, C83 (bar C27, C28, C30, C43) | **text amended**; re-tags |
| TC-268 | keep-warm: C5, C64 to C73, C84, C85 | **text amended**; two re-tags |
| TC-329 | a route's first call: C15, C25, C27 to C30, C49, C50, C53, C83 | **text amended** (the account) |
| TC-351 | review: C10, C43, C75 to C81, with SR-239's keys and LLR-269's audit columns | **text amended**; re-tags |
| TC-322 | the request and the identity (LLR-305's and C36's) | unchanged |
| TC-341 | blackout: C31 to C33, with SR-227's and SR-237's in-window resume | unchanged |
| TC-364 | the account identity: C43 | unchanged |

**Why text amendments, not re-tags alone** (reverses WI-1088's D14 for
LLR-270's cases). The sitting reads coverage from the case texts. With
re-tags alone, the 11 clauses no text states, I1 and the gains would leave
LLR-270 open to a RETURN on the same ground as LLR-564. TC-268 and TC-329
also contradict the reworded row (the lease release; the account), and
brief rule 3 asks that each test case be checked against the rows it
verifies after the rewording. An amended case is re-accepted per row, so
each of the five is rewritten under all three rules below: inherited code
names scrubbed, every clause owned by a row it verifies, every clause
asserted by a test it names.

### 3.2 The five amended test cases, in full

`verifies`, `level`, `tier`, `automated`, `status` (`Accepted`) and `phase`
are unchanged on each; `evidence` regenerates.

**TC-266.** Dropped: "this repository declares the same adjudicator keys"
and the repository's reviewer values. No row states them, and no test
asserts the values. Scrubbed: the setting keys and the table names written
as code.

```toml
method = "Read the shipped configuration template and assert it declares the adjudicator and reviewer reset percents 0 and a fresh final reviewer. At adjudicator percent 0, assert an adjudication plans no keep, reads neither the runner's version nor the store, writes no store, and launches with the argument list and environment of a fresh session; that the loop plans no keep; and that no keep-warm is built. At reviewer percent 0, assert no review round is kept or written. With the percent on, assert the configuration reads the percent, the retained classes, the keep-warm minutes and the same-artifact reset from the adjudicator table, and that a missing table and each malformed setting (a boolean or out-of-range percent, retained classes that are not a list of names, keep-warm minutes or a same-artifact reset of the wrong type) read as that setting's default; and that only an adjudication of a retained class on a named route with no review scope, or a review round of either phase on a named route with a scope, is kept. Read the reviewer table missing, unreadable and unparseable, with a non-numeric, boolean or out-of-range percent, and with a final reviewer that is neither fresh nor persisted, by word or by type: each reads off and fresh, even beside a persisted final reviewer or a positive percent, and loop review draws then retain nothing; a persisted final reviewer reads fresh while the reviewer percent is 0."
expected = "Satisfies LLR-270 (parents SR-227 and SR-239): the layer ships off; an off adjudicator percent launches exactly as a fresh session and builds no keep-warm; each adjudicator setting is read, and a malformed one fails closed to its default; only a covered call is kept; and a malformed reviewer table fails closed to no review retention and a fresh final reviewer."
```

**TC-267.** Dropped: an unretained codex call's occupancy under the
inherited home, and "from the rollout", both LLR-290's (TC-303 names their
tests). Also dropped: "without weakening ordinary chain continuity", which
no named test pairs with a post-window use. Scrubbed: the codex home
variable's name.

```toml
method = "With the adjudicator reset percent on, over recorded outputs of the claude, codex and opencode runners, assert for each runner that the first adjudication mints (the claude runner handed its session id before launch, the codex and opencode runners reporting theirs in their output) at generation 1 with its occupancy and window recorded, and releases its lease, and that the next adjudication of the same work item, with the same-artifact reset off, resumes by that id in the runner's own resume form, the codex runner's without a working-directory or ephemeral option. Planning: a route whose preparation is refused, for a competing credential or an unreadable token, takes no lease and creates no home; a retained call launches the selected route's prepared family, template, model, tier and resolved executable rather than the caller's, the version probe running that same executable; and no keep is built without its prepared launch. Launch: a retained codex route on a qualified entry launches under its account's codex home and reads its occupancy there; a retained route on an unqualified entry launches under the ambient environment, with no account home. The store: a lane worktree and its primary checkout resolve one store in the primary checkout's output directory; outside a repository, or with a git common directory not named .git, the output directory is the root's own; an empty scope names the route's adjudicator record. The directory lock creates its directory and leaves no lock file once its holder leaves; the store lock is that lock on the store, and a second holder is refused; a lock file older than two minutes is taken over, while a younger one holds; a lock create refused as access denied is retried and the lock taken, one refused that way through the wait is refused as busy, naming the lock file and the refusal, and any other refusal of the create is raised after one attempt. A record is written through its own temporary file and a replace, leaving no temporary file. Then one test per reset clause: under the dial the session stays active, at the dial or above it drains without retiring, and the codex dial is clamped to 85; a draining session is still resumed while a queued adjudication succeeds an item it judged, while a lane is out on such an item, and for an item that continues its chain, but not for a queued row that is no adjudication, and is retired at the first launch where none of these holds, the next launch minting generation 2; the chain is the transitive lineage, so a queued re-adjudication naming only the worker an adjudication sent back keeps the chain open, supersession links count, a cycle ends, and launching that re-adjudication continues the chain; a reported error, a non-zero exit and a timeout, even at exit 0, each retire at once; an authentication failure records the failed call, releases only its lease and leaves the session record unchanged, while another failure retires it; a resumed call's observation never lands on another generation; a launch that raises retires the session and releases its lease, and does so under a store lock another holder keeps throughout: the record is untouched while the lock is held, keep-warm skips it, and the next launch retires it and mints, leaving no pending marker; the governing inputs are each of the three agent guides, the process configuration, a skill file in either agent tool's skill directory, each retained class's template or its override, the act brief for a class that acts and the tier questions' home for a class that composes it, and a change to a guide, the configuration, a skill, a template or an override drains, while a call of another retained class drains nothing and a class with no template adds nothing; a changed runner version drains, an unknown one drains nothing, and the runner's version is read for a retained launch; the same-artifact guard retires before rejudging; at the first keep after a blackout window, the blackout retirement comes before the same-artifact and drain rules and overrides a pending chain, an in-window wrap-up resume is permitted, and keep-warm is suppressed inside the window; after a window the keep-warm retires a due session last used before the window's end before it takes any lease, never refreshing it, and leaves a session another call's lease holds to that call. Each call's accounting carries its session generation and reset reason. The lease: a keep's lease runs to the call's deadline plus 300 seconds; an adjudication meeting a keep-warm lease runs unretained, its stated reason naming the holder; when a holder's lease expires while it is still running, the next adjudication, or the next keep-warm lease, retires that session and mints rather than resuming it; a keep-warm lease meeting a held store lock writes nothing. Under store-lock contention, assert a bookkept active or draining call, an authentication-failure release, a keep-warm ping and a scope retirement publish durably, a deferred bookkeeping reporting the reason pending and its call's own generation without raising, and apply in publication order before expiry retirement on the next locked read; each marker is named by its record and a hash of its publisher, each scope retirement under a fresh publisher, and names the record's identity, its publisher, session, generation, publication time and kind; a pending release or bookkeeping leaves the record due for keep-warm; a reader never deletes a marker it did not apply; a release drops its publisher's lease; a retirement marker spares a newer session and a lease its publisher does not hold; a bookkeeping that no longer lands releases its own lease if still held; with every marker deletion failing, a replayed bookkeep neither frees a newer holder's lease nor overwrites its observation, competing resumed calls receive the session once, and replayed release, call-retirement and scope-retirement markers are inert on a locked and a lockless read; a call that overran its lease and bookkeeps after its successor took the route leaves that record untouched; a lease-only record its applied marker leaves without a lease is removed; a malformed marker is removed as absent with one line on standard error, an unreadable marker remains and holds back expiry retirement, and a failed publication reaches the caller and leaves no marker."
expected = "Satisfies LLR-270 (parent SR-227) with the reset percent on: a retained call launches only its prepared route; each runner's resume and occupancy are read from its own output under the launch environment its entry gives; the store resolves to the primary checkout and is written whole by one holder at a time, under a lock taken over only when stale; every ruled reset rule holds, the blackout retirement first. Under contention, a finished call's observation, reset decision and lease release, and a scope retirement, remain durable until the next locked read applies them before expiry retirement; no reader deletes an unapplied marker. A marker takes effect at most once and never changes a record another call holds. An access-denied lock create is retried as held, one refused that way to the deadline is refused as busy and named, and any other refusal is raised."
```

**TC-268.** Corrected:
- "releases its lease" becomes "no lease remains": the code takes none,
  and SR-227's "skips and releases its lease" has the same outcome;
- "the next tick writes its session log to the primary-checkout spool"
  becomes two clauses, each asserted: the tick records it on its own thread
  as any call is recorded, and a ping recorded from the primary checkout
  writes to the spool;
- the unended tree is raised "after recording the call", not "to the
  spool", which no test asserts on that path.

Scrubbed: the unended-tree exception's name, the role written as a
constant, and the error outcome's word.

```toml
method = "With the adjudicator reset percent and the keep-warm minutes on, assert the dispatcher builds its keep-warm from the routing registry, its ping launching the row's declared environment, and ticks it on its polls; with either off, none is built. Assert a ping is due only for an active ANTHROPIC adjudicator session idle past the minutes while lanes are out, and is taken only on a route whose runner bounds a call to one turn (an ANTHROPIC route served through opencode is never pinged). Assert the keep-warm prepares the route under the store lock before any lease: an unavailable launch credential skips the ping, saying why, with no lease remaining and the session record unchanged; a prepared family other than the record's skips it, saying why, before any lease; a due session another call's lease holds is skipped, naming the holder; and each skip or hold is said once while it stays true. Drive the dispatcher's keep-warm over a retained session with an injected launch that blocks: the tick returns at once with the ping on its own thread holding the lease; a second tick starts nothing and says so; nothing is committed while the ping runs; and once it finishes, the next tick records it on the tick's own thread as any call is recorded. The ping resumed the session under the prepared family and home, with a one-word acknowledgement prompt, bounded to one turn and a 300-second wall, and is logged as an ordinary call with the keep-warm role and source, its outcome and occupancy filled; the record is updated and the lease released. A ping recorded from the primary checkout writes its session log to the spool and commits nothing. A finished ping over a dirty trunk is held and said until the trunk is clean, a substantive uncommitted change in a real repository holding it. At the run's end a ping still in flight is waited out and recorded over a clean trunk; over a dirty one it is not recorded, its session log is not written, and the reason is printed and returned. A ping whose launch could not end its process tree makes the next tick and the run's end raise that failure, after recording the call over a clean trunk and unrecorded over a dirty one, and a failed recording never replaces it; any other ping failure is recorded as an error call and the run continues."
expected = "Satisfies LLR-270 (parents SR-227 and SR-238) for keep-warm: one bounded turn off the scheduler's thread, prepared before any lease, never racing another call on the session, recorded like any other call on the dispatcher's thread, and an unended process tree always raised."
```

**TC-329.** One phrase: "only the minting call's family, route id and lease"
becomes "only the minting call's family, route, account and lease"; the
method changes nowhere else and the expected not at all. N40 asserts it.
The generation numbers are now C83's.

```toml
method = "With the dial on and no route record, release two first adjudications together. Assert exactly one takes a keep and mints while the other runs unretained with its reason; before launch the store contains only the minting call's family, route, account and lease, and after bookkeeping it contains generation 1, the minted id and active state with the lease released. Assert a first call that never finishes holds the route until expiry, after which the next call retires that lease-only record as lease expired unreleased and mints under its own lease; the late first call records store moved on and leaves the new lease. Assert a first call whose lease expired, finishing after the call that took over minted, was bookkept and released its lease, records store moved on and leaves that generation-1 session unchanged. Assert a first mint whose launch raises removes its record and pending marker, allowing a later first call; at dial zero a first call writes no store. Assert a second first call whose first store-lock create is refused as access denied, with no lease wait, runs unretained naming why, and the store keeps only the first call's lease."
expected = "Satisfies SR-227 and LLR-270 for a route's first call: no two first calls mint at once, a late mint never replaces the record of the call that took its lease over, running or finished, and abandonment or expiry leaves no live first-call lease."
```

**TC-351.** Gained:
- the outcomes of its three drive-only clauses (template changes, pin
  fallback, the loop's hand-off);
- C76 to C80's completions;
- a change of claim alone and of phase alone (N38).

"Session-mode and keep-scope" become "session mode and keep scope", the
audit columns SR-239 names.

```toml
method = "With reviewer retention on, drive iteration and full rounds across lanes, claims, phases and stages, malformed or misfiled scoped records, keep-warm, reviewer template changes, an unavailable pinned route and the loop's hand-off. Assert two iteration rounds of one lane, claim and phase resume one session, while another lane, another claim, another phase or the final stage keeps its own; an empty scope names the route's adjudicator record; a lane with no claim base, and a draw of a phase that is no review, keep no scope. A narrow round keeps the iteration stage; drawing a full round retires the lane's live iteration session through a retirement marker the next pin honours at once, and the full round runs unretained with a fresh final reviewer, or resumes only the final reviewer's own session with a persisted one. The pin is the live record of the settled scope, and an unavailable pinned route falls back to ordinary selection and mints. A scoped record skips the same-artifact reset, drains at the reviewer percent, retires at its next round once draining, and is never due a keep-warm ping; a changed reviewer template drains it. Every record shape the store writes reads back; a record of another shape, filed under another identity's name, not an object, missing a field its consumers read, carrying an optional occupancy, use or compaction field of a type its writer never produces, or held in an unreadable file is no record, and the next round mints and bookkeeps a fresh session instead of resuming and raising. The loop keeps the round's scope, stage and once-resolved reviewer template text in its routing state, and passes the scope and that text to the keep only for a review. Each review session log records its session mode, fresh or resumed, and its keep scope."
expected = "Satisfies SR-239 through LLR-269 and LLR-270: only its lane, claim, phase and stage resume; invalid or other-keyed state mints fresh; iteration and final reviewers remain separate; a scoped record follows its own reset rules and is never warmed; and session mode and keep scope are recorded."
```

### 3.3 The three cases left unchanged, checked against the reworded row

- **TC-341** states the blackout retirement (C31), no ping inside a window
  (C32), no refresh of a stale record (C33) and the in-window wrap-up
  resume. That last clause is SR-227's and SR-237's, and TC-341 verifies
  both. Its "pre-window" use states less than C31's "before the window's
  end". Every clause is asserted by its five named tests.
- **TC-364** states C43 on legacy, other-account and matching records, each
  asserted by its named tests.
- **TC-322** states the request and the identity:
  - the request is LLR-305's REQUEST;
  - "switching retained classes drains nothing" and "a class without a
    template adds neither path nor text" are now C36's words;
  - the review identity is LLR-305's.

  Two flaws stay, since the case is not touched (Found, not fixed, 1): it
  names test functions, and its "configuration" is asserted by no test it
  names (the stub drops it). No LLR-270 clause depends on TC-322's text: the
  act brief and the questions home are stated in TC-267.

### 3.4 Re-tags (one docstring line each)

The rule: each test that asserts a clause a case's amended text states
carries that case's tag. The final list is computed at the build from the
texts above. Measured now:

- **TC-267 gains:**
  - about 30 SK tests that assert its clauses but carry only the module tag
    (the first-adjudication, codex-resume, codex-home, draining, lineage,
    errored, raising-launch, governing-input, version, same-artifact,
    clamp, loop-fold, temporary-file, second-holder, keep-warm-lease,
    under-the-dial, crest, expired-lease, primary-checkout and empty-scope
    tests);
  - TOK's five prepared-route tests (WI-1088's list);
  - CA's keep-request, switching, editing, override, no-template and
    act-brief tests;
  - ACC's marker test.
- **TC-268 gains:** TOK `test_keep_warm_never_warms_a_record_of_another_family`
  and `test_a_keep_warm_ping_launches_one_route_snapshot`.
- **TC-351 gains:** CA `test_the_loop_composes_the_same_keep_request_as_before`
  (the scope only for a review), and any SK test asserting a TC-351 clause
  without its tag.

The SK module tag (TC-266, TC-268, TC-303) stays. Narrowing it would re-tag
123 tests and move TC-303's naming, which is outside this item (Found, not
fixed, 2).

---

## 4. IF-247 and IF-248: not linked here (D7)

Both are already reached through a constraining design row, LLR-290, so the
coverage line does not need them. Linking LLR-270 would:

- **for IF-248, set the row against a contract body I may not edit.** The
  `Contract IF-248:` body says the keep-warm lease, like the keep, first
  retires a live session "last used before the end of the most recent window
  that ended (or with no last use)". The code retires only a due record
  (`take_warm_lease` runs the retirement over the due list, and a record
  with no last use is never due). The reworded row says so (C33, narrowed).
  The body's fix is F-5's migration of the keep operation's bodies, and the
  brief says to stop on any body change. Linking now would place a
  constraining row in plain disagreement with its interface's contract.
- **for IF-247, add a record-format obligation.** Its body carries the
  record's file name (a hash of the route, scope and account), every field
  (session id, generation, state, reset reason, judged items, runner
  version, lease, governing hash, window, occupancy, percent, start and use
  stamps) and LLR-290's codex baselines. LLR-270 states the behaviour, not
  the format. Linking would gain about ten format clauses, each needing a
  test case's text and a test, beyond this item's two interfaces.

**Recorded:** a follow-up, after F-5 migrates the keep operation's bodies,
links LLR-270 to IF-247 and IF-248 (Found, not fixed, 3). The alternative
the coordinator may take: link IF-247 now, with one gained sentence naming
the record's fields and its test case's text, and IF-248 after F-5.

---

## 5. The vocabulary under the first row rule (D8)

**Paraphrased** (WI-1088's D15, kept):
- the three agent guide files become "the three agent guides at the
  repository root";
- the process settings file becomes "the process configuration", and its
  template "the process configuration's template";
- the two skill globs become "every skill file in the two agent tools' skill
  directories";
- the output directory, and the store's directory under it, are described
  rather than named.

Every function, constant, exception, flag and test name is replaced by the
behaviour it names.

**Kept as vocabulary:**
- the runner executables claude, codex and opencode, which are products, as
  LLR-300 keeps Bash and PowerShell;
- the family values ANTHROPIC and OPENAI, which are routing-registry cell
  values;
- the work registry's Predecessors and Supersedes cells;
- git's `.git` directory name, which IF-272's fallback turns on;
- the reset reasons the record and the log carry (lease expired unreleased,
  blackout, store moved on, pending), which are observable values;
- the final reviewer's two words, fresh and persisted;
- session mode and keep scope, the audit columns SR-239 names.

**The test cases' scrubs** (each amended case is re-accepted per row):
- TC-266: the setting keys and table names written as code;
- TC-267: the codex home variable;
- TC-268: the unended-tree exception's name, the role constant and the error
  outcome's word;
- TC-351: the column names' hyphens.

TC-322, TC-341 and TC-364 are not touched, so their inherited names stay;
only TC-322 has any.

---

## 6. The naming cases and the repeat check (D9)

The strict repeat check reports a name only when **every** design row and
requirement the case verifies constrains it (`coherence.repeat_findings`).
Once LLR-270 constrains IF-272 and IF-273:

| Case | Names | Verifies | Repeats? |
|---|---|---|---|
| TC-267 | IF-273 (and IF-247, IF-248) | SR-227, LLR-270 | no: SR-227 constrains nothing |
| TC-317 | IF-272, IF-273 (and IF-271, IF-274, IF-275) | SR-156, SR-229, SR-237, LLR-300, LLR-140 | no: none of them constrains IF-272 or IF-273 |

**No strip is owed, and none is made.** A strip of a name that does not
repeat would be a routed change to an accepted case for no finding. After
the build, the coverage line should read:

    interface coverage: 239 interface(s): 239 through a constraining design row, 0 through a constraining requirement, 0 through a naming test case, 0 by observation alone, 0 unreached

This is predicted, not measured; the Deliverable quotes the measured line.
LLR-270 joins the warn-only companion-cell advisory (a constraining row
without Dimensions and OutOfDomain cells), as LLR-300, LLR-564 and LLR-565
did. No companion cell is added (D12).

---

## 7. The tests, by module, red first (D10)

Each test or assertion below pins a behaviour the code already has, so none
can be red on the base tree. Each is shown red against a one-line breakage
of the code it pins, by a scratch runner in `D:/rt1090`: a byte-exact
replace, one node run, then restore and `git status` clean. The failing line
goes in the Deliverable (WI-1088's D12). No shipped code changes. N1 to N36
are WI-1088's, renamed only where noted; N37 to N40 are new at this base.

**`tests/test_session_keep.py`** (smoke; module tag TC-266, TC-268, TC-303;
"+267" and "+351" are the per-test tags each new test carries):

| Test | Clause | Breakage shown red |
|---|---|---|
| N1 `test_the_keep_configuration_reads_each_adjudicator_setting` | C1 | the same-artifact setting not read |
| N2 `test_each_malformed_adjudicator_setting_reads_its_default` (6 cases: a boolean percent, 150, -1, retained classes not a list, string minutes, a string same-artifact value) | C2 | the dial reader accepting a boolean |
| N3 `test_a_call_on_no_named_route_or_outside_its_scope_is_never_kept` (3 cases) | C3, C6 | the named-route check dropped |
| N4 an assertion in `test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session`: the store's reader patched to raise | C4 | planning reading the store first |
| N5 `test_a_keep_is_never_built_without_its_prepared_launch` (+267) | C8 | the prepared field given a default |
| N6 `test_outside_a_repository_the_output_directory_is_the_roots` (2 cases: no git answer; a common directory not named `.git`) (+267) | I1 | the fallback returning the common directory's parent |
| N7 `test_the_store_lock_is_the_directory_lock_on_the_store` (+267) | C11 | the store lock given its own lock file |
| N8 `test_a_keep_warm_lease_meeting_a_held_store_lock_writes_nothing` (+267) | C12 | the keep-warm lease taken without the lock |
| N9 `test_a_lock_file_older_than_two_minutes_is_taken_over_and_a_younger_one_holds` (2 cases) (+267) | C14 | the stale age set to never; the age check dropped |
| N10 `test_a_record_is_written_through_a_temporary_file_and_a_replace` (+267) | C18 | a direct write to the record's path |
| N11 `test_each_scope_retirement_publishes_its_own_whole_marker` (+267) | C20, C21 | a fixed retirement id |
| N12 `test_a_keep_warm_lease_retires_an_expired_unreleased_lease` (+267) | C29 | the stale-lease rule skipped for the keep-warm lease |
| N14 `test_changed_governing_inputs_drain_the_session`, parametrized over the other two guides, the process configuration and a skill in the second tool's directory (4 new cases) (+267) | C36 | one input dropped from the governing list |
| N16 `test_a_queued_non_adjudication_row_never_holds_a_draining_session` (+267) | C38 | any queued row counted |
| N19 an assertion in the first-adjudication test: the window folded (+267) | C45 | the window not copied |
| N20 `test_a_timed_out_call_retires_its_session_at_exit_zero` (+267) | C46 | the timeout ignored |
| N21 an assertion in the crest test: exactly at the dial (+267) | C48 | `>=` made `>` |
| N22 `test_a_resumed_calls_observation_never_lands_on_another_generation` (+267) | C49 | the generation check dropped |
| N23 an assertion in the deferred-bookkeeping test: a deferred mint reports its own next generation | C52 | the deferred generation taken from the record |
| N24 `test_markers_fold_in_publication_order` (+267) | C54 | markers folded by name |
| N25 `test_a_bookkeeping_that_no_longer_lands_releases_its_own_lease` (+267) | C57 | the release dropped |
| N26 `test_a_replayed_marker_is_inert_on_a_lockless_read` (+267) | C58 | the lockless fold ignoring the lease check |
| N27 `test_a_pending_bookkeeping_leaves_the_record_due_for_keep_warm` (+267) | C63 | the lockless fold treating a bookkeeping as a retirement |
| N29 `test_the_keep_warm_prepares_under_the_lock_and_carries_the_prepared_family` | C67 | the preparation moved before the lock |
| N30 assertions in the bounded-turn ping test: the prompt and the 300 s wall | C68 | the wall changed |
| N31 assertions in the two dirty-trunk run's-end tests: the spool holds no log | C71, C72 | the log written before the dirty check |
| N32 `test_a_malformed_reviewer_dial_reads_off_and_fresh`, parametrized over 101, -1, an unreadable file and a boolean percent beside a persisted final reviewer (4 new cases) | C74 | the boolean check dropped from the percent test |
| N33 `test_a_scoped_record_skips_the_same_artifact_reset` (+351) | C79 | the scope exemption dropped |
| N34 `test_a_scoped_record_drains_at_the_reviewer_percent` (+351) | C79 | the adjudicator percent used |
| N35 `test_an_unreadable_record_file_is_no_record_and_the_call_mints` (+351) | C80 | a decode error raised |
| N36 an assertion in the loop-draw test: the routing state keeps the stage | C81 | the stage not stored |
| N37 `test_an_unknown_runner_version_drains_nothing` (2 cases: unknown now; unknown at the mint) (+267) | C37 | the known-version check dropped |
| N38 `test_another_claim_or_phase_keeps_its_own_review_session` (2 cases) (+351) | SR-239's keys (TC-351) | the phase left out of the scope |
| N39 `test_the_run_end_waits_out_a_ping_still_in_flight` (a launch held open by an event) | C71 | the run's end no longer waits on the ping |
| N40 an assertion in `test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained`: the lease-only record holds exactly its identity and lease | C27 (TC-329) | the account dropped from the lease-only record |

**Other modules:**

| Test | Module (tier) | Clause | Breakage shown red |
|---|---|---|---|
| N13 `test_the_blackout_retirement_comes_before_the_same_artifact_and_drain_rules` (TC-267) | BW (smoke), placed among the keep tests, away from WI-1092's guard tests | C31 | the blackout check moved after the pre-launch rules |
| N15 `test_the_questions_home_joins_the_first_acceptance_and_combined_identities` (TC-267) | CA (smoke) | C36 | the questions home joined for the amendment class only |
| N17 `test_an_unqualified_retained_route_retains_under_the_ambient_environment` (TC-267) | ACC (smoke) | C41, C44 | an ambient keep given an account home |
| N18 an assertion in the re-tagged `test_a_retained_call_launches_its_prepared_route_not_the_callers`: family and tier from the prepared launch | TOK (smoke) | C42 | the keep's family taken from the caller |
| N28 `test_a_dispatcher_poll_ticks_its_keep_warm_with_lanes_out` (TC-268) | DSP (slow) | C64 | the tick call removed |

**Smoke membership.** About 47 new smoke items:
- 28 new smoke test functions (N28 is slow, N14 and N32 parametrize
  existing tests, and the 9 assertions add none);
- extra cases from the parametrizations: N2 adds 5, N3 adds 2, N6, N9, N37
  and N38 add 1 each, and N14 and N32 add 4 each.

That brings the tier from 4084 to about 4131, under `max-tests = 4235`, so
no re-stamp is expected. If the measured count crosses the cap, the stamp
is re-taken at about 4% over the count, with the reason (brief rule 16).

**`SLOW_MODULES`:** unchanged. N28 joins `test_dispatch`, already slow, and
every other test joins an existing smoke module. The module size ratchet
censuses scripts only, and the complexity ratchet's test census sees small
test functions.

**The modules run** (brief rule 5):
- the modules holding a test tagged with a touched case: `test_session_keep`,
  `test_adjudicator_token`, `test_blackout_window`, `test_accounts`,
  `test_coordinator_adjudicate` and `test_dispatch`;
- every other module `tagidx.py` lists for TC-266, TC-267, TC-268, TC-329
  and TC-351;
- `tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
  `tests/test_complexity_ratchet.py` and `tests/test_dogfood_sync.py`.

They run with `-n 6` and `--basetemp` under `D:/rt1090`. After each commit's
work, `trace.py --root . --strict` and `check_trajectory.py --root .
--strict` run; `run_menu.py smoke` runs once at the end.

---

## 8. Every row change, and the acts owed

### 8.1 LLR-270, amended, in full

`sr_refs` (`["SR-227", "SR-238", "SR-239"]`), `status` (`Accepted`) and
`phase` (`6`) are unchanged. The traced test-refs cell is corrected to the
eight cases that verify the row: it named TC-330 (LLR-305's) and omitted
TC-341, TC-351 and TC-364 (D11). The rationale changes one phrase: "act and
record", the service's two step names, becomes "the session service's
launch and recording steps"; the title changes the same way.

```toml
[design.LLR-270]
title = "The keep operation retains adjudicator and loop reviewer sessions through the session service's ordinary calls, inert at dial 0"
detail = """The keep operation retains a covered call's session as one more step of that call, through the session service's ordinary launch and recording steps: the call resumes or mints its retained session, the store, its lock and the record's lease keep one call on a session and one writer on a record at a time, and at a reset percent of 0 the layer is inert. The parts below are the stages of that one keep. CONFIGURATION. The kit ships the layer off: the process configuration's template declares the adjudicator and reviewer reset percents 0 and a fresh final reviewer. The keep operation reads the process configuration's adjudicator table: the reset percent, an integer from 0 to 100; the retained brief classes; the keep-warm minutes; and the same-artifact reset. A missing table, or a value outside its type or range, reads as that setting's default. An adjudication is covered only on a named route, with no review scope, for a retained brief class while the reset percent is above 0; a loop review round, in either review phase, only on a named route with a non-empty scope while the reviewer reset percent is above 0. A call that is not covered gets no keep, decided before the runner's version or the store is read: no session id is minted, no resume argument is added, no store is written, and the launch, its arguments and its environment, equals a fresh session's; at a reset percent of 0 no keep-warm is built. For a covered call, planning prepares the selected route's launch (LLR-305) before it takes a keep, so a refused preparation takes no lease and creates no home, and it hands the keep the selected route, the prepared family and the prepared launch, without which no keep is built. THE STORE. The primary checkout's output directory is the untracked output directory in the parent of the git common directory when that directory is named .git, and in the root given otherwise (git gives no answer, or the root is in no repository), so a lane worktree resolves its primary checkout's directory. The retained-session store is a directory under it holding one record per family, route, account and scope, an empty scope naming the route's adjudicator record, so a record outlives the lane worktree that wrote it. The directory lock is the exclusive-file lock of a named runtime-store directory: it creates the directory, holds a lock file there created exclusively, and deletes that file when its holder leaves. A lock file older than two minutes is stale and is taken over; a younger one is held. A create of the lock file refused as access denied reads as the lock held and is retried within the wait, as an existing lock is; a lock still held when the wait ends is refused as busy, the refusal naming the lock file and, when the last create was refused as access denied, that refusal; any other refusal of the create is raised after one attempt. The store lock is the directory lock on the retained-session store, and every write of a retained-session record holds it, each record written whole through its own temporary file and a replace. STORE MARKERS. A lease release, a bookkeeping, an abandonment and a scope retirement are each first published without the lock, as one whole store marker beside the record, named by the record and a hash of its publisher: the call's lease holder, or a fresh retirement id for a scope retirement. A marker names the record's identity, its publisher, the session id, the generation, when it was published and its kind: a bookkeeping with the call's raw observation, a release, or a retirement with its reason. The publisher then applies its marker under the store lock within a bounded wait, or the marker stands for the next locked read; a publication that fails raises and leaves no marker. THE LEASE. A record carries a lease naming its holder and when it expires. A keep takes it for the call's wall deadline plus 300 seconds and, while another call holds the record's lease or the store lock stays held, waits up to its lease wait and then runs the call unretained, saying what holds it; bookkeeping and abandonment release it. Where no record exists, the keep writes, under the store lock and before the launch, a lease-only record holding the record's identity and the lease, so a first mint holds the route; the first call's bookkeeping completes that record, and its abandonment removes it when the first mint raises. A lease that expired without being released means its holder is still running past it or has crashed, so its session is never reused: a keep or a keep-warm lease retires it with the reason lease expired unreleased and drops the stale lease, and the launch mints fresh; a crashed first call's lease-only record, which holds no session id, is retired the same way. BLACKOUT. At the first keep after a blackout window, an active or draining record with no last use, or last used before the most recent window's end, is retired with the reason blackout, before the same-artifact, drain and chain-continuity rules. No keep-warm ping is taken inside a window; after one, the keep-warm retires a due session last used before the window's end the same way before it takes any lease, and leaves a session another call's live lease holds to that call. BEFORE A LAUNCH, under the lock: a retired, absent or lease-only record mints, and only an active or draining record resumes. With the same-artifact reset on, an adjudicator session that judged the work item being launched retires; with it off, having judged that item retires nothing. An active session drains when its governing inputs changed: the three agent guides at the repository root, the process configuration, every skill file in the two agent tools' skill directories, the template of every brief class the retained classes name (its wired override text, else its shipped file), with the act brief's template for a class that acts, and the tier questions' home whenever a retained class composes it (the amendment, first-acceptance and combined briefs), so a call of any retained class judges under one identity and a class with no template adds nothing; or when its runner's version, read at planning, differs from the one it was minted under, both being known, an unknown version draining nothing; otherwise it stays active. A draining session retires at a clear point, where the work item being launched continues no chain the session judged and neither a queued adjudication nor an active row is in such a chain; otherwise it resumes. A work item is in such a chain when its lineage, the transitive closure of its Predecessors and Supersedes links through the work registry (a cycle ending where it closes), holds an item the session judged, so a re-adjudication naming only the worker an adjudication sent back is in that adjudication's chain. THE LAUNCH. A retained call is an ordinary call of the session service. It resumes in its runner's own resume form, the codex runner's without its working-directory or ephemeral options; a mint hands the claude runner the session id before launch, and the codex and opencode runners report theirs in their output stream. It launches under LLR-305's launch environment: the selected account's home for a qualified entry, and the ambient environment for an unqualified one, which has no account home and retains under that ambient environment; no family has a home of its own. The prepared launch supplies the family, template, model, tier and resolved executable, so the version probe and the launch run one runner. A retained record's identity is its family, route, account and scope; a record lacking an account, or naming another, reads as no record and the call mints once. AFTER A CALL, when its bookkeeping marker is applied: the call's session id, its reported occupancy and window, and its percent are folded into the record, and the work item joins those it judged; a mint's generation is one more than the record's last, so a route's first session is generation 1. A non-zero exit, a timeout or a reported error retires the session at once, except an authentication failure, which records the failed call, releases only its lease and leaves the session record unchanged; an occupancy percent at the dial or above drains it, the OPENAI family's dial capped at 85, and one below the dial leaves it active. A call's observation lands only while the record still carries that call's own lease, and a resumed call's only on the live session and generation it resumed; landing drops that lease in the same whole-record write. A record another call took over, by its lease or as a successor after a stale-lease retirement, is left alone, and the call lands on nothing with the reset reason store moved on, whether that call still runs or has finished. The call's accounting gains its session generation and reset reason. Bookkeeping never raises busy: a deferred one reports the reset reason pending and the call's own session generation. A launch that raises retires the session it resumed; a first mint that raises removes its lease-only record. UNDER CONTENTION. Every locked read, by a keep, a release, a bookkeeping, an abandonment, a scope retirement or a keep-warm lease, reads the clock first, then folds the record's pending markers in publication order, then applies the stale-lease rule, so no reader retires a lease whose release was published before it observed the expiry. A release drops its publisher's lease; a retirement retires only the live session and generation it names, and drops a lease only when its publisher holds it; a bookkeeping lands under the rule above, and one that no longer lands releases its holder's lease if that lease is still held. Every marker therefore takes effect at most once, so a marker left by a failed delete is inert on a later locked or lockless read. A lease-only record a fold leaves without a lease is removed. Each applied or spent marker is deleted by its own name, never another's; an unreadable marker stays and holds back expiry retirement on that read; a malformed marker is deleted with one line on standard error. The lockless readers, which find the routes due a keep-warm ping and the record a review pins, fold the same markers without deleting them: a pending bookkeeping or release leaves a record eligible for keep-warm, while a pending retirement makes it neither due nor pinned. KEEP-WARM. With the reset percent and the keep-warm minutes both on, the dispatcher builds a keep-warm from the routing registry and ticks it on its polls. A ping is due only for an active ANTHROPIC adjudicator session idle the keep-warm minutes while lanes are out, and is taken only on a route whose runner bounds a call to one turn, the claude runner, so a route served through any other runner is never pinged. Under the lock and before any lease, the keep-warm prepares the selected route; a refused preparation skips the ping without a lease, saying why and leaving the record as it was, a prepared family other than the record's skips it without a lease, saying why, and a due session another call's live lease holds is skipped, naming that holder; otherwise the ping carries the prepared family and home and resumes the record's session. The ping, an ordinary call with the keep-warm role and source and a one-word acknowledgement prompt, bounded to one turn and a 300-second wall, runs on its own thread, so the tick never waits; one ping runs at a time, and a due ping while one is in flight is skipped and said; each skip or hold is said once while it stays true. The dispatcher's own thread records a finished ping's session log between polls, as any call is recorded, to the primary-checkout spool when the dispatcher runs from the primary checkout, and only over a clean trunk; otherwise it holds the log and says so. At the run's end a ping in flight is waited out and recorded by the same clean-trunk rule, and over a dirty trunk its log is not written and the reason is printed and returned. A ping whose launch could not end its process tree hands that failure, with the finished call, to the dispatcher's thread, and the tick that sees it, or the run's end, raises it: over a clean trunk after recording the call, a failure to record riding as its context; over a dirty trunk unrecorded, the hold not deferring it. Any other failure of the ping is recorded as an error call and the run continues. REVIEW. The reviewer table has one reader: a reset percent that is an integer from 0 to 100 and not a boolean, and a persisted final reviewer only while that percent is positive; an absent, unreadable or unparseable table, a percent outside that type or range, or a final reviewer other than fresh or persisted reads as off and fresh. A loop draw's review retention gives its scope, stage and pin: no scope for a phase that is no review, a lane with no claim base, or the reviewer dial off; a narrow round keeps the iteration stage; a full round retires the lane's live iteration records through retirement markers, which the lockless pin honours at once and the next locked read applies, and runs unretained with a fresh final reviewer, or on the final stage with a persisted one. The pin is a live record of the settled scope, read with its pending markers folded; a pin that is unavailable falls through to ordinary selection. A scoped record skips the same-artifact reset, drains at the reviewer percent, is at a clear point at every round, and is never due a keep-warm ping. The store's one reader, for loads and scans alike, accepts only the lease-only, first-call-retired and full shapes its writers produce, with every field its consumers read typed and each optional occupancy, use or compaction field of the type its writer gives it, filed under its identity's own name; any other object, or an absent or unreadable file, is no record and the call mints. The loop keeps a review draw's scope, stage and once-resolved review template text in its routing state, and passes the scope and that text to a keep only for a review."""
rationale = """Retention is one more thing a call does, not a second launch path, so resume, occupancy, reset and keep-warm all go through the session service's launch and recording steps, and the rules and the store sit in their own module beside the service rather than in the roles. The layer ships off because turning it on is the operator's decision after it has been verified on the machine it runs on, and at the off dial the launch is exactly a fresh session's. The lock and the lease exist because a lane's worker and the dispatcher both reach the one store and the one transcript: a torn record or two calls resuming one session at once corrupts the state every later judgement reads. The clear point reads the queue and the lanes rather than the item alone because a draining session that retires while a successor of its own verdict is still queued breaks the round trip the layer exists for. The keep-warm ping is off the dispatcher's thread so a slow ping cannot stall the merges, and its record is on it so its commit is serialised with them. A qualified account home keeps its retained transcript out of a person's own sessions, while an unqualified entry retains in its ambient launch environment; a long-lived credential is read only for the launch that needs it, so no retained record becomes a credential store. The review class uses the existing store, lease and service homes rather than a copy; scoped identity keeps its records distinct from adjudicator records and preserves empty-scope filenames."""
test_refs = "(see TC-266, TC-267, TC-268, TC-322, TC-329, TC-341, TC-351, TC-364)"
constrains = ["IF-272", "IF-273"]
```

The `detail` grows from 11,429 to 13,988 characters (measured on the block
above; every block in this plan parses with `tomllib`). Its length is the
measure of an obligation the code holds; nothing in it is cut.

**Rule 3, against SR-227, SR-238 and SR-239.**
- Each narrowing (C10, C19, C33, C37, C59, C64, C70) states less than the
  live row did, so none can exceed a parent. C37's "both being known" fits
  SR-227's "whose runner version changed".
- The gains state what the code does, inside the parents:
  - C82 is SR-227's "the dial is keyed off";
  - C83 numbers SR-227's "mint and record a session id";
  - C25's holder, C84 and C85 are SR-227's "state why";
  - C67's "no lease" meets SR-227's "a keep-warm ping with an unavailable
    credential skips and releases its lease": either way the ping ends
    holding none;
  - C36's one identity is SR-227's drain "when the inputs it judges under
    change";
  - C74's final-reviewer word is SR-239's "malformed";
  - I1, I3 and I4 sit under SR-227's "write the retention state only whole,
    by one writer at a time".
- **Each test case against its rows, after the rewording.** Every clause of
  the five amended cases is owned by a row it verifies (§3.2's drops removed
  the rest). TC-322, TC-341 and TC-364 neither exceed nor contradict the
  reworded row (§3.3).
- **Recorded:** nothing in LLR-270 is cut.

### 8.2 The acts owed

| Row | Change | Cells | Act owed |
|---|---|---|---|
| LLR-270 | amended (`Accepted`) | `title`, `detail`, `rationale`; routed `constrains` gains IF-272 and IF-273; traced test-refs corrected | re-acceptance (MEANING: seven narrowings, the gains, the half-closures closed) and the link |
| TC-266 | amended (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |
| TC-267 | amended (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |
| TC-268 | amended (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |
| TC-329 | amended (`Accepted`) | `method` | re-acceptance (MEANING: the account) |
| TC-351 | amended (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |

Six rows, one sitting. No row is new, none retires, no status is flipped,
and no snapshot is taken; no id is minted (none of the brief's LLR 571 to
580 or TC 671 to 690 is needed). TC-322, TC-341 and TC-364 change only in
their generated `evidence` cells (re-tags), a traced cell no sitting judges.
No `routed` cell of a test case moves. The registries change, so the view
regeneration (`trunk_step.py --root . --regen`) runs before each commit. No
shipped file changes, so no RESYNC entry is owed. No `Contract IF-NNN:` body
is edited.

---

## 9. Commits (Phase 2)

1. **The plan, revision 1** (this commit).
2. **The runtime directory and the directory lock (IF-272, IF-273):**
   LLR-270's title, rationale, test-refs, `constrains` and its THE STORE
   part; TC-267's store and lock sentences; N6, N7, N9 and N10; the store
   re-tags.
3. **Configuration, coverage and planning:** LLR-270's opening and
   CONFIGURATION part; TC-266 in full; TC-267's planning and launch
   sentences; N1 to N5, N17, N18 and N32; the TOK re-tags.
4. **Markers, lease, blackout, pre-launch rules, bookkeeping and
   contention:** LLR-270's STORE MARKERS to UNDER CONTENTION parts; the rest
   of TC-267; TC-329; N8, N11 to N16, N19 to N27, N37 and N40; the SK, CA
   and ACC re-tags.
5. **Keep-warm:** LLR-270's KEEP-WARM part; TC-268 in full; N28 to N31 and
   N39; the TC-268 re-tags.
6. **Review:** LLR-270's REVIEW part; TC-351 in full; N33 to N36 and N38;
   the TC-351 re-tags.
7. **The close-out:** the Deliverable, the move to complete, `specref`
   cleared, `check_docs`, and the log fragment.

Each commit is preceded by the view regeneration, and each passes the hook.
At each, LLR-270's text is the §8.1 text up to that part and the live text
after it, so every part a commit states has its tests in the same commit.

---

## 10. Decisions for the coordinator

- **D1. LLR-270 stays one row, amended in place** (§1). A split's `Drafted`
  rows could not be verified by the eight accepted cases (parent-first). The
  accepted cases would keep the moved clauses, as TC-339 did. The fourteenth
  sitting blessed LLR-300 in labelled parts. The text opens with the one
  obligation; the risk is a sitting returning it on "one obligation".
- **D2. The seven narrowings** (C10, C19, C33, C37, C59, C64, C70) are
  MEANING changes for the sitting, each stating less than the live row, to
  match the code. C37's "both being known" is now driven (N37).
- **D3. The gains:**
  - WI-1088's: the no-scope condition, I1, I3, I4, the act brief's
    template, and the range check beside the type check;
  - four new clauses that test cases state and the code enforces: C82 (the
    layer ships off), C83 (a mint's generation), C84 (a leased skip names
    its holder) and C85 (each skip said once);
  - the qualifiers: the unretained reason naming what holds the lease; a
    refused preparation leaving the record as it was; the ping resuming the
    record's session; one identity for every retained class, with a class
    without a template adding nothing; the empty scope naming the
    adjudicator record; the final reviewer's word;
  - the five half-closures closed (§1).
- **D4. WI-1088's I5 is dropped:** the coordinator's lease is not stated
  among the directory lock's users. The `Contract IF-273:` body does not
  carry it, and LLR-300 and TC-317 own the lease's locking.
- **D5. Five test cases are amended in text, not re-tagged alone**
  (TC-266, TC-267, TC-268, TC-329, TC-351, in full in §3.2), reversing
  WI-1088's D14 for these cases. The reason: the fourteenth sitting judged
  coverage from case texts, 11 of LLR-270's clauses (and I1) are in no
  case's text, and TC-268 and TC-329 contradict the row. The alternative is re-tags
  alone: five fewer acts, at the risk of LLR-270 being returned as LLR-564
  was.
- **D6. Re-tags** (§3.4): every test asserting a clause an amended case
  states carries that case's tag, about 45 tests in all. The SK module tag
  stays.
- **D7. IF-247 and IF-248 are not linked here** (§4). IF-248's contract
  body is stale on the keep-warm lease, and its fix is F-5's. IF-247 would
  add a record-format obligation. Both are already reached through LLR-290.
  A follow-up links them after F-5. The alternative: IF-247 now, IF-248
  after F-5.
- **D8. Vocabulary** (§5): WI-1088's D15 kept. `.git`, the reset-reason
  values, fresh and persisted, and the two audit columns are kept as
  vocabulary. The five amended cases' inherited code names are scrubbed.
- **D9. No naming case is stripped.** Neither TC-267 nor TC-317 repeats once
  LLR-270 constrains IF-272 and IF-273 (§6).
- **D10. The tests** (§7):
  - N1 to N36 as WI-1088 planned them. N13's, N15's and N17's tags move to
    TC-267, whose text states their clauses; TC-341, TC-322 and TC-364 do
    not.
  - Four new tests or assertions: N37 (unknown version), N38 (claim and
    phase keys), N39 (a ping in flight at the run's end) and N40 (the
    lease-only record's cells).
  - Each is shown red first against a one-line breakage.
  - About 47 smoke items, to about 4131 of 4235, so no re-stamp is
    expected. `SLOW_MODULES` is unchanged.
- **D11. LLR-270's traced test-refs cell is corrected** to its eight
  verifying cases. No act is owed.
- **D12. No companion cells** (Dimensions, OutOfDomain) on LLR-270. Its
  advisory stays warn-only, as for LLR-300, LLR-564 and LLR-565.
- **D13. Six rows go to one sitting** (§8.2). No new row, no id minted, no
  RESYNC entry.

**Found, not fixed** (for the coordinator to file or close):

1. TC-322 names test functions in its text. Its "configuration" in the
   request is asserted by no test it names: the keep-request test's
   planning stub drops it. The case is not touched here.
2. The module tag on `tests/test_session_keep.py` names all 123 of its tests
   for TC-266, TC-268 and TC-303, so those cases name tests driving clauses
   they do not state. Narrowing it is a re-tag of the module and of TC-303's
   naming.
3. IF-247 and IF-248 stay on LLR-290's partial statement (WI-1088's item 5,
   carried). The `Contract IF-248:` body says the keep-warm lease retires a
   session with no last use; it retires only due sessions, which have one.
   For F-5's migration, then a follow-up linking LLR-270 to both.
4. TC-341 drives its "keep-warm tick inside" the window through the
   keep-warm lease, not the dispatcher's tick (its method's procedure line).
   Its expected clause is still asserted.
