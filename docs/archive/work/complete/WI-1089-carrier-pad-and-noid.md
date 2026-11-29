+++
id = "WI-1089"
title = "The carrier converter reports a row with an empty id, and compares an integer cell as the emitter trims it"
workstream = "scripts"
specref = ""
sr_refs = ["SR-147"]
needs = ["WI-1085"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1089`, cut from `refactor_again`
at `5c89676de`, with the commit hooks on, under the plan
[`docs/plans/WI-1089/plan.md`](../../../plans/WI-1089/plan.md) (revision 2).
The coordinator approved revision 1 on 2026-11-28 before any build: D1 to
D13 confirmed as proposed (D11's two rationale sentences kept); N-a folded in
on a condition, which it does not meet (below); N-b, N-c and N-d recorded,
not fixed. Revision 2 records the rulings. No status moved, no snapshot was
taken, and no id was minted. There is no decisions record: LLR-165 and
TC-159 state every choice.

- `137ea2e7f`: the plan (revision 1), both defects reproduced.
- `319e76d68`: the plan (revision 2), the coordinator's rulings.
- `05f8986aa`: Done-when 1, the empty-id finding, with its row clauses and
  the RESYNC entry's first half.
- `15a6d1ac5`: Done-when 2, the trim, the rows and the RESYNC entry
  completed.
- The commit after it: this close-out.

**1. The empty-id finding (Done-when 1).** Each branch kept only the rows
carrying an id: the spine's reader `_read_spine_csv` and the off-spine record
split `read_csv_records` each dropped a row whose id cell was empty, and the
emitter, the comparison and the raw id leg all key on the id, so a writing
run wrote the registry without the row and said `round-trip clean.` Both now
report such a row, a whitespace-only id cell counting as empty, when another
of its cells holds text, a cell past the header included (D4, D5). One
helper, `_empty_id`, holds the wording, prefixed by the registry as the
off-spine branch's other findings are:

```
migrate_carrier: LOSSY - docs/requirements/system-requirements.csv: line 3: a row with an empty SR-ID cell
migrate_carrier: LOSSY - docs/requirements/open-items.csv: line 3: a row with an empty OI-ID cell
```

The line is the file's line the row starts on (D3). Off the spine, the record
split already knows each record's first line. On the spine, the reader counts
the preamble lines `csv_body` cuts and subtracts the line breaks inside the
record's quoted cells from the line the record ends on. A line of nothing but
separators, with or without spaces among them, is still no row and no
finding. The finding makes the run exit 1, and WI-1082's gate writes nothing.
A row with an empty id cell and cells past its header prints both lines, the
past-header one in WI-1085's words. The spine's read is otherwise unchanged
(the same decode and the same `csv_reader`, so the raw-reader census is
untouched).

**2. The trim (Done-when 2).** The emitter writes an integer column's cell
(`Phase`, `MaxAge`, `SampleSize`, `MinWorkItems`) as `raw.strip()`, an
integer where `int()` reads it and that text where it does not, but the
comparison held the untrimmed source and refused `' 3 ' -> '3'` and `' later
' -> 'later'`. `_cell_finding`, the per-cell judgment `compare` makes for
both branches, now trims an integer key's source cell the same way before the
type judgment, the content comparison and the quote, written out rather than
called through the emitter (D6). A padded cell that survives is no finding.
One whose value is changed, dropped, re-typed or truncated is still refused,
its line quoting the source cell trimmed (`'3' -> '4'`, D7). One re-read
with whitespace around it, which the base passed, is now refused (`'later' ->
' later '`, D8). A text cell's whitespace is still content. `03`, `+3` and
`1_000` are refused as before (D9, N-c).

It adds no pass for any corruption SR-147 names. The only emitted text the
trim turns into a pass is the integer cell without its surrounding
whitespace, which is the emitter's own output. WI-1085's eight breakages each
still fail their class test or clean-run test on the build (table below).
Every legacy registry in the kit's history converts in check mode with 0
findings under the base module and the build: `bb69a622b^` (607 rows),
`955cddec2^` (143), `2eb1c0c81^` (119), the old-kit pin `fd5916b97` (415)
and the spine templates of two of them (4 + 4), 1,292 rows.

<!-- fig: cmd="python D:/rt1089/history.py D:/ai-template-wt-wi1089 project-trajectory/scripts/migrate_carrier.py (base module from git show 5c89676de)" rev="15a6d1ac5" -->

**3. The tests, the rows and the RESYNC entry (Done-when 3).** All in
`tests/test_migrate_carrier.py`, in process, under the module's
`Implements: TC-159`. None is in `SLOW_MODULES`.

- `test_a_row_with_an_empty_id_cell_is_refused_on_both_branches_and_a_line_of_separators_is_skipped`:
  a spine registry opening with a preamble line and an off-spine registry,
  each holding a keyed row, `,,` and an id-less row, each row spanning two
  lines. Each run exits 1, its error stream is exactly `LOSSY - <registry>:
  line 6: a row with an empty SR-ID cell` (off the spine, `line 5: ... OI-ID
  cell`) and `REFUSED - 1 cell(s) did not survive the round-trip`, its
  standard stream counts `(1 rows, `, no `.toml` is left, and the source is
  unchanged.
- `test_a_padded_integer_cell_converts_without_its_padding_and_no_finding`:
  ` 3 ` and ` later ` in a `Phase` column convert clean, written `phase = 3`
  and `phase = "later"`.
- `test_a_padded_integer_cell_whose_value_does_not_survive_is_still_refused`,
  five plants into the same registry's emitted text: `[changed]`,
  `[dropped]`, `[retyped]`, `[truncated]` and `[repadded]`. Each asserts
  exit 1, the exact LOSSY line naming the registry, the row and the cell,
  the refusal counting it, nothing written, and the source unchanged.

The rows, each `Accepted` and amended in text only, equal to the plan's
section 4 word for word (checked by `D:/rt1089/rows.py`):

- **LLR-165** (`detail`, `rationale`). The typing sentence gains "in either
  case without the whitespace around the cell" (D10). After the element
  comparison comes the trim: "An integer column's cell is compared with its
  source cell trimmed of the whitespace around it, as it is written, so a
  padded cell whose value survives is no loss while one whose value does not
  survive still is." After the past-header loss comes the id-less row: "So
  is a row of such a registry whose id cell is empty while another of its
  cells holds text, since no table can be keyed by it; a line of nothing but
  separators is no row." The command sentence's list gains "each row with an
  empty id cell as a LOSSY line naming the registry and the line of the file
  the row starts on". The rationale gains two sentences (D11). No code name,
  and none inherited.
- **TC-159** (`method`, `expected`), a **MEANING change**: two cases added,
  nothing cut. The id-less row on both branches, beside a line of separators,
  each row spanning two lines and the spine registry opening with a preamble
  line, refused with its one LOSSY line naming the registry and the line the
  row starts on; and the padded integer cells, converting clean as they are
  and refused in each of five losses.

The RESYNC entry, "The carrier conversion refuses a row with an empty id
cell, and no longer refuses a padded integer cell [since 5c89676de]", says
both changes plainly, quotes the new line and the old false refusal, says
what an adopter fixes, and says how to find id-less rows an earlier
conversion dropped.

**Red first**, each before its code:

- The empty-id test (Done-when 1): `E AssertionError:
  docs/requirements/system-requirements.csv` / `E assert 0 == 1`, `1 failed
  in 1.16s`. After the code the module ran `50 passed in 9.81s`.
- The padded tests (Done-when 2): the clean test `E AssertionError: assert 1
  == 0`, and each padded-loss case the exact error stream differing (the base
  quotes ` 3 ` untrimmed, and the other padded row's false refusal adds a
  line), `6 failed, 50 passed in 6.81s`. After the code: `56 passed in
  5.36s`.
- **Breakage runs** (`D:/rt1089/breakage.py`: byte-exact replacements into
  a scratch copy of the build module, the named nodes of a copy of the build
  test module run against it). The same nodes against the unbroken module
  gave `14 passed in 0.91s`:

| Breakage | Node that failed | Failing assertion |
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
| the trim applied to every column | `test_cell_whitespace_is_CONTENT_and_survives_the_conversion` | `["... SR-001.requirement: 'leading and trailing prose' -> '  leading and trailing prose  '"] == []` |
| the spine's empty-id finding not kept | the empty-id test, spine half | `assert 0 == 1` |
| the off-spine's empty-id finding not kept | the empty-id test, off-spine half | `assert 0 == 1` |
| a line of separators reported on the spine | the empty-id test, spine half | an extra `line 5` line, `REFUSED - 2` |
| a line of separators reported off the spine | the empty-id test, off-spine half | an extra `line 4` line, `REFUSED - 2` |
| the spine names the line its record ends on | the empty-id test, spine half | `line 7` against `line 6` |
| the spine's preamble lines not counted | the empty-id test, spine half | `line 5` against `line 6` |
| off the spine, the line its record ends on | the empty-id test, off-spine half | `line 6` against `line 5` |

**Done-when 4, and the tests run** (builder rule 5), on `15a6d1ac5`'s tree.
The modules ran together with `-n 6`: every module importing or running the
migrator (`tests/test_migrate_carrier.py`, `tests/test_cell_classes.py`,
`tests/test_csv_header.py`, `tests/test_gen_cases.py`,
`tests/test_intake_held_act.py`, `tests/test_llr_trace_cells.py`,
`tests/test_old_kit_resync.py`, `tests/test_policy_one_home.py`,
`tests/test_rule_sync.py`, `tests/test_spine_carrier.py`,
`tests/test_trace_coherence.py`, `tests/test_trajectory_staged.py`),
`trace.py --tests-for`'s `tests/test_assumption_rules.py`, the pack's readers
(`tests/test_resync_pack.py`, `tests/test_check_resync.py`,
`tests/test_kit_path_invariant.py`, `tests/test_generated_newlines.py`,
`tests/test_held_rung_doctrine.py`), `tests/test_smoke_budget.py`, and the
ratchets and layers (`tests/test_import_layers.py`,
`tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
`tests/test_dogfood_sync.py`): `629 passed, 1 skipped in 316.79s (0:05:16)`. Also:

- `trace.py --root . --strict` exit 0 (`Traceability: SN=31 SR=141 LLR=376
  TC=453 orphans=0 integrity=0 ... interfaces=239 interface-findings=0 ...`);
- `check_trajectory.py --root . --strict` exit 0 (`check_trajectory: clean
  (1086 work item(s), 958 done (88%), 37 cancelled, graph acyclic).`);
- `check_complexity.py --root . --mode enforce`: "OK - 165 row(s) over 15,
  unchanged from baseline.";
- `scripts/check_resync.py --root .`: "OK, 1 shipped path(s) changed; entry
  anchored at 5c89676de2e43df367dafc8737e86ae199472260";
- `run_menu.py smoke`, on the close-out tree: exit 0, the smoke tier `4074 passed, 3 skipped, 16 warnings in 197.11s (0:03:17)` (4,077 collected of `max-tests = 4235`); CPU 843.0 s over cpu-seconds 540 and wall 198.2 s, reported only, on a box shared with sibling builds.

**Smoke tier membership.** The tier collected 4,070 at the base against
`max-tests = 4235`; the branch adds seven in-process items, so it collects
4,077, under the ceiling, and `[smoke-budget]` is not re-stamped (D12).

<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="5c89676de" -->
<!-- fig: derived="4,077 = the base's 4,070 + the seven new in-process items" -->

**Deviations from the plan.** None. The module is byte-identical to the
prototype the plan measured, and the tests are the drafts the plan
measured, `ruff format` folding two of their lines.

**Byte deltas on budgeted files:** none (no budgeted file touched).

**Found, not fixed** (the coordinator's ruling: recorded here, not fixed):

- **N-a. An id-less row of the need tier's markdown is dropped with no
  finding** (`|  | an orphan need | matters | M | works |` under a keyed row
  converts clean without it). Ruled folded in on the condition that the need
  reader exposes such a row as the comma-separated readers do. It does not:
  `read_sn` takes a line as a row only when it opens `| SN-### |` and passes
  over every other line before reading a cell, so the id-less line is skipped
  by the same test that skips the table's header line and its separator line,
  and the raw need oracle reads the same shape. Reporting it needs a new rule
  in the reader and the oracle that tells a data line with an empty first
  cell from those lines, a parser change, so it was not built.
- **N-b. The off-spine raw id leg takes a quoted cell's continuation line for
  a record head**: `OI-1,"t\ntitle",pending` is refused with `title heads a
  record in the source and is not a table in the conversion`. A false
  refusal, never a pass.
- **N-c. The integer normalisations `int()` makes beyond trimming are
  refused**: `03`, `+3` and `1_000` convert to `3`, `3` and `1000`, and the
  comparison reports the text change. Fails closed; not pinned by a test.
- **N-d. The past-header line names an id-less row by its empty first cell**
  (`'': 1 cell(s) past the 3-column header`). Such a row also prints its
  empty-id line, which names its line.

**Acts owed to automated adjudication**, each an amended `Accepted` row
re-accepted at the thirteenth sitting:

- **LLR-165** `detail` and `rationale`.
- **TC-159** `method` and `expected`, a **MEANING change**: two cases added
  (the id-less row on both branches beside a line of separators, and the
  padded integer cell converting clean and refused in five losses), nothing
  cut.

No routed traced change was made to an `Accepted` row. TC-159's `evidence`
stays the module.

**Review round 1** (over `5c89676de..c94d83611`): OpenAI Sol
(`gpt-6.1-sol`, low, via `codex exec`) `VERDICT: APPROVE findings=0`;
Gemini Hydrogen (prose) `VERDICT: APPROVE findings=0`.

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

- [x] A row with an empty id cell and any other non-empty cell is a LOSSY
      finding naming the registry and the row's position, on the spine and
      off-spine branches alike, and the run exits 1 writing nothing; a line
      of nothing but separators is still skipped. Red first.
- [x] A padded integer cell that converts without loss is no finding, and
      one whose value does not survive still is. Red first against today's
      false refusal.
- [x] LLR-165 and TC-159 state both, amended in text only under the row
      rules, every clause kept; every act owed is listed for automated
      adjudication. A RESYNC entry names the change.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
