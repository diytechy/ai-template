# WI-1082 plan, revision 2: the carrier migration keeps a row's own channel beside retired cells, and a converting run that finds a loss writes nothing

Written in the worktree `D:/ai-template-wt-wi1082`, branch `maint/wi-1082`,
cut from `refactor_again` at `11b29c30f`. `planmode = "single"`: revision 1
(`a551fd5b4`) carried the plan alone. Revision 2 records the coordinator's
rulings, and the build follows it.

## Coordinator's rulings (2026-11-28, on revision 1)

- **Approved**, with D7 changed. D1 to D6 and D8 to D13 are confirmed as
  proposed.
- **D7: the alternative.** TC-159 is amended here, so its next sitting reads
  it whole, and a known-false clause must not go into a re-acceptance (row
  rule 2). Its corruption list is narrowed to the classes a test TC-159 names
  drives and the detector refuses, each confirmed by test name in section 4's
  clause accounting. The Deliverable's acts owed record it as a MEANING
  change, with one line saying SR-147's re-typed and truncated clauses are
  left to a follow-up row the coordinator files from F1 and F2. LLR-165 is
  kept as planned: it does not claim the re-typed class.
- **The same rule, applied by the builder to two more of TC-159's clauses**
  (section 4, for the coordinator to confirm at review). Today's "converts
  the live spine ... for every row of every tier" converts nothing: the live
  repository holds no legacy source. The round trip is now driven on a tree
  holding every tier. Its `expected`, "Satisfies SR-147 AcceptanceCriteria",
  claims the criterion's re-typed half, which F2 shows unmet. It is restated
  as the driven observables. A re-ordered cell is also undriven, so it joins
  the follow-up row's list.
- **F1 and F2** are filed by the coordinator on trunk as one row (the
  comparison refuses a re-typed value and a spine cell past its header, with
  tests for the re-typed and truncated classes, restoring TC-159's list).
  **F3** is recorded only. All three stay in the Deliverable's "Found, not
  fixed", F1 and F2 named as filed by the coordinator.

Read in full: the spec `docs/work/queued/WI-1082-carrier-channel-and-loss.md`;
its scope critique `docs/reviews/2026-11-28-scope-critiques/WI-1082.md`; F-4's
slice 4 record `docs/plans/WI-1024/slice-4.md`, section 6 (items 11 and 19
measure the two defects, item 17 has the coordinator's answer) and section 7
round 1 finding 9 (how LLR-531 was bounded). Code read:
`project-trajectory/scripts/migrate_carrier.py` whole: the default converting
mode (`convert`, `_convert_offspine`, `_emit`, `compare` and the raw-source
legs) and the interface-shape mode (`convert_if_shape`, `_convert_if_block`,
`_fold_owner`, `_seed_channel`, `_rewrite_if_lines`, `_if_block_cells`);
`kitlib/spine.py`'s `csv_reader` and `value_to_cell`. Rows read: LLR-531,
LLR-165, TC-629, TC-159, SR-036, SR-147, IF-103. Tests read:
`tests/test_migrate_carrier.py` whole, `tests/conftest.py` (`SLOW_MODULES`,
the tier rule), the complexity and module-size ratchets' entries, and every
test module that loads the migrator (section 6). Also read:
`project-trajectory/RESYNC_PACK.md`'s carrier entries (`bb69a622`,
`955cddec`, `088a6cca`, `96689d3be`) and `scripts/check_resync.py`.

**The measurements used scratch scripts and a throwaway prototype outside the
repository**: `D:/rt1082/repro.py` and `D:/rt1082/probe.py` (today's code, at
`11b29c30f`), and `D:/rt1082/proto_check.py`, which ran the plan's fixtures
through today's module and through a patched copy of it at
`D:/rt1082/proto/migrate_carrier.py`. The worktree was never patched; `git
status` was clean before this commit.

## Ids

None minted. The fix needs no new row: LLR-531 and LLR-165 already own the
two modes, and TC-629 and TC-159 their tests. LLR-547 to LLR-549 and TC-647 to
TC-649 stay unminted.

## Measured (this branch's base, `11b29c30f`)

**M1. The interface-shape mode doubles a channel** (the spec's one-row
registry: `owner = "CMP-001"`, `provider = "scripts/a.py"`, `consumers =
["CMP-002"]`, `channel = "call"`, `data = "rows"`). The command:

```
$ migrate_carrier.py --root <case> --if-shape
exit 1
  err: tomllib.TOMLDecodeError: Cannot overwrite a value (at line 5, column 17)
registry sha before 1d979048bc42 after 1d979048bc42
```

The row's rewrite as `_convert_if_block` builds it, before the re-read
refuses it:

```
[interface.IF-001]
owner = "scripts/a.py"
consumers = ["CMP-002"]
channel = "file"
channel = "call"
data = "rows"
```

with the report line `IF-001: channel seeded 'file' from the owner's kind —
confirm it, ...`. The seed is `file` because the provider carries an
extension; the row's own `call` stays below it. (Slice 4 measured "line 6":
its fixture had one more line above the row. Same defect.) The command dies
with a traceback, not a report.

**M2. One such row stops every other row, check mode included.** A registry
under a header comment holding an example row (`IF-000`, a channel and a
retired cell), a row with no channel (`IF-001`), a row with a channel and a
`signal` cell (`IF-002`) and a current-shape row (`IF-003`): the writing run
and the `--check` run both exit 1 with `TOMLDecodeError: Cannot overwrite a
value (at line 18, column 17)`, the registry's bytes unchanged
(`49649e921d95` before and after). The same registry less `IF-002` migrates:
exit 0, `1 row(s) rewritten`, `IF-001` gains `channel = "call"`, and the
example row and `IF-003` are left byte for byte.

