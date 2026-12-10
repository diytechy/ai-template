# WI-1143 build record: TC-758's fixture forces each ordering key; TC-071 closes its hat-vocabulary and planner-brief conditions

- **Branch:** `maint/wi-1143`, cut at `2e352fa3e`; `planmode = "none"` (no
  plan: the spec's Context settles each point).
- **Specref:** the forty-second sitting's verdict,
  `docs/reviews/wi-1142-adjudicate-42nd-sitting/001-ADJUDICATE-ed46440.md`
  (TC-758's RETURN line, TC-071's MEANING line, both Dispositions drafts);
  the critique `docs/reviews/2026-12-10-scope-critiques/WI-1143.md` (both
  critics APPROVE, nothing to dispose).
- **Builder:** one Opus builder sub-agent, 2026-12-10, in the worktree
  `D:/ai-template-wt-wi1143`, scratch under `D:/rt1143/`.
- **Ids:** none minted. No status moved and no snapshot was taken in the
  worktree. No code changed (S3): every new or changed assertion passed on
  the code as it is. No decisions record: every choice is the spec's or the
  brief's, or stated in a row.

## 1. The commits

- `ced6600f7`: TC-758's and TC-071's method and expected, their tests
  (`tests/test_component_context.py`, `tests/test_plan_briefs.py`), the
  regenerated views (`PROJECT_STATE.html`, `docs/open-items.html`,
  `docs/ratify/CURRENT.md`, `docs/stage`).
- The commit after it: this record, the spec's Deliverable, its move to
  `docs/archive/work/complete/` and the log fragment.

## 2. TC-758: what changed in the tests

- **The ordering fixture.** The component holding three of the work item's
  requirements is now CMP-40 (was CMP-20), numbered above every other
  component, and owns one reached interface, fewer than the next
  component's two; the owner of two reached interfaces stays CMP-30, above
  nine and ten; the last two stay CMP-9 and CMP-10. The assertion now reads
  `("CMP-40", 3, 1), ("CMP-30", 1, 2), ("CMP-9", 1, 1), ("CMP-10", 1, 1)`
  and the rendered heads `CMP-40, CMP-30, CMP-9, CMP-10`. Ordering by number
  alone gives CMP-9, CMP-10, CMP-30, CMP-40; ordering by reached interfaces
  before requirements held gives CMP-30 first.
- **An unplaced list longer than ten.** The reached-none case
  (`test_cited_requirements_reaching_no_component_are_named_in_one_line`)
  now has SR-1 and the twenty-two design rows below it reaching no
  component: the opening line, then 23 unplaced identifiers in three lines,
  of ten, ten and three (asserted), each line opening with the unplaced
  label (asserted by exact equality of the lines). It was one design row.
- No test renamed, none added or removed; the evidence regeneration
  (`trace.py --root . --regen-evidence`) printed `trace: every evidence cell
  is current`, so TC-758's evidence cell is unchanged.

## 3. TC-071: what changed in the tests

The facts the spec asked to read from the code held: the first assembly
(`test_an_assembled_brief_carries_no_sentinel`,
`test_planner_and_critic_embed_the_if_registry`) fills the planner's
perspective and context slots empty over the shipped templates with no
roster; the override test only loaded a planner template declaring the goal
slot (it assembled nothing); the round declares a roster, loads no
override and uses the shipped templates. None was found false.

- **The override, for each brief (the claim kept, not narrowed).** The old
  `test_prompt_map_override_wins_over_kit_template` is replaced by
  `test_each_brief_strictly_fills_its_own_override_or_the_shipped_template`,
  parametrized over the planner, critic and arbiter. For each, an operator
  override file declaring exactly the slots the hat's shipped template
  declares (for the planner, its perspective and context slots too, filled
  empty; no roster) is loaded through the loader and filled through the
  strict assembler: the brief equals the override filled, line for line,
  and carries no sentinel. Without the override the hat's own shipped
  template fills (the brief opens with that template's opening line).
  Through each of the six templates, a fill with the goal slot left
  unfilled and a fill with an unknown slot each fail naming the slot.
- **The planner-brief condition, closed in the round.** The planner's
  briefs now must carry the context's opening line followed by the reached
  component's line (`CMP-001 the first: holds 1 of the work item's
  requirements`), so a context reaching no component no longer passes (the
  old opening-line check was a substring of the reached-none line too: run
  O1 below). The critic's and arbiter's briefs also must not carry that
  component line. The perspective-block assertions are unchanged.
- No planner brief through an override lacking a slot is asserted: that is
  LLR-639's case, TC-759's test (breakage X below shows it is that test,
  not TC-071's, that catches it).
- TC-071's evidence is its module (`tests/test_plan_briefs.py`, the module
  tag); the regeneration left it unchanged.
- Each new phrase of the Expected checked against LLR-071's detail: "the
  three briefs, the planner's, the critic's and the arbiter's" (LLR-071:
  "the planner, critic and arbiter briefs", "the three briefs"); "strictly
  fills its own template: an operator's override template or, without one,
  the shipped template" ("Each brief strictly fills its template's slots,
  loading an operator's override template or, without one, the shipped
  template"); "an unknown or unfilled slot fails" ("an unknown or unfilled
  template slot is rejected"); "the planner's briefs ... carry the
  perspective block and the work item's component context; the critic's
  and the arbiter's carry neither" ("The planner brief alone is also built
  from the perspective block ... and the work item's component context").
  The round's conditions (shipped template, roster declared, requirement
  reaching a component) are the Method's fixture, not an added obligation.
  No "hat vocabulary", no "override keys are stable", no unknown-hat
  refusal.

## 4. The breakage proofs

Each is one line of a shipped script replaced byte for byte, the named
test modules run, the file restored and checked (its bytes and `git status`
as before): `py -I D:/rt1143/breakage.py <worktree> <case>`, log
`D:/rt1143/breakage-c1.log` (run B2, on commit 1's tree; B1, the same
cases before TC-071's last wording edit, gave the same failures). Every case printed `restored: True; tree
unchanged: True`. TC-758's cases ran `tests/test_component_context.py`
(43 tests: TC-755 to TC-760); TC-071's ran `tests/test_plan_briefs.py` (35
tests).

**TC-758** (`project-trajectory/scripts/component_context.py`):

- **(a) ordering by component number alone.**
  `- entries.sort(key=lambda c: (-c.held, -len(c.interfaces), _order_key(c.id)))`
  / `+ entries.sort(key=lambda c: _order_key(c.id))`:
  `At index 0 diff: ('CMP-9', 1, 1) != ('CMP-40', 3, 1)`;
  `FAILED ...::test_components_order_by_held_then_interfaces_then_number`;
  `1 failed, 42 passed`. No other TC-758 test fails.
- **(b) reached interfaces before requirements held.**
  `+ entries.sort(key=lambda c: (-len(c.interfaces), -c.held, _order_key(c.id)))`:
  `At index 0 diff: ('CMP-30', 1, 2) != ('CMP-40', 3, 1)`; the same one
  test; `1 failed, 42 passed`. No other TC-758 test fails.
- **(c) the list's line length.** `- _IDS_A_LINE = 10` / `+ _IDS_A_LINE =
  11`: `At index 1 diff: 'Unplaced (no placement interface): SR-1, LLR-1,
  LLR-2, LLR-3, LLR-4, LLR-5, LLR-6, LLR-7, LLR-8, LLR-9, LLR-10' !=
  'Unplaced (no placement interface): SR-1, LLR-1, ...'`; `FAILED
  ...::test_cited_requirements_reaching_no_component_are_named_in_one_line`;
  `2 failed, 41 passed`. The other TC-758 test failing:
  `test_a_block_whose_lists_pass_the_bound_ends_with_a_left_out_line` (the
  3,000 unknowns, ten a line: `assert False ... where False = all(...)`).
- **(d) the label on a list's first line only** (the changed assertion's
  "each line naming them unplaced").
  `- "{}: {}".format(label, ", ".join(ids[n : n + _IDS_A_LINE]))` /
  `+ "{}: {}".format(label if n == 0 else "", ", ".join(ids[n : n + _IDS_A_LINE]))`:
  `At index 2 diff: ': LLR-10, LLR-11, LLR-12, LLR-13, LLR-14, LLR-15,
  LLR-16, LLR-17, LLR-18, LLR-19' != 'Unplaced (no placement interface):
  LLR-10, ...'`; the same test; `2 failed, 41 passed`, the other again the
  3,000-unknown test.

**TC-071:**

- **T1, the override ignored by the loader** (`plan_briefs.py`):
  `- path = Path(override) if override else PROMPTS / HAT_KEYS[hat]` /
  `+ path = PROMPTS / HAT_KEYS[hat]`:
  `AssertionError: assert 'You are an i...e contract.\n' == 'OPERATOR
  OVE...wlist only.\n'` (the planner; the critic's diff in B1: `- OPERATOR
  OVERRIDE FOR DUALPLAN-CRITIC` / `+ You are a plan critic. ...`); `FAILED
  ...::test_each_brief_strictly_fills_its_own_override_or_the_shipped_template`
  for each of the three hats; `3 failed, 32 passed`.
- **T2, every hat given the planner's shipped template** (its own
  template): `+ path = Path(override) if override else PROMPTS /
  HAT_KEYS[HAT_PLANNER]`: `ValueError: DUALPLAN-CRITIC: unknown slot(s)
  COVERAGE_REPORT, PLAN, RUBRIC — the template declares COMPONENT_CONTEXT,
  CRITIQUE, GOAL_BRIEF, HAT_QUESTIONS, IF_REGISTRY, OWN_PLAN, SR_SURFACE`
  (and the arbiter's alike); the new test for the critic and the arbiter,
  and also `test_an_assembled_brief_carries_no_sentinel` (critic, arbiter),
  `test_planner_and_critic_embed_the_if_registry` and the round test; `6
  failed, 29 passed`.
- **T3, an unknown slot accepted** (`prompts.py`, the strict check the
  assembler calls): `- unknown = sorted(provided - present)` / `+ unknown =
  []`: `Failed: DID NOT RAISE ValueError`; the new test for all three hats
  and `test_unknown_slot_key_raises_and_names_it`; `4 failed, 31 passed`.
- **T4, an unfilled slot not refused:** `- unfilled = sorted(present -
  provided)` / `+ unfilled = []`: `KeyError: 'GOAL_BRIEF'`; the new test for
  all three hats and `test_unfilled_placeholder_raises_and_names_it`
  (`KeyError: 'BETA'`); `4 failed, 31 passed`.
- **T5, the planner's perspective block left empty in the round**
  (`plan_runner.py`): `- return plan_briefs.hat_surface_for_work_item(root,
  row)` / `+ return {plan_briefs.HAT_QUESTIONS_SLOT: ""}`: `AssertionError:
  assert 'PERSPECTIVE-QUESTION-MARK?' in 'You are an independent planner.
  ...'`; `FAILED ...::test_a_round_composes_each_brief_from_the_allowlist_alone`;
  `1 failed, 34 passed`.
- **T6, the planner's component context left empty in the round:**
  `- return {COMPONENT_CONTEXT_SLOT: agent_brief.work_item_context(root,
  wi, row)}` / `+ return {COMPONENT_CONTEXT_SLOT: ""}`: `assert ('Component
  context of WI-9, derived from its requirements SR-001:' + "\nCMP-001 the
  first: holds 1 of the work item's requirements") in 'You are an
  independent planner. ...'`; the round test; `1 failed, 34 passed`.
- **T7, the context reaching no component** (`component_context.py`):
  `- owned = _owned(wanted, ifs, cmps, unknown)` / `+ owned = {}`: the same
  assertion fails (the block now opens "... SR-001: they reach no
  component."); the round test; `1 failed, 34 passed`. On the base's test
  (`2e352fa3e`, in the throwaway clone `D:/rt1143/old`) the same breakage
  passes: `1 passed in 0.96s` (run O1), so the changed assertion is what
  catches it.
- **T8, the critic's brief carrying the planner's slots** (`plan_runner.py`):
  `- "PLAN": plan_text[plan],` / `+ "PLAN": plan_text[plan] +
  str(hat_slots),`: `assert 'PERSPECTIVE-QUESTION-MARK?' not in 'You are a
  p... thorough.\n'`; the round test; `1 failed, 34 passed`.
- **T9, the arbiter's brief carrying them:** `- "OPERATOR_PROMPT":
  (row.get("Title") or wi).strip(),` / `+ "OPERATOR_PROMPT":
  (row.get("Title") or wi).strip() + str(hat_slots),`: `assert
  'PERSPECTIVE-QUESTION-MARK?' not in 'You are the...one">\n```\n'`; the
  round test; `1 failed, 34 passed`.
- **X, the brief's example "the context slot filled regardless of the
  template"** (`plan_runner.py`): `- if not
  plan_briefs.declares_slot(planner_tmpl, COMPONENT_CONTEXT_SLOT):` / `+ if
  False:`, run over both modules: every TC-071 test passes; the one
  failure is TC-759's
  `test_the_planner_brief_carries_the_block_and_an_older_override_composes`
  (`ValueError: DUALPLAN-PLANNER: unknown slot(s) COMPONENT_CONTEXT — the
  template declares CRITIQUE, GOAL_BRIEF, HAT_QUESTIONS, IF_REGISTRY,
  OWN_PLAN, SR_SURFACE`); `1 failed, 77 passed`. Every TC-071 assembly
  declares the slot (the shipped templates and the full override), so this
  breakage is LLR-639's case, as the spec says, and no TC-071 assertion
  is owed for it.

## 5. The changed cells, before and after

Only these four cells changed (the registry re-read with `tomllib`; every other
row and cell equal). The evidence, status, level and tier of both rows are
unchanged.

### TC-758 `method`

Before:

> Render blocks over derived contexts: a work item citing no requirement whose
> specification cites two interfaces components own; four components holding
> three, one, one and one of the work item's requirements, the second owning
> two reached interfaces and the third and fourth one each, the third and
> fourth numbered nine and ten; a context whose whole block measures exactly
> 12,000 characters, then 11,999, then 12,001, its last component padded
> through an interface's form; a context whose first component alone passes
> the bound and whose second is small; a context with 3,000 unknown
> identifiers; a work item citing no requirement and no interface, then one
> citing only a requirement naming no live row and one whose specification
> cites only an interface naming no live row; a work item whose requirements
> reach no component; a work item citing no requirement whose specification
> cites only an interface an external party owns; the opening line of a work
> item citing neither beside those of a work item whose requirements, and of
> one whose cited interfaces, reach no component, all under one work item's
> identifier; and the dual-plan planner's brief over a goal of 13,000
> characters beside a block at the bound.

After:

> Render blocks over derived contexts: a work item citing no requirement whose
> specification cites two interfaces components own; four components holding
> three, one, one and one of the work item's requirements, the first owning
> one reached interface, the second two and the third and fourth one each, the
> first numbered forty, above every other, the second thirty and the third and
> fourth nine and ten; a context whose whole block measures exactly 12,000
> characters, then 11,999, then 12,001, its last component padded through an
> interface's form; a context whose first component alone passes the bound and
> whose second is small; a context with 3,000 unknown identifiers; a work item
> citing no requirement and no interface, then one citing only a requirement
> naming no live row and one whose specification cites only an interface
> naming no live row; a work item whose requirement and the twenty-two design
> rows below it reach no component; a work item citing no requirement whose
> specification cites only an interface an external party owns; the opening
> line of a work item citing neither beside those of a work item whose
> requirements, and of one whose cited interfaces, reach no component, all
> under one work item's identifier; and the dual-plan planner's brief over a
> goal of 13,000 characters beside a block at the bound.

### TC-758 `expected`

Before:

> A block reaching a component opens with one line naming the work item and
> the requirements, or the cited interfaces, it was derived from. The
> components come in the order three held, then the one owning two interfaces,
> then number nine before number ten. At 12,000 and at 11,999 characters every
> component renders whole; at 12,001 the last renders one line giving its id,
> its name and its interface and file counts, and the block is at most 12,000
> characters. Past the bound the first and the small second both render one
> line. The 3,000 unknown identifiers fill lines of ten and the block ends, at
> most 12,000 characters long, with one line counting the lines left out. The
> block of the work item citing neither is one line saying the work item cites
> no live requirement and no live interface and so has no component context;
> the two citing only identifiers naming no live row open with that line,
> followed by their unknown lists. The work item whose requirements reach no
> component opens with one line naming the work item and those requirements
> and saying they reach no component, followed by its unplaced list; the one
> whose specification cites only the externally owned interface opens with one
> line naming the work item and that interface and saying it reaches no
> component. The citing-neither line differs from both of those lines. The
> planner's brief carries the goal whole.

After:

> A block reaching a component opens with one line naming the work item and
> the requirements, or the cited interfaces, it was derived from. The
> components come in the order three held, then the one owning two interfaces,
> then number nine before number ten. At 12,000 and at 11,999 characters every
> component renders whole; at 12,001 the last renders one line giving its id,
> its name and its interface and file counts, and the block is at most 12,000
> characters. Past the bound the first and the small second both render one
> line. The 3,000 unknown identifiers fill lines of ten and the block ends, at
> most 12,000 characters long, with one line counting the lines left out. The
> block of the work item citing neither is one line saying the work item cites
> no live requirement and no live interface and so has no component context;
> the two citing only identifiers naming no live row open with that line,
> followed by their unknown lists. The work item whose requirements reach no
> component opens with one line naming the work item and those requirements
> and saying they reach no component, followed by its unplaced list of twenty-
> three identifiers ten to a line, two lines of ten and then one of three,
> each line naming them unplaced; the one whose specification cites only the
> externally owned interface opens with one line naming the work item and that
> interface and saying it reaches no component. The citing-neither line
> differs from both of those lines. The planner's brief carries the goal
> whole.

### TC-071 `method`

Before:

> Assemble the planner, critic and arbiter briefs, through strict template
> variants, an operator override and the shipped templates, over a repository
> whose status surface and activity log hold one sentinel and whose interface
> registry holds another; then run a whole dual-plan round over a repository
> whose status surface, activity log and a self-assessment hold one sentinel
> and whose five spine registries each hold another, with a hats roster
> declared and the work item's requirement reaching a component, recording
> every planner, critic and arbiter brief. Each registry's sentinel sits in a
> cell that neither the allowlist nor the planner's component context carries:
> an interface's rationale in the assembled briefs; in the round, a
> requirement's and a component's rationale, a design row's detail, a test
> case's expected outcome and an interface's notes.

After:

> Assemble the planner, critic and arbiter briefs over a repository whose
> status surface and activity log hold one sentinel and whose interface
> registry holds another, with no hats roster declared: through the shipped
> templates, the planner's perspective and component-context slots filled
> empty; through an operator's override template for each brief that declares
> exactly the slots its shipped template declares, the planner's override thus
> declaring its perspective and component-context slots, again filled empty;
> and through each of those six templates once with a slot left unfilled and
> once with an unknown slot. Then run a whole dual-plan round, with no
> override, through the shipped templates, over a repository whose status
> surface, activity log and a self-assessment hold one sentinel and whose five
> spine registries each hold another, with a hats roster declared and the work
> item's requirement reaching a component, recording every planner, critic and
> arbiter brief. Each registry's sentinel sits in a cell that neither the
> allowlist nor the planner's component context carries: an interface's
> rationale in the assembled briefs; in the round, a requirement's and a
> component's rationale, a design row's detail, a test case's expected outcome
> and an interface's notes.

### TC-071 `expected`

Before:

> No brief carries anything outside its allowlist: no sentinel appears in any
> brief, each holding only allowlisted cells, the requirement surface giving
> each real row's id, title and requirement text and the interface surface its
> id, owner, requestors, consumers, channel and data, example rows dropped,
> and the round's own texts. The planner's briefs alone also carry the
> perspective block and the work item's component context; the critic's and
> the arbiter's carry neither. Each brief strictly fills an operator's
> override template or, without one, the shipped template, and an unknown or
> unfilled slot fails.

After:

> No brief carries anything outside its allowlist: no sentinel appears in any
> brief, each holding only allowlisted cells, the requirement surface giving
> each real row's id, title and requirement text and the interface surface its
> id, owner, requestors, consumers, channel and data, example rows dropped,
> and the round's own texts. Each of the three briefs, the planner's, the
> critic's and the arbiter's, strictly fills its own template: an operator's
> override template or, without one, the shipped template; an unknown or
> unfilled slot fails. In the round, the planner's briefs, composed through
> the shipped template with a hats roster declared and the work item's
> requirement reaching a component, carry the perspective block and the work
> item's component context; the critic's and the arbiter's carry neither.

## 6. The dry run (Done-when 3)

In a throwaway clone `D:/rt1143/dry` (`git clone --no-checkout` of the
worktree's repository, checked out at `2e352fa3e`, with commit 1's staged
diff applied by `git apply --index`; its tree `f1cf40b75`, the tree
`ced6600f7` then committed), each command from the clone's root with the
worktree's venv Python (`D:/rt1143/dry.log`). The script,
`D:/rt1143/dryrun1143.py`, is `D:/rt1139/dryrun1139.py` with its row list
cut to TC-758 alone (it asserts the row `Drafted` before the flip).

- `python -I D:/rt1143/dryrun1143.py . flip`: `flipped 1 row(s) in
  docs/test/test-cases.toml: TC-758`.
- `python -I D:/rt1143/dryrun1143.py . copy`: `record copy written:
  docs/archive/last_accepted/docs/test/test-cases.toml`; `left owed:
  TC-071`.
- `python project-trajectory/scripts/intake.py snapshot --reaccepts
  TC-071`: `intake: snapshot: 1 registry file(s) copied to
  docs/archive/last_accepted (RE-ACCEPTED: TC-071 — recorded in the
  snapshot's stamp)`; nothing left owed.
- `python project-trajectory/scripts/trace.py --root . --strict`: exit 0,
  `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0
  verified-mechanized=137 verified-demonstrated=7 verified-vouched=0
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=250 interface-findings=0 ac-advisories=1
  paraphrase-advisories=2 domain-advisories=5.` (no `drafts=` count: none
  left).

No line of its output names TC-758, TC-071, SR-254, LLR-638 or LLR-071; the
one line naming SR-155 is its standing advisory that it declares no Form
(listed beside SR-148 to SR-159). The clone's record copy then holds both
rows `Accepted`, each cell equal to the live row's. No finding, so no row
changed after it.

## 7. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is
`py -m pytest`. The 53 modules (`D:/rt1143/naming-tc-registry.txt` plus
five): the 49 test files iterate names for the unmapped test-case registry
(they hold `tests/test_component_context.py`, `tests/test_plan_briefs.py`
and `tests/test_dogfood_sync.py`) and the whole-tree tests
`tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
`tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py` and
`tests/test_resync_pack.py`. No module imports a changed script (none
changed), so no importer set was owed.

| Run | Command | Tree | Figures |
|---|---|---|---|
| P0 | `pytest tests/test_component_context.py tests/test_plan_briefs.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1143/pt/base` | `2e352fa3e` (the base) | `76 passed in 2.50s` |
| B1 | `py -I D:/rt1143/breakage.py <worktree> <case>`, the 14 cases (`D:/rt1143/breakage.log`) | the build's tests and code before TC-071's last wording edit and the views' regeneration | the same failures as B2 |
| O1 | T7 applied, then `pytest tests/test_plan_briefs.py::test_a_round_composes_each_brief_from_the_allowlist_alone -q -p no:cacheprovider --basetemp D:/rt1143/pt/old`, the worktree's venv, in the clone `D:/rt1143/old` | `2e352fa3e` with T7's one line | `1 passed in 0.96s` (the base's assertion misses it) |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` (`D:/rt1143/iterate-c1.log`) | `ced6600f7`'s staged tree `f1cf40b75` | `check_resync: OK, no shipped path changed (base 2e352fa3efa21a08899a12f6c0c7c9ac254d7a45)`; `check_docs: OK - 3993 doc(s), 3960 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ... drafts=1`; `check_trajectory: clean (1140 work item(s), 1020 done (89%), 37 cancelled, graph acyclic).`; `tests \| 94 passed in 35.28s`; `iterate: passed in 36.0s wall.` |
| P1 | `pytest tests/test_component_context.py tests/test_plan_briefs.py -q -n 6 -p no:cacheprovider --basetemp D:/rt1143/pt/two` | as R1 | `78 passed in 2.96s` |
| S1 | `py project-trajectory/scripts/trace.py --root . --strict`; `py project-trajectory/scripts/check_trajectory.py --root . --strict` | as R1 | both exit 0; `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 drafts=1 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ...`, no line naming TC-758 or TC-071; `check_trajectory: clean (1140 work item(s), 1020 done (89%), 37 cancelled, graph acyclic).` |
| M1 | `pytest <the 53 modules> -q -n 6 -p no:cacheprovider --basetemp D:/rt1143/pt/mods` (`D:/rt1143/mods-c1.log`, 01:47 to 02:24) | as R1 | `2471 passed, 1 skipped, 7 warnings in 2204.12s (0:36:44)`, exit 0 |
| B2 | `py -I D:/rt1143/breakage.py <worktree> <case>`, the 14 cases (`D:/rt1143/breakage-c1.log`) | as R1, one line replaced each time, then restored | section 4's figures; each `restored: True; tree unchanged: True`; `git write-tree` after: `f1cf40b75` |
| D1 | the dry run (section 6) | `2e352fa3e` + commit 1's staged diff in `D:/rt1143/dry` (tree `f1cf40b75`) | exit 0, `orphans=0 integrity=0 ... interface-findings=0`, no draft left |
| H1 | the commit hook | committing `ced6600f7` (tree `f1cf40b75`) | `RESULT: PASS`; every step `PASS` (`row-text-no-code`, `text-then-act`, `trajectory`, `registry-integrity` among them; `format`: `470 files already formatted`); its one warning the expected `TC-071: accepted cell(s) Expected, Method amended while Status stays put` |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` (`D:/rt1143/iterate-c2.log`) | the close-out's staged tree, before R2's own figures were written into this record, the Deliverable and the fragment | `iterate: 7 changed path(s) against ced6600f73`; `iterate: no test - the change is records or lint-held state`; `check_resync: OK, no shipped path changed (base 2e352fa3efa21a08899a12f6c0c7c9ac254d7a45)`; `check_docs: OK - 3995 doc(s), 3962 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ... drafts=1`; `check_trajectory: clean (1140 work item(s), 1021 done (90%), 37 cancelled, graph acyclic).`; `iterate: passed in 20.0s wall.` (staged tree `88c1bce24`) |

Every figure the Deliverable and the fragment quote is one of these rows'.
