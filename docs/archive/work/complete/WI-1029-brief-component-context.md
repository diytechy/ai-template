+++
id = "WI-1029"
title = "The build and plan briefs render each work item's component context, derived from its SRs down to interfaces and files"
workstream = "process"
sr_refs = ["SR-146", "SR-159", "SR-254"]
specref = ""
needs = ["WI-1024", "WI-1025", "WI-1027"]
buildtier = "medium"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1029`, cut from `refactor_again` at
`ac1eed74a`, from the plan `docs/plans/WI-1029/plan.md` (`planmode =
"single"`, committed at `215603f56`, the coordinator's answers D1 to D13 at
`a75d14a73`), with the commit hooks on. The per-commit record, with every
check's summary line, red-first line, breakage proof, each new case's
clause-to-test table and the dry run, is `docs/plans/WI-1029/record.md`. Ids
minted from the brief's ranges only (SR 254; LLR 635 to 640 of 635 to 644; TC
755 to 760 of 755 to 766; IF 337 of 337 to 340), then `trace.py --root .
--bump-ids`. No status moved, no snapshot was taken, and there is no
decisions record (no call here falls outside a row or an answer).

- `db796864e`: the derivation (`scripts/component_context.py`, new, `Component:
  CMP-008`), the spec-token reader and the one `## Context` reader in
  `kitlib/registry.py`; SR-254, LLR-635 to LLR-637, TC-755 to TC-757.
- `d19e65859`: the block, its bound and its reader edge; IF-337 (row and body),
  IF-316's requestor, LLR-581's routed `constrains`; LLR-638, TC-758.
- `75bc2114f`: the worker, single-plan and dual-plan planner briefs; LLR-639,
  TC-759; LLR-071 and LLR-313 amended; the golden, the slot-set tests, the
  catalogue.
- `13cf00528`: `review_brief.py context`, IF-288's body; LLR-640, TC-760;
  `.claude/agents/kit-builder.md`.
- `394ee4ce1` (added): TC-755 and TC-758 drive two clauses no test drove.
- `796a8b09a`: the close-out.
- `bec903e77` (the coordinator's): the rulings on SR-254's crossing and form
  and on LLR-639's render-on-failure clause.
- `de825b8ef`: review round 1's fixes; the commit after it, its record.

**SR-254 (D1)**, `Drafted`, one `shall`: the delivered loop content renders a
work item's component context, derived from the rows, the component headers
and the contract bodies, in each brief that starts its build or plan and on
an attended launcher's request, within a declared size bound. Needs SN-025
and SN-041; hats SECURITY, PERFORMANCE and MAINTAINER. The plan's text, with
the coordinator's two rulings (`bec903e77`): it crosses B-10 alone (the
block goes out to a model runner with the brief), with `form =
"interface"`, and its criteria end "a context that cannot be derived is one
line naming why, and that alone stops no brief from rendering". The spec's
`sr_refs` gained it.

**D2's home.** The derivation, its gatherer and its renderers are one new
script, `project-trajectory/scripts/component_context.py` (`Component:
CMP-008`, `Requests: IF-110, IF-316, IF-337`), which the renderers import within
their own component; `kitlib/spine.py` is untouched, and `agent_brief.py`
keeps `Requests: IF-109`. The shipped inventory (`bootstrap_manifest.MAPPING`)
and the kit README carry the script.

