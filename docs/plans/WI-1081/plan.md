# WI-1081 plan, revision 1: TC-639 names the assumption gate's four steps and verifies the rows its tests drive

**Branch:** `maint/wi-1081`, in the worktree `D:/ai-template-wt-wi1081`, cut
from `refactor_again` at `38c34ddcb`. `planmode = "single"`: this commit
carries the plan alone, and nothing else changes until the coordinator's
go-ahead.

## Coordinator's rulings (2026-11-28, on this revision)

Approved for the build, with D4 changed:

- **D1, D2, D3, D5, D6, D7, D8, D9: confirmed as proposed.** `verifies =
  ["LLR-242", "LLR-516", "IF-230"]`. A `Drafted` interface blocks nothing
  here: the parent-first rule reads only the four spine tiers, and 195
  accepted test cases already name a `Drafted` interface.
- **D4: the alternative is taken.** LLR-242's `detail`, first sentence only,
  becomes "The boundary half of the assumption gate reports no finding when
  the project declares no frame." Every other sentence of LLR-242, and its
  status, stay as they are; TC-237 is not touched. The eleventh sitting named
  the tension explicitly, and a one-word clarification at the source, stating
  what the code does, costs one re-acceptance and avoids a second return.
  Committed as text only; no act is taken on the branch.
