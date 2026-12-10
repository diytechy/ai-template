# WI-1139 build record: the component-context block opens differently for a work item citing nothing; TC-071 holds to what LLR-071 states

- **Branch:** `maint/wi-1139`, cut at `856368c20`; `planmode = "none"` (no
  plan: the spec's Context settles the code change and every row's change).
- **Specref:** the fortieth sitting's verdict,
  `docs/reviews/wi-1138-adjudicate-40th-sitting/001-ADJUDICATE-22d027f.md`
  (LLR-638's RETURN line, TC-071's MEANING line, both Dispositions drafts).
- **Builders:** two Opus builder sub-agents, 2026-12-09. The first built
  deliverable (a) (the opening line, LLR-638, TC-758, the RESYNC entry, the
  regenerated views), ran its red-first, breakage, iterate and module runs
  and staged it, then stopped uncommitted when its coordinator's session
  ended. The second (this record's author) reviewed that staged work against
  the spec, the critique and the verdict, found no defect, reran the iterate
  checks on it and committed it as it stood, then built deliverable (b)
  (TC-071), the dry run and the close-out. The run table (section 10) names
  which builder ran each run.
- **Ids:** none minted. No status moved and no snapshot was taken in the
  worktree. There is no decisions record: every choice is the spec's or the
  brief's, or stated in a row (the one reading the spec left open, which line
  a work item citing only identifiers that name no live row opens with, is
  stated in LLR-638; section 5).

## 1. The commits

