# WI-1029 plan: the build and plan briefs render each work item's component context (F-9)

- **Work item:** `docs/work/queued/WI-1029-brief-component-context.md`
  (`planmode = "single"`, `buildtier = "medium"`, `safety_class = "ordinary"`),
  specref `docs/plans/2026-10-11-review-churn/pointer-rules.md#derived-never-authored`,
  scope critique `docs/reviews/2026-11-21-scope-critiques/WI-1029.md`.
- **Branch and base:** `maint/wi-1029`, cut from `refactor_again` at `ac1eed74a`.
- **Id ranges given:** LLR 635 to 644, TC 755 to 766, IF 337 to 340. The plan
  uses LLR-635 to LLR-640, TC-755 to TC-760 and IF-337, and asks for **one SR
  id** (D1; the next free is SR-254 at the base's watermark).
- **Planner:** an Opus planner sub-agent, 2026-12-08. Every claim about the code
  below was read at `ac1eed74a`; the measurements were made by scratch drivers
  under `D:/rt1029/` (`measure.py`, `proto_kernel.py`, `proto_render.py`,
  `proto_drive.py`) over this repository's own rows, writing nothing in the tree.

DELTA: within

The work item makes three briefs and one new attended command depend on new
inputs (the design, test-case, interface and component rows, the code's
`Component:` headers and its contract bodies). It adds no state, no value to a
domain and no component. Its architecture change is carried by rows of this
plan: one new `call` interface (IF-337, the effective-contract reader), one
requestor endpoint added to IF-316, one command added to IF-288's form, and the
role tags that take them (sections 1 and 4.5).

---

## 0. The spec against today's code

The spec was filed 2026-11-21. Since then F-1 to F-8 and F-10 landed (component
headers, the placement relation, the contract's one home, role tags, the tree
walk, the code-free design rows, the audit), with WI-1111's iterate checks and
landing step and WI-1113's opt-in smoke marks.

### 0.1 What holds

- **The needs are met.** Every kernel piece the derivation needs exists:
  `kitlib.spine.llr_tree` and `llrs_under` (WI-1027, the one SR-to-design-row
  walk, LLR-367 and LLR-481), `llr_placement` and `unplaced_llrs` (WI-1024,
  LLR-403), `interface_reach` (the blast radius: per interface, the rows
  constraining it or observed at it and their cases, tree-aware, LLR-421),
  `seam_owner`, `effective_forms` and its `Contract(form, home)` (WI-1025,
  LLR-581), `module_components` (WI-1021's join, LLR-373) and `id_number`.
  Outside the kernel: `contract_home.effective_contracts(root)` (the
  effective-contract reader) and `arch_inputs.component_headers(root)` (the
  header census, IF-316).
- **The kernel is not a seam.** `project-trajectory/scripts/kitlib/spine.py`
  and `kitlib/registry.py` are both declared in `docs/kernel-modules-allow`, so
  an import into them from a CMP-008 renderer is no seam (`arch_seams`,
  LLR-067). The kitlib package imports no sibling of `scripts/`; the derivation
  below keeps that (it takes rows, forms and header declarations as arguments).
- **The four named prompt files exist**, and `worker.template.md` already has a
  `{context_block}` slot (0.2 says what fills it).
- **`part_of` exists** in the component schema (`PartOf`, a semicolon list);
  no live component row of this repository sets it (all four are depth 0), so
  ancestry is exercised by fixtures and by adopters that nest components.
- **The catalogue regenerates** for the two catalogued templates the work
  changes (`WORKER`, `PLAN-SINGLE`); `gen_prompt_catalog.py --check` is fresh at
  the base ("fresh (14 prompts)").
- **The scope answers' bounds are buildable as stated**: 12,000 characters, the
  `IF-NNN` grammar over `## Context` and `## Done-when`, spec tokens ignored
  when `sr_refs` is set, "unplaced" against "unknown".

### 0.2 What is stale, and what this plan proposes instead

| # | The spec assumes | Today's code | Proposed |
|---|---|---|---|
| S-a | The briefs are "rendered by `prompts.py` and `plan_briefs.py`" (Context, S5) | `prompts.py` is the loader and the strict `{name}` fill; nothing in it renders a brief. The worker brief is rendered by `agent_brief.worker_prompt` (re-exported by `agent_loop`), the single-plan brief by `review_brief.render_plan`, and the dual-plan planner's slot values by `plan_runner.run_dual_plan_round`, assembled by `plan_briefs.assemble`. | The renderers this plan changes are `agent_brief`, `review_brief` and `plan_runner`; `prompts.py` and `plan_briefs.py` do not change. |
| S-b | "Today no builder or planner prompt carries component or interface context" (Context) | The worker brief's `{context_block}` is filled from `intake.context_block` (WI-388; LLR-153): cancelled precedent, pending open items, the design-row code map with each row's placement or the word "unplaced", the placed components' knowledge packs, and up to six "interface seams of the touched components", the whole clipped to 48 lines. It has no forms, no ancestry, no files by header, no "unknown", no spec-token path and no character bound; the single-plan and dual-plan briefs carry nothing of the kind. | A separate block in its own slot; intake's block is left as it is (D8). |
| S-c | `sr_refs = ["SR-146", "SR-159"]` parent the work | SR-146 states that prompts are catalogued reviewable files; SR-159 that connectivity gaps are reported. Neither states that a brief carries a work item's component context, so every new design row would exceed its parent (row rule 3). | Mint one SR stating the obligation (D1); keep SR-146 and SR-159 for the catalogue and the declared crossing. |
| S-d | LLR-162 is re-cut (S5) | LLR-162's text is generic (the loader, the strict fill, the digest, the catalogue's rows); new slots appear in the rows without a text change. The dual-plan hat templates are not in the catalogue at all (`prompts.py`: "The hat templates themselves are not in `KIT_PROMPTS`"). | No re-cut of LLR-162 (D7). The re-cuts are LLR-071 and LLR-313 (section 4.3). |
| S-e | Only "reaching the effective-contract reader" crosses into a non-kernel CMP-006 file (S5) | The header census (`arch_inputs.component_headers`) is non-kernel CMP-006 too (IF-316, whose requestors are CMP-006 and CMP-009). Both edges already pass the cross-component check through its component-pair cover (`agent_brief.py` carries `Requests: IF-109`); `amendment_brief.py` has imported the effective-contract reader since WI-1025 with no row of its own. | Declare both edges anyway, as S5 asks (D5): IF-337 for the reader, CMP-008 added to IF-316's requestors. |
| S-f | `.claude/agents/kit-builder.md` "renders the block" (Done-when 4) | It is a static agent definition, not a rendered template; nothing fills it. Its "Rows" rule still tells a builder to list a new function in its LLR's `code_symbol` and says "that LLR's `module` names the file", cells retired by WI-1023. | A `context` command on the attended launcher's brief tool writes the block; the agent definition's "Read first" tells the builder to run it, and the stale line is corrected in passing (D6). |
| S-g | The catalogue regenerates for every changed template (Done-when 4) | True for `WORKER` and `PLAN-SINGLE` only; `dual-plan-planner.template.md` is not catalogued. | Regenerate; the hat templates' absence from the catalogue is recorded under section 8, not taken. |
| S-h | Rows are written to the rules of the day the spec was filed | F-8 (WI-1028) made design rows name no code, and a commit check refuses an added code name; WI-1113 made smoke membership a per-module mark; F-6 put role tags on importing files. | Every row below names no code; the new test module is smoke-marked and its cases' tier is Smoke; the new edges are taken with `Requests:` tags. |

### 0.3 Measured against this repository

- **Sizes.** With every form and file list whole, this repository's work items
  render: SR-146 with SR-159 (this work item) about 15,300 characters; SR-252
  about 12,300; SR-253 about 12,800; SR-157 about 10,900; SR-241 about 7,500. So
  the 12,000-character bound and its summary lines will be met in ordinary use,
  not only in tests. Component file lists alone run 1,300 to 2,700 characters
  (30 to 62 files a component). A prototype of the bounded block renders this
  work item at about 6,900 characters (CMP-006 whole, holding 7 of its
  requirements; CMP-008 on its summary line; 14 design rows unplaced).
- **Cost.** One render reads the rows (about 0.6 s), the effective forms (about
  1.0 s) and the header census (about 0.2 s), then derives in about 0.01 s:
  about 1.7 s added to a worker claim. Importing `contract_home` and
  `arch_inputs` after `agent_brief` costs about 7 ms.
- **Placement agrees.** On eight requirement sets the prototype's design rows
  placed through `interface_reach` equal those `llr_placement` places.
- **Size headroom.** `kitlib/spine.py` measures 876 SLOC against the size
  ratchet's 1,000 threshold; the prototype derivation is about 92 SLOC inside
  the module (about 970 after). `agent_brief.py` is at 588, `review_brief.py`
  799, `plan_runner.py` 434, `kitlib/registry.py` 313.
- **Deferred imports.** `tests/test_import_layers.py` counts 48 deferred
  (function-body) imports, the top of its stamped window 14..48. The plan adds
  its new imports at module level, so the window does not move (D11).

---

## 1. The architectural delta

New edges and the interface each rides:

| Importing file (component) | Imported module (component) | What it reads | Interface | Change |
|---|---|---|---|---|
| `agent_brief.py` (CMP-008) | `kitlib/spine.py` (CMP-006, kernel) | the derivation | none: the kernel is not a seam | none |
| `agent_brief.py` (CMP-008) | `kitlib/registry.py` (CMP-006, kernel) | the spec's interface tokens | none | none |
| `agent_brief.py` (CMP-008) | `contract_home.py` (CMP-006) | each interface's form and home | **IF-337** (new, `call`, `Drafted`) | row, `Contract IF-337:` body in `contract_home.py`, `Requests: IF-337` on `agent_brief.py` |
| `agent_brief.py` (CMP-008) | `arch_inputs.py` (CMP-006) | each file's `Component:` declaration | **IF-316** (existing `call`) | requestors gain CMP-008; `Requests: IF-316` on `agent_brief.py` |
| `agent_brief.py` (CMP-008) | `spine_carrier.py` (CMP-006) | the design, interface and component rows | **IF-110** (existing; already names CMP-008) | `Requests: IF-110` added beside `IF-109` on `agent_brief.py` |
| `review_brief.py`, `plan_runner.py` (CMP-008) | `agent_brief.py` (CMP-008) | the block | internal to CMP-008 | none |
| `external:coordinator` | `review_brief.py` (CMP-008) | the new `context` command | **IF-288** (existing `cli`) | its body gains a sixth command; the cell regenerates |

No interface faces outside the system that did not before: IF-337 and IF-316
are internal `call` rows, and IF-288 is already in `tests/test_frame_context.py`'s
untied list, so that pinned list does not change (HANDOFF §9).

---

## 2. The derivation

### 2.1 Where it lives

In `kitlib/spine.py`, as the spec says (D2): its declared kernel reason is "the
registry vocabulary (row schemas, cell rules, the design-row joins)", and a work
item's component context is a design-row join. The module is pure and imports
no sibling; the derivation takes everything it reads as arguments. The token
reader for a spec's sections goes to `kitlib/registry.py`, which owns the spec
body's shape (`done_when_section` lives there), because `kitlib/registry.py`
already imports `kitlib/spine.py` and the reverse import would make a cycle.

The builder stops and asks if `kitlib/spine.py` would pass 1,000 SLOC
(`check_complexity.module_sloc`); the alternative home is D2's.

### 2.2 Its input

`component_context(rows, srs=(), tokens=(), forms=None, declared=None)`:

- `rows`: a `SpineRows(srs, llrs, tcs, ifs, cmps)` of the five tiers' row
  mappings as the carrier reads them (example rows may be present; they are not
  read).
- `srs`: the work item's `sr_refs`, in its order. When non-empty, `tokens` is
  not read.
- `tokens`: when `srs` is empty, the `IF-NNN` identifiers of the spec's
  `## Context` and `## Done-when` sections, from
  `kitlib.registry.spec_interface_tokens(text)` (section 2.5).
- `forms`: `{IF id: Contract(form, home)}`, the effective-contract reader's
  answer (`contract_home.effective_contracts(root)`).
- `declared`: `{repository path: CMP id}`, the header census's first value
  (`arch_inputs.component_headers(root)[0]`).

### 2.3 Its output and its rules

`ComponentContext(cited, components, unplaced, unknown)`:

- `cited`: the live SR ids the work item cites, or, in token mode, the live
  interface ids it cites, each once, in order.
- `components`: `ContextComponent(id, name, ancestors, held, interfaces, files)`
  each, ordered (below). `interfaces` are `ContextInterface(id, channel, form,
  home, rows)`.
- `unplaced`, `unknown`: id lists.

The rules (these are LLR-635 to LLR-637 in row form, section 4):

1. **The requirements.** Requirement mode: the cited SRs that name a live row,
   and every design row below them through `llrs_under` (the one tree walk; a
   child design row with a `Parent` cell is reached through its chain).
2. **The interfaces reached.** Each live interface whose `interface_reach` rows
   (the rows whose `Constrains` names it, and the rows a test case naming it
   verifies, per case-and-row pair) include one of the work item's
   requirements. Token mode: each cited token naming a live interface row.
3. **The components.** The owner (`seam_owner`) of each reached interface,
   where the owner is a `CMP-` id; an `external:` owner reaches nothing (the
   same rule `llr_placement` applies, LLR-403).
4. **Each component's entry.** Its `Name`; its ancestors through `PartOf`,
   nearest first, each once, never itself (a cycle stops at the first repeat);
   each reached interface it owns in id order, with its `Channel`, its form and
   home from `forms` (`None` home: its row), and `rows` = every row
   `interface_reach` gives for it, whichever work item cites them; `held` = how
   many of the work item's requirements reach an interface it owns themselves;
   `files` = the sorted paths `declared` maps to it.
5. **Order.** Most `held` first; ties by most reached interfaces; then by
   component number (`id_number`, so CMP-9 precedes CMP-10). In token mode
   every `held` is 0 and the tie-breaks order them.
6. **Unplaced.** Each design row below the cited SRs that `llr_placement` places
   nowhere (`unplaced_llrs`, the one home of that count, so the brief and the
   strict check's count agree), and each cited SR that reaches no
   component-owned interface itself and has no design row below it that does.
7. **Unknown**, each once, in the order met: a cited SR naming no live row; in
   token mode, a token naming no live interface; an interface named by a cited
   SR's or a design row's `Constrains` cell with no live row; a component named
   as a reached interface's owner with no live row (that interface then reaches
   no component); a component named in a reached component's `PartOf` with no
   live row. An unknown id is followed no further.

### 2.4 Functions reused and added

Reused, by name: `kitlib.spine.llrs_under` (with `llr_tree` under it),
`interface_reach`, `llr_placement`, `unplaced_llrs`, `seam_owner`, `refs`,
`is_example`, `id_number`, `Contract` (through `contract_home.effective_contracts`);
`kitlib.registry.done_when_section`; `arch_inputs.component_headers`;
`spine_carrier.load`; `agent_brief.lane_spec_text` (the worker's and the
planner's spec text); `review_brief.spec_path` and `_spec_text` (the single-plan
brief and the new command).

Considered and not reused, with the reason:

- `kitlib.spine.module_components`: it answers normalized module keys
  (extension and `project-trajectory/` stripped); the block lists repository
  paths, so the derivation inverts the same input (`declared`) directly.
- `arch_components._cmp_roots` / `component_top_view`: they answer a
  component's roots, not its ordered chain, and live outside the kernel (they
  also read files). The kernel gains `component_ancestors`.
