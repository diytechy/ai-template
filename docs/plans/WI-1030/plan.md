# Implementation Plan — WI-1030 (F-10: Checks A and C, and `run.cmd audit` `arch` and `hats` parts with independent critique)

- **Work item:** `docs/work/queued/WI-1030-arch-audit-builds.md` (`planmode = "single"`, `priority = 3`, `safety_class = "ordinary"`, `buildtier = "medium"`)
- **Branch / base:** `maint/wi-1030`, cut from `refactor_again` at `c0bf33e5c`
- **Spec references:** `docs/plans/2026-10-11-review-churn/README.md` §12 (item 12, revision 35 F-call 7 & `run.cmd audit`, revision 8 empty-pool refusal, revision 24 hats batching), `docs/plans/2026-10-11-review-churn/item-11-value-domain-research.md` §3, `docs/rubrics/architecture-decomposition.md`, `docs/plans/2026-11-21-queue-drill/HANDOFF.md` §2, §3.8, §5, §7, §9
- **Allocated ID ranges:** `LLR-627`..`LLR-635` (plan uses `LLR-627`..`LLR-634`), `TC-747`..`TC-755` (plan uses `TC-747`..`TC-754`), `IF-333`..`IF-336` (plan uses all four, declared `Drafted`)

---

## 0. Architectural-Delta Analysis (`architecture-decomposition` skill)

`DELTA: within` — no new component and no new lifecycle mode class; adds one optional list key (`[audit] tools`) to `IF-022` (`docs/stack.ini`) and four `Drafted` interfaces (`IF-333`..`IF-336`) covering three new cross-component `call` edges and one `cli` surface across the four existing depth-0 components (`CMP-006`, `CMP-007`, `CMP-008`, `CMP-009`).

1. **Mode classes (A2):** None added to the spine or lane lifecycle. The audit is an on-demand stateless command; each mechanical bundle entry has the closed status domain `{ran, not-installed}`.
2. **Boundary value domains (A3, A6):**
   - `IF-022` (`docs/stack.ini`, `CMP-007`, existing `file` row): gains optional `[audit] tools` (multi-line shell commands, empty by default).
   - `IF-333` (`call`, `CMP-006` -> requested by `CMP-009`, `Drafted`): Check A domain advisories + Check C per-component dependency matrix + `trajectory_arch` mechanical bundle steps (`project-trajectory/scripts/arch_checks.py`).
   - `IF-334` (`call`, `CMP-008` -> requested by `CMP-009`, `Drafted`): audit critique session launcher from the enabled route pool + batched hats-brief composer (`project-trajectory/scripts/audit_session.py`).
   - `IF-335` (`call`, `CMP-008` -> requested by `CMP-009`, `Drafted`): audit critique finding parser and all-or-nothing intake filer (`project-trajectory/scripts/intake.py`).
   - `IF-336` (`cli`, `CMP-009` -> requested by `CMP-009`, `external:downstream adopter`, `Drafted`): on-demand audit CLI over the closed part set `{ruled-cover, arch, hats}` (`project-trajectory/scripts/audit.py`).
3. **Output × input dependency table (A4):**

| Output | Dependent inputs (choices / domain) | Notes / narrowing |
|---|---|---|
| Check A advisories & coverage notice (`arch_checks.py`) | Effective IF forms (`contract_home.effective_contracts`, 245 live forms); LLR `dimensions` + `out_of_domain` (395 live LLRs, 0 filled today); `[checks] interfaces_check` (2 choices) | Narrowed to 3 closed classes; zero-input `dimensions` always reported explicitly |
| Check C per-component DSM & missing endpoints (`arch_checks.py`) | AST import graph (`arch_inputs.arch_inventory`); `Component:` headers (`arch_inputs.component_headers`); live `CMP`/`IF` rows; `contract_homes`; `role_home.role_tags` + `effective_sides` | Read entirely inside `CMP-006`; crosses to `CMP-009` via one `IF-333` value |
| Dashboard suggestion HTML (`rendering/traj_arch_suggest.py`) | `IF-333` result (Check A + Check C) | Pure read-only HTML splice into How-SW; never imports `LIFECYCLE` or `gen_trajectory` |
| Audit mechanical findings bundle (`audit.py`) | Part selection (4 choices: none / 3 parts); `IF-333`; 5 built-in subprocess tools (`gen_open_items --ruled-cover`, `check_complexity`, `check_readability`, `check_dupes_census`, `gen_arch_map`, `hats.py audit`); `[audit] tools` | Writes only under untracked `out/audit/<ts>/` (or `--bundle-dir`); zero tracked writes |
| Critique session output (`audit_session.py`) | `docs/agents.toml` + `docs/agents-enabled` (pool state: empty/invalid vs eligible); bundle/rubric or hats roster + scoped needs + batch size; spine snapshot before/after | Refuses empty pool before launch; refuses any spine modification after launch |
| Minted WIs / OIs (`intake.py`) | Parsed fenced ` ```toml ` draft & open-item blocks; `docs/work/`, `docs/requirements/open-items.toml`, `docs/id-watermark` | One allocator via existing `_mint` / `_mint_open_item` / `bookkeeping.commit`, all-or-nothing |

4. **Component descent (A8):** Keeping the four depth-0 components whole is justified under A1/A7: Check A & Check C are read-only conformance rules belonging in `CMP-006` (`arch_checks.py`), session routing/launch & intake filing belong in `CMP-008` (`audit_session.py`, `intake.py`), and the audit CLI & dashboard panel belong in `CMP-009` (`audit.py`, `rendering/traj_arch_suggest.py`). Placing `traj_arch_suggest.py` as a sibling module in `rendering/` keeps `rendering/traj_views.py` (currently **992 SLOC** against `THRESHOLD = 1000` in `tests/test_module_size_ratchet.py`) from crossing the monolith threshold.

---

## 1. Check A — Well-Formed Value Domains (`arch_checks.py` in `CMP-006`)

### 1.1 Inputs and single-source readers
Check A reads exactly two sources and never bypasses their single readers:
1. **Effective interface forms:** `contract_home.effective_contracts(root)` (`LLR-581`, WI-1025) returning `{IF-ID: Contract(form, home)}`.
   - When one file states `Contract IF-NNN:`, `contract.form` is that body (never the row's stale `Data` cell).
   - When no file states a body (design-time), `contract.form` is the row's `Data` cell (`None` if empty).
   - When two or more files state bodies, `contract.form` is `None` (already a definition-gate error; skipped here).
   - Also accepts pre-loaded `contracts` / `ifs` / `llrs` for pure unit testing with `root=None` (matching `trace.if_data_advisories`).
   - Respects `[checks] interfaces_check = false` for the interface-form half (when opted out, forms are skipped and LLR `dimensions` still run if present).
2. **Design-row `dimensions` (and companion `out_of_domain`) cells:** each live (non-`-000`) row of `docs/requirements/low-level-requirements.toml` carrying a non-empty `Dimensions` cell, parsed through `kitlib.spine.parse_dimensions` (`LLR-418`, WI-1024).
   - If `parse_dimensions` raises `ValueError` or returns an unknown strategy, Check A skips that row (`coherence.constrains_findings` already fails `--strict` on it).
   - SR `permutations` cells are out of scope (0 of 142 live SRs carry one, and WI-1030 specifies interface forms and LLR `dimensions`).

### 1.2 Zero-input reporting (never silently empty)
Today on trunk, **0 of 395** live LLRs carry `dimensions` or `out_of_domain` (153 constrain an interface), while **245 of 245** live interfaces have effective forms in code bodies (`HANDOFF.md` §2 & §3.8).
- When `len(live_llrs) > 0` and `dimensions_count == 0`, Check A **judges interface forms alone** and emits one explicit coverage notice:
  `domain check (dimensions): 0 of <N> live design row(s) declare a dimensions cell — judged <M> interface form(s) only; dimensions half had no input`
- Symmetrically, when `len(live_ifs) > 0` (and `interfaces_check` is on) and `forms_count == 0`, it emits one notice that interface forms had no input.
- The coverage notice is kept in its own field (`coverage_notices`) separate from actual Check A findings (`findings`), so `domain-advisories=<N>` in `trace.py`'s summary line counts **actual domain findings only** (never inflated by 1 for the coverage notice), while both print on console (`WARNING (advisory): ...`), appear in `docs/test/report.md`, and render on the dashboard.

### 1.3 Exact definitions of the three closed classes (S3)
Any domain shape outside these three enumerated classes is not judged by Check A.

1. **`duplicate-label`** — Duplicate or case-folded (`strip().casefold()`) labels within one enumerated domain:
   - **On LLR `dimensions`:** within any `name=set{v1, v2, ...}` segment, two or more values equal after `strip().casefold()`.
   - **On IF effective form:** within any explicit enumeration extracted from the flattened form:
     - `set{a, b, ...}` or `{a, b, ...}` (must contain `,` so single `{placeholder}` tokens like `{py}` are ignored);
     - pipe-delimited option lists `a|b|...` (2+ `[A-Za-z0-9_][A-Za-z0-9_-]*` tokens joined by `|`);
     - middle-dot bare-token enumerations (`[prefix:] a · b · ...` where after stripping an optional leading `key:` from the first segment, all `>= 2` segments are single `[A-Za-z0-9_-]+` tokens, e.g., `IF-038`'s `[checks] subagent_gate: off · ask · deny`), OR exit-code/keyed middle-dot lists where every segment opens with a leading integer code (e.g., `0 pass · 1 fail · 1 other`) and two segments share the same code.
2. **`undeclared-catchall`** — A catch-all label from the closed case-insensitive set `CATCHALL_LABELS = frozenset({"unknown", "other", "misc", "else", "default"})` with no declared behaviour:
   - **On LLR `dimensions`:** a label inside `set{...}` whose `casefold()` is in `CATCHALL_LABELS`, when the LLR's `OutOfDomain` cell is empty.
   - **On IF effective form:** a label inside any parsed enumeration above (`set{...}`, `{...}`, `a|b|...`, bare-token `a · b · ...`) whose `casefold()` is in `CATCHALL_LABELS`, when **neither** (a) the form carries an inline behaviour clause attached to that label outside the token list (`<label>: <words>`, `<label> — <words>`, or `<label> (<words>)`), **nor** (b) at least one live LLR naming that interface in `Constrains` carries a non-empty `OutOfDomain` cell.
3. **`boolean-cluster`** — Clusters of booleans (`>= 2`) standing in for one domain:
   - **On LLR `dimensions`:** `>= 2` segments in one LLR's `dimensions` cell declared with type `bool` (`name=bool`; exact boundary: 1 is clean, `>= 2` fires).
   - **On IF effective form:**
     - `>= 2` explicit boolean declarations in the form (`bool`, `boolean`, `true|false`, `yes|no`, `true/false`, `yes/no`, `true or false`, `yes or no`, `set{true,false}`, `set{yes,no}` — exact boundary: 1 is clean, `>= 2` fires); **and** (pending **D1**)
     - `>= 2` `whether` boolean predicates within any single `;`-separated clause of the form (splitting on `;` prevents unrelated operations in a multi-operation `call` row from pooling).
   - *Empirical dry run on the 245 live forms of `c0bf33e5c`:* `duplicate-label` = 0, `undeclared-catchall` = 0, explicit `boolean-cluster` = 0, per-clause `whether >= 2` = **5 genuine advisory hits** (`IF-089` 3 switches, `IF-200` 2, `IF-246` 2, `IF-248` 2, `IF-294` 2).

### 1.4 Surfacing Check A (advisory only — never gates)
- **`trace.py` (`CMP-006`):**
  - `Findings` gains `domain_advisories` (actual findings) and `domain_coverage_notices` (zero-input notices).
  - `analyze(reg, args)` calls `arch_checks.domain_check(docs.parent, reg.ifs, reg.llrs, reg.interfaces_check)`.
  - `render_console`: appends `findings.domain_advisories + findings.domain_coverage_notices` to the `WARNING (advisory):` loop (compliant with `IF-001`, zero change to `IF-001`), and adds `domain-advisories=<N>` to the `Traceability:` summary line when `findings.domain_advisories` is non-empty.
  - `render_report`: adds `## Value-domain advisories (Check A, warn-only)` section to `docs/test/report.md` (compliant with `IF-146`).
  - `exit_code`: **unchanged** — Check A never causes a non-zero exit code, even under `--strict`.