**M3. A writing run that finds a loss has already written.** Two trees, each
a lossy registry beside a clean one:

```
=== a lossy spine registry beside a clean off-spine one ===
(system-requirements.csv declares SR-001 twice; open-items.csv is clean)
exit 1
  out: migrate_carrier: docs/requirements/system-requirements.csv -> docs/requirements/system-requirements.toml (2 rows, 122 bytes)
  out: migrate_carrier: docs/requirements/open-items.csv -> docs/requirements/open-items.toml (1 rows, 49 bytes)
  err: migrate_carrier: LOSSY - docs/requirements/system-requirements.csv: emitted TOML does not parse — Cannot declare ('requirement', 'SR-001') twice (at line 5, column 20)
  err: migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip
docs/requirements/system-requirements.toml written
  does not parse: Cannot declare ('requirement', 'SR-001') twice (at line 5, column 20)
docs/requirements/open-items.toml written
  parses

=== a clean spine registry beside a lossy off-spine one ===
(open-items.csv's row carries a stray cell past its 3-column header)
exit 1
  err: migrate_carrier: LOSSY - docs/requirements/open-items.csv: 'OI-1': 1 cell(s) past the 3-column header
  err: migrate_carrier: REFUSED - 1 cell(s) did not survive the round-trip
docs/requirements/system-requirements.toml written
docs/requirements/open-items.toml written
   [open_item.OI-1]\ntitle = "t"\nstatus = "pending"\n\n
```

The first tree leaves a converted file that does not even parse; the second
leaves the stray cell gone from the written file. Over the same two trees
`--check` prints the same lines, exits 1 and leaves no `.toml` behind. So the
writing run differs from the check run only in what it leaves on disk.

**M4. The prototype** (the changes in sections 1 and 2, applied to the
scratch copy only):

- The mixed registry of section 3 (all three row kinds plus an example row
  carrying a channel and a retired cell) migrates and reads back; the second
  run reports `0 row(s) rewritten` and writes nothing.
- The same registry less its channel-and-retired rows comes out
  byte-identical from today's module and from the prototype
  (`kind A and B rows identical today vs prototype: True`). The no-channel
  row's block is also byte-identical inside the full mixed run.
