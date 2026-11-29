+++
id = "WI-1082"
title = "The carrier migration keeps a row's own channel beside retired cells, and a run that finds a loss writes nothing"
workstream = "scripts"
specref = ""
sr_refs = ["SR-036", "SR-147"]
needs = []
buildtier = "medium"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1082`, cut from `refactor_again`
at `11b29c30f`, with the commit hooks on, under the plan
[`docs/plans/WI-1082/plan.md`](../../../plans/WI-1082/plan.md) (revision 2).
The coordinator approved revision 1 on 2026-11-28 before any build. D1 to D6
and D8 to D13 were confirmed as proposed. D7 was ruled the alternative:
TC-159's corruption list is narrowed to the classes its tests drive.
Revision 2 records the rulings, and the same rule reaches two more of
TC-159's clauses (section 3). No status moved, no snapshot was taken, and no
id was minted. There is no decisions record: LLR-531, LLR-165 and IF-103's
contract state every choice.

- `a551fd5b4`: the plan (revision 1), with both defects reproduced.
- `f2eba9ad1`: the plan (revision 2), the coordinator's rulings.
- `5d52cef2c`: Done-when 1, the channel fix, with LLR-531, TC-629 and the
  RESYNC entry's first half.
- `d6e7d0383`: Done-when 2, the write order, with LLR-165, TC-159, IF-103's
  contract sentence and the RESYNC entry completed.
- `465ae411f`: this close-out.
- `2bcc840da`: review round 1's fix; `0adeb66e4`: round 1's record.
- The commit after it: round 2's record.

**1. The channel fix (Done-when 1).** The interface-shape migration
(`project-trajectory/scripts/migrate_carrier.py --if-shape`) rewrote a row
carrying a `channel` cell beside one or more retired cells (`provider`,
`req_refs`, `signal`, `signal_note`) as it rewrites a row with no channel. It
added a seeded `channel` beside the row's own, so the rewrite declared the
key twice. The registry's re-read raised `TOMLDecodeError: Cannot overwrite
a value`, and the run died writing nothing, so one such row stopped every
other row's migration, `--check` included (plan, M1 and M2). Such a row now
keeps its own channel and gains no seeded one. Its retired cells are
dropped, and its owner is derived through the same fold as a row with no
channel: the stated provider, else the owner design row's one module, else
left as written and reported. Its report line is `<id>: channel '<value>'
kept from the row, none seeded — move `consumers` to `requestors` where the
far side puts information INTO the owner` (D2). In `_convert_if_block` the
seeded line and seed now sit in one branch, beside the kept line, on
`"channel" in raw`. `_rewrite_if_lines` inserts a channel line only when
given one. A row with no channel and a current-shape row are rewritten byte
for byte as before (the test compares the whole registry with literal text
whose earlier-shape block is the old code's output). The `-000` example row
is skipped before any kind is judged, so the exception holds for the new
kind (D3). C901: `_convert_if_block` 4 -> 5, under the limit of 10.

**2. The write order (Done-when 2).** The default converting mode wrote each
converted registry beside its source as it went. So a writing run that found
a loss exited 1 with every converted file already on disk, the lossy one
included: a spine duplicate id left a TOML that does not parse (plan, M3).
Now `_emit` queues each conversion and prints its line at the same moment as
before. `convert` keeps one queue across the need markdown, the three spine
CSVs and the eight off-spine paths, so the off-spine registries are in the
same all-or-nothing set (D6). The new sibling `_write_if_clean` writes the
queue, in conversion order and with the same call, only when the caller asks
for a write and the whole run raised no finding: any `LOSSY` line, so a run
writes exactly when it would exit 0 (D4). These are unchanged: the findings
and their order, the `REFUSED` line, the per-registry lines (printed on a
refused run as under `--check`, D5), the exit code, and a clean run's files,
order and bytes. IF-103's contract body (the module docstring, `Drafted`)
gains one sentence: "A writing run of the default arm converts and compares
every registry before it writes any, and writes none of them when a cell
does not survive." (D8). `docs/interface-reference.md` was regenerated.
`convert` stays at cognitive 21 (its baseline) and C901 4.

**Red first**, each before its code:

- The mixed-registry test (Done-when 1): `E tomllib.TOMLDecodeError: Cannot
  overwrite a value (at line 19, column 17)`, `1 failed in 0.50s`.
- The write-order tests (Done-when 2), `2 failed, 1 passed, 38 deselected in
  4.26s`:
  - the lossy test: `AssertionError: a spine registry losing a cell beside a
    clean off-spine one` / `Left contains 2 more items, first extra item:
    'open-items.toml'`;
  - the flipped command assertion: `AssertionError: a writing run that finds
    a loss wrote its file`;
  - the clean-run guard passed, as a guard of "as today" should.
- After each fix the module ran green: `39 passed in 8.45s`, then `41 passed
  in 14.43s`.
- **Breakage runs** (a scratch runner outside the repository: byte-exact
  replace, the module's bytecode cleared, one test by node id, restored in
  the same process). Each gave `1 failed`, and the three nodes ran `3 passed
  in 0.64s` restored:

| Breakage | Test that caught it | Failing assertion |
|---|---|---|
| the written paths reported out of conversion order | the clean-run test | `assert ['docs/requir...r-needs.toml'] == ['docs/requir...n-items.toml']` |
| the off-spine conversions never queued | the clean-run test | `assert ['docs/requir...t-cases.toml'] == ['docs/requir...n-items.toml']` |
| the write keyed on the spine's findings alone | the lossy test | `a clean spine registry beside an off-spine one losing a cell` / `assert ['open-items....rements.toml'] == []` |
| a kept channel seeded beside the row's own again | the mixed-registry test | `tomllib.TOMLDecodeError: Cannot overwrite a value (at line 19, column 17)` |

**The tests** (all in `tests/test_migrate_carrier.py`, in process, so none
is in `SLOW_MODULES`; three new smoke items, D11):

- `test_the_if_shape_converter_keeps_a_rows_own_channel_and_migrates_a_registry_mixing_the_three_kinds`
  (`Implements: TC-629`). The fixture holds an example row carrying a
  channel and a retired cell, a row with no channel, three rows carrying a
  channel beside retired cells (a provider whose seed would be `file`, kept
  `call`; a design-row owner with `req_refs` and a two-line `signal_note`,
  kept `stdout`; an underivable owner, kept `env`), and a current-shape row.
  The test asserts the whole rewrite byte for byte, the read-back, the full
  report list and a second run rewriting nothing.
- `test_a_writing_run_that_finds_a_loss_writes_no_registry_it_converts`
  (the module's TC-159 tag). It covers a spine duplicate id beside a clean
  off-spine registry, and the reverse. In each, the writing run and `--check`
  both exit 1 with identical output and error streams, no `.toml` is left
  anywhere, and each source's bytes are unchanged.
- `test_a_writing_run_that_finds_no_loss_writes_every_registry_it_converts`
  (the module tag). It uses the need markdown, three spine CSVs and two
  off-spine CSVs: no finding, the six paths written in conversion order,
  each file's bytes literal, each re-read.
- `test_the_command_names_each_lost_cell_exits_1_and_its_check_mode_writes_nothing`:
  its last assertion is flipped to `not dest.exists()`, and its docstring
  ends "writing nothing".

**3. The rows (Done-when 3)**, each `Accepted`, amended in text only. The
full texts and the clause accounting are in the plan's section 4.

- **LLR-531** (`detail`). Its scope gains the new kind ("carry a channel
  cell beside one or more retired cells"). The rewrite is said of "each row
  of the first two kinds, the example row excepted". The seeded channel is
  said of the first kind, and "A row of the second kind keeps its own channel
  and gains no seeded one" is added. The report gains "each kept channel is
  named too, with its value". Every other clause is kept verbatim. There were
  no code names to scrub.
- **TC-629** (`method`, `expected`). One sentence is appended to each,
  stating the mixed registry. Its `evidence` was regenerated with the new
  test's node, a traced cell.
- **LLR-165** (`detail`, `rationale`). The detail gains "A writing run, too,
  converts and compares in memory every registry it converts, the spine tiers
  and the off-spine registries alike, before it writes any: when any cell of
  any of them does not survive the round trip it writes none of them, and
  when every cell survives it writes each converted registry beside its
  source." Its command sentence ends "exits 1, having written nothing" where
  it said "the converted files already written beside their sources, so the
  check mode is the run that proves a conversion before anything is
  written". The rationale gains one sentence (D10).
- **TC-159** (`method`, `expected`), a **MEANING change** under the
  coordinator's D7 ruling, each driven clause confirmed by test name in the
  plan's section 4:
  - the corruption list is narrowed to the classes a test it names drives
    and the detector refuses: a dropped row, a dropped field, a changed
    prose value, a changed integer value, and a reference lost from a ref
    list. "A truncated value" and "a re-typed value" are cut: no test drives
    either, and a re-typed value compares clean (F2). "A mangled ref list"
    is narrowed, since a ref list joined into a string compares clean (F2);
  - the builder applied the same rule to two more clauses, for the
    coordinator to confirm at review. "It converts the live spine ... for
    every row of every tier" converts nothing, because the live repository
    holds no legacy source, so the round trip is now driven on a tree
    holding every tier. "Satisfies SR-147 AcceptanceCriteria" claimed the
    criterion's re-typed half, so it is restated as the observables the
    tests drive;
  - the code names "tomllib" and "the carrier-converter suite" are
    scrubbed;
  - the lossy and clean writing runs are added.

**4. The RESYNC entry (Done-when 4).** `project-trajectory/RESYNC_PACK.md`,
"The carrier migration keeps a row's own channel beside retired cells, and a
converting run that finds a loss writes nothing [since 11b29c30f]". An
adopter who stopped on the duplicate-key error re-runs `--if-shape --check`,
then the write, and confirms each kept channel. An adopter who kept a lossy
write restores each named registry's source and fixes the rows the findings
name. They then move aside every `.toml` the rerun will rewrite, listed by
the per-registry lines a `--check` run prints (round 1's fix, below),
convert again until `round-trip clean.`, and diff each new file against its
kept copy to carry later edits across. The entry notes that the earlier
carrier entry's "the write path refuses a lossy conversion" was true only of
the exit code until now.

**Deviations from the plan.**

- The write sits in a sibling function, `_write_if_clean`, not inline in
  `convert`. The commit hook's cognitive-complexity ratchet refused `convert`
  at 25 over its baseline 21; it stays at 21, with no re-stamp.
- TC-159 follows revision 2, not revision 1 (the coordinator's D7).
- The clean-run guard's order breakage reverses the reported paths, since
  the write order is observable only through them.

**Byte deltas on budgeted files:** none (no budgeted file touched).

**Tests run** (builder rule 5), on `d6e7d0383`'s tree. The modules, run
together: every module loading the migrator
(`tests/test_migrate_carrier.py`, `tests/test_cell_classes.py`,
`tests/test_csv_header.py`, `tests/test_intake_held_act.py`,
`tests/test_llr_trace_cells.py`, `tests/test_old_kit_resync.py`,
`tests/test_policy_one_home.py`, `tests/test_rule_sync.py`,
`tests/test_trace_coherence.py`, `tests/test_trajectory_staged.py`,
`tests/test_gen_cases.py`, `tests/test_spine_carrier.py`), `trace.py
--tests-for`'s `tests/test_assumption_rules.py`, and
`tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
`tests/test_complexity_ratchet.py` and `tests/test_dogfood_sync.py`:
`555 passed, 1 skipped in 986.27s (0:16:26)` (`-n 6`). Also: `trace.py --root . --strict` exit 0 (`Traceability: SN=31 SR=141 LLR=376 TC=453 orphans=0 integrity=0 ... interfaces=239 interface-findings=0 ...`);
`check_trajectory.py --root . --strict` exit 0 (`check_trajectory: clean (1081 work item(s), 952 done (88%), 37 cancelled, graph acyclic).`);
`check_complexity.py --root . --mode enforce` "OK - 167 row(s) over 15,
unchanged from baseline."; `scripts/check_resync.py --root .` "OK, 1 shipped
path(s) changed; entry anchored at 11b29c30f...". `run_menu.py smoke`, on
the close-out tree: exit 0, the smoke tier `4053 passed, 3 skipped, 17 warnings in 184.65s (0:03:04)` (4,056 collected of `max-tests = 4060`, no re-stamp; CPU 820.4 s over cpu-seconds 540 and wall 185.6 s, reported only, on a box shared with sibling builds).

