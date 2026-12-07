# Plan: WI-1111 — Shipped Iterate Commit Checks, Canary Set, and Gated Landing Suite (B1)

- **Work item:** `WI-1111` (*The kit ships the iterate commit checks and a landing that runs the full suite once; this repo runs on them (B1)*)
- **Worktree / branch:** `D:/ai-template-wt-wi1111` (`maint/wi-1111`, cut from `refactor_again` at `413eac308`)
- **Spec:** `docs/work/queued/WI-1111-commit-checks-iterate.md` (re-scoped by operator 2026-12-06 to ship in the kit)
- **Specref:** `docs/plans/2026-11-11-test-tiers/README.md` (§4–§6, §8, §9 items 1 & 3, §10) and `HANDOFF.md` §3 (operator rulings D6, D7)
- **Prerequisite:** `WI-1112` (test-tiers B2 — trajectory history-walk cost)

---

## 0. Architectural Delta & Decomposition

```
DELTA: yes — adds two shipped suite-driver scripts (`project-trajectory/scripts/iterate_checks.py`, `project-trajectory/scripts/landing_checks.py`), one shared library (`project-trajectory/scripts/kitlib/landing.py`, all `CMP-007`), one new `[required-checks] landing` key (`IF-037`), one new `[iterate]` stack-profile section (`IF-022`), three file seams (`IF-329` canary list, `IF-330` landing record, `IF-331` escape record), and one call seam (`IF-332`: `CMP-008` -> `CMP-007`).
```

### Mode classes (one cohesive responsibility per module)

| Module (`Component`) | Mode class | Interface / Deep-module rationale |
|---|---|---|
| `project-trajectory/scripts/kitlib/landing.py` (`CMP-007`) | **Pure policy + record I/O seam** (canary config/validator, `[required-checks] landing` resolver, landing-record reader/writer, escape-record appender/reader) | One deep home behind a narrow API (`read_canary_config`, `validate_canary_list`, `read_landing_suite`, `landing_record_path`, `verify_landing_record`, `write_landing_record`, `escape_log_path`, `append_escape`). Prevents drift across `iterate_checks.py`, `landing_checks.py`, `integrate.py`, `tests/conftest.py`, and `pre-commit` (0→A→B rule). |
| `project-trajectory/scripts/iterate_checks.py` (`CMP-007`) | **Commit-check planner & runner** (change selector, stack-neutrality fallback, canary validation, lints-then-pytest executor) | Owns the entire iterate workflow behind one CLI (`--print`, `--wide`, `--base`) and pure `select()` / `plan()` functions; hides AST/import/spine/narrowing internals. |
| `project-trajectory/scripts/landing_checks.py` (`CMP-007`) | **Landing-suite driver & verifier** (staged-tree pin, suite runner, atomic record writer, red-run escape classifier, `--verify` / `--verify-hook` / `--escapes`) | Owns the entire landing-run lifecycle; every consumer calls its shared reader in `kitlib/landing.py`. |
| `project-trajectory/scripts/kitlib/git.py` (`CMP-006`) | **Git plumbing kernel** | Absorbs `changed_paths(root, base)` (retired from repo-local `scripts/check_changed.py`) so `iterate_checks.py` has zero repo-local script dependency. |
| `project-trajectory/scripts/check.py` (`CMP-007`) | **Gate/tier harness** | Minimal `--skip-tests` option dropping `tests+coverage` (and steps laned onto it) so downstream adopters' `iterate` lints run all declared stage lints without invoking pytest twice. |
| `project-trajectory/scripts/integrate.py` (`CMP-008`) | **Serial merge slot & `record-checks`** | Reads `[required-checks] landing` in `_run_landing_checks`, invokes `landing_checks.py`, and verifies the landing record via `kitlib.landing.verify_landing_record` (`IF-332`) before `git merge --no-ff`. |

### Boundary value domains

- **`docs/stack.ini` `[iterate]` (`IF-022`):**
  - `canary_list`: repo-relative POSIX path, default `"tests/canary.txt"` (non-empty string).
  - `canary_max`: positive integer `>= 1`, default `20` (inclusive ceiling; `<= 0` or non-integer refuses).
  - `selector`: enum `{"auto", "python-pytest", "none"}`, default `"auto"` (any other value refuses).
  - `extra_src`: optional whitespace-separated repo-relative directories scanned alongside `[paths] src` (e.g. `scripts` in this meta-repo; empty/absent = none).
  - `lints`: optional newline/multiline or `&&`-separated shell commands run before tests; when absent, falls back to sibling `check.py --jobs 0 --tier smoke --skip-tests`.
  - `canary_command`: optional shell command run alongside the smoke tier on a non-selectable stack (`selector = none`); empty/absent = smoke tier alone carries any stack-native canary selection.
- **`tests/canary.txt` (`IF-329`):** UTF-8 text; blank lines and `#`-comments ignored; each non-empty line is one pytest node id (`path/to/test_file.py::test_name` or `::Class::test_name`, no duplicate entries); cardinality `1 <= len(entries) <= canary_max` whenever `iterate` is in use.
- **`docs/process.toml` `[required-checks] landing` (`IF-037`):** absent (legacy adopter: prior behaviour preserved) | non-empty stripped string naming a declared non-empty key in `docs/stack.ini` `[check-suites]` | empty/whitespace/non-string/undeclared/unparseable (refused before running anything, naming file + key).
- **`<git-dir>/kit-landing-record.toml` (`IF-330`):** untracked per-worktree TOML file with required keys `work_item` (non-empty str), `tree` (40 lowercase hex SHA-1 from `git write-tree`), `suite` (non-empty str), `summary` (non-empty str), `exit_status` (int `0`), `escape_log` (non-empty str path/label), `recorded_at` (ISO-8601 UTC string).
- **`<git-common-dir>/kit-landing-escapes.toml` (`IF-331`):** untracked append-only repo-wide TOML log (`[[escape]]` tables) carrying `work_item`, `failing_tests` (list[str]), `escapes` (list[str]), `changed_paths` (list[str]), `selection_files` (list[str]), `selection_widen` (str, empty if focused), `canary_nodes` (list[str]), `suite` (str), `recorded_at` (str).

### Output-vs-input dependency table

| Output / Effect | Depends on inputs |
|---|---|
| `iterate_checks` test plan (`focus`, `canary`, `widen`, `unmapped`, `pytest` argv) | `git` changed paths (`base..worktree`), `docs/stack.ini` (`[paths]`, `[product] test`, `[tiers] smoke`, `[iterate]`), `[paths] tests` AST index, spine registries (`spine_carrier`), `canary_list` file |
| `iterate_checks` exit status | `validate_canary_list` result, `[iterate] lints` (or `check.py --tier smoke --skip-tests`) exit status, selected `pytest` (or fallback smoke + `canary_command`) exit status |
| `landing_checks` landing record (`IF-330`) | `docs/process.toml` `[required-checks] landing`, `docs/stack.ini` `[check-suites]`, `git write-tree` before & after run, landing suite exit code & summary, `--work-item`, `escape_log_path` |
| `landing_checks` escape record (`IF-331`) | Nonzero landing suite exit + parsed failing test ids, `iterate_checks.plan()` computed on the landing tree over `merge-base..tip` + `canary_list`, `--work-item`, suite name |
| `verify_landing_record(wt, expected_tree)` verdict | `<wt-git-dir>/kit-landing-record.toml` existence, TOML parse, required fields, `exit_status == 0`, `record["tree"] == expected_tree` |
| `pre-commit` landing-record warning | `current_branch == declared_trunk`, existence of `MERGE_HEAD` or `SQUASH_MSG`, `[required-checks] landing` declared, `verify_landing_record(root, staged_tree)` |

### Import-layer & A8 descent verification

- **Zero import cycles, zero new deferred imports:** `tests/test_import_layers.py` currently holds deferred function-body imports at `48` (ceiling `48`, floor `14`). Every new import in `kitlib/landing.py`, `iterate_checks.py`, `landing_checks.py`, and `integrate.py` will be a **top-level module import**:
  - `kitlib/landing.py` (`CMP-007`) imports only `kitlib.config`, `kitlib.git`, `kitlib.observation` (`IF-315`, adding `CMP-007` to its `requestors`) — all `CMP-006` kernel modules in `docs/kernel-modules-allow`.
  - `iterate_checks.py` (`CMP-007`) imports `kitlib.config`, `kitlib.git`, `kitlib.landing`, and `spine_carrier` (`IF-102` already includes `CMP-007` in `requestors`; add `Requests: IF-102`).
  - `landing_checks.py` (`CMP-007`) imports `kitlib.config`, `kitlib.git`, `kitlib.landing`, and `iterate_checks` (same component `CMP-007`).
  - `integrate.py` (`CMP-008`) imports `kitlib.landing` (`CMP-007`) at top level, authorized by new call seam `IF-332` (`owner = CMP-007`, `requestors = ["CMP-008"]`; add `Requests: IF-332` on `integrate.py`).
- **A8 descent:** No sibling module reaches sideways into another peer's internals; all shared configuration and record contracts descend strictly through `kitlib/landing.py` (`CMP-007`) and `kitlib/{config,git,observation}.py` (`CMP-006`).
- **SLOC ratchets (`tests/test_module_size_ratchet.py`, `THRESHOLD = 1000`):** `kitlib/landing.py` (~260 SLOC), `iterate_checks.py` (~620 SLOC), and `landing_checks.py` (~280 SLOC) all stay far below 1000 SLOC. Call-site edits in `check.py` (baseline `1378`, ~+10 SLOC), `integrate.py` (baseline `1788`, ~+25 SLOC), and `bootstrap.py` (baseline `1532`, ~+12 SLOC) stay tiny and receive explicit reviewed baseline re-stamps (or neutral extraction if net 0).

---

## 1. The Shipped Iterate Step

### Path, name, and component (Decision D1)

- **Shipped path:** `project-trajectory/scripts/iterate_checks.py`
- **Component header:** `Component: CMP-007` (gate/tier harness, same as `check.py` and `record_test_evidence.py`), `Consumes: IF-022, IF-329`, `Requests: IF-102`.
- **Why `iterate_checks.py` instead of `check_iterate.py` (D1):** `tests/test_checker_census.py` (`LLR-516`, `IF-144`) globs `project-trajectory/scripts/check_*.py` and enforces that every `check_*.py` exits `0` on an empty tree with no `FAIL`/`ERROR`/`FINDING` token unless it is one of `len(CARVE_OUTS) == 3` in `LLR-516`, and `IF-144` notes pins `"Covers 18 shipped checkers"`. Neither the iterate driver nor the landing driver is an optional-input advisory checker — both are fail-closed suite drivers like `check.py` and `record_test_evidence.py`. Naming them `iterate_checks.py` and `landing_checks.py` keeps `LLR-516`/`IF-144` clean and avoids adding two artificial carve-outs.

### What moves unchanged from `scripts/check_iterate.py` (S5)

All selection semantics and the canary membership are preserved verbatim:
1. **Six change-selection rules:**
   - Records-only paths (`NO_TEST_PREFIXES`: `docs/log.d/`, `docs/reviews/`, `docs/work/`, `docs/archive/`, `docs/plans/`, `docs/decisions/`, `docs/handbacks/`, `docs/ratify/`, `docs/okf/`, `docs/status.md`, `docs/log.md`, `docs/stage`, `docs/id-watermark`, `PROJECT_STATE.html`, `docs/open-items.html`, `docs/cli-reference.md`, `docs/interface-reference.md`, `docs/requirements/components.derived.toml`, plus any path declared in `docs/stack.ini` `[generated]`) set `behaviour = False` and run lints only, 0 tests.
   - Changed test files under `[paths] tests` run directly.
   - Changed Python source modules map via (a) tests importing/referencing the module (`tests_naming`), and (b) spine module-to-test links via `spine_carrier` (`LLR` `module` → `TC` `evidence` + `Implements:` tags).
   - Shared-module narrowing (`HUB_FUNCTIONS` threshold): when candidate test functions exceed the hub cap, narrow to tests mentioning the AST-changed top-level definitions or `Implements:` tags; if module-level code outside a `def`/`class` changed (`whole=True`), keep full candidates.
   - Changed non-Python behaviour files map to tests mentioning their path/filename; files with no matching test are printed in `unmapped` (information, never a failure) unless they belong to the harness/fixture widening set.
   - Widening triggers (`pytest.ini`, `pyproject.toml`, `setup.cfg`, `conftest.py` hook/non-helper edits, `--wide`, or unmappable harness files) widen to `-m "smoke or canary"` (or declared smoke tier + canary) and print the exact reason.
