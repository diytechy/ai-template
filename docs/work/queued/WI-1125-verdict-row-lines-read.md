+++
id = "WI-1125"
title = "A sitting's verdict whose row lines the act cannot read is refused, not recorded as a verdict that authorizes nothing"
workstream = "process"
sr_refs = ["SR-232"]
needs = []
specref = "docs/archive/work/complete/WI-1123-adjudicate-33rd-sitting.md"
buildtier = "medium"
safety_class = "gate"
priority = 6
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator, from the
thirty-third sitting (WI-1123; its Deliverable is the specref). The first
session's verdict accepted both rows it was shown and ended with
`OUTCOME: ACCEPT rows=2`, but wrote its row lines as `- ACCEPT SR-252`, not
the brief's `- [ACCEPT] SR-252`. The verdict check (`verdict_refusal`,
through the sitting parser) passed it: it checks the file, the machine
line and its counters. The act's row reader reads only the bracketed tags,
so the derived act said the verdict "authorizes none". Nothing was wrongly
accepted (the gap fails toward no act), but the sitting was spent and
nothing said why until the act came back empty; a second session was
needed.

**The gap.** The verdict check and the act read a verdict two ways: the
check trusts the machine line's row count, the act reads the row lines. A
verdict whose machine line counts N rows while the row reader reads fewer
is accepted as evidence of a judgement the act cannot see.

The scope critique (2026-12-07,
`docs/reviews/2026-12-07-scope-critiques/WI-1125.md`) asked that every
input state be settled before the build. They are, below, by one closed
rule: the count, read the act's way.

## Trust

PROCESS.md §3, "When a guard is owed". The verdict check decides whether a
sitting's output is evidence; the act is authority over the registries.

- **Bound** (PROCESS.md §6): verdicts an adjudicator session writes for a
  composed brief and the coordinator writes verbatim at the reserved path,
  for the amendment, first-acceptance and combined briefs. The dispute
  brief is out of scope: it has its own parser and no row lines of this
  kind. A hand-edited verdict is outside the bound.
- **The rule (one, closed).** In each kind's part of a verdict (the whole
  file for a single-kind brief, each `## <kind>` part for a combined one),
  the number of distinct row ids the act's own row reader reads must equal
  the `rows=N` counter on that part's machine line. Otherwise the verdict
  is refused, naming the part, both counts and, when the reader read none,
  that no row line is in the brief's tag form.
- **Every input state.**
  - Row lines in the brief's form, one per row, matching the counter:
    passes, as today.
  - Row lines in another form (a missing bracket, a lower-case tag): the
    reader reads fewer rows than the counter, so the verdict is refused.
    No free-text detection of "malformed" lines: the count is the check.
  - A row ruled on two lines: counted once (distinct ids), and its ruling
    resolved as today by the kind's fail-toward rule.
  - A counter that disagrees with the rows read, either way: refused.
  - A row the sitting did not adjudicate, or an adjudicated row ruled
    nowhere: out of scope here (it needs the sitting's adjudicated row ids
    as a new input); named in the Deliverable for a later row.
- **Consumers.** The verdict check (`adjudicate_brief.verdict_refusal`)
  through the sitting parser (`kitlib/sitting.py`), which calls the row
  reader (`kitlib/verdict.py` `row_rulings`): all three in CMP-008, so no
  new seam crosses a component.

## Scope answers

- **S1.** One deliverable: the counter check above.
- **S2.** The check's refusal widens; nothing it refused passes.
- **S3.** The amendment, first-acceptance and combined briefs, by the one
  rule; the dispute brief excluded (its own parser).
- **S4.** `planmode = "none"`: one closed rule over existing readers.
- **S5.** No new component, interface or cross-component seam. LLR-310
  (the combined sitting's composition and validation, which the sitting
  parser implements) and the test case that verifies it are amended, text
  only, owed to a sitting; if the builder finds the clause belongs to
  another row, it says which and why. A RESYNC entry for the shipped
  check's wider refusal.
- **S6.** No dependency.

## Done-when

- [ ] A verdict part whose row reader reads a different number of distinct
      rows than its machine line's counter is refused by the verdict
      check, naming the part and both counts (and, when none was read, the
      tag form); every verdict whose counts agree passes as before.
- [ ] The check reads rows with the act's reader, not a second parser.
- [ ] Tests: the bracketless verdict of the thirty-third sitting's first
      session refused; a matching verdict passed; a counter too high and
      one too low refused; a row on two lines counted once; a combined
      verdict with one mismatched part refused naming that part. Each fails
      on a one-line breakage, quoted.
- [ ] LLR-310 and its case amended, owed to a sitting; a RESYNC entry;
      `trace.py --strict` and `check_trajectory.py --strict` pass.
