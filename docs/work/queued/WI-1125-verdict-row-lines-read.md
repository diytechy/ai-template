+++
id = "WI-1125"
title = "A sitting's verdict whose row lines the act cannot read is refused, not recorded as a verdict that authorizes nothing"
workstream = "process"
sr_refs = []
needs = []
specref = "docs/archive/work/complete/WI-1123-adjudicate-33rd-sitting.md"
buildtier = "medium"
safety_class = "gate"
priority = 6
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator, from the
thirty-third sitting (WI-1123; its Deliverable is the specref). The first
session's verdict accepted both rows it was shown and ended with
`OUTCOME: ACCEPT rows=2`, but wrote its row lines as `- ACCEPT SR-252`, not
the brief's `- [ACCEPT] SR-252`. The verdict check (`verdict_refusal`)
passed it: it checks the file, the machine line and its counters. The
act's row reader reads only the bracketed tags, so the derived act said
the verdict "authorizes none". Nothing was wrongly accepted (the gap fails
toward no act), but the sitting was spent and nothing said why until the
act came back empty; a second session was needed.

**The gap.** The verdict check and the act read a verdict two ways. A
verdict whose machine line says it ruled N rows, but whose row lines the
row reader reads as fewer (or none), is accepted as evidence of a
judgement the act cannot see.

## Trust

PROCESS.md §3, "When a guard is owed". The verdict check decides whether a
sitting's output is evidence; the act is authority over the registries.

- **Producer.** The adjudicator session writes the verdict; the
  coordinator writes it verbatim at its reserved path.
- **Every input state (fail closed).** A verdict whose row lines the row
  reader reads for every row the sitting adjudicated, each once: passes as
  today. A row line in a form the reader does not read (a missing bracket,
  a lower-case tag, a tag the kind does not declare): refused, naming the
  line. A machine-line counter that disagrees with the rows the reader
  read: refused, naming both counts. An adjudicated row the verdict rules
  on nowhere: refused, naming it. A row ruled that the sitting did not
  adjudicate: the plan says whether that is refused.
- **Consumers.** The verdict check (`adjudicate_brief.verdict_refusal`,
  through the sitting parser `kitlib/sitting.py`) and the row reader
  (`kitlib/verdict.py` `row_rulings`): one reading of row lines for both.

## Scope answers

- **S1.** One deliverable: the verdict check reads row lines with the act's
  reader and refuses a verdict whose rows it cannot read.
- **S2.** The check's refusal widens; nothing it refused passes.
- **S3.** Every sitting kind (amendment, first acceptance, combined, and
  the dispute brief if it has row lines), against the Trust section's
  states.
- **S4.** `planmode = "single"`: which kinds' counters mean what, and the
  combined brief's per-kind parts, need reading before the build.
- **S5.** The rows: the plan finds the design row and case that state the
  verdict check (under SR-146 or SR-232) and amends them, or argues a new
  one (ids at launch). A RESYNC entry for the shipped check's wider
  refusal.
- **S6.** No dependency.

## Done-when

- [ ] A verdict whose row lines the act's reader cannot read, or reads for
      fewer rows than the machine line counts, is refused by the verdict
      check, naming the line or the counts; every other verdict passes as
      before.
- [ ] One reading of row lines serves the check and the act.
- [ ] Every Trust state has a test that fails on a one-line breakage.
- [ ] The rows amended or added, owed to a sitting; a RESYNC entry;
      `trace.py --strict` and `check_trajectory.py --strict` pass.