- `975a45f45`: deliverable (a). The opening line's two cases in
  `project-trajectory/scripts/component_context.py`, four TC-758 tests
  (replacing the one no-component test, whose two cases they carry on) and
  one changed assertion (the 3,000-unknown block's opening line) in
  `tests/test_component_context.py`, TC-061's golden
  `tests/golden/worker-prompt-one-row.txt` re-stamped, LLR-638's detail and
  rationale, TC-758's method, expected and evidence, the RESYNC entry, the
  regenerated views.
- `64948f9ca`: deliverable (b). TC-071's level, method and expected, its test
  module matched to them, the regenerated views.
- The commit after it: this record, the spec's Deliverable, its move to
  `docs/archive/work/complete/` and the log fragment.

## 2. Red first (deliverable a; the first builder's run)

The four new TC-758 tests, on the code as it was at `856368c20` (the old
`_opening`, whose every no-component case returned "WI-NNNN has no
component context."), from `D:/rt1139/red1.log`:

- `test_a_work_item_citing_neither_says_so_in_one_line`:
  `AssertionError: assert 'WI-1 has no ...nent context.' == 'WI-1 cites n...nent context.'`
  (`- WI-1 cites no live requirement and no live interface, so it has no component context.`
  / `+ WI-1 has no component context.`)
- `test_cited_requirements_reaching_no_component_are_named_in_one_line`:
  `At index 0 diff: 'WI-2 has no component context.' != 'Component context of WI-2, derived from its requirements SR-1: they reach no component.'`
- `test_cited_interfaces_reaching_no_component_are_named_in_one_line`:
  `- Component context of WI-3, derived from the interfaces its specification cites IF-3: they reach no component.`
  / `+ WI-3 has no component context.`
- `test_the_citing_neither_line_differs_from_each_reached_none_line`:
  `AssertionError: assert 'WI-1 has no component context.' != 'WI-1 has no component context.'`
- Summary: `4 failed, 39 deselected in 0.68s`.

The log does not hold the command line; its failures show the old line, so
the code was the base's. The test file's last write came 19 seconds after
that run and moved the asserts two lines down (the log cites lines 570, 590,
603 and 617; the committed file has them at 572, 592, 605 and 619); the
assertion text the log prints is the committed text.

Deliverable (b) added one assertion and no new test; it passed on the code
as it is (TC-071 states nothing the code lacks), so it has no red run; its
breakage is in section 4.

## 3. The fix (deliverable a)

`_opening` in `component_context.py`, the block's first line:

- no component reached and nothing cited that names a live row (the
  context's `cited` list is empty): `"{} cites no live requirement and no
  live interface, so it has no component context."`, then the unplaced and
  unknown lists as before;
- otherwise the derived-from line as before, `"Component context of {},
  derived from {} {}:"`, naming the cited ids (its requirements, or the
  interfaces its specification cites); when no component is reached it ends
  `" they reach no component."` after the colon.

The lists after the opening line, the components' order and the
12,000-character bound are unchanged. TC-061's golden
(`tests/golden/worker-prompt-one-row.txt`, a worker brief whose work item
cites one requirement naming no live row) is re-stamped to the
citing-neither line; its next line, `Unknown (no live row): SR-001`, is
unchanged. RESYNC entry: "The component-context block opens differently for
a work item citing nothing and for one whose citations reach no component
[since 856368c20]", kit-owned file `scripts/component_context.py`, no forced
migration; `check_resync: OK, 1 shipped path(s) changed; entry anchored at
856368c209674e7d182b54a7e932202959799d5d`.

## 4. The breakage runs

Each new or changed assertion passed on the fixed code, then one line of a
file was replaced byte for byte, the one test run, the file restored and
`git status --porcelain` compared (`tree unchanged: True` after every case).

Deliverable (a), the first builder's run, `python -I D:/rt1139/breakage.py
. <case>` on `975a45f45`'s staged tree (`D:/rt1139/breakage1.log`):

| Case | Line replaced (in `component_context.py`) | Test | Result |
|---|---|---|---|
| N1 | `return _CITES_NEITHER.format(wi)` -> `return "{} has no component context.".format(wi)` | citing neither | `1 failed`: `- WI-1 cites no live requirement and no live interface, so it has no component context.` / `+ WI-1 has no component context.` |
| N2 | `if not ctx.components and not ctx.cited:` -> `... and not ctx.unknown:` | citing neither (the identifiers naming no live row) | `1 failed`: `'Component context of WI-1, derived from its requirements : they reach no component.' != 'WI-1 cites no live requirement and no live interface, so it has no component context.'` |
| R | `return head if ctx.components else head + " they reach no component."` -> `return head` | cited requirements reaching none | `1 failed`: `'Component context of WI-2, derived from its requirements SR-1:' != '... SR-1: they reach no component.'` |
| I | `else "the interfaces its specification cites"` -> `else "its requirements"` | cited interfaces reaching none | `1 failed`: `+ Component context of WI-3, derived from its requirements IF-3: they reach no component.` |
| I2 | as R | cited interfaces reaching none | `1 failed`: `- cites IF-3: they reach no component.` / `+ cites IF-3:` |
| D | `if not ctx.components and not ctx.cited:` -> `if not ctx.components:` | the two lines differ | `1 failed`: `assert 'WI-1 cites no live requirement and no live interface, so it has no component context.' != 'WI-1 cites no live requirement and no live interface, so it has no component context.'` |
| B | as N1 | the 3,000-unknown block (its changed opening assertion) | `1 failed`: `+ WI-1 has no component context.` |
| G | as N1 | TC-061's golden (`tests/test_agent_loop_worker.py::test_the_one_row_prompt_renders_as_today`) | `1 failed`: `- WI-005 cites no live requirement and no live interface, so it has no component context.` / `+ WI-005 has no component context.` |

Deliverable (b), this builder's run, `PYTHONIOENCODING=utf-8 python -I
D:/rt1139/breakage2.py . T1` on `64948f9ca`'s staged tree
(`D:/rt1139/breakage2.log`):

| Case | Line replaced (in `plan_briefs.py`) | Test | Result |
|---|---|---|---|
| T1 | `"Data",` -> `"Data", "Rationale",` (the interface surface gaining the rationale cell) | `tests/test_plan_briefs.py::test_an_assembled_brief_carries_no_sentinel` | `2 failed, 1 passed in 0.47s`: the planner's and the critic's briefs, `'RATIONALE-THAT-MUST-NOT-REACH-A-BRIEF' is contained here: es.toml \| RATIONALE-THAT-MUST-NOT-REACH-A-BRIEF \|`; the arbiter's brief carries no interface surface and passes |

## 5. The rows: the before and after text of each changed cell

### LLR-638 (`Drafted`, returned): first acceptance

- **detail, before:** "The block opens with one line naming the work item
  and the requirements, or the cited interfaces, its context was derived
  from; when no component is reached it opens instead with one line saying
  the work item has no component context. The components follow, the one
  holding the most of the work item's requirements first, a tie going to the
  one owning more of the reached interfaces and then to the lower component
  number. Each renders whole while the block, with every later component on
  one line and the unplaced and unknown lists after them, stays within
  12,000 characters; from the first component that would pass that bound, it
  and every later one render one line each, giving the component's id, its
  name and its counts of reached interfaces and files. The unplaced and
  unknown lists follow, ten identifiers to a line. When the block would
  still pass 12,000 characters, it keeps its lines in order while they fit
  and ends with one line saying how many lines were left out, that line
  included in the bound. The bound applies to the block alone: no other part
  of a brief carrying it is cut."
- **detail, after:** "The block opens with one line naming the work item
  and the requirements, or the cited interfaces, its context was derived
  from; when they reach no component, the line says so. When the context was
  derived from no requirement and no interface, because the work item cites
  neither or because every identifier it cites names no live row, the block
  opens instead with one line saying the work item cites no live requirement
  and no live interface and so has no component context; this line differs
  from every line naming what a context was derived from. The components
  follow, [the rest unchanged, byte for byte, from "the one holding the most
  of the work item's requirements first" to "no other part of a brief
  carrying it is cut."]"
- **rationale, before:** "A brief has a reading budget, so the block is
  bounded, and the components holding most of the work item's requirements
  are the ones a builder needs whole first; a summarized component still
  names itself and its size, so nothing reached is silent. A line of its own
  for a context that reaches no component keeps an empty context from
  reading as a lost one."
- **rationale, after:** the same, with ", and a work item citing nothing
  reads apart from one whose citations reach no component, so a gap in the
  architecture is not mistaken for a work item with nothing to place."
  in place of the final full stop.
- `title`, `sr_refs`, `test_refs`, `status` (`Drafted`) and `phase`
  unchanged.

The one reading the spec left open: a work item whose every cited identifier
names no live row (a requirement, or, citing none, an interface its
specification cites) has a context derived from nothing, so the derived-from
line would name no id. LLR-638 puts it under the citing-neither line, which
says "no live requirement and no live interface", and LLR-636's unknown list
follows it as before.

### TC-758 (`Drafted`, accepted by WI-1133, waiting on LLR-638): first acceptance (its text changed)

- **method, before:** "Render blocks over derived contexts: [...]; a
  context with 3,000 unknown identifiers; a work item citing no requirement
  and no interface; a work item whose requirements reach no component; and
  the dual-plan planner's brief over a goal of 13,000 characters beside a
  block at the bound."
- **method, after:** "Render blocks over derived contexts: [...]; a context
  with 3,000 unknown identifiers; a work item citing no requirement and no
  interface, then one citing only a requirement naming no live row and one
  whose specification cites only an interface naming no live row; a work
  item whose requirements reach no component; a work item citing no
  requirement whose specification cites only an interface an external party
  owns; the opening line of a work item citing neither beside those of a
  work item whose requirements, and of one whose cited interfaces, reach no
  component, all under one work item's identifier; and the dual-plan
  planner's brief over a goal of 13,000 characters beside a block at the
  bound." ([...] is unchanged: "a work item citing no requirement whose
  specification cites two interfaces components own; four components holding
  three, one, one and one of the work item's requirements, the second owning
  two reached interfaces and the third and fourth one each, the third and
  fourth numbered nine and ten; a context whose whole block measures exactly
  12,000 characters, then 11,999, then 12,001, its last component padded
  through an interface's form; a context whose first component alone passes
  the bound and whose second is small")
- **expected, before:** "[...] The 3,000 unknown identifiers fill lines of
  ten and the block ends, at most 12,000 characters long, with one line
  counting the lines left out. Each work item reaching no component opens
  with the one line saying it has no component context, the second followed
  by its unplaced list. The planner's brief carries the goal whole."
- **expected, after:** "[...] The 3,000 unknown identifiers fill lines of
  ten and the block ends, at most 12,000 characters long, with one line
  counting the lines left out. The block of the work item citing neither is
  one line saying the work item cites no live requirement and no live
  interface and so has no component context; the two citing only
  identifiers naming no live row open with that line, followed by their
  unknown lists. The work item whose requirements reach no component opens
  with one line naming the work item and those requirements and saying they
  reach no component, followed by its unplaced list; the one whose
  specification cites only the externally owned interface opens with one
  line naming the work item and that interface and saying it reaches no
  component. The citing-neither line differs from both of those lines. The
  planner's brief carries the goal whole." ([...] is unchanged: from "A
  block reaching a component opens with one line" to "Past the bound the
  first and the small second both render one line.")
- **evidence:** regenerated from the tags (`trace.py --root .
  --regen-evidence`): `test_no_component_reached_says_so_in_one_line` gone
  (renamed and split), and `test_a_work_item_citing_neither_says_so_in_one_line`,
  `test_cited_requirements_reaching_no_component_are_named_in_one_line`,
  `test_cited_interfaces_reaching_no_component_are_named_in_one_line` and
  `test_the_citing_neither_line_differs_from_each_reached_none_line` added;
  the other six unchanged.
- `verifies`, `level` (`Unit`), `tier`, `status` (`Drafted`) unchanged.

Clause to test (TC-758's new clauses, `tests/test_component_context.py`):

| Clause | Test |
|---|---|
| citing neither: one line saying it cites no live requirement and no live interface and has no component context | `test_a_work_item_citing_neither_says_so_in_one_line` (the whole block equals that one line) |
| citing only identifiers naming no live row: that line, then the unknown list | the same test, a requirement `SR-9` and an interface `IF-404` |
| cited requirements reaching none: the derived-from line naming them, saying they reach no component, then the unplaced list | `test_cited_requirements_reaching_no_component_are_named_in_one_line` |
| a specification citing only an interface an external party owns: the derived-from line naming it, saying it reaches no component | `test_cited_interfaces_reaching_no_component_are_named_in_one_line` (the token read from a specification's text, the context's three lists empty, the whole block one line) |
| the citing-neither line differs from both | `test_the_citing_neither_line_differs_from_each_reached_none_line` (all under `WI-1`) |
| (LLR-638) differs from every derived-from line | the two above, and `test_the_opening_line_names_what_the_context_was_derived_from`, which asserts the reaching lines' exact text |

### TC-071 (`Accepted`; its amendment unblessed): amendment

The last accepted text (the record copy): method "Assemble every hat brief
with sentinel data outside the allowlist and strict template variants.";
expected "Only SR/IF content appears; sentinels do not; invalid slots fail;
override/fallback and hat vocabulary hold."; level `Unit`.

- **level, before:** `Unit`. **After:** `Integration` (its Method runs a
  whole dual-plan round over a repository); `tier` stays `Smoke`.
- **method, before** (the unblessed amendment, WI-1134): "Assemble the
  planner, critic and arbiter briefs over registries holding sentinel data
  outside the allowlist, through strict template variants, an operator
  override and the shipped templates; then run a whole dual-plan round over
  a repository whose status surface, activity log and a self-assessment hold
  one sentinel and whose five spine registries each hold another in a cell
  outside the allowlist, with a hats roster declared and the work item's
  requirement reaching a component, recording every planner, critic and
  arbiter brief."
- **method, after:** "Assemble the planner, critic and arbiter briefs,
  through strict template variants, an operator override and the shipped
  templates, over a repository whose status surface and activity log hold
  one sentinel and whose interface registry holds another; then run a whole
  dual-plan round over a repository whose status surface, activity log and a
  self-assessment hold one sentinel and whose five spine registries each
  hold another, with a hats roster declared and the work item's requirement
  reaching a component, recording every planner, critic and arbiter brief.
  Each registry's sentinel sits in a cell that neither the allowlist nor the
  planner's component context carries: an interface's rationale in the
  assembled briefs; in the round, a requirement's and a component's
  rationale, a design row's detail, a test case's expected outcome and an
  interface's notes."
- **expected, before:** "No brief carries a sentinel: each holds only
  allowlisted cells, the requirement surface giving each real row's id,
  title and requirement text and the interface surface its id, owner,
  requestors, consumers, channel and data, example rows dropped, and the
  round's own texts, the goal brief in all three and the work item's title
  in the arbiter's. The planner's briefs alone also carry the perspective
  block and the work item's component context; the critic's and the
  arbiter's carry neither. An unknown or unfilled slot fails, an operator
  override wins over the shipped template, and the three briefs' override
  keys are stable."
- **expected, after:** "No brief carries anything outside its allowlist: no
  sentinel appears in any brief, each holding only allowlisted cells, the
  requirement surface giving each real row's id, title and requirement text
  and the interface surface its id, owner, requestors, consumers, channel
  and data, example rows dropped, and the round's own texts. The planner's
  briefs alone also carry the perspective block and the work item's
  component context; the critic's and the arbiter's carry neither. Each
  brief strictly fills an operator's override template or, without one, the
  shipped template, and an unknown or unfilled slot fails."
- **evidence:** regenerated from the tags (`trace.py --root .
  --regen-evidence`: `trace: every evidence cell is current`): the module,
  `tests/test_plan_briefs.py`, which carries `Implements: TC-071`.
- `verifies`, `tier`, `status` (`Accepted`) and `phase` unchanged.

Against the verdict's three points: the Level matches the whole round; the
override-keys condition and the two per-brief placements (the goal brief in
all three, the title in the arbiter's) are gone, the Expected asserting
instead that no brief carries anything outside its allowlist and that the
planner's alone carries the perspective block and the component context; the
override-or-shipped strict fill, which LLR-071 states, stays; the Method says
where each registry's sentinel sits.

### TC-071's test (`tests/test_plan_briefs.py`)

The sentinel cells, checked against the renderer: the component context
renders a component's id, name and ancestry, each reached interface's id,
channel, form and where the form was read from, the ids of the rows at it,
and the component's files (`_whole`, `_interface_lines`, `_summary`); never
a row's rationale, detail, expected outcome or notes. The round's fixture
(`_allowlist_repo`) already held each registry's sentinel in such a cell
(the requirement's and the components' rationale, the design row's detail,
the test case's expected outcome, the interface's notes), and the assembled
briefs' fixture holds the interface registry's in its rationale: no sentinel
moved; the fixture's docstring and the round's comment now say so.

Assertions dropped, the Expected no longer stating them:

- the round test (`test_a_round_composes_each_brief_from_the_allowlist_alone`):
  the goal brief's text in all six briefs, and the work item's title in the
  arbiter's;
- `test_hat_keys_vocabulary_is_stable` (the three hat keys and their
  template files) and `test_load_template_rejects_unknown_hat` (an unknown
  hat key refused): the hat-key vocabulary, the "override keys are stable"
  condition, both removed; `tests/test_prompts.py` still checks that every
  mapped template is a shipped file;
- `assert "SR-061" in brief` in the parametrized assembled-brief test: for
  the arbiter it held the round's own texts in the arbiter's brief, a
  placement; for the planner and critic the surfaces' presence stays
  asserted by `test_planner_and_critic_embed_the_if_registry`. The test is
  renamed `test_an_assembled_brief_carries_no_sentinel` for what it now
  asserts.

Assertion added: `assert IF_RATIONALE not in brief` in that test, so the
assembled briefs' registry sentinel is checked in each brief, not only on the
surface (breakage T1, section 4). The override test, the strict-fill tests
and the round's perspective-block and component-context assertions are
unchanged.

## 6. The accepted rows not named

SR-254, LLR-635, LLR-636, LLR-637, LLR-639, LLR-640, TC-755, TC-756, TC-757,
TC-759, TC-760, LLR-071, LLR-313 and LLR-581: none changed, and no answer here
changes what one says. Each was read for the opening line, "no component
context", "citing neither", the override keys and the two placements: only
SR-254's acceptance names the opening line, and LLR-635's and LLR-636's
"reaches no component" describe reach, not the line. TC-061 (accepted) is
unchanged; only its golden file was re-stamped, and its Expected ("Satisfies
SR-026 AcceptanceCriteria via the LLR-061 detail contract") names no line.

**SR-254's acceptance clause** "one citing neither has a context that says so
in one line" **is now met**: a work item citing no requirement and no
interface gets a block that is that one line ("WI-NNNN cites no live
requirement and no live interface, so it has no component context."), apart
from the line of a work item whose citations reach no component;
`test_a_work_item_citing_neither_says_so_in_one_line` asserts the whole
block equals that line.

## 7. The three row rules over each amended row

- **LLR-638.** No code name in any cell (the lines are described, not
  quoted). One decision, the block's layout; every clause tested by TC-758
  (section 5's table). Against SR-254: it carries the parent's "says so in
  one line" clause and adds design detail (the dead-identifier case, the
  reached-none wording) that contradicts nothing; no "shall"; no change
  narrated ("instead" names the other opening, not a change).
- **TC-758.** No code name. Its Expected asserts only what LLR-638 and
  SR-254 state; each new clause has a test.
- **TC-071.** No code name (cell names in plain words, as the brief's
  example does). Its Expected asserts only what LLR-071 states (the
  allowlist, the round's own texts, the planner-only block and context, the
  surfaces' cells, example rows, the strict fill, override or shipped, the
  unknown or unfilled slot); SR-155 is not exceeded. Text only: `status`
  untouched.

## 8. The dry run (Done-when 4)

This builder's run, in a throwaway clone `D:/rt1139/dry2` (`git clone
--no-checkout` of the worktree's repository, checked out at `975a45f45`, with
`64948f9ca`'s staged diff applied with `git apply --index`; its tree
`4a0e3e35d`, the worktree's staged tree), each command from the clone's root
with the worktree's venv Python (`D:/rt1139/dry2.log`):

- `python -I D:/rt1139/dryrun1139.py . flip` (the first builder's
  adaptation of `dryrun1134.py`, checked before use: it flips LLR-638 and
  TC-758 only, asserting each `Drafted` first): `flipped 1 row(s) in
  docs/requirements/low-level-requirements.toml: LLR-638`; `flipped 1 row(s)
  in docs/test/test-cases.toml: TC-758`.
- `python -I D:/rt1139/dryrun1139.py . copy`: `record copy written:
  docs/archive/last_accepted/docs/requirements/low-level-requirements.toml,
  docs/archive/last_accepted/docs/test/test-cases.toml`; `left owed:
  LLR-633, TC-071, TC-753`.
- `python project-trajectory/scripts/intake.py snapshot --reaccepts
  TC-071`: `intake: snapshot: 1 registry file(s) copied to
  docs/archive/last_accepted (RE-ACCEPTED: TC-071 — recorded in the
  snapshot's stamp) (LEFT OWED: TC-753 — rows this act did not name keep
  their recorded text)`.
- `python project-trajectory/scripts/trace.py --root . --strict`: exit 0,
  `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0
  verified-mechanized=137 verified-demonstrated=7 verified-vouched=0
  drafts=2 budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=250 interface-findings=0 ac-advisories=1
  paraphrase-advisories=2 domain-advisories=5.`

No line of its output names LLR-638, TC-758, TC-071, LLR-071 or SR-254 (the
one line naming SR-155 is the standing advisory that it declares no Form,
listed beside SR-246 to SR-251). LLR-633 and TC-753 are SR-253's rows,
owed on the base by WI-1137's sitting, not this branch's. No finding, so no
row changed after it.

## 9. Found, not fixed, or worth the coordinator's eye

- **A work item citing only requirements that name no live row, whose
  specification cites a live interface,** opens with the citing-neither line
  ("cites no live requirement and no live interface") although its
  specification names a live interface: LLR-637 reads no specification
  identifier once a work item cites any requirement, so the context never
  sees it. The line is true of what the context reads, and LLR-638 states
  that reading ("every identifier it cites names no live row"); a sitting
  reading "cites" as SR-254 does for the specification's interfaces could
  ask for a third line or a different wording. Not changed: the spec settles
  two lines, and the case is outside its two.
- Two tests left TC-071's module: the hat-key vocabulary test and the
  unknown-hat refusal. The refusal's code path now has no test of its own.

## 10. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is
`py -m pytest`. "Builder 1" is the first builder (its logs under
`D:/rt1139/`, read by this builder); "builder 2" is this record's author.
The 61 modules (`D:/rt1139/mods-c1b.txt`, the first builder's list; the
same list for commit 2, `D:/rt1139/mods-c2u.txt`, after this builder
recomputed the rule's own set, 58 modules, and found it inside it): the 48
modules iterate names for the unmapped test-case registry; the nine importing
`component_context`, `plan_runner` or `plan_briefs` directly
(`test_accounts`, `test_adjudicate_brief`, `test_component_context`,
`test_dogfood_widening`, `test_dual_plan_routing`, `test_hats`,
`test_intake`, `test_plan_briefs`, `test_prompts`); the whole-tree tests
`test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`,
`test_dogfood_sync` and `test_resync_pack`; and three more,
`test_agent_loop_worker` (TC-061's golden), `test_trace_rules` (names the
design-row registry) and `test_no_code_row_text` (the row-text rule). All
under `tests/`.

| Run | By | Command | Tree | Figures |
|---|---|---|---|---|
| P0 | builder 1 | the four new TC-758 tests (command not in the log) | `856368c20`'s code with the new tests | `4 failed, 39 deselected in 0.68s` (section 2) |
| B1 | builder 1 | `py -I D:/rt1139/breakage.py . <N1, N2, R, I, I2, D, B, G>` | `975a45f45`'s staged content, one line replaced each time, then restored | each `1 failed`, `tree unchanged: True` (section 4) |
| R0 | builder 1 | `py project-trajectory/scripts/run_menu.py iterate` | `975a45f45`'s content but for TC-758's last edit (the case registry was written after this run) | `325 passed in 95.41s (0:01:35)`; `iterate: passed in 96.3s wall.` |
| M1 | builder 1 | `pytest <the 61 modules> -q -n 6 -p no:cacheprovider --basetemp D:/rt1139/pt/mods` (the list and the folder are the run's; the log does not hold the command line) | `975a45f45`'s staged tree (every staged file last written before it began) | `3026 passed, 1 skipped, 7 warnings in 2809.29s (0:46:49)`, exit 0 |
| R1 | builder 2 | `py project-trajectory/scripts/run_menu.py iterate` | `975a45f45`'s staged tree (`0b10cd808`) | `check_resync: OK`; `trace.py --strict` `orphans=0 integrity=0 ... drafts=4`; `check_trajectory: clean (1136 work item(s), 1015 done (89%), 37 cancelled, graph acyclic).`; `check_docs: OK - 3977 doc(s), 3954 intra-repo link(s), 0 broken.`; `tests \| 325 passed in 98.77s (0:01:38)`; `iterate: passed in 100.0s wall.` |
| S1 | builder 2 | `py project-trajectory/scripts/trace.py --root . --strict`; `py project-trajectory/scripts/check_trajectory.py --root . --strict` | as R1 | both exit 0; `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... drafts=4 ...`; `check_trajectory: clean (1136 work item(s), 1015 done (89%), 37 cancelled, graph acyclic).` |
| H1 | builder 2 | the commit hook | committing `975a45f45` | passed (its `format` step `470 files already formatted`) |
| P1 | builder 2 | `pytest tests/test_plan_briefs.py -q -p no:cacheprovider --basetemp D:/rt1139/pt/pb` | `975a45f45` with TC-071's row and test changed, before the views' regeneration | `33 passed in 1.25s` |
| B2 | builder 2 | `PYTHONIOENCODING=utf-8 py -I D:/rt1139/breakage2.py . T1` | as P1 | `2 failed, 1 passed in 0.47s`, `tree unchanged: True` |
| R2 | builder 2 | `py project-trajectory/scripts/run_menu.py iterate` | `64948f9ca`'s staged tree (`4a0e3e35d`) | `focus tests/test_plan_briefs.py (changed)`; the four lints `ok` (`check_trajectory: clean (1136 work item(s), 1015 done (89%), ...)`); `tests \| 49 passed in 25.31s`; `iterate: passed in 25.9s wall.` |
| S2 | builder 2 | as S1 | as R2 | both exit 0, the same summary lines as S1 |
| D1 | builder 2 | the dry run (section 8) | `975a45f45` + `64948f9ca`'s staged diff in `D:/rt1139/dry2` (tree `4a0e3e35d`) | exit 0, `orphans=0 integrity=0 ... drafts=2 ... interface-findings=0` |
| M2 | builder 2 | `pytest <the 61 modules> -q -n 6 -p no:cacheprovider --basetemp D:/rt1139/pt/mods` | as R2 | `3024 passed, 1 skipped, 7 warnings in 4824.21s (1:20:24)`, exit 0 (the machine shared with another run; two fewer than M1, the two tests TC-071's module dropped) |
| H2 | builder 2 | the commit hook | committing `64948f9ca` (tree `4a0e3e35d`, the tree R2, S2, D1 and M2 ran on) | passed (its `format` step `470 files already formatted`) |
| R3 | builder 2 | `py project-trajectory/scripts/run_menu.py iterate` | the close-out commit's staged tree (`27a599ec9`), before its own figures were written here, into the Deliverable and into the fragment (a change to those three records only) | `iterate: no test - the change is records or lint-held state`; the four lints `ok` (`check_resync: OK`; `check_docs: OK - 3979 doc(s), 3956 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ... drafts=4`; `check_trajectory: clean (1136 work item(s), 1016 done (89%), 37 cancelled, graph acyclic).`); `iterate: passed in 23.8s wall.`; `trace.py --root . --strict` and `check_trajectory.py --root . --strict` on the same tree, each exit 0 |

R0 and R1 are two iterate runs over commit 1's content; R1 is on the exact
committed tree, and the Deliverable and fragment quote R1. M1 is not repeated:
the content it ran on is the content committed.

## 11. Review round 1

Sol (whole diff) approved with no findings. Hydrogen high (prose) raised
one MINOR: the RESYNC entry said the reached-none line ends "they reach no
component." "instead of a colon", while its own example, the spec and this
record keep the colon and put the phrase after it, as the code does. The
coordinator fixed the entry's wording ("with "they reach no component."
after its colon") and named each commit in the Deliverable's list; no code,
test or row changed.