- `arch_inputs.implements_index`: files by `Implements:` back-link, not by
  `Component:` header; the spec asks for files by header.
- `intake.context_block`'s `_placement` and `_seam_lines`: the same placement
  relation through `llr_placement`, but its seam list is every interface
  touching a placed component, clipped at six; the block needs the reached
  interfaces with their forms. It keeps its own block (D8).
- `adjudicate_brief._spec_context`: a private `## Context` reader that clips;
  the kernel cannot import it. Its scan moves down into `kitlib.registry` and
  it delegates (D10), so there is one reader of that section.
- `trajectory_arch._IF_TOKEN_RE`: the docs/specs `## Interfaces` citation rule
  (WI-191), a different grammar over a different folder; the kernel needs its
  own token pattern and the arch family's stays.

Added:

| Module | Name | What |
|---|---|---|
| `kitlib/spine.py` | `SpineRows`, `ContextInterface`, `ContextComponent`, `ComponentContext` | namedtuples, in `__all__` |
| `kitlib/spine.py` | `component_context(rows, srs=(), tokens=(), forms=None, declared=None)` | the derivation (2.3) |
| `kitlib/spine.py` | `component_ancestors(cid, cmps, unknown)` | the `PartOf` chain, nearest first, each once, unknown parents appended to `unknown` |
| `kitlib/registry.py` | `context_section(text)` | the lines of the `## Context` section (level 2, to the next heading of level 1 or 2), the scan `_spec_context` used |
| `kitlib/registry.py` | `spec_interface_tokens(text)` | the whole-word `IF-\d+` tokens of `context_section` then `done_when_section`, in order, each once |
| `agent_brief.py` | `component_context_block(root, wi, srs, spec_text)` | gathers, derives, renders; one failure line on a read failure (3.4) |
| `agent_brief.py` | private renderers for the entry, the summary line and the bound | (3.1, 3.2) |
| `plan_runner.py` | `COMPONENT_CONTEXT_SLOT = "COMPONENT_CONTEXT"`, `_context_slots(root, wi, row, planner_tmpl)` | the guarded fill, the `_hat_slots` pattern |
| `review_brief.py` | `_cmd_context(args)` and its parser entry | the attended command (3.6) |

