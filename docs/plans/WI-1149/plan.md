# WI-1149 plan, revision 1: the amendment brief shows each amended row whole, with what it is read against

Written in the worktree `D:/ai-template-wt-wi1149`, branch `maint/wi-1149`,
cut from `refactor_again` at `cf468ca8e`. `planmode = "single"`: this file is
the plan alone, and nothing is built until the coordinator answers §12.

Read in full: the spec `docs/work/queued/WI-1149-amendment-brief-chain.md`;
both scope critiques (`docs/reviews/2026-12-10-scope-critiques/WI-1149.md`,
`docs/reviews/2026-12-11-scope-critiques/WI-1149.md`); the specref, the
forty-third sitting's verdict; the forty-sixth sitting's verdict and WI-1150's
and WI-1158's Deliverables; WI-1070's spec, Deliverable and plan; the
queue-drill HANDOFF §0 (its WI-1149 notes), §4 to §7 and §9. Code read:
`amendment_brief.py` (whole); `adjudicate_brief.py` (`_render_chain`,
`_render_acceptance_rows`, `first_acceptance_values`, `combined_values`,
`compose`, `_assemble`, the identity readers and refusals); `trace.py`
(`spine_chain`, `chain_buckets`, `reaccept_model`, the IF-075 and IF-089
contracts); `kitlib/spine.py` (`llr_tree`, `llr_tree_rows`, `is_drafted`);
`baseline_snapshot.py` (`tier_owing`, `owing_rows`, `removed_rows`);
`acceptance_record.py` (`spine_cell_class`, `accepted_text_digest`, the
traced and accepted cell tables); `record_rows.py` (`routed_cells`);
`prompts.py` (`fill`); `trace_text.py` (the requirement-form rules);
`kitlib/sitting.py` (`KINDS`); the amendment, combined and first-acceptance
templates, `prompts/spine-questions.md` and `prompts/CATALOG.md`;
`RESYNC_PACK.md`'s recent entries and WI-1070's. Rows read: SR-144, SR-146,
SR-148, SR-178, SR-228, SR-232, SN-005, SN-029; LLR-167, LLR-271, LLR-273,
LLR-310, LLR-359, LLR-360, LLR-565; TC-161, TC-171, TC-327, TC-331, TC-398,
TC-664; IF-075, IF-089, IF-123, IF-124, IF-129, IF-161; CMP-008. Tests read:
`test_amendment_brief_links.py`, `routed_link_fixtures.py`, the amendment
cases of `test_adjudicate_brief.py`, `test_done_when_blessing.py`'s stubs,
`test_judged_identity_lines.py`'s slot cases, and the size, import and
complexity ratchets.

