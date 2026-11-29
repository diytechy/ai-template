+++
id = "WI-1083"
title = "A gated acceptance-record finding prints once under its own class, not again as an integrity finding"
workstream = "process"
specref = "docs/archive/work/complete/WI-1077-trace-gate-word-advisory.md"
sr_refs = ["SR-006"]
needs = ["WI-1077"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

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

- [ ] On a run carrying `--strict`, `--strict-integrity` or both, each
      acceptance-record finding prints exactly one line, `FINDING (acceptance record)`
      followed by its message, and no `FINDING (integrity)` line repeats
      it; every other integrity finding still prints as `FINDING
      (integrity)`. The summary line's counts and the exit code are
      unchanged. Red first against today's two lines.
- [ ] On runs that do not gate the class, its output is as WI-1077 left it.
- [ ] Every reader of the traceability check's output that matches the
      integrity label (tests, the harness, the dashboard, scripts that
      parse it) is found and kept working. The rows that state this
      output (LLR-516, and any design or test-case row naming either label)
      stay true, amended in text only under the row rules; every act owed
      is listed for automated adjudication. A RESYNC entry names the change
      for an adopter who parses the output.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
