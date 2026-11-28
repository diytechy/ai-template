# WI-1078 plan, revision 1: the assumption gate names each absent registry it would read

**Branch:** `maint/wi-1078`, in the worktree `D:/ai-template-wt-wi1078`, cut
from `refactor_again` at `8c534943e`. `planmode = "single"`: this commit
carries the plan alone, and nothing else changes until the coordinator's
go-ahead.

Read in full: the spec `docs/work/queued/WI-1078-assumption-gate-absent.md`;
its scope critique `docs/reviews/2026-11-28-scope-critiques/WI-1078.md`;
WI-1075's closed spec (its Deliverable's "Found, not fixed") and its plan;
WI-1077's spec (the sibling's census overlap). Code read:
`check_assumption_gate.py` whole; `trace.load_registries`;
`record_observation.evidence_inputs`; `kitlib/observation.read_files`;
`spine_carrier.resolve` and `load`; in `assumption_rules.py` the rule each
step calls (`reach_gaps`, `boundary_gate_findings`, `held_until_agreed`,
`crossing_gate_findings`, `interface_form_gate_findings`, `if_reached_srs`,
`accepted_risk_state`, `release_gate_findings`);
`arch_interfaces.contract_homes`; `arch_inputs.implements_index`;
`baseline_snapshot.risk_acceptance_view`; `check.py`'s gate command. Rows
read: SR-006, SR-205, SR-206, SR-212; LLR-242, LLR-243, LLR-244, LLR-516;
IF-230, IF-144; every test case naming one of them (TC-237, TC-238, TC-239,
TC-466, TC-501, TC-564, TC-613). Tests read: both census modules,
`test_assumption_gate.py` (fixtures and TC-237's cases),
`test_check_harness.py`'s step-plan pin, `conftest.py` (`SLOW_MODULES`).

## Ids

TC-639 only (section 5). LLR-539 to LLR-541 and TC-640, TC-641 stay
unminted. No SR, IF, DA, SUR or WI id.

## Measured (this branch's base, `8c534943e`)

Every run with this worktree's Python 3.11, each tree a fresh directory under
`D:/rt1078` (outside any repository, git discovery fenced there), the gate
script run as a process; the scaffold by `bootstrap.py --dest`. The code is
unchanged between `5fc138f56` (where the spec read it) and this base:
`git diff --stat 5fc138f56 8c534943e -- project-trajectory tests` is empty.

- **Empty tree, today:** each of the four steps prints one line,
  `<step>: 0 finding(s), the assumption gate is off ([checks]
  assumption_gate), so none fails`, and exits 0. No registry is named.
- **The enabled partial tree, today** (the census's advisory tree, a needs
  file, a frame declaring one crossing and one requirement neither
  coincident nor citing an assumption, no assumptions registry, plus
  `[checks] assumption_gate = true`): `assumption-gate` prints `FAIL: SR
  SR-001 cites no assumption in DA-Refs and records no Coincident waiver:
  the gate asks every requirement for the argument that carries it to its
  needs` then `assumption-gate: 1 finding(s), the assumption gate is on`, and
  exits 1; the other three steps exit 0 with their summary line alone. With
  the setting removed, the same finding prints as `ADVISORY:` and the step
  exits 0.
- **A tree holding every registry as an empty file** (and the observation
  directory): each step prints its summary line alone. So does the same tree
  with the needs file as an empty `stakeholder-needs.md` and the
  requirements as an empty `system-requirements.csv`: neither carrier is
  refused when empty.
- **A fresh scaffold** holds all seven registry files (blank forms) and no
  `docs/test/observations/`; each step prints its summary line alone.
- **This repository** (gate on) holds every registry and the observation
  directory; each step prints `<step>: 0 finding(s), the assumption gate is
  on` and exits 0.

<!-- fig: cmd="python -I D:/rt1078/proto.py <scripts> D:/rt1078/empty D:/rt1078/partial D:/rt1078/full D:/rt1078/scaffold <worktree> (scratch, outside the repository: section 1's detection over each tree)" rev=8c534943e -->
**A prototype of section 1's detection names**, per step (assumption-gate,
crossing-allocation, interface-allocation, assumption-evidence): on the
empty tree 4, 3, 4 and 5 registries; on the partial tree 1, 1, 3 and 3; on
the tree of empty files, with either carrier set, none; on the fresh
scaffold 0, 0, 0 and 1 (the observation directory); on this repository
none.

