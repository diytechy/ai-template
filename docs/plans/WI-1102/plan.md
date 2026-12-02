# WI-1102 Plan: Hand-over and call-form opt-out, and five returned rows

**Work item:** `docs/work/queued/WI-1102-handover-optout-rows.md`
**Specref:** `docs/reviews/wi-1101-adjudicate-21st-sitting/001-ADJUDICATE-c7c00a6.md`
**Scope critique:** `docs/reviews/2026-12-01-scope-critiques/WI-1102.md`
**Branch / base:** `maint/wi-1102`, cut from `refactor_again` at `55cdbde83` (`55cdbde835a4bea562585e7823582d8c7a208473`)
**Parent requirement:** `SR-157` (no new IDs minted; no accepted sibling rows amended; all five rows stay `Drafted` for first acceptance at the next sitting)

---

## 1. Deliverable 1 — Contract hand-over under the opt-out (`LLR-583`, `TC-693`)

### 1.1 Where the guard goes

All hand-over git entry points live in `project-trajectory/scripts/contract_home.py`, which already imports `read_interfaces_check_enabled` from `arch_inputs` (line 69):

- **Commit hook seam:** `check._contract_handover_mode` (`project-trajectory/scripts/check.py:2090-2112`) calls `contract_home.staged_handover_lines(".")`. When `staged_handover_lines` returns `[]`, `_contract_handover_mode` prints zero `FAIL` lines, prints its normal `ok    contract-handover  no interface's contract changes home unlike its transition rule` status line, and exits `0`. `check.py` (baselined in the size ratchet at 1370 SLOC) needs no edit.
- **Merge slot seam:** `text_then_act.commit_handover_lines(root, rev)` (`project-trajectory/scripts/text_then_act.py:189-196`, registered in `LANE_COMMIT_RIDERS`) calls `contract_home.commit_lines(root, rev)`. When `commit_lines` returns `[]`, `lane_commit_walk` yields nothing and admits the lane commit. `text_then_act.py` needs no edit.
- **Shared git seam:** Both `staged_handover_lines(root)` and `commit_lines(root, rev)` delegate to `handover_lines(root, bases, head=None)`.

**Guard placement (see D1):** place `if not read_interfaces_check_enabled(Path(root)): return []` at the top of **`handover_lines`**, **`staged_handover_lines`**, and **`commit_lines`**:

1. Guarding `handover_lines` ensures any direct caller of `handover_lines(root, bases, head)` also stands down under the opt-out.
2. Guarding `staged_handover_lines` and `commit_lines` *before* their `git rev-parse` / `git rev-list --parents` calls avoids spawning git subprocesses on every opted-out commit or lane commit, **and** prevents `commit_lines` from returning `"commit <rev>: its parents cannot be read; its contract hand-over was not judged"` if `git rev-list` fails while interface checks are opted out.
3. When interface checks are enabled (default), `staged_handover_lines` and `commit_lines` still delegate directly to `handover_lines`, keeping the existing monkeypatch seam in `tests/test_contract_handover_git.py::test_a_merge_in_progress_is_judged_against_both_parents` (lines 171-181) intact.
4. `judge_handover(base, head)` takes two pure `Tree` values with no `root` argument and stays pure (matching `_stale_lines` and `call_form_findings`).

`contract_home.py` is currently 363 SLOC (609 raw lines), well below the 1000 SLOC module-size ratchet; adding three guard statements keeps all modified functions at cognitive complexity ≤ 6 (current: `handover_lines` 4, `staged_handover_lines` 5, `commit_lines` 2).

### 1.2 Which checkout's settings are read, and what that means for the lane walk

`arch_inputs.read_interfaces_check_enabled(Path(root))` reads `Path(root) / "docs" / "process.toml"` (`[checks] interfaces_check = false`) or, when undeclared there, the legacy one-word file `Path(root) / "docs" / "interfaces-check"` (`off`), defaulting to enabled (`True`) when absent, unparseable, or non-bool (`kitlib.config.process_check`).

Per the coordinator's ruling, this reads **the working tree of the checkout the check runs in**, exactly as `stale_contract_rows`, `contract_body_findings`, `realized_interfaces`, and `trace.py` do:

- **Commit hook (`staged_handover_lines`):** reads `docs/process.toml` (or `docs/interfaces-check`) on disk in the committer's checkout, not from `HEAD` or the index blob.
- **Merge slot (`commit_lines` / `commit_handover_lines`):** runs in trunk's checkout (`root`), so it reads **trunk's working-tree settings**, *not* each historical lane commit's own `docs/process.toml` blob. This differs intentionally from `_profile(root, ref)` (which reads each commit's own `docs/stack.ini` scan surface) and has two concrete consequences:
  1. A project opted out on trunk does not fail the merge slot on historical lane commits (even commits made before the opt-out was flipped on).
  2. **A lane commit cannot disable the merge slot's hand-over for an enabled trunk** by setting `interfaces_check = false` inside that lane commit itself.

### 1.3 Red-first opt-out tests (Deliverable 1)

Written and run **before** editing `contract_home.py`, expected to fail red against base `55cdbde83`:

1. **`tests/test_contract_home.py`** (in-process, Smoke tier, tagged `TC-693`):
   - New test `test_the_hand_over_stands_down_under_the_interfaces_check_opt_out(tmp_path, monkeypatch)`:
     - Sets up a `tmp_path` checkout with `_changed_paths` mocked to return `None` (which produces a refusal line when enabled) and `_kitgit.git_out` mocked to return a parent SHA for `staged_handover_lines` and `None` for `commit_lines` (which produces `"its parents cannot be read"` when enabled).
     - Confirms all three (`handover_lines`, `staged_handover_lines`, `commit_lines`) return non-empty refusals while enabled.
     - Writes `docs/process.toml` with `[checks]\ninterfaces_check = false\n` and asserts all three return `[]` (and makes zero git calls via a failing-stub check or refusal absence).
     - Removes `docs/process.toml`, writes legacy `docs/interfaces-check` containing `off\n`, and asserts all three return `[]`.
   - Red-first failure before code: all three return refusal lines instead of `[]`.
