+++
id = "WI-1077"
title = "The traceability check labels a finding it does not gate as advisory, never with its gate word on a run that exits 0"
workstream = "process"
specref = ""
sr_refs = ["SR-006"]
needs = ["WI-1075"]
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1077`, cut from `refactor_again`
at `8c534943e`, with the commit hooks on, under the plan
[`docs/plans/WI-1077/plan.md`](../../../plans/WI-1077/plan.md) (revision 1).
The coordinator approved it on 2026-11-28 before any build: D1 to D11
confirmed as proposed, with two rulings: D2 (the `--strict-integrity` runs
changing for the requirement form and spine stand-alone classes is in
scope, stated plainly here and in the RESYNC entry, since the pre-commit
hook makes that run) and D3 (the acceptance record's repeated `FINDING
(integrity)` line stays, recorded below under "Found, not fixed"); D10 with
the size-ratchet bump carrying its reason. No status moved, no snapshot was
taken, and no id was minted. No decisions record: every choice is stated by
LLR-516 or IF-144.

- `834a6aa33`: the plan.
- `5441618d7`: the build: the census tests, the printer, the ratchet
  re-stamps, the rows, the regenerated views and the RESYNC entry.
- The commit after it: this close-out.

**1. The classes (Done-when 1).** The three classes the traceability check
prints on every run (requirement form, spine stand-alone, acceptance
record) now take their gate word only where the run's flags make them fail
it: `--strict` for all three, and `--strict-integrity` for the acceptance
record too (an integrity finding). On every other run the line reads
`WARNING (advisory): <message>`, the label the check's always-advisory
pipes carry, with the message unchanged. **That includes the
`--strict-integrity` run, the pre-commit hook's and check.py's
registry-integrity step, for the requirement form and spine stand-alone
classes**, which exits 0 for them. Of the 24 runs the census drives (three
classes, eight argument sets), the eleven that printed the gate word at exit
0 now print the advisory label; the thirteen gated runs print byte-identical
lines; no exit code moved. Outside the three classes nothing changed: the
always-advisory lines, the gating printer (the integrity echo included), the
count and summary lines, and `docs/test/report.md`. In
`project-trajectory/scripts/trace.py` the three loops left `render_console`
for the sibling printer `_print_flag_gated` (cognitive 6), so
`render_console` fell from cognitive 27 to 24 (109 to 104 source lines),
re-stamped downward in `docs/complexity-baseline`; `trace.py` went from
3,861 to 3,869 source lines, a reviewed bump whose reason is in
`tests/test_module_size_ratchet.py`. `exit_code` and `_print_gating` are
untouched. The kit's own spine has no finding of these classes, so this
repository's output did not move.

**2. The census (Done-when 2).** In `tests/test_checker_census.py` the
shared failure label widened to `FAIL`, `ERROR` or `FINDING` (one line, D5),
so every census run, absent-input and advisory alike, now fails on the
traceability check's gate word at exit 0. The traceability check's advisory
case plants one finding of each of the three classes together on an
orphan-free tree (`ALL_PROMOTED`); its default run must report the form
finding at exit 0 with no failure label, and its strict run must exit 1
(was 0). Beside `TRACE_STEP`: `TRACE_RUNS` (the eight argument sets, now
also the absent-input case's), the planted trees and `TRACE_PROMOTED` (per
class: its tree, its line's fragment, the flags that promote it and the
labels its line carries then, the acceptance record's integrity echo
included). New tests, each `Implements: TC-613`:
`test_the_traceability_check_labels_a_class_by_the_flags_that_promote_it[<3
classes>]` (driven, slow tier: each class alone under the eight argument
sets, exit 1 exactly when a flag in the set promotes it, and the labels on
its lines), `test_the_traceability_check_labels_by_flag_in_process` (smoke:
the three together through the check's entry point, bare,
`--strict-integrity` and `--strict`) and
`test_the_promoted_classes_are_the_ones_the_design_row_states` (smoke: each
class is named in LLR-516's detail). No shared census function changed;
WI-1078's edit (the assumption gate's absent-input entry) lands on other
lines.

**Red first**, on `834a6aa33` plus the uncommitted census edits, before any
code or row change: `6 failed, 38 passed in 12.02s`:

> `test_an_advisory_finding_leaves_the_exit_code_alone[trace]`: `assert (0,
> True, ['F...', 'FINDING']) == (0, True, [])`, the default run printing
> `FINDING (acceptance record)`, `FINDING (spine stand-alone)` and `FINDING
> (requirement form)` at exit 0.
>
> `test_the_traceability_check_labels_a_class_by_the_flags_that_promote_it`:
> `[requirement form]` and `[spine stand-alone]` at `['--strict-integrity']`,
> `assert (0, {'FINDING...ement form)'}) == (0, {'WARNING (advisory)'})` and
> `(0, {'FINDING...tand-alone)'})`; `[acceptance record]` at the bare run,
> `assert (0, {'FINDING...nce record)'}) == (0, {'WARNING (advisory)'})`.
>
> `test_the_traceability_check_labels_by_flag_in_process`: at the bare run,
> `assert {'FINDING (requirement form)'} == {'WARNING (advisory)'}`.
>
> `test_the_promoted_classes_are_the_ones_the_design_row_states`: `assert
> 'requirement form' in 'The population is every checker ...'`.

After the printer, before the rows: `1 failed, 43 passed in 20.14s` (the
row read). After the rows: `44 passed in 18.90s`.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1077/pt/red|green tests/test_checker_census.py tests/test_checker_census_driven.py" rev="834a6aa33 plus the uncommitted census edits (red), then the printer, then the rows (5441618d7's tree), 2026-11-28" -->

**3. The readers, the rows and the RESYNC entry (Done-when 3).** Readers:
107 tracked files hold `FINDING (`; the plan's section 2 lists every reader
by kind. One test reads one of the three classes by name
(`tests/test_migrate_vocabulary_record.py`, under `--strict-integrity`,
where the class is gated); the other output readers match other classes, a
generic `FINDING` prefix on gated runs, or `WARNING (advisory)` lines by
their own row; no script, dashboard view, generated page or skill parses
the three classes' label; the records (logs, reviews, iteration
transcripts, archived specs, plans) are left as written. Each reader module
ran green unedited (below); only the census changed. Rows: **LLR-516**
(`Drafted`, `detail`): the "save two that exit 0" exception became the
duplication census alone, and one sentence states the traceability check's
three promoted classes (no failure label and exit 0 under an argument set
with no promoting flag, a failure label and a failed run under one with it)
and its never-promoted advisory staying at exit 0 under every strict flag.
**TC-613** (`Drafted`, `method` and `expected`): the traceability check's
mirror, per-class and in-process runs, and the strict-run clause matching
LLR-516; `evidence` unchanged (the new tests are in the two modules it
names whole). Row rules: no code name in either row (rule 1); every clause
driven by a test TC-613 names, the never-promoted advisory by the
absent-input case whose named line it is (rule 2); LLR-516 within SR-006
and TC-613 within LLR-516 and IF-144's notes, and every clause the old
sentence stated kept (rule 3). No other row names the label (searched);
LLR-133, LLR-134, SR-157, IF-001 and IF-145 stay true untouched.
`project-trajectory/RESYNC_PACK.md` gains "The traceability check labels a
finding advisory on a run whose flags do not gate its class [since
8c534943e]", naming the `--strict-integrity` change for the pre-commit hook
plainly; `scripts/check_resync.py`: `check_resync: OK, 1 shipped path(s)
changed; entry anchored at 8c534943ea6546ae44cdd0939388443cd7d8983f`.

**Deviations from the plan.** `trace.py` grew by 8 source lines, not the
prototype's 4: the printer's first tuple row is wrapped across lines by the
formatter. The census's absent-input case for the traceability check reads
its eight argument sets from the new `TRACE_RUNS` rather than listing them
inline (one home for the set the matrix also runs). The census module's
docstring gained a sentence on the promoted-class table; the driven
module's interpreter count went from about fifty to about seventy-five.

**Tests run** (builder rule 5), on the build tree: the 68 modules of the plan's section 6 (the 47 test modules importing `trace` in process, the 26 that `trace.py --tests-for trace` lists, the 14 output readers, the two census modules, `test_import_layers.py`, `test_module_size_ratchet.py`, `test_complexity_ratchet.py`, `test_dogfood_sync.py`, `test_smoke_budget.py`, `test_smoke_tier.py`, `test_check_resync.py`, deduplicated): `2410 passed, 2 skipped, 17 warnings in 3181.00s (0:53:01)` (the box shared with two sibling builds).
`trace.py --root . --strict`: exit 0, `orphans=0 integrity=0`.
`check_trajectory.py --root . --strict`: `clean (1075 work item(s), 948
done (88%), 37 cancelled, graph acyclic)`. `check_complexity.py --root .
--mode enforce`: `OK - 167 row(s) over 15, unchanged from baseline.`
`run_menu.py smoke`, on the close-out tree: exit 0; `trace.py --strict` `orphans=0 integrity=0`; `check_trajectory: clean (1075 work item(s), 949 done (88%), 37 cancelled, graph acyclic)`; `check_docs: OK - 3737 doc(s), 3850 intra-repo link(s), 0 broken.`; `check_resync: OK, 1 shipped path(s) changed`; the smoke tier `4022 passed, 3 skipped, 17 warnings in 137.38s (0:02:17)`, 4,025 collected of `max-tests = 4060` as planned (4,023 plus the two in-process tests), its CPU 694.9 s over the 540 s `cpu-seconds` (reported only, never failed on; the tier was already over it at the base, 617.1 s at WI-1075's close).

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1077/pt/set68 <the 68 modules>; python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict; python project-trajectory/scripts/check_complexity.py --root . --mode enforce; python project-trajectory/scripts/run_menu.py smoke" rev="5441618d7's tree (modules, trace, trajectory, complexity) and the close-out tree (smoke), 2026-11-28" -->

**Found, not fixed** (D3; the coordinator notes it): under the flags that
gate it, an acceptance-record finding prints twice, once as `FINDING
(acceptance record)` and once as `FINDING (integrity)` from the gating
printer, since the record's findings join the integrity class. Measured at
`5441618d7` on a tree outside any repository holding only the kit's
watermark and an act ledger whose one entry has `seq = 0`: `trace.py
--strict-integrity` printed both lines with the same message (`act entry 1:
`seq` must be a positive integer, got 0 ...`), the summary `integrity=1 ...
acceptance-record=1`, exit 1.

**Acts owed to automated adjudication.** Rewritten `Drafted` rows, each owed
a first acceptance: **LLR-516** (`detail`) and **TC-613** (`method`,
`expected`). No `Accepted` row is amended, and no routed traced change is
made to an `Accepted` row.

**Review round 1** (`8c534943e..36fe13391`): OpenAI Sol (code and prose)
APPROVE, findings=0; Gemini Hydrogen (prose) APPROVE, findings=0.

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1075's Deliverable ("Found, not fixed", its D5; the specref), which
measured it with the census that row built.

IF-144's severity protocol gives each finding one of four dispositions,
and an advisory never reaches the exit code. The traceability check prints
three finding classes (requirement form, spine stand-alone, acceptance
record) as `FINDING (<class>)`, its gate word, on runs without the strict
flag that gates them, and those runs exit 0. Measured at `2a1bff341`: an
Accepted SR whose requirement carries two `shall` prints `FINDING
(requirement form): ...` and exits 0. Every other class prints only under
the flag that gates it. A reader of the output cannot tell a finding that
failed the run from one that did not; the exit code is right, the label is
not.

WI-1075's census does not catch it: its advisory case for the traceability
check plants a finding of another class, and it checks only `FAIL` and
`ERROR` as failure labels. LLR-516 calls a failure label "the word a
checker prints on a finding that fails its run", which for this checker
includes `FINDING (<class>)`.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1077.md`): `planmode` is
`single`.

## Done-when

- [x] Without the flag that gates it, each of the three classes prints with
      the checker's advisory label (as its other advisory classes do), and
      with that flag it prints `FINDING (<class>)` and fails the run as
      today; no other class's output or exit changes.
- [x] WI-1075's census drives it: the traceability check's advisory case
      plants a finding of these classes, and the census counts the
      checker's gate word as a failure label on an exit-0 run, red first
      against today's output.
- [x] Every reader of the traceability check's output that matches the old
      label (tests, the harness, the dashboard, scripts that parse it) is
      found and kept working; the rows that state these classes' output
      (LLR-516, and any design or test-case row naming the label) stay true,
      amended in text only under the row rules, and a RESYNC entry names
      the label change for an adopter who parses it.
