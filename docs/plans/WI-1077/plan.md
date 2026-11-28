# WI-1077 plan, revision 1: the traceability check labels a finding it does not gate as advisory

Written in the worktree `D:/ai-template-wt-wi1077`, branch `maint/wi-1077`,
cut from `refactor_again` at `8c534943e`. `planmode = "single"`: this commit
carries the plan alone, and nothing else changes until the coordinator's
go-ahead.

Read in full: the spec `docs/work/queued/WI-1077-trace-gate-word-advisory.md`;
its scope critique `docs/reviews/2026-11-28-scope-critiques/WI-1077.md`;
WI-1075's closed spec (its specref:
`docs/archive/work/complete/WI-1075-checker-protocol-census.md`, the "Found,
not fixed" section and the three review rounds) and its plan
(`docs/plans/WI-1075/plan.md`, D5). Code read: `trace.py`'s
`render_console`, `_print_gating`, `exit_code`, `analyze` (where the three
classes are built) and `main`'s tail (where the acceptance-record findings
join the integrity class); `trace_text.py`'s `provenance_findings` and
`form_findings`; `baseline_snapshot.py`'s `record_findings` and
`unanchored_findings`; `check.py`'s two trace steps; both pre-commit hooks.
Rows read: LLR-516, TC-613, IF-144, IF-001, IF-042, IF-145, SR-006, SR-157,
SR-178, LLR-133, LLR-134, LLR-361, TC-126, TC-127, TC-128, and every row of
the four spine registries and the interface registry searched for the label
and the class names (section 4). Tests read: `tests/test_checker_census.py`,
`tests/test_checker_census_driven.py`, `tests/conftest.py`
(`SLOW_MODULES`, `load_script`, `augment_env`), and every test reading the
traceability check's output (section 2).

**The measurements below used a throwaway prototype** (the label change in
`trace.py` and the re-planted census case), applied in this worktree, run,
and reverted with `git checkout` before this commit; scratch trees lived
under `D:/rt1077`, outside the repository. Nothing built here survives into
the plan commit.

## Ids

None minted. LLR-516 and TC-613 are `Drafted`, so their text is amended in
place (section 4). LLR-536 to LLR-538 and TC-636 to TC-638 stay unminted
(decision D8).

## Measured (this branch's base, `8c534943e`)

**M1. Where the three classes print.** `render_console` prints, on every
run whatever its flags, `FINDING (acceptance record): <message>` for each
acceptance-record finding, then `FINDING (spine stand-alone)` for each
stand-alone finding, then `FINDING (requirement form)` for each form
finding, after the always-advisory lines (`WARNING (advisory): ...`, one
loop over thirteen pipes) and before the gating printer `_print_gating`.
The gating printer prints a class only under the flag that gates it.
`exit_code` gates the form and stand-alone classes under `--strict` alone;
the acceptance-record findings are appended to the integrity class in
`main`, so they gate under `--strict` and under `--strict-integrity`, and
under either flag the gating printer prints each again as `FINDING
(integrity)`. Every other class the check gates (orphan, integrity, status,
placeholder, schema, budget, delegation, component, interface, frame, hat)
prints only through the gating printer, so only under its flag.

