# WI-1028 (F-8): the plan

Requirement and architecture rows name no code: an explicit `boundary` class on the shipped-file inventory, a commit check refusing added code and forbidden boundary-file tokens, the existing rows rewritten to contract voice, the recipe amendment, and layer 3's judgement text. Branch `maint/wi-1028`, cut from `refactor_again` at `831b767b7`.

- **Spec:** `docs/work/queued/WI-1028-no-code-in-row-text.md`
- **Specref:** `docs/plans/2026-10-11-review-churn/README.md` §5 ("Requirements never reference code; code points up") and owner rulings 5 (2026-10-11, refined in revisions 6, 8, 35)
- **Scope critique:** `docs/reviews/2026-11-21-scope-critiques/WI-1028.md`
- **Handoff context:** `docs/plans/2026-11-21-queue-drill/HANDOFF.md` §2, §3.3 (N4, N5), §3.8 (R6)
- **Allotted build id ranges:** `LLR 601–615`, `TC 716–730` (no SR, IF, DA, SUR or WI ids; re-cut rows are filed on trunk by the coordinator)

Nothing below is built until the coordinator confirms the plan and answers Decisions D1–D12 (section 11).

---

## 0. Base measurements (at `831b767b7`)

All measurements ran on `D:/ai-template-wt-wi1028` at `831b767b7` using `.venv/Scripts/python.exe` (Python 3.11) and read-only scratch drivers under `D:/rt1028/`, reading the repository through `kitlib.bootstrap_manifest`, `gen_arch_map.defined_names`, `spine_carrier`, `kitlib.spine`, `check_complexity.module_sloc`, and `tomllib`.

### 0.1 Standing check health and budgets

- `trace.py --root . --strict` (exit 0):
  ```text
  interface coverage: 239 interface(s): 239 through a constraining design row, 0 through a constraining requirement, 0 through a naming test case, 0 by observation alone, 0 unreached
  Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0 integrity=0 verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=5 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=239 interface-findings=0 ac-advisories=1 paraphrase-advisories=1. Report -> docs\test\report.md
  ```
- `check_trajectory.py --root . --strict` (exit 0):
  ```text
  check_trajectory: clean (1099 work item(s), 975 done (89%), 37 cancelled, graph acyclic).
  ```
- Smoke tier collection (`.venv/Scripts/python.exe -m pytest -q -m smoke --collect-only -p no:cacheprovider`):
  - **`4238/9141 tests collected (4903 deselected) in 230.88s`** against `docs/stack.ini` `[smoke-budget] max-tests = 4405` (**167 tests of headroom**).
- Module SLOCs (`check_complexity.module_sloc`, threshold 1000): `trace_text.py` 518, `kitlib/bootstrap_manifest.py` 321, `kitlib/git.py` 190, `text_then_act.py` 120, `contract_home.py` 363, `kitlib/spine.py` 876, `check.py` 1370, `bootstrap.py` 1531, `gen_arch_map.py` 1700, `trace.py` 3898.

### 0.2 Shipped-file inventory, source root, and defined names

- `kitlib/bootstrap_manifest.MAPPING`: **222 entries** (136 `.py` files, 4 shell implementation scripts `scripts/{setup,check}.{sh,ps1}`, 4 git hooks `.githooks/{pre-commit,commit-msg,pre-push,kit-python.sh}`, and **78 candidate `boundary` entries**: 13 registries, 8 configs/CI, 2 state templates `docs/stage` and `docs/id-watermark`, 19 prompt templates/docs, 3 rubric templates, 17 doc/example templates, 6 root launchers `run.*` and `agent-resume.*`, 7 onboarding/dev-setup launcher templates `scripts/{onboard,dev-setup}.*`, and 3 process docs `docs/{process,process-options,glossary}.md`).
- Files under `[paths] src` (`project-trajectory/scripts`, excluding dot-paths and `__pycache__`): **158 files** (139 `.py` + 19 non-`.py`, of which 13 are `*.template.*` sources of `boundary` launchers, 4 are `setup/check.{sh,ps1}`, 1 is `gen_arch_map.reference.ps1`, and 1 is `project-trajectory/scripts/README.md`). Excluding boundary-mapped sources leaves **145 non-boundary files** under `[paths] src`.
- `gen_arch_map.defined_names([project-trajectory/scripts])`: **4,991 names** (including 147 single-word ALL-CAPS module constants such as `DERIVED`, `ACCEPTED`, `PASS`, `REVIEW`, `CRITIQUE`, `CSS`, `README`, `PLAN`, `DONE`, `MINOR`, `FIX`, `MAPPING`, and 63 mixed-case `CamelCase` names without `_`).

### 0.3 Refused rows by tier, text cell, and token class

Two measurements were taken to calibrate the closed token grammar (commands: `measure_base.py`, `analyze_hits.py`, `measure_exact.py`, `estimate_slices.py` under `D:/rt1028/`):

1. **Raw `contract_home._code_tokens` baseline** (any capital after index 0 matches bare ALL-CAPS words; any identifier inside backticks matches across `-`, `/`, spaces, `<...>`): produces **71 pure false-positive rows** across SN/SR/LLR/IF (2 SN on `PASS`/`SPINE`/`ACCEPTED`; 36 SR on `DERIVED` [25×], `REVIEW` [5×], `DECLARATION`, `PLAN`, `CRITIQUE`, `ALL`, `REQUIRED`; 25 LLR on `CSS`, `README`, `DERIVED`, `JS`, `DONE`, `MINOR`; 8 IF on `REVIEW`, `README`, `REV`, `SRC`, `KEY`, `PLAN`, `CRITIQUE`, `KIT`, `FIX`), plus 13 false hits in `IF.data` (`IF-001` on `` `... in the report` ``, `IF-160` on `` `substance=<decimal>` ``, etc.) and 11+ false SR/SN/IF hits if bare extensionless `stage` matched `docs/stage`.
2. **Closed refined grammar (recommended, section 2.3 & D2–D4)** — mixed-case internal capital (at least one lowercase and one uppercase after index 0), identifier-scoped backtick rule, path-aware class (a)/(c) matching (tokens with `/` match paths rather than stripping to `README.md`; bare basenames for class (c) require `.` or `-`, excluding bare English `stage`):

| Tier | Live | Class (a): non-boundary src path/basename | Class (b): defined name as code | Class (c): boundary file path/basename | Total refused by Done-when 2 | Text cells hit (row counts: a / b / c) |
|---|---:|---:|---:|---:|---:|---|
| **SN** | 31 | 0 | 0 | 0 | **0** | `need`: 0/0/0 · `why`: 0/0/0 · `acceptance`: 0/0/0 |
| **SR** | 141 | 3 | 1 | 6 | **8** | `title`: 0/0/0 · `requirement`: 0/0/0 · `rationale`: 2/1/5 · `acceptance_criteria`: 1/0/1 · `coincident`: 0/0/0 |
| **LLR** | 382 | 33 | 121 | 24 *(admitted)* | **125** | `title`: 0/2/0 · `detail`: 33/121/23 · `rationale`: 5/8/3 |
| **IF** | 239 | 7 | 30 | 8 | **39** | `data`: 0/1/0 · `notes`: 5/28/8 · `rationale`: 2/1/0 · `coincident`: 0/0/0 |
| **CMP** | 4 | 1 | 1 | 0 | **1** *(all 4 rewritten for bare stems)* | `name`: 0/0/0 · `notes`: 1/1/0 *(ruling excluded as pointer cell)* |
| **TC** *(info only)* | 459 | 19 | 68 | 13 *(admitted)* | **77** *(out of scope)* | `method`: 19/65/13 · `expected`: 2/14/0 · `parameters`: 0/0/0 |

Notes on exact row lists:
- **8 refused SRs:** `SR-036` (`bootstrap.py`), `SR-046` (`docs/stack.ini`), `SR-151` (`docs/stack.ini`), `SR-154` (`docs/agents.toml`), `SR-162` (`interfaces.toml`), `SR-166` (`bootstrap.py`), `SR-181` (`derive_stage.phase_rule_findings`, `docs/stage`, `derive_stage.py`), `SR-182` (`docs/stack.ini`).
- **39 refused IFs:** 35 in `notes`, 3 in `rationale` (`IF-056`, `IF-071`, `IF-075`), and **1 in `data`** (`IF-247`: JSON schema keys `cli_version` and `governing_hash` collide with module-level helpers in `session_service.py` and `session_keep.py`; `IF-247` is `Drafted`, so its `Contract IF-247:` body in `session_keep.py` is reworded and `IF-247.data` regenerated via `trace.py --regen-forms`).
- **125 refused LLRs:** 103 are unplaced (`llr_placement` empty, since F-5 already scrubbed most of the 138 interface-constraining LLRs), 22 are placed across CMP-006/007/008; total raw text = 193,286 chars (avg 1,546 chars/row). Two rows (`LLR-050`, `LLR-157`) — and optionally a third (`LLR-159`) — are Done-when 4 re-cuts left untouched (section 5), leaving **123** (or 122) LLRs to rewrite in place.
- **4 CMPs:** `CMP-006` fails mechanically (`__init__.py`, `config.py`, etc.); `CMP-007`, `CMP-008`, `CMP-009` list bare module stems (`check_privacy`, `subagent_gate`, `adjudicate_brief`, `run_menu`, `agent_*`, `plan_*`, `gen_*`, `traj_*`). All 4 `notes` cells are rewritten to contract responsibility prose (section 3.3).

### 0.4 Already `Drafted` or drifting rows

- **Spine `Drafted` rows (5, all from F-5 / twenty-first sitting, owned by WI-1102):** `LLR-583`, `LLR-584`, `TC-692`, `TC-693`, `TC-694`. Neither `LLR-583` nor `LLR-584` triggers the no-code check (0 hits).
- **Spine drifting rows:** **0** (`docs/ratify/CURRENT.md`: no accepted spine row differs from its recorded copy).
- **Off-spine `Drafted` / drifting rows:** 238 of 239 IFs are `Drafted` (`IF-312` is `Accepted` and clean under the no-code check); `CMP-006..009` are all `Accepted` (1 changed since snapshot per `CURRENT.md` off-spine census).

### 0.5 Overlap with WI-1102 and F-6 (WI-1026) — re-measure points after F-6 merges

Both WI-1102 and F-6 (WI-1026) land before WI-1028 builds. The builder MUST re-measure after F-6 merges at these exact sites:
1. **`LLR-067` and `LLR-374`:** Both are in WI-1028's refused LLR set (`LLR-067`: `scan_inventory`; `LLR-374`: `arch_seams.py`, `gen_arch_map.py`, `__init__.py`, `_classifiable_edges`, `internal_imports`, `package_paths`, `resolve_import`) AND are on F-6's S5 list (`LLR-067` amended by F-6). Re-measure both after F-6 merges; Slice 3 takes whatever code tokens remain.
2. **New F-6 rows (`LLR-585` to `LLR-588`, `TC-695` to `TC-698`, `IF-327`, `IF-328`):** Re-run the no-code scan over them once F-6 merges (they should be written in contract voice already, so 0 expected hits).
3. **F-6's new role-citation module:** Adds one non-boundary `.py` entry to `kitlib/bootstrap_manifest.MAPPING` (increasing total entries from 222 to 223, `boundary` count unchanged at 78) and adds its defined names to `gen_arch_map.defined_names`.
4. **F-6's `Requests:` tags on cross-component callers:** Once F-6 enforces file-level `Requests:` cover, `text_then_act.py` (CMP-008) calling `row_text_gate.py` (CMP-006) rides CMP-008 → CMP-006 cover (`text_then_act.py` will already carry `Requests:` tags for its existing CMP-006 imports `acceptance_record`, `held_status`, `contract_home`). Running the pre-commit step as a CLI subprocess from `check.py` (like `registry-integrity` runs `trace.py`) adds zero new Python imports in `check.py` (CMP-007).
5. **WI-1102 (`LLR-583`, `LLR-584`, `TC-692..694`):** Re-verify `LLR-583` and `LLR-584` after WI-1102's amendments land (expected 0 hits).
6. **`project-trajectory/RESYNC_PACK.md`:** Anchor WI-1028's RESYNC entry after F-6's merge commit.