- **Dashboard (`PROJECT_STATE.html`):** rendered inside the collapsible advisory block in the **How (SW architecture)** tab (`rendering/traj_arch_suggest.py`), showing finding count by class, each finding line, and the zero-input `dimensions` coverage notice.

---

## 2. Check C — Per-Component Dependency Matrix (`arch_checks.py` in `CMP-006`)

### 2.1 Graph construction (all inside `CMP-006`)
Check C reuses the exact existing `CMP-006` readers (zero duplicated parsing or resolution):
1. **Nodes & component grouping:** `arch_inputs.arch_inventory(root)` yields inventoried Python modules; `arch_inputs.component_headers(root)` yields `{repo_rel_path: CMP-ID}`; mapped to normalized module keys via `kitlib.spine.module_components` over `.py` files and intersected with live software components from `arch_inputs.load_cmps`.
2. **Intra-component import edges:** For each module `src` and each internal import token in `imports[src]`, resolve via `gen_arch_map.resolve_import(token, src_n, modules, packages)` (`gen_arch_map.package_paths`).
   - If `dst_n` is `None`: record in **missing endpoints** (`unresolved import`).
   - If `src_n` or `dst_n` lacks a live component header: record in **missing endpoints** (`unclassified module`).
   - If `src_n != dst_n` and both sit in the same single component `C`: add directed edge `(src_n, dst_n, "import")` to `C`'s matrix.
   - If they sit in different components `A != B`: record `(A, B)` in the component-level graph for cross-component cycle detection.
3. **Intra-component interface `file` and `requestor` edges:** Load live `IF` rows (`spine_carrier.load`), `homes = arch_interfaces.contract_homes(root) or {}`, and `scan = role_home.role_tags(root)` -> `cited = role_home.endpoints(scan.tags, scan.components)`.
   - For each live `IF` row `r`:
     - `owner = kspine.seam_owner(r)`, `home = homes.get(iid)`, `home_mod = norm_module(home)` if `home` is a `.py` file in `modules` else `None`.
     - Inspect `sides["consumers"] + sides["requestors"]` when `channel == "file"`, and `sides["requestors"]` for every other channel.
     - Skip `external:` endpoints (external actors are not intra-component code modules).
     - For each local endpoint `ep` in the same component as `owner`:
       - If `home is None`: record in **missing endpoints** (`IF-NNN (<channel>): owner <CMP> has no contract body file`).
       - Else if `home_mod is None`: record in **missing endpoints** (`IF-NNN (<channel>): owner contract home '<home>' is not a Python inventory module`).
       - Else if `not ep.files`: record in **missing endpoints** (`IF-NNN (<channel>): local <role> <CMP> has no file-level role tag`).
       - Else for each `f` in `ep.files`: if `f` resolves to `fm in modules` and `fm != home_mod`, add directed edge `(fm, home_mod, "file" | "requestor")` to `owner`'s matrix; else record `f` in **missing endpoints**.
     - Cross-component `file`/`requestor` edges (`ep.component != owner`, both live CMPs) also join the component-level graph for cross-component cycle detection.

### 2.2 Metrics, hub exclusion, and under-decomposition rule (W3 Autonomy first)
For each live software component `C` with `N >= 2` inventoried modules (a 0- or 1-module component is reported as vacuous, not under-decomposed):
1. **Propagation cost** (MacCormack et al. 2006): `reachable_ordered_pairs / (N * (N - 1))` over `C`'s directed union graph (`import` ∪ `file` ∪ `requestor`).
2. **Cross-component cycles:** Tarjan SCCs of size `>= 2` on the component-level directed graph.
3. **Hub exclusion & clustering (pending D2):**
   - `HUB_FRACTION = 0.20`; `hub_threshold = max(3, math.ceil(HUB_FRACTION * N))`.
   - A module in `C` is excluded as a **hub** when its intra-component **total degree** (`in_deg + out_deg`) `>= hub_threshold` (capturing both utility hubs like `agent_common` and orchestrator bus hubs like `agent_loop`/`integrate`/`dispatch`).
   - Over the remaining non-hub modules, compute undirected weakly connected components; partition into **non-trivial clusters** (size `>= 2`) and **isolates** (size 1).
4. **Under-decomposition candidate criterion (suggestion only):**
   A component is flagged as a candidate under-decomposed component when **either**:
   - **(a) Separable clusters:** hub exclusion leaves `>= 2` non-trivial clusters (size `>= 2`); **or**
   - **(b) Oversized coupled core:** `N > TOP_VIEW_MAX` (`10`) **and** propagation cost `>= 0.20`.
5. **Candidate ranking:** Sort candidate components descending by `(propagation_cost * N, len(nontrivial_clusters), N)` so dense, large components surface first.
   - *Measured on `c0bf33e5c` live tree:*
     - **#1 `CMP-008` (W3 Autonomy):** 56 modules, 201 edges, PC = `0.25`, 10 hubs, **2 non-trivial clusters** (sizes 42, 2), 42 missing/non-module endpoints -> **flagged (both triggers), ranks #1**.
     - **#2 `CMP-009` (W4 Human & adopter surfaces):** 23 modules, 24 edges, PC = `0.06`, 1 hub, **2 non-trivial clusters** (sizes 10, 2), 4 missing endpoints -> flagged (cluster trigger).
     - **#3 `CMP-007` (W2 Gatekeeper):** 23 modules, 7 edges, PC = `0.01`, 0 hubs, **3 non-trivial clusters** (sizes 4, 3, 2), 8 missing endpoints -> flagged (cluster trigger).
     - **`CMP-006` (W1 Registry & conformance):** 42 modules, 161 edges, PC = `0.17`, 5 hubs, 1 non-trivial cluster -> not flagged.

### 2.3 Rendering (dashboard suggestion ONLY — never gates)
- `project-trajectory/scripts/rendering/traj_arch_suggest.py` (`Component: CMP-009`, `Requests: IF-333`) renders `arch_suggestions_block(root)` as a collapsible `<details class="arch-suggest">` section spliced into the **How (SW architecture)** panel in `gen_trajectory.py` (directly before `</section>`, after flows; returns `""` when there are neither Check A advisories/notices nor any `>= 2`-module component matrix, keeping pre-code / small scaffolds byte-identical).
- Explicitly bannered: *"Advisory suggestions only (Check A & Check C) — never gates; evidence for independent critique against `docs/rubrics/architecture-decomposition.md`."*
- Contains:
  1. **Check A — Value-domain advisories** (count by class, list of advisories, and any zero-input `dimensions` coverage notice).
  2. **Check C — Per-component dependency matrix (suggestion only):**
     - Summary table of all live software components (ranked candidates first): component, modules, edges (`import`/`file`/`requestor`), propagation cost, hubs excluded, non-trivial clusters, candidate badge, missing-endpoint count.
     - Cross-component cycle summary (if any).
     - Per-component collapsible `<details>` showing: compact module-indexed DSM grid (`I`/`F`/`R` cell codes for import/file/requestor edges, CSS themed with existing `--surface`/`--border`/`--ink` tokens so light and dark themes stay legible), excluded hub list, cluster membership list, and the component's **Missing / unmapped endpoints** list.
  3. Any global missing endpoints (unresolved imports, unclassified modules).