2. **Worker scaling (`workers_for`)** and single-pytest invocation (`-p no:cacheprovider`, `-n <k>` or `-p no:xdist`).
3. **This repository's 16-node `tests/canary.txt` membership:** untouched.

### What changes to ship (project-layout & stack-profile generalization)

1. **No hardcoded meta-repo paths:** Replace prototype constants `SOURCE_ROOTS = ("project-trajectory/scripts", "scripts")`, `TESTS = "tests"`, `CANARY_LIST = "tests/canary.txt"`, `CONFTESTS = ("tests/conftest.py",)` with values read once through `kitlib.config.read_stack_ini(root / "docs/stack.ini")` and `kitlib.landing.read_canary_config(root)`:
   - Source roots: `[paths] src` (default `"src"`) plus optional `[iterate] extra_src` (this meta-repo sets `extra_src = scripts`, so `scripts/*.py` continues to map identically to the prototype).
   - Test root: `[paths] tests` (default `"tests"`).
   - Conftest path: `<tests>/conftest.py` (plus root `conftest.py` if present).
   - Canary list & cap: `[iterate] canary_list` (default `"tests/canary.txt"`) and `[iterate] canary_max` (default `20`).
   - Test runner base command: read `[product] test` (default `{py} -m pytest -q`) and `[tiers] smoke` (default `-m smoke`) via `kitlib.config.read_stack_ini`; strip any `-n <arg>` only when iterate computes its own worker count for focused runs, preserving other runner flags.
2. **No dependency on repo-local `scripts/check_changed.py`:** Move `changed_paths(root, base)` (union of `git diff --name-only <base>`, staged, unstaged, and untracked non-ignored files) into `project-trajectory/scripts/kitlib/git.py` using existing `git_out`/`git_paths`. Retire `scripts/check_changed.py` only if unused elsewhere; otherwise keep `scripts/check_changed.py` as a thin caller or untouched (check: `scripts/check_changed.py` is standalone — leave `scripts/check_changed.py` untouched outside scope, just remove the import from `iterate_checks.py`).
3. **Downstream lints (Decision D8):** Prototype `declared_lints()` read `docs/stack.ini [run] smoke` and dropped the last command — which does NOT exist in `stack.ini.template` (where `[run]` is commented out). Shipped `declared_lints(root)` reads:
   - `[iterate] lints` if declared and non-empty (newline-separated or `&&`-separated shell commands — this meta-repo declares its 4 strict lints there so it runs the exact same 4 lints as `[run] smoke` without touching `[run] smoke` or breaking `tests/test_smoke_budget.py`);
   - otherwise, defaults to `[f"{py} {sibling_check_py} --jobs 0 --tier smoke --skip-tests"]`, invoking sibling `check.py` with the new `--skip-tests` flag so every downstream adopter gets its full stage-scoped lint/format/trace/freshness floor before iterate runs tests, without running `tests+coverage` twice.
   - Note on `check.py --skip-tests`: drops the built-in `tests+coverage` step and any `[step:*]` with `lane = tests+coverage` (e.g. `module-coverage`) from the plan. Every lint/format/trace/docs/readability/freshness step still runs and fails closed on missing tools or findings.
4. **Unconditional canary validation:** `iterate_checks.py` ALWAYS calls `kitlib.landing.validate_canary_list(root)` before executing (even on a records-only change or an edit to `tests/canary.txt` alone), so an over-cap, duplicate, dangling, absent, or empty canary list is refused immediately under `iterate` (Trust).
5. **Base-commit resolution:** Default `--base` reads the declared trunk via `kitlib.git.declared_trunk(root)` and computes `git merge-base HEAD <trunk>` (falling back to `HEAD~1` when on trunk with a parent, or `HEAD` on a root commit), never hardcoding `refactor_again` or `main`.

### Retirement of `scripts/check_iterate.py`

- Delete `scripts/check_iterate.py` (no stub left behind; zero duplication per `PROCESS.md` §3).
- Update `docs/stack.ini` `[run] iterate`:
  ```ini
  iterate = python project-trajectory/scripts/iterate_checks.py
  ```
- Update `tests/test_check_iterate.py` to load `iterate_checks` from `project-trajectory/scripts` (via `load_script("iterate_checks")`) and `tests/conftest.py` comment citing `check_iterate.py`.
- Add `("scripts/iterate_checks.py", "scripts/iterate_checks.py", "SR-006")` to `project-trajectory/scripts/kitlib/bootstrap_manifest.py::MAPPING` (arity 3, `file_class = None` per `test_mapping_purpose.py`).

---

## 2. Stack Neutrality

### What selection requires from a stack

The AST/import/definition-narrowing selector in `iterate_checks.py` depends on two stack properties:
1. Python source files (`*.py`) and Python test files (`test_*.py` / `*_test.py`) parseable with stdlib `ast`.
2. A pytest-compatible runner (`pytest` invoked via `[product] test`) that accepts explicit file paths, `path::node_id` canary arguments, and `-m "smoke or canary"`.

### How `iterate_checks.py` detects whether the stack is selectable

Read `docs/stack.ini` `[iterate] selector` (default `"auto"`):
- `selector = none`: explicitly non-selectable (seeded by `bootstrap.py` for every stack in `NON_PYTHON_STACKS`: `node`, `go`, `rust`, `powershell`).
- `selector = python-pytest`: explicitly selectable; refuses loudly if `[product] test` does not invoke `pytest`.
- `selector = auto`: selectable iff `[arch-map] mode` is NOT `"files"` AND `[product] test` invokes `pytest` (token `pytest` or `-m pytest` in the parsed argv). Otherwise treated as non-selectable.
- Any other value of `selector`: fails closed with exit 2 naming `docs/stack.ini [iterate] selector`.

### Fallback for a non-selectable stack (S3 — never a silent empty run)

When the stack is non-selectable (`selector = none`, or `auto` on a non-pytest stack):
1. **Records-only changes:** still short-circuit to lints alone (`behaviour = False`), because records-only detection depends only on git paths and `[generated]`, which are stack-neutral.
2. **Behaviour changes:** `iterate_checks.py` prints an explicit line (`iterate: no change selector for this stack (<reason>); running declared smoke tier + canary`) and runs:
   - the declared lints (`[iterate] lints` or `check.py --jobs 0 --tier smoke --skip-tests`), stopping on failure;
   - the project's declared **smoke tier**: `[product] test` + `[tiers] smoke` (refusing fail-closed before running if `[product] test` is absent/empty or `[tiers] smoke` is absent — never a silent empty run);
   - the project's **canary set**, if declared: `[iterate] canary_command` (a stack-native command, e.g. `npx vitest run tests/canary` or `cargo test --test canary`) if non-empty, else if `[iterate] canary_list` exists and is non-empty, passes its entries as arguments to `[product] test` (or if `[iterate] canary_list` is absent/empty and `canary_command` is absent, refuses when `iterate` is active — Trust: never an iterate run without its canary set).
3. **Where declared:** `docs/stack.ini` `[iterate]` (documented inline in `project-trajectory/stack.ini.template`, `IF-022`), with `bootstrap.py` seeding `selector = none` and commenting the `canary_command` hint for `NON_PYTHON_STACKS`.

---

## 3. The Canary Mechanism Shipped

1. **List home:** declared by `docs/stack.ini` `[iterate] canary_list = tests/canary.txt` (default `tests/canary.txt` if omitted). Shipped as `project-trajectory/canary.template.txt` → `tests/canary.txt` (user-owned: never overwritten on re-sync; `MAPPING` entry `("canary.template.txt", "tests/canary.txt", "SR-006", "boundary")` — 4-tuple with `"boundary"` per `test_mapping_purpose.py`).
2. **Cap & where declared:** `docs/stack.ini` `[iterate] canary_max = 20` (inclusive; default `20` if omitted; non-integer or `< 1` refused). This repo's `tests/conftest.py` retires its hardcoded `CANARY_MAX = 20` and calls `kitlib.landing.read_canary_config(ROOT)` (one home, zero duplication).
3. **Marker in shipped `project-trajectory/pytest.ini`:** Add under `markers =`:
   ```ini
       canary: fixed-size smoke-floor canary set run with every behaviour-changing iterate check (tests/canary.txt)
   ```
   (`test_dogfood_sync.py` checks `pytest.ini` marker parity as appropriate; root `pytest.ini` already declares `canary:`).
4. **Fail-closed check (`kitlib.landing.validate_canary_list(root)`):** Runs unconditionally whenever `iterate_checks.py` runs (and in `landing_checks.py` when computing the landing-time selection), plus in `tests/conftest.py` during pytest collection. Refuses (exit 1, naming the canary list path and exact cause) on EVERY state listed in `## Trust`:
   - **Absent file** while `iterate` is in use → refuses naming `<canary_list>`.
   - **Empty file** (zero non-comment, non-blank lines) while `iterate` is in use → refuses naming `<canary_list>`.
   - **Over cap** (`len(entries) > canary_max`) → refuses naming `<canary_list>`, count, and cap (`canary_max` is inclusive: `== cap` passes, `cap + 1` refuses).
   - **Duplicate entry** → refuses naming `<canary_list>` and the duplicate node id.
   - **Dangling entry** (for Python/pytest stacks: either the `path` before `::` does not exist on disk, OR parsing/AST-checking the file cannot find the named `def test_...` / `class ...` / `def ...` method, OR pytest node syntax lacks `::`) → refuses naming `<canary_list>` and the dangling node id. (AST check of file + function/class.method is fast, stdlib-only, runs in milliseconds with zero subprocess startup, and catches both missing files AND renamed/deleted test functions; parametrized suffixes `[...]` are stripped to the base function name before AST lookup.)
   - **Adopter keeping `commit = "smoke"`:** `iterate_checks.py` is never invoked, so an existing adopter with no `tests/canary.txt` is completely unaffected until they opt in.
5. **New scaffold's starter list:**
   - For Python scaffolds (`stack` not in `NON_PYTHON_STACKS`): `bootstrap.py` copies `canary.template.txt` → `tests/canary.txt` containing:
     ```text
     # Fixed-size canary set (cap: docs/stack.ini [iterate] canary_max, default 20).
     # One pytest node id per line; a new entry past the cap replaces an older one.
     tests/test_canary.py::test_canary_scaffold_alive
     ```
     and `test_canary.template.py` → `tests/test_canary.py` (marked `@pytest.mark.smoke` and `@pytest.mark.canary`, asserting basic package/config load, so a fresh scaffold passes `iterate_checks.py` out of the box!). Both are user-owned (`bootstrap.py` skips existing files on re-sync).
   - For `NON_PYTHON_STACKS`: `bootstrap.py` withholds `tests/test_canary.py` and `tests/canary.txt` (just like `pytest.ini`), seeds `[iterate] selector = none`, and keeps `[required-checks] commit = "smoke"` (Decision D2).
   - For this meta-repo (`docs/declared-absences`): list `tests/test_canary.py` with reason `"this meta-repo carries its own 16-node tests/canary.txt over tests/test_*.py rather than the fresh-scaffold starter test"` so `test_dogfood_sync.py` stays green.

---

## 4. The Commit Switch

### `[check-suites] iterate` in template and this repository

- **`project-trajectory/stack.ini.template`:**
  ```ini
  [iterate]
  # Commit-check selection (scripts/iterate_checks.py): runs the lints, the tests
  # this change names, and the fixed-size canary set. Set `selector = none` on a
  # non-Python/non-pytest stack to run the declared smoke tier + canary instead.
  selector = auto
  canary_list = tests/canary.txt
  canary_max = 20
  # Optional stack-native canary command for `selector = none` stacks:
  # canary_command =

  [check-suites]
  smoke = python scripts/check.py --jobs 0 --tier smoke
  iterate = python scripts/iterate_checks.py
  landing = python scripts/check.py --jobs 0 --tier all
  ```
- **`docs/stack.ini` (this repository):**
  ```ini
  [iterate]
  selector = python-pytest
  canary_list = tests/canary.txt
  canary_max = 20
  extra_src = scripts
  lints =
      python project-trajectory/scripts/trace.py --strict
      python project-trajectory/scripts/check_trajectory.py --strict
      python project-trajectory/scripts/check_docs.py --root . --stale
      python scripts/check_resync.py

  [run]
  iterate = python project-trajectory/scripts/iterate_checks.py
  ...
  [check-suites]
  smoke = python project-trajectory/scripts/run_menu.py smoke
  iterate = python project-trajectory/scripts/run_menu.py iterate
  landing = python -m pytest -q -n auto
  ```
  *(Note: `[run] smoke` stays untouched so `tests/test_smoke_budget.py` stays green until B3 retires the smoke-budget bookkeeping. Look also at `tests/test_check_smoke_budget.py::_route_budget_argv` — see §12 below, it currently asserts `[required-checks] commit` resolves to `run_menu.py smoke` and must be updated to check `[check-suites] smoke` directly.)*

