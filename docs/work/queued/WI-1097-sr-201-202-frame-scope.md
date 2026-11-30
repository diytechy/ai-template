+++
id = "WI-1097"
title = "SR-201 and SR-202 state the assumption tier's frame condition that LLR-238, LLR-239 and their cases already state"
workstream = "requirements"
specref = "docs/reviews/wi-1096-adjudicate-18th-sitting/001-ADJUDICATE-368b77a.md"
sr_refs = ["SR-201", "SR-202", "SR-191"]
needs = ["WI-1096"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Context

Filed on trunk on 2026-11-30 by the queue drill's coordinator, from the
eighteenth sitting (WI-1096, the specref). The sitting blessed 40 of WI-1025
slice 3's 44 amendments and left four MEANING, unblessed: LLR-238 and TC-233
(parent SR-201, the falsification worklist) and LLR-239 and TC-234 (parent
SR-202, the unproven accepted risk). Each now states that its report is
made only where the frame declares a crossing, and nothing is reported with
none declared; SR-201 and SR-202 state no such condition, so the sitting
read the design rows as narrowing their parents. Its dispositions offer two
ways out: amend the two SRs, or remove the restriction from the rows and
the code.

**The choice, settled here (the coordinator, 2026-11-30): amend the SRs.**
The restriction is not new behaviour. It is SR-191's applies-when for the
whole assumption tier ("Where a project declares its frame ...", "a
project declaring no frame is vacuous"; its rationale: "Without a declared
frame there is no crossing for an assumption to land on, so the tier
applies only where a frame is declared"), and the code already cites it
("Silent when the frame declares no crossing (SR-191's applies-when)").
Removing it would report assumptions that, by SR-191's own acceptance
criteria, cannot land anywhere. So SR-201 and SR-202 say what SR-191 says,
and the four rows stand as they are.

## Scope answers

- **S1.** One deliverable: two SR cells, text only.
- **S2.** No new authority: requirement text.
- **S3.** The condition is SR-191's, stated once there; SR-201 and SR-202
  carry it as their own applies-when in SR-191's terms, without restating
  SR-191's rationale.
- **S4.** `planmode = "none"`: two cells, the choice settled above.
- **S5.** No state, boundary or code change.
- **S6.** Needs WI-1096 (closed): the sitting whose verdict this answers.

Critiqued 2026-11-30 (Sol one MINOR, adopted: the row is confined to the
two SR cells; Neon low APPROVE with no finding;
`docs/reviews/2026-11-30-scope-critiques/WI-1097.md`).

## Done-when

- [ ] SR-201 and SR-202 each state that they apply where the project's
      frame declares a crossing for an assumption to land on (SR-191's
      applies-when), in the requirement or the acceptance criteria, worded
      so that LLR-238's and LLR-239's "only where the frame declares a
      crossing" is the parent's own condition. Text only: both stay
      `Accepted` and drift, owed to the next sitting with LLR-238, LLR-239,
      TC-233 and TC-234. No other cell or row changes in this row: a row
      the check below finds disagreeing with the new wording is described
      in the Deliverable and scoped separately before anything changes it.
- [ ] The wording is checked against the code's condition (an empty set of
      declared crossings silences both reports) and against SR-191's ("a
      project declaring no frame is vacuous"): where they differ (a frame
      declared with no crossing), the Deliverable says how the new wording
      covers both.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; no
      shipped file changes, so no RESYNC entry.