- Never enters `trace.py` exit codes or `check.py` gates. `arch_checks.dsm_report(root)` formats the same data as plain text / JSON for the `arch` audit bundle.

---

## 3. The Audit's Argument (`run.cmd audit [part]`)

### 3.1 `run_menu.py` already forwards arguments — zero changes needed
Inspected `project-trajectory/scripts/run_menu.py` (lines 209, 318–345) and `run.{cmd,sh,command}` / `run.template.{cmd,sh,command}`:
- `run.cmd audit arch` calls `run_menu.py audit arch` -> `argparse.REMAINDER` captures `["arch"]` -> `launch(command, ["arch"])` appends `_quote_extra(["arch"])` as quoted data values on both Windows and POSIX.
- `run.cmd audit hats --needs SN-001,SN-002` forwards `["hats", "--needs", "SN-001,SN-002"]` cleanly.
- `run.cmd audit` forwards `[]`.
- **Result:** `run_menu.py` and the `run.*` launchers need **no modification**.

### 3.2 Closed part set in `project-trajectory/scripts/audit.py` (`CMP-009`)
- `PARTS = ("ruled-cover", "arch", "hats")` (in that exact order; `smoke` retired with WI-1113).
- Positional arguments: `part` (`nargs="*"` parsed explicitly so `len(parts) > 1` or `parts[0] not in PARTS` produces one clear refusal):
  - **0 positional args:** runs `("ruled-cover", "arch", "hats")` in order.
  - **1 positional arg in `PARTS`:** runs only that part.
  - **Any other positional arg (including `smoke`) or `>= 2` positional args:** prints `audit: unknown audit part ... — valid parts: ruled-cover, arch, hats` to stderr, exits **2**, runs nothing.
- Named options:
  - `--root DIR` (default `.`)
  - `--mechanical-only` (run mechanical half only, write bundle, skip judgement sessions — useful offline and in tests)
  - `--bundle-dir DIR` (default `out/audit/<YYYYMMDD-HHMMSS>/`)
  - `--route ENTRY` (optional pinned enabled entry from `docs/agents-enabled`)
  - `--needs SPEC` (default `all`; single `SN-NNN` or comma/semicolon-separated set for `hats` judgement; repeatable `--need` accepted or single `--needs` — keep one option `--needs` taking `all`, `SN-001`, or `SN-001,SN-002`)
  - `--batch-size N` (default `4`, positive integer `>= 1` for `hats` judgement)
  - `--no-file` (write judgement output into bundle without calling intake; default files through intake)
- `docs/stack.ini` `[run]` updates `audit = python project-trajectory/scripts/audit.py` and `audit.desc`.
- `project-trajectory/stack.ini.template` `[run]` ships `audit = python scripts/audit.py` and `audit.desc` (see **D3** for active vs commented `[run]`).

---

## 4. The `arch` Part (`audit.py` + `arch_checks.py` + `audit_session.py` + `intake.py`)

### 4.1 Declared audit-tool list (`docs/stack.ini` `[audit]`, **D4**)
- Home: `[audit]` section in `docs/stack.ini` and `project-trajectory/stack.ini.template`:
  ```ini
  [audit]
  # Optional stack-specific hygiene tools run by `run.cmd audit arch` (empty by
  # default; one shell command per line, supporting {py}, {src}, {tests}).
  # Tools are yours to install; a declared tool that is not installed is reported
  # in the findings bundle, never failed. Swap for your stack, e.g.:
  #   npx jscpd {src}
  #   npx knip
  #   {py} -m vulture {src}
  #   lizard {src}
  #   {py} -m radon cc {src}
  #   shellcheck scripts/*.sh
  tools =
  ```
- Read by `audit.read_audit_tools(root)` via `kitlib.config.read_stack_ini`: absent section or blank value -> `[]`. A malformed `docs/stack.ini` refuses loudly (exit 2).
- **Absent-tool detection (reported, not failed):**
  - Expand `{py}` (`sys.executable`), `{src}`, `{tests}` (from `[paths]`), split with `kitlib.config.split_cmd`.
  - If command is `<py> -m <mod> ...` (where `<py>` matches `sys.executable`, `python`, `python3`, `py`): probe module presence via `subprocess.run([sys.executable, "-c", "import importlib.util, sys; sys.exit(0 if importlib.util.find_spec(sys.argv[1]) else 1)", mod])`.
  - Otherwise check `shutil.which(argv[0])` or `(root / argv[0]).is_file()`.
  - If absent (or if execution raises `FileNotFoundError`): record `status = "not-installed"`, `exit_code = None`, `output = "declared audit tool not installed: <cmd>"` in the bundle and continue (exit code stays 0).
  - If installed and returns non-zero: record `status = "ran"`, `exit_code = <rc>`, captured stdout+stderr, and continue (never abort remaining steps).

### 4.2 Mechanical half & findings bundle
Runs all 7 built-in instruments + each declared `[audit] tools` line (no model called, zero tracked files edited):
1. **`trajectory_arch`** (in-process via `arch_checks.mechanical_arch_steps(root)` inside `arch_inputs.inventory_scope()`): runs `interface_findings`, `contract_body_findings`, `unchecked_contract_rows`, `component_findings`, `spec_interface_findings`, and `contract_home.stale_summary`; `exit_code = 0` if clean else `1` (recorded, never failing the audit).
2. **`check_a`** (in-process via `arch_checks.domain_check_report(root)`): Check A advisories + zero-input coverage notice; `exit_code = 0`.
3. **`check_c`** (in-process via `arch_checks.dsm_report(root)`): Check C per-component dependency matrix, propagation cost, hubs, clusters, ranking, cross-component cycles, missing endpoints; `exit_code = 0`.
4. **`check_complexity`** (subprocess): `{py} <scripts>/check_complexity.py --root <root> --mode report`.
5. **`check_readability`** (subprocess): `{py} <scripts>/check_readability.py --root <root>`.
6. **`check_dupes_census`** (subprocess): `{py} <scripts>/check_dupes_census.py --root <root>`.
7. **`gen_arch_map`** (subprocess): `{py} <scripts>/gen_arch_map.py --root <root> --src <src> --backlink-coverage`, PLUS renders the live module map & dependency diagram into `<bundle_dir>/arch-map.md` (an untracked scratch file carrying the `MODULE MAP` / `DEPENDENCY DIAGRAM` markers) via `--doc <bundle_dir>/arch-map.md --src <src> --mode <mode> --interfaces docs/requirements/interfaces.toml`, leaving all tracked files untouched.
8. **Each line of `[audit] tools`:** `declared:<1..k>` with absent-tool detection above.

**Findings bundle home & format:**
- Directory: `out/audit/<YYYYMMDD-HHMMSS>/` (gitignored; `out/audit/` added to `project-trajectory/gitignore.template`), or `--bundle-dir <dir>`.
- Files:
  - `bundle.json`: structured JSON (`{"created_utc", "root", "parts", "steps": [{"name", "command", "status", "exit_code", "output"}, ...]}`).
  - `findings-bundle.md`: human/LLM-readable Markdown digest of every step's status, exit code, and output.
  - `arch-map.md`: generated scratch module map & dependency diagram (when `arch` runs).
  - `arch-critique-brief.md` / `arch-critique-output.md` (when judgement runs).

### 4.3 Judgement half (`audit_session.py` in `CMP-008` + `intake.py` in `CMP-008`)
1. **Route pool selection (revision 8 — no fallback):**
   - `audit_session.select_audit_route(root, requested_entry=None, tier="strong")`:
     - Loads `docs/agents.toml` (`agent_route.load_registry`) and `docs/agents-enabled` (`agent_route.load_enabled_entries`).
     - Refuses with exit code **2** (naming `docs/agents-enabled` / `docs/agents.toml` and stating no fallback to `[agent-loop]`/`AGENT_CMD` occurs) if: `docs/agents-enabled` is absent, empty (blank/comments only), unreadable (`EnabledUnreadable`), has annotation errors, has unresolvable entries, `docs/agents.toml` has errors, a requested `--route` is not on `docs/agents-enabled`, or `agent_route.select(..., tier=tier, weights=phase_weights(w, "CRITIQUE"))` returns `None`.
2. **Independent session launch (`session_service.call`):**
   - Builds `session_service.Call(root=..., role="AUDIT-ARCH", template=..., model=..., prompt=brief, provider=..., tier=..., route_id=..., source_event="audit:arch", attempt_id=..., env=session_service.entry_env(...), timeout=..., idle_timeout=900, runner=runner)` (accepting an optional injectable `runner` for deterministic tests without calling any model!) and runs `session_service.call(call)` (so usage accounting & session logs flow through the one session service, `out/sessions/spool/` outside a lane).
