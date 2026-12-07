+++
id = "WI-1122"
title = "SR-252 and TC-727 answer the thirty-second sitting: widening stated as LLR-611 does, skipped-step run named"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1121"]
specref = "docs/reviews/wi-1121-adjudicate-32nd-sitting/001-ADJUDICATE-16e5bd2.md"
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-second sitting (WI-1121), which judged SR-252's chain whole as
WI-1119 answered the thirty-first. It accepted LLR-611 to LLR-619 and
TC-728 to TC-735, which stay `Drafted` waiting on SR-252 (parent-first), and
returned two rows; this row carries both return lines (the specref is the
verdict). It is the third sitting to return SR-252, each time for text the
earlier one did not reach; so this row also audits SR-252 against every
child clause by clause, to leave the next sitting nothing to find.

- **SR-252.**
  1. Its `acceptance_criteria` say "a change the selection cannot map runs
     the smoke tier and the canary set and says why", while LLR-611 (and
     TC-727) report a changed behaviour file no test names as unmapped,
     without widening and without failing, and widen only when the mapping
     cannot be trusted: the shared test harness configuration, a
     test-fixture hook or fixture code outside a named helper, an
     unavailable comparison base, or an explicit wide request. The
     `requirement` states no widening rule at all. State the widening rule
     in the `requirement` and align the criteria with LLR-611: the
     untrusted mapping widens and says why; an unmapped behaviour file is
     reported and neither widens nor fails.
  2. The criteria's no-record conditions ("a red, interrupted or
     moved-tree landing run leaves no landing record") omit an exit-zero
     run whose output reports a skipped step, which LLR-615 refuses and
     the `coincident` cell cites. Add it.
  3. The `requirement`'s "shall ship neither" follows one named item (a
     starter canary set). Name what is not shipped ("no starter canary
     set"), as the criteria and LLR-619 do.
  4. The `rationale`'s "The fan-out re-stamp is intentional:" becomes the
     declared token, `fan-out re-stamp: <reason>` (the adjudication
     brief's section 2(d)); and the `requirement`'s "Wherever a landing
     suite is declared" becomes "Where a landing suite is declared".
- **TC-727.** Its method and expected narrow LLR-611's "a test-fixture hook
  or fixture code outside a named helper" to a fixture hook and unreadable
  fixture code. State and drive parseable fixture code outside a named
  helper (for example a fixture definition or module-level code in a
  fixture file): name the existing test that drives it, or add one, proved
  by a one-line breakage.

**The audit.** Before the close, read SR-252's `requirement` and
`acceptance_criteria` clause by clause against LLR-611 to LLR-619, and each
child against SR-252 (row rule 3): every SR-252 clause has a child that
states it without exceeding or contradicting it, and no child states an
obligation SR-252 does not ask for. Record the table in the build record.
A mismatch found in a child that the thirty-second sitting accepted is
reported, not fixed: changing an accepted child's text voids its ACCEPT,
so the coordinator rules on it.

## Scope answers

- **S1.** One deliverable: SR-252 and TC-727 answered so the next sitting
  can accept SR-252 and TC-727, after which the act takes the seventeen
  waiting flips from the thirty-second sitting's verdict.
- **S2.** No authority moves and no behaviour changes: every answer states
  the code's existing behaviour. A test the code cannot pass stops the
  build and is reported.
- **S3.** SR-252 and TC-727 only. LLR-611 to LLR-619 and TC-728 to TC-735
  are not touched (their ACCEPT stands only while their text does).
- **S4.** `planmode = "none"`: each return line names its change.
- **S5.** No new component, interface or spine row.
- **S6.** Needs WI-1121 (the verdict).

## Ids

None expected. A new test needs none.

## Done-when

- [ ] SR-252 rewritten to its four return points: the widening rule stated
      in the `requirement` and the criteria aligned with LLR-611; the
      skipped-step run among the no-record conditions; "no starter canary
      set" named; the `fan-out re-stamp:` token and "Where". Every other
      clause kept.
- [ ] TC-727 states and drives parseable fixture code outside a named
      helper; a new test, if one is needed, fails on a one-line breakage,
      quoted.
- [ ] The audit table (SR-252 against LLR-611 to LLR-619, both ways) in the
      build record, every mismatch in an accepted child reported, none
      fixed.
- [ ] No kit source changed; `trace.py --strict` and
      `check_trajectory.py --strict` pass; the Deliverable lists SR-252 and
      TC-727 as owed to one sitting (first acceptances), and the seventeen
      rows waiting on SR-252.
