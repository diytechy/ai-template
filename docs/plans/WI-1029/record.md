# WI-1029 build record (F-9): each build and plan brief carries its work item's component context

- **Branch:** `maint/wi-1029`, cut at `ac1eed74a`; plan `docs/plans/WI-1029/plan.md`
  with the coordinator's answers (D1 to D13), committed at `a75d14a73`.
- **Builder:** an Opus builder sub-agent, 2026-12-08.
- **Ids used:** SR-254; LLR-635 to LLR-640; TC-755 to TC-760; IF-337 (the
  ranges given: SR 254, LLR 635 to 644, TC 755 to 766, IF 337 to 340).
- **Where the code went (D2's answer):** the derivation, its gatherer and its
  renderers are one new script, `project-trajectory/scripts/component_context.py`
  (`Component: CMP-008`), not `kitlib/spine.py`. The token reader and the one
  `## Context` reader are in `kitlib/registry.py` (D10).

## Commit 1: the derivation

**Carries.** Rows SR-254, LLR-635, LLR-636, LLR-637, TC-755, TC-756, TC-757
(all `Drafted`, phase 6, the plan's text word for word); the spec's `sr_refs`
gains SR-254; the watermark raised (`trace.py --bump-ids`: SR 253 -> 254, LLR
634 -> 637, TC 754 -> 757); the three cases' `evidence` generated from the tags
(`trace.py --regen-evidence`). Code: `component_context.py` (new: `SpineRows`,
`ContextInterface`, `ContextComponent`, `ComponentContext`,
`component_ancestors`, `component_context`); `kitlib/registry.py` gains
`context_section` and `spec_interface_tokens` (with `CONTEXT_HEADING_RE` and
`INTERFACE_TOKEN_RE`); `adjudicate_brief._spec_context` reads the section through
`context_section`, its clip unchanged, and its private `_HEADING_RE` and
`_CONTEXT_RE` are gone (D10); the shipped-file inventory
(`kitlib/bootstrap_manifest.py` `MAPPING`) and the kit README's script table
take the new script; the RESYNC entry, anchored `[since ac1eed74a]`, starts
here (see "What the code showed" 1). Tests: `tests/test_component_context.py`
(new, `smoke`-marked), seven tests.

**Red first** (tests written before the code, run against the tree without it):

- The whole module, before `component_context.py` existed:
  `ERROR tests/test_component_context.py - FileNotFoundError: [Errno 2] No such file or directory: '...\project-trajectory\scripts\component_context.py'`
  (`1 error in 0.91s`).
- With the derivation written and the token reader not yet:
  `test_with_no_requirements_the_context_and_done_when_tokens_are_read` and
  `test_with_requirements_no_spec_token_is_read` failed
  `AttributeError: module 'kitlib.registry' has no attribute 'spec_interface_tokens'`
  (`2 failed, 5 passed in 0.32s`).
- The first full run of the token case then failed
  `AssertionError: assert ['IF-1', 'IF-2'] == []` on `ctx.unplaced`: token mode
  had passed the cited interfaces to the unplaced rule as if they were
  requirements. Fixed in the derivation (the unplaced rule reads the cited
  requirements alone); `7 passed`.

**Breakage** (byte-exact one-line replace, the one test run, the file restored,
`git status --porcelain` unchanged after each; driver
`D:/rt1029/scr/breakage.py`):

| Test (case) | One-line breakage | What failed |
|---|---|---|
| `test_the_requirements_reach_their_components_interfaces_rows_and_files` (TC-755) | `below = _kitspine.llrs_under(cited, rows.llrs)` -> `below = [r for r in rows.llrs if set(_refs(r.get("SR-Refs"))) & set(cited)]` | `AssertionError: assert ['CMP-1'] == ['CMP-1', 'CMP-2']` (the child's interface and the second component vanish) |
| same | `list(reach[iid][0]),` -> `[r for r in reach[iid][0] if r in mine],` | `At index 0 diff: ('IF-1', 'call', ['LLR-1']) != ('IF-1', 'call', ['LLR-1', 'LLR-4'])` (the other requirement's row vanishes) |
| `test_an_external_owner_reaches_no_component` (TC-755) | `if not owner.startswith("CMP-"):` -> `if not owner:` | `AssertionError: assert ['external:git'] == []` on the unknown list (see "What the code showed" 2) |
| `test_ancestors_run_nearest_first_each_once_through_a_cycle` (TC-755) | `frontier = step` -> `frontier = []` | `AssertionError: assert ['CMP-3'] == ['CMP-3', 'CMP-4']` (the fourth component is missing) |
| same | `if pid == cid or pid in out or pid in unknown:` -> `if pid == cid:` | `RuntimeError: the ancestor walk did not end` (the test's step guard; see 3) |
| `test_unreached_requirements_are_unplaced` (TC-756) | `if s not in placed and all(lid in loose for lid in tree.get(s, ()))` -> `if s not in placed and not tree.get(s)` | `assert ['SR-2', 'LLR-12', 'LLR-31'] == ['SR-2', 'SR-...12', 'LLR-31']`, `At index 1 diff: 'LLR-12' != 'SR-3'` (the third requirement is missing) |
| same | kernel `llr_placement`: `places = {c for c in places if c.startswith("CMP-")}` (the design-row arm) -> `places = {c for c in places if c}` | `assert ['SR-2', 'LLR-12'] == [...]`, `At index 1 diff: 'LLR-12' != 'SR-3'` (placing at an external owner: its design row, and so its requirement, are no longer unplaced) |
| `test_dangling_identifiers_are_unknown_and_followed_no_further` (TC-756) | `if owner not in cmps:` -> `if False:` | `AssertionError: assert ['CMP-1', 'CMP-4', 'CMP-55'] == ['CMP-1', 'CMP-4']` (a component entry named for the missing owner appears) |
| `test_with_no_requirements_the_context_and_done_when_tokens_are_read` (TC-757) | `lines = context_section(text) + done_when_section(text)` -> `lines = (text or "").splitlines()` | `At index 0 diff: 'IF-4' != 'IF-1'` (the title's and the scope answer's tokens are read) |
| same | `INTERFACE_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9_-])IF-\d+(?![A-Za-z0-9_])")` -> `re.compile(r"IF-\d+(?![A-Za-z0-9_])")` | `At index 1 diff: 'IF-5' != 'IF-2'` (the joined token is read) |
| `test_with_requirements_no_spec_token_is_read` (TC-757) | `wanted = [i for i in reach if mine & set(reach[i][0])]` -> `... + [t for t in tokens if t in ifs]` | `AssertionError: assert ['CMP-9', 'CMP-1', 'CMP-2'] == ['CMP-9']` (the context section's interface is reached) |

**Checks before the commit.** `run_menu.py iterate`: the first run refused at
`check_resync.py` (`no RESYNC_PACK.md entry added for this change`, four
shipped paths), so the RESYNC entry was added in this commit; then `iterate:
ok ... tests | 806 passed in 238.88s (0:03:58)`, `iterate: passed in 239.8s
wall`, with `check_resync: OK, 4 shipped path(s) changed; entry anchored at
ac1eed74ad73d10eba0dbcfaf03cffd6c7931f47`, `trace.py --strict` (`orphans=0
integrity=0 ... drafts=24`) and `check_trajectory: clean (1127 work item(s),
1006 done (89%), 37 cancelled, graph acyclic)`. The importers of the changed
modules (`kitlib.registry`: 10 modules; `adjudicate_brief`: 19) with the new
module and the whole-tree tests (`test_import_layers`,
`test_module_size_ratchet`, `test_complexity_ratchet`, `test_dogfood_sync`,
`test_frame_context`, `test_brief_egress_conventions`, `test_prompts`,
`test_generated_freshness_wiring`, `test_resync_pack`, `test_mapping_purpose`,
`test_kit_path_invariant`, `test_bootstrap`), 35 modules, `-n 6`: `1690
passed, 1 skipped in 1642.59s (0:27:22)`.

**SLOC** (`check_complexity.module_sloc`): `component_context.py` 125 (new);
`kitlib/registry.py` 313 -> 330; `adjudicate_brief.py` 893 -> 884;
`kitlib/bootstrap_manifest.py` 456.

## Commit 2: the block

**Carries.** `component_context.py` gains the gatherer and the renderers:
`component_context_block(root, wi, srs, spec_text)` reads the working tree's
five registries through the carrier, each interface's form and home through the
effective-contract reader and each file's component declaration through the
header census, derives, and renders through `render_block` within
`COMPONENT_CONTEXT_BOUND = 12000`; an input it cannot read (the carrier exits
on an unparseable registry, so an exit is caught beside an exception) makes the
block the one line "The component context of WI-NNNN could not be derived:
<what> could not be read (<cause>)." (D9). Its role line is `Requests: IF-110,
IF-316, IF-337` (D2's answer: the edges into `spine_carrier.py`,
`arch_inputs.py` and `contract_home.py` are the new script's, so `agent_brief.py`
keeps `Requests: IF-109`). Rows: LLR-638 and TC-758 (`Drafted`); IF-337 new
(`Drafted`, `call`, CMP-006 owns, CMP-008 requests) with its `Contract IF-337:`
body in `contract_home.py`'s docstring, row and body in this one commit (the
hand-over took it; `trace.py --regen-forms` rewrapped the cell to the body's
line breaks, `forms regenerated for IF-337`, the same form under the one
normalization); IF-316's requestors gain CMP-008; LLR-581 (`Accepted`) gains
`constrains = ["IF-337"]`, its text unchanged (D5). Watermark: IF 336 -> 337,
LLR 637 -> 638, TC 757 -> 758; evidence regenerated for TC-755 and TC-758.
`tests/test_brief_egress_conventions.py` sweeps the new script as a composer
(D2 moved the composer out of `agent_brief.py`, which LLR-176's sweep read).
The RESYNC entry and the README row say what the block is.

**Red first.** The eight new tests, before the block's code:
`7 x AttributeError: module 'component_context' has no attribute 'render_block'`
and `1 x AttributeError: module 'component_context' has no attribute
'component_context_block'` (`8 failed, 7 passed in 0.60s`). After the code, the
reader test failed once on its own fixture: the stale cell was the word "old",
which "holds" contains; the fixture's stale cell became "the stale cell form".
Then `15 passed`.

**Breakage:**

| Test (case) | One-line breakage | What failed |
|---|---|---|
| `test_each_form_is_read_through_the_effective_contract_reader` (TC-755) | `forms = _step(root, "the contract bodies", contract_home.effective_contracts, root)` -> `forms = {r["IF-ID"]: _kitspine.Contract(r.get("Data"), None) for r in rows.ifs}` | `AssertionError: assert 'the stale cell form' not in 'Component c...scripts/b.py'` (the stale cell stands where the body's form belongs) |
| `test_components_order_by_held_then_interfaces_then_number` (TC-758) | `entries.sort(key=lambda c: (-c.held, -len(c.interfaces), _order_key(c.id)))` -> `... c.id))` | `At index 2 diff: ('CMP-10', 1, 1) != ('CMP-9', 1, 1)` (CMP-10 precedes CMP-9) |
| same | -> `entries.sort(key=lambda c: (-c.held, _order_key(c.id)))` | `At index 1 diff: ('CMP-9', 1, 1) != ('CMP-30', 1, 2)` (the two-interface component is not second) |
| `test_the_bound_keeps_the_block_whole_at_and_under_12000_and_summarizes_over[12000]` (TC-758) | `if used + _span(whole) + later - 1 <= bound:` -> `... < bound:` | `AssertionError: assert 'Component co...rface): LLR-9' == 'Component co...rface): LLR-9'` (the 12,000 case summarizes) |
| `...[12001]` | `COMPONENT_CONTEXT_BOUND = 12000` -> `= 12001` | `assert 12001 <= 12000` (the 12,001 case stays whole) |
| `test_past_the_bound_every_later_component_is_one_line` (TC-758) | `lines += summaries[n:]` / `break` -> `continue` | `Left contains 4 more items, first extra item: "CMP-2 small: holds 1 of the work item's requirements; ancestors: none"` (the small later component renders whole) |
| `test_a_block_whose_lists_pass_the_bound_ends_with_a_left_out_line` (TC-758) | `if used + len(line) + 1 + _CLOSING_ROOM > bound:` -> `if False:` | `assert 33696 <= 12000` (the block passes 12,000) |
| same | `_IDS_A_LINE = 10` -> `_IDS_A_LINE = 10000` | `assert ([])`: no list line kept (one line holding every id is left out whole) |
| `test_no_component_reached_says_so_in_one_line` (TC-758) | `return "{} has no component context.".format(wi)` -> `return ""` | `AssertionError: assert '' == 'WI-1 has no ...nent context.'` |

**On this repository** the block for WI-1029's three requirements (SR-146,
SR-159, SR-254) measured 6,966 characters in 3.08 s (the gather dominates):
CMP-006 whole (holding 7 of the requirements, five reached interfaces), CMP-008
summarized past the bound (7 reached interfaces, 63 files), 18 unplaced ids.

**Checks before the commit.** `trace.py --root . --strict`: `orphans=0
integrity=0 ... interfaces=250 interface-findings=0`, `interface coverage: 250
interface(s): 250 through a constraining design row ... 0 unreached` (IF-337
reached through LLR-581). `run_menu.py iterate`: `check_resync: OK, 5 shipped
path(s) changed`, `check_trajectory: clean (1127 work item(s), 1006 done (89%),
37 cancelled, graph acyclic)`, `tests | 437 passed in 117.36s (0:01:57)`,
`iterate: passed in 118.4s wall`. The importers of `contract_home` (3 modules)
and the new module, with the whole-tree tests and the inventory pins
(`test_bootstrap`, `test_mapping_purpose`), 15 modules, `-n 6`: `352 passed, 1
skipped in 177.69s (0:02:57)`.

**SLOC:** `component_context.py` 125 -> 253; `contract_home.py` 390 (its
change is docstring only).

## Commit 3: the briefs

**Carries.** The three templates and their notes: `worker.template.md`
(`{component_context}` between `{context_block}` and `{diff_block}`; twelve
values, five computed blocks), `plan-single.template.md` (a paragraph "THE WORK
ITEM'S COMPONENT CONTEXT, derived from its requirements and the architecture
rows:" after `{inputs}`, before THE PLAN CONTRACT; eight slots) and
`dual-plan-planner.template.md` (`### The work item's component context` and
`{{COMPONENT_CONTEXT}}` under `## Inputs`, after the interface seams). Code:
`agent_brief.work_item_context(root, wi, row)` (the row's `SR-Refs`, or the
lane's spec text when it cites none) and `worker_prompt` passing it with its
newline; `review_brief.render_plan` filling `component_context` from the spec's
`sr_refs` and text; `plan_runner.COMPONENT_CONTEXT_SLOT` and
`_context_slots(root, wi, row, planner_tmpl)` (the `_hat_slots` guard, through
`plan_briefs.declares_slot`), merged into the planner's slot set for every
planner step; `plan_runner.py` imports `agent_brief` and `plan_briefs` at module
level (D11), and its two deferred `import plan_briefs` statements went with
them (see 6). Rows: LLR-639 and TC-759 (`Drafted`); LLR-071's and LLR-313's one
phrase each, word for word as the plan's 4.3, their `test_refs` gaining TC-759
(LLR-071's `"(see TC-071)"` -> `"(see TC-071); TC-759"`, the shape LLR-364's
`test_refs` already uses). The worker golden (`tests/golden/worker-prompt-one-row.txt`)
gains the two block lines between the Assignment and the Rules: "WI-005 has no
component context." and "Unknown (no live row): SR-001" (its fixture has no
registries); `tests/test_plan_briefs.py` (`_slots_for`),
`tests/test_dual_plan_routing.py` (the repair-prompt test) and
`tests/test_hats.py` (`_compose`) each fill `COMPONENT_CONTEXT=""` with a
one-line comment. The prompt catalogue regenerated (`gen_prompt_catalog:
fresh (14 prompts)`; `PLAN-SINGLE` `sha256:9e9630661ec5` -> `sha256:701d80573441`,
`WORKER` `sha256:0be337f43d49` -> `sha256:bc9328e9b7f2`, each gaining
`{component_context}`). The RESYNC entry's "What to do" says to overwrite the
templates with the scripts.

**Red first.** The six new tests, with the block's code in place and the
briefs' not: the worker, single-plan and planner tests `ValueError: substring
not found` (no brief carried the block); `test_no_judge_brief_declares_the_slot`
`AttributeError: module 'plan_runner' has no attribute 'COMPONENT_CONTEXT_SLOT'`;
`test_the_rest_of_the_brief_is_never_cut` `AttributeError: module 'plan_runner'
has no attribute 'agent_brief'`; and `test_an_unreadable_registry_renders_one_line_and_the_brief`
`SystemExit: spine_carrier: ...\docs\requirements\interfaces.toml does not parse
as TOML ...` raised out of the worker brief by its existing advisory registry
joins (see 5) (`6 failed, 15 passed in 1.26s`). The planner test first failed on
its own fixture (`ValueError: docs/id-watermark is missing`: a dual-plan round
allocates its round directory against the watermark); the fixture writes one
(`conftest.reserved_watermark({})`). After the code, `21 passed in 0.90s`. The
golden test failed before its re-stamp with exactly the two added lines
(`+ WI-005 has no component context.`, `+ Unknown (no live row): SR-001`).

**Breakage:**

| Test (case) | One-line breakage | What failed |
|---|---|---|
| `test_the_worker_brief_carries_the_block_between_the_joins_and_the_diff` (TC-759) | `worker.template.md`: `{pred_block}{context_block}{component_context}{diff_block}{rework_block}` -> `{pred_block}{context_block}{diff_block}{rework_block}` | `ValueError: substring not found` (the block is absent; `str.format` ignores the unused value, so the test, not a refusal, catches it) |
| `test_the_single_plan_brief_carries_the_block_after_its_inputs` (TC-759) | `"component_context": component_context.component_context_block(` -> `"unpassed": ...` | `prompts.PromptError: PLAN-SINGLE: unknown slot(s) unpassed — the template declares clauses, component_context, ...` (the strict fill refuses the render) |
| `test_the_planner_brief_carries_the_block_and_an_older_override_composes` (TC-759) | `if not plan_briefs.declares_slot(planner_tmpl, COMPONENT_CONTEXT_SLOT):` -> `if False:` | `ValueError: DUALPLAN-PLANNER: unknown slot(s) COMPONENT_CONTEXT — the template declares CRITIQUE, GOAL_BRIEF, HAT_QUESTIONS, IF_REGISTRY, OWN_PLAN, SR_SURFACE` (the older override refuses) |
| `test_no_judge_brief_declares_the_slot` (TC-759) | `dual-plan-critic.template.md`: `### Requirement surface` -> `{{COMPONENT_CONTEXT}}` above it | `AssertionError: assert not True` (`declares_slot` finds the slot in the critic's template) |
| `test_an_unreadable_registry_renders_one_line_and_the_brief` (TC-759) | `_step`: `except (Exception, SystemExit) as exc:` -> `except ImportError as exc:` | `SystemExit: spine_carrier: ...interfaces.toml does not parse as TOML ...` (the worker render raises) |
| same (an added proof, see 5) | `agent_brief.worker_prompt`: `except (Exception, SystemExit):` -> `except Exception:` | the same `SystemExit`, raised from the advisory registry joins |
| `test_the_rest_of_the_brief_is_never_cut` (TC-758) | the planner's `plan_briefs.assemble(...)` closing `)` -> `)[:12000]` | `AssertionError: assert 'C1: the goal.\nggg...' in 'You are an independent p...` (the 13,000-character goal is cut) |

**What the code showed the plan wrong about, here.** (a) TC-759's `verifies`,
the plan's `["SR-254", "LLR-639", "LLR-313", "LLR-071"]`, broke the
traceability check's triangle rule (`integrity=2`: "TC TC-759 cites LLR-313
alongside SR SR-254 but LLR-313 decomposes SR-146, SR-154, SR-235 (its SR-Refs)
— an SR/LLR pair in one TC must share the parent link recorded on the LLR", the
same for LLR-071 and SR-155), which the first iterate run caught (`iterate:
FAIL ... trace.py --strict ... integrity=2`). Changed to `["LLR-639",
"LLR-313", "LLR-071"]`, the form eight live cases already take; SR-254 stays
verified directly by TC-755 to TC-758 and TC-760, and by TC-759 through
LLR-639. No other cell of TC-759 changed. (b) The worker brief's existing
advisory registry joins (`intake.context_block`, called from `worker_prompt`
inside `except Exception`) let a carrier refusal (`SystemExit`) out of the
worker brief, so with an unparseable registry the worker brief did not render
at all, before the block was reached; LLR-639's "the brief still renders"
needs that catch to take `SystemExit` too (one clause, `agent_brief.py`). (c)
`plan_runner.py`'s module-level `import plan_briefs` (needed by the slot guard
without a new deferred import) makes its two deferred `import plan_briefs`
statements redundant; they went, and the import-layer test's deferred-edge
count falls from 48 to 47 (the edge `plan_runner -> plan_briefs` is now
module-level), inside its window `14..48`, which is not re-stamped (D11).

**Checks before the commit.** `run_menu.py iterate` (24 changed paths against
`d19e658590`): the first run `iterate: FAIL ... trace.py --strict ...
integrity=2` (above), the rest `ok` (`tests | 1014 passed in 210.36s`); after
TC-759's fix, `check_resync: OK, 11 shipped path(s) changed`, `trace.py
--strict ... orphans=0 integrity=0 ... drafts=28`, `check_trajectory: clean
(1127 work item(s), 1006 done (89%), 37 cancelled, graph acyclic).`, `tests |
1014 passed in 257.40s (0:04:17)`, `iterate: passed in 258.7s wall`. The
importers of `agent_brief` (9 modules), `agent_loop` (25, which re-exports
`worker_prompt`), `review_brief` (8) and `plan_runner` (4), with
`test_plan_briefs`, `test_prompts_driven`, the new module and the whole-tree
tests and inventory pins, 51 modules, `-n 6`: `2351 passed, 2 skipped in
2135.34s (0:35:35)`.

**SLOC:** `agent_brief.py` 588 -> 595; `review_brief.py` 799 -> 803;
`plan_runner.py` 434 -> 444.

## Commit 4: the attended command

**Carries.** `review_brief.py` gains `context_block(root, wi)` (the spec found
by `spec_path`, its `sr_refs` and text by `_spec_text`, the block by
`component_context.component_context_block`, the single-plan brief's own
inputs) and the `context --wi <work item> --out <file> [--root <lane
worktree>]` command (`_cmd_context`): it writes the block with its newline,
prints one line naming the file and exits 0; with no spec, `BriefError` and
exit 2 through `main`, nothing written (IF-289's codes, unchanged). IF-288's
body in the module docstring opens "six commands" and ends "...; context --wi
<work item> --out <file>"; its cell regenerated in the same commit (`trace.py
--regen-forms`: `forms regenerated for IF-288`), the hand-over passing it
because the body exists on both sides. Rows: LLR-640 (`constrains =
["IF-288"]`) and TC-760, `Drafted`; watermark LLR 639 -> 640, TC 759 -> 760;
evidence regenerated for TC-760. `.claude/agents/kit-builder.md`: "Read first"
tells the builder to write its work item's component context in its lane with
`python project-trajectory/scripts/review_brief.py context --wi <its work
item> --out <your scratch>/component-context.md` and read it before the code;
the "Rows" bullet's stale clause ("(that LLR's `module` names the file), and
list the function in its `code_symbol`") became "; a design row names no file
or symbol" (D6). This file is this repository's own and does not ship, so the
RESYNC entry is silent on it. The RESYNC entry and the README row name the
command.

**Red first.** The three new tests before the command: both command tests
`argparse.ArgumentError: argument cmd: invalid choice: 'context' (choose from
'review', 'critique', 'plan', 'plan-file', 'file')` then `SystemExit: 2`; the
agent-definition test `assert 'review_brief.py context --wi <its work item>
--out <your scratch>/component-context.md' in "--- name: kit-builder ..."`
(`3 failed, 21 passed in 2.79s`). After the code, `24 passed in 1.47s`.

**Breakage:**

| Test (case) | One-line breakage | What failed |
|---|---|---|
| `test_the_context_command_writes_the_block_and_exits_0` (TC-760) | `block = context_block(args.root, args.wi)` -> `block = render_plan(args.root, args.wi, "p.md")` | `AssertionError: assert 'You are the ... refused.\n\n' == 'Component co...cripts/a.py\n'` (the file differs) |
| `test_the_context_command_refuses_a_work_item_with_no_spec` (TC-760) | the same line -> `_write(args.out, ""); block = context_block(args.root, args.wi)` | `AssertionError: assert not True` on `WindowsPath('.../scratch/none.md').exists` (a file exists) |
| `test_the_builder_agent_reads_its_component_context_first` (no case: this repository's agent definition) | the line `` `python project-trajectory/scripts/review_brief.py context --wi <its work item> `` deleted from `.claude/agents/kit-builder.md` | `assert 'review_brief.py context --wi <its work item> --out <your scratch>/component-context.md' in "--- name: kit-builder ..."` (the command string is absent) |

**Checks before the commit.** `run_menu.py iterate` (17 changed paths against
`75bc2114f3`): `check_resync: OK, 11 shipped path(s) changed`, `trace.py
--strict ... orphans=0 integrity=0 ... drafts=30`, `check_trajectory: clean
(1127 work item(s), 1006 done (89%), 37 cancelled, graph acyclic).`, `tests |
460 passed in 147.50s (0:02:27)`, `iterate: passed in 148.7s wall`. The
importers of `review_brief` (8 modules) with the new module, `test_prompts`
(it reads the agent definition) and the whole-tree tests, 17 modules, `-n 6`:
`564 passed, 1 skipped in 312.96s (0:05:12)`.

**SLOC:** `review_brief.py` 803 -> 818.

## Commit 5: two stated clauses no test drove (an added commit)

A check of every new row's clauses against the tests its case names (row rule
2), before the close-out, found two the plan's 5.1 table left undriven:
LLR-635's "each reached interface it owns, in id order" (every TC-755 fixture
gave each component one reached interface) and LLR-638's opening line "or the
cited interfaces" (no TC-758 fixture rendered a token-mode context that
reaches a component). Both rows keep their text; the cases and tests take the
clauses. TC-755's method's last sentence now renders "a repository where one
component owns two reached interfaces numbered 999 and 1000" (the plan's: "a
repository whose first interface's body is stated in a file of its owner ...,
and whose second interface's form is its data cell") and its expected adds
"999 is listed before 1000" (the numbers differ in string order, so a lexical
sort would fail it). TC-758's method opens with "a work item citing no
requirement whose specification cites two interfaces components own" and its
expected with "A block reaching a component opens with one line naming the
work item and the requirements, or the cited interfaces, it was derived
from." The reader test's fixture became IF-999 and IF-1000 under one
component; `test_the_opening_line_names_what_the_context_was_derived_from`
(TC-758) is new. Evidence regenerated for TC-758.

**Red first** does not apply (the code already did both); each test is proved
by its breakage instead:

| Test (case) | One-line breakage | What failed |
|---|---|---|
| `test_each_form_is_read_through_the_effective_contract_reader` (TC-755) | `_owned`: `for iid in sorted(wanted, key=_kitspine.id_number):` -> `for iid in sorted(wanted):` | `assert 4 < 2` (IF-1000 listed before IF-999) |
| `test_the_opening_line_names_what_the_context_was_derived_from` (TC-758) | `_opening`: `else "the interfaces its specification cites"` -> `else "its requirements"` | `AssertionError: assert 'Component co...s IF-1, IF-2:' == 'Component co...s IF-1, IF-2:'` (`- Component context of WI-9, derived from the interfaces its specification cites IF-1, IF-2:`) |

**Checks before the commit.** `run_menu.py iterate` (6 changed paths against
`13cf005289`): the four lints `ok` (`trace.py --strict ... orphans=0
integrity=0 ... drafts=30`; `check_trajectory: clean (1127 work item(s), 1006
done (89%), 37 cancelled, graph acyclic).`), `tests | 41 passed in 36.74s`,
`iterate: passed in 37.5s wall`. The new module with the whole-tree tests, 10
modules, `-n 6`: `218 passed, 1 skipped in 12.27s`.

## The clause-to-test tables

Each new case's expected clauses, and the test (all in
`tests/test_component_context.py`) that drives each.

**TC-755** (SR-254, LLR-635):

| Clause | Test |
|---|---|
| The first and second components are reached and no other | `test_the_requirements_reach_their_components_interfaces_rows_and_files` |
| the first interface lists the work item's design row and the other requirement's design row, the second lists the child design row | same |
| the external party's interface reaches nothing | `test_an_external_owner_reaches_no_component` |
| the second component's ancestors are the third, then the fourth, each once; the first component's only ancestor is the fifth, never itself | `test_ancestors_run_nearest_first_each_once_through_a_cycle` |
| each component lists the files whose headers name it and holds one of the work item's requirements | `test_the_requirements_reach_their_components_interfaces_rows_and_files` |
| no example row appears | same |
| The first interface's form is its body's text, read from the stating file's path, and the second's is its data cell, read from its row; 999 is listed before 1000 | `test_each_form_is_read_through_the_effective_contract_reader` |

**TC-756** (SR-254, LLR-636):

| Clause | Test |
|---|---|
| Unplaced: the design row that constrains nothing, the second requirement, the third requirement and its design row; the first and fourth requirements are not unplaced | `test_unreached_requirements_are_unplaced` |
| Unknown, each once in the order met: the cited identifier, the interface with no row (named twice, listed once), the owner with no row and the parent with no row | `test_dangling_identifiers_are_unknown_and_followed_no_further` |
| the interface whose owner is unknown reaches no component, and nothing is followed past an unknown identifier | same |

**TC-757** (SR-254, LLR-637):

| Clause | Test |
|---|---|
| With no requirement cited, the first and second interfaces are reached, in that order and once each, with their owners, forms and constraining rows | `test_with_no_requirements_the_context_and_done_when_tokens_are_read` |
| the identifier naming no row is unknown; the third, fourth and fifth are not read | same |
| With the requirement cited, no identifier of the specification is read and none of them is unknown | `test_with_requirements_no_spec_token_is_read` |

**TC-758** (SR-254, LLR-638):

| Clause | Test |
|---|---|
| A block reaching a component opens with one line naming the work item and the requirements, or the cited interfaces, it was derived from | `test_the_opening_line_names_what_the_context_was_derived_from` |
| The components come in the order three held, then the one owning two interfaces, then number nine before number ten | `test_components_order_by_held_then_interfaces_then_number` |
| At 12,000 and at 11,999 characters every component renders whole; at 12,001 the last renders one line giving its id, its name and its interface and file counts, and the block is at most 12,000 characters | `test_the_bound_keeps_the_block_whole_at_and_under_12000_and_summarizes_over[11999]`, `[12000]`, `[12001]` |
| Past the bound the first and the small second both render one line | `test_past_the_bound_every_later_component_is_one_line` |
| The 3,000 unknown identifiers fill lines of ten and the block ends, at most 12,000 characters long, with one line counting the lines left out | `test_a_block_whose_lists_pass_the_bound_ends_with_a_left_out_line` |
| Each work item reaching no component opens with the one line saying it has no component context, the second followed by its unplaced list | `test_no_component_reached_says_so_in_one_line` |
| The planner's brief carries the goal whole | `test_the_rest_of_the_brief_is_never_cut` |

**TC-759** (LLR-639, LLR-313, LLR-071):

| Clause | Test |
|---|---|
| The worker brief carries the block after its registry joins and before its branch diff | `test_the_worker_brief_carries_the_block_between_the_joins_and_the_diff` |
| the single-plan brief carries it after its inputs | `test_the_single_plan_brief_carries_the_block_after_its_inputs` |
| the planner's brief carries it among its inputs | `test_the_planner_brief_carries_the_block_and_an_older_override_composes` |
| each block is byte for byte the rendered block | the three above (each finds `component_context_block`'s text whole, between line feeds) |
| The operator template composes with no block and no refusal | `test_the_planner_brief_carries_the_block_and_an_older_override_composes` |
| no judge's template declares the slot | `test_no_judge_brief_declares_the_slot` |
| With the registry unparseable each brief renders, its block one line naming the interface registry | `test_an_unreadable_registry_renders_one_line_and_the_brief` |

**TC-760** (SR-254, LLR-640):

| Clause | Test |
|---|---|
| The first exits 0 and writes to the named file the block the single-plan brief carries for that work item | `test_the_context_command_writes_the_block_and_exits_0` |
| the second exits 2, names the work item, and writes no file | `test_the_context_command_refuses_a_work_item_with_no_spec` |

`test_the_builder_agent_reads_its_component_context_first` is no case's: it pins
this repository's own agent definition, which does not ship.

## The dry run (HANDOFF §9)

At `394ee4ce1`, in a throwaway clone (`git clone --no-hardlinks` of the
worktree into `D:/rt1029/dryrun`, hooks off there), a scratch script
(`D:/rt1029/scr/dryrun.py`) set `status = "Accepted"` on SR-254, LLR-635 to
LLR-640 and TC-755 to TC-760, each read `Drafted` first, the three registries
re-parsed with `tomllib`.

- Flips alone, `trace.py --root . --strict`: exit 1, thirteen `FINDING
  (acceptance record): <id> reads Status=Accepted but is ABSENT from the
  docs/archive/last_accepted snapshot ...` lines, one per flipped row, and no
  other finding: `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0
  integrity=13 ... acceptance-record=13`.
- With the act's record copy written by the kit's own copy step
  (`baseline_snapshot.copy_live(root)`, the step `intake.py snapshot` calls,
  run in the clone by the script; its act ledger lists the thirteen as
  accepted and keeps LLR-071, LLR-313 and LLR-581 owed, their amendments),
  `trace.py --root . --strict`: exit 0, no FINDING line, `Traceability: SN=31
  SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=136
  verified-demonstrated=7 verified-vouched=0 drafts=17 budgets=4
  budget-findings=0 components=4 component-findings=0 interfaces=250
  interface-findings=0 ac-advisories=1 paraphrase-advisories=2
  domain-advisories=5`; `check_trajectory.py --root . --strict`: `clean (1127
  work item(s), 1006 done (89%), 37 cancelled, graph acyclic).`
- No form finding (a vague word, "such as", a passive or second `shall`), no
  orphan and no contract-home finding was armed: IF-337, the one interface an
  accepted row (LLR-581) constrains, states its body in `contract_home.py`.
- Two advisories name SR-254 (warn-only, the same at `Drafted`, so not this
  dry run's to fix): "SR SR-254 names crossings of both systems of interest:
  B-10 (operation) and B-05 (delivery) — a requirement belongs to one system"
  (five live requirements draw it), and "SR SR-254 declares no Form (interface
  | assumption | cross-cutting)" (132 draw it). Both come from the plan's text
  (`boundary_refs = ["B-10", "B-05"]`, no `form` cell); left for the
  coordinator (see "Left open").
- A first dry run at `13cf00528`, before the added commit, gave the same two
  results (exit 1 with the thirteen acceptance-record lines; exit 0 with the
  record copy).

## What the code showed the plan wrong about, and what was done

1. **The RESYNC entry cannot wait for commit 4.** The commit checks' RESYNC
   step (`scripts/check_resync.py`) refuses a shipped change with no entry
   added since the branch's base, so the first iterate run refused commit 1.
   The entry, anchored `[since ac1eed74a]`, started in commit 1 and grew with
   each commit to the plan's section 6 text (with D2's change: it names
   `scripts/component_context.py` and not `kitlib/spine.py`, and lists
   `scripts/contract_home.py`, whose docstring now states IF-337).
2. **TC-759 cannot verify SR-254 beside LLR-313 and LLR-071.** The triangle
   rule (LLR-002) refuses an SR/LLR pair in one case that do not share the
   parent link; TC-759's `verifies` became `["LLR-639", "LLR-313",
   "LLR-071"]` (commit 3, above).
3. **The worker brief did not survive an unreadable registry.** Its advisory
   registry joins let a carrier refusal out (`except Exception` misses the
   carrier's `SystemExit`), so LLR-639's "the brief still renders" needed that
   catch widened in `agent_brief.worker_prompt` (commit 3).
4. **A dual-plan round needs the id watermark** (its round directory is
   allocated against it); the planner tests' fixture writes one.
5. **`plan_runner.py`'s deferred `import plan_briefs` statements** became
   redundant beside the module-level import D11 asked for, and went; the
   deferred-edge count fell 48 -> 47, inside the window, not re-stamped.
6. **Two stated clauses had no test** in the plan's 5.1 table (LLR-635's "in
   id order", LLR-638's token-mode opening line); TC-755's and TC-758's
   texts and two tests took them (commit 5, added).
7. **Smaller readings, each stated where it is built:** a requirement is
   "placed" when it reaches an interface whose owner cell names a component
   id, the rule `llr_placement` applies to design rows, so a requirement whose
   only reached interface's owner has no component row is not unplaced (that
   owner is listed unknown), and the brief's unplaced list and the strict
   check's count agree; the unplaced list runs the cited requirements in cited
   order, then the design rows in registry order; an external party's
   interface goes nowhere (the breakage that drops the `CMP-` test sends the
   party's id to the unknown list rather than to an entry, and the test fails
   there); the ancestor-cycle test's guard is a lookup budget on the component
   mapping (`RuntimeError: the ancestor walk did not end`) instead of a
   timeout, which would need a plugin the venv lacks and lets a runaway list
   grow; the block's summary line reads "<id> <name>: summarized past the
   bound; reached interfaces: <n>; files: <m>" and a whole entry's ancestry
   "ancestors, nearest first: ..." or "ancestors: none" (the plan let the
   builder word the shape); the planner's block sits after the interface seams
   and before the perspectives.
8. **No decisions record.** Every call above is either a row's own statement
   or a coordinator answer (D1 to D13); none is a design call no row states.

## Found, not this row's

- The plan's section 8 items stand as it wrote them (the hat templates outside
  the catalogue and the digest telemetry; `amendment_brief.py`'s untagged use
  of the effective-contract reader, which could now take `Requests: IF-337`,
  and `intake.py`'s untagged use of IF-316; intake's seams section beside the
  block; LLR-061's non-exclusive list).
- **The dual-plan round pages on an unreadable requirement or interface
  registry before its planner brief composes** (`plan_briefs.build_surface`,
  LLR-071's surface reader, raises the carrier's exit and the round pages).
  LLR-639's last sentence ("the block is one line naming what could not be
  read, and the brief still renders") therefore holds for the planner's brief
  only when the unreadable input is another one (the design or case
  registries, the component headers, the contract bodies); TC-759 drives it
  for the worker and single-plan briefs, as its text says. A coordinator's
  reading: the sentence may want "the worker and single-plan briefs still
  render" or the planner's surface reader the same tolerance.
- **`intake.context_block`'s own `except Exception` misses the carrier's
  `SystemExit`** while its docstring says "any failure answers ''"; the worker
  brief now catches it at its call, but the mint and the pack-citation check
  call the same block.
- **SR-254's two advisories** (both systems of interest; no Form cell), above.

## Commit 6: the close-out

The spec's `## Deliverable` (before `## Context`), every Done-when box ticked;
the move with `spec_move.py --root . docs/work/queued/WI-1029-brief-component-context.md
docs/archive/work/complete/WI-1029-brief-component-context.md`, its `specref`
cleared to `""`; `check_docs.py --root .`: `OK - 3945 doc(s), 3946 intra-repo
link(s), 0 broken.`; the log fragment `docs/log.d/WI-1029-brief-component-context.md`;
this record's last sections; the views regenerated.

