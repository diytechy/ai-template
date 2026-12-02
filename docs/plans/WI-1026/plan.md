# WI-1026 plan — Role tags in code and per-endpoint hand-over (variant F, F-6)

- **Work item:** `docs/work/queued/WI-1026-if-roles-in-code.md` (`SR-159`, `SR-157`, `needs = ["WI-1025"]`, `planmode = "single"`)
- **Specref:** `docs/plans/2026-10-11-review-churn/pointer-rules.md` (revisions 35 and 36; "Where the contract lives", role-typed citations, side-by-side hand-over)
- **Operator ruling (2026-12-01, queue-drill HANDOFF §3.6 Q3):** tags for every channel, as filed; no hybrid reading of requestors from imports, and no reverse check that a `Requests:` tag's file imports the owner.
- **Base commit measured:** `831b767b7` on `maint/wi-1026` (cut from trunk `refactor_again`).
- **Authorized id ranges:** `LLR 585..600`, `TC 695..715`; no SR, IF, DA, SUR or WI id unless confirmed (see **D1** for `IF 327..328`).
- **Parallel worktree notice (WI-1102):** WI-1102 merges before this plan builds; section 2.4 names every function in `contract_home.py` that WI-1102 edits so the builder re-reads each after the merge.

---

## 0. Base measurements (at `831b767b7`)

All figures below were measured on `D:/ai-template-wt-wi1026` at `831b767b7` using `.venv/Scripts/python.exe` (Python 3.11) and read-only scratch drivers under `D:/rt1026/`.

### 0.1 Scan surface and `Component:` headers
Command: `.venv/Scripts/python.exe D:/rt1026/measure_base.py` (calling `arch_inputs.component_headers(ROOT)` and `arch_inputs._component_scope(ROOT)`).

- **Scan surface:** `178` scoped files (`0` other-type files under `[paths] src`, `0` missing `[arch-map] headers`).
- **Valid `Component:` headers:** `178` of `178` (`0` findings):
  - `CMP-006`: 48 files
  - `CMP-007`: 27 files
  - `CMP-008`: 61 files
  - `CMP-009`: 42 files
- **By extension:** `.py` 139, `.md` 10, `.sh` 6, extensionless 5, `.cmd` 4, `.command` 4, `.ps1` 4, `.toml` 4, `.csv` 1, `.ini` 1.
- **Existing header lines matching `^(consumes|requests)\s*:` (case-insensitive):** `0` across all 178 scoped files (verified by scanning every `.py` docstring via `gen_arch_map._docstring_lines` and every non-`.py` header via `gen_arch_map.header_lines(..., _COMPONENT_FORMS)`).

### 0.2 Live interfaces by channel, endpoints, and `call` rows
Command: `.venv/Scripts/python.exe D:/rt1026/measure_base.py` and `.venv/Scripts/python.exe D:/rt1026/endpoint_table.py`.

- **Live interfaces:** `239` total (`239` of `239` have a single `Contract IF-###:` home on the scan surface).
- **Far-side shape in TOML:** `127` rows carry `requestors` (all TOML `list`), `112` rows carry `consumers` (all TOML `list`), `0` carry both or neither, `0` multi-line arrays.
- **By channel:**

| Channel | Live rows | Rows w/ non-self local endpoint | Rows w/ self-far (`CMP == owner`) | Rows w/ `external:` far side | `external:`-owned rows |
|---|---:|---:|---:|---:|---:|
| `bytes` | 4 | 1 | 2 | 1 | 1 (`IF-036`) |
| `call` | 103 | 76 | 47 | 0 | 0 |
| `cli` | 23 | 4 | 5 | 18 | 1 (`IF-041`) |
| `env` | 2 | 1 | 1 | 0 | 1 (`IF-277`) |
| `exit-code` | 39 | 12 | 16 | 13 | 0 |
| `file` | 53 | 26 | 28 | 33 | 0 |
| `git` | 2 | 1 | 0 | 1 | 1 (`IF-032`) |
| `stdout` | 13 | 1 | 4 | 8 | 0 |
| **Total** | **239** | **122** | **103** | **74** | **4** |

- **`call` rows:** `103` total — **`76` crossing** (far side names a component other than owner) and **`27` internal** (far side names owner alone). Note: `4` `call` endpoints sit on `consumers` (`IF-264` CMP-008→CMP-009 & CMP-008, `IF-265` CMP-006→CMP-008, `IF-266` CMP-008→CMP-008), and `132` sit on `requestors`.
- **Total far-side endpoints:** `329` = **`255` local** `(IF, role, CMP)` + **`74` `external:`**.
  - Of the `255` local endpoints:
    - **`152` non-self local endpoints** (`CMP != owner`): `93` `requestors`, `59` `consumers`.
    - **`103` self-far local endpoints** (`CMP == owner`): `59` pure internal (`far == [owner]`), `11` self + external only, `33` self + other local component(s). Because Done-when 1 makes citing an interface owned by the file's own component a finding, these `103` endpoints can never take a role tag and stay authored permanently (see **D3**).
- **Mixed and multi-local sides:** `27` rows carry both local `CMP-###` and `external:` entries on the same side (`IF-021`, `IF-022`, `IF-023`, `IF-024`, `IF-030`, `IF-033`, `IF-034`, `IF-037`, `IF-038`, `IF-049`, `IF-051`, `IF-054`, `IF-057`, `IF-059`, `IF-068`, `IF-073`, `IF-079`, `IF-081`, `IF-149`, `IF-154`, `IF-155`, `IF-161`, `IF-164`, `IF-168`, `IF-170`, `IF-215`, `IF-257`); `41` rows carry more than one local `CMP-###` on the same side.

### 0.3 The 152 non-self local endpoints by component and channel
Command: `.venv/Scripts/python.exe D:/rt1026/endpoint_table.py`.

| Component | `bytes` | `call` | `cli` | `env` | `exit-code` | `file` | `git` | `stdout` | **Total** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `CMP-006` | 0 | 10 | 0 | 0 | 0 | 5 | 0 | 0 | **15** |
| `CMP-007` | 1 | 17 | 2 | 0 | 11 | 10 | 1 | 1 | **43** |
| `CMP-008` | 0 | 30 | 4 | 1 | 4 | 10 | 0 | 0 | **49** |
| `CMP-009` | 0 | 32 | 0 | 0 | 0 | 13 | 0 | 0 | **45** |
| **Total** | **1** | **89** | **6** | **1** | **15** | **38** | **1** | **1** | **152** |

### 0.4 Cross-component imports and file-level cover audit
Commands: `.venv/Scripts/python.exe D:/rt1026/measure_base.py`, `D:/rt1026/measure_endpoints.py`, `D:/rt1026/check_cover_5a.py`, `D:/rt1026/check_remaining_endpoints.py`.

- **Classifiable internal import edges (`arch_seams._classifiable_edges`):** `634` total:
  - `377` internal (same component),
  - `132` into declared shared kernel (`docs/kernel-modules-allow`),
  - **`125` cross-component (non-kernel)** originating from **`55` distinct `.py` files** (`CMP-006`: 6, `CMP-007`: 10, `CMP-008`: 25, `CMP-009`: 14).
