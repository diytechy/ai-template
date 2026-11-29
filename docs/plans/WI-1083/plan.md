# WI-1083 plan, revision 1: a gated acceptance-record finding prints once under its own class

Written in the worktree `D:/ai-template-wt-wi1083`, branch `maint/wi-1083`,
cut from `refactor_again` at `b912c3250`. `planmode = "single"`: this commit
carries the plan alone, and nothing else changes until the coordinator's
go-ahead.

**Approved** by the coordinator on 2026-11-28, before any build: D1 to D8 confirmed as proposed (no row amended under D4; the size ratchet re-stamped with its measured figure and reason under D7).

Read in full: the spec `docs/work/queued/WI-1083-trace-integrity-echo.md`
(its coverage bound included); its scope critique
`docs/reviews/2026-11-28-scope-critiques/WI-1083.md`; WI-1077's closed spec
(the specref, `docs/archive/work/complete/WI-1077-trace-gate-word-advisory.md`,
its "Found, not fixed" D3) and its plan (`docs/plans/WI-1077/plan.md`).
Code read in `project-trajectory/scripts/trace.py`: `_print_gating` (the
gating printer), `_print_flag_gated` (the printer WI-1077 added, which prints
the acceptance record's class), `render_console` (the advisory loop, the two
printers, the count lines and the summary line), `exit_code`, the `Findings`
bag, `analyze`'s composition of every gated list, `_assumption_findings`,
`integrity_sweep`, `render_report`'s Integrity section, and `main`'s tail
(where the record's findings join the integrity class); `coherence.py`'s
`constrains_rules` (the coverage and repeat checks made strict at F-4's
slice 5, `60745b1d8`, which print through the same gating printer);
`baseline_snapshot.py`'s record message. Rows read: LLR-516, TC-613, LLR-001,
TC-001, LLR-002, TC-002, SR-006, SR-157, SR-140, SR-251, LLR-173, LLR-178,
LLR-272, LLR-406, LLR-534, TC-123, TC-270, TC-314, TC-427, TC-633, IF-001,
IF-042, IF-144, IF-145, IF-220, and every row of the four spine registries
and the interface registry searched (section 5). Tests read:
`tests/test_checker_census.py`, `tests/test_checker_census_driven.py`,
`tests/conftest.py` (`SLOW_MODULES`, `run_py`, `load_script`),
`tests/test_trace.py`, `tests/test_trace_rules.py` (the exit-code policy
tests), `tests/test_baseline_snapshot.py` (the strict-integrity runs and the
arming test) and every test reading the traceability check's output
(section 3).

**The measurements below used a throwaway prototype** (the printer change in
`trace.py`, the tightened census and two prototype tests in
`tests/test_trace.py`), applied in this worktree, run, and reverted with `git
checkout` before this commit. Scratch trees and the probe scripts lived under
`D:/rt1083`, outside every repository. Nothing built here survives into the
plan commit.

## Ids

None minted. LLR-553 to LLR-555 and TC-653 to TC-655 stay unminted: the
obligation is already stated (section 5), and no new row is needed.

## Measured (this branch's base, `b912c3250`)

**M1. The reproduction the brief asks for.** One tree outside any
repository (`GIT_CEILING_DIRECTORIES` at its parent) holding only the kit's
watermark (`project-trajectory/id-watermark.template`) and an act ledger
`docs/archive/last_accepted/acts.toml` whose one entry has `seq = 0`; the
spec's tree. Each run's finding lines and summary, as printed:

`trace.py --strict`, exit 1:

```
FINDING (acceptance record): docs/archive/last_accepted/acts.toml: act entry 1: `seq` must be a positive integer, got 0 — the act ledger is refused whole until it is fixed
FINDING (integrity): docs/archive/last_accepted/acts.toml: act entry 1: `seq` must be a positive integer, got 0 — the act ledger is refused whole until it is fixed
Traceability: SN=0 SR=0 LLR=0 TC=0 orphans=0 integrity=1 watermark-advisories=1 acceptance-record=1. Report -> docs\test\report.md
```

`trace.py --strict-integrity`, exit 1: the same two finding lines and the
same summary line.

`trace.py --strict --strict-integrity`, exit 1: the same two finding lines
and the same summary line.

So `--strict` prints the same pair (the spec left it unmeasured), and so does
the two-flag run. (The run also prints the always-advisory `WARNING
(advisory): id-watermark monotonicity NOT checked ...`, off git; it is the
same on every run and left out above.)

<!-- fig: cmd="python -I D:/rt1083/probe.py D:/ai-template-wt-wi1083 D:/rt1083/probe (scratch probe, outside the repository)" rev="b912c3250, 2026-11-28" -->

**M2. Every argument set, three trees, today and with the prototype.** The
probe ran nine argument sets: the eight the census drives (check.py's two
traceability sets and its registry-integrity run, the bare run, `--strict`,
`--strict --no-placeholders`, `--strict-schema`, `--html`) and the two-flag
run; on three trees: the spec's tree (M1); the same ledger with no watermark,
so one ordinary integrity finding (`docs/id-watermark is missing ...`) sits
beside the record's; and a ledger with two faulty entries. Today, on each of
the six gating sets (every set carrying `--strict` or `--strict-integrity`),
each acceptance-record finding prints twice, once per label, and the
summary reads `integrity=1 ... acceptance-record=1` (`integrity=2` with the
missing watermark, `integrity=2 ... acceptance-record=2` for the two-entry
ledger); on the three other sets it prints once, `WARNING (advisory)`, exit
0. With the prototype the 27 runs print exactly the same output save 24 lines
gone, each a `FINDING (integrity)` line repeating an acceptance-record
message (six gating sets: one per run on the first two trees, two per run on
the third); every exit code, every summary line, every other finding line
(the missing watermark's `FINDING (integrity)` included) and every
non-gating run are byte-identical.

<!-- fig: cmd="python -I D:/rt1083/probe.py <worktree> <dir> on b912c3250, then with the prototype; diff --strip-trailing-cr: 24 lines removed, 0 added, of 153" rev="b912c3250 and the prototype, 2026-11-28" -->

**M3. The integrity class's ten-line cut.** A tree with the kit's watermark
less eleven of its twenty marks (eleven ordinary integrity findings, `id
watermark declares no mark for <space>`) and the faulty ledger: today, under
`--strict-integrity` and under `--strict`, the record's line, ten `FINDING
(integrity)` lines (all ordinary; the record's echo is the twelfth and is
cut), `... +2 more integrity finding(s) in the report`, and `integrity=12
... acceptance-record=1`, exit 1. The `+2` counts the record's finding,
which printed in full above it. With the prototype: the same lines but `...
+1 more integrity finding(s) in the report`, the one ordinary finding left
unprinted; summary and exit unchanged.

<!-- fig: cmd="python -I D:/rt1083/cap.py <worktree> <dir> 9" rev="b912c3250 (+2 more) and the prototype (+1 more), 2026-11-28" -->

**M4. The kit's own spine.** With the prototype, `trace.py --root .` bare,
with `--strict-integrity` and with `--strict`: exit 0 each, no `FINDING`
line, 203 `WARNING (advisory)` lines, `orphans=0 integrity=0`, and no
`acceptance-record=` counter in the summary (this repository's record has no
finding). The change moves no line of this repository's output.

<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . [|--strict-integrity|--strict]" rev="the prototype on b912c3250, 2026-11-28" -->

**M5. The census and two prototype tests, red then green** (section 4's
tests in prototype form): on today's `trace.py`, `6 failed, 43 passed in
20.14s`: the census's in-process pin (at `--strict-integrity`), the driven
matrix's `[acceptance record]` case (at its first gating set, check.py's
traceability step), the once-only test under each of its three argument sets,
and the cut test (`+2 more`). With the prototype printer: `49 passed in
30.11s`.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1083/pt/red|green tests/test_checker_census.py tests/test_checker_census_driven.py tests/test_trace.py::test_proto_record_finding_prints_once tests/test_trace.py::test_proto_integrity_cut_counts_unprinted" rev="b912c3250 plus the test prototype (red), plus the printer prototype (green), 2026-11-28" -->

**M6. The smoke tier** collects 4,070 of `max-tests = 4235`.

<!-- fig: cmd="python -m pytest --collect-only -q -m smoke -p no:cacheprovider" rev="b912c3250, 2026-11-28: 4070/8802 tests collected (4732 deselected)" -->

**M7. The ratchets.** `trace.py` is 3,869 source lines, equal to its exact
entry in `tests/test_module_size_ratchet.py`; the prototype took it to 3,879
(+10: a nine-line helper and one line in the gating printer). The
complexity census on the prototype: `check_complexity: OK - 165 row(s) over
15, unchanged from baseline.` (`_print_gating` keeps its shape; the helper is
cognitive 4.)

<!-- fig: cmd="check_complexity.module_sloc over trace.py at HEAD and on the prototype; python project-trajectory/scripts/check_complexity.py --root . --mode warn" rev="b912c3250 (3869) and the prototype (3879), 2026-11-28" -->

**M8. The readers against the prototype.** The 16 modules of section 3's
table that read the check's output or plant an acceptance record, with the
prototype printer, census and tests applied (so `tests/test_trace.py`
carried the two prototype tests): `598 passed, 1 skipped in 1696.21s
(0:28:16)` (the box shared).

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1083/pt/readers tests/test_migrate_vocabulary_record.py tests/test_baseline_snapshot.py tests/test_snapshot_readers.py tests/test_assumptions_registry.py tests/test_stakeholders.py tests/test_observation_writer.py tests/test_constrains.py tests/test_trace_interfaces.py tests/test_trace_golden.py tests/test_external_frame.py tests/test_frame_system.py tests/test_trace_rules.py tests/test_trace_hats_driven.py tests/test_retire.py tests/test_trajectory_staged.py tests/test_trace.py" rev="b912c3250 plus the prototype, 2026-11-28" -->


## 1. Where the second line comes from (Done-when 1)

**The path.** `main` builds the acceptance record's findings after
`analyze` returns (the record is files read against git, which `analyze`'s
pure contract forbids), as `findings.snapshot_findings`: the record's own
producer, the staged mirror and the committed history. It then appends that
list to the integrity class, `findings.integrity +=
findings.snapshot_findings`, so `exit_code` gates on the record through the
integrity class (under `--strict` and under `--strict-integrity`), the
summary's `integrity=` counts it and the report's Integrity section lists
it. `render_console` prints the record's list under its own label in
`_print_flag_gated` (`FINDING (acceptance record)` where a flag gates it,
`WARNING (advisory)` otherwise), then calls the gating printer
`_print_gating`, which prints the integrity class whole, record included,
under `FINDING (integrity)`: under `--strict` as one of its eleven classes,
under `--strict-integrity` as its only one. That second print is the echo.

**The smallest change.** The gating printer prints the integrity class less
the acceptance record's findings: one occurrence of each record finding is
taken out of the list it prints and cuts (a multiset difference, order kept,
so the count stays exact even if two findings ever shared a message).
`findings.integrity` is not touched, so `exit_code`, the summary's
`integrity=` counter, the report's Integrity section and what each flag gates
are unchanged; so is the wiring line `findings.integrity +=
findings.snapshot_findings`, which `tests/test_baseline_snapshot.py`'s arming
test reads from the source. `_print_flag_gated` is not touched either: it
already prints the record under its own label on exactly the runs the gating
printer prints the integrity class (both read `args.strict or
args.strict_integrity`), so no gated record finding is left without its
`FINDING` line, on any argument set: `--strict`, `--strict-integrity`, both,
and every harness set carrying either.

**Alternatives not taken.** (a) Stop joining the record to the integrity
class in `main` and add it back in `exit_code`, the summary's count and the
report: three surfaces instead of one, and it breaks the arming test's
wiring assertion. (b) Let the integrity printer carry the record and drop
its own loop under the gating flags: the reverse of the choice settled at
filing (the record's class names the record to fix), and it would put the
record under the integrity cut.

**The cut.** The gating printer cuts each class at ten lines and counts the
rest (`... +N more integrity finding(s) in the report`). Since the record's
findings leave the list before the cut, `N` now counts the integrity
findings the console left unprinted, never one it printed under the record's
label (M3: `+1 more` where today reads `+2 more`). The report still lists
every integrity finding. (Decision D2.)

**No other class prints twice.** Every other list that joins a gated class
joins it alone and has no printer of its own: the observation records, the
watermark rules and the provenance-allow rules join `findings.integrity` in
`main` as local values, and the need-source rule joins the frame list there;
the assumption tier's, the observation test case's, the bridging, the
stakeholder, system and mediation rules join the integrity, frame or
interface lists in `analyze`; the
constrains rules (`coherence.constrains_rules`) return two disjoint lists,
its findings joining the interface class (`FINDING (interface)`, the
coverage and repeat checks among them) and its companion advisories the
warn pipe. The requirement form and spine stand-alone classes print only in
`_print_flag_gated`: `exit_code` gates them under `--strict` but they are not
in the gating printer's list. So the acceptance record is the only class
that reaches the gating printer as another class's finding, and the change
covers no other.

## 2. Runs that do not gate the class (Done-when 2)

The change is confined to `_print_gating`. On a run with neither `--strict`
nor `--strict-integrity`, the class is not gated and the gating printer
builds an empty list of classes and prints nothing, before and after; the
advisory loop, `_print_flag_gated` (which prints the record as `WARNING
(advisory)` there), the count lines and the summary line are not touched. So
every such run (the bare run, `--strict-schema`, `--html`, `--strict-schema
--html`, `--phase` and `--docs` forms) prints byte-identically to WI-1077's
output. Measured: M2's nine non-gating runs (three sets, three trees) are
byte-identical under the prototype, and the census matrix's non-gating cells
(three sets per class) stay green. The generator modes (`--accept`,
`--bump-ids`, `--tests-for`, the writers) return before the console is
rendered and are not reached.

## 3. The readers (Done-when 3)

Searched: every tracked file for `FINDING (integrity)`, `FINDING \(integrity`
(a pattern), `FINDING (acceptance record)` and `(acceptance record)`; every
test for a `FINDING` prefix, the `integrity=` and `acceptance-record=`
counters, and the record's messages; every test that plants an acceptance
record (`last_accepted`, `acts.toml`, the snapshot module) and runs the
traceability check; every shipped script, hook, CI file and skill for
`FINDING`, `integrity=` and what it does with the check's output. Seventeen
tracked files hold one of the two labels: five tests, `RESYNC_PACK.md`, this
row's spec and critique, and nine records.

**Tests.** One test holds today's echo as expected output, and changes;
every other reader keeps working with no edit.

| Reader | What it matches | Why it keeps working |
|---|---|---|
| `tests/test_checker_census.py` (`TRACE_PROMOTED`, `labels_on`, the in-process pin), `tests/test_checker_census_driven.py` (the class-by-flag matrix) | the labels on the lines carrying a class's fragment, as a set; the record's gated set holds `FINDING (acceptance record)` and `FINDING (integrity)` | **changed** (section 4): the echo was held as today's output |
| `tests/test_migrate_vocabulary_record.py` (`_record_findings`) | lines starting `FINDING (acceptance record)` under `--strict-integrity` | those lines stay, one per finding |
| `tests/test_baseline_snapshot.py` (three strict-integrity runs; the arming test) | the record's message, `LANDED`, the ledger's name and `integrity=1` in the output; the source line `findings.integrity += findings.snapshot_findings` | the message still prints, once; the counter is unchanged; the wiring line stays |
| `tests/test_snapshot_readers.py` | `FINDING \(integrity\): (\S+ \S+ has no \w+ cell)`, `integrity=3` | ordinary integrity findings (missing cells), printed as before |
| `tests/test_stakeholders.py`, `tests/test_assumptions_registry.py` | the `FINDING` prefix and `FINDING (integrity)` with a stakeholder, assumption or surrogate needle | ordinary integrity findings; no planted record |
| `tests/test_observation_writer.py` | every line naming a planted observation record starts `FINDING` | observation records are ordinary integrity findings |
| `tests/test_constrains.py`, `tests/test_trace_interfaces.py` | the exact list of `FINDING` lines (`FINDING (interface)`) | no record planted; the interface class is untouched |
| `tests/test_trace.py` (the orphan cut), `tests/test_trace_golden.py` (three goldens), `tests/test_external_frame.py`, `tests/test_frame_system.py`, `tests/test_trace_rules.py`, `tests/test_trace_hats_driven.py`, `tests/test_retire.py`, `tests/test_trajectory_staged.py` | other classes' labels, the orphan cut's count, the summary's counters, byte-identical goldens | no record finding on their trees (no golden holds one) |

**Scripts, the harness and the hooks: none parses the label.** `check.py`
runs both traceability steps and the registry-integrity step for their exit
codes and relays the output whole; the shipped and meta-repo pre-commit
hooks reach the check through check.py's steps; `bootstrap.py` runs it to
write the report; `trunk_step.py` runs the acceptance writer; no shipped
script, hook or CI file matches `FINDING`, the class names or `integrity=`
in its output. (The coordinator recipe's "`trace.py --strict` reads
`integrity=0`" reads the summary counter, unchanged.)

**The dashboard and generated views: none reads the output.**
`gen_trajectory.py` and its renderers read the registries.

**Docs and skills: none describes the echo.** `PROCESS.md`, `ADOPTING.md`,
`docs/registry-machinery-reference.md`, `docs/enforcement-audit.md` and the
skills name neither label for the record; `RESYNC_PACK.md`'s two entries
quoting the labels (the stakeholder status entry's `FINDING (integrity)`,
WI-1077's `FINDING (acceptance record)` on non-gating runs) stay true.

**Records, left as written** (they say what the check printed then):
WI-1077's closed spec, plan and log fragment, WI-1075's log fragment,
`docs/log.md`, the queue-drill handoff, the OI-64 checker-uniformity plan,
one review record and `docs/decisions-for-review-2026-08-31.md`.

## 4. The tests, red first

**The census (TC-613), tightened; no new census test.** `labels_on` returns
the label of each line carrying the fragment as a list in output order
(today a set, which cannot see a finding printed twice under one label, nor
count lines). `Promoted.gated` becomes the one label a gated finding's line
carries (`FINDING (<class>)`), and the record's entry drops `FINDING
(integrity)`; its comment ("the integrity class prints it again under its
own name") becomes the reason it does not. The driven matrix (each class
alone under the eight argument sets) and the in-process pin (the three
together, bare, `--strict-integrity` and `--strict`) compare against a
one-element list: `[gated]` when a flag in the set promotes the class,
`["WARNING (advisory)"]` otherwise. So every run holds each finding to one
line, gated or not. Red today: the matrix's `[acceptance record]` case at
check.py's traceability step, and the pin at `--strict-integrity` (M5:
`assert ['FINDING (ac... (integrity)'] == ['FINDING (ac...ance record)']`).
The two other classes' cells are green before and after. The census module
stays in the smoke tier and the driven module in `SLOW_MODULES`; no shared
census function (`plant`, `run_checker`, the other driven tests) changes.

**`tests/test_trace.py` (TC-001), two new tests.** In process, through the
check's entry point with git discovery fenced at the tree (the census pin's
pattern), reusing the census module's one-fault ledger, watermark and
planting helper rather than restating them:

| Test | Tree and runs | Asserts | Red today? |
|---|---|---|---|
| `test_an_acceptance_record_finding_prints_once_under_its_own_class[<3 sets>]` | the faulty ledger and no watermark; `--strict-integrity`, `--strict`, `--strict --strict-integrity` | exit 1; the record's message on exactly one line, labelled `FINDING (acceptance record)`; the missing watermark's on exactly one, labelled `FINDING (integrity)`; the summary carries `integrity=2` and `acceptance-record=1` | red under all three (the record's message on two lines) |
| `test_the_integrity_cut_counts_only_what_it_leaves_unprinted` | the kit's watermark less eleven marks, and the faulty ledger; `--strict-integrity` | exit 1; ten `FINDING (integrity)` lines, none the record's; `... +1 more integrity finding(s) in the report`; the record's one line labelled `FINDING (acceptance record)`; `integrity=12` | red (`+2 more`) |

The summary and exit assertions are pins (green before and after): the
counts and the exit code do not move. The first test's ordinary integrity
finding is Done-when 1's "every other integrity finding still prints as
`FINDING (integrity)`", in the same run as the record's. The two-flag set
lives here, not in the census's `TRACE_RUNS`, which lists the sets the
harness and the documented commands pass (the census's absent-input case
runs all of them).

**Tiers.** `tests/test_trace.py` is in `SLOW_MODULES` already, so the smoke
tier stays at 4,070 of `max-tests = 4235` (M6): no new module, no
`SLOW_MODULES` change, no re-stamp. The trace family's in-process pin for
the rule is the census's smoke-tier pin, which holds the record to one line
under `--strict-integrity` and `--strict`. The two new tests run `trace.main`
four times on two small trees.

**Order.** The census edits and the two new tests, run red against today's
`trace.py`; then the printer; then the size re-stamp.

## 5. The rows (Done-when 3)

Searched: every row of the SR, LLR, TC and interface registries for `FINDING
(`, either label, "failure label", "gate word", "acceptance record",
"integrity class", "integrity floor", "integrity finding", "label",
"prints", "printed", "console", "stdout", "summary line", "cut", "capped",
"once", "twice" and "echo", and every row naming the traceability check or
its output. No row names either label. Three state the output this change
touches; each stays true without an edit.

- **LLR-516** (`Accepted`): "a finding of such a class carries no failure
  label and leaves the exit at 0 when no flag in the set promotes its class,
  and carries one and fails the run when one does". Under its gating flags
  the record's finding carried two failure labels today; after the change it
  carries one. The row already states the obligation the echo broke, as
  WI-1077 found for the gate word (its D8), and the tightened census (section
  4) now holds "carries one" as one line.
- **TC-613** (`Accepted`): "carries one and exits 1 under a set with one",
  the same clause, held by the same tests; its method (the matrix, the pin,
  the census) is unchanged, and its evidence names the two census modules
  whole.
- **LLR-001** (`Accepted`): "under a strict flag, the findings that flag
  fails on as lines naming their class, the orphan, integrity and status
  classes cut at ten lines each with one line counting the rest the report
  lists; its last line is one summary counting each tier's rows, the orphans
  and the integrity findings." After the change each gated finding is one
  line naming its class (the record's its own), the integrity class is cut
  at ten lines with one line counting the rest the report lists (the
  findings the console did not print), and the summary counts the integrity
  findings, the record's among them. TC-001's evidence names
  `tests/test_trace.py` whole, so the two new tests are TC-001's without an
  edit to its cells.

Stay true untouched: LLR-002, IF-042 and IF-145 (exit codes, unchanged);
IF-001 ("orphan, integrity, status and advisory findings, printed whole for
the harness to relay", no label named); IF-144 (the severity protocol); and
the record's rows (SR-140, LLR-173, LLR-178, LLR-534, IF-220 "reports it on
the always-on integrity floor"), which state that the record's findings join
the integrity floor and gate it, still true. No row amended, so no act is
owed (decision D4).

**The alternative, if the coordinator wants "once" stated outright** (two
re-acceptance acts). Written under the three row rules: no code name (the
check, its flags and the harness are contract vocabulary); every clause
driven by a test TC-613 names (the matrix and the pin, which assert one line
per finding under every argument set); within SR-006 (a reader of the
step's output can tell the findings that failed the gate, one line each) and
TC-613 within LLR-516; every clause kept.

- LLR-516 `detail`, in the sentence starting "The traceability check's
  planted findings", the clause "under each argument set the harness passes,
  a finding of such a class carries no failure label and leaves the exit at 0
  when no flag in the set promotes its class, and carries one and fails the
  run when one does," becomes: "under each argument set the harness passes,
  a finding of such a class is printed once, carrying no failure label and
  leaving the exit at 0 when no flag in the set promotes its class, and
  carrying one and failing the run when one does,". The rest of the detail is
  unchanged.
- TC-613 `expected`, the clause "each of the traceability check's promoted
  classes carries no failure label and exits 0 under an argument set with no
  flag promoting it, and carries one and exits 1 under a set with one"
  becomes: "each finding of the traceability check's promoted classes is
  printed once, carrying no failure label and exiting 0 under an argument set
  with no flag promoting its class, and carrying one and exiting 1 under a set
  with one". `method` and `evidence` unchanged.

## 6. The RESYNC entry (Done-when 3)

`trace.py` ships, so `project-trajectory/RESYNC_PACK.md` gains, after the
last entry:

> ### The traceability check prints an acceptance-record finding once, under its own class [since b912c3250]
>
> *(Anchored at the preceding commit: the change lands in the commits after it.)*
>
> **What changed.** On a run carrying `--strict`, `--strict-integrity` or
> both, `scripts/trace.py` printed each acceptance-record finding twice: as
> `FINDING (acceptance record): <message>`, and again, with the same message,
> as `FINDING (integrity): <message>`, because the record's findings count in
> the integrity class. The second line is gone: the finding prints once, as
> `FINDING (acceptance record): <message>`. The integrity class still counts
> it, so the summary line's `integrity=` and `acceptance-record=` counters,
> the exit code and what each flag gates are unchanged, and
> `docs/test/report.md` still lists it under Integrity. Every other integrity
> finding still prints as `FINDING (integrity)`. The integrity lines' cut
> line, `... +N more integrity finding(s) in the report`, now counts only the
> integrity findings the run left unprinted, so it no longer counts an
> acceptance-record finding printed above it. A run with neither flag is
> unchanged.
>
> **What to do.** Nothing, unless a script or test of yours reads
> `trace.py`'s output. One that matched an acceptance-record message after
> `FINDING (integrity): ` finds it after `FINDING (acceptance record): `
> now. One that counted `FINDING (integrity)` lines finds one fewer for each
> acceptance-record finding: count the `FINDING (acceptance record)` lines
> too, or read the summary line's `integrity=` counter.
>
> **Kit-owned files — overwrite:** `scripts/trace.py`.
>
> **Project-owned files — edit:** none.

Checked at the build with `scripts/check_resync.py`.

## 7. The code change (`project-trajectory/scripts/trace.py`)

- A helper beside `_print_gating`, `_less(items, printed)`: `items` without
  one occurrence of each entry of `printed`, order kept (one loop, one
  conditional; cognitive 4).
- `_print_gating` computes the integrity list it prints once, as
  `findings.integrity` less `findings.snapshot_findings`, and uses it in both
  branches (`--strict`'s eleven classes and `--strict-integrity`'s one). Its
  docstring gains the reason: the record's findings count in the integrity
  class and print under their own class in `_print_flag_gated`, so one line
  per finding.
- `_print_flag_gated`'s docstring loses "(and the gating printer then
  repeats it under that name)", which becomes "(where it counts, and is
  printed only here)"; the `Findings.snapshot_findings` comment gains that
  the console prints it once, under its own name.
- Untouched: `exit_code`, `render_console`, `_print_flag_gated`'s code,
  `main` (the wiring line included), `render_report`.

Re-stamp in the same commit, with its reason: `trace.py`'s exact entry in
`tests/test_module_size_ratchet.py` (3,869 to about 3,879, the final figure
measured at the build). No complexity re-stamp (M7). The size ratchet file
is the one other file the change touches outside the tests above.

## 8. Close-out, the tests run at the build, acts owed

**Run at the build** (builder rule 5), 71 modules once deduplicated: the 50
test modules that import `trace`, the 28 that `trace.py --tests-for trace`
lists (21 in both), section 3's reader modules, the two census modules
(TC-613's tests), `tests/test_trace.py` (TC-001's), and
`tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
`tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py`,
`tests/test_smoke_budget.py`, `tests/test_smoke_tier.py` and
`tests/test_check_resync.py`. Then `trace.py --root . --strict`,
`check_trajectory.py --root . --strict`, `check_complexity.py --root .
--mode enforce`, and `run_menu.py smoke` once at the end. The set runs in the
background, `-n 6`, `--basetemp` under `D:/rt1083`.

**Close-out** per the brief: the spec's `## Deliverable` before `## Context`,
the Done-when boxes ticked, the spec moved with `spec_move.py` and its
`specref` cleared, `check_docs.py --root .`, the log fragment
`docs/log.d/WI-1083-trace-integrity-echo.md`. No registry changes, so no
`trunk_step.py --regen` is owed unless one does.

**Acts owed to automated adjudication: none** under decision D4 (no row
amended, no row minted). Under D4's alternative: LLR-516 (`detail`) and
TC-613 (`expected`), each an `Accepted` row amended in text, each owed a
re-acceptance. No decisions record (`docs/decisions/maint-wi-1083.toml`):
the choice is the filing's, and LLR-516 and LLR-001 state the rest.

## 9. Decisions for the coordinator

- **D1. Where the line goes.** The gating printer prints the integrity class
  less the acceptance record's findings (one occurrence each); the joined
  list, `exit_code`, the summary, the report and `_print_flag_gated` are
  untouched. Not taken: un-joining the record in `main` (three surfaces, and
  the arming test's wiring assertion breaks), or printing the record only
  as an integrity finding (against the filing's choice).
- **D2. The cut line counts only what the console left unprinted**: `+1
  more` where today reads `+2 more` (M3), since the record's findings leave
  the list before the cut; LLR-001's "one line counting the rest the report
  lists" read as the findings not printed, and held by the new cut test and
  the RESYNC entry. The alternative, a count over the whole class, needs code
  of its own and prints `+1 more` over a finding already printed.
- **D3. No other class is affected**: the acceptance record is the only class
  that reaches the gating printer as another class's finding (section 1),
  the coverage and repeat checks included.
- **D4. No row amended, no act owed**: LLR-516's "carries one" and LLR-001's
  "lines naming their class" already state the obligation; the fix meets
  them and the tightened census holds them. The alternative, "printed once"
  stated outright in LLR-516's `detail` and TC-613's `expected`, is written
  in full in section 5 and owes two re-acceptances.
- **D5. The tests**: the census tightened in place (lists, not sets; one
  gated label per class), no new census test; two new tests in
  `tests/test_trace.py` under TC-001 (slow tier, in process, reusing the
  census's plant), the two-flag set among their runs. The smoke tier is
  unchanged at 4,070 of 4,235; no `SLOW_MODULES` change.
- **D6. No id minted, no decisions record.**
- **D7. The size ratchet** re-stamped for `trace.py` (about +10, measured at
  the build), with its reason; the complexity census unchanged.
- **D8. The RESYNC entry** as section 6, anchored `[since b912c3250]`.
