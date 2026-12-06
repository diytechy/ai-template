# WI-1112 Plan: Trajectory History Cache and Once-Per-Run Architecture Inventory

**Work item:** `docs/work/queued/WI-1112-trajectory-history-cache.md`
**Specref:** `docs/plans/2026-11-11-test-tiers/HANDOFF.md` (§6 B2; README §7)
**Scope critique:** `docs/reviews/2026-12-06-scope-critiques/WI-1112.md`
**Branch / base:** `maint/wi-1112`, cut from `refactor_again` at `1148d0316`
**Parent requirement:** `SR-210` (and existing architecture-inventory obligations `LLR-042`, `LLR-049`, `LLR-067` under `SR-159`)
**Operator ruling (S3, 2026-12-06):** Keep per-commit held-status answers in an untracked file under the git directory (shared by linked worktrees), keyed by commit id and the judging code's digest; the advisory stays in the per-commit check.

---

## 0. Before-measurements (indicative baseline on this box)

All measurements were run strictly sequentially under the quiet-box rule (`typeperf "\Processor(_Total)\% Processor Time" -sc 3`, threshold 25%, at most three 60 s waits) using `.venv/Scripts/python.exe` (Python 3.11) on branch `maint/wi-1112` at `1148d0316`. Raw helper scripts, profile (`ct.prof`), and full stdout/stderr captures live under `D:/rt1112/`.

> **Load note:** A light background load (~16–29% across the machine, ~2 cores) was present during Run 1 (which exceeded 25% on all four samples and proceeded after three waits per the quiet-box rule). Runs 2, 3, the hook step, the profiled run, and the scratch estimate all cleared the ≤ 25% gate (16–23%). Per the brief, these figures are indicative; the builder takes the authoritative paired before-and-after measurements back-to-back on the same box (Section 9).

### 0.1 Timed runs before change

| Run | Command | `typeperf` sample(s) `% Processor Time` | Exit | Wall (s) | Tree CPU (s) (user / kernel) | Total OS procs | Last line (stdout) |
|---|---|---|---:|---:|---:|---:|---|
| Strict 1 (`before-strict.txt`) | `.venv/Scripts/python.exe project-trajectory/scripts/check_trajectory.py --root . --strict` | Attempt 0: `[26.78, 21.15, 28.26]`; wait 1: `[29.55, 21.25, 19.18]`; wait 2: `[25.62, 17.08, 25.04]`; wait 3: `[25.28, 28.50, 22.86]` (carried on after 3 waits) | `0` | `108.858` | *(venv stub only before Job Object metering)* | — | `check_trajectory: clean (1112 work item(s), 987 done (89%), 37 cancelled, graph acyclic).` |
| Strict 2 | `.venv/Scripts/python.exe project-trajectory/scripts/check_trajectory.py --root . --strict` | Attempt 0: `[23.35, 18.68, 19.77]` | `0` | `95.126` | `92.750` (`50.422` / `42.328`) | `1,200` | `check_trajectory: clean (1112 work item(s), 987 done (89%), 37 cancelled, graph acyclic).` |
| Strict 3 | `.venv/Scripts/python.exe project-trajectory/scripts/check_trajectory.py --root . --strict` | Attempt 0: `[13.98, 29.71, 17.30]`; wait 1: `[18.95, 23.13, 17.25]` | `0` | `95.862` | `93.328` (`51.438` / `41.891`) | `1,200` | `check_trajectory: clean (1112 work item(s), 987 done (89%), 37 cancelled, graph acyclic).` |
| Hook `trajectory` step | `.venv/Scripts/python.exe project-trajectory/scripts/check.py --run-step trajectory` | Attempt 0: `[18.47, 16.17, 16.29]` | `0` | `95.559` | `94.297` (`51.703` / `42.594`) | `1,202` | `  PASS  trajectory       95.4s` |

*Exact hook step command:* `project-trajectory/hooks/pre-commit:316` (delegated by `.githooks/pre-commit:27`) invokes `check.py --run-steps ...,trajectory,...` without `--stage`, so `step_stage == ALL` (`project-trajectory/scripts/check.py:585,605,863`) and `traj_cmd` runs `[sys.executable, str(_SCRIPTS / "check_trajectory.py")]` **without `--strict`**. Full strict before-run output is saved at `D:/rt1112/before-strict.txt` (stdout: `91` bytes, 1 line; stderr: `75,163` bytes, 196 lines; exit code `0`; raw bytes in `D:/rt1112/before-strict.stdout.bin` and `D:/rt1112/before-strict.stderr.bin`).

### 0.2 Profiled strict run (`D:/rt1112/ct.prof`)

- **Command:** `.venv/Scripts/python.exe -m cProfile -o D:/rt1112/ct.prof project-trajectory/scripts/check_trajectory.py --root . --strict`
- **`typeperf` sample:** Attempt 0 `[17.55, 16.20, 16.60]` (max `17.55%`)
- **Totals:** `110.937 s` wall (`110.462 s` cProfile cumulative), `109.250 s` tree CPU (`70.062` user / `39.188` kernel), `1,200` OS processes (`1,198` `git` subprocesses + venv launcher + Python), exit `0`.

| Function / stage | Calls | Cumulative (s) | Share of `ct.prof` | Notes |
|---|---:|---:|---:|---|
| `check_trajectory.loop_held_status_findings` | 1 | `74.163` | **67.14%** | Visits **235** loop commits, emits **117** advisories, spawns **1,161** `git` processes |
| ├─ `held_status.committed_status_moves` | 235 | `63.828` | 57.78% | 235 `rev-parse ^1` (`9.324 s`), 235 `_offspine_status_moves` (`15.533 s`), 235 `_spine_status_moves` (`38.949 s`, incl. `22.1 s` TOML parsing across 164 blob reads) |
| ├─ `check_trajectory._commit_dial` | 235 | `10.154` | 9.19% | 235 `git show <sha>:docs/process.toml` calls |
| └─ `git log --no-merges -i --grep=Loop-Session:` | 1 | `0.162` | 0.15% | Lists all 235 loop commits across 5,541 non-merge commits reachable from `HEAD` |
| `arch_inputs.arch_inventory` (`gen_arch_map.scan_inventory`) | **3** | `8.701` | **7.88%** | Scans all 141 modules **3 times** (`423` `scan_module` calls): `interface_findings` (`3.375 s`), `component_top_view` (`2.671 s`), `_classifiable_edges` (`2.656 s`) |
| `arch_tags.tc_tag_findings` (`read_test_tags`) | 1 | `8.394` | **7.60%** | Parses every test file (`7.590 s` in `read_test_tags`) |
| `check_trajectory.backlog_staleness_findings` | 1 | `6.788` | 6.15% | 34 `_path_commit_time` + 2 `_blame_row_times` git calls |
| `arch_inputs.component_headers` | 8 | `2.161` | 1.96% | Out of scope for WI-1112; noted for reference only |
| `arch_interfaces.contract_body_findings` | 1 | `1.410` | 1.28% | — |
| `role_home.role_findings` | 1 | `0.901` | 0.82% | — |
| `check_trajectory.read_registry_rows` | 1 | `0.560` | 0.51% | — |

