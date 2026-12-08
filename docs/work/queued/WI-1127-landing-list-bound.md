+++
id = "WI-1127"
title = "LLR-615 and TC-731 state the landing refusal's ten-name bound, and TC-731 tests it at ten and eleven"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1126"]
specref = "docs/reviews/wi-1126-adjudicate-34th-sitting/001-ADJUDICATE-2d33eb1.md"
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-fourth sitting (WI-1126; the specref is its verdict). That
sitting blessed nineteen amendments and accepted LLR-611, after which the
rest of SR-252's chain was accepted; it returned LLR-615 and TC-731, the
last two `Drafted` rows of the chain.

- **LLR-615** says "A long list of files is cut to its first names and a
  count with the total" without stating how long is long or how many names
  are shown. The code (the landing step, read at filing): a refusal names
  up to ten differing files in full; with more than ten it names the first
  ten, then the count of the rest and the total ("and N more, T in all").
  State that bound in the row.
- **TC-731** checks the cut only at twelve files, states no bound, and
  checks no boundary. State the bound and drive it at the boundary: ten
  differing files named in full with no count; eleven named as the first
  ten and "1 more, 11 in all".

## Scope answers

- **S1.** One deliverable: the two rows closed so the next sitting can
  accept them, completing SR-252's chain.
- **S2.** No behaviour change: the bound is the code's.
- **S3.** LLR-615's truncation clause and TC-731's matching cells only; any
  other cell stays as the thirty-fourth sitting read it.
- **S4.** `planmode = "none"`: the return names the change and the code
  fixes the number.
- **S5.** No new row, component or interface.
- **S6.** Needs WI-1126 (the verdict).

## Done-when

- [ ] LLR-615 states the bound: up to ten differing files named in full;
      more than ten, the first ten named, then the count of the rest and
      the total. No other cell changes.
- [ ] TC-731 states the same bound in its method and expected and drives
      both sides of it (ten files, eleven files), each test failing on a
      one-line breakage of the bound, quoted.
- [ ] `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists LLR-615 and TC-731 as owed to one sitting (first
      acceptances).
