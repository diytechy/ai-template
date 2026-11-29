# WI-1085 plan, revision 2: the carrier converter refuses a re-typed value and a spine cell past its header, each corruption class tested

Written in the worktree `D:/ai-template-wt-wi1085`, branch `maint/wi-1085`,
cut from `refactor_again` at `274dd611e`. `planmode = "single"`: revision 1
(`245f24ed2`) carried the plan alone. Revision 2 records the coordinator's
rulings, and the build follows it.

## Coordinator's rulings (2026-11-28, on revision 1)

- **Approved, with two changes.** D1 to D8, D10, D11 and D12 are confirmed as
  proposed.
- **D2:** the RESYNC entry says plainly that a spine row with a trailing comma
  is now refused, and quotes the line naming the row, as the off-spine branch
  already does (section 5).
- **D11:** `max-tests` is re-stamped at about 4% over the count the branch
  measures, with the reason. The coordinator reconciles it with the sibling
  branches at the merges.
- **D9: changed.** LLR-165 is amended here and its next sitting reads it
  whole, so it must not carry a clause the code does not do. "Counting the
  lost cells" is reworded to what the refusal line counts: its findings,
  printed as "cell(s) did not survive the round-trip". The printed line does
  not change. Both halves of the past-header test now carry two stray cells,
  so a test drives the count: one LOSSY line for two cells, and `REFUSED - 1
  cell(s)` (sections 3 and 4).
- **N2: folded in.** The spec's settled choice says a reference column must
  re-read as "an array of the source's references in their order". So the
  typed comparison now judges a reference cell element by element. Its
  declared type is an array of references, each element one reference (text
  holding no `;`, `,` or whitespace). An element merging two references
  (`["SN-001 SN-002"]`) is re-typed, and an array of references is compared
  element by element with the source's references, in order (section 2). The
  merged element is a seventh case of the class test, red first (section 3),
  and LLR-165 and TC-159 state it with the other reference case (section 4).
  Re-measured on the prototype: the class drafts give `5 failed, 44 passed in
  2.77s` against today's module and `49 passed in 2.43s` against the
  prototype. Every legacy registry in the kit's history, 1,292 rows, converts
  with 0 findings under both, the same lists. Every LOSSY line today's module
  prints is still printed in the same words.
- **N1 and N3** are recorded in the Deliverable's "Found, not fixed", not
  fixed here. **N4** is answered by D9.