## Left open, for the coordinator

- SR-254's two advisories (both systems of interest, B-10 and B-05; no `form`
  cell): the plan's text, warn-only; a `form` cell or one boundary fewer is a
  text change to make before the sitting if wanted.
- LLR-639's last sentence and the dual-plan round's page on an unreadable
  requirement or interface registry ("Found, not this row's").
- The review (HANDOFF §4.4, routes as D13's answer says) and the landing after
  WI-1130's; then the one combined sitting.

**Checks before the close-out commit.** `trunk_step.py --root . --regen`;
`run_menu.py iterate` (7 changed paths against `394ee4ce16`): `iterate: no test
- the change is records or lint-held state`, the four lints `ok`
(`check_docs: OK - 3946 doc(s), 3946 intra-repo link(s), 0 broken.`;
`trace.py --strict ... orphans=0 integrity=0 ... drafts=30`;
`check_trajectory: clean (1127 work item(s), 1007 done (89%), 37 cancelled,
graph acyclic).`), `iterate: passed in 22.2s wall`.

## The coordinator's rulings on the open items (2026-12-08, before the review)

- **SR-254's crossings and form.** The block goes out to a model runner with
  the rest of the brief, which is B-10 (operation: the loop invoking a model
  runner, the prompt and brief out); B-05 (delivery, the packaged template) is
  not a crossing this obligation is observed at, so `boundary_refs` is
  `["B-10"]`, and `form = "interface"` (met at that crossing, as SR-253's
  is). Both advisories are gone.
- **LLR-639's last sentence.** It claimed every brief still renders when the
  rows, headers or bodies cannot be read; the dual-plan planner's round
  refuses an unreadable requirement or interface registry before its brief is
  composed (LLR-071's code), and TC-759 drives only the worker and
  single-plan briefs. The sentence now says the worker assignment brief and
  the single-plan brief still render, and that the dual-plan planner's round
  is not changed. SR-254's criteria follow: "a context that cannot be derived
  is one line naming why, and that alone stops no brief from rendering".
  `trace.py --strict` exit 0 after both.

## Review round 1

**Reviewers.** Sol (`gpt-6.1-sol`, reasoning effort low, via `codex exec`,
in two halves, code and docs) and Gemini Hydrogen (high effort, the prose
part), over `ac1eed74a..bec903e77`, the range including the coordinator's
rulings commit `bec903e77` (SR-254 crosses B-10 alone with `form =
"interface"`; LLR-639's render-on-failure clause names the worker and
single-plan briefs, the dual-plan planner's round unchanged; SR-254's criteria
end "that alone stops no brief from rendering"). Five findings, each fixed as
the coordinator ruled, in `de825b8ef` (code, tests, rows, RESYNC entry) and the
commit after it (this record, the Deliverable, the log fragment).

1. **[Sol docs, Hydrogen] The RESYNC entry's "the brief still renders".** It
   said an unreadable registry, the contract bodies or the headers leave "the
   brief" rendering. Fix: it now says the worker assignment and single-plan
   briefs still render, and the dual-plan planner's round still refuses an
   unreadable requirement or interface registry before composing its brief,
   as it did (LLR-639 as the ruling reads). `component_context_block`'s
   docstring says the same.
2. **[Sol docs] The RESYNC entry's and the Deliverable's adopter claim.** They
   said a project with no component rows sees its requirements unplaced, while
   placement read an owner's component id without checking the component row.
   Fix, after 3, checked against the code (a scratch derivation over rows with
   no component row: `'WI-001 has no component context.\nUnplaced (no
   placement interface): SR-001, SR-002, LLR-001, LLR-002\nUnknown (no live
   row): CMP-001'`; with no interface rows either, the constrained interface
   itself is unknown): such a project sees "WI-NNNN has no component
   context.", every cited requirement and every design row below it unplaced,
   and each component id an interface those rows reach names as its owner
   unknown; an external party's interface reaches nothing and is not listed.
3. **[Sol code, Hydrogen] `_unplaced` kept requirements placed at an unknown
   owner.** A cited requirement, or a design row, whose reached interfaces were
   all owned by a component id with no live row was not listed unplaced,
   against LLR-636 ("reaches no interface a component owns"; "an interface
   whose owner is unknown reaches no component"). The coordinator's ruling: the
   code follows LLR-636 as written. Fix: the kernel's placement stays the base
   and its placements at a component with no live row are dropped (`live =
   {lid: [c for c in found if c in cmps] ...}`), and a requirement is placed
   only through an interface whose owner is a live component (`seam_owner(...)
   in cmps`, for `.startswith("CMP-")`); the unknown owner stays in the unknown
   list. **This amends the plan's D4 and this record's "What the code showed"
   7:** the brief's unplaced count and the strict check's (`llr_placement`,
   `unplaced_llrs`) now differ, but only where an interface's owner names no
   live component row, which the strict check reports on its own. TC-756's
   method gains "a second work item citing two requirements, the first itself
   and the second through its one design row constraining only an interface
   whose owner names a component with no row", and its expected "In the second
   work item both requirements and the second's design row are unplaced, and
   the owner is unknown." New test
   `test_a_requirement_reaching_only_an_unknown_owner_is_unplaced` (TC-756).
   Red first, before the code: `AssertionError: assert [] == ['SR-7', 'SR-8',
   'LLR-81']` (`1 failed, 25 deselected in 0.56s`).
4. **[Sol code] TC-759 drove only an unreadable interface registry.** Fix: two
   new tests (TC-759), `test_a_failing_contract_reader_renders_one_line_and_the_briefs`
   and `test_a_failing_header_census_renders_one_line_and_the_briefs`: the
   effective-contract reader, then the header census, raise (`OSError:
   scripts/a.py: the read failed`, put in place on the module the block reads
   them through), and each asserts the worker and single-plan briefs render
   with the block the one line naming "the contract bodies could not be read"
   or "the component headers could not be read"; the unreadable-registry test
   shares their assertion helper. TC-759's method now ends "then make the
   interface registry unparseable, then, the registries readable, the contract
   reader fail, then the header census fail, rendering the worker and
   single-plan briefs again each time", and its expected "With the interface
   registry unparseable, the contract reader failing or the header census
   failing, the worker and single-plan briefs each render, their block one line
   naming what could not be read: the interface registry, the contract bodies
   or the component headers." The two tests passed on first run (the gatherer
   already wrapped both readers); each is proved by removing its wrapper.
5. **[Hydrogen] The Deliverable's SR-254 paragraph and dry run** still read the
   plan's text (B-10 and B-05, the two advisories left open). Fix: the
   Deliverable states the post-ruling text (B-10 alone, `form =
   "interface"`, the amended criteria, both advisories gone), the adopter
   claim (2), the unplaced rule (3), the round, and the dry run repeated; the
   log fragment likewise.

**Breakage** (one-line replace, the one test, restored, `git status
--porcelain` unchanged):

| Test (case) | One-line breakage | What failed |
|---|---|---|
| `test_a_requirement_reaching_only_an_unknown_owner_is_unplaced` (TC-756) | `if _kitspine.seam_owner(ifs.get(iid) or {}) in cmps` -> `... .startswith("CMP-")` | `AssertionError: assert ['SR-8', 'LLR-81'] == ['SR-7', 'SR-8', 'LLR-81']` (the requirement reaching only the unknown owner is placed) |
| same | `live = {lid: [c for c in found if c in cmps] for lid, found in placement.items()}` -> `live = placement` | `AssertionError: assert ['SR-7'] == ['SR-7', 'SR-8', 'LLR-81']` (the design row, and so its requirement, are placed at the unknown owner) |
| `test_a_failing_contract_reader_renders_one_line_and_the_briefs` (TC-759) | `forms = _step(root, "the contract bodies", contract_home.effective_contracts, root)` -> `forms = contract_home.effective_contracts(root)` | `OSError: scripts/a.py: the read failed` (the worker render raises) |
| `test_a_failing_header_census_renders_one_line_and_the_briefs` (TC-759) | `headers = _step(root, "the component headers", arch_inputs.component_headers, root)` -> `headers = arch_inputs.component_headers(root)` | `OSError: scripts/a.py: the read failed` (the worker render raises) |

**Checks before `de825b8ef`.** Evidence regenerated (`trace: evidence
regenerated for TC-756, TC-759`); `trunk_step.py --root . --regen`;
`run_menu.py iterate` (8 changed paths against `bec903e775`):
`check_resync: OK, 11 shipped path(s) changed`, `check_docs: OK - 3946
doc(s), 3946 intra-repo link(s), 0 broken.`, `trace.py --strict ...
orphans=0 integrity=0 ... drafts=30`, `check_trajectory: clean (1127 work
item(s), 1007 done (89%), 37 cancelled, graph acyclic).`, `tests | 201 passed
in 39.89s`, `iterate: passed in 40.6s wall`. `tests/test_component_context.py`
whole, `28 passed in 0.91s`; then it with the importers of `agent_brief`,
`review_brief` and `plan_runner` (the modules that import the changed script),
`test_agent_loop_worker`, `test_plan_briefs` and the whole-tree tests, 29
modules, `-n 6`: `1029 passed, 1 skipped in 621.14s (0:10:21)`.
`component_context.py` SLOC 253 -> 254.

**The dry run again** (the rows changed), at `de825b8ef` in a fresh
throwaway clone under `D:/rt1029/` (deleted after), the same script: flips
alone, `trace.py --root . --strict` exit 1, thirteen `FINDING (acceptance
record)` lines, one per flipped row, and no other finding (`orphans=0
integrity=13 ... acceptance-record=13`); with the act's record copy
(`baseline_snapshot.copy_live`; its ledger accepts the thirteen and keeps
LLR-071, LLR-313 and LLR-581 owed), exit 0, no FINDING line, `Traceability:
SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=136
verified-demonstrated=7 verified-vouched=0 drafts=17 budgets=4
budget-findings=0 components=4 component-findings=0 interfaces=250
interface-findings=0 ac-advisories=1 paraphrase-advisories=2
domain-advisories=5`; `check_trajectory.py --strict` `clean (1127 work
item(s), 1007 done (89%), 37 cancelled, graph acyclic).` No warning line names
SR-254 or any new row: both advisories the first dry runs met are gone.
