+++
id = "WI-1134"
title = "SR-254's returned rows and LLR-071 answer the thirty-eighth sitting: the held count, the planner failures, the allowlist"
workstream = "requirements"
sr_refs = ["SR-254", "SR-155"]
needs = ["WI-1133"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1134`, cut at `122a91fe4`, from
this spec alone (`planmode = "none"`), with the commit hooks on. No id was
minted, no status moved, no snapshot was taken in the worktree, and there is
no decisions record. The build stopped once, after its first commit, on two
findings the code showed against the spec's settled readings, and resumed
under the coordinator's rulings of 2026-12-08, recorded as the coordinator's
in the [build record](../../../plans/WI-1134/record.md), which also holds
every changed cell's before and after text, the clause-to-test tables, the
breakage runs, the dry run and the check of the accepted rows.

- `5e1230da1`: LLR-635, TC-755 and its new test, LLR-638's and LLR-639's
  hats, the build record's first part (the two findings).
- `910a6a37b`: LLR-071, TC-071 and its new test, LLR-639's Detail and Rationale,
  TC-759 and its tests, the rulings and the rest of the record.
- The commit after it: this close-out.

**The coordinator's rulings (2026-12-08).** Finding 1: the planner brief
also carries the hats-roster perspective block LLR-168 states, so the
allowlist as the return line worded it would fail the code; ruled: LLR-071
names the whole allowlist as the code has it (the allowlisted cells and the
round's own texts for all three briefs; the planner's alone also the
perspective block and the component context), a MEANING amendment, text
only. Finding 2: an unreadable design-row, test-case or component registry
stops the planner's round at its round-directory allocation, an uncaught
exit leaving an empty round directory, before any brief is composed, where
the spec read that the brief carries the one line and composes; ruled: a
code defect the coordinator files as its own work item on trunk, not changed
here and not stated as an obligation; LLR-639 states only what holds.

**Done-when 1: LLR-071, LLR-635, LLR-638 and LLR-639.** LLR-071's Detail:
"Builds the planner, critic and arbiter briefs only from the allowlisted
cells of the system-requirement and interface registries and the round's own
texts: the goal brief the work item's specification reference names, the
plan rubric, the round's coverage report and its failure lines naming a
plan, the plans under judgement, the critiques of them and the work item's
title. The planner brief alone is also built from the perspective block
LLR-168 states and the work item's component context LLR-639 places in it.
Nothing else reaches the three briefs: the status surface, the activity log,
a self-assessment and every other registry cell are excluded by
construction." (the surfaces' cells, the strict slots and the override
unchanged in substance); its title, "Allowlist-only dual-plan briefs", now
names the allowlist the Detail states; it agrees with LLR-168, which states
the block and nothing of the critic or arbiter. LLR-635 defines "the work
item's requirements" (the cited live requirements and the design rows below
them) and the held count ("a component holding each of them that constrains
or is observed at one of its reached interfaces, each counted once and as the
row it is, so a design row is never counted for the cited requirement above
it"), lists reached interfaces "in numeric order of their id numbers", uses
"itself" nowhere (so nothing reads against LLR-636's direct-reach phrase) and
points at LLR-581 for the form instead of a code name; both readings were
confirmed against the code first. LLR-638 loses its Hat-Refs cell (it held
only `PERFORMANCE`). LLR-639 drops `SECURITY` (keeps
`INTEGRITY-RECOVERABILITY`); "the dual-plan planner's round ... is not
changed" becomes "When the requirement, design-row, test-case, interface or
component registry, the component headers or the contract bodies cannot be
read, the block is one line naming what could not be read, and the worker
assignment brief and the single-plan brief each still render, carrying it.
The dual-plan planner's brief carries that one line and still composes when
the component headers or the contract bodies cannot be read; when any of
those five registries cannot be read, the planner's round stops before its
brief is composed."; its `constrains` cell stays empty and its Rationale
names LLR-061, LLR-313 and LLR-071 as the rows stating each brief, and drops
the clause restating SR-254's inclusion rule. No design row's Detail says
"shall"; none repeats SR-254's hat for SR-254's reason.

**Done-when 2: TC-071, TC-755 and TC-759; TC-758.** TC-071's Method and
Expected admit the perspective block and the component context in the
planner's briefs and hold the critic's and arbiter's to the allowlisted cells
and the round's texts, the sentinel case kept; a new test runs a whole round
in process and reads every brief. TC-755's Expected asserts each reached
interface's channel (the test already did) and the held counts; a new case
drives "once, as the row it is". TC-759 drives the worker and single-plan
briefs under each of the five registries, the planner's brief under
unreadable bodies and headers (the one line, composed) and the round under
each unreadable registry (no brief composed; the exit some registries raise
is the filed defect's, caught and not asserted); its LLR-313 and LLR-071
arms are kept. TC-758's held counts already follow LLR-635: unchanged, not
named again. Each case's `evidence` was regenerated (TC-071's stays its
module). Every new test or assertion passed on the code first, then failed
under a one-line breakage, the file restored and `git status` unchanged
after each:

<!-- fig: cmd="python -I D:/rt1134/breakage.py . <case>" rev="5e1230da1 and 910a6a37b, 2026-12-08" -->
- TC-755: `len(held),` -> `min(len(held), 1),`: `assert (1, 1) == (3, 1)`
  (the old held assertion still passes); the held set -> a list counting a
  row per interface: `assert (4, 1) == (3, 1)`; the channel cell -> the data
  cell, and the numeric sort -> a string sort, each red on the existing
  assertions TC-755 now states.
- TC-071: the requirement surface gaining the status file's text; the
  interface excerpt gaining the notes cell; the critic's goal slot gaining
  the perspective block; the arbiter's goal slot gaining the component
  context; the arbiter's title slot reading the id: each `1 failed` on the
  round test.
- TC-759: the block's read catching exceptions but not exits: `5 failed`
  (each `SystemExit: ... does not parse as TOML`); the contract bodies' and
  the headers' reads unguarded: the round pages instead of composing
  (`1 failed, 1 passed` each); the carrier reading an unparseable registry
  as no rows: `5 failed`, a planner brief composed; the round-directory
  allocation not reading the registries: `3 failed, 2 passed` (the
  requirement and interface cases stop at the round's own read).

**Done-when 3: the dry run** (run D2 of the build record's run table). In a throwaway clone under `D:/rt1134/`, at
`5e1230da1` with commit `910a6a37b`'s tree: LLR-635, LLR-638, LLR-639, TC-755,
TC-758 and TC-759 flipped from `Drafted` to `Accepted`, the act's copy
written (`left owed: LLR-071, TC-071`), then `intake.py snapshot --reaccepts
LLR-071,TC-071`, then `trace.py --root . --strict`: exit 0,
`Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ...
drafts=17 ... interface-findings=0`, no line naming a row of the chain,
LLR-071 or TC-071. No finding, so no row text changed after it.
<!-- fig: cmd="python -I D:/rt1134/dryrun1134.py <clone> flip|copy; python project-trajectory/scripts/intake.py snapshot --reaccepts LLR-071,TC-071; python project-trajectory/scripts/trace.py --root <clone> --strict" rev=910a6a37b -->

**Done-when 4: the rows for one combined sitting, and the checks.**

| Row | Cells written | Act |
|---|---|---|
| LLR-071 (`Accepted`) | `detail` | amendment (MEANING) |
| TC-071 (`Accepted`) | `method`, `expected` | amendment |
| LLR-635 (`Drafted`, returned) | `detail` | first acceptance |
| LLR-638 (`Drafted`, returned) | `hat_refs` (removed) | first acceptance |
| LLR-639 (`Drafted`, returned) | `hat_refs`, `detail`, `rationale` | first acceptance |
| TC-755 (`Drafted`, returned) | `method`, `expected`, `evidence` | first acceptance |
| TC-759 (`Drafted`, returned) | `method`, `expected`, `evidence` | first acceptance |
| TC-758 (`Drafted`, accepted by WI-1133, waiting on LLR-638) | none | its waiting flip |

SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757, TC-760, LLR-313 and
LLR-581 are unchanged, and none changed meaning by an answer here, so none is
named again. `trace.py --root . --strict` and `check_trajectory.py --root .
--strict` exit 0 (run R6, on `910a6a37b`: `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... drafts=23`; `check_trajectory: clean (1131 work item(s), 1010 done (89%), 37 cancelled, graph acyclic).`; run R8, on the close-out `a1e2cbb10`: `check_trajectory: clean (1131 work item(s), 1011 done (89%), 37 cancelled, graph acyclic).` and `trace.py --strict` `orphans=0 integrity=0`).
<!-- fig: derived="runs R6 and R8 in the build record's run table (docs/plans/WI-1134/record.md, section 'The runs: commands, revisions and figures')" -->

**No behaviour changed.** No kit script changed:
`.venv/Scripts/python.exe -I D:/rt1134/ast_same.py . 122a91fe4 HEAD
project-trajectory/scripts` printed `same 0 differs 0` (run A2, HEAD `910a6a37b`).
<!-- fig: cmd="python -I D:/rt1134/ast_same.py . 122a91fe4 HEAD project-trajectory/scripts" rev=910a6a37b -->

**The tests run.** Each figure is one run of the build record's run table ("The runs: commands, revisions and figures"), named by its id there, which gives its exact command and the tree it ran on; where a command ran twice on one commit, these quote the run on the committed tree and the record keeps the other. Each new test on the code first, before any breakage: P1, the TC-755 module with the new case, `29 passed in 1.57s`; P2, the TC-071 round case, `1 passed, 34 deselected in 0.70s`; P3, both modules with the TC-759 cases, `75 passed in 2.12s`. Commit 1 (`5e1230da1`): R2, `run_menu.py iterate`, `103 passed in 45.19s`, `iterate: passed in 45.9s wall.`; R3, the 46 modules naming the case registry (iterate left it unmapped), the TC-755 module and the whole-tree tests, 51 modules, `2390 passed, 1 skipped, 7 warnings in 2731.98s (0:45:31)`. Commit 2 (`910a6a37b`): R6, `run_menu.py iterate`, `149 passed in 44.06s`, `iterate: passed in 168.6s wall.`; R5, the 48 modules naming the case registry (the TC-071 and TC-759 modules among them), the whole-tree tests and `test_trace_rules`, 53 modules, `2494 passed, 1 skipped, 7 warnings in 6898.49s (1:54:58)`; the hook `RESULT: PASS` (its readability index reported one worsening, boolean-literal call sites in `tests/test_component_context.py`, in no gating measure). The close-out (`a1e2cbb10`): R8, records only, `run_menu.py iterate`: `iterate: no test - the change is records or lint-held state`, the four lints `ok`, `iterate: passed in 21.0s wall.`
<!-- fig: derived="runs P1 to P3, R2, R3, R5, R6 and R8 in the build record's run table (docs/plans/WI-1134/record.md, section 'The runs: commands, revisions and figures')" -->

**Deviations from the spec:** two, each the coordinator's ruling. LLR-071's
allowlist names the round's own texts and the perspective block beside the
component context (the spec named the component context alone); LLR-639
states that an unreadable registry stops the planner's round before its
brief, and the one line in the planner's brief only for the headers and the
bodies (the spec read the one line and a composed brief for the design and
component rows too). TC-759 also drives the test-case registry, which the
spec's list left out, because LLR-639 names all five registries.

**Found, not fixed:** the planner's round exits uncaught at its
round-directory allocation when the design-row, test-case or component
registry cannot be read, leaving an empty round directory (the coordinator
files it as its own work item). The round's stop on the requirement and
interface registries has two guards, its own read of them and the
allocation's (record, the breakage notes).

**Review** (the coordinator, 2026-12-08). Round 1 over `122a91fe4..a1e2cbb10`: OpenAI Sol (low, the whole diff) APPROVE; Gemini Hydrogen (high, the prose) one MINOR, adopted: the test figures here and in the log fragment pointed at the build record, which quoted the other iterate run of each commit, left out the focused runs and the close-out's wall time, and gave no exact command or revision for the 51- and 53-module runs. Fixed in records only: the record's run table gives every run's command, tree and figures and keeps both runs where a command ran twice; this Deliverable and the fragment quote those runs by id; the close-out figure is R8's `21.0s` (R7's `21.2s` was quoted before). No row, test or code changed.

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-eighth sitting (WI-1133, an independent Claude Opus session),
which judged F-9's rows (WI-1029). It re-accepted LLR-313 and LLR-581,
accepted SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757 and TC-760
(flipped), accepted TC-758 (waiting on LLR-638), left LLR-071's amendment
owed (MEANING, not blessed) and returned five rows. This row carries every
return line and LLR-071's (the specref is the verdict; its two Dispositions
drafts list the same points).

- **LLR-071** (accepted, its amendment unblessed and owed): restore the
  allowlist: the planner, critic and arbiter briefs are built only from the
  allowlisted system-requirement and interface cells, and the planner brief
  alone also from the work item's component context, so any other source
  fails the row; the title and Detail describe the same allowlist.
- **TC-071** (accepted, LLR-071's verifier): its Method and Expected admit
  the component-context block in the planner brief and still hold the
  critic and arbiter briefs to system-requirement and interface content,
  keeping its sentinel case. An amendment for the next sitting.
- **LLR-635:** state which reach makes a component hold one of the work
  item's requirements, in words no sibling uses in another sense (LLR-636
  says "reaches ... itself" for direct reach). Settled from the code at
  critique: the work item's requirements are the cited requirements and the
  design rows below them; a component holds each of those rows that
  constrains, or is observed at, one of the component's reached interfaces,
  each counted for itself (a design row counts as the one it is, not for
  the cited requirement above it). State that a component's reached
  interfaces are listed in numeric order of their id numbers (the code
  sorts by the number).
- **TC-755:** its Expected asserts each reached interface's channel, and its
  holding expectations follow LLR-635. **TC-758** (accepted, waiting on
  LLR-638): if its holding expectations must change to follow LLR-635,
  change them and name it for the sitting again; otherwise leave it.
- **LLR-638:** drop `PERFORMANCE` from `hat_refs` (SR-254 carries it for
  the same bound and reason).
- **LLR-639:** drop `SECURITY` from `hat_refs` (SR-254's, for the same
  inclusion rule; `INTEGRITY-RECOVERABILITY` stays, the sitting held it);
  replace "the dual-plan planner's round ... is not changed" with standing
  obligations, settled from the code at critique: when the design or
  component rows, the component headers or the contract bodies cannot be
  read, the planner's brief, like the worker and single-plan briefs, carries
  the one line naming what could not be read and still composes; an
  unreadable requirement or interface registry stops the planner's round
  before its brief is composed (the round's surface read refuses first, so
  the block is never reached there; name the row that owns that refusal,
  LLR-071 or the one the code's docstring cites). The briefs' interface
  attribution, settled from the registry at critique: no interface row
  carries a brief's content (each crosses to the model runner at B-10;
  IF-059, which LLR-071 constrains, is the registries the planner brief
  reads, and IF-288 and IF-289, which LLR-313 constrains, the attended
  command's input and exit codes), so LLR-639's `constrains` cell stays
  empty and its Rationale names the row stating each brief it places the
  block in: LLR-061 (the worker assignment), LLR-313 (the single-plan
  brief) and LLR-071 (the dual-plan briefs).
- **TC-759:** renders the planner's brief under each unreadable input
  LLR-639 now states, asserting that outcome; keeps its LLR-313
  single-plan arm and its LLR-071 planner arm.

## Scope answers

- **S1.** One deliverable: every returned row and LLR-071 answered so the
  next sitting can accept LLR-635, LLR-638, LLR-639, TC-755 and TC-759,
  re-accept LLR-071 and TC-071, and take TC-758's waiting flip. The accepted
  rows (SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757, TC-760, LLR-313,
  LLR-581) are not touched unless an answer changes what they say; one that
  changes is named for the sitting.
- **S2.** No authority moves: the briefs, the allowlist and the planner's
  refusal are as the code has them; the rows describe them.
- **S3.** The rows above and the tests TC-755, TC-758, TC-759 and TC-071
  name. No code is expected: if the code does not do what a return line
  asks the row to state (the allowlist, the planner brief's failure), stop
  and report rather than change it.
- **S4.** `planmode = "none"`, kept at critique against Sol's S4 finding
  (WI-1119's and WI-1130's route): the three open readings (the held count,
  the planner brief's failures, the briefs' interface attribution) are
  settled above from the code and the registry, so the row adds no code
  path and its diff is row text and tests that drive behaviour the code
  already has, each specified by its return line.
- **S5.** No new component, interface or row.
- **S6.** Needs WI-1133 (the verdict).

## Done-when

- [x] LLR-071, LLR-635, LLR-638 and LLR-639 rewritten to their return lines
      under the three row rules (no design row's detail says "shall"; no row
      repeats its parent's hat for the parent's reason).
- [x] TC-071, TC-755 and TC-759 (and TC-758 if it must follow) state and
      drive the missing cases, each new test or assertion failing on a
      one-line breakage, quoted.
- [x] A dry run before the close-out (HANDOFF §9): every `Drafted` row of
      SR-254's chain flipped with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted.
- [x] The Deliverable lists the rows owed to one combined sitting (LLR-071
      and TC-071 as amendments; LLR-635, LLR-638, LLR-639, TC-755 and TC-759
      as first acceptances; TC-758 waiting, or named if its text changed);
      `trace.py --strict` and `check_trajectory.py --strict` pass.
