+++
id = "WI-1085"
title = "The carrier converter refuses a re-typed value and a spine cell past its header, each corruption class tested"
workstream = "scripts"
specref = ""
sr_refs = ["SR-147"]
needs = ["WI-1082"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1085`, cut from `refactor_again`
at `274dd611e`, with the commit hooks on, under the plan
[`docs/plans/WI-1085/plan.md`](../../../plans/WI-1085/plan.md) (revision 2).
The coordinator approved revision 1 on 2026-11-28 before any build, with two
changes. D9: LLR-165 says what the refusal line counts. N2: a reference cell
is judged element by element, and the merged element is a class case. D1 to
D8 and D10 to D12 were confirmed as proposed. Revision 2 records the rulings.
No status moved, no snapshot was taken, and no id was minted. There is no
decisions record: LLR-165 and TC-159 state every choice.

- `245f24ed2`: the plan (revision 1), both defects reproduced.
- `0facf245f`: the plan (revision 2), the coordinator's rulings.
- `2e8392f8a`: Done-when 2, the past-header finding, with its row clauses
  and the RESYNC entry's first half.
- `8f4d6ff7a`: Done-when 1 and 3, the typed comparison and the class tests,
  the rows and the RESYNC entry completed, the smoke re-stamp.
- `5c819581b`: this close-out.
- The commit after it: review round 1's record.

**1. The past-header finding (Done-when 2).** The default converting mode
read each spine CSV through `csv.DictReader`, which files a record's cells
past its header under its `None` key. The emitter and the comparison both
walk the header, so a spine row carrying such a cell converted with no
finding and lost the cell, and a writing run wrote the loss. The off-spine
branch reported the same row. The spine read moves into `_read_spine_csv`,
which reports such a record through `_past_header`. That helper holds the one
wording, and the off-spine record split now calls it too. So the spine
prints `docs/requirements/system-requirements.csv: 'SR-001': 2 cell(s) past
the 3-column header` beside the off-spine `docs/requirements/open-items.csv:
'OI-1': 2 cell(s) past the 3-column header`. Both branches follow the one
rule (D2): a trailing empty cell counts (`SR-001,Adder,Accepted,`), and a
record whose every cell is blank is skipped. The finding makes the run exit
1, and WI-1082's gate writes nothing. `convert`'s cognitive score falls from
21 to 16 with the read moved out, re-stamped down in
`docs/complexity-baseline` (D12).

**2. The typed comparison (Done-when 1).** The comparison read both sides
back to cell text, so a cell re-emitted in another type compared clean. Each
cell is now judged in the type its column declares before its content.
`_cell_finding`, `_declared_type` and `_toml_type` do this, with `INT_KEYS`
derived beside `REF_KEYS` from the same column sets the emitter types by:

- a reference column declares an array of references, each element one
  reference (text holding no `;`, `,` or whitespace);
- an integer column declares an integer where the source reads as one, and
  its text where it does not;
- every other column declares a string.

A reference cell's content is then compared element by element with the
source's references, in order, and any other cell's text as before (N2). A
re-typed cell prints `<registry> <id>.<key>: re-typed, expected <type> and
re-read <type> <value>`. For example: `SR-001.phase: re-typed, expected an
integer and re-read a string '3'`; `SR-001.sn_refs: re-typed, expected an
array of references and re-read an array holding a string that is not one
reference ['SN-001 SN-002']`. Every finding the old comparison raised is
still raised in the same words: over every scratch case, the base module's
`LOSSY` lines are a subset of the build's, and the new lines are only
re-typed and past-header ones. A clean conversion raises nothing. The
emitter writes each cell in its column's type. The every-tier tree converts
clean with an integer cell and an integer column's non-integer text added.
Every legacy registry in the kit's history converts in check mode with 0
findings under both the base module and the build: the carrier cutover
parents `bb69a622b^` (607 rows), `955cddec2^` (143), `2eb1c0c81^` (119), the
old-kit pin `fd5916b97` (415) and the spine templates of two of them (4 + 4),
1,292 rows. IF-103's contract body is unchanged (D7).

<!-- fig: cmd="python D:/rt1085/history.py D:/ai-template-wt-wi1085 project-trajectory/scripts/migrate_carrier.py (base module from git show 274dd611e:project-trajectory/scripts/migrate_carrier.py)" rev="8f4d6ff7a" -->

**3. The tests, the rows and the RESYNC entry (Done-when 3).** All in
`tests/test_migrate_carrier.py`, in process, under the module's
`Implements: TC-159`. None is in `SLOW_MODULES`.

- `test_a_spine_row_carrying_a_cell_past_its_header_is_refused_as_the_off_spine_branch_refuses_it`:
  one row with two stray cells on each branch. Each run exits 1, its error
  stream is exactly the literal `LOSSY` line and `REFUSED - 1 cell(s) did not
  survive the round-trip`, no `.toml` is left, and the source is unchanged.
  One finding for two cells drives the refusal line's count.
- `test_each_corruption_class_sr_147_names_is_refused_exit_1_writing_nothing`,
  seven cases planted into one spine registry's emitted text: `[dropped]`,
  `[truncated]`, `[retyped-integer]`, `[retyped-reference]`,
  `[merged-reference]`, `[retyped-text]` and `[reordered]`. Each asserts exit
  1, the exact `LOSSY` line naming the registry, the row and the cell (and,
  for a re-typed cell, both types), the refusal counting it, nothing
  written, and the source unchanged.
- `test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts`
  (WI-1082's): its tree gains `phase = 3` and `phase = "later"` (D4).

The rows, each `Accepted` and amended in text only (full texts and clause
accounting in the plan's section 4):

- **LLR-165** (`detail`, `rationale`). The typing sentence gains "or its
  text where the cell does not read as one" (D6). After the comparison
  sentence come the typed comparison (each cell's type before its content;
  an integer re-read as a string, a string re-read as an integer, and a
  reference cell re-read as one string or as an array holding an element
  that merges two references, each refused; a reference array compared
  element by element in order) and the past-header loss on both branches.
  The command sentence gains the re-typed line's two types and the
  past-header line. **"Counting the lost cells" becomes "giving the number of
  LOSSY lines it printed as the number of cell(s) that did not survive the
  round-trip"** (D9): the code counts findings, and the printed line is
  unchanged. The rationale gains two sentences (D8). No code name, and none
  inherited.
- **TC-159** (`method`, `expected`), a **MEANING change**. SR-147's four
  classes are restored at the command, the re-typed class in four kinds, each
  refused with one `LOSSY` line, the refusal counting it, exit 1 and nothing
  written. The past-header case is added on both branches. The every-tier
  tree's cells are named. "Satisfies SR-147 AcceptanceCriteria" is not
  restored (D10).

The RESYNC entry, "The carrier conversion refuses a spine row carrying a
cell past its header, and a cell the conversion re-typed [since
274dd611e]", says plainly that a spine row with a trailing comma is now
refused. It quotes the line naming the row, says what an adopter fixes, and
says how to find stray cells an earlier conversion lost.

**Red first**, each before its code:

- The past-header test (Done-when 2): `E AssertionError:
  docs/requirements/system-requirements.csv` / `E assert 0 == 1`, `1 failed,
  41 deselected in 0.31s`. After the code the module ran `42 passed in
  2.31s`.
- The class test (Done-when 1): `[retyped-integer]`, `[retyped-reference]`,
  `[merged-reference]` and `[retyped-text]` each `E AssertionError: assert 0
  == 1`, `4 failed, 45 passed in 2.91s`. `[dropped]`, `[truncated]`,
  `[reordered]` and the extended clean tree passed, as guards should. After
  the code: `49 passed in 3.32s`.
- **Breakage runs** (`D:/rt1085/breakage2.py`: byte-exact replacements into
  a scratch copy of the module, the named nodes of a copy of the test module
  run against it). The same nodes run against the restored module gave `9
  passed in 0.14s`:

| Breakage | Node that failed | Failing assertion |
|---|---|---|
| reference elements compared sorted | `[reordered]` | `assert 0 == 1` |
| a value that is a prefix of its source passes | `[truncated]`, `[dropped]` | `assert 0 == 1` |
| a text column's type not judged | `[retyped-text]` | `assert 0 == 1` |
| an integer column's type not judged | `[retyped-integer]`; the clean-run test | `assert 0 == 1`; `['... SR-001.phase: re-typed, expected a string and re-read an integer 3'] == []` |
| an integer column's non-integer text judged as an integer | the clean-run test | `["... LLR-001.phase: re-typed, expected an integer and re-read a string 'later'"] == []` |
| a reference column's type not judged | `[retyped-reference]`, `[merged-reference]` | the exact error stream differs (the content comparison still refuses, without the re-typed words) |
| a reference element judged as any string | `[merged-reference]` | the exact error stream differs |
| the spine's past-header findings not kept | the past-header test | `assert 0 == 1` |

**Done-when 4, and the tests run** (builder rule 5), on `8f4d6ff7a`'s tree.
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
`tests/test_dogfood_sync.py`): `622 passed, 1 skipped in 491.61s (0:08:11)`. Also:

- `trace.py --root . --strict` exit 0 (`Traceability: SN=31 SR=141 LLR=376
  TC=453 orphans=0 integrity=0 ... interfaces=239 interface-findings=0 ...`);
- `check_trajectory.py --root . --strict` exit 0 (`check_trajectory: clean
  (1082 work item(s), 954 done (88%), 37 cancelled, graph acyclic).`);
- `check_complexity.py --root . --mode enforce`: "OK - 167 row(s) over 15,
  unchanged from baseline.";
- `scripts/check_resync.py --root .`: "OK, 1 shipped path(s) changed; entry
  anchored at 274dd611ebc929f37730b837d48a2b4129e748b9";
- `run_menu.py smoke`, on the close-out tree: exit 0, the smoke tier `4061 passed, 3 skipped, 17 warnings in 162.17s (0:02:42)` (4,064 collected of the re-stamped `max-tests = 4225`); CPU 785.0 s over cpu-seconds 540 and wall 163.0 s, reported only, on a box shared with sibling builds.

**Smoke tier membership.** The tier collects 4064 tests, against 4056 at the
base and `max-tests = 4060`. So `[smoke-budget] max-tests` is re-stamped to
4225, about 4% headroom over the measured count, with the reason recorded
(D11). The coordinator reconciles it with the sibling lanes' stamps at the
merges.

<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="274dd611e (4056) and 8f4d6ff7a's tree (4064)" -->

**Deviations from the plan.** The past-header test carries two stray cells
per branch (revision 2, D9), so it drives the refusal count. The merged
element is a seventh class case (revision 2, N2), giving eight smoke items
and the stamp over 4064. `_cells_differ` takes the re-read value rather than
its text, since it compares a reference cell element by element. Nothing
else.

**Byte deltas on budgeted files:** none (no budgeted file touched).

**Found, not fixed** (the coordinator's ruling: recorded here, not fixed):

- **N1.** A padded integer cell (` 3 ` in a `Phase` column) converts to
  `phase = 3`, and the comparison, holding the unstripped source, refuses it
  (`' 3 ' -> '3'`); so does ` later `. The emitter strips an integer
  column's cell as separator syntax and the oracle does not. It is a false
  refusal, never a pass.
- **N3.** A spine or off-spine row whose id cell is empty is dropped with no
  finding.

**Acts owed to automated adjudication**, each an amended `Accepted` row
already owed from WI-1082:

- **LLR-165** `detail` and `rationale`.
- **TC-159** `method` and `expected`, a **MEANING change**. SR-147's four
  classes are restored at the command, the re-typed class in four kinds (an
  integer re-read as a string, a reference array re-read as one string, a
  reference array holding an element that merges two references, a string
  re-read as an integer). The past-header case is added on both branches,
  and the every-tier tree's cells are named.

No routed traced change was made to an `Accepted` row. TC-159's `evidence`
stays the module.

**Review round 1** (over `274dd611e..5c819581b`): Gemini Hydrogen (prose)
`VERDICT: APPROVE findings=0`. OpenAI GPT-6 Luna (code, standing in for Sol
while Sol's usage was exhausted; operator, 2026-11-28) `VERDICT:
CHANGES-REQUESTED findings=1`: a padded integer cell (` 3 `, and ` later `)
is refused although no cell is lost. Dismissed by the coordinator: it is
N1 above, measured at this branch's base before any change, a false
refusal that fails closed, and outside this row by the coordinator's
ruling at the plan. No change, so no further round.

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

- [x] A re-typed cell (an integer column's value re-read as a string, a
      reference column's value re-read as one string) is a finding naming
      the registry, the row id and the cell, and the run exits 1 writing
      nothing. Red first against today's clean comparison.
- [x] A spine row carrying a cell past its header is a `LOSSY` finding
      naming the registry and the row, as the off-spine branch reports it,
      and the run exits 1 writing nothing. Red first.
- [x] A test drives each of SR-147's four classes (dropped, truncated,
      re-typed, re-ordered) and asserts the refusal, its exit code and its
      finding; TC-159 names those classes again and those tests, and
      LLR-165 states the typed comparison and the past-header finding,
      each amended in text only under the row rules. Every act owed is
      listed for automated adjudication. A RESYNC entry names the change.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
