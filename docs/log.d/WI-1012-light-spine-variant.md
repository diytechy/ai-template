## 2026-12-12 — WI-1012: the light spine, stakeholder needs and open items with no work item (three of five boxes; the row stays queued)

Deferred open items: OI-161, OI-162 — the two operator-held boxes, filed in
review round 1 as pending items WI-1012's `needs` cites: whether IF-073 (and
IF-074) names `implemented` (OI-161), and HomeHub's adoption (OI-162).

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
  IF-073, IF-074, LLR-118 and LLR-299 are not amended (OI-161 asks whether
  they should be).
- **Docs.** `ADOPTING.md` §8; the open-items template's light-spine and
  placeholder paragraphs; the dial's comment in `process.toml.template`; a
  RESYNC entry.
- **Boxes.** Ticked: the documented way in, the `pending -> ruled ->
  implemented` life with the checks green, and the template's comment. Open,
  each now a pending open item the row's `needs` cites, so the row reads
  blocked: the IF-073 question (OI-161) and HomeHub's adoption (OI-162, an
  operator act; HomeHub is not reachable from this session). The spec stays in
  `docs/work/queued/`: an open row carries no Deliverable (R-A), and
  `partial/` is for a lane that stopped early and owes a handback report and a
  successor.
- **Review round 1 (Opus, cloud): CHANGES-REQUESTED, four findings, all
  fixed.**
  - MAJOR: the two operator-held boxes lived only in the plan's "Owed to
    Peter", and this fragment declared no deferred items, against process.md
    §5, "Open items" (an operator decision or act that holds a row is a
    pending item the row's `needs` cites). Fixed: OI-161 and OI-162 are filed
    pending, WI-1012's `needs` cites both in the same commit, each open
    Done-when box names its item, `trace.py --bump-ids` raised the OI mark to
    162, and the decision page and the status block show both as cards
    holding WI-1012.
  - MINOR: `kitlib.spine._covered_ruled` counted a later item as cover only
    when it was pending, or ruled and covered; on the light spine an item
    handed on ends at `implemented`, so the earlier one came back uncovered.
    Fixed: a later `implemented` item covers like a pending one. The test
    `test_a_later_implemented_item_covers_like_a_pending_one` failed first
    (`At index 0 diff: 'OI-5' != 'OI-8'`). The old test that an implemented
    citer covers nothing now uses a status outside the three. The rule's
    light-spine home is ADOPTING.md §8 ("What carries a ruled item"), and the
    open-items template points there instead of restating it. LLR-370's detail
    and TC-430's method, both Accepted, are amended in text and owed to a
    sitting.
  - NIT: `gen_open_items.py`'s module docstring names the light-spine
    exception (LLR-737).
  - NIT: `traj_status._open_item_lines`' docstring names the light-spine
    clause.
  - Also fixed: `test_generated_newlines`' pinned site in `gen_open_items.py`
    (1640 -> 1645), which the build's card guard had moved without updating
    the pin; found red while running the round's importers.
  - A cross-family review is still owed before this merges to
    `refactor_again`.

Review round 2 (Opus, cloud, narrow): APPROVE. The OI-161 and OI-162 numbering
is deliberate: the coordinator reserved this thread a high id block so
parallel cloud sessions minting from the same trunk would not collide.