2. **`tests/test_contract_handover_git.py`** (real git repository, Full tier, tagged `TC-693`):
   - New test `test_the_hand_over_stands_down_at_both_seams_under_the_opt_out(tmp_path)`:
     - Builds a repo with `IF-001` (`x y`) and stages a stale body edit (`x z`).
     - Confirms enabled baseline fails `check.py --contract-handover` (exit `1`, `FAIL  contract-handover  the index: IF-001 (stale)`).
     - Writes `docs/process.toml` with `[checks]\ninterfaces_check = false\n` in the checkout.
     - **Commit hook seam:** runs `check.py --contract-handover` -> exits `0`, zero `FAIL` lines, prints `ok    contract-handover`; `contract_home.staged_handover_lines(root) == []`.
     - **Merge slot seam:** commits the stale change (without `docs/process.toml`, or with it — specifically commit the stale change while `docs/process.toml` stays untracked/opted out, so the commit itself has no opt-out), then runs `text_then_act.commit_handover_lines(root, sha)` and `lane_commit_walk(root, [sha], (text_then_act.commit_handover_lines,))` -> both return `[]` (opted-out checkout admits an earlier un-opted-out lane commit).
     - **Checkout-vs-commit polarity (see D5):** removes `docs/process.toml` (checkout now enabled) -> confirms `commit_handover_lines(root, sha)` refuses `sha`; then makes a lane commit that writes `[checks]\ninterfaces_check = false\n` alongside a new stale body edit (`x w`), resets checkout's working `docs/process.toml` back to enabled (`interfaces_check = true`), and confirms `commit_handover_lines(root, sha_optout_commit)` **still refuses** that lane commit.
   - Red-first failure before code: both the commit hook seam (exit `1` instead of `0`) and the merge slot seam (returns the refusal line instead of `[]`) fail.

### 1.4 The added-row refusal (`TC-693`)

**What already exists:**
- Code: `contract_home._introduced(r0, r1, b1)` (`project-trajectory/scripts/contract_home.py:276-282`) already handles added rows (`r0 is None`):
  ```python
  if r0 is None:
      unlike = not _kitspine.same_form(cell1, b1[1])
      return ("introduced-unlike-cell", b1[0]) if unlike else None
  ```
  When `r1` lacks a `Data` cell, `cell1` is `None`, `same_form(None, b1[1])` is `False`, and it returns `("introduced-unlike-cell", b1[0])`.
- Existing tests: `tests/test_contract_home.py::test_each_transition_state_is_judged_over_two_trees` (lines 484-487, tagged `TC-693`) **already** asserts the mismatched-cell case over two `Tree`s:
  ```python
  added_unlike = _tree({"IF-2": "new"}, {"IF-2": [("s/a.py", "newer")]})
  assert _judge(_tree({}, {}), added_unlike, {"s/a.py", reg}) == [
      ("IF-2", "introduced-unlike-cell")
  ]
  ```
  However, **no test** drives:
  1. an added row **lacking a `data` cell** while introducing a body (neither in `test_contract_home.py` nor in `test_contract_handover_git.py`);
  2. an added row (matching, mismatched, or missing `data` cell) through a **real git repository** (`staged_handover_lines` / commit hook step in `tests/test_contract_handover_git.py`).
  And `TC-693`'s `method`/`expected` omitted the refusal half entirely.

**Tests to add:**
1. In `tests/test_contract_home.py::test_each_transition_state_is_judged_over_two_trees` (tagged `TC-693`): add:
   ```python
   added_no_cell = _tree({"IF-2": None}, {"IF-2": [("s/a.py", "new")]})
   assert _judge(_tree({}, {}), added_no_cell, {"s/a.py", reg}) == [
       ("IF-2", "introduced-unlike-cell")
   ]
   ```
2. In `tests/test_contract_handover_git.py::test_each_state_is_judged_over_the_index` (tagged `TC-693`): add a staged new row `IF-003` with:
   - body `"newer"` beside `data = "new"` -> `["IF-003 (introduced-unlike-cell)"]`;
   - body `"new"` beside no `data` cell -> `["IF-003 (introduced-unlike-cell)"]`;
   - body `"new"` beside `data = "new"` -> `[]`.

**One-line breakage proving the added-row refusal tests (existing code):**
- In `project-trajectory/scripts/contract_home.py:282`, temporarily replacing:
  `return ("introduced-unlike-cell", b1[0]) if unlike else None`
  with `return None` (admitting every added row regardless of its new cell) fails both `test_each_transition_state_is_judged_over_two_trees` and `test_each_state_is_judged_over_the_index` with `AssertionError: assert [] == [('IF-2', 'introduced-unlike-cell')]` / `assert [] == ['IF-003 (introduced-unlike-cell)']`.
- To prove the missing-cell arm specifically, inserting `if cell1 is None: return None` before line 281 fails only the `added_no_cell` / no-`data`-cell assertions.

---

## 2. Deliverable 2 — The call-form rule (`LLR-584`, `TC-694`)

### 2.1 Guard under the opt-out

Look at `contract_home.interface_form_findings(rows, root)` (`project-trajectory/scripts/contract_home.py:587-609`):
```python
if root is None:
    return []
contracts = effective_contracts(root)
out = []
if read_interfaces_check_enabled(Path(root)):
    out = _stale_lines(rows, contracts)
if not any(_crossing_call(r) for r in rows):
    return out
...
return out + call_form_findings(rows, contracts, names)
```
Today it checks `read_interfaces_check_enabled` only around `_stale_lines` and runs `effective_contracts` and `call_form_findings` even when opted out.

**Change:** hoist the opt-out guard to the entry of `interface_form_findings`:
```python
if root is None or not read_interfaces_check_enabled(Path(root)):
    return []
contracts = effective_contracts(root)
out = _stale_lines(rows, contracts)
if not any(_crossing_call(r) for r in rows):
    return out
...
```
- `trace.interface_findings` (`trace.py:1883`) is the sole production caller of `interface_form_findings`, and `interface_form_findings` is the sole production caller of `call_form_findings`.
- Under `interfaces_check = false` (or legacy `docs/interfaces-check` = `off`), `interface_form_findings` returns `[]` immediately — silencing both stale-cell and call-form findings and avoiding both the source scan (`effective_contracts`) and AST symbol scan (`gen_arch_map.defined_names`).
- `call_form_findings(rows, contracts, names)` stays a pure function over in-memory inputs.

**Impact on existing tests in `tests/test_trace_interfaces.py` (see D4):**
`tests/test_trace_interfaces.py::make_minimal_project` (line 124) deliberately calls `_interface_checks(root, on=False)` so unrelated interface-row tests do not trigger LLR-421 (interface test-case reachability). Two existing `TC-694` tests in that module call `make_minimal_project(scaffold)` without turning `_interface_checks` back on:
1. `test_a_crossing_call_form_off_the_grammar_fails_the_strict_check` (line 630)
2. `test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all` (line 646)