<!-- fig: cmd="python -m pytest -m smoke --collect-only -q -p no:cacheprovider (repository root)" rev=8c534943e -->
**The smoke tier collects 4,023** of 8,731 tests, against `max-tests =
4060`.

<!-- fig: cmd="check_complexity.census(Path('.'), ['project-trajectory/scripts/check_assumption_gate.py']), called in process" rev=8c534943e -->
**`main` scores cognitive 8** (threshold 15), 27 source lines; the module is
184 lines (size threshold 1,000).

## 1. The table (Done-when 1)

The command loads every registry once (`trace.load_registries`), then
`step_findings` hands each step's rule the rows it reads. Read from the
arguments each rule takes:

| Step | Rule call (rows passed) | Registries (files) |
|---|---|---|
| `assumption-gate` | `reach_gaps(das, srs, sn_needs, stks, exts, bifs, surs)`, `boundary_gate_findings(srs, das, surs, reach, bool(bifs))`; with the gate off, `_fold_reach_caused` adds `stks` | the needs file (needs and stakeholders), the requirements, the frame (entities and crossings), the assumptions registry (assumptions and surrogates) |
| `crossing-allocation` | `crossing_gate_findings(srs, das, bifs)` | the requirements, the frame (crossings), the assumptions registry (assumptions) |
| `interface-allocation` | `interface_form_gate_findings(srs, ifs, llrs, homes, index, tcs)` | the requirements, the design rows, the test cases, the interface registry |
| `assumption-evidence` | `evidence_inputs(root, das, bifs, framed=True)`, `accepted_risk_state(da, view, sn_needs, tcs, records)`, `release_gate_findings(das, srs, risks)` | the needs file (needs), the requirements, the test cases, the assumptions registry (assumptions), the observation records |

**One correction to the spec's table.** `assumption-evidence` does not read
the frame. It passes the crossings to `evidence_inputs`, but with
`framed=True`, which overrides them (`tier = bool((bool(bifs) if framed is
None else framed) and das)`); no other call it makes takes them, as
`_evidence_findings`' docstring says ("SR-206 exempts no project from the
release gate"). Naming an absent frame there would name an input whose
absence changes nothing. Every other cell of the spec's table is confirmed.

**What counts as one input.** The unit named is the file, because "the tree
lacks" a file, not a tier: the needs file is one input (its two tiers live in
one file, both absent together), as are the frame (three tiers) and the
assumptions registry (two). The observation records are one input, their
directory (`kitlib.observation.OBSERVATIONS_DIR`, read whole by
`read_files`, `{}` when the directory does not exist). Two things a step
reads are not registries and are not named:

- the **acceptance acts** `assumption-evidence` reads per accepted risk
  (`risk_acceptance_view`, from history): read only for an assumption that
  records an accepted risk, and an unreadable or missing act already says so
  in the finding it causes (LLR-243: "the reading's reason alone");
- the **source scan** `interface-allocation` reads (`contract_homes`,
  `implements_index`): its absence is not read as empty, it switches the
  reach to the owner-component placement LLR-244 states.

The test cases are named for `interface-allocation` in both reach modes,
though its rule consults them only where no source is scanned: the per-step
set stays static, as the spec's table states it (D1).

**How absence is detected, and which states the naming covers.**

