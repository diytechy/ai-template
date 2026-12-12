+++
id = "WI-1016"
title = "A repository can switch off the implementation layer: LLRs, components and the code-level interfaces"
workstream = "process"
sr_refs = ["SR-186", "SR-157", "SR-049", "SR-159"]
specref = "docs/plans/2026-11-11-test-tiers/HANDOFF.md#126-progress-log"
buildtier = "strong"
safety_class = "ordinary"
needs = ["WI-1021", "WI-1023"]
priority = 2
planmode = "single"
+++

## Context

Filed by hand on 2026-11-21 at the operator's direction. The operator wants
to evaluate projects with and without the LLR scope: the spine should still
break a problem down and structure the architecture without the design tier.
Interfaces other than the code-level ones stay.

Today there is no project-level switch. An SR skips LLRs only when its
verification method is Analysis, Inspection or Vouch (`llr_exempt`). SR-186,
accepted, says the process keeps "the required SN-to-SR-to-LLR-to-TC tiers"
and "never permits omitting a required SN→SR→LLR→TC tier", and the README
and `trace.py` call the four registries the required spine. So this row
reverses an accepted requirement. SR-186's amendment and the setting's own
requirement (under SN-012, heavy layers are opt-in) are the operator's to
accept.

**Variant F is built** (WI-1021 to WI-1029, all complete). The first draft
of this spec was written against F "ruled, not built"; the inventory below
is re-taken against the tree at `a8c6e378c`. LLRs no longer carry `module`,
`code_symbol` or a component cell (WI-1023); component membership is read
from `Component:` file headers (WI-1021); the code-level seams are the
component-owned `call`-channel interface rows (WI-1022). WI-1015 was
restructured into F and no longer orders this row.

**Components go with the tier (operator, 2026-11-21).** The component
registry, the DevStg-Arch rung, the cross-component rule and the component
views decompose the implementation, so they drop out with the LLRs. The
depth-0 frame (`external.toml`: outside parties, boundary crossings,
outside relationships) decomposes the system boundary, not the
implementation, and stays, with the assumption tier that lands on it.
**A surviving interface carries no owner (operator, 2026-11-21).** With the
layer off the interface is itself part of the problem's breakdown and is
owned there, so the owner is omitted rather than replaced, the way F
derives an LLR's placement instead of writing it down. Its anchor is the SR
that constrains it, or the boundary crossing it realizes; that check stays
on. Its contract stays on the row as the form in its `data` cell, with no
hand-over into code.

WI-1012 (the light spine: needs and open items, no work-item registry) is a
docs-workstream adoption profile that waits on HomeHub's adoption. It stays
its own row (scope critique, 2026-12-12); this row adds only the
"requirements without the implementation layer" value to a closed set that
leaves room for WI-1012's.

The scope critique of 2026-12-12 (Claude Opus only; a cross-family pass is
owed) is recorded in
`docs/reviews/2026-12-12-scope-critiques/WI-1016.md`. All twelve findings
are adopted below with the critic's recommended defaults.

## Pending operator rulings

Each line is a choice the operator normally makes. Each was **applied by the
cloud session, pending the operator's ruling** (2026-12-12): the build
follows it, and a ruling the other way is a change to this spec and to the
slices built on it. Rule them in one pass.

- **P1 (finding 8): the key.** `[spine] depth` in `docs/process.toml`, a
  closed set of strings: `"full"` (the default: every tier, as today) and
  `"requirements"` (the requirement tiers without the implementation layer).
  WI-1012 may later add a value; that is an addition, not a migration.
- **P2 (finding 6): the trust ruling** (the `## Trust` section below).
  Absent reads `"full"`; anything else outside the set reads `"full"` and is
  refused by name.
- **P3 (finding 3): rung names.** The ladder's order is unchanged. A rung the
  setting removes is never the stage, so a value naming it compares by its
  place in the order: `operator_accepts_through` naming it holds through the
  nearest present rung below it; a check's `from-stage` naming it starts at
  the next present rung above it. One rule, read through the existing
  ordinal comparison; no reader changes.