3. **What the `arch` judgement session reads:**
   - The composed brief (`arch-critique-brief.md`) embeds the `findings-bundle.md` path & content (with bounded excerpt if huge, full path named), names `docs/rubrics/architecture-decomposition.md` and `skills/audit-critique/SKILL.md` (or `project-trajectory/skills/audit-critique/SKILL.md` in this repo), lists the live architecture registries (`docs/requirements/components.toml`, `docs/requirements/interfaces.toml`, `docs/runtime-flows.md`), instructs the critic to **rank components by what a refactor would gain**, emit findings as fenced ` ```toml ` candidate work-item drafts (`[draft]` / flat WI fields) or standalone `[open_item]` briefs, and **write nothing to the spine**.
4. **Spine-immutability guard:**
   - Before launch and immediately after launch, `audit_session.py` snapshots SHA-256 digests of every file under `docs/requirements/` and `docs/test/` (and `docs/runtime-flows.md`).
   - If any file was added, removed, or modified by the critique session, `audit_session.py` **refuses** the session output (naming the modified paths, exit 1) and **files nothing** through intake.
5. **Filing through `intake.py` (`IF-335`):**
   - `intake.parse_audit_findings(text, where)` extracts fenced ` ```toml ` blocks (reusing `intake._fenced_blocks`), partitioning each block into either a candidate work-item draft (validated via `intake._draft_refusal`, plus optional embedded `[open_item]`) or a standalone open-item brief (`[open_item]` table alone, validated via `intake._open_item_refusal`). Any malformed block returns a refusal naming block index and cause.
   - `intake.mint_audit_findings(root, drafts, open_items, label)` mints candidate WIs via `intake._mint` and standalone pending open items via `intake._mint_open_item` inside ONE `bookkeeping.commit` (raising `docs/id-watermark` via `trace.bump_watermark`, all-or-nothing — any refusal mints nothing).

---

## 5. The `hats` Part (`audit.py` + `audit_session.py`)

### 5.1 Mechanical half
- Runs `{py} <scripts>/hats.py --root <root> audit` as a subprocess, capturing stdout/stderr and exit code into `bundle.json` and `findings-bundle.md` (`step.name = "hats_audit"`).

### 5.2 Judgement half (revision 24 — batched needs, launch scope)
1. **Roster & needs loading (`audit_session.py`):**
   - Loads `roster = hats.load(root)`. If `roster == []` (absent `docs/requirements/hats.toml`): opt-out — print notice, launch no session, exit 0. If `hats.HatsError`: refuse loudly, exit 1.
   - Loads live (non-`-000`) needs via `spine_carrier.load_needs(Path(root) / hats.NEEDS_REL)` and live SRs via `spine_carrier.load(Path(root) / "docs/requirements/system-requirements.toml", "SR-ID", keep_examples=False)`. If 0 live needs: print vacuous notice, launch no session, exit 0.
2. **Launch scope (`--needs`):**
   - `all` (default): all live needs in registry order.
   - One need (`SN-001`) or comma/semicolon-separated set (`SN-001,SN-002`): deduplicated in requested order; any token not matching a live need id (including `-000` examples or unknown ids) is **refused with exit code 2** before any session launches, naming the bad id(s).
3. **Batching (`--batch-size`, default `4`, D7):**
   - Non-positive (`<= 0`) or non-integer batch size is **refused with exit code 2** before any session launches.
   - Partitions the scoped needs into consecutive chunks of size `<= batch_size` (e.g., 31 live needs at default 4 -> 8 batches of 4,4,4,4,4,4,4,3).
4. **Per-batch independent session:**
   - First validates the enabled route pool once before launching batch 1 (empty pool refuses exit 2 before launching anything!).
   - For each batch `i` of `M`:
     - For each need in the batch, evaluates applicable hats through `hats.applicable(roster, hats.context_from_need(need))` (the one evaluator!), gathers every live SR whose `SN-Refs` cites that need, and renders the hats questions via `hats.brief_block(app)`.
     - Composes `hats-critique-batch-<i>-brief.md` referencing `skills/audit-critique/SKILL.md`, asking one question per applicable hat: *"does the failure it `listens_for` stand unaddressed in this need's SRs?"*, instructing that missing obligations yield an SR candidate work item under that need naming the hat for `hat_refs` (or an open item for an operator call), and forbidding any edit to the spine.
     - Launches one independent session (`role="AUDIT-HATS"`, `source_event=f"audit:hats:batch-{i}"`) via `session_service.call`, checks spine immutability before and after, parses ` ```toml ` finding blocks, and files all valid findings through `intake.mint_audit_findings`.

---

## 6. The Critique Skill (`audit-critique`)

- **Home:** `project-trajectory/skills/audit-critique/SKILL.md` (`scope: kit`), shaped like `project-trajectory/skills/render-dashboard-critique/SKILL.md`.
- **Frontmatter:**
  - `name: audit-critique`
  - `description:` concise, >= minimum description length (over 60 chars, naming both `arch` and `hats` audit critique triggers, rubric citation, and intake filing).
  - `stacks: [any]`, `domains: [any]`, `phases: [dev, gate]`, `tags: [audit, architecture, decomposition, hats, critique, intake]`, `scope: kit`.
- **Contents:**
  1. **When this applies:** on-demand `run.cmd audit` judgement halves (`arch` and `hats`); never routine commits/gates; read-only on the spine.
  2. **Shared rules:** independent session from enabled route pool (empty pool refuses); never judge on a crashed run without noting it, while treating `not-installed` declared tools as unrun evidence rather than defects; **never edit any spine file** (`docs/requirements/`, `docs/test/`, `docs/runtime-flows.md`); file every finding as a fenced ` ```toml ` candidate work-item draft or `[open_item]` block for intake.
  3. **Architecture critique procedure (`arch`):** read findings bundle + `components.toml` + `interfaces.toml` + `runtime-flows.md`; judge strictly against `docs/rubrics/architecture-decomposition.md` **by anchor id (`A1`–`A8`, `B1`–`B4`)** without restating anchor definitions; treat Check A and Check C as evidence only (calling a component under-decomposed requires a candidate cut argued under `A7`; keeping a scope whole is a valid outcome); rank components by expected refactoring gain; emit intake blocks.
  4. **Perspectives critique procedure (`hats`):** read `hats.py audit` worksheet (unknown tags are defects; zero-reach hats and zero-conditional-hat needs are questions, not automatic findings); for each need in the batch, put each applicable hat's `asks` and `listens_for` to that need's SRs; emit an SR-candidate work item (naming the need and the hat for `hat_refs`) or an open item for each unaddressed failure; write nothing to the spine.
- **Sync & index regeneration:**
  - Regenerate `project-trajectory/skills/INDEX.csv` via `.venv/Scripts/python.exe project-trajectory/scripts/gen_skills_index.py --skills project-trajectory/skills`.
  - Sync per-agent copies (`.claude/skills/audit-critique/SKILL.md`, `.agents/skills/audit-critique/SKILL.md`) via `.venv/Scripts/python.exe project-trajectory/scripts/bootstrap.py --dest . --sync`, verified with `gen_skills_index.py --skills project-trajectory/skills --check` and `--check-agents`.

---

## 7. Spine and Interface Rows (Full Text, Verified Under the Three Row Rules)

### 7.1 Assessment of the re-cut LLRs named in S5
Inspected against trunk `c0bf33e5c` (post-F-8 `WI-1028`):
- **`LLR-047`** (`SR-046`, run capability menu reader): already clean of code names and already specifies trailing-argument forwarding; `run_menu.py` does not change. **No edit needed.**
- **`LLR-370`** (`SR-148`, ruled open-item cover): already clean of code names; `gen_open_items.py --ruled-cover` does not change. **No edit needed.**
- **`LLR-168`** (`SR-155`, hats roster reader) and **`LLR-251`** (`SR-213`, `speaks_for` validation): `hats.py` does not change. **No edit needed.**
- **`IF-022`** (`docs/stack.ini`, `CMP-007`, existing `file` row): `Contract IF-022:` in `docs/stack.ini` gains one clause (`[audit] tools, optional shell lines run by the architecture audit, empty by default`), and `docs/requirements/interfaces.toml` is regenerated via `trace.py --regen-forms` in the same commit (passes `contract-handover` because the body already exists on both sides of the commit).
- **Parent SRs (`SR-159`, `SR-161`):** see **D5** on whether to keep both untouched (default, matching S5 and F-1..F-7) or add one clause to each before the sitting.

### 7.2 Cross-component edge map & contract hand-over check
Every new cross-component import is covered by a `call` interface row whose `Contract IF-NNN:` block lives in a file declaring the row's `owner` component, and whose importing file in `CMP-009` declares `Requests: IF-NNN`:

| Importing file (component) | Imported module (component) | Interface row | Contract home file | Role tag on importer |
|---|---|---|---|---|
| `rendering/traj_arch_suggest.py` (`CMP-009`) | `arch_checks.py` (`CMP-006`) | `IF-333` (`call`, `Drafted`) | `arch_checks.py` (`CMP-006`) | `Requests: IF-333` |
| `audit.py` (`CMP-009`) | `arch_checks.py` (`CMP-006`) | `IF-333` (`call`, `Drafted`) | `arch_checks.py` (`CMP-006`) | `Requests: IF-333` |
| `audit.py` (`CMP-009`) | `audit_session.py` (`CMP-008`) | `IF-334` (`call`, `Drafted`) | `audit_session.py` (`CMP-008`) | `Requests: IF-334` |
| `audit.py` (`CMP-009`) | `intake.py` (`CMP-008`) | `IF-335` (`call`, `Drafted`) | `intake.py` (`CMP-008`) | `Requests: IF-335` |
| `audit_session.py` (`CMP-008`) | `spine_carrier.py` (`CMP-006`) | `IF-102` (existing `call`) | `spine_carrier.py` (`CMP-006`) | `Requests: IF-102` |
| CLI callers (`CMP-009`, `external:downstream adopter`) | `audit.py` (`CMP-009`) | `IF-336` (`cli`, `Drafted`) | `audit.py` (`CMP-009`) | n/a (`cli`) |

