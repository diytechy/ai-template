# WI-1089 plan, revision 2: the carrier converter reports a row with an empty id, and compares an integer cell as the emitter trims it

Written in the worktree `D:/ai-template-wt-wi1089`, branch `maint/wi-1089`,
cut from `refactor_again` at `5c89676de`. `planmode = "single"`: revision 1
(`137ea2e7f`) carried the plan alone. Revision 2 records the coordinator's
rulings, and the build follows it.

## Coordinator's rulings (2026-11-28, on revision 1)

- **Approved.** D1 to D13 are confirmed as proposed, D11's two rationale
  sentences kept.
- **N-a: folded in on a condition.** The need tier is a spine tier, so an
  id-less need row is this row's silent loss too. If the need reader exposes
  an id-less row carrying other content as the comma-separated readers do, it
  is reported with the same wording (its line in the file) in the empty-id
  commit, red first, and LLR-165, TC-159 and the RESYNC entry state it. If it
  needs a separate parser change, because the markdown reader never sees such
  a row as a row, it is not built: the Deliverable's "Found, not fixed"
  records it and says why.
- **N-a, measured against the condition: not built.** `read_sn` takes a line
  as a row only when it opens `| SN-### |` (`^\|\s*(SN-\d+)\s*\|`), and
  passes over every other line before reading any cell. So the id-less line
  `|  | an orphan need | matters | M | works |` is skipped by the same test
  that skips the table's header line `| SN-ID | ... |` and its separator line
  `|---|...|`. Measured at the base: `read_sn` returns the keyed `SN-001`
  alone, and the raw need oracle, which reads the same shape, finds
  `['SN-001']`. Reporting the id-less line needs a new rule in the reader
  that tells a data line with an empty first cell from the header and
  separator lines, and the same in the raw oracle: a parser change. So no
  need-tier clause enters LLR-165, TC-159 or the RESYNC entry, and the
  Deliverable records N-a.
- **N-b, N-c and N-d** go to the Deliverable's "Found, not fixed", not
  fixed: each fails closed or is cosmetic.
- **D14** is answered by the two rulings above.

Read in full: the spec `docs/work/queued/WI-1089-carrier-pad-and-noid.md`
(its settled choices and its coverage bound) and its scope critique
`docs/reviews/2026-11-28-scope-critiques/WI-1089.md`; WI-1085's closed spec
`docs/archive/work/complete/WI-1085-carrier-retype-and-stray.md` ("Found, not
fixed" N1 and N3, and its review record, where the padded cell was raised and
dismissed as outside that row) and its plan `docs/plans/WI-1085/plan.md`
(section 7 and the M4 edges). Code read:
`project-trajectory/scripts/migrate_carrier.py` whole, with
`kitlib/spine.py`'s `csv_body`, `csv_reader` and `value_to_cell`, and
`trace.py`'s shape check (the kit's one CSV finding that names a line). Rows
read: SR-147, LLR-165, TC-159, LLR-382, LLR-250 and IF-103's row and contract
body. Tests read: `tests/test_migrate_carrier.py` whole, `tests/conftest.py`
(`SLOW_MODULES`, `load_script`), `tests/test_csv_header.py`'s raw-reader
census, and the complexity and module-size ratchets' entries for the module.
Also read: `project-trajectory/RESYNC_PACK.md`'s WI-1085 entry and
`docs/stack.ini` `[smoke-budget]`.