---

## 1. The `boundary` class (Done-when 1 & `## Trust`)

### 1.1 Schema on `kitlib/bootstrap_manifest.MAPPING`

Each row in `MAPPING` is a 2-, 3-, or 4-tuple:
- `(src, dst)` — no requirement ref, no file class (`ref = None`, `file_class = None`);
- `(src, dst, ref)` — optional requirement ref (`str | None`), no file class (`file_class = None`);
- `(src, dst, ref, file_class)` — optional requirement ref (`str | None`) and optional `file_class` (`None` or `"boundary"`).

Closed vocabulary: `FILE_CLASSES = frozenset({"boundary"})`. No other string is valid.

Why a positional 4th element rather than a dict or parallel set:
- Keeps `MAPPING` a pure literal list of tuples (so AST/literal inspection in `test_bootstrap.py` and `test_kit_path_invariant.py` stays simple, and git diffs stay one line per entry);
- Keeps one list with zero parallel table that could drift (review-churn revision 6 ruling);
- Preserves backward tolerance for 2- and 3-tuples so downstream inventories never break on upgrade.

### 1.2 Normalized reader and Trust ruling

`kitlib/bootstrap_manifest.py` defines:
- `MappingEntry = namedtuple("MappingEntry", "src dst ref file_class")`
- `parse_mapping(rows=MAPPING) -> (entries, findings)` — the ONE shared reader every consumer calls:
  - A valid row yields `MappingEntry(src, dst, ref, file_class)` where `file_class` is `"boundary"` or `None`.
  - **Failed write — invalid/unknown class:** a row whose 4th element is neither `None` nor `"boundary"` (e.g., `"code"`, `""`, `"Boundary"`, an int) records a finding `("malformed_entry", dst, "invalid file class {!r}; expected 'boundary' or None".format(raw_cls))` AND yields `MappingEntry(src, dst, ref, None)` — implementing the shared Trust ruling (*"An entry with no class, or an invalid one, is not a boundary file: its name is refused where only boundary files are admitted"*).
  - **Failed write — malformed entry:** a row that is not a tuple/list, has length `< 2` or `> 4`, has non-string/empty `src` or `dst`, or has a 3rd element that is neither `None` nor a non-empty `str`, records `("malformed_entry", "<row #N>", <reason>)` and is excluded from `entries` (so it never contributes a boundary destination).
- `mapping_entries(rows=MAPPING) -> list[MappingEntry]`: returns `parse_mapping(rows)[0]`.
- `manifest_findings(rows=MAPPING) -> list[tuple[str, str, str]]`: returns `parse_mapping(rows)[1]`.
- `boundary_destinations(rows=MAPPING) -> frozenset[str]`: returns `frozenset(e.dst for e in mapping_entries(rows) if e.file_class == "boundary")`.
- `boundary_sources(rows=MAPPING) -> frozenset[str]`: returns `frozenset(e.src for e in mapping_entries(rows) if e.file_class == "boundary")` (so files under `[paths] src` that are templates for boundary launchers, like `scripts/run.template.cmd -> run.cmd`, are recognized as boundary sources rather than non-boundary source code).

### 1.3 Every consumer reads through `mapping_entries` / `parse_mapping`

1. **`bootstrap.py`:** `copy_kit_files` iterates `mapping_entries()` instead of unpacking `MAPPING` directly; `bootstrap.py` continues re-exporting `MAPPING`, `mapping_entries`, `manifest_findings`, `boundary_destinations`.
2. **`gen_arch_map.mapping_purpose_findings` & `mapping_purpose_over_repo`:**
   - Adds `"malformed_entry": "gate"` to `MAPPING_FINDING_POLICY` (5 classes total: `missing_file`, `stale_entry`, `malformed_entry` gating; `unmapped_file`, `unresolved_reference` warn).
   - Accepts `manifest_findings=()` (populated by `mapping_purpose_over_repo` from `bootstrap.manifest_findings()` and also validated if raw `MAPPING` rows are passed); emits each malformed/unknown-class finding as a gate-class `malformed_entry` finding.
   - Updates internal unpacks to read `(src, dst, ref, *_cls)` so both 3-tuple synthetic test fixtures and 4-tuple `MappingEntry` objects work cleanly (or updates synthetic fixtures alongside `LLR-276` — D1).
3. **The commit check (`trace_text.py` + `row_text_gate.py`):** Reads `boundary_destinations` and `manifest_findings` through `parse_mapping` (over the commit tree's `bootstrap_manifest.py` literal via `ast.literal_eval` when present in that tree, falling back to the running kit's `MAPPING` when absent — never executing untrusted code). Any `manifest_findings` entry fails the commit check AND treats that entry as non-boundary.
4. **Tests updated for 4-tuple `MappingEntry`:** `tests/test_mapping_purpose.py`, `tests/test_architecture_decomposition_rubric.py`, `tests/test_guardrails_payload.py`, `tests/test_kit_path_invariant.py` (switch `_mapping_sources` from a 2/3-tuple regex to `bootstrap_manifest.mapping_entries()` or AST literal parse).

### 1.4 Classification of all 222 `MAPPING` entries