*(Subprocess calls to `gen_open_items.py`, `check_complexity.py`, `check_readability.py`, `check_dupes_census.py`, `gen_arch_map.py`, and `hats.py` introduce no Python import edges. Every new `IF-NNN` row and its `Contract IF-NNN:` body are introduced in the same commit with verbatim matching `data` text under `normal_form`, passing `contract_home._introduced`.)*

### 7.3 Full text of new interface rows (`IF-333`..`IF-336`, `Drafted`)
*(All four verified against `contract_home.call_form_findings` and `trace_text.no_code_findings` = 0 findings.)*

```toml
[interface.IF-333]
channel = "call"
owner = "CMP-006"
requestors = ["CMP-009"]
data = """request: a repository root, optionally with interface forms and design rows already read; answer: the value-domain advisories across the three closed classes with any zero-input coverage notice, and, per live software component, its module dependency matrix from internal imports and interface file and requestor edges, propagation cost, excluded hubs, non-trivial clusters, cross-component cycles, under-decomposition ranking and missing endpoints"""
notes = "Read-only architecture-decomposition advisories and per-component dependency matrix crossing from conformance to human surfaces."
status = "Drafted"

[interface.IF-334]
channel = "call"
owner = "CMP-008"
requestors = ["CMP-009"]
data = """request: a repository root, an audit part choosing architecture or perspectives, a findings bundle or perspective scope with a positive batch size, and an optional pinned enabled route entry; answer: the selected route and each launched independent critique session outcome text, or a refusal naming an empty, absent, unreadable or ineligible route pool, an unreadable perspective roster, an unknown need identifier or an unauthorized spine edit"""
notes = "Audit critique session launcher and batched perspective-brief composer drawn from the enabled route pool."
status = "Drafted"

[interface.IF-335]
channel = "call"
owner = "CMP-008"
requestors = ["CMP-009"]
data = """request: a repository root, one critique session output text or validated candidate work-item drafts and standalone open-item briefs, and an audit label; answer: the parsed candidate drafts and open-item briefs, or the minted work-item and open-item identifiers with their repository paths, and any refusal naming an invalid block or commit error with nothing minted"""
notes = "All-or-nothing audit finding intake mint for candidate work items and standalone pending open items."
status = "Drafted"

[interface.IF-336]
channel = "cli"
owner = "CMP-009"
requestors = ["CMP-009", "external:downstream adopter"]
data = """no positional argument runs all three audit parts in order: ruled-cover, arch, hats · one positional part name from the closed set ruled-cover, arch or hats runs that part alone · any other positional argument or extra part name exits 2 naming the closed set · optional repository root, mechanical-only switch, findings bundle directory, enabled route entry, perspective need scope (one need, a set or all) and positive batch size"""
notes = "On-demand audit command surface invoked through the run menu."
status = "Drafted"
```

### 7.4 Full text of new design rows (`LLR-627`..`LLR-634`, `Drafted`)
*(All eight verified against `trace_text.no_code_findings`, `trace.form_findings` (as `Accepted`), `trace.provenance_findings`, `trace_text.provenance_advisories`, and `trace_text.paraphrase_advisories` = 0 findings.)*

```toml
[design.LLR-627]
sr_refs = ["SR-159"]
title = "Value-domain well-formedness advisories over effective interface forms and design-row dimensions"
detail = """Reads each live interface's effective form through the effective-contract reader and each live design row's dimensions cell through the permutation parser, reporting findings strictly in three closed classes: duplicate or case-folded labels within one enumerated domain; a catch-all label from the closed set unknown, other, misc, else or default with no declared behaviour (no inline behaviour clause on the form and no out-of-domain cell on a constraining design row, or no out-of-domain cell on the design row carrying the dimensions cell); and a boolean cluster of two or more boolean dimensions on one design row or two or more boolean declarations on one interface form or clause. Any domain shape outside those three classes is not judged. When live design rows exist and none carries a dimensions cell, the check judges interface forms alone and emits an explicit coverage notice naming the zero-input dimensions count rather than reporting a clean pass. All findings and coverage notices appear in the traceability advisory output and report without ever affecting the strict exit code, and render as an advisory block on the trajectory dashboard's software-architecture view."""
rationale = """Value-domain defects hide missing cases and illegal flag combinations before implementation, while gating on them strictly would break legitimate orthogonal flags; reading through the effective-contract reader keeps design-time and post-code forms consistent, and reporting zero dimensions input prevents an empty check from looking clean."""
test_refs = "(see TC-747)"
status = "Drafted"
phase = 6
constrains = ["IF-333"]

[design.LLR-628]
sr_refs = ["SR-159"]
title = "Per-component dependency matrix dashboard suggestion with missing-endpoint reporting"
detail = """Groups inventoried source modules by each file's component header and constructs, for each live software component with at least two modules, a directed dependency matrix from intra-component imports plus intra-component interface file-channel and requestor edges. Computes each component's propagation cost as the fraction of ordered distinct module pairs connected by a directed path, identifies cross-component dependency cycles, excludes hub modules whose intra-component degree meets or exceeds the hub threshold (at least three and at least one fifth of the component's module count, rounded up), and extracts remaining non-trivial weakly connected clusters of two or more modules. Marks a component as an under-decomposition candidate when hub exclusion leaves two or more non-trivial clusters or when the component exceeds the ten-module top-view bound with propagation cost at least one fifth, ranking candidates by structural coupling. Records every missing or unmapped endpoint — an unresolved import, an unclassified module lacking a live component header, an untaken local file or requestor endpoint, or a non-module contract home — in an explicit list rather than assuming graph completeness. Renders strictly as an advisory suggestion block on the trajectory dashboard's software-architecture view and never gates any check."""
rationale = """A component dependency matrix highlights candidates where one component hides separable or overly coupled sub-decisions without forcing a cut; because static imports miss file handoffs and subprocess calls, reporting missing endpoints and keeping the view suggestion-only prevents noisy false gates."""
test_refs = "(see TC-748)"
status = "Drafted"
phase = 6
constrains = ["IF-333"]

[design.LLR-629]
sr_refs = ["SR-046", "SR-159", "SR-161"]
title = "On-demand audit part selection over the closed set of ruled-cover, architecture and perspectives"
detail = """Invoked through the run menu's audit capability, accepts either no positional part argument — running the ruled-cover, arch and hats parts in that exact order — or one positional part name from the closed set ruled-cover, arch and hats, running only that part. Refuses any argument outside that closed set and refuses more than one positional part name, printing the closed set on the error stream, exiting with code 2 and running no part. Ships the audit capability in the run-menu template and this repository's stack profile so adopters gain it with no mandatory migration."""
rationale = """A closed part set keeps manual audits predictable and prevents typos or unknown part names from silently succeeding or running unintended sessions."""
test_refs = "(see TC-749)"
status = "Drafted"
phase = 6
constrains = ["IF-336"]

[design.LLR-630]
sr_refs = ["SR-159"]
title = "Architecture audit mechanical half and declared optional audit tools"
detail = """Runs the architecture audit's mechanical instruments without launching any model: the architecture conformance checks, the value-domain advisories, the per-component dependency matrix, the complexity census in report mode, the per-change readability report, the duplicates census, and the architecture-map report, plus every optional command listed under the stack profile's audit-tools declaration (empty by default). Writes every instrument's status, exit code and captured output into one untracked findings bundle under the audit output directory without modifying any tracked repository file. Detects when a declared optional tool's executable or interpreter module is absent and records it in the bundle as not installed rather than failing the audit, and records non-zero exit codes from installed tools without aborting the remaining steps."""
rationale = """Bundling all built-in and adopter-declared hygiene outputs into one artifact gives an independent critic reproducible evidence while preserving the kit's install-nothing posture for third-party tools."""
test_refs = "(see TC-750)"
status = "Drafted"
phase = 6
constrains = ["IF-022", "IF-336"]

[design.LLR-631]
sr_refs = ["SR-159"]
title = "Architecture audit independent judgement half against the decomposition rubric"
detail = """Composes a critique brief over the architecture mechanical findings bundle, the live component and interface registries, the authored runtime flows, the architecture-decomposition rubric and the audit-critique skill, instructing the session to rank components by expected refactoring gain and emit candidate work items or open items without editing any spine file. Launches one independent session through the audit session launcher from the enabled route pool and hands any emitted finding blocks to the audit intake filer."""
rationale = """Separating mechanical measurement from rubric-guided judgement ensures that metrics inform refactoring priority without turning noisy heuristics into automated gates or unreviewed spine edits."""
test_refs = "(see TC-751)"
status = "Drafted"
phase = 6
constrains = ["IF-334"]

[design.LLR-632]
sr_refs = ["SR-161"]
title = "Perspectives audit mechanical worksheet and batched judgement sessions"
detail = """Runs the perspectives applicability worksheet mechanically into the findings bundle, then resolves the judgement launch scope over live stakeholder needs: all live needs by default, one named need, or a named set of needs, refusing any unknown or example need identifier with exit code 2 before launching any session. Partitions the selected needs into ordered batches of at most the declared batch size (default four, refusing a zero or negative size with exit code 2). For each batch, computes each need's applicable perspectives through the roster's single evaluator, composes a brief pairing each need with its system requirements and applicable perspective questions to ask whether each listened-for failure class stands unaddressed, launches one independent critique session per batch from the enabled route pool, and hands emitted findings to intake. Skips judgement cleanly with exit code 0 when the perspective roster is absent or no live needs exist, and refuses loudly when an existing roster fails to parse."""
rationale = """Rechecking perspectives in small batches keeps each critique brief bounded so new or widened roster perspectives catch unaddressed system-requirement gaps without exhausting session context."""
test_refs = "(see TC-752)"
status = "Drafted"
phase = 6
constrains = ["IF-334", "IF-336"]

[design.LLR-633]
sr_refs = ["SR-154", "SR-159", "SR-161"]
title = "Enabled route-pool enforcement, spine-immutability guard and intake filing for audit critiques"
detail = """Selects audit critique routes strictly from the declared enabled-route pool and model registry, refusing with exit code 2 before any session starts when the enabled pool is absent, empty, unreadable, malformed or holds no eligible route, with no fallback to legacy single-model loop settings. Verifies before and after every critique session that no requirement, interface, component, need, assumption, open-item or test-case registry file was modified by the session, refusing the session output and filing nothing when a spine edit is detected. Parses fenced candidate work-item draft blocks and standalone open-item brief blocks from each clean session output and files them through the unified intake mint as queued work items or pending open items, bumping the identifier watermark all-or-nothing so an invalid block files nothing."""
rationale = """Refusing on an empty route pool honours explicit model-consent boundaries, checking spine immutability prevents an advisory audit from bypassing acceptance authority, and routing findings through intake preserves single-allocator identifier integrity."""
test_refs = "(see TC-753)"
status = "Drafted"
phase = 6
constrains = ["IF-334", "IF-335"]

[design.LLR-634]
sr_refs = ["SR-159", "SR-161"]
title = "Shared audit-critique skill citing the decomposition rubric and indexed in the skills catalogue"
detail = """Provides one kit-scoped audit-critique skill defining the judgement procedure for both the architecture and perspectives audit halves: citing the architecture-decomposition rubric by path and anchor identifiers rather than restating its anchor prose, treating mechanical bundle outputs as evidence rather than verdicts, forbidding any direct edit to spine registries, and specifying the fenced candidate work-item and open-item block format for intake. The skill carries valid frontmatter with a non-short description, appears in the regenerated skills index, and stays byte-identical across synced agent skill copies."""
rationale = """Holding both audit judgement procedures in one skill avoids duplicate critique rules, prevents rubric drift by citation rather than restatement, and keeps the skill discoverable through the regenerated index."""
test_refs = "(see TC-754)"
status = "Drafted"
phase = 6
```