**The measurements used scratch scripts and a throwaway prototype outside the
repository**, all under `D:/rt1089`: `repro.py` runs the converting mode's
`main` in process over a tree per case, writing, planting a change into the
emitted text where a case needs one; `history.py` (WI-1085's, re-pointed)
converts every legacy registry the kit's own history holds; `breakage.py`
runs named test nodes against deliberately broken copies; `complexity.py`
scores the touched functions; `proto/migrate_carrier.py` is the base module
with sections 1 and 2 applied; `prototests/` is a copy of the test module
with section 3's tests drafted in, run against either module. The worktree
was never patched; `git status` was clean before this commit.

## Ids

None minted. LLR-165 already owns the converter's comparison and its LOSSY
refusal, and TC-159 its tests; both fixes are more of the same loss
detection. LLR-561 to LLR-563 and TC-661 to TC-663 stay unminted.

## Measured (this branch's base, `5c89676de`)

**M1. A row with an empty id cell is dropped with no finding** (WI-1085's
N3), on both branches. A spine row and an off-spine row, each under a keyed
row, converted writing:

```
=== n3-spine-empty-id
  source docs/requirements/system-requirements.csv: 'SR-ID,Title,Status\nSR-001,Adder,Accepted\n,Orphan,Accepted\n'
  exit 0
  out: migrate_carrier: docs/requirements/system-requirements.csv -> docs/requirements/system-requirements.toml (1 rows, 58 bytes)
  out: migrate_carrier: round-trip clean.
  written: ['docs/requirements/system-requirements.toml']
    [requirement.SR-001]\ntitle = "Adder"\nstatus = "Accepted"\n\n
=== n3-offspine-empty-id
  source docs/requirements/open-items.csv: 'OI-ID,Title,Status\nOI-1,t,pending\n,orphan,pending\n'
  exit 0
  out: migrate_carrier: docs/requirements/open-items.csv -> docs/requirements/open-items.toml (1 rows, 49 bytes)
  out: migrate_carrier: round-trip clean.
  written: ['docs/requirements/open-items.toml']
    [open_item.OI-1]\ntitle = "t"\nstatus = "pending"\n\n
```

The `Orphan` and `orphan` rows are gone from the written files. The same holds
for a whitespace-only id cell (`  ,Orphan,Accepted`), for a short row
(`,Orphan` under three columns), and for a registry with no id column at all
(`Title,Status` / `Adder,Accepted`): each writes a registry of 0 rows and says
`round-trip clean.`

Where each branch drops it. The spine's reader, `_read_spine_csv`, keeps a
row only when its id cell holds text, and the off-spine record split,
`read_csv_records`, does the same at its end. The emitter (`rows_to_toml`)
skips an id-less row again, and the comparison's projection is built from the
kept rows. The off-spine branch's raw id leg (`raw_id_findings`) reads ids off
the source by a pattern that needs an id character at the start of the line,
so it never demands such a row back. Nothing reports it.

**M2. A line of nothing but separators is skipped with no finding**, on both
branches, and must stay so: `,,`, a wider `,,,,` and ` , ,  ` after a keyed
row each convert to the keyed row alone, exit 0, `round-trip clean.` The
spine reader gets such a record from `csv.DictReader` as a row of empty
cells; the off-spine split skips it as blank before any other test.

**M3. A padded integer cell is refused although nothing is lost** (WI-1085's
N1):

```
=== n1-padded-int
  source docs/requirements/system-requirements.csv: 'SR-ID,Title,Phase,Status\nSR-001,Adder, 3 ,Accepted\n'
  exit 1
  err: migrate_carrier: LOSSY - docs/requirements/system-requirements.csv SR-001.phase: ' 3 ' -> '3'
  err: migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip
  written: none
=== n1-padded-later
  source docs/requirements/system-requirements.csv: 'SR-ID,Title,Phase,Status\nSR-001,Adder, later ,Accepted\n'
  exit 1
  err: migrate_carrier: LOSSY - docs/requirements/system-requirements.csv SR-001.phase: ' later ' -> 'later'
  err: migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip
  written: none
```

So are ` 3 ` in a design row's `Phase` (`LLR-001.phase: ' 3 ' -> '3'`), a
quoted `"3\n"` (`'3\n' -> '3'`) and a no-break-space padding (`'\xa03\xa0' ->
'3'`). The emitter writes `phase = 3` and `phase = "later"`; the comparison
holds the untrimmed source.

**M4. Edges measured for the rules below.**

- A padded integer whose value does not survive is refused today, quoting the
  untrimmed source: planted `phase = 4` prints `SR-001.phase: ' 3 ' -> '4'`;
  the `phase` line removed, `' 3 ' -> ''`; `phase = "3"`, `re-typed, expected
  an integer and re-read a string '3'`; ` later ` planted `"late"`, `' later '
  -> 'late'`; ` later ` planted `phase = 7`, `re-typed, expected a string and
  re-read an integer 7`.
- ` later ` with its emitted value planted back to `phase = " later "` (the
  source's text, padding and all) passes today: `round-trip clean.`, written.
- The other normalisations `int()` makes are refused today and are not
  trimming: `03` prints `'03' -> '3'`, `+3` prints `'+3' -> '3'`, `1_000`
  prints `'1_000' -> '1000'`.
- A text cell's padding is content: `" padded "` converts to `requirement = "
  padded "` clean, and planted `"padded"` is refused, `' padded ' ->
  'padded'`.
- A row with an empty id cell and a cell past its header (`,Orphan,Accepted,stray`,
  either branch; and `,,,stray`) is refused today by the past-header finding
  alone, which names the row by its empty first cell: `'': 1 cell(s) past the
  3-column header`.
- An id-less row in the need tier's markdown (`|  | an orphan need | matters |
  M | works |` under a keyed row) is dropped with no finding too.
- A spine registry opening with a `#` preamble line, whose rows hold quoted
  cells spanning two lines, drops its id-less row the same way.
- Off the spine, a quoted cell whose second line reads like a record head
  (`OI-1,"t\ntitle",pending`) is refused by the raw id leg: `title heads a
  record in the source and is not a table in the conversion`. Nothing is
  lost; see N-b.

**M5. The prototype** (sections 1 and 2 applied to the scratch copy only).

- Every case of M1 to M4 rerun. The id-less rows of M1 now exit 1 with
  `LOSSY - docs/requirements/system-requirements.csv: line 3: a row with an
  empty SR-ID cell` and `LOSSY - docs/requirements/open-items.csv: line 3: a
  row with an empty OI-ID cell`, written none, sources unchanged; the
  whitespace id, the short row and the missing id column each print `line 2:
  a row with an empty SR-ID cell`. The preamble case prints `line 6`, the
  line the id-less row starts on (section 1). Every separator-only line of
  M2 still converts clean. The padded cells of M3 now exit 0, `round-trip
  clean.`, writing `phase = 3` and `phase = "later"`. Of M4's padded losses,
  each is still refused, its line quoting the source trimmed (`'3' -> '4'`,
  `'3' -> ''`, `'later' -> 'late'`; the re-typed lines unchanged), and the
  planted `" later "` is now refused, `'later' -> ' later '` (decision D8).
  `03`, `+3`, `1_000` and the text cell are unchanged.
- **Additive, but for the quote.** Over every case, each LOSSY line the base
  prints is printed by the prototype in the same words, except that a padded
  integer cell's line quotes the cell trimmed (D7) and a padded cell that
  survives prints none. The only new lines are the empty-id ones and the
  re-padded plant's.
- **Every legacy registry in the kit's history converts clean under both**
  (`history.py`, check mode): the spine cutover's parent `bb69a622b^` (12
  registries, 607 rows), `955cddec2^` (8, 143), `2eb1c0c81^` (4, 119), the
  old-kit pin `fd5916b97` (10, 415), and the spine templates of
  `bb69a622b^` and `fd5916b97` placed where a scaffold places them (4 + 4):
  0 findings under both, the same lists. So no registry the kit or an earlier
  kit version wrote holds an id-less row with text or a padded integer cell.
  <!-- fig: cmd="python D:/rt1089/history.py D:/ai-template-wt-wi1089 D:/rt1089/proto/migrate_carrier.py (each legacy carrier path at bb69a622b^, 955cddec2^, 2eb1c0c81^, fd5916b97, and the spine templates of bb69a622b^ and fd5916b97; base module from git show 5c89676de)" rev="5c89676de" -->
  <!-- fig: derived="1,292 rows = 607 + 143 + 119 + 415 + 4 + 4" -->
- **The tests of section 3, drafted.** Against the base module the test
  module with the drafts gives `7 failed, 49 passed in 9.53s`: every new
  item (section 3's table). Against the prototype: `56 passed in 14.03s`,
  the whole module included.
- **Breakage runs** on the prototype, each one byte-exact replacement, the
  named nodes run against it; the same nodes against the unbroken prototype
  gave `14 passed in 0.32s`. WI-1085's eight come first, unchanged: each
  class test it added still fails its breakage with the trim in, so the trim
  opens no pass for any class SR-147 names.

| Breakage | Node that fails | Assertion |
|---|---|---|
| WI-1085: reference elements compared sorted | `[reordered]` | `assert 0 == 1` |
| WI-1085: a value that is a prefix of its source passes | `[truncated]`, `[dropped]` | `assert 0 == 1` |
| WI-1085: a text column's type not judged | `[retyped-text]` | `assert 0 == 1` |
| WI-1085: an integer column's type not judged | `[retyped-integer]`; the clean-run test | `assert 0 == 1`; `['... SR-001.phase: re-typed, expected a string and re-read an integer 3'] == []` |
| WI-1085: an integer column's non-integer text judged as an integer | the clean-run test | `["... LLR-001.phase: re-typed, expected an integer and re-read a string 'later'"] == []` |
| WI-1085: a reference column's type not judged | `[retyped-reference]`, `[merged-reference]` | the exact error stream differs |
| WI-1085: a reference element judged as any string | `[merged-reference]` | the exact error stream differs |
| WI-1085: the spine's past-header findings not kept | the past-header test | `assert 0 == 1` |
| the trim removed | the padded clean test; `[changed]` | `assert 1 == 0`; `' 3 ' -> '4'` against `'3' -> '4'` |
| the trim applied to the re-read side too | `[repadded]` | `assert 0 == 1` |
| the trim applied to every column | `test_cell_whitespace_is_CONTENT_and_survives_the_conversion` (unchanged) | `["... SR-001.requirement: 'leading and trailing prose' -> '  leading and trailing prose  '"] == []` |
| the spine's empty-id finding not kept | the empty-id test, spine half | `assert 0 == 1` |
| the off-spine's empty-id finding not kept | the empty-id test, off-spine half | `assert 0 == 1` |
| a line of separators reported on the spine | the empty-id test, spine half | an extra `line 5` LOSSY line, `REFUSED - 2` |
| a line of separators reported off the spine | the empty-id test, off-spine half | an extra `line 4` LOSSY line, `REFUSED - 2` |
| the spine names the line its record ends on | the empty-id test, spine half | `line 7` against `line 6` |
| the spine's preamble lines not counted | the empty-id test, spine half | `line 5` against `line 6` |
| off the spine, the line its record ends on | the empty-id test, off-spine half | `line 6` against `line 5` |

- **Complexity** (the kit's cognitive census, `check_complexity`, and ruff's
  C901), base to prototype: `_read_spine_csv` 8 to 11 (C901 4 to 5),
  `read_csv_records` 12 to 13 (C901 7), `_cell_finding` 3 to 4 (C901 3 to
  4), the new `_empty_id` 0. `convert` stays at its stamped 16, and every
  other function is unchanged. Nothing crosses the census threshold of 15,
  so `docs/complexity-baseline` is untouched, and the C901 ratchet's one
  entry for the module (`rows_to_toml`, 12) is untouched. The module grows
  from 707 to 719 SLOC (`check_complexity.module_sloc`), under the size
  ratchet's 1,000.

## 1. The empty-id finding (Done-when 1, landed first)

**Where each branch skips the row.** The spine: `_read_spine_csv` appends a
row only when `row.get(id_col)` holds text, after its past-header check. The
off-spine: `read_csv_records` skips a blank record and a comment record
first, then checks the record's width, then appends the row only when its id
cell holds text. Both drop the id-less row there, in silence. The emitter's
own skip in `rows_to_toml` stays as it is: it never meets such a row once the
readers have reported it.

**The rule, one on both branches.** A record whose id cell is empty, a
whitespace-only cell counting as empty (the module's rule: such a cell is an
empty cell), while any other of its cells holds text, is one finding. "Any
other cell" includes a cell past the header (decision D4). A record whose
every cell is blank, a line of nothing but separators with or without spaces
among them, is no row and no finding, as today: the off-spine split skips it
before any other test, and the spine reader gets it from `csv.DictReader` as
a row of empty cells and passes over it.

**The finding's words** (decision D2). One helper, `_empty_id(line,
id_col)`, holds the wording, `line <n>: a row with an empty <id column>
cell`, the id column named as the registry's header names it. Each branch
prefixes it with `<registry>: `, as `_convert_offspine` prefixes its shape
findings and the spine reader its past-header one. So the two branches print:

```
migrate_carrier: LOSSY - docs/requirements/system-requirements.csv: line 3: a row with an empty SR-ID cell
migrate_carrier: LOSSY - docs/requirements/open-items.csv: line 3: a row with an empty OI-ID cell
```

It names the registry and the row's position, since the row has no id to
name. It sits beside the off-spine branch's other findings in their shape,
`<registry>: <where>: <what>`, the past-header one being `<registry>:
'<first cell>': N cell(s) past the M-column header`.

**The position is the file's line the row starts on** (decision D3), counted
from 1, a preamble and every line break inside a quoted cell included, so an
adopter opens the `.csv` at that line in any editor. The kit's one other CSV
finding that names a place, `trace.py`'s shape check, names a line with the
preamble counted, as this does. A record's ordinal under the header would
differ from the line once a quoted cell spans lines or a blank line or
preamble precedes it.

- Off the spine: the record split already recovers each record's raw lines
  through `csv.reader.line_num`, so the record starts on the line after the
  previous record ended (`prev + 1`).
- On the spine: `csv_reader` reads `csv_body(text)`, which cuts a leading
  preamble of comment and blank lines. The reader counts the lines cut
  (`text.count("\n") - csv_body(text).count("\n")`; the read is
  universal-newline, so every line ends in one `\n`, as the csv reader counts
  them). A record's last line is the underlying csv reader's `line_num`, the
  count of lines it has read once it returns the record, and the record
  starts that many lines earlier as there are line breaks inside its cells,
  since a line break inside a record lies inside a quoted cell. Measured: a spine registry
  opening with a preamble line, its keyed row and its id-less row each
  spanning two lines, prints `line 6`; the off-spine one, `line 5`.

**The read is otherwise unchanged.** The spine reader keeps the same
`utf-8-sig` decode with `errors="replace"` and the same `csv_reader`, so the
raw-reader census in `tests/test_csv_header.py` is untouched; the same rows
come back in the same order. Its past-header check reads the same cells as
before, now through one list (`row.get(None) or []`, and `row[h] or ""` so a
short row's missing cells read as empty).

**The run refuses and writes nothing.** The finding joins `findings`, so
`main` prints it as a LOSSY line, prints `REFUSED - N cell(s) did not
survive the round-trip` and exits 1, and WI-1082's gate writes nothing, the
other registries included.

**With cells past the header too** (decision D4). A row with an empty id cell
that also carries cells past its header gets both findings: the past-header
line as WI-1085 words it (`'': 1 cell(s) past the 3-column header`) and the
empty-id line, so the refusal counts 2. Each names a different loss, and the
past-header line keeps its words. So does `,,,stray`, whose one cell holding
text lies past the header.

## 2. The trim (Done-when 2)

**The emitter's exact rule for an integer column** (`cell_to_value`, for a
column of `INT_COLS`: `Phase`, `MaxAge`, `SampleSize`, `MinWorkItems`): the
cell's text is `raw.strip()`, Python's `str.strip()` with no argument, which
removes every character `str.isspace` names (spaces, tabs, line breaks, the
no-break space) from both ends. An empty result is an absent key. Otherwise
`int()` of that text is written as an integer where it parses, and that
stripped text as a string where it does not. So an integer column's cell is
always written without the whitespace around it, as an integer or as its
text. The comparison's type judgment already reads `int(before.strip())`;
only its content comparison held the untrimmed source, which is the false
refusal of M3.

**The change.** In `_cell_finding`, the one per-cell judgment `compare` makes
for both branches, an integer key's source cell is trimmed first:
`before = before.strip()` when the key is in `INT_KEYS`. The type judgment,
the content comparison and the finding's quote then all read the trimmed
cell. It is written out in the comparison rather than called through the
emitter, so the oracle stays independent of the code under test, as WI-1085
wrote the integer test out (decision D6). It applies to integer keys only. A
text cell's whitespace is content, as
`test_cell_whitespace_is_CONTENT_and_survives_the_conversion` pins, and a
reference cell's is already separator syntax in the element split. The need
tier has no integer key.

**What it now passes**: exactly the integer-column cells whose emitted text
is the source without the whitespace around it, which is the emitter's own
output. ` 3 `, ` later `, a quoted `"3\n"` and a no-break-space padding each
convert clean (M5).

**What it still refuses** (M5): a padded integer whose value is changed
(`'3' -> '4'`), dropped (`'3' -> ''`), re-typed (`re-typed, expected an
integer and re-read a string '3'`) or truncated (`'later' -> 'late'`).
`03`, `+3` and `1_000` are refused as today, since `int()` changes their text
and trimming does not (decision D9). The quote is the trimmed cell, what the
comparison compared (decision D7).

**One new refusal** (decision D8). An emitted value that keeps whitespace
around it, ` later ` written `phase = " later "`, passed and is now refused:
`'later' -> ' later '`. The trim is applied to the source side only, as the
spec says. The emitter never writes such a value, so only an altered emitter
meets the refusal, and it fails closed.

**It adds no pass for any corruption SR-147 names.** The only emitted text the
trim turns from a finding into a pass is an integer column's source cell with
the whitespace around it removed. That is the emitter's own output for that
cell. It is not a corruption:

- dropped: an absent key re-reads as the empty cell, and the trimmed source
  is never empty, since a whitespace-only cell is not in the projection;
- truncated: any text shorter than the trimmed source differs from it;
- re-typed: the type judgment is unchanged, because it already trimmed;
- re-ordered: reference cells, which the trim does not touch.

Measured: WI-1085's eight breakages each still fail their class test or
clean-run test with the trim in (M5), and section 3's padded-loss cases
refuse a padded source in each class an integer cell can carry.

## 3. The tests, red first

All in `tests/test_migrate_carrier.py`, all in process: they call `main`
directly, with no subprocess and no scaffold. So none belongs in
`SLOW_MODULES`, and the module stays in the smoke tier. They rely on the
module's `Implements: TC-159` tag, as WI-1082's and WI-1085's did, so
TC-159's `evidence` stays the module. The drafts are in
`D:/rt1089/drafts.py`, measured in M5.

| Test | Done-when | Red at the base |
|---|---|---|
| `test_a_row_with_an_empty_id_cell_is_refused_on_both_branches_and_a_line_of_separators_is_skipped` | 1, 3 | yes, the spine half: `AssertionError: docs/requirements/system-requirements.csv` / `assert 0 == 1` |
| `test_a_padded_integer_cell_converts_without_its_padding_and_no_finding` | 2, 3 | yes: `assert 1 == 0` |
| `test_a_padded_integer_cell_whose_value_does_not_survive_is_still_refused[changed]` | 2, 3 | yes: `' 3 ' -> '4'` against `'3' -> '4'`, and `REFUSED - 2` |
| `...[dropped]` | 2, 3 | yes: `' 3 ' -> ''` against `'3' -> ''`, and `REFUSED - 2` |
| `...[retyped]` | 2, 3 | yes: the sibling row's false `' later ' -> 'later'` line, and `REFUSED - 2` |
| `...[truncated]` | 2, 3 | yes: the sibling row's false `' 3 ' -> '3'` line first |
| `...[repadded]` | 2, 3 | yes: the sibling row's false `' 3 ' -> '3'` line where the plant's should be |

**The empty-id test** (Done-when 1, its own commit). Two trees in one
function, to hold the smoke count down, as WI-1085's past-header test does:

- `system-requirements.csv`: a `# a preamble line`, the header
  `SR-ID,Title,Status`, `SR-001,"Adder\nsecond line",Accepted`, `,,` and
  `,"Orphan\nsecond line",Accepted`;
- `open-items.csv`: the header `OI-ID,Title,Status`, `OI-1,"t\nsecond
  line",pending`, `,,` and `,"orphan\nsecond line",pending`.

For each, the writing `main` exits 1. Its error stream is exactly the two
literal lines `LOSSY - <registry>: line 6: a row with an empty SR-ID cell`
(off the spine, `line 5: ... OI-ID cell`) and `REFUSED - 1 cell(s) did not
survive the round-trip`. Its standard stream names the registry with `(1
rows, `, so the separator line is no row and, by the exact error stream, no
finding. No `.toml` is left in the tree, and the source's bytes are
unchanged. The two-line rows and the preamble make the line the row starts
on differ from the line it ends on, from its ordinal and from the body's
line, so each of the three line breakages in M5 fails it. The continuation
lines read `second line",...`, which the raw id leg does not take for a
record head (N-b).

**The padded clean test** (Done-when 2). One spine registry,
`SR-ID,Title,Phase,Status` with `SR-001,Adder, 3 ,Accepted` and `SR-002,Later,
later ,Accepted`. The writing `main` exits 0, the error stream is empty, the
standard stream says `round-trip clean.`, and the written file is exactly
`phase = 3` for SR-001 and `phase = "later"` for SR-002, each without its
padding.

**The padded-loss test** (Done-when 2), parametrized over five plants into
the same registry's emitted text, each wrapping `rows_to_toml` as WI-1085's
class test does:

| id | Plant | LOSSY line after `docs/requirements/system-requirements.csv ` |
|---|---|---|
| `changed` | `phase = 3` to `phase = 4` | `SR-001.phase: '3' -> '4'` |
| `dropped` | the `phase = 3` line removed | `SR-001.phase: '3' -> ''` |
| `retyped` | `phase = 3` to `phase = "3"` | `SR-001.phase: re-typed, expected an integer and re-read a string '3'` |
| `truncated` | `phase = "later"` to `phase = "late"` | `SR-002.phase: 'later' -> 'late'` |
| `repadded` | `phase = "later"` to `phase = " later "` | `SR-002.phase: 'later' -> ' later '` |

Each asserts exit 1 and an error stream of exactly that LOSSY line and
`REFUSED - 1 cell(s) did not survive the round-trip`. No converted file may
exist, and the source's bytes must be unchanged. Each is red at the base,
because the other padded row's false refusal adds a second LOSSY line and,
where the plant is SR-001's, because the base quotes ` 3 ` untrimmed.
`[repadded]` is the one case the base passes on its own (M4); here it pins
that the trim is the source side's alone.

**Unchanged:** every existing test, WI-1085's past-header and class tests and
WI-1082's clean-run tree included. The clean-run tree's integer cells carry
no padding, and they pass under the prototype unchanged.

**Smoke tier membership.** At this base the tier collects 4,070 of
`max-tests = 4235`.
<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="5c89676de" -->
The branch adds seven items, all in the smoke tier: one in the first commit
(4,071), six in the second (4,077). That is under the ceiling, so
`[smoke-budget]` is not re-stamped (decision D12).
<!-- fig: derived="4,077 = 4,070 + 1 + 1 + 5" -->

## 4. The rows (Done-when 3)

Two `Accepted` rows, each amended in text only, written against the texts the
thirteenth sitting re-accepted. No other cell of either changes. TC-159's
`evidence` is regenerated by `trunk_step.py --regen` and stays the module. No
status moves. Searched: every row of the SR, LLR, TC and interface registries
for "round trip", "round-trip", "LOSSY", "converter", "carrier conver", "id
cell", "padded" and "whitespace". Three rows touch the converter and stay
true unchanged: LLR-382 (the comparison re-derives each converted cell's text
through the one value-to-cell home, which the trim does not change), LLR-250
(the bridging cell is one of the converter's reference columns) and IF-103's
row (`LOSSY -` lines and exit 1 on a cell that does not round-trip). SR-147,
IF-103's row and IF-103's contract body are not touched: the contract already
says each cell that does not survive is a LOSSY line and exit 1, and an
id-less row's cells are such cells.

### LLR-165 (`Accepted`, SR-147; `detail` amended, `rationale` gains two sentences)

Four places in the detail change. Every other sentence is kept word for word.
The first commit lands the empty-id half ((c), (d), the rationale's first
sentence); the second lands the trim ((a), (b), the rationale's second).

(a) The typing sentence. Today:

> A cell is typed by its COLUMN, not by guessing: a reference column becomes
> an array, an integer column an integer, or its text where the cell does not
> read as one, an empty cell an absent key, and everything else stays a
> string - this is a carrier change, not a schema change.

becomes (decision D10):

> A cell is typed by its COLUMN, not by guessing: a reference column becomes
> an array, an integer column an integer, or its text where the cell does not
> read as one, in either case without the whitespace around the cell, an
> empty cell an absent key, and everything else stays a string - this is a
> carrier change, not a schema change.

(b) After "A reference array is then compared element by element with the
source's references, in their order.", one sentence is inserted:

> An integer column's cell is compared with its source cell trimmed of the
> whitespace around it, as it is written, so a padded cell whose value
> survives is no loss while one whose value does not survive still is.

(c) After "A row of a comma-separated registry, on the spine or off it, that
carries more cells than its header is a loss too, since no column receives
the cells past it.", one sentence is inserted:

> So is a row of such a registry whose id cell is empty while another of its
> cells holds text, since no table can be keyed by it; a line of nothing but
> separators is no row.

(d) The command sentence's list. Today:

> ... each cell that does not survive the round trip is printed on the error
> stream as a LOSSY line naming the registry, the row and the cell, a
> re-typed cell's line naming the type its column gives and the type it was
> re-read as, and each row carrying cells past its header as a LOSSY line
> naming the registry, the row and how many cells lie past the header; the
> run then prints ...

becomes:

> ... each cell that does not survive the round trip is printed on the error
> stream as a LOSSY line naming the registry, the row and the cell, a
> re-typed cell's line naming the type its column gives and the type it was
> re-read as, each row carrying cells past its header as a LOSSY line naming
> the registry, the row and how many cells lie past the header, and each row
> with an empty id cell as a LOSSY line naming the registry and the line of
> the file the row starts on; the run then prints ...

The whole amended detail, for the sitting:

> The converter walks the four spine tiers and the off-spine registries
> beside them and returns its findings and the files it wrote; it writes only
> when its caller asks it to, so its check mode converts and compares in
> memory and writes nothing. A writing run, too, converts and compares in
> memory every registry it converts, the spine tiers and the off-spine
> registries alike, before it writes any: when any cell of any of them does
> not survive the round trip it writes none of them, and when every cell
> survives it writes each converted registry beside its source. Each row is
> written as a table under its tier, keyed by its id with the id PREFIX
> RETAINED and the key BARE, since TOML allows a hyphen in a bare key,
> because about 6,400 hand-authored citations use the prefixed token and a
> numeric key buys no type change: TOML keys are always strings, and a
> zero-padded number and the plain number are two legal DIFFERENT keys, which
> is a near-miss the prefixed form does not have. A cell is typed by its
> COLUMN, not by guessing: a reference column becomes an array, an integer
> column an integer, or its text where the cell does not read as one, in
> either case without the whitespace around the cell, an empty cell an absent
> key, and everything else stays a string - this is a carrier change, not a
> schema change. A long or newline-bearing value is written as a multi-line
> basic string; the standard TOML reader is read-only by design, so the kit
> writes its own TOML, as its work-item converter and its scaffold's policy
> writer already do. The need tier's conversion keeps the edge-case table's
> own lifecycle, scenario and expected cells as THEMSELVES and writes each
> need's status from its heading, a draft heading giving Drafted and any
> other Accepted, retiring section-as-state. The comparison re-reads what was
> emitted and compares it with a projection of each row's cells built from
> the raw source under either carrier, so ONE comparison serves both instead
> of a second copy that drifts. It judges each cell's type before its
> content, so a cell re-read in a type other than the one its column gives it
> is a loss even where its text matches: an integer re-read as a string, a
> string re-read as an integer, and a reference cell re-read as one string or
> as an array holding an element that merges two references are each
> refused, since a reference column gives an array whose every element is one
> reference. A reference array is then compared element by element with the
> source's references, in their order. An integer column's cell is compared
> with its source cell trimmed of the whitespace around it, as it is written,
> so a padded cell whose value survives is no loss while one whose value does
> not survive still is. A row of a comma-separated registry, on the spine or
> off it, that carries more cells than its header is a loss too, since no
> column receives the cells past it. So is a row of such a registry whose id
> cell is empty while another of its cells holds text, since no table can be
> keyed by it; a line of nothing but separators is no row. A status word the
> converter does not recognise is copied, never mapped. Run as a command, it
> prints one line per registry it converts, naming the source, the converted
> file, the row count and the size; each cell that does not survive the round
> trip is printed on the error stream as a LOSSY line naming the registry,
> the row and the cell, a re-typed cell's line naming the type its column
> gives and the type it was re-read as, each row carrying cells past its
> header as a LOSSY line naming the registry, the row and how many cells lie
> past the header, and each row with an empty id cell as a LOSSY line naming
> the registry and the line of the file the row starts on; the run then
> prints that it refused, giving the number of LOSSY lines it printed as the
> number of cell(s) that did not survive the round-trip, and exits 1, having
> written nothing; a clean run says the round trip is clean and exits 0.

The rationale gains, at its end (decision D11):

> A row with an empty id cell is a loss rather than a blank line, because
> every row is written under its id, so a row without one would be dropped,
> cells and all. An integer column's cell is compared trimmed because it is
> written without the whitespace around it, which is separator syntax there
> as it is between references, and content in a text cell; compared
> untrimmed, a padded integer that survived was refused.

Clause accounting:

- Kept verbatim: every sentence but the typing sentence and the command
  sentence, and within those every clause they held. The rationale's
  sentences are kept.
- Kept, widened by one clause: the typing sentence (a), "in either case
  without the whitespace around the cell", which states what the emitter
  already does.
- Kept, one conjunction moved: the command sentence (d), "and each row
  carrying" becomes "each row carrying", so the new item can close the list.
- New: the integer trim in the comparison (b); the id-less row as a loss on
  both branches and the separator line as no row (c); the id-less row's LOSSY
  line (d). No clause goes.

Row rules:

1. No code name. "LOSSY line" names a printed word, "id cell" is the
   registry's own vocabulary, and "comma-separated registry" is a carrier,
   not a symbol. Nothing inherited needed a scrub.
2. Each new clause is driven by a test TC-159 names (section 3). "In either
   case without the whitespace around the cell": the padded clean test's
   exact written text, `phase = 3` and `phase = "later"`. "Compared with its
   source cell trimmed ..., so a padded cell whose value survives is no
   loss": the padded clean test's exit 0 and `round-trip clean.` "While one
   whose value does not survive still is": the five padded-loss cases. The
   id-less row as a loss, on the spine and off it: the empty-id test's two
   halves. "A line of nothing but separators is no row": the same test's `(1
   rows, ` and its exact error stream. "Naming the registry and the line of
   the file the row starts on": the same test's literal lines, `line 6` after
   a preamble and two-line rows, and `line 5`. Every inherited clause keeps
   the tests it had.
3. Against SR-147. Refusing an id-less row, its cells dropped, with exit 1
   and a finding naming the registry, is that criterion's refusal of a
   dropped cell. The line names the row's place, since the row has no id,
   and every field of it, since all are lost; the past-header line names a
   stray cell's place the same way. The trim contradicts no class: the
   whitespace around an integer column's cell is not its content, so the
   value is neither truncated nor re-typed when the trimmed cell survives,
   and a value that does not survive is still refused (section 2). The row
   adds no obligation outside the migration's proof.

### TC-159 (`Accepted`, verifies SR-147 and LLR-165; `method` and `expected` amended)

Each gains its new cases after the past-header ones; every other sentence is
kept word for word. The first commit inserts the empty-id sentences, the
second the padded ones.

`method`, inserted after "Run the conversion writing over a spine registry,
then an off-spine registry, holding a row with two cells past its header.":

> Run the conversion writing over a spine registry, then an off-spine
> registry, holding a keyed row, a line of nothing but separators and a row
> with an empty id cell, each row spanning two lines and the spine registry
> opening with a preamble line. Run the conversion as a command, writing,
> over a spine registry whose integer column holds a padded integer and
> padded text that does not read as one, as it is and with the emitted value
> of a padded cell in turn changed, dropped, re-typed, truncated and re-read
> with whitespace around it.

`expected`, inserted after "... worded the same on the spine as off it; the
run prints that it refused, counting that one line, exits 1 and writes
nothing, its source unchanged.":

> Each row with an empty id cell is refused: its one LOSSY line names the
> registry and the line of the file the row starts on, worded the same on the
> spine as off it, and the line of separators gives no LOSSY line and no row;
> the run prints that it refused, counting that one line, exits 1 and writes
> nothing, its source unchanged. The padded registry as it is converts with
> no finding: the run says the round trip is clean and writes each padded
> cell without its padding, the integer as an integer and the text as text.
> Each padded cell whose emitted value is changed, dropped, re-typed,
> truncated or re-read with whitespace around it is refused: the run prints
> one LOSSY line naming the registry, the row and the cell, then prints that
> it refused, counting that one line, exits 1 and writes nothing, its source
> unchanged.

The whole amended `method`, for the sitting:

> Convert, writing, a tree holding the need, spine and off-spine registries,
> among their cells reference arrays, an integer, an integer column's
> non-integer text and a string that reads as a number, and assert the run
> reports no finding and writes each converted registry, which the standard
> TOML reader re-parses, so the round trip is cell-for-cell identical to the
> source for every row of every tier; run the check mode over the live
> repository, whose registries are already converted, and assert it reports
> no finding. Then DRIVE the loss detector against corruption classes (a
> dropped row, a dropped field, a changed prose value, a changed integer
> value, a reference lost from a ref list) and assert each is REFUSED with a
> finding naming the dropped row or the changed field, so the clean result is
> evidence rather than a check that cannot fail. Run the conversion as a
> command, writing, over a spine registry whose emitted text carries in turn
> each class of corruption SR-147 names: a dropped cell, a truncated value, a
> re-typed value (an integer re-read as a string, a reference array re-read
> as one string, a reference array holding an element that merges two
> references, a string re-read as an integer) and a re-ordered reference
> array. Run the conversion writing over a spine registry, then an off-spine
> registry, holding a row with two cells past its header. Run the conversion
> writing over a spine registry, then an off-spine registry, holding a keyed
> row, a line of nothing but separators and a row with an empty id cell, each
> row spanning two lines and the spine registry opening with a preamble line.
> Run the conversion as a command, writing, over a spine registry whose
> integer column holds a padded integer and padded text that does not read as
> one, as it is and with the emitted value of a padded cell in turn changed,
> dropped, re-typed, truncated and re-read with whitespace around it. Run the
> conversion writing over a tree holding a spine registry that loses a cell
> beside an off-spine registry that converts clean, and over a tree holding
> the reverse.

The whole amended `expected`, for the sitting:

> The tree's conversion reports no finding and writes every converted
> registry beside its source, each holding the text its conversion emits and
> each re-parsing; the check mode over the live repository reports no
> finding. Each corruption class is refused with a finding naming the dropped
> row or the changed field. Each class SR-147 names is refused: the run
> prints one LOSSY line naming the registry, the row and the cell, a re-typed
> cell's line naming the type its column gives and the type it was re-read
> as, then prints that it refused, counting that one line, exits 1 and writes
> nothing, its source unchanged. Each row carrying two cells past its header
> is refused: its one LOSSY line names the registry, the row and the two
> cells past the header, worded the same on the spine as off it; the run
> prints that it refused, counting that one line, exits 1 and writes nothing,
> its source unchanged. Each row with an empty id cell is refused: its one
> LOSSY line names the registry and the line of the file the row starts on,
> worded the same on the spine as off it, and the line of separators gives no
> LOSSY line and no row; the run prints that it refused, counting that one
> line, exits 1 and writes nothing, its source unchanged. The padded registry
> as it is converts with no finding: the run says the round trip is clean and
> writes each padded cell without its padding, the integer as an integer and
> the text as text. Each padded cell whose emitted value is changed, dropped,
> re-typed, truncated or re-read with whitespace around it is refused: the
> run prints one LOSSY line naming the registry, the row and the cell, then
> prints that it refused, counting that one line, exits 1 and writes nothing,
> its source unchanged. Each writing run over a registry that loses a cell
> beside one that converts clean reports the loss, exits 1 and writes neither
> converted registry.

Clause accounting, each new clause with the test that drives it (all in
`tests/test_migrate_carrier.py`, which the module's `Implements: TC-159`
names; the test names stay out of the row, rule 1):

- The id-less row on both branches, its one LOSSY line naming the registry
  and the line the row starts on, worded alike, the refusal counting it,
  exit 1, nothing written, the source unchanged; the separator line giving no
  LOSSY line and no row: the empty-id test, both halves.
- The padded registry converting clean, its cells written without their
  padding: the padded clean test.
- The five padded losses, each refused with one LOSSY line, the refusal
  counting it, exit 1, nothing written, the source unchanged: the padded-loss
  test's `[changed]`, `[dropped]`, `[retyped]`, `[truncated]` and
  `[repadded]`.
- Every inherited clause: kept, with the tests WI-1085's plan section 4 maps
  to it, none of which changes.

Row rules. (1) No code name; nothing inherited to scrub. (2) Every observable
is an assertion of a test named above. (3) Nothing it states goes beyond
LLR-165 amended: the id-less row's loss and line, the separator line as no
row, the trim and its "still is", the written cell without its padding, the
LOSSY lines, the refusal counting them and the write rule. Nothing goes
beyond SR-147: dropped cells refused with exit 1 and a finding naming the
registry and the row's place, and a padded value that does not survive still
refused.

## 5. The RESYNC entry (Done-when 3)

Appended after WI-1085's entry, before "## 5. Promotion", anchored at this
branch's base. The first commit writes the empty-id half (the title's first
clause, its paragraph and its what-to-do paragraphs), since
`scripts/check_resync.py` refuses a shipped change from the base with no
entry. The second completes it to this:

> ### The carrier conversion refuses a row with an empty id cell, and no longer refuses a padded integer cell [since 5c89676de]
>
> *(Anchored at the preceding commit: the change lands in the commits after it.)*
>
> **What changed.** The default converting mode of `scripts/migrate_carrier.py`,
> `--check` and writing alike, changes two verdicts.
>
> **A row with an empty id cell is now refused.** A row of a comma-separated
> registry, on the spine (`system-requirements.csv`,
> `low-level-requirements.csv`, `test-cases.csv`) or off it (`open-items.csv`,
> `agents.csv`, `interfaces.csv`, `components.csv`), whose id cell was empty
> or blank while another of its cells held text, was dropped with no finding:
> the converted `.toml` lacked the row, and a writing run wrote it so. Such a
> row is now a finding naming the registry and the line of the file the row
> starts on, `LOSSY - <registry>: line <n>: a row with an empty <id column>
> cell`, for example `LOSSY - docs/requirements/system-requirements.csv: line
> 3: a row with an empty SR-ID cell`, and the run exits 1 writing nothing. A
> line of nothing but commas is still skipped. A row with an empty id cell
> and cells past its header prints both lines.
>
> **A padded integer cell is no longer refused.** The script writes an
> integer column's cell (`Phase`, `MaxAge`, `SampleSize`, `MinWorkItems`)
> without the whitespace around it, `phase = 3` for ` 3 ` and `phase =
> "later"` for ` later `, but its round-trip comparison held the untrimmed
> cell and refused the conversion: `LOSSY - <registry> SR-001.phase: ' 3 ' ->
> '3'`. It now trims the source cell the same way before comparing, so such
> a cell converts clean. A value that does not survive is still refused, and
> its line now quotes the source cell trimmed (`'3' -> '4'`, where it printed
> `' 3 ' -> '4'`). A text cell's whitespace is still content, and a change to
> it is still refused.
>
> **What to do.** If a converting run now reports a row with an empty id
> cell, open that registry's `.csv` at the line it names. Give the row the id
> it should have, or delete the line if the registry should not hold it. Run
> `python <kit>/scripts/migrate_carrier.py --root . --check` until it reports
> `round-trip clean.`, then run it without `--check`.
>
> If your registries were converted before this change, a row with an empty
> id cell was dropped from the converted `.toml` with no finding. To find
> any: in a scratch copy of the repository, bring back each registry's `.csv`
> (`git show <commit before the conversion>:<source path> > <source path>`)
> and run `python <kit>/scripts/migrate_carrier.py --root <scratch copy>
> --check`. Each `a row with an empty ... cell` line names a row your `.toml`
> lacks; carry its cells into the registry by hand, under the id it should
> have had. Nothing to do if no such line appears. A padded integer cell owes
> nothing: a conversion that went through held none, and one refused for its
> padding alone now converts.
>
> **Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.
>
> **Project-owned files — edit:** none.

## 6. Commits, checks and close-out (Phase 2)

1. `WI-1089: the carrier converter refuses a row with an empty id cell`. The
   empty-id test first, run and recorded red. Then section 1's code,
   LLR-165's empty-id clauses ((c), (d), the rationale's first sentence),
   TC-159's empty-id sentences, the RESYNC entry's first half, and
   `trunk_step.py --root . --regen` staged.
2. `WI-1089: the carrier comparison trims an integer column's source cell as
   the emitter does`. The padded clean and padded-loss tests first, run and
   recorded red. Then section 2's code, the breakage runs recorded, LLR-165
   completed ((a), (b), the rationale's second sentence), TC-159 completed,
   the RESYNC entry completed, and regen staged.
3. `WI-1089: close out`. The spec's `## Deliverable`, the Done-when ticks,
   the move by `spec_move.py`, `specref = ""`, `check_docs.py` and a hand fix
   of any broken link, and the log fragment
   `docs/log.d/WI-1089-carrier-pad-and-noid.md`.

Tests run before the close, each with its real summary line, `-n 6` at most
and `--basetemp` under `D:/rt1089`:

- every module importing or running the migrator:
  `tests/test_migrate_carrier.py`, `tests/test_cell_classes.py`,
  `tests/test_csv_header.py`, `tests/test_gen_cases.py`,
  `tests/test_intake_held_act.py`, `tests/test_llr_trace_cells.py`,
  `tests/test_old_kit_resync.py`, `tests/test_policy_one_home.py`,
  `tests/test_rule_sync.py`, `tests/test_spine_carrier.py`,
  `tests/test_trace_coherence.py`, `tests/test_trajectory_staged.py`;
- `trace.py --tests-for`'s two, `tests/test_assumption_rules.py` and
  `tests/test_llr_trace_cells.py` (TC-159's tag lives only in the first
  module above);
- the pack's readers (`tests/test_resync_pack.py`,
  `tests/test_check_resync.py`, `tests/test_kit_path_invariant.py`,
  `tests/test_generated_newlines.py`, `tests/test_held_rung_doctrine.py`) and
  `tests/test_smoke_budget.py`;
- the ratchets and layers: `tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
  `tests/test_dogfood_sync.py`;
- then `trace.py --root . --strict`, `check_trajectory.py --root .
  --strict`, `check_complexity.py --root . --mode enforce`,
  `scripts/check_resync.py --root .`, and `run_menu.py smoke` once at the
  end.

No decisions record is needed: LLR-165 and TC-159 state every choice.

**Acts owed to automated adjudication**, each an amended `Accepted` row
re-accepted at the thirteenth sitting:

- LLR-165 `detail` and `rationale`;
- TC-159 `method` and `expected`, a MEANING change: two cases added (the
  id-less row on both branches with the separator line, and the padded
  integer cell clean and in five losses), nothing cut.

## 7. Found, not fixed (for the coordinator to file or dismiss)

- **N-a. An id-less row of the need tier's markdown is dropped with no
  finding** (M4). The need reader's row is the line shaped `| SN-### |`, and
  its raw oracle reads that same shape, so a line without an id is no row by
  that tier's own definition; its table's header and separator lines are
  id-less lines too, so refusing "a row with an empty id" there needs a rule
  of its own. Outside this row, whose two branches are the comma-separated
  ones the spec names. *(Ruled: folded in if the need reader exposes such a
  row; it does not, so it is not built and the Deliverable records it. See
  the rulings.)*
- **N-b. The off-spine raw id leg takes a quoted cell's continuation line for
  a record head** (M4): `OI-1,"t\ntitle",pending` is refused with `title
  heads a record in the source and is not a table in the conversion`. Its
  pattern reads every source line, not each record's first. A false refusal,
  never a pass.
- **N-c. The integer normalisations `int()` makes beyond trimming are
  refused** (M4): `03`, `+3` and `1_000` convert to `3`, `3` and `1000`, and
  the comparison reports the text change. Fails closed. Not pinned by a test
  (decision D9).
- **N-d. The past-header line names an id-less row by its empty first cell**
  (`'': 1 cell(s) past the 3-column header`, M4). With this row such a row
  also prints its empty-id line, which names the line (D4), so the adopter
  can find it; the past-header words are left as WI-1085 set them.

*(Ruled: N-b, N-c and N-d go to the Deliverable's "Found, not fixed".)*

## 8. Decisions for the coordinator

- **D1. Two commits for the build, the empty-id finding first** (the silent
  loss a writing run still writes), then the trim. The rows and the RESYNC
  entry are amended in the commit whose code they describe, as WI-1085's
  were.
- **D2. The empty-id line reads `<registry>: line <n>: a row with an empty
  <id column> cell`**, one wording for both branches through one helper,
  the id column named as the header names it. The alternatives: add a count
  of the cells lost (`... holding 2 cell(s)`), or quote the row's first cell
  that holds text.
- **D3. The position is the file's line the row starts on**, a preamble and
  every line break inside a quoted cell counted, as `trace.py`'s shape check
  names a line. The alternative is the record's ordinal under the header
  (`row 2`), simpler on the spine but not where an editor opens.
- **D4. "Any other cell" includes a cell past the header**, and a row with an
  empty id cell and cells past its header prints both its lines, the refusal
  counting 2; the past-header line keeps WI-1085's words. The alternative
  prints the empty-id line alone for such a row, changing what an existing
  finding prints.
- **D5. A whitespace-only id cell is an empty id cell** (the module's rule
  for any cell), and a line of separators with spaces among them is skipped
  as a line of separators is.
- **D6. The trim lives in the comparison's per-cell judgment, for integer
  keys only, written out as `str.strip()`**, not called through the emitter,
  so the oracle stays independent of the code under test.
- **D7. A padded integer cell's LOSSY line quotes the source cell trimmed**,
  what the comparison compared (`'3' -> '4'`). The alternative quotes it as
  the file holds it (`' 3 ' -> '4'`), keeping the base's words for those
  lines, but then the re-padded plant reads `' later ' -> ' later '`.
- **D8. The trim is the source side's alone**, so an emitted value carrying
  whitespace around it is newly refused (base passed it). Only an altered
  emitter writes one; `[repadded]` pins it.
- **D9. `03`, `+3` and `1_000` stay refused and are not pinned by a test**
  (N-c): the spec's settled choice is the trim and no more. The alternative
  pins them with a guard, which would cement a refusal a later row may want
  to lift.
- **D10. LLR-165's typing sentence gains "in either case without the
  whitespace around the cell"**, which states what the emitter does and is
  what the trim mirrors. Without it the trim clause would rest on a rule the
  row does not state.
- **D11. LLR-165's rationale gains the two sentences** in section 4. They can
  be dropped for a detail-only amendment.
- **D12. Seven smoke items, none slow, and no re-stamp**: 4,077 against
  `max-tests = 4235`.
- **D13. No id, no decisions record, IF-103's contract body unchanged**, and
  no other row amended (LLR-382, LLR-250 and IF-103's row stay true).
- **D14. N-a to N-d are recorded here, not fixed**, for the coordinator to
  file or dismiss; the build's Deliverable carries whichever the coordinator
  keeps as "Found, not fixed". *(Ruled: all four are recorded there; N-a was
  conditionally folded in and is not built, since the need reader never sees
  an id-less line as a row.)*
