## 2026-12-12 — WI-1012: the light spine, stakeholder needs and open items with no work item (three of five boxes; the row stays queued)

Deferred open items: none — the two questions this row owes the operator are
written in [the plan](../plans/WI-1012/plan.md) ("Owed to Peter"), not filed
as open items.

Built on the maintenance branch `maint/wi-1012`, cut from `claude_online` at
`a8c6e378c`, outside the lane workflow: no claim, no lane review rounds, every
commit through the hooks.

- **The scope** ([plan](../plans/WI-1012/plan.md)). The row was never
  scope-critiqued, so the plan settles it. The variant is a documented subset,
  `ADOPTING.md` §8, not a bootstrap profile. Its opt-in is the existing dial
  `[checks] trajectory_check = false`. A ruled light-spine item is carried
  when it reads `implemented`, when its `follow_up` cell is set, or when a
  later item names it.
- **What a scratch scaffold showed first.** With a need and a pending item and
  no work item, the hook's floor failed on the uncited item. With the dial
  declared it passed, but `docs/open-items.html` showed no card and named an
  error no check there reports.
- **The change.** `kitlib.spine.open_item_queue` takes `every_pending`, and
  `pending.open_item_queue` sets it from the dial. Under it every pending item
  is a card and none is uncited. A card with no citer has no Holds field, and
  the status block's bullet has no holds note. With the dial on, the page and
  the block are byte-identical.
- **Rows** (all Drafted): SR-263 (under SN-012), LLR-737, TC-886, TC-887.
  IF-073, IF-074, LLR-118 and LLR-299 are not amended.
- **Docs.** `ADOPTING.md` §8; the open-items template's light-spine and
  placeholder paragraphs; the dial's comment in `process.toml.template`; a
  RESYNC entry.
- **Boxes.** Ticked: the documented way in, the `pending -> ruled ->
  implemented` life with the checks green, and the template's comment. Open:
  the IF-073 question (written out, not yet put to the operator) and
  HomeHub's adoption (not reachable from this session). The spec stays in
  `docs/work/queued/`: an open row carries no Deliverable (R-A), and
  `partial/` is for a lane that stopped early and owes a handback report and a
  successor.