### 7.5 Full text of new test cases (`TC-747`..`TC-754`, `Drafted`)
*(All eight verified against `trace_text.no_code_findings`, `trace.form_findings`, and `trace.provenance_findings` = 0 findings; `evidence` cells are generated from `# Implements: TC-7NN` tags in the test files via `trace.py --regen-evidence`.)*

```toml
[test.TC-747]
verifies = ["SR-159", "LLR-627"]
level = "Unit"
method = """Drive the value-domain check over fixture repositories and row sets covering: an interface whose effective form comes from a contract body rather than a stale row data cell; a design-time interface with no body whose form comes from the row data cell; duplicate and case-folded labels in both an interface enumeration and a design-row dimensions set; each catch-all label (unknown, other, misc, else, default) without declared behaviour versus the same catch-all with an inline behaviour clause or a constraining design row's out-of-domain cell; two or more boolean dimensions on one design row and two or more boolean declarations on one interface form or clause versus a single boolean; an unjudged domain shape outside the three classes; and a repository with live design rows carrying zero dimensions cells. Run the traceability check with strict checking enabled and generate the trajectory dashboard."""
tier = "Smoke"
expected = """Each of the three closed classes is reported for both interface forms and design-row dimensions, reading interface forms from the effective-contract home; declared catch-alls, single booleans and other domain shapes emit no finding; zero dimensions input emits the explicit coverage notice while still judging interface forms; the strict traceability run prints the advisories and exits 0; and the dashboard's software-architecture view renders the advisory block."""
automated = "Yes"
status = "Drafted"

[test.TC-748]
verifies = ["SR-159", "LLR-628"]
level = "Unit"
method = """Build fixture repositories with declared components, component-tagged source files, internal imports, and interface rows carrying file-channel and requestor endpoints: one single-module vacuous component; one component with a hub right at the degree threshold gluing two separable clusters versus a module one degree below it; one oversized component with eleven modules and propagation cost at least one fifth versus a ten-module component and a component below one fifth propagation cost; two components forming a cross-component import cycle; and four missing-endpoint cases (an unresolved import, an unclassified module without a component header, an untaken local file or requestor endpoint, and a non-module contract home). Generate the trajectory dashboard and run strict traceability and trajectory checks."""
tier = "Smoke"
expected = """The matrix includes intra-component import, file and requestor edges, computes propagation cost, excludes hubs at the stated threshold, separates the two clusters, flags and ranks both under-decomposition candidates above the clean and vacuous components, reports the cross-component cycle, and names every missing endpoint; the dashboard's software-architecture view renders the matrix and missing endpoints as an advisory suggestion; and no strict check fails on per-component dependency-matrix suggestions."""
automated = "Yes"
status = "Drafted"

[test.TC-749]
verifies = ["SR-046", "SR-159", "SR-161", "LLR-629"]
level = "Integration"
method = """Invoke the audit runner directly and through the run menu over a fixture repository with no positional argument (mechanical mode), with each valid part name from the closed set (ruled-cover, arch, hats) individually, with an invalid part name, with an unrecognized former part name, and with two part names at once; also inspect the run-menu template and this repository's stack profile."""
tier = "Smoke"
expected = """No argument runs ruled-cover, arch and hats in that order; each single valid name runs only that part; any invalid name or multiple part names exit 2 with an error message naming ruled-cover, arch and hats and run no part; and both the run-menu template and this repository's stack profile declare the audit capability."""
automated = "Yes"
status = "Drafted"

[test.TC-750]
verifies = ["SR-159", "LLR-630"]
level = "Integration"
method = """Run the architecture audit's mechanical half on a fixture repository whose stack profile declares optional audit tools: an installed command exiting 0, an installed command exiting non-zero, an absent command whose executable does not exist, and an absent interpreter module; also run with the default empty declaration. Inspect the written findings bundle and compare tracked repository files before and after the run."""
tier = "Smoke"
expected = """Both runs exit 0 and write one findings bundle under the audit output directory containing status, exit code and output for all seven built-in instruments plus any declared tools; absent executables and absent modules are recorded as not installed without failing; a non-zero installed tool exit code is recorded while continuing subsequent steps; and every tracked file stays unchanged."""
automated = "Yes"
status = "Drafted"

[test.TC-751]
verifies = ["SR-159", "LLR-631"]
level = "Integration"
method = """Run the architecture audit with a stubbed critique session runner in a fixture repository carrying an enabled route pool, inspecting the composed brief handed to the session and returning a ranked critique containing candidate work-item and open-item blocks."""
tier = "Smoke"
expected = """The session brief carries the mechanical findings bundle, cites the architecture-decomposition rubric and the audit-critique skill, asks to rank components by expected refactoring gain, and forbids spine edits; the session launches through the enabled route pool and its candidate findings are filed through intake."""
automated = "Yes"
status = "Drafted"

[test.TC-752]
verifies = ["SR-161", "LLR-632"]
level = "Integration"
method = """Run the perspectives audit with a stubbed critique session runner over a fixture repository with nine live stakeholder needs, system requirements and a perspective roster: with default scope all and default batch size four, with custom batch size two, with one named need, with a named set of two needs, with an unknown need identifier, with an example need identifier, with a zero and a negative batch size, with an absent roster, with zero live needs, and with a malformed roster."""
tier = "Smoke"
expected = """The mechanical worksheet writes to the findings bundle; default scope launches three batches (4, 4, 1), batch size two launches five batches, single and set scopes include only the requested needs, each batch brief carries each need's system requirements and applicable perspective questions from the roster's single evaluator; an unknown or example need or a non-positive batch size exits 2 before launching any session; an absent roster or zero live needs exits 0 launching no session; and a malformed roster fails loudly."""
automated = "Yes"
status = "Drafted"

[test.TC-753]
verifies = ["SR-154", "SR-159", "SR-161", "LLR-633"]
level = "Integration"
method = """Exercise the audit judgement launcher and intake filer over fixture git repositories: with an absent enabled-route file while legacy single-model loop settings exist; with an empty comments-only enabled-route file; with an enabled-route file naming an unknown route; with a stubbed session that modifies a spine registry file; with a clean stubbed session returning one valid candidate work-item draft and one standalone open-item brief; and with a session returning one valid draft beside one malformed draft block."""
tier = "Smoke"
expected = """Absent, empty and invalid route pools each refuse with exit code 2 naming the consent file and launch no session with no fallback to legacy loop settings; a session that modifies any spine file is refused and files nothing; valid candidate drafts and standalone open-item briefs mint queued work items and pending open items with the identifier watermark raised; and any malformed block refuses all-or-nothing leaving zero minted items."""
automated = "Yes"
status = "Drafted"

[test.TC-754]
verifies = ["SR-159", "SR-161", "LLR-634"]
level = "Unit"
method = """Inspect the shipped audit-critique skill document, its regenerated entry in the skills index and its synced per-agent copies, and run the skills-index freshness check and agent-sync drift check."""
tier = "Smoke"
expected = """The skill covers both architecture and perspectives judgement procedures, cites the architecture-decomposition rubric and its anchors without restating anchor definitions, forbids direct spine edits, specifies the intake finding block shape, and passes both the skills-index freshness check and the agent-sync check."""
automated = "Yes"
status = "Drafted"
```

