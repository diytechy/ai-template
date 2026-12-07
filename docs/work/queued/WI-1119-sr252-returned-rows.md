+++
id = "WI-1119"
title = "SR-252 and its returned rows answer the thirty-first sitting: refusal bounded, thresholds stated, scaffolding split"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1118"]
specref = "docs/reviews/wi-1118-adjudicate-31st-sitting/001-ADJUDICATE-c8e48e2.md"
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-first sitting (WI-1118), which judged WI-1111's rows. It
blessed LLR-006 and TC-006 (re-accepted, seq 232) and accepted LLR-612,
LLR-614, LLR-615, LLR-617 and LLR-618, which stay `Drafted` waiting on their
parent SR-252 (parent-first). It returned the rest; this row carries every
return line (the specref is the verdict), as WI-1102 carried the
twenty-first sitting's.

- **SR-252:** its `requirement` says "refusing any landing that record does
  not cover", an absolute its child LLR-618 contradicts (the commit hook
  only reports a hand landing commit, and cannot see a fast-forward or a
  plain merge); its `acceptance_criteria` say "an absent ... canary list
  refuses" where LLR-613 exempts a no-selector stack declaring a
  stack-native canary command; and "capped" against "fixed-size". Bound the
  refusal to the kit's landing routes (the landing step and the merge slot),
  distinct from the hook's advisory report; qualify the canary refusal;
  keep "capped".
- **LLR-611:** names "the breadth limit" and "the hub threshold" without
  their values: state each shipped default, whether the toolchain profile
  declares it, and how an invalid declaration refuses.
- **LLR-613:** bundles scaffold generation with canary validation, and SR-252
  never asks for scaffolding. Split the scaffold obligation onto its own
  design row (from the range below) under a parent that asks for it: SR-252
  gains a clause for what a new scaffold ships, with its first-run-adopter
  attribution, or the plan of this row argues another parent. LLR-613 keeps
  the canary configuration and its pre-run validation.
- **LLR-616:** "Before merging a branch whose tip records landing checks"
  conflicts with its previous sentence and its rationale (a trailer is never
  a gate): the trigger is the policy condition, a branch whose tip declares
  a landing suite. "Never raising" is mechanism; state it in contract voice.
- **TC-727 to TC-734:** each lists in `Verifies` an interface its design row
  already constrains (remove those links). Further: TC-727 lacks a failing
  test step case (the run fails); TC-729 hardcodes this repository's count
  of sixteen (assert non-empty, within the cap, all collected) and follows
  LLR-613's split; TC-732 lacks a wrong-typed field and an unrefreshed
  branch declaring a landing suite; TC-734 lacks the positive merge on the
  declared trunk (a missing or stale record warns, a matching one is
  silent).

**Also found at WI-1111's landing, for this row or a later one** (not
returned by the sitting): the landing step binds its record to the staged
tree but runs the suite on the working tree; its first run on trunk was
refused by a working copy whose line endings differed from the staged blob
(WI-1113's spec, a coordinator edit). LLR-615 refuses unstaged tracked
changes; a line-ending-only difference passed that check. The readability
step reported eight new boolean-literal call sites in the landing module.

## Scope answers

- **S1.** One deliverable: every returned row answered so the next sitting
  can accept SR-252 and all its children, parent first. Rows the sitting
  accepted (LLR-612, LLR-614, LLR-615, LLR-617, LLR-618) are not touched
  unless an answer here changes what they cite.
- **S2.** No authority moves; the code changes only where a returned clause
  needs a test the code cannot pass (expected: none, the returns are text
  and test coverage).
- **S3.** The rows named above; the line-ending gap is in scope only as a
  named decision (the plan of the builder states whether LLR-615's refusal
  extends to a working tree that differs from the staged tree by line
  endings, and if so, the test).
- **S4.** `planmode = "none"`: the returns name each change.
- **S5.** No new component or interface; one new design row and test case
  for the scaffold obligation (ids below).
- **S6.** Needs WI-1118 (the verdict).

## Ids

LLR 619 to 620, TC 735 to 737 (the scaffold row and its case; spares).

## Done-when

- [ ] SR-252, LLR-611, LLR-613 and LLR-616 rewritten to their return lines,
      under the three row rules; the scaffold obligation on its own row and
      case; SR-252's added clause, if any, attributed.
- [ ] TC-727 to TC-734 answered: redundant interface links removed, the
      missing cases added as tests that fail on a one-line breakage, TC-729's
      count removed.
- [ ] All rows listed for one sitting (SR-252 and the returned rows as first
      acceptances, the scaffold row and case new); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
