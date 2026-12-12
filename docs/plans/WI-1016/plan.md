# WI-1016 plan: a repository can switch off the implementation layer

Planned on branch `maint/wi-1016`, cut from `refactor_again` at `a8c6e378c`,
after the spec rewrite (`261bb3ee1`). A maintenance-branch build
(`planmode = "single"`): no plan critique or pass record. Built in a cloud
session on a side branch, to push the item forward; nothing here is merged.
Every choice marked P1 to P13 is the spec's `## Pending operator rulings`:
applied by the cloud session, pending the operator's ruling.

Counts at `a8c6e378c`: 144 SRs, 409 LLRs, 489 TCs, 250 interface rows (110
`call`, 140 on the other channels; 19 `call` rows carried by a bundle; none
realizing a crossing), 123 `CMP-` entries among the 199 far-side entries of
the 140 surviving rows.

Ids: SR 255 to 257, LLR 641 to 670, TC 761 to 790, IF 338 to 349, WI 1159
to 1162 (the coordinator's ranges); `trace.py --bump-ids` after minting.

## The invariant every slice keeps

Under `"full"`, the default and this repository's value, every output is
byte-for-byte today's: the derived stage and its fingerprint, `trace.py`'s
findings and report, back-link coverage, the review set. Each slice carries
a test that pins it, and the repository's own `docs/stage`, `trace.py
--strict` and generated views do not move except where a row's text does.

## Slice (a): the setting and the LLR tier off

Test-first: `tests/test_spine_depth.py` is written first and fails, then the
code.

1. **The one reader** (P1, P2). `kitlib/config.py` gains the closed set
   `SPINE_DEPTHS = ("full", "requirements")`, its default `"full"`, and
   `spine_depth(root) -> (depth, refusal)` over `<root>/docs/process.toml`
   `[spine] depth`, after `commit_check_failure_cap`'s shape: an absent
   file, table or key reads `("full", None)`; `"full"` and
   `"requirements"` read themselves; anything else (an unparseable or
   unreadable file, a `spine` that is not a table, a non-string, an unknown
   word) reads `("full", refusal)`, the refusal naming
   `docs/process.toml:<line>` where a line names it, the key and the legal
   values. A malformed value can therefore never turn a gate off.
2. **The guarded entry points** (P13). `agent_policy.PROCESS_ONLY_KEYS`
   types `("spine", "depth")` as `str` and `PROCESS_KEY_VOCAB` closes it on
   `SPINE_DEPTHS`, so `config_conflicts` refuses a bad value by name, as it
   does every dial.
3. **The declared key** (P12). `[spine]` with `depth = "full"` and its
   comment joins `project-trajectory/process.toml.template` and this
   repository's `docs/process.toml` (the dogfood sync test holds the two
   key-for-key). IF-338 (`[spine] depth: full · requirements`, owner
   CMP-008, consumers CMP-006 and `external:downstream adopter`, channel
   `file`, crossing B-05, `Drafted`) is the key's interface row; its
   contract body is stated in `docs/process.toml`'s header beside IF-037
   and IF-038, and `kitlib/config.py` consumes it.
4. **The stage** (P3, P11). `spine_rules.spine_stage` takes one more input,
   `llr_tier` (default `True`), travelling with the design rows like the
   frame flags: `False` skips the DevStg-LLReqs arm. The derivation supplies
   it through `spine_rules.llr_tier_in_force` (`depth != "requirements"`),
   beside `load_spine` rather than in it, since the loader reads declared
   stage inputs only and `process.toml` is not one. `derive_stage._stage_map`
   passes it in the frame to the global and per-phase calls, and
   `derive_stage._spine_at` materializes `docs/process.toml` at the
   revision too, so a historical reading uses the depth of its own tree.
   `RUNG_TIERS`' companion list (LLR-393, TC-455) gains it. `kitlib.stage
   .fingerprint` folds `spine.depth=<value>` after the declared inputs only
   when the depth is not `"full"`, so the cached stage moves on a depth
   change and `"full"` folds nothing. A comment beside the ladder in
   `kitlib/ladder.py` states P3: the order is unchanged and a removed rung
   compares by its place, through the existing ordinal comparisons
   (`kitlib.authority.holds_under`, the step threshold).
5. **The orphan rules** (P9). `coherence.spine_orphan_findings` takes
   `llr_tier` (default `True`); `False` drops the "SR has no LLR" finding
   only. `trace.load_registries` records the depth and its refusal;
   `trace.analyze` passes the tier flag, and adds to the integrity class
   (always on, joins `--strict`) the depth refusal and, under
   `"requirements"`, one finding per live design row naming the file and
   the row.
6. **Back-link coverage** (P10). `gen_arch_map.backlink_report` measures,
   under `"requirements"`, the live SR rows that are neither `Drafted` nor
   exempt (Analysis, Inspection, Vouch), reading the same `Implements:`
   tags, and its report line names SR rows instead of LLR rows. Under
   `"full"` it is unchanged.
7. **The review set, stated unchanged.** A test pins that with no design
   registry `kitlib.spine.review_scope` reaches the test cases verifying the
   SR directly and reports no design-row gap.
8. **Rows** (P7, P8), from the ranges above, all `Drafted`:
   - SR-255 (under SN-012): a repository declares the spine's depth, the
     full spine by default, and with the implementation layer off the
     requirement tiers alone are traced, staged and gated.
   - LLR-642: the one reader and its Trust ruling (constrains IF-338).
   - LLR-643: the stage under the depth: the rung skipped, the fingerprint
     fold, P3.
   - LLR-644: the orphan rules under the depth, and design rows refused
     under `"requirements"`.
   - LLR-645: back-link coverage over SR rows under `"requirements"`.
   - TC-762 to TC-766, one per LLR above and one for P3 with the review set,
     each tagged from `tests/test_spine_depth.py` so the evidence column is
     generated.
   - Text amendments of `Accepted` rows: SR-186 (the required tiers are
     those the declared depth keeps), SR-049 (the stage derives from the
     artifact states and the declared depth), LLR-001 (the orphan set's
     design-row clause holds while the depth keeps the tier), LLR-185 (the
     fingerprint folds a non-default depth), LLR-393 and TC-455 (five
     companions). No status moves; `intake.py snapshot` is not run.
9. **Checks** before the commit: `run_menu.py iterate`, the test modules
   importing each changed module (`test_spine_rules`, `test_derive_stage`
   and the stage tests, `test_trace*` / `test_coherence*` as grep finds them,
   `test_gen_arch_map*`, `test_agent_policy*`, `test_process_config`,
   `test_kitlib_config*`), `test_import_layers`, `test_module_size_ratchet`
   and `test_dogfood_sync`; `trunk_step.py --root . --regen` first, since
   the rows change what the generated views read.

## Slice (b): components off (left for a later session unless budget allows)

Under `"requirements"`: `spine_rules.arch_incomplete` is skipped (as an
absent registry already is); the `Component:` header rule
(`gen_arch_map.py`, `arch_inputs.py`; LLR-396, LLR-397), the cross-component
rule (`arch_seams.py`; LLR-067, LLR-374, LLR-373), derived placement and
`components.derived.toml` (`gen_components.py`, `kitlib.spine
.llr_placement`; LLR-403, LLR-199, LLR-172), the component-context block
(`component_context.py`) and the dashboard's component views
(`rendering/traj_views.py`, `trajectory_arch.py`; LLR-394, LLR-482) read the
setting and stand down, each pinned by a test at both values. A component
registry present under `"requirements"` is refused by name, as design rows
are. The re-cut rows are planned with the slice.

## Slice (c): the interface cut, owner and far side

Under `"requirements"`: `call` rows are not required and, present, are
refused by name (P5; a bundle's composition read without its `call`
constituents); a surviving row omits `owner` and every `CMP-` far-side entry
(P4), refused by name if present; role tags and per-endpoint hand-over
(`arch_seams.py`, `arch_checks.py`) and the contract hand-over
(`arch_interfaces.py`, `contract_home.py`; LLR-398, LLR-408) stand down;
the anchor check (an SR constraining the row, or the crossing it realizes)
stays; `check_flows.py` reads a flow's SR citations (LLR-013).

## Slice (d): scaffold both ways, documents, RESYNC

`bootstrap.py` writes the key from the template; a test scaffolds at each
value and runs `trace.py --strict` and `derive_stage.py --check` on it. The
README and PROCESS.md state the required tiers under each value (within
PROCESS.md's byte budget, the detail in PROCESS_OPTIONS.md); the
`spine-authoring` skill states its questions under each value (three
byte-equal copies); the briefs and pages of the spec's S5 table are pinned
unchanged by the scaffold run. A RESYNC entry: the setting exists and its
default changes nothing.

## Stop

The lane stops at a green tip (P7). The item stays in `docs/work/queued/`;
the spec's `## Progress` lists the slices built and left, the rows left
`Drafted`, and the owed cross-family critique and review.
