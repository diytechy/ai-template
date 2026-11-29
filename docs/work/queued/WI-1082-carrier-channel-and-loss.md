+++
id = "WI-1082"
title = "The carrier migration keeps a row's own channel beside retired cells, and a run that finds a loss writes nothing"
workstream = "scripts"
specref = "docs/plans/WI-1024/slice-4.md"
sr_refs = ["SR-036", "SR-147"]
needs = []
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from F-4's
slice 4 record (`docs/plans/WI-1024/slice-4.md`, the specref: section 6,
items 11 and 19), where the builder measured both defects and bounded the
rows to what the code does rather than fix the migrator inside a
population slice.

**The interface-shape arm doubles a channel.** The arm rewrites a row that
carries a channel cell and a retired cell as it rewrites a row with no
channel: it adds a seeded channel beside the row's own, so the rewritten
row carries the key twice. Measured on a scratch registry holding one row
(`owner = "CMP-001"`, `provider = "scripts/a.py"`, `consumers =
["CMP-002"]`, `channel = "call"`, `data = "rows"`): the rewrite reads
`owner = "scripts/a.py"`, `consumers = ["CMP-002"]`, `channel = "file"`,
`channel = "call"`, `data = "rows"`, and the run raises `TOMLDecodeError:
Cannot overwrite a value (at line 6, column 17)` and writes nothing (the
registry's bytes unchanged). One such row stops the migration of every
other row in the registry. LLR-531 (`Accepted`, SR-036) is bounded to the
rows the code rewrites correctly (no channel, or already in the current
shape) and claims nothing for this row; TC-629 drives that bound.

**A converting run that finds a loss has already written.** The spine
carrier converter (LLR-165, `Accepted`, SR-147) writes each converted
registry as it goes, so a writing run that finds a loss exits 1 with the
lossy file already on disk. LLR-165 says so today; its check mode, which
converts and compares in memory, is the only proof before a write.

Both are the carrier migration an adopter runs once, over a repository the
kit did not write, which is where a half-migrated row and a lossy cell are
likeliest.

**Choices settled at filing.** A row carrying a channel and a retired cell
keeps its own channel and gains no seeded one; its retired cells go and its
owner is derived as for a row with no channel, and its report line says
which channel it kept. A writing run of the default converting mode
converts and compares every registry it converts in memory first, and
writes none of them when any comparison finds a loss, so a loss found by
that comparison never leaves some registries converted and others not;
the run's findings and exit code are as today.

**One row, two deliverables, in this order** (critique, 2026-11-28): (1)
the interface-shape mode's channel fix, first, since one such row stops
every other row's migration; (2) the default converting mode's write
order. They stay one row because both are modes of the one carrier
migration command, in one module with one test module and one RESYNC
entry; split, they would be two branches serialized on the same file.

**Coverage bound** (PROCESS.md §6, "Review threat model"): the promises
cover registries a supported workflow or an earlier kit version wrote,
and those an adopter wrote by hand in a shape the kit's templates
describe, as an adoption or re-sync run meets them. A registry
hand-edited into a shape no template or kit version wrote, and a write
that fails part-way (the disk, the permissions), are outside it.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1082.md`): `planmode` is
`single`.

## Done-when

- [ ] A row carrying a channel cell and one or more retired cells is
      rewritten with its own channel only: its retired cells dropped, its
      owner derived as for a row with no channel, no seeded channel added,
      every other cell and the registry's comments and row order kept, and
      the row named in the report with the channel it kept. The rewritten
      registry reads back without error, and a registry mixing all three
      row kinds (no channel, a channel with retired cells, the current
      shape) migrates every row, red first against today's duplicate key.
- [ ] A writing run of the default converting mode whose in-memory
      comparison finds a loss in any registry it converts writes none of
      them, and its findings and exit code are unchanged; a run that finds
      none writes every converted registry as today. Red first: today's
      run leaves the lossy file written.
- [ ] LLR-531 and LLR-165 state the new behaviour, amended in text only
      under the row rules, every clause they state kept unless the code no
      longer enforces it; TC-629 and TC-159 state the new cases and name
      their tests. Every act owed is listed for automated adjudication.
- [ ] A RESYNC entry tells an adopter who stopped on the duplicate-key
      error, or kept a lossy write, what to run now.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