**M2. Each class, re-measured under every argument set the census drives**
(the eight runs of the traceability check's absent-input case: check.py's
two traceability sets and its registry-integrity run, the bare run, the
registry-hygiene skill's rungs, the schema flag alone and the HTML map).
Each class planted alone on a fresh tree outside any repository
(`GIT_CEILING_DIRECTORIES` at its parent), orphan-free so a strict run fails
on the planted class alone: requirement form, an `Accepted` requirement
carrying two `shall`, verified by inspection, with a `Drafted` test case
naming it; spine stand-alone, the same row with one `shall` and `(WI-001)`
in its title; acceptance record, an act ledger whose one entry has `seq =
0`. "Label" is the label on the planted finding's line.

| Argument set | requirement form | spine stand-alone | acceptance record |
|---|---|---|---|
| (bare) | `FINDING (requirement form)`, exit 0 | `FINDING (spine stand-alone)`, exit 0 | `FINDING (acceptance record)`, exit 0 |
| `--strict-integrity` | `FINDING (requirement form)`, exit 0 | `FINDING (spine stand-alone)`, exit 0 | gated: `FINDING (acceptance record)` + `FINDING (integrity)`, exit 1 |
| `--strict` | gated, exit 1 | gated, exit 1 | gated (+ integrity echo), exit 1 |
| `--strict --no-placeholders --html` | gated, exit 1 | gated, exit 1 | gated (+ echo), exit 1 |
| the Impl set (adds `--require-verified --strict-schema`) | gated, exit 1 | gated, exit 1 | gated (+ echo), exit 1 |
| `--strict --no-placeholders` | gated, exit 1 | gated, exit 1 | gated (+ echo), exit 1 |
| `--strict-schema` | `FINDING (requirement form)`, exit 0 | `FINDING (spine stand-alone)`, exit 0 | `FINDING (acceptance record)`, exit 0 |
| `--html` | `FINDING (requirement form)`, exit 0 | `FINDING (spine stand-alone)`, exit 0 | `FINDING (acceptance record)`, exit 0 |

(The Impl set also reports four or five schema findings on the two
requirement trees, the minimal rows lacking the cells that flag requires;
they gate under the same `--strict`, so the cell's exit is 1 either way.)

So the defect is wider than the spec's "runs without the strict flag": the
form and stand-alone classes also print their gate word on the
registry-integrity run (`--strict-integrity`), which check.py runs from the
first rung and the pre-commit hook runs on every commit, and which exits 0
for them. Eleven of the 24 cells print the gate word on an exit-0 run (four
per class for form and stand-alone, three for the acceptance record).
Under the prototype every exit code in the table was identical, every gated
cell printed byte-identical lines, and every one of the eleven printed
`WARNING (advisory): <the same message>`.

<!-- fig: cmd="python D:/rt1077/probe.py D:/ai-template-wt-wi1077 D:/rt1077/probe form-noorphan-a stand-noorphan ledger-one (scratch probe, outside the repository; on today's code, then with the prototype)" rev="8c534943e, 2026-11-28" -->

**M3. The kit's own spine.** `trace.py --root .` bare, with
`--strict-integrity` and with `--strict`: exit 0 each, 205 `WARNING
(advisory)` lines, no line of any of the three classes (`form-findings`,
`provenance-findings` and `acceptance-record` absent from the summary). The
change moves no line of this repository's own output.

<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . [|--strict-integrity|--strict]; grep -o '^[A-Z]* ([a-z -]*)' | sort | uniq -c" rev="8c534943e, 2026-11-28" -->

**M4. No other shipped checker prints the word `FINDING`.** A search of
the shipped scripts finds it printed only by `trace.py` (the gating printer
and the three loops); every other hit is a docstring, a comment, a brief's
`=== FINDING <id>` section header (the dispute brief, not a checker) or an
identifier. With the census's failure label widened to `FAIL`, `ERROR` or
`FINDING` and the traceability check's advisory case re-planted (section
3), the two census modules on today's code: `1 failed, 38 passed in 8.00s`,
the one red the re-planted case (below); with the prototype as well: `39
passed in 7.98s`.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1077/pt/red|green tests/test_checker_census.py tests/test_checker_census_driven.py" rev="8c534943e plus the census prototype (red), plus the trace prototype (green), 2026-11-28" -->

**M5. The smoke tier** collects 4,023 of `max-tests = 4060`.

<!-- fig: cmd="python -m pytest --collect-only -q -m smoke -p no:cacheprovider" rev="8c534943e, 2026-11-28: 4023/8731 tests collected (4708 deselected)" -->

**M6. The ratchets the change touches.** `trace.py` is 3,861 source lines,
equal to its exact entry in `tests/test_module_size_ratchet.py`.
`render_console` is in `docs/complexity-baseline` at cognitive 27, 109
source lines. The prototype's inline form (one loop over the three classes
with a conditional label) took `render_console` to cognitive 30, a growth
the armed census refuses; so the build moves the three loops out into a
sibling printer (section 5). Measured on that form (prototype, docstring
aside): `trace.py` 3,861 to 3,865 source lines, `render_console` cognitive
27 to 24, which the armed census asks to re-stamp downward in the same
commit; the new printer is not over the threshold.