- **Done-when 1, the derivation.** `component_context.component_context`
  (LLR-635, LLR-636) reads the cited requirements naming live rows and every
  design row below them through the one tree walk (`kitlib.spine.llrs_under`,
  WI-1027's), each live interface they constrain or are observed at
  (`interface_reach`), each reached interface's owner where it names a live
  component (an `external:` owner reaches nothing), each component's `part_of`
  ancestry (`component_ancestors`: nearest first, each once, never itself, a
  cycle stopping at its first repeat), each reached interface in id order with
  its channel, its form and home through the effective-contract reader
  (`contract_home.effective_contracts`, now IF-337) and every row constraining
  or observed at it, how many of the work item's requirements the component
  holds, and its files by `Component:` header (`arch_inputs.component_headers`,
  IF-316). "Unplaced": each design row the placement relation places at no
  live component (`llr_placement` the base, `unplaced_llrs` the count, a
  placement at an owner naming no component row dropped: review round 1) and
  each cited requirement reaching no interface a live component owns, itself
  or below, so the count differs from the strict check's only where an owner
  names no component row; "unknown": each followed id naming no
  live row (a cited requirement, a constrained interface, a reached
  interface's owner, a reached component's parent), each once in the order met,
  followed no further. Red first: `ERROR tests/test_component_context.py -
  FileNotFoundError: ... component_context.py`. Breakages, each one line,
  restored byte-exact with `git status` unchanged: the tree walk replaced by an
  `SR-Refs` filter (`assert ['CMP-1'] == ['CMP-1', 'CMP-2']`), the reached
  interface's rows filtered to the work item's (`LLR-4` vanishes), the `CMP-`
  owner test dropped, the ancestor frontier cut after one parent, the seen-set
  dropped (`RuntimeError: the ancestor walk did not end`), the requirement's
  unplaced rule reduced to "no design rows", the kernel's external-owner filter
  dropped, the owner liveness test skipped (`assert ['CMP-1', 'CMP-4',
  'CMP-55'] == ['CMP-1', 'CMP-4']`), the reader's data cell passed for the
  body (`assert 'the stale cell form' not in ...`), and the id-order sort made
  lexical (`assert 4 < 2`): each turns its test red.
- **Done-when 2, the size bound.** `render_block` (LLR-638) opens with the
  line naming what the context was derived from, or "WI-NNNN has no component
  context."; orders the components most-held first, then by more reached
  interfaces, then by component number (`CMP-9` before `CMP-10`); renders each
  whole while the block, with every later component on one line and the lists
  after them, stays within `COMPONENT_CONTEXT_BOUND = 12000` characters, and
  from the first that would pass it every component on one line (its id,
  name and interface and file counts); lists the unplaced and unknown ids ten
  to a line; and, only when the block would still pass 12,000, keeps its lines
  in order with one closing line counting those left out, inside the bound. No
  other part of a brief is cut. Red first: `AttributeError: module
  'component_context' has no attribute 'render_block'`. Breakages: `<=` -> `<`
  (the 12,000 case summarizes), the bound 12000 -> 12001 (`assert 12001 <=
  12000`), `break` -> `continue` (the small later component renders whole), the
  closing guard removed (`assert 33696 <= 12000`), ten ids a line -> 10000, the
  id-string sort (`CMP-10` before `CMP-9`), the interface tie-break dropped,
  the no-context line returned empty, the token-mode opening named as
  requirements, and the planner's assembled prompt clipped to 12,000 (the
  13,000-character goal cut): each turns its test red. On this repository the
  block for this item's three requirements measured 6,966 characters in
  3.08 s: CMP-006 whole, CMP-008 summarized, 18 ids unplaced.
  <!-- fig: cmd="python -c (component_context.component_context_block('.', 'WI-1029', ['SR-146', 'SR-159', 'SR-254']), timed, in process)" rev=d19e65859 -->
