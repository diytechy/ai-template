## 2026-11-28 — WI-1085: the carrier converter refuses a re-typed value and a spine cell past its header, each corruption class tested

Built on `maint/wi-1085` (cut from `refactor_again` at `274dd611e`) under the
plan `docs/plans/WI-1085/plan.md`. The coordinator approved revision 1 on
2026-11-28 before any build, with two changes: D9 (LLR-165 says what the
refusal line counts) and N2 (a reference cell is judged element by element,
and the merged element is a class case). Revision 2 records the rulings. The
spec's Deliverable holds the per-item record, the red-first lines, the
breakage runs and the acts owed.

- **The past-header finding.** A spine CSV row carrying more cells than its
  header converted with no finding and lost the cells, and a writing run
  wrote the loss. The spine now reports the row in the off-spine branch's own
  words, one shared wording: a trailing empty cell counts, and an all-blank
  record is skipped. The run exits 1 and writes nothing.
- **The typed comparison.** The comparison read both sides back to cell
  text, so an integer re-emitted as a string, a reference array as one string
  or with two references merged into one element, and a string as a number
  each compared clean. Each cell is now judged in its column's type before
  its content, and a reference cell element by element with the source's
  references, in order. Every finding raised before is raised in the same
  words. The 1,292 legacy rows in the kit's history convert with no finding,
  as before.
- **Rows.** Each is `Accepted`, amended in text, and owes re-acceptance:
  LLR-165 (`detail`, `rationale`; its count now says the refusal line counts
  LOSSY lines) and TC-159 (`method`, `expected`, a MEANING change: SR-147's
  four classes restored at the command, the past-header case added). No id
  minted. IF-103's contract body is unchanged. There is a RESYNC entry
  anchored `[since 274dd611e]`.
- **Deviations from the plan:** none beyond revision 2's rulings. The
  past-header test carries two stray cells per branch, and the merged element
  is a seventh class case.
- **Smoke re-stamp:** `[smoke-budget] max-tests` 4060 -> 4225. The tier
  collects 4064 (4056 at the base, plus eight in-process cases). The
  coordinator reconciles it with the sibling lanes at the merges.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first, `1 failed, 41 deselected in 0.31s` (the past-header
  test's spine half), then `4 failed, 45 passed in 2.91s` (the four re-typed
  cases). After the fixes the module ran `42 passed in 2.31s`, then `49
  passed in 3.32s`. Eight breakage runs each failed their nodes, and the
  restored module passed them, `9 passed in 0.14s`. The importer, pack,
  ratchet and layer modules: `622 passed, 1 skipped in 491.61s (0:08:11)`. `trace.py --strict` and
  `check_trajectory.py --strict` exit 0. `run_menu.py smoke`: exit 0, the smoke tier `4061 passed, 3 skipped, 17 warnings in 162.17s (0:02:42)` (4,064 collected of 4,225; CPU 785.0 s over 540, reported only).

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1085/pt-mods <the 23 modules in the Deliverable>; python project-trajectory/scripts/run_menu.py smoke" rev="8f4d6ff7a's tree (modules) and the close-out tree (smoke), 2026-11-28" -->
- **Found, not fixed** (recorded, per the coordinator): a padded integer
  cell is refused falsely (N1); a row with an empty id cell is dropped with
  no finding (N3).
- Deferred open items: none — the operator owes no decision from this row;
  the amended rows go to the next sitting as owed acts.
- **Review round 1:** Hydrogen APPROVE; GPT-6 Luna (code, standing in for
  Sol) one MINOR, the padded integer cell, dismissed as N1 (pre-existing,
  fails closed, outside this row).
