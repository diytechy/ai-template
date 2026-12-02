+++
id = "WI-1105"
title = "SR-162 stops requiring an interface signal cell that variant F removed from the interface registry"
workstream = "requirements"
specref = "docs/plans/WI-1028/plan.md"
sr_refs = ["SR-162"]
needs = ["WI-1028"]
buildtier = "quick"
safety_class = "spine"
priority = 3
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-02 by the queue drill's coordinator at the merge
of WI-1028's slice 1 (F-8), as its answer D6 requires. F-8's plan (the
specref, section 5, item 4) found that SR-162 (under SN-037) requires, in
its requirement, acceptance criteria and rationale, an interface `signal`
cell (`discrete` or `variable`) that the interface registry no longer
carries after variant F. F-8's slice 2 removes only a file name from its
rationale; the retired clause is this row's.

**SN-037 says it too (for the operator, before claim).** SR-162's need,
SN-037, states in its acceptance that every referenced interface says
whether its signal is discrete or variable and that incompatible signal
types are mechanical findings. Removing the clause from SR-162 alone would
narrow the need. Amending a need ends in the operator's signature (the
need tier is held for an operator; the twenty-first sitting, SN-026). The
operator chooses before this row is claimed: (a) SN-037's signal-typing
clause is retired too, the sitting judges SN-037 with SR-162 and the
operator signs; or (b) signal typing stays a need, and this row restores a
carrier for it (a cell or a form) instead of removing the clause.

## Scope answers

- **S1.** One deliverable: SR-162 (and, under the operator's choice (a),
  SN-037) without the retired clause, or, under (b), a carrier restored;
  and **LLR-187**, SR-162's design row, which still describes the signal
  and endpoint-pair cells the interface registry no longer carries (added
  2026-12-02 by the coordinator when F-8's slice 3 held it: F-8 leaves it
  as accepted, its code names included, for this row).
- **S2.** No new authority.
- **S3.** The plan reads the code and the registry: if nothing reads a
  signal cell, the clause is removed (a MEANING change for the sitting) and
  SR-162's remaining obligation is checked against its design rows and
  SN-037; if a successor carries the idea (a channel or form cell), SR-162
  is reworded to it. Either way the choice is stated with its evidence.
- **S4.** `single`: a requirement's obligation changes, so its children
  and need are read both ways first.
- **S5.** No new state, boundary or id expected.
- **S6.** `needs` WI-1028: F-8's slice 2 edits SR-162's rationale, and a
  work item cannot name one slice, so this row builds after F-8 closes.

Critiqued 2026-12-02 (Sol a MAJOR, S6; Neon low the same and a MAJOR on
SN-037, S1; all adopted above, the SN-037 choice put to the operator;
`docs/reviews/2026-12-02-scope-critiques/WI-1105.md`).

## Done-when

- [ ] The operator's SN-037 choice is recorded in this spec before claim.
- [ ] LLR-187 states what the code does under the chosen SN-037 route,
      names no code, and every clause is driven by a test its case names.
- [ ] SR-162 states no obligation on an interface signal cell; its
      remaining obligation, if any, is driven by its design rows' cases,
      and rule 3 is checked both ways against SN-037 and its children.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists SR-162 (and any child touched) for the sitting.