Both currently pass *only* because `interface_form_findings` ignored the opt-out. Once the guard is in place:
- Update both tests to call `_interface_checks(scaffold, on=True)` and add their fixture interface IDs (`IF-001`; `IF-001`..`IF-012`) to `TC-001`'s `Verifies` cell (preventing LLR-421 coverage findings from joining the `interface` failure set and altering the exact finding list or the `... +2 more` console cut — without adding `constrains` to `Accepted` `LLR-001`, which would trigger LLR-408).
- Update `make_minimal_project`'s docstring (lines 117-121), which currently claims `"the dial silences it alone"`.
- `tests/test_trace_golden.py` uses `conftest.make_minimal_project` (where `interfaces_check = true`), so `tests/golden/offspine.txt` is unaffected.

### 2.2 Form-less crossing `call` row (confirmed against current code)

Reading `kitlib/spine.py:2196-2218` (`effective_forms`) and `contract_home.py:569-576` (`call_form_findings`):

1. **No `data` cell and no stated body:** `effective_forms` returns `Contract(None, None)`.
2. **Body stated by two or more files** (even if the row also carries a grammatical `data` cell): `effective_forms` hits `elif stated:` and returns `Contract(None, None)` (per accepted `LLR-581`: `"An interface whose body two or more files state has no form"`).
3. In both cases, `call_form_findings` computes:
   ```python
   form = _kitspine.normal_form((contracts.get(iid) or Contract(None, None)).form)
   ```
   which evaluates to `""`. `_CALL_FORM_RE.match("")` is `None`, so `call_form_findings` reports the exact grammar breach:
   `"IF <iid> call form is not a typed request and answer: a crossing call row's form reads `request: <what is passed>; answer: <what returns>`, in that order"`.
   `_code_tokens("")` returns `[]`, so no spurious defined-name finding is emitted.
4. For the twice-stated body, `arch_interfaces.contract_body_findings` (LLR-398) independently reports `"IF <iid> is stated by 2 files (...)"`; the two findings remain distinct (one in `trace.py`'s interface findings, one in `check_trajectory.py`'s definition gate).

**No existing test drives either form-less case.**

**Tests to add (`tests/test_contract_home.py`, Smoke tier, tagged `TC-694`):**
1. In `test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code`: add `IF-13` with `Contract(None, None)` -> asserts `len(by["IF-13"]) == 1` and `"request"` in the line (grammar breach, no defined-name line).
2. New test `test_a_form_less_crossing_call_row_is_a_grammar_breach(tmp_path, monkeypatch, capsys)` (using a strict-check fixture where `LLR-001` has no `constrains` cell and `TC-001` has `verifies = ["SR-001", "LLR-001", "IF-001"]`, so neither LLR-408 discharge nor LLR-421 coverage fires and the grammar breach stands alone):
   - **No `data` cell and no body:** `trace.py --strict` exits `1` with the single `FINDING (interface): IF IF-001 call form is not a typed request and answer...`.
   - **Body stated by two files (`scripts/a.py` and `scripts/b.py`) beside a grammatical `data` cell (`request: a path; answer: its rows`):** `trace.py --strict` still exits `1` with the same single grammar-breach `FINDING (interface)`, **and** `arch_interfaces.contract_body_findings(tmp_path)` separately returns the uniqueness finding naming both files (`"IF IF-001 is stated by 2 files"`), confirming the two findings stay distinct.

**One-line breakage proving the form-less tests (existing code):**
- In `project-trajectory/scripts/contract_home.py:570`, inserting `if not form: continue` fails both the unit assertion (`IF-13`) and both strict-check cases in `test_a_form_less_crossing_call_row_is_a_grammar_breach`.

### 2.3 Finding message wording and repository audit

Current string (`project-trajectory/scripts/contract_home.py:580-582`):
```python
"IF {} call form names {!r}, a name the shipped scripts define, "
"written as code ({}); a crossing call row's form names no "
"symbol".format(iid, name, shape)
```
New string (see D2):
```python
"IF {} call form names {!r}, a name the declared source defines, "
"written as code ({}); a crossing call row's form names no "
"symbol".format(iid, name, shape)
```
(Also update the module docstring at `contract_home.py:31` and `tests/test_contract_home.py:8`.)

**Complete grep audit of tests, goldens, and docs asserting or quoting the old message** (`git grep -n "shipped scripts"` and `git grep -n "call form names"`):
- **Tests asserting the old message (exactly one):** `tests/test_contract_home.py:396-397` (`"FINDING (interface): IF IF-001 call form names {!r}, a name the shipped scripts define, written as code ({"`) -> update to `"a name the declared source defines, written as code ({"` and assert `"shipped scripts" not in found[0]`.
- **Golden files:** zero matches. `tests/golden/offspine.txt:183` asserts only the grammar finding, not the defined-name finding.
- **Docs mentioning `"shipped scripts"` for this rule:** `docs/registry-machinery-reference.md:924` (updated in Commit 4; see D3). Historical plan records (`docs/plans/WI-1025/slice-1.md`, `slice-5.md`) and past `RESYNC_PACK.md` entries are historical records and stay untouched.

### 2.4 Red-first tests (Deliverable 2)

Written and run **before** editing `contract_home.py` in Commit 2, expected to fail red against Commit 1:
1. **Call-form opt-out in `tests/test_contract_home.py::test_the_traceability_check_lists_each_stale_cell_and_call_form` (line 297):** strengthen `assert not [ln for ln in found if "data cell is not the form" in ln]` to `assert found == []` (fails red: currently returns the two call-form findings for `IF-001` and `IF-006`).
2. **Strict-check call-form opt-out in `tests/test_contract_home.py`** (new test `test_the_interfaces_check_opt_out_silences_call_form_findings(tmp_path, monkeypatch, capsys)`, tagged `TC-694`, Smoke tier): over `_strict_project` with a grammar breach (`"request: a path"`) and then a defined-name breach (`"request: `run_scan`; answer: its rows"`), confirms exit `1` when enabled, then writes `[checks]\ninterfaces_check = false\n` and confirms `_strict` returns `(0, [])` for both (fails red: exits `1` with the call-form finding).
3. **New message wording in `tests/test_contract_home.py::test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes` (lines 396-397):** asserting `"a name the declared source defines"` fails red against `"a name the shipped scripts define"`.

---

## 3. Deliverable 3 — `TC-692` trajectory-check opt-out

