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
twenty-first sitting's. The scope critique (2026-12-07,
`docs/reviews/2026-12-07-scope-critiques/WI-1119.md`) asked that the three
choices the returns left open be settled here rather than in a plan; each is
settled below from the code as it stands.

- **SR-252:** its `requirement` says "refusing any landing that record does
  not cover", an absolute its child LLR-618 contradicts (the commit hook
  only reports a hand landing commit, and cannot see a fast-forward or a
  plain merge); its `acceptance_criteria` say "an absent ... canary list
  refuses" where LLR-613 exempts a no-selector stack declaring a
  stack-native canary command; and "capped" against "fixed-size". Bound the
  refusal to the kit's landing routes (the landing step and the merge slot),
  distinct from the hook's advisory report, and state the one landing the
  merge slot lets through without a record: an adjudication branch, whose
  refresh runs no checks. Qualify the canary refusal; keep "capped". SR-252
  also gains the scaffold clause LLR-613's split needs (below).
- **LLR-611:** names "the breadth limit" and "the hub threshold" without
  their values. **Settled from the code:** the breadth limit is twelve test
  files (a non-source file named by more than twelve test files keeps only
  the tests naming the repository's own copy) and the hub threshold is 150
  test functions (the tests naming a source module are narrowed when they
  hold more than 150). Both are fixed by the harness and read from no
  declaration, so no declaration of either can be invalid. The row states
  both values and that they are fixed; TC-727 gains a fixture at each value
  and one past it (row rule 2). Making either a declared setting is not this
  row.
- **LLR-613:** bundles scaffold generation with canary validation, and SR-252
  never asks for scaffolding. **Settled:** SR-252 gains one clause for what a
  new scaffold ships (a stack with a change selector: a starter canary set
  and the commit check suite as its commit suite; a stack without one:
  neither, its smoke suite kept), adds `FIRST-RUN-ADOPTER` to its
  `hat_refs`, and its rationale says why (a new scaffold's commit suite must
  pass as generated, as SR-010 asks of every scaffold, and an absent canary
  list refuses). The scaffold obligation moves onto its own design row,
  LLR-619 under SR-252, verified by TC-735; LLR-613 keeps the canary
  configuration and its pre-run validation. No other parent is argued.
- **LLR-616:** "Before merging a branch whose tip records landing checks"
  conflicts with its previous sentence and its rationale (a trailer is never
  a gate), and "never raising" is mechanism. **Settled from the code:** the
  merge slot refreshes any branch that is not merge-ready before it merges,
  and that refresh runs the landing step wherever the lane declares a
  landing suite; the record check before the merge then applies wherever
  the lane declares a landing suite, except an adjudication branch whose
  refresh ran no checks. State the trigger as that policy condition (the
  lane declares a landing suite, the adjudication exemption named); say that
  a branch never refreshed is refreshed in the slot first, so no branch
  whose lane declares a landing suite merges without a verified record; and
  state the reader clause in contract voice (the reader answers every input
  with a verdict). No code change is expected: if the code is found to
  differ from this reading, stop and report.
- **TC-727 to TC-734:** each lists in `Verifies` an interface its design row
  already constrains (remove those links). Further: TC-727 lacks a failing
  test step case (the run fails) and, with LLR-611's values stated, a
  fixture at each value and one past it; TC-729 hardcodes this repository's
  count of sixteen (assert non-empty, within the cap, all collected) and
  hands its scaffold clauses to TC-735; TC-732 lacks a wrong-typed field,
  an unrefreshed branch whose lane declares a landing suite (refreshed in
  the slot and its record verified before it merges, or refused when the
  record does not hold) and the adjudication exemption; TC-734 lacks the
  positive merge on the declared trunk (a missing or stale record warns, a
  matching one is silent).

**Not in this row** (both critics, 2026-12-07): the landing step's
working-tree gap found at WI-1111's landing (it binds its record to the
staged tree but runs the suite on the working tree, and a working copy
differing from its staged blob only by line endings passes its
unstaged-change check), and the eight boolean-literal call sites the
readability step reported in the landing module, are WI-1120's, a code row
filed beside this one. LLR-615 is not amended here.

## Scope answers

- **S1.** One deliverable: every returned row answered so the next sitting
  can accept SR-252 and all its children, parent first. Rows the sitting
  accepted (LLR-612, LLR-614, LLR-615, LLR-617, LLR-618) are not touched
  unless an answer here changes what they cite; one that needs a word
  changed is changed and named for the sitting, which judges it again.
- **S2.** No authority moves and no behaviour changes: every answer above
  states the code's existing behaviour, and the new tests drive behaviour
  the code already has. A test the code cannot pass stops the build and is
  reported. Docstrings change only where an `Implements:` line follows the
  scaffold obligation from LLR-613 to LLR-619.
- **S3.** The rows named above, LLR-619 and TC-735; nothing else.
- **S4.** `planmode = "none"`: each return line names its change, and the
  three choices the returns left open (LLR-611's values and their source,
  the scaffold row's parent, LLR-616's trigger) are settled above from the
  code.
- **S5.** No new component or interface. One new design row and one new
  test case (LLR-619, TC-735); LLR-619's `constrains` cell names only
  interfaces already in the registry that its scaffold obligation crosses.
- **S6.** Needs WI-1118 (the verdict).

## Ids

LLR 619 to 620, TC 735 to 737 (the scaffold row and its case; spares).

## Done-when

- [ ] SR-252 rewritten to its return line: the refusal bounded to the
      landing step and the merge slot with the adjudication exemption
      stated, the hook's report named as advisory, the canary refusal
      qualified for a no-selector stack declaring a stack-native canary
      command, "capped" throughout; the scaffold clause added, with
      `FIRST-RUN-ADOPTER` in its `hat_refs`.
- [ ] LLR-611 states the breadth limit (twelve test files) and the hub
      threshold (150 test functions) as fixed values; LLR-613 keeps the
      canary configuration and validation alone; LLR-619 carries the
      scaffold obligation under SR-252, verified by TC-735; LLR-616's
      trigger is the lane's declared landing suite with the adjudication
      exemption and the in-slot refresh, its reader clause in contract
      voice. Every row under the three row rules.
- [ ] TC-727 to TC-734 answered: redundant interface links removed;
      TC-727's failing test step and its four boundary fixtures; TC-729's
      count removed and its scaffold clauses on TC-735; TC-732's wrong-typed
      field, unrefreshed branch and adjudication exemption; TC-734's merge
      on the declared trunk. Each new test fails on a one-line breakage,
      quoted.
- [ ] No behaviour changed: every changed Python file under
      `project-trajectory/scripts/` has the same syntax tree as at the base
      once docstrings are removed.
- [ ] The Deliverable lists every row for one sitting (SR-252, the returned
      rows, LLR-619 and TC-735 as first acceptances; LLR-612, LLR-614,
      LLR-615, LLR-617 and LLR-618 named as waiting on SR-252, and any whose
      text changed named for judging again); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
