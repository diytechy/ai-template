# WI-1134 build record: SR-254's returned rows and LLR-071 answer the thirty-eighth sitting

- **Branch:** `maint/wi-1134`, cut at `122a91fe4`; `planmode = "none"` (no plan).
- **Builder:** an Opus builder sub-agent, 2026-12-08.
- **Specref:** the thirty-eighth sitting's verdict,
  `docs/reviews/wi-1133-adjudicate-38th-sitting/001-ADJUDICATE-3118848.md`.
- **Ids:** none minted (S5).
- **State:** STOPPED after commit 1, on two findings the brief says to stop
  and report (below, "Stopped"). LLR-071, TC-071, LLR-639's Detail and
  Rationale, TC-759, the dry run and the close-out wait on the coordinator.

## Commit 1: LLR-635, TC-755, LLR-638's and LLR-639's hats

### LLR-635 (Drafted): the held count and the interfaces' order

Confirmed against the code first (`component_context.py` at `122a91fe4`):
`mine` is the cited live requirements and the design rows below them; a
component's `held` is the set of those rows found in the reach rows (each
constraining or observed at the interface) of its reached interfaces, so each
row counts once and as itself; the reached interfaces are sorted by
`kitlib.spine.id_number`, the number after the last dash.

- **detail, before:** "From the system requirements a work item cites that
  name live rows, and every design row below them in the requirement tree,
  the context reaches each live interface one of those requirements
  constrains or is observed at, a requirement being observed at an interface
  when a test case verifying it names that interface, and, through each
  reached interface a component owns, that component; an interface an
  external party owns reaches no component. For each component reached it
  gives the component's name; its ancestors through its parent cells,
  nearest first, each once, the component itself never among them; each
  reached interface it owns, in id order, with its channel, its form and
  where the form was read from, the one file stating its body or its row, as
  the effective-contract reader answers, and every requirement and design row
  that constrains the interface or is observed at it, whichever work item
  cites them; how many of the work item's requirements it holds, a component
  holding each of them that itself reaches an interface the component owns;
  and the files whose component header names it. Example rows are not read."
- **detail, after:** "The work item's requirements are the system
  requirements it cites that name live rows and every design row below them
  in the requirement tree. The context reaches each live interface one of
  them constrains or is observed at, a row being observed at an interface
  when a test case verifying it names that interface, and, through each
  reached interface a component owns, that component; an interface an
  external party owns reaches no component. For each component reached it
  gives the component's name; its ancestors through its parent cells,
  nearest first, each once, never the component; the reached interfaces it
  owns, in numeric order of their id numbers, each with its channel, its form
  and where that form was read from, the one file stating its body or its
  row, each read as LLR-581 states, and every system requirement and design
  row that constrains the interface or is observed at it, whichever work item
  cites them; how many of the work item's requirements it holds, a component
  holding each of them that constrains or is observed at one of its reached
  interfaces, each counted once and as the row it is, so a design row is
  never counted for the cited requirement above it; and the files whose
  component header names it. Example rows are not read."
- Why each change: "the work item's requirements" is defined once and used in
  one sense (LLR-638's "holding the most of the work item's requirements"
  reads it the same way); no "itself" is left in the row, so nothing reads
  against LLR-636's "reaches no such interface itself" (direct reach); "in id
  order" becomes numeric order; "the effective-contract reader" (an echo of a
  code name) becomes a pointer to LLR-581, the row stating the one home of an
  interface's form; "every requirement" where it meant system requirements
  says so. Title, rationale, status unchanged.

### TC-755 (Drafted)

- **method:** gains "the two interfaces on different channels" in the first
  fixture, and a second fixture: "Then derive the context of a work item
  whose one cited requirement constrains an interface a first component owns,
  as does its design row, which also constrains a second interface of that
  component and has a child design row verified by a test case naming the
  second interface; a second design row of the requirement constrains an
  interface another component owns, and a design row of another requirement
  constrains the first interface." The rest word for word.
- **expected, before** (the changed clauses): "...the first component's only
  ancestor is the fifth, never itself; each component lists the files whose
  headers name it and holds one of the work item's requirements; ... 999 is
  listed before 1000."
- **expected, after:** "...each reached interface gives its row's channel, a
  call for the first and a file for the second; ... the first component's
  only ancestor is the fifth, never the first component; each component lists
  the files whose headers name it; the first component holds one of the work
  item's requirements, its design row, and the second holds one, the child
  design row, counted as the row it is; no example row appears. In the second
  work item the first component holds three of the work item's requirements,
  the cited requirement, its design row, counted once though it constrains
  both interfaces, and the child design row, and not the other requirement's
  design row; the other component holds one. ... each renders with its
  channel, and 999 is listed before 1000."