- **Zero-importer check on `call` rows:** `0` of the `89` non-self local `call` endpoints lack an importing file in that component. Every single one of the `152` non-self local endpoints has at least one verified file in its component that imports, invokes, or reads the interface today (verified in `D:/rt1026/audit_152.txt` and `D:/rt1026/verify_suspected_diffs.txt`, including `IF-215` via its documented in-process calls, `IF-220` via `intake.py`/`check_test_first.py`/`gen_open_items.py`, `IF-164` via `trunk_step.py`, `IF-170` via `agent_loop.py`, `IF-255` via `migrate_vocabulary.py`/`pending.py`, `IF-264` via `traj_panels.py`, and `IF-265` via `schedule.py`).
- **CRITICAL FINDING — 2 cross-component imports uncovered once Cover-at-the-file (Done-when 5) binds:**
  1. `project-trajectory/scripts/coordinator_guard.py` (`CMP-008`) → `project-trajectory/scripts/kitlib/guard_hooks.py` (`CMP-009`): `kitlib/guard_hooks.py` has **no** `IF-###` row, and `coordinator_guard.py` imports no other `CMP-009` module. On trunk today this edge passes only because `IF-088` (`pending.py`, `owner = CMP-009`, `requestors = [CMP-008]`) covers the whole `(CMP-008, CMP-009)` pair; once `dispatch.py` takes `Requests: IF-088`, `coordinator_guard.py` fails `cross_component_findings`. (`coordinator_guard.py` is the sole importer of `guard_hooks.py`; `LLR-322` is its design row.)
  2. `project-trajectory/scripts/review_brief.py` (`CMP-008`) → `project-trajectory/scripts/plan_coverage.py` (`CMP-006`): `plan_coverage.py` owns `IF-060` (`exit-code`), `IF-152` (`cli`), `IF-153` (`file`), **no `call` row**; `review_brief.py` imports `plan_coverage` in-process (`finding_clauses`, `ruling_problem`, `parse_goal`, `RULING_CITE_RE`, `FINDING_DECL_RE`) and imports no other non-kernel `CMP-006` module. Once `CMP-006`'s `call` rows hand over to their callers, `review_brief.py` fails `cross_component_findings`. (`LLR-069` is its design row.)
  - (The other 15 edges whose destination module lacks its own matching `call` row — e.g. `check.py -> contract_home.py`, `amendment_brief.py -> contract_home.py`, `text_then_act.py -> contract_home.py`, `check.py -> text_then_act.py`, `check_assumption_gate.py -> arch_inputs.py / arch_interfaces.py / kitlib/observation.py / record_observation.py`, `check_test_first.py -> acceptance_record.py / baseline_snapshot.py`, `gen_trajectory.py -> retire.py`, `intake.py -> arch_inputs.py / record_rows.py`, `observation_cadence.py -> arch_inputs.py`, `rejudge.py -> record_observation.py` — sit in importing files that ALREADY carry `Requests:` tags for sibling `call` rows of that same destination component, so they stay covered under Done-when 5's exact rule; see **D8** and **D1**.)

### 0.5 Tests holding the cross-component cover rule & smoke tier budget
Commands: `git grep -n "cross_component\|_call_cover\|cross_cmp\|only_a_call_row" tests/` and `.venv/Scripts/python.exe -m pytest -q -m smoke --collect-only -p no:cacheprovider`.

- **Tests holding the cross-component cover rule today:**
  - `tests/test_if_owner_component.py`: `test_only_a_call_row_owned_by_the_imported_component_naming_the_importer_covers` (`TC-464`, `LLR-067`).
  - `tests/test_trajectory_arch.py`: `test_the_cover_is_each_call_rows_requestor_and_owner_pairs` (pins `check_trajectory._call_cover`), `test_cross_cmp_import_without_seam_warns_plain_fails_strict`, `test_cross_cmp_import_with_declared_seam_is_silent`, `test_cross_cmp_seam_covers_only_its_own_direction`, `test_intra_cmp_import_is_silent`, `test_cross_cmp_unmapped_endpoint_is_unclassified`, `test_cross_cmp_no_imports_lines_is_vacuous`, `test_components_check_off_silences_cross_cmp`, `test_single_tagged_same_component_edge_raises_nothing`, plus the 6 shared-kernel tests (`TC-067`, `LLR-067`).
  - `tests/test_component_headers.py`: `test_an_edge_touching_an_undeclared_module_is_unclassified`, `test_a_key_two_files_share_silences_no_edge`, `test_an_edge_inside_one_component_is_silent_and_the_advisory_is_gone` (`TC-459`, `LLR-067`).
  - `tests/test_seam_import_forms.py`: `test_an_import_form_reaches_the_cross_component_rule_as_its_module`, `test_a_skipped_import_form_yields_no_classified_edge` (pins `arch_seams._classifiable_edges`, `TC-436`, `LLR-374`).
- **Smoke tier membership:** `4238/9141 tests collected (4903 deselected)` against `docs/stack.ini` `[smoke-budget]` `max-tests = 4405` — **`167` tests of headroom** (no re-stamp needed).

---

## 1. The tag grammar (Done-when 1)

### 1.1 Exact syntax and carrier placement
- **Keywords:** strictly `Consumes` and `Requests` (case-sensitive; only these two keywords are role tags).
- **Valid line (stripped of surrounding whitespace inside the file's header carrier):**
  ```regex
  ^(Consumes|Requests): (IF-\d+(?:,\s*IF-\d+)*)$
  ```
  - Exact prefix `Consumes: ` or `Requests: ` (capitalized keyword, colon, single space — matching `Component: ` in `LLR-396`), followed by one or more `IF-\d+` ids separated by `,` (with optional whitespace after the comma, normalized as `, ` in authored headers), and nothing else on the line (no trailing prose, no trailing comma, no semicolons).
  - **Multiple lines allowed:** a file header may carry more than one `Consumes:` line and/or more than one `Requests:` line (e.g. to stay within line-length conventions when citing many interfaces). All valid lines for a role union cleanly into a deduplicated set per role.
  - **Lookalike (malformed tag detection):** any stripped header line matching `^(?:consumes|requests)\s*:` (case-insensitive) that does **not** match the valid regex is reported as malformed and declares nothing; valid tag lines elsewhere in the same header still parse (so a typo on one line does not falsely look like every valid tag in the file was deleted). Any other `Word:` line in a header is ordinary prose and ignored.
  - **Placement convention:** placed directly below `Component: CMP-###` in the header (separated by a blank line from any `Contracts:` / `Contract IF-###:` block so a role tag can never collide with a contract body, leaving `LLR-581`'s body-extent rule untouched).
- **Carriers per file type (identical to F-1's `Component:` grammar, `LLR-396`):**
  - `.py`: module docstring (first statement string tokens, read by the token pass in `gen_arch_map._docstring_lines` / `_docstring_text_lines`).
  - `.sh`, `.command`, `.ps1`, `.toml`, `.ini`, `.csv`, extensionless: top-of-file `#` comment block (a `#!` shebang on line 1 allowed; PowerShell `<# #>` help blocks do not declare).
  - `.cmd`: top-of-file `REM` lines (an `@echo off` line above allowed; `::` lines do not declare).
  - `.md`: opening `<!-- ... -->` comment block.
  - Lines outside the carrier declare nothing. An unreadable or non-UTF-8 file yields empty tags and no crash (matching `file_component`).

### 1.2 The one reader — home module and interface
1. **Per-file / per-blob grammar in `project-trajectory/scripts/gen_arch_map.py`** (directly beside `file_component`, because `gen_arch_map` owns `_COMPONENT_FORMS` and `_docstring_lines`):
   - `ROLE_TAG_RE = re.compile(r"^(Consumes|Requests): (IF-\d+(?:,\s*IF-\d+)*)$")`
   - `_ROLE_TAG_SHAPE_RE = re.compile(r"^(?:consumes|requests)\s*:", re.I)`
   - `_docstring_text_lines(text)` — tokenizer pass over `text` (extracted from `_docstring_lines(path)` so disk files and git blobs share one function).
   - `text_header_lines(text, suffix)` — returns `_docstring_text_lines(text)` for `.py` and `header_text_lines(text, suffix, _COMPONENT_FORMS)` otherwise.
   - `text_component(text, suffix)` -> `(component, problem)` — `component_declaration(text_header_lines(text, suffix))` (used by two-tree hand-over on git blobs).
   - `role_tag_declarations(lines)` -> `(tags, problems)` where `tags` is `{"consumers": frozenset[str], "requestors": frozenset[str]}` and `problems` is `list[str]` (stripped text of each malformed lookalike line).
   - `text_role_tags(text, suffix)` -> `(tags, problems)` — `role_tag_declarations(text_header_lines(text, suffix))`.
   - `file_role_tags(path)` -> `(tags, problems)` — reads `path` (`utf-8-sig`, returning empty on `OSError`/`UnicodeDecodeError`) and calls `text_role_tags`.
   - (`gen_arch_map.py` grows by ~35 SLOC; re-stamped in `tests/test_module_size_ratchet.py` with reason.)
2. **Surface reader, conformance findings, untaken warnings, and pure two-tree judge in new `project-trajectory/scripts/role_home.py`** (`Component: CMP-006`, shipped in `kitlib/bootstrap_manifest.py` beside `contract_home.py`; see **D5**):
   - `RoleScan = namedtuple("RoleScan", "by_file by_endpoint problems components")`:
     - `by_file`: `{repo_rel_path: {"consumers": frozenset[str], "requestors": frozenset[str]}}` (for files carrying at least one valid tag).
     - `by_endpoint`: `{(iid, role, cmp_id): tuple[str, ...]}` (sorted repo-relative paths of files with a valid live `Component: cmp_id` carrying the matching role tag for `iid`, where `cmp_id` is a live `CMP-###`).
     - `problems`: `[(repo_rel_path, raw_line)]` (each malformed tag line on the scan surface).
     - `components`: `{repo_rel_path: cmp_id}` (the valid live component declarations from `arch_inputs.component_headers(root)`).
   - `role_tags(root)` -> `RoleScan | None`: walks the exact declared scan surface (`arch_inputs._component_scope(root)` — the same surface as `component_headers` and `contract_body_findings`), returning `None` when there is no scan surface (`[arch-map] mode = files` or absent `[paths] src`).
   - `effective_sides(row, scan)` -> `dict`: for each role (`consumers`, `requestors`), classifies each endpoint as handed-over (`home="code"`, citing files) or authored (`home="row"`, covering untaken local endpoints, self-far endpoints, and `external:` endpoints).
   - `role_tag_findings(root)` -> `list[str]`: all five strict conformance findings (below).
   - `untaken_role_warnings(root)` -> `list[str]`: non-gating warning per untaken non-self local endpoint.
   - `judge_role_handover(base, head)` and `role_handover_line(...)`: pure two-tree hand-over judge called by `contract_home._judged` (section 2 & 3).

### 1.3 The five findings, their exact wording, severity, and opt-out
Every finding below is **strict from day one** (not warn-first): the mechanism commit passes clean with 0 tags, and the migration commit lands all tags cleanly in the same branch (Done-when 1, 4, 7; S1).

| # | Class | Condition | Wording | Severity |
|---|---|---|---|---|
| 1 | Malformed tag line | Stripped header line matches `^(?:consumes\|requests)\s*:` but not `ROLE_TAG_RE` | `"{rel}: `{raw}` is not a role tag: a role tag is `Consumes: IF-###[, IF-### ...]` or `Requests: IF-###[, IF-### ...]"` | Strict (`trace.py --strict` interface finding; `check_trajectory.py` WARN plain / ERROR `--strict`) |
| 2 | No valid `Component:` header | File on scan surface has ≥1 parsed role tag, and `rel not in scan.components` (absent, malformed, doubled, or unknown `CMP-###`) | `"{rel}: carries role tag(s) ({ids}) but declares no valid component — declare `Component: CMP-###` in its header"` | Same |
| 3 | Dead id | Parsed role tag names `iid` not in live interface rows (including `-000` examples such as `IF-000`) | `"{rel}: {keyword} {iid}, which resolves to no live interface row in {IF_CSV}"` | Same |
| 4 | Self-citation | File has valid live `Component: C`, cites live `iid`, and `seam_owner(row) == C`. (Note: an `external:`-owned row has `owner = "external:..." != C`, so a far-side file stating our reading — e.g. `check_privacy.py` for `IF-032` — is **not** a self-citation and passes.) | `"{rel} ({cmp}): {keyword} {iid}, which its own component {cmp} owns — a file does not role-cite an interface its own component owns"` | Same |
| 5 | Endpoint not named on row's side | File has valid live `Component: C`, cites live `iid` with `owner != C` under `role` (`consumers` / `requestors`), and `C` is not in `row`'s `role` side (catches both missing endpoints and wrong-role citations) | `"{rel} ({cmp}): {keyword} {iid}, but {iid}'s {role} does not name {cmp} — add {cmp} to {iid}'s {role} in {IF_CSV} first"` | Same |

- **Interfaces-check opt-out and vacuity (all 5 findings):** `role_tag_findings(root)` returns `[]` when `[checks] interfaces_check = false` (or legacy `docs/interfaces-check` says `off`), when there is no scan surface (`[arch-map] mode = files` or `[paths] src` is absent), or when the interface registry file is absent (`spine_carrier.resolve(root / IF_CSV) is None`). Note: an existing interface registry holding only `-000` rows is **not** vacuous, so any tag citing `IF-001` there is reported as a dead id (matching `tc_tag_findings`'s rule).

---

## 2. The hand-over per endpoint (Done-when 2)

### 2.1 Granularity and mixed sides
Hand-over is tracked independently per triple **`(iid, role, cmp)`** where `iid` is a live interface id, `role` ∈ `{"consumers", "requestors"}`, and `cmp` is a live component id (`CMP-###`) with `cmp != owner`:
- **Authored (untaken):** `cmp` is listed in `row[role]` and no file on the scan surface with valid `Component: cmp` carries the matching role tag (`Consumes:` / `Requests:`) for `iid`. The endpoint stays authored (an authored edit may remove it freely; a standing warning notes it is untaken).
- **Handed over (generated from code):** `cmp` is listed in `row[role]` and at least one file on the scan surface with valid `Component: cmp` carries the matching role tag for `iid`. From this point on, `(iid, role, cmp)` is owned by code citations:
  - an authored edit removing `cmp` from `row[role]` while a file of `cmp` still carries the tag is refused as **`role-stale`** in the two-tree hand-over check (and refused as unnamed-endpoint in single-tree strict checks);
  - other local endpoints on the same side of `iid` that no file has taken yet stay authored independently;
  - **`external:` endpoints** stay authored permanently (never handed over, never warned as untaken);
  - **self-far endpoints (`cmp == owner`)** stay authored permanently (cannot carry a role tag because of finding #4, never handed over, never warned as untaken; **D3**);
  - **`owner`** stays authored permanently (never handed over, never warned).

### 2.2 Checking vs regenerating the row's side (see **D2**)
- **Recommended (D2 option (a)) — check-only, no `trace.py --regen-roles` CLI flag:** Unlike a multi-line contract body (`--regen-forms`), a role endpoint is one short component id (`"CMP-007"`) authored by design first; moreover, a single-tree regenerator cannot distinguish an untaken authored endpoint from a dropped last-citation endpoint without reading git `HEAD` (whereas `--regen-forms` and `--regen-evidence` are pure working-tree commands). Checking the cells directly in `trace.py --strict`, `check_trajectory.py --strict`, and `check.py --contract-handover` / the merge slot keeps `trace.py` and `arch_tags.write_cells` minimal while providing `role_home.effective_sides(row, scan)` for any programmatic reader.
- **Alternative (D2 option (b)) — `trace.py --regen-roles`:** extend `arch_tags.write_cells` to write TOML string-arrays via `kitlib.spine.toml_value` (and track multi-line `[ ... ]` spans in `_table_spans`), and add `roles_regen(root)` comparing `HEAD` against the working tree to remove lost-citation endpoints and restore accidentally removed handed-over endpoints while never adding unnamed endpoints or removing untaken authored ones.

### 2.3 What F-5's machinery gives and what is new

| Piece | Source | What F-6 reuses / adds |
|---|---|---|
| One `git cat-file --batch` blob reader (`_blobs`) | Reused from `contract_home.py` | Zero new git subprocesses: `_judged` already fetches `texts0` and `texts1` for every surface file; F-6 reads `Component:` and `Consumes:`/`Requests:` from those exact in-memory texts, plus adds `docs/requirements/components.{toml,csv}` to `_blobs` to validate live component ids per tree. |
| Per-tree scan profile & surface listing (`_profile`, `_surface_files`, `_on_surface`, `_registry_rows`, `_changed_paths`, `_touches`) | Reused from `contract_home.py` | `_touches` adds the `components.` stem so a commit retiring a component is never skipped. |
| Commit hook step (`check.py --contract-handover`, step `contract-handover` in `hooks/pre-commit`) and merge-slot rider (`text_then_act.commit_handover_lines`) | Reused from `contract_home.py` / `check.py` / `text_then_act.py` | `contract_home._judged` appends `role_home.judge_role_handover` refusal lines alongside contract-body refusals; zero new hook steps, zero change to `BUILTIN_STEP_NAMES`, existing `ok` message preserved (**D5**). |
| Per-file / per-blob header carrier (`text_header_lines`, `text_component`, `role_tag_declarations`, `text_role_tags`, `file_role_tags`) | **New** in `gen_arch_map.py` | Extends F-1's `Component:` carrier cleanly to text blobs and role tags. |
| Surface scan, 5 conformance findings, untaken warning, pure two-tree role transition judge | **New** in `role_home.py` | Pure `RoleTree(rows, live_cmps, citations)` and `judge_role_handover(base, head)`. |
| Cover at the file (`_file_call_cover`) | **New** in `arch_seams.py` | File-level cover for handed-over requestor endpoints; `_classifiable_edges` and `_call_cover` signatures stay untouched. |

### 2.4 Overlap with WI-1102 (must re-read after WI-1102 merges)
WI-1102 adds interfaces-check opt-out guards in `contract_home.py` and merges before this plan builds. Every overlap point:
1. **`contract_home.handover_lines(root, bases, head=None)`:** WI-1102 adds the opt-out guard here. F-6 does **not** duplicate the guard; role hand-over runs inside `_judged` (called by `handover_lines`) and inherits WI-1102's guard automatically. Builder re-reads `handover_lines` post-merge to confirm whether the opt-out reads the judged tree or the working tree, and pins F-6's opt-out tests to match.
2. **`contract_home.staged_handover_lines(root)`:** WI-1102 guards here; F-6 makes no edit here and inherits it. Builder re-reads post-merge.
3. **`contract_home.commit_lines(root, rev)`:** WI-1102 guards here; F-6 makes no edit here and inherits it. Builder re-reads post-merge.
4. **`contract_home._judged(root, base, head, label, changed)`:** F-6 extends `_judged` to parse `(components, role_tags)` from `texts0`/`texts1`, load `live_cmps0`/`live_cmps1` from `components.{toml,csv}` in each tree, and extend the returned lines with `role_home.judge_role_handover`. Builder re-reads `_judged` post-merge.
5. **`contract_home.interface_form_findings(rows, root)`:** WI-1102 guards `call_form_findings` under the interfaces-check opt-out and updates the name rule's message. F-6 leaves `interface_form_findings` untouched: `trace.interface_findings` calls `role_home.interface_role_findings(ifs, root)` beside it, mirroring WI-1102's opt-out guard idiom. Builder re-reads `interface_form_findings` post-merge.

---

## 3. Losing a citation (Done-when 3)

### 3.1 Pure two-tree transition table over `(parent, commit)`
`RoleTree = namedtuple("RoleTree", "rows live_cmps file_cmps file_tags")` (for `base` and `head`).
From a `RoleTree`, valid citations for `(iid, role, cmp)` are:
`citing(tree, iid, role, cmp) = sorted(rel for rel, tags in tree.file_tags.items() if tree.file_cmps.get(rel) == cmp and cmp in tree.live_cmps and iid in tags[role])`.
An interface `iid` is **affected** iff its row in `base` differs from `head` (added, removed, or any cell changed) OR its set of valid citing `(rel, role, cmp)` tuples differs between `base` and `head`. Unchanged interfaces are never judged.

For each affected `iid`, each `role` ∈ `{"consumers", "requestors"}`, and each local live `cmp` (`not cmp.startswith("external:")` and not the interface's owner in both trees), let:
- `R0` = `iid in base.rows and cmp in side(base.rows[iid], role)`
- `T0` = `bool(citing(base, iid, role, cmp))` (with `cmp != owner(base.rows[iid])` when `iid in base.rows`)
- `R1` = `iid in head.rows and cmp in side(head.rows[iid], role)`
- `T1` = `bool(citing(head, iid, role, cmp))` (with `cmp != owner(head.rows[iid])` when `iid in head.rows`)

| `R0` | `T0` | `R1` | `T1` | Event | Result |
|---|---|---|---|---|---|
| T | T | T | T | Handed-over endpoint stays cited (same file, one of two citations dropped, or moved to another file of `cmp`) | **Pass** |
| T | T | F | F | Last citation lost AND `cmp` removed from row (or row retired) in the same commit | **Pass** |
| **T** | **T** | **T** | **F** | **Last citation lost while `cmp` stays on the row** (tag deleted, file removed, or `Component:` changed/broken) | **Refuse: `role-lost-citation`** |
| **T** | **T** | **F** | **T** | **Authored edit removed handed-over `cmp` from the row while code still cites it** | **Refuse: `role-stale`** |
| T | F | T | T | First file of `cmp` takes the tag (hand-over!) | **Pass** |
| T | F | F | F | Authored (untaken) endpoint removed from row | **Pass** |
| T | F | T | F | Authored (untaken) endpoint stays on row | **Pass** |
| F | F | T | F | Design adds new authored endpoint before code | **Pass** |
| F | F | T | T | Design adds endpoint and code cites it in same commit (see **D6**) | **Pass** (under D6(a)) |
| F/T | F | F | T | Commit introduces a tag for an endpoint `head`'s row does not name (when `iid in head.rows` and `cmp != owner1`) | **Refuse: `role-unnamed`** |

- **Diagnosing the exact loss cause for `role-lost-citation`:** inspect the previously-citing files `prev = citing(base, iid, role, cmp)`:
  - every `rel in prev` absent from `head.file_cmps` and `head.file_tags` and `files1` → `"file removed"`;
  - every `rel in prev` present in `files1` with `head.file_cmps.get(rel) != cmp` → `"Component changed"`;
  - every `rel in prev` still declaring `Component: cmp` without the tag → `"tag deleted"`;
  - mixed causes across multiple previously-citing files → `"citations lost"`.
- **Refusal line format (`role_handover_line`):**
  - `role-lost-citation`: `"{label}: {iid} ({role} {cmp}, role-lost-citation): lost its last citation from {prev} ({cause}) while {cmp} stays on {iid}'s {role}; remove {cmp} from {iid}'s {role} in this commit, or give the tag to another file of {cmp}"`
  - `role-stale`: `"{label}: {iid} ({role} {cmp}, role-stale): endpoint {cmp} is generated from the tag(s) in {now}; restore {cmp} to {iid}'s {role} or remove the tag(s) in this commit"`
  - `role-unnamed`: `"{label}: {iid} ({role} {cmp}, role-unnamed): {now} cites {iid} as {role}, but {iid}'s {role} does not name {cmp}; add {cmp} to {iid}'s {role} first or drop the tag"`

### 3.2 Standing warning for untaken local endpoints
- `role_home.untaken_role_warnings(root)` reports one warning per live `(iid, role, cmp)` where `cmp` is a live local component (`not cmp.startswith("external:")`), `cmp != seam_owner(row)` (**D3**), `cmp` is listed on `row[role]`, and `scan.by_endpoint.get((iid, role, cmp))` is empty:
  - Wording: `"IF {iid} {role} names {cmp}, which no file of {cmp} has taken with a `{keyword}` tag yet (stays authored until a file of {cmp} cites it)"`
  - Never fails `--strict`: joins `trace.py`'s interface advisories (`WARNING (advisory): ...`) and `check_trajectory.py`'s warn-only connectivity loop (`check_trajectory: WARN - ...`).
  - Opt-out and vacuity: returns `[]` under `[checks] interfaces_check = false` (or legacy `docs/interfaces-check` `off`), in `[arch-map] mode = files`, when `[paths] src` is absent, or when the interface registry is absent.

### 3.3 Where each check runs
- **Commit hook (`hooks/pre-commit` batched floor -> `check.py --contract-handover`):** judges index against `HEAD` (and `MERGE_HEAD` during a merge); prints `FAIL` and exits 1 on any contract or role hand-over refusal. Stands down on a checkout with no commit yet or under the interfaces-check opt-out.
- **Merge slot (`text_then_act.LANE_COMMIT_RIDERS` -> `commit_handover_lines`):** judges every lane commit against each of its parents; refuses the lane at the first commit carrying any contract or role hand-over refusal. Stands down on a root commit or under the interfaces-check opt-out.
- **Strict working-tree checks (`trace.py --strict` and `check_trajectory.py --strict`):**
  - `trace.py`: `interface_findings` appends `role_home.role_tag_findings(root)` to `findings` (strict failure set, counted in `interface-findings=`) and `role_home.untaken_role_warnings(root)` to `advisories` (warn-only).
  - `check_trajectory.py`: appends `role_home.role_tag_findings(root)` to `body_tag_errors` (`WARN` plain, `ERROR` failing `--strict`), and `role_home.untaken_role_warnings(root)` to the warn-only connectivity loop (`WARN` plain and strict, exit 0).

---

## 4. The migration (Done-when 4) & Slicing assessment

### 4.1 Scope of files to tag
Every one of the **`152` non-self local endpoints** has verified file(s) in its component (measured in `D:/rt1026/measure_endpoints.txt`, `D:/rt1026/audit_152.txt`, `D:/rt1026/verify_suspected_diffs.txt`):

| Component | Non-self endpoints taken | Importing `.py` files (`call`) | Additional files (non-`call` channels) | Est. total tagged files |
|---|---:|---:|---:|---:|
| `CMP-006` | 15 (`call`: 10, `file`: 5) | 6 (`acceptance_record`, `check_trajectory`, `held_status`, `id_carrier`, `plan_coverage`, `trace`) | ~3 (`kitlib/config`, `migrate_vocabulary`, `gen_arch_map` / `kitlib/stage`) | ~9 |
| `CMP-007` | 43 (`call`: 17, `file`: 10, `exit-code`: 11, `cli`: 2, `bytes`: 1, `git`: 1, `stdout`: 1) | 10 (`check`, `check_assumption_gate`, `check_doc_refs`, `check_docs`, `check_flows`, `check_need_form`, `check_privacy`, `check_readability`, `check_test_first`, `check_vocab`) | ~5 (`check_perf`, `check_stubs`, `check_vendored`, `subagent_gate`, `hooks/pre-commit`) | ~15 |
| `CMP-008` | 49 (`call`: 30, `file`: 10, `cli`: 4, `exit-code`: 4, `env`: 1) | 25 (`adjudicate_act`, `adjudicate_brief`, `adoption_record`, `agent_brief`, `agent_common`, `agent_policy`, `agent_route`, `amendment_brief`, `census`, `consolidate`, `coordinator_guard`, `dispatch`, `hats`, `intake`, `integrate`, `landing_rules`, `observation_cadence`, `plan_artifacts`, `plan_briefs`, `rejudge`, `review_brief`, `review_set`, `schedule`, `text_then_act`, `trunk_step`) | ~5 (`agent_loop`, `agent_session`, `plan_coverage_step`, `plan_round`, `plan_runner`) | ~30 |
| `CMP-009` | 45 (`call`: 32, `file`: 13) | 14 (`gen_cases`, `gen_components`, `gen_okf`, `gen_open_items`, `gen_prompt_catalog`, `gen_release_checklist`, `gen_trajectory`, `gen_verdict_rollup`, `kitlib/guard_hooks`, `pending`, `rendering/traj_panels`, `rendering/traj_views`, `traj_parse`, `traj_status`) | ~1 (`run_menu`) | ~15 |
| **Total** | **152** (+2 if **D1(a)**) | **55** | **~14** | **~69** |

- **Multi-IF call homes (`spine_carrier.py`, `trace.py`, `check_trajectory.py`, `schedule.py`, `baseline_snapshot.py`, `acceptance_record.py`, `assumption_rules.py`, `gen_arch_map.py`, `wi_convert.py`, `agent_common.py`, `kitlib/done_when.py`):** each importing file tags the exact `IF-###`(s) whose documented symbols/purpose in that owner's docstring it actually calls (e.g. for `spine_carrier.py`, `IF-104` on `check_doc_refs.py`, `IF-105` on `check_docs.py`/`check_flows.py`, `IF-106` on `gen_okf.py`, `IF-107` on `gen_release_checklist.py`, `IF-108` on `plan_briefs.py`, `IF-109` on `agent_brief.py`, `IF-110` on `intake.py`, `IF-111` on `traj_parse.py`, `IF-112` on `check_need_form.py`, `IF-114` on `adjudicate_brief.py`, `IF-118` on `gen_open_items.py`, `IF-119` on `agent_route.py`, `IF-120` on `trunk_step.py`, `IF-122` on `check_test_first.py`, `IF-133` on `hats.py`, `IF-142` on `gen_components.py`, `IF-178` on `consolidate.py`, `IF-265` as `Consumes:` on `schedule.py`, `IF-270` on `gen_cases.py`, `IF-311` on `review_set.py`, and `IF-102` on the general carrier readers across `CMP-007`/`CMP-008`/`CMP-009`).
- **Four `external:`-owned interfaces (`IF-032`, `IF-036`, `IF-041`, `IF-277`):** each far-side file carries its role tag (`Consumes: IF-032` in `check_privacy.py`, `Consumes: IF-036` in `check_vendored.py`, `Requests: IF-041` in `agent_session.py`, `Consumes: IF-277` in `coordinator_guard.py`) cleanly alongside its `Contracts:`/`Contract IF-###:` body, because `owner` is `external:...` (not the file's component).
- **SLOC impact:** adding header lines inside Python docstrings and `#` comments adds **0 SLOC** to every migrated file (`test_module_size_ratchet.py` counts `module_sloc`, which excludes docstrings and comments). `ast_same.py` (AST with docstrings stripped) verifies the migration commit changes zero executable code.

### 4.2 Every discrepancy between authored and generated endpoints (for the Deliverable)
1. **`103` self-far endpoints (`CMP == owner`):** cannot take a role tag (self-citation finding); stay authored permanently with no warning (**D3**).
2. **`74` `external:` endpoints:** no local file can cite them; stay authored permanently with no warning.
3. **`0` dead authored non-self endpoints:** every one of the `152` non-self local endpoints has real code files in its component, so the generated non-self endpoints equal the authored ones 100% (`152 / 152`).
4. **`2` missing `call` interfaces exposed by Cover-at-the-file (`coordinator_guard.py -> kitlib/guard_hooks.py` and `review_brief.py -> plan_coverage.py`):** resolved by **D1(a)** minting `IF-327` and `IF-328` (adding 2 new non-self local `call` requestor endpoints, immediately tagged in `coordinator_guard.py` and `review_brief.py` — `154 / 154` taken, `0` untaken warnings).

### 4.3 Slicing assessment (no multi-merge slicing needed; see **D7**)
- Adjudication sitting scope: `1` amended LLR (`LLR-067`) + `1` amended TC (`TC-067`) + `2` `constrains`-link amendments (`LLR-322`, `LLR-069` under D1(a)) + `4` new `Drafted` LLRs (`LLR-585..588`) + `4` new `Drafted` TCs (`TC-695..698`) = **12 tokens** (~130K–180K characters of brief, less than half the ~400K single-sitting ceiling; compare the 21st sitting's 15 tokens at 251,023 characters).
- Therefore WI-1026 lands in **one branch, one merge, and one adjudication sitting**, structured as 4 clean commits (section 9).

---

## 5. Cover at the file (Done-when 5)

In `project-trajectory/scripts/arch_seams.py`:
- Keep `_classifiable_edges(root)` (4-tuple `(src_n, dst_n, src_cmps, dst_cmps)`) and `_call_cover(root)` (`{(requestor, owner)}`) **unchanged**, preserving `LLR-374`, `test_seam_import_forms.py`, and `test_trajectory_arch.py::test_the_cover_is_each_call_rows_requestor_and_owner_pairs`.
- Add `_file_call_cover(root)` returning `(authored_pairs, file_pairs, py_paths_by_norm)`:
  - Loads live `call` rows from `interfaces.toml`.
  - Reads `scan = role_home.role_tags(root)` when `read_interfaces_check_enabled(root)` is true (else `None`).
  - For each `call` row with `owner = seam_owner(row)` and each `req in seam_requestors(row)`:
    - Let `citers = scan.by_endpoint.get((iid, "requestors", req), ())` when `scan is not None and req != owner` else `()`.
    - If `citers` is **empty** (not yet handed over, or `interfaces_check = false`, or no scan surface): add `(req, owner)` to `authored_pairs` (retaining WI-1022's authored component-level cover).
    - If `citers` is **non-empty** (handed over): for each `rel in citers`, add `(rel, req, owner)` to `file_pairs` (file-level cover ONLY for files carrying `Requests: iid`!).
  - Builds `py_paths_by_norm = {norm_module(rel): [rel, ...]}` from the `.py` entries of `component_headers(root)[0]`.
- In `_cross_component_scan(root)`:
  - For each cross-component non-kernel edge `(src_n, dst_n, src_cmps, dst_cmps)` and each `(a, b) in pairs`:
    - Covered iff `(a, b) in authored_pairs`, OR (`src_rels = [r for r in py_paths_by_norm.get(src_n, ()) if declared.get(r) == a]` is non-empty and `all((r, a, b) in file_pairs for r in src_rels)`).
  - If uncovered AND `(a, b)` has a handed-over `call` row owned by `b` naming `a`, the finding keeps `"has no declared IF-### seam"` and states the file-level remedy:
    `"cross-component import {edge} has no declared IF-### seam at the importing file — a `call` row owned by the imported file's component has handed over its requestor endpoint, so this file must carry a matching `Requests: IF-###` header tag, or set docs/process.toml [checks] components_check = false"`.
- **No reverse import-graph check (operator ruling 2026-12-01; WI-1015 item 3 retired):** nothing checks that a file carrying `Requests: IF-###` imports the owner's file.
- **Opt-out behaviour:** the cross-component rule stays gated by `[checks] components_check` (via `arch_components.component_findings`); when `[checks] interfaces_check = false` while `components_check = true`, no requestor endpoint is read as handed over, so authored cover holds cleanly.

---

## 6. The spine rows (S5 and new rows, under the three row rules)

Every row text below has been checked against all three row rules:
1. **No code names:** zero file paths, module names, function/symbol names, CLI flags, test names, backticks, underscores, or inner capitals.
2. **One obligation per row, every clause tested:** complete clause-to-test table per row.
3. **Child within parent:** parent argued per row (`SR-159` or `SR-157`), and every TC matches the rows it verifies.

### 6.1 S5 row dispositions
- **`LLR-067` (`SR-159`, `Accepted`) — AMENDED** (text only, drifting, for cover at the file + code-name scrub). **`TC-067` (`Accepted`) — AMENDED** to match.
- **`LLR-374` (`SR-159`, `Accepted`) — UNCHANGED:** import token resolution and `_classifiable_edges` do not change (see **D4**).
- **`LLR-042` (`SR-159`, `Accepted`) — UNCHANGED:** component connectivity warns still read each row's endpoints; the untaken local endpoint warning takes its own single-obligation row `LLR-588` (matching WI-1025 D13; see **D4**).
- **`LLR-041` (`SR-159`, `Accepted`) — UNCHANGED:** interface endpoint-form integrity (`CMP-###` or declared `external:` party) is unchanged (matching WI-1025 D13; see **D4**).
- **`LLR-322` (`SR-032`, `Accepted`) and `LLR-069` (`SR-155`, `Accepted`) — `constrains` link added** only if **D1(a)** mints `IF-327` and `IF-328` (no prose change; routed-link amendment enters the sitting).
- **Other rows checked (`LLR-080`, `LLR-199`, `LLR-373`, `LLR-396`, `LLR-397`, `LLR-398`, `LLR-581..584`):** all remain true as written; none needs amendment.

### 6.2 Amended `Accepted` rows (written in full)

#### `LLR-067` (`sr_refs = ["SR-159"]`, stays `Accepted`, drifting)
- **Title:** Cross-component import coverage
- **Detail:** Joins internal imports scanned live from the declared source root, component membership read from each file's component declaration header, and the cover that call interface rows declare; reports uncovered cross-component edges as warnings on a plain run and errors failing strict checking. An edge with an endpoint whose header declares no valid component is reported as unclassified before the cover and the declared shared-kernel list are consulted, so it is never treated as internal, covered or exempt. An edge is internal only when both endpoints sit in the same one component. An import from a file of one component into a file of another is covered only by a call interface row the imported file's component owns that names the importer's component among its requestors: while no file of the importer's component carries a matching requestor tag for that row (or when the process settings turn the interfaces check off), that row covers any file of the importer's component; once at least one file of the importer's component carries that requestor tag, that row covers the import only when the importing file itself carries that requestor tag. A row on another channel, a row owned the other way round and a row merely naming both components cover nothing, and no check requires a file carrying a requestor tag to import the owner. A covered edge, an internal edge, absent imports, no live component row, the process settings' components-check opt-out, and an edge whose destination is on the declared shared-kernel list each stay silent.

| Clause (`LLR-067`) | Driving test (`TC-067` / `TC-459` / `TC-464`) |
|---|---|
| live import scan joined with component headers and call-row cover | `test_cross_cmp_import_without_seam_warns_plain_fails_strict`; `test_cross_cmp_import_with_declared_seam_is_silent` |
| unclassified endpoint reported before cover and shared kernel | `test_cross_cmp_unmapped_endpoint_is_unclassified`; `test_an_edge_touching_an_undeclared_module_is_unclassified` |
| internal only when both endpoints sit in the same one component | `test_intra_cmp_import_is_silent`; `test_an_edge_inside_one_component_is_silent_and_the_advisory_is_gone`; `test_a_key_two_files_share_silences_no_edge` |
| untaken requestor endpoint (or interfaces check off) keeps authored cover | `test_cross_cmp_import_with_declared_seam_is_silent`; `test_only_a_call_row_owned_by_the_imported_component_naming_the_importer_covers`; **new** `test_handed_over_requestor_binds_cover_at_the_importing_file` (interfaces-check-off arm) |
| handed-over requestor endpoint covers only importing file carrying matching requestor tag | **new** `test_handed_over_requestor_binds_cover_at_the_importing_file` (tagged importer passes, untagged sibling fails, tagging sibling passes); **new** `test_handed_over_requestor_untagged_sibling_warns_plain_fails_strict` |
| other channel, reversed owner, or mere co-mention covers nothing | `test_cross_cmp_seam_covers_only_its_own_direction`; `test_only_a_call_row_owned_by_the_imported_component_naming_the_importer_covers` |
| no reverse check requiring tagged file to import owner | **new** `test_a_requestor_tag_without_an_import_draws_no_finding` |
| plain warning / strict error; vacuity (absent imports, no live component, opt-out, shared-kernel destination one-directional) | `test_cross_cmp_import_without_seam_warns_plain_fails_strict`; `test_cross_cmp_no_imports_lines_is_vacuous`; `test_components_check_off_silences_cross_cmp`; `test_declared_kernel_destination_is_not_a_seam`; `test_kernel_exemption_is_one_directional`; `test_absent_kernel_allow_file_exempts_nothing`; `test_undeclared_module_still_fires_the_hard_finding` |

#### `TC-067` (`verifies = ["SR-159", "LLR-067"]`, stays `Accepted`, drifting)
- **Method:** Run the cross-component import coverage matrix over plain and strict runs: uncovered import, covered import with an untaken call requestor, reversed ownership, file-level cover once one file of the importing component takes the call row's requestor tag (tagged importer, untagged sibling importing the same component, that sibling once tagged, and the same with the process settings' interfaces-check opt-out), a file carrying a requestor tag without importing the owner, the components-check opt-out, and the declared shared-kernel exemption (destination silent, source not exempt, undeclared module and absent allowlist still firing, malformed allowlist entry without a reason dropped and reported under the components-check opt-out).
- **Expected:** Uncovered cross-component edges warn on a plain run and fail under strict checking, a row owned the other way round covering nothing; an untaken call requestor covers any importing file of its component, and once a file takes its requestor tag only an importing file carrying that tag is covered while an untagged sibling warns plain and fails strict, with authored cover holding again under the interfaces-check opt-out; a requestor tag without an import draws no finding; covered, internal, vacuous, opted-out and declared-kernel destination cases stay silent.

### 6.3 New `Drafted` rows (phase 6, `LLR-585..588`, `TC-695..698`)

#### `LLR-585` (`sr_refs = ["SR-159"]`, `Drafted`) — Role-tag grammar and single reader
- **Parent argument:** Directly parallels `LLR-396` (component-header grammar) and `LLR-581` (effective-contract reader) under `SR-159` ("Declared-architecture connectivity gaps are reported", scope rule: connectivity rules added at those sites sit under `SR-159`).
- **Title:** A file cites the interfaces it consumes or requests on header lines read through its type's comment carrier
- **Detail:** A file cites the interfaces it consumes or requests on header lines reading, once surrounding whitespace is removed, exactly Consumes or Requests, a colon, one space and a comma-separated list of one or more interface ids (IF- followed by digits), with optional whitespace after each comma and nothing else on the line. Only those two keywords are role tags; a file header may carry more than one line of either keyword, whose cited ids union per role. The header is the same comment carrier the file's type uses for its component declaration (a Python module's docstring; top-of-file hash comments for shell, command, PowerShell, TOML, INI, CSV and extensionless files; top-of-file REM lines for Windows batch files; the opening comment for Markdown); a line outside the carrier declares nothing. Any line inside the carrier opening with consumes or requests and a colon, in any letter case, that does not match the exact form is reported as malformed and declares nothing, while valid tag lines in the same header still parse. An unreadable or non-UTF-8 file yields no tags and raises nothing. One reader returns each file's parsed tags and malformed lines over the declared scan surface, and returns nothing when there is no scan surface (the scan profile in its files mode, or the declared source root absent).
- **Rationale:** Putting role citations in the same header carrier as the component declaration gives consumers and requestors one code-side home per file type, keeps malformed tag lines visible instead of silently dropped, and lets a file citing many interfaces wrap cleanly across multiple tag lines without continuation-line ambiguity.

| Clause (`LLR-585`) | Driving test (`TC-695`, `tests/test_role_home.py`) |
|---|---|
| exact `Consumes:` and `Requests:` syntax, single and comma-separated ids | `test_each_carrier_reads_role_tags_through_its_comment_syntax` |
| only those two keywords are tags; other colon-prefixed lines ignored | `test_non_role_header_lines_are_ignored` |
| multiple `Consumes:` / `Requests:` lines union per role | `test_multiple_tag_lines_union_per_role` |
| same carriers as component declaration; outside-carrier lines declare nothing | `test_each_carrier_reads_role_tags_through_its_comment_syntax`; `test_role_tags_outside_the_carrier_declare_nothing` |
| malformed lookalike line reported while valid lines in same header still parse | `test_malformed_role_tag_lines_are_reported_without_dropping_valid_ones` |
| unreadable or non-UTF-8 file yields empty tags without raising | `test_unreadable_or_non_utf8_file_yields_no_role_tags` |
| one surface reader over declared scan surface; nothing with no scan surface | `test_surface_reader_walks_declared_surface_and_is_empty_without_one` |

#### `TC-695` (`verifies = ["SR-159", "LLR-585"]`, `Drafted`, Unit, Smoke)
- **Method:** Read role tags across every supported file carrier (Python docstring, shell, command, PowerShell hash comments, TOML, INI, CSV, extensionless, batch REM below echo-off, Markdown opening comment), with single and comma-separated interface ids and multiple lines of each keyword; read lines with other keywords and lines placed outside each carrier (comment below docstring, later string, below top comment block, Markdown outside opening comment, mid-line, PowerShell help block, batch double-colon line); read each malformed lookalike shape (wrong case, missing space, empty list, semicolon, space-separated ids, trailing comma, non-interface id, trailing prose) both alone and beside a valid tag line; read an unreadable path and a non-UTF-8 file; and run the surface reader over a scanned project, in files mode, and with the source root absent.
- **Expected:** Every carrier returns the cited ids per role, multiple lines union cleanly, non-role lines and outside-carrier lines declare nothing, each malformed line is reported while valid sibling lines still parse, unreadable and non-UTF-8 files yield empty tags without raising, and the surface reader returns the surface's tags when scanned and nothing in files mode or with the source root absent.

#### `LLR-586` (`sr_refs = ["SR-157"]`, `Drafted`) — Five strict role-tag conformance findings
- **Parent argument:** Directly parallels `LLR-582` and `LLR-584` under `SR-157` ("Spine and work-registry rules fail the harness verdict", naming the at-fault item and gating its strict set, standing down under declared opt-outs).
- **Title:** Malformed, unplaced, self-citing, dead or unnamed role tags fail strict checking
- **Detail:** Over the declared scan surface, five role-tag faults are findings: a tag line that does not parse; a file carrying one or more parsed role tags whose header declares no valid live component; a parsed role tag naming an interface id no live row of the interface registry has, an example row's id included; a file with a valid live component role-citing an interface whose owner is that same component (an interface owned by an external party is not owned by any local component, so a far-side file citing it is valid); and a file with a valid live component role-citing a live interface owned by another component or an external party whose corresponding consumers or requestors cell does not name that file's component. Each finding names the file and the fault. The traceability check reports them as interface findings failing its strict run, and the trajectory check reports them as warnings on a plain run and errors failing its strict run. None appears when the process settings turn the interfaces check off, when there is no scan surface (files mode or absent source root), or when the interface registry is absent.
- **Rationale:** Allowing a role tag without a valid component, a dead id, a self-citation or an endpoint the row does not name would let code invent or misattribute seams outside design review; failing strict checks keeps the design row ahead of the code and preserves opt-out silence.

| Clause (`LLR-586`) | Driving test (`TC-696`, `tests/test_role_home.py`) |
|---|---|
| malformed tag line is a finding | `test_each_of_the_five_role_tag_findings_is_reported` |
| tag in file with no valid live component is a finding | same |
| dead id (including example id) is a finding | same |
| self-citation of own component's interface is a finding; external-owned far-side citation passes | same; `test_external_owned_far_side_citation_is_valid` |
| endpoint not named on row's matching side (missing or wrong role) is a finding | `test_each_of_the_five_role_tag_findings_is_reported` |
| traceability strict run fails; trajectory plain warns (exit 0) and strict errors (exit 1) | `test_role_tag_findings_fail_strict_trace_and_trajectory_checks` |
| stands down under interfaces-check opt-out, files mode, absent source root, absent registry | `test_role_tag_findings_stand_down_on_opt_out_no_surface_and_absent_registry` |

#### `TC-696` (`verifies = ["SR-157", "LLR-586"]`, `Drafted`, Integration, Smoke)
- **Method:** Build a two-component project and introduce each role-tag fault in turn: a malformed tag line, a tag in a file lacking a valid component declaration, a tag citing an unknown id and an example id, a file citing an interface its own component owns, and a file citing an interface owned by another component that omits the file's component or lists it on the opposite role; also test a far-side file citing an external-owned interface. Run both the traceability check under strict checking and the trajectory check plain and under strict checking; then repeat with the interfaces check turned off in process settings and through its legacy file, in files mode, with the source root absent, and with the interface registry absent.
- **Expected:** Each of the five faults produces a finding naming the file and fault, failing strict traceability and trajectory checks while warning with exit 0 on plain trajectory runs; the external-owned far-side citation passes cleanly; and the opt-outs, files mode, absent source root and absent interface registry each report no finding and exit 0.

#### `LLR-587` (`sr_refs = ["SR-157"]`, `Drafted`) — Per-endpoint role hand-over over `(parent, commit)`
- **Parent argument:** Directly parallels `LLR-583` (contract-body hand-over in the commit hook and merge slot) under `SR-157`.
- **Title:** Each non-self local role endpoint hands over on its own, and a commit losing its last citation or dropping a taken endpoint is refused
- **Detail:** Each non-self local endpoint on an interface row's consumers or requestors side hands over independently once at least one file on the declared scan surface whose valid live component declaration names that component carries the matching role tag; other untaken local endpoints on the same side, external endpoints, self-far endpoints whose component is the interface's owner, and the owner stay authored. For each interface whose row or valid citing files differ between a commit and a parent, the hand-over check compares the two trees: removing an untaken authored endpoint passes; an authored edit removing a handed-over endpoint from the row while at least one file of that component still cites it is refused as stale; when a handed-over endpoint loses its last matching citation — whether its tag was deleted, its file was removed, or its component declaration changed — the same commit must remove that endpoint from the row (or retire the row) or give the tag to another file of that component, or the commit is refused naming the cause and remedy; losing one of two citations passes; and introducing a tag for an endpoint the commit's row does not name is refused. Each refusal names the tree, interface, role, component, state and remedy, fails the commit hook's hand-over step (judging the index against its parent, and against the merge parent during a merge), and causes the merge slot to refuse the lane at a lane commit carrying one (judging every lane commit against each of its parents). A root commit, an index with no commit yet, an unchanged interface, and a repository whose process settings turn the interfaces check off are not judged.
- **Rationale:** Tracking hand-over per endpoint lets mixed sides migrate without losing sibling authored or external entries, while judging transitions against each parent prevents silently reverting a handed-over endpoint to authored state when its last citation disappears or editing away an endpoint code still cites.

| Clause (`LLR-587`) | Driving test (`TC-697`, `tests/test_role_home.py` + `tests/test_role_handover_git.py`) |
|---|---|
| independent per-endpoint hand-over on mixed sides; untaken local, external, self-far and owner stay authored | `test_mixed_side_hands_over_per_endpoint_leaving_untaken_and_external_authored` |
| authored removal of untaken endpoint passes | same |
| authored removal of handed-over endpoint while cited refused (`role-stale`) | `test_role_handover_transition_states_over_two_trees`; git `test_each_role_transition_fails_hook_step_and_passing_twin_passes` |
| last citation lost via tag deletion, file removal, or component change refused (`role-lost-citation`) naming cause & remedy | same (all 3 causes) |
| move to another file of same component, remove endpoint from row, retire row, or drop 1 of 2 citations passes | same |
| introducing tag for unnamed endpoint refused (`role-unnamed`) | same |
| unchanged interface not judged | `test_role_handover_leaves_unchanged_interface_alone` |
| refusal names tree, interface, role, component, state, remedy | `test_role_handover_line_names_tree_interface_role_component_state_and_remedy` |
| commit hook (index vs HEAD, merge vs HEAD + MERGE_HEAD), merge slot lane walk (all parents), root commit / no-commit index / opt-out not judged | git `test_each_role_transition_fails_hook_step_and_passing_twin_passes`; git `test_role_handover_merge_commit_and_lane_walk`; git `test_role_handover_skips_root_no_commit_and_interfaces_opt_out` |

#### `TC-697` (`verifies = ["SR-157", "LLR-587"]`, `Drafted`, Integration, Full)
- **Method:** Over pure two-tree inputs and real git repositories committing and staging in turn: exercise a mixed side holding a handed-over local endpoint, an untaken local endpoint, an external endpoint and a self-far endpoint; stage removing the untaken endpoint; stage removing the handed-over endpoint while cited and then restoring it; stage losing a handed-over endpoint's last citation in each of the three ways (deleting the tag, deleting the file, changing the component declaration) and each passing twin (moving the tag to another file of the component, removing the endpoint from the row, retiring the row, dropping only one of two citations); stage introducing a tag for an unnamed endpoint; test an unchanged interface, a merge in progress, a merge commit, a lane commit walk through the merge slot, a root commit, an index with no commit yet, and the interfaces-check opt-out.
- **Expected:** Removing the untaken endpoint, moving the citation, removing the endpoint with its last citation, retiring the row and dropping one of two citations pass; removing a handed-over endpoint while cited, each of the three ways of losing a last citation without row removal or move, and introducing an unnamed tag are each refused naming the tree, interface, role, component, state and remedy, failing the commit hook's hand-over step with exit 1 and refusing the lane at the merge slot; merge parents and lane commits are judged; and unchanged interfaces, root commits, an index with no commit yet and opted-out repositories pass unjudged.

#### `LLR-588` (`sr_refs = ["SR-159"]`, `Drafted`) — Untaken local endpoint warning
- **Parent argument:** Directly parallels `LLR-042` (warn-only connectivity advisories under `SR-159`).
- **Title:** Each non-self local interface endpoint no file has taken yet is reported as a warning
- **Detail:** For each live interface row and each live local component named on its consumers or requestors side that is not the interface's own owner and for which no file on the declared scan surface with a valid declaration of that component carries the matching role tag, the traceability check reports a non-gating advisory and the trajectory check prints a warning in both its plain and strict runs, naming the interface, the side and the component. Neither changes the exit code. Taken local endpoints, external endpoints and self-far endpoints whose component is the interface's owner are not reported. None appears when the process settings turn the interfaces check off, when there is no scan surface (files mode or absent source root), or when the interface registry is absent.
- **Rationale:** Reporting untaken local endpoints as warnings gives teams a live migration checklist toward full code-side hand-over without blocking early design-before-code rows, while excluding external and self-far endpoints avoids permanent unactionable noise.

| Clause (`LLR-588`) | Driving test (`TC-698`, `tests/test_role_home.py`) |
|---|---|
| untaken non-self local endpoint reported naming interface, side, component | `test_untaken_local_endpoint_warns_without_failing_strict` |
| non-gating in strict traceability and plain/strict trajectory checks (exit 0) | same |
| taken local, external, and self-far endpoints not reported | `test_taken_external_and_self_far_endpoints_draw_no_untaken_warning` |
| stands down under opt-out, files mode, absent source root, absent registry | `test_untaken_warnings_stand_down_on_opt_out_no_surface_and_absent_registry` |

#### `TC-698` (`verifies = ["SR-159", "LLR-588"]`, `Drafted`, Integration, Smoke)
- **Method:** Over a two-component project holding one untaken non-self local endpoint, one taken local endpoint, one external endpoint and one self-far endpoint (far side naming the owner), run the traceability check under strict checking and the trajectory check plain and strict; repeat under the interfaces-check opt-out, in files mode, with the source root absent, and with the interface registry absent.
- **Expected:** Only the untaken non-self local endpoint is reported, naming the interface, side and component, as an advisory/warning with exit 0 in every run; the taken, external and self-far endpoints draw no warning; and the opt-out, files mode, absent source root and absent registry each draw no warning and exit 0.

---

## 7. The RESYNC entry (Done-when 6)

Appended to `project-trajectory/RESYNC_PACK.md` §3 after the latest entry (anchored at the build branch's trunk base SHA, marked variant F's sixth entry, after WI-1025's entries):
- **Heading:** `### A file consuming or requesting an interface cites it with a role tag, and each local endpoint hands over from the row to code [since <trunk-base>]`
- **What changed:**
  1. **Role-tag grammar:** `Consumes: IF-###[, IF-### ...]` and `Requests: IF-###[, IF-### ...]` in the same header carrier as `Component:` (multiple lines allowed, only these two keywords), read by one surface reader (`role_home.role_tags` / `gen_arch_map.file_role_tags`).
  2. **Five strict conformance findings** (`trace.py --strict` interface findings; `check_trajectory.py` WARN plain / ERROR `--strict`): malformed tag line, tag in file lacking valid `Component:`, dead id (including `-000`), self-citation (interface owned by the file's own component; `external:`-owned far-side files are not self-citations), and endpoint not named on the row's matching side. All stand down under `[checks] interfaces_check = false`, in `[arch-map] mode = files`, with `[paths] src` absent, or with no interface registry.
  3. **Per-endpoint hand-over and citation-loss transition:** each non-self local `(IF, role, CMP)` hands over independently once a file of `CMP` carries the tag; other local endpoints on the same side stay authored (with a non-gating warning until taken); `external:` endpoints, self-far endpoints (`CMP == owner`), and `owner` stay authored permanently. Over `(parent, commit)` in `check.py --contract-handover` and the merge slot, removing a handed-over endpoint while cited (`role-stale`), losing a handed-over endpoint's last citation via tag deletion, file removal or `Component:` change without removing it from the row or moving the tag to another file of `CMP` (`role-lost-citation`), and introducing an unnamed tag (`role-unnamed`) fail the commit and refuse the lane; all stand down under `[checks] interfaces_check = false`.
  4. **Cover at the file:** once a `call` row's requestor endpoint hands over, `cross_component_findings` covers an import from a file of that component only when that importing file carries the matching `Requests:` tag (untaken requestors keep authored cover; no reverse import-graph check exists).
- **What an adopter does:**
  1. Overwrite the kit-owned files listed below.
  2. Run `python scripts/trace.py --strict` and `python scripts/check_trajectory.py --strict` — existing rows stay valid on day one because untaken local endpoints only warn and keep authored cover until taken.
  3. Component by component, add `Consumes: IF-###` / `Requests: IF-###` lines below `Component:` in each file that consumes or requests a non-owned local interface; for any cross-component import whose importing file lacks a `call` row owned by the imported component, mint the `call` row (or add the component to an existing one) before handing over that component's requestors.
  4. From then on, when deleting the last citing file/tag or changing a file's `Component:`, either move the tag to another file of the same component or remove that component from the row in the same commit.
- **Kit-owned files — overwrite:** `scripts/role_home.py` (new), `scripts/gen_arch_map.py`, `scripts/contract_home.py`, `scripts/arch_seams.py`, `scripts/trace.py`, `scripts/check_trajectory.py`, `scripts/kitlib/bootstrap_manifest.py`, `hooks/pre-commit` (step comment), `PROCESS.md` (§8, re-stamped in `byte-budget-guard`), `INTERFACES.template.md`, `scripts/README.md`, plus the migrated `scripts/` headers.
- **Project-owned files — edit:** source and listed header files (adding `Consumes:` / `Requests:` tags) and `docs/requirements/interfaces.toml` (only if adding any previously missing `call` row).

---

## 8. The tests, by module, red first, and smoke tier

Every new test is written **red first** against the pre-change code (or stub `role_home.py`), its failure recorded, then made green:

| Module | Tier | New tests (est.) | Test cases covered |
|---|---|---|---|
| `tests/test_role_home.py` (new) | **Smoke** | ~20 in-process | `TC-695` (grammar across all carriers, multiple lines, malformed lines, outside-carrier, non-role lines, unreadable/non-UTF-8, surface reader); `TC-696` (all 5 findings, external-owned far-side passing, strict `trace` & plain/strict `check_trajectory`, opt-out/files-mode/absent-src/absent-registry); `TC-697` (pure two-tree mixed side, `role-stale`, `role-lost-citation` ×3 causes, `role-unnamed`, moves/removals/retirements, unchanged interface, line format); `TC-698` (untaken warning, non-gating exit 0, taken/external/self-far silent, opt-out/vacuity) |
| `tests/test_role_handover_git.py` (new, added to `tests/conftest.py` `SLOW_MODULES`) | **Full** (0 smoke cost) | ~8 git integration | `TC-697` (hook step `check.py --contract-handover` failing on each refusing state and passing each twin; merge-in-progress `HEAD` + `MERGE_HEAD`; merge commit both parents; merge slot `lane_commit_walk` via `text_then_act.commit_handover_lines`; root commit, no-commit index, interfaces-check opt-out) |
| `tests/test_if_owner_component.py` (existing) | **Smoke** | +2 | `TC-067` (`test_handed_over_requestor_binds_cover_at_the_importing_file`, `test_a_requestor_tag_without_an_import_draws_no_finding`) |
| `tests/test_trajectory_arch.py` (existing) | **Smoke** | +1 | `TC-067` (`test_handed_over_requestor_untagged_sibling_warns_plain_fails_strict`) |

- **Smoke tier membership check:** `4238` collected at `831b767b7` + `~23` new smoke tests ≈ **`4261`**, leaving **`~144` tests of headroom** under `max-tests = 4405` (no re-stamp).
- **Importers and whole-tree checks to run before close-out:** every test module importing `gen_arch_map`, `contract_home`, `arch_seams`, `trace`, `check_trajectory`, `bootstrap_manifest`, plus `test_import_layers`, `test_module_size_ratchet`, `test_complexity_ratchet`, `test_dogfood_sync`, `test_smoke_budget`, `test_bootstrap`, and `run_menu.py smoke`.

---

## 9. Commit order on `maint/wi-1026` (one branch, one merge, one sitting)

Rebase/merge trunk carrying **WI-1102** first, and re-read the five `contract_home.py` functions listed in section 2.4 before writing code.

1. **Commit 1 — Two missing crossing `call` seams (if D1(a) confirmed):** add `IF-327` (`kitlib/guard_hooks.py`, `owner = CMP-009`, `requestors = ["CMP-008"]`, constrained by `LLR-322`) and `IF-328` (`plan_coverage.py`, `owner = CMP-006`, `requestors = ["CMP-008"]`, constrained by `LLR-069`), with their `Contracts:`/`Contract IF-###:` bodies, typed `request: ...; answer: ...` forms, `trace.py --bump-ids`, and regenerated `docs/interface-reference.md`.
2. **Commit 2 — Mechanism and red-first tests:** `gen_arch_map.py` (role-tag + text-header readers), `role_home.py` (new, CMP-006), `kitlib/bootstrap_manifest.py`, `contract_home.py` (`_judged` + `_touches`), `arch_seams.py` (`_file_call_cover`), `trace.py` and `check_trajectory.py` wiring, `tests/test_role_home.py`, `tests/test_role_handover_git.py`, `tests/conftest.py` (`SLOW_MODULES`), `tests/test_if_owner_component.py`, `tests/test_trajectory_arch.py`, and reviewed `tests/test_module_size_ratchet.py` re-stamps (for `gen_arch_map.py`, `trace.py`, `check_trajectory.py`). Green on `trace.py --strict` and `check_trajectory.py --strict` on its own (0 tags yet, authored cover still holds, untaken warnings non-gating).
3. **Commit 3 — Tagging migration across all 152 (+2) non-self local endpoints:** add `Consumes:` / `Requests:` header lines to the ~69 files across `CMP-006`, `CMP-007`, `CMP-008`, `CMP-009`. Verify `ast_same.py` shows 0 executable Python AST changes, `untaken_role_warnings` drops to `0`, and `trace.py --strict`, `check_trajectory.py --strict`, and `check.py --contract-handover` all pass clean.
4. **Commit 4 — Spine rows, docs, RESYNC, and close-out:** amend `LLR-067` and `TC-067`; mint `Drafted` `LLR-585..588` and `TC-695..698`; run `trace.py --bump-ids` and `trace.py --regen-evidence`; update `PROCESS.md` §8 (re-stamp `byte-budget-guard` in all tracked skill copies), `INTERFACES.template.md`, `docs/requirements/interfaces.toml` header, `hooks/pre-commit` step comment, `docs/registry-machinery-reference.md`, `docs/enforcement-audit.md`, `project-trajectory/scripts/README.md`, and `project-trajectory/RESYNC_PACK.md`; run `trunk_step.py --root . --regen`, `scripts/check_resync.py`, and `run_menu.py smoke`; write `## Deliverable` (including the authored-vs-generated table from section 4.2), move the spec via `spec_move.py`, and add `docs/log.d/WI-1026-if-roles-in-code.md`.

---

## 10. Decisions for the coordinator

- **D1. Two uncovered cross-component imports exposed by Cover-at-the-file (`coordinator_guard.py -> kitlib/guard_hooks.py` and `review_brief.py -> plan_coverage.py`).**
  - **(a) Recommended:** Authorize IF range **`IF 327–328`** to mint two typed crossing `call` rows (`IF-327` in `kitlib/guard_hooks.py`, `owner = CMP-009`, `requestors = ["CMP-008"]`, constrained by `LLR-322`; `IF-328` in `plan_coverage.py`, `owner = CMP-006`, `requestors = ["CMP-008"]`, constrained by `LLR-069`), preserving the operator's F-1 component partition.
  - **(b)** Mint only `IF-328` and reassign `kitlib/guard_hooks.py` from `CMP-009` to `CMP-008` (changes the operator-ruled F-1 table and `IF-315`'s `CMP-009` requestor note).
- **D2. Role cell check-only vs `trace.py --regen-roles`.**
  - **(a) Recommended:** Check-only (no `--regen-roles` CLI flag), plus pure `role_home.effective_sides` reader; avoids git-dependent state inside `trace.py`'s working-tree regenerators and avoids array-rewriting surgery in `arch_tags.write_cells`.
  - **(b)** Add `trace.py --regen-roles` reading `HEAD` and extending `arch_tags.write_cells` for TOML string arrays.
- **D3. Self-far endpoints (`CMP == owner`, 103 endpoints across 103 rows).**
  - **(a) Recommended:** Treat `CMP == owner` endpoints as permanently authored (same as `external:` endpoints and `owner`): never handed over and never warned as untaken, because Done-when 1 forbids self-citation.
  - **(b)** Warn on them as untaken (would emit 103 permanent unfixable warnings on trunk).
- **D4. S5 LLR amendments and new row split.**
  - **(a) Recommended:** Amend `LLR-067` and `TC-067` (and `LLR-322`/`LLR-069` `constrains` under D1(a)); leave `LLR-374`, `LLR-042` and `LLR-041` unchanged (no behavioural change, matching WI-1025 D13 and Row Rule 2); mint four single-obligation `Drafted` rows `LLR-585..588` and `TC-695..698`.
  - **(b)** Also amend `LLR-042` to absorb the untaken local endpoint warning (minting only `LLR-585..587` / `TC-695..697`).
- **D5. Module home and commit-hook step.**
  - **(a) Recommended:** New CMP-006 sibling `project-trajectory/scripts/role_home.py` (shipped in `kitlib/bootstrap_manifest.py`), with `contract_home._judged` calling `role_home.judge_role_handover` over its already-fetched git blobs so role hand-over rides the existing `contract-handover` step and merge-slot rider with zero extra git calls and automatic inheritance of WI-1102's opt-out guards.
  - **(b)** Fold all role-home code into `contract_home.py` (~560 SLOC combined, no new manifest file).
- **D6. Adding a new local endpoint to a row and tagging it in the same commit (`R0=F, T0=F, R1=T, T1=T`).**
  - **(a) Recommended:** Allow in one commit (unlike F-5's multi-line form text, a component id carries no prose to disguise, and `head`'s row names the endpoint).
  - **(b)** Refuse and require two commits (add endpoint to row first, add tag in the next commit).
- **D7. Single branch / single sitting (4 commits) vs sliced merges.**
  - **(a) Recommended:** One branch, one merge, one sitting (12 tokens, ~130K–180K chars, well under the ~400K sitting ceiling), structured as 4 clean commits.
  - **(b)** Split into two merged slices (mechanism first, migration second).
- **D8. Cover-at-the-file granularity (Done-when 5).**
  - **(a) Recommended (5A, exact spec wording):** A handed-over `call` row owned by `dst_cmp` covers an import from file `src` (in `src_cmp`) into any file of `dst_cmp` iff `src` carries `Requests: IF-###` (exposing only D1's 2 edges).
  - **(b) (5B, stricter, out of spec):** Also require `IF-###`'s contract body to live in `dst_file` itself (would expose 15 additional edges and require minting ~8 more IF rows).

## The coordinator's answers (2026-12-01)

The plan was written by the Antigravity CLI planner (Gemini Neon at high
effort; queue-drill hand-off §6). The coordinator confirmed D1's two
imports by reading them (`coordinator_guard.py`, CMP-008, imports
`kitlib.guard_hooks`, CMP-009; `review_brief.py`, CMP-008, imports
`plan_coverage`, CMP-006) and answers:

- **D1: (a).** IF-327 and IF-328 are authorized (the build's IF range is
  327 to 328), each a typed crossing `call` row as the plan describes, with
  LLR-322 and LLR-069 gaining the `constrains` links (routed-link
  amendments for the sitting). F-1's component table, the operator's
  ruling, is not changed.
- **D2: (a), check-only.** The row's side is derived from the tags (the
  pure effective-sides reader) and checked; an authored edit that differs
  from it is refused as stale. No regenerating command now: the Deliverable
  says so, and a writer is a later row if adopters ask for one.
- **D3: (a).** An endpoint naming the owner's own component stays authored,
  never handed over, never warned.
- **D4: (a),** on one condition: the builder re-reads LLR-374, LLR-042 and
  LLR-041 against the built code and records in the Deliverable why each
  stays true as written (rule 3); if one does not, amend it and say so.
- **D5: (a).** The new module joins CMP-006 and the bootstrap manifest; the
  role hand-over rides the existing hand-over step and merge-slot rider.
- **D6: (a).** A new local endpoint and its tag may land in one commit.
- **D7: (a).** One branch, one merge, one sitting; dry-compose the sitting
  after the merge.
- **D8: (a).** Cover at the file exactly as the spec words it; no
  body-location requirement.

The build starts after WI-1102 merges (both touch the hand-over's
per-parent judgement): the coordinator merges trunk into this branch first,
and the builder re-reads the five overlap points of section 2.4. Ids for the
build: LLR 585 to 588, TC 695 to 698, IF 327 to 328.
