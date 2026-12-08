+++
id = "WI-1124"
title = "IF-329 to IF-332 get their contract homes in their owner's files, and LLR-611's rationale names its examples closed"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1123", "WI-1120"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1124`, cut at `439e31199`, from
this spec alone (`planmode = "none"`), with the commit hooks on. No id was
minted, no status moved and no acceptance record was written on the branch;
no interface row changed, and no design row's text but LLR-611's rationale.
There is no decisions record.

- `8b744ce33`: the four contract blocks, the RESYNC entry, the regenerated
  views.
- `0abbd37f8`: LLR-611's rationale, the regenerated views.
- The commit after it: this close-out (the Deliverable, the move, the log
  fragment).

**Done-when 1: the four contract homes.** Each body is its interface row's
`data` text, word for word and line for line, so the cell writer had nothing
to write (`trace.py --root . --regen-forms`: `trace: every form cell is
current`; the registry is untouched). Each was checked clause by clause
against the code at `439e31199`; no clause needed cutting and no row needed
changing. A short paragraph after each body names the calls that keep it.

- **IF-329**, the canary list, in `project-trajectory/scripts/iterate_checks.py`
  (CMP-007), its docstring's new line `Contracts: IF-329`. Body: "the canary
  list: UTF-8 text, one test node identifier per line, a hash mark opening a
  comment and blank lines ignored; each identifier once, from one entry up
  to the declared inclusive cap". Code: `read_canary` reads the list as
  UTF-8, one entry per line, cutting each line at its first `#` and dropping
  what is then blank; `validate_canary` refuses an absent list, one holding
  no entry, an entry listed twice and more entries than the declared cap
  (`len(nodes) > config.canary_max`, so a list at the cap passes), and, with
  a change selector, an entry that is not `<file>::<test>` or names no test
  its file defines. The landing step reads the list through the same
  `read_canary`.
- **IF-330**, the landing record, in `project-trajectory/scripts/kitlib/landing.py`
  (CMP-007), its docstring's new line `Contracts: IF-330, IF-331, IF-332`.
  Body: "the landing record: one untracked TOML file in a worktree's own
  version-control directory, holding the work item, the staged tree's object
  identity, the landing suite's name, the run's summary line, its exit status
  of zero, the escape log's location and the time it was written". Code:
  `record_path` names `kit-landing-record.toml` by `git rev-parse
  --git-path`, inside the worktree's own git directory and so untracked;
  `write_record` renders the keys `FIELDS` names as TOML lines: `work_item`,
  `tree` (the staged tree `staged_tree` read before the run), `suite`,
  `summary` (the run's last output line), `exit_status` (the landing step
  writes 0, on a green run only, and `verify_record` refuses any other),
  `escape_log` (`escape_log_path`) and `recorded_at` (`now_utc()` at the
  write).