### `[required-checks] commit`: shipped default vs this repository (Decision D2)

- **This repository (`docs/process.toml`):** `commit = "iterate"` and `landing = "landing"`.
- **Fresh scaffold default (Decision D2 — recommend `commit = "iterate"` for Python scaffolds, `"smoke"` for `NON_PYTHON_STACKS`):**
  - `project-trajectory/process.toml.template` ships `commit = "iterate"` and `landing = "landing"`.
  - When `bootstrap.py --stack <non-python>` runs, it writes `commit = "smoke"` (and `selector = none` in `docs/stack.ini`), matching `bootstrap.py`'s existing non-Python stack rewrites (`[arch-map] mode = files`, `[readability] measures =`).
  - *Why:* Honors the operator's 2026-12-06 re-scope (*"I would expect the canary semantics and test sequences, the 'iterate' semantics and the test segregation to apply to both this repo and the template it provides"*). A fresh Python scaffold has `tests/canary.txt`, `tests/test_canary.py`, and `scripts/iterate_checks.py`, so `commit = "iterate"` works immediately on commit 1.
  - *Alternative (for D2):* Ship `commit = "smoke"` in `process.toml.template` and let adopters opt into `"iterate"`.

### Every reader of `[required-checks] commit` (verified against the code)

1. **`project-trajectory/scripts/kitlib/expected_failure.py::read_commit_check_settings(root)`** (lines 110–195): reads `docs/process.toml` `[required-checks] commit` (refusing absent, empty, whitespace, non-string, or unparseable) and resolves it in `docs/stack.ini` `[check-suites]` (refusing absent section, absent key, empty value, or unparseable) in one parse beside `[product] expected_failure_marker`. Already suite-name-agnostic: resolves `"iterate"` directly to `"python project-trajectory/scripts/run_menu.py iterate"` (this repo) or `"python scripts/iterate_checks.py"` (scaffold).
2. **`project-trajectory/scripts/integrate.py::record_checks` / `_run_commit_checks`** (lines 3002–3036, 3070–3150): calls `read_commit_check_settings(wt)`, executes `settings.commit_checks` in the lane worktree with the primary checkout's harness Python first on `PATH`, then runs the derived review test set through `[product] test`, checks tree immutability, and commits `Checks-Passed: ... checks=commit`. Works unchanged when `commit = "iterate"`; verified by real run in Done-when 5.
3. **`tests/test_expected_failure.py` & `tests/test_integrate_record_checks.py`**: already parametrize suite names; `test_the_shipped_templates_name_a_suite_they_declare` validates that `process.toml.template` `[required-checks] commit` resolves in `stack.ini.template` `[check-suites]` (passes for `"iterate"`).
4. **Affected existing test in this repo:** `tests/test_check_smoke_budget.py::_route_budget_argv("record-checks")` (lines 487–499) hardcodes `assert cp["check-suites"][process_key(ROOT, "required-checks", "commit")].strip() == "python project-trajectory/scripts/run_menu.py smoke"`. Update that test to verify `[check-suites] smoke` directly (since `smoke` stays the declared widening fallback and audit subject until B3).

### Existing adopter re-syncing with `commit = "smoke"`

- `docs/process.toml` and `docs/stack.ini` are adopter-owned (never overwritten on re-sync).
- An existing adopter on `commit = "smoke"` experiences **zero change** after re-syncing: `record-checks` keeps running `smoke`, no `tests/canary.txt` is demanded, and the RESYNC entry (§9) explains step-by-step how to create `tests/canary.txt`, add `[iterate]` + `[check-suites] iterate`, and switch `commit = "iterate"` when ready.

---

## 5. The Landing

### `[required-checks] landing` and `[check-suites] landing`

- **`project-trajectory/process.toml.template`:**
  ```toml
  [required-checks]
  # What a commit on a work branch must pass before it can be recorded
  # (`integrate.py record-checks`), and what a landing must pass once on the
  # exact staged tree before the landing commit (`scripts/landing_checks.py`,
  # `integrate.py` merge slot, and hand landings). Each names a suite declared
  # under `docs/stack.ini` `[check-suites]`. No default for `commit`: an absent
  # or empty key, or a suite `[check-suites]` does not declare, makes
  # `record-checks` refuse. For `landing`, an absent key preserves the prior
  # landing harness (`check.py --tier all --trunk-lane`) for projects whose
  # file predates this setting; an empty or undeclared value refuses before
  # running anything.
  commit = "iterate"
  landing = "landing"
  ```
  *(Rewrites the old `"A landing is not a setting: the merge slot runs the full gate (check.py --tier all) on the refreshed tree"` comment as required by S3.)*
- **`docs/process.toml` (this repo):** sets `commit = "iterate"` and `landing = "landing"` under `[required-checks]`.
- **Absent `landing` key shipped meaning (Trust):**
  - `kitlib.landing.read_landing_suite(root)` returns a typed `LandingSuiteResult(status, suite, command, refusal)`:
    - `status == "absent"`: `[required-checks]` exists (or file predates the key) and `landing` key is absent → legacy adopter behaviour: `integrate.py` runs `check.py --jobs 0 --tier <tier> --trunk-lane [--stage <stage>]` as today, and `pre-commit` is a no-op. Note: if `landing_checks.py` itself is invoked directly on a repo with `landing` absent, it refuses clearly naming `docs/process.toml [required-checks] landing` and how to declare it (never runs an unconfigured default silently).
    - `status == "invalid"`: `docs/process.toml` unparseable, `[required-checks]` not a table, `landing` is `""` / whitespace / non-string, OR `docs/stack.ini` absent/unparseable, `[check-suites]` absent, or `landing` suite missing/empty in `[check-suites]` → **refuses before running anything**, naming the file, section, key, and cause.
    - `status == "declared"`: returns `(suite, command)`.

### Shipped landing step: `project-trajectory/scripts/landing_checks.py` (Decision D1)

- **Name & component:** `project-trajectory/scripts/landing_checks.py` (`Component: CMP-007`, `Consumes: IF-022, IF-037, IF-329, IF-330, IF-331`, `Requests: IF-315`). Renamed from `check_landing.py` for the exact checker-census reason in D1 (`LLR-516`/`IF-144`).
- **CLI surface:**
  - `python scripts/landing_checks.py --work-item <WI-ID> [--base <rev>] [--tip <rev>] [--root <dir>]`
    - Default execution mode: runs on the **staged landing tree** (after `git merge --squash <lane>` + regen + `git add`, or inside `integrate.py refresh` after `git add -A`), BEFORE the landing commit.
  - `python scripts/landing_checks.py --verify [--worktree <dir>] [--tree <40-hex>] [--root <dir>]`
    - Read-only verification via the one shared reader (`kitlib.landing.verify_landing_record`); exits `0` printing the verified record summary if green and bound to the exact staged (or `--tree`) tree, else exits `1` printing the refusal cause. Used by hand landing (`recipes.md` §3) right before `git commit`.
  - `python scripts/landing_checks.py --verify-hook [--root <dir>]`
    - Used by `pre-commit` (Decision D5): checks whether HEAD is on `declared_trunk` AND (`MERGE_HEAD` or `SQUASH_MSG` exists) AND `[required-checks] landing` is declared; if so, runs `verify_landing_record(root, staged_tree)` and reports a clear warning on stderr if absent/mismatched/unreadable (or refuses if D5 chooses hard-refuse).
  - `python scripts/landing_checks.py --escapes [--root <dir>]`
    - Prints the recorded escape count and entries from `<git-common-dir>/kit-landing-escapes.toml` for selector tuning.