**What the code already does:**
- `check_trajectory.py:3414` calls `_contract_home.stale_summary(root)`.
- `contract_home.stale_summary(root)` (`contract_home.py:189-202`) calls `stale_contract_rows(root)`.
- `contract_home.stale_contract_rows(root)` (`contract_home.py:164-173`) already starts with `if not read_interfaces_check_enabled(Path(root)): return []`.
- Therefore, **no production code change is owed for Deliverable 3** — the trajectory check already suppresses its stale-count line under the opt-out.

**Existing test gap:**
- `tests/test_contract_home.py::test_the_trajectory_check_counts_the_stale_cells_and_names_the_report` (lines 260-271, tagged `TC-692`) never sets `interfaces_check = false`.
- `tests/test_contract_handover_git.py::test_the_regeneration_command_and_the_trajectory_checks_stale_finding` (lines 280-307, tagged `TC-692`) never sets `interfaces_check = false`.

**Tests to add (`TC-692`):**
1. **`tests/test_contract_home.py::test_the_trajectory_check_counts_the_stale_cells_and_names_the_report`** (in-process, Smoke tier): while `IF-003` is stale (before `write_forms`), write `docs/process.toml` with `[checks]\ninterfaces_check = false\n`, assert `contract_home.stale_summary(tmp_path) == []`, remove `docs/process.toml`, confirm `len(contract_home.stale_summary(tmp_path)) == 1`, then continue to `write_forms`.
2. **`tests/test_contract_handover_git.py::test_the_regeneration_command_and_the_trajectory_checks_stale_finding`** (real `check_trajectory.py` subprocess, Full tier): while `IF-001` is stale (after asserting plain `WARN` / exit `0` and `--strict` `ERROR` / exit `1`), write `[checks]\ncomponents_check = false\ninterfaces_check = false\n` to `docs/process.toml`, run `check_trajectory.py` plain and `--strict`, and assert both exit `0` with `"data cell(s) are not the form"` absent from `stderr` and `stdout`; then restore `[checks]\ncomponents_check = false\n` and continue to `--regen-forms`.

**One-line breakage proving Deliverable 3's tests (existing code):**
- In `project-trajectory/scripts/contract_home.py:195`, temporarily replacing `stale = stale_contract_rows(root)` with `stale = _stale_lines(_rows(root), effective_contracts(root))` (bypassing `read_interfaces_check_enabled` in `stale_summary` alone) fails both new opt-out assertions while leaving `stale_contract_rows` itself untouched.

---

## 4. The five rows' new text and clause-to-test tables

All five rows stay `status = "Drafted"` (phase 6). Each text below was checked mechanically against `trace_text.form_findings` (0 findings), `trace_text.provenance_tokens` (0 findings), and a code-name scan (0 backticks, underscores, file suffixes, CLI flags, CamelCase tokens, `shall`, or `"shipped scripts"`).

Module abbreviations in the tables below: `home` = `tests/test_contract_home.py`; `git` = `tests/test_contract_handover_git.py`; `if` = `tests/test_trace_interfaces.py`. `evidence` cells are regenerated via `trace.py --regen-evidence`.

### 4.1 `LLR-583` (`docs/requirements/low-level-requirements.toml`)

- `sr_refs = ["SR-157"]`, `test_refs = "TC-693"`, `status = "Drafted"`, `phase = 6`
- `title`:
  > A commit hands an interface's contract between its two homes only as the transition states allow
- `detail`:
  > For each interface whose body, body presence or any cell of its row differs between a commit and a parent, a row added or retired included, the hand-over judgement compares the two trees, a body existing in a tree when exactly one file on that tree's declared scan surface states it. With no body in either tree the data cell is authored and not judged. With a body in both, the commit's data cell must be the same form as the commit's body, or the cell is stale. A body the commit introduces must be the same form as the parent's data cell, or, for a row the commit adds, as the commit's data cell; and a commit that changes the data cell's form while it introduces the body is refused. A body the commit removes must be stated by another file in the same commit, or its row retired in it, or the removal is refused. Each refusal names the tree, the interface and its state, with its remedy. The commit hook judges the index against its parent, and against the merge parent during a merge; the merge slot judges every lane commit against each of its parents. A tree with no parent is not judged, nor is an interface two or more files state on either side. A changed path list git cannot produce is a refusal naming it. Each refusal fails the commit hook's step, which passes a commit with none, and the merge slot refuses the lane at a lane commit with one. When the process settings of the checkout the check runs in turn interface checks off, the hand-over judges nothing and returns no refusal, so the commit hook's step passes and the merge slot refuses no lane commit for it.
- `rationale`:
  > Presence alone is an incomplete rule: deleting the last body would silently make the generated cell authored again, and a body introduced unlike the agreed cell would change the contract unseen. Judging each commit against its parent catches both where they are made. A project whose process settings turn interface checks off has declared it keeps no interface-contract checks, so reading that setting from the checkout the check runs in lets both the commit hook and the merge slot stand down without allowing a lane commit to disable the check for an enabled checkout.

| Clause (`LLR-583`) | Driving test(s) (`TC-693`) |
|---|---|
| Judged when body, body presence, or any row cell differs (added or retired row included) | `home::test_a_row_edit_to_a_cell_other_than_data_is_judged`; `home::test_the_hand_over_leaves_an_unchanged_or_twice_stated_interface_alone` |
| Body exists when one file on the tree's surface states it; twice-stated not judged | `home::test_the_hand_over_leaves_an_unchanged_or_twice_stated_interface_alone` |
| No body in either tree: authored, not judged | `home::test_each_transition_state_is_judged_over_two_trees`; `git::test_each_state_is_judged_over_the_index` |
| Body in both: commit's data cell equals commit's body, else stale | same; `git::test_each_state_fails_the_commit_step_and_its_passing_twin_passes` |
| Body introduced: equals parent's data cell, or added row's commit data cell (refused if unlike or missing) | `home::test_each_transition_state_is_judged_over_two_trees` (`added`, `added_unlike`, `added_no_cell`); `git::test_each_state_is_judged_over_the_index` |
| Body introduced while data cell's form changes: refused | same; `git::test_each_state_fails_the_commit_step_and_its_passing_twin_passes` |
| Body removed: moved to another file or row retired, else refused | same; `git::test_each_state_fails_the_commit_step_and_its_passing_twin_passes` |
| Refusal names tree, interface, state, and remedy | `home::test_each_hand_over_line_names_its_tree_interface_state_and_remedy`; `git::test_each_state_is_judged_over_the_index` |
| Commit hook judges index against parent and merge parent; merge slot judges every lane commit against each parent | `git::test_each_state_is_judged_over_the_index`; `git::test_a_merge_in_progress_is_judged_against_both_parents`; `git::test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane`; `home::test_the_hand_over_runs_in_the_commit_floor_and_on_the_merge_slots_walk` |
| Tree with no parent is not judged | `git::test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane` (root commit); `git::test_an_index_with_no_commit_yet_is_not_judged` |
| Changed path list git cannot produce is a refusal naming it | `git::test_a_change_list_git_cannot_produce_is_a_refusal_naming_it` |
| Refusal fails commit hook step (passes with none); merge slot refuses lane at commit with one | `home::test_the_commit_step_and_the_lane_rider_refuse_on_each_hand_over_line`; `git::test_the_hook_step_fails_the_commit_on_each_line_and_passes_a_clean_one`; `git::test_each_state_fails_the_commit_step_and_its_passing_twin_passes`; `git::test_each_lane_commit_is_judged_and_the_rider_refuses_the_lane` |
| Checkout process settings turning interface checks off silence hand-over at both commit hook and merge slot (and lane commit opting out inside itself does not silence an enabled checkout) | `home::test_the_hand_over_stands_down_under_the_interfaces_check_opt_out`; `git::test_the_hand_over_stands_down_at_both_seams_under_the_opt_out` |