**Found, not fixed** (plan, section 7):

- **F1** (filed by the coordinator): the spine branch drops a cell past its
  header in silence. The off-spine branch reports the same input as `LOSSY`.
- **F2** (filed by the coordinator, one row with F1): the comparison does
  not refuse a re-typed value, either an integer re-emitted as a string or a
  ref array joined into a string. SR-147's acceptance criterion says it
  does. That row restores TC-159's list with tests for the re-typed and
  truncated classes.
- **F3** (recorded only, outside the coverage bound): an earlier-shape row
  with a `provider` and no `owner` cell loses its provider and gains no
  owner.

**Acts owed to automated adjudication**, each an amended `Accepted` row:

- **LLR-531** `detail`.
- **TC-629** `method` and `expected` (its `evidence` was regenerated, a
  traced cell that owes no act).
- **LLR-165** `detail` and `rationale`.
- **TC-159** `method` and `expected`, a **MEANING change**: the corruption
  list narrowed to the driven classes, the live-spine round trip moved to a
  tree holding every tier, and the SR-147 pointer restated as the driven
  observables.

SR-147's re-typed and truncated clauses (and its re-ordered clause, also
undriven) are left to the follow-up row the coordinator files from F1 and
F2. No routed traced change was made to an `Accepted` row.

**Review round 1** (`11b29c30f..465ae411f`): Gemini Hydrogen APPROVE,
findings=0. OpenAI Sol CHANGES-REQUESTED, one MAJOR, which the coordinator
adopted as worded, at its severity: "project-trajectory/RESYNC_PACK.md:13054–13063
-> Recovery backs up only registries named by LOSSY findings, but the
prescribed global conversion overwrites every destination whose legacy
source remains. Later edits in clean registries are therefore overwritten
without the backup or reconciliation these steps provide for lossy ones. ->
Before rerunning, preserve every existing destination the converter will
rewrite, then reconcile later edits for each."