Read in full: the spec `docs/work/queued/WI-1085-carrier-retype-and-stray.md`
(its two fixes and their order, its settled choices, its coverage bound); its
scope critique `docs/reviews/2026-11-28-scope-critiques/WI-1085.md`;
WI-1082's closed spec
`docs/archive/work/complete/WI-1082-carrier-channel-and-loss.md` ("Found, not
fixed" F1 and F2, the TC-159 narrowing, its acts owed) and its plan
`docs/plans/WI-1082/plan.md` (section 4's clause accounting for LLR-165 and
TC-159, section 7's probes). Code read: `project-trajectory/scripts/migrate_carrier.py`
whole, with `kitlib/spine.py`'s `csv_body`, `csv_reader` and `value_to_cell`.
Rows read: SR-147, LLR-165, TC-159 (the texts WI-1082 left), IF-103's
contract body. Tests read: `tests/test_migrate_carrier.py` whole,
`tests/conftest.py` (`SLOW_MODULES`, `load_script`), the two complexity
ratchets' entries for the module, `tests/test_csv_header.py`'s raw-reader
census, and the uses of the module in every other importer (section 6). Also
read: `project-trajectory/RESYNC_PACK.md`'s WI-1082 entry,
`scripts/check_resync.py`'s entry rule and `docs/stack.ini` `[smoke-budget]`.

**The measurements used scratch scripts and a throwaway prototype outside the
repository**, all under `D:/rt1085`: `repro.py` runs the converting mode's
`main` in process over a tree per case, planting a corruption into the
emitted text where the case needs one; `history.py` converts every legacy
registry the kit's own history holds; `breakage.py` runs named test nodes
against deliberately broken copies; `proto/migrate_carrier.py` is today's
module with sections 1 and 2 applied; `prototests/` is a copy of the test
module with section 3's tests drafted in, run against either module. The
worktree was never patched; `git status` was clean before this commit.

## Ids

None minted. LLR-165 already owns the converter's comparison and its LOSSY
refusal, and TC-159 its tests; the two fixes are more of the same loss
detection. LLR-556 to LLR-558 and TC-656 to TC-658 stay unminted.

## Measured (this branch's base, `274dd611e`)

**M1. A spine cell past the header is dropped in silence** (WI-1082's F1). A
`system-requirements.csv` holding `SR-ID,Title,Status` and the row
`SR-001,Adder,Accepted,a stray cell past the header`, converted writing:

```
=== f1-spine-past-header
  exit 0
  out: migrate_carrier: docs/requirements/system-requirements.csv -> docs/requirements/system-requirements.toml (1 rows, 58 bytes)
  out: migrate_carrier: round-trip clean.
  written: ['docs/requirements/system-requirements.toml']
    [requirement.SR-001]\ntitle = "Adder"\nstatus = "Accepted"\n\n
```

The stray cell is gone and the file is written. The same row in an
`open-items.csv`:

```
=== f1-offspine-past-header
  exit 1
  out: migrate_carrier: docs/requirements/open-items.csv -> docs/requirements/open-items.toml (1 rows, 49 bytes)
  err: migrate_carrier: LOSSY - docs/requirements/open-items.csv: 'OI-1': 1 cell(s) past the 3-column header
  err: migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip
  written: none
```

The spine branch reads through `kitlib.spine.csv_reader`, a `csv.DictReader`
that files the cells past the header under its `None` key. The emitter
(`rows_to_toml`) and the oracle's projection in `convert` both walk the
header, so neither sees the key.

**M2. A re-typed value compares clean** (WI-1082's F2). One row
`SR-001,Addition,The system shall add two numbers.,SN-001;SN-002,3,1,Accepted`
under `SR-ID,Title,Requirement,SN-Refs,Phase,Priority,Status` converts clean
to `phase = 3`, `sn_refs = ["SN-001", "SN-002"]`, `priority = "1"`. With the
emitted text planted, each writing run passes and writes the re-typed file
(abridged; each run also printed its per-registry line and its written
file):

```
=== f2-int-as-string
  planted: 'phase = 3\n' -> 'phase = "3"\n'
  exit 0
  out: migrate_carrier: round-trip clean.
    re-read: {... 'phase': '3', ...}
=== f2-refs-as-one-string
  planted: 'sn_refs = ["SN-001", "SN-002"]' -> 'sn_refs = "SN-001;SN-002"'
  exit 0
  out: migrate_carrier: round-trip clean.
    re-read: {... 'sn_refs': 'SN-001;SN-002', ...}
=== f2-text-as-int
  planted: 'priority = "1"' -> 'priority = 1'
  exit 0
  out: migrate_carrier: round-trip clean.
=== f2-text-as-float-offspine
  planted: 'version = "4.8"' -> 'version = 4.8'
  exit 0
  out: migrate_carrier: round-trip clean.
    re-read: {'agent': {'A-1': {..., 'version': 4.8}}}
```

`compare` turns the re-read value into cell text with `value_to_cell`
(`str(3)` is `"3"`, an array joins on `;`) and compares text with text, so a
value and its string read the same. The float case is the trap the module's
own `Version` comment warns of; a ref array holding an integer
(`["SN-001", 2]` for the source `SN-001;2`) also compares clean.

**M3. The other three classes are refused today; two are driven by no
test.** Same row, writing (abridged to the finding):

```
=== dropped-cell
  planted: 'title = "Addition"\n' -> ''
  exit 1
  err: migrate_carrier: LOSSY - docs/requirements/system-requirements.csv SR-001.title: 'Addition' -> ''
=== truncated
  planted: 'add two numbers.' -> 'add two'
  exit 1
  err: migrate_carrier: LOSSY - docs/requirements/system-requirements.csv SR-001.requirement: 'The system shall add two numbers.' -> 'The system shall add two'
=== reordered-refs
  planted: '["SN-001", "SN-002"]' -> '["SN-002", "SN-001"]'
  exit 1
  err: migrate_carrier: LOSSY - docs/requirements/system-requirements.csv SR-001.sn_refs: 'SN-001;SN-002' -> 'SN-002;SN-001'
```

Each exits 1 with `REFUSED - 1 cell(s) did not survive the round-trip` and
writes nothing. The dropped cell is driven at the command by WI-1082's
command test; no test drives a truncated or a re-ordered cell.

**M4. Edges measured for the rules below.**

- A trailing empty cell (`OI-1,t,pending,` under a 3-column header) is
  refused off the spine (`'OI-1': 1 cell(s) past the 3-column header`) and
  passes silently on the spine (`SR-001,Adder,Accepted,`).
- A record whose every cell is blank and wider than its header (`,,,,`) is
  skipped by both branches with no finding. `csv.DictReader` yields it as a
  row carrying `None: ['', '']`; the off-spine record split skips it before
  its length check.
- Two stray cells off the spine print `'OI-1': 2 cell(s) past the 3-column
  header` and `REFUSED - 1 cell(s) ...`: the refusal counts findings, not
  cells.
- A padded integer cell (` 3 `) is refused today, `SR-001.phase: ' 3 ' ->
  '3'`; a non-integer `Phase` (`later`) converts to `phase = "later"` and
  compares clean; a padded one (` later `) is refused.
- Two rows written in the reverse order compare clean (rows are keyed by id);
  two cells' values swapped are refused, one finding per cell.
- A ref array whose two references are merged into one element
  (`["SN-001 SN-002"]`) compares clean.
- A spine or off-spine row with an empty id cell is dropped with no finding.

**M5. The prototype** (sections 1 and 2 applied to the scratch copy only):

- Every case of M1 to M4 rerun. The spine's past-header row and the
  spine's trailing empty cell now exit 1 with `LOSSY -
  docs/requirements/system-requirements.csv: 'SR-001': 1 cell(s) past the
  3-column header`, written none; two stray cells print `'SR-001': 2 cell(s)
  past the 3-column header`; the all-blank wide record is still skipped. The
  five re-typed plants exit 1 with these lines, written none:

  ```
  LOSSY - docs/requirements/system-requirements.csv SR-001.phase: re-typed, expected an integer and re-read a string '3'
  LOSSY - docs/requirements/system-requirements.csv SR-001.sn_refs: re-typed, expected an array of strings and re-read a string 'SN-001;SN-002'
  LOSSY - docs/requirements/system-requirements.csv SR-001.priority: re-typed, expected a string and re-read an integer 1
  LOSSY - docs/agents.csv A-1.version: re-typed, expected a string and re-read a float 4.8
  LOSSY - docs/requirements/system-requirements.csv SR-001.sn_refs: re-typed, expected an array of strings and re-read an array holding a non-string ['SN-001', 2]
  ```

- **Additive.** Over every case, each LOSSY line today's module prints is
  printed by the prototype in the same words (`comm -23` of the sorted lines:
  empty). The only new lines are the re-typed and past-header ones above.
- **Every legacy registry in the kit's history converts clean under both**
  (`history.py`, check mode): the need markdown, the three spine CSVs, the
  four off-spine CSVs and the four off-spine templates at the spine cutover's
  parent `bb69a622b^` (12 registries, 607 rows); the open-items and agents
  cutover's parent `955cddec2^` (its 8 off-spine registries, 143 rows); the
  interface and component cutover's parent `2eb1c0c81^` (4 registries, 119
  rows); the old-kit re-sync pin `fd5916b97` (10 registries, 415 rows);
  and the four spine templates of `bb69a622b^` and of `fd5916b97` placed where
  a scaffold places them (4 rows each). Today's module: 0 findings on every
  tree. The prototype: 0 findings on every tree, the same lists.
  fig: cmd="python D:/rt1085/history.py D:/ai-template-wt-wi1085 D:/rt1085/proto/migrate_carrier.py (each legacy carrier path at bb69a622b^, 955cddec2^, 2eb1c0c81^, fd5916b97, and the spine templates of bb69a622b^ and fd5916b97)" rev="274dd611e"
  fig: derived="1,292 rows = 607 + 143 + 119 + 415 + 4 + 4"
- **The tests of section 3, drafted.** Against today's module the test
  module with the drafts gives `4 failed, 44 passed in 2.72s`: the three
  re-typed cases and the past-header test, each `AssertionError: assert 0 ==
  1` (exit 0). Against the prototype: `48 passed in 3.04s`, the whole module
  included.
- **Breakage runs** on the prototype, each one byte-exact replacement:

| Breakage | Node that fails | Assertion |
|---|---|---|
| ref token lists compared sorted | `[reordered]` | `assert 0 == 1` |
| a value that is a prefix of its source passes | `[truncated]`, `[dropped]` | `assert 0 == 1` |
| a text column's type not judged | `[retyped-text]` | `assert 0 == 1` |
| an integer column's type not judged | `[retyped-integer]`, and the clean-run test | `... SR-001.phase: re-typed, expected a string and re-read an integer 3'] == []` |
| an integer column's non-integer text judged as an integer | the clean-run test | `... LLR-001.phase: re-typed, expected an integer and re-read a string 'later'"] == []` |
| a reference column's type not judged | `[retyped-reference]` | `assert 0 == 1` |
| the spine's past-header findings not kept | the past-header test | `assert 0 == 1` |

- **Complexity** (the kit's cognitive census, `check_complexity.census`):
  `convert` falls from 21 to 16, since the read moves out; `compare` stays at
  10; the new functions score 0 to 8. Ruff's C901: each new or changed
  function at 7 or under (`convert` 4, the spine reader 4, `compare` 7), so
  the C901 ratchet's one entry for the module (`rows_to_toml`, 12) is
  untouched. The module grows from 660 to 705 SLOC, under the 1,000
  threshold.

## 1. The past-header finding (Done-when 2, landed first)

**Where.** `convert`'s spine loop reads each of the three spine CSVs and
keeps the rows carrying an id. That read moves into a sibling,
`_read_spine_csv(rel, src, id_col)`, returning `(header, rows, findings)`.
The read is unchanged: the same `utf-8-sig` decode with `errors="replace"`,
the same `csv_reader` (so the leading `#` preamble rule holds and the
raw-reader census in `tests/test_csv_header.py` is untouched), the same rows
in the same order. For each record it adds one finding when the record
carries cells past its header (the `None` key) and is not all blank. The
loop becomes `header, rows, shape = _read_spine_csv(rel, src, id_col)` and
`findings += shape`, ahead of the projection and `compare`, as the off-spine
branch puts its shape findings ahead of its comparison.

**The finding, word for word as the off-spine branch's.** One helper,
`_past_header(first, extra, width)`, holds the wording, `'<first>': <extra>
cell(s) past the <width>-column header`. `read_csv_records` calls it in place
of its inline format, with identical text, and the spine reader calls it
with the record's first cell, the count of cells under `None` and the
header's width, prefixed `<registry>: ` as `_convert_offspine` prefixes its
own. So the two branches print:

```
migrate_carrier: LOSSY - docs/requirements/system-requirements.csv: 'SR-001': 1 cell(s) past the 3-column header
migrate_carrier: LOSSY - docs/requirements/open-items.csv: 'OI-1': 1 cell(s) past the 3-column header
```

It names the registry and the row. The row is named by its first cell,
which is the id in every template and in every registry of M5's census.

**One rule on both branches** (decision D2):

- any record carrying a cell past its header is reported, an empty trailing
  cell included (`SR-001,Adder,Accepted,`), because the off-spine branch
  has always reported it (M4);
- a record whose every cell is blank is skipped and never reported. The
  off-spine split skips it before its length check, and `csv.DictReader`
  yields it as a row, so the spine reader skips it explicitly (M4, M5).

**The run refuses and writes nothing.** The finding joins `findings`, so
`main` prints it as a `LOSSY` line, prints `REFUSED - 1 cell(s) did not
survive the round-trip` and exits 1. WI-1082's gate, `_write_if_clean`,
writes only when the run raised no finding, so nothing is written, the
off-spine registries included (M5).

**Complexity.** `convert` falls from 21 to 16 (M5). The census refuses an
unrecorded improvement as it refuses growth, so the same commit re-stamps
`convert`'s row in `docs/complexity-baseline` down from `21 39` to `16 36`.
That row only; the rest of the file is not regenerated.

## 2. The typed comparison (Done-when 1)

**Where the typing is declared today.** Two column sets in the module:
`REF_COLS`, 19 reference columns (keys `assumption_refs`, `boundary_refs`,
`bridged_by`, `constrains`, `consumers`, `da_refs`, `delivered_with`,
`effect_at`, `emulates`, `hat_refs`, `inputs`, `obstacle_hats`, `requestors`,
`sn_refs`, `sr_refs`, `stakeholder_refs`, `superseded_by`, `verifies`,
`wi_refs`), and `INT_COLS`, four integer columns (keys `phase`, `max_age`,
`sample_size`, `min_work_items`). `cell_to_value` types each cell by them:
a reference column becomes a list of strings, an integer column an `int`
where its stripped text parses and that text otherwise, any other column its
raw string. `compare` keys on TOML keys and already derives `REF_KEYS = {KEY[c]
for c in REF_COLS}`. The plan derives `INT_KEYS = {KEY[c] for c in INT_COLS}`
beside it. `KEY` is one-to-one (113 columns, 113 keys), so a key names its
column, and there is still one declaration of each type.

**The rule.** Before its text, each cell's re-read value is judged against
the type its column declares for the source's text:

| The cell's key | Declared type | A clean cell |
|---|---|---|
| a reference key | an array of references, each element one reference (revision 2) | `sn_refs = ["SN-001", "SN-002"]` |
| an integer key, its source reading as an integer | an integer | `phase = 3` |
| an integer key, its source not reading as one | a string (the text kept) | `phase = "later"` |
| any other key | a string | `priority = "1"`, `version = "4.8"` |

"Reading as an integer" is `int()` over the source text, stripped, which is
the emitter's own test. It is written out in the comparison rather than
called through `cell_to_value`, so the oracle stays built from the raw
source.

**What the finding names.** A value of another type is a finding whatever its
text: `<registry> <id>.<key>: re-typed, expected <declared> and re-read
<type> <value>`. The `<type>` word is one of a string, an integer, a float,
a boolean, an array of references, an array holding a string that is not one
reference, an array holding a non-string, a table, or the name of a date or
time type. The `<value>` is the value's `repr`, cut at 60 characters. So the
finding names the registry, the row id and the cell, as SR-147's criterion
asks, and the two types. With revision 2 the reference lines read `expected
an array of references and re-read a string 'SN-001;SN-002'` and, for a
merged element, `expected an array of references and re-read an array
holding a string that is not one reference ['SN-001 SN-002']`.

**Then the content** (revision 2). A reference cell's array is compared
element by element with the source's references, split on today's
separators, in order. Any other cell's text is compared as today. A
mismatch gives today's `'<before>' -> '<after>'` finding. Once the type
stage has passed, every element is one reference, so the element comparison
agrees with today's token comparison of the re-joined text on every array
that reaches it, and a lost or re-ordered reference prints today's words. An
absent key is not judged for type. It is the empty cell, a dropped value,
and the content comparison reports it as today. One cell gives at most one
finding. So every finding today's comparison raises it still raises, in the
same words, and the only new findings are re-typed ones (M5, "Additive",
re-measured for revision 2). A value the source and the emitted text agree
on in type and content compares clean.

**It cannot raise a finding on a clean conversion.** By construction:
for every cell the emitter writes, `cell_to_value` returns exactly the
declared type of the table above. A reference cell's elements come from a
split on `[;,\s]+` with the empty pieces dropped, so each is one reference. `toml_scalar` writes a list of strings as
an array of basic strings, an `int` bare (a `bool` never reaches it) and any
string as a basic or multi-line basic string. `tomllib` reads each back as
the same Python type. An empty cell is an absent key, and the oracle skips
it too. The need tier's cells are all strings, and no need key is a
reference or integer key. So the declared and re-read types agree on every
cell, and the text comparison then runs exactly as today. Measured: the
round trip WI-1082 put on a tree holding every tier (`CLEAN_TREE`) converts
clean under the prototype, as it is and with an integer cell and an integer
column's non-integer text added (section 3). Every legacy registry in the
kit's history, 1,292 rows, converts clean under both modules (M5).

**One limit, outside the bound** (decision D5). The typing is by key, so a
source column spelled as a TOML key (`sn_refs` rather than `SN-Refs`) keys as
itself, is written as a string and would be reported re-typed. No template
or kit version writes such a column, and the result is a refusal, never a
pass.

**The code.** `compare`'s inner loop calls `_cell_finding(key, before,
value)`, which returns the finding's text or `None`. It first re-derives the
cell's text through `value_to_cell`, as today. It then judges the type with
`_declared_type(key, before)` and `_toml_type(value)`, and compares the
content with `_cells_differ(key, before, value)`. With revision 2 that
function takes the value and compares a reference cell element by element.
`compare` keeps its cognitive 10, and the helpers stay under the threshold. LLR-382's detail says the
comparison "re-derives each converted cell through" the one value-to-cell
home, and that stays true; LLR-382 and TC-438 are not touched.

**IF-103's contract body is unchanged** (decision D7). It already says that
each cell that does not survive is printed as a `LOSSY` line and the run
exits 1. A re-typed cell and a cell past the header are such cells.

## 3. The tests, red first

All in `tests/test_migrate_carrier.py`, all in process: they call `main`
and `convert` directly, with no subprocess and no scaffold. So none belongs
in `SLOW_MODULES`, and the module stays in the smoke tier. The new tests rely
on the module's `Implements: TC-159` tag, as WI-1082's did, so TC-159's
`evidence` stays the module.

| Test | Done-when | Red today |
|---|---|---|
| `test_a_spine_row_carrying_a_cell_past_its_header_is_refused_as_the_off_spine_branch_refuses_it` (new) | 2, 3 | yes, the spine half: `assert 0 == 1` |
| `test_each_corruption_class_sr_147_names_is_refused_exit_1_writing_nothing[dropped]` (new) | 3 | no, a guard (M3) |
| `...[truncated]` (new) | 3 | no, a guard (M3) |
| `...[retyped-integer]` (new) | 1, 3 | yes: `assert 0 == 1` |
| `...[retyped-reference]` (new) | 1, 3 | yes: `assert 0 == 1` |
| `...[merged-reference]` (new, revision 2) | 1, 3 | yes: `assert 0 == 1` |
| `...[retyped-text]` (new) | 1, 3 | yes: `assert 0 == 1` |
| `...[reordered]` (new) | 3 | no, a guard (M3) |
| `test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts` (WI-1082's; its tree extended) | 1 | no, a guard |

**The past-header test** (Done-when 2, landed first, its own commit). Two
trees in one function, to hold the smoke count down: a
`system-requirements.csv` holding `SR-001,Adder,Accepted,a stray
cell,another` under `SR-ID,Title,Status`, and an `open-items.csv` holding
`OI-1,t,pending,a stray cell,another` under `OI-ID,Title,Status`. Each row
carries two stray cells (revision 2, D9). For each, the writing `main` exits
1. The error stream is exactly the two lines `LOSSY - <registry>: '<id>': 2
cell(s) past the 3-column header` and `REFUSED - 1 cell(s) did not survive
the round-trip`, both literal: one finding for two cells, so the refusal
counts findings. No `.toml` is left anywhere in the tree, and the source's
bytes are unchanged. The off-spine half passes today. It is a guard, and its
literal line beside the spine's pins the one wording.

**The class test** (Done-when 1 and 3), parametrized over the plants of one
spine registry, `SR-ID,Title,Requirement,SN-Refs,Phase,Priority,Status` /
`SR-001,Addition,The system shall add two numbers.,SN-001;SN-002,3,1,Accepted`.
Each plant wraps `rows_to_toml`, as the existing command test does:

| id | SR-147's class | Plant into the emitted text | LOSSY line after `docs/requirements/system-requirements.csv SR-001.` |
|---|---|---|---|
| `dropped` | dropped | the `title = "Addition"` line removed | `title: 'Addition' -> ''` |
| `truncated` | truncated | `add two numbers.` to `add two` | `requirement: 'The system shall add two numbers.' -> 'The system shall add two'` |
| `retyped-integer` | re-typed | `phase = 3` to `phase = "3"` | `phase: re-typed, expected an integer and re-read a string '3'` |
| `retyped-reference` | re-typed | `sn_refs = ["SN-001", "SN-002"]` to `sn_refs = "SN-001;SN-002"` | `sn_refs: re-typed, expected an array of references and re-read a string 'SN-001;SN-002'` |
| `merged-reference` (revision 2) | re-typed (mangled) | `sn_refs = ["SN-001", "SN-002"]` to `sn_refs = ["SN-001 SN-002"]` | `sn_refs: re-typed, expected an array of references and re-read an array holding a string that is not one reference ['SN-001 SN-002']` |
| `retyped-text` | re-typed | `priority = "1"` to `priority = 1` | `priority: re-typed, expected a string and re-read an integer 1` |
| `reordered` | re-ordered | `sn_refs = ["SN-001", "SN-002"]` to `sn_refs = ["SN-002", "SN-001"]` | `sn_refs: 'SN-001;SN-002' -> 'SN-002;SN-001'` |

Each asserts exit 1 from the writing run. The error stream must be exactly
the LOSSY line and `REFUSED - 1 cell(s) did not survive the round-trip`,
which covers the refusal, the registry, the row, the cell and, for a
re-typed cell, both types. No converted file may exist, and the source's
bytes must be unchanged. Each re-typed plant is one whose text matches,
`value_to_cell` reading the same on both sides, so only the type judgment
can catch it. Red today: the four re-typed cases. The three guards pass
today, and each was shown failing against a breakage (M5); the build records
them again.

The re-typed class has three cases, one per declared type (decision D3):
the integer and reference kinds the spec names, and the text kind, a string
re-read as an integer. The text kind is the `Version` trap, and LLR-165's
clause covers every column, so rule 2 wants it driven. Revision 2 adds a
fourth, the reference array with an element merging two references (N2,
folded in).

**The clean run** (Done-when 1, "still compares clean"). WI-1082's
every-tier test keeps its shape. Its `CLEAN_TREE` gains two cells (decision
D4): the system-requirements row a `Phase` of `3`, written `phase = 3`, and
the low-level-requirements row a `Phase` of `later`, written `phase =
"later"`. Its literal expected text gains those two lines. The tree already
holds reference arrays and a string that reads as a number (`version =
"4.8"`). So the guard now holds every declared type, and it fails against
both integer breakages in M5. It passes today too, because a guard of
"compares clean" should.

**Unchanged:** the compare-level `test_the_loss_detector_actually_bites`
(four cases), `test_a_missing_row_is_reported`, WI-1082's command and lossy
tests, and `test_a_cell_past_the_header_is_a_finding_not_a_silent_truncation`.

**Smoke tier membership.** At this base the tier collects 4056 of
`max-tests = 4060`.
fig: cmd="python -m pytest -q -m smoke --collect-only" rev="274dd611e"
The branch adds eight items (revision 2): the past-header test in the first
commit (4057), then the seven class cases in the second (4064), past the
ceiling. So the second commit re-stamps `[smoke-budget] max-tests` with the
reason and about 4% headroom over the count it measures then (about 4225
over 4064),
in the stamp history's form with its `fig:` line, never current+1. The
coordinator reconciles the siblings' stamps at the merges.

## 4. The rows (Done-when 3)

Two `Accepted` rows, each amended in text only, written against the text
WI-1082 left (both already owed to the next sitting). No other cell of
either changes. TC-159's `evidence` is regenerated by `trunk_step.py --regen`
and stays the module. No status moves. Searched: every row of the SR, LLR,
TC and interface registries for "round trip", "round-trip", "LOSSY", "past
the header", "past its header", "re-typed" and "carrier converter". No other
row states the comparison's judgement or the record split. Three rows touch
the converter and stay true unchanged: LLR-382 (the comparison re-derives
each cell's text through the one value-to-cell home, section 2), LLR-250
(the bridging cell is one of the converter's reference columns) and IF-103's
row (`LOSSY -` lines and exit 1 on a cell that does not round-trip). SR-147,
IF-103's row and IF-103's contract body are not touched.

### LLR-165 (`Accepted`, SR-147; `detail` amended, `rationale` gains two sentences)

Three places in the detail change. Every other sentence is kept word for
word. The first commit lands the past-header half ((b)'s third sentence,
(c)'s past-header clause and the reworded count, the rationale's second
sentence); the second lands the rest.

(a) The typing sentence. Today:

> A cell is typed by its COLUMN, not by guessing: a reference column becomes
> an array, an integer column an integer, an empty cell an absent key, and
> everything else stays a string - this is a carrier change, not a schema
> change.

becomes (decision D6):

> A cell is typed by its COLUMN, not by guessing: a reference column becomes
> an array, an integer column an integer, or its text where the cell does
> not read as one, an empty cell an absent key, and everything else stays a
> string - this is a carrier change, not a schema change.

(b) After the comparison sentence ("... so ONE comparison serves both
instead of a second copy that drifts."), three sentences are inserted. The
first two are the typed comparison, with revision 2's element-by-element
reference judgment (N2); the third is the past-header loss:

> It judges each cell's type before its content, so a cell re-read in a type
> other than the one its column gives it is a loss even where its text
> matches: an integer re-read as a string, a string re-read as an integer,
> and a reference cell re-read as one string or as an array holding an
> element that merges two references are each refused, since a reference
> column gives an array whose every element is one reference. A reference
> array is then compared element by element with the source's references, in
> their order. A row of a comma-separated registry, on the spine or off it,
> that carries more cells than its header is a loss too, since no column
> receives the cells past it.

(c) The command sentence's tail. Today:

> ... each cell that does not survive the round trip is printed on the error
> stream as a LOSSY line naming the registry, the row and the cell, and the
> run then prints that it refused, counting the lost cells, and exits 1,
> having written nothing; a clean run says the round trip is clean and exits
> 0.

becomes (revision 2 rewords the count, D9: the refusal line counts its
findings, printed as `REFUSED - <n> cell(s) did not survive the
round-trip`, and that printed line does not change):

> ... each cell that does not survive the round trip is printed on the error
> stream as a LOSSY line naming the registry, the row and the cell, a
> re-typed cell's line naming the type its column gives and the type it was
> re-read as, and each row carrying cells past its header as a LOSSY line
> naming the registry, the row and how many cells lie past the header; the
> run then prints that it refused, giving the number of LOSSY lines it
> printed as the number of cell(s) that did not survive the round-trip, and
> exits 1, having written nothing; a clean run says the round trip is clean
> and exits 0.

The whole amended detail, for the sitting:

> The converter walks the four spine tiers and the off-spine registries
> beside them and returns its findings and the files it wrote; it writes
> only when its caller asks it to, so its check mode converts and compares
> in memory and writes nothing. A writing run, too, converts and compares in
> memory every registry it converts, the spine tiers and the off-spine
> registries alike, before it writes any: when any cell of any of them does
> not survive the round trip it writes none of them, and when every cell
> survives it writes each converted registry beside its source. Each row is
> written as a table under its tier, keyed by its id with the id PREFIX
> RETAINED and the key BARE, since TOML allows a hyphen in a bare key,
> because about 6,400 hand-authored citations use the prefixed token and a
> numeric key buys no type change: TOML keys are always strings, and a
> zero-padded number and the plain number are two legal DIFFERENT keys,
> which is a near-miss the prefixed form does not have. A cell is typed by
> its COLUMN, not by guessing: a reference column becomes an array, an
> integer column an integer, or its text where the cell does not read as
> one, an empty cell an absent key, and everything else stays a string -
> this is a carrier change, not a schema change. A long or newline-bearing
> value is written as a multi-line basic string; the standard TOML reader is
> read-only by design, so the kit writes its own TOML, as its work-item
> converter and its scaffold's policy writer already do. The need tier's
> conversion keeps the edge-case table's own lifecycle, scenario and
> expected cells as THEMSELVES and writes each need's status from its
> heading, a draft heading giving Drafted and any other Accepted, retiring
> section-as-state. The comparison re-reads what was emitted and compares it
> with a projection of each row's cells built from the raw source under
> either carrier, so ONE comparison serves both instead of a second copy
> that drifts. It judges each cell's type before its content, so a cell
> re-read in a type other than the one its column gives it is a loss even
> where its text matches: an integer re-read as a string, a string re-read
> as an integer, and a reference cell re-read as one string or as an array
> holding an element that merges two references are each refused, since a
> reference column gives an array whose every element is one reference. A
> reference array is then compared element by element with the source's
> references, in their order. A row of a comma-separated registry, on the
> spine or off it, that carries more cells than its header is a loss too,
> since no column receives the cells past it. A status word the converter
> does not recognise is copied, never mapped. Run as a command, it prints
> one line per registry it converts, naming the source, the converted file,
> the row count and the size; each cell that does not survive the round trip
> is printed on the error stream as a LOSSY line naming the registry, the
> row and the cell, a re-typed cell's line naming the type its column gives
> and the type it was re-read as, and each row carrying cells past its
> header as a LOSSY line naming the registry, the row and how many cells lie
> past the header; the run then prints that it refused, giving the number of
> LOSSY lines it printed as the number of cell(s) that did not survive the
> round-trip, and exits 1, having written nothing; a clean run says the
> round trip is clean and exits 0.

The rationale gains, at its end (decision D8):

> Each cell is judged in its column's type before its content because the
> cell text hides a type: an integer and the string of its digits, or a
> reference array and its joined string, read back as the same text, and an
> element merging two references splits back into the same two. A cell past
> its header is a loss on the spine as off it, because the emitter and the
> comparison both walk the header and neither sees the cell.

Clause accounting:

- Kept verbatim: the walk, the findings and files returned, the
  write-when-asked rule and the check mode; the writing run's in-memory
  comparison and its none-or-all write; the bare prefixed key and its
  reason; the multi-line strings and the kit's own writer; the need tier's
  cells and status; the one comparison from the raw source; the copied
  status word; the per-registry line; the LOSSY line naming registry, row
  and cell; exit 1 having written nothing; the clean line and exit 0. The
  rationale's token-list sentence stays true: the source's token list is
  what each reference array is compared with, element by element.
- Kept, widened by one clause: the typing sentence (a), "or its text where
  the cell does not read as one", which states what the emitter already
  does (`phase = "later"`).
- **Reworded (D9, revision 2):** "the run then prints that it refused,
  counting the lost cells" becomes "the run then prints that it refused,
  giving the number of LOSSY lines it printed as the number of cell(s) that
  did not survive the round-trip". The code counts findings: two cells past
  one header are one finding and `REFUSED - 1 cell(s)`, and so is a decode
  error that loses a whole registry. The old clause claimed a count the code
  does not make.
- New: the type judgment and the element-by-element reference comparison,
  the past-header loss on both branches (b), and the two LOSSY-line
  contents (c). ", and the run then prints" becomes "; the run then
  prints", for the inserted list. No clause goes.

Row rules:

1. No code name. "LOSSY line" names a printed word, and "cell(s) did not
   survive the round-trip" is printed text. "TOML", "CSV" and "markdown"
   are formats, and "comma-separated registry" is a carrier, not a symbol.
   Nothing inherited needed a scrub.
2. Each new clause is driven by a test TC-159 names. The type judgment is
   driven by the four re-typed cases, each with matching text (the merged
   element included). The element-by-element comparison in order is driven
   by the re-ordered case and the compare-level lost reference. "Its text
   where the cell does not read as one" is driven by the clean run's
   `phase = "later"`. The past-header loss on the spine and off it is
   driven by the past-header test's two halves. The reworded count is
   driven by the same test: two cells past the header, one LOSSY line,
   `REFUSED - 1 cell(s)`. The two LOSSY-line contents are driven by the
   exact error streams. Every inherited clause keeps the tests it had.
3. Against SR-147: refusing a re-typed cell, and a cell past the header (a
   dropped cell), with exit 1 and a finding naming the registry and the row,
   is that criterion's refusal. A re-typed cell's line names its field as
   the criterion asks. The past-header line names the cell's place, since
   the stray cell has no field. The row adds no obligation outside the
   migration's proof.

### TC-159 (`Accepted`, verifies SR-147 and LLR-165; `method` and `expected` amended)

`method` today (WI-1082's):

> Convert, writing, a tree holding the need, spine and off-spine registries,
> and assert the run reports no finding and writes each converted registry,
> which the standard TOML reader re-parses, so the round trip is
> cell-for-cell identical to the source for every row of every tier; run the
> check mode over the live repository, whose registries are already
> converted, and assert it reports no finding. Then DRIVE the loss detector
> against corruption classes (a dropped row, a dropped field, a changed
> prose value, a changed integer value, a reference lost from a ref list)
> and assert each is REFUSED with a finding naming the dropped row or the
> changed field, so the clean result is evidence rather than a check that
> cannot fail. Run the conversion writing over a tree holding a spine
> registry that loses a cell beside an off-spine registry that converts
> clean, and over a tree holding the reverse.

Amended `method` (the first commit inserts only the past-header run):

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
> finding naming the dropped row or the changed field, so the clean result
> is evidence rather than a check that cannot fail. Run the conversion as a
> command, writing, over a spine registry whose emitted text carries in turn
> each class of corruption SR-147 names: a dropped cell, a truncated value,
> a re-typed value (an integer re-read as a string, a reference array
> re-read as one string, a reference array holding an element that merges
> two references, a string re-read as an integer) and a re-ordered reference
> array. Run the conversion writing over a spine registry, then an off-spine
> registry, holding a row with two cells past its header. Run the conversion
> writing over a tree holding a spine registry that loses a cell beside an
> off-spine registry that converts clean, and over a tree holding the
> reverse.

`expected` today (WI-1082's):

> The tree's conversion reports no finding and writes every converted
> registry beside its source, each holding the text its conversion emits and
> each re-parsing; the check mode over the live repository reports no
> finding. Each corruption class is refused with a finding naming the
> dropped row or the changed field. Each writing run over a registry that
> loses a cell beside one that converts clean reports the loss, exits 1 and
> writes neither converted registry.

Amended `expected` (the first commit inserts only the past-header sentence):

> The tree's conversion reports no finding and writes every converted
> registry beside its source, each holding the text its conversion emits and
> each re-parsing; the check mode over the live repository reports no
> finding. Each corruption class is refused with a finding naming the
> dropped row or the changed field. Each class SR-147 names is refused: the
> run prints one LOSSY line naming the registry, the row and the cell, a
> re-typed cell's line naming the type its column gives and the type it was
> re-read as, then prints that it refused, counting that one line, exits 1
> and writes nothing, its source unchanged. Each row carrying two cells past
> its header is refused: its one LOSSY line names the registry, the row and
> the two cells past the header, worded the same on the spine as off it; the
> run prints that it refused, counting that one line, exits 1 and writes
> nothing, its source unchanged. Each writing run over a registry that loses
> a cell beside one that converts clean reports the loss, exits 1 and writes
> neither converted registry.

Clause accounting, each driven clause with the test that drives it (all in
`tests/test_migrate_carrier.py`, which the module's `Implements: TC-159`
names; the test names stay out of the row, rule 1):

- The every-tier writing round trip, kept, with its cells named (new):
  `test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts`,
  its tree holding `sn_refs`, `sr_refs`, `verifies` and `wi_refs` arrays,
  `phase = 3`, `phase = "later"` and `version = "4.8"`.
- The live check mode, kept: `test_the_meta_repos_own_registries_convert_losslessly`
  and `test_the_meta_repos_own_off_spine_registries_are_already_converted`.
- The five compare-level classes, kept: `test_a_missing_row_is_reported`
  (a dropped row) and `test_the_loss_detector_actually_bites[dropped-cell]`,
  `[mangled-prose]`, `[changed-int]` and `[lost-ref]`.
- **SR-147's four classes, restored** (WI-1082 cut the truncated and re-typed
  classes, and named no re-ordered one, because no test drove them), each at
  the command with exit 1, the exact LOSSY line, the refusal counting it and
  nothing written:
  - a dropped cell: `test_each_corruption_class_sr_147_names_is_refused_exit_1_writing_nothing[dropped]`;
  - a truncated value: `...[truncated]`;
  - a re-typed value: `...[retyped-integer]`, `...[retyped-reference]`,
    `...[merged-reference]` (revision 2), `...[retyped-text]`;
  - a re-ordered reference array: `...[reordered]`.
- The past-header case, new:
  `test_a_spine_row_carrying_a_cell_past_its_header_is_refused_as_the_off_spine_branch_refuses_it`,
  both halves, two stray cells each, with literal lines for each branch.
- The two lossy writing runs, kept:
  `test_a_writing_run_that_finds_a_loss_writes_no_registry_it_converts`.
- "So the clean result is evidence rather than a check that cannot fail":
  kept.

"Satisfies SR-147 AcceptanceCriteria", cut by WI-1082, is not restored
(decision D10). The observables are stated in the row. SR-147's first clause
asks for "a migration check over the live registries exits 0", and the live
run is driven only in process, with no finding, not as the command's exit
0.

Row rules. (1) No code name; nothing inherited to scrub. (2) Every
observable is an assertion of a test named above. (3) Nothing it states goes
beyond LLR-165 amended: the type judgment, the element-by-element reference
comparison, the past-header loss on both branches, the LOSSY lines, the
refusal counting them and the write rule. Nothing goes beyond SR-147 either:
its four classes refused, with exit 1 and a finding naming registry, row and
field.

## 5. The RESYNC entry (Done-when 3)

Appended after WI-1082's entry, before "## 5. Promotion". The first commit
writes the past-header half (its title, the spine paragraph, the what-to-do
paragraphs less the re-typed sentence), since `check_resync.py` refuses a
shipped change from the base with no entry. The second commit completes it to
this. Revision 2 says plainly that a spine row with a trailing comma is now
refused and quotes the line naming the row (D2), counts the refusal line's
`LOSSY` lines (D9) and names the merged element (N2):

> ### The carrier conversion refuses a spine row carrying a cell past its header, and a cell the conversion re-typed [since 274dd611e]
>
> *(Anchored at the preceding commit: the change lands in the commits after it.)*
>
> **What changed.** The default converting mode of `scripts/migrate_carrier.py`,
> `--check` and writing alike, refuses two losses it passed.
>
> A row of a spine registry (`system-requirements.csv`,
> `low-level-requirements.csv`, `test-cases.csv`) carrying more cells than its
> header converted with no finding, and the cells past the header were gone
> from the converted file, which a writing run wrote. Such a row is now a
> finding worded as the off-spine registries' always was, `LOSSY - <registry>:
> '<first cell>': N cell(s) past the M-column header`, and the run exits 1
> writing nothing. **A spine row with a trailing comma is now refused.** A row
> ending in an empty cell past its header, such as `SR-001,Adder,Accepted,`
> under a three-column header, prints `LOSSY -
> docs/requirements/system-requirements.csv: 'SR-001': 1 cell(s) past the
> 3-column header`, naming the row, as such a row in `open-items.csv` or
> `agents.csv` always was. A line of nothing but commas is still skipped. The
> `REFUSED - N cell(s) did not survive the round-trip` line counts the `LOSSY`
> lines, so a row with two cells past its header counts once.
>
> The round-trip comparison judged each cell by its text alone, so a cell
> re-emitted in another type compared clean: an integer as a string (`phase =
> "3"`), a reference array as one string (`sn_refs = "SN-001;SN-002"`) or with
> two references merged into one element (`sn_refs = ["SN-001 SN-002"]`), a
> string as a number (`version = 4.8`). Each cell is now judged in its column's
> type first, a reference cell element by element: `LOSSY - <registry>
> <id>.<key>: re-typed, expected <type> and re-read <type> <value>`. The script
> emits every cell in its column's type, so this line appears only when
> something altered the conversion. Every finding a run printed before it
> still prints, in the same words, and a clean run's output and files are
> unchanged.
>
> **What to do.** If a converting run now reports a row past its header, open
> that registry's `.csv` at the row it names. A cell past the header is a comma
> inside an unquoted cell (quote the cell), a column nobody declared (add it to
> the header, or move its content into a declared cell), or a trailing comma
> (delete it). Run `python <kit>/scripts/migrate_carrier.py --root . --check`
> until it reports `round-trip clean.`, then run it without `--check`.
>
> If your spine registries were converted before this change, a row past its
> header lost its stray cells from the converted `.toml` with no finding. To
> find any: in a scratch copy of the repository, bring back each spine
> registry's `.csv` (`git show <commit before the conversion>:<source path> >
> <source path>`) and run `python <kit>/scripts/migrate_carrier.py --root
> <scratch copy> --check`. Each `past the M-column header` line names a row;
> where that row's cells past the header hold text, your `.toml` lacks it, so
> carry it into that row by hand. A trailing comma lost nothing. Nothing to do
> if no such line appears. A re-typed line owes nothing: the script emits every
> cell in its column's type, so a conversion it made holds none.
>
> **Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.
>
> **Project-owned files — edit:** none.

## 6. Commits, checks and close-out (Phase 2)

1. `WI-1085: the spine branch refuses a row carrying a cell past its
   header`. The past-header test first, run and recorded red. Then section
   1's code, `convert`'s complexity row re-stamped down, LLR-165's
   past-header clauses ((b)'s third sentence, (c)'s past-header clause and
   reworded count (D9), the rationale's second sentence), TC-159's past-header clauses (the
   method's past-header run, the expected's past-header sentence), the RESYNC
   entry's first half, and `trunk_step.py --root . --regen` staged.
2. `WI-1085: the carrier comparison refuses a re-typed cell, each of
   SR-147's classes tested`. The class test and the clean tree's two cells
   first, run and recorded red (the four re-typed cases). Then section 2's
   code, the breakage runs recorded, LLR-165 completed ((a), (b)'s first two
   sentences, (c)'s re-typed clause, the rationale's first sentence), TC-159
   completed, the RESYNC entry completed, the smoke re-stamp, and regen
   staged.
3. `WI-1085: close out`. The spec's `## Deliverable`, the Done-when ticks,
   the move by `spec_move.py`, `specref = ""`, `check_docs.py` and a hand fix
   of any link relinked one directory too deep, and the log fragment
   `docs/log.d/WI-1085-carrier-retype-and-stray.md`.

Tests run before the close, each with its real summary line, `-n 6` at most
and `--basetemp` under `D:/rt1085`:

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
  `tests/test_smoke_budget.py` for the re-stamp;
- the ratchets and layers: `tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
  `tests/test_dogfood_sync.py`;
- then `trace.py --root . --strict`, `check_trajectory.py --root .
  --strict`, `check_complexity.py --root . --mode enforce`,
  `scripts/check_resync.py --root .`, and `run_menu.py smoke` once at the
  end.

No decisions record is needed: LLR-165 and TC-159 state every choice.

**Acts owed to automated adjudication**, each an amended `Accepted` row
already owed from WI-1082:

- LLR-165 `detail` and `rationale`;
- TC-159 `method` and `expected`, a MEANING change: SR-147's four classes
  restored at the command, with the re-typed class's three kinds, the
  past-header case added on both branches, and the every-tier tree's cells
  named.

## 7. Found, not fixed (for the coordinator to file or dismiss)

- **N1. A padded integer cell is refused.** ` 3 ` in a `Phase` column
  converts to `phase = 3`, and the comparison, holding the unstripped
  source, reports `' 3 ' -> '3'` (M4); so does ` later `. The emitter strips
  an integer column's cell as separator syntax, and the oracle does not. It
  is a false refusal, never a pass. Outside this row, which changes no
  finding today's comparison raises.
- **N2. A ref array whose references are merged into one element compares
  clean** (`["SN-001 SN-002"]`, M4). The ref comparison splits the re-joined
  text, so the merged element splits back into two tokens. None of SR-147's
  four classes names it, so it is outside the coverage bound. Recorded only.
  *(Ruled: folded in. The typed comparison judges a reference cell element
  by element, and the merged element is a class case; see the rulings.)*
- **N3. A row with an empty id cell is dropped with no finding**, on the
  spine and off it (M4). A row the kit cannot key is not one SR-147's cell
  classes name. Recorded only.
- **N4. The refusal line counts findings, not cells.** Two cells past one
  header print one finding and `REFUSED - 1 cell(s)` (M4), as the off-spine
  branch always has; so does a decode error that loses a whole registry.
  LLR-165's "counting the lost cells" is kept (D9). *(Ruled: answered by
  D9's change; the clause now says what the line counts.)*
- Two rows written in the reverse order compare clean (M4). Rows are keyed
  by id and SR-147's classes are of cells, so this is not a finding.

## 8. Decisions for the coordinator

- **D1. Two commits for the build, the past-header finding first**, then
  the typed comparison with the class tests. The rows and the RESYNC entry
  are amended in the commit whose code they describe, as WI-1082's were.
- **D2. The spine's past-header rule is the off-spine branch's, word for
  word**, through one shared wording. Any record carrying a cell past its
  header is reported, an empty trailing cell included. A record whose every
  cell is blank is skipped. The alternative, reporting only non-empty stray
  cells, would leave the two branches worded alike but judging differently.
  The 1,292-row census holds no trailing cell, so no registry the kit wrote
  is refused.
- **D3. The re-typed class has three cases**: the integer and reference
  kinds the spec names, plus a string re-read as an integer. LLR-165's
  clause covers every column, so rule 2 wants the text kind driven. The
  alternative is to drop `[retyped-text]` and word LLR-165's clause for the
  integer and reference kinds only (one smoke item fewer). The code would
  still refuse the text kind, undriven.
- **D4. WI-1082's clean-run tree gains two cells**, `phase = 3` and `phase =
  "later"`, so the every-tier guard holds each declared type and fails
  against both integer breakages. The alternative leaves it as it is and
  rests "compares clean" on the construction argument and the history
  census.
- **D5. The typing is keyed by TOML key** (`INT_KEYS` beside `REF_KEYS`),
  from the same column sets the emitter types by. A column spelled as a TOML
  key is reported re-typed, a refusal outside the bound.
- **D6. LLR-165's typing sentence gains "or its text where the cell does not
  read as one"**, which states what the emitter does. Without it, the typed
  clause would imply an integer column's `later` must re-read as an integer.
  The alternative leaves the sentence alone and words the typed clause
  around the case.
- **D7. IF-103's contract body is unchanged.** It already says each cell
  that does not survive is a LOSSY line and exit 1.
- **D8. LLR-165's rationale gains the two sentences** in section 4. They can
  be dropped for a detail-only amendment.
- **D9. "Counting the lost cells" is kept verbatim** (N4). It is true of
  every finding the tests drive, each one cell. The alternative restates it
  as "counting its LOSSY lines", which is exact but changes a clause the code
  has not changed. *(Ruled: changed. LLR-165 says the refusal gives the
  number of LOSSY lines it printed as the number of cell(s) that did not
  survive the round-trip; the printed line is unchanged.)*
- **D10. TC-159 does not restore "Satisfies SR-147 AcceptanceCriteria"**:
  its observables are stated, and the criterion's live-registries exit 0 is
  not driven as a command.
- **D11. Seven smoke items, none slow.** The second commit re-stamps
  `max-tests` to about 4% over the count it measures (about 4225 over 4063).
  *(Revision 2: eight items, the merged element added; about 4225 over
  4064.)*
- **D12. `convert`'s cognitive row is re-stamped down, 21 to 16**, in the
  first commit, which the census requires of an improvement.
- **D13. N1 to N4 are recorded here, not fixed**, for the coordinator to
  file or dismiss. *(Ruled: N1 and N3 go to the Deliverable's "Found, not
  fixed"; N2 is folded in; N4 is answered by D9.)*