<!-- fig: cmd="python -c 'check_complexity.module_sloc(trace.py)'; python project-trajectory/scripts/check_complexity.py --root . --mode warn" rev="8c534943e (3861, 27) and the helper-form prototype (3865, 24), 2026-11-28" -->

## 1. The classes (Done-when 1)

Three, as WI-1075 measured, and no fourth: every other class the check
gates prints only through the gating printer (M1).

| Class | Built by | Gated by (as `exit_code` composes it) | Today without the gating flag | Today with it | After, without | After, with |
|---|---|---|---|---|---|---|
| requirement form | the form rules over SR, LLR and TC rows not `Drafted` | `--strict` | `FINDING (requirement form): <m>`, exit unchanged | same label, the run fails | `WARNING (advisory): <m>` | unchanged |
| spine stand-alone | the stand-alone rule over the three spine registries | `--strict` | `FINDING (spine stand-alone): <m>` | same label, the run fails | `WARNING (advisory): <m>` | unchanged |
| acceptance record | the record's own findings, the staged mirror and the committed history, joined to the integrity class | `--strict` or `--strict-integrity` | `FINDING (acceptance record): <m>` | same label, plus the integrity echo, the run fails | `WARNING (advisory): <m>` | unchanged, echo kept |

**The advisory label is `WARNING (advisory)`**, the spelling the check
already prints for every finding no flag gates (its thirteen always-advisory
pipes): the Done-when's "the checker's advisory label (as its other advisory
classes do)". The message after the colon is unchanged; it names the row,
the cell and the rule, as the other advisory lines do (D1).