**Exact `git` subprocess count (`1,198` total in `kitlib.git.git_out`):**
- Inside `loop_held_status_findings`: `1` (`git log`) + `235` (`_commit_dial` `git show`) + `235` (`rev-parse <sha>^1`) + `470` (`_spine_revs` `git diff --name-only`, twice per commit: off-spine and spine) + `56` (`_offspine_status_moves` `git show` for 28 touched off-spine files × 2 sides) + `164` (`git_show` for 82 touched spine files × 2 sides) = **`1,161` `git` processes (96.9% of all git spawns)**.
- Outside `loop_held_status_findings`: `1` (`_wi_trailer_claims`) + `2` (`_blame_row_times`) + `34` (`_path_commit_time`) = **`37` `git` processes**.

*(Note: test-tiers README §7 measured 5 calls to `arch_inventory` on 2026-11-11; subsequent cleanups including WI-1024's retirement of `if_tc_coverage_findings` reduced that to 3 calls today. Computing it once per run eliminates 2 of the 3 full AST scans.)*

### 0.3 Warm-cache + once-per-run inventory scratch estimate

`D:/rt1112/scratch_warm_est.py` monkeypatches `loop_held_status_findings` to execute the real `git rev-parse --git-common-dir`, real SHA-256 digest over the judging source files, real JSON load of a `71,397`-byte cache (`D:/rt1112/scratch_cache.json`, 235 commits / 117 advisories), real `git log --no-merges -i --grep=Loop-Session:`, and real `parse_loop_trailer` per record while looking up each commit's advisories, and scopes `arch_inventory` to one scan per `main()` run:

- **`typeperf` sample:** Attempt 0 `[16.82, 17.57, 10.80]` (max `17.57%`)
- **Result:** Exit `0`, **`20.805 s` wall**, **`20.391 s` tree CPU** (`13.359` user / `7.031` kernel), **`41` total OS processes** (`39` git processes: `37` outside + `1` `git log` + `1` `git rev-parse --git-common-dir`).
- **Byte-for-byte identity vs `before-strict`:** `stdout` identical (`91` bytes), `stderr` identical (`75,163` bytes), exit code identical (`0`).
- **Predicted saving on warm runs:** **`~95.5 s -> ~20.8 s`** (**~78% wall-time cut / ~4.6× faster**, **~78% CPU-time cut**, **96.6% fewer spawned processes**).

---

## 1. The cache's home, form, and safe writes

### 1.1 Home and discovery (including linked worktrees and off-git)

- **File path:** `<git-common-dir>/kit-held-status-cache.json` — one untracked file directly inside the repository's common git directory (e.g., `C:/Projects/ai-template/.git/kit-held-status-cache.json`).
- **Why `--git-common-dir`:** In a primary checkout, `git -C <root> rev-parse --git-common-dir` returns `.git`; in a linked worktree (such as `D:/ai-template-wt-wi1112`), it returns `C:/Projects/ai-template/.git` (whereas `--git-dir` returns `.../.git/worktrees/ai-template-wt-wi1112`). Using the common directory lets every linked worktree share one cache (per S3's operator ruling), and it sits strictly inside git's own metadata directory so it is never tracked, never appears in `git status`, and never ships.
- **Resolution helper (`held_status._history_cache_path(root)`):**
  1. Call `_kitgit.git_out(root, ["rev-parse", "--git-common-dir"])`.
  2. If `None` or empty (git absent, not a git repository, or git error), return `None` — caching is cleanly skipped for this run (`loop_held_status_findings` then behaves identically to today; off-git `git log` also returns `None` -> `[]`).
  3. Resolve `common = (Path(root) / raw.strip()).resolve()` — handles both relative `.git` (primary checkout) and absolute paths (linked worktree) on all Git versions without requiring `--path-format=absolute`.
  4. Return `common / HISTORY_CACHE_NAME` (`"kit-held-status-cache.json"`).

### 1.2 File format and per-commit record

Plain stdlib JSON (UTF-8, compact separators `(",", ":")` or standard JSON, ~71 KB for 235 commits):

```json
{
  "version": 1,
  "digests": {
    "sha256:<64-hex>": {
      "<commit-sha>:<first-parent-sha-or-empty>": [
        "loop commit <sha10> ('<subject>', Loop-Session <session>) moved <line>, a rung its own acceptance level (<dial>) holds for an operator"
      ]
    }
  }
}
```

- **Why store the formatted advisory list (`list[str]`, `[]` when clean):**
  - Clean loop commits (~155 of the 235 commits here) **must** record `[]` so they are not re-judged on every run.
  - Every field in the formatted string (`sha[:10]`, `subject`, `session`, `line`, `dial`) is a pure deterministic function of the commit object (its message `%B`, its committed `docs/process.toml`, its committed registries), its first parent, and the judging code (proved in Section 2). Storing the exact advisory list reproduces `loop_held_status_findings(root)` byte-for-byte in `git log` order with zero re-formatting drift.
- **Why include `<first-parent-sha>` in the per-commit key (`f"{sha}:{first_parent}"`):**
  - `first_parent` is read directly from `%P` in the single `git log` command (`--format=%H%x00%P%x00%B%x1e`, taking `parents.split()[0] if parents else ""`), at **zero extra git calls**.
  - On a normal repository, `sha` uniquely determines `first_parent`. On a **shallow clone**, a grafted boundary commit has `first_parent == ""` (so `committed_status_moves` diffs it against the empty tree); if the user later runs `git fetch --unshallow`, `%P` changes from `""` to `"<parent-sha>"`, which **automatically invalidates** the cached root-diff entry for that boundary commit.
- **Why bounded multi-digest (`MAX_DIGESTS = 4`, see D2):**
  - The cache is shared across linked worktrees. If worktree A sits on trunk (digest `D1`) while worktree B edits `held_status.py` or `check_trajectory.py` (digest `D2`), a single-digest file would evict `D1` on B's run and evict `D2` on A's next run, thrashing both worktrees.
  - Keeping up to `MAX_DIGESTS = 4` most-recently-used digest buckets inside the single JSON file eliminates cross-worktree thrashing while bounding file size (~285 KB max at today's history size) and strictly enforcing that a lookup for `current_digest` reads **only** `digests.get(current_digest)` (never another digest's entries).
- **Strict validation on read (`held_status._read_history_cache`):**
  - Any `OSError`, `UnicodeDecodeError`, `json.JSONDecodeError`, non-dict root, wrong `version != 1`, or non-dict `digests` degrades silently to an empty cache `{}`.
  - Within `digests[current_digest]`, an individual entry is accepted **only** if `isinstance(val, list) and all(isinstance(x, str) for x in val)`; any malformed entry is treated as a cache miss and judged afresh.

### 1.3 Safe atomic writes and concurrent writers (two worktrees' hooks at once)

When a run judges ≥ 1 commit afresh (`new_entries` is non-empty, or the file was corrupt/unreadable and needed healing) and `cache_path` and `digest` are both non-`None`:

1. **Read-merge-write:** Re-read the existing cache file from disk immediately before writing (silently falling back to `{}` if absent/corrupt), merge `new_entries` into `digests[digest]`, move `digest` to the most-recent position (Python `dict` insertion order), and trim oldest digests past `MAX_DIGESTS = 4`. Do **not** prune commits absent from this worktree's `HEAD` (another linked worktree may own those commits).
2. **Unique temp file in the same directory:** Write UTF-8 JSON bytes to `cache_path.parent / f".{HISTORY_CACHE_NAME}.{os.getpid()}.{secrets.token_hex(4)}.tmp"` and flush/close it. Because the temp file lives in `<git-common-dir>`, `os.replace` is same-filesystem atomic on POSIX and Windows.
3. **Bounded-retry atomic replace:** Call `os.replace(tmp_path, cache_path)` with up to 3 attempts (sleeping `0.015 * (attempt + 1)` s on `PermissionError` / `OSError`) to ride out transient Windows sharing conflicts when a concurrent worktree process is reading or replacing the file at the same instant.
4. **Never fail, never leak temp files:** Wrap the whole write in `try ... except OSError: pass` with a `finally:` that unlinks `tmp_path` if it still exists (ignoring `OSError`). A failed write (read-only `.git/`, persistent lock, disk full) never changes the exit code, never prints to stdout/stderr, and leaves no stray `.tmp` file.
5. **Concurrent-writer guarantee:** No partial or interleaved bytes can ever become visible at `cache_path`. If two hooks race on two brand-new commits `A` and `B`, the read-merge-write usually preserves both; in the tiny window between re-read and replace, one valid JSON wins and the other commit simply re-judges once on the next run.

### 1.4 Where the code lives (CMP-006 internal, zero new files, zero cross-component seams)

- **Cache engine in `project-trajectory/scripts/held_status.py` (CMP-006):** Currently `352` SLOC (far below the `1000` SLOC ratchet threshold). Add ~90 SLOC (`HISTORY_CACHE_NAME`, `HISTORY_CACHE_VERSION`, `HISTORY_CACHE_MAX_DIGESTS`, `_history_cache_path`, `judging_digest`, `_read_history_cache`, `_write_history_cache`, `cached_commit_advisories`).
  - `held_status.py` does **not** import `kitlib.provenance` (which is `CMP-008` / `IF-194`), avoiding any new cross-component edge or `Requests:` header change.
  - `held_status.py` is already imported by `check_trajectory.py` and already shipped by `bootstrap.py` — no new file in `bootstrap.MAPPING`, no new `Component:` file, no change to `Contract IF-196:` (which describes the cross-component seam; the cache helper is an intra-CMP-006 helper called only by `check_trajectory.py`).
- **Thin caller in `project-trajectory/scripts/check_trajectory.py`:**
  - Extract `_judge_loop_commit(root, sha, message, session)` (7 lines, calling existing `_commit_dial`, `held_status.committed_status_moves`, `held_status.held_status_lines`, and formatting the advisory strings).
  - `loop_held_status_findings(root)` runs `git log --no-merges -i --grep=Loop-Session: --format=%H%x00%P%x00%B%x1e`, parses `(sha, first_parent, message, session)` for each record whose trailer parses via `_kitprovenance.parse_loop_trailer(message)`, and delegates to `held_status.cached_commit_advisories(root, items, extra_sources=(Path(__file__), Path(_kitprovenance.__file__)), judge=...)`.

---

## 2. The key: judging-code digest and purity proof

### 2.1 Complete judging-code closure (verified against `ct.prof` and source imports)

Every kit source file that executes inside `loop_held_status_findings` or defines constants/parsers it calls:

| # | Module (relative to scripts dir) | What it decides in per-commit judgement |
|---|---|---|
| 1 | `check_trajectory.py` | `POLICY_REL`, `_commit_dial`, `git log` filter/format, advisory string formatting |
| 2 | `held_status.py` | `HELD_STATUS_REGISTRIES`, `STATUS_TABLES`, `_status_cells`, `_status_delta`, `_offspine_status_moves`, `_spine_status_moves`, `committed_status_moves`, `held_status_lines`, cache format |
| 3 | `acceptance_record.py` | `ACCEPTANCE_ACT_CSVS`, `_spine_revs`, `_spine_row_sides`, `_spine_rows_at`, `_tier_reads`, `_empty_tree` |
| 4 | `spine_carrier.py` | `OFFSPINE_TABLE`, `SPINE_TABLE`, `SPINE_COLUMN`, `tier_carriers`, `tier_rows_from_text`, `status_cells`, `stem`, TOML/CSV/MD parsers |
| 5 | `kitlib/authority.py` | `ACCEPTANCE_RUNGS`, `SPINE_ACCEPTANCE_RUNGS`, `NEEDS_REGISTRY`, `DIAL_KEY`, `MOST_HELD`, `rung_for`, `dial_from_config`, `holds_under` |
| 6 | `kitlib/ladder.py` | `STAGE_ORDER`, `LADDER_RUNGS`, `stage_ord` |
| 7 | `kitlib/stage.py` | `BELOW` sentinel imported and compared by `kitlib/authority.py` |
| 8 | `kitlib/provenance.py` | `LOOP_TRAILER`, `_SESSION`, `_trailer_block`, `parse_loop_trailer` |
| 9 | `kitlib/git.py` | `git_out`, `git_show`, `UnreadableBlob` |
| 10 | `kitlib/spine.py` | `csv_rows`, legacy need-table parser, registry helpers called by `spine_carrier.py` |
| 11 | `kitlib/config.py` | `read_toml_text` called by `kitlib/spine.py` |

Plus two small non-script inputs folded into the same SHA-256:
- **Cache schema version:** `f"version={HISTORY_CACHE_VERSION}\n"` (invalidates if the cache record layout ever changes).
- **Kit version stamp:** `docs/kit-version` under `root` when present (LF-normalized bytes), or `b"(absent)"` when absent (as in this meta-repo). Folding `docs/kit-version` ensures an adopter re-sync that bumps the kit stamp always invalidates kept answers even if a future refactor moves a helper outside the 11-file list.

### 2.2 How the digest is computed cheaply

- Resolve each module's actual loaded path via `Path(mod.__file__).resolve()` (with `extra_sources` carrying `check_trajectory.__file__` and `_kitprovenance.__file__` so `held_status.py` never imports either).
- Feed `(label, LF-normalized file bytes)` for each of the 11 files in fixed sorted order, plus `docs/kit-version` (or `(absent)`), plus `HISTORY_CACHE_VERSION`, into one `hashlib.sha256()` -> `"sha256:" + h.hexdigest()`.
- **Measured cost:** Hashing all 567 KB of the judging modules takes **`1.79 ms`** in stdlib Python (negligible — 0.009% of a warm run). Normalizing `\r\n -> \n` prevents spurious cache misses across Windows/POSIX checkouts running identical code (the same pattern `kitlib/stage.py:232` uses).
- **Fail-safe on unreadable source:** If any source file cannot be read (`OSError`), `judging_digest` returns `None`, which disables cache read/write for that run (every commit judged afresh).

### 2.3 Purity audit: what a commit's judgement depends on

Verified line-by-line across all 11 modules above (`git grep` for `os.`, `environ`, and working-tree file reads):

- **Environment variables read during per-commit judgement:** **None.** (`kitlib/provenance.py` reads `KIT_LOOP_SESSION` only in `loop_session()`/`mark_loop_process()`, never in `parse_loop_trailer()`.)
- **Working-tree config files read during per-commit judgement:** **None.** `_commit_dial(root, sha)` reads `git show <sha>:docs/process.toml` from the commit itself (LLR-249: "against the dial in that commit's own policy file"); `committed_status_moves(root, sha)` reads only committed trees (`base` and `sha`) via `git diff` and `git show`.
- **Parent / shallow-clone dependence:** `committed_status_moves` resolves `base` from `sha^1` (or `_empty_tree(root)` when `sha^1` is absent). Keying by `f"{sha}:{first_parent}"` using `%P` from `git log` covers both root commits and shallow-clone unshallowing.
- **Known existing bound (documented in `held_status.py:48`):** An unreadable git diff (`_spine_revs` returning `None`) currently reads as `[]` moves. Caching preserves this existing behaviour verbatim; deleting the cache file recovers immediately after any object-store repair.

---

## 3. What still walks (and why no tip-tracking shortcut is needed)

On a warm run, `loop_held_status_findings` still runs:

| Step | Measured cost (this repo: 5,541 non-merge commits, 235 loop commits) |
|---|---:|
| `git rev-parse --git-common-dir` | `~40 ms` (1 git spawn) |
| `judging_digest` (11 files + `kit-version`) | `1.8 ms` |
| Load & parse `kit-held-status-cache.json` (~71 KB) | `~1–2 ms` |
| `git log --no-merges -i --grep=Loop-Session: --format=%H%x00%P%x00%B%x1e` | **`130.7 ms`** standalone (`162 ms` in `ct.prof`) |
| `parse_loop_trailer` × 235 + dict lookups | `~3 ms` (`10 ms` in `ct.prof`) |
| **Total warm `loop_held_status_findings`** | **`~0.18–0.20 s`** (down from **`74.16 s`** profiled: **~370× faster**, < 1% of the ~20.8 s total run) |

**Decision (see D4): Do NOT add a last-walked-tip shortcut.**
Keeping a last-walked tip would save at most ~0.13 s (0.6% of total warm runtime) while creating real correctness hazards across branch switches, rebases, `git checkout <older-commit>`, side-branch merges whose commits predate the tip, and linked worktrees on different `HEAD`s — and would still require git ancestry checks (`merge-base`) and output-order reconstruction to preserve byte-identical `git log` order. Running the single `git log` walk on every run is simple, exact on every DAG shape and worktree, and already under 0.2 s.

---

## 4. The architecture inventory once per run (`arch_inventory`)

### 4.1 Complete caller map (`git grep -n "arch_inventory("`)

| Caller | Inside `check_trajectory.main()`? | Calls per `--strict` run today | Change |
|---|---:|---:|---|
| `arch_interfaces.py:147` (`interface_findings`) | Yes (1st) | 1 (`3.375 s`) | Reads `arch_inputs.arch_inventory(root)` — populates run scope |
| `arch_components.py:107` (`component_top_view` <- `component_findings`) | Yes (2nd) | 1 (`2.671 s`) | Reads `arch_inputs.arch_inventory(root)` — hits run scope |
| `arch_seams.py:252` (`_classifiable_edges` <- `cross_component_findings` <- `component_findings`) | Yes (3rd) | 1 (`2.656 s`) | Reads `arch_inputs.arch_inventory(root)` — hits run scope |
| `rendering/traj_views.py` -> `ct.component_top_view` (dashboard) | No | — | Unchanged (runs outside scope -> fresh scan) |
| `docs/plans/2026-11-11-oi130-rescore/{live,score}.py` | No | — | Unchanged |
| Unit tests calling `arch_inventory` / `interface_findings` / `component_findings` / `component_top_view` / `cross_component_findings` | No | — | Unchanged (runs outside scope -> fresh scan on every call) |

### 4.2 Design: `ContextVar`-backed `inventory_scope()` in `arch_inputs.py` (see D5)

In `project-trajectory/scripts/arch_inputs.py` (currently `191` SLOC):

```python
_INVENTORY_SCOPE = contextvars.ContextVar("arch_inventory_scope", default=None)

@contextlib.contextmanager
def inventory_scope():
    """Share `arch_inventory(root)` within one trajectory-check run; clears on exit."""
    token = _INVENTORY_SCOPE.set({})
    try:
        yield
    finally:
        _INVENTORY_SCOPE.reset(token)
```

Inside `arch_inventory(root)`:
1. Read `scope = _INVENTORY_SCOPE.get()`.
2. If `scope is not None`: compute `key = str(Path(root).resolve())`; if `key in scope`, return a defensive shallow copy `(set(names), {k: set(v) for k, v in contracts.items()}, {k: set(v) for k, v in imports.items()})` (cost ~0.1 ms, guarantees one caller cannot mutate another caller's sets/dicts).
3. Otherwise run the existing `gen_arch_map.scan_inventory([src_dir], strict=False)` body. If `scope is not None`, store `(set(names), contracts, imports)` under `key` and return a shallow copy.
4. Re-export `inventory_scope` in `project-trajectory/scripts/trajectory_arch.py` (`__all__`).
5. In `project-trajectory/scripts/check_trajectory.py:main()`, wrap the non-`--staged` check body (lines 3378–3589) in `with _trajectory_arch.inventory_scope():`.

**Why this mechanism over passing `inventory` through parameters or a module-level dict:**
- **Not a process-wide cache:** Outside `with inventory_scope():`, `_INVENTORY_SCOPE.get()` is `None`, so tests and external callers editing files between calls in one process always get a fresh scan with zero cache-clearing boilerplate (unlike `arch_seams._SCAN_CACHE`, which forces tests to monkeypatch it).
- **Never leaks across consecutive `main()` calls:** `finally: _INVENTORY_SCOPE.reset(token)` tears down the scope on normal return, error return, or exception.
- **Zero signature churn on `IF-083` / `IF-316`:** No optional `inventory=None` parameter threaded across 7 functions and 4 modules.
- **Zero complexity growth on `check_trajectory.main()`:** Verified in `project-trajectory/scripts/check_complexity.py:107-205` that `ast.With` adds `+0` cognitive complexity, `+0` nesting depth, and `+0` McCabe C901 complexity, keeping `main` at cognitive `45` and C901 `24`.

---

## 5. `## Trust` input states and failure-proving tests

Every input state named in `## Trust` and brief §5 is mapped to a test that fails against the pre-fix code (for new caching behaviour) or against a one-line breakage of the corresponding guard:

| # | Input state | Test location & name | What it asserts | How it fails on pre-fix / 1-line breakage |
|---|---|---|---|---|
| 1 | **Absent cache (cold -> warm -> incremental)** | `tests/test_loop_provenance.py::test_the_history_cache_populates_reuses_and_extends_incrementally` | Cold run on `_history(tmp_path)` creates `<git-common-dir>/kit-held-status-cache.json` and returns exact advisories; warm run with `held_status.committed_status_moves` monkeypatched to raise/count makes **0** calls and returns identical advisories; adding 1 new loop commit calls `committed_status_moves` **exactly 1 time** and adds its advisory. | Fails on pre-fix code: no cache file created; warm run re-judges every loop commit. |
| 2 | **Unreadable cache** | `tests/test_loop_provenance.py::test_an_unreadable_cache_falls_back_to_fresh_judgement` (+ fast in-process pin in `tests/test_held_status.py`) | Place a directory at `<git-common-dir>/kit-held-status-cache.json` (portable `IsADirectoryError`/`PermissionError` on Windows & POSIX without `chmod`) and also test monkeypatched `PermissionError` on read. Run `loop_held_status_findings` and CLI `check_trajectory.py --root <repo>`: exit `0`, exact uncached advisories. | Fails if `OSError` catch in `_read_history_cache` is removed (raises uncaught `OSError`). |
| 3 | **Corrupt or partly written cache** | `tests/test_loop_provenance.py::test_a_corrupt_or_partly_written_cache_falls_back_and_heals` (parametrized) | Write (a) truncated JSON (`{"version":1,"digests":{"sha256:x":{"abc": ["cut`), (b) wrong top-level JSON (`[]`, `{"version":99,"digests":{}}`), (c) valid outer JSON with malformed per-commit value (`123` / `["ok", 42]`). Assert exact uncached advisories, exit `0`, and cache file healed to valid JSON. | Fails if `JSONDecodeError` or per-entry `list[str]` validation is removed. |
| 4 | **Entry under another digest (+ digest sensitivity)** | `tests/test_loop_provenance.py::test_an_entry_under_another_digest_is_ignored_and_code_edits_move_the_digest` (+ in-process pin in `tests/test_held_status.py`) | Plant valid cache JSON containing the repo's exact commit SHAs under `"sha256:" + "0"*64` with deliberately wrong advisories (`[]` for a hitting commit, `["bogus"]` for a clean commit). Assert check ignores the other digest, emits the true advisories, and records the current digest's bucket. Also assert a 1-byte edit to any judging source copy or to `docs/kit-version` changes `judging_digest()`. | Fails if digest lookup check is removed (returns planted bogus/empty advisories) or if a source file/`kit-version` is omitted from the hash. |
| 5 | **Failed write (read-only / unwritable)** | `tests/test_loop_provenance.py::test_a_failed_cache_write_never_fails_the_check_or_alters_output` (+ in-process pin in `tests/test_held_status.py`) | Place a non-empty directory at the cache path (so `os.replace` raises `PermissionError`/`OSError` portably on Windows & POSIX) AND monkeypatch `os.replace` to raise `PermissionError("read-only")`. Run `loop_held_status_findings` and CLI `check_trajectory.py`: assert exit `0`, stdout/stderr byte-identical to uncached run, and **zero stray `.tmp` files** left in `<git-common-dir>`. | Fails if `OSError` catch or `finally` temp-file cleanup in `_write_history_cache` is removed. |
| 6 | **Commit id no longer reachable** | `tests/test_loop_provenance.py::test_an_unreachable_cached_commit_is_never_reported` | Populate cache under the **current** digest with a real-looking advisory for an unreachable commit SHA (e.g., an abandoned commit after `git reset --hard HEAD~1` or a synthetic 40-hex SHA). Assert `loop_held_status_findings` never emits it. | Fails if cache entries are dumped directly instead of filtered by `git log` reachability. |
| 7 | **Two writers (linked worktrees + concurrent writes)** | `tests/test_loop_provenance.py::test_linked_worktrees_share_the_cache_and_concurrent_writers_do_not_corrupt_it` (+ in-process barrier/retry test in `tests/test_held_status.py`) | (a) Create a linked worktree (`git worktree add`): cold run in main checkout warms the shared cache under `<git-common-dir>`; run in linked worktree reuses it (`committed_status_moves` called 0 times for shared commits, 1 time for a commit unique to the worktree). (b) Run two concurrent threads/subprocesses writing distinct commits to the same cache simultaneously (and test transient `PermissionError` retry on first `os.replace`). Assert both succeed with exact advisories, resulting JSON parses cleanly, and zero `.tmp` files remain. | Fails if `--git-dir` is used instead of `--git-common-dir` (worktree misses cache), or if direct non-atomic write / missing retry corrupts or crashes concurrent writers. |
| 8 | **Shallow-clone parent mismatch (bonus pin)** | `tests/test_held_status.py::test_parent_change_invalidates_cached_entry` | Cache contains `(sha, "") -> ["stale-root-hit"]` under current digest; lookup with `(sha, "<parent_sha>")` misses and re-judges. | Fails if `first_parent` is dropped from the per-commit cache key. |
| 9 | **Once-per-run `arch_inventory` + no cross-call leak** | `tests/test_trajectory_arch.py::test_arch_inventory_is_shared_within_one_run_and_never_leaks_across_calls` | Spy on `gen_arch_map.scan_inventory`: (a) inside one `with arch_inputs.inventory_scope():` calling `interface_findings`, `component_findings`, and `cross_component_findings` invokes `scan_inventory` **once** (not 3 times); (b) mutating the returned sets/dicts does not poison subsequent callers in the same scope; (c) outside `inventory_scope()` — and across two sequential `check_trajectory.main()` calls with a newly added `.py` module in between — `scan_inventory` runs fresh and sees the added module. | Fails on pre-fix code (`scan_inventory` called 3 times inside one run), and fails if a naive process-wide dict cache were used instead of `inventory_scope()`. |

---

## 6. Identity of output (Done-when 4)

### 6.1 Live repository byte-identity check

1. **Before editing code** on `maint/wi-1112`, the builder captures a fresh before-run on the clean base tree:
   `before-strict.stdout`, `before-strict.stderr`, `before-strict.rc` from `.venv/Scripts/python.exe project-trajectory/scripts/check_trajectory.py --root . --strict`.
2. **After completing code edits (and BEFORE moving `WI-1112` to `complete/`**, so the WI count and warnings reflect the same registry state):
   - Remove `<git-common-dir>/kit-held-status-cache.json` and run `check_trajectory.py --root . --strict` **cold** -> capture `after-cold-strict.{stdout,stderr,rc}`.
   - Run `check_trajectory.py --root . --strict` **warm** -> capture `after-warm-strict.{stdout,stderr,rc}`.
   - Verify byte-for-byte identity (`read_bytes() ==` and SHA-256 comparison):
     - `after-cold-strict.stdout == before-strict.stdout` and `after-cold-strict.stderr == before-strict.stderr` and `rc == 0`
     - `after-warm-strict.stdout == before-strict.stdout` and `after-warm-strict.stderr == before-strict.stderr` and `rc == 0`
   - *(Note: if the builder's own branch commits add no `Loop-Session:` commits and leave `docs/work/` unchanged during this check, the live output matches byte-for-byte; additionally, verify cold == warm on the final close-out tree too.)*

### 6.2 Automated planted-history identity test

In `tests/test_loop_provenance.py::test_cold_and_warm_cli_runs_produce_byte_identical_output(tmp_path)`:
- On `_history(tmp_path)` (loop commits with held moves, released moves, non-loop moves, merged lane), run `check_trajectory.py --root <repo>` (and `--strict`) via subprocess **cold** (cache absent) and **warm** (cache present), asserting `warm.returncode == cold.returncode == 0`, `warm.stdout == cold.stdout`, and `warm.stderr == cold.stderr` byte-for-byte.

---

## 7. `LLR-249` and `TC-243` (and why no new IDs are minted)

### 7.1 Assessment

- `LLR-249` (Accepted, `DevStg-LLReqs`, under `SR-210`) currently says the trajectory check "visits every non-merge commit the checked-out history reaches ... once each" and judges each loop commit against its own policy file, leaving the exit code unchanged. While caching does not contradict that sentence, `LLR-249` currently omits the durable behavioural obligations introduced by S3 and `## Trust`: keeping per-commit advisories in a single untracked cache under the common git directory shared by linked worktrees, keying by commit id + first parent + judging-code/kit-version digest, atomic concurrent-safe updates, and failing open to fresh judgement on absent/unreadable/corrupt/mismatched/unwritable states without ever reporting unreachable commits.
- **No new LLR or TC row from `LLR 608–610` / `TC 724–726` is needed (see D6):**
  - The cache is part of `LLR-249`'s single held-status history walk under `SR-210`; splitting it into a second design row would divide one cohesive behaviour across two rows under the same SR.
  - Sharing `arch_inventory` within a single `check_trajectory.main()` run changes no observable behaviour, contract, or file state (only eliminating duplicate AST scans), so it requires no new requirement row (`LLR-042`, `LLR-049`, `LLR-067` continue to state the observable rules unchanged).
- **Authority / sitting note:** `docs/process.toml` sets `operator_accepts_through = "DevStg-Boundary"`, so `LLR-249` (`DevStg-LLReqs`) and `TC-243` (`DevStg-Tests`) sit above the operator hold. Per the kit's amendment workflow, the builder edits the prose of `LLR-249` and `TC-243` in `docs/requirements/low-level-requirements.toml` and `docs/test/test-cases.toml` **without** touching `status` or `docs/archive/last_accepted/`, so the amendment is cleanly routed to an adjudication sitting.

### 7.2 Proposed amended `LLR-249` `detail` (full text; zero code names)

> The shared authority package holds a pure dial comparison. The dial is read from a parsed policy's operator-acceptance setting in its authority table: a rung or DevStg-Below is taken as written, and an absent, wrong-typed, legacy or unrecognised value reads as the most-held rung, with no printed warning. The comparison holds a rung for an operator when the rung sits at or below the dial on the ladder, never under DevStg-Below, and always when the dial or the rung is not one it recognises. The off-spine and spine rung maps live beside the comparison, and the shared coordinator library re-exports those same tables rather than keeping a copy. A commit's status moves are listed between it and its first parent across the spine and off-spine registries, the needs file's needs and stakeholders each once although both tiers are read from the one file. The trajectory check visits every non-merge commit the checked-out history reaches, lane commits merged into it included, once each; a merge commit is skipped because its changes are those of the commits it merges, each visited on its own, and a root commit is diffed against the empty tree. For each commit carrying the loop trailer it judges the moves against the dial in that commit's own policy file; each hit is one advisory naming the commit, the row and the rung, and the advisories leave the trajectory check's exit code unchanged. Per-commit advisories are kept in a single untracked cache file under the common git directory shared by linked worktrees, keyed by the commit identifier, its first parent and a digest of the judging code and kit version. On a subsequent run with the same digest, a commit with a kept answer is read from the cache without re-judging its diff, while a new commit is judged once and added atomically without corrupting concurrent writers. An absent, unreadable, corrupt or partly written cache, an entry under another digest or another first parent, or a failed write falls back to judging afresh with identical advisories and exit code, and an unreachable commit stored in the cache is never reported.

### 7.3 Proposed amended `TC-243` `method` and `expected` (full text; zero code names)

- **`method`:**
  > Driven on a real git repository, in a module registered as slow, with a history of three trunk commits — a loop-trailer commit changing a status on a rung its own tree's dial holds, one changing a status on a released rung, and one changing a held status without the trailer — plus a merged lane whose inner trailer-carrying commit changes a held status. The first trunk commit and the lane commit are reported, each once, naming the commit, the row and the rung; the merge commit itself is not reported. A root commit is compared with the empty tree. Raising the dial in a later commit does not change the verdict on earlier commits. A commit whose policy file has no dial is judged as most-held and prints no legacy warning. The pure dial comparison is unit-tested on each rung. Cache behaviour is driven on planted git histories and linked worktrees: a cold run populates the untracked cache under the common git directory and produces byte-identical output to a warm run; the warm run re-judges no commit afresh and a new loop commit is judged once; a linked worktree reuses the shared cache; an absent, unreadable, corrupt or partly written cache, an entry under another digest or another first parent, a failed write, an unreachable cached commit and concurrent writers each produce the exact uncached advisories and exit code without corrupting the file; and changing a judging source file or the kit version moves the digest.
- **`expected`:**
  > Satisfies SR-210's acceptance: each trailer-carrying commit changing a held status reported naming commit, row and rung; released rungs and commits without the trailer produce nothing; the rung judged against that commit's own dial; and the shared per-commit cache reuses kept answers for unchanged commits under the same judging digest, shares them across linked worktrees, and falls back transparently to fresh judgement on every missing, unreadable, corrupt, mismatched, unwritable or concurrent state with byte-identical output and unchanged exit code.
- **`evidence`:** remains `tests/test_loop_provenance.py` (which already carries `Implements: TC-242, TC-243` and hosts all real-git cache and trust tests; fast in-process pins added to `tests/test_held_status.py` and `tests/test_trajectory_arch.py` run in the smoke tier without duplicating `Implements: TC-243` tags unless explicitly added to `Evidence`).

---

## 8. RESYNC entry, line-count ratchet, and complexity baseline

### 8.1 `project-trajectory/RESYNC_PACK.md` §3 entry

Append at the end of `## 3. What changed over time` (immediately before `## 4. Translation helper — concept renames`), anchored at the branch's trunk base SHA (`1148d0316`, verified by `scripts/check_resync.py`):

```markdown
### Trajectory history cache and once-per-run architecture inventory [since 1148d0316]

**What changed.** The trajectory validator (`scripts/check_trajectory.py`, via
`scripts/held_status.py`) now keeps per-commit held-status advisories in a
single untracked JSON cache file under the repository's common git directory
(`<git-common-dir>/kit-held-status-cache.json`, shared across linked worktrees).
Each entry is keyed by commit id, first parent and a SHA-256 digest of the
judging code and `docs/kit-version`, so any change to the judging logic or kit
version invalidates kept answers automatically. The cache is strictly an
optimization: it is never tracked, carries no authority, degrades transparently
to fresh judgement on absent, unreadable, corrupt, mismatched or unwritable
states without changing output or exit code, and may be deleted at any time
(the next run rebuilds it). Within a single `check_trajectory.py` run,
`arch_inputs.arch_inventory` is now computed once through a run-scoped context
(`inventory_scope`) rather than re-scanning every source module per rule;
external callers and tests keep fresh per-call scans.

**What to do.** Refresh `scripts/check_trajectory.py`, `scripts/held_status.py`,
`scripts/arch_inputs.py` and `scripts/trajectory_arch.py` together from the
target kit through §2's deviation review. Nothing else is required on re-sync:
no configuration change, no registry migration and no new tracked file. The
untracked cache file appears under `.git/` on the next trajectory check and may
be deleted at any time.
```

### 8.2 Line-count ratchet (`tests/test_module_size_ratchet.py`)

| Script | Current SLOC | Estimated after | Ratchet action |
|---|---:|---:|---|
| `check_trajectory.py` | `1,658` (exact baseline) | `~1,663–1,666` (+5–8 SLOC) | Re-stamp exact measured SLOC in `BASELINE["check_trajectory.py"]` with reviewed-bump comment naming `WI-1112` (cache engine lives in `held_status.py` and scope in `arch_inputs.py`; `check_trajectory.py` carries only `_judge_loop_commit`, the delegation call, and `with _trajectory_arch.inventory_scope():`). |
| `held_status.py` | `352` (unbaselined) | `~445` | Well below `THRESHOLD = 1000`; no baseline entry needed. |
| `arch_inputs.py` | `191` (unbaselined) | `~212` | Well below `THRESHOLD = 1000`; no baseline entry needed. |
| `trajectory_arch.py` | `191` (unbaselined) | `~193` | Well below `THRESHOLD = 1000`; no baseline entry needed. |

### 8.3 Complexity baseline (`docs/complexity-baseline` and `tests/test_complexity_ratchet.py`)

- `check_trajectory.py:main`: cognitive stays **`45`** (baseline `45`), McCabe C901 stays **`24`** (baseline `24`) — `with _trajectory_arch.inventory_scope():` adds `+0` to both. (The informational `sloc` column in `docs/complexity-baseline` may move `157 -> 158`; `check_complexity.py` compares cognitive only.)
- Every new/edited helper in `held_status.py`, `arch_inputs.py`, and `check_trajectory.py` stays well under cognitive `15` and McCabe C901 `10`, so **no complexity baseline entry is added or bumped**.

---

## 9. Builder's paired before-and-after measurement protocol

Because the planner's readings had light background load (~2 cores on Run 1), the builder produces the authoritative **paired** before-and-after measurement back-to-back on the same quiet box using the exact same commands and `typeperf "\Processor(_Total)\% Processor Time" -sc 3` gating (≤ 25%, up to three 60 s waits, strictly one run at a time, never in parallel):

1. **Before (on unmodified base tree before editing any script):**
   - Run `.venv/Scripts/python.exe project-trajectory/scripts/check_trajectory.py --root . --strict` **3 times** sequentially (wall s, tree CPU s, total processes, exit code, last line, `typeperf` sample); save Run 1 stdout/stderr/rc for byte-for-byte comparison.
   - Run `.venv/Scripts/python.exe project-trajectory/scripts/check.py --run-step trajectory` **1 time** sequentially (same metrics).
2. **After (on the built code, BEFORE moving the WI spec to `complete/`):**
   - **Cold `--strict` (3 runs):** delete `<git-common-dir>/kit-held-status-cache.json` immediately before **each** of the 3 runs; run `check_trajectory.py --root . --strict`; verify Run 1 stdout/stderr/rc are **byte-identical** to the before-run.
   - **Warm `--strict` (3 runs):** keeping the cache populated from Cold Run 3, run `check_trajectory.py --root . --strict` 3 times; verify Run 1 stdout/stderr/rc are **byte-identical** to the before-run.
   - **Hook `trajectory` step — Cold (1 run, delete cache first) and Warm (1 run, keep cache):** run `.venv/Scripts/python.exe project-trajectory/scripts/check.py --run-step trajectory` once cold and once warm.
3. Quote the complete paired before / after-cold / after-warm table (including every `typeperf` sample and the byte-identical check) in `WI-1112`'s `## Deliverable`.

---

## 10. Call sites, commit sequence, test plan, and close-out

### 10.1 All `check_trajectory.py` call sites (`## Trust` Consumers)

1. `project-trajectory/hooks/pre-commit:316` (wrapped by `.githooks/pre-commit:27`) -> `check.py --run-steps ...,trajectory,...` -> `check_trajectory.py` (plain, no `--strict`)
2. `project-trajectory/hooks/pre-commit:324` -> `check_trajectory.py --root "$REPO_ROOT" --staged || true` (early return before history walk and inventory)
3. `project-trajectory/scripts/check.py:585,605-606,863` -> `check_trajectory.py` (plain below `DevStg-Impl`, `--strict` at `DevStg-Impl+`)
4. `docs/stack.ini:1469` (`[run] smoke`, `[check-suites] smoke` via `project-trajectory/scripts/run_menu.py`) -> `check_trajectory.py --strict`
5. `docs/stack.ini:1473` (`[run] trajectory` via `run_menu.py`) -> `check_trajectory.py --strict`
6. `docs/stack.ini:1467` (`[run] iterate` via `scripts/check_iterate.py:610-618`, reading `[run] smoke` lints) -> `check_trajectory.py --strict`
7. Direct operator/prompt invocations (e.g., `scripts/coordinator/terra-spine-prompt.template.md:39`) -> `check_trajectory.py --strict`

### 10.2 Ordered commits on `maint/wi-1112` and tests per commit

1. **Commit 1 — Red tests + cache & inventory implementation + ratchet/RESYNC:**
   - First write the new tests in `tests/test_loop_provenance.py`, `tests/test_held_status.py`, and `tests/test_trajectory_arch.py` and confirm they fail red on the unmodified code.
   - Implement the cache engine in `project-trajectory/scripts/held_status.py`, the run-scoped `inventory_scope` in `project-trajectory/scripts/arch_inputs.py` and `project-trajectory/scripts/trajectory_arch.py`, and wire both into `project-trajectory/scripts/check_trajectory.py`.
   - Re-stamp `check_trajectory.py` in `tests/test_module_size_ratchet.py` and add the `project-trajectory/RESYNC_PACK.md` §3 entry anchored at `1148d0316`.
   - **Tests to run:**
     - `pytest -q tests/test_held_status.py tests/test_loop_provenance.py tests/test_trajectory_arch.py tests/test_trajectory.py`
     - `pytest -q tests/test_dogfood_sync.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_resync_pack.py tests/test_check_resync.py`
     - All remaining modules importing changed scripts: `pytest -q -n 6 tests/test_acceptance_record.py tests/test_adjudicate_act.py tests/test_bootstrap.py tests/test_component_headers.py tests/test_evidence_join.py tests/test_gen_components.py tests/test_held_status_git.py tests/test_if_owner_component.py tests/test_integrate_admission.py tests/test_llr_trace_cells.py tests/test_rule_sync.py tests/test_seam_import_forms.py tests/test_snapshot_readers.py tests/test_stage_event_detectors.py tests/test_text_then_act.py tests/test_trace_interfaces.py tests/test_trajectory_phase.py`
     - `python project-trajectory/scripts/check_complexity.py`, `python scripts/check_resync.py`, `ruff format --check`, `ruff check`.
   - Run the paired after-measurements and live byte-identity comparison (Section 9 & 6.1) right here, before moving the WI spec.
2. **Commit 2 — Spine text amendment (`LLR-249`, `TC-243`, owed to a sitting):**
   - Update `LLR-249` in `docs/requirements/low-level-requirements.toml` and `TC-243` in `docs/test/test-cases.toml` to the exact texts in Section 7 (leaving `status = "Accepted"` and `docs/archive/last_accepted/` untouched for the sitting).
   - **Checks:** `python project-trajectory/scripts/trace.py --strict`, `python project-trajectory/scripts/check_trajectory.py --strict`, `pytest -q tests/test_loop_provenance.py`.
3. **Commit 3 — Close-out:**
   - Fill `## Deliverable` in the WI spec (quoting the paired before/after-cold/after-warm table, byte-identity proof, cache path/digest summary, and sitting handoff for `LLR-249`/`TC-243`), tick every `## Done-when` checkbox, clear `specref` (R-F), and move the spec to `docs/archive/work/complete/WI-1112-trajectory-history-cache.md`.
   - Add session log fragment `docs/log.d/WI-1112-trajectory-history-cache.md` (including the reviewed `check_trajectory.py` SLOC re-stamp rationale).
   - Run full commit checks: `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py smoke` and verify every pre-commit hook step passes cleanly (remember: do not regenerate/commit `PROJECT_STATE.html` on a work branch).

---

## Decisions for the coordinator to confirm

- **D1 — Cache file location & name:** Put the single untracked cache file at `<git-common-dir>/kit-held-status-cache.json`, discovered via `git rev-parse --git-common-dir` resolved against `root` (so linked worktrees share one file and off-git runs degrade silently).
- **D2 — Bounded multi-digest JSON (`MAX_DIGESTS = 4`) vs single-digest file:** Keep up to 4 most-recently-used judging-code digests inside the single JSON file with read-merge-write + unique same-dir temp file + bounded-retry atomic `os.replace`, preventing worktrees on different judging-code revisions from thrashing each other while keeping lookup strictly exact-digest-only.
- **D3 — Digest inputs and shallow-clone parent key:** Compute `judging_digest` as SHA-256 over the LF-normalized bytes of the 11 verified judging modules plus `docs/kit-version` (or `(absent)`) and `CACHE_VERSION`, and key each commit entry by `<sha>:<first_parent>` using `%P` from `git log` so unshallowing a shallow clone invalidates boundary commits at zero extra git spawns.
- **D4 — Keep the single `git log` walk (no last-walked-tip shortcut):** Accept the measured `~0.13–0.16 s` `git log --no-merges -i --grep=Loop-Session:` walk on every run rather than adding tip-tracking state that breaks on branch switches, merges, and multi-worktree checkouts.
- **D5 — Code placement & run-scoped `arch_inventory`:** Place the cache engine in `held_status.py` (CMP-006, currently 352 SLOC; callback interface avoids importing `kitlib.provenance` / touching `IF-194` or `IF-196`), share `arch_inventory` via a `ContextVar`-backed `inventory_scope()` context manager in `arch_inputs.py` entered in `check_trajectory.main()` (+0 cognitive / +0 C901 complexity on `main`), and take the small reviewed SLOC re-stamp (~+5–8 SLOC) on `check_trajectory.py` in `tests/test_module_size_ratchet.py`.
- **D6 — Amend `LLR-249` and `TC-243`, mint no new IDs:** Amend `LLR-249` and `TC-243` with the code-name-free texts in Section 7 (owed to a sitting) and mint no row from `LLR 608–610` / `TC 724–726`.

## The coordinator's answers (2026-12-06)

The plan is by the Antigravity CLI planner (Gemini Neon at high effort, 28
minutes, its before-figures measured with a desktop game loading the box,
so indicative); the coordinator checked its git footprint (the plan alone:
no state change on the worktree, trunk or the remote, and nothing written
under the git directory) before answering. The operator's ruling in the
spec's S3 (the cache under the git directory) binds every answer.

- **D1: confirmed.** One untracked JSON file at
  `<git-common-dir>/kit-held-status-cache.json`; off-git, or when the
  directory cannot be found, the check runs uncached and silent.
- **D2: confirmed.** Up to four digests kept, exact-digest lookup only,
  read-merge-write through a unique same-directory temporary file and an
  atomic replace. A lost race costs re-judging, never a wrong answer.
- **D3: confirmed, with two conditions.**
  (a) **The digest list cannot rot silently:** a test derives the import
  closure, within the kit's scripts, of the modules the per-commit
  judgement runs, and fails when a module enters that closure without
  entering the digest list (and names it). The hand list stays; the test
  guards it.
  (b) **A judgement that met any failed read is never kept.** The plan's
  section 2.3 notes that an unreadable diff reads today as no moves, and
  proposes caching that verbatim. A kept answer from a failed read would
  make a transient fault permanent and hide that commit's advisory until
  the cache is deleted. So the per-commit judgement reports whether every
  git read it made succeeded, and only a clean judgement is written; a
  tainted one is printed as today and judged afresh next run. LLR-249's
  amended text states this clause, and a test drives it (an unreadable
  read on one commit: not kept; the next run re-judges it).
- **D4: confirmed.** No tip-tracking state; the one history listing stays.
- **D5: confirmed.** The cache engine in `held_status.py`, the inventory
  shared through a scope entered in the trajectory check's `main` (never a
  process-wide cache; a call outside the scope computes afresh, as today),
  the line-count re-stamp taken with its reason.
- **D6: confirmed, with D3(b)'s clause added** to LLR-249's text and its
  test named in TC-243. No new id. **Concurrent writers** are driven
  deterministically (an interleaving forced in the test, such as a write
  landing between another writer's read and replace), never by racing real
  threads or processes against a timer.

The paired before-and-after (section 9) is the authoritative measurement:
the builder takes both on the same box, back to back, each with a
`typeperf` sample, and quotes any load it could not avoid.