### 4.2 `TC-693` (`docs/test/test-cases.toml`)

- `verifies = ["SR-157", "LLR-583"]`, `level = "Integration"`, `tier = "Full"`, `automated = "Yes"`, `status = "Drafted"`, `phase = 6`
- `method`:
  > Over two trees, and over git repositories committing and staging in turn: a cell change with no body; a body edit leaving the cell stale; the same edit with the cell regenerated; a body moved to another file of the owner; a body introduced equal to the parent's cell, unequal to it, and equal to it while the cell changes; a row added with its body matching its new data cell, with its body unlike its new data cell, and with its body on an added row lacking a data cell; a body removed while the row stays, and removed with the row retired; and a row edit to its requestors alone over a stale cell and over a fresh one. Judge the index, an index with no commit yet, a merge in progress, a merge commit and a lane's commits through the merge slot's walk; judge a root commit and an interface two files state; judge with the changed-path list made to fail. Run the commit hook's step over each refusing state and over its passing twin, and the merge slot's rider over a lane commit with a refusal and over one with none. With the checkout's process settings turning interface checks off, run the hand-over judgement, the commit hook's step over a staged refused change, and the merge slot's rider over a committed refused change; and from a checkout with interface checks on, run the merge slot's rider over a lane commit that turns interface checks off beside a refused change.
- `expected`:
  > The authored cell change, the regenerated edit, the move, the matching introduction, the added row whose body matches its new cell and the retirement pass; the stale cell, the unmatched introduction, the introduction with a cell change, the added row whose body differs from its new cell or lacks a data cell, and the unmoved removal are each one line naming its tree, interface and state with its remedy, and so is the requestors edit over the stale cell, while the one over the fresh cell passes; the merge parent, both parents of a merge commit and each lane commit are judged; the index with no commit yet, the root commit and the twice-stated interface are not; the failed list is a refusal naming it. The hook's step prints each refusal as a failure and exits 1, and on each passing twin prints that no contract changes home unlike its rule and exits 0; on the merge slot's walk the rider returns a lane commit's refusals, so the walk refuses the lane at that commit, and returns none for a commit with none. Under the checkout's interfaces-check opt-out, the hand-over returns no refusal, the commit hook's step passes with exit 0 and no failure line, and the merge slot's rider returns none so the walk admits the lane commit; when the checkout leaves interface checks on, a lane commit that turns them off inside itself is still refused.

### 4.3 `LLR-584` (`docs/requirements/low-level-requirements.toml`)

- `sr_refs = ["SR-157"]`, `test_refs = "TC-694"`, `status = "Drafted"`, `phase = 6`
- `title`:
  > A crossing call interface's form is a typed request and answer that names no code
- `detail`:
  > The form of each live interface whose channel is call and whose far side names a component other than its owner, or an external party, reads, once its lines are joined, as request: then what is passed, then a semicolon and answer: then what returns, both parts non-empty and in that order. A live crossing call interface that has no form — carrying no data cell and no stated body, or having its body stated by two or more files — breaks this grammar rule and is reported as such; when two or more files state its body, this finding stays distinct from the uniqueness finding. No token of the form is a name defined in the source modules the project's scan profile reads, written as code: a name such a source module defines at module or class level by a function or class definition, or binds at module level by assignment, counts when it is backticked, contains an underscore, carries a capital after its first letter, or is followed by an opening parenthesis. Each form breaking either rule is an interface finding of the traceability check, listed in its report naming the interface and the rule, and for the second naming the declared source, the token and its shape, and the check's strict run fails on it. An internal call interface is not judged; with no scan surface the name rule is not judged; and under the process settings' interfaces-check opt-out neither rule is judged and no call-form finding is reported.
- `rationale`:
  > A form that names a function couples the row to a spelling the code may change, and a crossing is agreed between components, so its form states what is passed and what returns in the words both sides share. A crossing call row with no form states neither request nor answer, so it breaks the grammar rather than passing silently; and under the interfaces-check opt-out the project has declared it keeps no interface checks, so neither call-form rule runs.

| Clause (`LLR-584`) | Driving test(s) (`TC-694`) |
|---|---|
| Judged: live `call` row whose far side names another component or an external party | `home::test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` (IF-1, IF-11 external, IF-12 non-call excluded) |
| Grammar: `request: <non-empty>; answer: <non-empty>` in that order | same (IF-2 reversed, IF-3 no answer, IF-4 empty request); `home::test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes` |
| Live crossing `call` row with no form (no data cell and no body; or two+ files stating its body) breaks grammar; distinct from uniqueness finding | `home::test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` (IF-13); `home::test_a_form_less_crossing_call_row_is_a_grammar_breach` |
| Defined name in source modules the scan profile reads (module/class `def`/`class`, module binding; nested function excluded) written in any of the four code shapes; undefined code-shaped word admitted | `home::test_the_name_reader_takes_module_and_class_definitions_and_bindings`; `home::test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` (IF-5..IF-9); `home::test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes` |
| Interface finding of traceability check, listed in report naming interface, rule, and for name rule the declared source, token and shape; strict run fails | `home::test_the_traceability_check_lists_each_stale_cell_and_call_form`; `home::test_each_call_form_breach_fails_the_strict_check_and_a_typed_form_passes`; `if::test_a_crossing_call_form_off_the_grammar_fails_the_strict_check`; `if::test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all` |
| Internal `call` interface is not judged | `home::test_a_crossing_call_form_is_a_typed_request_and_answer_naming_no_code` (IF-10) |
| With no scan surface (`files` mode), name rule is not judged | same (`names=None`); `home::test_in_files_mode_only_the_call_grammar_is_judged` |
| Under process settings' interfaces-check opt-out, neither rule is judged and no call-form finding is reported | `home::test_the_traceability_check_lists_each_stale_cell_and_call_form`; `home::test_the_interfaces_check_opt_out_silences_call_form_findings` |

