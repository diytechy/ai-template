+++
id = "WI-1105"
title = "SR-162 stops requiring an interface signal cell that variant F removed from the interface registry"
workstream = "requirements"
specref = "docs/plans/WI-1028/plan.md"
sr_refs = ["SR-162"]
needs = []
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

## Scope answers

- **S1.** One deliverable: SR-162 without the retired clause.
- **S2.** No new authority.
- **S3.** The plan reads the code and the registry: if nothing reads a
  signal cell, the clause is removed (a MEANING change for the sitting) and
  SR-162's remaining obligation is checked against its design rows and
  SN-037; if a successor carries the idea (a channel or form cell), SR-162
  is reworded to it. Either way the choice is stated with its evidence.
- **S4.** `single`: a requirement's obligation changes, so its children
  and need are read both ways first.
- **S5.** No new state, boundary or id expected.
- **S6.** No `needs`; it must not collide with F-8's slice 2, which edits
  SR-162's rationale: build it after slice 2 merges, or fold it into that
  slice if the coordinator so rules at slice 2's launch.

## Done-when

- [ ] SR-162 states no obligation on an interface signal cell; its
      remaining obligation, if any, is driven by its design rows' cases,
      and rule 3 is checked both ways against SN-037 and its children.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists SR-162 (and any child touched) for the sitting.