- **Execution sequence (fail-closed at every step):**
  1. Resolve `[required-checks] landing` via `kitlib.landing.read_landing_suite(root)`. On `absent` or `invalid`: exit 1 before running anything, naming file + key + cause.
  2. Read staged tree object ID via `git write-tree` (`tree_before`). Refuse if git fails or worktree has unstaged tracked changes that differ from the staged tree (so the suite actually tests the exact tree that will be committed; ignored residue excluded via `_unstaged_dirt`-equivalent check).
  3. **Delete any prior landing record** at `<git-dir>/kit-landing-record.toml` BEFORE starting the suite (so an interrupted, killed, or red run can NEVER leave a stale green record behind).
  4. Run the declared landing command (`shell=True`, with harness Python's directory first on `PATH`, streaming output live to stdout/stderr while teeing a copy in memory for summary + failing-node extraction).
  5. **On nonzero exit (red run):**
     - Extract failing test node IDs from runner output (pytest `FAILED <nodeid>` lines, plus fallback summary if non-pytest).
     - Compute the landing-time escape classification (§6) and atomically append to `<git-common-dir>/kit-landing-escapes.toml` if any failing test lies outside the landing-time selection + canary set.
     - Write **NO** landing record. Exit with the suite's nonzero exit code (or 1), reporting refusal + any recorded escapes.
  6. **On exit 0 (green run):**
     - Re-run `git write-tree` (`tree_after`). If `tree_after != tree_before` (or staged/tracked files mutated during the suite), **refuse** (exit 1, write NO record, name the moved tree).
     - Extract the last non-empty summary line from output (e.g. `4520 passed, 3 skipped in 1820.12s`).
     - Atomically write `<git-dir>/kit-landing-record.toml` (`kitlib.observation.atomic_write`, `IF-315`) with `exit_status = 0`.
     - Verify the written record immediately through `kitlib.landing.verify_landing_record(root, tree_before)` before printing `LANDING PASS` and exiting 0.

### Why NOT reuse LLR-192's `docs/test/evidence` (explicit comparison)

| Dimension | LLR-192 (`docs/test/evidence`) | Landing record (`<git-dir>/kit-landing-record.toml`) |
|---|---|---|
| **Storage** | Committed inside the repo tree | Untracked per-worktree git metadata (`git rev-parse --git-path kit-landing-record.toml`) |
| **Tree binding** | Self-excluding SHA-256 over spine + `[paths] src/tests` (cannot bind to `git write-tree` because the file itself would alter the tree hash) | Exact 40-hex `git write-tree` SHA-1 of the staged landing tree |
| **Stage side-effect** | Presence folds source tree into `docs/stage` fingerprint and promotes `DevStg-Impl` → `DevStg-Release` (only legal on a settled spine) | Zero effect on `docs/stage` — landing happens at every rung (`DevStg-Reqs`, `DevStg-Tests`, `DevStg-Impl`) |
| **Required fields** | `outcome`, `tier`, `command`, `revision`, `binding` | `work_item`, `tree`, `suite`, `summary`, `exit_status`, `escape_log`, `recorded_at` |
| **Parallel worktrees** | Single tracked path; would conflict across lanes | Per-worktree `<git-dir>`; parallel speculative refreshes never collide |

Therefore, reusing `docs/test/evidence` would break `docs/stage` derivation and cannot bind to `git write-tree`. A separate untracked per-worktree TOML record (`IF-330`) is the right carrier.

### Landing record format & ONE shared reader (Decision D3)

- **Home:** `kitlib.landing.landing_record_path(wt)` → `Path(git rev-parse --git-path kit-landing-record.toml)` resolved relative to `wt`.
- **Fields (TOML):**
  ```toml
  work_item = "WI-1111"
  tree = "0123456789abcdef0123456789abcdef01234567"
  suite = "landing"
  summary = "4520 passed, 3 skipped in 1620.4s"
  exit_status = 0
  escape_log = "<repo-git-common-dir>/kit-landing-escapes.toml"
  recorded_at = "2026-12-06T22:15:00Z"
  ```
- **ONE shared reader (`kitlib.landing.verify_landing_record(wt, expected_tree)`):**
  Returns `LandingVerification(ok: bool, record: dict | None, refusal: str | None)`. Never raises on missing/unreadable/malformed files. Refuses naming exact cause on every failure state:
  1. Record file absent → `"landing record absent at <path>; run landing_checks.py on the staged tree"`
  2. File unreadable (`OSError`, bad UTF-8) → `"landing record unreadable at <path>: <err>"`
  3. Malformed TOML or missing/wrong-type required field → `"landing record malformed at <path>: <detail>"`
  4. `exit_status != 0` → `"landing record at <path> is not green (exit_status=<n>)"`
  5. `record["tree"] != expected_tree` → `"landing record names tree <rec_tree>, expected <expected_tree> (tree moved after the landing run)"`
  6. Otherwise returns `ok = True, record = parsed, refusal = None`.

### Every consumer calling the one shared reader

1. **`landing_checks.py` (`--verify`, `--verify-hook`, and post-write self-check):** calls `kitlib.landing.verify_landing_record(root, staged_tree)`.
2. **Merge slot in `project-trajectory/scripts/integrate.py` (`_run_landing_checks` and `integrate_one`):**
   - In `refresh` → `_run_landing_checks(wt, root, tier, stage, work_item, base, work_tip)`: calls `kitlib.landing.read_landing_suite(wt)`.
     - `absent` → runs legacy `check.py --jobs 0 --tier <tier> --trunk-lane [--stage <stage>]` (unchanged for pre-existing adopters & existing `test_integrate_station.py` fixtures).
     - `invalid` → returns `(False, "", refusal)` BEFORE running anything.
     - `declared` → runs `landing_checks.py --root <wt> --work-item <wi> --base <base> --tip <work_tip>`, then calls `kitlib.landing.verify_landing_record(wt, staged_tree)` (`IF-332`) — refusing if not green for the exact staged tree.
   - In `integrate_one(root, branch, tier)`: after `_landing_ready` / `refresh` confirms `Checks-Passed: ... checks=landing` (skipping only for adjudication `checks=none` or `landing` absent), resolves the lane worktree `wt` holding `branch` and calls `kitlib.landing.verify_landing_record(wt, tip_tree)` BEFORE `git merge --no-ff`. If the record is missing, unreadable, non-zero, or names another tree, `integrate_one` refuses and merges nothing.
3. **Hand landing (`recipes.md` §3, `HANDOFF.md` §7):** after staging the squash/merge + regeneration + expected-failure marker check, runs `landing_checks.py --work-item <WI-ID> --base <merge-base> --tip <lane>`, then runs `landing_checks.py --verify` (the same shared reader) before `git commit`.

### Commit hook visibility on a hand landing commit without a record (Decision D5)

- **Can `pre-commit` see it?** **Yes** — on a `git merge --squash <lane>` or `git merge --no-ff --no-commit <lane>` commit on trunk, git has written `SQUASH_MSG` or `MERGE_HEAD` in `<git-dir>`, `git branch --show-current` equals `declared_trunk`, and `git write-tree` gives the exact staged tree.
- **Recommended behaviour (D5):** `project-trajectory/hooks/pre-commit` invokes `"$PY" "$SCRIPTS_DIR/landing_checks.py" --verify-hook --root "$REPO_ROOT"` as a **report-only warning** (prints a loud `WARN: landing commit has no valid landing record (<cause>) — run landing_checks.py before committing` on stderr, exits `0`).
  - *Why report-only rather than hard-refuse:* (1) `## Trust` Bound states *"the plan says whether the commit hook can see a landing commit that lacks its record and, if it can, reports it"*; (2) S2 explicitly says *"The commit hook's own floor steps are unchanged (B7 is a later row)"*; (3) existing hook tests (`test_text_then_act.py`, `test_plan_gate.py`, `test_adoption_record.py`, `test_id_landing.py`, `test_done_when_blessing.py`) run `git merge --squash` with `process.toml.template` and hooks active without running a landing suite first — a hard refusal would force modifying unrelated test fixtures. (Alternative: hard-refuse in `pre-commit` + exempt or satisfy those fixtures — surfaced in D5.)
- **Explicit bound (stated in hook comment and prose):** A fast-forward merge, a `--no-verify` bypass, a plain `git merge` (without `--no-commit`), or a hand-forged `<git-dir>/kit-landing-record.toml` lies outside the hook's reach (`PROCESS.md` §6).

---

## 6. The Escape Record (Decision D4)

- **One named home:** `<git-common-dir>/kit-landing-escapes.toml`, resolved by `kitlib.landing.escape_log_path(root)` via `git rev-parse --git-common-dir` (normalized POSIX path stored in the landing record's `escape_log` field).
  - *Why `<git-common-dir>` instead of a tracked file under `docs/test/` (D4):* An escape is written during a **refused, red landing run**, right before the landing tree is reset (`git reset --hard HEAD` in hand landing, or `undo()` in `integrate.py refresh`). A tracked file in the working tree would be wiped by the reset or dirty trunk across retries; `<git-common-dir>/kit-landing-escapes.toml` survives every reset and worktree unload, stays repo-wide across trunk and all lane worktrees, never dirties `git status`, and is pointed to directly by the landing record's `escape_log` field.
- **Fields per `[[escape]]` entry:**
  ```toml
  [[escape]]
  work_item = "WI-1111"
  suite = "landing"
  recorded_at = "2026-12-06T22:10:00Z"
  failing_tests = ["tests/test_other.py::test_regression"]
  escapes = ["tests/test_other.py::test_regression"]
  changed_paths = ["project-trajectory/scripts/kitlib/config.py"]
  selection_files = ["tests/test_process_config.py"]
  selection_widen = ""
  canary_nodes = ["tests/test_bootstrap.py::test_default_scaffold"]
  ```
- **How the landing-time selection is computed (Trust source of truth):**
  - On a red landing run, `landing_checks.py` computes ONE selection on the landing tree itself using `iterate_checks.plan(root, base, tip=tip)` over the work item's whole change (`merge-base..tip`, passed via `--base` / `--tip`, or inferred from `MERGE_HEAD`/`SQUASH_MSG` against `HEAD` if omitted), plus `canary_nodes = read_canary_list(root)`.
  - If `selection.widen` is set (the selector widened to smoke+canary), no smoke/canary test is an escape; any failing test outside the widened set (e.g. a non-smoke slow test) IS an escape.
  - Otherwise, a failing test node `path::name` is covered if `path in selection_files` OR `node in canary_nodes` (matching base node id before `[...]` parametrize suffix). Any failing test NOT covered is an **escape**.
  - When `escapes` is non-empty, `kitlib.landing.append_escape(...)` writes the entry atomically (`IF-315`) **before** reporting the landing refusal.
  - When every failing test IS inside the landing-time selection + canary set, NO escape entry is appended (it was a catchable/in-selection red, not a selector escape).
  - If failing test node ids cannot be parsed from a non-pytest runner's output, records `failing_tests = ["<unparsed: runner exit N>"]` and `escapes = []` without crashing, noting that per-test escape classification requires pytest node-id output.
- **What this cannot see (stated explicitly in code, prose, and Deliverable):**
  1. No per-commit iterate record is kept, so a test skipped by an earlier commit's narrower diff that IS selected by the whole `merge-base..tip` change is **not** counted as an escape.
  2. A test failing inside a non-pytest runner that does not emit parseable `FAILED <nodeid>` lines cannot be classified individually.
  3. An escape is telemetry for tuning the selector or canary list — **never** a reason to widen the commit default (README §4).

---

## 7. Spine Rows (Checked Against All Three Row Rules)

### SR decision (Decision D6)

- **Recommendation (D6 — Option A):** **Do NOT mint a new SR.** Amend `SR-006` (*"Gate/tier harness enforces required steps"*, `SN-004`, `SN-008`, `B-09`) in place to include the two harness suite-selection obligations (change-selected commit checks with a bounded canary set and non-selectable fallback; declared landing-suite verification bound to the staged landing tree with escape recording).
  - *Why:* `WI-1111` has `sr_refs = ["SR-006"]` and reserves `LLR 611–620` under `SR-006` (`"No SR unless the coordinator confirms the plan's argument for one"`). However, checking **Row Rule 3** ("A child must not exceed or contradict its parent") against `SR-006`'s current text shows `SR-006` does not yet mention change-selected commit checks, a bounded canary set, or a tree-bound landing record and escape log. Without amending `SR-006` (Option A) or minting `SR-252` (Option B), an adjudication sitting enforcing Rule 3 would return `LLR-611..618` for exceeding `SR-006`. Option A keeps `SN-004`/`SN-008`/`B-09` cohesive in one SR without minting an unbudgeted SR ID.

### Amended accepted rows (with clause accounting)

#### 1. `SR-006` (`Accepted` → amended text, status kept `Accepted` until sitting; contingent on D6 Option A)
- **Added clause to `requirement`** (appended at end):
  > "...and shall provide both a change-selected commit-check suite with a bounded, validated canary set (falling back to the declared smoke tier and canary set on stacks without a change selector, never a silent empty run) and a declared landing-suite check that binds a green run by value to the exact staged landing tree through one shared record reader and records any red landing failure outside the landing-time selection and canary set as an escape."
- **Added clause to `acceptance_criteria`** (appended at end):
  > "...for commit checks, a records-only change runs lints without tests, a behaviour change runs the tests mapped from the change plus the bounded canary set (widening with a stated reason when unmappable), a stack without a change selector runs its declared smoke tier and canary set rather than an empty run, and an absent, empty, duplicate, over-cap, or dangling canary list refuses; for landing, a declared landing suite runs once on the staged landing tree before commit, writes a green record bound to that exact tree object identity only on exit zero, every landing consumer verifies it through one shared reader and refuses an absent, unreadable, non-zero, or tree-mismatched record, an absent landing setting preserves prior behaviour while an empty or undeclared one refuses, and a red landing test outside the landing-time whole-change selection and canary set is recorded as an escape before refusal."
- **Clause accounting:** All existing clauses of `SR-006` preserved byte-for-byte; two additive clauses cover `LLR-611..618` cleanly so no child exceeds `SR-006`.

#### 2. `LLR-006` & `TC-006` (`Accepted` → amended text, status kept `Accepted` until sitting; Decision D8)
- **Why:** `iterate_checks.py` needs `check.py` to run all stage-scoped lint/format/trace/freshness checks for downstream adopters without running the test-suite step (`--skip-tests`).
- **Clause added to `LLR-006` `detail`** (appended before the final `LLR-141` sentence):
  > "Under the test-omitting plan mode, the test execution step and any project step serialized onto that test step's lane are omitted from the built plan while every other required step for the stage runs under the same missing-tool and exit rules."
- **Clause added to `TC-006` `method` and `expected`:**
  - `method` addition: `"; and build and run a gate plan under the test-omitting mode over a project declaring both the test step and a step serialized onto its lane."`
  - `expected` addition: `"; under the test-omitting mode, the test step and any step serialized onto its lane are absent from the plan while every other required step still runs and governs the exit status."`
- **Clause accounting:** Every existing clause of `LLR-006` and `TC-006` stays verbatim; one new clause in `LLR-006` is 1:1 driven by the new clause in `TC-006` and sits strictly inside `SR-006`.

#### 3. `LLR-190` (`Accepted` — Decision D7)
- **Clause accounting:** `LLR-190`'s `detail` (CI `[ci-tiers]` declaration pinning `push=smoke`, `pull_request=full`, `tag=release`) and `TC-185` (`tests/test_ci_tier_declaration.py`) are **NOT changed** in WI-1111 because changing CI's `push` trigger from `smoke` to `iterate` is **B6** (a separate future work item). Only one phrase in `LLR-190`'s `rationale` (*"smoke per commit"* → *"the fast commit checks per commit (the smoke tier on push in CI)"*) is optionally clarified so `rationale` does not contradict `PROCESS_OPTIONS.md`; zero behavioural change to `detail` or `TC-185`.

#### 4. `LLR-207`, `LLR-343`, `LLR-344`, `LLR-368` (audited — NO amendment needed)
- `LLR-207` already says `record-checks` reads the commit checks from the lane's own declarations with no default — works for `commit = "iterate"` unchanged.
- `LLR-343` (commit-check failure cap) and `LLR-344` (passed-checks gate for review draws) are suite-name-agnostic — no amendment needed.
- `LLR-368` (expected-failure marker) already parses commit checks and marker from one read — no amendment needed.

### New `Drafted` Interface rows (`IF-329`–`IF-332`) & amended `Drafted` Interfaces (`IF-022`, `IF-037`, `IF-315`)

*(All `Drafted`, zero code filenames or Python symbols in any cell.)*

- **Amended `IF-022` (`Drafted`, `owner = CMP-007`):** Append to `data`:
  > `; [iterate] selector (auto, python-pytest, or none), canary_list (repo-relative canary list path), canary_max (inclusive positive integer cap), optional extra_src (extra source roots), optional lints (commit-check lint commands), and optional canary_command (stack-native canary command for non-selectable stacks)`
- **Amended `IF-037` (`Drafted`, `owner = CMP-008`):** Add to `data` under `[required-checks]`:
  > `and optional landing (name of a declared check suite that a landing must pass once on the staged landing tree)`
- **Amended `IF-315` (`Drafted`, `owner = CMP-006`):** Add `"CMP-007"` to `requestors` (`["CMP-007", "CMP-008", "CMP-009"]`).

- **`IF-329`** (`status = "Drafted"`, `owner = "CMP-007"`, `consumers = ["CMP-007", "external:downstream adopter"]`, `channel = "file"`, `version = "v1"`, `interface_to_external = "B-05"`):
  - `data`: `"UTF-8 line-oriented canary list: blank lines and hash-prefixed comment lines ignored; each remaining line is one unique test node identifier, with cardinality from one up to the declared inclusive canary maximum."`
  - `rationale`: `"Gives the fixed-size canary set one human-edited, diff-reviewable file shared by commit-check execution, landing escape classification, and test-collection validation."`
- **`IF-330`** (`status = "Drafted"`, `owner = "CMP-007"`, `consumers = ["CMP-007", "CMP-008"]`, `channel = "file"`, `version = "v1"`):
  - `data`: `"Untracked per-worktree structured key-value landing record stored in the worktree's version-control metadata directory: work item identifier, forty-hex staged tree object identity, declared suite name, single-line run summary, integer exit status zero, escape record home pointer, and UTC timestamp."`
  - `rationale`: `"Binds a passing landing-suite run by value to the exact staged tree object identity without dirtying the working tree, colliding across parallel worktrees, or altering derived stage state."`
- **`IF-331`** (`status = "Drafted"`, `owner = "CMP-007"`, `consumers = ["CMP-007", "external:operator"]`, `channel = "file"`, `version = "v1"`):
  - `data`: `"Untracked repo-wide append-only structured escape log stored in the repository's shared version-control metadata directory: each entry records work item identifier, suite name, UTC timestamp, failing test identifiers, escaped test identifiers outside the landing-time selection and canary set, changed paths, selected test files, widening reason if any, and canary list entries."`
  - `rationale`: `"Persists selector-escape facts across refused landing resets and worktree unloads in one repository-wide home pointed to by the landing record."`
- **`IF-332`** (`status = "Drafted"`, `owner = "CMP-007"`, `requestors = ["CMP-008"]`, `channel = "call"`, `version = "v1"`):
  - `data`: `"request: a worktree root and either a landing-suite lookup, a landing-record verification against an expected forty-hex tree object identity, or a canary configuration lookup; answer: the resolved landing-suite state (absent, declared suite and command, or refusal), a verification verdict (accepted with record or refused naming the cause), or the declared canary list path and cap."`
  - `rationale`: `"Provides one shared landing-setting and landing-record verification seam so the landing driver, serial merge slot, and hand-landing route cannot disagree on whether a tree holds a valid landing pass."`

### New `Drafted` Design rows (`LLR-611`–`LLR-618`, all `sr_refs = ["SR-006"]`, `status = "Drafted"`, `phase = 6`)

*(Every row strictly checked against the three row rules: NO code files, module names, function names, CLI flags, symbols, or test names in any cell; declarative present tense, no `shall`; ONE obligation per row with every clause tested; strictly inside `SR-006`.)*

1. **`LLR-611` — Change-selected commit checks** (`constrains = ["IF-022"]`, `test_refs = "TC-727"`):
   - `detail`: `"The commit-check selector computes the changed paths between the declared integration base and the working tree. A change touching only records or declared generated views runs the declared lints and no tests. A behaviour change runs the declared lints first and stops on any lint failure; when lints pass, it runs in one test invocation the union of changed test files, tests referencing a changed source module or changed non-source behaviour file, spine-linked tests for changed source modules, and the canary set. When candidate tests for a shared source module exceed the hub threshold and the diff touches only named definitions, selection narrows to tests referencing those definitions or matching their requirement tags. Changes to shared test harness configuration, non-helper test-fixture hooks, or an explicit wide request widen to the declared smoke tier and canary set with a printed reason. A behaviour file that no test maps to is printed as unmapped information without failing the run."`
   - `rationale`: `"Keeps per-commit feedback proportional to the change while stopping broken lints early, narrowing shared-module churn to touched definitions, and widening transparently whenever change mapping cannot be trusted."`

2. **`LLR-612` — Stack-neutral fallback when no change selector applies** (`constrains = ["IF-022"]`, `test_refs = "TC-728"`):
   - `detail`: `"The commit-check driver determines whether change selection applies from the toolchain profile's selector mode and test runner declaration, refusing an unrecognized selector mode before running anything. When no change selector applies, a records-only change still runs the declared lints alone, while any behaviour change announces the fallback and runs the declared lints, the declared smoke tier, and the declared stack-native canary command or canary entries; an absent or empty test runner or absent smoke tier declaration refuses before running, so a non-selectable stack never passes on a silent empty test run."`
   - `rationale`: `"Preserves stack neutrality across non-Python toolchains by routing stacks without an AST change selector onto their declared smoke tier and canary check rather than silently skipping tests."`

3. **`LLR-613` — Bounded canary list and fail-closed validation** (`constrains = ["IF-022", "IF-329"]`, `test_refs = "TC-729"`):
   - `detail`: `"The canary configuration reads its list path and inclusive positive maximum count from the toolchain profile, refusing a non-positive or non-integer cap, and registers the canary test marker in the shipped test configuration. Whenever the change-selected commit suite runs, the canary validator checks the list before executing lints or tests and refuses an absent file, an empty list, a duplicate entry, a count above the inclusive cap, or a node naming a missing test file or missing test item, naming the list path and violated condition. A fresh selectable scaffold ships a valid starter canary list and starter canary test; an existing project staying on the smoke commit suite is unaffected while the change-selected suite is not invoked."`
   - `rationale`: `"Prevents silent erosion or unbounded growth of the fixed canary floor while keeping existing smoke-tier adopters unblocked until they opt in."`

4. **`LLR-614` — Declared landing suite setting and legacy absence** (`constrains = ["IF-022", "IF-037"]`, `test_refs = "TC-730"`):
   - `detail`: `"The landing-suite reader reads the landing suite name from the policy file's required-checks table and resolves its shell command from the toolchain profile's check-suites table. An unparseable policy or toolchain file, a non-table required-checks section, an empty, blank, or non-text landing value, or a suite name absent or empty in the check-suites table refuses before running anything, naming the file, key, and cause. When the landing key is absent in a policy file that predates the setting, landing routes preserve prior full-gate behaviour without rewriting the project's policy file; invoking the landing driver directly with an absent landing key refuses naming the policy file and key."`
   - `rationale`: `"Makes the landing suite an explicit, fail-closed project policy while preserving backwards compatibility for existing adopters whose policy file predates the key."`

5. **`LLR-615` — Landing step execution and tree-bound landing record** (`constrains = ["IF-330", "IF-315"]`, `test_refs = "TC-731"`):
   - `detail`: `"The landing driver resolves the declared landing suite, refuses unstaged tracked divergence from the index, captures the staged tree object identity before execution, deletes any prior per-worktree landing record, and runs the declared landing suite once on that staged tree. On a nonzero exit or interrupted run, no landing record is written and the driver exits nonzero. On exit zero, the driver re-reads the staged tree object identity, refuses without writing a record if the tree moved during the run, and otherwise atomically writes the untracked per-worktree landing record carrying the work item identifier, exact staged tree object identity, suite name, summary line, exit status zero, escape record home pointer, and UTC timestamp."`
   - `rationale`: `"Guarantees that a landing record can exist only for a completed green run over the exact staged tree that did not mutate during execution."`

6. **`LLR-616` — One shared landing-record reader for every landing consumer** (`constrains = ["IF-330", "IF-332"]`, `test_refs = "TC-732"`):
   - `detail`: `"One shared reader verifies the per-worktree landing record against an expected staged or tip tree object identity and never raises on unreadable or malformed input. It accepts only a parseable record containing every required field with exit status zero and a recorded tree object identity equal to the expected tree, and refuses an absent, unreadable, malformed, non-zero, or tree-mismatched record naming the cause. The landing driver's verification mode, the serial merge slot before merging a refreshed branch, and the hand-landing route each verify landing clearance through this one reader when a landing suite is declared."`
   - `rationale`: `"Eliminates divergent pass criteria across automated and manual landing routes so no tree can land on a stale, missing, or damaged record."`

7. **`LLR-617` — Landing-time escape recording on red landing runs** (`constrains = ["IF-331", "IF-315"]`, `test_refs = "TC-733"`):
   - `detail`: `"When a landing suite run fails, the landing driver computes one landing-time selection using the landing tree's own change selector over the work item's whole change from merge base to tip plus the canary set. Every failing test outside that union is classified as an escape; when one or more escapes exist, the driver atomically appends an entry recording the work item, suite, failing tests, escaped tests, changed paths, computed selection, canary set, and timestamp to the single repository-wide escape log pointed to by the landing record before reporting refusal. Failing tests inside the selection or canary set append no escape entry, and an escape never widens the commit-check default."`
   - `rationale`: `"Captures selector misses as durable tuning evidence that survives refused-landing tree resets without keeping per-commit test histories or inflating commit checks."`

8. **`LLR-618` — Commit-hook visibility of hand landing commits lacking a valid landing record** (`constrains = ["IF-330"]`, `test_refs = "TC-734"`):
   - `detail`: `"When the pre-commit hook runs on the declared integration branch with an active merge or squash marker and the landing suite setting is declared, it checks the staged tree through the shared landing-record reader and reports an absent, unreadable, non-zero, or tree-mismatched landing record naming the cause and the landing step. It emits no warning when a valid green record matches the staged tree, on non-integration branches, on ordinary commits lacking a merge or squash marker, or when the landing suite setting is absent."`
   - `rationale`: `"Surfaces an unchecked hand landing directly at commit time without breaking non-landing commits or legacy adopters."`

### New `Drafted` Test Cases (`TC-727`–`TC-734`, all `status = "Drafted"`, `phase = 6`, `automated = "Yes"`)

| TC-ID | Verifies | Level / Tier | Method (contract terms, no code names) | Expected |
|---|---|---|---|---|
| `TC-727` | `SR-006`, `LLR-611`, `IF-022` | Integration / Smoke | Drive the commit-check selector and runner over: a records-only change; a single-script change; a shared-module change touching one named definition versus a module-level change; a shared harness or fixture-hook edit and an explicit wide request; an unmapped non-source behaviour file; and a failing lint beside a passing test. | Records-only runs lints and zero tests; single-script runs its mapped tests plus the canary set; shared-module narrows to tests matching the touched definition and keeps full candidates on module-level edits; harness/fixture/wide widens to smoke plus canary with a stated reason; unmapped behaviour file is reported without failing; lint failure exits nonzero before running tests. |
| `TC-728` | `SR-006`, `LLR-612`, `IF-022` | Integration / Smoke | Drive the commit-check driver on a project configured with no change selector (and an unrecognized selector mode), over a records-only change, a behaviour change with declared smoke tier and canary command, a behaviour change with an absent smoke tier, and an absent test command. | Unrecognized mode refuses before running; records-only runs lints alone; behaviour change announces fallback and runs lints, smoke tier, and canary command rather than an empty run; absent smoke tier or test command refuses before running. |
| `TC-729` | `SR-006`, `LLR-613`, `IF-022`, `IF-329` | Unit / Smoke | Validate canary lists at exact cap, one over cap, with duplicates, with a missing test file, with a missing test item in an existing file, absent under iterate, empty under iterate, and with a non-positive cap; also bootstrap a fresh selectable scaffold and a non-selectable scaffold and verify an existing smoke-suite adopter with no canary list. | Exact-cap valid list passes; over-cap, duplicate, dangling file, dangling test item, absent-under-iterate, empty-under-iterate, and invalid cap each refuse naming the list file and cause; fresh selectable scaffold ships a valid starter list, starter canary test, and registered canary marker; smoke-suite adopter without a canary list passes unaffected. |
| `TC-730` | `SR-006`, `LLR-614`, `IF-022`, `IF-037` | Unit / Smoke | Drive the landing-suite reader across: a valid declared landing suite, an absent landing key, empty/blank/non-text landing values, an unparseable policy file, a non-table required-checks section, an absent check-suites section, an undeclared suite name, and an empty suite command; also drive both commit-suite readers with the iterate suite declared and with invalid commit keys. | Valid landing suite returns suite and command; absent key reports legacy absence (and direct landing-driver invocation refuses naming file and key); every invalid state refuses before running anything naming file, key, and cause; commit-suite readers resolve iterate and refuse invalid commit keys. |
| `TC-731` | `SR-006`, `LLR-615`, `IF-330`, `IF-315` | Integration / Full | Run the landing driver on a staged landing tree with: a passing landing suite; a failing landing suite after a prior green record existed; an interrupted run; a suite that mutates a tracked staged file mid-run; and unstaged tracked dirt before launch. | Passing run deletes any prior record, writes an atomic untracked per-worktree record carrying all required fields bound to the staged tree identity, and exits zero; failing or interrupted run leaves no green record and exits nonzero; mid-run tree mutation and pre-run unstaged dirt refuse without writing a record. |
| `TC-732` | `SR-006`, `LLR-616`, `IF-330`, `IF-332` | Integration / Full | Drive the shared landing-record reader directly and through all three consumers (landing verifier, serial merge-slot refresh/merge, and hand-landing check) across: matching green record, absent record, unreadable/truncated record, malformed record, non-zero exit record, and a record whose tree differs from the staged or tip tree after an edit. | Matching green record is accepted by every consumer; every other state is refused by every consumer naming the cause, and the merge slot merges nothing on refusal. |
| `TC-733` | `SR-006`, `LLR-617`, `IF-331`, `IF-315` | Integration / Full | Run the landing driver on a failing suite where (a) a failing test lies outside the merge-base-to-tip selection and canary set, and (b) every failing test lies inside the selection or canary set; reset the staged tree after the refusal and inspect the escape log and a subsequent green landing record's escape-log pointer. | Case (a) appends an escape entry carrying work item, failing tests, escaped tests, changed paths, landing-time selection, and canary set before refusing, and the entry survives tree reset; case (b) appends no escape entry; a green landing record points at the same escape log home. |
| `TC-734` | `SR-006`, `LLR-618`, `IF-330` | Integration / Full | Run the pre-commit hook landing-record check on an integration branch with an active squash or merge marker when the landing record is absent, tree-mismatched, and valid green; repeat on a non-integration branch, on an ordinary commit without a merge/squash marker, and with the landing key absent. | Reports a clear warning naming cause and landing step when absent or tree-mismatched on a landing commit with landing declared; emits nothing when a matching green record exists, off the integration branch, on a non-landing commit, or when the landing key is absent. |

---

## 8. `## Trust` Input-State → Test Matrix (Red-First / One-Line Breakage)

Every input state named in `WI-1111 ## Trust` maps directly to a concrete test function in `tests/test_check_iterate.py` and the new `tests/test_landing_checks.py` (every test must fail before the production code is written, or on a one-line planted breakage for existing readers):

| `## Trust` Input State | Test Module & Function | Failure Proof |
|---|---|---|
| `commit` absent / empty / non-str / undeclared suite | `tests/test_expected_failure.py::test_each_undeclared_state_names_the_key_and_the_cause` (existing) + `test_landing_checks.py::test_commit_suite_iterate_resolves_through_both_readers` | One-line breakage on `read_commit_check_settings` fails test |
| `landing` absent (adopter predating key) | `tests/test_landing_checks.py::test_absent_landing_key_preserves_legacy_integrate_behaviour` & `test_direct_landing_driver_refuses_absent_landing_key` | Red-first before `read_landing_suite` |
| `landing` empty / whitespace / non-str / unparseable TOML / non-table | `tests/test_landing_checks.py::test_invalid_landing_policy_refuses_before_running` (parametrized) | Red-first; verifies zero command execution |
| `landing` names undeclared or empty `[check-suites]` entry | `tests/test_landing_checks.py::test_undeclared_or_empty_landing_suite_refuses_before_running` | Red-first; verifies file + key named, zero execution |
| Landing suite red (nonzero exit) | `tests/test_landing_checks.py::test_red_landing_run_writes_no_green_record_and_clears_prior` | Red-first; plants prior green record and proves it is cleared |
| Landing suite interrupted / not finished | `tests/test_landing_checks.py::test_interrupted_landing_run_leaves_no_record` | Red-first; simulates `KeyboardInterrupt`/signal mid-run |
| Tree moved during landing run | `tests/test_landing_checks.py::test_mid_run_tree_mutation_refuses_and_writes_no_record` | Red-first; stub suite stages an edit and exits 0 |
| Landing record absent at verification / merge slot / hand landing | `tests/test_landing_checks.py::test_shared_reader_and_all_consumers_refuse_absent_record` | Red-first across verifier + `integrate_one` |
| Landing record unreadable / truncated / malformed / non-zero `exit_status` | `tests/test_landing_checks.py::test_shared_reader_refuses_corrupt_or_nonzero_record` (parametrized) | Red-first; never raises, names cause |
| Landing record names another tree (tree moved after green run) | `tests/test_landing_checks.py::test_shared_reader_and_consumers_refuse_tree_mismatch` | Red-first; edit + stage after green run refuses merge |
| Red landing run on test OUTSIDE `merge-base..tip` selection + canary | `tests/test_landing_checks.py::test_red_outside_selection_records_escape_and_survives_reset` | Red-first; verifies all escape fields + survival after `git reset --hard` |
| Red landing run on test INSIDE selection or canary | `tests/test_landing_checks.py::test_red_inside_selection_or_canary_records_no_escape` | Red-first; verifies escape log untouched |
| Canary list over cap (`cap + 1`) vs exact at cap (`cap`) | `tests/test_check_iterate.py::test_canary_validation_cap_boundary` | Red-first; `cap` passes, `cap + 1` refuses naming file |
| Canary list duplicate entry | `tests/test_check_iterate.py::test_canary_validation_refuses_duplicate` | Red-first |
| Canary list dangling file or dangling test function | `tests/test_check_iterate.py::test_canary_validation_refuses_dangling_file_and_node` | Red-first |
| Canary list absent or empty while `iterate` in use | `tests/test_check_iterate.py::test_canary_validation_refuses_absent_or_empty_under_iterate` | Red-first (including on records-only change) |
| Non-selectable stack (`selector = none` / non-pytest) fallback | `tests/test_check_iterate.py::test_non_selectable_stack_runs_smoke_and_canary_never_empty` | Red-first; proves absent smoke refuses & valid runs smoke+canary |
| Adopter keeping `commit = "smoke"` with no canary list | `tests/test_check_iterate.py::test_smoke_adopter_without_canary_list_is_unaffected` | Red-first / regression guard |
| Pre-commit hook on hand landing commit lacking/mismatched record | `tests/test_landing_checks.py::test_pre_commit_hook_reports_missing_or_mismatched_landing_record` | Red-first; covers squash, merge, valid, non-landing, and absent-key arms |

---

## 9. Exact Prose Changes, Byte Budgets & Full `RESYNC_PACK.md` Entry

### Byte-budget accounting (`byte-budget-guard/SKILL.md`)

- `CLAUDE.md`: currently `8,052` bytes (cap `8,500`, headroom `448` bytes). The replacement below is ~`240` bytes SHORTER than the old paragraph → estimated new size ~`7,810` bytes (well under cap; builder measures exact byte count and re-stamps all 3 copies of `byte-budget-guard/SKILL.md` plus `SKILL.md`'s own row).
- `project-trajectory/PROCESS_OPTIONS.md`: currently `202,221` bytes (watched). Replacement is ~`+25` bytes net; builder re-stamps exact delta + reason in all 3 copies of `byte-budget-guard/SKILL.md`.
- `project-trajectory/AGENTS.template.md`: currently `9,964` bytes (cap `10,000`, `36` bytes free) — **DO NOT TOUCH**.
- **3-copy skill sync rule:** Every edit to `session-protocol/SKILL.md`, `coordinator-cycle/references/recipes.md`, and `byte-budget-guard/SKILL.md` MUST be mirrored byte-identical across `project-trajectory/skills/`, `.claude/skills/`, and `.agents/skills/` (`tests/test_skills_sync.py`).

### 9.1 `project-trajectory/PROCESS_OPTIONS.md` ("Phase cadence" & "Parallel test execution", lines 2189–2206)

1. Replace *"Test-impact selection ("run only the relevant tests") is **rejected**: a missed transitive dependency passes silently and the coverage floor breaks, so the sanctioned cheap per-commit layer for a slow suite is the declared **smoke** tier (`stack.ini [tiers]` — `pytest -m smoke` per commit, full tier at gates), not a guessed subset."* with:
   > Test selection ("run the tests this change names") is the **inner loop**, never evidence for a landing. A selection can miss a dependency, so a green from it supports one claim only: this change works. The unfiltered suite still runs once per landing (declared under `[required-checks] landing` and bound by tree identity to the staged landing tree), which is where a miss is caught and recorded as an escape, and coverage is judged at gate and release runs. A project whose suite is slow runs `iterate` (lints, selected tests, and a small fixed canary set) per commit rather than growing its smoke tier; a stack without a change selector falls back to its declared smoke tier and canary set.
2. In the following **"Parallel test execution"** paragraph (line 2203), replace *"It is the right lever for a slow suite because test-impact selection is **rejected** (above), so the sanctioned speed-ups are the **smoke** tier per commit and **parallel execution** at the gate."* with:
   > Parallel execution pairs with `iterate` per commit: `iterate` keeps the inner loop proportional to the change, while `-n auto` shrinks the unfiltered landing and gate runs where every test still executes.

### 9.2 `project-trajectory/skills/session-protocol/SKILL.md` §3 (lines 83–124; mirror to `.claude/skills/` and `.agents/skills/`)

Replace lines 88–118 (from the code block through *"never end a turn waiting on one."*) with:

```markdown
Three sets of required checks, each named for the claim it supports. Quote a
green with the checks that produced it:

- **iterate** (`run.cmd iterate` / `python project-trajectory/scripts/run_menu.py iterate`),
  before each commit (`[required-checks] commit = "iterate"`): the strict lints,
  beside the tests this change names and the fixed-size canary set
  (`tests/canary.txt`, cap declared in `docs/stack.ini` `[iterate] canary_max`).
  A change of records alone runs the lints and no test. A change the selector
  cannot map widens to the smoke tier plus canary and says so; unmapped
  non-source files print as information, not a failure.
- **landing** (`python project-trajectory/scripts/landing_checks.py --work-item WI-NNN`),
  once per work item on the staged landing tree before the landing commit
  (`[required-checks] landing`): the unfiltered suite (`[check-suites] landing`),
  writing an untracked per-worktree landing record bound to the exact staged
  tree object id. A red landing test outside the landing-time whole-change
  selection and canary set is recorded as an escape in the repo-wide escape log
  before refusal.
- **release**, at phase close: the full `check.py --gate <gate>` (unfiltered
  suite + coverage) and `run.cmd audit`.

The canary set (`tests/canary.txt`) is fixed-size; a new entry past the cap
replaces an older one, and an absent, empty, over-cap, duplicate, or dangling
list refuses. Do not run the unfiltered suite inside a build round.
```

*(Keep the existing lines 118–133 about `check.py --gate <gate>`, `test_bootstrap.py` / `MAPPING`, and `review-tmp` scratch root intact.)*

### 9.3 `project-trajectory/skills/coordinator-cycle/references/recipes.md` §3 & §6 (mirror to `.claude/skills/` and `.agents/skills/`)

1. **§3 Landing (lines 897–905):** Replace the bullet beginning `**Run the commit checks, "$PY" "$SCRIPTS/run_menu.py" smoke`, on the staged squash before the landing commit**` with:
   > - **Run the landing checks on the staged squash before the landing commit** (`[required-checks] landing`, D7):
   >   `"$PY" "$SCRIPTS/landing_checks.py" --work-item WI-NNN --base <trunk base> --tip <lane>`
   >   followed by `"$PY" "$SCRIPTS/landing_checks.py" --verify` (the one shared reader).
   >   It runs the declared unfiltered landing suite once on the staged tree and writes an untracked per-worktree landing record bound to that exact `git write-tree` id. On a red run, any failing test outside the landing-time whole-change selection and canary set is recorded as an escape before refusal; reset the squash with `git reset --hard HEAD`, fix in the lane, and re-squash. On a lane that adds a doc, also run `"$PY" "$SCRIPTS/check_docs.py" --root . --strict-orphans` (in a working checkout, gitignored `docs/test/report.md` is local, not a finding).
   >
   > *(Note: Update `tests/test_prompts.py` line 478 so its ordering assertion matches `**Run the landing checks on the staged squash before the landing commit**` instead of `**Run the commit checks, "$PY" "$SCRIPTS/run_menu.py" smoke` — preserving the `expected-failure` step order check verbatim!)*
2. **§6 Commits and hooks (lines 1280–1322):**
   - Replace *"Run the commit checks on every commit, docs-only ones included. ... A trunk commit runs the one declared command by hand, `run.cmd smoke`..."* with:
     > A commit of records alone runs the lints; `run.cmd iterate` (`"$PY" "$SCRIPTS/run_menu.py" iterate`) decides what runs, do not decide by hand. A lane commit runs `[required-checks] commit` (`iterate`) and the row's derived test set through `"$PY" "$SCRIPTS/integrate.py" record-checks --branch <lane> --checks commit --message-file <msg>` from the primary checkout, refusing on failure and committing with the `Checks-Passed:` record the review render requires. A non-landing trunk commit runs `run.cmd iterate`; a landing commit on trunk runs `landing_checks.py` (§3). Read the summary lines for `failed` and lint findings before committing.
   - Replace lines 1292–1294 (*"`integrate.py record-checks` runs `[required-checks] commit`, the smoke action..."*) with:
     > `integrate.py record-checks` runs `[required-checks] commit` (`iterate` in this repo), refusing on any lint, canary, or selected-test failure. Run it from the primary checkout...
   - Delete lines 1319–1322 (*"A build whose in-process tests take the smoke tier past `max-tests` re-stamps the ceiling in that commit..."*) — smoke `max-tests` is no longer tripped on per-commit iterate runs (retired in B3; audited at `run.cmd audit`).

### 9.4 `.claude/agents/kit-builder.md` (lines 42–43)

Replace:
> `- Run your affected modules and the whole smoke tier at -n 2. Do not run the full unfiltered suite.`

with:
> `- Run \`run.cmd iterate\` (\`python project-trajectory/scripts/run_menu.py iterate\`). Do not run the full unfiltered suite inside a build round.`

### 9.5 `CLAUDE.md` ("Self-test before claiming done", lines 58–76)

Replace lines 58–76 with:

```markdown
- **Self-test before claiming done.** Three named check sets, each matched to
  its claim (`session-protocol` §3):
  - **Commit (`run.cmd iterate`):** `[required-checks] commit = "iterate"` —
    runs the strict lints, the tests your change names, and the fixed-size
    canary set (`tests/canary.txt`, cap in `docs/stack.ini` `[iterate]`). A
    records-only change runs lints alone; unmappable changes widen to smoke +
    canary.
  - **Landing (`landing_checks.py`):** `[required-checks] landing` — runs the
    unfiltered suite once on the staged landing tree before commit, binding a
    green landing record to that exact tree id and logging any out-of-selection
    red test as an escape.
  - **Phase close / release:** `check.py --gate <gate>` (unfiltered suite +
    coverage) and `run.cmd audit`.
  Paste real output; never report a pass you did not produce. Commit hooks stay
  on (`core.hooksPath` at `.githooks`, set by dev-setup); never bypass them.
```

### 9.6 `project-trajectory/GLOSSARY.md` (Checks section)

Add two concise entries beside **smoke tier** / **commit checks**:
- **iterate checks (`iterate`):** The per-commit check suite (`scripts/iterate_checks.py`): the project's lints, the tests mapped from the change since the integration base, and the fixed-size canary set (falling back to the declared smoke tier and canary set on stacks without a change selector). Records-only changes run lints alone.
- **canary set:** A small, fixed-size list of high-signal test nodes (`tests/canary.txt`, capped by `[iterate] canary_max`) run with every behaviour-changing `iterate` check; a new entry past the cap replaces an older one.
- **landing checks / landing record / escape:** The unfiltered suite named by `[required-checks] landing`, run once on the staged landing tree by `scripts/landing_checks.py`, writing an untracked per-worktree landing record bound to that exact `git write-tree` object id. A red landing test outside the landing-time whole-change selection and canary set is logged as an **escape** in the repo-wide escape log.

### 9.7 `docs/plans/2026-11-21-queue-drill/HANDOFF.md` (§4, §5, §7)

- **§4 step 6 (lines 1436–1440):** Replace the per-wave smoke/unfiltered split with: *"Each work item's landing runs `landing_checks.py` (the unfiltered suite once on the staged tree, writing the landing record before commit, §7). After each wave: record the progress line in §10 and remove the merged worktrees (unlink `.venv` junction first)..."*
- **§5 Builder rule 5 (lines 1457–1461):** Replace manual importer-grep instruction with: *"Before each commit, run `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py iterate` (runs strict lints, the tests your change names, and the 16-node canary set; records-only changes run lints alone) plus any whole-tree ratchet test your change can reach (`test_import_layers`, `test_module_size_ratchet`, `test_dogfood_sync`). Do not run the unfiltered suite during build rounds. Quote the real summary lines."*
- **§7 Merging and the suite (lines 1525–1553):** Update steps 3–6 so the staged merge runs `trunk_step.py --root . --regen`, then `git add -A`, then expected-failure marker check, then `.venv/Scripts/python.exe project-trajectory/scripts/landing_checks.py --work-item WI-NNNN --base <merge-base> --tip maint/wi-NNNN`, then `landing_checks.py --verify`, then commits with hooks (removing the separate post-merge unfiltered suite re-run, since landing already ran the unfiltered suite once on the exact tree that landed!).

### 9.8 Full `project-trajectory/RESYNC_PACK.md` Entry

*(Builder substitutes `<base7>` with the 7-char trunk base SHA at commit time so `scripts/check_resync.py` passes.)*

```markdown
### Shipped iterate commit checks, canary set, and gated landing suite [since <base7>]

**What changed.** The kit now ships change-selected per-commit checks
(`scripts/iterate_checks.py`), a bounded canary mechanism (`tests/canary.txt`,
`[iterate] canary_max`, and the `canary` marker in `pytest.ini`), and a
declared landing suite (`[required-checks] landing`) executed once on the
staged landing tree by `scripts/landing_checks.py` with a tree-bound landing
record (`<git-dir>/kit-landing-record.toml`) and repo-wide escape log
(`<git-common-dir>/kit-landing-escapes.toml`) verified through one shared
reader (`scripts/kitlib/landing.py`). `scripts/check.py` gains `--skip-tests`
so downstream `iterate` runs execute all stage-scoped lints without running
`tests+coverage` twice. `scripts/integrate.py` reads `[required-checks] landing`
and verifies the landing record before merging; `.githooks/pre-commit` warns on
a trunk merge/squash commit lacking a valid landing record when `landing` is
declared.

**Forced migrations: none.** Existing projects keep their `docs/process.toml`
and `docs/stack.ini` unchanged:
- If `[required-checks] commit = "smoke"`, nothing changes until you switch;
  no `tests/canary.txt` is required while `commit` is `"smoke"`.
- If `[required-checks] landing` is absent, `integrate.py` preserves its prior
  full-gate landing run (`check.py --jobs 0 --tier <tier> --trunk-lane`), and
  the pre-commit hook emits no warning.

**Take wholesale on re-sync:**
- `scripts/iterate_checks.py`
- `scripts/landing_checks.py`
- `scripts/kitlib/landing.py`
- `scripts/kitlib/git.py`, `scripts/kitlib/bootstrap_manifest.py`,
  `scripts/check.py`, `scripts/integrate.py`, `scripts/bootstrap.py`
- `.githooks/pre-commit`
- `skills/session-protocol/SKILL.md`,
  `skills/coordinator-cycle/references/recipes.md` (and your agent copies)

**Opt in when ready (recommended for Python/pytest stacks):**
1. Add the `canary` marker to your `pytest.ini` (see `project-trajectory/pytest.ini`).
2. Create `tests/canary.txt` with 1 to 20 high-signal test node ids (one per line,
   `path/to/test_file.py::test_name`).
3. Add `[iterate]` (`selector = auto`, `canary_list = tests/canary.txt`,
   `canary_max = 20`) and `[check-suites]` entries `iterate = python scripts/iterate_checks.py`
   and `landing = python scripts/check.py --jobs 0 --tier all` to `docs/stack.ini`.
   On a non-Python stack, set `selector = none` and optionally `canary_command = <cmd>`.
4. Set `commit = "iterate"` and `landing = "landing"` under `[required-checks]`
   in `docs/process.toml`.
```

---

## 10. Measurement the Builder Takes (Done-when 6)

Taken **once on a quiet box** (no concurrent builds, reviewers, or pytest runs) after the repo is running on the shipped `iterate_checks.py`, following `README.md` §6's method. Every reading is recorded in `WI-1111`'s `## Deliverable` with `fig:` command + revision pins (`check_figures.py`):

### Three concrete changes (verified live against the selection engine)

1. **Records-only change:**
   - **Concrete path:** `docs/work/queued/WI-1111-commit-checks-iterate.md` (a whitespace/comment touch or the real WI-1111 Deliverable edit on a clean branch diff) — `behaviour = False`, **0 test files, 0 test functions** (4 strict lints only).
2. **One-script change:**
   - **Concrete path:** `project-trajectory/scripts/flag_axis.py` (one-line comment touch inside the module, reverted after timing) — `behaviour = True`, **1 focused test file (`tests/test_flag_axis.py`) + 16 canary nodes = 37 test functions** (plus 4 strict lints).
3. **Shared-module change (narrowed to one definition):**
   - **Concrete path & definition:** `project-trajectory/scripts/agent_common.py`, definition `acquire_lock` (one-line comment touch inside `def acquire_lock`, reverted after timing) — 47 test files name `agent_common.py`, narrowed by definition to **2 focused test files + 16 canary nodes = 50 test functions** (plus 4 strict lints).

### Exact commands & baseline comparison

- **Baseline smoke tier (measured once on the same quiet box and revision):**
  ```powershell
  Measure-Command { .venv/Scripts/python.exe project-trajectory/scripts/run_menu.py smoke }
  ```
  Record wall seconds and pytest summary line (expected ~4,150+ collected tests).
- **For each of the 3 concrete changes** (verify plan first with `--print`, then time one clean run, then `git checkout -- <path>` before the next):
  ```powershell
  .venv/Scripts/python.exe project-trajectory/scripts/iterate_checks.py --print
  Measure-Command { .venv/Scripts/python.exe project-trajectory/scripts/run_menu.py iterate }
  ```
- **Report table in `## Deliverable`:** rows = `{smoke baseline, records-only, one-script (flag_axis.py), shared-module (agent_common.py::acquire_lock)}`, columns = `{wall seconds, lint seconds (if split), pytest test count, speedup vs smoke}` + `fig:` pins.

---

## 11. Slicing vs One Branch & WI-1111's Own Landing Route (Decision D9)

### Recommendation (D9): One branch (`maint/wi-1111`), 4 ordered commits, landing once together

- **Why one branch rather than two merged slices:**
  1. **S1 and D7's tie:** Spec S1 explicitly rules *"One deliverable, landing together (D7's tie)"*. Merging an iterate-only slice that switches `commit = "iterate"` before `landing_checks.py` exists would violate D7's tie on trunk; merging an unswitched machinery slice leaves templates, prose, and live repo inconsistent across two separate reviews, two RESYNC entries, and two adjudication sittings.
  2. **Clean internal staging (4 atomic commits on `maint/wi-1111`):**
     - **Commit 1 — Shipped iterate + canary + stack neutrality:** `kitlib/git.py` (`changed_paths`), `check.py` (`--skip-tests`), `kitlib/landing.py` (canary + config parts), `iterate_checks.py`, `canary.template.txt`, `test_canary.template.py`, `project-trajectory/pytest.ini`, `bootstrap_manifest.py`, `bootstrap.py`, `stack.ini.template` (`[iterate]`, `[check-suites] iterate`), retire `scripts/check_iterate.py`, update `tests/test_check_iterate.py` + `tests/conftest.py` (retire hardcoded `CANARY_MAX`).
     - **Commit 2 — Shipped landing step, shared reader, escape log, merge-slot & hook consumers:** `kitlib/landing.py` (landing suite, record reader/writer, escape log), `landing_checks.py`, `integrate.py` (`_run_landing_checks` + `integrate_one`), `project-trajectory/hooks/pre-commit`, `process.toml.template` (`landing` + rewritten comment), `stack.ini.template` (`[check-suites] landing`), full red-first `tests/test_landing_checks.py`.
     - **Commit 3 — Repo cutover + spine rows + ratchets:** `docs/process.toml` (`commit = "iterate"`, `landing = "landing"`), `docs/stack.ini` (`[iterate]`, `[run] iterate`, `[check-suites] landing`, `Contract IF-022:`), `docs/declared-absences` (`tests/test_canary.py`), `tests/test_check_smoke_budget.py`, `tests/test_prompts.py`, `tests/test_module_size_ratchet.py` (if SLOC bumped), spine rows (`SR-006`, `LLR-006`, `LLR-190`, `LLR-611..618`, `TC-006`, `TC-727..734`, `IF-022`, `IF-037`, `IF-315`, `IF-329..332`), `trace.py --bump-ids`.
     - **Commit 4 — Shipped prose, `CLAUDE.md`, `HANDOFF.md`, `byte-budget-guard`, `RESYNC_PACK.md`, Done-when 6 measurements, and WI-1111 close-out.**
  - *Alternative (if coordinator prefers two merged slices):* **Slice 1** ships Commits 1+2+3 *except* `docs/process.toml` stays on `commit = "smoke"` (preserving D7's tie while adjudicating the spine rows); **Slice 2** switches `docs/process.toml` (`commit = "iterate"` + `landing = "landing"`), lands all prose, RESYNC, and Done-when 6 measurements.

### WI-1111's own landing route (first landing governed by the new step)

- **Route:** **Hand landing on trunk via the new landing step** (`recipes.md` §3 / `HANDOFF.md` §7):
  1. `git merge --no-ff --no-commit maint/wi-1111` (or `git merge --squash maint/wi-1111`) on trunk.
  2. Run `trunk_step.py --root . --regen`, `git add -A`, and `expected_failure.landing_refusal('.')`.
  3. Because the staged tree on trunk already contains `project-trajectory/scripts/landing_checks.py`, `[required-checks] landing = "landing"`, and `[check-suites] landing = python -m pytest -q -n auto`, run:
     ```powershell
     .venv/Scripts/python.exe project-trajectory/scripts/landing_checks.py --work-item WI-1111 --base <merge-base> --tip maint/wi-1111
     .venv/Scripts/python.exe project-trajectory/scripts/landing_checks.py --verify
     ```
  4. Commit with hooks on (and regenerate views if the merge commit moved stamps).
- This dogfoods `landing_checks.py` on its very first landing, proves Done-when 5 by real execution, and verifies `pre-commit`'s `--verify-hook` sees the matching green record and stays silent.

---

## 12. Tests Per Commit, Whole-Tree Tests & Close-Out

### Per-commit test matrix (run with `-p no:cacheprovider --basetemp "$TEMP/pt-wi1111"`)

| Commit | Targeted tests (must fail red before code, pass green after) |
|---|---|
| **Commit 1** (iterate + canary + bootstrap) | `tests/test_check_iterate.py`, `tests/test_check_harness.py`, `tests/test_stack_profile.py`, `tests/test_bootstrap.py`, `tests/test_mapping_purpose.py` |
| **Commit 2** (landing + escape + integrate + hook) | `tests/test_landing_checks.py`, `tests/test_expected_failure.py`, `tests/test_expected_failure_lane.py`, `tests/test_integrate_record_checks.py`, `tests/test_integrate_station.py`, `tests/test_pre_commit_hook.py` |
| **Commit 3** (cutover + spine + ratchets) | `tests/test_check_smoke_budget.py`, `tests/test_smoke_budget.py`, `tests/test_prompts.py`, `tests/test_ci_tier_declaration.py`, `tests/test_checker_census.py`, `tests/test_checker_census_driven.py`, `tests/test_row_text_gate.py` (or `row-text-no-code` hook), `tests/test_seam_resolution.py` |
| **Commit 4** (prose + RESYNC + close-out) | `tests/test_skills_sync.py`, `tests/test_resync_pack.py`, `tests/test_check_resync.py`, `tests/test_byte_budget.py` (if present), `run_menu.py iterate` (real run quoted) |

### Whole-tree tests (required before review & close-out)

All of the following must pass cleanly on the final branch tip:
- `tests/test_dogfood_sync.py`
- `tests/test_import_layers.py` (0 cycles, deferred count `<= 48`)
- `tests/test_module_size_ratchet.py`
- `tests/test_complexity_ratchet.py` (and `check_complexity.py --root . --mode enforce`, every touched function `<= 15`)
- `tests/test_ci_tier_declaration.py`
- `tests/test_resync_pack.py` & `scripts/check_resync.py`
- `tests/test_checker_census.py` & `tests/test_checker_census_driven.py`
- `tests/test_mapping_purpose.py`
- `tests/test_skills_sync.py`
- `trace.py --strict`, `check_trajectory.py --strict`, `check_docs.py --root . --stale`, `ruff format --check`, `ruff check`.

### Real-run evidence & close-out checklist (Done-when 5–8)

1. Demonstrate and quote in `## Deliverable` real runs of:
   - `run_menu.py iterate` on this repo (`[required-checks] commit = "iterate"`),
   - `integrate.py record-checks` resolving `commit = "iterate"` (via real tmp-repo/lane run),
   - `landing_checks.py --verify` and `integrate.py` landing consumer reading `[required-checks] landing`.
2. Record Done-when 6 quiet-box timing table with `fig:` command + revision pins, plus the explicit statement of what the landing-time escape detector cannot see (§6).
3. List every minted (`LLR-611..618`, `TC-727..734`, `IF-329..332`) and amended (`SR-006`, `LLR-006`, `TC-006`, `LLR-190`, `IF-022`, `IF-037`, `IF-315`) row in `## Deliverable` for the adjudication sitting.
4. Move `docs/work/queued/WI-1111-commit-checks-iterate.md` → `docs/archive/work/complete/WI-1111-commit-checks-iterate.md` via `spec_move.py` (with `## Deliverable` placed before `## Context` and `specref = ""`), and write `docs/log.d/WI-1111-commit-checks-iterate.md` (including exact byte deltas on `CLAUDE.md` and `PROCESS_OPTIONS.md`).

---

## Decisions for Coordinator Confirmation

- **D1 — Shipped script names (`iterate_checks.py` and `landing_checks.py` instead of `check_iterate.py` / `check_landing.py`):** Recommended. Naming them `check_*.py` would place two fail-closed suite drivers into `LLR-516`/`IF-144`'s advisory-checker census (`test_checker_census.py`), requiring two artificial carve-outs and amending `LLR-516`/`TC-613`/`IF-144`. `iterate_checks.py`, `landing_checks.py`, and shared `kitlib/landing.py` (all `CMP-007`) keep the census honest. *(Alternative: keep `check_iterate.py`/`check_landing.py` and amend `LLR-516`/`IF-144` to 20 checkers + 5 carve-outs.)*
- **D2 — Shipped default for `[required-checks] commit` on fresh scaffolds (`"iterate"` for Python scaffolds, `"smoke"` for `NON_PYTHON_STACKS`):** Recommended. Fresh Python scaffolds receive `tests/canary.txt`, `tests/test_canary.py`, and `scripts/iterate_checks.py`, so `commit = "iterate"` works out of the box per the operator's 2026-12-06 re-scope; non-Python scaffolds receive `selector = none` and `commit = "smoke"`; existing adopters re-syncing keep their current `docs/process.toml` unchanged. *(Alternative: ship `commit = "smoke"` in `process.toml.template` for all stacks and make `iterate` opt-in.)*
- **D3 — Landing record home (`<git-dir>/kit-landing-record.toml`, untracked per-worktree TOML, not LLR-192 `docs/test/evidence`):** Recommended. `docs/test/evidence` is tracked, cannot bind to `git write-tree`, lacks the Trust fields, and falsely promotes `docs/stage` to `DevStg-Release`. Per-worktree `<git-dir>/kit-landing-record.toml` isolates parallel speculative refreshes, never dirties `git status`, and lets the shared reader distinguish tree-mismatch from absence.
- **D4 — Escape record home (`<git-common-dir>/kit-landing-escapes.toml`, untracked repo-wide append-only TOML):** Recommended. Because an escape is written on a refused red landing right before `git reset --hard` / `undo()`, a tracked file in `docs/test/` would be wiped or dirty trunk across retries. `<git-common-dir>/kit-landing-escapes.toml` survives resets and worktree unloads, stays repo-wide across all worktrees, and is pointed to directly by the landing record's `escape_log` field. *(Alternative: tracked `docs/test/landing-escapes.toml` committed manually after a refusal, or gitignored `out/landing-escapes.toml`.)*
- **D5 — Pre-commit hook on a hand landing commit lacking a valid landing record (`report-only` warning vs hard refusal):** Recommended: **report-only warning** on stderr when on `declared_trunk` with `MERGE_HEAD`/`SQUASH_MSG` and `[required-checks] landing` declared (exits `0`). Satisfies `## Trust` Bound ("can see it and reports it") and S2 ("commit hook's own floor steps are unchanged") without breaking existing squash-merge hook tests that copy `process.toml.template`. *(Alternative: hard-refuse in `pre-commit` and update the ~5 existing squash-merge hook test fixtures.)*
- **D6 — Spine parent for `LLR-611..618` (amend `SR-006` in place vs mint a new SR):** Recommended: **Option A — amend `SR-006` in place** (no new SR minted). Without adding the iterate/landing clauses to `SR-006`, `LLR-611..618` would exceed `SR-006` under Row Rule 3 at adjudication. *(Alternative: Option B — allocate `SR-252` under `SN-004` + `SN-008` and parent `LLR-611..618` under it.)*
- **D7 — `LLR-190` disposition:** Recommended: keep `LLR-190` `detail` and `TC-185` (`test_ci_tier_declaration.py`) unchanged since CI push stays on `smoke` until B6; optionally update only the `"smoke per commit"` wording in `LLR-190` `rationale` (or defer even that to B6).
- **D8 — Downstream iterate lints via `check.py --skip-tests` (amending `LLR-006` & `TC-006`):** Recommended. `stack.ini.template` has no `[run] smoke` section; adding `--skip-tests` to `check.py` gives every downstream adopter its full stage-scoped lint/format/trace/freshness floor before iterate runs tests without running `tests+coverage` twice, while this repo declares its 4 strict lints explicitly in `[iterate] lints`.
- **D9 — Single branch (4 ordered commits, landing once via the new landing step) vs two merged slices:** Recommended: **one branch `maint/wi-1111` in 4 ordered commits**, landing once via the new hand-landing route (`landing_checks.py` on the staged merge). Preserves S1/D7's tie ("One deliverable, landing together") with one review, one RESYNC entry, and one sitting, and dogfoods `landing_checks.py` on its first landing. *(Alternative: two ordered slices — Slice 1 machinery with repo still on `commit = "smoke"`, Slice 2 repo cutover + prose + RESYNC + timing.)*

## The coordinator's answers (2026-12-06)

The plan is by the Antigravity CLI planner (Gemini Neon at high effort, 23
minutes); the coordinator checked its git footprint (the plan alone: no
state change on the worktree, trunk or the remote) before answering. The
operator's re-scope (the spec's Context: the kit ships the iterate checks,
the canary set and the landing run; this repository runs on them) binds
every answer.

- **D1: confirmed.** `iterate_checks.py` and `landing_checks.py`, outside
  the advisory checker census.
- **D2: confirmed.** A new Python scaffold ships `commit = "iterate"` with
  its starter canary list; a scaffold of another stack ships `"smoke"` with
  `selector = none`; a re-syncing adopter's `docs/process.toml` is never
  rewritten, and the RESYNC entry says how to switch.
- **D3: confirmed, with one addition.** The untracked per-worktree record
  under the git directory gates the landing, through the one shared reader.
  **The landing commit also carries the result durably**: the landing step
  prints one trailer line, `Landing-Checks: <tree id> <suite> <summary>`,
  which the landing routes put on the landing commit (the merge slot writes
  it; the hand-landing recipe tells the coordinator to). The trailer is a
  record, not a gate: nothing refuses on it, and a test confirms the line
  the step prints matches the record it wrote. (The `Bar-Green:` trailer
  the 2026-11-11 review named no longer exists in the kit.)
- **D4: confirmed.** The escape log under the common git directory,
  append-only and untracked; the landing record points at it, and the
  landing step prints the log's running count on every run, so escapes
  are seen without opening the file.
- **D5: confirmed, report-only.** The commit hook reports, never refuses, a
  landing commit on the declared trunk that lacks a valid landing record
  (the spec's Trust bound and S2: the hook's floor steps are unchanged).
  The landing step and the merge slot are what refuse.
- **D6: Option B, not A.** SR-006 is a long-accepted, foundational row;
  widening it changes its meaning for every adopter and puts two
  obligations in one row. **Mint SR-252** (the iterate commit checks and
  the landing run, under SN-004 and SN-008), `Drafted`, its text written
  in full in the plan's section 7 shape before the build (the builder
  writes it under the three row rules; a sitting judges it as a first
  acceptance with LLR-611 to 618 and TC-727 to 734, parent first). SR-006
  is not amended. Id: SR 252 only.
- **D7: confirmed.** LLR-190 and TC-185 untouched; the "smoke per commit"
  phrase is left for B6.
- **D8: confirmed.** `check.py --skip-tests`, LLR-006 and TC-006 amended.
- **D9: confirmed, one branch in the plan's four ordered commits,** landing
  once through the new landing step on its staged merge. The review reads
  it in two halves (code; registries and prose). If the build finds a
  commit cannot be made green on its own, stop and report rather than
  merge commits together.

Ids for the build: SR-252; LLR 611 to 618 (619, 620 spare); TC 727 to 734
(735 to 740 spare); IF 329 to 332. Then `trace.py --bump-ids`.
