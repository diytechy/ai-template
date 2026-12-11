+++
id = "WI-1149"
title = "The amendment brief shows each amended row's chain, so a sitting reads the parents it judges a MEANING row against"
workstream = "process"
sr_refs = ["SR-178", "SR-146"]
needs = []
specref = "docs/reviews/wi-1144-adjudicate-43rd-sitting/001-ADJUDICATE-988f181.md"
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator, at the
operator's word, given in the coordinator's session: the operator took this
gap to be filed already. The nineteenth session found it (queue-drill
HANDOFF §0, "Found, not yet rows") and recommended that it become a kit row.

**The gap.** The amendment section of an adjudication brief (the
amendment-only brief and the combined brief's amendment section) shows
three things for each amended row: its moved cells, its unmoved accepted
cells, and the rows its moved links name (WI-1069, WI-1070). It shows none
of the row's chain. For a test case, the chain is the rows it verifies and
the requirement above them. For a design row, it is its requirement, and
for a requirement, its need. Yet the amendment template judges whether a
MEANING row's new text is one to bless "by the questions for its tier, the
same ones a first acceptance puts", and the first-acceptance Method reads
"the CHAIN, not the row". The first-acceptance section renders each
selected requirement's whole chain. The amendment section renders none.
WI-1070 scoped chains out ("the first-acceptance brief … already shows
each row whole with its chain"), so no row has carried this gap.

**The evidence.** The forty-third sitting (WI-1144, the specref) left
TC-071's amendment unblessed, partly because "the brief showed none of
SR-155's chain beyond TC-071's moved cells, so the rows TC-071 verifies
could not be read." From the forty-fourth sitting onward, the coordinator
appended the amended row's requirement chain after the brief, as accepted
context not under judgement. It was rendered by the kit's own
first-acceptance chain renderer with an empty session scope (scratch
`sit/mkchain.py`, calling `trace.spine_chain` and
`adjudicate_brief._render_acceptance_rows`), and the preface said so. The
forty-fourth and forty-fifth sittings raised no missing-chain finding, and
the forty-fifth blessed TC-071. This row puts that practice into the
shipped kit, so the coordinator's scratch step retires.

## Scope answers

- **S1.** One deliverable: the amendment section shows each amended row's
  chain as accepted context, labelled as not under judgement. It enters no
  JUDGED-TEXT identity and gets no verdict line, the way the rows a moved
  link names are shown today. It ships in the kit (the brief composer and
  the amendment and combined templates), with its RESYNC entry.
- **S2.** No authority moves. The verdict grammar, the act and the bless
  mark do not change.
- **S3.** The plan settles the following against the code. Which rows make
  up a row's chain in each tier: ancestors only, or the requirement's whole
  chain as the first-acceptance section shows it, and the need tier's case.
  The chain is shown once per requirement, not once per amended row. A row
  already shown for judgement is not repeated. The bound on brief size: a
  past large sitting (for example the twenty-sixth, F-8 slice 4: SR-189, 40
  design rows and 32 test cases) is measured before and after, and the plan
  states what happens past the bound. Which design rows and test cases
  state what the amendment brief shows, and how each is amended.
- **S4.** `planmode = "single"`: the chain's extent and the size bound are
  open design choices, and the rendering reaches every amendment sitting.
- **S5.** No new component or state. A new interface only if the composer
  reaches the chain renderer across a seam that no row covers.
- **S6.** No `needs`. It lands independently. Until it lands, an amendment
  sitting keeps the appended-chain practice.

## Done-when

- [ ] An amendment-only brief and a combined brief, composed over an
      amended row, show that row's chain as accepted context under its own
      heading. Neither shows it under judgement or in any JUDGED-TEXT
      identity. Each condition is proved by a one-line breakage, quoted.
- [ ] A chain shared by several amended rows is shown once. A row shown
      for judgement is not repeated as context. The size bound the plan
      states is tested at, just under and just over the bound.
- [ ] The design rows and test cases stating the amendment brief's
      content say this, under the three row rules (HANDOFF §5's planner
      brief), and their evidence is regenerated.
- [ ] The RESYNC entry is written, `trace.py --strict` and
      `check_trajectory.py --strict` are clean, and the Deliverable lists
      the rows owed to a sitting.
