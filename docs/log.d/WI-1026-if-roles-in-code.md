## 2026-12-01 — WI-1026: a file consuming or requesting an interface cites it with a role tag; each local endpoint hands over from the row to code

Built on `maint/wi-1026` (trunk merged in at `2b8b67295`, WI-1102 included)
from the plan committed at `86d9a072f` (`planmode = "single"`, the
Antigravity CLI planner's, D1 to D8 answered by the coordinator). The spec's
Deliverable holds the per-item record, the tag map, the red-first lines, the
breakages, D4's three rows and the acts owed.

- **What changed.** A `Consumes: IF-###, ...` or `Requests: IF-###, ...`
  line in the header carrying a file's `Component:` cites the interfaces it
  consumes or requests (`role_home.py`, new, CMP-006). A malformed,
  unplaced, dead, self-citing or unnamed tag fails both strict checks; each
  local endpoint hands over from the row to the tags on its own, and the
  commit hook's `contract-handover` step and the merge slot refuse a lost
  last citation, a dropped generated endpoint and an unnamed tag; an untaken
  endpoint warns; a taken `call` requestor covers an import only from a file
  carrying its tag. All of it stands down under the interfaces-check
  opt-out, in files mode and with the source root absent. Two crossing
  `call` rows, IF-327 (the guard's hooks) and IF-328 (the coverage gate's
  readers), keep two imports covered at the file.
- **The migration.** 68 files, 105 tag lines, a docstring edit only: all
  154 local endpoints taken, none differing from its authored row; the
  untaken warnings 154 -> 0; the cross-component rule reports nothing.
- **Rows.** New `Drafted`: LLR-585 to LLR-588, TC-695 to TC-698, IF-327,
  IF-328. Amended `Accepted` (text only): LLR-067 `detail`, TC-067 `method`
  and `expected`; routed links: LLR-322 and LLR-069 `constrains`. LLR-374,
  LLR-042 and LLR-041 stay as written (D4; why each holds is in the
  Deliverable).
- **Red first.** `20 failed, 5 passed` against the code without the change;
  five breakages prove the tests of clauses the code already met.
- **RESYNC.** One entry, variant F's sixth, anchored at `0a573bf9b`.
- **Deviations from the plan:** the reader's no-surface test is the contract
  scan's; the per-reader spine-carrier, trajectory-check, baseline and
  converter rows are tagged at the reader each binding paragraph names; the
  scheduler's open-items reader is `traj_panels.py`, not `traj_parse.py`;
  one function returns both the findings and the warnings; no-surface trees
  are not judged by the hand-over. From the spec: none.
- **Byte deltas on budgeted files:** `project-trajectory/PROCESS.md` +562
  (103,906 -> 104,468; section 8 states the role tags), re-stamped in the
  byte-budget skill, whose own capped size went 4,642 -> 4,623.
- **Tests:** `4011 passed` of 4012 over the 120-module close-out set (`1 failed, 4011 passed, 2 skipped, 15 warnings in 4372.65s (1:12:52)`; the one a pinned line the migration moved, re-pinned: `10 passed`); smoke `4256 passed, 3 skipped, 15 warnings in 130.66s (0:02:10)`, its CPU over `cpu-seconds` (warn-only).
  <!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider <the 120 modules listed in the Deliverable>; python project-trajectory/scripts/run_menu.py smoke" rev="the close-out tree over 4e4c04bf4, 2026-12-01" -->
- **Review round 1** (Sol on the code in two halves, Neon low on the prose,
  over `0a573bf9b..191a4ca37`; six findings, all adopted): a git blob's
  byte-order mark hid a module's tags and, in WI-1025's contract reader, its
  bodies (both readers now drop it); a component registry the hand-over
  cannot read is refused on the commit's side and over-counted on the
  parent's; the RESYNC entry says where the kit scripts' tags are read and
  gives the adopter's step when they are; the machinery reference's cover
  sentence is qualified; two list fixes. Red first `5 failed, 4 passed`;
  the round's 23 modules `667 passed, 1 skipped`. Smoke once after it: `4257 passed, 3 skipped, 15
  warnings in 107.06s (0:01:47)`, its CPU over `cpu-seconds` (warn-only).
- **Review round 2** (narrow, over `191a4ca37..61b46aeaf`): Sol and Neon
  low both APPROVE. Plan by the Antigravity CLI planner (Gemini Neon high).
- Deferred open items: none — every choice is ruled in the spec or answered
  in the plan; the acts owed are listed in the Deliverable for the sitting.
