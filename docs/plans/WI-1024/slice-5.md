# WI-1024 slice 5: the record

The last of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the strictness. Built on `maint/wi-1024` at `38c34ddcb` (slice 4 merged
as `4fa830b8a`; sittings D1 and D2 have judged it, WI-1079 and WI-1080, and
their acts are taken), from the confirmed plan (sections 4, 6, 7, 8, 10, 11,
12 and 16) and the coordinator's eight answers in the slice brief. It closes
the work item: the spec's Deliverable is written and the spec moves to
`docs/archive/work/complete/` in this slice's close-out commit.

Both interface checks slice 1 built warn-first now fail `trace.py --strict`,
red first; OI-43's direct interface-to-test-case check and its allowlist are
deleted; LLR-042 and TC-080 take their re-cut text; LLR-421, LLR-422, TC-531
and TC-532 take their strict wording; and TC-253 and TC-301 lose the five
names the repeat check reported.

## 1. What changed, against the Done-when

| Done-when | Slice 5 |
|---|---|
| 1. The cells | Unchanged (slice 1). The missing-companion line stays a warning (answer 5). |
| 2. The derived check | Strict: each interface whose reach holds no case the harness runs is one finding naming it, and one reached by observation cases alone is one finding saying so (`coherence.coverage_findings`, which replaces `coverage_advisories`). They join the interface class `trace.py --strict` fails on; the `[checks] interfaces_check` opt-out still silences them and the count line (D5). |
| 3. The repeat check | Strict: each repeated name is one finding in the same class (`repeat: ...`), not in the commit hook's integrity check. |
| 4. Every interface reached | Unchanged: 233 through a constraining design row, 6 through a naming case alone (answer 1), none unreached. The five strips leave every interface reached (section 3). |
| 5. Strict, OI-43 retired | Done: section 1.1. |
| 6. The readers | Unchanged (slice 1). |
| 7. RESYNC | The slice-5 entry, "Every interface reaches an executable test case through a constraining row or a naming case, under `--strict`; the direct interface-test check and its allowlist retire [since 38c34ddcb]", after slice 1's. |
| 8. Checks and tests | Section 2. |

### 1.1 OI-43's retirement (plan section 6)

- **The direct check.** `arch_interfaces.if_tc_coverage_findings`,
  `if_tc_allow_hygiene_findings`, `if_tc_allow_parse_findings`,
  `read_if_tc_allow`, `parse_if_tc_allow`, `_parse_if_tc_allow_full`,
  `if_tc_allow_growth`, `IF_TC_ALLOW` and `IF_TC_SEED_RE` are deleted, with
  `trajectory_arch`'s imports and `__all__` entries and `check_trajectory`'s
  nine re-exports. `check_trajectory.main` loses the hygiene call from its
  warn loop and the coverage and parse calls from its strict loop (the loop
  stays, for the definition gate and the test-file tag rule; its list is
  renamed `body_tag_errors`). The imports left unused (`re`,
  `spine_carrier`, `IF_ID_RE`, `TC_CSV`, `load_ifs`) leave
  `arch_interfaces`, whose kernel import takes the fallback the deleted
  `spine_carrier` import used to give it.
- **The total line (D15).** `interface_findings`' "IF seam(s) are cited by no
  TC" count is deleted; the coverage line is the one count.
- **Baselines.** `docs/complexity-baseline` loses
  `if_tc_allow_hygiene_findings` (27) and `interface_findings` (16, now under
  the threshold with the count gone; `check_complexity.py --mode enforce`:
  `OK - 165 row(s) over 15, unchanged from baseline.`). The size ratchet
  re-stamps `check_trajectory.py` down, 1664 -> 1649, with its reason; the
  arch modules are under the size threshold and carry no entry, and
  `trace.py` (comments only) is unchanged at 3869.
- **The allowlist.** `docs/if-tc-coverage-allow` (128 entries, seed 98) is
  deleted. The comments naming it as a precedent say "the retired seam-TC
  allowlist" (`arch_seams` twice, `arch_components`,
  `docs/kernel-modules-allow`, `tests/test_bootstrap.py`,
  `tests/test_external_frame.py`), and the docstrings that described the
  direct check are reworded: `arch_interfaces`' module docstring and
  `contract_body_findings`', `check_trajectory`'s module docstring paragraph
  and the IF-009 contract body it states (the regenerated
  `docs/interface-reference.md` follows), and `coherence.tc_citation_findings`.
