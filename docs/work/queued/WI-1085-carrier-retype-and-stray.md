+++
id = "WI-1085"
title = "The carrier converter refuses a re-typed value and a spine cell past its header, each corruption class tested"
workstream = "scripts"
specref = "docs/archive/work/complete/WI-1082-carrier-channel-and-loss.md"
sr_refs = ["SR-147"]
needs = ["WI-1082"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1082's Deliverable ("Found, not fixed", its F1 and F2; the specref),
whose builder measured both while planning the carrier migration's write
order.

SR-147 (`Accepted`) is proven by the carrier converter: its acceptance
criterion reads "a cell that is dropped, truncated, re-typed or re-ordered
is REFUSED with exit 1 and a finding naming the registry, the row id and
the field". Measured at `11b29c30f`:

- **Re-typed passes.** An integer cell re-emitted as a string (`phase = 3`
  as `phase = "3"`) and a reference array re-emitted as one joined string
  (`sn_refs = "SN-001;SN-002"`) each compare clean, because the comparison
  reads both sides back to cell text before comparing.
- **A spine cell past the header is dropped in silence.** A spine row with
  one more cell than its header converts with no finding and the stray
  cell is gone; the off-spine branch reports the same input as `LOSSY`.
  Since WI-1082 a writing run writes only when the run has no finding, so
  this loss is still written.
- **Truncated and re-ordered are refused but untested.** Planting either
  is refused, but no test drives either class.

WI-1082 narrowed TC-159's corruption list to the classes a test drives (a
MEANING change owed to the next sitting), leaving the re-typed, truncated
and re-ordered classes to this row.

**Choices settled at filing.** The comparison judges each cell by the type
its column declares (an integer column must re-read as an integer, a
reference column as an array of the source's references in their order),
so a re-typed cell is a finding naming the registry, the row and the cell.
The spine branch reports a cell past its header as the off-spine branch
does, as a `LOSSY` finding, so the run refuses and writes nothing. No other
behaviour of the converter changes.

**One row, two fixes, in this order** (critique, 2026-11-28): (1) the
spine branch's past-header finding, first, since it is a silent loss a
writing run still writes; (2) the typed comparison, with the tests for
SR-147's four classes and the amendments to LLR-165 and TC-159. Both land
on one branch. They stay one row because both are the converter's loss
detection, in one module with one test module, and both amend the same
two rows.

**Coverage bound** (PROCESS.md §6, "Review threat model"): registries a
supported workflow or an earlier kit version wrote, and those an adopter
wrote by hand in a shape the kit's templates describe, as an adoption or
re-sync run meets them. A converter defect that corrupts a cell in a way
none of SR-147's four classes names is outside it.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1085.md`): `planmode` is
`single`.

## Done-when

- [ ] A re-typed cell (an integer column's value re-read as a string, a
      reference column's value re-read as one string) is a finding naming
      the registry, the row id and the cell, and the run exits 1 writing
      nothing. Red first against today's clean comparison.
- [ ] A spine row carrying a cell past its header is a `LOSSY` finding
      naming the registry and the row, as the off-spine branch reports it,
      and the run exits 1 writing nothing. Red first.
- [ ] A test drives each of SR-147's four classes (dropped, truncated,
      re-typed, re-ordered) and asserts the refusal, its exit code and its
      finding; TC-159 names those classes again and those tests, and
      LLR-165 states the typed comparison and the past-header finding,
      each amended in text only under the row rules. Every act owed is
      listed for automated adjudication. A RESYNC entry names the change.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
