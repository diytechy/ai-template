+++
id = "WI-1075"
title = "A census test holds every shipped checker to IF-144's absent-input and advisory rules"
workstream = "process"
specref = ""
sr_refs = ["SR-006"]
needs = []
buildtier = "medium"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1075`, cut from `refactor_again`
at `b8e91e7cd`, with the commit hooks on, under the plan
[`docs/plans/WI-1075/plan.md`](../../../plans/WI-1075/plan.md) (revision 1).
The coordinator approved it on 2026-11-28 before any build: D1 to D4, D8,
D9 and D11 to D13 confirmed; D4 with one clause in LLR-516 saying why a
project setting that makes a class gate-level is not a promotion; D5 and D6
not folded in (recorded below under "Found, not fixed"); D7 option A and
D7b confirmed; D10 changed, the census holding IF-144's count. No status
moved, no snapshot was taken, and ids were minted only from the brief's
ranges (LLR-516, TC-613). No decisions record: every choice is stated by
LLR-516, SR-183 or IF-144.

- `30a7ad4b4`: the plan.
- `2a1bff341`: the build: the census tests, the complexity census's fix,
  the rows, the regenerated views and the RESYNC entry.
- `ee1be9177`: the close-out.
- `8a63738f7`: review round 1's fix (Sol's MINOR); `814951538`: its record.
- `e43af72e2`: review round 2's fix (Sol's MINOR); the commit after it: its
  record, here and in the log fragment.

**Review round 1** (`b8e91e7cd..ee1be9177`): Gemini Hydrogen (prose)
APPROVE findings=0; OpenAI Sol (code and prose) one MINOR, adopted by the
coordinator: the traceability case omitted the two flags `check.py` adds
from the Impl rung on, which is every rung that step runs at. Fixed in
`8a63738f7`: that argument set is now a run in the traceability check's
absent-input case and its watermark carve-out (its `--phase` variant is not
added: it only narrows the rows read). The same check over every case found
and added the trajectory and vocabulary steps' below-Impl runs, the
performance comparator at each tier, the coverage step at the tier it
skips, the stub detector's documented warn form and the vendored-drift
check's default run; every other case's command line is one fixed set
(each assumption-gate step, the documents, need-form, privacy, test-first,
registry-integrity, runtime-flows, reference, figure, duplication,
complexity and readability steps; the test-first step's source root is a
value, not a flag). Every added run exits as LLR-516 says, probed before the
change; no row or code changed. After: the census modules and
`test_check_complexity.py` `88 passed in 6.13s`; `trace.py --root .
--strict` exit 0, `orphans=0 integrity=0`. The in-process test count is
unchanged, so no smoke rerun.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1075/pt/round1 tests/test_checker_census.py tests/test_checker_census_driven.py tests/test_check_complexity.py; python project-trajectory/scripts/trace.py --root . --strict" rev="8a63738f7's tree, 2026-11-28" -->

**Review round 2** (narrow, over `8a63738f7`): OpenAI Sol one MINOR,
adopted: the reference check's case ran only its strict form, though
`stack.ini.template` documents triaging without `--strict` first. Fixed in
`e43af72e2`, with a re-sweep from the documents (`stack.ini.template`,
`docs/stack.ini`, PROCESS.md, PROCESS_OPTIONS.md, ADOPTING.md, the shipped
skills, besides `check.py` and each checker's documented step): 13 runs
added (Sol's and 12 more). Every added run exits as LLR-516 says, probed
before the change; no row or code changed. After: `88 passed in 10.36s`;
`trace.py --root . --strict` exit 0, `orphans=0 integrity=0`; the in-process
test count is unchanged, so no smoke rerun. The sweep, one row per checker
(r1, r2: the round that added the run; a form differing from a driven one
only in a path or root value is covered by it):

| Checker | Documented forms (where) | Runs |
|---|---|---|
| assumption gate | `--root . --step` each step (`check.py`) | the four |
| complexity census | `--root . --mode enforce` (`docs/stack.ini`, docstring); the default warn mode (its CLI) | both (warn r2) |
| coverage-floor comparator | `--tier {tier} --skip-tiers smoke` (template, `docs/stack.ini`) | `full`; `smoke` r1 |
| reference check | `--root . --strict` (template); `--root .`, triage first (template comment); `--record-prefix` values (`docs/stack.ini`) | strict; plain r2 |
| documents check | the step's ignores and `--stale` (`check.py`; `docs/stack.ini`'s `--root . --stale`); `--root .`, `--root . --strict-orphans` (coordinator recipes) | step; plain r2; orphans r2 |
| duplication census | `--root .` (docstring, `docs/stack.ini`) | one |
| figure check | `--root . --strict` (`docs/stack.ini`, docstring); warn first (`docs/stack.ini` comment) | strict; plain r2 |
| runtime-flows check | `--no-placeholders` (`check.py`, PROCESS.md); bare (its usage) | carve-out, both (bare r2) |
| need-form check | `--root .` (`check.py`) | one |
| performance comparator | `--tier` smoke, full, release, all (`check.py`) | four (three r1) |
| privacy scan | `--repo` (`check.py`); `--author`, `--message <file>`, `--range` (PROCESS_OPTIONS.md); the staged default (the hooks) | repo; author r2; message r2; staged and range in the carve-out |
| readability report | `--root .` (template, `docs/stack.ini`) | one |
| stub detector | `--strict`, and bare to warn (`check.py`'s documented step) | both (bare r1) |
| test-first report | `--src <root>` (`check.py`) | one |
| trajectory check | bare below the Impl rung, `--strict` from it (`check.py`; `docs/stack.ini`, recipes) | both (bare r1) |
| vendored-drift check | `--root .`, `--strict` (its usage) | both (default r1) |
| vocabulary check | `--root .`, `--strict` by rung (`check.py`) | both (plain r1) |
| traceability check | the step's two sets and `--strict-integrity` (`check.py`, PROCESS.md, registry-hygiene skill); bare (ADOPTING.md); `--strict`, `--strict --no-placeholders`, the Impl set less `--html` (registry-hygiene skill); `--strict-schema`, `--html` (PROCESS.md, PROCESS_OPTIONS.md) | eight (Impl r1; bare, strict, no-placeholders, schema, html r2); the Impl set less `--html` covered by the Impl set (the flag only writes a report) |

Not census runs, each documented: the writers (the complexity census's
`--restamp`; the performance comparator's `--update-baseline`, which exits 1
with no metrics as LLR-014 states; the traceability check's `--bump-ids`,
`--mint-acceptance-brief` and `--accept --out`), the traceability check's
acceptance-brief freshness step (`--accept modified --check`, excluded as
D13 excludes the generators' freshness checks; it names its absent brief and
exits 0) and the privacy scan's hook-policy answer. Seen beyond the named
documents: the pre-commit hook's `check_trajectory.py --staged`, whose exit
the hook discards, prints nothing and exits 0 outside a repository.

<!-- fig: cmd="python probe_round2.py (scratch, outside the repository: each added argument set on its case's tree); python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1075/pt/round2 tests/test_checker_census.py tests/test_checker_census_driven.py tests/test_check_complexity.py; python project-trajectory/scripts/trace.py --root . --strict" rev="e43af72e2's tree (the probe at 814951538), 2026-11-28" -->

**Review round 3** (narrow, over `e43af72e2`): OpenAI Sol APPROVE,
findings=0. Hydrogen's round-1 APPROVE stands: rounds 2 and 3 changed the
census table and this record only.

**1. The design row (Done-when 1).** LLR-516 (new, `Drafted`, under
SR-006, `constrains = ["IF-144"]`) states the advisory and absent-input
parts for every shipped checker: the population (each checker script at the
top of the shipped scripts directory, and the traceability check), found
afresh on each run; deny by default (a found checker with no case fails the
census, so a new checker joins by adding its case); each checker run as the
harness runs it; the two parts with the failure-label clause; the strict-run
exceptions (the duplication census's inert flag, the traceability check's
advisory class staying advisory under its strict flag); the coordinator's D4
clause (a project's declaration that makes a class gate-level is that
class's severity, each requirement's own disposition rather than the
protocol, so it is no promotion, and at the default declaration such a
checker's planted advisory exits 0); the three checkers with no advisory
class; and the carve-out table, three entries, each with its reason (the
runtime-flows check's document; the traceability check's id watermark; the
privacy scan's staged-diff and commit-range modes). Rule 3 against SR-006
holds as the plan argues (section 5): the row decomposes the harness's
verdict into what each step's exit code may mean and adds no gate condition.

**2. The coverage bound (Done-when 2).** LLR-516 states it in the Done-when's
words: the runs the harness makes (its built-in step, or the step the kit
documents) on project trees the kit produces or supports, an adopter's
checker outside the kit's scripts directory outside it. The census's
discovery reads only the shipped scripts directory, and every case pins the
harness's arguments with its source in a comment.

**3. The census test (Done-when 3).** TC-613 (new, `Drafted`, verifies
SR-006, LLR-516 and IF-144) names three evidence homes, each test tagged
`Implements: TC-613`:

- `tests/test_checker_census.py` (new, in process, smoke tier): the table
  (`ABSENT`, `ADVISORY`, `NO_ADVISORY_CLASS`, `CARVE_OUTS`) and four tests:
  `test_every_shipped_checker_has_a_census_case_and_every_case_a_checker`
  (the found set equals the table both ways, and its size, 18, equals the
  count IF-144's notes state, per D10);
  `test_a_checker_without_a_census_case_fails_the_census` (an extra
  `check_extra.py` in a temp scripts directory is reported uncovered);
  `test_every_case_classifies_its_checker_for_both_parts`;
  `test_the_carve_outs_are_the_ones_the_design_row_states` (each carve-out
  the census drives is named in LLR-516's detail).
- `tests/test_checker_census_driven.py` (new, subprocess, registered in
  `tests/conftest.py` `SLOW_MODULES`; git discovery fenced at each tree and
  no inherited `GIT_*` variable):
  `test_an_absent_optional_input_exits_zero_and_is_named[<17 checkers>]`,
  `test_an_advisory_finding_leaves_the_exit_code_alone[<15 checkers>]`,
  `test_a_carve_out_fails_as_its_reason_argues[<3 carve-outs>]`.
- `tests/test_check_complexity.py` (two in-process pins, smoke tier):
  `test_an_absent_baseline_is_named_and_the_census_reported_bare` and
  `test_warn_mode_labels_a_divergence_warn_and_enforce_labels_it_fail`.

**The fixes** (`project-trajectory/scripts/check_complexity.py`, 522 -> 548
lines). (1) With no baseline (outside report and re-stamp modes), one line,
`check_complexity: OK - no baseline at docs/complexity-baseline, so nothing
is compared: <n> row(s) over <threshold>, reported bare below (`--restamp`
stamps one).`, then the over-threshold rows (path, function, cognitive,
source lines), exit 0 in warn and enforce mode alike: SR-183's unstamped
repo (D7, D7b). (2) A divergence prints `WARN` in warn mode and `FAIL` in
enforce mode; the printer (`_findings`, was `_fail`) takes the label; no
exit code moves (D8). The module docstring states both. `main` stays under
the threshold; the complexity baseline is untouched. TC-203's vacuous case
stays green (its line opens with `OK`).

**Red first**, at `30a7ad4b4` plus the uncommitted tests, before any code
or row change: `6 failed, 82 passed in 8.40s`. The four complexity reds:

> `test_an_absent_optional_input_exits_zero_and_is_named[check_complexity]`:
> `assert (1, False, ['FAIL']) == (0, True, [])`, the output opening
> `check_complexity: FAIL - tests/busy.py::busy cognitive None -> 21.`
>
> `test_an_advisory_finding_leaves_the_exit_code_alone[check_complexity]`:
> `assert (0, True, ['FAIL']) == (0, True, [])`, the output `check_complexity:
> FAIL - tests/busy.py::busy cognitive 16 -> 21.`
>
> `test_an_absent_baseline_is_named_and_the_census_reported_bare`: `assert 1
> == 0` from `cc.main([... '--mode', 'enforce'])`, its stderr
> `check_complexity: FAIL - project-trajectory/scripts/mod.py::tangled
> cognitive None -> 21.`
>
> `test_warn_mode_labels_a_divergence_warn_and_enforce_labels_it_fail`:
> `'check_complexity: WARN - project-trajectory/scripts/mod.py::tangled
> cognitive 21 -> 22'` not in `'check_complexity: FAIL -
> project-trajectory/scripts/mod.py::tangled cognitive 21 -> 22. ...'`