- **D10: moot.**
- **Review round 1 (Sol's one MINOR, adopted):** D8 narrowed. The four steps
  are named by their design rows' terms alone. The "checking ..." description
  each carried is cut: the boundary arm's, architecture arm's and release
  half's describe obligations of LLR-244 and LLR-243, which TC-639 does not
  verify. The boundary half's, though LLR-242 states it, goes too, so the four
  names read alike. Sections 3.1 and 4 and D8 below are corrected to match.

Acts owed after the build: TC-639's first acceptance, and LLR-242's
re-acceptance (an amendment to an `Accepted` row's `detail`).

Read in full: the spec `docs/work/queued/WI-1081-tc639-gate-steps.md`; its
scope critique `docs/reviews/2026-11-28-scope-critiques/WI-1081.md`; the
eleventh sitting's verdict (the specref), TC-639's line, the LLR-516 and
TC-613 lines and the draft row it returned; WI-1078's closed spec and its plan
`docs/plans/WI-1078/plan.md`. Code read: `check_assumption_gate.py` whole; in
`assumption_rules.py` the rule each step calls (`boundary_gate_findings`,
`crossing_gate_findings`, `interface_form_gate_findings`,
`release_gate_findings`) and their `Implements:` lines; `check.py`'s gate
command and step table; `coherence.repeat_findings`; the parent-first rule's
tiers (`kitlib.spine.parent_first_findings`). Rows read: TC-639; LLR-516,
LLR-242, LLR-243, LLR-244, LLR-422; SR-006, SR-205, SR-206, SR-212; IF-230,
IF-231, IF-216, IF-144; TC-237, TC-613. Tests read:
`tests/test_assumption_gate_absent.py` whole;
`tests/test_checker_census_driven.py` (the module head, the absent-input and
advisory cases, and
`test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict`);
the census table's gate entries (`GATE_READS`, `ABSENT`, `ADVISORY` and the
`NEEDS`, `FRAME`, `UNARGUED_REQUIREMENT` fixtures).

## Ids

None. No split of TC-639 is needed (D9), so TC-640 and TC-641 stay unminted.
No SR, LLR, IF, DA, SUR or WI id.

## Measured (this branch's base, `38c34ddcb`)

Every run with this worktree's Python 3.11.

<!-- fig: cmd="python -m pytest -q -p no:cacheprovider --basetemp D:/rt1081/pt/base tests/test_assumption_gate_absent.py tests/test_checker_census_driven.py::test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict" rev=38c34ddcb -->
- **TC-639's four tests pass:** `4 passed in 1.31s`.
- **`trace.py --root . --strict`:** exit 0, `orphans=0 integrity=0`; no
  advisory names TC-639. `trace.py --root . --regen-evidence`: "trace: every
  evidence cell is current".
- **A prototype of section 4's text** (the three cells written into the
  worktree's registry, then reverted with `git checkout`; nothing committed):
  `trace.py --root . --strict` exits 0 and prints the base's advisory lines
  exactly, so no repeat advisory and no new advisory of any kind; the
  interface coverage line is unchanged (IF-230 is still reached through
  LLR-242's `constrains`); `--regen-evidence` reports every cell current.
<!-- fig: cmd="python -I D:/rt1081/testrefs.py <worktree> (scratch: every design row's test_refs cell against the cases whose verifies names it)" rev=38c34ddcb -->
- **Design rows' `test_refs` cells:** 321 carry one; 215 of them omit a case
  that verifies the row. The cell is a pointer, not an exhaustive list (D9).

## 1. The mapping (Done-when 1)

The spec's mapping, inferred at filing from the rows' titles, is **confirmed
from the code with no correction**. Each step is one branch of
`step_findings` (module and function `Implements: SR-205, SR-206, SR-212,
LLR-242, LLR-243, LLR-244`), and `check.py` places each at the rung its design
row names:

| Step (printed name) | Design row (its own term) | The code's tie | Rung, `check.py` |
|---|---|---|---|
| `assumption-gate` | LLR-242, the boundary half (SR-205) | `STEPS` and `main`: `Implements: SR-205, LLR-242`; the branch calls `boundary_gate_findings` (`Implements: SR-205, LLR-242`, after `reach_gaps`, the reach check LLR-242 cites); `_fold_reach_caused` is LLR-242's fold | `STAGE_BOUNDARY`: LLR-242's "built-in assumption-gate step at the DevStg-Boundary threshold" |
| `crossing-allocation` | LLR-244, the boundary arm (SR-212) | `crossing_gate_findings`: `Implements: SR-212, LLR-244`, docstring "SR-212's Boundary arm" | `STAGE_BOUNDARY`: LLR-244's "step for the boundary arm at the DevStg-Boundary threshold" |
| `interface-allocation` | LLR-244, the architecture arm (SR-212) | `interface_form_gate_findings`: `Implements: SR-212, LLR-244`, over `contract_homes` and `implements_index` (LLR-244's contract-body file and back-link index) | `STAGE_ARCH`: LLR-244's "step for the architecture arm at the DevStg-Arch threshold" |
| `assumption-evidence` | LLR-243, the release half (SR-206) | `_evidence_findings` ("SR-206's findings"): `accepted_risk_state` (the accepted-risk reading LLR-243 cites) and `release_gate_findings` (`Implements: SR-206, LLR-243`) | `STAGE_RELEASE`: LLR-243's "built-in step at the DevStg-Release threshold" |

**The absent-registry line belongs to none of the four design rows.** It is
`absent_inputs` (`Implements: SR-006, LLR-516`), called from `main` for every
step. The command's output, the line included, is IF-230's (`Drafted`;
LLR-242 constrains it; LLR-243 and LLR-244 constrain IF-231 and IF-216, the
rules' call seams, not the command).

## 2. Which rows TC-639's tests drive (Done-when 1)

The four tests, as the code asserts them:

- **A** `test_each_step_names_every_registry_it_reads_on_a_tree_holding_none`:
  each step, in process, on an empty tree run from that directory with the
  root left to its default, and on a tree holding only the policy file setting
  the gate on: exit 0, stdout exactly the naming line (every registry the step
  reads) then the summary line (`0 finding(s)`), no failure label on stdout or
  stderr, the tree's file list unchanged.
- **B** `test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other`:
  each step, each registry it reads left out of a tree holding its others and
  none it does not read: exit 0, the naming line names exactly that registry.
- **C** `test_a_tree_holding_every_registry_a_step_reads_prints_the_summary_alone`:
  each step on a tree holding every registry it reads (empty files, the needs
  file as markdown, the requirements comma-separated) and none it does not:
  exit 0, stdout the summary line alone.
- **D** the census function: the boundary step as a process on the census's
  advisory tree (a needs file, a frame declaring crossing `B-01`, `SR-001`
  neither coincident nor citing an assumption nor naming a sibling, no
  assumptions registry): with no setting, exit 0 and exactly `ADVISORY:` the
  finding, the line naming the assumptions registry alone, the summary line;
  with the policy file setting the gate on, exit 1 and the same three lines
  with `FAIL:`.

Per candidate row:

- **LLR-516 (driven, by A).** "Absent input: run on a project tree holding
  none of its optional inputs, each checker exits 0 and prints a line naming
  what it found absent, and no line of that run carries a failure label." A's
  empty-tree run shows each of the three, for each step. (D also shows its
  clause "Where a project's own declaration makes a class gate-level (the
  assumption gate's setting, ...), that declaration is the class's severity
  ... and at the default declaration such a checker's planted advisory exits
  0"; TC-613 already drives that one.) A runs in process, not "as the harness
  runs it"; TC-613's census drives the same four runs as processes with the
  harness's arguments. The brief reads such a run as driving LLR-516's
  obligation, and so does this plan (D3).
- **LLR-242 (driven, by D).** "A frame with no assumptions registry therefore
  fails every requirement not recorded coincident" and "fails each requirement
  with no coincident cell whose assumption references are empty, unless the
  requirement is joint" (D's requirement names no sibling); "The gate is on
  when the policy file's checks table sets its assumption-gate dial, an absent
  or unreadable key reading off" (D's two runs: no setting, then the setting);
  "with the gate on, each finding prints as a failure line and the step exits
  1, and with it off the same findings print as advisories and the step
  passes, each run ending on a summary line naming the step". **Not driven:**
  "reports nothing when the project declares no frame". A and B run the
  boundary step on trees with no frame, but those trees hold no requirement
  row either, so the step would report nothing with or without the no-frame
  rule, and deleting the rule would leave every test green. Nor are the built-in step's
  threshold, the stage derivation or the reach fold driven.
- **LLR-243 (not driven).** No test plants an assumption, so no clause of the
  release half is shown: no falsified assumption fails, no active one passes,
  no accepted risk is read. The release step does name
  `docs/test/observations/` when that directory is missing (A, B), but the
  names come from the gate's static read table (`READS`), not from the reading
  LLR-243 states ("the step reads the observation records and each accepted
  risk's acceptance act to compute those readings"). A mutant that stopped
  reading the records but kept the table would pass every test. "Gated by the
  same setting" is not shown either: with no finding the setting changes no
  verdict.
- **LLR-244 (not driven).** No test plants a requirement of interface form, a
  crossing a requirement names, or an interface. The boundary-arm and
  architecture-arm steps run only on trees with no row, so neither arm's
  failure, pass or reach is shown, and the setting changes no verdict.
- **IF-230 (driven, by A to D; not among the brief's candidates).** Its notes:
  "The line naming absent registries is printed only when the tree lacks a
  registry the step reads" (C: a tree lacking only registries the step does
  not read prints none), "and names each such registry" (A: every one; B: the
  one lacking); "it is not a finding" (A: the summary counts none; D: it
  counts one); "never changes the exit code" (A with the gate on: still 0; D:
  1 and 0 as the finding dictates); "It writes nothing" (A: the file list
  unchanged). Its data: the output in order, "FAIL: or ADVISORY: lines, a line
  naming absent registries, a summary line" (A, D: exactly those lines in that
  order), and "1 when the gate is on and a finding stands, else 0" (A, B, C,
  D). These clauses are stated by IF-230 alone, and TC-639's tests drive them.
  So, under "`verifies` names every row whose obligation its tests drive",
  IF-230 belongs in it (D2). WI-1078's review dropped it as a repeat because
  LLR-242, then TC-639's only target, constrains it. Beside LLR-516, which
  constrains IF-144, the repeat rule (LLR-422: reported only when *every*
  verified row constrains the interface) no longer fires. The prototype above
  measured that. LLR-422's own reason holds per pair as well: for the pair
  TC-639 and LLR-516, the behaviour is observed at IF-230, not at IF-144.
- **Not named.** SR-205 and SR-006: each obligation is the delivered harness's
  gate verdict ("shall fail the boundary gate"; "shall run the required steps
  of the gate"). TC-639 never runs the harness (TC-237 and TC-613 do), and
  each is reached through its design row. IF-231 and IF-216: the rules' call
  seams, driven by their own cases, not through the command.

**`verifies` = LLR-242, LLR-516, IF-230.**

## 3. Rule 3, child within parents (Done-when 2)

### 3.1 Each clause of the new text (section 4) and the row that states it

| TC-639 clause | Stated by |
|---|---|
| M1 the gate's four steps, each named by its design row's term (boundary half, boundary arm, architecture arm, release half) | IF-230's data (the command takes the step's name, one of four). The terms are LLR-242, LLR-244 and LLR-243's own names and state no behaviour. Revision 1 also described what each step checks; that was cut at review round 1, because LLR-244 and LLR-243 state those descriptions and TC-639 verifies neither (D8) |
| M2 run in process on an empty project tree | LLR-516: "run on a project tree holding none of its optional inputs" |
| M3 and on a tree holding only the policy file, which turns the gate on | IF-230: "1 when the gate is on and a finding stands, else 0" and the line "never changes the exit code"; the setting is LLR-242's "the policy file's checks table sets its assumption-gate dial", and IF-230's notes for every step |
| M4 for each registry a step reads, a tree holding every other it reads and none it does not | IF-230: "names each such registry" |
| M5 a tree holding every registry it reads and none it does not, each holding no row, two under their other carriers | IF-230: "printed only when the tree lacks a registry the step reads"; a registry holding no row, or kept under another supported carrier, is not lacking (D7) |
| M6 the boundary step as a process on the frame, requirement, no-assumptions tree, setting absent, then on | LLR-242: "A frame with no assumptions registry therefore fails every requirement not recorded coincident"; "an absent or unreadable key reading off" |
| E1 on the empty tree each step exits 0, prints no failure label, prints a line naming every registry it reads | LLR-516's absent-input clause; IF-230: "names each such registry" |
| E2 that line before the summary line | IF-230's data: the output in order |
| E3 the same with the gate on | IF-230: "else 0"; "it is not a finding and never changes the exit code" |
| E4 leaves the tree's files as they were | IF-230: "It writes nothing." |
| E5 that line is no finding | IF-230: "it is not a finding" |
| E6 one registry lacking: the line names it alone | IF-230: "names each such registry", the line's content being the registries the step reads that the tree lacks (D6) |
| E7 every registry present, each holding no row: exits 0, no such line | IF-230: "printed only when the tree lacks a registry the step reads"; "else 0" |
| E8 the boundary step: advisory and exit 0 with the setting absent, failure line and exit 1 with the gate on | LLR-242: "with the gate on, each finding prints as a failure line and the step exits 1, and with it off the same findings print as advisories and the step passes"; within LLR-516's clause on a project's own declaration |
| E9 each run: between the finding and the summary line naming the step that ends it, one line naming the assumptions registry alone | IF-230's data order and "names each such registry"; LLR-242: "each run ending on a summary line naming the step" |
| E10 and no other line | IF-230's data, which lists the whole output |

No clause is left without a stating row, so **no accepted row is amended**.

### 3.2 Cut from today's text, each because no verified row states it

The tests keep asserting each of these (a test may drive more than its case
states):

- "counts no finding" and "a summary line counting one finding": no row says
  the summary line counts. IF-230 says "a summary line", LLR-242 "a summary
  line naming the step". Kept as "that line is no finding" (IF-230) and "the
  summary line naming the step" (LLR-242).
- "the project root left to its default": IF-230 states the root is optional
  ("[--root]"), not its default. Dropped; A still runs that way.
- "with every registry present, the step prints its summary line alone":
  "alone" also promises no finding on rowless registries, which no verified
  row states for the three steps whose design rows TC-639 does not verify.
  Narrowed to "exits 0 and prints no such line" (IF-230).
- "The assumption-gate step" (twice): the step's printed name, which is also
  the value that selects it on the command line (rule 1). Replaced by the
  contract name (D8).

### 3.3 LLR-242's "reports nothing", and the amendment not proposed

The sitting found TC-639 "in tension" with LLR-242's first sentence, "The
boundary half of the assumption gate reports nothing when the project declares
no frame", because the boundary step prints the absent-registry line on a tree
with no frame. TC-639 no longer rests that line on LLR-242: LLR-516 and IF-230
state it. TC-639 still verifies LLR-242 (for D), so its text must not
contradict LLR-242. It does not under the reading WI-1078's plan put to the
coordinator as D5, which the coordinator confirmed: "reports nothing" is
"reports no finding". A run with no frame printed a summary line before the
absent-registry line existed. LLR-516, accepted at the same sitting, demands
the absent-input line of every shipped checker, the gate included. The new
text says so where the line is introduced: "that line is no finding".
**Recommended: no amendment (D4).**

The alternative, if the coordinator prefers to settle the wording at the
source rather than by the ruling. **It amends an accepted row, so it is a stop
for the coordinator's decision**, text only, and owes LLR-242 a re-acceptance.
LLR-242's `detail`, first sentence:

> The boundary half of the assumption gate reports no finding when the
> project declares no frame.

Every other sentence of LLR-242 stays as it is. TC-237 (`Accepted`) is not
touched: "reports nothing" in its method reads the same way, and its test
asserts no labelled line.

Rejected outright: amending LLR-516's absent-input clause to state the
partial tree ("on a tree lacking some of them, names those it lacks and no
other, and on a tree lacking none prints no such line"). LLR-516 holds every
shipped checker, so the clause would owe TC-613 a partial-tree run for each
checker that names its inputs, for a fact IF-230 already states for the one
command that has it.

## 4. The new text (`Drafted`; `level`, `tier`, `automated`, `status`, `phase` and `evidence` unchanged)

> **verifies**: `["LLR-242", "LLR-516", "IF-230"]`
>
> **method**: Run each of the assumption gate's four steps in process: the
> boundary half's step, the boundary arm's step, the architecture arm's step
> and the release half's step. Run each on an empty project tree, and on a
> tree holding only the policy file, which turns the gate on; then, for each registry a step reads,
> on a tree holding every other registry that step reads and none it does not
> read; then on a tree holding every registry the step reads and none it does
> not read, each present but holding no row, the needs file under its markdown
> carrier and the requirements under their comma-separated carrier. Run the
> boundary half's step as a process on a tree holding the needs file, a frame
> declaring one crossing and one requirement neither recorded coincident nor
> citing an assumption, and no assumptions registry, first with the gate's
> setting absent and then with the policy file turning the gate on.
>
> **expected**: On the empty tree, and with the gate on, each step exits 0,
> prints no failure label, leaves the tree's files as they were, and prints
> before its summary line one line naming every registry it reads; that line
> is no finding. With one registry the step reads lacking, the line names that
> registry alone; with every registry the step reads present, each holding no
> row, the step exits 0 and prints no such line. The boundary half's step
> prints the requirement's finding as an advisory and exits 0 with the gate's
> setting absent, and as a failure line exiting 1 with the gate on; each run
> prints, between the finding and the summary line naming the step that ends
> it, one line naming the assumptions registry alone, and no other line.

899 and 730 characters as built after review round 1 (1,172 for the method
before the cut); the prototype raised no length or text advisory.

**The three row rules.** Rule 1: no file, module, function, symbol,
command-line flag or test name, and none of the four printed step names. "The
policy file", "the needs file", "markdown carrier", "comma-separated carrier",
"summary line" and "failure label" are vocabulary. Rule 2: every clause is
driven by a test the case names (section 5). Rule 3: section 3.1.

**The step names (D8).** Each step is named by its design row's own term
(LLR-242 and LLR-243's "boundary half" and "release half", LLR-244's "boundary
arm" and "architecture arm"), so a reader maps it to its row at sight. The
term alone is used, with no description of what the step checks. Each
description would be a clause of a design row, and TC-639 verifies only one of
them (cut at review round 1).
**The printed step names (the console's output markers) are not used.** No
clause of TC-639 states a line's prefix: IF-230 says only that the summary
line names the step, and no verified row states the absent-registry line's
format. Writing a marker would add a clause no row states. Each marker is also
the value that selects its step on the command line, which rule 1 reads as a
flag value. The four markers stay in IF-230's data, the row that states the
command.

## 5. The tests

**No test changes.** Each clause of section 4 is driven: E1 to E5 by A (exit
code, the two exact lines, no failure label on stdout or stderr, the file list
before and after, the summary's zero count), with M3 its gate-on run; E6 by B;
E7 and M5's carriers by C; E8 to E10 by D (exit codes and the exact three
lines of each run). The tests assert more than the text promises (the exact
line spellings, the fixed order, the counts), which stays. The `evidence`
cell is regenerated (`trace.py --root . --regen-evidence`), not written by
hand: no tag moves, so it stays byte-identical (prototyped).

## 6. The build, once approved

1. Write TC-639's `verifies`, `method` and `expected` exactly as section 4
   (a scratch script outside `C:/Projects`, the file's LF endings kept); check
   the registry parses with `tomllib`. Nothing else in the registries changes.
2. `trace.py --root . --regen-evidence` (expected: every cell current);
   `trunk_step.py --root . --regen`, staging what it changes (the generated
   test-case views).
3. Run `tests/test_assumption_gate_absent.py`,
   `tests/test_checker_census_driven.py` (whole, slow),
   `tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
   `tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py`, with
   `--basetemp` under `D:/rt1081`; `trace.py --root . --strict` (expected: no
   advisory naming TC-639) and `check_trajectory.py --root . --strict`. Commit
   the row.
4. Close-out: the spec's `## Deliverable`, the Done-when boxes it meets, the
   move by `spec_move.py`, `specref = ""`, `check_docs.py --root .` with any
   link the move breaks fixed by hand, the log fragment
   `docs/log.d/WI-1081-tc639-gate-steps.md`; `run_menu.py smoke` once at the
   end; commit.

No file under `project-trajectory/` changes, so no RESYNC entry. No decisions
record: TC-639 as rewritten states every choice, or the choice is about
conducting the run.

## Decisions to confirm

- **D1. The mapping:** the spec's, confirmed from the code with no
  correction: `assumption-gate` is LLR-242's boundary half,
  `crossing-allocation` LLR-244's boundary arm, `interface-allocation`
  LLR-244's architecture arm, `assumption-evidence` LLR-243's release half.
  The absent-registry line is LLR-516's in the code (`absent_inputs`) and
  IF-230's as output, never a step design row's.
- **D2. `verifies` = LLR-242, LLR-516, IF-230.** LLR-243 and LLR-244 are left
  out: no test drives a clause of either, which reads Done-when 1's "(LLR-242,
  LLR-243, LLR-244, as the code confirms)" under the brief's strictness rule.
  IF-230 is added, beyond the brief's candidate set: the tests drive clauses
  of it that no other verified row states (section 2). With LLR-516 beside LLR-242 the repeat
  advisory does not fire (measured), which answers why WI-1078's review
  dropped it. SR-205 and SR-006 are not named: their obligation is the
  harness's gate verdict, which TC-639 never runs.
- **D3. In-process runs drive LLR-516's absent-input clause** (the brief's
  reading), although LLR-516 speaks of runs "as the harness runs it"; TC-613's
  census drives the same four runs as processes.
- **D4. No accepted row amended.** LLR-242's "reports nothing when the
  project declares no frame" keeps WI-1078 D5's confirmed reading, "reports no
  finding", and TC-639 says so ("that line is no finding"). The alternative,
  a stop if chosen: LLR-242's first sentence amended to "reports no finding"
  (section 3.3, in full), owing LLR-242 a re-acceptance.
- **D5. Four clauses of today's text cut or narrowed** (section 3.2): the
  summary line's count (twice), the root's default, and "prints its summary
  line alone" narrowed to "prints no such line". The tests keep asserting
  them.
- **D6. "alone" kept** for the one-lacking case, as within IF-230's "names
  each such registry". The alternative drops the word.
- **D7. The carriers kept in the method** (the needs file as markdown, the
  requirements comma-separated): a registry kept under a supported carrier is
  not one "the tree lacks" (IF-230). The alternative drops the carrier detail.
- **D8. The step names:** each step is named by its design row's term alone.
  Revision 1 also said what each step checks; review round 1 cut that, since
  three of the descriptions are clauses of rows TC-639 does not verify. The
  printed names (output markers) are
  not used: no clause states a prefix, and each is also the step's
  command-line value.
- **D9. No split and no new id; no test changes;** the evidence cell
  regenerated, unchanged. LLR-516's `test_refs` stays `TC-613`: it is a
  pointer cell (215 of 321 design rows' cells omit a verifying case), and the
  brief keeps every other registry cell untouched.
- **D10. If D2's IF-230 is refused**, the cut text that verifies LLR-242 and
  LLR-516 alone. It no longer meets "every row whose obligation its tests
  drive", since IF-230's clauses are still driven:
  - **method**: Run each of the assumption gate's four steps (named as in
    section 4) in process on an empty project tree. Run the boundary half's
    step as a process on a tree holding the needs file, a frame declaring one
    crossing and one requirement neither recorded coincident nor citing an
    assumption, and no assumptions registry, first with the gate's setting
    absent and then with the policy file turning the gate on.
  - **expected**: On the empty tree each step exits 0, prints a line naming
    every registry it reads, and prints no failure label. The boundary half's
    step prints the requirement's finding as an advisory and exits 0 with the
    gate's setting absent, and as a failure line exiting 1 with the gate on,
    each run ending on a summary line naming the step.

Acts this plan would owe automated adjudication, if confirmed: TC-639's first
acceptance (`Drafted`, its text and links changed). IF-230's first acceptance
is already owed from WI-1078 and is unchanged here. No accepted row is
amended, and no routed traced change is made to one: the new links live on
TC-639, which is `Drafted`. Under D4's alternative, LLR-242's re-acceptance
would be owed too.