- **Done-when 3, a work item with no `sr_refs`.**
  `kitlib.registry.spec_interface_tokens` (LLR-637) reads the whole-word
  `IF-NNN` tokens of the spec's `## Context` section (`context_section`, now
  the one reader of it; the adjudication brief's `_spec_context` delegates
  with its clip unchanged, D10) and then its Done-when section, each once in
  order; a token naming a live interface reaches it, one naming none is
  unknown, and with requirements cited no token is read. A work item citing
  neither renders "WI-NNNN has no component context." Breakages: the whole
  spec scanned (the title's and scope answer's tokens read), the boundary
  look-behind dropped (`SUBIF-5` read), tokens passed beside requirements (the
  context section's interface reached): each turns its test red.
- **Done-when 4, the templates and the builder.** `worker.template.md`
  carries `{component_context}` after the registry joins and before the branch
  diff (`agent_brief.work_item_context`); `plan-single.template.md` a
  component-context paragraph after the inputs (`review_brief.render_plan`);
  `dual-plan-planner.template.md` `{{COMPONENT_CONTEXT}}` under its inputs,
  filled by `plan_runner._context_slots` only when the template declares it, so
  an older operator override composes without it (LLR-639). The critic,
  arbiter, critique and reviewer templates carry none. A registry, the header
  census or the contract scan that cannot be read makes the block one line
  naming it, and the worker and single-plan briefs still render (D9; the
  worker's advisory joins now catch the carrier's refusal too).
  `.claude/agents/kit-builder.md` is a static agent definition, so "render the
  block" there is the attended command (D6, LLR-640): `review_brief.py context
  --wi <work item> --out <file>` writes the block the single-plan brief carries
  (exit 0) or refuses with no spec (exit 2, nothing written); the agent's "Read
  first" tells its builder to run it and read the file before the code, and
  its stale "Rows" clause (the retired `module` and `code_symbol` cells) now
  says a design row names no file or symbol. IF-288's body and cell gained the
  command. The prompt catalogue regenerated (`gen_prompt_catalog: fresh (14
  prompts)`; `WORKER` and `PLAN-SINGLE` changed digest and slots); the worker
  golden gained the block's two lines. Breakages: the worker slot dropped from
  the template, the single-plan value not passed (`PromptError: PLAN-SINGLE:
  unknown slot(s) unpassed`), the planner guard skipped (`ValueError:
  DUALPLAN-PLANNER: unknown slot(s) COMPONENT_CONTEXT`), the slot added to the
  critic template, the gatherer's catch narrowed (the worker render raises the
  carrier's exit), the command writing the single-plan brief (the file
  differs), the command writing an empty file before refusing (a file exists),
  and the agent definition's command line deleted: each turns its test red.
- **Done-when 5, the tests.** `tests/test_component_context.py` (new,
  `smoke`-marked: every case citing it is Smoke and no test takes a scaffold,
  hooked-checkout or claimed-lane fixture), 26 tests (28 collected, the bound's
  parametrized three): a fixture work item's
  context, an unplaced design row and requirement, an unknown id, the bound
  at 11,999, 12,000 and 12,001 characters with the summary lines, a work item
  with no `sr_refs`, each brief, the command and the agent definition. Every
  importer of a changed module ran green, per commit, beside the iterate
  checks (`-n 6`; the lists are in the record):
  - commit 1: iterate `806 passed in 238.88s`; importers of `kitlib.registry`
    and `adjudicate_brief` with the whole-tree tests, 35 modules, `1690
    passed, 1 skipped in 1642.59s`;
  - commit 2: iterate `437 passed in 117.36s`; importers of `contract_home`
    with the whole-tree tests, 15 modules, `352 passed, 1 skipped in
    177.69s`;
  - commit 3: iterate `1014 passed in 257.40s`; importers of `agent_brief`,
    `agent_loop`, `review_brief` and `plan_runner` with the whole-tree tests,
    51 modules, `2351 passed, 2 skipped in 2135.34s`;
  - commit 4: iterate `460 passed in 147.50s`; importers of `review_brief`
    with the whole-tree tests, 17 modules, `564 passed, 1 skipped in
    312.96s`;
  - commit 5: iterate `41 passed in 36.74s`; the new module with the
    whole-tree tests, 10 modules, `218 passed, 1 skipped in 12.27s`;
  - review round 1 (`de825b8ef`): iterate `201 passed in 39.89s`; the new
    module whole `28 passed in 0.91s`; with the importers of `agent_brief`,
    `review_brief` and `plan_runner` and the whole-tree tests, 29 modules,
    `1029 passed, 1 skipped in 621.14s`.
  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate; python -m pytest <the importer modules the record lists> -q -n 6 -p no:cacheprovider" rev="db796864e..de825b8ef, each at its own commit" -->
  Each commit's `trace.py --root . --strict` and `check_trajectory.py --root .
  --strict` passed (`orphans=0 integrity=0 ... interface-findings=0`; `clean
  (1127 work item(s), 1006 done (89%), 37 cancelled, graph acyclic).`), the
  first iterate run of commit 3 apart (`integrity=2`, TC-759's triangle, fixed
  before the commit).
- **Done-when 6, the RESYNC entry.** "Each build and plan brief carries
  its work item's component context, and the attended launcher writes it on
  request [since ac1eed74a]" (variant F): the block, its bound and lists, the
  three briefs and their slots, the command, the kernel's two readers, and
  what to do: overwrite the kit-owned files together (an older single-plan
  template beside the new scripts refuses the render; an older worker template
  silently omits the block; an operator planner override composes without it
  until it adds `{{COMPONENT_CONTEXT}}`). No forced migration and no registry
  row: a project with no component rows sees "WI-NNNN has no component
  context.", every cited requirement and every design row below it unplaced,
  and each component id an interface those rows reach names as its owner
  unknown (an external party's interface reaches nothing). The entry says
  the worker and single-plan briefs still render on an unreadable input, the
  dual-plan planner's round still refusing an unreadable requirement or
  interface registry (review round 1).

**The dry run** (HANDOFF §9; record, "The dry run"). In a throwaway clone of
the branch at `de825b8ef` (after review round 1's fixes; the earlier runs at
`13cf00528` and `394ee4ce1` gave the same two results) under `D:/rt1029/`,
SR-254, LLR-635 to LLR-640 and
TC-755 to TC-760 set to `Accepted`:
- flips alone, `trace.py --root . --strict`: exit 1, thirteen `FINDING
  (acceptance record)` lines, one per flipped row (`... is ABSENT from the
  docs/archive/last_accepted snapshot`), `orphans=0`, no other finding;
- with the act's record copy (`baseline_snapshot.copy_live`, the step
  `intake.py snapshot` calls; it kept LLR-071, LLR-313 and LLR-581 owed):
  exit 0, no FINDING line, `Traceability: SN=31 SR=144 LLR=409 TC=489
  orphans=0 integrity=0 verified-mechanized=136 verified-demonstrated=7
  verified-vouched=0 drafts=17 budgets=4 budget-findings=0 components=4
  component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1
  paraphrase-advisories=2 domain-advisories=5`; `check_trajectory.py --strict`
  `clean`.
  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict (SR-254, LLR-635..640, TC-755..760 flipped, the record copy written)" rev=de825b8ef -->
No form, orphan or contract-home finding was armed, and no warning names
SR-254 or a new row: the two advisories the earlier runs met (both systems of
interest; no Form cell) went with the coordinator's ruling on SR-254.

**Acts owed, to ONE combined sitting** (first acceptance and amendment):
- First acceptances: SR-254; LLR-635, LLR-636, LLR-637, LLR-638, LLR-639,
  LLR-640; TC-755, TC-756, TC-757, TC-758, TC-759, TC-760.
- Text amendments of accepted rows: LLR-071 (`detail`: "Builds planner, critic
  and arbiter briefs only from the system-requirement and interface
  registries, with strict template slots, ..." -> "Builds planner, critic and
  arbiter briefs from the system-requirement and interface registries, and the
  planner brief also from the work item's component context, with strict
  template slots, ..."; `test_refs` "(see TC-071)" -> "(see TC-071); TC-759")
  and LLR-313 (`detail`: "... required registry references, and one planner
  output path ..." -> "... required registry references, the work item's
  component context, and one planner output path ..."; `test_refs` "TC-333;
  TC-419" -> "TC-333; TC-419; TC-759").
- An amendment of an accepted row's routed traced cell: LLR-581 gains
  `constrains = ["IF-337"]`, its text unchanged (D5).
- Off-spine and not judged: IF-337 (new, `Drafted`, its `Contract IF-337:` body
  in `contract_home.py`), IF-316 (requestors gain CMP-008) and IF-288 (its
  body and cell gain the `context` command).

**Where the plan was wrong** (record, "What the code showed"): the RESYNC
entry from commit 1 (the commit checks refuse a shipped change without one);
TC-759 verifies LLR-639, LLR-313 and LLR-071 and not SR-254 (the triangle
rule); the worker brief's advisory joins needed the carrier's refusal caught;
a dual-plan round needs the id watermark (a test fixture); `plan_runner.py`'s
two deferred `import plan_briefs` statements went with the module-level import
(48 -> 47 deferred edges, inside the window); and TC-755 and TC-758 took two
clauses of LLR-635 and LLR-638 no planned test drove, in an added commit.

**Review round 1** (range `ac1eed74a..bec903e77`; record, "Review round
1"). Reviewers: Sol (`gpt-6.1-sol`, reasoning effort low, via `codex exec`,
in two halves, code and docs) and Gemini Hydrogen (high effort, the prose).
Five findings, each fixed as the coordinator ruled, in `de825b8ef`:
- [Sol docs, Hydrogen] the RESYNC entry said "the brief still renders" on
  an unreadable input: it now names the worker and single-plan briefs, the
  dual-plan planner's round still refusing an unreadable requirement or
  interface registry (LLR-639 as ruled).
- [Sol docs] the RESYNC entry's and this Deliverable's adopter claim: now
  what a project with no component rows sees, checked against the code
  after the next fix (Done-when 6).
- [Sol code, Hydrogen] a requirement or design row reaching only an
  interface whose owner names no live component was not unplaced, against
  LLR-636: the code follows the row (the kernel's placement the base, its
  placements at an unknown owner dropped; the owner stays unknown), which
  amends D4's agreement with the strict check's count for that case. TC-756
  gains the case; `test_a_requirement_reaching_only_an_unknown_owner_is_unplaced`,
  red first (`assert [] == ['SR-7', 'SR-8', 'LLR-81']`); breakages: the
  requirement's live-owner test made `startswith("CMP-")` (`assert ['SR-8',
  'LLR-81'] == ['SR-7', 'SR-8', 'LLR-81']`), the placement's live filter
  dropped (`assert ['SR-7'] == [...]`).
- [Sol code] TC-759 drove only an unreadable interface registry: it gains a
  failing contract reader and a failing header census, each rendering both
  briefs with the one line naming what could not be read; breakages: each
  reader's `_step` wrapper removed, the worker render raising `OSError:
  scripts/a.py: the read failed`.
- [Hydrogen] this Deliverable's SR-254 paragraph and dry run read the plan's
  text: now the post-ruling text, both advisories gone, and the dry run
  repeated at `de825b8ef`.

**Review round 2**, narrow, over `bec903e77..3c4d0c1b5` (the round's
findings and the coordinator's rulings prepended): Sol APPROVE, Gemini
Hydrogen high APPROVE.

## Context

Variant F's ninth row (F-9), filed on trunk on 2026-11-21 (queue-drill
HANDOFF §3.3). Confirmed in the review-churn plan, revision 35: "the derived
component context in the build brief", built with item 11's phase-3 work,
with no `if_refs` cell on the work item (a third home once requirements name
their interfaces). The owner's question behind it (revision 20): is the
component a requirement ties into included in the work item, so the builder
can find the relevant component information?

Today no builder or planner prompt carries component or interface context
(`worker.template.md`, `plan-single.template.md`,
`dual-plan-planner.template.md`, and this repository's
`.claude/agents/kit-builder.md`; rendered by `prompts.py` and
`plan_briefs.py`).

**The derivation (pointer rules, "Derived, never authored").** A work item's
`sr_refs` lead down the requirement tree (WI-1027) to its LLRs; through the
placement relation (a `constrains` cell, or the interface a verifying TC
names; WI-1024) to interfaces and their forms (WI-1025's reader); to their
owner components and `part_of` ancestry; and to each component's files by
their `Component:` headers (WI-1021). A work item with no `sr_refs` gets the
block from the interfaces its spec names, or none, said plainly.

## Scope answers

- **S1.** One deliverable: the derivation and its rendering in the briefs
  that start a build or a plan.
- **S2.** No: a brief's rendered context informs a session; it holds,
  releases or authorizes nothing.
- **S3.** Closed in Done-when 1 to 3: the size bound, the citation grammar
  for a work item with no `sr_refs`, and the two rendered states for links
  that do not resolve. Bounded to supported workflows and kit routes
  (PROCESS.md §6).
- **S4.** `single`: a derivation and several prompt renderers.
- **S5.** The brief renderers (`prompts.py`, `plan_briefs.py`, CMP-008)
  gain an input: the derivation. It lives in `kitlib.spine`, on the
  shared-kernel surface, so that import is not a seam. Where reaching the
  effective-contract reader crosses from CMP-008 into a non-kernel CMP-006
  file, the lane declares the `call` row, `Drafted`. Re-cut LLRs (text
  only, drifting): LLR-162 (prompts catalogued), LLR-071 (the dual-plan
  briefs); the lane's plan completes the list.
- **S6.** `needs` WI-1024: placement through `constrains`; WI-1025: the
  effective-contract reader renders each interface's form; WI-1027: the
  tree walk. WI-1021's headers are an ancestor through WI-1024 and
  WI-1023. No new package, tool or service.

## Done-when

- [x] One derivation returns a work item's component context: each
      component with its `part_of` ancestry, its boundary interfaces with
      their forms (through the effective-contract reader), the LLRs and
      SRs constraining them, and its files by header. It renders two
      states for what does not resolve: "unplaced" for a requirement with
      no placement interface, and "unknown" for a cited id with no live row.
      It uses WI-1027's one tree walk.
- [x] **The size bound.** The block is at most 12,000 characters.
      Components are ordered by how many of the work item's requirements
      they hold, most first; once the bound would be passed, each
      remaining component renders one line (its id, title, and counts of
      interfaces and files). The spec's own text is never cut.
- [x] **A work item with no `sr_refs`.** The block is built from every
      `IF-NNN` token in the spec's `## Context` and `## Done-when` sections
      that names a live interface row; a token naming none renders as
      "unknown". With none, the block says the work item has no component
      context. When `sr_refs` is non-empty, spec tokens are not read.
- [x] `worker.template.md`, `plan-single.template.md`,
      `dual-plan-planner.template.md` and `.claude/agents/kit-builder.md`
      render the block; the prompt catalogue (`gen_prompt_catalog.py`,
      SR-146) regenerates.
- [x] Tests: a fixture work item renders its context; an unplaced LLR, an
      unknown id, the size bound's summary lines and a work item with no
      `sr_refs` each render as stated; every importer of a changed module
      runs green.
- [x] The shipped templates change with a RESYNC entry (variant F).