The coordinator's ruling: the recovery must keep and reconcile every `.toml`
the converting rerun will rewrite, that is, each registry whose `.md` or
`.csv` source is beside it or is brought back. Fixed in `2bcc840da`, which
reworked the entry's steps 1 to 5 and changed nothing else:

1. The named registries' sources come back.
2. Their named rows are fixed.
3. Every registry the rerun will rewrite is listed from the `<source> ->
   <file>` lines a `--check` run prints, and each listed file is moved
   aside. The converter converts exactly the registries whose source file
   exists: each of its three walks skips an absent source, and each
   conversion prints its line in both modes.
4. The rerun is taken clean.
5. Each new file is diffed against its kept copy, and later edits are
   carried across before the sources are removed again.

After the fix, `check_resync.py` reported "OK, 1 shipped path(s) changed;
entry anchored at 11b29c30f...", `check_docs.py` reported no broken link,
and the six modules reading the pack (`tests/test_resync_pack.py`,
`tests/test_check_resync.py`, `tests/test_kit_path_invariant.py`,
`tests/test_generated_newlines.py`, `tests/test_held_rung_doctrine.py`,
`tests/test_migrate_carrier.py`) ran `96 passed in 56.84s`.

**Review round 2** (narrow, over `465ae411f..0adeb66e4`, round 1's finding
and the coordinator's ruling prepended): OpenAI Sol `VERDICT: APPROVE
findings=0`; Gemini Hydrogen `VERDICT: APPROVE findings=0`.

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

- [x] A row carrying a channel cell and one or more retired cells is
      rewritten with its own channel only: its retired cells dropped, its
      owner derived as for a row with no channel, no seeded channel added,
      every other cell and the registry's comments and row order kept, and
      the row named in the report with the channel it kept. The rewritten
      registry reads back without error, and a registry mixing all three
      row kinds (no channel, a channel with retired cells, the current
      shape) migrates every row, red first against today's duplicate key.
- [x] A writing run of the default converting mode whose in-memory
      comparison finds a loss in any registry it converts writes none of
      them, and its findings and exit code are unchanged; a run that finds
      none writes every converted registry as today. Red first: today's
      run leaves the lossy file written.
- [x] LLR-531 and LLR-165 state the new behaviour, amended in text only
      under the row rules, every clause they state kept unless the code no
      longer enforces it; TC-629 and TC-159 state the new cases and name
      their tests. Every act owed is listed for automated adjudication.
- [x] A RESYNC entry tells an adopter who stopped on the duplicate-key
      error, or kept a lossy write, what to run now.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