- **IF-331**, the escape log, in the same file. Body: "the escape log: one
  untracked append-only TOML file in the repository's shared version-control
  directory, one entry per red landing with escapes, each holding the work
  item, the suite, the time, the failing tests, the escaped tests, the
  changed paths, the selected test files, the widening reason or an empty
  one, and the canary list's entries". Code: `escape_log_path` names
  `kit-landing-escapes.toml` under `git rev-parse --git-common-dir`, the
  directory every worktree shares; `append_escape` keeps the file's text and
  adds one `[[escape]]` table, replacing the whole file at once; the landing
  step's `record_escapes` appends one entry for a red run only when an
  escape remains, holding the keys `ESCAPE_FIELDS` names: `work_item`,
  `suite`, `recorded_at`, `failing_tests`, `escapes`, `changed_paths`,
  `selection_files`, `selection_widen` (the widening reason, or "") and
  `canary_nodes` (the canary list's entries); `read_escapes` reads them.
- **IF-332**, the landing module's call seam, in the same file. Body:
  "request: a worktree root, with an expected tree object identity for a
  verification; answer: the landing setting's state, absent, declared with
  the suite's name and shell line, or refused naming the file, the key and
  the cause; the staged tree's identity; the verdict on the worktree's
  landing record, accepted with the record or refused naming the cause; for
  an accepted record, the trailer line its landing commit carries; or, for a
  check run's output, the lines reporting a skipped step". Code: the merge
  slot (`integrate.py`, CMP-008, whose header already carries `Requests:
  IF-091, IF-101, IF-332`) calls `read_landing_suite(root)` (`absent`;
  `declared` with the suite's name and shell line; `invalid` with a refusal
  naming the file, the `[section] key` and the cause), `staged_tree(root)`
  (`git write-tree`), `verify_record(root, tree)` (accepted with the record,
  or refused naming the cause, never raising), `trailer_line(record)` (the
  `Landing-Checks:` line) and `skip_lines(output)` (the output's SKIP lines).

The docstrings are the only change: each module's syntax tree with its
module docstring set aside is identical at `439e31199` and `8b744ce33`. The
iterate step's `--help` takes only its docstring's first paragraph, so no
help text changed; the generated CLI reference gains `Contracts
(interfaces): IF-329` under the iterate step, and the interface reference
moves the four from its row-forms list to the stated contracts.

**Breakage.** One word of the IF-329 body changed ("UTF-8" to "UTF-16"), the
file restored after (its body equal to the cell again, `git ls-files --eol`
`w/lf`): `trace.py --root . --strict` exited 1 with `FINDING (interface): IF
IF-329's data cell is not the form its body in
'project-trajectory/scripts/iterate_checks.py' states; the cell is generated
from the body: run trace.py --regen-forms` (`interface-findings=1`), and,
staged, the hand-over the commit hook runs read `the index: IF-329
(introduced-unlike-cell): body introduced in
'project-trajectory/scripts/iterate_checks.py' is not the form the row's
data cell states at the parent; introduce the body as the cell states it,
or change the cell in an earlier commit`.

**Done-when 2: LLR-611's rationale.** The open example is cut rather than
enumerated: the files a breadth limit catches are not a closed list a row
could name, and the sentence's claim, that a file more than twelve test
files name is shared furniture, stands without its illustration.

- Before: "A per-commit run sized to the change keeps feedback proportional
  while the unfiltered suite at the landing carries the full claim.
  Narrowing a shared module by the definitions touched keeps a one-line
  change to a hub from running a quarter of the suite, and widening whenever
  the mapping cannot be trusted, with the reason printed, keeps a guessed
  subset from passing silently. The breadth limit and the hub threshold are
  fixed values of the commit checks, read from no declaration, so no
  declaration of either can be invalid: a file named by more than twelve
  test files is shared furniture, such as the toolchain profile every
  scaffolding test writes, and the hub threshold counts test functions
  rather than files because functions are what a run costs."
- After: the same, with ", such as the toolchain profile every scaffolding
  test writes" removed: "... a file named by more than twelve test files is
  shared furniture, and the hub threshold counts test functions rather than
  files because functions are what a run costs."

A cell-by-cell comparison of every registry row against `8b744ce33` finds
one changed cell, `('LLR-611', 'rationale')`; LLR-611 stays `Drafted`. The
three row rules: the row names no code (its other cells, unchanged, name
none); the rationale states no obligation, so no clause goes untested; a
cut adds nothing, so LLR-611 neither exceeds SR-252 nor outruns TC-727.

**Done-when 3: the dry run.** In a throwaway clone of the branch at
`0abbd37f8` under the scratch root (never committed, deleted after), a
scratch script set `status = "Accepted"` on LLR-611 to LLR-619 and TC-727 to
TC-735, each read `Drafted` first, and checked both registries parse.

- Flips alone, `python project-trajectory/scripts/trace.py --root .
  --strict`: exit 1, eighteen `FINDING (acceptance record)` lines, one per
  flipped row (`LLR-611 reads Status=Accepted but its
  docs/archive/last_accepted copy reads Status=Drafted — the acceptance was
  written without copying the text it blessed`; LLR-619 and TC-735 `ABSENT`
  from the record), `orphans=0`, no form finding: what any flip reports
  before its act's record copy is written.
- Flips with the act's record copy, written by the kit's own copy step
  (`baseline_snapshot.copy_live`, the step `intake.py snapshot` calls, run
  on the clone by a scratch script; the acceptance command itself was not
  run), then `python project-trajectory/scripts/trace.py --root . --strict`:
  exit 0, no FINDING line, `Traceability: SN=31 SR=142 LLR=395 TC=475
  orphans=0 integrity=0 verified-mechanized=135 verified-demonstrated=7
  verified-vouched=0 budgets=4 budget-findings=0 components=4
  component-findings=0 interfaces=245 interface-findings=0 ac-advisories=1
  paraphrase-advisories=2`.
  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict (the eighteen rows flipped, the record copy written)" rev=0abbd37f8 -->
- Red first: the same flips and copy at `439e31199` exit 1 with the eight
  findings the thirty-third sitting met (`orphans=7`, `form-findings=1`):
  `LLR LLR-611 Rationale uses 'such as'`, and LLR-613 (IF-329), LLR-615
  (IF-330), LLR-616 (IF-330 and IF-332), LLR-617 (IF-331), LLR-618 (IF-330)
  and LLR-619 (IF-329) each constraining an interface `whose contract no
  single file of the component answering for it states`.
  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict (the eighteen rows flipped, the record copy written)" rev=439e31199 -->

**Done-when 4.** The RESYNC entry "The canary list's, the landing record's,
the escape log's and the landing reader's contracts are stated in the
modules that keep them [since 439e31199]" is comment-only (no behaviour
changed; overwrite the two scripts). `python scripts/check_resync.py --root
.`: `check_resync: OK, 2 shipped path(s) changed; entry anchored at
439e311995934bf8059de3674f0206cb47ce3ed0`. `trace.py --root . --strict`
(`orphans=0 integrity=0 ... interface-findings=0`, `drafts=18`) and
`check_trajectory.py --root . --strict` (`check_trajectory: clean (1122 work
item(s), 999 done (89%), 37 cancelled, graph acyclic).`) pass on each
commit's tree.

**Tests run** (the direct pytest runs at `-n 6` with `--basetemp` outside
the repository; the iterate checks pick their own workers):

- `8b744ce33`'s tree, `python project-trajectory/scripts/run_menu.py
  iterate`: the four lints ok and `394 passed, 1 skipped in 143.65s
  (0:02:23)` over the ten focus files (the iterate step's and landing
  module's importers among them: `test_check_iterate.py`,
  `test_integrate_station.py`, `test_landing_checks.py`, `test_profile.py`)
  and the sixteen canary nodes.
  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate" rev=8b744ce33 -->
- `8b744ce33`'s tree, `tests/test_import_layers.py`,
  `test_module_size_ratchet.py`, `test_complexity_ratchet.py`,
  `test_dogfood_sync.py`, `test_resync_pack.py`, `test_contract_home.py`,
  `test_generated_freshness_wiring.py`, `test_gen_arch_map.py`: `214 passed,
  1 skipped in 59.16s` (the skip: `test_dogfood_sync.py:192`, an empty
  parameter set).
  <!-- fig: cmd="python -m pytest -q -n 6 tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py tests/test_resync_pack.py tests/test_contract_home.py tests/test_generated_freshness_wiring.py tests/test_gen_arch_map.py" rev=8b744ce33 -->
- `8b744ce33`'s tree, `tests/test_contract_handover_git.py`,
  `test_trajectory_arch.py`, `test_rule_sync.py`: `240 passed in 79.64s
  (0:01:19)`.
  <!-- fig: cmd="python -m pytest -q -n 6 tests/test_contract_handover_git.py tests/test_trajectory_arch.py tests/test_rule_sync.py" rev=8b744ce33 -->
- `0abbd37f8`'s tree, `run_menu.py iterate`: the four lints ok and `74
  passed in 42.11s` (`test_trace_rules.py` and the canary set).
  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate" rev=0abbd37f8 -->
- `0abbd37f8`'s tree, `tests/test_check_iterate.py` (the tests tagged
  TC-727, which verifies LLR-611) and the five whole-tree modules: `126
  passed, 1 skipped in 41.59s`.
  <!-- fig: cmd="python -m pytest -q -n 6 tests/test_check_iterate.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py tests/test_resync_pack.py" rev=0abbd37f8 -->

**Acts owed.**

- **LLR-611: a first acceptance** at the next sitting. Its rationale
  changed, which voids the thirty-second sitting's ACCEPT of it.
- Then, once LLR-611 is accepted, the waiting flips, parent first, with
  `trace.py --strict` run after them (the dry run above is that run): LLR-612
  to LLR-619 and TC-728 to TC-735 on the thirty-second sitting's ACCEPT, and
  TC-727 on the thirty-third's, none of their text changed.
- Still owed and untouched here: SR-252's clarity amendment (WI-1123), and
  IF-329 to IF-332 with the other `Drafted` off-spine rows.

**Reported, not changed.** The act's record copy in the dry run left sixteen
accepted rows owed (LLR-260, TC-212, TC-230, TC-231, TC-234, TC-238, TC-239,
TC-243, TC-249, TC-250, TC-252, TC-254, TC-255, TC-257, TC-374, TC-431),
the same list at `439e31199`; the real act's summary will name them. The
commit hook's two warnings on `8b744ce33` stand at `439e31199` too: the
duplication census reads 4 groups and 41 lines there, and the flag-axis
reading counts a positional boolean already in the iterate step's code,
which has no baseline row.

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-third sitting (WI-1123; its Deliverable is the specref). That
sitting accepted SR-252, flipped `dd4f2e1b6`. The thirty-second sitting
(WI-1121) had accepted LLR-611 to LLR-619 and TC-728 to TC-735, waiting on
SR-252. Their flips were derived, taken in the working tree and **not
committed**: `trace.py --strict` then reported eight findings that the
`Drafted` status had exempted.

- **Seven orphan findings.** LLR-613, LLR-615, LLR-616, LLR-617, LLR-618 and
  LLR-619 constrain IF-329, IF-330, IF-331 or IF-332, the interfaces WI-1111
  minted, owned by CMP-007. No file of CMP-007 states those contracts: the
  kit's other interfaces carry a `Contracts:` line and a `Contract IF-NNN:`
  block in the module docstring of a file in the owning component (for
  example IF-303 and IF-304 in the adoption-record script). The check that
  reports it is the contract hand-over (F-5, WI-1025), which judges only
  accepted design rows.
- **One form finding.** LLR-611's `rationale` uses "such as", which leaves
  its scope open.

## Scope answers

- **S1.** Two deliverables, kept together by decision (both are needed
  before the waiting flips can be taken with `trace.py --strict` green, and
  one sitting follows them): (1) the four contract homes, (2) LLR-611's
  rationale. Commit order: the contracts first, then the rationale, then the
  close-out.
- **S2.** No behaviour change: contract blocks are docstring text, and
  LLR-611's rationale is row text. A comment-only RESYNC entry covers the
  shipped files' docstrings.
- **S3.** The four contracts, each stated once, in the CMP-007 file that
  reads and writes it (read off the code at filing, 2026-12-07):
  **IF-329** (the canary list file) in the shipped iterate step,
  `project-trajectory/scripts/iterate_checks.py`, which reads and checks
  it; **IF-330** (the landing record file), **IF-331** (the escape log file)
  and **IF-332** (the landing module's call seam the merge slot uses) in
  `project-trajectory/scripts/kitlib/landing.py`, which writes and reads
  the record and the log and answers that call. Each body is the interface
  row's own `data` text, checked clause by clause against the code (a
  clause the code does not do is reported, not written); the cell writer
  (`trace.py --regen-forms`) is run if the hand-over asks for it. LLR-611's
  rationale: the examples enumerated or cut, its meaning kept.
- **S4.** `planmode = "none"`: each finding's file and fix is named in S3,
  and the contract bodies are the interface rows' own text; the review
  checks each body against the code. If a body cannot be stated true to
  the code without changing an interface row, stop and report.
- **S5.** No new component, interface or spine row. LLR-611's text changes,
  which voids the thirty-second sitting's ACCEPT of it: LLR-611 goes to the
  next sitting as a first acceptance. LLR-612 to LLR-619 and TC-728 to
  TC-735 keep that ACCEPT (their text unchanged); no other row's text may
  change. If a contract cannot be homed without changing a design row's
  text, stop and report.
- **S6.** Needs WI-1123 (SR-252 accepted) and WI-1120 (it changes the
  landing module where three of the contracts go; build on top of it).

## Done-when

- [x] IF-329, IF-330, IF-331 and IF-332 each have a contract block in one
      file of CMP-007, its body true to the code; the module's `Contracts:`
      line names it.
- [x] LLR-611's rationale names no open "such as"; its meaning is unchanged.
- [x] With LLR-611 to LLR-619 and TC-728 to TC-735 flipped in a scratch
      copy of the branch's registries (never committed), `trace.py --strict`
      reports no finding; the flipped copy is discarded and the command and
      result quoted.
- [x] A comment-only RESYNC entry for the shipped docstrings;
      `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists LLR-611 as owed to the next sitting.
