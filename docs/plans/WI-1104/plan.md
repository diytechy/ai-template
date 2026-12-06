# WI-1104: the plan

Re-cut the three design rows F-8's no-code rewrite could not keep in place — `LLR-050` (with `TC-050`), `LLR-157` (with `TC-151`), and `LLR-159` (with `TC-154`) — under `PROCESS.md` §5 (retire and mint, `retire.py`). Branch `maint/wi-1104`, cut from trunk `refactor_again` at `21be081b9`.

- **Spec:** `docs/work/queued/WI-1104-recut-stale-design-rows.md` (S1–S6 settled)
- **Scope critique:** `docs/reviews/2026-12-02-scope-critiques/WI-1104.md` (round 1; all findings adopted)
- **Specref:** `docs/plans/WI-1028/plan.md` §5; close `docs/archive/work/complete/WI-1028-no-code-in-row-text.md` (Done-when 4); `docs/plans/WI-1028/slice-5.md` §§8, 11, 13 (ruling 9)
- **Allotted build id ranges (used only where a split needs them):** `LLR 603–607`, `TC 719–723` (no SR, IF or WI ids; recommended plan uses `LLR-603` and `TC-719` only)

Nothing below is built until the coordinator confirms the plan and answers Decisions D1–D5 (section 7).

---

## 0. Base measurements (at `21be081b9`)

All measurements ran read-only on `D:/ai-template-wt-wi1104` using `.venv/Scripts/python.exe` (Python 3.11) and scratch drivers under `D:/rt1104/` (no repository files or git state modified).