- The spec's one-row registry becomes `owner = "scripts/a.py"`, `consumers =
  ["CMP-002"]`, `channel = "call"`, `data = "rows"`, reported as `IF-001:
  channel 'call' kept from the row, none seeded — move ...`.
- Both lossy trees: the writing run exits 1, prints exactly what `--check`
  prints (`same output: True`) and leaves no `.toml`. Today's writing run
  prints the same output and leaves both files.
- A clean tree holding the need markdown, the three spine CSVs and two
  off-spine CSVs: today and the prototype write the same six files, in the
  same order (`stakeholder-needs`, `low-level-requirements`,
  `system-requirements`, `test-cases`, `agents`, `open-items`), with the same
  bytes and the same standard output.

## 1. The channel fix (Done-when 1, landed first)

**Telling the kinds apart.** `_convert_if_block` already parses each row
(`raw`). The kinds are judged on two facts, the presence of a `channel` key
and the presence of any of the four retired keys (`IF_RETIRED`: `provider`,
`req_refs`, `signal`, `signal_note`). Together the three kinds cover every
row:

| Kind | `channel` | a retired cell | Today | After |
|---|---|---|---|---|
| no channel (the earlier shape) | absent | either | rewritten, channel seeded | unchanged |
| channel beside retired cells (new) | present | one or more | doubled channel, the run dies | rewritten, own channel kept |
| current shape | present | none | left byte for byte | unchanged |

`contract` is not one of the retired cells here, as today. A row with a
channel and only a `contract` cell is current-shape: it is left as it is and
named for its contract on every run.

**What it writes for the new kind.** It writes what today writes for a row
with no channel, less the seeded channel. The retired cells are dropped
(multi-line ones included, through the same `_if_block_cells` spans). The
owner comes from the same `_fold_owner`: the stated provider, else the owner
design row's one module, else left as written and reported. A dropped
`req_refs` is reported as today. The row's own `channel` line stays where it
is, and no channel line is inserted. Every other cell, the comments and the
row order are kept by the same line walk. The code change is two small edits:

- `_convert_if_block`: after the owner and `req_refs` steps, branch on
  `"channel" in raw`. The new kind passes `channel=None` and reports the
  kept line. The earlier shape keeps today's `_seed_channel` call and
  today's seeded line, unchanged.
- `_rewrite_if_lines`: insert the channel line only when `channel` is given
  (`if channel and (idx == far_at or ...)`). Its docstring says so.

The C901 census stays under the limit of 10 with both fixes, measured on the
prototype with ruff's C901: `_convert_if_block` goes from 4 to 5,
`_rewrite_if_lines` stays at 6, and `convert` goes from 4 to 6. The module
stays far under the size threshold (648 SLOC of 1000).

**The report line**, one per row of the new kind, in the row's place in the
report (after its contract, underivable-owner and dropped-reference lines,
where it has them):

```
IF-021: channel 'call' kept from the row, none seeded — move `consumers` to `requestors` where the far side puts information INTO the owner
```

It ends with the far-side reminder that the seeded line carries (decision
D2), because the converter makes the far-side call for neither kind.

**The existing kinds, byte for byte.** The earlier-shape path differs from
today only in the new `if` around it: same seed, same line, same insertion
point. The current-shape early return is untouched. M4 measured both
byte-identical. The section 3 test pins it by comparing the whole rewritten
registry against literal expected text whose earlier-shape block is today's
output.

**The example row.** The exception holds for the new kind too.
`convert_if_shape` skips a row whose id ends in `-000` before
`_convert_if_block` judges any kind, so an example row carrying a channel and
a retired cell is left as written and not counted (M2's `IF-000`, and the
section 3 fixture's). LLR-531's "the example row excepted" is now said of both
rewritten kinds.

## 2. The write order (Done-when 2)

**Convert and compare everything, then write.** `_emit` stops writing. It
appends `(dest, text)` to a `pending` list and prints its line, as today, at
the moment each registry is converted. `convert` keeps one `pending` list
across all three blocks it walks: the need markdown, the three spine CSVs in
their sorted order, and `_convert_offspine`'s eight off-spine paths in
theirs. `_convert_offspine(root, pending)` loses its `write` and `written`
parameters. After the last registry is converted and compared, `convert`
writes only when `write` is true and `findings` is empty. It writes each
pending registry in list order with today's call, `dest.write_text(text,
encoding="utf-8", newline="\n")`, appending each to `written`. Its return is
unchanged, `(findings, written)`. On a refused writing run, `written` is now
`[]`. Nothing outside the module calls `_emit` or `_convert_offspine`.
`convert`'s callers (this module's `main`, `tests/test_migrate_carrier.py`,
`tests/test_trajectory_staged.py`) call it over clean trees only, except the
one assertion section 3 flips.

**What triggers no-write: any finding** (decision D4). That means every line
the run prints as `LOSSY`: the comparison, the record split's past-the-header
finding, and the raw comment, raw id and raw need legs. A writing run writes
exactly when it would exit 0. This is the narrowest rule that never leaves a
lossy file. It also needs no second notion of "loss": `main`'s exit 1 already
keys on the same list.

**When no loss is found** it writes every converted registry as today: the
same set, the same order (the conversion order above, which is `written`'s
order), the same bytes (the same text through the same call). M4 measured
all three.

**What does not change.** The findings, their order (built exactly as
today, in the same walk), the `REFUSED` line, the exit code and the standard
output. The per-registry `<source> -> <file> (N rows, B bytes)` lines still
print on a refused run, as they always have under `--check`. There they name
the file a clean run would write, not a file written. No "nothing written"
line is added (decision D5): the spec holds the output unchanged, and the
RESYNC entry says it.

**The off-spine registries are in the same all-or-nothing set.** They are
converted by the default mode in the same `convert` call. A loss in any one of
them, or in the spine, leaves every one of them unwritten. Section 3's lossy
test drives it both ways.

**Out of scope, as the spec bounds it.** A write that fails part-way (the
disk, the permissions) is not rolled back. The `--if-shape` and
`--llr-trace-cells` modes are untouched: each writes one file, after its own
re-read.

**IF-103's contract** (the module docstring's `Contract IF-103:` body, row
`Drafted`) gains one sentence after "`--check` performs that same conversion
and comparison in memory and writes nothing." (decision D8):

> A writing run of the default arm converts and compares every registry
> before it writes any, and writes none of them when a cell does not survive.

The generated interface reference regenerates from it.

## 3. The tests, red first

All in `tests/test_migrate_carrier.py`, all in process (they call
`convert_if_shape`, `convert` and `main` directly; no subprocess, no
scaffold). So none belongs in `SLOW_MODULES`, and the module stays in the
smoke tier.

| Test (new unless marked) | Done-when | Tag | Red today |
|---|---|---|---|
| `test_the_if_shape_converter_keeps_a_rows_own_channel_and_migrates_a_registry_mixing_the_three_kinds` | 1 | `Implements: TC-629` | yes: `TOMLDecodeError: Cannot overwrite a value` (M2) |
| `test_a_writing_run_that_finds_a_loss_writes_no_registry_it_converts` | 2 | module tag (TC-159) | yes: both `.toml` files written (M3) |
| `test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts` | 2 | module tag (TC-159) | no: a guard, green on both sides |
| `test_the_command_names_each_lost_cell_exits_1_and_its_check_mode_writes_nothing` (existing; last assertion flipped) | 2 | module tag (TC-159) | yes: `assert not dest.exists()` fails |

**The mixed registry** (Done-when 1, and the kept-channel report line). It is
written under a header comment, beside `OLD_SHAPE_LLRS` (LLR-001 naming
`project-trajectory/scripts/check_perf.py`):

- `IF-000`, an example row carrying a `channel` and a `signal` cell;
- `IF-020`, no channel: `provider = "scripts/a"`, `consumers`, `data`;
- `IF-021`, a channel beside retired cells: `provider = "scripts/b.py"`
  (whose seed would be `file`), `channel = "call"`, `signal`, `data`. This is
  the spec's row;
- `IF-022`, a channel beside retired cells: `owner = "LLR-001"`,
  `channel = "stdout"` (a seed would be `call`), `req_refs`, and a two-line
  `signal_note`;
- `IF-023`, a channel beside retired cells: `owner = "SR-004"` (no provider,
  so underivable), `channel = "env"`, `signal`;
- `IF-024`, the current shape: `owner`, `consumers`, `channel = "file"`,
  `data`.

The test asserts:

- the rewritten bytes equal literal expected text. `IF-020`'s block is
  today's output (M4). `IF-021` reads `owner = "scripts/b.py"` with its own
  `call`. `IF-022` reads `owner = "scripts/check_perf"` with its own `stdout`
  and no retired line. `IF-023` keeps `owner = "SR-004"` and its own `env`.
  `IF-000` and `IF-024` are unchanged, and the comment and row order are kept;
- the file reads back with `tomllib` (each row carries `channel` once);
- the whole report list is exactly: the count line (`4 row(s) rewritten`),
  `IF-020: channel seeded 'call' ...`, `IF-021: channel 'call' kept from the
  row, none seeded ...`, `IF-022: req_refs ['SR-003'] dropped ...`, `IF-022:
  channel 'stdout' kept ...`, `IF-023: owner 'SR-004' could not be derived
  ...`, `IF-023: channel 'env' kept ...`;
- a second writing run reports `0 row(s) rewritten` and writes nothing.

The kept channels are ones no seed would give the row, so a doubled or
replaced channel cannot pass. The three channel-carrying rows cover the three
owner arms for the new kind.

**The lossy run** (Done-when 2, red first). Two arrangements in one function,
to hold the smoke count down:

- a spine registry with a duplicated id (`system-requirements.csv`, SR-001
  twice) beside a clean `open-items.csv`;
- a clean `system-requirements.csv` beside an `open-items.csv` with a
  duplicated id.

In both the loss is one the comparison finds (`emitted TOML does not parse`).
Each runs `main` writing and with `--check` in process. The test asserts
exit 1 for both, identical standard output and error stream between the two
runs (so the findings, their order, the `REFUSED` line and the per-registry
lines are what the check mode prints), no `.toml` anywhere in the tree, and
each source's bytes unchanged.

**The clean run** (Done-when 2, a guard). One tree holds the need markdown,
the three spine CSVs, `open-items.csv` and `agents.csv` (with a comment
line). `convert(root, write=True)` returns `findings == []` and `written` in
the conversion order (the six paths of M4). Each file's bytes equal literal
expected text, and each reads back with `tomllib` (revision 2: this test now
carries TC-159's every-tier round trip, section 4). The test passes today, because "as today" is its claim. It
would fail on a dropped, reordered or re-encoded write. The build records it
failing against a deliberate breakage (the pending list reversed) and passing
restored, as slice 4's round 1 did for its new assertions.

**The existing command test.** `assert dest.exists(), "a writing run that
finds a loss has written its file"` becomes `assert not dest.exists(), ...`.
Its docstring's last clause, "the converted file already written beside its
source", becomes "writing nothing".

