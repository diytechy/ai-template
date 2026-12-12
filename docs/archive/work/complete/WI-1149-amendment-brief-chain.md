+++
id = "WI-1149"
title = "The amendment brief shows each amended row whole, with its chain, so a sitting judges the row against its parents"
workstream = "process"
sr_refs = ["SR-178", "SR-146"]
needs = []
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1149`, cut from `refactor_again` at
`cf468ca8e`, with the commit hooks on, under the plan
`docs/plans/WI-1149/plan.md` (revision 1), which the coordinator approved on
2026-12-11 with D1 to D19 as recommended (§13). The build record, with every
row cell's before and after, each red line and breakage, the byte checks,
the measure, the dry run and each run's command and revision, is
`docs/plans/WI-1149/record.md`. No status moved, no snapshot was taken, and
no decisions record was written: every choice is stated by a row or by the
approved plan. Ids minted: LLR-641 and TC-761 (watermark LLR 640 to 641, TC
760 to 761); LLR-642 to 644 and TC-762 to 766 stay unminted.

**Commits.**
- `f87d40a08`: the plan (the coordinator's).
- `84f4e9825`: gap 1, every shown row whole.
- `fd60df5db`: the chain renderer moved into the amendment arm, no behaviour
  change.
- `054d9b036`: gap 2, what each shown row is read against.
- `54db94f3d`: this close-out.
- `7a00a1c77`: round 1's three fixes.
- The commit after it: the review record.

**1. Every shown row whole (Done-when 1).** One helper,
`amendment_brief._unmoved_cells(rel, id_col, row, moved)`, serves both render
paths: `_judged_cells` calls it always (its `if links else None` is gone) and
`_unchained_amended_rows` passes it to `_cell_block`. It selects as the
judged-text identity selects (nonempty accepted cells and adjudicated links,
the id and `Status` left out), a link labelled `(link)`, under the reworded
label `Unmoved accepted cells and links (with the cells above, the row's
whole judged text):`, `(none)` when nothing is left unmoved (D2). A removed
row keeps its one recorded form. `_identity` and its inputs are untouched,
and the identity blocks of all nine section-2 sittings are byte-identical at
base and tip. Tests G1 to G11, red first on the base except the two guards
(G7, the removal; G11, the identity), and each proved by its one-line
breakage (the record's sections 3 and 4). G8 was tightened: the digest
leaves `Status` out itself, so the plan's breakage could not fail a digest
comparison; G8 also compares the shown cells with the cells the identity
covers, and fails.

**2. What each shown row is read against (Done-when 2 and 3).** A new
required slot, `{context}`, under `--- WHAT EACH SHOWN ROW IS READ AGAINST
(context for the questions for its tier: not under judgement, and in no
JUDGED-TEXT identity) ---`, between `{linked}` and the identity, built last
in `amendment_values` from inputs no other slot reads (`_context` and its
helpers). It opens with one line per shown row: a requirement's own chain
and its needs, a design row's or case's holding chains (read by inverting
`trace.spine_chain`), a need's naming requirements, or the case that gives
it nothing (an assumption or surrogate, a removal, a need no requirement
names), then `(no row shown above has a chain or a parent row to be read
against)` when no shown row has anything. Each chain, need and naming
requirement follows once, in number order, each row with its state
(`accepted`; `accepted, amended since and not yet re-accepted`; `awaiting a
first acceptance`) and rendered by the first-acceptance renderer's own row
function, moved into the arm in `fd60df5db` (`chain_head`,
`chain_row_lines`, `first_acceptance_judges`; fifteen briefs composed before
and after that move are byte-identical). A row shown for judgement is
listed by id. In a combined sitting the composer hands the amendment section
the first-acceptance scope on its sub-row (`FIRST_ACCEPTANCE_BESIDE`), and a
chain that section renders, or a requirement whose chain it renders, is
named as shown there. A chain over 60,000 characters as shown whole is
compacted: its head states it with its length, the requirement and the rows
above each judged row (a design row's parent design rows; a case's verified
rows and theirs) stay whole, every other row takes one line. The first
acceptance section is unchanged byte for byte at all six sittings that have
one (D7). Tests C1 to C15 (`tests/test_amendment_context.py`, the smoke
tier) over `tests/amendment_context_fixtures.py`, all red on `fd60df5db`,
each proved by its one-line breakage; C16 (`test_judged_identity_lines.py`,
TC-398) is the guard that a context cell holding an identity line refuses
the brief. C4's breakage is the plan's, written as one line; C13 was
tightened, since no line inside the compaction can reach the slots built
before it, and the plan's candidate (narrowing the judged set in place) is
caught by C13's added check that the compact chain still lists the judged
row by id. Changed tests: the done-when stub returns `context`, and the
WI-1070 case `test_no_listed_row_gets_an_identity_line` moves its forged
line from a need to an interface contract, since a need is now also shown
whole as context, where such a line refuses the brief (C16).

**3. The rows (Done-when 4).** LLR-167 (Detail, Rationale) and TC-161
(Method, Expected) are amended in text for gap 1, TC-161's Evidence
regenerated; LLR-641 and TC-761 are added `Drafted` under SR-146 for the
context, TC-761's and TC-398's Evidence regenerated. LLR-359, TC-331, TC-398's
text and the other rows the plan confirmed are unchanged. Three departures
from the plan's §7 texts, each for the row rules and recorded in the
record's section 2: LLR-167's new sentence says an unmoved link is "marked as
one", which TC-161 checks (rule 3); LLR-641's compact one-line form names a
design row alone, since a chain's requirement is always whole and the
requirement arm could not be tested (rule 2); and TC-761 names the
adjudicated-link arm of the amended-since state and the design-row arm of
the kept ancestors, which LLR-641 states and C9 and C12 now drive (rule 2).

**4. The measure** (base `cf468ca8e`, tip `054d9b036`, each sitting composed
with each code in its own process over its historical tree; the record's
section 7 has the whole table):

| Sitting | Brief at base | Brief at tip | Context | Growth | Compacted | Named |
|---|---|---|---|---|---|---|
| 47th (WI-1158) | 36,889 | 100,249 | 59,289 | +172% | - | - |
| 46th (WI-1150) | 51,038 | 125,158 | 68,957 | +145% | - | - |
| 43rd (WI-1144) | 58,304 | 88,280 | 28,656 | +51% | - | - |
| 41st (WI-1140) | 90,435 | 120,787 | 28,379 | +34% | - | SR-253 |
| 40th (WI-1138) | 291,083 | 292,758 | 141 | +1% | - | SR-155 |
| 21st (WI-1101) | 252,390 | 285,758 | 29,582 | +13% | SR-154 (95,744) | - |
| 24th (WI-1107) | 267,823 | 348,768 | 67,923 | +30% | SR-154 (101,632) | - |
| 34th (WI-1126) | 162,152 | 433,907 | 257,032 | +168% | SR-148, SR-154, SR-156, SR-157 | SR-252 |
| synthetic | 11,322 | 13,558 | 255 | +20% | - | - |

The identity blocks are byte-identical at base and tip for every sitting,
and so is every first-acceptance section. The context adds at most 0.8 s to a
warm compose (minimum of three, alternating base and tip).

**5. The tests run.** Before each commit: `run_menu.py iterate`, the
importing modules with the prompt, catalogue, template and whole-tree tests
(`pytest -p no:cacheprovider -q -n 6`, 37 modules, 39 at commit 4),
`trace.py --root . --strict`, `check_trajectory.py --root . --strict` and
`check_complexity.py --mode enforce`. The summaries: commit 2, iterate `892
passed in 553.20s`, modules `2055 passed, 17 skipped in 2175.09s`; commit
3, iterate `459 passed in 178.80s`, modules `2055 passed, 17 skipped in
2211.28s`; commit 4, iterate `1422 passed in 515.46s`, modules `2076 passed,
17 skipped in 2297.96s`; both strict lints exit 0 at each. Commit 4's first
attempt was refused by the commit hook's complexity step
(`_context_rows` cognitive 16); the function was decomposed outward and
every check rerun. The unfiltered suite is the landing's.

**6. The RESYNC entry (Done-when 5).** `### The amendment brief shows each
judged row whole and what it is read against: its chain or its parents,
each once, a long chain compacted [since cf468ca8e]`, written in commit 2
and completed in commit 4; `scripts/check_resync.py` reads it OK at each
commit. Adopter effect: overwrite `scripts/amendment_brief.py`,
`scripts/adjudicate_brief.py`, `prompts/adjudicate-amendment.template.md`,
`prompts/adjudicate-combined.template.md` and `prompts/CATALOG.md`; an
override of the amendment template must add the `{context}` slot and the
CONTEXT paragraph (the strict fill refuses it otherwise, and the loop holds
the amendment row); a retained adjudicator of the amendment or combined
class drains once; amendment briefs grow, so a large sitting is
dry-composed and split; hand-appended chains stop. The catalogue's
amendment digest moves; the combined template's catalogue digest does not,
since the catalogue digests a template with its dispatcher notes stripped
and only the notes changed (the plan said both would move); its file bytes,
which the retained identity reads, do.

**7. The dry run** (a throwaway clone of `054d9b036`, discarded after). The
sitting's combined brief, its four tokens over the unflipped tip, composed:
174,250 characters, the part before the first-acceptance section 82,394, the
first-acceptance section 91,587, the context 31,427 (SR-144's chain whole,
SR-146's named as shown in the first-acceptance section, SR-148's compacted
from 74,574); identity lines LLR-167 and TC-161 alone. With LLR-641 and
TC-761 set `Accepted`, `intake.py snapshot --accepts
"docs/requirements/low-level-requirements.toml=dry;docs/test/test-cases.toml=dry"
--reaccepts LLR-167,TC-161` exited 0 and printed `LEFT OWED: TC-182`
(SN-037, which the plan also expected, is in the needs registry this act
does not copy); `trace.py --strict` and `check_trajectory.py --strict` then
exited 0, with the same advisories and no finding as before the flip.

**8. The acts owed to a sitting (Done-when 5).** One combined sitting, with
no stopgap appendix: `adjudicates = ["amendment:LLR-167",
"amendment:TC-161", "first-acceptance:LLR-641", "first-acceptance:TC-761"]`.
- Amendments: LLR-167 (Detail, Rationale) and TC-161 (Method, Expected; its
  Evidence is silent).
- First acceptances: LLR-641 and TC-761, both under SR-146.

Before that sitting is filed, the coordinator's own dry run on trunk after
the landing (the plan's §11); at the landing, the hand-off's stopgap note
retires (D19).

**9. Left, recorded as found (the coordinator's §13 rulings).**
- D11's pre-existing gap: an amended case or design row that no
  requirement's chain holds is never briefed for judgement (it is named
  "nothing to judge", or the scope refuses), so its amendment can only be
  held. Recorded here as found; the coordinator's ruling records it in the
  queue-drill hand-off, not as a row.
- D13's optional IF-075 contract row: neither IF-075's contract nor IF-089's
  names the whole-chain answer (`trace.spine_chain`) the composer and now the
  arm read under IF-075. Recorded as found, not filed.
- Not carried, per D3 and D19: a case's `Evidence` and the rows a judged cell
  names only in prose stay the coordinator's call per sitting.

**Review.** Round 1, over `cf468ca8e..54db94f3d`: Sol (the whole diff) and
Hydrogen high (the prose and registry text), three MINOR findings, all
adopted and fixed in `7a00a1c77`: `compose` drops the first-acceptance
hand-over key outside a combined sitting (with a regression test under
TC-761); TC-761's Expected states each compact run's layout; the amendment
template's CONTEXT paragraph names a need no requirement names. Round 2,
narrow, over `54db94f3d..7a00a1c77`, on an independent Opus session in the
cloud: APPROVE, each fix answers its finding, one NIT left for the sitting
(TC-761's "at 60,001" clause reads as covering the child-amended run too).
A cross-family pass over the fixes is still owed. The build record's section
10 has the findings, the runs and the verdicts.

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

- [x] An amendment-only brief and a combined brief show every amended row
      whole: at every tier, needs included, its unmoved accepted cells
      beside its moved cells, whether or not a link moved. A removed row
      is shown as today. The JUDGED-TEXT identity lines are byte-identical
      to the base's for the same rows. Each condition is proved by a
      one-line breakage, quoted.
- [x] An amendment-only brief and a combined brief show each amended
      row's context as S3's table states it, tier by tier, under a heading
      labelled as context: not under judgement, in no JUDGED-TEXT identity,
      and with no verdict line. Each row with no context gets its line,
      and a brief with no context at all gets the fixed line. Each
      condition is proved by a one-line breakage, quoted.
- [x] Across the whole combined brief, a chain is shown once, and a chain
      the first-acceptance section renders is named, not repeated. A row
      shown for judgement in either section is listed by id, not repeated.
      A chain at, just under and just over the threshold is shown whole,
      whole and compact. A compact chain keeps the amended rows' ancestors
      whole and says it was compacted. The judged rows, the moved-link
      listing and the identity lines are the same with and without
      compaction.
- [x] The design rows and test cases stating the amendment brief's
      content say this, under the three row rules (HANDOFF §5's planner
      brief), and their evidence is regenerated.
- [x] The RESYNC entry is written, `trace.py --strict` and
      `check_trajectory.py --strict` are clean, and the Deliverable lists
      the rows owed to a sitting.