**No exit code changes**: the label follows the composition `exit_code`
already reads, and `exit_code` is not touched. Under `--strict` the output is
byte-identical. Outside the three classes nothing moves: the always-advisory
lines, the gating printer (the acceptance record's `FINDING (integrity)`
echo included), the count lines, the summary line (its `form-findings=`,
`provenance-findings=` and `acceptance-record=` counters are counts, not
labels) and `docs/test/report.md` (whose sections already read "gating under
`--strict`") are unchanged. The three classes keep their place in the
output, between the always-advisory lines and the gating printer (D2, D3,
D4).

## 2. The readers (Done-when 3)

Searched: every tracked file for `FINDING (`, for a bare `FINDING` matched
as a prefix or in a pattern, for the three class names, for `WARNING
(advisory)`, and for the summary counters; every script that runs `trace.py`
for what it does with the output. 107 tracked files hold `FINDING (`.

**Tests: 14 modules kept working with no edit (13 that read the output, and
the golden test over three goldens), and the two census modules changed.**
Measured: the 14 modules against the prototype, `362 passed, 1 skipped in
1173.95s (0:19:33)` (the box shared with two sibling builds).

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1077/pt/readers <the 14 modules of this table>" rev="8c534943e plus the trace prototype, 2026-11-28" -->

| Reader | What it matches | Run with | Why it keeps working |
|---|---|---|---|
| `tests/test_migrate_vocabulary_record.py` (`_record_findings`) | lines starting `FINDING (acceptance record)`, the only test reading one of the three classes by name | `--strict-integrity` | the class is gated by that flag, so its label is unchanged |
| `tests/test_assumptions_registry.py` | the `FINDING` prefix on the assumption tier's lines; `FINDING (frame)`, `FINDING (integrity)`; `WARNING (advisory)` with `DA-001` | `--strict` | gated run: the three classes keep their gate word; the advisory needle names an assumption row |
| `tests/test_observation_writer.py` | every line naming a planted record starts `FINDING` | `--strict` | gated run |
| `tests/test_stakeholders.py` | the `FINDING` prefix with `STK-01` and `Bananas` (one integrity finding); `FINDING (frame)`, `FINDING (integrity)`; `WARNING (advisory)` with `SN-001` and `stakeholder` | `--strict-integrity` and `--strict` | the planted defect is an integrity finding, not one of the three classes; the change can only drop `FINDING` lines under `--strict-integrity` |
| `tests/test_snapshot_readers.py` | `FINDING \(integrity\): ...` | `--strict-integrity` | another class |
| `tests/test_external_frame.py`, `tests/test_frame_system.py`, `tests/test_trace_rules.py`, `tests/test_trace.py`, `tests/test_trace_hats_driven.py`, `tests/test_trace_interfaces.py` | `FINDING (frame)`, `(hat)`, `(orphan)`, `(interface)`; `WARNING (advisory)` lines filtered by their own row's needle | various | other classes; an extra advisory line names no needle they filter on |
| `tests/test_retire.py` | every line naming `SR-001` starts `WARNING (advisory):` | `--strict-integrity` | the row was deleted, so no form or stand-alone line names it (and would read `WARNING (advisory)` if one did) |
| `tests/test_constrains.py` | one `WARNING (advisory): constrains: ...` line | `--strict` (in process) | another pipe |
| `tests/test_trace_golden.py` over `tests/golden/{clean,offspine,orphan}.txt` | byte-identical console and report | its fixtures | no golden holds a line of the three classes (searched) |
| `tests/test_checker_census.py`, `tests/test_checker_census_driven.py` | the failure label; the traceability check's advisory case (`WARNING (advisory)`, strict exit 0) | the census runs | **changed**, section 3 |

**Scripts: none parses the output.** `check.py` runs both trace steps for
their exit codes and relays the output whole; the shipped and meta-repo
pre-commit hooks reach it through check.py's steps; `trunk_step.py` runs the
acceptance writer; `bootstrap.py` runs it to write the report; no script
matches `FINDING`, the class names, `orphans=` or `Traceability:` in its
output. `agent_brief.py`'s `REWORK FINDING (` and the dispute prompt's
`REVIEW FINDING (WI-865)` are unrelated strings.

**The dashboard and generated views: none reads the output.**
`gen_trajectory.py` and its renderers read the registries;
`PROJECT_STATE.html`'s two `FINDING (orphan)` hits are rendered record text.

**Skills and docs that quote the output: none quotes the three classes'
label.** The registry-hygiene skill (three copies) names `WARNING
(advisory)` for two other advisories and does not list the three classes;
PROCESS.md section 3 and `docs/enforcement-audit.md` say the form and
stand-alone rules gate under `--strict`, still true; RESYNC_PACK.md's two
older entries quote `FINDING (frame)` and `FINDING (integrity)`, other
classes.

**Records, left as written** (they say what the check printed then): 56
iteration transcripts, 17 review records, 5 archived specs, 8 plans, 2
handback patches, `docs/log.md`, WI-1075's log fragment and
`docs/decisions-for-review-2026-08-31.md`.

## 3. The census (Done-when 2)

**The re-planted advisory case.** `ADVISORY["trace"]` plants one tree
holding one finding of each of the three classes, orphan-free: the three
plants of M2 together (an `Accepted` requirement carrying two `shall`, with
`(WI-001)` in its title, verified by inspection, a `Drafted` test case
naming it, and the one-fault act ledger). The default run must exit 0,
report the planted form finding (`Requirement carries 2 'shall'`) and carry
no failure label; the strict run (`--strict`) must exit 1 (was 0: the old
plant was the always-advisory class). The tree's files are built from
module constants in the traceability region of the table (beside
`TRACE_STEP`), not inline.

**The failure label becomes `FAIL`, `ERROR` or `FINDING`**, one shared
pattern (`\b(?:FAIL|ERROR|FINDING)\b`), so the census counts the check's gate
word on every exit-0 run of every case, absent-input and advisory alike.
Shared rather than per-checker (D5) because LLR-516 defines a failure label
by its role ("the word a checker prints on a finding that fails its run")
for every checker; the gate words the OI-64 census recorded are those three
(`docs/plans/2026-08-25-oi64-checker-uniformity.md`, its label table:
`FAIL`, `ERROR`, and `FINDING (<class>)` for this check alone); no other
checker prints `FINDING` (M4), so
widening the shared pattern reds nothing else today (38 of 39 green); and a
per-checker map would have both driven tests look the word up per checker,
an edit to the shared machinery for no case it would catch. One line
changes, so WI-1078's census edit (the assumption gate's absent-input entry)
merges beside it.

**Red first, measured** (M4): on today's code the re-planted case fails at
its default run,

