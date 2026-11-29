+++
id = "WI-1088"
title = "IF-075, IF-271, IF-274 and IF-275 each gain a constraining design row; IF-272 and IF-273 move to WI-1090"
workstream = "requirements"
specref = ""
sr_refs = ["SR-157"]
needs = ["WI-1024"]
buildtier = "medium"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1088`, cut from `refactor_again`
at `5c89676de`, with the commit hooks on, under the plan
`docs/plans/WI-1088/plan.md` (revision 3). Revision 1 was the plan alone.
The coordinator answered it on 2026-11-29: D1's alternative was taken, so
cluster 1 (LLR-270 for IF-272 and IF-273) moved to WI-1090, and D5 to D14
were confirmed. Revision 2 records that answer. The build then met a
blocker in cluster 2, and the coordinator's ruling on it is revision 3. No
status moved and no snapshot was taken. The build changed no shipped file.
Review round 1's fix retagged two shipped scripts, so `RESYNC_PACK.md`
gains one entry anchored `[since 5c89676de]`. There is no decisions
record: LLR-300, LLR-564 and LLR-565 state every choice.

- `54a0bc559`: the plan (revision 1).
- `334f22e92`: the plan (revision 2), the coordinator's rulings, with the
  spec narrowed to the four interfaces.
- `6b2488058`: cluster 2, with the plan's revision 3.
- `68ebf4226`: cluster 3.
- `8d66458f9`: the close-out.
- `e6f866e0a`: review round 1's fix.
- The commit after it: review round 1's record.

**1. Each of the four interfaces is named by a constraining design row
(Done-when 1).**

- **IF-271, IF-274 and IF-275: LLR-300, re-cut** (plan D5 to D7).
  - The blackout pause, which is SR-237's, moves into a new `Drafted`
    **LLR-564**: the hooks act at every context-guard dial, the closed denial
    list and the shell reading, the model-CLI names from every route row
    (enabled or not), the window check, and the close-down with its cadence.
  - LLR-300 keeps its id, title, parents and the admission fact. Of its 20
    sentences, 17 stay word for word, and the other three keep every clause:
    - the claim refusal's sentence, expanded;
    - the hooks' denial sentence, which moves to LLR-564 with its subject
      restated;
    - the latch-text sentence, which gains a pointer to LLR-564.
  - LLR-300 gains IF-271's claim refusal answer: the refusal or nothing; with
    the guard off, admission without reading or writing the lease; and with
    it on, each refusal naming its recovery (the take; the holder and the
    operator's release; and, for a latched drain, the close-out and the
    relaunch request).
  - It gains IF-274's one-event read and **its parse-failure answer: input
    that does not parse is reported on standard error and answered with
    nothing**.
  - It gains IF-275's answer: one line on standard output, carrying the
    event's name and the injected text, printed only when the guard has
    something to add.
  - LLR-300's `constrains` names IF-271, IF-274 and IF-275, and LLR-564's
    names IF-274 and IF-275.
- **IF-075: a new `Drafted` LLR-565 under SR-146 and SR-203** (plan D8 to
  D10).
  - It states the acceptance model as the one computation the judging briefs
    compose from:
    - the entry per requirement and its chain;
    - the first-acceptance and re-acceptance kinds;
    - the changed, added, removed and drafted rows against a record;
    - the no-record arm, and the requirement the record lacks;
    - the copy stamps;
    - the assumption model beside it;
    - the empty answer.
  - It claims neither the operator's page nor the operator's brief, and
    LLR-271 is not linked.
- **LLR-564's test case, by the coordinator's ruling (revision 3).**
  - TC-317 and TC-339 are `Accepted`, so the parent-first rule refused the
    plan's links from them to the `Drafted` LLR-564.
  - A new `Drafted` **TC-665** verifies SR-237 and LLR-564. It carries the
    plan's TC-339 text, plus the close-down's wrap-up adjudication and a
    disabled route.
  - **TC-317 gains SR-237**, so its accepted hook-denial clause keeps a row
    that states it. Its text is unchanged.
  - TC-339 is untouched.
- **"Every row's, enabled or not": the clause is enforced, so it is tested,
  not narrowed.** The code builds the model-CLI names from every row of the
  routing registry and never reads the enable-list. A new test drives the
  clause: a route left off the enable-list still names its executable, and
  its command is denied inside the window.
- **IF-274's parse-failure answer** is driven by
  `tests/test_coordinator_guard_e2e.py::test_the_hook_cli_reads_stdin_and_prints_its_output`
  (TC-317): `{not json` gives exit 0, empty standard output and "hook error"
  on standard error.

**2. The coverage line (Done-when 2).** Measured on the cluster 3 tree:

    interface coverage: 239 interface(s): 237 through a constraining design row, 0 through a constraining requirement, 2 through a naming test case, 0 by observation alone, 0 unreached

<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="68ebf4226" -->

- The two interfaces reached through a naming case are IF-272 and IF-273,
  WI-1090's.
- The strict repeat check reports nothing. Each naming case also verifies a
  requirement that constrains nothing, so none repeats every row it
  verifies, and no name is stripped (D11).

**3. The rows (Done-when 3).** The registries hold the texts of record.
The plan's §2.3, §2.4 and §3.3 hold them as planned, and the differences
are revision 3's and those listed under "Deviations from the plan" below.
Every row text was checked against the three row rules:

- no code name, inherited ones included;
- every clause driven by a test its test case names;
- no child exceeding or contradicting its parent.

The rows and the acts each owes, for automated adjudication:

| Row | Change | Act owed |
|---|---|---|
| LLR-300 (`Accepted`) | `detail` (MEANING: the blackout pause moved to LLR-564; the claim refusal's answer, guard-off and latched arms and recovery naming, the hook's read and parse-failure answer, and the one-line answer gained); routed `constrains` gains IF-271, IF-274, IF-275 | re-acceptance, and the link |
| TC-317 (`Accepted`) | routed `verifies` gains SR-237; no other cell | the link |
| LLR-564 | new, `Drafted` | first acceptance |
| TC-665 | new, `Drafted` | first acceptance |
| LLR-565 | new, `Drafted` | first acceptance |
| TC-664 | new, `Drafted` | first acceptance |

No existing test case's `evidence` cell moved. Only the new TC-664 and
TC-665 have one, generated from the tags.

**4. The tests (D12, red first).** No shipped code changed, so each new test
or assertion pins a behaviour the code already has. Each was shown green,
then red against a one-line breakage of the code it pins: a byte-exact
replace, the node run, then a byte-for-byte restore with `git status` clean
(`D:/rt1088/breakage.py`).

| Test | Breakage | Failing line |
|---|---|---|
| N37 `test_blackout_window.py::test_the_close_down_count_is_kept_per_session_and_per_window` (TC-665) | the count's key losing its session | `assert [True, False, False] == [True, False, True]` |
| N37 | the count kept across windows | `AssertionError: assert None is not None` |
| N38, an assertion in `test_coordinator_guard.py::test_the_crossing_replys_claim_refuses_with_no_hook_run` (TC-317) | the latched refusal's "request the relaunch" removed | `assert ('close out' in "...No new claims: close out, hand off (the session-protocol skill's coordinator close-out)\n" and 'request the relaunch' in ...` |
| N38 | its "close out" removed | `assert ('close out' in "...No new claims; hand off and request the relaunch (the session-protocol skill's coordinator close-out)\n")` |
| N43, an assertion in `test_blackout_window.py::test_session_start_and_the_monitored_events_tell_the_close_down` (TC-665) | the close-down's wrap-up adjudication dropped | `AssertionError: assert 'wrap-up adjudication of an active claim' in 'BLACKOUT WINDOW: ...` |
| N44, an assertion in `test_coordinator_guard_e2e.py::test_the_hook_cli_reads_stdin_and_prints_its_output` (TC-317) | the answer printed indented | `assert 6 == 1` |
| N45 `test_blackout_window.py::test_a_disabled_routes_cli_is_still_denied_inside_the_window` (TC-665) | the CLI names read from enabled rows only | `AssertionError: assert {'claude'} == {'claude', 'codex'}` |
| N39 `test_acceptance_model.py::test_an_entry_with_no_row_owing_a_first_acceptance_is_a_re_acceptance` (TC-664) | every entry marked a first acceptance | `{'SR-001': 'accept'} != {'SR-001': 'reaccept'}` |
| N40 `::test_a_drafted_row_unchanged_since_its_record_is_listed_as_drafted` | the drafted arm dropped from the listing gate | `AssertionError: assert [] == [('TC-002', 'drafted', [])]` |
| N41 `::test_a_requirement_the_record_lacks_awaits_its_first_acceptance_with_every_row` | the requirement the record lacks compared as present | `assert 'awaiting its first acceptance' in ''` |
| N42 `::test_the_assumption_model_gives_each_owing_row_its_chain_and_nothing_when_none_owes` | an empty assumption model answered as None | `AssertionError: assert None == []` |
| N42 | the moved cells dropped from the assumption model | `AssertionError: []` |
| N46, an assertion in `test_adjudicate_brief.py::test_the_first_acceptance_brief_REFUSES_once_the_rows_are_ruled` (TC-664) | the refusal no longer naming its scope | `assert '(LLR-001)' in 'none of the 1 row(s) this adjudication was minted over (...) is still awaiting a first acceptance ...'` |

Tags:

- **TC-665** is on 17 blackout tests: the two claim tests, the hook-denial,
  shell-reading, model-CLI-name, close-down and window-check tests, the
  guard-on test, N37 and N45.
- **TC-664** is on the new module's four tests and 17 existing drivers. That
  is the 16 named in the plan's §3.3, plus
  `test_adjudicate_brief.py::test_an_amendment_scope_that_no_longer_differs_REFUSES_by_naming_it`,
  which drives the amendment brief's scope refusal.

**5. The checks (Done-when 4) and the tests run** (builder rule 5).

- **Cluster 2**, on `6b2488058`'s tree, run together with `-n 6`:
  - the TC-317 and TC-339 modules: `tests/test_coordinator_guard.py`,
    `tests/test_coordinator_guard_e2e.py`, `tests/test_blackout_window.py`
    and `tests/test_session_keep.py` (one of its tests carries TC-317; it is
    run, not changed);
  - the ratchets, layers and dogfood sync: `tests/test_import_layers.py`,
    `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`
    and `tests/test_dogfood_sync.py`;
  - the evidence checks: `tests/test_evidence_join.py` and
    `tests/test_llr_trace_cells.py`.

  Result: `503 passed, 1 skipped, 16 warnings in 109.18s (0:01:49)`.

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1088/bt-c2-mods <the ten cluster 2 modules above>" rev="6b2488058's tree" -->
- **Cluster 3**, on `68ebf4226`'s tree, run together with `-n 6`:
  - the TC-664 modules: `tests/test_acceptance_model.py`,
    `tests/test_requirement_tree.py`, `tests/test_routed_link_owed.py`,
    `tests/test_trace_briefs.py`, `tests/test_snapshot_readers.py`,
    `tests/test_adjudicate_brief.py`, `tests/test_amendment_brief_links.py`
    and `tests/test_open_items_assumptions.py`;
  - the same ratchet, layer, dogfood and evidence modules.

  Result: `458 passed, 1 skipped, 16 warnings in 1767.28s (0:29:27)`, on a
  box shared with sibling builds.

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1088/bt-c3-mods <the fourteen cluster 3 modules above>" rev="68ebf4226's tree" -->
- No shipped module changed, so no importer runs are owed beyond these.

- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=141 LLR=378 TC=455 orphans=0
  integrity=0 ... interfaces=239 interface-findings=0 ...`, and no repeated
  name.
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean (1086 work item(s), 959 done
  (88%), 37 cancelled, graph acyclic).`
- `run_menu.py smoke` on the close-out tree: exit 0, the smoke tier `4073 passed, 3 skipped, 16 warnings in 140.16s
  (0:02:20)` (4,076 collected). CPU 713.4 s is over `cpu-seconds = 540` and
  wall 140.9 s is under 600, both reported only, on a box shared with
  sibling builds.

  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="the close-out tree, 2026-11-29" -->

**Smoke tier membership.** The tier collects 4,076 tests against `max-tests = 4235`: the base's
4,070 plus six (N37, N45 and the new module's four). No re-stamp.

<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="68ebf4226's tree (4076)" -->

**Deviations from the plan.**

- Revision 3: TC-665 in place of the TC-317 and TC-339 links to LLR-564;
  TC-317 gains SR-237; TC-339 is untouched.
- Four assertions and one test beyond the plan's N37 to N42 drive clauses
  rule 2 required:
  - N43, the close-down's wrap-up adjudication;
  - N44, the one-line answer;
  - N45, a disabled route's CLI;
  - N46, the first-acceptance refusal naming its scope.
  The coordinator accepted N43 and N44 and asked for N45.
- TC-665 also tags the two blackout claim tests, since it carries TC-339's
  "Claims refuse on both routes".
- **LLR-565: two phrasings narrowed to the code.** The chain's test cases
  are "the test cases verifying any of them", since a case verifying the
  requirement itself is in the chain. A removed row is "a row of the recorded
  chain the live chain no longer holds", since the code compares chains.
- TC-664's `level` is Integration, since its drivers run the traceability
  script and real git repositories. Its text names the moved assumption and
  the brief's assumption section.
- 17 existing drivers carry TC-664, not fourteen (see section 4).
- N42's breakage is "an empty model answered as None", not the plan's "the
  empty early return removed". Removing that return still yields an empty
  list, so it could not be red.

**Advisories that moved (warn-only):**

- The spent-id count rises from 285 to 338, because the marks jump into the
  brief's ranges (LLR 535 to 563 and TC 640 to 663 are the siblings').
- SR-146 has 9 direct design rows, against a fan-out bound of 7 (it had 8).
- LLR-564 and LLR-565 join the absolute-term and constrains-cell advisory
  lists.

**Found, not fixed** (the coordinator files them after the merge):

1. The first-acceptance brief marks a chain row as the question by `Drafted`
   alone, so a row with no Status, which the model counts as owing, is never
   marked.
2. The re-acceptance brief tells the reader that "an act copying the needs
   registry is refused" until a drifted need is ruled. The act in fact leaves
   it owed on the TOML needs registry.
3. A failed record write leaves its temporary file: the store's whole-record
   writer has no cleanup.
4. Stale code text in the retained-session keep and the session service:
   - IF-248's contract says the keep-warm lease retires a session with no
     last use, but it retires only due sessions, which have one;
   - the keep-warmer's docstring says the ping's log is committed, but it is
     spooled from the primary checkout;
   - "the run's end" is an exit handler, so a raise there does not change the
     exit status.
5. IF-247 and IF-248 stay on LLR-290's partial statement. LLR-270 states
   both, but is not linked to them. This item also goes on WI-1090's list.
6. LLR-271's eight undriven or partly driven clauses (plan §3.2).
7. Optional: TC-317 and TC-339 may gain LLR-564 once it is accepted. TC-665
   already verifies it, and both reach the blackout through SR-237, so the
   link would be tidiness, not coverage (revision 3).

**Review round 1** (over 5c89676de..8d66458f9): OpenAI Sol (gpt-6.1-sol,
low, via codex exec) VERDICT: CHANGES-REQUESTED findings=1 (the MINOR
below, fixed in e6f866e0a); Gemini Hydrogen (prose) VERDICT: APPROVE
findings=0.

- **The finding.** The blackout rules moved out of LLR-300, but the code
  realizing them still tagged LLR-300 as its implementing row.
- **The fix (`e6f866e0a`), tags only, no behaviour:**
  - In the coordinator guard, the launch reading, its assignment reading,
    the model-CLI names, the command-name and command-word readers and the
    window check now name SR-237 and LLR-564 in place of SR-229 and
    LLR-300. So do the shell-line reader's word, refusal and segments.
  - The hook entry point and the blackout handler keep LLR-300 and gain
    SR-237 and LLR-564.
  - The blackout claim refusal and every other guard symbol keep LLR-300.
- **What moved.** The implements index now gives LLR-564 the coordinator
  guard and the shell-line reader, where it had none. LLR-300 and SR-229
  drop the shell-line reader, and SR-237 gains both files. Nothing else
  moved:
  - no registry cell or evidence cell;
  - not `components.derived.toml`, whose placement stays at 179 placed and
    199 unplaced;
  - not the coverage line or the advisory list.
  No accepted row's routed cells change, and no act is added.
- **The RESYNC entry.** Both files ship, so `RESYNC_PACK.md` gains
  "The blackout code's implementing tags name the blackout pause's own
  design row [since 5c89676de]": overwrite the two files, nothing else to
  do. The resync check reports `OK, 2 shipped path(s) changed; entry
  anchored at 5c89676de2e43df367dafc8737e86ae199472260`.
- **The tests.** The modules ran together with `-n 6`:
  - the importers of the two files: `tests/test_coordinator_guard.py`,
    `tests/test_coordinator_guard_e2e.py`, `tests/test_blackout_window.py`,
    `tests/test_session_keep.py`, `tests/test_hooks_on_census.py`,
    `tests/test_hooks_on_routes.py`, `tests/test_overnight_legs_git.py`,
    `tests/test_run_devsetup.py` and `tests/test_commit_hooks.py`;
  - the implements-index and placement readers:
    `tests/test_evidence_join.py`, `tests/test_llr_trace_cells.py`,
    `tests/test_gen_arch_map.py`, `tests/test_gen_components.py`,
    `tests/test_components_registry.py` and
    `tests/test_if_owner_component.py`;
  - the layers, dogfood sync and ratchets;
  - the RESYNC pack's readers.

  Result: `902 passed, 18 skipped, 16 warnings in 257.86s (0:04:17)`.
  `trace.py --strict` exits 0, unchanged. `run_menu.py smoke`: exit 0, the
  smoke tier `4073 passed, 3 skipped, 16 warnings in 150.63s (0:02:30)` (CPU
  727.1 s over 540, reported only).

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1088/bt-r1 <the 24 modules above>; python project-trajectory/scripts/run_menu.py smoke" rev="e6f866e0a's tree" -->

**Byte deltas on budgeted files:** none (no budgeted file touched).

**Review round 2** (narrow, over `8d66458f9..3c742f616`, the fix and its
record): OpenAI Sol `VERDICT: APPROVE findings=0`; Gemini Hydrogen (prose)
`VERDICT: APPROVE findings=0`.

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1024's Deliverable (the specref: "The six interfaces reached through a
naming test case alone", and its "Found, not fixed").

F-4 made every interface reach an executable test case under `--strict`,
through a design row or system requirement whose constrains cell names it,
or through a test case naming it. Six interfaces pass only through a naming
case, by the coordinator's rulings in slices 3 and 4 (option (b): each
waits for a row to state it). The spec's fourth Done-when asked each to
have a constraining row, so WI-1024 recorded them as a deviation:

| Interface | Channel | Reached through | Candidate row |
|---|---|---|---|
| IF-075 | call | TC-161 | none states it as worded: LLR-484 would exceed SR-178 (slice 4 §6 item 2); a new row under SR-146 or SR-140, beside LLR-271 for its assumption call |
| IF-271 | call | TC-317, TC-339 | LLR-300 (slice 3 §6 item 3) |
| IF-274 | cli | TC-316, TC-317, TC-339 | LLR-300, with IF-274's unstated parse-failure answer: input that does not parse is reported on standard error and answered with nothing |
| IF-275 | stdout | TC-316, TC-317, TC-339 | LLR-300 |
| IF-272 | call | TC-317 | LLR-270 (slice 3 §6 item 4) |
| IF-273 | call | TC-267, TC-317 | LLR-270 |

**Narrowed on 2026-11-29, by the coordinator's ruling on the plan's D1.**
Cluster 1 (IF-272, IF-273 and LLR-270) moved to WI-1090, because its
measured size (an 81-clause rewrite of LLR-270 and 36 new tests or
assertions) is an item of its own. The coordinator files WI-1090 on trunk
with this item as its need and the plan's section 1 as its starting
material. IF-272 and IF-273 stay reached through their naming cases until
then. This item keeps clusters 2 and 3: IF-271, IF-274 and IF-275 on
LLR-300 and its re-cut, and IF-075's row
(the plan, revision 2: `docs/plans/WI-1088/plan.md`).

A naming case is real reach, so nothing fails today; what is missing is the
design row a sitting reads beside the interface's contract.

**Choices left to the plan, with the coordinator's leaning.** For each
interface, the row that states its behaviour: an amendment to LLR-300 or
LLR-270 (each a re-cut of an accepted row, owed to a sitting) where that
row already carries the decision, or a new `Drafted` row where none does
(IF-075's re-accept model, whose parent SR the plan argues). LLR-300 is
one row of several obligations (WI-1071's D8, noted in the hand-off):
adding three interfaces to it may be the moment to re-cut it, and the plan
says whether.

**One row, three clusters, in this order** (critique, 2026-11-28): (1)
LLR-270 for IF-272 and IF-273; (2) LLR-300 for IF-271, IF-274 and IF-275,
with the plan's re-cut decision and IF-274's parse-failure answer; (3)
IF-075's row, new or amended, with its parent requirement argued in the
plan. They stay one row because together they close one recorded
deviation (WI-1024's fourth Done-when) and go to one sitting; each lands
as its own commit on the one branch.

Critiqued 2026-11-28 (GPT-6 Luna, standing in for Sol, and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1088.md`): `planmode` is
`single`.

## Done-when

- [x] Each of IF-075, IF-271, IF-274 and IF-275 is named by the
      constrains cell of a design row whose text states the behaviour its
      contract carries, each clause driven by a test the row's test case
      names; IF-274's parse-failure answer is stated and tested.
- [x] The coverage line reads 239 interfaces, 237 through a constraining
      design row and 2 through a naming test case (IF-272 and IF-273, until
      WI-1090); a naming case left on any of the four that now repeats every
      row it verifies is dropped (the repeat check is strict).
- [x] Each amended accepted row keeps every clause the code still enforces;
      each new row is `Drafted`; the rows obey the three row rules; every
      act owed is listed for automated adjudication.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean.