Every new function carries `Implements: <SR>, <LLR>` naming the new SR and its
row; each stays at complexity 15 or below.

### 2.5 The spec-token grammar

`spec_interface_tokens(text)`: the pattern `(?<![A-Za-z0-9_-])IF-\d+(?![A-Za-z0-9_])`
over the `## Context` section (`context_section`) and then the Done-when section
(`done_when_section`, its tolerant heading rule), deduplicated in order of first
appearance. Nothing else in the spec is read: not the frontmatter, the title,
the Deliverable, the Scope answers or any other section. It is called only when
the work item's `sr_refs` is empty (the renderer decides, so the kernel never
sees spec text).

---

## 3. The rendering

### 3.1 The block's shape

The block is plain text, built by `agent_brief.component_context_block` and
embedded verbatim in each brief (no re-indentation, so its length is the length
the bound measures). The builder may adjust the wording within this shape; the
tests pin the words "has no component context", "unplaced" and "unknown", the
ids, the counts and the order.

```
Component context of WI-NNNN, derived from its requirements SR-146, SR-159:
CMP-006 W1 Registry & conformance: holds 7 of the work item's requirements; part of: nothing (top level)
  IF-337 (call), form from project-trajectory/scripts/contract_home.py; constrained or observed by: LLR-581
    request: a repository root; answer: ...
  Files (51): project-trajectory/scripts/arch_checks.py, ...
CMP-008 W3 Autonomy: 7 interfaces, 62 files (past the bound)
Unplaced (no placement interface): LLR-041, LLR-049, LLR-067, ...
Unknown (no live row): SR-999
```

- **Opening line.** Requirement mode: the work item and its live cited SRs.
  Token mode: "derived from the interfaces its specification cites" and the live
  tokens. With no component reached, in either mode: one line,
  "WI-NNNN has no component context." (followed by the unplaced and unknown
  lists when they have entries). A work item citing no requirement and no
  interface therefore renders exactly that one line.
- **A whole entry.** The component's id and name, how many of the work item's
  requirements it holds (token mode: how many of the cited interfaces it owns),
  its ancestors joined nearest first or "nothing (top level)"; then each reached
  interface on a line with its channel, its home (the path, or "its row") and
  the constraining or observing row ids, its form's lines below it (or
  "(no form)"); then one `Files (N):` line, comma-joined.
- **A summary line.** `<id> <name>: <n> interfaces, <m> files (past the bound)`,
  with the reached-interface count and the header file count.
- **The lists.** "Unplaced (no placement interface):" and "Unknown (no live
  row):", ids only, at most ten to a line (continuation lines repeat the label),
  so a long list can be cut at a line.
- **Facts, not instructions.** No line tells the reader what to do (the WI-418
  anchoring rule the worker brief already follows).

### 3.2 The bound and the ordering

`COMPONENT_CONTEXT_BOUND = 12000` characters (Python `len`, newlines counted),
for the block alone.

1. Components come in the derivation's order (2.3, rule 5).
2. A component renders whole when the block so far, plus its whole entry, plus
   every later component's summary line, plus the unplaced and unknown lines,
   stays within 12,000. The first component that would pass it renders its
   summary line, and so does every later one, even one small enough to fit
   ("once the bound would be passed, each remaining component renders one
   line").
3. If the block so composed still passes 12,000 (thousands of unknown ids, or
   hundreds of components), and only then, its lines are kept in order while
   they and one closing line fit, and the closing line says how many lines were
   left out; the closing line's room (160 characters is ample) is counted inside
   the bound, so the block never passes it. A block within the bound is never
   cut by this step (the at-bound test in 5.1 holds it to that).
4. The bound is the block's own. No other part of a brief is cut: the
   dual-plan planner's goal brief (the spec's text) and the single-plan brief's
   Done-when clauses stay whole.

### 3.3 How each brief takes it

