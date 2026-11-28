+++
id = "WI-1077"
title = "The traceability check labels a finding it does not gate as advisory, never with its gate word on a run that exits 0"
workstream = "process"
specref = "docs/archive/work/complete/WI-1075-checker-protocol-census.md"
sr_refs = ["SR-006"]
needs = ["WI-1075"]
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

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

- [ ] Without the flag that gates it, each of the three classes prints with
      the checker's advisory label (as its other advisory classes do), and
      with that flag it prints `FINDING (<class>)` and fails the run as
      today; no other class's output or exit changes.
- [ ] WI-1075's census drives it: the traceability check's advisory case
      plants a finding of these classes, and the census counts the
      checker's gate word as a failure label on an exit-0 run, red first
      against today's output.
- [ ] Every reader of the traceability check's output that matches the old
      label (tests, the harness, the dashboard, scripts that parse it) is
      found and kept working; the rows that state these classes' output
      (LLR-516, and any design or test-case row naming the label) stay true,
      amended in text only under the row rules, and a RESYNC entry names
      the label change for an adopter who parses it.