> `assert (0, True, ['F...', 'FINDING']) == (0, True, [])`, "At index 2
> diff: ['FINDING', 'FINDING', 'FINDING'] != []", the output carrying
> `FINDING (acceptance record): docs/archive/last_accepted/acts.toml: act
> entry 1: `seq` must be a positive integer, got 0 ...`,
> `FINDING (spine stand-alone): SR SR-001 Title cites 'WI-001' ...` and
> `FINDING (requirement form): SR SR-001 Requirement carries 2 'shall' ...`
> at exit 0.

**The class-by-flag matrix** (new, driven): `TRACE_PROMOTED`, a table in the
smoke module beside `TRACE_STEP`, maps each class to its single-class tree
(M2), its line's fragment, the flags that gate it and the labels its line
carries when gated (the acceptance record's includes the `FINDING
(integrity)` echo, stated so the echo is held as today's output rather than
ignored). A driven test runs each tree under the eight argument sets of the
absent-input case and asserts, per run, the exit (1 exactly when a flag in
the set gates the class) and the set of labels on the lines carrying the
fragment (`WARNING (advisory)` alone when not gated). Red today on the
eleven cells of M2.

**Where the edits land, for the merge with WI-1078.** Smoke module: the
failure-label line, the traceability tree constants and `TRACE_PROMOTED`
beside `TRACE_STEP`, the `ADVISORY["trace"]` entry and its comment, and two
new tests at the end. Driven module: one name added to its import line and
one new test at the end. No shared function (`plant`, `run_checker`, the
three existing driven tests, the `Advisory` tuple) changes.

## 4. The rows (Done-when 3)

Searched: every row of the SR, LLR, TC and interface registries for `FINDING
(`, "gate word", "failure label", "advisory label", `WARNING (advisory)` and
the three class names. Only LLR-516 and TC-613 (both `Drafted`) state a
failure label; LLR-133 and LLR-134 (the stand-alone and form rules,
`Accepted`) state that their findings join the strict failure set and name
no label, so they stay true and are not touched; SR-157 (`Accepted`) states
that "advisory classes never change the exit code", still true; IF-001 and
IF-145 (`Drafted`) name no label. No `Accepted` row is amended.

### LLR-516 (`Drafted`; `detail` amended, every other cell unchanged)

Only the sentence starting "Advisory:" changes; the rest of the detail is
kept word for word. The sentence today:

> Advisory: for each checker with an advisory class, a planted finding of
> that class is reported, the run exits 0 and no line carries a failure
> label; where the checker declares a strict flag, the same run with it
> exits 1, save two that exit 0: the duplication census, whose strict flag
> is declared to change nothing, and the traceability check, whose advisory
> class stays advisory under its strict flag, which promotes its findings
> instead.

becomes:

> Advisory: for each checker with an advisory class, a planted finding of
> that class is reported, the run exits 0 and no line carries a failure
> label; where the checker declares a strict flag, the same run with it
> exits 1, save the duplication census, whose strict flag is declared to
> change nothing, so that run exits 0. The traceability check's planted
> findings are one of each
> class its strict flags promote, the requirement form, spine stand-alone
> and acceptance record classes: under each argument set the harness passes,
> a finding of such a class carries no failure label and leaves the exit at
> 0 when no flag in the set promotes its class, and carries one and fails
> the run when one does, while the advisory class no flag promotes stays
> advisory, exiting 0, under every strict flag.

Row rules. (1) No file, module, function, symbol, flag or test is named;
"strict flag", "argument set", "the harness" and the three class names are
the checker's contract vocabulary, and the inherited text names none
either. (2) Every clause is driven by a test TC-613 names: the per-class
label and exit under each argument set by the matrix test; the strict run's
exit 1 by the advisory case; the never-promoted advisory's exit 0 under every
strict flag by the absent-input case, whose named line ("no committed
docs/id-watermark") is that advisory's (all eight sets exit 0); the
duplication census's exit 0 by its case, unchanged. (3) Against SR-006: the
row still decomposes the harness's verdict into what each step's output and
exit may mean; the added sentence is the failure-label clause read both ways
for the one checker whose label depends on its flags, so a reader of the
step's output can tell the findings that failed the gate from those that
did not. It adds no gate condition and no step. Every clause the old
sentence stated is kept: the duplication census's exception and its exit 0;
the traceability check's "advisory class stays advisory under its strict
flag" as "the advisory class no flag promotes stays advisory, exiting 0,
under every strict flag"; "which promotes its findings instead" as the
promoted classes' clause.

### TC-613 (`Drafted`; `method` and `expected` amended, every other cell unchanged)

`method`, one clause added after "then with its strict flag where it
declares one;":

> Find the shipped checkers afresh and compare them with the census's cases,
> and their number with the count the interface row's notes state; point the
> same finding at a scripts directory holding one extra checker; check that
> every case classifies its checker for both parts and that each carve-out
> the census drives is one the design row states. Run each checker as the
> harness runs it, as a process, on a project tree holding none of its
> optional inputs; plant one finding of each advisory class and run it at its
> default severity, then with its strict flag where it declares one; for the
> traceability check, check that each class its strict flags promote is one
> the design row names, run a finding of each such class alone, as a
> process, under every argument set the harness passes, and run the three
> together in process at its default severity and under each strict flag;
> drive each carve-out: the runtime-flows check with no
> document, the traceability check with no id watermark at its default
> severity and under each strict flag the harness passes, and the privacy
> scan's staged-diff and commit-range modes outside a repository.

`expected`, the strict-run clause changed and one clause added:

> Every found checker has a case and every case a checker, their number is
> the interface row's count, and the extra checker is reported uncovered;
> every checker is classified and every driven carve-out and promoted class
> is stated by the design row. Each absent-input run exits 0, prints its
> checker's line naming what is absent and no failure label, the
> traceability check's named line being its advisory class no flag
> promotes, under every strict flag; each
> advisory run exits 0 reporting its planted finding with no failure label,
> including the three whose severity is a project's declaration, each strict
> run exits 1, and the duplication census's exits 0; each of the
> traceability check's promoted classes carries no failure label and exits 0
> under an argument set with no flag promoting it, and carries one and exits
> 1 under a set with one; the runtime-flows check exits 1 naming its
> document; the traceability check exits 0 at its default severity and 1
> under each strict flag, naming the missing watermark; and the two privacy
> modes exit 2 naming the git call that failed.

`evidence` unchanged: the new tests live in the two census modules it
already names whole. Rule 3: TC-613 states no clause beyond LLR-516 and
IF-144's notes; rule 1: no code name; rule 2: each clause is one of section
6's tests.

### Other rows

None. No design or test-case row names the label (searched, above), and
IF-144's notes (18 checkers, three carve-outs) stay true.

## 5. The code change (`project-trajectory/scripts/trace.py`)

One sibling printer beside `_print_gating`, `_print_flag_gated(findings,
args)`: for each of the three classes, in today's order (acceptance record,
spine stand-alone, requirement form), the label is `FINDING (<class>)` when
the run's flags gate it (`args.strict` for all three, `args.strict_integrity`
for the acceptance record too) and `WARNING (advisory)` otherwise; each
finding prints as `<label>: <message>`. Its docstring states the rule and
why (IF-144: an advisory never reaches the exit code, and its line must not
read as a failure), that the gating mirrors `exit_code`'s composition, and
keeps the acceptance record's reason for a loop of its own (its message only
makes sense under its own name). `render_console` calls it where the three
loops were; the "ARMED AT MIGRATION STEP 7" comment above them moves into
that docstring, reworded (the record's class now prints its gate word only
where it gates). `exit_code` and `_print_gating` are untouched.

Re-stamps in the same commit, each with its reason: `trace.py`'s exact
entry in `tests/test_module_size_ratchet.py` (3,861 to about 3,865, the
final figure measured at the build), and `render_console`'s row in
`docs/complexity-baseline`, downward (27 to 24 cognitive, its source lines
re-measured).
The new printer stays under the cognitive threshold (one loop over a
three-row tuple, one nested loop, one conditional) and under C901's 10.
Both files are shared with WI-1078; each edit is its own line.

## 6. The tests (Done-when 1 to 3), red first

Every test carries `Implements: TC-613`.

| Module | Test, one line | Done-when | Red today? |
|---|---|---|---|
| `tests/test_checker_census_driven.py` (subprocess; `SLOW_MODULES`) | `test_an_advisory_finding_leaves_the_exit_code_alone[trace]` (existing, re-planted): the three-class tree's bare run exits 0 with the form finding and no `FAIL`, `ERROR` or `FINDING`; `--strict` exits 1 | 1, 2 | red (M4) |
| same | `test_an_absent_optional_input_exits_zero_and_is_named[<17>]` and `test_an_advisory_finding_leaves_the_exit_code_alone[<the other 14>]` (existing): now also held to `FINDING` | 2 | green (M4) |
| same (new) | `test_the_traceability_check_labels_a_class_by_the_flags_that_promote_it[<3 classes>]`: each single-class tree under the eight argument sets: exit 1 exactly when a set's flag gates the class; the class's lines carry its gated labels then, `WARNING (advisory)` alone otherwise | 1 | red on the eleven cells of M2 |
| `tests/test_checker_census.py` (in process; smoke) (new) | `test_the_traceability_check_labels_by_flag_in_process`: the three-class tree through `trace.main` in process (git variables removed, discovery fenced at the tree), bare (all three `WARNING (advisory)`, exit 0), `--strict-integrity` (the acceptance record gated with its echo, the other two advisory, exit 1) and `--strict` (all three gated, exit 1); the in-process pin of the driven matrix | 1 | red on the bare and `--strict-integrity` runs |
| same (new) | `test_the_promoted_classes_are_the_ones_the_design_row_states`: each `TRACE_PROMOTED` class name appears in LLR-516's detail, as the carve-out mirror does | 3 | red until LLR-516 is amended |

Order (red first): the census edits and the two new smoke tests, run red
against today's `trace.py` and today's LLR-516; then the printer; then the
rows. Every new helper stays under the cognitive threshold (the tests tree
is in this repository's armed census).

**Cost.** Two in-process tests join the smoke tier: 4,023 to 4,025 of
`max-tests = 4060`, so no re-stamp. The in-process pin runs `trace.main`
three times on a four-file tree (a handful of git calls each, the cost
`tests/test_constrains.py` already pays per run). The driven matrix adds 24
subprocess runs (about 10 s on one core) to the slow module, already in
`SLOW_MODULES`.

**Run at the build** (builder rule 5), 68 modules once deduplicated: the
47 test modules that import `trace` in process, the 26 that `trace.py
--tests-for trace` lists, section 2's 14 reader modules, the two census
modules (TC-613's tests), `tests/test_import_layers.py`,
`tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
`tests/test_dogfood_sync.py`, `tests/test_smoke_budget.py`,
`tests/test_smoke_tier.py` and `tests/test_check_resync.py`; `trace.py
--root . --strict`, `check_trajectory.py --root . --strict`,
`check_complexity.py --root . --mode enforce`; `run_menu.py smoke` once at
the end. (The 14 reader modules alone took 19.5 minutes on the shared box,
so the set runs in the background.)

## 7. The RESYNC entry (Done-when 3)

`trace.py` ships, so `project-trajectory/RESYNC_PACK.md` gains, after the
last entry:

> ### The traceability check labels a finding advisory on a run whose flags do not gate its class [since 8c534943e]
>
> *(Anchored at the preceding commit: the change lands in the commits after it.)*
>
> **What changed.** `scripts/trace.py` prints three finding classes on
> every run: requirement form, spine stand-alone and acceptance record. Each
> now carries `FINDING (<class>)` only on a run whose flags make the class
> fail it: `--strict` for all three, and `--strict-integrity` for the
> acceptance record. On a run whose flags do not gate the class (a run with
> neither flag, for all three; a run with `--strict-integrity` alone, as the
> pre-commit hook makes, for the first two) the
> line reads `WARNING (advisory): <message>`, the label the check's other
> advisories carry, where it read `FINDING (<class>): <message>`. The
> message is unchanged, and no exit code moves: those runs exited 0 before
> and still do. A `--strict` run's output is unchanged, as are the summary
> line's counters and `docs/test/report.md`.
>
> **What to do.** Nothing, unless a script or test of yours reads
> `trace.py`'s output. One that counts `FINDING (requirement form)`,
> `FINDING (spine stand-alone)` or `FINDING (acceptance record)` lines on a
> run without the flag that gates the class finds none now: run it with
> that flag, read the summary line's `form-findings=`,
> `provenance-findings=` or `acceptance-record=` counter, or match the
> message after `WARNING (advisory): `. One that read any `FINDING` line as
> a failure was wrong on those runs and is right now; one that counts
> `WARNING (advisory)` lines counts these findings among them.
>
> **Kit-owned files — overwrite:** `scripts/trace.py`.
>
> **Project-owned files — edit:** none.

## 8. Close-out and acts owed

Per the brief: the spec's `## Deliverable` before `## Context`, the
Done-when boxes ticked, the spec moved to `docs/archive/work/complete/`
with `spec_move.py` and its `specref` cleared, `check_docs.py --root .`, the
log fragment `docs/log.d/WI-1077-trace-gate-word-advisory.md`,
`trunk_step.py --root . --regen` before the commit that changes the
registries, `scripts/check_resync.py` for the RESYNC entry.

Acts owed to automated adjudication: **LLR-516** (`detail`) and **TC-613**
(`method`, `expected`), rewritten `Drafted` rows, each owed a first
acceptance. No `Accepted` row is amended and no routed traced change is
made. No decisions record (`docs/decisions/maint-wi-1077.toml`): every
choice is stated by LLR-516 or by IF-144.

## 9. Decisions for the coordinator

- **D1. The advisory label is `WARNING (advisory)`**, the check's existing
  spelling, with the message unchanged after it; the class name returns
  with the gate word under the flag. The alternative, `WARNING (<class>)`,
  keeps the class in the label but adds a spelling no reader of `WARNING
  (advisory)` counts, and the Done-when asks for the label the other
  advisory classes carry.
- **D2. The gating flags are the ones `exit_code` reads**: `--strict` for
  all three, `--strict-integrity` for the acceptance record too. So the
  form and stand-alone classes also change on the registry-integrity run
  (check.py's first-rung step and the pre-commit hook), which exits 0 for
  them; the spec named only runs "without the strict flag". This is the
  Done-when's "without the flag that gates it" read exactly; M2 measured it.
- **D3. The acceptance record's `FINDING (integrity)` echo stays** under
  its gating flags (the same finding printed twice, once per class): it is
  the integrity class's output, which "no other class's output changes"
  forbids touching. File it as its own row if you want one line per finding.
- **D4. Unchanged around the label**: the order of the output, the summary
  counters, the report's sections, `exit_code`, the gating printer.
- **D5. The failure label is shared**: `FAIL`, `ERROR` or `FINDING` for
  every checker, one line, rather than a per-checker map read by the driven
  tests (an edit to the shared machinery).
- **D6. The census's advisory case for the traceability check** plants the
  three classes together on one orphan-free tree, its strict run now
  expected to exit 1; its old plant (the always-advisory class) is held by
  the absent-input case, whose named line is that advisory, at exit 0 under
  all eight argument sets.
- **D7. Three new tests besides the census edits**: the driven class-by-flag
  matrix (3 cases, 24 runs, slow tier), an in-process pin (smoke) and the
  one-row mirror reading LLR-516 (smoke). Smoke 4,023 to 4,025. Drop
  the pin or the mirror if you want the smoke tier untouched; the matrix is
  then held only in the slow tier and the class list only at review.
- **D8. No id minted**: LLR-516's failure-label clause already states the
  obligation the traceability check broke, and the census did not plant the
  class; amending LLR-516 and TC-613 (both `Drafted`) holds it. The
  alternative, a new LLR (536) and TC (636) for the check's labelling under
  SR-157, would state the same clause twice.
- **D9. LLR-516's added sentence states both halves** (no failure label
  without the promoting flag, one with it), so the census holds the gated
  label too (as today's output, which no test held for two of the three
  classes). Stating only the first half is the minimal rewrite; the matrix
  test would then assert more than its test case states.
- **D10. The printer moves out of `render_console`** (the inline form grows
  it past its baseline, M6), with `render_console`'s complexity row
  re-stamped down and `trace.py`'s size entry re-stamped, both in shared
  files, each its own line.
- **D11. The RESYNC entry** as section 7.