**Smoke tier membership.** At this base the tier collects 4053 of
`max-tests = 4060`.
fig: cmd="python -m pytest -q -m smoke --collect-only" rev="11b29c30f"
The branch adds three smoke items, giving 4056. The build re-measures before
its close. Other branches add tests too: if smoke fails on the membership
alone, the build re-stamps `[smoke-budget] max-tests` with the reason and
about 4% headroom over the measured count (builder rule 16) and says so. No
re-stamp is expected on this branch alone.

## 4. The rows (Done-when 3)

Four `Accepted` rows, each amended in text only. Every other cell of each is
unchanged, except TC-629's generated `evidence`, which `trunk_step.py --regen`
extends with the new test's node. No status changes. No other row states
either behaviour. Searched: the SR, LLR, TC and interface registries for
"channel", "seeded", "retired cell", "LOSSY", "already written" and "check
mode". SR-036 and SR-147 are not touched. IF-103's row is not touched (only
its owner's contract body, section 2).

### LLR-531 (`Accepted`, SR-036; `detail` amended)

Today:

> Run over a repository's interface registry whose rows each carry no
> channel cell or are already in the current shape, a channel and no retired
> cell, the interface-shape migration rewrites in place each row of the first
> kind, the example row excepted, keeping the registry's comments, its row
> order and every other cell as written: it drops the retired provider,
> requirement-reference, signal and signal-note cells, gives the row its
> owner, the stated provider when there is one, else, when its owner is a
> design row naming exactly one module, that module, and adds a channel
> seeded from that owner, or from the owner as written where it derives none:
> bytes for an external party, file for an owner naming a directory, with a
> trailing slash, or a file carrying an extension, and call for any other.
> Every judgement it does not make is reported beside its row, after a first
> line counting the rows it rewrote: an owner it cannot derive is left as
> written and named for the adopter to supply, each dropped requirement
> reference is listed, and each seeded channel is named for the adopter to
> confirm. A row still carrying a contract cell keeps it and is named on
> every run. A row in the current shape is left as it is, so a second run
> rewrites nothing. Its check mode reports what a writing run would and
> writes nothing. As a command it prints each report line and whether it
> wrote the registry, and exits 0.

Amended:

> Run over a repository's interface registry whose rows each carry no
> channel cell, carry a channel cell beside one or more retired cells, or are
> already in the current shape, a channel and no retired cell, the
> interface-shape migration rewrites in place each row of the first two
> kinds, the example row excepted, keeping the registry's comments, its row
> order and every other cell as written: it drops the retired provider,
> requirement-reference, signal and signal-note cells and gives the row its
> owner, the stated provider when there is one, else, when its owner is a
> design row naming exactly one module, that module. A row of the first kind
> gains a channel seeded from that owner, or from the owner as written where
> it derives none: bytes for an external party, file for an owner naming a
> directory, with a trailing slash, or a file carrying an extension, and call
> for any other. A row of the second kind keeps its own channel and gains no
> seeded one. Every judgement it does not make is reported beside its row,
> after a first line counting the rows it rewrote: an owner it cannot derive
> is left as written and named for the adopter to supply, each dropped
> requirement reference is listed, and each seeded channel is named for the
> adopter to confirm; each kept channel is named too, with its value. A row
> still carrying a contract cell keeps it and is named on every run. A row in
> the current shape is left as it is, so a second run rewrites nothing. Its
> check mode reports what a writing run would and writes nothing. As a
> command it prints each report line and whether it wrote the registry, and
> exits 0.