- **P4 (finding 2): far-side cells.** With components off, a surviving
  interface row omits its owner and every local `CMP-` entry in
  `consumers`/`requestors`; only `external:` entries stay. Role tags
  (`Consumes:`/`Requests:`) and the per-endpoint hand-over are off.
  `--strict` accepts a row with no owner and no local far side, and refuses
  a `CMP-` entry while components are off.
- **P5 (finding 9): the cut's bounds.** "Realizes a boundary crossing" means
  the row carries `interface_to_external` or `interface_from_external`. A
  `call` row that is a constituent of a bundle (`carried_by`) goes with the
  cut, and the bundle's composition is read without it. (No `call` row
  realizes a crossing on this tree, so the bound changes nothing here.)
- **P6 (finding 5): one row, four slices, in order** (a) to (d) below, on one
  branch. Not split into separate work items.
- **P7 (finding 7): the hold.** The lane stops at a green tip with the setting
  built and every new and amended row `Drafted` (an amended `Accepted` row
  changes its text only); the operator's acceptance is owed; the lane takes
  no act.
- **P8 (finding 4): the rows re-cut** (the `## Rows` section below), including
  SR-049's amendment: the stage is now derived from the artifact states and
  the declared depth.
- **P9: switching with rows present.** Under `"requirements"`, a design row
  in the LLR registry, other than a `-000` example, is a `--strict` finding
  naming the file and the row; nothing is deleted, moved or silently
  ignored. Switching back to `"full"` applies the ordinary rules at once (an
  SR with no design row and no exempt method is an orphan again); nothing is
  migrated. The rows' acceptances are untouched. `Implements:` tags naming
  an LLR id are left in the code and unread while the tier is off.
- **P10: back-links with the tier off.** The back-link coverage minimum
  measures the live, non-`Drafted` SRs whose verification method is not
  exempt (the rows that would have had a design row), read from the same
  `Implements:` tags.
- **P11: the stage fingerprint.** The derivation now reads one dial. The
  cached stage's fingerprint folds the resolved depth only when it is not
  `"full"`, rather than adding `docs/process.toml` whole to the declared
  inputs. That keeps the 2026-08-21 ruling's reason (a dial edit that does
  not reach the stage must not stale it) and makes a depth change move the
  fingerprint; `"full"` folds nothing, so this repository's fingerprint is
  unchanged. It departs from the letter of the `kitlib/stage.py` comment
  ("add its file here").
- **P12: one new interface row for the key** (IF-338, `[spine] depth: full ·
  requirements`, owned with `docs/process.toml`), the way IF-038 carries one
  key, rather than an amendment of IF-037.
- **P13 (finding 12): no `needs` on WI-1031.** The key registers in
  `agent_policy`'s existing typed and closed-vocabulary tables, which
  WI-1031's schema folds in when it lands.

## Trust

The setting decides whether gates run: the SR-without-design-row orphan rule,
the DevStg-LLReqs and DevStg-Arch rungs, the back-link coverage minimum, the
cross-component rule and the contract hand-over. PROCESS.md §3, "When a guard
is owed", governs.