| Brief | Template | Slot | Fill | Where | Value |
|---|---|---|---|---|---|
| Worker assignment | `prompts/worker.template.md` | `{component_context}` | `str.format` (the template's own idiom; `agent_brief.worker_prompt`) | the Assignment block: `{pred_block}{context_block}{component_context}{diff_block}{rework_block}` | the block plus a newline; the dispatcher notes list the slot (twelve values, five computed blocks) |
| Single plan | `prompts/plan-single.template.md` | `{component_context}` | strict `prompts.fill` (`review_brief.render_plan`) | a new paragraph after `{inputs}`: "THE WORK ITEM'S COMPONENT CONTEXT, derived from its requirements and the architecture rows:" then the slot, before "THE PLAN CONTRACT" | the block; the notes say eight slots |
| Dual-plan planner | `prompts/dual-plan-planner.template.md` | `{{COMPONENT_CONTEXT}}` | strict `plan_briefs.assemble`, filled by `plan_runner` only when `plan_briefs.declares_slot` finds it (the `{{HAT_QUESTIONS}}` guard), so an operator's older override composes unchanged | `### The work item's component context` under `## Inputs`, after the interface seams | the block, for every planner step (plan, repair, revise) |
| Critic, arbiter, critique, reviewer | unchanged | none | | | |

The worker's fill is `str.format`, which ignores an unused keyword: an adopter's
older worker template without the slot silently drops the block (the RESYNC
entry says so). The single-plan fill is strict: scripts updated without the
template refuse with an unknown-slot `PromptError` (fail-closed; the RESYNC entry
says to overwrite both together).

Inputs per brief: the worker takes `sr_refs` from its registry row's `SR-Refs`
and, only when that is empty, its spec text from `agent_brief.lane_spec_text`;
the single-plan brief takes both from `_spec_text`; the planner takes the row's
`SR-Refs` and `lane_spec_text(root, wi)`.

### 3.4 When it cannot be derived

The block informs and authorizes nothing (S2). When a registry, the header census
or the contract scan cannot be read (the carrier's refusal exits, so the gatherer
catches it as well as exceptions), the block is one line: "The component context
of WI-NNNN could not be derived: <cause naming the file>." and the brief renders
(D9). Absent registries are not a failure: they read as no rows, so an adopter
below DevStg-Arch gets the no-context line and its requirements as unplaced.

### 3.5 Where it sits beside intake's block

The worker brief keeps intake's advisory joins (`{context_block}`) and adds the
component context after them. The two overlap only in naming placed components'
interfaces (intake's clipped "seams" list); intake's block also feeds every
minted row's body and the pack-citation warning, so trimming it would re-cut
LLR-153 (SR-174, SR-228) and widen the sitting (D8).

### 3.6 The attended route and `.claude/agents/kit-builder.md`

An agent definition is a static system prompt; the coordinator's build prompt
is hand-written. "Render the block" for it means: the kit ships a command that
writes the block, and the agent definition tells its builder to run it.

- `review_brief.py context --wi <work item> --out <file> [--root <lane
  worktree>]`: finds the spec (`spec_path`), reads `sr_refs` and text
  (`_spec_text`), writes `component_context_block(...)` to `--out`, prints one
  line naming the file, exits 0; with no spec, `BriefError` and exit 2, nothing
  written (IF-289's codes, unchanged).
- `.claude/agents/kit-builder.md`, "Read first": the builder runs
  `python project-trajectory/scripts/review_brief.py context --wi <its work
  item> --out <its scratch>/component-context.md` in its lane and reads the file
  before the code. The "Rows" bullet's stale clause ("(that LLR's `module` names
  the file), and list the function in its `code_symbol`") becomes "Tag each new
  function `Implements: <SR>, <LLR>` with the LLR whose stated behaviour it
  implements; a design row names no file or symbol." This file is this
  repository's own (it does not ship), so it needs no RESYNC entry.

---

## 4. The rows

All new rows `Drafted`, phase 6. Each row below was checked against the three
row rules: no code names (no file, module, function, symbol, flag or test name;
"the effective-contract reader" and "the attended launcher" are names of roles,
as LLR-627 and LLR-313 use them); one obligation per row, each clause driven by
a test its TC names (section 5 maps them); no child exceeds or contradicts its
parent, and no design row's detail says "shall". No vague or open-ended word from
the requirement-form lists is used, and no row cites a work item or the process
document.

### 4.1 The new SR (D1; written here as SR-254)

```toml
[requirement.SR-254]
title = "Each brief that starts a build or a plan carries its work item's component context, derived from the rows"
sn_refs = ["SN-025", "SN-041"]
boundary_refs = ["B-10", "B-05"]
hat_refs = ["SECURITY", "PERFORMANCE", "MAINTAINER"]
requirement = "The delivered loop content shall render the component context of a work item, derived from the requirement and architecture rows and the code's component headers and contract bodies, in each brief that starts the build or the plan of that work item and on an attended launcher's request: for the requirements the work item cites, or, when it cites none, for the interfaces its specification cites, each component they reach with the interfaces and files that tie it to the work, each requirement reaching no component named as unplaced and each cited identifier naming no row named as unknown, within a declared size bound."
rationale = "Realizes SN-025 (an agent building toward the vision with no human curating its next work needs the parts its work touches in front of it) and SN-041 (a part changed without understanding or reworking unrelated parts: the brief names which parts are related). Derived, never authored: the rows already hold which interfaces a requirement constrains or is verified at, which component owns each and which files belong to which component, so a work item carries no interface cell and its context cannot drift from the architecture. Bounded, because a brief is read within a session's budget; unplaced and unknown are named rather than dropped, so a gap in the decomposition reads as a gap. The block crosses to a model runner with the rest of the brief and carries only rows, component headers and contract bodies already in the repository, nothing from the status surface, the activity log or a session's notes."
acceptance_criteria = "A work item's context names each component its cited requirements and the design rows below them reach through the interfaces they constrain or are observed at, with the component's ancestry, each reached interface's form and the rows constraining it, and the component's files; a requirement reaching no component is listed as unplaced, and an identifier naming no row as unknown. A work item citing no requirement takes the interfaces its specification cites in its context and done-when sections, and one citing neither has a context that says so in one line. The block is at most 12,000 characters, each component past the bound summarized on one line. The worker assignment brief, the single-plan brief and the dual-plan planner's brief carry it, and the attended launcher writes it on request; a context that cannot be derived is one line naming why, and the brief still renders."
priority = "S"
verification_method = "Test"
status = "Drafted"
phase = 6
coincident = "The needs ask for an agent that builds toward the vision from tracked state and for a part changed without reworking unrelated ones; a build or plan brief that puts in front of the builder the components, interfaces and files its work item reaches is that outcome, and what the builder makes of it stays its own work."
aspect = "process"
```

The spec's frontmatter `sr_refs` becomes `["SR-146", "SR-159", "SR-254"]` in
commit 1 (on the branch).

### 4.2 The new design rows

```toml
[design.LLR-635]
sr_refs = ["SR-254"]
title = "A work item's component context lists each component its requirements reach, with its ancestry, its reached interfaces, their forms and constraining rows, and its files"
detail = "From the system requirements a work item cites that name live rows, and every design row below them in the requirement tree, the context reaches each live interface one of those requirements constrains or is observed at, a requirement being observed at an interface when a test case verifying it names that interface, and, through each reached interface a component owns, that component; an interface an external party owns reaches no component. For each component reached it gives the component's name; its ancestors through its parent cells, nearest first, each once, the component itself never among them; each reached interface it owns, in id order, with its channel, its form and where the form was read from, the one file stating its body or its row, as the effective-contract reader answers, and every requirement and design row that constrains the interface or is observed at it, whichever work item cites them; how many of the work item's requirements it holds, a component holding each of them that itself reaches an interface the component owns; and the files whose component header names it. Example rows are not read."
rationale = "Each fact is already held by the rows, the code's component headers and its contract bodies, so the context is derived at each render and cannot drift from them; it is read through the one requirement-tree walk, the one interface-reach derivation and the one form reader the checks use, so the brief and the checks agree. Every row constraining a reached interface is listed, not only the work item's, so the builder sees what else depends on that contract."
test_refs = "TC-755"
status = "Drafted"
phase = 6

[design.LLR-636]
sr_refs = ["SR-254"]
title = "A requirement of the work item that reaches no component is unplaced, and an identifier the context follows that names no live row is unknown"
detail = "The context lists as unplaced each design row below the work item's cited requirements that reaches no interface a component owns, and each cited requirement that reaches no such interface itself and has no design row below it that does. It lists as unknown, each once in the order met, each identifier it follows that names no live row: a requirement the work item cites, an interface named by the constrains cell of a cited requirement or of a design row below one, a component named as a reached interface's owner and a component named in a reached component's parent cell. An unknown identifier is followed no further, so an interface whose owner is unknown reaches no component."
rationale = "A requirement with no placement interface is a legal decomposition and a gap worth seeing, and a dangling identifier is a defect worth seeing, so the context names both instead of dropping them; the two are kept apart because one is a row not yet placed and the other a link to nothing."
test_refs = "TC-756"
status = "Drafted"
phase = 6

[design.LLR-637]
sr_refs = ["SR-254"]
title = "A work item citing no requirement takes its context from the interfaces its specification's context and done-when sections cite"
detail = "When a work item cites no system requirement, its context is derived from each interface identifier written as a whole word in its specification's context section or its done-when section, in order of first appearance and each once: an identifier naming a live interface row reaches that interface, its owner, its form and the rows constraining it as a requirement's reached interface does, and one naming no live row is unknown. An identifier anywhere else in the specification is not read, and when the work item cites any system requirement no identifier in its specification is read."
rationale = "A work item with no requirement still acts on named interfaces, and its context and done-when sections are where its specification says what it acts on and what done means; reading only those keeps a passing mention in a history note or a scope answer out of the context. A work item that cites requirements is placed through them, so its prose is not a second source."
test_refs = "TC-757"
status = "Drafted"
phase = 6

[design.LLR-638]
sr_refs = ["SR-254"]
hat_refs = ["PERFORMANCE"]
title = "The component-context block opens with what it was derived from, orders its components by the requirements they hold and stays within 12,000 characters"
detail = "The block opens with one line naming the work item and the requirements, or the cited interfaces, its context was derived from; when no component is reached it opens instead with one line saying the work item has no component context. The components follow, the one holding the most of the work item's requirements first, a tie going to the one owning more of the reached interfaces and then to the lower component number. Each renders whole while the block, with every later component on one line and the unplaced and unknown lists after them, stays within 12,000 characters; from the first component that would pass that bound, it and every later one render one line each, giving the component's id, its name and its counts of reached interfaces and files. The unplaced and unknown lists follow, ten identifiers to a line. When the block would still pass 12,000 characters, it keeps its lines in order while they fit and ends with one line saying how many lines were left out, that line included in the bound. The bound applies to the block alone: no other part of a brief carrying it is cut."
rationale = "A brief has a reading budget, so the block is bounded, and the components holding most of the work item's requirements are the ones a builder needs whole first; a summarized component still names itself and its size, so nothing reached is silent. A line of its own for a context that reaches no component keeps an empty context from reading as a lost one."
test_refs = "TC-758"
status = "Drafted"
phase = 6

[design.LLR-639]
sr_refs = ["SR-254"]
hat_refs = ["INTEGRITY-RECOVERABILITY", "SECURITY"]
title = "The build brief, the single-plan brief and the dual-plan planner's brief each carry the work item's component-context block"
detail = "The worker assignment brief carries the block after its registry joins and before its branch diff; the single-plan brief carries it after the inputs its plan must cite; and the dual-plan planner's brief carries it among its inputs when its template declares the block's slot, an operator's template without the slot composing without the block. Each carries the block as rendered. The critic's, the arbiter's, the critique's and the reviewer's briefs carry none. When the rows, the component headers or the contract bodies cannot be read, the block is one line naming what could not be read, and the brief still renders."
rationale = "The briefs that start a build or a plan are where a builder or planner first needs the parts its work touches; a judge's brief is left without it so the judge reads the work against the specification and the diff, not a derived summary. The block informs and authorizes nothing, so a context that cannot be derived says why in the brief rather than stopping the build, and nothing beyond the rows, headers and bodies reaches the runner through it."
test_refs = "TC-759"
status = "Drafted"
phase = 6

[design.LLR-640]
sr_refs = ["SR-254"]
title = "The attended launcher's context command writes a work item's component-context block to a named file"
detail = "The attended launcher's brief tool has a context command taking a work item and an output file. It finds the work item's specification across the repository's work folders as the review and plan renders do, derives the block from it as the briefs do, writes the block to the output file and exits 0; with no specification of the work item in the tree it refuses with exit 2, naming the work item, and writes nothing."
rationale = "An attended builder starts from a hand-written prompt, not a rendered template, so the kit gives the coordinator and the builder one command that writes the same block the briefs carry, rather than a second derivation or a copy pasted by hand."
test_refs = "TC-760"
status = "Drafted"
phase = 6
constrains = ["IF-288"]
```

### 4.3 The re-cut design rows (text only, both `Accepted`; amendments)

**LLR-071** (SR-155; title unchanged, "Allowlist-only dual-plan briefs"). Its
"only from the system-requirement and interface registries" is false once the
planner brief carries the block (and was already false for the perspectives
block, LLR-360's). Dropping "only" and naming the block removes the
contradiction; the redaction stays stated in the rest of the row.

- Before: "Builds planner, critic and arbiter briefs only from the
  system-requirement and interface registries, with strict template slots, ..."
- After: "Builds planner, critic and arbiter briefs from the system-requirement
  and interface registries, and the planner brief also from the work item's
  component context, with strict template slots, ..." The rest of the detail is
  unchanged. Traced cell: `test_refs` gains TC-759.

**LLR-313** (SR-146, SR-154, SR-235; its single-plan sentence). Its list of
what fills the single-plan template would leave out the new slot.

- Before: "A single-plan brief strictly fills the shipped single-plan template
  with the specification, ordered Done-when clauses, required registry
  references, and one planner output path under the scratch location the
  command is given; ..."
- After: "A single-plan brief strictly fills the shipped single-plan template
  with the specification, ordered Done-when clauses, required registry
  references, the work item's component context, and one planner output path
  under the scratch location the command is given; ..." Nothing else changes.
  Traced cell: `test_refs` gains TC-759.

**Rows read and left unchanged:** LLR-162 (generic catalogue text; S-d);
LLR-061 (its list of the worker prompt's parts is not exclusive and its one
constraint, never the status surface, holds); LLR-153 (intake's block is
unchanged, D8); LLR-176 (SR-175's pinned conventions: the planning surface still
reads only the two registries, the new composer sits in `agent_brief.py`, which
`tests/test_brief_egress_conventions.py` already sweeps for authorship tokens and
`log.md` strings); LLR-403, LLR-421, LLR-481, LLR-367, LLR-373 (reused as they
are).

### 4.4 A routed pointer on an accepted row (D5)

**LLR-581** (the effective-contract reader, SR-159, `Accepted`) gains
`constrains = ["IF-337"]`; its text does not change. `Constrains` is a traced
cell of the design tier (`acceptance_record.SPINE_TRACED_CELLS`), so no accepted
text moves, but it is also a **routed** traced cell
(`record_rows.ROUTED_TRACED_CELLS`: an LLR's `SR-Refs` and `Constrains`), so the
change goes to adjudication like an amendment: the sitting judges whether the
re-point moved LLR-581's scope (it does not: the row already states every answer
IF-337's form gives). The pointer places LLR-581 at CMP-006 and puts its TC-691
(Smoke, executable) in IF-337's reach, which satisfies LLR-421's strict reach
check. Because LLR-581 is accepted and constrains IF-337, a file of CMP-006 must
state `Contract IF-337:` in the same commit, or `trace.py --strict` reports the
orphan finding the thirty-third sitting met (HANDOFF §9, WI-1124).

The alternative that leaves LLR-581 untouched: a new case (TC-761) verifying
LLR-581 and naming IF-337, its evidence one existing reader test in
`tests/test_contract_home.py` gaining the `TC-761` tag. IF-337 is then reached
through a naming case, LLR-581 is placed by observation, and the sitting judges
TC-761 as a first acceptance instead of LLR-581's re-point (D5).

### 4.5 Interface rows

```toml
[interface.IF-337]
rationale = "The brief composers render each interface's form from whichever home holds the contract, so they read it through the one reader rather than the row's cell, which stops being the home once a file states the body."
owner = "CMP-006"
requestors = ["CMP-008"]
channel = "call"
data = """
request: a repository root; answer: for each live interface row,
its form and where the form was read from: the repository path of the one
file on the declared scan surface stating its body, or none when the form is
its row's data cell; no form when the row has no data cell and no file states
a body, or when two or more files state one"""
version = "v1"
status = "Drafted"
```

Its home: `contract_home.py`'s module docstring gains, after its `Component:`
line, `Contracts: IF-337 — the interface seam this module declares (process.md
§8; row of record in docs/requirements/interfaces.toml).` and a `Contract
IF-337:` body with the same text word for word, followed by a blank line. The
row and the body are introduced in one commit with the same text under the one
normalization (WI-1030's IF-333 to IF-336 did the same); if the hand-over refuses
that commit, the row goes in one commit and the body in the next. The form names
no code (`call_form_findings` and the row-text check run in the hooks).

**IF-316**: `requestors = ["CMP-006", "CMP-008", "CMP-009"]`; nothing else
changes. `agent_brief.py`'s `Requests:` line in the same commit (a tag whose
row's side does not name the file's component is a role finding).

**IF-288**: its body in `review_brief.py`'s docstring opens "six commands" and
ends "...; context --wi <work item> --out <file>"; the cell is regenerated
(`trace.py --root . --regen-forms`) in the same commit, which passes the
hand-over because the body exists on both sides (WI-1030's IF-022 precedent).
IF-289 is unchanged: the command's 0 is "a brief written", its 2 "refused".

**`agent_brief.py`'s role line** becomes `Requests: IF-109, IF-110, IF-316, IF-337`.

### 4.6 The new test cases

```toml
[test.TC-755]
verifies = ["SR-254", "LLR-635"]
level = "Unit"
method = "Derive the context of a work item citing one requirement, over rows held in memory: a top-level design row constraining an interface a first component owns; a child design row below it, verified by a test case naming an interface a second component owns; a design row constraining an interface an external party owns; a design row of another requirement constraining the first interface; example rows of every tier; the second component's parent cell naming a third, the third's a fourth and the fourth's the third again; the first component's parent cell naming a fifth whose parent cell names the first; and component headers declaring files of each component. Then render the context of a repository whose first interface's body is stated in a file of its owner beside a stale data cell, and whose second interface's form is its data cell."
tier = "Smoke"
expected = "The first and second components are reached and no other; the first interface lists the work item's design row and the other requirement's design row, the second lists the child design row; the external party's interface reaches nothing; the second component's ancestors are the third, then the fourth, each once; the first component's only ancestor is the fifth, never itself; each component lists the files whose headers name it and holds one of the work item's requirements; no example row appears. The first interface's form is its body's text, read from the stating file's path, and the second's is its data cell, read from its row."
automated = "Yes"
status = "Drafted"
phase = 6

[test.TC-756]
verifies = ["SR-254", "LLR-636"]
level = "Unit"
method = "Derive the context of a work item citing four requirements and one identifier naming no requirement row: the first requirement's design row reaches a component and a second design row below it constrains nothing; the second requirement has no design row and constrains nothing; the third's only design row constrains an interface an external party owns; the fourth itself constrains an interface a component owns. The first requirement's design row and the fourth requirement each also name, in their constrains cells, the same interface with no row; one reached interface's owner names a component with no row; and one reached component's parent cell names a component with no row."
tier = "Smoke"
expected = "Unplaced: the design row that constrains nothing, the second requirement, the third requirement and its design row; the first and fourth requirements are not unplaced. Unknown, each once in the order met: the cited identifier, the interface with no row (named twice, listed once), the owner with no row and the parent with no row; the interface whose owner is unknown reaches no component, and nothing is followed past an unknown identifier."
automated = "Yes"
status = "Drafted"
phase = 6

[test.TC-757]
verifies = ["SR-254", "LLR-637"]
level = "Unit"
method = "Derive the context of a work item citing no requirement whose specification cites one interface twice in its context section, a second in its done-when section, an identifier naming no interface row in its done-when section, a third interface in its scope answers, a fourth in its title and a fifth joined to a longer word; then of the same specification with one requirement cited that reaches none of those interfaces."
tier = "Smoke"
expected = "With no requirement cited, the first and second interfaces are reached, in that order and once each, with their owners, forms and constraining rows; the identifier naming no row is unknown; the third, fourth and fifth are not read. With the requirement cited, no identifier of the specification is read and none of them is unknown."
automated = "Yes"
status = "Drafted"
phase = 6

[test.TC-758]
verifies = ["SR-254", "LLR-638"]
level = "Unit"
method = "Render blocks over derived contexts: four components holding three, one, one and one of the work item's requirements, the second owning two reached interfaces and the third and fourth one each, the third and fourth numbered nine and ten; a context whose whole block measures exactly 12,000 characters, then 11,999, then 12,001, its last component padded through an interface's form; a context whose first component alone passes the bound and whose second is small; a context with 3,000 unknown identifiers; a work item citing no requirement and no interface; a work item whose requirements reach no component; and the dual-plan planner's brief over a goal of 13,000 characters beside a block at the bound."
tier = "Smoke"
expected = "The components come in the order three held, then the one owning two interfaces, then number nine before number ten. At 12,000 and at 11,999 characters every component renders whole; at 12,001 the last renders one line giving its id, its name and its interface and file counts, and the block is at most 12,000 characters. Past the bound the first and the small second both render one line. The 3,000 unknown identifiers fill lines of ten and the block ends, at most 12,000 characters long, with one line counting the lines left out. Each work item reaching no component opens with the one line saying it has no component context, the second followed by its unplaced list. The planner's brief carries the goal whole."
automated = "Yes"
status = "Drafted"
phase = 6

[test.TC-759]
verifies = ["SR-254", "LLR-639", "LLR-313", "LLR-071"]
level = "Integration"
method = "In a repository whose work item's requirement reaches one component and which holds a cancelled precedent on the same requirement: render the worker assignment brief, the single-plan brief and the dual-plan planner's brief through the shipped templates; compose the planner's brief through an operator template without the block's slot; read the critic's, the arbiter's, the critique's and the reviewer's shipped templates for the slot; then make the interface registry unparseable and render the worker and single-plan briefs again."
tier = "Smoke"
expected = "The worker brief carries the block after its registry joins and before its branch diff; the single-plan brief carries it after its inputs; the planner's brief carries it among its inputs; each block is byte for byte the rendered block. The operator template composes with no block and no refusal; no judge's template declares the slot. With the registry unparseable each brief renders, its block one line naming the interface registry."
automated = "Yes"
status = "Drafted"
phase = 6

[test.TC-760]
verifies = ["SR-254", "LLR-640"]
level = "Integration"
method = "Run the attended launcher's context command for a work item whose specification is in the tree, then for an identifier with no specification."
tier = "Smoke"
expected = "The first exits 0 and writes to the named file the block the single-plan brief carries for that work item; the second exits 2, names the work item, and writes no file."
automated = "Yes"
status = "Drafted"
phase = 6
```

Each case's `evidence` is generated from the tests' `Implements: TC-NNN` tags
(`trace.py --regen` after the tests land); the watermark is raised with
`trace.py --bump-ids` (SR 254, LLR 640, TC 760, IF 337).

---

## 5. Tests

One new module, `tests/test_component_context.py`, `pytestmark =
pytest.mark.smoke`, written red first (each test fails before its code with
the named failure), then the code. The kernel tests build rows in memory; the
rendering, brief and command tests build a temporary repository the way
`tests/test_contract_home.py` (`_repo`, `_mod`, `_row`) and
`tests/test_plan_pass.py` (`_lane`) do; the planner's prompt is captured by
stubbing `plan_runner._dp_session` as `tests/test_dual_plan_routing.py` does.

### 5.1 New tests and the one-line breakage each must catch

The builder quotes, for each, the one-line edit made and the assertion that
failed, then restores the file and confirms `git status --porcelain` is
unchanged (WI-1030's record procedure).

| Test (case) | Drives | Breakage it fails on |
|---|---|---|
| `test_the_requirements_reach_their_components_interfaces_rows_and_files` (TC-755) | 2.3 rules 1-4 | walking top-level rows only (`llrs_under` replaced by an `SR-Refs` filter): the child's interface and the second component vanish; or listing only the work item's rows on an interface: the other requirement's row vanishes |
| `test_an_external_owner_reaches_no_component` (TC-755) | rule 3 | dropping the `CMP-` owner test: an `external:` entry appears |
| `test_ancestors_run_nearest_first_each_once_through_a_cycle` (TC-755) | rule 4 ancestry | stopping after one parent: the fourth component is missing; dropping the seen-set: the cycle never ends (a timeout guard in the test) |
| `test_each_form_is_read_through_the_effective_contract_reader` (TC-755, rendered through `component_context_block`) | form and home | passing each row's `Data` cell instead of the reader's answer: the stale cell "old" appears where the body's form belongs |
| `test_unreached_requirements_are_unplaced` (TC-756) | rule 6 | counting an SR as unplaced only when it has no design rows: the third requirement is missing; or placing at an `external:` owner: its design row is not unplaced |
| `test_dangling_identifiers_are_unknown_and_followed_no_further` (TC-756) | rule 7 | skipping the owner liveness test: a component entry named for the missing owner appears |
| `test_with_no_requirements_the_context_and_done_when_tokens_are_read` (TC-757) | 2.5 | scanning the whole spec text: the scope-answer token is reached; or dropping the boundary look-behind: the joined token is read |
| `test_with_requirements_no_spec_token_is_read` (TC-757) | the `sr_refs` rule | always passing the tokens: the context section's interface is reached |
| `test_components_order_by_held_then_interfaces_then_number` (TC-758) | 3.2.1 | sorting by the id string: CMP-10 precedes CMP-9; dropping the interface tie-break: the two-interface component is not second |
| `test_the_bound_keeps_the_block_whole_at_and_under_12000_and_summarizes_over` (TC-758, parametrized 11,999, 12,000, 12,001) | 3.2.2 | `<=` written `<`: the 12,000 case summarizes; the bound constant set to 12,001: the 12,001 case stays whole |
| `test_past_the_bound_every_later_component_is_one_line` (TC-758) | "each remaining component" | `break` written `continue`: the small later component renders whole |
| `test_a_block_whose_lists_pass_the_bound_ends_with_a_left_out_line` (TC-758) | 3.2.3 and ten ids a line | removing the closing guard: the block passes 12,000; one list line holding every id: the left-out count covers it whole |
| `test_no_component_reached_says_so_in_one_line` (TC-758, both modes) | the opening line | returning an empty block when nothing is reached: the line is missing |
| `test_the_rest_of_the_brief_is_never_cut` (TC-758) | 3.2.4 | clipping the planner's assembled prompt to the bound: the 13,000-character goal is cut |
| `test_the_worker_brief_carries_the_block_between_the_joins_and_the_diff` (TC-759) | 3.3 worker | dropping `{component_context}` from the template: the block is absent (`str.format` ignores the unused value, so the test, not a refusal, catches it) |
| `test_the_single_plan_brief_carries_the_block_after_its_inputs` (TC-759) | 3.3 single plan | not passing the value: the strict fill refuses the render |
| `test_the_planner_brief_carries_the_block_and_an_older_override_composes` (TC-759) | 3.3 dual plan | filling the slot without `declares_slot`: the older override raises the unknown-slot `ValueError` |
| `test_no_judge_brief_declares_the_slot` (TC-759) | judges carry none | adding the slot to the critic template: the test fails |
| `test_an_unreadable_registry_renders_one_line_and_the_brief` (TC-759) | 3.4 | removing the gatherer's catch: the worker render raises |
| `test_the_context_command_writes_the_block_and_exits_0` (TC-760) | 3.6 | the command writing the single-plan brief instead of the block: the file differs |
| `test_the_context_command_refuses_a_work_item_with_no_spec` (TC-760) | 3.6 refusal | catching the missing spec and writing an empty file: a file exists |
| `test_the_builder_agent_reads_its_component_context_first` (no case: this repository's agent definition) | 3.6 kit-builder | deleting the line from `.claude/agents/kit-builder.md`: the command string is absent |

### 5.2 Existing tests and files that change

- `tests/golden/worker-prompt-one-row.txt` (TC-061's golden, via
  `test_the_one_row_prompt_renders_as_today`): gains the block between the
  Assignment lines and the Rules. Its fixture has no registries and cites
  SR-001, so the block is "WI-005 has no component context." and "Unknown (no
  live row): SR-001". A deliberate re-stamp; TC-061's text does not change.
- `tests/test_plan_briefs.py` (`_slots_for`, the planner's exact slot set),
  `tests/test_dual_plan_routing.py` (`test_repair_prompt_for_a_contains_no_plan_b_content`)
  and `tests/test_hats.py` (`_compose`): each fills the shipped planner template
  with an explicit slot set, which the strict fill refuses once the template
  declares `{{COMPONENT_CONTEXT}}`; each gains `COMPONENT_CONTEXT=""` with a
  one-line comment.
- `project-trajectory/prompts/CATALOG.md`: regenerated (`gen_prompt_catalog.py`);
  the `WORKER` and `PLAN-SINGLE` rows change digest and slots. The digests are
  pinned nowhere else (`tests/test_prompts.py` and
  `tests/test_generated_freshness_wiring.py` compare against the regenerated
  file).
- `tests/test_prompts.py::test_every_template_declares_its_slots_in_its_dispatcher_notes`
  and `test_the_worker_template_carries_no_stray_brace` pass once the notes name
  the slot; `test_the_worker_brief_sent_body_cites_no_record_of_this_repository`
  passes because the template adds only the slot.
- `tests/test_agent_loop_worker.py::test_worker_prompt_carries_the_context_block_computed_fresh`
  keeps passing: the new block never contains "Context refs".
- `tests/test_plan_pass.py::test_the_planner_brief_names_each_input_by_its_registry`
  keeps passing: the block never contains "(absent here)".
- Not changed: `tests/test_frame_context.py` (no new outward interface),
  `tests/test_import_layers.py` (module-level imports; no new cycle: none of
  `contract_home`, `arch_inputs` or their imports reaches `agent_brief`, and
  `agent_brief` does not reach `plan_runner`), `tests/test_module_size_ratchet.py`
  (no module crosses 1,000 SLOC; the builder quotes the measured SLOC of
  `kitlib/spine.py`).

### 5.3 What runs before each commit

`run_menu.py iterate`, then every test module importing a module the commit
changed (`grep -l` over `tests/` for `load_script("<name>")`, `import <name>`,
and for the kernel `kitlib.spine`/`_kitspine`/`kitlib import spine` and
`kitlib.registry`), with `-n 6`, `-p no:cacheprovider` and the fixed basetemp:
about 33 modules for `kitlib/spine.py`, 10 for `kitlib/registry.py`, 18 for
`adjudicate_brief.py` (D10), 9 for `agent_brief.py` plus the 25 importing
`agent_loop.py` (which re-exports `worker_prompt`), 8 for `review_brief.py`, 4
for `plan_runner.py`, 3 for `contract_home.py`. Plus the whole-tree tests:
`test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`,
`test_dogfood_sync`, `test_frame_context`, `test_brief_egress_conventions`,
`test_prompts`, `test_generated_freshness_wiring`. `trace.py --root . --strict`
and `check_trajectory.py --strict` before each commit that touches rows. Never
the unfiltered suite: the landing runs it.

---

## 6. The shipped side

**RESYNC entry** (`project-trajectory/RESYNC_PACK.md`, anchored `[since ac1eed74a]`,
added in commit 4):

> ### Each build and plan brief carries its work item's component context, and the attended launcher writes it on request [since ac1eed74a]
>
> **What changed.** The worker assignment brief, the single-plan brief and the
> dual-plan planner's brief carry a new block: the components a work item's
> requirements reach (through the interfaces they constrain or are observed at),
> each with its ancestry, its reached interfaces with their forms and the rows
> constraining them, and its files by `Component:` header; requirements reaching
> no component listed as unplaced, ids naming no row as unknown; with no
> `sr_refs`, the `IF-NNN` tokens of the spec's `## Context` and `## Done-when`.
> At most 12,000 characters, later components summarized on one line. A
> project with no component rows sees "has no component context" and its
> requirements listed unplaced. `review_brief.py` gains `context --wi <work
> item> --out <file>`. The kernel gains `component_context`,
> `component_ancestors` (`scripts/kitlib/spine.py`) and `context_section`,
> `spec_interface_tokens` (`scripts/kitlib/registry.py`).
>
> **What to do.** Overwrite the kit-owned files together: an older
> `prompts/plan-single.template.md` beside the new scripts refuses the
> single-plan render (unknown slot `component_context`); an older
> `prompts/worker.template.md` silently omits the block. An operator
> `--prompt-map` override of the dual-plan planner keeps composing without the
> block; add `{{COMPONENT_CONTEXT}}` under its inputs to receive it.
>
> **Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
> `scripts/kitlib/registry.py`, `scripts/agent_brief.py`,
> `scripts/review_brief.py`, `scripts/plan_runner.py`, `scripts/contract_home.py`,
> `scripts/adjudicate_brief.py` (D10), `prompts/worker.template.md`,
> `prompts/plan-single.template.md`, `prompts/dual-plan-planner.template.md`,
> `prompts/CATALOG.md`.
>
> **Project-owned files — edit:** none (an operator's planner override, as above).

**Catalogue:** regenerated in commit 3 (`gen_prompt_catalog.py`; the hook's
`prompt-catalog` step checks it).

**Adopters** need no registry row and no migration. IF-337 and the IF-316 and
IF-288 changes are this repository's architecture rows; the kit's docstring
contracts sit outside an adopter's declared scan surface, as every kit
script's do. `.claude/agents/kit-builder.md` does not ship.

---

## 7. Branch, commits, close-out, landing and sitting

One branch, `maint/wi-1029`, five commits, each green under the iterate checks
and section 5.3's run; `trunk_step.py --root . --regen` before each commit that
changes rows, templates or a contract body (HANDOFF §5 rule 6); every registry
and spec file written LF (`git ls-files --eol`, `w/lf`).

1. **The derivation.** Rows SR-254, LLR-635, LLR-636, LLR-637, TC-755, TC-756,
   TC-757; the spec's `sr_refs`; `kitlib/spine.py` (namedtuples,
   `component_ancestors`, `component_context`); `kitlib/registry.py`
   (`context_section`, `spec_interface_tokens`); `adjudicate_brief._spec_context`
   reading through `context_section`, its clip unchanged (D10); the kernel and
   token tests (TC-755's reader test waits for commit 2). `trace.py --bump-ids`;
   evidence regenerated.
2. **The block.** `agent_brief.component_context_block` and its renderers; IF-337
   (row and `contract_home.py` body, one commit); IF-316's requestor; LLR-581's
   `constrains`; `agent_brief.py`'s `Requests:` line; LLR-638 and TC-758; the
   bound, order, no-context and reader tests. `trace.py --regen-forms` reports
   every form cell current.
3. **The briefs.** The three templates and their notes; `worker_prompt`,
   `render_plan`, `plan_runner._context_slots` (and the module-level
   `import agent_brief` in `plan_runner.py`, with the sibling-fallback idiom);
   LLR-639 and TC-759; LLR-071's and LLR-313's text and `test_refs`; the golden
   and the three slot-set tests; the catalogue regenerated.
4. **The attended command.** `review_brief.py context`; IF-288's body and
   `--regen-forms`; LLR-640 and TC-760; `.claude/agents/kit-builder.md` (the
   "Read first" line and the corrected "Rows" bullet) and its pin test; the
   RESYNC entry.
5. **Close-out.** The spec's `## Deliverable` (before `## Context`), moved with
   `spec_move.py` to `docs/archive/work/complete/`; the log fragment
   `docs/log.d/WI-1029-brief-component-context.md` opening `## `; no decisions
   record unless a design call arises that no row states (§5 rule 11). Before
   it, the **dry run** (HANDOFF §9): in a throwaway clone under `D:/rt1029/`,
   flip SR-254, LLR-635 to LLR-640 and TC-755 to TC-760 to `Accepted` with the
   act's own copy step, run `trace.py --strict`, quote the result in the
   Deliverable, discard the clone; every form or orphan finding is fixed first.

**Review** (HANDOFF §4.4): a code and prose branch, so Sol reads the whole diff
and Neon low (if agy is live) the prose part (rows, templates, RESYNC entry,
agent definition), with `docs/rubrics/kit-change-review.md`.

**Landing** (§7): after WI-1130 lands. Both append rows to the design and
test-case registries and raise the watermark: keep both sides' rows (the §9
keep-both warning: diff each side's rows against the merged file and run
`trace.py --strict`), take the higher mark per space, then `trace.py
--bump-ids`. If trunk has changed IF-288, IF-316 or the interfaces near IF-337
meanwhile, move the cell change to the side lacking it before merging (§9). Run
the hook's steps on the staged merge (`check.py --run-steps <the pre-commit
list>`), then `landing_checks.py --work-item WI-1029 --tip maint/wi-1029` in the
background, `--verify`, and commit `Merge maint/wi-1029: each build and plan
brief carries its work item's component context (WI-1029)` with the
`Landing-Checks:` line; regenerate and commit the views after.

**The sitting:** one combined sitting (first acceptance and amendment), after the
landing. It judges **16 rows**: SR-254 (a decomposition round, so every
applicable hat's outcome line and a stopping-boundary line per retained chain),
LLR-635 to LLR-640 and TC-755 to TC-760 as first acceptances, and LLR-071 and
LLR-313 (text) and LLR-581 (its routed `constrains` pointer) as amendments.
IF-337, IF-316, IF-288 and the two `test_refs` cells (traced, not routed) are
not judged rows. Dry-compose it under a closed sitting's id first (§9).
**Brief size:** about 55 to 65 KB: the chain's new rows about 15 KB (the SR
about 2.5 KB, each design row 1 to 1.5 KB, each case about 1 KB), LLR-313's
before and after about 11 KB, LLR-581's about 3 KB and LLR-071's about 2 KB,
the hats block about 5 KB, and the templates' fixed text and the linked rows
(SN-025, SN-041, SR-146, SR-155, SR-159) the rest.

---

## 8. Found, not this row's

- The dual-plan hat templates are launched by the loop but are not in the
  prompt catalogue or the per-session digest telemetry (`prompts.py` states it
  as a choice); SR-146 says "every prompt the delivered loop launches".
- `amendment_brief.py` imports the effective-contract reader with no role tag
  for it (covered by its other `Requests:` tags); once IF-337 exists it could
  take `Requests: IF-337`. `intake.py` reads IF-316's back-link index with no
  tag naming IF-316.
- The worker brief carries intake's "interface seams of the touched components"
  beside the new block (D8); a successor could retire that section.
- LLR-061's list of the worker prompt's parts omits the registry-joins block it
  has carried since WI-388 (and now the component context); not exclusive, so
  not contradicted.

---

## Decisions for the coordinator to confirm

- **D1. A new SR states the obligation.** Neither SR-146 nor SR-159 states that a
  brief carries a work item's component context, so every new design row would
  exceed its parent. Proposed: mint one SR (written here as SR-254, the next
  free id; it needs an SR range for this branch) with the text in 4.1, sn_refs
  SN-025 and SN-041, hat_refs SECURITY, PERFORMANCE and MAINTAINER, boundary
  B-10 and B-05; the spec's `sr_refs` gains it. Alternatives: parent the
  derivation under SR-249 and the rendering under SR-175 (no new SR, but both
  rows would exceed their parents and likely return), or amend SR-146 (two
  obligations in one row).
- **D2. The derivation lives in `kitlib/spine.py`,** as the spec says (about 970
  of the size ratchet's 1,000 SLOC after; the builder stops if it would pass).
  Alternative: a new kernel module (`kitlib/component_context.py`, CMP-006) with a
  `docs/kernel-modules-allow` line and a shipped-inventory row, which keeps
  `spine.py`'s headroom.
- **D3. What the block lists per component.** "Its boundary interfaces" read as
  the interfaces it owns that the work item's requirements reach (or its spec
  cites), not every interface on its boundary (CMP-006 owns 99 and CMP-008 79,
  whose forms alone would pass the bound); "the LLRs
  and SRs constraining them" read as every row constraining or observed at each
  such interface (`interface_reach`), not only the work item's; "its files" as
  every file whose header names it.
- **D4. Unplaced and unknown.** Unplaced: each design row `llr_placement` places
  nowhere, and each cited SR that neither itself nor any row below it reaches a
  component; an `external:`-owned interface places nothing (LLR-403), so it is
  not rendered. Unknown: the five link kinds of 2.3 rule 7.
- **D5. The declared edges.** IF-337 (new `call`, CMP-006 owns, CMP-008 requests)
  for the effective-contract reader, its body in `contract_home.py`; IF-316's
  requestors gain CMP-008; `agent_brief.py` takes IF-110, IF-316 and IF-337 with
  its `Requests:` line. IF-337 needs a row pointing at it with an executable case:
  proposed, the accepted LLR-581 gains `constrains = ["IF-337"]`, its text
  unchanged (HANDOFF §5 rule 4 says an accepted row's amendment changes text
  only, and `Constrains` is a routed traced cell, so this goes to the sitting as
  LLR-581's re-point: confirm it is allowed). Alternatives: a new case TC-761
  verifying LLR-581 and naming IF-337 (4.4), leaving LLR-581 untouched; or no new
  or changed interface rows at all (the cross-component check already passes
  these imports through its component-pair cover, as `amendment_brief.py`'s
  does today), against S5's instruction.
- **D6. The attended route.** A `context` command on `review_brief.py` (IF-288's
  sixth command; LLR-640) writes the block, and `.claude/agents/kit-builder.md`'s
  "Read first" tells the builder to run it; its stale `module`/`code_symbol`
  clause is corrected in the same edit. Alternative: drop the agent definition
  from Done-when 4 (a spec change), leaving the coordinator to paste the block.
- **D7. The re-cuts.** LLR-071 and LLR-313, text only, one phrase each (4.3),
  their `test_refs` gaining TC-759. LLR-162 needs no re-cut (S-d); LLR-061,
  LLR-153 and LLR-176 hold.
- **D8. Intake's block stays.** The worker brief carries both intake's advisory
  joins and the new block; trimming intake's seams section would re-cut LLR-153
  and change minted rows' bodies. Alternative: retire that section here.
- **D9. A read failure is one line, and the brief renders** (the block informs
  and authorizes nothing). Alternative: refuse the brief.
- **D10. One reader of a spec's `## Context`.** `kitlib.registry.context_section`
  takes the scan from `adjudicate_brief._spec_context`, which delegates with its
  clip unchanged (adds `adjudicate_brief.py`'s 18 importing test modules to
  commit 1's run). Alternative: leave the private copy and add a second reader.
- **D11. Module-level imports.** `agent_brief.py` imports `contract_home` and
  `arch_inputs`, and `plan_runner.py` imports `agent_brief`, at module level
  (about 7 ms; no cycle), so the deferred-import window (48, its top) is not
  re-stamped. Alternative: deferred imports inside the gatherer, re-stamping the
  window to 51 with the reason.
- **D12. The order and bound details.** Ties go to more reached interfaces, then
  the lower component number; in token mode every held count is 0 and the
  tie-breaks order; the lists carry ten ids a line; a block still over the bound
  ends with one left-out line inside the 12,000 characters.
- **D13. One branch, five commits, then one combined sitting of 16 rows**
  (about 55 to 65 KB), landed after WI-1130.

---

## The coordinator's answers (2026-12-08, the seventeenth session)

Read against the code at `ac1eed74a` and the drill's precedents.

- **D1. Confirmed.** SR-254 is minted for the obligation, as written in 4.1
  (the coordinator's precedent: SR-252 at WI-1111's D1, SR-253 at F-10's D5).
  The branch's range gains SR 254 to 254; the spec's `sr_refs` gains it in
  commit 1.
- **D2. Neither offered home: a new CMP-008 script.** The kernel allow list
  admits a module whose consumers span components by design (each entry
  says so); this derivation's only consumers are CMP-008's brief renderers,
  so a new kernel module would claim a reason it does not have, and putting
  it in `kitlib/spine.py` would leave that module about 30 lines under its
  ratchet for every later row. So the derivation (pure, taking its rows,
  forms and header declarations as arguments, tested in memory as 5.1
  says), the gatherer and the renderers go in one new script,
  `project-trajectory/scripts/component_context.py`, `Component: CMP-008`.
  The renderers (`agent_brief`, `review_brief`, `plan_runner`) import it
  within their own component, which is no seam, as the spec's S5 wanted of
  the kernel. Consequences for the plan: section 1's edges into
  `contract_home.py` (IF-337), `arch_inputs.py` (IF-316) and
  `spine_carrier.py` (IF-110) are taken by the new script, and its role line
  is `Requests: IF-110, IF-316, IF-337` (`agent_brief.py`'s line stays
  `Requests: IF-109` unless it still imports one of those itself); section
  2.4's added names move to the new script (the token reader and
  `context_section` stay in `kitlib/registry.py`, which owns the spec
  body's shape, D10); section 6's RESYNC entry lists the new script and not
  `kitlib/spine.py`; the shipped-file inventory and anything that pins the
  kit's script list take the new file (find them; WI-1030 added scripts the
  same way). No row text changes: the rows name no code.
- **D3. Confirmed.** Reached interfaces only, every row on each, every file by
  header.
- **D4. Confirmed.**
- **D5. Confirmed as proposed:** IF-337 (row and body in one commit, or row
  then body if the hand-over refuses), IF-316's requestors gain CMP-008, and
  the accepted LLR-581 gains `constrains = ["IF-337"]` with its text
  unchanged. §5 rule 4 is about status (never flip to `Accepted`); a routed
  traced cell on an accepted row is an amendment the sitting judges, which
  is what the design link is. The Deliverable names LLR-581 for the sitting
  as an amendment (its routed pointer). Not TC-761.
- **D6. Confirmed.** The `context` command and `kit-builder.md`'s two lines.
- **D7. Confirmed.** LLR-071 and LLR-313, one phrase each; no other re-cut.
- **D8. Confirmed.** Intake's block stays (8.3 recorded as found, not filed).
- **D9. Confirmed.** One line naming what could not be read; the brief renders.
- **D10. Confirmed.** One `## Context` reader in `kitlib/registry.py`; the
  adjudication brief delegates with its clip unchanged.
- **D11. Confirmed.** Module-level imports; the deferred-import window is not
  re-stamped. If the import-layer test shows a cycle after D2's move, stop and
  report.
- **D12. Confirmed.**
- **D13. Confirmed,** with two changes of route since the plan was written
  (the operator, 2026-12-08): the prose part of the review goes to Gemini
  Hydrogen at high effort, not Neon low; and the sitting runs on an
  independent Claude Opus session, not Neon. The landing follows WI-1130's.