and the two row reads, red until the rows landed, by the spec's order:
`AssertionError: (18, None)` (IF-144's notes stated no `Covers <n> shipped
checkers`) and `KeyError: 'LLR-516'`. Every other census case was green, as
the plan's prototype measured. After the fix, before the rows: `2 failed, 95
passed in 8.43s` (the two row reads; `test_check_complexity_cli.py` added).
After the rows: `97 passed in 8.54s`.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1075/pt/red|green tests/test_checker_census.py tests/test_checker_census_driven.py tests/test_check_complexity.py (and tests/test_check_complexity_cli.py after the fix)" rev="30a7ad4b4 plus the uncommitted tests (red), then the fix, then the rows (2a1bff341's tree), 2026-11-28" -->

**4. IF-144 (Done-when 4).** `rationale` keeps its first paragraph and both
deliberately absent clauses, the label count replaced by "labels of their
own, several to a disposition", and gains a paragraph: two of the four parts
are held by test (the advisory and the absent input) and two judged at
review (the location and the severity), with the reason. `notes` rewritten:
"Covers 18 shipped checkers" (17 checker scripts and the traceability
check), the census holding that count and failing when the number it finds
differs, the design row naming the interface holding parts three and four
with three carve-outs, parts one and two judged at review. The 14-checker
census figures are dropped. `check.py`'s `Contract IF-144` body is
unchanged, so the generated interface reference did not move.

**5. The row rules and the RESYNC entry (Done-when 5).** LLR-516, TC-613
and IF-144's new text name no file, module, function, flag or test (rule
1); every clause LLR-516 states is driven by a test TC-613 names, and its
two parts are one per-step obligation over one population (rule 2); LLR-516
neither exceeds nor contradicts SR-006, TC-613 states no clause beyond
LLR-516 and IF-144's notes (rule 3). `project-trajectory/RESYNC_PACK.md`
gains "The complexity census names an absent baseline, and a warn-mode
divergence prints WARN [since b8e91e7cd]", which says plainly that enforce
mode with no baseline now exits 0 with the bare census and that a repository
relying on enforce to fail with no baseline must stamp one;
`scripts/check_resync.py`: `check_resync: OK, 1 shipped path(s) changed;
entry anchored at b8e91e7cdb280d230156ff23f4936a2e52a9df6e`.

**Deviations from the plan.** LLR-516's text gained the D4 clause (the
ruling) and the traceability check's strict-run exception, which the plan's
section 3 table carried but its row text omitted; its watermark carve-out
also states the default-severity exit 0 the carve-out case drives. TC-613
verifies IF-144 too, and its method and expected text gained the count
clause (D10's change: the count is IF-144's notes' clause, so the TC holding
it names the row). The census's discovery test holds the count (D10), so the
smoke module has four tests, as planned. The complexity census's docstring
gained two sentences on the absent baseline and the labels.

**Tests run** (builder rule 5): the importers of `check_complexity`
(`test_check_complexity.py`, `test_check_complexity_cli.py`,
`test_check_readability.py`, `test_flag_axis.py`, `test_bootstrap.py`,
`test_mapping_purpose_cli.py`, `test_step_path_trigger.py`,
`test_module_size_ratchet.py`), the two new modules, `test_import_layers.py`,
`test_complexity_ratchet.py`, `test_dogfood_sync.py`, `test_smoke_budget.py`,
`test_smoke_tier.py`: `298 passed, 1 skipped in 127.05s (0:02:07)`.
`trace.py --root . --strict`: exit 0, `orphans=0 integrity=0`, interface
coverage 136 through a constraining design row (IF-144 now among them).
`check_trajectory.py --root . --strict`: `clean (1073 work item(s), 947 done
(88%), 37 cancelled, graph acyclic)` before the close-out.
`run_menu.py smoke`, on the close-out tree: exit 0; `trace.py --strict`
`orphans=0 integrity=0`; `check_trajectory: clean (1073 work item(s), 948
done (88%), 37 cancelled, graph acyclic)`; `check_docs: OK - 3731 doc(s),
3849 intra-repo link(s), 0 broken.`; `check_resync: OK, 1 shipped path(s)
changed`; the smoke tier `4020 passed, 3 skipped, 17 warnings in 129.09s
(0:02:09)`, 4,023 collected of `max-tests = 4060` as planned (4,017 plus
six), its CPU 617.1 s over the 540 s `cpu-seconds` (reported only, never
failed on; the six added tests are in process, the subprocess module is in
the slow tier).

<!-- fig: cmd="python -m pytest -q -n auto -p no:cacheprovider --basetemp D:/rt1075/pt/set <the 15 modules>; python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict; python project-trajectory/scripts/run_menu.py smoke" rev="2a1bff341's tree (modules, trace, trajectory) and the close-out tree (smoke), 2026-11-28" -->

**Found, not fixed** (D5 and D6; the coordinator files them after the
merge). Each measured at `2a1bff341` (neither script changed on this
branch), the checker run as a process in a fresh directory outside any
repository (`GIT_CEILING_DIRECTORIES` at its parent), with this worktree's
Python 3.11:

- **The traceability check prints its gate word on a run that exits 0.**
  Tree: `docs/id-watermark` (the kit's template with its `SR` mark raised to
  1) and `docs/requirements/system-requirements.toml` holding one row,
  `SR-001`, `status = "Accepted"`, whose requirement is `The system shall
  add. The system shall subtract.`. Command: `python
  project-trajectory/scripts/trace.py` (no strict flag). Output line:
  `FINDING (requirement form): SR SR-001 Requirement carries 2 'shall' — one
  row states one obligation, or a partial pass has no id to report against:
  split it`; exit code 0. The spine stand-alone and acceptance-record
  classes print the same way; every other class prints only under the flag
  that gates it.
- **The assumption gate names its setting but not its absent registries.**
  Tree: an empty directory. Command: `python
  project-trajectory/scripts/check_assumption_gate.py --root . --step
  assumption-gate`. Output, its only line: `assumption-gate: 0 finding(s),
  the assumption gate is off ([checks] assumption_gate), so none fails`;
  exit code 0. No line names the absent requirement, need, frame or
  assumption registries.

**Acts owed to automated adjudication.** New `Drafted` rows, each owed a
first acceptance: **LLR-516** and **TC-613**. A rewritten `Drafted` row owed
a first acceptance: **IF-144** (`rationale`, `notes`). No `Accepted` row is
amended, and no routed traced change is made to an `Accepted` row (TC-613's
`verifies` link to SR-006 lives on the new row).

## Context

Filed on trunk on 2026-11-24 by the queue drill's coordinator, from
WI-1024's slice 3 record (`docs/plans/WI-1024/slice-3.md` on `maint/wi-1024` until that slice merges, section 6 item 2), which measured
IF-144 and proposed this row; the coordinator took the proposal.

IF-144 (`Drafted`, off-spine) is the severity protocol every shipped
checker claims: (1) a finding names its location unless it is
population-level; (2) a finding carries one of four severities; (3) an
advisory never reaches the exit code, a declared strict flag being the only
promotion; (4) an absent optional input exits 0 and names the absence. No
design row states it and no test drives it as a protocol, so F-4 (WI-1024)
cannot reach it through a constraining row, and its slice 5 makes an
unreached interface fail `--strict`.

The slice's measure: 18 checkers claim the protocol (the 17 `check_*`
scripts and the traceability check), not the 14 IF-144's notes count. Parts
1 and 2 cannot be driven on every checker by one census test (about 158
emission sites; the severity labels vary and IF-144's rationale declines to
freeze them). Part 3 can be driven partly and part 4 cheaply. Today a census
would fail on three carve-outs the code argues (the flows check's required
document, the traceability check's id watermark, the privacy scan's
git-only modes) and on two defects: the complexity census does not name an
absent baseline, and prints `FAIL` in its warn mode.

**Order.** Before WI-1024's slice 5, so IF-144 is reached when coverage
turns strict.

**Parent: SR-006** (settled at the scope critique). The harness's verdict is
its steps' exit codes, so a step whose advisory reached its exit code, or
whose absent optional input failed it, would fail the gate for something
SR-006 does not ask. The new design row decomposes SR-006's "runs the
required steps and fails that gate when..." into the per-step protocol that
makes the verdict mean what SR-006 says. If the plan finds SR-006 cannot
hold it, it stops and asks.

**Kept together** (the scope critique): the census test is the row's
evidence, the two complexity-census defects are its red, and IF-144's text
says what the test does not drive; landed apart, the row would state a
protocol no test holds. Order inside the row: the census test red first,
the defects' fixes, then the rows.

Critiqued 2026-11-24 (Sol and Hydrogen;
`docs/reviews/2026-11-24-scope-critiques/WI-1075.md`): `planmode` is
`single`, the parent is SR-006, and the census's population and bound are
stated.

## Done-when

- [x] A design row (a new `Drafted` LLR under SR-006) states parts 3 and 4
      for every shipped checker: each `check_*.py` in the shipped scripts
      directory and the traceability check, named; a discovered checker
      with no census case fails the census test (deny by default), so a new
      checker joins by adding its case; a carve-out table holds the three
      argued exceptions, each with its reason; its `constrains` cell names
      IF-144.
- [x] Coverage bound: the promise reaches the shipped checkers the harness
      runs, on kit-produced or supported inputs (PROCESS.md §6, "Review
      threat model"); an adopter's own checker outside the shipped scripts
      directory is outside it.
- [x] A census test (a new `Drafted` TC) drives part 4 on every checker and
      part 3 on every checker with an advisory class, red first against
      today's two complexity-census defects, which this row fixes.
- [x] IF-144's text states parts 1 and 2 as judged at review rather than
      tested, and its notes count the checkers it covers.
- [x] The rows keep the three row rules; a RESYNC entry for the shipped
      checker change.