- **The tests.** The promotion, hygiene and parse tests and
  `SEEDED_IF_TC_ALLOW` are deleted from `tests/test_trajectory_arch.py` (none
  tagged to a test case): `test_seam_tc_promotion_errors_under_strict_when_not_allowlisted`,
  `test_seam_tc_promotion_allowlisted_seam_stays_warn_under_strict`,
  `test_if_tc_allow_hygiene_reports_stale_and_unknown_entries`,
  `test_this_repos_seam_tc_allowlist_is_exactly_its_seeded_set`,
  `test_a_bare_addition_past_the_seed_suppresses_nothing`,
  `test_if_tc_allow_entry_that_does_not_parse_as_an_id_is_reported`,
  `test_if_tc_allow_parse_honesty_shares_the_interfaces_check_opt_out`,
  `test_if_tc_allow_malformed_line_is_reported_end_to_end` and
  `test_seam_tc_promotion_shares_the_one_module_vacuity`.
  `test_seam_tc_citation_warn` flips and is renamed
  `test_an_interface_no_test_case_names_draws_no_connectivity_finding`
  (TC-080). `tests/test_trace_interfaces.py`'s seam-citation test keeps its
  first half (trace joins the token) and its second half now reads the
  derived rule instead of the retired count (renamed
  `test_a_seam_citation_joins_and_reaches_its_interface`; the module is
  TC-244's at file level, whose text does not mention the count).
- **OI-43's record (D13).** Its `decision` cell gains a dated clause after
  the original text, which is left as written: "RETIRED 2026-11-28 (WI-1024,
  the review-churn plan's variant F, its fourth row): the direct
  interface-to-test-case check this ruling promoted, and its migration
  allowlist `docs/if-tc-coverage-allow`, are retired, once every interface
  reached a test case the harness runs through a requirement constraining it
  or a test case naming it. That derived coverage now fails `trace.py
  --strict` (process.md §8). The text above is left as written."

### 1.2 The documents (plan section 12)

- `PROCESS.md` §8: "Every interface is backed by a contract/fixture test
  cited from a TC's `Verifies`." becomes the derived rule: every interface
  reaches a test case the harness runs through a requirement whose
  `constrains` names it (§4) or a TC whose `Verifies` names it; a TC names an
  interface only where some row it verifies does not already constrain it;
  `trace.py --strict` fails both breaches. 102,865 -> 103,059 bytes (+194).
- `PROCESS_OPTIONS.md`: the seam-TC promotion paragraph becomes "Interface
  coverage is derived (WI-1024)", stating the rule once with process.md §8 as
  its home, the opt-out's reach, and the retirement. 202,580 -> 202,221 bytes
  (-359).
- The byte-budget skill re-stamps both watched rows and its own capped row
  (4,644 -> 4,668, cap 5,000), byte-equal in its three copies
  (`project-trajectory/skills`, `.claude/skills`, `.agents/skills`).
- `EXAMPLE.md`: the worked seam test case "cites the seam itself, one of the
  two routes by which an interface reaches a test case (process.md §8)", no
  longer "what the seam-TC coverage check counts".
- `docs/enforcement-audit.md`: the definition gate's row no longer cites "the
  seam-TC promotion's idiom", and the derived rule gains its own row (Harness,
  ERROR `--strict`, with its honest residue: whether a link's row states the
  behaviour is the sitting's).
- `docs/registry-machinery-reference.md`: the interface-reach paragraph says
  both findings fail `trace.py --strict`, never `--strict-integrity`.
- The interface registry header, live and template: "`trace.py` reports one
  that does not" becomes "`trace.py --strict` fails one that does not".
- Review round 1 (section 7) carried the rest of plan section 12: the spine
  questions' §0 asks of each `constrains` link whether the named interface
  carries what the row constrains and states the naming rule and the reach
  once, pointing at `docs/process.md` §8, and §3's placement sentence names
  the `constrains` cell; the spine-authoring skill says where an interface's
  behaviour is stated and points at the §0 question; the registry-hygiene
  skill reads the two findings and their fixes; each skill byte-equal in its
  three copies. The root README's interfaces row says a requirement stating
  an interface's behaviour names it in its own `constrains` cell, and its
  last sentence states the derived rule in place of "Every interface is
  backed by a contract test a TC's `verifies` cites". No watched file
  changed, so no byte-budget stamp moved; the prompt catalogue is
  regenerated.

## 2. The tests added and run

**Red first** (answer 4), the changed and new tests run against the
warn-first build (this slice's tests in place, no code change yet), `--tb=short`:

```
tests/test_constrains.py:442: in test_each_interface_reaches_a_run_case_through_a_constraining_row_or_a_naming_case
E   assert 0 == 1
tests/test_constrains.py:476: in test_an_unreached_interface_alone_fails_the_strict_check
E   assert 0 == 1
tests/test_constrains.py:494: in test_an_interface_reached_by_observation_alone_fails_the_strict_check
E   assert 0 == 1
tests/test_constrains.py:525: in test_the_interface_check_opt_out_silences_coverage
E   assert 0 == 1
tests/test_constrains.py:645: in test_a_name_every_verified_row_already_constrains_is_reported_per_pair
E   assert 0 == 1
tests/test_trajectory_arch.py:548: in test_an_interface_no_test_case_names_draws_no_connectivity_finding
E   AssertionError: check_trajectory: WARN - 1 IF seam(s) are cited by no TC (a seam should carry a contract/fixture test, process.md §8): IF-002
E   assert 'IF-002' not in 'check_traje...8): IF-002\n'
tests/test_trace_interfaces.py:947: in test_a_seam_citation_joins_and_reaches_its_interface
E   assert 0 == 1
7 failed, 19 passed in 22.97s
```

Each `assert 0 == 1` is a strict run the warn-first build passed and the
test expects to fail. The three strict causes are each red on their own: an
unreached interface (`test_an_unreached_interface_alone_fails_the_strict_check`,
line 476, the second run, after the same project without the interface passed
at line 472), an interface reached by observation alone
(`test_an_interface_reached_by_observation_alone_fails_the_strict_check`) and
a repeated name (`test_a_name_every_verified_row_already_constrains_is_reported_per_pair`);
the opt-out test is red on its new first half (without the opt-out the
project fails), and the two retirement tests on the direct check's count.
The same set after the code: `26 passed in 24.55s`.

**Green at once** (characterizations of kept clauses, each shown able to fail
by a breakage run below): `test_interface_check_off_silences` gains the
process configuration's opt-out beside the legacy file it drove, and
`test_single_module_inventory_is_vacuous` gains an absent inventory and the
TC-080 tag, so LLR-042's opt-out and vacuity clauses are driven by a test its
test case names.

**Breakage runs** (`D:/rt1024/s5/breakage.py`, outside the repository: an
exact byte replace in one shipped file, its bytecode cleared, one test by
node id, the file restored in the same process and its bytes compared; `1
failed` each, and each test passes restored):

| Breakage | Test | Failing assertion |
|---|---|---|
| the process configuration's opt-out ignored, the legacy file still read | `test_interface_check_off_silences` | `assert 'connectivity undeclared' not in 'check_traje...ck = false\n'`, `1 failed in 0.96s` |
| an absent inventory read as one to connect | `test_single_module_inventory_is_vacuous` | the same assertion, `1 failed in 0.88s` |
| the interface-check opt-out no longer silencing the coverage findings | `test_the_interface_check_opt_out_silences_coverage` | `assert 1 == 0`, `1 failed in 1.41s` |
| a repeated name failing the integrity check too | `test_a_name_every_verified_row_already_constrains_is_reported_per_pair` | `assert 1 == 0`, `1 failed in 1.49s` |

**The tests run** (builder rule 5):

- **Every test module importing a changed module** (`coherence`, `trace`,
  `arch_interfaces`, `trajectory_arch`, `check_trajectory`, `arch_seams`,
  `arch_components`), **every module that runs the strict check over a
  fixture holding interface rows**, the modules holding the tests of every
  touched test case (TC-080, TC-253, TC-301, TC-531, TC-532, and TC-467 for
  LLR-042), the golden report and the four named ratchet and sync modules:
  107 modules, `-n 6`, `--basetemp` outside the repository, on a box shared
  with another builder: `29 failed, 3550 passed, 2 skipped, 17 warnings in
  6105.89s (1:41:45)`. The 29 were the strictness meeting fixtures, as the
  brief foresaw: 28 in `tests/test_trace_interfaces.py`, whose scenarios
  (the interface row rules: owner shape, schema warnings, carriage,
  bridging, retired cells) each write an interface no test case reaches and
  expect the strict run to exit 0, and `tests/test_trace_golden.py`'s
  off-spine golden, whose one interface is unreached. Fixed in the test
  module, not the rule: its project builder sets the scaffold's `[checks]
  interfaces_check` dial off, which in the traceability check silences the
  coverage findings and nothing else, with the reason in its docstring (the
  coverage rule is `tests/test_constrains.py`'s subject), and the
  seam-citation scaffold turns the dial back on, since its test reads the
  rule. The golden is regenerated deliberately (`UPDATE_TRACE_GOLDEN=1`): the
  report's interface section lists `interface coverage: IF-001 reaches no
  test case ...` and counts one interface finding, and the two warn-first
  lines leave the advisories. Rerun, the two modules: `51 passed in 94.78s
  (0:01:34)`.
- After the interface registry header (live and template) changed during
  the run, the modules that read it or the views, with the touched test
  cases' modules and the ratchets again (`test_dogfood_sync`,
  `test_migrate_carrier`, `test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_derive_stage`, `test_constrains`,
  `test_trajectory_arch`, `test_schedule`, `test_open_item_readiness`,
  `test_if_owner_component`): `398 passed, 1 skipped in 135.76s (0:02:15)`;
  and `tests/test_bootstrap.py`: `74 passed in 97.13s (0:01:37)`.
- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=141 LLR=376
  TC=453 orphans=0 integrity=0 ... interfaces=239 interface-findings=0`.
- `check_trajectory.py --root . --strict`: `check_trajectory: clean (1078 work
  item(s), 952 done (88%), 37 cancelled, graph acyclic).`
- `check_docs.py --root .`: `check_docs: OK - 3748 doc(s), 3859 intra-repo
  link(s), 0 broken.`; `scripts/check_resync.py`: `check_resync: OK, 10
  shipped path(s) changed; entry anchored at 38c34ddcb...`;
  `check_complexity.py --mode enforce`: `OK - 165 row(s) over 15, unchanged
  from baseline.`
- The views were regenerated (`trunk_step.py --regen`) before the build
  commit, which the hook passed.
- `run_menu.py smoke`, once, over the closed tree (the build commit plus
  this record, the Deliverable, the spec's move and the log fragment): exit 0,
  `check_trajectory: clean (1078 work item(s), 953 done (88%), 37 cancelled,
  graph acyclic).`, `check_docs: OK - 3750 doc(s), 3866 intra-repo link(s),
  0 broken.`, `check_resync: OK, 10 shipped path(s) changed; entry anchored at
  38c34ddcb...`, the tier `4052 passed, 3 skipped, 17 warnings in 163.00s
  (0:02:43)` (membership 4055, under `max-tests = 4060`, so no re-stamp), and
  the known CPU-over-budget warning (`CPU 781.8 s vs 540 s cpu-seconds`),
  which the checks do not fail on.

## 3. The tip's lines

At the build commit `a10902a64`, `trace.py --root . --strict` exits 0:

```
placement: 177 design row(s) placed, 199 unplaced (LLR-003, LLR-004, LLR-005, LLR-008, LLR-009, LLR-011, LLR-017, LLR-018, LLR-026, LLR-027, +189 more); unplaced is counted, never refused
interface coverage: 239 interface(s): 233 through a constraining design row, 0 through a constraining requirement, 6 through a naming test case, 0 by observation alone, 0 unreached
```
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="a10902a64" -->

No interface finding and no repeated name (the five slice 4 reported are the
strips below). The one warning line of the relation, unchanged:

```
WARNING (advisory): constrains: 138 design row(s) constrain an interface without both a Dimensions and an OutOfDomain cell (LLR-001, LLR-002, LLR-006, LLR-007, LLR-010, LLR-012, LLR-013, LLR-014, LLR-016, LLR-017, +128 more); per constrained interface's channel, with both/without: bytes 0/6, call 0/110, cli 0/22, env 0/3, exit-code 0/40, file 0/56, git 0/2, stdout 0/12. Reported, never failing --strict
```

The five strips: TC-253 drops IF-176 (still reached through LLR-058, which
constrains it), and TC-301 drops IF-054, IF-073, IF-264 and IF-265 (each
still reached through LLR-288; IF-054 also through LLR-058, IF-073 through
LLR-299, and IF-054 and IF-073 still named by TC-314, IF-073 by TC-430 and
TC-431, each verifying SR-148, which constrains nothing). TC-301 keeps IF-164
(LLR-124 constrains it, and TC-301 does not verify LLR-124). The plan's other
two strip cases no longer repeat: TC-308 and TC-309 each verify LLR-295 and
name IF-115, which LLR-310 constrains and LLR-295 does not, so neither name
repeats its row.

**The companion cells, by channel** (answer 5): 138 design rows constrain an
interface and none carries `dimensions` or `out_of_domain`; no SR carries
`constrains`. The counts are in the Deliverable (per channel: the live
interfaces, the pairs and the distinct design rows, with and without).

## 4. The clause accounting (answer 6)

Each recorded clause and where it went. The plan's section 7 text was checked
against the code at `38c34ddcb` first; where it had dropped a clause the code
still enforces, the clause is kept.

**LLR-042** (`detail`; title unchanged, no rationale). Recorded: "Emits
opt-out warn-first findings, without changing exit status, for each component
holding an inventory module by its header that no interface row names, that
owns no row (no Provides) or that is on no row's far side (no Consumes), for
uncited seams, and for a Contracts citation naming no row. A source note marks
a row's owner and a sink note its far side, suppressing that direction's case;
the opt-out home is docs/process.toml [checks] interfaces_check = false; a
small or absent inventory is vacuous. Nothing here holds a row to a
declaration site: where a contract body sits, and whether one exists, is the
definition gate's rule."

| Recorded clause | Now | Driving test |
|---|---|---|
| warn-first, without changing exit status | "warn-first findings, which leave the trajectory check's exit status unchanged in its strict mode as in its plain one" | `test_interface_warns_never_fail_strict` (strict, exit 0), `test_interface_coverage_warns` (TC-080) |
| a component holding an inventory module that no interface row names | kept | `tests/test_if_owner_component.py::test_connectivity_warns_name_components_not_modules` (TC-467, LLR-042's other test case) |
| owns no row (no Provides) | kept, the parenthesis dropped | `test_uncovered_direction_warns` (TC-080), and TC-467's test |
| on no row's far side (no Consumes) | kept, the parenthesis dropped | the same |
| for uncited seams | retired (plan section 7, D15); replaced by "Whether an interface reaches a test case is not judged here." | `test_an_interface_no_test_case_names_draws_no_connectivity_finding` (TC-080, flipped) |
| a Contracts citation naming no row | "one for each contract declaration naming no interface row" | `test_contracts_docstring_citation_warns` (TC-080) |
| source and sink notes suppress a direction | kept, in contract terms | `test_source_sink_marker_suppresses_direction_warn` (TC-080) |
| opt-out home `docs/process.toml` `[checks] interfaces_check = false` | "the process configuration's interface-check opt-out silences them all" (file and key names scrubbed) | `test_interface_check_off_silences` (TC-080), now driving the process configuration's dial as well as the legacy file |
| a small or absent inventory is vacuous | "an absent inventory or one of a single module is vacuous" | `test_single_module_inventory_is_vacuous`, now tagged TC-080 with its absent half added |
| nothing holds a row to a declaration site | kept (the plan's text had dropped it; the code still holds it) | `test_contracts_docstring_citation_warns`' "is owned by" absence (TC-080) |

**TC-080** (`method`, `expected`). Recorded method: "Run per-component
connectivity, source-sink, seam-citation, Contracts, opt-out, and strict
non-gating coverage cases." Recorded expected: "Every declared coverage gap
warns without failing and each suppression/vacuity case stays silent."
Per-component connectivity, source-sink, Contracts (now "the
contract-declaration case"), opt-out and strict non-gating are kept; the
seam-citation case becomes "run the connectivity check, plain and strict,
over a project where a test case names one of its two interfaces", expecting
"the interface no test case names draws no finding from the connectivity
check, plain or strict"; the vacuity cases (single-module and absent
inventory) are named, since the expected already promised them silent.
"Every declared coverage gap warns without failing" becomes "each component
gap and each contract declaration naming no interface row warns ... and the
strict run exits 0", and "no finding holds a row to where its contract body
sits" states the kept LLR clause. Nothing beyond LLR-042 is stated. Its
`evidence` is regenerated (traced): the renamed test and the newly tagged
vacuity test. Round 1 names the no-interface-row case in its method and
expects that one connectivity-undeclared warning for the whole inventory and
the strict run's finding printed as a warning.

**LLR-042, review round 1** (section 7, ruling 1). The row now opens "Reports
SR-159's connectivity-undeclared class as warnings: one marked connectivity
undeclared for each component holding an inventory module by its header that
no interface row names, or, when no interface row exists, that one warning
alone, for the whole inventory; ..." and its exit sentence reads "The
trajectory check prints each as a warning in its strict mode as in its plain
one, and none changes its exit status." Read in the code: `interface_findings`
returns warn strings, and the trajectory check prints them in its warning
loop, never adding them to its error list, so none fails the strict check;
with no interface row it returns the one warning alone. Every clause of the
table above stays. Driving tests: `test_interface_coverage_warns` now asserts
the whole-inventory warning, `test_interface_warns_never_fail_strict` that the
strict run prints it as a warning and not an error (both TC-080), and
TC-467's test that the per-component warning carries the marker. SR-159's
"undeclared endpoints ... warn plain and fail --strict" is LLR-041's class
(an endpoint naming no live component or declared party is a strict finding
of the traceability check), not LLR-042's.

**LLR-421** (`Drafted`; plan section 8's slice-5 wording). Recorded: "... is
named on one warning line, and those whose reach holds observation cases
alone are named on a line of their own" becomes "is reported on a line of its
own naming it, and each whose reach holds observation cases alone is reported
as reached by observation alone" (each is now its own finding); "The process
settings' interface-check opt-out silences the report, and with no live
interface row it is empty" becomes "... silences the findings and the count
line, and with no live interface row there is neither" (the same two
behaviours, said of what is printed); "The report does not change the strict
check's exit code" becomes "Each reported interface is a finding that fails
the strict check". The reach sentence and the count line are unchanged. The
rationale's "reporting the reach before it fails lets the population land
first" becomes "an interface no such test reaches is a contract nothing runs,
so the strict check fails on it". Tests: TC-531's five existing tests and the
two new ones (section 2). Within SR-157 ("gating the declared failure set").

**LLR-422** (`Drafted`). "The report changes the exit code of neither the
strict check nor the integrity check" becomes "Each reported name is a
finding that fails the strict check, and the integrity check the commit hook
runs does not report it". The rest is unchanged. Test:
`test_a_name_every_verified_row_already_constrains_is_reported_per_pair`
(strict exit 1 with the one finding, the integrity run exit 0 without it, and
exit 0 with the name dropped). Within SR-157.

**TC-531** and **TC-532** follow their rows: the six-interface run now
expects the three findings and exit 1; the opt-out project, the one-interface
project with each strict cause, and TC-532's integrity run and dropped-name
run are stated.

**TC-253** (`method`, `expected`; routed `verifies`). IF-176 dropped from
`verifies`. Method: "a -000 example row" becomes "an example row"; "the
operator's reader answers None" becomes "the spine enforcer's reader answers
that there is none" (a code value scrubbed); the third test tagged to it since
slice 4 (`test_an_open_items_state_is_its_trimmed_status_and_only_open_item_ids_count`)
is stated: "A padded status is read trimmed, so its citer still waits, and a
row whose id is not an open-item id is no state." Expected: "Satisfies IF-176
as LLR-058's readiness gate consumes it:" becomes "LLR-058's readiness gate
reads open-item states through ..." (the interface's id leaves with its
name), with the trimmed reading and the two rows left out added. Every clause
is LLR-058's, which constrains IF-176 and states the reading whole, so the
strip leaves no promise its remaining row does not state.

**TC-301** (`method`; routed `verifies`). IF-054, IF-073, IF-264 and IF-265
dropped. Method: "a historical wi_refs pointer that holds nothing" becomes "an
open item's historical work-item reference cell naming a row (it holds
nothing)", and "a -000 example item" becomes "an example item". Expected
unchanged. Review round 1 (ruling 2) removed three promises LLR-288 does not
state: "(blocked as unknown and reported as a dangling edge)" keeps only
"(blocked as unknown)", and "an open item's historical work-item reference
cell naming a row (it holds nothing)" and "an example item (never a real
item)" leave; the tests still assert them.

## 5. Acts owed to the next sitting

**Amended accepted rows** (text and links only, `Accepted` kept, drifted):

| Row | Accepted cells amended | Routed traced change |
|---|---|---|
| LLR-042 | `detail` | none |
| TC-080 | `method`, `expected` | none (`evidence` regenerated, traced and not routed) |
| TC-253 | `method`, `expected` | `verifies`: IF-176 dropped |
| TC-301 | `method` | `verifies`: IF-054, IF-073, IF-264, IF-265 dropped |

**`Drafted` rows owed a first acceptance:** LLR-421, LLR-422, TC-531 and
TC-532 (held out of sittings A to D2 by D11; their strict wording is now
written).

Eight rows. No id minted: the brief's ranges (LLR-542 to LLR-546, TC-642 to
TC-646) are unused, so there was no mint for `trace.py --bump-ids` to follow.

## 6. For the coordinator

1. **The six interfaces reached through a naming case alone** stay so
   (answer 1). The Deliverable lists them with the row whose next amendment
   should take each, under "Found, not fixed": IF-075 (LLR-484 or LLR-167),
   IF-271, IF-274 and IF-275 (LLR-300), IF-272 and IF-273 (LLR-270).
2. **The findings are one per interface and one per name.** Warn-first, the
   coverage report was one line per kind naming every interface; strict, each
   interface is its own finding, so the console's ten-line cap and the
   `interface-findings=` count read in interfaces. Each carries the old
   prefix (`interface coverage:`, `repeat:`) so the RESYNC entry's steps grep.
   A plain run (no strict flag) prints only the count, as for every finding
   of the class.
3. **The repeat check ignores the opt-out**, as it did warn-first: D5 names
   the coverage check, and a repeated name needs a populated `constrains`
   cell, which an adopter who opted out has not been asked to write.
4. **TC-301's text after the strip** (answer 2). Its remaining rows are
   LLR-288 and IF-164's naming. LLR-288 states the readiness record, its
   holding items and titles, the pending and absent items, mixed edges and the
   release by ruling. The three promises LLR-288 did not state (the
   dangling-edge report, the historical work-item reference, the example
   item) left its text in review round 1. What stays: the frontier, the
   simulation and the worker brief, readers of the shared readiness
   predicate LLR-288 states, and the status snapshot's Blocked list and
   Next-work card, observed at IF-164, which TC-301 names. No row was
   widened (answer 2).
5. **LLR-042 under SR-159** (answered in review round 1, ruling 1): LLR-042
   names SR-159's connectivity-undeclared class and says its findings print
   as warnings under the strict flag; SR-159's strict-failing undeclared
   endpoints are LLR-041's (section 4).
6. **Plan section 12's other documents** (carried in review round 1,
   rulings 3 and 4): the spine questions, the spine-authoring and
   registry-hygiene skills and the root README (section 1.2).
7. **TC-080's `evidence` holds three re-export tests** its text does not
   describe (as before this slice); neither LLR-042 nor TC-080 states the
   re-export, so the text does not add it.
8. **TC-253 now states its third test** (slice 4 §6 item 5 listed TC-253
   among the test cases stating fewer clauses than their row; it is amended
   here for the strip and the scrub, so its text states every test it names).
9. **Inherited code names** (answer 7): TC-080, TC-253 and TC-301 are
   scrubbed; TC-153, TC-160, TC-229 and TC-246 are not touched.
10. **Slice 4 §6 items 10, 11 and 19** are left (answer 8).
11. **The interface row tests run with the coverage dial off.**
    `tests/test_trace_interfaces.py`'s project builder sets `[checks]
    interfaces_check = false` (section 2): its 28 scenarios that the strictness
    failed each write an interface no test case reaches, and their subject is
    the interface row rules. In the traceability check the dial silences the
    coverage findings and nothing else, so every rule those tests assert still
    runs; the seam-citation scaffold turns it back on. The alternative was a
    test case naming each fixture interface in every scenario (the WI-488
    precedent's shape, `_write_tc_citing`), about thirty edits across direct
    registry writes; say if that is preferred.

## 7. Review record

**Round 1** (over `38c34ddcb..71a5ca311`): Gemini Hydrogen (prose) `VERDICT:
APPROVE findings=0`; OpenAI GPT-6 Luna (code, standing in for Sol, whose
usage was exhausted; operator, 2026-11-28) `VERDICT: CHANGES-REQUESTED
findings=4`. The coordinator adopted all four, re-graded the first MINOR and
widened the last two; the fix is one commit, `d40bccd97`.

1. `[MAJOR]` LLR-042 says its connectivity findings never change the strict
   exit status while SR-159 says undeclared endpoints fail `--strict`.
   **Ruling:** adopted, re-graded MINOR (a row-text tension a sitting would
   judge): LLR-042 names the SR-159 class it decomposes in SR-159's own term
   and states what the code does under the strict flag; the row SR-159's
   strict-failing class belongs to is named in the Deliverable. **Fix:**
   section 4, "LLR-042, review round 1"; SR-159's undeclared endpoints are
   LLR-041's. TC-080's text follows.
2. `[MINOR]` TC-301 still promises a dangling-edge report, an inert
   historical work-item reference and an example item never being real,
   which LLR-288 does not state. **Ruling:** adopted; removed unless a row
   TC-301 verifies states them. **Fix:** all three removed (section 4); none
   is stated by LLR-288 or by IF-164's naming.
3. `[MINOR]` The Deliverable does not name the omitted spine-authoring and
   registry-hygiene skill lines. 4. `[MINOR]` It does not name the README as
   a shipped document still contradicting the derived rule. **Ruling:**
   adopted and widened: carry the plan's section 12 documents no slice
   carried. **Fix:** section 1.2's round-1 bullet. The README's two stale
   claims ("the requirement is reached through the owner", "Every interface
   is backed by a contract test a TC's `verifies` cites") are replaced; the
   Deliverable records the documents as done.

The coordinator's rulings on the build report's open items, with the round:
the interface row tests' coverage dial off stands (it silences the coverage
finding only), and TC-080's three undescribed re-export tests stay as they
are, listed under the Deliverable's "Found, not fixed".

**Round 1's checks**, over the fix: `tests/test_trajectory_arch.py`,
`tests/test_open_item_readiness.py` and `tests/test_if_owner_component.py`
(TC-080's, TC-301's and TC-467's tests), the modules reading the spine
questions, the prompt catalogue or the skills (`test_prompts`,
`test_architecture_decomposition_rubric`, `test_generated_freshness_wiring`,
`test_routing_and_prompts`, `test_adjudicate_brief`, `test_skills_sync`,
`test_skills_index`, `test_hats`), the dogfood sync and byte-budget tests
(`test_dogfood_sync`, `test_bootstrap`), the RESYNC pack's
(`test_resync_pack`, `test_check_resync`), `test_kit_path_invariant` and
`test_rule_sync`, `-n 6`: `4 failed, 800 passed, 1 skipped in 397.43s
(0:06:37)`. The four were the spine-questions pin of §3's placement sentence
(`test_prompts`), which now pins the new sentence, and the prompt catalogue
left stale by the spine-questions change (`test_routing_and_prompts` and two
`test_generated_freshness_wiring` cases), regenerated
(`gen_prompt_catalog: fresh (14 prompts).`); those three modules rerun: `141
passed in 9.81s`. `trace.py --root . --strict`: exit 0, the coverage line
unchanged (233, 0, 6, 0, 0), no interface finding. `check_trajectory.py --root
. --strict`: `check_trajectory: clean (1078 work item(s), 953 done (88%), 37
cancelled, graph acyclic).` `check_docs.py --root .`: `check_docs: OK - 3750
doc(s), 3866 intra-repo link(s), 0 broken.` `scripts/check_resync.py`:
`check_resync: OK, 13 shipped path(s) changed; entry anchored at
38c34ddcb...` (slice 5's entry names the spine questions and the two skills).
Every `evidence` cell already current; the views were regenerated before the
fix commit, which the hook passed. No watched file changed.

**Round 2** (narrow, over `71a5ca311..0c94a8db4`, round 1's findings and the
coordinator's rulings prepended): OpenAI GPT-6 Luna (code, standing in for
Sol) `VERDICT: APPROVE findings=0`; Gemini Hydrogen (prose) `VERDICT:
APPROVE findings=0`.