### 4.4 `TC-694` (`docs/test/test-cases.toml`)

- `verifies = ["SR-157", "LLR-584"]`, `level = "Unit"`, `tier = "Smoke"`, `automated = "Yes"`, `status = "Drafted"`, `phase = 6`
- `method`:
  > Over a project whose source modules on its declared scan surface define a function, a class with a method, a module constant and a nested function, check crossing call forms: one in the grammar naming none; one with the parts reversed, one lacking its answer, one with an empty request, and one with no form; one naming the function backticked, one naming the constant, one naming the class with its capital, one naming the method followed by a parenthesis, one naming the nested function and one naming a code-shaped word no source module defines; an internal call row breaking both rules; a crossing row to an external party and a crossing row on another channel; then the same project with no scan surface, and the traceability check's form findings over a project in the scan profile's files mode and under the process settings' interfaces-check opt-out. Run the strict traceability check over a project whose one crossing call row's form, stated by its owner's file, is in turn in the grammar, each of the three grammar breaches and each of the four code shapes of a defined name; over a live crossing call row with no data cell and no stated body; over a live crossing call row whose body two files on the scan surface state even beside a grammatical data cell, checking the definition gate's uniqueness finding separately; over breaching rows under the process settings' interfaces-check opt-out; and over twelve crossing rows breaking the grammar.
- `expected`:
  > The grammatical form passes; the three malformed ones and the row with no form are each reported for the grammar; the four defined names are each reported naming the declared source, the token and its shape; the nested function's name and the undefined word are not; the internal row and the other channel are not judged, and the crossing to an external party is; with no scan surface, and in files mode, only the grammar is judged. The strict check passes over the grammatical form and fails over each breach — including the crossing call row with no data cell and no body and the one whose body two files state, whose grammar finding stays distinct from the definition gate's uniqueness finding — with one interface finding naming the interface and the rule, and for a defined name naming the declared source, the token and its shape; under the process settings' interfaces-check opt-out the traceability check reports no call-form finding and its strict run passes; over twelve rows its report lists all twelve and it fails.

### 4.5 `TC-692` (`docs/test/test-cases.toml`, verifying accepted `LLR-582` — `LLR-582` unchanged)

- `verifies = ["SR-157", "LLR-582"]`, `level = "Unit"`, `tier = "Smoke"`, `automated = "Yes"`, `status = "Drafted"`, `phase = 6`
- `method`:
  > Regenerate the forms of a project whose registry holds a row with a stale cell over a two-line body, a row whose cell is already its body's form, a row with no body, a comment and a byte-order mark; regenerate again; then over the legacy carrier, and over a rewrite forced not to read back. Run the trajectory check, plain and strict, and read its stale count and the traceability check's form findings over the stale project, first with interface checks on and again under the process settings' interfaces-check opt-out. Run the strict traceability check over a project whose one body has a stale cell, then a cell differing from the body only in layout.
- `expected`:
  > The first run writes the stale row's cell as the body's two lines and changes no other byte, and names that row; the second says every cell is current. The legacy carrier and the forced rewrite are refused with nothing written. With interface checks on, the trajectory check prints one line counting the one stale interface and naming the traceability report, not a line naming it: a warning on the plain run, which exits 0, and an error on the strict run, which exits 1; once the cell is regenerated the strict run prints no such line and exits 0; and under the process settings' interfaces-check opt-out its stale count produces no line and both the plain and strict trajectory runs print no stale-count line and exit 0. The traceability check's form findings name the stale interface and its file and are among its interface findings, not its advisories, and there is none under the opt-out. The strict traceability check fails on the stale cell with one finding naming the interface and its file, and passes on the cell differing only in layout.

| Clause (accepted `LLR-582`) | Driving test(s) (`TC-692`) |
|---|---|
| Regeneration writes stale data cell as body's form with line breaks; writes no other cell/row/byte (comment & BOM kept); current cell left unwritten; prints written IDs or current | `home::test_the_regeneration_writes_only_the_stale_cells_with_their_line_breaks`; `git::test_the_regeneration_command_and_the_trajectory_checks_stale_finding` |
| Refuses non-keyed-table carrier and failed read-back, writing nothing | `home::test_the_regeneration_refuses_the_legacy_carrier_and_a_rewrite_that_will_not_read_back` |
| Stale defined against normalized equality (layout-only difference not stale); traceability check reports interface finding naming interface & file, strict fails | `home::test_a_stale_cell_is_reported_naming_the_interface_and_its_file`; `home::test_the_traceability_check_lists_each_stale_cell_and_call_form`; `home::test_a_stale_cell_fails_the_strict_check_and_a_current_one_passes` |
| Trajectory check prints one count line naming traceability report (warn plain / exit 0, error strict / exit 1, absent when current) | `home::test_the_trajectory_check_counts_the_stale_cells_and_names_the_report`; `git::test_the_regeneration_command_and_the_trajectory_checks_stale_finding` |
| Neither traceability check nor trajectory check reports a stale interface under the interfaces-check opt-out | `home::test_a_stale_cell_is_reported_naming_the_interface_and_its_file`; `home::test_the_traceability_check_lists_each_stale_cell_and_call_form`; `home::test_the_trajectory_check_counts_the_stale_cells_and_names_the_report` (new opt-out assertion); `git::test_the_regeneration_command_and_the_trajectory_checks_stale_finding` (new plain + strict opt-out run) |

---

## 5. Rule 3 check (both ways)