Every clause kept, and where it went:

- The scope ("no channel cell or ... current shape") is kept, and the new
  kind joins it between the two.
- "Rewrites in place each row of the first kind, the example row excepted"
  becomes "each row of the first two kinds, the example row excepted".
- The comments, the row order and every other cell as written: kept verbatim.
- The four retired cells dropped, and the owner's two derivations: kept
  verbatim, now said of both rewritten kinds.
- The seeded channel and its three seeds: kept verbatim, now its own
  sentence, said of the first kind.
- The report's count line, the underivable owner, the dropped references
  and the seeded channel: kept verbatim. The kept channel joins after them.
- The contract cell, the current-shape row and the second run, the check
  mode, and the command's output and exit: kept verbatim.

The only new obligations are the second kind's two sentences: its channel
kept with no seeded one, and the kept channel named with its value.

Row rules:

1. No code name: "interface-shape migration", "check mode", "the channel
   cell" and the four cell names used as vocabulary. Nothing inherited
   needed a scrub.
2. Every clause is driven by a test TC-629 names. The new kind by the
   mixed-registry test: its own channel, no seeded one, retired cells gone,
   all three owner arms, the kept-channel report lines, the example row and
   the second run. Every inherited clause by the four tests TC-629 already
   names, unchanged.
3. Against SR-036 (a re-sync integrates kit updates without clobbering the
   adopter's filled-in files): keeping the channel the adopter already wrote,
   instead of seeding over it, is that requirement's "preserve filled-in
   registries". The row adds no obligation outside the re-sync's migration.

The title ("... reporting every call it does not make") and the rationale
stay true and are unchanged.

### TC-629 (`Accepted`, verifies SR-036 and LLR-531; `method` and `expected` amended)

`method`: today's three sentences kept verbatim, one sentence appended:

> Migrate, writing and then again, a registry under a header comment mixing
> the three row kinds beside an example row carrying a channel cell and a
> retired cell: a row with no channel cell; three rows each carrying a
> channel cell beside retired cells, one naming a provider whose kind would
> seed a different channel, one owned by a design row naming one module and
> carrying a requirement reference and a multi-line retired cell, and one
> owned by a requirement no cell derives; and a row in the current shape.

`expected`: today's text kept verbatim, one passage appended:

> The mixed registry's rewrite reads back without error and equals the
> expected text byte for byte: the row with no channel cell is rewritten as
> the earlier-shape rows are, with a seeded channel; each row carrying a
> channel keeps that channel as its only one, loses its retired cells and
> takes the provider, the design row's module or, for the underivable owner,
> its owner as written; the row in the current shape and the example row are
> unchanged, and the comment and the row order are kept. The report counts
> four rows rewritten, names the first row's seeded channel, lists the
> dropped requirement reference, names the underivable owner and names each
> kept channel with its value; the second run rewrites nothing.

Row rules. (1) No code name, today's text included. (2) Each observable is an
assertion of the named test. (3) Nothing it states goes beyond LLR-531
amended: "reads back without error" is what each row carrying its channel
once means. Nothing contradicts SR-036.

### LLR-165 (`Accepted`, SR-147; `detail` amended, `rationale` gains one sentence)

The detail changes in two places. Every other sentence is kept word for
word.

(a) After the first sentence ("... so its check mode converts and compares in
memory and writes nothing."), one sentence is inserted:

> A writing run, too, converts and compares in memory every registry it
> converts, the spine tiers and the off-spine registries alike, before it
> writes any: when any cell of any of them does not survive the round trip
> it writes none of them, and when every cell survives it writes each
> converted registry beside its source.

(b) The command sentence's tail. Today:

> ... and the run then prints that it refused, counting the lost cells, and
> exits 1, the converted files already written beside their sources, so the
> check mode is the run that proves a conversion before anything is written;
> a clean run says the round trip is clean and exits 0.

becomes:

> ... and the run then prints that it refused, counting the lost cells, and
> exits 1, having written nothing; a clean run says the round trip is clean
> and exits 0.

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
> column an integer, an empty cell an absent key, and everything else stays a
> string - this is a carrier change, not a schema change. A long or
> newline-bearing value is written as a multi-line basic string; the standard
> TOML reader is read-only by design, so the kit writes its own TOML, as its
> work-item converter and its scaffold's policy writer already do. The need
> tier's conversion keeps the edge-case table's own lifecycle, scenario and
> expected cells as THEMSELVES and writes each need's status from its
> heading, a draft heading giving Drafted and any other Accepted, retiring
> section-as-state. The comparison re-reads what was emitted and compares it
> with a projection of each row's cells built from the raw source under
> either carrier, so ONE comparison serves both instead of a second copy that
> drifts. A status word the converter does not recognise is copied, never
> mapped. Run as a command, it prints one line per registry it converts,
> naming the source, the converted file, the row count and the size; each
> cell that does not survive the round trip is printed on the error stream as
> a LOSSY line naming the registry, the row and the cell, and the run then
> prints that it refused, counting the lost cells, and exits 1, having
> written nothing; a clean run says the round trip is clean and exits 0.

The rationale gains, at its end:

> A writing run that finds a loss writes nothing, because a converted file
> written before the refusal leaves the repository half-migrated, holding a
> lossy copy an adopter may keep.

Clause accounting:

- Kept verbatim: the walk over the spine and off-spine registries, the
  findings and files returned, the write-only-when-asked choice and the check
  mode, the bare prefixed key and its reason, the column typing, the
  multi-line strings and the kit's own writer, the need tier's cells and
  status, the one comparison from the raw source, the copied status word, the
  per-registry line, the LOSSY line and what it names, the refusal line and
  its count, the exit 1, the clean line and the exit 0.
- Two clauses go, because the code no longer does them. "The converted files
  already written beside their sources" is reversed by (a). "So the check
  mode is the run that proves a conversion before anything is written" was
  that clause's consequence: the check mode's write-nothing behaviour stays
  stated in the first sentence, and proving before writing is now every
  run's.
- New: (a), and "having written nothing".

Row rules:

1. No code name. "LOSSY line" names a printed word, not a symbol. "TOML",
   "CSV" and "markdown" are formats. Nothing inherited needed a scrub.
2. Each new clause is driven by a test TC-159 names. The lossy test drives
   none written on a loss, for a spine loss and for an off-spine loss. The
   flipped command test drives "having written nothing". The clean-run test
   drives each converted registry written. Every inherited clause keeps the
   tests it had.
3. Against SR-147 (the spine reached by a migration proven cell for cell
   before the new representation becomes authoritative): writing nothing
   until every cell is proven is that sentence's "before". The refusal with
   exit 1 and a finding naming registry, row and field is unchanged.

### TC-159 (`Accepted`, verifies SR-147 and LLR-165; `method` and `expected` amended)

`method` today:

> Run the carrier-converter suite: it converts the live spine, re-parses the
> emitted TOML with tomllib and asserts the round-trip is cell-for-cell
> identical to the source for every row of every tier, then DRIVES the loss
> detector against corruption classes (a dropped row, a dropped field, a
> truncated value, a re-typed value, a mangled ref list) and asserts each is
> REFUSED with a finding naming the row and field, so the clean result is
> evidence rather than a check that cannot fail.

**Revision 2 (the coordinator's D7 ruling, below).** Revision 1 kept the
inherited corruption list. The ruling narrows it to the classes a test TC-159
names drives and the detector refuses, and the same rule reaches two more
clauses of today's text, so they are corrected too.

Amended `method`:

> Convert, writing, a tree holding the need, spine and off-spine registries,
> and assert the run reports no finding and writes each converted registry,
> which the standard TOML reader re-parses, so the round trip is
> cell-for-cell identical to the source for every row of every tier; run the
> check mode over the live repository, whose registries are already
> converted, and assert it reports no finding. Then DRIVE the loss detector
> against corruption classes (a dropped row, a dropped field, a changed prose
> value, a changed integer value, a reference lost from a ref list) and
> assert each is REFUSED with a finding naming the dropped row or the changed
> field, so the clean result is evidence rather than a check that cannot
> fail. Run the conversion writing over a tree holding a spine registry that
> loses a cell beside an off-spine registry that converts clean, and over a
> tree holding the reverse.

Amended `expected`:

> The tree's conversion reports no finding and writes every converted
> registry beside its source, each holding the text its conversion emits and
> each re-parsing; the check mode over the live repository reports no
> finding. Each corruption class is refused with a finding naming the dropped
> row or the changed field. Each writing run over a registry that loses a
> cell beside one that converts clean reports the loss, exits 1 and writes
> neither converted registry.

Clause accounting, each driven clause confirmed by the test that drives it
(all in `tests/test_migrate_carrier.py`, which the module's `Implements:
TC-159` names). The corruption classes were measured against the detector at
`11b29c30f` (`D:/rt1082/probe.py` and a follow-up probe):

- "Run the carrier-converter suite" and "tomllib": code names, scrubbed.
- "it converts the live spine ... the round-trip is cell-for-cell identical
  to the source for every row of every tier": **MEANING change.** The live
  repository holds no legacy source (measured: none of the twelve paths the
  converter reads exists), so a run over it converts nothing. Both of its
  tests say so (`test_the_meta_repos_own_registries_convert_losslessly`,
  `test_the_meta_repos_own_off_spine_registries_are_already_converted`).
  The cell-for-cell round trip over every tier is now driven on a tree
  holding every tier, by
  `test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts`
  (no finding, every file's bytes, each re-parsed). The live run is kept as
  what it is: a check-mode run reporting no finding.
- "re-parses the emitted TOML": the same new test reads each written file
  back with the standard reader.
- A dropped row: `test_a_missing_row_is_reported` (refused: `SR-999 missing
  after conversion`).
- A dropped field: `test_the_loss_detector_actually_bites[dropped-cell]`
  (refused, names `title`).
- **A changed prose value** (new name for what `[mangled-prose]` drives:
  "add two numbers" becomes "add three numbers"): refused, names
  `requirement`.
- **A changed integer value** (`[changed-int]`: `phase = 3` becomes `phase =
  4`): refused, names `phase`.
- **A reference lost from a ref list**, narrowed from "a mangled ref list"
  (`[lost-ref]`: `["SN-001", "SN-002"]` becomes `["SN-001"]`): refused, names
  `sn_refs`. A ref list mangled into a joined string
  (`"SN-001;SN-002"`) compares clean (F2), so the wider name is not true.
- **"A truncated value" and "a re-typed value": cut.** No test drives
  either. A truncated value is refused when planted (measured), but nothing
  plants one. A re-typed value compares clean (F2). Both are left to the
  coordinator's follow-up row.
- "Naming the row and field" becomes "naming the dropped row or the changed
  field": the missing-row test asserts the row id, and the detector test
  asserts the field.
- "So the clean result is evidence rather than a check that cannot fail":
  kept.
- `expected`'s "Satisfies SR-147 AcceptanceCriteria": **MEANING change,
  restated as the observables the tests drive.** SR-147's criterion says a
  dropped, truncated, re-typed or re-ordered cell is refused. A re-typed cell
  is not refused (F2), and no test drives a truncated or a re-ordered cell (a
  re-ordered ref list is refused when planted, measured). Claiming the whole
  criterion would put the known-false clause back. SR-147's re-typed,
  truncated and re-ordered clauses are left to the coordinator's follow-up
  row from F1 and F2.
- New: the two lossy writing runs and the clean writing run.

TC-159's `evidence` stays `tests/test_migrate_carrier.py`: the module's
`Implements: TC-159` covers the new tests, as it covered slice 4's command
test (decision D9).

Row rules. (1) Scrubbed as above. (2) Every observable is an assertion of a
test named above. (3) Nothing it states goes beyond LLR-165 amended (the
converter's comparison and LOSSY refusal, its write rule) or SR-147 (the
round trip proven before the conversion is written). It now states less of
SR-147's criterion than before, which a test case may.

## 5. The RESYNC entry (Done-when 4)

Appended at the end of the entry sections, before "## 5. Promotion". One
entry, as the spec says. The channel-fix commit writes it with its title and
first two paragraphs (`check_resync.py` refuses a shipped change from the
base with no entry). The write-order commit extends the title and body to
this:

> ### The carrier migration keeps a row's own channel beside retired cells, and a converting run that finds a loss writes nothing [since 11b29c30f]
>
> *(Anchored at the preceding commit: the change lands in the commits after
> it.)*
>
> **What changed.** Two modes of `scripts/migrate_carrier.py`.
>
> `--if-shape` rewrote a row of `interfaces.toml` that carries a `channel`
> cell beside one or more retired cells (`provider`, `req_refs`, `signal`,
> `signal_note`) as it rewrites a row with no channel. It added a seeded
> `channel` beside the row's own, the re-read of the rewrite refused the
> duplicate key (`TOMLDecodeError: Cannot overwrite a value`), and the run
> stopped with a traceback, writing nothing. So one such row stopped the
> migration of every other row, `--check` included. Such a row now keeps its
> own channel and gains no seeded one. Its retired cells go, and its owner is
> derived as for a row with no channel: the stated `provider`, else the owner
> design row's one module, else left as written and reported. The report
> names it: `IF-###: channel '<value>' kept from the row, none seeded — ...`.
> A row with no channel and a row already in the current shape are rewritten
> exactly as before, and the `-000` example row is still left as written.
>
> The default converting mode (no flag) wrote each converted `.toml` beside
> its source as it went. So a run that printed `LOSSY` lines and exited 1 had
> already written every registry it converted, the lossy ones included. (The
> entry "The spine's four registries become ONE TOML CARRIER" says the write
> path refuses a lossy conversion; until now it refused only in its exit
> code.) A writing run now converts and compares every registry it converts
> in memory first, the four spine registries and the off-spine ones alike. It
> writes none of them when it prints any `LOSSY` line. A clean run writes
> every converted registry as before, in the same order and with the same
> bytes. Its output and exit code are unchanged. On a refused run the
> per-registry `<source> -> <file> (N rows, B bytes)` lines still print, as
> they always have under `--check`, naming the file a clean run would write.
>
> **What to do.** If an `--if-shape` run stopped on the duplicate-key error,
> overwrite the script and run it again, `python
> <kit>/scripts/migrate_carrier.py --if-shape --check` and then without
> `--check`. Confirm each kept channel the report names as you confirm each
> seeded one.
>
> If you kept the `.toml` files from a converting run that printed `LOSSY`
> lines, each registry those lines named lost the cells they named; the
> others converted clean. For each registry named:
>
> 1. Bring back its `.md` or `.csv` source. It is still beside the file unless
>    you removed it; if you did, `git show <commit before the
>    conversion>:<source path> > <source path>`.
> 2. Move the kept `.toml` aside.
> 3. Fix the source rows the findings name.
> 4. Run `python <kit>/scripts/migrate_carrier.py --root . --check` until it
>    reports `round-trip clean.`, then run it without `--check`.
> 5. Diff the new `.toml` against the one you kept (`git diff --no-index`).
>    The diff shows what the lossy write lost and what you have edited since.
>    Carry your later edits across before you remove the source again.
>
> Nothing to do if every converting run you kept ended `round-trip clean.`
>
> **Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.
>
> **Project-owned files — edit:** none.

## 6. Commits, checks and close-out (Phase 2)

1. `WI-1082: the interface-shape migration keeps a row's own channel beside
   retired cells`. The mixed-registry test first, run and recorded red. Then
   the two edits of section 1, LLR-531 and TC-629 (section 4), the RESYNC
   entry's channel half, and `trunk_step.py --root . --regen` staged.
2. `WI-1082: a converting run that finds a loss writes no registry`. The
   lossy test and the flipped command assertion first, run and recorded red.
   Then the clean-run guard (with its breakage run), section 2's code and
   contract sentence, LLR-165 and TC-159, the RESYNC entry completed, and
   regen staged.
3. `WI-1082: close out`. The spec's `## Deliverable`, the Done-when ticks,
   the move by `spec_move.py`, `specref = ""`, `check_docs.py` and a hand fix
   of any link it relinked one directory too deep, and the log fragment
   `docs/log.d/WI-1082-carrier-channel-and-loss.md`.

Tests run before the close, each with its real summary line:

- every module that loads the migrator: `tests/test_migrate_carrier.py`,
  `tests/test_cell_classes.py`, `tests/test_csv_header.py`,
  `tests/test_intake_held_act.py`, `tests/test_llr_trace_cells.py`,
  `tests/test_old_kit_resync.py`, `tests/test_policy_one_home.py`,
  `tests/test_rule_sync.py`, `tests/test_trace_coherence.py`,
  `tests/test_trajectory_staged.py`, `tests/test_gen_cases.py`;
- `trace.py --tests-for`'s two, `tests/test_assumption_rules.py` and
  `tests/test_llr_trace_cells.py`;
- the ratchets and layers: `tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
  `tests/test_dogfood_sync.py`;
- then `trace.py --root . --strict`, `check_trajectory.py --root . --strict`
  and `run_menu.py smoke` once.

All run with `-n 6` at most and `--basetemp` under `D:/rt1082`. No decisions
record is needed: the rows state every choice made here.

**Acts owed to automated adjudication**, each an amended `Accepted` row:

- LLR-531 `detail`;
- TC-629 `method` and `expected` (its `evidence` is regenerated, a traced
  cell);
- LLR-165 `detail` and `rationale`;
- TC-159 `method` and `expected`, a MEANING change (revision 2): the
  corruption list narrowed to the driven classes, the live-spine clause
  corrected, and the SR-147 pointer restated as the driven observables.
  SR-147's re-typed, truncated and re-ordered clauses are left to the
  coordinator's follow-up row from F1 and F2.

## 7. Found, not fixed (for the coordinator to file or dismiss)

- **F1. The spine branch drops a cell past its header in silence.** A
  `system-requirements.csv` row `SR-001,Adder,Accepted,a stray cell past the
  header` under a 3-column header converts with `findings: []`, and the stray
  cell is not in the TOML (`D:/rt1082/probe.py`, probe A). The off-spine
  branch reports the same input as a LOSSY finding (M3). The spine branch
  reads through `csv.DictReader`, which files the cell under its `None` key,
  and both the emitter and the oracle walk the header. The fix of section 2
  writes on no finding, so this loss is still written. That is outside the
  Done-when, which is about loss the run finds.
- **F2. The comparison does not refuse a re-typed value.** An integer cell
  re-emitted as a string (`phase = 3` to `phase = "3"`) and a reference array
  re-emitted as a joined string (`sn_refs = "SN-001;SN-002"`) each compare
  clean, because both sides are compared as cell text through
  `value_to_cell` (probe B; a truncated value is refused). SR-147's
  acceptance criterion and TC-159's method both say a re-typed value is
  refused. LLR-165 does not say it. No test drives either the re-typed or the
  truncated class.
- **F3. An earlier-shape row with a `provider` and no `owner` cell loses its
  provider and gains no owner.** One with neither an owner nor a far side
  also gains no channel (probe C). This is outside the coverage bound: the
  earlier shape's template declared `owner` on every row
  (`088a6ccad^:project-trajectory/registries/interfaces.template.toml`).
  Recorded only.

## 8. Decisions for the coordinator

- **D1. The new kind is "a `channel` key and any of the four retired keys".**
  `contract` stays outside the retired set, as today.
- **D2. The kept-channel report line** is `<id>: channel '<value>' kept from
  the row, none seeded — move `consumers` to `requestors` where the far side
  puts information INTO the owner`. It keeps the seeded line's far-side
  reminder, because the converter makes that call for neither kind. The
  alternative is to end the line at "none seeded".
- **D3. The example row's exception holds for the new kind.** The `-000`
  skip comes before any kind is judged. LLR-531's "the example row excepted"
  covers both rewritten kinds, and the mixed test's example row pins it.
- **D4. No-write keys on any finding** (every `LOSSY` line, the run's exit
  1), not on the comparison's findings alone. A writing run writes exactly
  when it would exit 0.
- **D5. The output is unchanged on a refused writing run.** The per-registry
  lines still print and no "nothing written" line is added. The RESYNC entry
  says what they mean.
- **D6. The off-spine registries are in the same all-or-nothing set**, and
  the lossy test drives both directions.
- **D7. TC-159's inherited corruption list is kept as written**, and F2 is
  filed. The alternative is to narrow the list now to the classes the tests
  drive (a dropped row, a dropped field, a changed prose value, a changed
  integer, a reference lost from a list). That would be a meaning change owed
  to TC-159's sitting, and it would leave "Satisfies SR-147
  AcceptanceCriteria" claiming the re-typed half F2 shows unmet. *(Ruled:
  the alternative. See "Coordinator's rulings" and section 4, revision 2.)*
- **D8. IF-103's contract body gains the one write-order sentence**
  (section 2). IF-103 is `Drafted`, and the generated interface reference
  regenerates. The alternative is to leave the contract silent on the write
  order.
- **D9. TC-159's new tests rely on the module's tag**, so its `evidence` cell
  stays the module, as with slice 4's command test. TC-629's new test carries
  its own function tag, as its four tests do.
- **D10. LLR-165 gains the one rationale sentence** in section 4. It can be
  dropped for a detail-only amendment.
- **D11. Three smoke items** (4053 to 4056 of 4060), none slow. There is no
  re-stamp unless the membership alone fails smoke after other branches
  land first.
- **D12. Three commits**, the channel fix first. The RESYNC entry is written
  in the first and extended in the second.
- **D13. F1 to F3 are recorded here, not fixed.** F1 and F2 are for the
  coordinator to file. F3 is outside the coverage bound.