Scratch, under `D:/rt1149/`, nothing in the repository: `measure_chains.py`
and `pcts.py` (every requirement chain rendered as the first-acceptance
section renders it); `proto_context.py`, a measuring prototype that composes
today's brief and emulates this plan's two additions without changing kit
code; `sim_rows.py` (this plan's row texts applied to an exported tree);
`gap1_rows.py`; and seven historical trees exported with `git archive` under
`hist/`.

## 0. The spec against today's code

**Holds.**
- **The two render paths.** A requirement, design row or case is selected
  from `trace.reaccept_model` and rendered by `_cell_block` with
  `_judged_cells`' unmoved list, which is `None` unless a link moved
  (`... if links else None`). A need, assumption or surrogate comes from
  `_unchained_amended_rows`, which holds the live row from
  `baseline_snapshot.tier_owing` but calls `_cell_block(head, cells)` with no
  unmoved list.
- **The unmoved list sits inside the identity.** `_unmoved_cells` keeps the
  nonempty cells `spine_cell_class` classes accepted, the id and `Status`
  skipped. `accepted_text_digest` hashes exactly those classes plus the
  nonempty routed links (`record_rows.routed_cells`), id and `Status` excluded.
- **The identity lines do not depend on what is rendered.** `_identity`
  digests the live row (a chained row reloaded from its registry, an unchained
  one as `tier_owing` loaded it, a removed one as recorded). The selection of
  shown rows does not change here, so the identity lines stay byte-identical
  for the same rows.
- **The removed-row path** (`_removed_amended_rows`) renders the recorded
  accepted cells with the removal as the after, and passes no unmoved list.
- **The moved-link listing** (`_linked_rows`, `{linked}`) is untouched.
- **The first-acceptance chain renderer** lives in the composer:
  `_render_chain` (the `- chain of SR-x — title` head, then
  `trace.spine_chain`) and `_render_acceptance_rows` (each row's
  `  - KIND ID [label]` head and every nonempty cell, sorted, whole). It
  already reads the arm's `_loop_accepts` and `_REGISTRY_OF`. The composer
  imports the arm, and the arm imports nothing that imports the composer (the
  arm's docstring; `test_import_layers`).
- **The combined brief.** `combined_values` composes each kind through
  `compose` on a sub-row (`dict(row, Brief=kind, Adjudicates=...)`), in
  `ksitting.KINDS` order: amendment, first-acceptance, done-when. Each section
  is composed alone and knows nothing of the others.
- **The templates.** The amendment template carries `{linked}` between
  `{rows}` and `{identity}`. The combined template has only `{sections}`, so a
  new amendment slot reaches it through the amendment section with no new slot
  there (S5 holds).
- **The measure, re-taken at `cf468ca8e`.** There are 144 requirement chains.
  The median is 10,561 characters and the 90th percentile about 43,000. The
  largest is SR-157 at 178,867 (99 rows), then SR-156 at 132,414 and SR-154 at
  110,863. The 95th percentile has moved: SR-146 grew to 69,494. The rank the
  spec's 59,637 came from is now SR-238, at 59,714. Eight chains exceed
  60,000: SR-146, SR-178, SR-239, SR-148, SR-227, SR-154, SR-156 and SR-157.

**Stale, and what this plan proposes instead (each is a decision in §12).**
- **"Named as shown above" for a first-acceptance chain.** The amendment
  section comes first in a combined sitting, so the first-acceptance section
  is below it. Such a chain is named "shown in the first-acceptance section of
  this sitting". Inside a chain the context does render, the only rows shown
  for judgement are the amendment section's own. A chain holding a row the
  first-acceptance section judges is one that section renders, so it is named
  whole. "Shown above for judgement" is right there (D6).
- **"A row no chain holds (a case verifying only interfaces)."** No such row
  is ever shown for judgement today. The chained path selects from
  `reaccept_model`, which walks requirement chains only, and the unchained
  path covers needs, assumptions and surrogates only. Such a row is named on
  the "Scoped, nothing to judge" line, or the scope refuses. On this tree no
  case verifies only interfaces, TC-279 (an observation case) has no
  `Verifies`, and no design row is orphaned. Its no-context line could not be
  reached, so this plan writes none. The underlying gap is named for a
  follow-up (D11).
- **A need no requirement names** gets nothing from S3's need entry, and S3
  gives it no line. It gets its own no-context line (D11).
- **"Each row with no context gets one line" beside "the section holds one
  fixed line" when no row has context.** Every brief shows at least one row,
  so per-row lines already keep the slot from being empty. Read together, the
  section opens with one line per shown row (its context, or why it has
  none), and adds the fixed line when no shown row has any (D12).
- **S1's "whole" against the identity.** S1 shows the unmoved accepted cells.
  The identity also covers the unmoved adjudicated links, and a blessing
  re-anchors them with the text: a case's `Verifies`, a design row's
  `SR-Refs` and `Constrains`, a requirement's `SN-Refs`, `Boundary-Refs` and
  `Constrains`. None is shown today unless it moved. This plan shows them too,
  marked as links, so the block is exactly what the identity covers (D2).
- **"TC-182's evidence."** `Evidence` is a silent trace cell, outside
  acceptance and outside the identity. Neither S1 nor this plan shows it, so
  that half of the forty-sixth sitting's request stays unmet (D3).
  `gap1_rows.py` on that sitting's tree: SN-037 gains `Need`, `Why` and
  `Priority`; TC-182 gains `Expected`, `Level` and `Tier`.
- **S5's case list.** TC-331 verifies LLR-167's scope-reading clause only:
  the route and the merge read one `Adjudicates` cell. None of its clauses
  touches the brief's content, so it is not re-cut. LLR-359 needs no change.
  Its composition refusal covers an identity-shaped line "anywhere else in its
  text", and a context row gets no identity line, which the new design row
  states (D15).
- **"The chain the acceptance model answers (IF-075)."** The model's entries
  carry only the rows that moved or owe; the whole chain is
  `trace.spine_chain`. Neither IF-075's contract text (the model and its
  assumption sibling) nor IF-089's (the registry load and analysis) names
  that call. The composer's first-acceptance arm already makes it under
  `Requests: IF-075`. This plan treats it as inside IF-075, as today, and
  changes no interface (D13).
- **S3's ancestors** list "the requirement, and for a case each row of the
  chain it verifies". In the requirement tree (`Parent`), a design row's
  parent design rows are ancestors too. This plan keeps them whole. No design
  row has a parent on this tree, so the extension measures nothing here (D5).
- **The stopgap's extras.** The forty-seventh sitting's appendix also carried
  SR-157 and LLR-003, rows SR-159's carve-out names in prose. S3's table does
  not produce them (§11, D19).

## 1. Ids

LLR-641 and TC-761, both `Drafted`, for the context (D1). LLR-642 to LLR-644
and TC-762 to TC-766 stay unminted. No SR, SN or IF id (D13, D14). After
minting, `trace.py --root . --bump-ids`.

## 2. The measure (base `cf468ca8e`; scratch prototype)

The figures are the prototype's: today's brief composed by the worktree's
code over each historical tree, plus the two additions emulated as this plan
specifies them, at a 60,000-character bound. The builder re-measures with the
real code at the close-out (§10).

| Sitting (tree) | Rows | Brief today | Gap 1 adds | Context | Brief after |
|---|---|---|---|---|---|
| 47th, WI-1158 (`9b95c87`) | SR-159, LLR-187, TC-182 | 36,889 | 2,730 | 59,288 | 98,907 (+168%) |
| 46th, WI-1150 (`0268e06`) | SN-037, SR-162, SR-159, LLR-187, TC-182 | 51,038 | 3,744 | 68,971 | 123,753 (+142%) |
| 43rd, WI-1144 (`988f181`) | TC-071; first acceptance TC-758 | 58,304 | 100 | 28,655 | 87,059 (+49%) |
| 41st, WI-1140 (`ed8939a`) | 4 amended; 2 first acceptances | 90,435 | 594 | 28,387, SR-253 named | 119,416 (+32%) |
| 40th, WI-1138 (`22d027f`) | 2 amended; 5 first acceptances | 291,083 | 245 | 140, SR-155 named | 291,468 (+0%) |
| 21st, WI-1101 (`c7c00a6`) | 7 amended, SN-026 among them; 8 first acceptances | 252,390 | 2,282 | 29,549, SR-154 compact | 284,221 (+13%) |
| 24th, WI-1107 (`7016245`) | 8 requirements; 4 first acceptances | 267,823 | 11,234 | 67,878, SR-154 compact | 346,935 (+30%) |
| 34th, WI-1126 (`2d33eb1`) | 19 amended; 3 first acceptances | 162,152 | 12,452 | 256,843, 4 compact, SR-252 named | 431,447 (+166%) |
| synthetic (`cf468ca8e`) | DA-003, SUR-001 | 11,322 | 791 | 155 | 12,268 (+8%) |

- The forty-sixth's emulated context holds exactly what its stopgap carried
  (69K). The forty-seventh's comes to 59K plus 2.7K of unmoved cells, against
  a 76K appendix. The appendix repeated the rows whole and added SR-157 and
  LLR-003.
- **Compaction.** SR-154's chain, 95,744 characters as the section would show
  it, compacts to 2,338. Its requirement, its judged design row and its judged
  case are listed by id, and 32 rows fall to one line each. The 34th sitting's
  SR-157 compacts from 174,375 to 10,422.
- The 34th grows most because its cases each verify rows in several chains,
  and S3 gives each case every chain that holds it (17 chains). That is what
  "an oversized sitting is split by the coordinator after a dry compose"
  covers.
- **Cost.** The compose takes 4.5 to 8 s on these trees. The context reuses
  the model and registries the arm has already loaded. It adds one inversion
  of every requirement's `spine_chain` and one needs load, expected well under
  2 s. The builder measures it.
- **WI-1149's own sitting** (`sim_rows.py`, §11) comes to about 170,000
  characters as a combined sitting under D1. Its context holds SR-144 whole
  (23,370), SR-148 compact (74,574 to 7,834), and SR-146 named, since the
  first-acceptance section shows it. Folded (D1's alternative) it is about
  133,000 characters, amendment only, with SR-146 whole in context at 49,510.

## 3. Gap 1: every shown row whole (Done-when 1)

**One helper for both paths.** `_unmoved_cells(rel, id_col, row, moved)` returns
`[(label, text)]` in cell-name order. It keeps each nonempty cell of the live
row that is not the id column, not `Status`, and not among `moved` (the moved
accepted cells' and moved links' names), and that `spine_cell_class` classes
accepted or that is in `record_rows.routed_cells(rel)`. A link's label is its
name plus ` (link)` (D2). That is the identity's own selection, so with the
moved cells' afters it is exactly what the identity digests.
- **Chained path.** `_judged_cells` returns the list always, never `None`.
  The `if links else None` condition goes.
- **Unchained path.** `_unchained_amended_rows` passes
  `unmoved=_unmoved_cells(rel, id_col, row, [c[0] for c in cells])` to
  `_cell_block`, so a need, assumption or surrogate is shown whole by the same
  helper.
- **Removed rows** keep `unmoved=None`: shown as today, by the recorded copy,
  with no unmoved label.
- **A row with nothing left unmoved** prints the label and `    - (none)`, as
  WI-1070's linked rows already do.
- The label becomes `  - Unmoved accepted cells and links (with the cells
  above, the row's whole judged text):` (D2; without D2 it stays as it is).

**The identity.** `_identity` is not touched, and its inputs (`chained`,
`unchained + removed`) are not touched. So each row's line is the digest of
its live row, as at the base. Two tests pin this (§8, G8 and G11). The
close-out diffs the identity blocks of the §2 sittings composed at base and
tip, and expects them byte-identical.

**Every tier is covered** by the one helper: requirement, design row, case,
need, assumption, surrogate. A removed row of any tier keeps its single form.

## 4. Gap 2: what each shown row is read against (Done-when 2 and 3)

### 4.1 Selection, S3's table

| Shown row | Read against |
|---|---|
| requirement | its own chain, and each need its `SN-Refs` names (live), whole |
| design row, case | the chain of each requirement whose chain holds it |
| need | each requirement whose `SN-Refs` names it, the row whole, without its chain |
| assumption, surrogate | nothing: "an assumption or surrogate is shown without a chain" |
| removed row (any tier) | nothing: "its removal is judged against its recorded copy, shown above" |
| need no requirement names | nothing: "no requirement names it" (D11) |

**"Each requirement whose chain holds it"** is computed by inverting
`trace.spine_chain` over every live requirement once per brief, so "chain" has
one home and the context cannot disagree with the first-acceptance section
about membership. Live structure is used, not the model's chain names, so a
design row whose `SR-Refs` link was re-pointed is read against the chain that
holds it now. The chain it left is in `{linked}`.

### 4.2 Rendering, each item once

The slot `{context}` holds:
1. **One opening line per shown row,** in the order `{rows}` shows them,
   naming what it is read against or which no-context case applies.
2. **The fixed line** `(no row shown above has a chain or a parent row to be
   read against)`, after the opening lines, only when no shown row has any
   (D12).
3. **Each wanted chain once,** in requirement-number order:
   - a chain the sitting's first-acceptance section renders is the one line
     `- chain of SR-x: shown in the first-acceptance section of this
     sitting`;
   - any other chain gets the first-acceptance head (`- chain of SR-x —
     title`) and its rows in `spine_chain` order;
   - a row the amendment section shows for judgement is
     `  - KIND ID: shown above for judgement`;
   - every other row is rendered whole by the first-acceptance renderer's own
     row function (§4.4), under its state label (§4.3), or compact (§5).
4. **Each wanted need once,** in number order, whole: `- SN SN-x [state]`
   and its nonempty cells. A need shown for judgement is
   `- SN SN-x: shown above for judgement`.
5. **Each requirement naming a shown need, once,** whole, without its chain.
   It reads `shown above for judgement` when it is a shown row, `shown whole
   in its chain above` when the section renders its chain, and `shown in the
   first-acceptance section of this sitting` when that section does.

A row in the section is never under judgement, gets no identity line, and the
template asks for no verdict line on it.

**Cross-section naming.** The first-acceptance section renders the chain of
each `accept` entry holding a row that is `Drafted`, in its scope and on a
released rung. The arm decides "the first-acceptance section renders this
chain" by applying that same predicate to the chain's rows, against the
first-acceptance scope the combined composer hands it (§4.5). The predicate
is the one the composer uses (§4.4), so the two cannot disagree. A combined
sitting whose first-acceptance section has no such row refuses whole, as
today. An amendment-only brief has no first-acceptance scope and names
nothing.

**The first-acceptance section is unchanged, byte for byte** (D7). It still
renders an amended row whole inside a chain it shows, labelled `accepted`
with its live text, as today. "Shown once" applies to what the amendment
section adds. The first-acceptance section is also composed alone for a
single-kind brief, and its own question needs its chains whole.

### 4.3 State labels (D10)

Each row the section shows whole or on one line carries one of three labels.
- `[accepted]`.
- `[accepted, amended since and not yet re-accepted]`. The row's accepted
  cells or adjudicated links differ from its recorded copy, outside this
  scope: a changed row of the model with a moved accepted cell or link
  (`_judged_cells` nonempty), or a need `tier_owing` reports `DRIFTED`. Its
  live text is shown, so it must not read as settled.
- `[awaiting a first acceptance]` (`kitlib.spine.is_drafted`).

### 4.4 Where the rendering lives (S5's cycle constraint; D8)

S5's first option. Three things move from the composer to the arm, so no
import changes direction:
- **`chain_head(sid, title)`**, the `- chain of {} — {}` line;
- **`chain_row_lines(kind, rid, full, label)`**, a row's head and its sorted,
  nonempty cells, whole: the two statements `_render_acceptance_rows` holds
  today;
- **`first_acceptance_judges(root, kind, rid, full, scope)`**: `Drafted`, in
  scope, and `_loop_accepts`, the expression that is `yours` today.

The composer's `_render_chain` and `_render_acceptance_rows` keep their scope,
dial, label and registry logic and call these three. Their output is
byte-identical. The context is assembled in the arm too, beside the rows it
describes, with no new module. The arm grows from 397 to about 570 SLOC,
under the 1,000 watch line. The composer stays at about 880.

The second option was rejected: the composer renders the context and hands
it to the arm. `_ASSEMBLERS` makes each arm the producer of every slot its
template declares, and an amendment-only brief has no composer step in which
to render it.

### 4.5 How the amendment section learns the first-acceptance scope (D9)

`combined_values` already builds a sub-row per kind. For the amendment kind
it also sets `sub[amendment_brief.FIRST_ACCEPTANCE_BESIDE] =
";".join(scopes.get("first-acceptance", ()))`. That key is set by the
composer alone: a leading-underscore key, as `IDENTITY_WRITTEN` is, that no
spec column produces. The arm reads it with `ksitting.scope_tokens`; it is
absent from every other row. `compose`'s signature, `_assemble`, the
`_ASSEMBLERS` call shape, the tests' assembler stubs and IF-115's contract do
not change.

### 4.6 Example (the forty-sixth sitting, abridged; the 21st's SR-154)

```
--- WHAT EACH SHOWN ROW IS READ AGAINST (context for the questions for its tier: not under judgement, and in no JUDGED-TEXT identity) ---
- SR SR-159: its own chain, and its needs SN-002, SN-012, SN-023
- SR SR-162: its own chain, and its need SN-037
- LLR LLR-187: the chain of SR-162
- TC TC-182: the chain of SR-162
- SN SN-037: each requirement naming it: SR-162, SR-185, SR-187, SR-188, SR-194, SR-211, SR-212, SR-219

- chain of SR-159 — Declared-architecture connectivity gaps are reported
  - SR SR-159: shown above for judgement
  - LLR LLR-041 [accepted]
    - Detail: Loads the interface registry; ...
    ...
- chain of SR-162 — Requirement boundary references resolve against the declared frame
  - SR SR-162: shown above for judgement
  - LLR LLR-187: shown above for judgement
  - TC TC-182: shown above for judgement
- SN SN-002 [accepted]
  - Need: ...
- SN SN-037: shown above for judgement
- SR SR-162: shown above for judgement
- SR SR-185 [accepted]
  - ...
- chain of SR-154 — Independent review routed across families (compacted: its length is 95,744 characters, over the 60,000-character bound; the requirement and the rows above each row shown for judgement are whole, every other row is on one line)
  - SR SR-154: shown above for judgement
  - LLR LLR-044: shown above for judgement
  - LLR LLR-045 [accepted]: Managed review dispatch
  - TC TC-046: shown above for judgement
  - TC TC-048 [accepted]: verifies SR-154;LLR-048
```

## 5. The compaction (Done-when 3; D4, D5)

- **Bound.** `CONTEXT_BOUND = 60_000` characters, one constant in the arm.
- **A chain's length.** The length of its head and rows as the section would
  show them whole, joined by line breaks, with rows shown for judgement listed
  by id. A chain at 60,000 or under is whole; over 60,000 it is compact.
- **Why 60,000.** It is the spec's measured 95th percentile, rounded. Today
  8 of 144 chains exceed it measured the first-acceptance way, and fewer
  measured the section's way, since the judged rows' text leaves the count.
  SR-146, the kit's prompt chain, is 69,494 the first-acceptance way and
  49,510 in WI-1149's own sitting. Every chain under SR-238's 59,714 is
  whole.
- **A compact chain's head** appends `(compacted: its length is N characters,
  over the 60,000-character bound; the requirement and the rows above each
  row shown for judgement are whole, every other row is on one line)`. N is
  written with thousands separators.
- **Kept whole:** the requirement, and each row above a row shown for
  judgement in that chain:
  - for a design row, its parent design rows (`llr_tree`'s `parent_of`, walked
    to the top);
  - for a case, each row of the chain its `Verifies` names, with those rows'
    parent design rows.

  A kept row that is itself shown for judgement stays listed by id.
- **Every other row** is one line: `  - KIND ID [state]: <title>` for a
  requirement or design row, with whitespace collapsed, and
  `  - TC ID [state]: verifies <Verifies>` for a case.
- **Nothing judged is cut.** The compaction is a function of the chain rows
  alone and is called only while `{context}` is built. `{rows}`, `{linked}`
  and `{identity}` are computed before it from inputs it does not receive.
  Test C13 composes the same brief with a chain on either side of the bound
  and compares those three slots. There is no whole-brief cap.

## 6. The template slot, the combined template, the catalogue, the RESYNC entry (Done-when 5)

**Amendment template** (`project-trajectory/prompts/adjudicate-amendment.template.md`):
- **Dispatcher notes, `{rows}`.** The sentence "A row with a moved link also
  lists ... (WI-1070)" becomes: every shown row the live registry carries
  also lists, after its moved cells and links, its other nonempty accepted
  cells and adjudicated links labelled unmoved, so its whole judged text is
  shown, inside its identity and never clipped; a removed row shows its
  recorded cells alone.
- **Dispatcher notes, `{context}` (new).** As §4 and §5 state it, with the
  60,000 bound named as `{linked}`'s notes name its 2,400. It is
  registry-derived, CONTEXT and never under judgement, and no context row
  has an identity line. It is filled even when no shown row has any context.
- **Body.** A new heading and slot between `{linked}` and the JUDGED TEXT
  heading:
  `--- WHAT EACH SHOWN ROW IS READ AGAINST (context for the questions for its tier: not under judgement, and in no JUDGED-TEXT identity) ---`
  then `{context}` on its own line (D17). The identity heading's "the rows
  listed as context above are not in it" stays true as written.
- **Body, the whole rows.** One sentence moves out of the LINKS paragraph and
  is widened: "Each row is shown whole: after its moved cells and links come
  its unmoved accepted cells and links, so you read each change against the
  row's whole judged text."
- **Body, a CONTEXT paragraph after LINKS.** It says what each tier is read
  against. It says a row shown for judgement is listed there by id, a chain
  the first-acceptance section shows is named, not repeated, and a long
  chain is compacted, its head saying so. It says each row carries its
  state, and an amended-since row is not settled text. It asks the judge to
  use the listing for the questions, judge only the rows shown above, and
  write no verdict line for a context row. It restates no number.
- **Body, the questions sentence.** "is judged by the questions for its tier,
  the same ones a first acceptance puts" gains ", reading what each row is
  read against as a first acceptance reads the chain".

**Combined template** (D16): one dispatcher-note sentence under
`{sections}`: the amendment section names, rather than repeats, a chain the
first-acceptance section shows. No visible text changes, and no slot.

**Catalogue.** `gen_prompt_catalog.py` regenerates `prompts/CATALOG.md`: the
amendment row gains `{context}`, and both digests move.

**RESYNC entry** (`project-trajectory/RESYNC_PACK.md` §3), anchored at the
base. `check_resync.py` is an iterate lint, so the entry lands with the
first commit that touches a shipped file and is completed in later commits;
editing its body adds no heading.

> ### The amendment brief shows each judged row whole and what it is read against: its chain or its parents, each once, a long chain compacted [since cf468ca8e]
>
> *(Anchored at the branch's base: the change lands in the commits after it.)*
>
> **What changed.** Every row the amendment brief shows for judgement (a
> requirement, design row, test case, need, assumption or surrogate) now
> lists, after its moved cells and links, its other nonempty accepted cells
> and adjudicated links under the "unmoved" label. Before, only a row with a
> moved link listed its unmoved accepted cells, and no row listed its
> unmoved links. A removed row is shown as before.
>
> After the rows the moved links name, a new section labelled context (not
> under judgement, and in no `JUDGED-TEXT` identity) opens with one line per
> shown row naming what it is read against. It then shows each item once:
> - for a requirement, its own chain (the requirement, every design row
>   below it and every test case verifying either) and its needs;
> - for a design row or test case, the chain of each requirement holding
>   it;
> - for a need, each requirement naming it, whole.
>
> A row shown for judgement is listed by id. In a combined sitting, a chain
> the first-acceptance section shows is named there instead. Each row
> carries its state. A chain over 60,000 characters is compacted: its
> requirement and the rows above the judged rows stay whole, every other row
> takes one line, and its head says so. The identity lines, every reader of
> a binding, and the first-acceptance section's text are unchanged.
>
> **What to do.** If you override `adjudicate-amendment.template.md`, add
> the `{context}` slot under its heading after `{linked}`, and carry the
> CONTEXT paragraph into your copy. The strict fill refuses an override
> without the slot, naming it, and the loop holds the amendment row until
> the slot is added. The template edits move the retained-session identity,
> so a retained adjudicator whose classes include the amendment or combined
> brief drains once. Amendment briefs grow (on the kit's own sittings, from
> nothing to about 170%), so dry-compose a large sitting and split it. If
> you appended chains to amendment sittings by hand, stop.
>
> **Kit-owned files — overwrite:** `scripts/amendment_brief.py`,
> `scripts/adjudicate_brief.py`, `prompts/adjudicate-amendment.template.md`,
> `prompts/adjudicate-combined.template.md`, `prompts/CATALOG.md`.
>
> **Project-owned files — edit:** none.

## 7. The rows (Done-when 4)

Each text below was checked against the three row rules. It names no code
file, module, function, symbol, flag or test name. Each clause maps to a test
in §8. Each child was read against its parents (LLR-167 and LLR-641 against
SR-146; TC-161 and TC-761 against their rows). The texts avoid the
requirement-form words (`trace_text`'s vague and open-ended lists) and carry
no `shall`.

### LLR-167 (Accepted; Detail and Rationale amended; title, links, test refs unchanged)

- **Detail, one sentence replaced.**
  - Was: "A row with a moved link is also shown with each of its other nonempty
    accepted cells as it now reads, after its moved cells and labelled
    unmoved, so the judge reads the link against the row's whole accepted
    text; a row whose moved cells are all accepted cells is shown with those
    cells alone."
  - Becomes: "Every shown row the live registry still carries, a requirement,
    design row, test case, need, assumption or surrogate alike, is also shown
    with each of its other nonempty accepted cells and adjudicated links as it
    now reads, after its moved cells and links and labelled unmoved, so the
    judge reads each change against the whole text the row's judged-text
    identity covers; a row with none left unmoved says so under that label."
    (Without D2: "accepted cells" alone, and "the row's whole accepted text".)
  - The removal sentence is unchanged. "The live registry still carries"
    leaves a removed row in its one recorded form (G7).
- **Rationale, one clause replaced.**
  - Was: "It shows that row's whole accepted text and the rows its links name
    because the question it asks of a link cannot be answered from a link's
    ids or a link-only row's empty diff;"
  - Becomes: "It shows every shown row's whole judged text because a blessing
    re-anchors the whole row, so a cell the sitting was not shown would be
    re-anchored unread, and it lists the rows a moved link names because the
    question it asks of a link cannot be answered from a link's ids;"
- Under D1, LLR-167 does not point at LLR-641. A pointer would be a clause
  TC-161 cannot drive. The new row stands on its own.

### TC-161 (Accepted; Method and Expected amended; Verifies unchanged; Evidence regenerated)

- **Method, the unmoved sentence.**
  - Was: "the link-only row and the row with both are each shown with their
    other nonempty accepted cells after their moved cells, labelled unmoved
    and no moved cell repeated, the row whose accepted cell alone moved is
    shown with that cell alone, and each such row's shown cells and links,
    with its unmoved links, digest to its judged-text line."
  - Becomes: "each of the three, and a requirement, a test case, a need, an
    assumption and a surrogate row whose accepted cell moved, is shown with
    its other nonempty accepted cells and adjudicated links after its moved
    cells, labelled unmoved, marked as links where they are, and no moved
    cell repeated, a row with none left unmoved saying so, and each shown
    row's cells and links as shown digest to its judged-text line."
- **Method, the removal.** "is briefed as a removal, in a chained and an
  unchained tier" becomes "is briefed as a removal, with its recorded cells
  alone and no unmoved label, in a chained and an unchained tier".
- **Method, the combined sitting.** "a combined sitting's amendment section
  shows a link-only row with its unmoved accepted cells and lists once the
  rows its links name" becomes "a combined sitting's amendment section shows
  a link-only row and a row whose accepted cell alone moved each with its
  unmoved cells and links, and lists once the rows its links name".
- **Expected.** "shows a row with a moved link with its whole accepted text,"
  becomes "shows every shown row the live registry carries with its whole
  judged text, a removed row with its recorded cells alone,".
- **Evidence** is regenerated by `trace.py --root . --regen-evidence`. It is
  a silent trace cell.

### LLR-641 (new, Drafted; SR-Refs SR-146; TestRefs TC-761; phase 6)

**Title:** "The amendment brief shows what each judged row is read against: its
chain or its parents, each once, a long chain compacted".

**Detail:** "After the listing of the rows the moved links name, the
amendment brief shows, in a section labelled as context that is not under
judgement and is in no judged-text identity, what each row it shows for
judgement is read against, and it asks for no verdict line on a row that
section shows. A shown requirement is read against its own chain and each
need it names; a shown design row or test case against the chain of each
requirement whose chain holds it; and a shown need against each requirement
that names it, each such requirement shown whole without its chain. A
requirement's chain is the requirement, every design row below it in the
requirement tree and every test case verifying either, each row with the
cells the first-acceptance brief shows for it. The section opens with one
line per row shown for judgement, naming what that row is read against or,
for a row with nothing to be read against, which case applies: an assumption
or surrogate, shown without a chain; a removal, judged against its recorded
copy; or a need no requirement names. A brief none of whose shown rows has
anything to be read against says so on one further line. Each chain, need
and requirement is shown once however many shown rows name it, and a row in
it that the brief shows for judgement is listed by its identifier as shown
above. In a combined sitting, a chain holding a row the sitting's
first-acceptance section judges is named as shown in that section and not
repeated, and so is a requirement whose chain that section shows. Each row
the section shows is labelled with its state: accepted; accepted, with its
accepted text or adjudicated links amended since its recorded copy and not
yet re-accepted; or awaiting its first acceptance. A chain's length is that
of its head and rows as the section would show them whole; a chain longer
than 60,000 characters is shown compact, and one of 60,000 characters or
fewer is shown whole. A compact chain's head says it was compacted and gives
that length; its requirement stays whole, and so does each row above a row
shown for judgement in it: a design row's parent design rows, and each row a
test case verifies with that row's own parent design rows. Every other row
of a compact chain is shown on one line: a requirement or design row by its
identifier, state and title, a test case by its identifier, state and the
rows it verifies. Compaction cuts nothing judged: the rows shown for
judgement, the listing of the rows the moved links name and the identity
lines read the same whether or not a chain is compacted."

**Rationale:** "Whether a MEANING row's new text is one to bless is judged by
the questions for its tier, which read upward, sideways and downward, so the
row's own text is not enough: the judge needs what a first acceptance is
shown, the parents the row decomposes, its siblings and the cases verifying
them. The chain is context outside every identity because its rows are
judged at their own sittings, and binding them would let an edit to a
sibling refuse a held act on the row. A chain is shown once, and named where
the sitting's first-acceptance section already shows it, so one sitting does
not carry the same chain twice. A row's state is shown because a sibling's
amended text has not been blessed and must not read as settled context. The
bound keeps one large chain from crowding out the rows under judgement while
most chains show whole, and the rows a judged row derives from stay whole
because they are what its blessing is judged against."

**Parent check.** SR-146 obliges every brief to be a shipped, reviewable,
strictly filled prompt. LLR-167's brief-content clauses all decompose it, and
this row is one more: the slot is declared and always filled. It adds a
section, its selection and its bound. It contradicts nothing in SR-146 and
names no file. The combined sitting's cross-section naming touches SR-232
("preserves each kind's own ... evidence"). The evidence stays in the one
sitting, as LLR-360 already carries the perspectives once (D14).

### TC-761 (new, Drafted; Verifies SR-146, LLR-641; Integration; Smoke; Automated)

**Method:** "Over a project whose recorded copy accepts several requirement
chains, one holding a parent design row with a child, compose amendment
briefs, single-kind and as a combined sitting's amendment section, scoped to:
a requirement naming two needs; the child design row; a test case verifying
a design row of one requirement and a second requirement; a need three
requirements name, one of them also shown for judgement and one whose chain
the section shows; a need no requirement names; an assumption; a surrogate;
a removed design row; and two design rows under one requirement. Read the
section's opening line for each shown row, and compose a brief scoped to an
assumption alone. Read each chain, need and naming requirement, the rows
shown for judgement within them, and the state of an accepted row, of an
accepted row whose accepted cell moved outside the scope and of a Drafted
row, and compare a chain row's cells with those a first-acceptance brief
shows for the same row. Compose a combined sitting whose first-acceptance
section judges a Drafted case in the chain of an amended design row, that
chain's requirement naming an amended need, and one whose first-acceptance
case sits in another chain. Pad one chain, holding an amended case that
verifies the child design row, so its length in the section is 59,999,
60,000 and 60,001 characters, and read it each time; compose that brief with
the chain under and over the bound and compare its rows, its listing of the
rows the moved links name and its identity lines. Read the amendment
template's heading over the section and its instruction for a row the
section shows, and the identity lines of every brief above."

**Expected:** "Each shown row's opening line names what it is read against or
its no-context case, and the assumption-only brief adds the line saying no
shown row has anything to be read against. Each chain, need and naming
requirement is shown once, whole, each chain row with the cells the
first-acceptance brief shows for it, each row labelled with its state, and a
row shown for judgement is listed by its identifier as shown above; a
requirement whose chain the section shows is named as shown there. In the
first combined sitting the chain and the requirement the first-acceptance
section shows are each named as shown in that section and not repeated; in
the second the chain is shown. The padded chain is whole at 59,999 and
60,000 characters and compact at 60,001: its head states the compaction and
its length, the requirement, the child design row and its parent are whole,
and every other row is on one line in its tier's form. The rows, the listing
and the identity lines are the same either side of the bound. The template
labels the section as context, not under judgement and in no identity, and
asks for no verdict line on its rows; no brief has a judged-text line for a
row only the section shows."

**Evidence:** regenerated from the new module's tags.

### Confirmed against the registries, not changed

- **LLR-359.** Its composition refusal ("whether in a shown row's cell ...
  or anywhere else in its text") already covers a context cell. Its "one
  judged-text identity line for each row it shows for judgement" is
  unchanged. TC-398's and TC-461's texts are unchanged; one guard test
  joins TC-398's tag (C16), so its Evidence regenerates.
- **TC-331** (LLR-167's scope-cell clause), **TC-327** and **LLR-310** (the
  combined sitting still composes each kind through the shared composer, in
  fixed order), **LLR-565** and **TC-664** (the judged rows still come from
  the model), **LLR-271**, **LLR-273**, **TC-171** (the template still names
  the activity log as left out).

### Folded instead (D1's alternative)

LLR-641's Detail would follow LLR-167's listing sentences as written, and its
Rationale would join LLR-167's. TC-761's Method and Expected would join
TC-161's after the listing clauses, with C1 to C15 tagged TC-161. No id would
be minted. The sitting would be amendment-only, about 133,000 characters.

## 8. The tests, each with its one-line breakage

"Red" means failing on the base before the code. Each red line and each
breakage below is run and quoted in the Deliverable. A breakage is the
smallest code change the test must catch; the builder quotes the one it ran.
All tests run in process.

**Gap 1, tagged TC-161.** Fixtures: `routed_link_fixtures.py` gains a moved
requirement cell and a moved case cell (beside LLR-001 to LLR-004); the
need, assumption and surrogate fixtures of `test_adjudicate_brief.py` are
reused.

| # | Test (module) | Clause | One-line breakage |
|---|---|---|---|
| G1 | `test_a_row_whose_accepted_cell_alone_moved_is_shown_whole` (links; replaces `..._lists_no_unmoved_cells`) | a design row whose accepted cell alone moved is shown whole | restore `... if links else None` in `_judged_cells` |
| G2 | `test_a_moved_requirement_and_case_are_shown_whole` (links) | requirement and case tiers | the same |
| G3 | `test_a_rows_unmoved_links_are_listed_and_marked` (links) | unmoved links shown, marked (D2) | drop the routed-cell arm from `_unmoved_cells` |
| G4 | `test_a_need_is_shown_whole` (adjudicate_brief) | need tier | `_unchained_amended_rows` calls `_cell_block(head, cells)` |
| G5 | `test_an_assumption_and_a_surrogate_are_shown_whole` (adjudicate_brief) | assumption and surrogate tiers | the same |
| G6 | `test_a_row_with_none_left_unmoved_says_so` (links; reworks `..._every_accepted_cell_moved_lists_none`) | says so | drop `or ["    - (none)"]` in `_cell_block` |
| G7 | `test_a_removed_row_is_shown_by_its_recorded_cells_alone` (adjudicate_brief) | removal as today, no unmoved label | `_removed_amended_rows` passes `unmoved=[]` |
| G8 | `test_each_shown_rows_cells_digest_to_its_identity_line` (links; changed to every tier, no unmoved links added by hand) | the whole text the identity covers | drop `"Status"` from `_unmoved_cells`' skip set |
| G9 | `test_a_combined_sitting_shows_each_amended_row_whole` (links) | combined section | as G1 |
| G10 | `test_the_template_says_each_row_is_shown_whole` (links) | template sentence and notes | revert the template's whole-row sentence |
| G11 | `test_the_amendment_brief_states_each_shown_rows_digest` (adjudicate_brief, TC-398's; widened to need, assumption, surrogate and removed rows) | identity lines unchanged (Done-when 1) | `_identity` digests the moved cells only |

**Changed tests.**
- `test_the_brief_shows_each_moved_link_beside_its_accepted_cells`: its exact
  LLR-002 block gains `    - SR-Refs (link): SR-002` (D2) and the reworded
  label.
- `test_done_when_blessing.py`'s amendment stub returns `context`.
- `test_prompts.py`'s slot-notes rule is a guard for `{context}`.

**Gap 2, tagged TC-761.** These go in a new module,
`tests/test_amendment_context.py` (the `smoke` mark), over a new fixture,
`tests/amendment_context_fixtures.py`, built on `routed_link_fixtures`'
writers. Before the record is taken, the fixture writes:
- three requirement chains, one holding a parent design row with a child;
- two needs, and a need no requirement names;
- the assumptions registry (DA-001, SUR-001);
- a Drafted case;
- a sibling row whose accepted cell then moves outside the scope.

A helper pads one sibling's cell to a target chain length.

| # | Test | Clause | One-line breakage |
|---|---|---|---|
| C1 | `test_each_shown_row_opens_the_section_with_what_it_is_read_against` | opening lines, the three no-context cases | the removal branch dropped from the opening line (a removed design row reads as a chain line) |
| C2 | `test_a_brief_with_nothing_to_read_against_says_so` | the fixed line | the `if not items` append removed |
| C3 | `test_a_requirement_is_read_against_its_chain_and_needs` | requirement | the needs left out of a requirement's wants |
| C4 | `test_a_design_row_and_a_case_are_read_against_each_chain_holding_them` | design row (child below parent), case in two chains | holders read from `Verifies`' requirement ids alone |
| C5 | `test_a_need_is_read_against_each_requirement_naming_it` | need; a judged requirement by id; a requirement whose chain is shown named | the judged check skipped for naming requirements |
| C6 | `test_a_chain_two_rows_share_is_shown_once` | once | the wanted chains kept as a list, not deduplicated |
| C7 | `test_a_row_shown_for_judgement_is_listed_by_id_in_its_chain` | by id | the context renders a judged row whole |
| C8 | `test_a_chain_row_reads_as_the_first_acceptance_brief_shows_it` | the first-acceptance cells | the context's row renderer sorts cells differently, or skips `Status` |
| C9 | `test_each_row_carries_its_state` | three labels | the amended-since arm dropped |
| C10 | `test_a_chain_the_first_acceptance_section_shows_is_named_not_repeated` | combined naming, chain and requirement; the other chain shown | the first-acceptance scope read as empty |
| C11 | `test_a_chain_at_the_bound_is_whole_and_one_over_is_compact` (59,999, 60,000, 60,001 with the shipped constant) | the bound | `>` made `>=` |
| C12 | `test_a_compact_chain_keeps_what_its_judged_rows_derive_from` | the head and its length, the requirement, the child and its parent whole, one-line forms per tier | the parent walk dropped from the ancestors |
| C13 | `test_compaction_cuts_nothing_judged` | rows, listing and identity equal either side | candidate: the compaction narrows the shown-row list in place (`shown[:] = kept`), so the not-shown line moves |
| C14 | `test_no_context_row_gets_an_identity_line` | no identity | `_identity` handed the context chains' rows |
| C15 | `test_the_template_labels_the_context_and_asks_no_verdict_on_it` | heading, CONTEXT paragraph | the heading's "not under judgement" removed |

**Guards.**
- C16, tagged TC-398, in `test_judged_identity_lines.py`:
  `test_a_context_cell_holding_an_identity_line_refuses_the_brief`. It is
  green from its first run. The composer's refusal reads the whole text, and
  no single line in the arm can break it.
- The renderer move (§10, commit 3). The existing first-acceptance tests
  (`test_the_first_acceptance_brief_carries_the_WHOLE_CHAIN` and the rest of
  TC-161's first-acceptance cases) are the guard, plus C8. The close-out
  compares the first-acceptance sections at base and tip byte for byte.

**Run per commit (HANDOFF §5 rule 5):**
- `run_menu.py iterate`;
- every module importing `amendment_brief` or `adjudicate_brief` (grep and
  `trace.py --tests-for`, about 28 modules);
- `test_prompts`, `test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet` and `test_dogfood_sync`;
- `trace.py --root . --strict` and `check_trajectory.py --root . --strict`.

Not the unfiltered suite. Under the smoke rule, the new module is in the smoke
tier only through its mark, and no budget is re-stamped.

## 9. Code, file by file

- **`project-trajectory/scripts/amendment_brief.py`.**
  - `import record_rows`. It is a leaf of CMP-006, and the CMP-008 to CMP-006
    pair is already declared through IF-075, IF-123, IF-124 and IF-129. The
    builder confirms `check_trajectory.py --strict` and the cross-component
    count stay clean, and stops and reports otherwise.
  - The shared `_unmoved_cells(rel, id_col, row, moved)`, with `_judged_cells`
    and `_unchained_amended_rows` calling it (§3), and the reworded `UNMOVED`.
  - `chain_head`, `chain_row_lines` and `first_acceptance_judges` (§4.4).
  - `FIRST_ACCEPTANCE_BESIDE`, `CONTEXT_BOUND = 60_000`, `NO_CONTEXT` and the
    three state labels.
  - The context, built in small functions under the complexity limit:
    - `_context`, the slot;
    - `_holders`, inverting `spine_chain`;
    - `_wants`, each shown row's opening line and items;
    - `_amended_since`;
    - `_first_acceptance_chains`;
    - `_context_chain`, whole or compact;
    - `_ancestors`.
  - `amendment_values` returns `context`.
  - The module docstring gains a paragraph "WHAT EACH SHOWN ROW IS READ
    AGAINST (WI-1149)". The `Implements:` tags are `SR-146, LLR-167` for gap
    1 and `SR-146, LLR-641` for the context. The header's `Requests:` line is
    unchanged.
- **`project-trajectory/scripts/adjudicate_brief.py`.**
  - `_render_chain` and `_render_acceptance_rows` call the arm's three
    functions.
  - `combined_values` sets `FIRST_ACCEPTANCE_BESIDE` on the amendment
    sub-row.
  - `combined_values` docstring and `Implements:` gain `LLR-641`.
- **Templates:** amendment and combined (§6).
- **`project-trajectory/prompts/CATALOG.md`:** regenerated.
- **Registries:** LLR-167 and TC-161 amended; LLR-641 and TC-761 added;
  `docs/id-watermark` bumped.
- **Tests and fixtures:** §8.
- **`project-trajectory/RESYNC_PACK.md`:** §6.
- **The close-out files:** the spec's Deliverable and its move to
  `docs/archive/work/complete/`, and `docs/log.d/WI-1149-amendment-brief-chain.md`.
- **No decisions record** (`docs/decisions/maint-wi-1149.toml`). Every
  choice is stated by a row or by this plan once it is approved.

## 10. Branch, commits, close-out and landing

One branch, `maint/wi-1149`. Every commit runs with the hooks on and is
green under §8's per-commit run. Every commit that changes what a generated
view reads first runs `trunk_step.py --root . --regen`.

1. **The plan** (the coordinator commits it, with its approval line).
2. **Gap 1.** This commit holds:
   - §3's code and the template's whole-row sentence and `{rows}` notes;
   - G1 to G11 and the changed tests;
   - LLR-167's and TC-161's §7 text, with TC-161's Evidence regenerated;
   - the catalogue;
   - the RESYNC entry, first form, with its final title.

   Red first: the gap-1 tests fail on the base, and the Deliverable quotes
   their lines.
3. **The renderer moved.** `chain_head`, `chain_row_lines` and
   `first_acceptance_judges` go into the arm, and the composer calls them.
   There is no behaviour change. The existing first-acceptance tests, the
   import and size ratchets, and a scratch byte comparison of composed
   first-acceptance briefs before and after the move are the evidence.
   Under D7 the first-acceptance section is byte-identical. C8 lands in
   commit 4, because its tag, TC-761, does not exist until then.
4. **Gap 2.** This commit holds:
   - §4 and §5's code, and the combined composer's hand-over;
   - the `{context}` slot, heading, notes and paragraphs, and the combined
     template note;
   - C1 to C16 and the new fixture;
   - LLR-641 and TC-761 `Drafted`, then `trace.py --bump-ids` and the
     Evidence regenerated;
   - the catalogue;
   - the RESYNC entry completed.

   Red first: C1 to C15 fail on commit 3's tree.
5. **The close-out.** The spec's `## Deliverable`, then `spec_move.py` to
   `complete/` and the log fragment. The Deliverable holds:
   - the commits, the red lines, and each breakage quoted with the test
     that caught it;
   - the measure (below) and the tests run, with their summaries;
   - the dry run;
   - the acts owed: amendments LLR-167 (Detail, Rationale) and TC-161
     (Method, Expected); first acceptances LLR-641 and TC-761;
   - anything left, D11's gap among it.

**The measure, at the close-out.**
- Export the base's scripts (`git archive cf468ca8e
  project-trajectory/scripts`) into scratch.
- Compose the §2 sittings over their historical trees with the base code and
  the tip code.
- Report the brief, amendment-section and context sizes, and the compacted
  and named chains.
- Diff the identity blocks, which should be byte-identical (Done-when 1).
- Diff the first-acceptance sections, which should be byte-identical (D7).
- Measure the compose time.

**The dry run, before the close-out (HANDOFF §9).**
1. In a throwaway clone of the branch tip, in the builder's scratch, set
   LLR-641 and TC-761 to `Accepted`.
2. Run `intake.py snapshot --accepts
   "docs/requirements/low-level-requirements.toml=dry;docs/test/test-cases.toml=dry"
   --reaccepts LLR-167,TC-161`. TC-182 and SN-037 print as left owed, as
   expected.
3. Run `trace.py --root . --strict` and `check_trajectory.py --root .
   --strict`. Both must exit 0, and the flip must arm no form finding.
4. Compose the sitting's combined brief, its four tokens over the tip, with
   a scratch driver calling `adjudicate_brief.compose`. Record its size and
   its sections' sizes.
5. Discard the clone.

**Review, then landing (HANDOFF §4 and §7).** The coordinator reviews: Sol
reads the whole diff, and Hydrogen high reads the prose (the rows, the
templates, the RESYNC entry, the closing prose). Fixes go on the branch.
Then:
1. `git merge --no-ff --no-commit maint/wi-1149` on trunk.
2. `trunk_step.py --root . --regen` and `git add -A`.
3. Run the hook's own steps on the staged merge.
4. `landing_checks.py --work-item WI-1149 --tip maint/wi-1149`, the
   unfiltered suite, in the background.
5. `landing_checks.py --verify`.
6. The merge commit, with its `Landing-Checks:` line.
7. The regen commit.

`check_resync` is judged on the branch, not at the merge.

## 11. The sitting

- **Rows.**
  - Amendments: LLR-167 (Detail, Rationale) and TC-161 (Method, Expected;
    its Evidence is silent).
  - First acceptances: LLR-641 and TC-761, both under SR-146.
  - So the sitting is **combined**: `adjudicates = ["amendment:LLR-167",
    "amendment:TC-161", "first-acceptance:LLR-641",
    "first-acceptance:TC-761"]`. It is no decomposition round: no
    requirement awaits a first acceptance, and no need is amended.
- **Its brief, composed by the new code** (prototype figure, about 170,000
  characters).
  - The amendment section shows LLR-167 and TC-161 whole. Their context is:
    - SR-144's chain whole (about 23,000);
    - SR-148's compact (74,574 to about 7,800);
    - SR-146's named, since the first-acceptance section renders it whole
      (about 89,000 characters there, with both new rows).
  - Folded instead (D1's alternative), it is amendment-only and about
    133,000.
- **No stopgap appendix.** The rows are whole, and their chains are in the
  brief. The coordinator's scratch steps retire. At the landing, the
  coordinator retires HANDOFF §9's "an amendment sitting needs the chain
  beside the brief" and §0's stopgap note on trunk. What the new code does
  not carry, and nothing in S3 asks for:
  - rows a judged cell names only in prose (the forty-seventh's SR-157 and
    LLR-003);
  - a case's `Evidence` (D3).

  Adding either to a later sitting is the coordinator's call for that
  sitting, not a standing practice (D19).
- **The dry run before filing** (the coordinator's, on trunk after the
  landing): the same act copy in a throwaway clone, then `trace.py
  --strict`.

## 12. Decisions for the coordinator

- **D1. Rows.** A new design row, LLR-641, and case, TC-761, carry the
  context (gap 2). LLR-167 and TC-161 are amended for gap 1 only. The
  context is one obligation with its own selection, its own bound and
  boundary fixture, and its own cross-section rule, as LLR-638 carries the
  component-context block. The split keeps LLR-167's amendment to one Detail
  sentence and one Rationale clause, and a finding on the context cannot
  hold back LLR-167's re-anchor. Alternative: fold everything into LLR-167
  and TC-161 (§7 "Folded instead"; WI-1070's D8 precedent). That mints no
  id, but LLR-167 grows by about 2,700 characters and TC-161 by about
  1,500.
- **D2. "Whole" is what the identity covers.** The unmoved accepted cells
  and the unmoved adjudicated links are shown, the links marked, and the
  label reworded. That is the spec's own reason (a blessing re-anchors the
  whole row), and it shows a case's `Verifies`, which no amendment brief
  shows today unless it moved. The shown block then digests to the identity
  line with nothing added by hand. Alternative: unmoved accepted cells only,
  S1's words.
- **D3. Trace cells stay unshown.** A case's `Evidence`, `Phase`,
  `TestRefs` and the rest are outside acceptance and the identity, and
  LLR-167's "a moved trace cell no adjudicator judges is not shown" stands.
  So the forty-sixth's "TC-182's evidence" is not met here. Alternative: a
  third list of the row's other cells as context. That reverses that clause
  and `test_an_unjudged_trace_cell_never_reaches_the_judge`.
- **D4. The bound is 60,000 characters.** It is measured on the chain as the
  section would show it whole, rows under judgement listed by id. A chain of
  60,000 is whole. Today 8 of 144 chains exceed it measured the
  first-acceptance way. Alternatives: 40,000 (about the 90th percentile; 18
  chains) or 70,000 (just above today's interpolated 95th, 68,027; 7
  chains).
- **D5. A design row's parent design rows** are kept whole in a compact
  chain, besides S3's "the requirement, and for a case each row it
  verifies". It is inert on this tree, where no design row has a parent, but
  the shipped requirement tree allows them.
- **D6. Naming direction.** A chain the first-acceptance section renders is
  "shown in the first-acceptance section of this sitting", since that
  section follows. The amendment section's own rows are "shown above for
  judgement", which are the only judged rows a rendered context chain can
  hold. S3's "shown above" for a first-acceptance chain is stale.
- **D7. The first-acceptance section is unchanged, byte for byte.** It still
  shows an amended row whole inside a chain it renders, labelled `accepted`.
  "Shown once" governs what the amendment section adds.
- **D8. Where the rendering lives.** The chain head, the row renderer and the
  first-acceptance predicate move into the arm, and the composer's
  first-acceptance arm calls them (S5's first option). The context is
  assembled in the arm, with no new module (397 to about 570 SLOC).
- **D9. The hand-over.** The first-acceptance scope reaches the amendment
  section on the sub-row the combined composer already builds, under a key
  only the composer sets. `compose`, `_assemble`, the stubs and IF-115 are
  unchanged. Alternative: a keyword through `compose` and `_assemble`, which
  is explicit but changes the composer's call signature, its contract text
  and the test stubs.
- **D10. Three state labels:** accepted; accepted, amended since and not yet
  re-accepted; awaiting a first acceptance. They keep an unblessed sibling's
  live text from reading as settled context. Alternative: the
  first-acceptance labels the stopgap used (`accepted` and the outside-scope
  label). Those call a drifted sibling accepted, and a Drafted one "another
  adjudication's row" even when no row is minted for it.
- **D11. No-context cases.** They are an assumption or surrogate, a removal,
  and a need no requirement names (added). S3's "a row no chain holds" gets
  no line, because no such row is ever shown. **A pre-existing gap, for a
  follow-up row:** an amended case or design row that no requirement chain
  holds is never briefed for judgement. It is named "nothing to judge", or
  the scope refuses, so its amendment can only be held. File it, or leave it
  as found?
- **D12. Every shown row gets an opening line,** and the fixed line is added
  when no row has context. That is S3's two sentences read together.
- **D13. No interface change.** The whole-chain read (`spine_chain`) is the
  composer's existing call under IF-075, though neither IF-075's contract
  text nor IF-089's names it. The arm's `trace` import exists already, and
  its new `record_rows` import (D2) is inside the declared CMP-008 to
  CMP-006 pair. Alternative: amend IF-075's contract to name the
  whole-chain answer. That is the row, the contract body in `trace.py` and
  the interface reference, all in CMP-006. Optionally, file that as its own
  row.
- **D14. LLR-641's parent is SR-146 alone,** as LLR-167's brief-content
  clauses are. No SR is minted. Alternative: also SR-232, for the
  cross-section naming, which would put SR-232's chain into the sitting's
  first-acceptance section too.
- **D15. LLR-359 is unchanged, and TC-331 is not re-cut** (S5's list is
  stale there). TC-398's text is unchanged, and it gains one guard test, so
  only its Evidence regenerates.
- **D16. The combined template's dispatcher notes gain one sentence,** so
  its digest moves and it joins the overwrite list. Alternative: leave it
  untouched.
- **D17. The slot is `{context}`,** under `--- WHAT EACH SHOWN ROW IS READ
  AGAINST (...) ---`, between `{linked}` and `{identity}`.
- **D18. Commit order:** gap 1, the renderer moved, gap 2, the close-out.
  Each is green under the iterate run. The RESYNC entry lands in the first,
  because `check_resync` is an iterate lint.
- **D19. The sitting** is combined (§11), about 170,000 characters, with no
  appendix. At the landing, the coordinator retires the HANDOFF gotcha and
  the §0 stopgap. Rows a judged cell names only in prose, and a case's
  `Evidence`, are the coordinator's call per sitting.

## 13. The coordinator's answers (2026-12-11)

Approved, every decision as recommended. The builder builds this plan as
written, with these readings:
- **D1** yes: LLR-641 and TC-761 (Drafted) carry the context; LLR-167 and
  TC-161 are amended for gap 1 only.
- **D2** yes: "whole" is what the identity covers, the unmoved links shown
  and marked.
- **D3** yes: trace cells stay unshown. The operator's "shown whole" is read
  as the row's whole judged text, which is what a blessing re-anchors.
  LLR-167's clause and `test_an_unjudged_trace_cell_never_reaches_the_judge`
  stand. A sitting that needs a case's `Evidence` gets it appended by the
  coordinator (D19).
- **D4** yes: 60,000 characters, measured as stated; a chain of exactly
  60,000 is whole.
- **D5** yes: a design row's parent design rows are its ancestors, as S3's
  "ancestors" already says; no wider reading.
- **D6 to D10** yes, as recommended.
- **D11** yes for the no-context cases. The pre-existing gap (an amended
  case or design row no requirement chain holds is never briefed) is
  recorded in the queue-drill hand-off as found, not filed in this row.
- **D12 to D18** yes, as recommended. **D13's** optional IF-075 contract
  row is recorded as found, not filed.
- **D19** yes: a combined sitting with no stopgap appendix; the coordinator
  retires the hand-off's stopgap note at the landing.