1. **Against `SR-157` (`Accepted`, `SN-002`, `SN-012`, `SN-025`):**
   - `SR-157` `acceptance_criteria` requires: row-level attribution on every declared registry rule violation, strict exit nonzero at its declared gate, and **"absent or placeholder-only optional registries and declared opt-outs are vacuous"**; new declared rules fall under `SR-157` by default without amending `SR-157`.
   - **Upward (`LLR-583`, `LLR-584` -> `SR-157`):** Adding the interfaces-check opt-out to `LLR-583` and `LLR-584` resolves the direct contradiction with `SR-157`'s opt-out vacuity clause (`SN-012`). Closing `LLR-584`'s no-form state as a grammar breach and replacing `"the shipped scripts"` with portable scan-surface wording stays strictly within `SR-157`'s declared-rule scope and row-level attribution. Neither LLR widens or contradicts `SR-157`; no edit to `SR-157` is owed.
   - **Downward (`LLR-582` -> `TC-692`; `LLR-583` -> `TC-693`; `LLR-584` -> `TC-694`):** Every clause of each LLR is verified by its TC's `method`, `expected`, and named test functions (tables in §4), and no TC asserts behavior beyond its parent LLR or `SR-157`.
2. **Against accepted siblings (none amended):**
   - **`LLR-581` / `TC-691` (`Accepted`, `SR-159`):** defines when an interface has no form (no data cell and no body, or body stated by two+ files). `LLR-584` consumes that exact no-form state as a grammar breach without redefining form resolution.
   - **`LLR-582` (`Accepted`, `SR-157`):** already states `"neither check reports a stale interface under the process settings' interfaces-check opt-out"`. `TC-692` now closes over both checks; `LLR-583` and `LLR-584` adopt the identical opt-out boundary.
   - **`LLR-398` (`Accepted`, `SR-159`), `LLR-408` (`Accepted`, `SR-248`), `LLR-421` (`Accepted`, `SR-157`):** all silence their contract-body / interface checks under the process settings' `interfaces-check` opt-out. `LLR-583` and `LLR-584` now match them, and `LLR-584` explicitly keeps its no-form grammar finding distinct from `LLR-398`'s uniqueness finding.

---

## 6. The RESYNC entry

Add one new entry at the end of `project-trajectory/RESYNC_PACK.md` §4 (right before `## 5. Promotion`), anchored at the branch base **`[since 55cdbde83]`**:

- **Heading:** `### The contract hand-over and crossing call-form checks stand down under the interfaces-check opt-out, and the defined-name finding names the declared source [since 55cdbde83]`
- **What an adopter with `[checks] interfaces_check = false` (or legacy `docs/interfaces-check` = `off`) sees change:**
  1. The pre-commit hook's `contract-handover` step (`check.py --contract-handover`) now passes (`ok`, exit `0`, no refusal lines) on commits that edit, introduce, move, or remove contract bodies or `data` cells, and the merge slot's lane-commit rider (`text_then_act.commit_handover_lines`) returns no refusal lines on lane commits. The setting is read from the checkout running the check (so a lane commit turning the dial off inside itself does not bypass an enabled trunk checkout).
  2. `trace.py` (including `--strict`) now reports no crossing `call` form findings (neither grammar nor defined-name findings) under the opt-out, matching the stale-cell findings beside them.
- **What an adopter with interface checks on sees change:**
  - When a crossing `call` form writes a symbol defined in the project's declared source as code, the finding now reads `"... a name the declared source defines, written as code (...)"` instead of `"... a name the shipped scripts define, written as code (...)"`.
- **What to do:** overwrite `scripts/contract_home.py` (plus any doc files if approved under D3); no project-owned files require edits unless a downstream script/test grepped for `"shipped scripts"` in the finding text.
- Verified with `python scripts/check_resync.py --root .`.

---

## 7. Tests to run and smoke-tier membership headroom

### 7.1 Importers of the changed module (`contract_home.py`)

Direct kit importers of `contract_home.py`:
1. `amendment_brief.py` (reads `effective_contracts` — unchanged)
2. `check.py` (calls `staged_handover_lines`)
3. `check_trajectory.py` (calls `stale_summary`)
4. `text_then_act.py` (calls `commit_lines`)
5. `trace.py` (calls `interface_form_findings`, `forms_regen_report`)

Direct test importers of `contract_home.py` (2):
- `tests/test_contract_home.py` (Smoke tier)
- `tests/test_contract_handover_git.py` (`SLOW_MODULES` / Full tier)

Targeted importer & seam test set to run on the branch:
- Contract-home & call-form suite: `tests/test_contract_home.py`, `tests/test_contract_handover_git.py`, `tests/test_trace_interfaces.py`, `tests/test_trace_golden.py`, `tests/test_if_owner_component.py`, `tests/test_constrains.py`, `tests/test_trajectory_arch.py`
- Hand-over hook & merge-slot rider suite: `tests/test_text_then_act.py`, `tests/test_kitlib_lane_walk.py`, `tests/test_pre_commit_hook.py`, `tests/test_commit_floor_census.py`, `tests/test_integrate_admission.py`, `tests/test_amendment_brief_links.py`
- Whole-tree ratchets, sync, evidence & RESYNC checks:
  - `tests/test_smoke_budget.py`, `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`, `tests/test_import_layers.py`, `tests/test_dogfood_sync.py`, `tests/test_rule_sync.py`, `tests/test_llr_trace_cells.py`, `tests/test_resync_pack.py`, `tests/test_check_resync.py`, `tests/test_checker_census.py`
  - Plus `tests/test_bootstrap.py -k "byte_caps or size_budget"` if `PROCESS.md` is edited (D3)
- Per-commit checks at close-out: `python project-trajectory/scripts/run_menu.py smoke` (which runs `trace.py --strict`, `check_trajectory.py --strict`, `check_docs.py`, `scripts/check_resync.py`, and the full smoke tier).

### 7.2 Smoke-tier membership headroom

Measured at base `55cdbde83` using `.venv/Scripts/python.exe -m pytest -q -m smoke --collect-only -p no:cacheprovider`:
- **Collected smoke tests:** `4238` (out of `9141` total; `4903` deselected)
- **Budget (`docs/stack.ini` `[smoke-budget]` `max-tests`):** `4405`
- **Headroom:** **`167` tests**
- **Projected WI-1102 additions to Smoke tier (`tests/test_contract_home.py`):** **+3 test functions** (`test_the_hand_over_stands_down_under_the_interfaces_check_opt_out`, `test_a_form_less_crossing_call_row_is_a_grammar_breach`, `test_the_interfaces_check_opt_out_silences_call_form_findings`; the other assertions extend existing test functions, and `test_contract_handover_git.py` / `test_trace_interfaces.py` are in `SLOW_MODULES`).
- Projected smoke count: `4241 / 4405` (`164` headroom remaining) — **no `max-tests` re-stamp needed.**

