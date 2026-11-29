+++
id = "WI-1083"
title = "A gated acceptance-record finding prints once under its own class, not again as an integrity finding"
workstream = "process"
specref = ""
sr_refs = ["SR-006"]
needs = ["WI-1077"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1083`, cut from `refactor_again`
at `b912c3250`, with the commit hooks on, under the plan
[`docs/plans/WI-1083/plan.md`](../../../plans/WI-1083/plan.md) (revision 1).
The coordinator approved it on 2026-11-28 before any build: D1 to D8
confirmed as proposed, no row amended under D4, the size ratchet re-stamped
with its measured figure and reason under D7. No row's status moved, no
snapshot was taken, and no id was minted. No decisions record: the choice was settled
at filing, and LLR-516 and LLR-001 state the rest.

- `b3d09366b`: the plan.
- `ff0fa3dcb`: the build: the tightened census, the two new tests, the
  printer, the size re-stamp, the RESYNC entry and the plan's approval line.
- The commit after it: this close-out.

**1. One line per acceptance-record finding (Done-when 1).** The second line
came from the gating printer: `main` joins the record's findings to the
integrity class (so both strict flags gate them, the summary's `integrity=`
counts them and the report lists them under Integrity), and the gating
printer printed that class whole as `FINDING (integrity)`, beside the
record's own line from `_print_flag_gated`. Measured on the base, on a tree
holding only the kit's watermark and a one-fault act ledger: `--strict`,
`--strict-integrity` and both together each printed `FINDING (acceptance
record): docs/archive/last_accepted/acts.toml: act entry 1: `seq` must be a
positive integer, got 0 — the act ledger is refused whole until it is fixed`
and the same message again as `FINDING (integrity)`, summary `integrity=1
... acceptance-record=1`, exit 1. In `project-trajectory/scripts/trace.py`
the gating printer `_print_gating` now prints the integrity class less the
record's findings, one occurrence of each (the new nine-line helper `_less`,
exact by count), in both its branches; `_print_flag_gated` prints the record
under its own label on exactly the runs the gating printer prints, so every
gated record finding keeps one `FINDING (acceptance record)` line on every
argument set carrying `--strict`, `--strict-integrity` or both.
`findings.integrity`, `exit_code`, the summary line, `render_report` and
`main` (its wiring line included) are untouched, so the summary's counts, the
exit code and what each flag gates did not move. Every other integrity
finding still prints as `FINDING (integrity)`. The integrity class's cut line
now counts only the integrity findings the run left unprinted (D2: `+1 more`
where the base printed `+2 more` over eleven ordinary findings and the
record's). No other class reaches the gating printer as another class's
finding (the plan's section 1), so no other class changed. The two
printers' docstrings and the `Findings.snapshot_findings` comment say so.
`trace.py` went from 3,869 to 3,879 source lines, a reviewed re-stamp whose
reason is in `tests/test_module_size_ratchet.py`; the complexity census is
unchanged. The kit's own spine has no acceptance-record finding, so this
repository's output did not move.

**2. Runs that do not gate the class (Done-when 2).** The change is confined
to the gating printer, which prints nothing on a run carrying neither strict
flag; the advisory loop, `_print_flag_gated`, the count lines and the summary
are untouched. So the bare run, `--strict-schema`, `--html` and every other
argument set without either flag print as WI-1077 left them: the plan
measured them byte-identical on three trees, and the census matrix's
non-gating cells are green before and after.

**3. Readers, rows and the RESYNC entry (Done-when 3).** Readers (the plan's
section 3): 17 tracked files hold one of the two labels. One reader held the
echo as expected output and changed: the census (`tests/test_checker_census.py`'s
`TRACE_PROMOTED` and `labels_on`, and the driven matrix). Every other reader
ran green unedited: the record's reader in `tests/test_migrate_vocabulary_record.py`
(`FINDING (acceptance record)` lines, still one per finding), the
strict-integrity runs and the arming test in `tests/test_baseline_snapshot.py`
(the record's message, `integrity=1`, the wiring line), and the readers of
other integrity findings, other classes, the cut count, the summary and the
goldens. No script, hook, CI file, dashboard view, generated page or skill
parses either label; the records are left as written. Rows: none amended
(D4). LLR-516's "carries one" and TC-613's same clause already state the
obligation the echo broke (under its flags the record's finding carried two
failure labels), and the tightened census now holds it as one line; LLR-001's
"the findings that flag fails on as lines naming their class, the orphan,
integrity and status classes cut at ten lines each with one line counting the
rest the report lists; its last line is one summary counting each tier's
rows, the orphans and the integrity findings" stays true, and the two new
tests are TC-001's (its evidence names `tests/test_trace.py` whole, so no
cell moved). No row names either label; LLR-002, IF-001, IF-042, IF-144,
IF-145 and the record's rows (SR-140, LLR-173, LLR-178, LLR-534, IF-220) stay
true untouched. `project-trajectory/RESYNC_PACK.md` gains "The traceability
check prints an acceptance-record finding once, under its own class [since
b912c3250]", for an adopter who parses the output; `scripts/check_resync.py`:
`check_resync: OK, 1 shipped path(s) changed; entry anchored at
b912c3250ee7c974ddf26790132f0f0adc1da45f`.

**The tests** (each module's own TC tag). Census (TC-613): `labels_on`
returns one label per line carrying a fragment, as a list (a set could not
see a finding printed twice), and each promoted class has one gated label,
the record's echo gone from `TRACE_PROMOTED`; the driven matrix and the
in-process pin compare against a one-element list. No new census test.
`tests/test_trace.py` (TC-001), two new tests, in process with git
discovery fenced at the tree, on the census's ledger, watermark and planting
helper: `test_an_acceptance_record_finding_prints_once_under_its_own_class[strict-integrity|strict|both]`
(the record beside a missing watermark: one `FINDING (acceptance record)`
line, one `FINDING (integrity)` line, `integrity=2` and `acceptance-record=1`,
exit 1) and `test_the_integrity_cut_counts_only_what_it_leaves_unprinted`
(eleven ordinary integrity findings and the record's: ten integrity lines,
none the record's, `... +1 more integrity finding(s) in the report`, the
record's one line, `integrity=12`, exit 1). `tests/test_trace.py` is in
`SLOW_MODULES` already, so the smoke tier's membership did not change.

**Red first**, on `b3d09366b` plus the uncommitted test edits, before any
code change: `6 failed, 43 passed in 22.72s`:

> `test_the_traceability_check_labels_by_flag_in_process`: at
> `['--strict-integrity']`, `'acceptance record'`, `assert ['FINDING (ac...
> (integrity)'] == ['FINDING (ac...ance record)']`, "Left contains one more
> item: 'FINDING (integrity)'".
>
> `test_the_traceability_check_labels_a_class_by_the_flags_that_promote_it[acceptance record]`:
> at `['--strict', '--no-placeholders', '--html']`, "At index 1 diff:
> ['FINDING (acceptance record)', 'FINDING (integrity)'] != ['FINDING
> (acceptance record)']".
>
> `test_an_acceptance_record_finding_prints_once_under_its_own_class`, under
> each of its three argument sets: the same index-1 diff.
>
> `test_the_integrity_cut_counts_only_what_it_leaves_unprinted`: `assert '...
> +1 more integrity finding(s) in the report' in [...]` (the base printed
> `+2 more`).

After the printer: `49 passed in 25.63s`.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1083/pt/red|green tests/test_checker_census.py tests/test_checker_census_driven.py tests/test_trace.py::test_an_acceptance_record_finding_prints_once_under_its_own_class tests/test_trace.py::test_the_integrity_cut_counts_only_what_it_leaves_unprinted" rev="b3d09366b plus the uncommitted test edits (red), then the printer (ff0fa3dcb's tree), 2026-11-28" -->

**4. The strict checks and the importers (Done-when 4).** Run on the build
tree (builder rule 5), the plan's 71 modules (the 50 test modules importing
`trace`, the 28 that `trace.py --tests-for trace` lists, 21 in both, the
reader modules, the two census modules, `tests/test_trace.py`,
`test_import_layers.py`, `test_module_size_ratchet.py`,
`test_complexity_ratchet.py`, `test_dogfood_sync.py`, `test_smoke_budget.py`,
`test_smoke_tier.py`, `test_check_resync.py`, deduplicated): `2492 passed, 2
skipped, 16 warnings in 4051.49s (1:07:31)`. `trace.py --root . --strict`:
exit 0, `orphans=0 integrity=0`, no `FINDING` line. `check_trajectory.py
--root . --strict`: `clean (1086 work item(s), 958 done (88%), 37 cancelled,
graph acyclic)`. `check_complexity.py --root . --mode enforce`: `OK - 165
row(s) over 15, unchanged from baseline.` On the close-out tree,
`run_menu.py smoke`: exit 0, `4067 passed, 3 skipped, 16 warnings in 127.08s
(0:02:07)` (4,070 run, as the plan's M6 counted, of `max-tests = 4235`; CPU
681.5 s over 540, reported only). The unfiltered suite is the coordinator's,
before the merge.

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1083/pt/set71 <the 71 modules>; python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict; python project-trajectory/scripts/check_complexity.py --root . --mode enforce; python project-trajectory/scripts/run_menu.py smoke" rev="ff0fa3dcb's tree (modules, 2026-11-28 to 2026-11-29; trace, trajectory, complexity, 2026-11-28) and the close-out tree (smoke, 2026-11-29)" -->

**Deviations from the plan.** None. `trace.py` grew by 10 source lines, as
the prototype measured, and the tests are the plan's, under the names it
gave them.

**Acts owed to automated adjudication: none.** No row is amended (D4), no row
is minted, and no routed traced change is made to an `Accepted` row.

**Review round 1** (over `b912c3250..86d539f89`): OpenAI Sol
(`gpt-6.1-sol`, low, via `codex exec`) `VERDICT: APPROVE findings=0`;
Gemini Hydrogen (prose) `VERDICT: APPROVE findings=0`.

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1077's Deliverable ("Found, not fixed", its D3; the specref).

Under `--strict-integrity`, which gates the acceptance record because its
findings join the integrity class, each acceptance-record finding the
traceability check reports prints twice: once as `FINDING (acceptance
record)` and once as `FINDING (integrity)` from the gating printer.
`--strict` gates the class too; whether it prints the same pair was not
measured, and the build says. Measured at `5441618d7` on a tree outside any
repository holding only the kit's watermark and an act ledger whose one
entry has `seq = 0`: `trace.py --strict-integrity` printed both lines with
the same message (``act entry 1: `seq` must be a positive integer, got 0
...``), the summary `integrity=1 ... acceptance-record=1`, exit 1.

A reader counting failure lines counts one finding twice, and an adopter's
script matching either label sees it. WI-1077 left it: its rows were about
the label on runs that do not gate the class, and this is the printing on
runs that do.

**Choice settled at filing.** The finding prints once, under its own
class, `FINDING (acceptance record)`, since the class tells the reader
which record to fix; the integrity class still counts it, so the summary's
counts, the exit code and what each flag gates are unchanged. Only the
duplicate line goes.

**Coverage bound** (critique, 2026-11-28; PROCESS.md §6, "Review threat
model"): a run gates the acceptance record when its arguments carry
`--strict`, `--strict-integrity`, or both; every other argument set the
harness, the hook or the documented commands pass keeps WI-1077's output.
The promise covers acceptance records a supported workflow writes and the
kit's own routes; a hand-edited record is outside it beyond printing each
finding once.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1083.md`): `planmode` is
`single`.

## Done-when

- [x] On a run carrying `--strict`, `--strict-integrity` or both, each
      acceptance-record finding prints exactly one line, `FINDING (acceptance record)`
      followed by its message, and no `FINDING (integrity)` line repeats
      it; every other integrity finding still prints as `FINDING
      (integrity)`. The summary line's counts and the exit code are
      unchanged. Red first against today's two lines.
- [x] On runs that do not gate the class, its output is as WI-1077 left it.
- [x] Every reader of the traceability check's output that matches the
      integrity label (tests, the harness, the dashboard, scripts that
      parse it) is found and kept working. The rows that state this
      output (LLR-516, and any design or test-case row naming either label)
      stay true, amended in text only under the row rules; every act owed
      is listed for automated adjudication. A RESYNC entry names the change
      for an adopter who parses the output.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