---

## 8. Test Plan & Affected Existing Tests

### 8.1 New test modules (all marked `pytestmark = pytest.mark.smoke`, test-first)
1. **`tests/test_arch_checks.py`** (tags `# Implements: TC-747`, `# Implements: TC-748`):
   - **Check A (`TC-747`):** effective-contract precedence (code body overrides stale `Data` cell; design-time row `Data` cell when no body); `duplicate-label` exact & case-folded in both IF enumerations (`set{}`, `{}`, `|`, `·`) and LLR `dimensions`; `undeclared-catchall` for all 5 tokens (`unknown`, `other`, `misc`, `else`, `default`) vs declared inline clause vs LLR `out_of_domain`; `boolean-cluster` at boundary 1 (clean) vs 2 (fires) on both LLR `dimensions` and IF forms (explicit tokens & per-clause `whether`); unjudged shape outside the 3 classes (silent); zero-dimensions coverage notice; `trace.py --strict` prints advisories + exits 0 + report section; dashboard renders Check A block.
   - **Check C (`TC-748`):** intra-component import + `file` + `requestor` edges; 1-module component vacuous; hub threshold boundary (`deg == thresh` excluded vs `deg == thresh - 1` kept); cluster separation (`>= 2` clusters); oversized-core boundary (`N=11, PC>=0.20` flagged vs `N=10` and `PC<0.20` clean); candidate ranking; cross-component cycle detection; all 4 missing-endpoint classes (unresolved import, unclassified module, untaken local file/requestor endpoint, non-module contract home); dashboard renders suggestion block and strict checks never fail on it.
2. **`tests/test_audit.py`** (tags `# Implements: TC-749`..`# Implements: TC-754`):
   - **Part selection (`TC-749`):** no arg runs `ruled-cover -> arch -> hats` in order; each single part runs alone; unknown arg, retired `smoke`, and 2 args exit 2 naming `ruled-cover, arch, hats`; works through `run_menu.py audit ...`; template and live `stack.ini` declare `audit`.
   - **Arch mechanical half (`TC-750`):** default empty `[audit] tools`; all 7 built-in instruments captured in `bundle.json` + `findings-bundle.md`; declared installed tool exit 0, installed tool exit non-zero (continues), absent executable (`not-installed`, exit 0), absent `-m` module (`not-installed`, exit 0); zero tracked files mutated.
   - **Arch judgement half (`TC-751`):** stubbed `session_service` runner verifies brief carries bundle, rubric citation, skill citation, ranking prompt, no-spine-edit rule; returns candidate WI + OI blocks and verifies intake filing.
   - **Hats part (`TC-752`):** mechanical `hats.py audit` captured in bundle; 9 live needs at default batch 4 -> 3 sessions (4,4,1) and custom batch 2 -> 5 sessions; scope `all`, single `SN-001`, set `SN-001,SN-003`; unknown `SN-999` and example `SN-000` exit 2 before launch; batch size `0` and `-1` exit 2; absent roster and 0 needs exit 0 with 0 sessions; malformed roster fails loudly.
   - **Route pool, spine immutability & intake (`TC-753`):** absent `agents-enabled` (even with `[agent-loop]` present), empty/comments-only `agents-enabled`, unreadable/malformed/unknown route -> exit 2 naming `docs/agents-enabled`, 0 sessions launched; stubbed session modifying a spine file -> refused, nothing minted; clean session with valid WI draft + standalone `[open_item]` -> queued spec + pending OI + watermark bumped; mixed valid + invalid block -> all-or-nothing refusal, 0 minted.
   - **Critique skill (`TC-754`):** `audit-critique/SKILL.md` covers `arch` & `hats`, cites `docs/rubrics/architecture-decomposition.md` and `A1`–`A8`/`B1`–`B4` without restating definitions, forbids spine edits, describes intake blocks; `gen_skills_index.py --check` and `--check-agents` pass.

### 8.2 Existing tests that change
- `tests/test_module_size_ratchet.py`: reviewed SLOC baseline bumps for `trace.py` (~+18 SLOC) and `intake.py` (~+35 SLOC). (`rendering/traj_views.py` stays at 992 SLOC untouched; `gen_trajectory.py` stays ~887 < 1000; all 4 new modules stay well under 1000.)
- `tests/test_bootstrap.py`: line 986 (`assert "\n[run]" not in ini`) updated to assert `[run]` ships `audit` if **D3 Option A** is confirmed.
- Importer & whole-tree tests to run green (no changes expected): `test_import_layers.py` (0 cycles, 0 view->lifecycle, deferred count unchanged `<= 48`), `test_dogfood_sync.py`, `test_trace.py`, `test_trace_rules.py`, `test_trace_interfaces.py`, `test_constrains.py`, `test_gen_trajectory.py`, `test_run_menu.py`, `test_run_devsetup.py`, `test_ruled_open_item_cover.py`, `test_hats.py`, `test_intake.py`, `test_stack_profile.py`, `test_resync_check.py`.

---

## 9. Branching, Commit Order, Close-Out, and Landing

### 9.1 Single branch (`maint/wi-1030`), 5 green commits
One branch (`maint/wi-1030`) with a clean optional split boundary after Commit 2 (`WI-1030` S1: Deliverable (1) Checks A & C can land alone if ever split). Every commit is built test-first, passes `run_menu.py iterate`, importers, and whole-tree tests, and uses LF line endings (`w/lf`).

1. **Commit 1 — Checks A and C core + `trace.py` Check A wiring + `IF-333`, `LLR-627..628`, `TC-747..748`**
   - Files: `arch_checks.py`, `trace.py`, `kitlib/bootstrap_manifest.py`, `tests/test_arch_checks.py` (core cases), `tests/test_module_size_ratchet.py`, `interfaces.toml`, `low-level-requirements.toml`, `test-cases.toml`, `docs/id-watermark` (`--regen-evidence`, `--bump-ids`).
   - Checks: `run_menu.py iterate`, `test_arch_checks.py`, `test_trace.py`, `test_trace_rules.py`, `test_trace_interfaces.py`, `test_constrains.py`, `test_import_layers.py`, `test_module_size_ratchet.py`.
2. **Commit 2 — Dashboard suggestion rendering (Check A & Check C in How-SW)** *(Deliverable 1 complete)*
   - Files: `rendering/traj_arch_suggest.py`, `gen_trajectory.py`, `kitlib/bootstrap_manifest.py`, `tests/test_arch_checks.py` (dashboard cases), `trunk_step.py --root . --regen` (for hook freshness).
   - Checks: `run_menu.py iterate`, `test_arch_checks.py`, `test_gen_trajectory.py`, `test_import_layers.py`, `test_module_size_ratchet.py`.
3. **Commit 3 — Audit runner, session launcher, intake filer, `[audit] tools`, run-menu wiring + `IF-022`, `IF-334..336`, `LLR-629..633`, `TC-749..753`**
   - Files: `intake.py`, `audit_session.py`, `audit.py`, `kitlib/bootstrap_manifest.py`, `docs/stack.ini`, `project-trajectory/stack.ini.template`, `project-trajectory/gitignore.template`, `tests/test_audit.py` (`TC-749..753`), `tests/test_module_size_ratchet.py`, `tests/test_bootstrap.py` (if D3 Option A), `interfaces.toml` (`--regen-forms` for `IF-022` + `IF-334..336`), `low-level-requirements.toml`, `test-cases.toml`, `docs/id-watermark` (`--regen-evidence`, `--bump-ids`), `trunk_step.py --root . --regen`.
   - Checks: `run_menu.py iterate`, `test_audit.py`, `test_intake.py`, `test_run_menu.py`, `test_hats.py`, `test_ruled_open_item_cover.py`, `test_bootstrap.py`, `test_stack_profile.py`, `test_dogfood_sync.py`, `test_import_layers.py`, `test_module_size_ratchet.py`.
4. **Commit 4 — Shared `audit-critique` skill, skills index, agent copies, RESYNC entry + `LLR-634`, `TC-754`**
   - Files: `project-trajectory/skills/audit-critique/SKILL.md`, `.claude/skills/audit-critique/SKILL.md`, `.agents/skills/audit-critique/SKILL.md`, `project-trajectory/skills/INDEX.csv`, `project-trajectory/RESYNC_PACK.md` (`[since c0bf33e5c]` entry in §3), `tests/test_audit.py` (`TC-754`), `low-level-requirements.toml`, `test-cases.toml`, `docs/id-watermark` (`--regen-evidence`, `--bump-ids`).
   - Checks: `run_menu.py iterate`, `gen_skills_index.py --skills project-trajectory/skills --check`, `gen_skills_index.py --check-agents`, `scripts/check_resync.py`, `test_audit.py`, `test_resync_check.py`.
