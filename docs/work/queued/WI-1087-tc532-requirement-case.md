+++
id = "WI-1087"
title = "TC-532 drives the repeat check where a verified system requirement already constrains the named interface"
workstream = "verification"
specref = "docs/reviews/wi-1086-adjudicate-thirteenth-sitting/001-ADJUDICATE-79a77f3.md"
sr_refs = ["SR-157"]
needs = ["WI-1086"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from the
thirteenth sitting's RETURN of TC-532 (WI-1086; its verdict is the
specref, and its `## Dispositions` draft is carried here; the sitting ran
on trunk, so the coordinator files its follow-up rather than leaving a
draft block for intake).

TC-532 (`Drafted`, F-4) is the repeat check's test case: a test case's
interface name that every row it verifies already constrains is a finding
under the strict check. LLR-422 (`Accepted` at the same sitting) states
the rule for design rows and system requirements alike: the name is
reported when it repeats every design row and system requirement the case
verifies. TC-532's cases cover two constraining design rows, a
constraining beside a non-constraining design row, and a constraining
design row beside a system requirement that constrains nothing; no case
has a verified system requirement whose constrains cell includes the
named interface. So an implementation that never reads a requirement's
constrains cell passes every case, and the requirement half of LLR-422
goes undriven.

**Choice settled at filing.** One positive case is added: a test case
naming an interface that a verified system requirement constrains, alone
and beside a constraining design row, reported naming the case, the
interface and the rows, and failing the strict check. Nothing in the check
changes; this row corrects a test case and adds the test that drives its
missing half. `planmode` is `none`: the change is one test and one test
case's text, over a rule LLR-422 already states and the code already
enforces (read at `b912c3250`: the repeat check builds its table of
constrained interfaces from the requirements' and the design rows'
constrains cells alike, so a verified requirement's cell is read; only the
test is missing). If the new test nonetheless fails on unchanged code, the
build stops and reports, since the row would then owe a code change.

**One deliverable** (critique, 2026-11-28): the test and the test case's
text land together in one commit, the test first, shown red against a
deliberate breakage that ignores a requirement's constrains cell.

Critiqued 2026-11-28 (GPT-6 Luna, standing in for Sol, and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1087.md`): `planmode` is
`none`.

## Done-when

- [ ] TC-532's `method` and `expected` state a positive case where a test
      case names an interface already constrained by a verified system
      requirement (alone, and beside a constraining design row), asserting
      the repeated name is reported naming the case, the interface and the
      rows, and fails the strict check; TC-532 states nothing LLR-422 and
      SR-157 do not.
- [ ] A test TC-532 names drives that case, shown to fail against an
      implementation that ignores a system requirement's constrains cell
      (a deliberate breakage, restored).
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; TC-532
      is listed in the Deliverable as owed a first acceptance.
