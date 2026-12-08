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