- **Absent** (named): no file of the registry exists under any carrier its
  tiers are read from, judged by the carrier's own resolution
  (`spine_carrier.resolve`), never by a literal `.toml` existence test (the
  trap `load_registries`' comment names: a markdown needs file read as
  absent). The carriers: `.toml` or `.csv` for each file registry; for the
  needs file `.toml` or `.md` (its needs) and `.toml` or `.csv` (its
  stakeholders), absent only when none of the three exists. The observation
  records: their directory does not exist.
- **Present but empty** (not named): a file holding no row, or only the
  template's `-000` examples (a fresh scaffold's blank forms), or an
  observation directory holding no record. It is the project's own stated
  state, read as it stands; "a tree holding every registry a step reads
  prints as today" covers it (D2).
- **Unreadable** (unchanged, not this row's): a carrier that does not parse,
  or one with an explicit empty cell or an undeclared key, already refuses
  the whole run inside `load_registries`, naming the file (`SystemExit`),
  before any step judges; an unreadable needs file the same
  (`draft_ids_or_refuse`). An observation record that does not parse is
  left out by `read_records`, which the traceability check reports. Noted,
  not changed: `load_registries` loads registries a step does not read, so
  an unreadable interface registry refuses the `assumption-gate` step too.

The detection runs after the load, so a refused run prints nothing new.

**Coverage bound (Done-when 3).** The shipped steps, on the trees the kit
produces or supports (PROCESS.md section 6, "Review threat model"): the
fresh scaffold, the empty tree, partial trees, either supported carrier of
each registry. A file created or removed between the load and the
detection is a contrived ordering no workflow produces, and is out of scope.

## 2. The output (Done-when 1 and 2)

One line, printed **immediately before the summary line** and only when the
tree lacks at least one registry the step reads:

    <step>: absent, read as empty: <name>, <name>, ...

- Each name is the root-relative path with forward slashes: the `.toml`
  spelling for an absent file registry (the carrier the scaffold writes), and
  `docs/test/observations/` for the records' directory.
- One fixed order across the four steps, each naming the subset it reads:
  the spine tiers in spine order, then the off-spine registries, then the
  records: `docs/requirements/stakeholder-needs.toml`,
  `docs/requirements/system-requirements.toml`,
  `docs/requirements/low-level-requirements.toml`,
  `docs/test/test-cases.toml`, `docs/requirements/external.toml`,
  `docs/requirements/assumptions.toml`,
  `docs/requirements/interfaces.toml`, `docs/test/observations/`.
- The line carries no label (`FAIL:`, `ADVISORY:`) and is not a finding: it
  is not counted in the summary, never folded, never reaches the exit code.
- Before the summary line, not after: LLR-242 (Accepted) says each run ends
  "on a summary line naming the step", which stays true, the findings block
  stays first as today, and a reader that takes the last line as the summary
  still does. A separate line rather than a clause added to the summary
  keeps the summary byte-identical on every tree.

On the empty tree the four lines are:

    assumption-gate: absent, read as empty: docs/requirements/stakeholder-needs.toml, docs/requirements/system-requirements.toml, docs/requirements/external.toml, docs/requirements/assumptions.toml
    crossing-allocation: absent, read as empty: docs/requirements/system-requirements.toml, docs/requirements/external.toml, docs/requirements/assumptions.toml
    interface-allocation: absent, read as empty: docs/requirements/system-requirements.toml, docs/requirements/low-level-requirements.toml, docs/test/test-cases.toml, docs/requirements/interfaces.toml
    assumption-evidence: absent, read as empty: docs/requirements/stakeholder-needs.toml, docs/requirements/system-requirements.toml, docs/test/test-cases.toml, docs/requirements/assumptions.toml, docs/test/observations/

each followed by the step's summary line as today.

**A tree holding every registry a step reads prints as today, byte for
byte**: the new code prints only when the absent list is non-empty, and
touches no other print. This repository and the fresh scaffold's first
three steps are such trees (measured above); the scaffold's
`assumption-evidence` gains the one line naming `docs/test/observations/`
until a first record is written (D3).

**The code.** In `check_assumption_gate.py`, beside `STEPS`: one table of the
eight inputs in the order above (each a root-relative name and the carrier
suffixes its tiers are read under, `None` for the directory), one map from
each step to the inputs it reads, and `absent_inputs(root, step)` returning
the names the tree lacks. `main` gains two lines before the summary print.
The module docstring gains the paragraph stating what a step names, and its
`Contract IF-230` body the line (the generated
`docs/interface-reference.md` follows at `--regen`). About 40 lines; `main`
goes to cognitive 9. The step-to-input map restates which rows
`step_findings` passes, a second statement of one fact: the alternative,
threading presence through `trace.load_registries`' `Registries`, widens the
change into a loader every checker shares, so the map stays local, and the
census and the unit module pin it against this plan's table, stated
independently in the tests (D1).

## 3. The partial-tree rule (Done-when 2)

From `main` at this base: `findings = step_findings(root, args.step, reg)`;
the label is `"FAIL" if enabled else "ADVISORY"`; the fold reads `findings`
and `reg`; the summary counts `len(findings)`; the exit is `1 if enabled and
findings else 0`. The naming is computed by `absent_inputs` from the file
system alone, after `reg` is loaded: it reads no row, takes neither `reg` nor
`findings`, and its result reaches one `print`. So on every tree each finding,
its label, the fold, the count and the exit code are what they are today;
the one new line is the whole difference, and on a tree holding none of a
step's registries every step's rule returns nothing (no frame, no
requirement, no assumption), so the step exits 0 with no failure label with
the gate off or on.

**The enabled-gate case the census drives** (a failure kept): the census's
existing advisory tree for the gate (a needs file, a frame declaring
crossing `B-01`, requirement `SR-001` neither coincident nor citing an
assumption, no assumptions registry) with `docs/process.toml` setting the
gate on. Expected, exit 1, exactly:

    FAIL: SR SR-001 cites no assumption in DA-Refs and records no Coincident waiver: the gate asks every requirement for the argument that carries it to its needs
    assumption-gate: absent, read as empty: docs/requirements/assumptions.toml
    assumption-gate: 1 finding(s), the assumption gate is on

**The advisory case with the gate off**, the same tree with no setting, exit
0, exactly:

    ADVISORY: SR SR-001 cites no assumption in DA-Refs and records no Coincident waiver: the gate asks every requirement for the argument that carries it to its needs
    assumption-gate: absent, read as empty: docs/requirements/assumptions.toml
    assumption-gate: 1 finding(s), the assumption gate is off ([checks] assumption_gate), so none fails

Lines one and three of each are today's output, byte for byte (measured).

## 4. The census (Done-when 4)

Edits confined to the assumption gate's lines, so WI-1077's census edits
(its failure-label set and the traceability check's entries) merge cleanly;
no shared census machinery changes:

- `tests/test_checker_census.py`: the gate's `STEPS` tuple (used only by its
  `ABSENT` entry) becomes a map from each step to the names it reads, in the
  output order, and the gate's `ABSENT` entry pins, per step, the phrase
  `<step>: absent, read as empty: <its names>`, the whole list section 2
  gives. **Red first**: today's empty-tree output prints no such phrase, so
  `test_an_absent_optional_input_exits_zero_and_is_named[check_assumption_gate]`
  fails on its first run (`assumption-gate`).
- `tests/test_checker_census_driven.py`: one new function, placed after the
  advisory test (not at the end of the file), using only names the module
  already imports (no import-line edit):
  `test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict`
  runs section 3's two cases as processes and asserts each run's exit code
  and its lines exactly. **Red first**: today each run lacks the naming line.
  The verdict half (exit 1 and the failure line with the gate on, exit 0
  and the advisory with it off) is green before and after by design: it pins
  what must not change.

The census's existing advisory case for the gate stays green: its run now
also prints the naming line, which carries no failure label.

## 5. The rows (Done-when 5)

Searched the registries for every row stating the gate's output: LLR-242,
LLR-243, LLR-244, IF-230 and TC-237, TC-238, TC-239, TC-466, TC-501,
TC-564, TC-613. Only IF-230 states the output's lines.

**No `Accepted` row is amended.**

- **LLR-242** ("reports nothing when the project declares no frame"; "each
  run ending on a summary line naming the step") stays true: the naming line
  sits before the summary line, and "reports nothing" already means no
  finding, since today's run with no frame prints its summary line. **TC-237**
  ("With no frame file the step reports nothing even with the setting on")
  likewise; its test asserts no `FAIL:` or `ADVISORY:` line, still green (D5).
- **LLR-243**, **LLR-244** and the other test cases state findings and exit
  codes, not lines; all unchanged and true.
- **LLR-516** needs no change: on the tree holding none of the gate's
  inputs each step exits 0, prints a line naming what it found absent and no
  failure label, which is its absent-input part. **TC-613** needs no change:
  the census's phrase edit is within "prints its checker's line naming what
  is absent", and the new driven function carries its own tag (TC-639).

**IF-230 (`Drafted`) rewritten**, `data` and `notes`; `rationale`, owner,
consumers, channel, version and status unchanged. Rule 1 scrubs the two
command-line flags from `data` and the policy key from `notes`; the printed
labels `FAIL:` and `ADVISORY:` stay, as the tokens that cross the seam (as
IF-144's `data` names its severities) (D5). Every clause it keeps is still
enforced and driven: the setting by TC-237's policy-file case, the labels,
summary and exit codes by TC-237, TC-238 and TC-239, the optional root, the
naming and "writes nothing" by TC-639.

> **data**: the step's name (assumption-gate, crossing-allocation,
> interface-allocation or assumption-evidence) and, optionally, the project
> root: FAIL: or ADVISORY: lines, then, when the tree lacks a registry the
> step reads, one line naming each such registry, then a summary line naming
> the step; 1 when the gate is on and a finding stands, else 0
>
> **notes**: The gate's setting is the policy file's assumption-gate dial,
> an absent or unreadable one reading off, so a project that never opts in
> sees advisories and never a failure. The registries a step reads, in the
> order its line names them: assumption-gate, the needs file, the
> requirements, the frame and the assumptions registry; crossing-allocation,
> the requirements, the frame and the assumptions registry;
> interface-allocation, the requirements, the design rows, the test cases
> and the interface registry; assumption-evidence, the needs file, the
> requirements, the test cases, the assumptions registry and the observation
> records. A registry is lacking when no file of it exists under any carrier
> it is read from, and the observation records when their directory does not
> exist; one present but holding no row is not named. That line is no
> finding: the summary line does not count it and it never sets the exit
> code. It writes nothing.

**TC-639 (new, `Drafted`)**, verifying LLR-242 (the kept failure: a frame
with no assumptions registry fails a requirement not recorded coincident)
and IF-230 (the naming, the order, the carriers, "no finding", "writes
nothing", the optional root). The link to the `Accepted` LLR-242 lives on the
new row, so no routed change is made to an `Accepted` row. Rule 3: every
clause below is stated by IF-230 or LLR-242; no clause exceeds them.

> **verifies**: LLR-242, IF-230. **level**: Integration. **tier**: Full
> (its driven case runs in the slow tier). **automated**: Yes. **phase**: 6.
>
> **method**: Run each of the assumption gate's four steps in process on a
> project tree holding none of the registries it reads, once with the gate
> off and the project root left to its default and once with the gate on;
> then, for each registry a step reads, on a tree holding every other
> registry that step reads and none it does not read; then on a tree holding
> every registry the step reads, each present but holding no row, with the
> needs file under its markdown carrier and the requirements under their
> comma-separated carrier. Run the assumption-gate step as a process on a
> tree holding the needs file, a frame declaring one crossing and one
> requirement neither recorded coincident nor citing an assumption, with no
> assumptions registry, first with the gate off and then with it on.
>
> **expected**: On the tree holding none, each step exits 0 with the gate
> off and on, prints before its summary line one line naming every registry
> it reads in the order the interface row gives, prints no failure label,
> counts no finding, and leaves the tree's files as they were; with one
> registry lacking, the line names that registry alone; with every registry
> present, the step prints its summary line alone. The assumption-gate step
> prints the requirement's finding as an advisory and exits 0 with the gate
> off, and as a failure line exiting 1 with the gate on; each run prints the
> line naming the assumptions registry alone between the finding and a
> summary line counting one finding, and no other line.
>
> **evidence** (as the tags generate it):
> `tests/test_assumption_gate_absent.py;
> tests/test_checker_census_driven.py::test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict`

No new design row (D6): the naming is the command's output contract, which
IF-230 states, and LLR-516 already holds the absent-input part for every
checker.

## 6. The tests

Red first throughout; module, tier, Done-when:

- `tests/test_assumption_gate_absent.py` (new, in process through
  `load_script`, `Implements: TC-639`; smoke):
  - `test_each_step_names_every_registry_it_reads_on_a_tree_holding_none`:
    each step, gate off (root left to its default, the working directory
    changed to the tree) and on: exit 0, stdout exactly the naming line
    (section 2's list) and the summary line, no failure label, the tree's
    file list unchanged. Done-when 1 and 2. Red today.
  - `test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other`:
    each step, each input it reads in turn left out of a tree holding the
    step's other inputs and none it does not read: the line names exactly
    that input. Done-when 1. Red today.
  - `test_a_tree_holding_every_registry_a_step_reads_prints_the_summary_alone`:
    each step on a tree holding its inputs as empty files (and the
    directory), the needs file as `.md` and the requirements as `.csv`:
    stdout is exactly the summary line. Done-when 1 ("prints as today").
    Green today by design; red against a literal-suffix detection, the
    mutation it guards.
- `tests/test_checker_census.py` (smoke, in process; the table only): the
  gate's `ABSENT` phrases. Done-when 4.
- `tests/test_checker_census_driven.py` (already in `SLOW_MODULES`): the
  gate's `ABSENT` runs (red today) and the new verdict function (red today
  on its naming line). Done-when 2 and 4.

`SLOW_MODULES` is unchanged: the new module is in process, about 20 calls to
`main` on tiny trees. Smoke goes from 4,023 to 4,026 of `max-tests = 4060`,
no re-stamp (WI-1077 adds its own).

Run at the build's end: the three modules above and
`test_assumption_gate.py`, `test_assumption_rules.py`,
`test_check_harness.py`, `test_if_owner_component.py` (the ones `trace.py
--tests-for check_assumption_gate` lists), `test_module_size_ratchet.py`
(it names the script), `test_import_layers.py`,
`test_complexity_ratchet.py`, `test_dogfood_sync.py`; `trace.py --root .
--strict`, `check_trajectory.py --root . --strict`, `check_docs.py --root
.`, then `run_menu.py smoke` once. `test_bootstrap.py` names the script in a
file list and imports nothing from it; it is not run.

## 7. The RESYNC entry

The shipped script changes, and the output an adopter could parse gains a
line, so `project-trajectory/RESYNC_PACK.md` gains, in section 4:

> ### The assumption gate's steps name each registry they read that the tree lacks [since 8c534943e]
>
> *(Anchored at the preceding commit: the change lands in the commits after
> it.)*
>
> **What changed.** Each step of `scripts/check_assumption_gate.py` run on
> a tree lacking a registry it reads now prints one line, `<step>: absent,
> read as empty: <path>, ...`, immediately before its summary line, naming
> each such registry (and `docs/test/observations/` for the release step's
> records). The line carries no label and is no finding: the `FAIL:` and
> `ADVISORY:` lines, the summary line and the exit code are unchanged, and a
> tree holding every registry a step reads prints exactly as before. A file
> present but holding no row is not named. On a fresh scaffold, which holds
> every registry but no observation records, `assumption-evidence` now
> prints `assumption-evidence: absent, read as empty:
> docs/test/observations/` until a first record is written.
>
> **What to do.** Nothing, unless a script reads the step's output by line
> position or treats every line but the summary as a finding: match the
> `FAIL: ` and `ADVISORY: ` lines and the summary line by their prefixes.
>
> **Kit-owned files — overwrite:** `scripts/check_assumption_gate.py`.
>
> **Project-owned files — edit:** none.

## 8. Order of the build

1. The census phrase, the new driven function and the unit module; run them,
   record the red lines.
2. The code: the input table, the step map, `absent_inputs`, the two lines
   in `main`, the docstring and its contract body; run them green.
3. The rows: IF-230's two cells, TC-639; `trace.py --root . --bump-ids`;
   check the registries parse with `tomllib`; `trunk_step.py --root .
   --regen`, staging what it changes.
4. The RESYNC entry; the runs of section 6; the close-out (Deliverable,
   spec move, `specref`, log fragment).

No decisions record: every choice above is stated by IF-230 as rewritten or
is about conducting the run.

## Decisions to confirm

- **D1. The table**: the spec's, corrected: `assumption-evidence` does not
  read the frame (its `framed=True` override discards the crossings). Each
  file is one input (the needs file's two tiers, the frame's three, the
  assumptions registry's two); the observation records one input, their
  directory. The acceptance acts and the source scan are not registries and
  are not named. The per-step set is static: the test cases are named for
  `interface-allocation` even where a scanned source means its rule does not
  consult them. The step-to-input map in the script restates
  `step_findings`' arguments, pinned by tests stating the table
  independently, rather than threading presence through the shared loader.
- **D2. Absence**: no file under any carrier its tiers are read from,
  judged through the carrier's resolution (the directory, for the records).
  Present but empty (a scaffold's blank form, an empty records directory) is
  not named. Unreadable already refuses the run at load, naming the file,
  and is unchanged.
- **D3. The records directory is named.** Consequence: on every fresh
  scaffold `assumption-evidence` prints one new line until the first record
  (the RESYNC entry says so). The alternative drops the records from the
  naming, against the spec's table.
- **D4. The output**: one unlabelled line, `<step>: absent, read as empty:
  <paths>`, immediately before the summary line; root-relative forward-slash
  paths (the `.toml` spelling for a file registry, a trailing slash for the
  directory); one fixed order (needs, requirements, design rows, test cases,
  frame, assumptions, interfaces, records). Not counted, never folded, no
  exit-code effect.
- **D5. Rows**: IF-230 (`Drafted`) rewritten as in section 5, its flags and
  policy key scrubbed and the printed labels `FAIL:` and `ADVISORY:` kept as
  the seam's tokens. No `Accepted` row amended: LLR-242's "reports nothing"
  and TC-237's are read as "no finding", the summary line printed today being
  the precedent (the alternative amends both to "reports no finding", text
  only, each then owed a re-acceptance). LLR-516 and TC-613 unchanged.
- **D6. One new row, TC-639** (`Drafted`, verifying LLR-242 and IF-230); no
  new design row. The alternative mints LLR-539 under SR-006, beside
  LLR-516, stating the partial-tree naming and constraining IF-230, with
  TC-639 verifying it too: one more row owed a first acceptance.
- **D7. Tests and tiers**: one new in-process module (three tests, smoke),
  the census's gate phrases, one new driven census function; smoke 4,023 to
  4,026; `SLOW_MODULES` unchanged.
- **D8. Census edits** confined to the gate's lines (its step tuple, its
  `ABSENT` entry, one function placed mid-file with no import-line edit); no
  shared census machinery changes.
- **D9. The RESYNC entry** as in section 7.

Acts this plan would owe automated adjudication, if confirmed: a first
acceptance for TC-639 (new) and for IF-230 (rewritten, already `Drafted`);
no amendment to an `Accepted` row and no routed traced change to one.
