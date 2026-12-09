# WI-1134 build record: SR-254's returned rows and LLR-071 answer the thirty-eighth sitting

- **Branch:** `maint/wi-1134`, cut at `122a91fe4`; `planmode = "none"` (no plan).
- **Builder:** an Opus builder sub-agent, 2026-12-08.
- **Specref:** the thirty-eighth sitting's verdict,
  `docs/reviews/wi-1133-adjudicate-38th-sitting/001-ADJUDICATE-3118848.md`.
- **Ids:** none minted (S5).
- **State:** commit 1 built the settled rows; the build then stopped on two
  findings (below, "Stopped"). The coordinator ruled both on 2026-12-08
  ("The coordinator's rulings"); commit 2 built LLR-071, TC-071, LLR-639 and
  TC-759 under them, and the close-out followed the final dry run.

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

Run A0 (the run table below): `.venv/Scripts/python.exe -I
D:/rt1134/ast_same.py . 122a91fe4 HEAD project-trajectory/scripts`, run before
the commit (HEAD still `122a91fe4`; no script file differs in the working
tree either): `same 0 differs 0`. Run A1, the same command after the commit
(HEAD `5e1230da1`): `same 0 differs 0`.

### Checks before the commit

- `trunk_step.py --root . --regen`: every generator `ok`; it rewrote
  `PROJECT_STATE.html`, `docs/open-items.html`, `docs/ratify/CURRENT.md` and
  `docs/stage`, staged here.
- Run R1, `run_menu.py iterate` (all staged, the record holding only its
  first part): `iterate: ok ... trace.py --strict | Traceability: SN=31
  SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... drafts=23`;
  `check_trajectory.py --strict | check_trajectory: clean (1131 work item(s),
  1010 done (89%), 37 cancelled, graph acyclic).`; `check_docs: OK - 3960
  doc(s), 3948 intra-repo link(s), 0 broken.`; `tests | 103 passed in
  87.38s (0:01:27)`; `iterate: passed in 88.5s wall.` It left
  `docs/test/test-cases.toml` unmapped (`named by 46 test files: too broad to
  focus`).
