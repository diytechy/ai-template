+++
id = "WI-1102"
title = "The contract hand-over and the call-form rule stand down under the interfaces-check opt-out; five returned rows"
workstream = "process"
specref = "docs/reviews/wi-1101-adjudicate-21st-sitting/001-ADJUDICATE-c7c00a6.md"
sr_refs = ["SR-157"]
needs = ["WI-1101"]
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-01 by the queue drill's coordinator, from the
twenty-first sitting (WI-1101, the specref). The sitting accepted LLR-581,
TC-691 and LLR-582 and returned the other five rows WI-1025 (F-5) minted
for the one-home mechanism, all `Drafted`, all under SR-157 (its
acceptance criteria: "declared opt-outs are vacuous", SN-012):

- **TC-692**: LLR-582 says neither the traceability check nor the
  trajectory check reports a stale interface under the process settings'
  interfaces-check opt-out; the case verifies the opt-out on the
  traceability check only.
- **LLR-583**: silent on the opt-out, while its siblings (LLR-398, LLR-408,
  LLR-421, LLR-582) each state that it silences them.
- **TC-693**: follows LLR-583, and verifies only the passing case of a row
  added with its body, not the refusal of an added row whose introduced
  body is not its new cell's form.
- **LLR-584**: silent on the opt-out; silent on a live crossing `call` row
  that has no form (no `data` cell and no body, or a body two files state);
  and it says "the shipped scripts" where an adopter's project has its own
  source.
- **TC-694**: follows LLR-584; verifies neither the opt-out nor the
  no-form case.

**What the code does today** (the coordinator read it at filing, trunk
`877c778bf`): the hand-over (`contract_home.handover_lines`, reached by the
commit hook's `contract-handover` step and the merge slot's lane-commit
rider) never reads the opt-out, so a project that turned interface checks
off still has commits refused by it. The call-form rule
(`contract_home.call_form_findings`, called from
`interface_form_findings`) never reads it either, though the stale report
beside it does. A crossing `call` row with no form is read as the empty
form, which breaks the grammar, so it is reported as a grammar breach. The
name rule's finding says "a name the shipped scripts define", though it
reads the project's declared source root.

**The coordinator's rulings (2026-12-01), settling the open choices:**
- Under the interfaces-check opt-out the hand-over judges nothing, at the
  commit hook and at the merge slot, and the call-form rule reports
  nothing; the stale report already stands down. One home: the opt-out
  silences every interface finding the one-home mechanism adds, as SR-157's
  "declared opt-outs are vacuous" asks and as the discharge rule's
  exemption (LLR-408) already does. The opt-out is read from the checkout
  the check runs in, as the stale report reads it.
- A live crossing `call` row with no form (no `data` cell and no body, or
  a body two files state) is a grammar breach, as the code reads it now;
  LLR-584 states it and TC-694 drives it. A body two files state is also
  the definition gate's own uniqueness finding; the two stay distinct.
- LLR-584's "the shipped scripts" becomes the declared source (the
  definitions in the source modules the project's scan profile reads), and
  the name rule's finding message says the same.

## Scope answers

- **S1.** Three deliverables, each able to land on its own, kept in one
  row because all five rows go to one sitting together and share SR-157's
  opt-out clause; on the branch they land in this order, each in its own
  commit: (1) the hand-over stands down under the opt-out, with LLR-583 and
  TC-693 (its added-row refusal included); (2) the call-form rule stands
  down under the opt-out, the form-less crossing row and the finding's
  message, with LLR-584 and TC-694; (3) TC-692's trajectory-check opt-out.
  The RESYNC entry and the close-out follow.
- **S2.** No new authority: SR-157's own opt-out clause.
- **S3.** The choices are ruled above; the build settles none.
- **S4.** `single`: the row adds behaviour over the opt-out's two states
  at two seams (the commit hook's step and the merge slot's lane-commit
  walk) and over the call-form rule's inputs (a form-less row, a twice-stated
  body), so the plan maps each state to its red-first test before the
  build.
- **S5.** No new id: the five rows are `Drafted` and are re-worded in
  place. A RESYNC entry is owed (a shipped script's behaviour changes under
  the opt-out, and a finding's message changes).
- **S6.** Needs WI-1101 (its verdict, the specref).

Critiqued 2026-12-01 (Neon low APPROVE; Sol two MAJORs, S1 and S4, both
adopted above; `docs/reviews/2026-12-01-scope-critiques/WI-1102.md`).

## Done-when

- [ ] Under the process settings' interfaces-check opt-out, the commit
      hook's `contract-handover` step passes with no line and the merge
      slot's rider returns none, for a change that would otherwise be
      refused; red first. LLR-583 states it, and TC-693 states and drives
      it.
- [ ] Under the opt-out, the traceability check reports no call-form
      finding; red first. A live crossing `call` row with no form (no
      `data` cell and no body; a body two files state) is reported as a
      grammar breach, and the name rule's finding names the declared
      source, not the kit's scripts. LLR-584 states all three in contract
      voice ("the source modules the project's scan profile reads" in place
      of "the shipped scripts"), and TC-694 states and drives each.
- [ ] TC-692 states, and a test it names drives, that the trajectory
      check prints no stale-count line under the opt-out. TC-693 states,
      and a test it names drives, the refusal of a row added in a commit
      whose introduced body is not the form of the commit's new `data`
      cell.
- [ ] The five rows stay `Drafted`, each checked against its parent
      (rule 3 both ways, SR-157) and listed in the Deliverable for a first
      acceptance at the next sitting. A RESYNC entry, anchored at the
      branch's base, says what an adopter with the opt-out sees change.
      `trace.py --strict`, `check_trajectory --strict` and the smoke tier
      are clean.