| Category | Count | `boundary`? | Entries (by destination) |
|---|---:|:---:|---|
| Registries | 13 | **Yes** | `docs/requirements/{open-items,stakeholder-needs,system-requirements,low-level-requirements,interfaces,external,assumptions,components,hats}.toml`, `docs/requirements/{performance-budgets,procurement,assets}.csv`, `docs/test/test-cases.toml` |
| Configuration & CI | 8 | **Yes** | `docs/process.toml`, `docs/agents.toml`, `docs/orphans-allow`, `docs/stack.ini`, `pytest.ini`, `.gitignore`, `.gitattributes`, `.github/workflows/check.yml` |
| State templates | 2 | **Yes** | `docs/stage`, `docs/id-watermark` |
| Prompt templates & questions | 19 | **Yes** | `prompts/README.md`, `prompts/*.template.md` (17), `prompts/spine-questions.md` |
| Rubric templates | 3 | **Yes** | `docs/rubrics/README.md`, `docs/rubrics/rubric-000.md`, `docs/rubrics/architecture-decomposition.md` |
| Doc & example templates | 17 | **Yes** | `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `README.md`, `OPERATOR_SCRATCHPAD.md`, `docs/status.md`, `docs/archive/last_accepted/README.md`, `docs/log.md`, `docs/plan.md`, `docs/runtime-flows.md`, `docs/interfaces.md`, `docs/work/queued/WI-000-example.md`, `docs/decisions/run-000-example.toml`, `docs/work/README.md`, `docs/specs/README.md`, `docs/specs/WI-000.md`, `docs/knowledge/README.md` |
| Root launchers | 6 | **Yes** | `run.{cmd,sh,command}`, `agent-resume.{cmd,sh,command}` |
| Onboarding & dev-setup launcher templates | 7 | **Yes** | `scripts/onboard.{sh,command,cmd}`, `scripts/dev-setup.{sh,ps1,command,cmd}` *(all ship from `*.template.*`)* |
| Process documentation | 3 | **Yes** *(D1)* | `docs/process.md`, `docs/process-options.md`, `docs/glossary.md` *(note: `provenance_findings` continues forbidding `process.md` / `process-options.md` in LLR/TC)* |
| Python scripts & `kitlib`/`rendering` | 136 | **No** | `scripts/*.py`, `scripts/kitlib/*.py`, `scripts/rendering/*.py` |
| Shell implementation scripts | 4 | **No** | `scripts/setup.{sh,ps1}`, `scripts/check.{sh,ps1}` |
| Git hooks & hook probe | 4 | **No** *(D1)* | `.githooks/{pre-commit,commit-msg,pre-push,kit-python.sh}` *(executable hook code, not boundary templates; avoids false positives on "pre-commit hook" / "pre-push hook" in SRs)* |
| **Total** | **222** | **78 yes / 144 no** | |

---

## 2. The commit check (Done-when 2)

### 2.1 Module split (pure core + thin git/CLI shell)

- **Pure core in `project-trajectory/scripts/trace_text.py`** (CMP-006; 518 -> ~690 SLOC, under the 1,000 threshold; stays 100% pure — zero I/O, zero git, zero filesystem):
  - `NO_CODE_COLS`: exact scanned text cells per tier (closed table):
    - `SN` (`id`): `("need", "why", "acceptance")` — `source` excluded (pointer column, LLR-217).
    - `SR` (`SR-ID`): `("Title", "Requirement", "Rationale", "AcceptanceCriteria", "Coincident")`.
    - `LLR` (`LLR-ID`): `("Title", "Detail", "Rationale")`.
    - `IF` (`IF-ID`): `("Data", "Notes", "Rationale", "Coincident")`.
    - `CMP` (`CMP-ID`): `("Name", "Notes")` — `ruling` excluded (operator ruling pointer, LLR-172).
  - `no_code_tokens(text, tier, *, src_paths, src_short_paths, src_basenames, defined_names, boundary_dsts, boundary_basenames) -> Counter[(kind, token, detail)]`
  - `no_code_findings(tiers_rows, ...)` — full-tree scan (used by `trace.py`'s standing warn-only advisory and by tests verifying existing rows pass as if all text were added).
  - `added_no_code_findings(base_tiers_list, head_tiers, ...)` — per-cell multiset delta: reports `(tier, rid, col, kind, token, detail)` iff `head_counts[key] > max((base_counts[key] for base in base_tiers_list), default=0)`.
- **Thin git/index shell in `project-trajectory/scripts/row_text_gate.py`** (CMP-006; ~200 SLOC, added to `kitlib/bootstrap_manifest.MAPPING` as non-boundary code; D5):
  - `staged_no_code_lines(root) -> list[str]` — judges the index against `HEAD` (and `MERGE_HEAD` during a merge).
  - `commit_no_code_lines(root, rev) -> list[str]` — judges commit `rev` against every parent of its commit object (root commit -> `[]`).
  - `working_tree_no_code_lines(root) -> list[str]` — runs `no_code_findings` over the working tree for `trace.py`'s standing warn-only advisory.
  - CLI `--staged [--root DIR]` — exit 1 printing `FAIL row-text-no-code  <line>` per refusal, or exit 0 printing `ok`.
- **Shared AST defined-name reader (`gen_arch_map.py`):**
  - Extract pure `defined_names_from_texts(texts) -> frozenset[str]` (taking an iterable of Python source strings and running the exact `FunctionDef`/`AsyncFunctionDef`/`ClassDef` + `_top_level_targets` walk).
  - `gen_arch_map.defined_names(src_roots)` calls `defined_names_from_texts` over disk files (preserving WI-1025's exact behaviour and signature).
  - `row_text_gate.py` calls `defined_names_from_texts` over the commit tree's `.py` blobs read via one `git cat-file --batch` call (sharing `kitlib.git`'s batch blob reader; if `cat_file_batch` is lifted to `kitlib/git.py`, `contract_home.py` can share it too or stay untouched to keep diff minimal).
  - Result: **one home** for the AST defined-name reader across WI-1025 and WI-1028.

### 2.2 Where it runs

1. **Pre-commit hook (`project-trajectory/hooks/pre-commit` + `check.py`):**
   - New built-in step **`row-text-no-code`** in `check.py` `BUILTIN_STEP_NAMES` at `STAGE_NEEDS`, group `"process"` (NOT in `_TRUNK_FRESHNESS_STEPS`), invoking `[sys.executable, str(_SCRIPTS / "row_text_gate.py"), "--staged"]` (zero new Python imports in `check.py`).
   - Added to `hooks/pre-commit`'s batched `--run-steps ...,contract-handover,row-text-no-code,...` line.
   - Fast path: reads `git diff --cached --name-only <base>`. If no changed path touches any of the 5 registry carriers (`stakeholder-needs.{toml,md}`, `system-requirements.{toml,csv}`, `low-level-requirements.{toml,csv}`, `interfaces.{toml,csv}`, `components.{toml,csv}`) or `kitlib/bootstrap_manifest.py`, exits 0 immediately in one `git diff` call.
2. **Merge slot (`text_then_act.LANE_COMMIT_RIDERS`):**
   - Add `commit_no_code_lines(root, rev)` (deferred import of `row_text_gate`, mirroring `commit_handover_lines`) to `text_then_act.LANE_COMMIT_RIDERS`, so every lane commit is judged at the merge slot and `--no-verify` commits cannot bypass it.
3. **Standing whole-tree warn-only advisory (`trace.py`):**
   - `trace.py` calls `row_text_gate.working_tree_no_code_lines(root)` (when `root` is given) into a new warn-only pipe `no_code_advis`: never joins `--strict`'s exit code, console prints up to 10 lines + `... +N more` count, `docs/test/report.md` lists every finding.
   - Existing `sr_artifact_advisories` and `sn_artifact_advisories` remain in `trace_text.py` (preserving `sr_artifact_advisories`'s unique shared-artifact census and existing unit tests in `test_trace_rules.py`), with their obsolete `"move the concrete name to AcceptanceCriteria as current-carrier evidence"` message text updated to `"move carrier identity to an Implements: tag in code or a TC Evidence cell"` (verified not to conflict with any test).

### 2.3 Exact closed token classes and admitted text

For any non-`-000` row in SN, SR, LLR, IF, CMP:

- **Class (a) — non-boundary file under `[paths] src` (refused in SN, SR, LLR, IF, CMP):**
  - Universe: every file `p` under `[paths] src` in the judged tree (skipping dot-segments and `__pycache__`) whose kit-relative source path is NOT in `boundary_sources` (e.g., `run.template.*`, `agent-resume.template.*`, `onboard.template.*`, `dev-setup.template.*` map to boundary files and are excluded from class (a)).
  - Path tokens (`(?<![A-Za-z0-9_./-])([A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*)(?![A-Za-z0-9_./-])`, trailing sentence `.` stripped):
    - If token contains `/`: matches iff token equals the file's full repository path (`project-trajectory/scripts/trace.py`), kit-relative path (`scripts/trace.py`), or src-relative path (`kitlib/spine.py`).
    - If token has no `/`: matches iff token equals the file's basename with suffix (contains `.`), excluding `README.md` (which is a boundary doc basename, not a code file; `project-trajectory/scripts/README.md` still matches by full/short path).
- **Class (b) — AST-defined name written as code (refused in SN, SR, LLR, IF, CMP):**
  - Universe: `defined_names` from `.py` files under `[paths] src` in the judged tree (module/class `def`, `async def`, `class`, and module-level assigned bare names). Empty when `[arch-map] mode = files` or `[paths] src` is absent.
  - A token matches class (b) iff its name is in `defined_names` AND it is written in one of the four code shapes:
    1. **Inside backticks** (D3): if the trimmed backticked span is a single Python identifier (`^[A-Za-z_][A-Za-z0-9_]*$`) or a dotted Python identifier (`^[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)+$`), every identifier segment in `defined_names` matches; otherwise (multi-token backticked phrases such as CLI commands, trailer grammars, or stdout templates), an identifier inside the span matches only if it is not adjacent to `-`, `/`, `<`, `>` AND carries shape 2, 3, or 4 (`_`, mixed-case internal capital, or `(`).
    2. **Containing `_`** (unbackticked identifier `[A-Za-z_][A-Za-z0-9_]*` containing `_`).
    3. **With an internal capital** (D2): unbackticked mixed-case identifier containing at least one lowercase letter and at least one uppercase letter after index 0 (`any(c.islower() for c in n) and any(c.isupper() for c in n[1:])`). Bare single-word ALL-CAPS prose words (`DERIVED`, `ACCEPTED`, `PASS`, `REVIEW`, `CSS`) do not match unless backticked (`` `MAPPING` ``) or containing `_` (`REF_COLS`).
    4. **Followed by `(`**: unbackticked identifier immediately followed by `(`.
- **Class (c) — boundary file destination path or basename (refused in SN, SR, IF, CMP; ADMITTED in LLR and TC):**
  - Universe: `boundary_destinations` from `kitlib/bootstrap_manifest.parse_mapping()`.
  - Path tokens:
    - If token contains `/`: matches iff token equals a destination path in `boundary_destinations` (e.g., `docs/stack.ini`, `docs/stage`, `docs/requirements/interfaces.toml`). Does NOT strip unrelated paths like `docs/plans/.../README.md` to `README.md`.
    - If token has no `/`: matches iff token equals a boundary destination's basename containing `.` or `-` (D4: catches `stack.ini`, `interfaces.toml`, `run.cmd`, `.gitignore`, `.gitattributes`, `id-watermark`, `orphans-allow`, `README.md`, while never false-matching bare English `stage` for `docs/stage`).
- **Admitted text (closed default):** Every token outside classes (a), (b), (c) — including bare single lowercase words, bare ALL-CAPS emphasis words, boundary files in LLR rows, CLI flags (`--strict`), trailer templates, registry ids (`SR-157`, `IF-022`, `CMP-006`), and plain-word descriptions of mechanism — is admitted by the mechanical check and left to layer 3 judgement. Bounded to supported workflows and kit routes under `PROCESS.md` §6.

### 2.4 Messages, severity, opt-outs, and failure handling

- **Commit-check refusal message (severity FAIL, exit 1):**
  - `<tree>: <TIER> <RID> <CELL> adds <class-label> <token!r> (<detail>) — state the obligation in contract voice without naming code (or, for SN/SR/IF/CMP, any file)`
  - Manifest error: `<tree>: bootstrap_manifest <dst>: <detail>`
  - Unreadable git/registry error (fail closed): `<tree>: cannot read <what>; row-text no-code check was not completed`
- **Standing advisory message in `trace.py` (severity WARN advisory, exit 0 always):**
  - `<TIER> <RID> <CELL> names <class-label> <token!r> (<detail>) — rewrite to contract voice without naming code (warn-only advisory)`
- **Opt-outs (both commit check and standing advisory, read from the judged tree's `docs/process.toml` / legacy file on commit check, working tree on standing advisory):**
  - `[checks] interfaces_check = false` stands down the **IF** tier alone (unreadable/malformed `process.toml` fails closed as enabled).
  - `[checks] components_check = false` stands down the **CMP** tier alone.
  - **SN, SR, LLR** have no opt-out (vacuous when their registry is absent or holds only `-000` rows).
  - `[arch-map] mode = files` skips class (b) (Python AST `defined_names`) while still running class (a) and class (c).
  - Absent `[paths] src` directory skips class (a) and class (b) while still running class (c).
  - Outside git, pre-initial-commit index (no `HEAD`), or root commit (no parents): commit check judges nothing (exit 0).
  - Failed `git diff`, failed `git cat-file --batch`, or unparseable commit-side registry: **fail closed** with a refusal line naming the failed read. (Unparseable parent-side registry reads as empty base for that tier, so every offending token in the commit side is judged as added rather than failing open.)

---

## 3. The migration (Done-when 3)

### 3.1 Rewrite method (obligation-preserving contract voice)

Every refused row (8 SRs, 123 LLRs, 39 IFs, 4 CMPs) is rewritten in place under the amended recipe:
1. **Sentence-by-sentence clause inventory:** Before editing an accepted row, split its accepted text into clauses (one row per clause in the slice record `docs/plans/WI-1028/slice-N.md`).
2. **Code-name replacement table (meaning preserved, never deleted):**
   - *Function / method name* (`mapping_purpose_findings`, `staged_snapshot_findings`, `resolve_import`) -> the operation/contract role ("the mapping-purpose checker", "the staged acceptance-snapshot check", "module import resolution").
   - *Module / script filename* (`check.py`, `bootstrap.py`, `kitlib/spine.py`, `derive_stage.py`) -> its functional role ("the gate harness", "the bootstrapper", "the shared spine vocabulary", "the stage-derivation checker").
   - *Constant / vocabulary table* (`MAPPING`, `FORM_VALUES`, `MAPPING_FINDING_POLICY`, `STATUS_FILL`, `REF_COLS`) -> the declared set/table ("the shipped-file inventory", "the closed requirement-form set", "the mapping-purpose severity policy", "the status-fill palette", "the reference-column table").
   - *Exception / class name* (`BlackoutRefused`, `PromptError`, `PhaseScope`, `ClaudeAdapter`) -> the refusal/outcome/role ("blackout-refused", "a prompt-render refusal", "a phase scope", "the Claude runner adapter").
   - *Config/JSON key colliding with a defined name* (`decision_recording`, `keep_nondependent`, `cli_version`, `governing_hash`) -> prose name of the setting/field ("the decision-recording dial", "the non-dependent continuation setting", "the runner's CLI version", "the governing-record hash").
   - *Boundary file named in SR/IF/CMP* (`docs/stack.ini`, `docs/stage`, `docs/agents.toml`, `interfaces.toml`) -> artifact class ("the declared stack profile", "the derived stage record", "the model registry", "the interface registry"). Boundary files in LLRs may stay (e.g., `docs/requirements/components.toml`, `docs/declared-absences`, `docs/kernel-modules-allow`).
3. **Pre-sitting three-row-rules audit (cost control):** F-4 and F-5 proved that touching any cell of an accepted row puts its **entire** text before the adjudicator under all three row rules:
   - *Rule 1 (no code names):* verify zero mechanical hits AND manually scrub residual bare module stems (e.g., `check_privacy`, `bootstrap`), bare ALL-CAPS code constants (`MAPPING`), test paths (`tests/test_*.py`), and provenance frames (`docs/plans/...`, `review 017`) in every touched row.
   - *Rule 2 (one obligation per row, every clause tested):* for every touched accepted LLR, check its clauses against the tests its verifying TC names (in `slice-N.md`). Unlike F-5, F-8 adds no new behaviour from contract bodies, so existing accepted clauses are already tested unless a legacy row carried stale/undriven prose; where an undriven or stale clause surfaces, either add a characterization test (if live and trivial), leave the row for WI-1018 (if already a WI-1018 stale-meaning case — scrub code names only), or flag it under Done-when 4 if the design no longer fits.
   - *Rule 3 (child must not exceed or contradict parent):* verify each touched LLR against its parent SR before committing the slice.
4. **Verification:** Before each slice commit, run the mechanical no-code scan over every touched row (must report 0 hits), verify `trace.py --strict` and `check_trajectory.py --strict` exit 0, and verify `docs/ratify/CURRENT.md` lists only the intended slice rows.

### 3.2 Handling `CMP` member-file `notes`

`CMP-006`, `CMP-007`, `CMP-008`, and `CMP-009` all list member filenames/stems in `notes`, which `Component:` headers (WI-1021) and `components.derived.toml` made a second home. All four `notes` cells are rewritten in Slice 2 to state each component's architectural responsibility, kernel/seam boundary rules (naming `IF-###` and `CMP-###` ids only), and that file membership is derived from `Component:` headers. Because `components.toml` is an off-spine registry at `DevStg-Arch` (released rung), its four amended rows do not enter spine adjudication sittings; after review and merge of Slice 2 they are re-anchored with `intake.py snapshot --reaccepts CMP-006,CMP-007,CMP-008,CMP-009`.

### 3.3 Worked sample (18 rows across SR, LLR, IF, CMP)

Every AFTER text below was verified mechanically by `D:/rt1028/verify_rewrites.py` to produce **0 hits** under classes (a), (b), and (c) and zero forbidden code names.

| # | Row (Cell) | Removed tokens | Contract-voice rewrite (AFTER) & sentence-level clause accounting |
|---|---|---|---|
| 1 | **SR-036** (`rationale`) | `bootstrap.py`, `docs/kit-version`, `--force` | "Realizes SN-001 and SN-007 — picking up kit updates is a deliberate diff-and-merge, not a mechanical operation: the bootstrapper supplies the recorded kit-version stamp and force overwrite (SR-011), while the operator makes the overwrite-versus-preserve call, aided by the downstream-resync skill." *All 3 clauses kept: deliberate diff-and-merge; stamp+force from bootstrapper (SR-011); operator decision via downstream-resync.* |
| 2 | **SR-046** (`rationale`) | `docs/stack.ini` | "Realizes SN-001 — the evaluator's rungs make running the product never depend on recalling a command, and the capability set is declared once in the stack profile rather than hard-wired and duplicated across the platform launchers. One obligation, not a menu specification: the row states the single capability-level decision — every declared capability is reachable, the same way, from one declaration, by three kinds of caller — while numbering, listing format, declaration grammar, fallback text and exit handling belong to its design decomposition and acceptance criteria." *All 3 clauses kept: single declaration in stack profile; one capability-level obligation; menu details in LLR/AC.* |
| 3 | **SR-166** (`rationale`) | `bootstrap.py`, `MAPPING`, `tests/test_bootstrap.py`, `tests/test_dogfood_sync.py` | "Realizes SN-001 (an adopting team gets a working, gated, requirement-traced process without hand-building the tooling, which presupposes that what arrives is whole) and SN-007 (the kit is held to the standard it ships). The observable is B-05's own artifact-shaped property: the package exists, is complete, and is consumable at the manifest it declares. The automated bootstrap and self-application sync suites verify that a fresh scaffold contains every declared manifest destination and that this repository's own instance matches the structure of the template it ships. Deliberately distinct from its two neighbours: SR-163 asks why each shipped file exists (SN-038, purpose coverage), SR-010 asks whether the generated scaffold passes, and this row asks whether what was promised arrives where it was promised. Manifest presence — a named source the package does not carry, and a shipped file the manifest does not name — belongs solely to SR-163 under its warn-versus-gate policy." *All 5 clauses kept: SN-001/007 tie; B-05 completeness; test verification without naming test files; distinction from SR-163/SR-010; narrow boundary excluding manifest presence.* |
| 4 | **SR-181** (`rationale`, `acceptance_criteria`) | `derive_stage.phase_rule_findings`, `docs/stage`, `docs/gate`, `docs/plans/...`, `derive_stage.py`, `--strict` | *Rationale:* "Realizes SN-004: an edit that regresses the spine's derived readiness without opening a new phase is a gate advanced past what the tree actually shows, the false pass SN-008 exists to refuse. Phase stays a pure function of the registries rather than a stored counter: the decrease rule checks the row tags themselves, and the derived stage record publishes the resulting phase. The one exemption is deliberately narrow: only the single-rung transition from low-level requirements back to architecture is within-phase decomposition rework, preventing deep decomposition from inflating the phase counter without masking genuine scope regressions." *AC:* "A stage-affecting row edit that drops the effective stage and carries a Phase tag equal to the phase the settled work already stood in is a finding naming the row and the cause; a decrease landing exactly on the DevStg-LLReqs to DevStg-Arch transition is exempt and produces no finding; a frame row with no Phase cell that causes a decrease is reported with the decrease and its cause rather than demanding a cell it cannot carry; the rule degrades silently when no prior committed state is available to compare against; the check is warn-tier, reported by the stage-derivation checker and not wired into a strict exit failure." *All 5 AC clauses kept identically; historical mis-trace changelog dropped from rationale while keeping SN-004/008 argument, pure-function choice, and narrow exemption.* |
| 5 | **LLR-003** (`detail`) | `phase_num`, `--no-placeholders`, `--strict-schema`, `--phase/--accept` | "Scans real (non-placeholder) rows across the stakeholder-need, requirement, design and test-case registries for leftover -000 examples under the no-placeholders gate, and validates required fields and closed vocabularies (including verification method and test tier) under the strict-schema gate. Once any spine row carries a phase number (digit-parse arming), any non-Draft requirement, design or test-case row whose Phase cell is not a full-cell bare integer is a strict-schema finding (vacuous until armed), while digit extraction remains available for grandfathered phase parsing so prefixed labels cannot silently disarm literal phase filters." *All 4 clauses kept: -000 scan across 4 tiers; required-field + closed-vocab validation; armed bare-integer phase rule; grandfathered digit extraction.* |
| 6 | **LLR-043** (`detail`) | `gen_skills_index.check_agent_sync`, `check.py`, `bootstrap.sync_agent_skills`, `--check-agents`, `--sync` | "The per-agent skill sync checker byte-compares each agent skill copy (.claude, .gemini and .agents skill directories) against the neutral shipped skill source under project-trajectory/skills/; a diverged copy is a failure finding with a one-command fix, an orphan copy with no neutral source is a non-failing warning, and a neutral skill omitted from a subset directory is no finding. Vacuous when no neutral source or per-agent directory is present; wired into the harness skills-sync step and the pre-commit floor (a no-op in scaffolds without the kit-only generator). The sync command force-refreshes only the per-agent skill subtrees from the neutral source." *All 5 clauses kept: byte-compare; diverged/orphan/omitted outcomes; vacuity; floor wiring; scoped force-refresh.* |
| 7 | **LLR-067** (`detail`) | `gen_arch_map.scan_inventory` | Keeps every clause verbatim except final sentence becomes: "The module inventory joined against is scanned live from the declared source tree, never parsed back out of a committed map, so the join cannot read a stale inventory." *(Re-measure after F-6 merges.)* |
| 8 | **LLR-102** (`detail`, `rationale`) | `STATUS_FILL`, `TIER_FILL`, `OKF_TYPE_FILL`, `SW_NODE_FILL`, `PHASE_ACCENTS`, `CSS` | *Detail:* "The mechanized core of dashboard uniformity anchor U5 (docs/rubrics/dashboard-uniformity.md): no hex colour value is reused across the five declared palettes (status fill, tier fill, knowledge-type fill, software-node fill and phase accents) for an unrelated concept — the intentional tier-fill to knowledge-type-fill SN/SR/LLR/TC mirror is the sole exception, asserted as a bijection rather than a set match; no phase-accent entry equals the stylesheet focus-accent colour token; and the phase-accent palette clears a pairwise (not merely adjacent) perceptual colour-distance (deltaE) floor of 15. Scope is hex-identity and deltaE across these five declared palettes; near-duplicate residue across vocabularies belongs to LLR-109." *Rationale:* "One hex value carrying two concepts makes the legend a lie in both directions, and a phase sharing the focus-accent token makes that phase's focus and hover ring invisible. Comparing only adjacent entries was rejected: a palette is read as a whole, so any two colliding entries collide wherever they sit." *All 5 clauses kept: 5 palettes; bijection exception; focus-accent non-collision; pairwise deltaE ≥ 15; boundary with LLR-109.* |
| 9 | **LLR-134** (`detail`) | `form_findings`, `exit_code`, `--strict` | "The requirement-form checker applies six rules — one obligation per requirement, no non-obligation modal, no actorless passive, no unfalsifiable term, no open-ended clause, and no obligation keyword in a design-row detail — skipping Drafted rows, and joins the strict failure set. The negative set holds: a Drafted row, a zero-obligation row, a project's own declared alternate obligation keyword, and a multi-clause acceptance criteria cell are not findings." *All 6 rules + 4 negative cases + strict failure preserved identically.* |
| 10 | **LLR-172** (`detail`, `rationale`) | `trajectory_arch.component_findings`, `check_trajectory.py`, `derivation_record_findings`, `--strict` | *Detail:* "Extends the component conformance pass — the single reader of docs/requirements/components.toml — with the derivation-record rules SR-165 states. Each live component row either holds the derivation record (candidates, objective, constraints, a score per candidate, the selected partition and the operator ruling) or cites, through its derivation field, the one live component row that holds it. An absent record, a missing element (one finding naming the row and element) and a malformed cell are each reported, and a finding against a held record is reported once on the holding row naming its citers. Two derived checks run only on a complete, well-formed record: (1) ranking recomputation — feasible candidates rank above infeasible ones and then by score in the objective's direction, with any contradicted order reported; (2) override honesty — a selection not ranked first by the recomputed scores is a finding unless an override names that choice, and an override where the selection already ranks first is also a finding. Findings warn on a plain run and fail on a strict run; the components-check opt-out turns the pass off. Vacuous on a project declaring no components and on example -000 rows. CMP-006 holds this repository's record and CMP-007 to CMP-009 cite it." *Rationale:* rewritten to name "the single component conformance reader" and `docs/requirements/components.toml` (boundary file, allowed at LLR). *Closes WI-1018 B9's LLR half; every clause preserved.* |
| 11 | **LLR-224** (`detail`) | `kitlib/spine.py`, `FORM_VALUES`, `assumption_rules.sr_form_findings(srs)` | "The shared spine vocabulary declares the closed three-value requirement form set (interface, assumption, cross-cutting), and the requirement tier carries the corresponding form cell (shipped on the SR-000 template row). The requirement-form check reports any value outside that closed set as an always-on integrity failure naming the row, and reports a requirement with no form as an advisory naming it. Vacuous when the assumptions registry holds no real assumption row, so a project that does not adopt the assumption tier is never asked for a form." *All 4 clauses kept: 3-value set; SR-000 shipping; invalid->integrity / missing->advisory; vacuity without real assumptions.* |
| 12 | **LLR-317** (`detail`) | `act`, `BlackoutRefused`, `through_blackout` | "The shared session-service launch boundary evaluates the blackout policy before building, accounting, recording or launching any model call. During an active blackout window it admits only an adjudication call carrying a work item whose primary-checkout claim is active; every other call refuses as blackout-refused and releases any retained lease. The blackout waiter pauses until the refusal's window ends and then retries the caller's attempt." *All 3 clauses kept: pre-launch check; active-claim adjudication exception + refusal + lease release; wait-and-retry.* |
| 13 | **IF-022** (`notes`) | `docs/stack.ini`, 8 bare script stems | "Published contract, not a single consumer: multiple kit components read the declared stack profile directly, and every downstream adopter authors their own copy — naming one reader would misstate the file's role. Ties to B-05 as the template's own delivered toolchain-profile format." |
| 14 | **IF-024** (`notes`) | `gen_trajectory`, `main()`, `docs/stage`, `traj_parse` | "Published contract, not a single consumer: shares its reader population with IF-023, IF-054 and IF-079 — the work-item registry is read directly by the trajectory dashboard and multiple other kit components (unlike the derived stage read delegated through IF-052), and every downstream adopter authors their own work items. Ties to B-05 as the template's own delivered work-item format." |
| 15 | **IF-075** (`rationale`) | `reaccept_lines` | "Separated from line formatting so one shared acceptance-model derivation serves every consumer instead of duplicating baseline comparison across components. The cross-component call from CMP-009 to CMP-006 is declared here: the model belongs with the registries it reads, and rendering belongs with the generators." |
| 16 | **IF-175** (`notes`) | `work_tip`, `governing_rev`, `governing_identity`, `from kitlib.verdict import declared_phases`, `latest_phase_verdicts`, `format_scope`, `gating_span`, `filing_refusal`, `score_reviews`, `agent_loop`, `dispatch` | Rewritten to contract voice preserving every seam guarantee: single definition of tree identity/verdicts/owed phases; two peel shapes (tip-only for destructive reset vs read-only walk through disposable commits, class list owned by LLR-207); binding consistency across round files and trailers; grammar-only rollup consumer and phase-span-only scorer/loop consumers; off-git absence defaulting fail-closed; full/narrow/final scope formatting, gating-span admission rules, and shared invalid-evidence refusal. *(Verified 0 hits in `verify_rewrites.py`.)* |
| 17 | **CMP-006** (`notes`) | 12 `.py` paths/basenames + 10 bare module stems + `docs/kernel-modules-allow` | "Owns the requirement and architecture registries, their carriers, traceability and conformance checks, stage derivation, acceptance-record comparison, architecture-map generation and shared spine-kernel primitives. Shared-kernel utilities consumed across components stay owned here without cross-component seam rows (declared on the shared-kernel allowlist); non-kernel shared seams owned here cross to CMP-007 and CMP-008 through declared call interfaces (IF-314, IF-315), while CMP-008's station and verdict primitives cross to CMP-009 through IF-093 and IF-175. File membership is derived from Component headers." |
| 18 | **CMP-007** (`notes`) | `check`, `check_privacy`, `subagent_gate`, `check_*`, `pre-commit/pre-push` | "Owns the verification gatekeeper surface: the gate harness, commit and push hooks, privacy and secrets floor, subagent gate, and all standing documentation, reference, figure, budget, complexity, readability, vocabulary, need-form, test-first and assumption checks. File membership is derived from Component headers." |

### 3.4 Counts and cost estimate

- **Rows rewritten in place:** **8 SRs** + **123 LLRs** (incl. S5's `LLR-133`, `LLR-203`, `LLR-276`; 122 if `LLR-159` joins Done-when 4) + **39 IFs** (`IF-247`'s contract body + 38 `notes`/`rationale`) + **4 CMPs** = **174 existing rows**, plus **2 new LLRs (`LLR-601`, `LLR-602`)** and **3 new TCs (`TC-716`, `TC-717`, `TC-718`)** = **179 rows touched total**.
- **Rows owing spine adjudication:** **136 spine rows** (8 SRs + 123 amended LLRs + 2 new LLRs + 3 new TCs; plus any TC amended during pre-sitting clause-to-test audits). High-cost legacy LLRs (>2,500 chars, 20 rows, led by `LLR-210` [4,835], `LLR-153` [4,783], `LLR-208` [4,753], `LLR-197` [4,373], `LLR-203` [4,363]) are spread evenly across Slices 1, 3, and 5 so no sitting gets overloaded.
- **Sitting brief cost calibration:** F-5's sittings ran 39K–277K chars (seventeenth sitting WI-1095: 72 amended rows -> 192K chars = 2.67K/row; twenty-first sitting WI-1101: 15 rows incl. first-acceptance chains -> 251K). Using the conservative formula `2 × raw_text_chars + 600 × rows + 25,000` gives ~3,700 chars per amended LLR (matching the brief's ~3.5K/row rule of thumb).

---

## 4. Slicing

Five slices on `maint/wi-1028`, each merged to trunk and adjudicated before the next begins, with its own record `docs/plans/WI-1028/slice-N.md`. The spec stays in `docs/work/queued/` until Slice 5 closes it (F-5's D8 precedent). The commit check lands in **Slice 1** active immediately for **added tokens** (refusal) and **warn-only** in `trace.py` for existing text, so trunk stays green throughout Slices 1–4 while the standing advisory count burns down to 0 by Slice 5.

| Slice | Scope | Spine rows to sitting | Est. brief size | Notes |
|---|---|---:|---:|---|
| **1. Mechanism, S5, Layer 3 & recipe** | `boundary` class (78/222 entries) + `parse_mapping`/`manifest_findings` + `gen_arch_map` `malformed_entry` gate + shared `defined_names_from_texts`; `trace_text` pure check + `row_text_gate` hook step (`row-text-no-code`), merge-slot rider, standing warn-only advisory in `trace.py`; recipe amendment + Layer 3 text (`spine-questions.md`, `spine-authoring/SKILL.md`); red-before tests; S5 rows (`LLR-133`, `LLR-203`, `LLR-276` amended; `LLR-601`, `LLR-602`, `TC-716`, `TC-717`, `TC-718` `Drafted`); first RESYNC entry. | 8 *(3 amend + 5 first-accept)* | ~110K | Refuses added tokens from day 1; existing rows warn in `trace.py`. Re-measure `MAPPING` & F-6 rows first. |
| **2. SRs, CMPs & IFs** | All **8 SRs** (`SR-036`, `SR-046`, `SR-151`, `SR-154`, `SR-162`, `SR-166`, `SR-181`, `SR-182`); all **4 CMPs** (`CMP-006..009`, off-spine re-anchored via `intake.py snapshot --reaccepts`); all **39 IFs** (`IF-247`'s contract body in `session_keep.py` + `trace.py --regen-forms`, and 38 `notes`/`rationale`, all `Drafted` off-spine). | 8 *(8 SR amends)* | ~68K | Clears SN (0), SR (0), IF (0), CMP (0) before touching the remaining LLRs. |
| **3. LLRs — Spine, Architecture, Inventory & Checks** | **36 LLRs** under `SR-006`, `SR-049`, `SR-138`–`SR-140`, `SR-147`, `SR-149`–`SR-150`, `SR-157`–`SR-159`, `SR-161`–`SR-166`, `SR-181`–`SR-183`, `SR-226`: `LLR-003`, `049`, `067`, `097`, `134`, `135`, `141`, `147`, `156`, `169`, `170`, `172`, `179`, `181`, `184`, `185`, `187`, `194`, `195`, `197`, `201`, `202`, `204`, `206`, `209`, `260`, `272`, `275`, `277`, `287`, `302`, `373`, `374`, `382`, `383`, `387`. | 36 *(LLR amends)* | ~182K | Includes `LLR-172` (WI-1018 B9 LLR half) and `LLR-067`/`374` (re-measured after F-6). |
| **4. LLRs — Frame, Assumptions, Dashboard & Launchers** | **37 LLRs** under `SR-052`–`SR-054`, `SR-112`, `SR-160`, `SR-168`–`SR-169`, `SR-187`–`SR-198`, `SR-204`, `SR-213`: `LLR-043`, `051`, `057`, `086`, `099`, `101`, `102`, `105`, `109`, `110`, `113`, `116`, `119`, `120`, `193`, `200`, `211`, `212`, `214`–`218`, `220`–`222`, `224`–`232`, `241`, `251`. | 37 *(LLR amends)* | ~120K | Shortest rows (avg 989 chars); cleanly groups all dashboard + assumption-tier rows. |
| **5. LLRs — Autonomy, Lanes, Sessions & Decisions + Close** | **47 LLRs** (46 if `LLR-159` joins Done-when 4) under `SR-026`, `SR-040`, `SR-144`, `SR-146`, `SR-148`, `SR-154`–`SR-156`, `SR-170`–`SR-172`, `SR-174`–`SR-178`, `SR-209`, `SR-220`, `SR-222`, `SR-225`, `SR-234`, `SR-237`: `LLR-037`, `045`, `060`, `061`, `132`, `138`, `143`, `144`, `149`, `150`, `152`–`154`, `159`, `161`, `163`, `164`, `174`–`177`, `182`, `188`, `189`, `196`, `208`, `210`, `248`, `266`–`268`, `278`, `282`, `284`, `295`, `303`, `304`, `308`, `309`, `315`, `317`–`319`, `370`, `384`–`386`. Plus whole-tree verification (0 standing no-code advisories except Done-when 4 rows left as is), final Deliverable (with WI-1018 B1–B9 disposition and Done-when 4 re-cut list), RESYNC update if needed, and spec move to `complete/`. | 47 *(LLR amends)* | ~211K | Every sitting stays ≤ 211K chars (about half the 400K ceiling). |

*(Note: After Slice 5's sitting clears and the coordinator files the Done-when 4 re-cut rows on trunk, every remaining live SN, SR, LLR, IF and CMP row has 0 standing no-code findings; once the re-cut rows retire `LLR-050`/`LLR-157`, the entire repository reads 0 standing advisories.)*

---

## 5. Re-cut rows (Done-when 4 — filed on trunk by the coordinator)

Each row below no longer fits the design, so WI-1028 leaves it untouched (or, for `SR-162`, removes only `interfaces.toml` from its rationale) and lists it in the Deliverable for the coordinator to file on trunk as its own re-cut row (D6):

1. **`LLR-050` (with `TC-050`, under `SR-049`):** Literally states *"Retired content, recorded rather than deleted... This row is kept rather than deleted so the retirement stays legible on the id that originally carried the claim; it asserts nothing live."* It predates `retire.py` (`docs/log.d/retired/`), names deleted `docs/gate` functions (`compute`, `_raw_level`, `sr_bar`/`maturity_bar`/`sn_bar`, `spine_rules.py:755-768`), and has no live obligation (`LLR-185`/`LLR-186` carry its obligation). **Action on trunk:** file a retirement row to retire `LLR-050` via `retire.py` and re-point/retire `TC-050`.
2. **`LLR-157` (with `TC-151`, under `SR-139`):** States three obsolete mechanisms: numeric stages `"stage 2"` / `"stages 2 and 3"` (replaced by the eight-rung `DevStg-*` ladder), retired status `Modified` checked first (retired 2026-08-20), and `"check.py's basis regex depends on the existing field order"` (deleted with `docs/gate`). Cannot be rewritten "keeping every obligation". **Action on trunk:** file a re-cut/retirement row to retire `LLR-157` (folding any surviving rung-ordering obligation into `LLR-184`/`LLR-186`) and update `TC-151`.
3. **`LLR-159` (with `TC-154`, under `SR-148`) — coordinator choice (D6):** Its first half (`_judgement_first` stable admission partition) is live, while its second half (`evidence_gap_census`) explicitly names the retired `Modified` status and calls itself *"structurally dead in a conformant repo"*. **Recommended:** leave `LLR-159` untouched and file a re-cut row on trunk (keeping the live admission partition, retiring the dead `Modified` evidence-gap clause); **alternative:** scrub its code names in Slice 5 keeping the text verbatim as a temporary carry until re-cut.
4. **`SR-162` (under `SN-037`) — follow-up note, NOT left unrewritten:** Its `requirement`, `acceptance_criteria`, and `rationale` all require an interface `signal` cell (`discrete`/`variable`), which `interfaces.toml` no longer carries after variant F. In Slice 2, WI-1028 removes only the forbidden filename `interfaces.toml` from `SR-162.rationale` (preserving its obligation), and the Deliverable lists `SR-162`'s retired `signal` clause for a separate trunk row.

*(Checked and confirmed NOT re-cuts: `LLR-147` keeps a live SN-coverage rung obligation driven by `TC-141`, so Slice 3 rewrites it in place dropping its dead `sn_gate`/`docs/gate` history frame; `LLR-150`, `LLR-153`, `LLR-172`, `LLR-208` are WI-1018 cases whose code names are scrubbed in place without altering their meaning.)*

---

## 6. Recipe amendment (Done-when 5) & Layer 3 text (Done-when 7)

### 6.1 Recipe amendment (`project-trajectory/skills/coordinator-cycle/references/recipes.md` §5, synced via `bootstrap.py --sync`)

Replace lines 1162–1167 with:
> - Brief the author to amend an accepted row by addition when the row still fits and carries no code names: keep the accepted cell verbatim and append the new text in contract voice. Removing code names or forbidden file names from an accepted cell is an in-place rewrite to contract voice that keeps every obligation, checked sentence by sentence against the accepted text. Where a row no longer fits the design, follow `docs/process.md` §5 (design replacement) in its own row filed on trunk rather than rewriting it inline in an unrelated lane.

*(Verified by `D:/rt1028/verify_rewrites.py` against `tests/test_prompts.py`'s `DESIGN_RULE`, `BENT_DESIGN`, `RECUT_VERBS`, and 5-word overlap pin: 0 overlaps with `PROCESS.md` §5.)*

Update two neighbouring §5 bullets so the file never contradicts itself:
- Lines 1138–1140 (stale "keep the accepted symbol"): replace with a pointer to the bullet above (*"When a code move makes an accepted cell's code reference false, rewrite the cell to contract voice keeping every obligation rather than keeping or swapping the code symbol."*).
- Lines 1172–1177 (mechanical verbatim-substring check): add one clause noting that a contract-voice rewrite removing code names is verified sentence by sentence for obligation preservation rather than verbatim substring containment.

### 6.2 Layer 3 text (`prompts/spine-questions.md` and `skills/spine-authoring/SKILL.md`)

1. **`project-trajectory/prompts/spine-questions.md` (the one shipped home composed into every sitting brief — `adjudicate-first-acceptance`, `adjudicate-amendment`, `adjudicate-combined` — via `{questions}`):**
   - In **`§0. Every row`** (right after the existing `**Name only what the row's tier may name.**` bullet, keeping `NAMING_RULE` intact for `test_every_tier_receives_the_one_naming_rule`), add one bullet:
     > - **Contract voice at every requirement tier.** Every requirement row (SN, SR, LLR) states the observable obligation — what arrives, what outcome holds and where it refuses — in contract terms that survive a refactor preserving behaviour, never narrating internal mechanism or implementation steps even in plain words. The commit check refuses added code tokens and forbidden file names; this judgement catches plain-word mechanism that passes it.
   - Add a short back-pointer (`§0's contract-voice rule`) from **`§1(e)`**, **`§2(b)`**, and **`§3`** (preserving every string pinned by `test_the_llr_questions_ask_for_contract_voice_and_name_no_trace_cell`).
   - Update **`§2(d)`** to note the commit-time no-code check and standing warn-only advisory (removing the stale instruction that a waiver licenses a new concrete artifact).
   - Regenerate `project-trajectory/prompts/CATALOG.md` if any prompt template changes (only `spine-questions.md` changes; verify with `gen_prompt_catalog.py --check`).
2. **`project-trajectory/skills/spine-authoring/SKILL.md` (synced via `bootstrap.py --sync`):**
   - Replace the obsolete lines 39–58 (`## The frame: solution-freedom is tier-relative` — which still claims *"naming design elements at LLR tier is the expected shape... LLR = solution-specific by design"*) with:
     > ## The frame: contract voice across every requirement tier
     >
     > **Every requirement tier (SN, SR, LLR) is written in contract voice:** each row states the observable obligation — inputs, outcome and refusal boundary — in words that survive a refactor preserving behaviour, never narrating code or internal mechanism. Record where a capability lives only in the trace homes (`Implements:` tags in code, `Contract IF-###:` bodies, TC `Evidence`, or stable registry ids), never in requirement text or acceptance criteria. Shipped boundary artifacts (registries, templates, configuration files and launchers) may be named at LLR and TC only; SN and SR name no file in any cell. The per-tier judging questions live once in `prompts/spine-questions.md` (§0 and §1–§3).
   - Update line 32–33's stale waiver summary (`a need or requirement cell names a concrete artifact only where its reason cell records why...`) to align with ruling 5 (`no requirement row names an implementation carrier; shipped boundary artifacts belong at LLR and TC only`).
   - Pin this in `tests/test_prompts.py` (red-before test asserting both `adjudicate-first-acceptance` and `adjudicate-amendment` rendered briefs carry §0's contract-voice rule once, and `spine-authoring/SKILL.md` no longer says `"LLR = solution-specific by design"` and points to `prompts/spine-questions.md`).

---

## 7. WI-1018's cases B1 to B9 (Done-when 6)

Verified against `docs/work/queued/WI-1018-stale-row-text-filed.md`, `docs/archive/work/complete/WI-1017-llrs-yield-to-design.md`, and `HANDOFF.md` §2:

| Case | Row(s) | Status before F-8 | What WI-1028 (F-8) does | Remaining for WI-1018 on trunk |
|---|---|---|---|---|
| **B1** | `LLR-273` (`module`) | Closed by F-3 (`WI-1023`) | Clean (0 hits); untouched | None |
| **B2** | `LLR-150` | Open (stale `"specs moved out of active/<branch>/"`) | Scrubs code names (`integrate.py`, `dispatch.py`, `lane_worktree`, `spawn_worker`, `run_worker`, `spawn_refresh`, `_launch`) in Slice 5; does not alter meaning | **Stays open** (stale meaning only) |
| **B3** | `LLR-123` (rationale) | Open (`"traincars"`) | Clean (0 code hits); untouched | **Stays open** |
| **B4** | `LLR-362` | Open (fold-maximum wording) | Clean (0 code hits); untouched | **Stays open** |
| **B5** | `LLR-118` | Closed by `WI-1010` | Clean (0 hits); untouched | None |
| **B6** | `LLR-153` | Open (labels trigger `(d)` vs `(f)`) | Scrubs code names (`next_wi_id`, `read_watermark`, `staged_spine_amendments`, `hand_back`, `context_block`, `flip_verified`, `_apply_flips`, `adjudication_action`) in Slice 5; does not alter label | **Stays open** (label `(d)` vs `(f)` only) |
| **B7** | `LLR-312` (`code_symbol`) | Closed by F-3 (`WI-1023`) | Clean (0 hits); untouched | None |
| **B8** | `LLR-208` | Excluded from WI-1018's first set (low confidence in WI-1017) | Scrubs code names (`_off_trunk_refusal`, `trunk_name`) in Slice 5 | Still excluded |
| **B9** | `LLR-172` + `TC-166` | Open (both name `trajectory_arch.component_findings`) | **Closes B9's LLR half (`LLR-172`)** in Slice 3 (`TC-166` excluded because F-8 excludes TCs) | **Narrowed to `TC-166` only** (also tracked in HANDOFF §3.8 R6) |

**Deliverable summary for Done-when 6:** WI-1028 closes **B9's LLR half (`LLR-172`)** and removes all code names from B2 (`LLR-150`), B6 (`LLR-153`), and B8 (`LLR-208`). At merge, the coordinator narrows WI-1018 on trunk to **B2 (stale meaning), B3, B4, B6 (label mismatch), and B9's TC half (`TC-166`)** (plus HANDOFF §3.8 findings 1, 19, 20).

---

## 8. The S5 rows — written in full with clause accounting

Inspection of `trace_text.py`, `low-level-requirements.toml`, `test-cases.toml`, and `tests/test_trace_rules.py` confirmed that `sr_artifact_advisories` and `sn_artifact_advisories` have **no existing LLR or TC row** (neither carries an `Implements:` tag and their unit tests in `test_trace_rules.py` carry no TC tag). Therefore S5 comprises **3 amended LLRs** (`LLR-133`, `LLR-203`, `LLR-276`), **2 new LLRs** (`LLR-601`, `LLR-602`), and **3 new TCs** (`TC-716`, `TC-717`, `TC-718`). Every cell below was verified at **0 mechanical hits** by `D:/rt1028/verify_rewrites.py` and obeys all three row rules.

### 8.1 `LLR-133` (amended; parent `SR-157`; verified by `TC-126`, unchanged)

- **Title:** `Spine stand-alone rule`
- **Detail:** `The spine provenance check flags a work-item identifier or a process-document citation across the normative text cells of the requirement, design and test-case registries, joining the strict failure set. The scanned cells are the system requirement title, requirement, rationale and acceptance criteria, the design row title, detail and rationale, and the test case method, expected outcome and parameters; pointer columns are out of scope, and each finding names the registry, row and cell. A file path, a rubric, a sibling spine identifier or a script name is not a provenance finding; code tokens and forbidden file names are governed separately by the no-code row-text rule.`
- **Rationale:** `A citation is a pointer a later reader may be unable to follow, and the row's reason travels with it: when the work item is closed and archived, the row keeps its claim and loses its justification, which is the failure this catches. Applied across the requirement, design and test-case registries rather than the system requirements alone, because the lower tiers held the largest pocket of violations.`
- **Clause accounting vs accepted text:** (1) Flags WI id or process-doc citation across SR/LLR/TC normative cells -> kept; (2) joins strict failure set -> kept; (3) exact scanned cells + pointer columns out of scope + finding names registry/row/cell -> kept; (4) non-findings (path, rubric, sibling id, script name) -> kept, with the obsolete 10-script list (`check.py`, `bootstrap.py`, ...) removed and cross-referenced to the new no-code rule (`LLR-601`/`LLR-602`). `TC-126` already has 0 code names and matches every clause verbatim.

### 8.2 `LLR-203` (amended; parent `SR-163`; verified by `TC-199` + new `TC-718`)

- **Title:** `The shipped-file inventory, its declared exclusions, its tolerant purpose reference and its boundary class`
- **Detail:** `The shipped-file inventory is the declaration SR-163 designates as the coverage universe: one entry per shipped source, the destination it lands at in a scaffold, a prose comment saying why it ships, optionally a third element naming the requirement that is the reason, and optionally a fourth element carrying the closed boundary class. Every registry, template, configuration file and launcher entry carries the boundary class, matched on its destination path; an entry with no class or an invalid one is not a boundary file, and a malformed entry or unknown class is reported as a finding by the manifest reader. The purpose-reference element is tolerant by construction — the manifest reader normalizes every valid row to source, destination, reference and file class, with an omitted reference surviving as absent — so filling it is a burn-down and no flag day is forced. Two of the parent's finding classes are this row's own arms. In the dogfood direction, the scaffold-coverage walk reports every inventory destination this repository neither carries, nor serves in place out of the kit tree, nor declares as an absence, and reports any declared exclusion whose destination has materialized unless marked as a legal lifecycle state, using docs/declared-absences as the shared recorded-exclusions carrier. In the package direction, the completeness check asks a fresh scaffold whether the copied helper package holds the kit's full module set and whether every shipped script's sibling imports are listed in the inventory. The shipped tree is walked independently of the inventory so that deleting an entry stays observable, classifying every physical file under the kit as a mapped source, a reasoned kit-only exclusion in the spaced-em-dash exclusions file, or a conditional materialization, with generated outputs inheriting their generator source's reference. The purpose reference remains mostly unfilled during the burn-down; the resolution rule, the finding classes and the warn-versus-gate policy belong to LLR-276 and the independent package walk to LLR-275.`
- **Rationale:** `Keeping one shipped-file inventory with an explicit boundary class avoids a second file list that could drift from what actually ships, and treating an omitted or invalid class as non-boundary ensures a bad edit fails closed. Naming the inventory, its exclusion carrier and its dogfood and package arms keeps this row falsifiable while leaving the independent universe walk and the four-class policy to their owning rows.`
- **Clause accounting:** Every existing clause (coverage universe, tolerant reference, dogfood missing/stale walk + `docs/declared-absences`, package completeness + sibling-import closure, independent shipped-tree walk + em-dash exclusions, burn-down status + handoff to `LLR-275`/`LLR-276`) kept; adds optional 4th `boundary` class element + Trust ruling, driven by new `TC-718`.

### 8.3 `LLR-276` (amended; parent `SR-163`; verified by `TC-204`, `TC-274` + new `TC-718`)

- **Title:** `The mapping-purpose finding classes, manifest-entry validation and the warn-versus-gate policy`
- **Detail:** `The mapping-purpose checker is pure, with environment facts injected, so the delivered inventory and a planted one are graded by the same rule. Given the independent delivery universe, it reports a physical source that is neither mapped, excluded nor conditional as a missing-file finding, and a classified source absent from the package or both mapped and excluded as a stale-entry finding; it adds generated outputs and present conditional outputs carrying their generator source's reference. Over the inventory entries, a malformed entry or an unknown file-class value (anything other than absent or boundary) is a gating malformed-entry finding; an entry with no requirement reference is an unmapped-file finding; a reference that does not resolve to a live requirement reaching a live stakeholder need is an unresolved-reference finding; a destination neither present nor declared absent is a missing-file finding; and a declared absence whose destination is present is a stale-entry finding unless its reason opens with the lifecycle marker. The declared finding policy maps missing-file, stale-entry and malformed-entry to gate, and unresolved-reference and unmapped-file to warn. The report prints one count line per class and one line per finding, failing the inventory check and exiting nonzero exactly when a gate-class finding is present.`
- **Rationale:** `A pure checker grades the delivered package and planted test scaffolds identically. Putting class severity in one policy table keeps warn-versus-gate decisions in one place: missing, stale and malformed inventory declarations are author-maintained defects that gate immediately, while unmapped and unresolved purpose references warn during burn-down so no flag day is forced.`
- **Clause accounting:** Every existing clause (pure checker, delivery universe missing/stale, generated/conditional inheritance, unmapped/unresolved/missing/stale classes, lifecycle exemption, warn-vs-gate policy table, report counts + exit nonzero on gate class) kept; adds gating `malformed-entry` class for malformed entries and unknown `file_class`, driven by new `TC-718`.

### 8.4 New rows (`LLR-601`, `LLR-602`, `TC-716`, `TC-717`, `TC-718`)

- **Parent argument:**
  - `LLR-601` and `LLR-602` sit under **`SR-157`** (*"Spine and work-registry rules fail the harness verdict"*), whose AcceptanceCriteria explicitly declares *"A rule added at one of those sites is in this row's scope by default: an unreported one is a finding against this row, not an amendment to it."* Neither exceeds `SR-157`. Splitting the commit-time refusal (`LLR-601`) from the standing warn-only advisory (`LLR-602`) follows Row Rule 2 (one obligation per row) and F-5's `LLR-582`/`LLR-583` precedent.
  - `TC-718` sits under **`SR-163`**, **`LLR-203`**, **`LLR-276`** to verify the new `boundary` class, Trust ruling, and gating `malformed-entry` class without reopening `TC-199`/`TC-204` prematurely (D7).
- **`LLR-601` (`Drafted`, `sr_refs = ["SR-157"]`, `phase = 6`, verified by `TC-716`):**
  - *Title:* `Commit-time and merge-slot refusal of added code and forbidden boundary-file tokens in requirement and architecture text`
  - *Detail:* `A commit check compares a staged index or committed tree against each parent and refuses any offending token added to a live stakeholder-need, system-requirement, design, interface or component text cell, leaving untouched inherited tokens and example rows unjudged. The scanned text cells are need, why and acceptance for stakeholder needs (never the source pointer); title, requirement, rationale, acceptance criteria and coincident for system requirements; title, detail and rationale for design rows; data, notes, rationale and coincident for interfaces; and name and notes for components (never the operator ruling pointer). A token is refused in all five tiers when it is (a) the repository path, source-relative path or basename with suffix of a non-boundary file under the declared source root, or (b) a name defined at module or class level by a function, async function or class definition, or bound by a module-level assignment, in a Python source file under the declared source root, written as code: as a backticked identifier or dotted identifier (or code-shaped identifier inside backticks), containing an underscore, carrying mixed case with an internal capital, or followed by an opening parenthesis. A boundary file's destination path or basename (from the shipped-file inventory's boundary class, matching bare basenames only when they contain a dot or hyphen) is refused when added to a stakeholder-need, system-requirement, interface or component row, and admitted in a design row. Any other text is admitted for judgement-layer review. An inventory entry with no class or an invalid class is never a boundary file, and a malformed or invalid-class manifest entry is reported as a refusal. The check runs as a built-in step in the pre-commit floor and as a merge-slot rider over each lane commit; it judges nothing outside git, before an initial commit, or on a root commit; an unreadable diff, blob or commit-side registry fails closed with a refusal naming it. The process settings interfaces-check opt-out stands down the interface tier alone, and the components-check opt-out stands down the component tier alone; files-only scan mode skips the Python AST name scan while keeping path and boundary checks, and an absent source root skips source-file and AST checks while keeping boundary checks.`
  - *Rationale:* `Refusing only added tokens prevents new code references from entering living requirement and architecture prose without forcing an unrelated commit to rewrite untouched legacy rows. Deriving the boundary set from the single shipped-file inventory and reusing the single AST defined-name reader avoids second lists that drift.`
- **`LLR-602` (`Drafted`, `sr_refs = ["SR-157"]`, `phase = 6`, verified by `TC-717`):**
  - *Title:* `Standing warn-only no-code advisory over existing requirement and architecture rows`
  - *Detail:* `The traceability check runs the same no-code token classification, boundary-file set and process opt-outs as LLR-601 across the full text of every live stakeholder-need, system-requirement, design, interface and component row in the working tree, emitting each hit as a warn-only advisory naming the tier, row, cell, token and token class. The console prints up to ten advisory lines plus a count of the rest while the report lists every finding; the advisory never joins the failure set or changes the exit code, even under strict mode.`
  - *Rationale:* `Adopting repositories carry existing rows written before the rule landed; a standing warn-only sweep surfaces the rewrite worklist without breaking their strict checks while the commit check stops new code tokens from entering.`
- **`TC-716` (`Drafted`, `verifies = ["SR-157", "LLR-601"]`, `level = "Integration"`, `tier = "Full"`, `phase = 6`):** Drives every token class (a, b across all four code shapes, c), boundary exemption in LLR vs refusal in SN/SR/IF/CMP, admitted text (bare lowercase word, bare ALL-CAPS emphasis word, non-code backticked templates, bare `stage`, pointer cells `source`/`ruling`, `-000` rows), Trust ruling (absent/invalid class treated as non-boundary and malformed entry refused), added-only rule (untouched legacy token passes, second added occurrence fails, merge commit inherits parent tokens without refusal), opt-outs (`interfaces_check = false`, `components_check = false`, `mode = files`, absent source root), off-git / no-HEAD / root commit, fail-closed git/registry read error, pre-commit hook step wiring, and merge-slot rider refusal.
- **`TC-717` (`Drafted`, `verifies = ["SR-157", "LLR-602"]`, `level = "Unit"`, `tier = "Smoke"`, `phase = 6`):** Drives the traceability check's standing warn-only no-code advisory across SN/SR/LLR/IF/CMP, verifies opt-outs (`interfaces_check`, `components_check`, `mode = files`), verifies console cut at 10 + full list in report, and asserts exit 0 even under strict mode.
- **`TC-718` (`Drafted`, `verifies = ["SR-163", "LLR-203", "LLR-276"]`, `level = "Unit"`, `tier = "Smoke"`, `phase = 6`):** Drives the inventory's `boundary` class across registries, templates, configs, and launchers, verifies non-code vs code classification on the live inventory, verifies malformed entries and unknown classes emit a gating `malformed-entry` finding and are treated as non-boundary by every consumer.

---

## 9. The RESYNC entry (Done-when 8)

Added to `project-trajectory/RESYNC_PACK.md` §4 (anchored at Slice 1's trunk base — after F-6's merge — and re-anchored if needed at landing):

> ### Requirement and architecture rows name no code: inventory `boundary` class, commit check on added tokens, and standing warn-only advisory `[since <base sha>]`
>
> **What changed.**
> - `scripts/kitlib/bootstrap_manifest.py`: each `MAPPING` entry may now carry an optional fourth element, `"boundary"`, marking registries, templates, configuration files and launchers (78 of the shipped entries). `parse_mapping` / `mapping_entries` / `manifest_findings` / `boundary_destinations` validate entries: an omitted or invalid class is never treated as a boundary file, and a malformed entry or unknown class is a gating `malformed_entry` finding in `gen_arch_map.py --mapping-purpose` and a refusal in the commit check.
> - `scripts/trace_text.py` + `scripts/row_text_gate.py` + `hooks/pre-commit` + `scripts/check.py` + `scripts/text_then_act.py`: a new pre-commit floor step (`row-text-no-code`) and merge-slot rider compare each commit against its parent(s) and refuse added tokens in SN, SR, LLR, IF and CMP text cells that name a non-boundary file under `[paths] src`, an AST-defined Python symbol written as code, or (in SN, SR, IF, CMP only) a boundary file. Existing untouched tokens are never refused at commit time. `[checks] interfaces_check = false` stands down IF; `[checks] components_check = false` stands down CMP; `[arch-map] mode = files` skips AST name scanning.
> - `scripts/trace.py`: adds a standing warn-only no-code advisory over all existing SN, SR, LLR, IF and CMP rows (never failing `--strict`), giving adopters a visible worklist until they rewrite legacy rows.
> - `prompts/spine-questions.md`, `skills/spine-authoring/SKILL.md`, `skills/coordinator-cycle/references/recipes.md`: state contract voice for every requirement tier once and allow in-place obligation-preserving contract-voice rewrites to remove code names (`PROCESS.md` §5 governs rows that no longer fit).
>
> **What to do.**
> 1. Overwrite the kit-owned scripts, hook, prompt and skills below (run `python scripts/bootstrap.py --dest . --sync` if you keep per-agent skill copies).
> 2. If you maintain custom `MAPPING` rows, add `"boundary"` as the 4th element on any custom registry, template, configuration file or launcher row; run `python scripts/gen_arch_map.py --mapping-purpose` to confirm zero `malformed_entry` findings.
> 3. Run `python scripts/trace.py` to view existing rows that warn under the standing no-code advisory; rewrite them to contract voice on your own schedule (new commits refuse only newly added code tokens).
>
> **Kit-owned files — overwrite:** `scripts/kitlib/bootstrap_manifest.py`, `scripts/bootstrap.py`, `scripts/gen_arch_map.py`, `scripts/trace_text.py`, `scripts/row_text_gate.py` *(new)*, `scripts/trace.py`, `scripts/check.py`, `scripts/text_then_act.py`, `hooks/pre-commit`, `prompts/spine-questions.md`, `skills/spine-authoring/SKILL.md`, `skills/coordinator-cycle/references/recipes.md`, `README.md`.
>
> **Project-owned files — edit:** existing requirement and architecture rows as you clear the standing warn-only advisories (no flag day).

---

## 10. Tests (red-first) and smoke-tier budget

### 10.1 Test modules and red-before cases

| Module | Tier | New / updated tests (red before implementation) |
|---|---|---|
| `tests/test_mapping_purpose.py` *(existing, Smoke)* | Smoke | Add ~6 tests (`TC-718`): valid 4-tuple `"boundary"` entry; omitted class -> non-boundary; invalid/unknown class (`"code"`, `"Boundary"`, `""`) -> `malformed_entry` gate finding AND excluded from `boundary_destinations`; malformed row (arity 1, arity 5, empty src/dst, non-string ref) -> `malformed_entry` gate finding AND skipped; live `MAPPING` has 0 `malformed_entry` findings and classifies every registry/template/config/launcher as `"boundary"` and every `.py`/hook/shell script as non-boundary. Update 3-tuple unpacks to 4-tuple `MappingEntry`. |
| `tests/test_no_code_row_text.py` *(new, Smoke — in-process pin)* | Smoke | ~18 tests (`TC-716` in-process half + `TC-717`): (a) non-boundary src full path, short path, basename with suffix refused in all 5 tiers; (b) AST defined name in all 4 shapes (single/dotted backtick, `_`, mixed-case internal capital, `(`) refused in all 5 tiers; (c) boundary file destination path & dotted/hyphenated basename refused in SN/SR/IF/CMP and admitted in LLR; admitted text (bare lowercase word, bare ALL-CAPS emphasis word, backticked CLI/trailer/stdout format strings, bare `stage`, `docs/plans/.../README.md`, `SN.source`, `CMP.ruling`, `-000` rows); Trust ruling (invalid/absent class refused in LLR, malformed manifest fails); added-only multiset delta (untouched token passes, 2nd occurrence fails, deletion passes, merge parent union passes); opt-outs (`interfaces_check`, `components_check`, `mode = files`, absent `src`); hook/check/rider wiring pin (`row-text-no-code` in `pre-commit` `--run-steps` and `check.BUILTIN_STEP_NAMES`, `commit_no_code_lines` in `text_then_act.LANE_COMMIT_RIDERS`); `trace.py` standing advisory console cut at 10 + exit 0 under `--strict`. |
| `tests/test_no_code_row_text_git.py` *(new, Full — added to `conftest.SLOW_MODULES`)* | Full | ~10 git-repo tests (`TC-716` git half): staged index against `HEAD` refusing added code token and passing untouched legacy token; merge-in-progress against `HEAD` + `MERGE_HEAD`; root commit and no-`HEAD` index unjudged; merge-slot rider refusing a lane commit that bypassed the hook; fail-closed refusal on unreadable git diff / unparseable commit-side registry; `row-text-no-code` hook step end-to-end exit 0/1; opt-outs read from commit tree's `docs/process.toml`; staged edit to `bootstrap_manifest.py` with unknown class refused. |
| `tests/test_prompts.py` *(existing, Smoke)* | Smoke | Add 2 tests: (1) `recipes.md` §5 allows in-place obligation-preserving contract-voice rewrite to remove code names and cites `docs/process.md` §5 without restating it (passes `DESIGN_RULE`/`BENT_DESIGN`/`RECUT_VERBS`/5-word overlap pin); (2) both rendered sitting briefs (`first-acceptance`, `amendment`) carry §0's contract-voice rule once and `spine-authoring/SKILL.md` states contract voice for all requirement tiers, drops `"LLR = solution-specific by design"`, and points to `prompts/spine-questions.md`. |
| `tests/test_kit_path_invariant.py`, `tests/test_architecture_decomposition_rubric.py`, `tests/test_guardrails_payload.py`, `tests/test_trace_rules.py` | Existing | Update 3-tuple `mapping_entries` unpacks / regex to 4-tuple `MappingEntry`; update `test_trace_rules.py` only if any assertion checks the obsolete `"current-carrier evidence"` string in `sr_artifact_advisories`/`sn_artifact_advisories`. |

### 10.2 Importers & whole-tree tests to run per slice

- Importers of `kitlib/bootstrap_manifest`, `bootstrap`, `gen_arch_map`, `trace_text`, `trace`, `check`, `text_then_act`: `test_mapping_purpose`, `test_mapping_purpose_cli`, `test_bootstrap`, `test_dogfood_sync`, `test_kit_path_invariant`, `test_profile`, `test_resync_pack`, `test_trace`, `test_trace_rules`, `test_trace_interfaces`, `test_contract_home`, `test_check_harness`, `test_pre_commit_hook`, `test_text_then_act`, `test_prompts`, `test_rule_sync`, `test_architecture_decomposition_rubric`, `test_guardrails_payload`.
- Whole-tree pins: `test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`, `test_dogfood_sync`, `test_stage_ladder`, `check_docs.py --root . --strict-orphans`.
- **Smoke-tier budget:** Base collects **4,238** against `max-tests = 4405` (**167 headroom**). Slice 1 adds ~26 smoke tests (`test_mapping_purpose` +6, `test_no_code_row_text` +18, `test_prompts` +2) -> **~4,264**, leaving **~141 tests of headroom** (no `max-tests` re-stamp needed; heavy git tests go in `test_no_code_row_text_git.py` in `SLOW_MODULES`).

---

## 11. Decisions for the coordinator to confirm

- **D1 (`boundary` class borderline entries & `mapping_entries` shape).** Confirm: (a) the 78 `boundary` entries in section 1.4 — specifically marking the 3 process docs (`docs/{process,process-options,glossary}.md`) and 7 onboarding/dev-setup templates (`scripts/{onboard,dev-setup}.*`) as `"boundary"`, while keeping the 4 git hooks (`.githooks/*`) and 4 shell scripts (`scripts/{setup,check}.{sh,ps1}`) non-boundary; and (b) `mapping_entries()` returning 4-element `MappingEntry(src, dst, ref, file_class)` NamedTuples (with `gen_arch_map` and the 4 test files updated).
- **D2 (Class (b) "internal capital" = mixed-case `CamelCase`, not bare ALL-CAPS).** Confirm that unbackticked "with an internal capital" requires at least one lowercase letter and at least one uppercase letter after index 0 (eliminating 71 false-positive rows on `DERIVED`, `ACCEPTED`, `PASS`, `REVIEW`, `CRITIQUE`, `CSS`, `README`, `DONE`, `PLAN`, `MINOR`, `FIX`), while `SNAKE_CAPS` constants still match via `_` and backticked constants (`` `MAPPING` ``) still match via backticks. (`contract_home.py`'s existing `LLR-584` matcher stays untouched.)
- **D3 (Class (b) identifier-scoped backtick rule).** Confirm that inside backticks `` `...` ``, single or dotted Python identifiers match `defined_names`, while multi-token backticked phrases (CLI flags, trailer grammars, stdout templates like `` `... in the report` `` or `` `--gate-policy` ``) only match identifiers not adjacent to `-`/`/`/`<`/`>` that also carry `_`, mixed-case internal capital, or `(`.
- **D4 (Class (c) path-aware boundary matching & bare `stage`).** Confirm that tokens containing `/` match boundary files by exact destination path (never stripping `docs/plans/.../README.md` to `README.md`), and bare basenames without `/` match only when they contain `.` or `-` (so `docs/stage` matches by path, `stack.ini`/`id-watermark`/`.gitignore` match by basename, and bare English `stage` never false-matches).
- **D5 (Pure core in `trace_text.py` + thin git/CLI shell in `row_text_gate.py`).** Confirm keeping `trace_text.py` 100% pure (zero I/O/git) and placing the staged/commit/working-tree git shell (~200 SLOC) in a new CMP-006 module `project-trajectory/scripts/row_text_gate.py` (invoked as a subprocess by `check.py`'s `row-text-no-code` step and imported lazily by `text_then_act.LANE_COMMIT_RIDERS`), rather than putting git subprocess I/O into `trace_text.py`.
- **D6 (Done-when 4 re-cut rows to file on trunk).** Confirm leaving **`LLR-050`** (retired tombstone asserting nothing live; with `TC-050`) and **`LLR-157`** (deleted numeric stages / retired `Modified` / deleted `docs/gate` basis regex; with `TC-151`) untouched for the coordinator to file as re-cut/retirement rows on trunk. Confirm whether **`LLR-159`** (live admission partition paired with dead `Modified` evidence-gap clause) also joins Done-when 4 (recommended) or gets its code names scrubbed in Slice 5. Confirm filing **`SR-162`**'s retired `signal` clause as a separate trunk follow-up while Slice 2 scrubs `interfaces.toml` from `SR-162.rationale`.
- **D7 (New spine rows for S5 & `boundary` class).** Confirm minting **`LLR-601`** + **`TC-716`** (commit/slot check), **`LLR-602`** + **`TC-717`** (standing warn-only advisory in `trace.py`), and **`TC-718`** (verifying `LLR-203`/`LLR-276`'s new `boundary` class and `malformed-entry` gate) — all inside `LLR 601–615` / `TC 716–730`, avoiding reopening `TC-199`/`TC-204` — and sitting Slice 1's 3 S5 amendments + 5 new rows at Slice 1's merge rather than holding the 5 `Drafted` rows to Slice 5.
- **D8 (Five-slice cut and order).** Confirm the 5-slice cut (Slice 1 mechanism/S5/layer 3/recipe -> Slice 2 8 SRs + 4 CMPs + 39 IFs -> Slice 3 36 LLRs -> Slice 4 37 LLRs -> Slice 5 47 LLRs + close), each merged and adjudicated before the next, with `docs/plans/WI-1028/slice-N.md` standing in for the Deliverable until Slice 5.
- **D9 (`IF-247.data` collision on `cli_version` and `governing_hash`).** Confirm rewording those two JSON field descriptions in `session_keep.py`'s `Contract IF-247:` body (e.g., *"the runner's CLI version"* and *"the governing-record hash"*) and regenerating `IF-247.data` via `trace.py --regen-forms` in Slice 2 (`IF-247` is `Drafted`, zero act owed), rather than carving out a file-channel exception in the commit check.
- **D10 (Legacy `sr_artifact_advisories` and `sn_artifact_advisories`).** Confirm keeping both functions in `trace_text.py` (preserving `sr_artifact_advisories`'s shared-artifact census and existing unit tests) while updating their obsolete `"move the concrete name to AcceptanceCriteria as current-carrier evidence"` wording to `"move carrier identity to an Implements: tag in code or a TC Evidence cell"`, beside the new standing `no_code_advis` pipe in `trace.py`.
- **D11 (Opt-outs and fail-closed git reads).** Confirm: `[checks] interfaces_check = false` stands down IF alone; `[checks] components_check = false` stands down CMP alone; `[arch-map] mode = files` skips AST name scan only; absent `[paths] src` skips class (a)/(b) only; unreadable `git diff` / blob / commit-side registry fails closed with a refusal line; no `HEAD` yet, off-git, or root commit is unjudged.
- **D12 (WI-1018 B1–B9 narrowing).** Confirm WI-1028 closes B9's LLR half (`LLR-172`) and scrubs code names from B2 (`LLR-150`), B6 (`LLR-153`), and B8 (`LLR-208`), leaving WI-1018 narrowed on trunk to B2 (stale meaning), B3, B4, B6 (label mismatch), and B9's TC half (`TC-166`).

## The coordinator's answers (2026-12-01)

The plan was written by the Antigravity CLI planner (Gemini Neon at high
effort; queue-drill hand-off §6). The coordinator confirms D1 to D12 as
recommended, with these notes:

- **D6:** LLR-159 joins Done-when 4: LLR-050, LLR-157 and LLR-159 stay as
  they are and are filed on trunk as their own re-cut rows at slice 1's
  merge; SR-162's retired `signal` clause is filed on trunk then too, while
  slice 2 scrubs the file name from its rationale.
- **D8:** five slices, each merged and adjudicated before the next; each
  slice's record `docs/plans/WI-1028/slice-N.md` stands in for the
  Deliverable until slice 5. Every slice re-measures at its base (F-6,
  WI-1026, lands before slice 1 and changes LLR-067, TC-067, the header
  grammar and the interface registry; WI-1102 changes the call-form rule's
  message).
- **D11:** the git reads fail closed, as the plan says: an unreadable diff,
  blob or commit-side registry is a refusal line, never an empty side (the
  hand-over's fail-open reads are a recorded gap the drill does not repeat).
- Every new check states how it behaves under each opt-out that applies,
  in its design row (the twenty-first sitting returned two rows for that).

The build starts after F-6 (WI-1026) merges (variant F lands one row at a
time): the coordinator merges trunk into this branch first. Ids for the
build: LLR 601 to 615, TC 716 to 730.