- **evidence:** regenerated (`trace.py --root . --regen-evidence`: "evidence
  regenerated for TC-755"), gaining the new test.

Clause-to-test table (TC-755 against LLR-635):

| LLR-635 clause | Test (`tests/test_component_context.py`) |
|---|---|
| the work item's requirements: cited live rows and the design rows below | `test_the_requirements_reach_their_components_interfaces_rows_and_files` (the child design row reaches the second component) |
| reach by constraining or being observed at | same (LLR-1 constrains IF-1; LLR-2 observed at IF-2) |
| an external party's interface reaches no component | `test_an_external_owner_reaches_no_component` |
| ancestors nearest first, each once, never the component | `test_ancestors_run_nearest_first_each_once_through_a_cycle` |
| reached interfaces in numeric order of their id numbers | `test_each_form_is_read_through_the_effective_contract_reader` (999 before 1000) |
| each interface's channel | `test_the_requirements_reach_...` (`call`, `file`) and the rendered `IF-999 (call)` line |
| form and where it was read from | `test_each_form_is_read_through_the_effective_contract_reader` |
| every constraining or observed row, whichever work item cites it | `test_the_requirements_reach_...` (LLR-4 beside LLR-1) |
| the held count: each of the work item's requirements at a reached interface, once, as the row it is | `test_a_component_holds_each_requirement_at_its_interfaces_once_in_its_own_right` (new) and `test_the_requirements_reach_...` (1, 1) |
| files whose header names it | `test_the_requirements_reach_...` |
| example rows not read | `test_the_requirements_reach_...` |

### LLR-638 (Drafted)

- **hat_refs, before:** `["PERFORMANCE"]`. **After:** the cell removed (it
  held only PERFORMANCE, SR-254's for the same bound and reason). Nothing else
  changed.

### LLR-639 (Drafted), the hat only

- **hat_refs, before:** `["INTEGRITY-RECOVERABILITY", "SECURITY"]`. **After:**
  `["INTEGRITY-RECOVERABILITY"]`. The Detail and Rationale wait on finding 2.

### TC-758 (Accepted, waiting on LLR-638): unchanged

Its holding expectations already follow LLR-635 as revised: the components
hold three, one, one and one of the work item's requirements, the first
through three design rows of one cited requirement each counted as the row it
is, the second through one design row constraining two of its interfaces
counted once. No change; not named for judging again.

### Breakage proofs (driver `D:/rt1134/breakage.py`: a byte-exact one-line replace in `project-trajectory/scripts/component_context.py`, the one test run, the file restored, `git status --porcelain` unchanged after each)

| Test | One-line breakage | What failed |
|---|---|---|
| `test_a_component_holds_each_requirement_at_its_interfaces_once_in_its_own_right` (new) | `len(held),` -> `min(len(held), 1),` | `assert (1, 1) == (3, 1)`, `At index 0 diff: 1 != 3` (`1 failed`) |
| same | `held = {r for iid in iids for r in reach[iid][0]} & mine` -> `held = [r for iid in iids for r in reach[iid][0] if r in mine]` | `assert (4, 1) == (3, 1)` (a row reaching two interfaces counted twice) |
| `test_the_requirements_reach_their_components_interfaces_rows_and_files` (the existing channel assertion, now in Expected) | `_rid(ctx["ifs"][iid], "Channel"),` -> `_rid(ctx["ifs"][iid], "Data"),` | `At index 0 diff: ('IF-1', 'form one', ['LLR-1', 'LLR-4']) != ('IF-1', 'call', ['LLR-1', 'LLR-4'])` |
| `test_each_form_is_read_through_the_effective_contract_reader` (numeric order) | `for iid in sorted(wanted, key=_kitspine.id_number):` -> `for iid in sorted(wanted):` | `assert 4 < 2` (1000 before 999) |

The first breakage leaves the old held assertion passing
(`test_the_requirements_reach_...`: `1 passed`), so the new test is what pins
the count.

### No behaviour change

`.venv/Scripts/python.exe -I D:/rt1134/ast_same.py . 122a91fe4 HEAD project-trajectory/scripts`
(run on the working tree before the commit; no script file differs):
`same 0 differs 0`.

### Checks before the commit

- `trunk_step.py --root . --regen`: every generator `ok`; it rewrote
  `PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md` and
  `docs/stage`, staged here.
- `run_menu.py iterate` (all staged): `iterate: ok ... trace.py --strict |
  Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ...
  drafts=23`; `check_trajectory.py --strict | check_trajectory: clean (1131
  work item(s), 1010 done (89%), 37 cancelled, graph acyclic).`; `check_docs:
  OK - 3960 doc(s), 3948 intra-repo link(s), 0 broken.`; `tests | 103 passed
  in 87.38s`; `iterate: passed in 88.5s wall.` It left
  `docs/test/test-cases.toml` unmapped (`named by 46 test files: too broad to
  focus`).
- Those 46 modules, the TC-755 module (`tests/test_component_context.py`) and
  the whole-tree tests (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_dogfood_sync`, `test_resync_pack`), 51
  modules, `-n 6`: `2390 passed, 1 skipped, 7 warnings in 2731.98s (0:45:31)`.

### A preliminary dry run (not the Done-when's: LLR-071, TC-071, LLR-639 and TC-759 are not final)

In a throwaway clone (`D:/rt1134/dry`, this commit's staged tree applied):
`dryrun1134.py flip` (`flipped 3 row(s) in docs/requirements/low-level-requirements.toml:
LLR-635, LLR-638, LLR-639`; `flipped 3 row(s) in docs/test/test-cases.toml:
TC-755, TC-758, TC-759`, each asserted `Drafted` first), `dryrun1134.py copy`
(`record copy written: ...low-level-requirements.toml, ...test-cases.toml`;
`left owed: LLR-071`), `intake.py snapshot --reaccepts LLR-071,TC-071`
(`2 registry file(s) copied ... (RE-ACCEPTED: LLR-071, TC-071 ...)`), then
`trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409
TC=489 orphans=0 integrity=0 ... drafts=17 ... interface-findings=0`; no
advisory names a row of the chain, LLR-071 or TC-071.

### The accepted rows

SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757, TC-760, LLR-313, LLR-581
and TC-758: none changed. LLR-636's "reaches no such interface itself" keeps
its direct-reach sense, and LLR-635 no longer uses "itself" at all;
LLR-638's "holding the most of the work item's requirements" reads LLR-635's
definition unchanged; TC-758's held counts already follow it.

## Stopped: two findings for the coordinator

### Finding 1: the restored allowlist is not what the planner brief draws on (LLR-071, TC-071)

Read first, as item 1 asks. The critic brief draws on the requirement
surface and the interface excerpt (the allowlisted cells) and on the round's
own texts: the goal brief, the rubric, the coverage report and the plan. The
arbiter brief draws on no registry cell; it carries the round's own texts
(the goal brief, the rubric, the coverage report, both plans) and the work
item's title. Neither reads status, log, self-assessment or any other
registry cell, so on the allowlist's own reading (TC-071's module: "the SR
surface + IF registry excerpt ..., plus the caller-passed goal/coverage/plan/
rubric strings") neither draws on anything else.

The planner brief does: beside the allowlisted cells, the component context
and the round's own texts, it carries the declared-perspective block (the
hats roster's applicable hats, their questions, failure classes and
knowledge, selected through the work item's tags and its parent needs). That
block is stated by the accepted sibling LLR-168 under the same SR-155 ("the
one-line-per-hat markdown block the dual-plan planner brief embeds via its
{{HAT_QUESTIONS}} slot") and filled by the round. The return line's wording
("the planner brief alone also from the work item's component context, so
any other source fails the row") therefore makes the planner brief fail
LLR-071 and contradicts LLR-168. Not written; the coordinator's call.

### Finding 2: the planner's brief is never composed when the design, test-case or component rows cannot be read (LLR-639, TC-759)

The spec's settled reading ("when the design or component rows, the component
headers or the contract bodies cannot be read, the planner's brief, like the
worker and single-plan briefs, carries the one line naming what could not be
read and still composes") holds for the headers and the bodies only. Driven
on the code at `122a91fe4` (the cases kept in `D:/rt1134/tc759_tests.py`):

- headers or bodies unreadable: the planner's brief composes and carries the
  one line; both cases pass.
- the requirement or interface registry unparseable: the round pages
  `the planning context is unusable: spine_carrier: ... does not parse as
  TOML ...` before any brief is composed; both cases pass.
- the design rows, the test-case rows or the component rows unparseable: the
  block is the one line, but the round then allocates its round directory,
  whose id-watermark bump reads every spine registry, and the carrier's
  `SystemExit` leaves the round uncaught (no PAGE): zero briefs composed, and
  an empty `docs/plans/DP-001-wi-950/` left behind. All three cases fail:
  `SystemExit: spine_carrier: ...\docs\requirements\low-level-requirements.toml does not parse as TOML ...`
  (the same for `test-cases.toml` and `components.toml`).
- The worker and single-plan briefs, by contrast, render with the one line
  under each of the five registries unparseable (probed; 5 passed).

A test the code cannot pass is a finding (item 9): LLR-639's planner clause
and TC-759's design-row and component-row arms are not written.