- **Standing no-code advisories (`row_text_gate.standing_findings`):** **15 tokens over 4 LLRs** — `LLR-050` (3: `spine_rules.py`, `kitlib/stage.py`, `derive_stage.py`), `LLR-157` (3: `derive_stage.py`, `` `spine_stage` ``, `check.py`), `LLR-159` (6: `` `_judgement_first` ``, `` `_admission` ``, `` `evidence_gap_census` ``, `` `_evidence_gap_line` ``, `` `parse_evidence_gap` ``, `` `_KIND_RANK` ``), and `LLR-187` (3, WI-1105's). SN, SR, IF, CMP hold 0. After WI-1104 lands, only `LLR-187` (3 tokens) remains.
- **Drifting / `Drafted` spine rows (`docs/ratify/CURRENT.md`):** **0** (`dad58cb8a`, twenty-seventh sitting WI-1110 accepted all 92 rows of WI-1028 slice 5, including `LLR-188` and `TC-183`).
- **Acceptance authority (`docs/process.toml`):** `operator_accepts_through = "DevStg-Boundary"`. Every row touched or minted by WI-1104 sits at `DevStg-LLReqs` (LLR) or `DevStg-Tests` (TC) — both **released rungs**, eligible for automated adjudication in one sitting.
- **Id watermark (`docs/id-watermark`):** `LLR = 602`, `TC = 718`.
- **Reverse `Implements:` index (`arch_inputs.implements_index`):**
  - `LLR-050`: none.
  - `LLR-157`: none.
  - `LLR-159`: `project-trajectory/scripts/census.py` (lines 43, 177) and `project-trajectory/scripts/dispatch.py` (line 451). Zero retired ids currently appear in any `Implements:` tag across `project-trajectory/scripts/`.
- **Smoke-tier budget (`docs/stack.ini` `[smoke-budget]`):** `max-tests = 4405` (membership 4,401 at WI-1028 close, **4 tests of headroom**; `test_acceptance_level`, `test_loop_order`, `test_kitlib_ladder`, `test_kitlib_stage`, `test_dispatch_admission`, `test_rule_sync`, `test_stage_ladder` are `Smoke`; `test_spine_rules`, `test_derive_stage`, `test_dispatch`, `test_intake`, `test_retire` are `SLOW_MODULES`). This plan adds **0 new smoke tests** (4,401/4,405 preserved).
- **Baseline pytest over the six directly relevant test modules** (`tests/test_spine_rules.py`, `tests/test_acceptance_level.py`, `tests/test_loop_order.py`, `tests/test_kitlib_ladder.py`, `tests/test_kitlib_stage.py`, `tests/test_derive_stage.py`): **`221 passed in 53.12s`** (`-n 6`).
- **Existing `retire.py` contract (`project-trajectory/scripts/retire.py`):**
  - `retire.py <ID> --reason "<why>" [--successor <ID>] [--date YYYY-MM-DD]` deletes the row from its TOML registry and writes `docs/log.d/retired/<ID>.md` (`+++` TOML frontmatter with exactly `id`, `date`, `successor`, `reason` and no body).
  - `--successor` accepts **at most one** spine row id (`\A(SN|SR|LLR|TC)-(\d+)\Z`), which MUST already be a live row in its registry when `retire.py` runs (otherwise `retire.py` refuses and writes nothing). Therefore, any new successor row (`LLR-603`, `TC-719`) must be added to its registry *before* running `retire.py` on the row it replaces.
  - A retired row deleted from live while still present in `docs/archive/last_accepted/` is briefed as a **removal** in the amendment sitting (`amendment_brief._removed_amended_rows`).

---

## 1. `LLR-050` and `TC-050` (Done-when 1; under `SR-049`)

### 1.1 Code check and retirement of `LLR-050`

- **Live vs dead in code:** `LLR-050` itself states *"Retired content, recorded rather than deleted... it asserts nothing live."* Everything it originally named — `compute`, `_raw_level`, `sr_bar`/`maturity_bar`/`sn_bar`, `docs/gate`, `derive_gate.py` — was deleted in the ruled stage unification (`project-trajectory/scripts/spine_rules.py:842-855`). It carries 0 `Implements:` tags and 3 standing no-code advisories (`spine_rules.py`, `kitlib/stage.py`, `derive_stage.py`).
- **Verification of the rows carrying its principle:**
  - **`LLR-185`** (`sr_refs = ["SR-139"]`, rewritten & re-accepted in F-8 slice 3): states the declared derivation input set (`kitlib/stage.py`), SHA-256 LF-normalized fingerprint, `docs/stage` `key=value` format, rung guard refusing non-rungs rather than truncating, selection floor, per-phase fold, and the read-only common reader that trusts the recorded file only on fingerprint match and derives fresh in memory otherwise (never writing, refusing hand-edited records).
  - **`LLR-186`** (`sr_refs = ["SR-139", "SR-049"]`, rewritten & re-accepted in F-8 slice 3): states the stage producer (`derive_stage.py`) deriving per-phase live and settled stages from the registries, writing `docs/stage`, and checking freshness by recomputing and comparing the whole field block (exiting 1 on absent/stale, 0 on current/placeholder).
  - Together `LLR-185` and `LLR-186` discharge `LLR-050`'s SSOT principle (derive readiness from artifact states alone, never hand-set, cached for readability, freshness-checked against rot). Sibling children under `SR-049` (`LLR-118`, `LLR-147`, `LLR-148`, `LLR-197`, `LLR-481`) remain intact, so retiring `LLR-050` leaves `SR-049` with 6 live LLRs and 0 orphans.
- **Retirement command:**
  - `retire.py LLR-050 --successor LLR-186 --reason "..."` (single live successor `LLR-186`, which sits under `SR-049`; `--reason` explicitly names both `LLR-185` and `LLR-186`, plus `LLR-118`/`LLR-147`/`LLR-148`).

### 1.2 Fate of `TC-050` (Decision D1)

- **What `tests/test_spine_rules.py` (`TC-050`'s evidence) actually tests today:**
  - Module line 30 currently tags `Implements: TC-050, TC-141` whole, while the file contains **15 tests** belonging to three different cases:
    - 4 tests for `TC-141` (`LLR-147` SN-coverage rung: lines 409–493);
    - 4 tests for `TC-455` (`LLR-393` `RUNG_TIERS` table & loader: lines 748–886, already per-function tagged `Implements: TC-455`);
    - 1 helper test (`test_phase_num_digit_parses`, already pinned by `TC-193` in `test_rule_sync.py`);
    - **6 tests driving live `LLR-186` / `SR-049` clauses that `TC-181` (`tests/test_derive_stage.py`) does NOT cover:**
      1. `test_meta_repo_phases_match_an_independent_derivation` — independent raw-TOML re-derivation of `per-phase-live`, derived `phase == 6`, and `"modified" not in record`;
      2. `test_per_phase_resolves_tc_citing_only_its_llr` — directly drives `LLR-186`'s clause *"a test case citing only its design row resolves back through it"* (no test in `test_derive_stage.py` drives this);
      3. `test_a_needs_file_that_does_not_parse_refuses_rather_than_derives` — malformed TOML needs file refuses stage loading rather than deriving;
      4. `test_derived_current_phase` — highest phase over non-Drafted rows, ignoring higher-phase Drafted row;
      5. `test_derived_phase_none_when_unphased` — `phase is None` on an unphased spine;
      6. `test_requirement_first_lifecycle_end_to_end` — end-to-end climb `DevStg-Reqs -> DevStg-LLReqs -> DevStg-Tests -> DevStg-Impl` (never `DevStg-Release`).
- **Recommended (`D1`):** **Re-point and amend `TC-050`** to `verifies = ["SR-049", "LLR-186"]` (triangle valid: `LLR-186` decomposes `SR-049`; `parent-first` valid: both `SR-049` and `LLR-186` are `Accepted`).
  - Remove `TC-050` from module docstring line 30 of `tests/test_spine_rules.py` (leaving `Implements: TC-141` untouched so `TC-141` does not churn) and place per-function `Implements: TC-050` on the exact **6 tests** above, then run `trace.py --regen-evidence`. This eliminates the slice-5 lesson-(e) leak where `TC-455` and `TC-141` tests sat under `TC-050`.
  - Rewrite `TC-050.method` and `TC-050.expected` in contract voice (scrubbing `--print`, `spine_stage`, `modified=`, the stale cache-guard claim that moved to `TC-181`, and the stale *"has no producer"* claim on `DevStg-Release`, which now has the passing harness test-evidence producer from WI-500).
- **Alternative (for D1):** Retire `TC-050` (`--successor TC-181`), re-tag those 6 tests `TC-181`, add `SR-049` to `TC-181.verifies`, and amend `TC-181.method`/`expected`. Rejected as default because it creates two acts instead of one, re-opens `TC-181`, and breaks the clean `SR-049` (`TC-050`) vs `SR-139` (`TC-181`) split.

---

## 2. `LLR-157` and `TC-151` (Done-when 2; under `SR-139`)

### 2.1 Clause-by-clause audit of `LLR-157` against live code

Code read: `project-trajectory/scripts/spine_rules.py:505-805` (`boundary_incomplete`, `arch_incomplete`, `spine_stage`), `derive_stage.py`, `kitlib/ladder.py`, `kitlib/stage.py`, `tests/test_acceptance_level.py:584-1190`.

| # | Accepted `LLR-157` clause | Code status | Evidence in live code | Disposition |
|---|---|---|---|---|
| 1 | `` `spine_stage` returns the LOWEST unfinished tier `` | **LIVE** (rungs, not numeric tiers) | `spine_rules.py:748-804` fall-through over the eight-rung ladder (`DevStg-Needs` -> `DevStg-Boundary` -> `DevStg-Reqs` -> uncovered `DevStg-Needs` -> `DevStg-Arch` -> `DevStg-LLReqs` -> `DevStg-Tests` -> `DevStg-Impl` -> `DevStg-Release` iff `evidence_passed`). | **Fold into `LLR-186`** (`detail`). |
| 2 | `` where a MISSING artifact belongs to its own tier rather than to its parent (an SR with no LLR yet is stage 2, because what is being written is an LLR) `` | **LIVE mechanism; numeric "stage 2" DEAD** | `spine_rules.py:768-776`: non-LLR-exempt SR without LLR or Drafted LLR -> `DevStg-LLReqs`; SR without TC or Drafted TC -> `DevStg-Tests`. Optional frame registries (`external`, `components`) apply only when adopted (`_frame_rows`, `boundary_incomplete`, `arch_incomplete`, `_standing_holds_rung`, `_maturity` fail-closed to `DRAFTED`). | **Fold into `LLR-186`** (`detail`), in rung vocabulary (no numeric stages). |
| 3 | `` `Modified` is the SR's own tier and is checked FIRST `` | **DEAD** | `spine_rules.py:763-765`: `Modified` retired 2026-08-20 (D-9 step 7). Out-of-vocabulary non-drafted SR status falls through to `DevStg-Impl` (`test_the_MODIFIED_rung_RETIRED_and_took_no_successor`). | **Retire with `LLR-157`**; note in `LLR-186` that any non-drafted requirement status falls through to `DevStg-Impl`. |
| 4 | `` and any other not-yet-Accepted SR is checked LAST because a child in flight is the honest answer while it is in flight `` | **DEAD as a distinct arm** | `spine_rules.py:785-804`: the old `not all(is_accepted or is_founded)` arm was deleted at WI-498 slice 3. Every decomposed spine with authored non-Drafted TCs now lands on `DevStg-Impl` (whether `Accepted`, `Founded`, or out-of-vocabulary), and reaches `DevStg-Release` **only** via `evidence_passed=True`. | **Retire old arm**; fold the live fall-through (`DevStg-Impl`, with `DevStg-Release` solely via passing harness test-evidence verdict, never from status cells alone) into **`LLR-186`**. |
| 5 | `` The stage-to-bar crossing (`stage_to_gate`) was deleted... rides `docs/stage` via `derive_stage.py` (LLR-186) `` | **Historical receipt** | `docs/gate` and `stage_to_gate` are deleted; `LLR-185`/`LLR-186` already own `docs/stage`. | **Retire with `LLR-157`** (`--successor LLR-186`). |
| 6 | Rationale: `` Reading a missing child as the parent's tier made stages 2 and 3 unreachable... `` | **LIVE reason (in rung terms)** | Explains why missing LLRs hold `DevStg-LLReqs` and missing TCs hold `DevStg-Tests` so the acceptance dial can separate them. | **Fold into `LLR-186`** (`rationale`) using rung names (`DevStg-LLReqs`, `DevStg-Tests`). |
| 7 | Rationale: `` Appending rather than inserting the basis field is required: `check.py`'s basis regex depends on the existing field order. `` | **DEAD** | `# basis:` line and regex deleted with `docs/gate`; `docs/stage` uses named `key = value` lines (`kitlib/stage.py:444-462`, `LLR-185`). | **Retire with `LLR-157`**. |

### 2.2 Why `LLR-186` (not `LLR-184`) is the home (Decision D2)

- **`LLR-184`** (`sr_refs = ["SR-139"]`, `kitlib/ladder.py`, verified by `TC-179`) is pure eight-rung vocabulary data importing nothing at all (not even stdlib): rung labels, ruled order, set, derived size, descriptions, and `stage_ord` raising on unknown labels. It already states rung ordering completely and has zero knowledge of spine rows or missing children. Adding registry fall-through rules to `LLR-184` would violate Row Rule 2 (one obligation per row).
- **`LLR-186`** (`sr_refs = ["SR-139", "SR-049"]`, `derive_stage.py` calling `spine_rules.spine_stage`) already sits under **both** `SR-139` and `SR-049`, and its current text literally references *"their rung predicates and fall-through"* without stating the fall-through rules (which previously lived in `LLR-157`). Folding the surviving fall-through rules into `LLR-186` gives the stage derivation one complete, self-contained home, while `LLR-147` (SN-coverage arm), `LLR-197` (row vocabulary & LLR-exemption set), `LLR-241` (first-acceptance tiers), and `LLR-393` (`RUNG_TIERS` data table) keep their specialized obligations without duplication.
- **Retirement command:** `retire.py LLR-157 --successor LLR-186 --reason "..."`. Zero `Implements:` tags in `project-trajectory/scripts/` cite `LLR-157`.

### 2.3 `TC-151` re-pointed and amended

- **Current `verifies`:** `["SR-139", "LLR-155", "LLR-157"]` -> **After:** `["SR-139", "LLR-155", "LLR-186"]` (triangle valid: both `LLR-155` and `LLR-186` decompose `SR-139`; `parent-first` valid: all three are `Accepted`).
- **`evidence`:** unchanged (`tests/test_acceptance_level.py; tests/test_rule_sync.py::test_the_two_held_status_predicates_agree_by_value`). `tests/test_acceptance_level.py` already drives both `LLR-155` (the acceptance dial, lines 77–582 and 1204–1546) and every folded fall-through clause of `LLR-186` (lines 584–1190).
- **`method` / `expected`:** amended in contract voice to drop the stale `"Modified SR"` phrasing (accurately stating non-drafted requirement statuses including an out-of-vocabulary status falling through to `DevStg-Impl`), add the frame-rung corners and the exhaustive `DevStg-Release` sweep already driven by `tests/test_acceptance_level.py`, and reflect `test_the_two_held_status_predicates_agree_by_value`.
- **`LLR-186.test_refs`:** updated to `"TC-050; TC-151; TC-181"` (traced cell).

---

## 3. `LLR-159` and `TC-154` (Done-when 3; under `SR-148`)

### 3.1 Code check: what is live and what is dead

Code read: `project-trajectory/scripts/dispatch.py:415-498` (`_judgement_first`, `_admission`), `project-trajectory/scripts/census.py:59-300` (`gap_census`, `evidence_gap_census`, `_evidence_gap_line`, `parse_evidence_gap`, `_GAP_EXEMPT_STATUSES`), `project-trajectory/scripts/intake.py:2115-2203` (`_census_drafts`, `_evidence_gap_draft`), `tests/test_loop_order.py`.

1. **Live — the judgement-first admission partition (`dispatch.py:422, 455-465`):**
   - `_judgement_first(ready_kinds)` is `sorted(ready_kinds, key=lambda wk: wk[1] != "adjudication")` — a stable partition moving ready `adjudication` rows first while keeping multiple adjudication rows and all non-adjudication rows in their input order.
   - Called at the top of `_admission` (line 455) *before* the `surfaced` scan (lines 456–465), so an operator-held acceptance/gate row still surfaces with ready adjudication rows waiting behind it.
   - `schedule._KIND_RANK` is untouched (`spine` = 0, `adjudication` = 1).
   - Directly required by `SR-148` (`requirement`: *"ready adjudication rows first, as a stable partition applied at admission rather than by renumbering the ruled rank table... nothing admitted past an operator-held stop"*; `acceptance_criteria`: *"A ready adjudication row admits ahead of every other class, the ruled rank table unchanged (--explain still reports it) and non-adjudication rows keeping their relative order; ... an operator-held acceptance row still drains and surfaces with the adjudication row waiting behind the stop"*).
   - Driven by 4 pure unit tests in `tests/test_loop_order.py:42-97`.
2. **Dead / duplicated in `LLR-159` — the evidence-gap census clause:**
   - `LLR-159` names the retired `Modified` status (`"Accepted, Drafted and Modified test cases are exempt"`) and calls itself structurally dead.
   - In live code (`census.py:133`), `_GAP_EXEMPT_STATUSES = frozenset({"accepted", "drafted", "founded"})` — which covers the entire closed `Status` vocabulary and is indeed structurally dead in a conformant repository, firing only on out-of-vocabulary statuses in unmigrated downstream repos.
   - Everything live about the census read model, exempt set `{accepted, drafted, founded}`, done-citer condition, and line writer/parser grammar is **already stated in `LLR-188`** (rewritten and re-accepted in WI-1110, ruling 9) and driven by `TC-183` (16 tests, including all 12 census tests in `tests/test_loop_order.py:154-332`).
   - The 6 intake evidence-gap draft tests (`tests/test_loop_order.py:338-439`, exercising `intake._evidence_gap_draft` and `_mint_shape_refusal`) stay live in `tests/test_loop_order.py` (never deleted while the code still ships); see Decision D5 on `LLR-188` and the evidence-gap rung's future disposition.

### 3.2 Split shape: Option 1A (recommended) vs Option 1B (Decision D3)

- **Critical constraint (`parent-first` rule):** `trace.py --strict-integrity`, `check.py --parent-first`, and the merge slot's lane-commit walk refuse any `Accepted` test case that verifies a `Drafted` LLR (`landing_rules.py:445`, `trace.py:5672`). Therefore, minting a `Drafted` LLR (`LLR-603`) **requires** retiring `Accepted` `TC-154` and minting a `Drafted` `TC-719` so parent (`LLR-603`) and child (`TC-719`) are accepted together in the sitting.
- **Option 1A (Recommended — clean `PROCESS.md` §5 retire-and-mint):**
  1. Mint **`LLR-603`** (`Drafted`, `sr_refs = ["SR-148"]`, `phase = 6`, `test_refs = "TC-719"`) for the judgement-first stable admission partition alone.
  2. Mint **`TC-719`** (`Drafted`, `verifies = ["SR-148", "LLR-603"]`, `level = "Unit"`, `tier = "Smoke"`, `automated = "Yes"`, `phase = 6`).
  3. Bump `docs/id-watermark` via `trace.py --bump-ids` (`LLR: 602 -> 603`, `TC: 718 -> 719`).
  4. Retire `LLR-159` via `retire.py LLR-159 --successor LLR-603 --reason "..."` and retire `TC-154` via `retire.py TC-154 --successor TC-719 --reason "..."`.
  5. Update `tests/test_loop_order.py`: remove `TC-154` from module docstring line 26 (`Implements: TC-155` stays untouched so `TC-155` does not churn) and place per-function `Implements: TC-719` on the exact **4 tests** (lines 42–97) that drive `LLR-603` (removing the old `Implements: TC-154` on line 43); run `trace.py --regen-evidence`.
  - **Why Option 1A is preferred:** Keeps one obligation per row (Row Rule 2) without overloading `LLR-149` (already 1,350 chars covering §A8 table, barrier, `keep-nondependent`, `lanes` ladder, and gap-census handoff, just re-accepted in WI-1110); leaves `LLR-149` and `TC-143` completely untouched; preserves `SR-148`'s exact LLR count (-1 / +1); and uses only 1 LLR id (`LLR-603`) and 1 TC id (`TC-719`) from the allotted range (`LLR 603–607`, `TC 719–723`).
- **Option 1B (Alternative — fold into `LLR-149` and `TC-143`, no new ids):** Retire `LLR-159` (`--successor LLR-149`) and `TC-154` (`--successor TC-143`), fold the 4 judgement-first clauses into `Accepted` `LLR-149`, tag the 4 tests in `tests/test_loop_order.py` with `Implements: TC-143`, and amend `TC-143`. Avoids a first-acceptance section (amendment-only sitting, ~65K chars) at the cost of re-opening `LLR-149`/`TC-143` and packing a fifth mechanism into `LLR-149`.

### 3.3 Back-link and hygiene cleanup for retired `LLR-159` (Decision D4)

- `project-trajectory/scripts/dispatch.py:451` currently reads `Implements: SR-148, LLR-149, LLR-159`, and `project-trajectory/scripts/census.py:43,177` read `Implements: SR-148, LLR-159, LLR-188` and `Implements: SR-148, SR-197, LLR-159, LLR-231`.
- Today, zero retired ids appear in any `Implements:` tag across `project-trajectory/scripts/`. Leaving `LLR-159` in `dispatch.py` and `census.py` would leave `LLR-603` unlinked in `arch_inputs.implements_index` (breaking `--tests-for` and `intake.context_block`'s code map for `LLR-603`).
- Because `dispatch.py` and `census.py` are shipped kit files, editing them triggers `scripts/check_resync.py` on the branch (`run_menu.py smoke`), requiring a short `project-trajectory/RESYNC_PACK.md` §4 entry anchored `[since 21be081b9]` noting that only `Implements:` comments moved with zero behavioural change for adopters.
- Additionally, `docs/requirements/interfaces.toml:2086` (`IF-124.notes`, `Drafted`, off-spine) contains a stale prose typo `this module is CMP-008 (LLR-159)` (for `adjudicate_brief.py`, which is `LLR-167`, verified by `TC-161`). Updating `(LLR-159)` to `(LLR-167)` adds zero code tokens and owes no sitting act.
- **Recommended (`D4`):** Update the three `Implements:` lines in `dispatch.py` and `census.py` (`LLR-159` -> `LLR-603` on `dispatch.py:451`; drop `LLR-159` on `census.py:43,177`, adding `LLR-188` on line 177), add the 1-paragraph comment-only `RESYNC_PACK.md` §4 entry `[since 21be081b9]`, and fix `IF-124.notes` `(LLR-159)` -> `(LLR-167)` in Commit 3.

---

## 4. Full text of every touched, minted, or retired row (with clause accounting and rule checks)

Every row text below was verified mechanically by `D:/rt1104/verify_drafts.py` against the repository's live code universe:
- `trace_text.no_code_findings` (both LLRs and TCs scanned as LLRs): **0 hits**.
- Hand scan for backticks, underscores, `.py`/`.sh`/`.ps1`/`.cmd` suffixes, `--flags`, call parentheses `()`, `tests/` paths, and inner CamelCase: **only `DevStg` (the closed eight-rung vocabulary)**; zero other hits.
- `trace_text.provenance_findings`: **0**; `provenance_advisories`: **0**; `form_findings`: **0**; `paraphrase_advisories`: **0**.
- All four retirement records validated by `retire.parse_fragment`: **OK**.

### 4.1 Retirement records (`retire.py`)

1. **`docs/log.d/retired/LLR-050.md`** (`--successor LLR-186`):
   - `reason`: `"Retired gate-axis tombstone asserting nothing live: the bar axis, docs/gate and derive_gate.py were deleted by the ruled stage unification. Its SSOT principle (derive per-phase readiness from artifact states alone, never hand-set, cached and freshness-checked) is carried by LLR-185 (declared-input carrier, fingerprint and common reader) and LLR-186 (per-phase, draft-excluded, floored stage derivation and freshness check), with LLR-118, LLR-147 and LLR-148 covering the operator surface, need-coverage rung and next-phase output."`
2. **`docs/log.d/retired/LLR-157.md`** (`--successor LLR-186`):
   - `reason`: `"Stated three retired mechanisms: numeric stages ('stage 2', 'stages 2 and 3'), the retired Modified status checked first, and a basis-line regex in the deleted docs/gate file. Its surviving obligations — returning the lowest unfinished rung in ladder order, assigning a missing child artifact to its own rung (DevStg-LLReqs for a missing non-exempt design row, DevStg-Tests for a missing test case), optional frame applies-when and fail-closed maturity/standing, and landing a fully authored non-Drafted spine on DevStg-Impl with DevStg-Release gated solely on passing harness evidence — now live in LLR-186, with the eight-rung ladder order in LLR-184."`
3. **`docs/log.d/retired/LLR-159.md`** (`--successor LLR-603`):
   - `reason`: `"Split under PROCESS.md section 5: the live judgement-first stable admission partition moves to LLR-603; the dead evidence-gap census clause (which named the retired Modified status and called itself structurally dead in a conformant repository) is retired here, while the live census read model and its exempt set (accepted, drafted, founded) are carried by LLR-188."`
4. **`docs/log.d/retired/TC-154.md`** (`--successor TC-719`):
   - `reason`: `"Retired with LLR-159: TC-719 (Drafted, accepted with LLR-603 under the parent-first rule) verifies the live judgement-first stable admission partition in tests/test_loop_order.py; the live evidence-gap census read model is verified by TC-183."`

### 4.2 `TC-050` (amended, `Accepted`, re-pointed `["SR-049", "LLR-186"]`)

```toml
[test.TC-050]
verifies = ["SR-049", "LLR-186"]
level = "Unit"
method = "Walk a fixture repository end to end through the stage derivation from a Drafted requirement, to an accepted requirement with no design row, to a decomposed requirement with no test case, to a fully authored non-Drafted spine; resolve a Drafted test case citing only its design row into its requirement's per-phase live reading; drive the derived current phase on a multi-phase fixture with a higher-phase Drafted row and on an unphased fixture; confirm that an unparseable stakeholder-needs registry refuses stage loading rather than deriving; and compare this repository's derived per-phase live readings and current phase against an independent re-derivation directly from the raw TOML registries, checking that no modified counter appears on the stage record."
tier = "Full"
expected = "Satisfies SR-049 and LLR-186: the lifecycle climb reads DevStg-Reqs for a Drafted requirement, DevStg-LLReqs for an accepted undecomposed requirement, DevStg-Tests for a decomposed requirement with no test case, and DevStg-Impl once all test cases are authored and non-Drafted, never DevStg-Release without passing harness test evidence; a Drafted test case citing only its design row lowers its requirement's per-phase live reading to DevStg-Tests; the derived current phase is the highest phase over non-Drafted rows, ignoring higher-phase drafts and reading none when unphased; an unparseable needs file refuses loading; and this repository's per-phase live readings match the independent TOML re-derivation with no modified counter on the record."
automated = "Yes"
evidence = "tests/test_spine_rules.py::test_a_needs_file_that_does_not_parse_refuses_rather_than_derives; tests/test_spine_rules.py::test_derived_current_phase; tests/test_spine_rules.py::test_derived_phase_none_when_unphased; tests/test_spine_rules.py::test_meta_repo_phases_match_an_independent_derivation; tests/test_spine_rules.py::test_per_phase_resolves_tc_citing_only_its_llr; tests/test_spine_rules.py::test_requirement_first_lifecycle_end_to_end"
status = "Accepted"
phase = 1
```

**Clause accounting (`TC-050`):**

| Accepted clause | Now | Driving test (`tests/test_spine_rules.py`) |
|---|---|---|
| `verifies = ["SR-049", "LLR-050"]` | Re-pointed to `["SR-049", "LLR-186"]` | All 6 tests below |
| `method`: "derive the stage from fixture states across every rung predicate and guard the cache; --print reports the derived current phase" | Rewritten to exact 6 driven tests; dropped `--print` flag and cache-guard claim (owned by `TC-181`); added LLR-only TC resolution and unparseable TOML needs refusal | All 6 tests below |
| `expected`: `spine_stage` lifecycle climb (`DevStg-Reqs -> DevStg-LLReqs -> DevStg-Tests -> DevStg-Impl`) | Kept, `spine_stage` scrubbed; "has no producer" corrected to "never DevStg-Release without passing harness test evidence" | `test_requirement_first_lifecycle_end_to_end` |
| `expected`: derived current phase (highest over non-Drafted, ignores higher-phase draft, none when unphased) | Kept | `test_derived_current_phase`, `test_derived_phase_none_when_unphased` |
| `expected`: meta-repo `per-phase-live` matches independent raw-TOML re-derivation; no retired `modified=` counter | Kept, `modified=` now "modified counter" | `test_meta_repo_phases_match_an_independent_derivation` |
| *(added to match tests)* Drafted TC citing only its LLR lowers per-phase live reading; unparseable needs refuses loading | Added | `test_per_phase_resolves_tc_citing_only_its_llr`, `test_a_needs_file_that_does_not_parse_refuses_rather_than_derives` |

**Row rule 3:** Within `SR-049` (per-phase stage derived from artifact states alone) and `LLR-186` (all 6 tests assert clauses stated by `LLR-186`).

### 4.3 `LLR-186` (amended, `Accepted`, `sr_refs = ["SR-139", "SR-049"]`)

```toml
[design.LLR-186]
sr_refs = ["SR-139", "SR-049"]
title = "The effective stage: per-phase, draft-excluded, floored"
detail = "The producer that turns registry rows into the stage record. It loads the spine through the spine rules' own loader (refusing an unparseable stakeholder-needs registry rather than deriving) and applies the rung fall-through over the eight-rung ladder: the fall-through returns the lowest unfinished rung, assigning a missing child artifact to its own rung rather than its parent's. Needs that are absent, drafted or uncited, or a spine with no real requirements, hold DevStg-Needs; an adopted boundary frame that is empty or holds a drafted crossing holds DevStg-Boundary (gating on crossing acceptance, not realization coverage); a drafted requirement holds DevStg-Reqs; an adopted component partition that is empty, holds a drafted or non-settled component, or carries a component whose standing records a gap or an unrecognized value holds DevStg-Arch (an unadopted boundary or component registry skips its rung, and an unrecognized maturity value fails closed to drafted); a non-LLR-exempt requirement with no design row, or a drafted design row, holds DevStg-LLReqs; a requirement with no test case, or a drafted test case, holds DevStg-Tests; and a decomposed spine whose test cases are authored and non-drafted lands on DevStg-Impl — any non-drafted requirement status, including an out-of-vocabulary status spelling, falls through to DevStg-Impl rather than holding an earlier rung, and DevStg-Release is reached solely when a passing harness test-evidence verdict is supplied, never from registry status cells alone. It groups the rows into phases by reference (a design row belongs to the phase of the system requirement it decomposes, and a test case citing only its design row resolves back through it), and derives each phase's stage twice: once over all rows (the honest live reading) and once over the settled subset with every Drafted row removed, off-spine rows included. The headline effective stage is the min over the phases that have earned a rung — a phase with nothing settled carries the sentinel and contributes no opinion — then floored. The file records the effective value, its derived position, the floored flag, the settled and live readings, the derived phase (the highest phase over non-Drafted rows, or none when unphased), both per-phase breakdowns, the draft count and the input fingerprint, with no modified counter; the freshness check recomputes and compares the whole field block, and treats the comment-only scaffold placeholder as not-yet-derived rather than stale. The freshness check exits 1, saying why on standard error, when the record is absent or the recompute no longer reproduces its field block, and 0 when it does or the file is that placeholder; the write run, the run printing the record without writing it and the run printing the next phase each exit 0."
rationale = "Three defects were driven against the previous single stage field and all three are answered here. It had no draft counterfactual, so one ordinary Drafted row dropped a mature repo to exactly what a fresh scaffold reads, and the depth of the drop was set by which tier the draft happened to land in; the existing ex-draft field could not be reused because it carries a bar, which would type-check against the stage ladder and return a wrong ordinal. It had no floor, so ordinal 0 was reachable — below every runnable rung, where an at-or-above selector runs nothing and the run passes because of it. And it had no per-phase reading at all, so the single global value was already a min over phases and no consumer could ask what the current phase had earned. Assigning a missing child artifact to its own rung rather than its parent's keeps DevStg-LLReqs and DevStg-Tests reachable during decomposition and test authoring so an acceptance dial can distinguish holding design rows from holding test cases. The draft-excluded reading is shown beside the honest live one rather than instead of it, which is the standing rule for any derived reading of a deliberately non-monotonic ladder. The derivation stays out of the shared helper package because it needs the registry carrier, and out of the spine rules module because that module is being emptied rather than grown; keeping the rung fall-through in one place is what lets the ladder be re-discriminated later by editing one function."
test_refs = "TC-050; TC-151; TC-181"
status = "Accepted"
phase = 5
constrains = ["IF-050", "IF-165"]
```

**Clause accounting (`LLR-186`):**

| Accepted clause (or folded from `LLR-157`) | Now | Driving test (case) |
|---|---|---|
| Title `"The effective stage: per-phase, draft-excluded, floored"` | Kept verbatim | — |
| Loads spine through spine rules' loader; refuses unparseable needs registry | Kept + refusal stated | `test_spine_rules.py::test_a_needs_file_that_does_not_parse_refuses_rather_than_derives` (`TC-050`) |
| *(folded from `LLR-157`)* Lowest unfinished rung; missing child at its own rung | Added in rung vocabulary | `test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung` (`TC-151`); `test_spine_rules.py::test_requirement_first_lifecycle_end_to_end` (`TC-050`) |
| *(folded)* Absent/drafted/uncited need or no real SRs -> `DevStg-Needs` | Added | `test_acceptance_level.py::test_a_draft_need_or_an_empty_spine_is_the_NEEDS_rung`, `::test_a_accepted_but_UNCITED_need_is_the_NEEDS_rung` (`TC-151`) |
| *(folded)* Adopted empty/drafted boundary frame -> `DevStg-Boundary` (acceptance, not realization coverage) | Added | `test_acceptance_level.py::test_a_DECLARED_but_EMPTY_boundary_inventory_is_honestly_INCOMPLETE`, `::test_a_DRAFT_crossing_holds_the_BOUNDARY_rung_open`, `::test_rung_1_gates_on_ACCEPTANCE_and_NOT_on_realization_coverage`, `::test_BOUNDARY_outranks_ARCH_because_the_fold_takes_the_LOWEST_rung` (`TC-151`) |
| *(folded)* Drafted SR -> `DevStg-Reqs` | Added | `test_acceptance_level.py::test_an_unverified_SR_over_AUTHORED_tests_is_the_IMPL_rung` (`TC-151`); `test_spine_rules.py::test_requirement_first_lifecycle_end_to_end` (`TC-050`) |
| *(folded)* Adopted empty/drafted/gap-standing/unrecognized-standing component partition -> `DevStg-Arch`; unadopted skips; unrecognized maturity -> drafted | Added | `test_acceptance_level.py::test_the_two_INSERTED_rungs_are_FREE_for_a_repo_that_adopts_neither_registry`, `::test_a_PLANNED_component_holds_the_ARCH_rung_open`, `::test_a_recorded_GAP_holds_the_ARCH_rung_open_however_mature_the_row_reads`, `::test_an_UNRECOGNIZED_maturity_value_reads_DRAFTED`, `::test_every_declared_registry_enum_value_has_a_maturity_mapping` (`TC-151`) |
| *(folded)* Non-LLR-exempt SR without LLR, or drafted LLR -> `DevStg-LLReqs`; SR without TC, or drafted TC -> `DevStg-Tests` | Added | `test_acceptance_level.py::test_a_MISSING_child_puts_the_spine_at_the_CHILD_S_rung`, `::test_an_LLR_EXEMPT_requirement_needs_no_LLR`, `::test_an_unverified_SR_over_AUTHORED_tests_is_the_IMPL_rung` (`TC-151`); `test_spine_rules.py::test_requirement_first_lifecycle_end_to_end` (`TC-050`) |
| *(folded)* Decomposed spine with authored non-drafted TCs -> `DevStg-Impl`; any non-drafted SR status incl. out-of-vocabulary falls through to `DevStg-Impl`; `DevStg-Release` solely via passing harness test-evidence verdict, never status cells alone | Added | `test_acceptance_level.py::test_a_settled_spine_is_the_IMPL_rung_and_the_top_rung_is_NOT_DERIVED`, `::test_the_MODIFIED_rung_RETIRED_and_took_no_successor`, `::test_NO_status_combination_reaches_the_RELEASE_rung`, `::test_the_RELEASE_rung_has_EXACTLY_ONE_PRODUCER_and_it_is_the_EVIDENCE_VERDICT` (`TC-151`) |
| Groups rows into phases by reference (LLR -> SR's phase; TC citing only LLR -> back through LLR) | Kept verbatim | `test_derive_stage.py::test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them` (`TC-181`); `test_spine_rules.py::test_per_phase_resolves_tc_citing_only_its_llr` (`TC-050`) |
| Derives live and settled (Drafted removed, off-spine included); headline min over earned phases (sentinel ignored), then floored | Kept verbatim | `test_derive_stage.py::test_ONE_drafted_row_does_not_drop_the_effective_stage`, `::test_a_draft_that_OPENS_A_NEW_PHASE_does_not_drop_it_either`, `::test_per_phase_stages_exist_and_the_global_reading_is_defined_over_them`, `::test_a_fresh_scaffold_reads_a_DEFINED_non_raising_selection_value` (`TC-181`) |
| File records all fields, derived phase (highest non-Drafted, none when unphased), no modified counter; freshness check recomputes whole field block, placeholder passes, exit codes 1/0 | Kept + derived phase & no modified counter stated | `test_derive_stage.py` (`TC-181`: roundtrip, drift, absent, placeholder, `check.py` step, print, next-phase); `test_spine_rules.py::test_derived_current_phase`, `::test_derived_phase_none_when_unphased`, `::test_meta_repo_phases_match_an_independent_derivation` (`TC-050`) |
| Rationale: 3 defects + missing-child reachability reason + beside-live + siting | Kept + `LLR-157`'s missing-child reason added in rung terms | (reason) |

**Row rule 3:** Within `SR-139` (*"compared against a separately derived SPINE STAGE via a declared, auditable rung ordering"*) and `SR-049` (*"derive the stage the project is currently at from the spine artifact states alone, caching it as a derived value"*).

### 4.4 `TC-151` (amended, `Accepted`, re-pointed `["SR-139", "LLR-155", "LLR-186"]`)

```toml
[test.TC-151]
verifies = ["SR-139", "LLR-155", "LLR-186"]
level = "Unit"
method = "Drive the acceptance-level suite over the full dial-by-rung matrix against the eight-rung ladder and the DevStg-Below sentinel, verifying equivalence to the five historical cumulative levels, the top-rung hold at the shipped default, and the independent final-review and complete-review dials; drive every malformed dial input (negative, out-of-range, bare integer refused naming the vocabulary migrator, string, float, boolean, list, inline table, absent and unrecognized rung) and confirm conservative fallback to DevStg-Release with one refusal per invalid declaration; verify both shipped policy homes declare a valid rung string, off-spine and spine acceptance-rung mappings resolve through the single dial with unmapped registries held fail-safe, both held-status predicates agree by value across every dial and registry spelling, and no shipped loop script writes an acceptance cell directly. Drive the stage rung fall-through corners: absent or drafted need, empty spine, uncited accepted need, unadopted versus empty or drafted boundary frame (gating on crossing acceptance, not realization coverage), unadopted versus empty, drafted, gap-standing or unrecognized-standing component partition, unrecognized maturity failing closed to drafted, missing or drafted design row, LLR-exempt requirement needing no design row, missing or drafted test case, non-drafted requirement statuses including an out-of-vocabulary status falling through to DevStg-Impl, and an exhaustive sweep over all status combinations confirming DevStg-Release is never derived from status cells alone and has only the harness test-evidence input."
tier = "Smoke"
expected = "Satisfies SR-139's acceptance criteria through LLR-155 and LLR-186: every dial holds exactly the rungs at or below it with DevStg-Below holding none, every malformed or unreadable input degrades toward more operator involvement and is refused once, and the rung fall-through returns the lowest unfinished rung with missing children on their own rungs and DevStg-Release unreachable from status cells alone."
automated = "Yes"
evidence = "tests/test_acceptance_level.py; tests/test_rule_sync.py::test_the_two_held_status_predicates_agree_by_value"
status = "Accepted"
phase = 5
```

**Clause accounting (`TC-151`):** Every clause of `method` and `expected` maps 1-to-1 to existing tests in `tests/test_acceptance_level.py` (tagged `Implements: TC-151` at module line 36) and `tests/test_rule_sync.py::test_the_two_held_status_predicates_agree_by_value` (line 1977): dial-by-rung matrix & `DevStg-Below`, 5-level equivalence & top-rung hold, `final_review` & `complete_review`, every malformed/wrong-typed/absent dial & single refusal, shipped homes & off-spine/spine mappings & predicate agreement & no-writer guard (`LLR-155` / `SR-139`); and every rung fall-through corner (`DevStg-Needs` through `DevStg-Impl` and evidence-only `DevStg-Release`) (`LLR-186` / `SR-139`). Stale `"Modified SR"` phrasing replaced by the live out-of-vocabulary fall-through description. **Row rule 3:** Matches `SR-139`, `LLR-155`, and `LLR-186` cleanly.

### 4.5 `LLR-603` (new, `Drafted`, under `SR-148`)

```toml
[design.LLR-603]
sr_refs = ["SR-148"]
title = "Judgement-first stable admission partition"
detail = "At admission, a stable partition places ready adjudication rows ahead of all other ready work items while preserving the relative order of multiple adjudication rows and of all non-adjudication rows. The partition runs before the surface-versus-dispatch split, so an adjudication row admits ahead of a ready spine work item when no operator hold applies, yet never moves work past an operator-held stop: an operator-held acceptance row still surfaces with ready adjudication rows waiting behind it. The scheduler's ruled kind-rank table stays unchanged, keeping spine at rank 0 and adjudication at rank 1."
rationale = "An adjudication row judges an unreviewed claim or amendment, while a spine work item can modify or accept requirements on a premise that pending judgement might overturn. Applying the precedence as a stable partition at admission preserves the scheduler's ruled kind-rank table and explained total order for every repository instead of renumbering ranks globally."
test_refs = "TC-719"
status = "Drafted"
phase = 6
```

**Clause accounting (`LLR-603`):**

| Clause | Driving test (`tests/test_loop_order.py`, `TC-719`) | One-line breakage to prove red |
|---|---|---|
| Stable partition places ready adjudication rows first, preserving relative order of multiple adjudication rows and all non-adjudication rows | `test_judgement_first_is_a_STABLE_partition_not_a_sort` | Return `ready_kinds` unchanged in `_judgement_first` (or reverse non-adjudication order) — red |
| Adjudication row admits ahead of a ready spine work item when no operator hold applies | `test_an_adjudication_row_outranks_a_spine_work_item` | Remove `_judgement_first` call in `_admission` — red (admits `WI-001` spine instead of `WI-002`) |
| Partition runs before surface-versus-dispatch split; operator-held acceptance row still surfaces with adjudication rows waiting behind it | `test_judgement_first_does_not_smuggle_work_past_an_operator_held_stop` | Dispatch first adjudication row before checking `surfaced` in `_admission` — red (`admit-exclusive` instead of `surface`) |
| Scheduler's ruled kind-rank table stays unchanged (spine rank 0, adjudication rank 1) | `test_the_ruled_rank_table_is_NOT_renumbered_to_achieve_it` | Swap `spine` and `adjudication` ranks in `schedule._KIND_RANK` — red |

**Row rule 3:** Directly decomposes `SR-148`'s explicit clauses (*"ready adjudication rows first, as a stable partition applied at admission rather than by renumbering the ruled rank table... nothing admitted past an operator-held stop"*).

### 4.6 `TC-719` (new, `Drafted`, verifying `["SR-148", "LLR-603"]`)

```toml
[test.TC-719]
verifies = ["SR-148", "LLR-603"]
level = "Unit"
method = "Drive the admission decision and its partition over in-memory frontier lists: supply a ready spine row ahead of a ready adjudication row with no operator hold and assert the adjudication row admits exclusively; supply an interleaved frontier containing two adjudication rows among spine, acceptance and ordinary rows and assert the partition moves both adjudication rows first while keeping both adjudication rows and all non-adjudication rows in their input order; supply an acceptance row beside an adjudication row under an operator hold and assert the acceptance row surfaces with the adjudication row held behind the stop; and inspect the scheduler's ruled kind-rank table to confirm spine stays at rank 0 and adjudication at rank 1."
tier = "Smoke"
expected = "Satisfies SR-148's acceptance criteria via LLR-603: a ready adjudication row admits ahead of a ready spine work item, the partition is stable across adjudication and non-adjudication rows, an operator-held acceptance row still surfaces ahead of a ready adjudication row, and the scheduler's ruled kind-rank table keeps spine at rank 0 and adjudication at rank 1."
automated = "Yes"
evidence = "tests/test_loop_order.py::test_an_adjudication_row_outranks_a_spine_work_item; tests/test_loop_order.py::test_judgement_first_does_not_smuggle_work_past_an_operator_held_stop; tests/test_loop_order.py::test_judgement_first_is_a_STABLE_partition_not_a_sort; tests/test_loop_order.py::test_the_ruled_rank_table_is_NOT_renumbered_to_achieve_it"
status = "Drafted"
phase = 6
```

**Row rule 3:** Every sentence in `TC-719` states an exact clause of `LLR-603` and `SR-148`'s acceptance criteria.

---

## 5. The sitting's shape and brief size estimate

- **Authority:** All 9 rows sit at `DevStg-LLReqs` (LLR) or `DevStg-Tests` (TC), strictly above `operator_accepts_through = "DevStg-Boundary"` (`docs/process.toml`). Every act goes to **one automated adjudication sitting** (`adjudicate-combined`); no status flips and no `docs/archive/last_accepted/` snapshot are taken on the branch.
- **Shape (under Option 1A, recommended):** **9 spine rows total** across three act classes:
  - **4 retirements (briefed as removals in the `amendment` section):** `LLR-050`, `LLR-157`, `LLR-159`, `TC-154`.
  - **3 amendments (in the `amendment` section, each a MEANING change):**
    - `TC-050` (`verifies` moved `LLR-050 -> LLR-186`; `method` & `expected` rewritten);
    - `LLR-186` (`detail` & `rationale` gain the folded rung fall-through);
    - `TC-151` (`verifies` moved `LLR-157 -> LLR-186`; `method` & `expected` amended).
  - **2 first acceptances (in the `first-acceptance` section, parent + child accepted together):**
    - `LLR-603` (`Drafted`, under `SR-148`);
    - `TC-719` (`Drafted`, verifying `SR-148` and `LLR-603`).
- **Measured brief size estimate** (from `D:/rt1104/verify_drafts.py`, reading the actual templates and live rows):
  - `amendment` section: template (14.7K) + tier questions (23.3K) + 4 removals (4.8K) + 3 amendments before/after (12.2K) + link context/headers (~4K) = **~59K chars**.
  - `first-acceptance` section: template (8.2K) + tier questions (23.3K) + `SR-148`'s full chain (`SR-148` 4.7K + 17 LLRs 30.2K + 19 TCs 39.1K) + `LLR-603`/`TC-719` (2.2K) + headers (~4K) = **~112K chars**.
  - Combined wrapper (2.6K) + both sections: **~173K chars** (under half the 400K ceiling; comfortably **one sitting**, no split needed).
  - *(Note: under Option 1B — folding into `LLR-149`/`TC-143` — the sitting is amendment-only: 4 removals + 5 amendments, **~65K chars**.)*

---

## 6. Commit order, verification per commit, and test reach

Per settled **S1**, the three re-cuts land on `maint/wi-1104` in order, each in its own commit, followed by the close-out commit. Commit hooks remain on for every commit; trunk-only generated views (`docs/stage`, `PROJECT_STATE.html`, `docs/ratify/CURRENT.md`, `docs/requirements/components.derived.toml`, `docs/open-items.html`) are left for the trunk lane after merge.

| # | Commit scope | Files touched | Red-first / breakage checks & tests to run | Standing no-code advisories after |
|---|---|---|---|---|
| **1** | **Re-cut `LLR-050` and `TC-050`** (`retire.py LLR-050 --successor LLR-186`; re-point & amend `TC-050`; per-function `Implements: TC-050` on its 6 tests in `test_spine_rules.py`; `trace.py --regen-evidence`) | `docs/log.d/retired/LLR-050.md`, `docs/requirements/low-level-requirements.toml`, `docs/test/test-cases.toml`, `tests/test_spine_rules.py` | Breakage checks (restored) on the 6 `TC-050` tests (e.g. drop `LLR->SR` resolution in `derive_stage._phase_groups`; include Drafted phase in `derive_stage.derive`; skip TOML refusal in `spine_rules.load_spine`) — each red. Run `pytest -q -n 6` over `test_spine_rules`, `test_derive_stage`, `test_retire`, `test_no_code_row_text`, `test_trace`, `test_trace_rules`, `test_check_trajectory`, plus `trace.py --strict` and `check_trajectory.py --strict`. | **12** (3 rows: `LLR-157`, `LLR-159`, `LLR-187`) |
| **2** | **Re-cut `LLR-157` and `TC-151`, folding surviving fall-through into `LLR-186`** (`retire.py LLR-157 --successor LLR-186`; amend `LLR-186` + `test_refs`; re-point & amend `TC-151`) | `docs/log.d/retired/LLR-157.md`, `docs/requirements/low-level-requirements.toml`, `docs/test/test-cases.toml` | Breakage checks (restored) on `spine_rules.spine_stage` (missing LLR returning `DevStg-Reqs` instead of `DevStg-LLReqs`; `standing="has-gap"` ignored; `Founded` returning `DevStg-Release`) — each red in `test_acceptance_level`. Run `pytest -q -n 6` over `test_acceptance_level`, `test_rule_sync`, `test_spine_rules`, `test_derive_stage`, `test_kitlib_ladder`, `test_kitlib_stage`, `test_stage_ladder`, `test_retire`, `test_no_code_row_text`, `test_trace`, `test_check_trajectory`, plus `trace.py --strict` and `check_trajectory.py --strict`. | **9** (2 rows: `LLR-159`, `LLR-187`) |
| **3** | **Split `LLR-159` and `TC-154` into `LLR-603` and `TC-719`** (mint `LLR-603`/`TC-719` `Drafted`; `trace.py --bump-ids`; `retire.py LLR-159 --successor LLR-603`; `retire.py TC-154 --successor TC-719`; tag the 4 admission-partition tests `Implements: TC-719` in `tests/test_loop_order.py`; `trace.py --regen-evidence`; under D4: update `Implements:` in `dispatch.py`/`census.py`, add comment-only `RESYNC_PACK.md` §4 entry `[since 21be081b9]`, fix `IF-124.notes`) | `docs/requirements/low-level-requirements.toml`, `docs/test/test-cases.toml`, `docs/id-watermark`, `docs/log.d/retired/LLR-159.md`, `docs/log.d/retired/TC-154.md`, `tests/test_loop_order.py` *(and under D4: `project-trajectory/scripts/dispatch.py`, `project-trajectory/scripts/census.py`, `project-trajectory/RESYNC_PACK.md`, `docs/requirements/interfaces.toml`)* | Breakage checks (restored) on all 4 `TC-719` tests (see §4.5 table) — each red in `test_loop_order`. Run `pytest -q -n 6` over `test_loop_order`, `test_dispatch_admission`, `test_dispatch`, `test_intake`, `test_retire`, `test_no_code_row_text`, `test_no_code_row_text_git`, `test_resync_pack`, `test_dogfood_sync`, `test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`, `test_smoke_budget`, `test_trace`, `test_check_trajectory`, plus `trace.py --strict` and `check_trajectory.py --strict`. | **3** (1 row: `LLR-187` only, WI-1105's) |
| **4** | **Close-out** (move spec to `docs/archive/work/complete/WI-1104-recut-stale-design-rows.md` with `## Deliverable` listing all 4 retirements, 2 mints, and 3 amendments for the sitting; add `docs/log.d/WI-1104-recut-stale-design-rows.md`) | `docs/work/queued/WI-1104-recut-stale-design-rows.md` -> `docs/archive/work/complete/WI-1104-recut-stale-design-rows.md`, `docs/log.d/WI-1104-recut-stale-design-rows.md` | Run `check_docs.py --root . --stale`, `scripts/check_resync.py`, and **`python project-trajectory/scripts/run_menu.py smoke`** once over the close-out tree (exit 0; smoke membership unchanged at **4,401 / 4,405**). | **3** (`LLR-187` only) |

---

## 7. Decisions for the coordinator to confirm

- **D1 (`TC-050`'s fate under `SR-049`).** Confirm **re-pointing and amending `TC-050`** to `verifies = ["SR-049", "LLR-186"]` with per-function `Implements: TC-050` tags on its 6 non-duplicate stage-derivation tests in `tests/test_spine_rules.py` (recommended — preserves `LLR-186`'s LLR-only-TC resolution, derived-phase, TOML-refusal, and independent-dogfood coverage without reopening `TC-181`), rather than retiring `TC-050` into `TC-181` and amending `TC-181`.
- **D2 (Home for `LLR-157`'s surviving rung-fall-through obligation).** Confirm retiring `LLR-157` (`--successor LLR-186`), **folding its surviving rung fall-through clauses into `LLR-186`** (leaving pure-data `LLR-184` untouched), and re-pointing/amending `TC-151` to `verifies = ["SR-139", "LLR-155", "LLR-186"]`.
- **D3 (`LLR-159` and `TC-154` split shape).** Confirm **Option 1A (recommended):** retire `LLR-159` -> mint `Drafted` `LLR-603` (under `SR-148`) and retire `TC-154` -> mint `Drafted` `TC-719` (verifying `["SR-148", "LLR-603"]`, required by the `parent-first` rule), yielding one combined sitting (~173K chars) while leaving `LLR-149` and `TC-143` untouched; *alternative (Option 1B):* fold the 4 judgement-first clauses into `Accepted` `LLR-149` and `TC-143`, retiring `LLR-159` and `TC-154` with zero new ids (amendment-only sitting, ~65K chars).
- **D4 (`Implements:` back-links in `dispatch.py`/`census.py`, comment-only RESYNC entry, and `IF-124.notes`).** Confirm updating the three `Implements:` lines citing retired `LLR-159` (`dispatch.py:451` -> `LLR-603`, `census.py:43,177` -> drop `LLR-159` / keep `LLR-188`) with a short comment-only `project-trajectory/RESYNC_PACK.md` §4 entry `[since 21be081b9]` so `scripts/check_resync.py` passes, plus fixing the stale `(LLR-159)` typo in `Drafted` `IF-124.notes` to `(LLR-167)`; *alternative:* leave the two shipped scripts untouched on this branch (no RESYNC entry) and defer the stale `Implements: LLR-159` cleanup.
- **D5 (`LLR-188` and `TC-183` candidacy).** Confirm keeping **`LLR-188` and `TC-183` OUT of WI-1104** (recommended): `LLR-188` was just rewritten to contract voice and re-accepted in WI-1110 (ruling 9, 0 no-code hits, 16 passing tests in `TC-183`), its primary half (`gap_census` and the `census.py` siting cutting the `intake -> dispatch` cycle) is live and load-bearing, and retiring its near-vacuous `evidence_gap_census` clause honestly requires deciding whether to delete or re-arm the live code across `census.py`, `intake.py`, `adjudicate_brief.py` (`LLR-167`), and `LLR-231` — a behaviour/code work item outside WI-1104's requirements-only scope. File a separate follow-up/operator-decision item for the evidence-gap rung's fate.

## The coordinator's answers (2026-12-05)

The plan is by the Antigravity CLI planner (Gemini Neon at high effort); the
coordinator checked its git footprint (the plan alone, no state change) and
its claims about LLR-184, LLR-186 and the admission partition against the
code before answering.

- **D1: confirmed.** TC-050 is re-pointed to SR-049 and LLR-186 and
  amended, its six non-duplicate stage-derivation tests tagged per function.
- **D2: confirmed.** LLR-157 retires into LLR-186, which already names "the
  rung predicates and fall-through" without stating them; LLR-184 stays
  the ladder's pure data. TC-151 is re-pointed and amended.
- **D3: Option 1A.** LLR-603 and TC-719 are minted `Drafted` for the
  judgement-first admission partition alone, and LLR-159 and TC-154 retire
  into them. Folding the partition into LLR-149 would put a fifth mechanism
  into a row the twenty-seventh sitting just re-accepted (rule 2). The
  sitting is combined: retirements, amendments and two first acceptances.
- **D4: confirmed.** The three `Implements:` lines move off the retired id
  (no code may cite a retired row, and LLR-603 must reach the code map),
  with the comment-only RESYNC entry; `IF-124`'s notes typo is corrected.
- **D5: confirmed, out of scope.** LLR-188 and TC-183 stay as the
  twenty-seventh sitting accepted them. The evidence-gap rung's fate (the
  census that finds nothing in a conformant repository) is noted in the
  queue-drill hand-off for a later row, not filed by this one.

Build ids: LLR-603 and TC-719 only (the range LLR 603 to 607, TC 719 to
723); `trace.py --bump-ids` after minting. Every retired, minted or amended
row goes to one sitting after the merge.
