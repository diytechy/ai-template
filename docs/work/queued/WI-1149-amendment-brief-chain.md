+++
id = "WI-1149"
title = "The amendment brief shows each amended row whole, with its chain, so a sitting judges the row against its parents"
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
Amended on 2026-12-11 at the operator's ruling, given in the coordinator's
session ("I'm okay folding it in"): the hidden unmoved cells (gap 1 below)
fold into this row. The operator took that gap to be filed already too. No
row carried it.

**Gap 1: the unmoved cells are hidden.** The amendment section of an
adjudication brief (the amendment-only brief and the combined brief's
amendment section) shows each amended row's moved cells. Only for a row
with a moved link does it also show the row's unmoved accepted cells and
the rows its moved links name (WI-1069, WI-1070):
`amendment_brief._judged_cells` returns the unmoved cells only when a link
moved. For any other amended row, the cells that did not move are hidden,
yet a blessing re-anchors the whole row. WI-1070's Done-when wrote out
"every accepted cell, not only the moved ones" for a row with a moved
link only. The forty-sixth sitting (WI-1150) could not check SN-037's
`need` and `why` or TC-182's `expected` and `evidence`, and left them to
the operator and to WI-1151. The coordinator read all four afterwards:
none names signal typing. For
the forty-seventh sitting (WI-1158), the coordinator appended the three
rows under judgement whole after the brief, at the operator's word of
2026-12-11, as a stopgap until this row lands.

**Gap 2: no chain is shown.** The amendment section shows none of an
amended row's chain. For a test case, the chain is the rows it verifies and
the requirement above them. For a design row, it is its requirement, and
for a requirement, its need. Yet the amendment template judges whether a
MEANING row's new text is one to bless "by the questions for its tier, the
same ones a first acceptance puts", and the first-acceptance Method reads
"the CHAIN, not the row". The first-acceptance section renders each
selected requirement's whole chain. The amendment section renders none.
WI-1070 scoped chains out ("the first-acceptance brief … already shows
each row whole with its chain"), so no row has carried this gap.

**The evidence for gap 2.** The forty-third sitting (WI-1144, the specref) left
TC-071's amendment unblessed, partly because "the brief showed none of
SR-155's chain beyond TC-071's moved cells, so the rows TC-071 verifies
could not be read." From the forty-fourth sitting onward, the coordinator
appended the amended row's requirement chain after the brief, as accepted
context not under judgement. It was rendered by the kit's own
first-acceptance chain renderer with an empty session scope (scratch
`sit/mkchain.py`, calling `trace.spine_chain` and
`adjudicate_brief._render_acceptance_rows`), and the preface said so. The
forty-fourth and forty-fifth sittings raised no missing-chain finding, and
the forty-fifth blessed TC-071. This row puts both practices (the whole
rows and the chains) into the shipped kit, so the coordinator's scratch
steps retire.

## Scope answers

- **S1.** Two deliverables, both in the amendment section, shipped in the
  kit (the brief composer and the amendment and combined templates) with
  one RESYNC entry:
  - **Each amended row whole (gap 1).** Every amended row the section
    shows, at every tier and needs included, shows its unmoved accepted
    cells beside its moved cells, whether or not a link moved. That is
    what WI-1070 already does for a row with a moved link. The unmoved
    cells are the row's own, already inside its JUDGED-TEXT identity
    (`_unmoved_cells` lists only cells the identity classes as accepted),
    so the identity lines do not change. A removed row is shown as today,
    by its recorded copy. A row whose accepted cells all moved has no
    unmoved cells to show.
  - **Each amended row's chain (gap 2),** as accepted context, labelled as
    not under judgement. It enters no JUDGED-TEXT identity and gets no
    verdict line, the way the rows a moved link names are shown today.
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
  gets one line: a requirement or design row its id, title and state; a
  case, which has no title, its id, the rows it verifies and its state.
  The chain's head says it was compacted, with its full size. The plan sets the threshold from this
  measure (proposed: the 95th percentile). Nothing judged is ever cut:
  the judged rows, each whole (S1), the listing of rows the moved links
  name, and the JUDGED-TEXT identity lines are rendered in full. The composer adds no
  whole-brief cap. An oversized sitting is still split by the coordinator
  after a dry compose, as now.

  **Threat-model bound** (PROCESS.md §6): the promise reaches the
  registries and recorded copies that supported workflows and the kit's
  routes produce. A hand-edited recorded copy is outside it.
- **S4.** `planmode = "single"`: two design choices stay open, the
  compaction threshold (S3) and where the chain's row rendering lives
  (S5's cycle constraint), and the rendering reaches every amendment
  sitting. S3 settles the chain's extent, and the whole rows are not a
  design choice: they widen a rule WI-1070 already ships.
- **S5.** The delta has four parts:
  - **The whole rows.** No new input: every shown row that is not
    removed is already rendered beside its live row. There are two paths
    today. A requirement, design row or case goes through `_judged_cells`,
    whose `_unmoved_cells` lists the unmoved accepted cells only when a
    link moved; the change drops that condition. A need, assumption or
    surrogate goes through `_unchained_amended_rows`, which holds the live
    row (`baseline_snapshot.tier_owing`) but passes no unmoved cells to
    `_cell_block`; the change lists them there too, classed as the
    identity classes them. The plan says whether the two paths share one
    helper.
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
  moved-link listing and the unmoved cells of a row with a moved link
  included. LLR-359 only if its identity clause must
  name the new context, which, like the listing, enters no identity. The
  cases are TC-161 and TC-331, which verify LLR-167. The plan confirms
  this list against the registries.
- **S6.** No `needs`. It lands independently. Until it lands, an amendment
  sitting keeps both stopgaps: the rows under judgement appended whole,
  and their chains appended.

Critiqued 2026-12-10 (Sol: two MAJORs, on S3 and S5. Hydrogen high: three
MAJORs on S3, one MINOR on S5, one MINOR on S3. All adopted above;
`docs/reviews/2026-12-10-scope-critiques/WI-1149.md`). Amended 2026-12-11
for gap 1 and critiqued again (Sol APPROVE, no findings. Hydrogen high: one
MINOR on S3, one on S4, both adopted above;
`docs/reviews/2026-12-11-scope-critiques/WI-1149.md`).

## Done-when

- [ ] An amendment-only brief and a combined brief show every amended row
      whole: at every tier, needs included, its unmoved accepted cells
      beside its moved cells, whether or not a link moved. A removed row
      is shown as today. The JUDGED-TEXT identity lines are byte-identical
      to the base's for the same rows. Each condition is proved by a
      one-line breakage, quoted.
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