- Run R3, those 46 modules, the TC-755 module (`tests/test_component_context.py`)
  and the whole-tree tests (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_resync_pack`; `test_dogfood_sync` is one of
  the 46), 51 modules, `-n 6`: `2390 passed, 1 skipped, 7 warnings in
  2731.98s (0:45:31)`.
- Run R2, `run_menu.py iterate` again once this section and the dry-run
  section were written, on the tree committed as `5e1230da1`: the same lint
  lines, `tests | 103 passed in 45.19s`, `iterate: passed in 45.9s wall.` The
  Deliverable and the log fragment quote R2, the run on the committed tree;
  R1 differs from it only in the record and in the time taken.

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

## The coordinator's rulings (2026-12-08)

The coordinator's, recorded here as given, and built under on this branch:

- **Finding 1 (LLR-071's allowlist): the builder's option, adopted.** LLR-071
  names the whole allowlist as the code has it: the planner, critic and
  arbiter briefs are built only from the allowlisted system-requirement and
  interface cells and the round's own texts (the goal brief, the rubric, the
  coverage report, the plans under judgement, the work item's title where it
  is carried, named as the code has them in contract terms); the planner
  brief alone also from the perspective block (LLR-168) and the work item's
  component context (LLR-639); any other source (status, log,
  self-assessment, any other registry cell) fails the row. Title and Detail
  describe the same allowlist. TC-071's Method and Expected follow, the
  sentinel case kept. A MEANING amendment of an accepted row: text only, its
  status stays `Accepted`. Check that LLR-071 and LLR-168 agree.
- **Finding 2 (the planner round on an unreadable design, test-case or
  component registry): a code defect, which the coordinator files as its own
  work item on trunk** (the round to page cleanly before allocating its
  directory). No code changes here, and the defect is not stated as an
  obligation. LLR-639 states only what holds: the worker assignment and
  single-plan briefs carry the one line for any of the five registries (and
  the headers and bodies) and still render; the planner's brief carries it
  and still composes when the headers or bodies cannot be read; when any
  registry the round reads cannot be read, the planner's round stops before
  its brief is composed (how it stops is the round's own rows' to state).
  TC-759 drives the planner's brief under unreadable headers and bodies and
  the round under each unreadable registry, asserting only that no planner
  brief is composed; the LLR-313 and LLR-071 arms are kept; LLR-639's
  constrains cell stays empty and its Rationale names LLR-061, LLR-313 and
  LLR-071.

## Commit 2: LLR-071, TC-071, LLR-639 and TC-759

### LLR-071 (Accepted; MEANING amendment, text only)

What the code has, read at `122a91fe4`: the planner brief fills the goal
brief, the requirement surface, the interface excerpt, its own plan and the
critique of it (on a revision) or the coverage failure lines naming its plan
(on a repair), the perspective block and the component context; the critic
brief the goal brief, the two surfaces, the rubric, the coverage report and
the plan under judgement; the arbiter brief the work item's title (its id
when it has none), the goal brief, the rubric, the coverage report and both
plans.

- **title:** unchanged, "Allowlist-only dual-plan briefs": the Detail now
  states the allowlist it names.
- **detail, before:** "Builds planner, critic and arbiter briefs from the
  system-requirement and interface registries, and the planner brief also
  from the work item's component context, with strict template slots,
  loading an operator's override template or, without one, the shipped
  template. The system-requirement surface gives each real row's id, title
  and requirement text, and the interface surface gives each real row's id,
  owner, requestors, consumers, channel and data and no other cell; example
  rows contribute nothing. Status, log and self-assessment data are excluded
  by construction; an unknown or unfilled template slot is rejected."
- **detail, after:** "Builds the planner, critic and arbiter briefs only from
  the allowlisted cells of the system-requirement and interface registries
  and the round's own texts: the goal brief the work item's specification
  reference names, the plan rubric, the round's coverage report and its
  failure lines naming a plan, the plans under judgement, the critiques of
  them and the work item's title. The planner brief alone is also built from
  the perspective block LLR-168 states and the work item's component context
  LLR-639 places in it. Nothing else reaches the three briefs: the status
  surface, the activity log, a self-assessment and every other registry cell
  are excluded by construction. The system-requirement surface gives each
  real row's id, title and requirement text, and the interface surface gives
  each real row's id, owner, requestors, consumers, channel and data and no
  other cell; example rows contribute nothing. Each brief strictly fills its
  template's slots, loading an operator's override template or, without one,
  the shipped template, and an unknown or unfilled template slot is
  rejected."
- **Against LLR-168 (Accepted, the same SR-155):** they agree. LLR-168 states
  the reader of the perspective roster and "the one-line-per-hat markdown
  block the dual-plan planner brief embeds"; LLR-071 admits that block to the
  planner brief alone and names LLR-168 as the row stating it. LLR-168 says
  nothing of the critic or arbiter briefs, and its refusal of a malformed
  roster (the round pages) is untouched. Neither row states the other's
  decision.
- **Against SR-155:** the allowlist is one rule of the briefs of the round
  SR-155 states; it adds no outcome and narrows none.
- `status`, `test_refs`, `constrains` unchanged.

### TC-071 (Accepted; amendment, text and one new test)

- **method, before:** "Assemble every hat brief with sentinel data outside
  the allowlist and strict template variants."
- **method, after:** "Assemble the planner, critic and arbiter briefs over
  registries holding sentinel data outside the allowlist, through strict
  template variants, an operator override and the shipped templates; then
  run a whole dual-plan round over a repository whose status surface,
  activity log and a self-assessment hold one sentinel and whose five spine
  registries each hold another in a cell outside the allowlist, with a hats
  roster declared and the work item's requirement reaching a component,
  recording every planner, critic and arbiter brief."
- **expected, before:** "Only SR/IF content appears; sentinels do not;
  invalid slots fail; override/fallback and hat vocabulary hold."
- **expected, after:** "No brief carries a sentinel: each holds only
  allowlisted cells, the requirement surface giving each real row's id,
  title and requirement text and the interface surface its id, owner,
  requestors, consumers, channel and data, example rows dropped, and the
  round's own texts, the goal brief in all three and the work item's title in
  the arbiter's. The planner's briefs alone also carry the perspective block
  and the work item's component context; the critic's and the arbiter's
  carry neither. An unknown or unfilled slot fails, an operator override wins
  over the shipped template, and the three briefs' override keys are
  stable."
- **The test:** `tests/test_plan_briefs.py` (module-tagged `Implements:
  TC-071`, so `evidence` stays the module; regenerated, unchanged) gains
  `test_a_round_composes_each_brief_from_the_allowlist_alone`: a whole round
  in process, its sessions stood in (each planner answers a plan, each critic
  approves, each arbiter selects plan A), the real coverage step between,
  every brief recorded. The sentinel case
  (`test_assembled_brief_has_registry_material_never_sentinel`) is kept; the
  planner slot set already fills the perspective and component-context slots.

Clause-to-test table (TC-071 against LLR-071):

| LLR-071 clause | Test (`tests/test_plan_briefs.py`) |
|---|---|
| only allowlisted cells and the round's own texts; nothing else reaches the briefs (status, log, self-assessment, any other registry cell) | `test_a_round_composes_each_brief_from_the_allowlist_alone` (no sentinel in any of the six briefs; the goal brief in all; the title in the arbiter's); `test_assembled_brief_has_registry_material_never_sentinel` |
| the planner brief alone also from the perspective block and the component context | `test_a_round_composes_...` (both in the planner's briefs, neither in the critic's or arbiter's) |
| the requirement surface: id, title, requirement text | `test_build_surface_reads_only_the_two_registries` |
| the interface surface: its six cells and no other | `test_if_surface_no_longer_hands_a_planner_the_retired_status_column`, `test_if_surface_carries_no_rationale_notes_or_component_cell` |
| example rows contribute nothing | `test_build_surface_reads_only_the_two_registries` |
| strict slots; an unknown or unfilled slot rejected | `test_unfilled_placeholder_raises_and_names_it`, `test_unknown_slot_key_raises_and_names_it`, `test_assemble_fills_every_placeholder` |
| an override template, else the shipped one | `test_prompt_map_override_wins_over_kit_template` |

### LLR-639 (Drafted)

- **detail, before** (the last two sentences): "When the rows, the component
  headers or the contract bodies cannot be read, the block is one line naming
  what could not be read, and the worker assignment brief and the single-plan
  brief still render; the dual-plan planner's round, which refuses an
  unreadable requirement or interface registry before its brief is composed,
  is not changed."
- **detail, after** (the same two sentences' place; the rest word for word):
  "When the requirement, design-row, test-case, interface or component
  registry, the component headers or the contract bodies cannot be read, the
  block is one line naming what could not be read, and the worker assignment
  brief and the single-plan brief each still render, carrying it. The
  dual-plan planner's brief carries that one line and still composes when
  the component headers or the contract bodies cannot be read; when any of
  those five registries cannot be read, the planner's round stops before its
  brief is composed."
- **rationale, before:** "... The block informs and authorizes nothing, so a
  context that cannot be derived says why in the brief rather than stopping
  the build, and nothing beyond the rows, headers and bodies reaches the
  runner through it."
- **rationale, after:** "... The block informs and authorizes nothing, so a
  context that cannot be derived says why in the brief rather than stopping
  it; the planner's round stopping on an unreadable registry is the round's
  own, not the block's. No interface row carries a brief's content, so this
  row constrains none; the rows stating the briefs it places the block in
  are LLR-061 (the worker assignment brief), LLR-313 (the single-plan,
  critique and reviewer briefs) and LLR-071 (the dual-plan planner's,
  critic's and arbiter's briefs)." The dropped clause restated SR-254's
  inclusion rule, the reason the sitting returned SECURITY for.
- `hat_refs` `["INTEGRITY-RECOVERABILITY"]` (commit 1); `constrains` stays
  absent. Against SR-254: its "that alone stops no brief from rendering"
  holds, since the round's stop is its own registry reads, not the block.

### TC-759 (Drafted)

- **method, before** (the tail): "... then make the interface registry
  unparseable, then, the registries readable, the contract reader fail, then
  the header census fail, rendering the worker and single-plan briefs again
  each time."
- **method, after** (the tail): "... then make the requirement, design-row,
  test-case, interface and component registries unparseable in turn, then,
  the registries readable, the contract bodies and then the component headers
  unreadable, rendering the worker and single-plan briefs again each time;
  then make the contract bodies and then the component headers unreadable,
  composing the planner's brief each time; then make each of the five
  registries unparseable in turn and run the planner's round."
- **expected, before** (the last sentence): "With the interface registry
  unparseable, the contract reader failing or the header census failing, the
  worker and single-plan briefs each render, their block one line naming what
  could not be read: the interface registry, the contract bodies or the
  component headers."
- **expected, after** (from that sentence on): "With any of the five
  registries unparseable, the contract bodies unreadable or the component
  headers unreadable, the worker and single-plan briefs each render, their
  block one line naming what could not be read: the registry's file, the
  contract bodies or the component headers. With the contract bodies or the
  component headers unreadable, the planner's brief composes, its block the
  one line naming them. With any of the five registries unparseable, the
  planner's round composes no brief."
- `verifies` stays LLR-639, LLR-313, LLR-071; the LLR-313 single-plan arm and
  the LLR-071 planner arm are kept word for word.
- **The tests** (`tests/test_component_context.py`):
  `test_an_unreadable_registry_renders_one_line_and_the_brief` is
  parametrized over the five registries (it read the interface registry
  alone); new `test_the_planner_brief_composes_with_one_line_when_bodies_or_headers_fail`
  (bodies, headers) and
  `test_an_unreadable_registry_stops_the_planner_round_before_its_brief`
  (the five registries). The last asserts only that no planner brief is
  composed: the round pages on the requirement and interface registries, and
  on the design-row, test-case and component registries it exits uncaught at
  its round-directory allocation, leaving an empty round directory. That
  exit is the filed defect's (the coordinator's ruling), so the case catches
  it and asserts nothing of it. `evidence` regenerated: "evidence regenerated
  for TC-759".

Clause-to-test table (TC-759 against LLR-639; the LLR-313 and LLR-071 arms
unchanged):

| LLR-639 clause | Test (`tests/test_component_context.py`) |
|---|---|
| the worker brief: after the joins, before the diff | `test_the_worker_brief_carries_the_block_between_the_joins_and_the_diff` |
| the single-plan brief: after its cited inputs | `test_the_single_plan_brief_carries_the_block_after_its_inputs` |
| the planner's brief among its inputs; an operator template without the slot composes without it | `test_the_planner_brief_carries_the_block_and_an_older_override_composes` |
| each carries the block as rendered | the three above (byte for byte) |
| the critic's, arbiter's, critique's and reviewer's briefs carry none | `test_no_judge_brief_declares_the_slot` |
| any of the five registries unreadable: one line, worker and single-plan render | `test_an_unreadable_registry_renders_one_line_and_the_brief` (five cases) |
| headers or bodies unreadable: one line, worker and single-plan render | `test_a_failing_contract_reader_renders_one_line_and_the_briefs`, `test_a_failing_header_census_renders_one_line_and_the_briefs` |
| headers or bodies unreadable: the planner's brief carries the one line and composes | `test_the_planner_brief_composes_with_one_line_when_bodies_or_headers_fail` (two cases) |
| any of the five registries unreadable: the planner's round stops before its brief | `test_an_unreadable_registry_stops_the_planner_round_before_its_brief` (five cases) |

### Breakage proofs (the same driver; one line replaced byte for byte, the file restored, `git status --porcelain` unchanged after each)

| Test | One-line breakage | What failed |
|---|---|---|
| `test_a_round_composes_each_brief_from_the_allowlist_alone` (TC-071) | `plan_briefs.py`: `"SR_SURFACE": _sr_surface(spine_carrier.load(root / SR_CSV, "SR-ID")),` -> `... + (root / "docs/status.md").read_text(),` | `assert 'TOPSECRET-S...MENT-LEAK-42' not in 'You are an ...'` (the status surface in the planner's brief) |
| same | `plan_briefs.py`: `for c in IF_SURFACE_COLUMNS` -> `for c in IF_SURFACE_COLUMNS + ("Notes",)` | `assert 'CELL-OUTSID...ALLOWLIST-77' not in ...`, `... ll form \| CELL-OUTSIDE-THE-ALLOWLIST-77 \|` (a cell outside the allowlist) |
| same | `plan_runner.py`, the critic's fill: `"GOAL_BRIEF": goal_text,` -> `"GOAL_BRIEF": goal_text + hat_slots.get("HAT_QUESTIONS", ""),` | `assert 'PERSPECTIVE-QUESTION-MARK?' not in 'You are a p...'` (the perspective block in the critic's brief) |
| same | `plan_runner.py`, the arbiter's fill: `"GOAL_BRIEF": goal_text,` -> `"GOAL_BRIEF": goal_text + hat_slots.get("COMPONENT_CONTEXT", ""),` | `assert 'Component c...ents SR-001:' not in 'You are the...'` (the component context in the arbiter's brief) |
| same | `plan_runner.py`: `"OPERATOR_PROMPT": (row.get("Title") or wi).strip(),` -> `"OPERATOR_PROMPT": wi,` | `assert 'ROUND-TITLE-MARK' in 'You are the arbiter ...'` |
| `test_an_unreadable_registry_renders_one_line_and_the_brief` (TC-759, five cases) | `component_context.py`: `except (Exception, SystemExit) as exc:` -> `except Exception as exc:` | `5 failed`, each `SystemExit: spine_carrier: ...<the registry> does not parse as TOML ...` |
| `test_the_planner_brief_composes_with_one_line_when_bodies_or_headers_fail[bodies]` | `component_context.py`: `forms = _step(root, "the contract bodies", contract_home.effective_contracts, root)` -> `forms = contract_home.effective_contracts(root)` | `AssertionError: dual-plan hat template unreadable: scripts/a.py: the read failed` (the round pages instead of composing; `1 failed, 1 passed`) |
| same `[headers]` | `component_context.py`: `headers = _step(root, "the component headers", arch_inputs.component_headers, root)` -> `headers = arch_inputs.component_headers(root)` | the same, on the headers case (`1 failed, 1 passed`) |
| `test_an_unreadable_registry_stops_the_planner_round_before_its_brief` (five cases) | `spine_carrier.py`: `if rows is None:` (in `load`) -> `if (rows := rows or []) is None:` (an unparseable registry reads as no rows) | `5 failed`, each `assert ['You are an ... contract.\n'] == []` (a planner brief composed) |
| same | `plan_artifacts.py`: `trace.bump_watermark(root)` (in the round-directory allocation) -> `pass` | `3 failed, 2 passed`: the design-row, test-case and component cases compose a brief; the requirement and interface cases still stop at the round's own read of them |

One breakage did not fail and is recorded as what it shows: replacing the
round's surface read (`surface = plan_briefs.build_surface(root)` -> `surface
= {"SR_SURFACE": "", "IF_REGISTRY": ""}`) leaves all five round cases passing
(`5 passed`), because the round-directory allocation reads every registry
again before any brief is composed. The stop on the requirement and
interface registries has two guards; the carrier breakage above defeats both.

### No behaviour change

Run A2: `.venv/Scripts/python.exe -I D:/rt1134/ast_same.py . 122a91fe4 HEAD
project-trajectory/scripts` after commit 2 (HEAD `910a6a37b`): `same 0
differs 0`. No script file changed on the branch. The Deliverable quotes A2.

### The final dry run (Done-when 3)

In the throwaway clone `D:/rt1134/dry`, reset to commit 1 with commit 2's
staged tree applied: `dryrun1134.py flip` (`flipped 3 row(s) in
docs/requirements/low-level-requirements.toml: LLR-635, LLR-638, LLR-639`;
`flipped 3 row(s) in docs/test/test-cases.toml: TC-755, TC-758, TC-759`, each
asserted `Drafted` first); `dryrun1134.py copy` (`record copy written:
docs/archive/last_accepted/docs/requirements/low-level-requirements.toml,
docs/archive/last_accepted/docs/test/test-cases.toml`; `left owed: LLR-071,
TC-071`); `intake.py snapshot --reaccepts LLR-071,TC-071` (`intake: snapshot:
2 registry file(s) copied to docs/archive/last_accepted (RE-ACCEPTED:
LLR-071, TC-071 — recorded in the snapshot's stamp)`); `trace.py --root .
--strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0
integrity=0 verified-mechanized=136 verified-demonstrated=7
verified-vouched=0 drafts=17 budgets=4 budget-findings=0 components=4
component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1
paraphrase-advisories=2 domain-advisories=5.` No line of its output names a
row of the chain, LLR-071 or TC-071. No finding, so nothing to repeat.

### The accepted rows, again

SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757, TC-760, LLR-313 and
LLR-581 are unchanged, and TC-758 too. LLR-313's single-plan brief is the one
LLR-639 names it for, and LLR-061's worker assignment brief likewise; neither
needed a word. LLR-168 is unchanged and agrees with the amended LLR-071
(above).

### Checks before commit 2

- `trunk_step.py --root . --regen`: every generator `ok`; the regenerated
  views staged.
- Run R4, `run_menu.py iterate` (all staged, the record without its commit-2
  part): `focus tests/test_component_context.py`, `tests/test_plan_briefs.py`
  (changed) and `tests/test_trace_rules.py` (names the design-row registry);
  `UNMAPPED docs/test/test-cases.toml (named by 48 test files: too broad to
  focus)`; `trace.py --strict | Traceability: SN=31 SR=144 LLR=409 TC=489
  orphans=0 integrity=0 ... drafts=23`; `check_trajectory: clean (1131 work
  item(s), 1010 done (89%), 37 cancelled, graph acyclic).`; `check_docs: OK -
  3960 doc(s), 3948 intra-repo link(s), 0 broken.`; `tests | 149 passed in
  40.02s`; `iterate: passed in 40.7s wall.`
- Run R5, those 48 modules (the 46 of R3 with `tests/test_component_context.py`
  and `tests/test_plan_briefs.py`, which now name the case registry), the
  whole-tree tests (`test_import_layers`, `test_module_size_ratchet`,
  `test_complexity_ratchet`, `test_resync_pack`; `test_dogfood_sync` among
  the 48) and `test_trace_rules`, 53 modules, `-n 6`: `2494 passed, 1
  skipped, 7 warnings in 6898.49s (1:54:58)` (the machine shared with
  another builder's run).
- Run R6, `run_menu.py iterate` again once this section was written, on the
  tree committed as `910a6a37b`: the same lint lines, `tests | 149 passed in
  44.06s`, `iterate: passed in 168.6s wall.` (its `check_docs` step took
  168.6s). The Deliverable and the log fragment quote R6; R4 differs from it
  only in the record and in the time taken.

## The runs: commands, revisions and figures

Every run whose figure the Deliverable or the log fragment quotes, and every
other run of the same command, with the tree it ran on. `py` is
`.venv/Scripts/python.exe` from the worktree root; `pytest` is `py -m pytest`.
A "pre-" tree is the working tree on the named commit before the next commit
was staged; a "committed" tree is the staged tree that became that commit
(the record aside where said).

The 46 modules naming `docs/test/test-cases.toml` (iterate's own whole-word
match over `tests/test_*.py`, the list it left unmapped) at commit 1:
`test_accepted_risk.py test_adjudicate_act.py test_adjudicate_brief.py
test_assumption_gate.py test_assumption_observation_briefs.py
test_assumption_rules.py test_audit.py test_baseline_snapshot.py
test_bootstrap.py test_brief_egress_conventions.py test_cell_classes.py
test_check_test_first.py test_checker_census.py test_consolidate.py
test_constrains.py test_contract_home.py test_derive_stage.py
test_dogfood_sync.py test_evidence_join.py test_gen_cases.py
test_gen_components.py test_id_watermark.py test_integrate_admission.py
test_llr_trace_cells.py test_mapping_purpose.py test_migrate_carrier.py
test_migrate_vocabulary.py test_observation_writer.py test_parent_first.py
test_plan_coverage.py test_plan_pass.py test_rejudge.py
test_release_assumptions.py test_retire.py test_review_set.py
test_role_home.py test_rule_sync.py test_snapshot_readers.py
test_spine_carrier.py test_spine_rules.py test_stack_profile.py
test_test_evidence.py test_trace_briefs.py test_traj_views.py
test_trajectory_arch.py test_trunk_step.py` (each under `tests/`). At
commit 2 the list is 48: these and `test_component_context.py` and
`test_plan_briefs.py`.

| Run | Command | Tree | Figures | Quoted in |
|---|---|---|---|---|
| P1 | `pytest tests/test_component_context.py -q -p no:cacheprovider --basetemp D:/rt1134/pt/cc` | pre-`5e1230da1` (on `122a91fe4`: LLR-635's and TC-755's text and the new TC-755 test, before `ruff format`, which changed layout only) | `29 passed in 1.57s` | Deliverable |
| A0 | `py -I D:/rt1134/ast_same.py . 122a91fe4 HEAD project-trajectory/scripts` | HEAD `122a91fe4`, before commit 1 | `same 0 differs 0` | record |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` | committed `5e1230da1`, the record holding its first part only | `103 passed in 87.38s (0:01:27)`; `iterate: passed in 88.5s wall.` | record |
| R3 | `pytest <the 46> tests/test_component_context.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_resync_pack.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1134/pt/mods` (51 modules) | as R1 | `2390 passed, 1 skipped, 7 warnings in 2731.98s (0:45:31)` | Deliverable, fragment |
| D1 | the preliminary dry run (its section above): `dryrun1134.py flip`, `copy`, `intake.py snapshot --reaccepts LLR-071,TC-071`, `trace.py --root . --strict` in `D:/rt1134/dry` | `122a91fe4` with R1's staged tree applied | exit 0, `orphans=0 integrity=0 ... drafts=17` | record |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` | committed `5e1230da1` | `103 passed in 45.19s`; `iterate: passed in 45.9s wall.` | Deliverable, fragment |
| A1 | as A0 | HEAD `5e1230da1` | `same 0 differs 0` | record |
| B1 | `py -I D:/rt1134/breakage.py . <1, 1b, 2, 3, 4>` | pre-`5e1230da1` (the rows and the test it commits), each with one line replaced, then restored | commit 1's breakage table | Deliverable |
| P2 | `pytest tests/test_plan_briefs.py -q -p no:cacheprovider --basetemp D:/rt1134/pt/pb -k allowlist_alone` | pre-`910a6a37b` (on `5e1230da1`: the TC-071 round test only) | `1 passed, 34 deselected in 0.70s` | Deliverable |
| P3 | `pytest tests/test_component_context.py tests/test_plan_briefs.py -q -p no:cacheprovider --basetemp D:/rt1134/pt/cc` | pre-`910a6a37b` (both test changes, formatted; the rows not yet edited) | `75 passed in 2.12s` | Deliverable |
| B2 | `py -I D:/rt1134/breakage.py . <A, B, C, D, E, F, G1, G2, H1, H2, H3>` (output with `PYTHONIOENCODING=utf-8`) | pre-`910a6a37b` (the tests and the rows), each with one line replaced, then restored | commit 2's breakage table | Deliverable |
| R4 | `py project-trajectory/scripts/run_menu.py iterate` | committed `910a6a37b`, the record without its commit-2 part | `149 passed in 40.02s`; `iterate: passed in 40.7s wall.` | record |
| R5 | `pytest <the 48> tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_resync_pack.py tests/test_trace_rules.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1134/pt/mods` (53 modules) | as R4 (the record's commit-2 part was written while it ran; no test reads the record) | `2494 passed, 1 skipped, 7 warnings in 6898.49s (1:54:58)` | Deliverable, fragment |
| D2 | the final dry run (its section above), the same four commands in `D:/rt1134/dry` | `5e1230da1` with R4's staged tree applied | exit 0, `orphans=0 integrity=0 ... drafts=17 ... interface-findings=0` | Deliverable, fragment |
| R6 | `py project-trajectory/scripts/run_menu.py iterate` | committed `910a6a37b` | `149 passed in 44.06s`; `iterate: passed in 168.6s wall.`; `check_trajectory: clean (1131 work item(s), 1010 done (89%), ...)`; `trace.py --strict` `orphans=0 integrity=0 ... drafts=23` | Deliverable, fragment |
| A2 | as A0 | HEAD `910a6a37b` | `same 0 differs 0` | Deliverable, fragment |
| R7 | `py project-trajectory/scripts/run_menu.py iterate` | committed `a1e2cbb10`, the Deliverable's two close-out figures not yet filled in | `iterate: no test - the change is records or lint-held state`; `iterate: passed in 21.2s wall.` | record |
| R8 | `py project-trajectory/scripts/run_menu.py iterate` | committed `a1e2cbb10` | `iterate: no test ...`; the four lints `ok`; `check_trajectory: clean (1131 work item(s), 1011 done (89%), 37 cancelled, graph acyclic).`; `iterate: passed in 21.0s wall.` | Deliverable |
| A3 | as A0 | HEAD `a1e2cbb10` | `same 0 differs 0` | record |

Where a command ran twice on one commit (R1 and R2, R4 and R6, R7 and R8),
the Deliverable and the fragment quote the later run, the one on the
committed tree; the earlier differs only in the record or the Deliverable's
figures, and in the time taken. At `a1e2cbb10` the Deliverable quoted R7's
`21.2s`; review round 1 corrected it to R8's `21.0s`.

## Review round 1 (the coordinator, 2026-12-08)

Over `122a91fe4..a1e2cbb10`. OpenAI Sol (low, the whole diff): APPROVE.
Gemini Hydrogen (high, the prose): one MINOR, adopted by the coordinator. The
Deliverable's and the log fragment's test figures pointed here for their
commands and revisions, but this record quoted the other iterate run of each
commit (`87.38s` / `88.5s wall`, `40.02s` / `40.7s wall`). It also left out
`29 passed in 1.57s`, `1 passed, 34 deselected in 0.70s`, `75 passed in
2.12s` and the close-out's wall time, and gave no exact command or revision
for the 51- and 53-module runs. The fix touches records only: this record
labels every run and keeps both runs where a command ran twice; the run
table above gives each run's command, tree and figures; the Deliverable and
the fragment quote exactly those runs, naming them; and the close-out's
figure is now R8's `21.0s`. No row, test or code changed.