---

## 8. Commit order (per Spec S1)

| # | Commit | Contents & verification |
|---|---|---|
| 1 | **Deliverable 1: hand-over opt-out + `LLR-583`, `TC-693`** | Red-first opt-out tests (`test_contract_home.py`, `test_contract_handover_git.py`) + added-row missing-cell & git tests (proved by 1-line breakage in `_introduced`); opt-out guards in `contract_home.py` (`handover_lines`, `staged_handover_lines`, `commit_lines`); updated `LLR-583` & `TC-693` (`Drafted`, `evidence` regenerated). Run contract-home + handover-git + rider/hook tests + `trace.py --strict` + `check_trajectory.py --strict`. |
| 2 | **Deliverable 2: call-form opt-out, no-form, message + `LLR-584`, `TC-694`** | Red-first opt-out & message tests (`test_contract_home.py`) + form-less crossing row tests (proved by 1-line breakage in `call_form_findings`); hoist opt-out guard in `contract_home.interface_form_findings` and update message in `call_form_findings`; update two call-form tests and docstring in `tests/test_trace_interfaces.py`; updated `LLR-584` & `TC-694` (`Drafted`, `evidence` regenerated). Run contract-home + trace-interfaces + trace-golden + constrains + `trace.py --strict` + `check_trajectory.py --strict`. |
| 3 | **Deliverable 3: `TC-692` trajectory-check opt-out** | Add opt-out assertions to `test_the_trajectory_check_counts_the_stale_cells_and_names_the_report` (`test_contract_home.py`) and `test_the_regeneration_command_and_the_trajectory_checks_stale_finding` (`test_contract_handover_git.py`), proved by 1-line breakage in `stale_summary`; updated `TC-692` (`Drafted`; accepted `LLR-582` untouched). Run contract-home + handover-git + trajectory-arch + `trace.py --strict` + `check_trajectory.py --strict`. |
| 4 | **RESYNC entry (+ companion docs per D3)** | Add `[since 55cdbde83]` entry in `project-trajectory/RESYNC_PACK.md` §4; update `docs/registry-machinery-reference.md` (and any D3-approved docs + byte-budget re-stamp if `PROCESS.md` touched). Run `scripts/check_resync.py --root .` + `test_resync_pack.py` + `test_check_resync.py` + `test_dogfood_sync.py`. |
| 5 | **Close-out** | Run targeted importer/ratchet/sync tests and `run_menu.py smoke` once; record Deliverable (listing all five `Drafted` rows `LLR-583`, `LLR-584`, `TC-692`, `TC-693`, `TC-694` for first acceptance at the next sitting, real outputs, and red-first/breakage evidence) and close WI-1102 per session protocol. |

---

## Decisions for the coordinator to confirm

- **D1 — Guard placement in `contract_home.py` (Deliverable 1):** Put `if not read_interfaces_check_enabled(Path(root)): return []` at the top of `handover_lines`, `staged_handover_lines`, **and** `commit_lines` *(recommended)*, rather than in `handover_lines` alone. Checking at all three entry points avoids spawning `git rev-parse`/`git rev-list` subprocesses when opted out and ensures `commit_lines` cannot emit an unreadable-parents refusal under the opt-out, while still delegating through `handover_lines` when enabled.
- **D2 — Exact wording of the call-form defined-name finding (Deliverable 2):** Change `"a name the shipped scripts define"` in `contract_home.call_form_findings` to **`"a name the declared source defines"`** *(recommended)*, rather than `"a name the project's declared source defines"`. Exact 1-for-1 parallel to the old wording; only `tests/test_contract_home.py:396-397` asserts it (zero golden files).
- **D3 — Companion documentation updates beside `RESYNC_PACK.md`:** Update non-shipped `docs/registry-machinery-reference.md:924` (which still says `"the shipped scripts"` and omits the opt-out) and `docs/enforcement-audit.md:52`, **and** add a brief opt-out note to shipped `project-trajectory/PROCESS.md` §8 (re-stamping `byte-budget-guard` across tracked copies), `project-trajectory/hooks/pre-commit:205`, and `project-trajectory/README.md:95` *(recommended)* — vs limiting shipped edits strictly to `scripts/contract_home.py` and `RESYNC_PACK.md` (skipping `PROCESS.md` / `hooks/pre-commit` / `README.md` to avoid byte-watched-doc churn).
- **D4 — `tests/test_trace_interfaces.py` fixture update under the call-form opt-out (Deliverable 2):** Confirm updating `test_a_crossing_call_form_off_the_grammar_fails_the_strict_check` and `test_the_console_cuts_the_call_form_class_at_ten_and_the_report_lists_all` to enable `_interface_checks(scaffold, on=True)` and add their fixture `IF-###` IDs to `TC-001`'s `Verifies` cell (so LLR-421 coverage does not pollute their exact finding list or `+2 more` console cut), and updating `make_minimal_project`'s docstring *(recommended)*.
- **D5 — Checkout-vs-commit opt-out polarity test for the merge slot (Deliverable 1):** Confirm testing both directions of the checkout-scoped opt-out in `tests/test_contract_handover_git.py` (and stating in `LLR-583` / `TC-693`): an opted-out checkout admits an earlier lane commit whose tree had interface checks on, and an enabled checkout still refuses a lane commit that writes `interfaces_check = false` inside that commit *(recommended)*.

## The coordinator's answers (2026-12-01)

The plan was written by the Antigravity CLI planner (Gemini Neon at high
effort; queue-drill hand-off §6) and read by the coordinator against the
code it names. All five decisions are confirmed as recommended:

- **D1:** the opt-out guard at the top of `handover_lines`,
  `staged_handover_lines` and `commit_lines`.
- **D2:** the name rule's finding reads "a name the declared source
  defines".
- **D3:** the companion documents and the shipped `PROCESS.md` section 8,
  the hook's step comment and the kit README's row say the hand-over and
  the call-form rule stand down under the opt-out, in as few words as
  carry it; `PROCESS.md`'s byte-budget row re-stamped.
- **D4:** the two call-form tests in the interface module run with
  interface checks on, their fixture ids added to the case's verifies cell
  as the plan says, and the helper's docstring updated.
- **D5:** both directions at the merge slot are tested and stated: the
  checkout's settings govern, so an opted-out checkout admits a lane
  commit that would be refused, and an enabled checkout still refuses a
  lane commit that turns the checks off inside itself.
