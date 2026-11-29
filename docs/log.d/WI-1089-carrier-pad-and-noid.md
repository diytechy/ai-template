## 2026-11-29 — WI-1089: the carrier converter reports a row with an empty id, and compares an integer cell as the emitter trims it

Built on `maint/wi-1089` (cut from `refactor_again` at `5c89676de`) under the
plan `docs/plans/WI-1089/plan.md`. The coordinator approved revision 1 on
2026-11-28 before any build: D1 to D13 confirmed, N-a folded in on a
condition it does not meet, N-b to N-d recorded. Revision 2 records the
rulings. The spec's Deliverable holds the per-item record, the red-first
lines, the breakage runs and the acts owed.

- **The empty-id finding.** A row of a comma-separated registry, on the spine
  or off it, whose id cell was empty while another cell held text was dropped
  with no finding, and a writing run wrote the registry without it. Both
  branches now report it in one wording naming the registry and the file's
  line the row starts on, and the run exits 1 writing nothing. A line of
  nothing but separators is still skipped.
- **The trim.** The comparison held an integer column's source cell
  untrimmed, so a padded ` 3 ` or ` later `, which the emitter writes
  without loss, was refused. It now trims the source cell as the emitter
  does, on the source side only; a value that does not survive is still
  refused, its line quoting the cell trimmed. WI-1085's eight breakages still
  bite, and the 1,292 legacy rows in the kit's history convert with no
  finding, as before.
- **Rows.** Each is `Accepted`, amended in text, and owes re-acceptance:
  LLR-165 (`detail`, `rationale`) and TC-159 (`method`, `expected`, a
  MEANING change: the id-less row and the padded cell added, nothing cut).
  No id minted. IF-103's contract body is unchanged. There is a RESYNC entry
  anchored `[since 5c89676de]`.
- **Deviations from the plan:** none.
- **Smoke:** no re-stamp. The tier collects 4,077 (4,070 at the base, plus
  seven in-process items) of `max-tests = 4235`.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** red first, `1 failed in 1.16s` (the empty-id test's spine half),
  then `6 failed, 50 passed in 6.81s` (the padded tests). After the fixes the
  module ran `50 passed in 9.81s`, then `56 passed in 5.36s`. Eighteen
  breakage runs each failed their nodes, and the unbroken module passed them,
  `14 passed in 0.91s`. The importer, pack, ratchet and layer modules:
  `629 passed, 1 skipped in 316.79s (0:05:16)`. `trace.py --strict` and `check_trajectory.py --strict` exit 0.
  `run_menu.py smoke`: exit 0, the smoke tier `4074 passed, 3 skipped, 16 warnings in 197.11s (0:03:17)` (4,077 collected of `max-tests = 4235`); CPU 843.0 s over cpu-seconds 540 and wall 198.2 s, reported only, on a box shared with sibling builds.

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1089/pt-mods <the 23 modules in the Deliverable>; python project-trajectory/scripts/run_menu.py smoke" rev="15a6d1ac5's tree (modules) and the close-out tree (smoke), 2026-11-28" -->
- **Found, not fixed** (recorded, per the coordinator): an id-less need-tier
  markdown row is dropped silently, since the need reader never sees it as a
  row (N-a); the off-spine raw id leg reads a quoted cell's continuation line
  as a record head (N-b); `03`, `+3` and `1_000` are refused (N-c); the
  past-header line names an id-less row `''` (N-d).
- Deferred open items: none — the operator owes no decision from this row;
  the amended rows go to the next sitting as owed acts.
- **Review round 1:** Sol and Hydrogen APPROVE, findings=0.