- **Producer:** a person, by hand edit of `docs/process.toml` (the
  scaffolder writes the template's `"full"`). A failed write is a value
  outside the declared set.
- **Consumers, by path:** the one reader `kitlib/config.py` (`spine_depth`),
  and through it `spine_rules.llr_tier_in_force` (read by the stage
  derivation, `derive_stage.py`, beside the loader rather than in it, so
  `load_spine` still reads declared inputs only) and `kitlib/stage.py`'s
  fingerprint, `trace.py` with
  `coherence.py` (the orphan rules), `gen_arch_map.py` (back-link coverage),
  `agent_policy.py` (`config_conflicts`), and, from slice (b), the
  component and interface readers (`arch_*.py`, `contract_home.py`,
  `gen_components.py`, `component_context.py`, the dashboard renderers),
  `check_flows.py` and `bootstrap.py`. `review_set.py` reads no setting: it
  walks SR to design row to test case, and with no design rows it reaches
  the cases verifying the SR directly.
- **One ruling, through the one reader**, for each state:
  - file, `[spine]` table or `depth` key absent: `"full"`;
  - `depth = "full"`: every tier, as today;
  - `depth = "requirements"`: the implementation layer off;
  - any other value (an unknown word, a non-string, a `spine` that is not a
    table) or a file that does not parse: read as `"full"`, so no gate turns
    off, and refused by name (the file, its line where one names it, the
    key and the legal values) by `trace.py --strict` and by
    `agent_policy.config_conflicts`;
  - the LLR registry absent under `"full"`: as today (every SR without an
    exempt method is an orphan); present with rows under `"requirements"`:
    refused by name (P9); absent under `"requirements"`: nothing owed.

## Scope answers

- **S1 (finding 5).** Four deliverables, landing in this order on one
  branch:
  - **(a)** the setting and the LLR tier off: the key and its one reader, the
    stage without the DevStg-LLReqs rung, the orphan rules, back-link
    coverage over SR tags, the review set stated unchanged.
  - **(b)** components off under the same setting: the component registry
    not required, the DevStg-Arch rung skipped, the `Component:` header rule,
    the cross-component rule, derived placement and `components.derived.toml`,
    the briefs' component-context block and the component views off.
  - **(c)** the interface cut and the owner and far-side rule: the `call`
    rows not required, surviving rows with no owner and no local far side
    (P4, P5), role tags and contract hand-over off, `check_flows`' design-row
    citations.
  - **(d)** the both-ways scaffold (`bootstrap.py` writes the key; a scaffold
    at each value passes its own checks), the README and PROCESS.md stating
    the required tiers under each value, the spine-authoring questions, and
    the RESYNC entry.

  (a) does not depend on (b) since F ("F removes WI-1016's component
  dependency", test-tiers HANDOFF §12.6). Each slice leaves `"full"`
  unchanged, so each lands safely alone.
- **S2.** The `## Trust` section.
- **S3 (finding 9).** The input space is the setting's states (`## Trust`)
  crossed with the registries present or absent. The cut is the closed
  channel set `kitlib.spine.IF_CHANNELS`: at `a8c6e378c` the 110 `call` rows
  go and the 140 rows on the file, exit-code, cli, stdout, bytes, git and
  env channels stay, bounded by P5.
- **S4 (finding 11).** `planmode = "single"`: the row owes a Trust section,
  touches many script families and interface seams, and promises behaviour
  over a settings space.
- **S5 (findings 1, 2, 3, 10).** The readers, re-taken against the built F,
  each with its answer under `"requirements"`, and the slice that owns it:

  | Reader (path) | Answer with the layer off | Slice |
  |---|---|---|
  | `coherence.spine_orphan_findings` (via `trace.py`): an SR with no design row | not raised; a TC verifies its SR directly (already legal) | a |
  | the same: design rows present | refused by name (P9) | a |
  | `spine_rules.spine_stage` / `load_spine`, `derive_stage.py` | the DevStg-LLReqs arm skipped; the fingerprint folds the depth (P11) | a |
  | rung-name readers: `[authority] operator_accepts_through` (`kitlib/authority.py`), `from-stage` (`kitlib/config.step_threshold`, moving under WI-1032), the assumption gate's DevStg-Arch step (`check.py`), `agent_policy` | unchanged code; P3 | a (stated and pinned by a test) |
  | the phase rule's one permitted decrease, `derive_stage._EXEMPT_DECREASE` (DevStg-LLReqs -> DevStg-Arch) | unreachable once the DevStg-Arch rung is skipped too; stated and pinned with that rung | b (review round 1, finding 6) |
  | back-link coverage (`gen_arch_map.backlink_report`) | measures SR rows (P10) | a |
  | `review_set.py` / `kitlib.spine.review_scope` | unchanged: no design rows, the SR's own cases | a (pinned by a test) |
  | `kitlib.spine.llr_tree` (LLR-481), the parent-LLR walk (WI-1027, LLR-480) | unchanged: an empty tree | a |
  | `Component:` header rule (`gen_arch_map.py`, `arch_inputs.py`; LLR-396, LLR-397) | off | b |
  | cross-component rule (`arch_seams.py`, `arch_inputs.py`; LLR-067, LLR-374, LLR-373) | off | b |
  | derived design-row placement and `components.derived.toml` (`gen_components.py`, `kitlib.spine.llr_placement`; LLR-403, LLR-199, LLR-172) | off | b |
  | the DevStg-Arch rung (`spine_rules.arch_incomplete`) | skipped | b |
  | the briefs' component-context block (`component_context.py`, `agent_brief.py`, `review_brief.py`; WI-1029) | off | b |
  | the dashboard's component and architecture views (`gen_trajectory.py`, `rendering/traj_views.py`, `trajectory_arch.py`; LLR-394, LLR-482) | component views off; the ladder draws the removed rungs as not applicable | b |
  | `call`-channel rows and their contract hand-over (`arch_interfaces.py`, `contract_home.py`; LLR-398, LLR-408) | not required; P5 | c |
  | surviving rows' owner and far side; `Consumes:`/`Requests:` role tags and per-endpoint hand-over (`arch_seams.py`, `arch_checks.py`; WI-1026) | P4 | c |
  | `check_flows.py`'s design-row citations in `runtime-flows.md` (IF-029, LLR-013) | a flow cites its SR, not a design row | c |
  | the acceptance brief (`acceptance_record.py`, `adjudicate_brief.py`), the open-items page (`gen_open_items.py`), the planning briefs (`plan_briefs.py`) | unchanged: the acceptance brief shows no design rows when none exist; the open-items page and the planning briefs read no design registry; pinned by (d)'s scaffold run | d |
  | the spine-authoring questions (the `spine-authoring` skill) | state the questions under each value | d |
  | `bootstrap.py`, README, PROCESS.md, `RESYNC_PACK.md` | the key, the required tiers under each value, the entry | d |

  The architectural delta: one new key and one new interface row (P12); the
  `spine_stage` derivation gains one input (whether the design tier is in
  force), which travels with the design rows like the frame flags.
- **S6 (finding 12).** `needs`: WI-1021 (the `Component:` headers slice (b)
  turns off) and WI-1023 (the design rows without trace cells that slice
  (a)'s rules read); both complete. The other F rows the setting turns off
  (WI-1022, WI-1024 to WI-1027, WI-1029) are complete too. WI-1031 (the
  `process.toml` schema) is not a need: P13. WI-1032 (`from-stage` moving
  into `process.toml`) is unaffected: P3 reads the ladder order, wherever
  the value lives. No package, tool or service is added.
- **S7.** No other check, record or ledger is added; the setting's refusal
  is the reader's own.

## Rows

Per PROCESS.md §5's design replacement. New rows and amendments are
`Drafted` text owed to the operator's acceptance (P7, P8).

- **Amended:** SR-186 (the required tiers are those the declared depth
  keeps); SR-049 (the stage derives from the artifact states and the
  declared depth); LLR-001 (the join and orphan set under the depth);
  LLR-185 (the fingerprint folds a non-default depth); LLR-393 (the rung
  table's companions: five, adding whether the design tier is in force);
  the TCs of
  those LLRs whose method or expectation names the changed behaviour
  (TC-455 at least). From slice (b): LLR-067, LLR-374, LLR-373, LLR-396,
  LLR-397, LLR-403, LLR-199, LLR-172, LLR-394, LLR-482; from (c): LLR-398,
  LLR-408, LLR-013; each re-cut when its slice is planned, and LLR-005,
  LLR-367, LLR-147, LLR-246, LLR-291 confirmed unchanged or re-cut there.
- **New:** one SR for the setting (under SN-012), with its LLRs and TCs, and
  IF-338 (P12). Slice (a) minted SR-255, LLR-642 to LLR-645 (LLR-645 is
  back-link coverage over SR rows with the tier off, a new row in place of
  amending LLR-405, which stays as it reads) and TC-762 to TC-767
  (TC-767, the review set, split out of TC-766 at review round 1).
- **Standing, with the reason:** SR-157 (its acceptance already makes
  "declared opt-outs" vacuous; a depth-conditioned rule is a declared
  rule); SR-159 ("vacuous where the optional inventories are absent" covers
  components off).

## Done-when

- [ ] (a) `[spine] depth` is declared in the shipped `process.toml.template`
      and in this repository's `docs/process.toml`, both `"full"`, read
      through one reader with the `## Trust` ruling; `config_conflicts`
      refuses a value outside the set by name.
- [ ] (a) Under `"requirements"`: no LLR registry is required; a TC verifies
      its SR directly; the stage derives without the DevStg-LLReqs rung and
      a depth change moves the stage fingerprint (P11); back-link coverage
      measures SR rows (P10); design rows present are refused by name (P9);
      the review set is unchanged and a test pins it. Under `"full"` every
      output is byte-for-byte today's, and a test pins that.
- [ ] (a) P3's reading of a removed rung is stated beside the ladder and
      pinned by a test over the operator dial and a `from-stage`.
- [ ] (b) Under `"requirements"` the component registry, the DevStg-Arch rung,
      the `Component:` header rule, the cross-component rule, derived
      placement and the component views and briefs are off; the depth-0
      frame and the assumption tier are unchanged.
- [ ] (c) Under `"requirements"` the `call` rows are not required (P5); a
      surviving interface omits its owner and local far side (P4), is
      anchored by the SR that constrains it or the crossing it realizes, and
      keeps its contract on the row; `check_flows` reads SR citations.
- [ ] (d) A scaffold at each value passes its own checks (`trace.py
      --strict`, `derive_stage.py --check`, the scaffold's commit checks), so
      a downstream project can be run and compared both ways. README and
      PROCESS.md state the required tiers under each value; the
      spine-authoring questions are stated under each; the briefs and pages
      of S5 are stated unchanged or changed. A RESYNC entry tells adopters
      the setting exists and that its default changes nothing.
- [ ] Rows: SR-186's and SR-049's amendments, the new SR, its LLRs and TCs,
      IF-338 and each re-cut row of `## Rows` are drafted; none is flipped.
- [ ] **The hold (P7).** The lane stops at a green tip with the slices built
      and the rows above `Drafted` (amended `Accepted` rows changed in text
      only), asks the operator for the acceptance and the `## Pending
      operator rulings`, takes no act itself, and lists in the Deliverable
      the acts owed. A cross-family scope critique and review are owed
      before the close.

## Progress

Written by the cloud builder session on `maint/wi-1016` (side branch, cut
from `refactor_again` at `a8c6e378c` and since rebased onto `956e3f678`; not
merged, not closed: the item stays in `queued/`). As of the slice (a) commit
and its review round 1 fixes:

- **Built: slice (a)**, test-first (`tests/test_spine_depth.py`, red before
  the code): `[spine] depth` declared `"full"` in the template and this
  repository; its one reader `kitlib.config.spine_depth` with the Trust
  ruling; the key typed and closed in `agent_policy`; the stage without the
  DevStg-LLReqs rung under `"requirements"` (`spine_rules.spine_stage`'s
  `llr_tier`, supplied by the derivation through
  `spine_rules.llr_tier_in_force`, not by the loader, so the loader still
  reads declared inputs only); the fingerprint fold (P11); a historical
  reading at its own revision's depth; the orphan rule and the
  design-rows-present refusal (`coherence`, `trace.py`); back-link coverage
  over SR rows (P10); P3 stated beside the ladder; the review set pinned
  unchanged; IF-338; the RESYNC entry (written now, since `check_resync`
  owes one for every shipped change; (d) extends it).
- **Left: slices (b), (c) and (d)** as the plan states them
  (`docs/plans/WI-1016/plan.md`). Under `"requirements"` today the
  component registry, the DevStg-Arch rung, the `call` rows and their
  hand-over are still read as under `"full"`. One consequence is the phase
  rule's one permitted decrease (`derive_stage._EXEMPT_DECREASE`,
  DevStg-LLReqs -> DevStg-Arch): under `"requirements"` with components
  still on, architecture rework surfaced while breaking a requirement down
  reads DevStg-Tests -> DevStg-Arch, which is not the exempt pair, so the
  warn-first phase rule (`derive_stage.py --phase-rule`, opt-in, wired into
  no gate) reports it where under `"full"` it stays quiet. That claim moved
  to slice (b), which skips the DevStg-Arch rung and so makes the pair
  unreachable; widening the exemption by P3's reading was not taken, since
  the operator declined a wider Arch-tier exemption (operator answer §6.2,
  recorded beside `_EXEMPT_DECREASE`).
- **Rows left `Drafted`** (none flipped; `intake.py snapshot` not run):
  new SR-255, LLR-642 to LLR-645, TC-762 to TC-767, IF-338; text-only
  amendments of `Accepted` SR-186, SR-049, LLR-001, LLR-185, LLR-393 and
  TC-455, owed to the operator's acceptance (P7, P8). `## Rows` lists the
  re-cuts slices (b) and (c) owe.
- **Size baselines bumped, review owed:** `trace.py` +7 SLOC and
  `gen_arch_map.py` +7, composition only (the rules sit in `coherence.py`
  and `kitlib.spine.backlink_sr_ids`); each entry in
  `tests/test_module_size_ratchet.py` states its reason and that its review
  has not run.
- **Review, round 1** (2026-12-12; an independent Claude Opus 5.5 sub-agent
  reading the spec and the diff only, Opus only; verdict
  `docs/reviews/2026-12-12-wi-1016-review/001-REVIEW.md`, CHANGES-REQUESTED,
  11 findings, 6 MINOR and 5 NIT). All 11 adopted, each checked against the
  code first: (1) `spine_rules.py` and `tests/test_spine_depth.py` formatted
  (with the local ruff 0.16.9, the lock pinning 0.15.x); (2) a git-tree test
  that `derive_stage._spine_at` reads its revision's depth, each way round,
  named in TC-763; (3) the from-stage half of the removed-rung test drives
  `kitlib.config.step_threshold` and `check.at_or_above`; (4) the RESYNC
  entry re-anchored at `956e3f678` with a true parenthetical; (5)
  `agent_policy.config_conflicts` now refuses by name a guarded section
  declared as other than a table (`[spine]` and the other three), so the
  Trust line holds as written, and LLR-642 and TC-762 say so; (6) the
  `_EXEMPT_DECREASE` claim moved to slice (b), with the interim behaviour
  stated above; (7) the dial-word normalization has one home,
  `kitlib.config.mode_word`, and `agent_policy.mode_word` is that function;
  (8) `trace.load_registries` resolves the design registry's carrier and the
  design-rows-present finding names it (`.toml` or the legacy `.csv`),
  pinned in TC-764; (9) SR-255's acceptance criteria say "the line where
  one declares it"; (10) splitting was trivial, so TC-766 keeps the
  removed-rung comparison and the review set moved to a new TC-767 (the
  one id minted, from the brief's range); (11) the RESYNC entry's "What
  changed" names the two refusals a broken file now meets at the default.
  `trace.py` grew +1 SLOC more for (8) (the registries bag's carrier field;
  its size entry re-stamped 3921 -> 3922 with the reason).
- **Owed:** the operator's rulings P1 to P13; a cross-family scope critique
  (the 2026-12-12 critique ran on Claude Opus only) and a cross-family code
  review of the branch (review round 1 ran on Claude Opus only).