5. **Commit 5 — Close-out on `maint/wi-1030`**
   - Add `## Deliverable` to `docs/work/queued/WI-1030-arch-audit-builds.md`, move to `docs/archive/work/complete/WI-1030-arch-audit-builds.md` via `spec_move.py --root .`, add `docs/log.d/WI-1030-arch-audit-builds.md` opening with `## `, regenerate views (`trunk_step.py --root . --regen`), run `run_menu.py iterate` + all importer & whole-tree tests, verify `git ls-files --eol` (`w/lf`) on every touched file.

### 9.2 Review, landing (§7), and adjudication sitting
1. **Review:** Coordinator runs Sol (code + prose) and Neon low (prose) over `c0bf33e5c..maint/wi-1030`.
2. **Landing (`HANDOFF.md` §7):** On clean `refactor_again`, `git merge --no-ff --no-commit maint/wi-1030`, take higher watermarks + `trace.py --bump-ids`, take trunk's generated files, run `trunk_step.py --root . --regen` + `git add -A`, verify no expected-failure marker, run the pre-commit hook steps on the staged merge first (`HANDOFF.md` §9), run `landing_checks.py --work-item WI-1030 --tip maint/wi-1030` (unfiltered suite once on the staged tree) + `landing_checks.py --verify`, commit with the `Landing-Checks:` trailer, then run one post-merge regen commit if views stamp the merge SHA.
3. **Adjudication sitting:** Before filing the first-acceptance sitting for `LLR-627`..`LLR-634` and `TC-747`..`TC-754`, dry-flip them in a scratch copy and run `trace.py --strict` (`HANDOFF.md` §9) to confirm zero newly armed form or hand-over findings, then sit and accept.

---

## Decisions for the Coordinator to Confirm

- **D1 — Check A `boolean-cluster` on prose interface forms:** Count **both** explicit boolean tokens (`bool`, `boolean`, `true|false`, `yes|no`, `true/false`, `yes/no`, `true or false`, `yes or no`, `set{true,false}`, `set{yes,no}`) **and** per-clause `>= 2` `whether ...` predicates (splitting on `;` so separate operations on one `call` row do not pool), OR count explicit boolean tokens only?
  - *Recommended:* **Both.** On trunk's 245 live forms, explicit tokens fire 0 times because post-WI-1028 contract prose writes boolean switches with `whether ...`; per-clause `whether >= 2` produces 5 genuine advisory hits (`IF-089`, `IF-200`, `IF-246`, `IF-248`, `IF-294`) and zero noise.
- **D2 — Check C hub exclusion & under-decomposition rule:** Exclude hubs by **total intra-component degree** (`in_deg + out_deg >= max(3, ceil(0.20 * N))`) and flag a component as an under-decomposition candidate when either (a) hub exclusion leaves `>= 2` non-trivial clusters (size `>= 2`) or (b) `N > 10` (`TOP_VIEW_MAX`) with propagation cost `>= 0.20`, ranking candidates by `propagation_cost * N`?
  - *Recommended:* **Yes.** On trunk, in-degree-only hub exclusion leaves W3 Autonomy (`CMP-008`) as one 55-module cluster glued by high-out-degree orchestrators (`agent_loop`, `integrate`, `dispatch`); total-degree hub exclusion plus the oversized-coupled-core rule surfaces `CMP-008` at #1.
- **D3 — Shipped `stack.ini.template` `[run]` section:** Activate `[run]` in `project-trajectory/stack.ini.template` with `audit = python scripts/audit.py` and `audit.desc` (updating `tests/test_bootstrap.py:986`), OR keep `[run]` commented with `# audit = python scripts/audit.py`?
  - *Recommended:* **Activate `[run]` with `audit`.** A fresh scaffold ships `scripts/audit.py`, so `run.cmd audit` works immediately and satisfies Done-when 9; `test_run_menu.py` still pins absent/empty `[run]` guidance independently.
- **D4 — Home of the declared optional audit-tool list:** Declare `[audit]\ntools =\n` in `docs/stack.ini` and `project-trajectory/stack.ini.template` (extending `IF-022` and keeping `run_menu.py` and `IF-049` untouched), rather than adding an `audit.tools` key inside `[run]`?
  - *Recommended:* **`[audit] tools` in `docs/stack.ini` (and template).** Mirrors `[iterate] lints`, needs zero changes to `run_menu.py`, and keeps `test_dogfood_sync.py` green.
- **D5 — Existing rows (`LLR-047`, `LLR-370`, `LLR-168`, `LLR-251`, and parent SRs `SR-159`, `SR-161`):** Confirm (a) leaving `LLR-047`, `LLR-370`, `LLR-168`, `LLR-251` untouched (their code does not change and their text already passes no-code checks), and (b) whether to leave `SR-159` and `SR-161` untouched (matching S5 and F-1..F-7) OR add one concise clause to `SR-159` and `SR-161` (keeping one `shall`, zero code names) so the on-demand `arch` and `hats` audits sit explicitly in their parent SRs' wording before the sitting?
  - *Recommended:* Leave the four LLRs untouched; confirm whether you want `SR-159` / `SR-161` untouched (default) or amended by one clause to pre-empt a Row Rule 3 parent-scope return at the sitting.
- **D6 — Module layout & size-ratchet bumps:** Confirm the four new small modules (`arch_checks.py` in `CMP-006`, `audit_session.py` in `CMP-008`, `audit.py` and `rendering/traj_arch_suggest.py` in `CMP-009` — keeping `rendering/traj_views.py` untouched at 992 SLOC, under the 1,000-SLOC threshold) and the small reviewed ratchet bumps for `trace.py` (~+18 SLOC) and `intake.py` (~+35 SLOC).
  - *Recommended:* **Approve.** Zero new monoliths, zero import cycles, zero new deferred imports.
- **D7 — Hats judgement default batch size and default route tier:** Default `HATS_BATCH_SIZE = 4` (8 small sessions over 31 live needs, overrideable via `--batch-size N`) and default route tier `"strong"` (matching `CRITIQUE` in `agent_brief`, overrideable via `--route ENTRY` within `docs/agents-enabled`).
  - *Recommended:* **Approve `batch_size = 4` and tier `"strong"`.**

## The coordinator's answers (2026-12-08)

- **D1: both,** confirmed: explicit boolean tokens and two or more
  "whether" predicates per clause. Check A is advisory, so a heuristic's
  false positive costs a reader a glance; say in the row what it counts.
- **D2: confirmed** (total intra-component degree for hubs; the two
  under-decomposition conditions; ranked by propagation cost times size).
- **D3: activate `[run]` with `audit` in the shipped template.** With an
  empty or absent route pool the judgement halves refuse (revision 8), so a
  fresh scaffold's `run.cmd audit` refuses at the `arch` part: its refusal
  must say which file enables a route and how, and the RESYNC entry says the
  same.
- **D4: `[audit] tools`** in `docs/stack.ini` and the template, confirmed.
  WI-1032 (the configuration fold) will carry the new section; say so in the
  Deliverable for its spec.
- **D5: (a)** LLR-047, LLR-370, LLR-168 and LLR-251 stay untouched only if
  each one's text is still true of the code after this row (LLR-370 in
  particular describes the audit's ruled-cover part, which now runs as one
  of three): the builder reads each against the change and amends any that
  is no longer true, text only, naming it for the sitting. **(b) Neither
  SR-159 nor SR-161 asks for these obligations.** SR-159 reports
  declared-architecture connectivity gaps; SR-161 reviews a decomposition
  round against its perspectives. Advisory value-domain checks, a
  dependency matrix, and an on-demand audit whose independent sessions file
  through intake would exceed both parents (row rule 3; the thirty-first
  sitting returned LLR-613's scaffolding for exactly this). **Mint SR-253**
  (`Drafted`, under the stakeholder needs the specref's item 12 serves: find
  them in the needs registry and say why), stating under one `shall`: the
  advisory value-domain and dependency checks, and the on-demand audit with
  its closed parts, its mechanical and judgement halves, the judgement
  halves' independent sessions from the enabled route pool (refusing on an
  empty pool), and their filing through intake that writes nothing to the
  spine; `hat_refs` from the roster that listens for it. The new design rows
  cite SR-253 (keep SR-159 or SR-161 on a row only where that row states a
  clause the SR truly asks for), and the test cases verify SR-253. SR-159
  and SR-161 are not amended. Id: SR 253.
- **D6: confirmed.** The four new modules as planned; the size-ratchet
  bumps for `trace.py` and `intake.py` accepted with each reason stated in
  the ratchet's table and the record.
- **D7: confirmed** (batch size 4; the `strong` route tier, overrideable
  within the enabled pool).

**Two conditions from this session's lessons (HANDOFF §9):**
- **The contract hand-over.** Each new interface (IF-333 to IF-336) states
  its contract in a `Contract IF-NNN:` block, with a `Contracts:` line, in a
  file of its owning component. The hand-over refuses a commit that
  introduces a body while its row's cell changes: if the hook refuses a row
  and its body introduced together, add the row in one commit and the body
  in the next.
- **The dry run before the close-out.** Flip SR-253 and every new design
  row and case to `Accepted` in a scratch copy (a throwaway clone under
  `D:/rt1030/`, with the act's record copy written by the kit's own copy
  step), run `trace.py --strict`, quote the result, discard the copy. Every
  finding it reports is fixed before the close-out.

Ids for the build: SR 253; LLR 627 to 635; TC 747 to 755; IF 333 to 336.
Then `trace.py --bump-ids`.
