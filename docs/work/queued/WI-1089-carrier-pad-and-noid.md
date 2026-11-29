+++
id = "WI-1089"
title = "The carrier converter reports a row with an empty id, and compares an integer cell as the emitter trims it"
workstream = "scripts"
specref = "docs/archive/work/complete/WI-1085-carrier-retype-and-stray.md"
sr_refs = ["SR-147"]
needs = ["WI-1085"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1085's Deliverable ("Found, not fixed", its N1 and N3; the specref),
both measured by its builder at the branch's base.

- **N3, a silent loss.** A spine or off-spine row whose id cell is empty is
  dropped with no finding, so a writing run (which since WI-1082 writes
  only when the run has no finding) writes the registry without that row's
  cells. SR-147 (`Accepted`) requires a dropped cell to be refused with a
  finding naming the registry, the row and the field.
- **N1, a false refusal.** A padded integer cell (` 3 ` in a phase column,
  and ` later `) converts to `3` (the emitter trims an integer column's cell
  as separator syntax), but the comparison holds the untrimmed source and
  reports `' 3 ' -> '3'`. It fails closed, never a pass, but refuses a
  conversion that loses nothing. WI-1085's review raised it and the
  coordinator dismissed it there as outside that row.

**Choices settled at filing.** A row with an empty id and any non-empty
cell is a LOSSY finding naming the registry and the row's position (it has
no id to name), and the run refuses and writes nothing; a line holding
nothing but separators is still skipped, as today. The comparison trims an
integer column's source cell exactly as the emitter does before comparing,
so a padded integer that survives is no finding, while a value that does not
survive still is.

**Coverage bound** (PROCESS.md §6, "Review threat model"): registries a
supported workflow or an earlier kit version wrote, and those an adopter
wrote by hand in a shape the kit's templates describe, as an adoption or
re-sync run meets them.

Critiqued 2026-11-28 (GPT-6 Luna, standing in for Sol, and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1089.md`): `planmode` is
`single`.

## Done-when

- [ ] A row with an empty id cell and any other non-empty cell is a LOSSY
      finding naming the registry and the row's position, on the spine and
      off-spine branches alike, and the run exits 1 writing nothing; a line
      of nothing but separators is still skipped. Red first.
- [ ] A padded integer cell that converts without loss is no finding, and
      one whose value does not survive still is. Red first against today's
      false refusal.
- [ ] LLR-165 and TC-159 state both, amended in text only under the row
      rules, every clause kept; every act owed is listed for automated
      adjudication. A RESYNC entry names the change.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
