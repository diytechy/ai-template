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
- **S3.** Settled here, before claim (the critique's findings). **A
  chain** is one requirement's whole chain as the first-acceptance section
  renders it: the requirement, every design row below it, and every case
  verifying either. The spine questions read up, sideways and down, so
  ancestors alone are not enough. **What each shown row gets, by what the
  amendment brief shows today:**

  | Amended row shown | Context |
  |---|---|
  | requirement (SR) | its own chain, and each need its `sn_refs` names, whole |
  | design row (LLR), test case (TC) | the chain of each requirement whose chain holds it |
  | need (SN) | each requirement whose `sn_refs` names it, the row whole, without its chain |
  | assumption (DA), surrogate (SUR) | none |
  | removed row (any tier) | none: its removal is judged against the recorded copy the brief already shows, and an uncovered parent is a `trace.py --strict` finding |
  | a row no chain holds (a case verifying only interfaces) | none |

  Each row with no context gets one line saying which case applies. When
  no shown row has any context, the section holds one fixed line, so the
  template's slot is never empty.

  **Shown once across the whole combined brief.** A chain the
  first-acceptance section already renders is not rendered again: the
  chain section names it as shown above. Within a chain, a row shown for
  judgement in either section is listed by id as shown above for
  judgement, not repeated.

  **Bound and overflow.** Measured on trunk at `ce0cf371c`: 144 requirement
  chains, median 10,139 characters, 90th percentile 41,387, 95th 59,637,
  the largest SR-157 (178,792 characters, 99 rows), then SR-156 (132,349)
  and SR-154 (110,801). A chain over the threshold is shown compact. The
  amended rows' ancestors in that chain stay whole: the requirement, and
  for a case each row of the chain it verifies. Every other chain row
  gets one line (id, title, state), and the chain's head says it was
  compacted, with its full size. The plan sets the threshold from this
  measure (proposed: the 95th percentile). Nothing judged is ever cut:
  the judged rows, the listing of rows the moved links name, and the
  JUDGED-TEXT identity lines are rendered as today. The composer adds no
  whole-brief cap. An oversized sitting is still split by the coordinator
  after a dry compose, as now.

  **Threat-model bound** (PROCESS.md §6): the promise reaches the
  registries and recorded copies that supported workflows and the kit's
  routes produce. A hand-edited recorded copy is outside it.
- **S4.** `planmode = "single"`: the chain's extent and the size bound are
  open design choices, and the rendering reaches every amendment sitting.
- **S5.** The delta has three parts:
  - **A new input.** The amendment brief's output now depends on unamended
    live rows (requirements, design rows, cases and needs) and on the
    compaction threshold. CMP-008 owns all of it: the amendment arm and the
    composer both carry its header. The rows are read through calls CMP-008
    already makes into the trace pipe (CMP-006): the registry load (IF-089)
    and the chain the acceptance model answers (IF-075). No new interface
    is expected. If the plan finds the chain call outside both rows'
    contracts, it names the interface change as a decision.
  - **No cycle.** The composer imports the amendment arm, so the arm may
    not import the composer, even deferred. The plan says where the
    chain's row rendering lives. Either it moves into the arm and the
    first-acceptance section reuses it there, or the composer renders the
    context and hands it to the arm.
  - **A new template slot.** A required slot is added to the amendment
    template, and the combined template takes it through the amendment
    section. Prompts are catalogued (SR-146), so the catalogue is
    regenerated.

  No new state, value domain or boundary crossing. **Design rows re-cut:**
  LLR-167, whose detail states the amendment brief's content, the
  moved-link listing included. LLR-359 only if its identity clause must
  name the new context, which, like the listing, enters no identity. The
  cases are TC-161 and TC-331, which verify LLR-167. The plan confirms
  this list against the registries.
- **S6.** No `needs`. It lands independently. Until it lands, an amendment
  sitting keeps the appended-chain practice.

Critiqued 2026-12-10 (Sol: two MAJORs, on S3 and S5. Hydrogen high: three
MAJORs on S3, one MINOR on S5, one MINOR on S3. All adopted above;
`docs/reviews/2026-12-10-scope-critiques/WI-1149.md`).

## Done-when

- [ ] An amendment-only brief and a combined brief show each amended
      row's context as S3's table states it, tier by tier, under a heading
      labelled as context: not under judgement, in no JUDGED-TEXT identity,
      and with no verdict line. Each row with no context gets its line,
      and a brief with no context at all gets the fixed line. Each
      condition is proved by a one-line breakage, quoted.
- [ ] Across the whole combined brief, a chain is shown once, and a chain
      the first-acceptance section renders is named, not repeated. A row
      shown for judgement in either section is listed by id, not repeated.
      A chain at, just under and just over the threshold is shown whole,
      whole and compact. A compact chain keeps the amended rows' ancestors
      whole and says it was compacted. The judged rows, the moved-link
      listing and the identity lines are the same with and without
      compaction.
- [ ] The design rows and test cases stating the amendment brief's
      content say this, under the three row rules (HANDOFF §5's planner
      brief), and their evidence is regenerated.
- [ ] The RESYNC entry is written, `trace.py --strict` and
      `check_trajectory.py --strict` are clean, and the Deliverable lists
      the rows owed to a sitting.
