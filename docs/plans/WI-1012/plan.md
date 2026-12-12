# WI-1012 plan: a light-spine variant (stakeholder needs and open items, no work-item registry)

Planned on branch `maint/wi-1012` at `a8c6e378c`, a maintenance branch cut
from `claude_online` (equal to `refactor_again` at that commit). The row was
never scope-critiqued, so this plan settles the scope its Context leaves to the
critique, choosing the smallest change that meets the Done-when.

Read in full: the row; its spec of record (the test-tiers hand-off, §12.2's
"Light-spine repositories" line and §12.6's progress log); `ADOPTING.md`; the
shipped `registries/open-items.template.toml`; IF-073 and IF-074 in
`docs/requirements/interfaces.toml`; LLR-118, LLR-299 and LLR-370;
`check_trajectory.py` (`read_trajectory_enabled`,
`uncited_open_item_findings`, `main`); `kitlib/spine.py`
(`open_item_queue`, `ruled_uncovered`); `pending.py`; `gen_open_items.py`
(`_brief_card`, `_uncited_notice`, `render`); `traj_status.py`
(`_open_item_lines`); `check.py`'s step table; the scaffolded pre-commit hook;
`bootstrap.py`'s profile axes and its OI-3 placeholder.

## What a scratch scaffold showed before any change

A fresh `bootstrap.py --dest` scaffold, given one stakeholder need and one
pending open item and no work item, was run through the pre-commit hook's
batched floor (`check.py --run-steps ...`, the line the hook runs):

- `trajectory` FAILS: `check_trajectory: ERROR - OI-1: pending, but no queued
  or claimed work item cites it`. The error is evaluated before the checker's
  no-work-items return on purpose (WI-790).
- With `[checks] trajectory_check = false` declared, the floor and a real
  commit through the hook pass, and the item moves `pending -> ruled ->
  implemented` through two more hooked commits. **But** the generated
  `docs/open-items.html` renders no card for the item and carries the
  integrity notice "pending open item(s) that no queued or claimed work item
  cites ... (`check_trajectory` reports this as an error)": the decision never
  reaches the page the operator reads, and the page names an error no check in
  that repository reports.
- Deleting `docs/work/` breaks `check.py`'s `doc-navigability` at the
  scaffold's own stage: `docs/specs/README.md` links `../work/`, and deleting
  `docs/specs/` too breaks `docs/process-options.md`'s link to
  `specs/README.md`.

## Decisions

1. **A documented subset in `ADOPTING.md`, not a bootstrap profile.** The
   variant is a new `ADOPTING.md` §8 ("The light spine"), appended so no
   existing `ADOPTING.md §N` reference renumbers. Bootstrap's profile axes
   (`--omit nfr|multi-module`) only stub process-doc regions; a light profile
   would need new seeding and re-sync logic, a `docs/kit-profile` value every
   re-sync then honours, and its own tests, for one adopter whose adoption has
   not yet happened. The documented way in is: scaffold as usual, declare one
   existing dial, leave the work registry at its `-000` example, fill the
   needs and the open items. A profile can follow once HomeHub's adoption shows
   the steps are stable; that is a question for a later row, not this one.

2. **The opt-in is the existing dial `[checks] trajectory_check = false`.** No
   new setting, no schema change. The dial already means "this repository does
   not adopt the work-item layer" (process-options.md, "Trajectory /
   work-items layer": "a repo that wants the layer gone entirely silences it"),
   and under it `check_trajectory.py` already stops before the uncited-pending
   error. The full kit's check is untouched: the dial ships `true`, and with it
   on, the error fires exactly as before, absent or placeholder-only registry
   included. The absence of `docs/work/` was rejected as the signal, because
   WI-790 deliberately makes a repository with no work items and an uncited
   pending item fail, and inferring the variant from absence would weaken that
   check in every full-spine repository that has lost its registry.

   The one code change: under that dial, the **queue projection** (the single
   function feeding the operator page, its counts, its integrity notice and the
   status snapshot) shows every pending item as a card, beside whichever queued
   or claimed rows cite it (none, in a light-spine repository), and names no
   item uncited. `kitlib.spine.open_item_queue` gains a keyword
   (`every_pending`, default off); `pending.open_item_queue(root)` passes it
   from the dial. The card omits its "Holds" field, and the snapshot's bullet
   its "(holds ...)" note, when no row cites the item; with the dial on a card
   always has a citer, so a full-spine repository's page and snapshot are
   byte-identical. The snapshot's lead-in stops saying "a queued or claimed
   work item cites" under the dial.

   **Flagged for downstream:** a repository that already declares
   `trajectory_check = false` while keeping work items (none is known) will see
   its uncited pending items as cards rather than in the notice, on its next
   regeneration of `docs/open-items.html`. No migration is forced; its
   `open-items` freshness step reads stale once, and one regeneration fixes it.
   The RESYNC entry says so.

3. **The work registry stays at its `-000` example.** `docs/work/` and
   `docs/specs/` are left as the scaffold wrote them: no reader counts the
   `WI-000` example, so the repository carries no work item, and two
   scaffolded documents link into them. §8 says that deleting them is allowed
   and that the documentation check then reports those two links, which the
   adopter removes with them. The scaffold test proves both shapes: with the
   example registry, the commit floor and the full stage check pass; with
   `docs/work/` deleted, the commit floor passes.

4. **"Covered" for a light-spine open item.** An item is settled when it reads
   `implemented` (what the ruling asked for is done), or is `ruled` with a
   `follow_up` cell (carried out in the ruling's own commit, or it asked for no
   change), or a later open item names it (handed on). A `ruled` item with none
   of these is a decision whose work is still outstanding, and
   `gen_open_items.py --ruled-cover` naming it, warn-only, is the light spine's
   honest to-do list. LLR-370's rule is unchanged: it already judges only
   `ruled` items, and with no work items it reads the other two covers. So the
   lifecycle is `pending -> ruled -> implemented`, with `follow_up` for a
   ruling that needed no work. *(Corrected in review round 1: the rule was
   not quite enough. It counted a later item only when pending, or ruled and
   covered, so a handed-on item whose successor reached `implemented` read
   uncovered; LLR-370 now counts a later `implemented` item like a pending
   one.)*

5. **IF-073 is not amended.** It is an accepted contract, and its `data` names
   `status (pending or ruled)` while its notes require every pending item to
   have a queued or claimed citer. The light spine departs from both, under a
   declared dial. Whether the contract should say so is put to Peter (below).
   IF-074, LLR-118 and LLR-299 likewise describe the full spine and are not
   amended; the new LLR-737 states the exception.

6. **The full spine's cover rule is unchanged.** The row's Context asks
   whether a mention in passing should keep counting as cover. That is left to
   Peter (below).

7. **Rows** (Drafted; ids from this branch's ranges):
   - SR-263, under SN-012 (heavy layers are opt-in) with the
     FIRST-RUN-ADOPTER hat and boundary B-05: a repository may carry its
     stakeholder needs and open items alone.
   - LLR-737, under SR-263: the queue projection under the declared dial, and
     the card and snapshot line with no citer.
   - TC-886 (the projection and its renders, in-process) and TC-887 (a
     bootstrapped light-spine repository through hooked commits).
   No IF row: the seam is IF-073's and IF-074's, and the question about them is
   Peter's.

8. **The spec stays in `docs/work/queued/`.** Its last box (HomeHub adopts the
   variant) needs a repository this session cannot reach, and the IF-073 box is
   met only once the question is actually put to Peter. A row in flight cannot
   carry a `## Deliverable` (rule R-A is a hard error on an open row), and
   `partial/` is for a lane that stopped early: it owes a handback report and
   a successor work item, and this row has neither stopped nor got a successor
   id. So the boxes this branch meets are ticked in place, and what shipped is
   recorded below and in the log fragment.

## Construction

1. A failing test first (`tests/test_light_spine.py`): the projection under
   the keyword, the card with no citer, the snapshot line, then the scaffold
   test.
2. `kitlib/spine.py` `open_item_queue(..., every_pending=False)`;
   `pending.open_item_queue` reads the dial through
   `check_trajectory.read_trajectory_enabled`.
3. `gen_open_items._brief_card` omits the Holds field with no citer;
   `traj_status._open_item_lines` omits the "(holds ...)" note with no citer
   and drops the citing clause from its lead-in under the dial.
4. `ADOPTING.md` §8; the open-items template's light-spine paragraph and its
   placeholder paragraph; one comment line on `process.toml.template`'s
   `trajectory_check`.
5. Rows, `trace.py --bump-ids`, the RESYNC entry, the log fragment.

## Owed to Peter

The two operator-held boxes are filed as pending open items that WI-1012's
`needs` cites (review round 1, below): OI-161 (the IF-073 question) and OI-162
(HomeHub's adoption). The cards on `docs/open-items.html` are their record;
the text here is what they were filed from.

- **Should IF-073 name `implemented`?** Filed as OI-161. Recommendation: yes, option (a), at
  the next sitting that reopens IF-073: its `data` reads "status (pending,
  ruled, or, in a repository that declares no work-item layer, implemented)",
  and its notes scope "a pending item has at least one queued or claimed
  work-item citer" to a repository with the layer on. Reason: the contract is
  what an adopter writes against, and HomeHub will write `implemented` rows
  the contract does not name. Option (b), leave it and let the template's
  comment carry the variant, costs nothing now but leaves a published value
  outside its contract. IF-074 (the page) wants the matching clause, and
  LLR-118 and LLR-299 a pointer to LLR-737.
- **Should the full spine's cover need more than a mention?** Recommendation:
  not now. The report is warn-only, the ruling sync already writes a
  Done-when criterion citing the item into each citing row, and the one false
  cover seen (OI-79, 2026-11-19) was found by reading. If false covers recur,
  the stronger rule would read a Done-when line citing the item rather than
  any text.
- **HomeHub, or a scratch copy, adopts the variant** (the last box). Filed
  as OI-162, an operator act: HomeHub is not reachable from the cloud session.

## Review round 1 (Opus, cloud)

An independent Opus review returned CHANGES-REQUESTED with four findings; the
coordinator adopted all four, and each is fixed on the branch.

1. **MAJOR: the operator-held boxes were not open items.** Process.md §5,
   "Open items", files an operator decision or act that holds a row as a
   pending item the held row's `needs` cites; the two boxes lived only in
   "Owed to Peter", and the log fragment declared none. Fix: OI-161 (whether
   IF-073 and IF-074 name `implemented`, with pointers in LLR-118 and
   LLR-299; options (a)/(b), recommendation (a)) and OI-162 (HomeHub, or a
   scratch copy, adopts the variant; an operator act) are filed pending, cited
   from WI-1012's `needs` in the same commit, and each open Done-when box
   names its item, so each ruling ticks its box (LLR-298). The row reads
   blocked. The log's "Deferred open items" line names both. Decision 8's
   reason for leaving the spec in `docs/work/queued/` is unchanged.
2. **MINOR: a later `implemented` item did not cover.** `_covered_ruled`
   counted a later item as cover only when it was pending, or ruled and
   covered, so an item handed on to a later light-spine item that then read
   `implemented` came back uncovered. Fix: a later `implemented` item covers
   like a pending one (decision 4 carries the correction).
   The cover rule's light-spine home is ADOPTING.md §8, "What carries a ruled
   item"; the open-items template points there instead of restating it.
   LLR-370's detail and TC-430's method (both Accepted) are amended in text,
   owed a re-accept (SR-148's chain, which the ratify page lists for
   adjudication); IF-073's cover sentence is left to OI-161.
3. **NIT:** `gen_open_items.py`'s module docstring names the light-spine
   exception, citing LLR-737.
4. **NIT:** `traj_status._open_item_lines`' docstring names the light-spine
   clause.

Also fixed while running the round's importers: `test_generated_newlines`'
pinned site in `gen_open_items.py` moved 1640 -> 1645 (the build's card guard
had moved it without updating the pin; the round's docstring clause adds the
rest).

A cross-family review is still owed before this merges to `refactor_again`.

**Review round 2 (Opus, cloud, narrow): APPROVE.** Its MINOR asked why the
new items are OI-161 and OI-162 when the mark stood at 130. That was
deliberate: parallel cloud sessions minted ids from the same trunk on
2026-12-12, so the coordinator reserved this thread a high block (OI-161 to
OI-165) to keep the two from colliding. If no other session mints OI-131 to
OI-160 before this merges, those numbers are skipped for good, since a mint
counts from the mark; the operator may prefer a renumber to OI-131 and OI-132
at merge. Its NIT ("owed to a sitting" for
LLR-370 and TC-430) is reworded above. A cross-family review is still owed
before this merges to refactor_again.
