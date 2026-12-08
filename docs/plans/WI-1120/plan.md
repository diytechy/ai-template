# Plan: WI-1120 — The Landing Step Refuses Working-Tree Differences From the Staged Tree, Line Endings Included

- **Work item:** `WI-1120` (`docs/work/queued/WI-1120-landing-worktree-gap.md`, scope critique adopted in `docs/reviews/2026-12-07-scope-critiques/WI-1120.md`)
- **Branch / base:** `maint/wi-1120`, cut from `refactor_again` at `3fd239e26`
- **Plan mode:** `single` (settled `## Trust` and S1–S6)
- **Deliverables kept together (S1):**
  1. The landing step's pre-run and post-run working-tree comparison verifies every tracked entry against its staged checked-out form (bytes and line endings included), refusing unreadable tracked entries and leaving untracked files unrefused.
  2. Fix the eight positional boolean-literal call sites in `project-trajectory/scripts/kitlib/landing.py` so `check_readability.py` / `flag_axis.py` reports none new.

---

## 0. Architectural Delta & Decomposition

`DELTA: within CMP-007` — no new component, no sub-component cut, no new module, no new interface row (`IF-330`, `IF-331`, `IF-332`, `IF-315` unchanged), and zero new spine IDs minted (`LLR-615` and `TC-731` amended in place).

- **Mode classes (A2):** Unchanged. The landing run keeps its single lifecycle (`_preflight` -> `run_suite` -> `_red` / `_green` -> `write_record` -> `verify_record`). Only the working-tree equality predicate invoked in `_preflight` and `_green` widens.
- **Boundary value domains (A3, A6):** No boundary seam changes. Internally within `CMP-007`, `kitlib.landing.worktree_staged_diff(root)` returns a closed 3-field `NamedTuple`, `WorktreeDiff(differing, unreadable, error)`, whose `.ok` property holds iff all three fields are empty. `Verdict` in `kitlib/landing.py` keeps its exact `(ok, record, refusal)` shape.
- **Output-vs-input dependency table (A4):**

| Output | Depends on |
|---|---|
| Pre-run refusal (exit 1, no suite run, no record) | `read_landing_suite(root)`, `worktree_staged_diff(root)` (index stage entries, working-tree file bytes & symlink targets, `.gitattributes`, git `core.autocrlf`/`core.eol`, `git diff -z --name-only`), `staged_tree(root)`, `clear_record(root)`, `_stage_command(command, args.stage)` |
| Post-run refusal (exit 1, no record written; prior record cleared) | `run_suite` exit status and output (`skip_refusal`), `staged_tree(root) != before`, `worktree_staged_diff(root)` |
| Landing record write (`IF-330`) & `LANDING PASS` | Exit 0, no `SKIP` line, `after == before`, `worktree_staged_diff(root).ok`, `write_record` (`IF-315`) + `verify_record` |

- **A8 descent:** No new module or component is warranted (`kitlib/landing.py` is 426 raw lines / ~230 SLOC and stays ~330 SLOC after this change, well below `test_module_size_ratchet.py`'s 1,000-SLOC threshold; `landing_checks.py` is 486 raw lines and shrinks slightly as `_dirt` delegates to `kitlib.landing`). `kitlib/git.py` (`CMP-006`, shared kernel) is not widened because no second caller outside `CMP-007` asks for worktree-vs-staged checkout byte comparison (`PROCESS.md` §3, 0->A->B rule).

---

## 1. The Comparison Method (Decision D1)

### What the current code misses
In `project-trajectory/scripts/landing_checks.py`, `_dirt(root)` (lines 211–214) runs:

```python
def _dirt(root):
    return kgit.git_paths(root, ["diff", "--name-only"])
```

Both `_preflight` (line 296) and `_green` (line 335) call `_dirt(root)`. Because `git diff` runs git's clean filter (line-ending normalization under `.gitattributes`: `* text=auto eol=lf`, and `core.autocrlf = true` on Windows) before comparing working files to index blobs:
- A working copy with CRLF where `.gitattributes` declares LF (`* text=auto eol=lf`) normalizes back to LF during `git diff` and reads as unchanged.
- A working copy with LF where `.gitattributes` declares CRLF (`*.ps1 text eol=crlf`, `*.cmd text eol=crlf`) also reads as unchanged.
- A working copy with mixed LF/CRLF endings in a normalized text file reads as unchanged.
- When `git diff` fails, `_dirt` returns `None` and `_preflight` prints `"git cannot say"` without naming an unreadable file.

In this repository today (`3fd239e26`, 6,309 tracked regular files, 0 symlinks, 0 submodules; box `core.autocrlf = true`), `git ls-files --eol` shows:
- `6,268` files: `i/lf w/lf attr/text=auto eol=lf`
- `23` files: `i/lf w/lf attr/text eol=lf`
- `13` files (`*.ps1`, `*.cmd`, `*.bat`): `i/lf w/crlf attr/text eol=crlf`
- `5` files: `i/none w/none attr/text=auto eol=lf`

Notice those 13 `i/lf w/crlf` files: comparing raw working bytes directly against raw index blobs *without* checkout conversion would falsely refuse every clean checkout of this repository. The exact oracle is **the bytes git's checkout engine produces for each staged blob under the repository's attributes and checkout configuration**.

### Empirical upstream Git finding (why `git cat-file --batch --filters` is rejected)
Before comparing the four candidate methods, we probed `git cat-file --batch --filters` on real Git 2.49.0 (`D:/rt1120/probe_git.py`). When a filter changes byte length (such as `*.ps1 text eol=crlf` expanding `b"line1\nline2\n"` (12 bytes) to `b"line1\r\nline2\r\n"` (14 bytes)), Git writes the **unfiltered** blob size (`12`) in the batch header followed by the **14 filtered bytes** (`c0d0... blob 12\nline1\r\nline2\r\n\n`). The same unfiltered-size bug occurs with `-Z`. Because binary files may contain `\n` or `\x00`, the stream cannot be reliably framed when any file undergoes size-changing conversion. `git cat-file --batch --filters` is therefore unsuitable.

### Comparison of four methods (correctness + measured cost)
All correctness probes and read-only benchmarks were run with `.venv/Scripts/python.exe` against scratch repositories and this worktree's 6,309 tracked files (118.1 MiB) using `D:/rt1120/probe_all_methods.py` and `D:/rt1120/deep_probes.py` (Git 2.49.0.windows.1, Windows with `core.autocrlf = true`).

| Method | How it compares | Correctness over `## Trust` & git states | Measured cost over 6,309 tracked files (118.1 MiB) | Verdict |
|---|---|---|---|---|
| **Method A: `git diff` + `git ls-files --eol`** | Runs `git diff -z --name-only` plus `git ls-files -z --eol` and compares `w/<eol>` against an expected EOL inferred from `attr/...` and `core.autocrlf`. | **FAILS two real git states** (verified in `probe_all_methods.py`): (1) **False refusal** on a legacy `i/crlf` blob under `* text=auto eol=lf` (git's own `checkout-index` keeps CRLF, whereas the heuristic sees `eol=lf` and refuses a clean checkout); (2) **False pass** on `ident` (`$Id$`), `working-tree-encoding`, and custom smudge `filter=...` (bytes differ from checkout while EOL matches). Also duplicates git's attribute/config precedence table in Python. | **1.32 – 1.34 s** (1,322 ms / 1,339 ms on worktree) | **Reject** (incorrect on real git attributes) |
| **Method B: Full `git checkout-index --prefix=<tmp>/ -a` + byte compare** | Checks out every staged entry into a temp directory (`checkout-index` never updates `.git/index` when `--prefix` is set), then compares every working file byte for byte against the temp copy, plus `git diff -z --name-only`. | **100% exact** across every Trust input state, symlink, submodule, binary, `text=auto`, `ident`, `working-tree-encoding`, and smudge filter. | **52.3 s** (52,327 ms warm on local clone; writes, reads, and deletes 6,309 files / 118.1 MiB on NTFS per pass -> **~105 s** across pre-run + post-run, plus 118+ MiB temp disk space) | **Reject** (unnecessary disk write churn & 50x slower than Method C) |
| **Method C (Recommended): Hybrid raw-blob hash + selective `git checkout-index --prefix=<tmp>/ -z --stdin`** | 1. `git ls-files -z --stage` (index entries: mode, oid, stage, path). 2. Read each regular working file (`100644`/`100755`) in 64 KiB chunks, checking symlink typechange, recording `FileNotFoundError` as differing and other `OSError` as unreadable, and computing its raw git blob SHA-1/SHA-256 in Python. 3. `git diff -z --name-only` (catches POSIX filemode changes, dirty/moved submodules, intent-to-add, typechanges — preserving S2). 4. `git config --list -z` + `git check-attr -z --stdin text eol filter ident working-tree-encoding` for remaining regular files; mark a path for `checkout-index` **iff** `raw_oid != staged_oid` **OR** `_might_convert(...)` is true (or it is a `120000` symlink). 5. If that set is non-empty, run **one** `git checkout-index --prefix=<tmp>/ -z --stdin` into a `TemporaryDirectory` and compare only those files byte for byte (and symlinks via `os.readlink` / raw bytes). | **100% exact** across every Trust input state and every probed git state (see proof of soundness below). Zero custom EOL re-implementation: git's own `checkout-index` is the sole oracle whenever conversion might apply or raw bytes differ. | **0.95 – 1.16 s warm** (measured on worktree: `diff` 45 ms + `ls-files --stage` 30 ms + `check-attr` 81 ms + Python read+SHA-1 of 6,309 files 684 ms + `checkout-index` of the 13 CRLF files 129–152 ms; full Method C on warm clone: **1,076 ms**). Cold NTFS cache: **38.0 s** pre-run + **~1.0 s** warm post-run (**~2.0%** cold / **~0.10%** warm of a 33-minute / 1,980 s landing run). | **Adopt (D1)** |
| **Method D: Run the landing suite on an export of the staged tree** | Export the staged tree with `git checkout-index --prefix=<tmp>/ -a` and run the suite there. | **Fails spec and suite needs:** an export lacks `.git` (breaks tests reading `HEAD`, `SQUASH_MSG`, `git log`, hooks), lacks `.venv`/`node_modules` and untracked fixtures (explicitly preserved by `## Trust`), and does not refuse a dirty worktree before running or catch a suite that edits the working tree. | ~52 s copy + 118+ MiB disk + broken suite | **Reject** |

### Soundness proof of Method C's fast path (`_might_convert`)
Method C skips `checkout-index` for a regular file **only** when BOTH:
1. `raw_oid == staged_oid` (the working copy is byte-for-byte identical to the staged blob), AND
2. `_might_convert(attr, core_autocrlf, core_eol)` is `False`.

A conservative `True` never causes a wrong answer — it merely asks `git checkout-index` to produce the exact expected bytes. Soundness therefore requires only that `_might_convert` never returns `False` when Git's `convert_to_working_tree` (`convert.c`) can emit bytes different from the index blob.

We empirically verified on Git 2.49.0 (`D:/rt1120/deep_probes.py`) that:
- Git's checkout engine **never converts CRLF -> LF** (`text eol=lf`, `text=auto eol=lf`, `eol=lf`, and `text` with `core.eol=lf` all check out a staged CRLF blob verbatim as CRLF). Checkout CRLF conversion occurs **only** when Git's effective output EOL is CRLF.
- `-text` (`text: unset`) overrides `eol=crlf` (`*.a -text eol=crlf` and `*.b eol=crlf -text` both stay unconverted, while bare `*.c eol=crlf` converts LF -> CRLF).
- The complete set of Git checkout transformations in `convert.c` is: `filter`, `ident`, `working-tree-encoding`, and LF->CRLF output conversion.

Therefore `_might_convert` is:

```python
def _might_convert(attr, autocrlf, core_eol):
    if attr.get("filter", "unspecified") not in ("unspecified", "unset"):
        return True
    if attr.get("ident") == "set":
        return True
    if attr.get("working-tree-encoding", "unspecified") not in ("unspecified", "unset"):
        return True
    text_val = attr.get("text", "unspecified")
    eol_val = attr.get("eol", "unspecified")
    if text_val == "unset":
        return False
    if eol_val == "crlf":
        return True
    native_crlf = core_eol == "crlf" or (
        core_eol in ("", "native") and os.name == "nt"
    )
    if text_val in ("set", "auto") and eol_val in ("unspecified", "unset"):
        return native_crlf or autocrlf == "true"
    if text_val == "unspecified" and eol_val == "unspecified":
        return autocrlf == "true"
    return False
```

### Behaviour across every input state & adopter environment
- **CRLF where LF is declared (`* text=auto eol=lf`):** `raw_oid != staged_oid` -> enters `checkout-index` -> expected is LF, working copy is CRLF -> **refused naming the file**.
- **LF where CRLF is declared (`*.ps1 text eol=crlf`):** `_might_convert` is `True` -> enters `checkout-index` -> expected is CRLF, working copy is LF -> **refused naming the file**.
- **Mixed line endings (e.g. `line1\nline2\r\n`):** `raw_oid != staged_oid` (and/or `_might_convert` is `True`) -> enters `checkout-index` -> working bytes != expected -> **refused naming the file**.
- **Binary or non-converted file (`binary` / `-text`, or NUL bytes under `text=auto`):** `_might_convert` is `False`; clean matches `raw_oid == staged_oid` directly, any byte change (including `\r\n` <-> `\n` in a binary-attributed file with no NUL bytes) has `raw_oid != staged_oid` -> confirmed byte-for-byte via `checkout-index` -> **refused naming the file**.
- **Legacy `i/crlf` blob under `* text=auto eol=lf`:** clean checkout keeps CRLF (`raw_oid == staged_oid`, `_might_convert` is `False`) -> **passes**; editing it to LF gives `raw_oid != staged_oid` -> `checkout-index` emits CRLF -> **refused**.
- **Symlink (`120000`):** always checked via `checkout-index`. If either working entry or checked-out entry is an OS symlink (`is_symlink()` — uses `lstat`, so dangling symlinks never raise `FileNotFoundError`), both must be symlinks with equal `os.readlink(...)`; when `core.symlinks = false` (default on Windows without Developer Mode), neither is an OS symlink and both regular files are compared byte for byte.
- **Submodule (`160000`):** checked by `git diff -z --name-only` (verified in `deep_probes.py`: clean submodule -> empty; modified file inside submodule -> `sub`; moved submodule HEAD -> `sub`).
- **Unmerged index entry (`stage != 0`):** added directly to `differing` naming the path.
- **Unstaged `.gitattributes` edit:** `.gitattributes` itself is a tracked file whose working bytes differ from its staged blob -> caught and refused naming `.gitattributes`.
- **Unreadable file / failed git comparison:** see §4 below.
- **Adopter on Linux or macOS with no line-ending conversion (`core.autocrlf = false`, no `.gitattributes` or LF-only `.gitattributes`):** `_might_convert` is `False` for every file; on a clean checkout, every tracked file passes `raw_oid == staged_oid` in Python directly, so **`git checkout-index` is never invoked and zero temp files are created** (~0.5–0.8 s for 6,309 files). If the adopter's `.gitattributes` declares `*.ps1 text eol=crlf` on Linux/macOS, `eol=crlf` applies on Linux/macOS too and `_might_convert` routes only those `*.ps1` files through `checkout-index`, matching what git checks out there.
- **Worst-case Windows adopter (`core.autocrlf = true`, no `.gitattributes`):** `_might_convert` is `True` for text files, so `checkout-index -z --stdin` runs once in one subprocess (~52 s on a 6,309-file NTFS repo, ~2.6% of a 33-minute landing run; proportionally milliseconds on smaller repos).
- **All git plumbing is NUL-delimited (`-z`):** `ls-files -z --stage`, `diff -z --name-only`, `config --list -z`, `check-attr -z --stdin`, `checkout-index --prefix=... -z --stdin`. Paths with spaces, quotes, newlines, or non-ASCII bytes are handled losslessly via `surrogateescape` and rendered for display with `backslashreplace` (`_display_path`). No `core.quotePath` corruption.

---

## 2. One Home for the Comparison (Decision D2)

### Home: `project-trajectory/scripts/kitlib/landing.py` (CMP-007)
Place `WorktreeDiff` and `worktree_staged_diff(root)` in `project-trajectory/scripts/kitlib/landing.py`, directly beside `staged_tree(root)` (line 205), with `Implements: SR-252, LLR-615`.

**Why `kitlib/landing.py` rather than `kitlib/git.py`:**
1. `staged_tree(root)` already lives in `kitlib/landing.py`, not `kitlib/git.py`.
2. `kitlib/git.py` is on the `CMP-006` shared-kernel list; `PROCESS.md` §3 (0->A->B) keeps shared-kernel surface minimal until a second caller exists. Here `landing_checks.py` (`CMP-007`) is the sole consumer (`integrate.py` invokes `landing_checks.py` as a subprocess and inherits the check with zero changes).
3. `WI-1120` S1 explicitly pairs the comparison with the eight readability call sites in `kitlib/landing.py` ("a readability fix in the module (1) changes"), and `tests/test_landing_checks.py` already imports `from kitlib import landing as kl`, giving direct unit-test access.
4. Adds zero new cross-component imports, zero new interface rows, and leaves `kitlib/git.py` untouched.

### Helper decomposition inside `kitlib/landing.py` (keeping complexity <= 10 per function, 0 flag functions, 0 positional booleans)
- `WorktreeDiff(NamedTuple)`: fields `differing: tuple`, `unreadable: tuple`, `error: str = ""`, property `ok`.
- `_display_path(path)`: `path.encode("utf-8", "surrogateescape").decode("utf-8", "backslashreplace")`.
- `_git_run(root, args, stdin=None)`: runs `subprocess.run(["git", "-C", str(root), *args], input=stdin, capture_output=True)`, returning `(returncode, stdout_bytes, stderr_str)` (catching `OSError`/`ValueError` as `(None, b"", str(exc))`). Preserves exact git stderr naming any failing object or path.
- `_checkout_config(root)`: parses `git config --list -z` for `core.autocrlf` (valueless key -> `"true"`) and `core.eol` (last value wins); fails closed on non-zero exit.
- `_check_attrs(root, paths)`: batches `git check-attr -z --stdin text eol filter ident working-tree-encoding`; fails closed on non-zero exit.
- `_might_convert(attr, autocrlf, core_eol)`: pure predicate above.
- `_blob_oid_of_file(path, oid_len)`: opens `path` binary, uses `os.fstat` size + 64 KiB chunk reads into `hashlib.sha256` (`oid_len == 64`) or `hashlib.sha1` (`oid_len == 40`), raises `OSError` if bytes read != `st_size`. Takes `oid_len: int`, not a bool flag.
- `_files_equal(left, right)`: compares two files binary in 64 KiB chunks.
- `_compare_checked_out(root, regular_paths, symlinks, differing, unreadable)`: runs one `git checkout-index --prefix=<tmp>/ -z --stdin` inside `tempfile.TemporaryDirectory(prefix="kit-landing-check-")`, compares regular files with `_files_equal` and symlinks with `is_symlink()`/`os.readlink()` (falling back to `_files_equal` when neither is a symlink, i.e. `core.symlinks = false`). Returns git error string on non-zero exit.
- `worktree_staged_diff(root)`: orchestrates steps 1–6 in order (index stage read -> working-file readability & raw blob OID -> `git diff -z --name-only` preserving any already-found `unreadable` names even if `git diff` exits nonzero on POSIX -> config & attrs -> selective checkout compare) and returns `WorktreeDiff`.

### How both landing checks call it (`project-trajectory/scripts/landing_checks.py`)
Replace `_dirt(root)` (lines 211–214) with a single helper `_worktree_check(root)` (or call `klanding.worktree_staged_diff(root)` directly) and one message formatter `_describe_drift(drift)`:
- **Pre-run (`_preflight`, lines 296–305):** calls `drift = klanding.worktree_staged_diff(root)`. If `not drift.ok`, returns `(suite, None, _preflight_drift_refusal(drift))` — refusing before `staged_tree`, `clear_record`, or `run_suite`.
- **Post-run (`_green`, lines 335–343):** runs `after = klanding.staged_tree(root)` and `drift = klanding.worktree_staged_diff(root)`. If `after != before or not drift.ok`, prints `_escape_count(root)` and returns `_refuse(_postrun_drift_refusal(before, after, drift))` — writing no record.

---

## 3. Refusal Wording and Record Behaviour (Decision D3)

### Exact wording
Let `_drift_parts(drift)` format each non-empty component so no failure is ever hidden when multiple occur at once:
- If `drift.differing`: `"bytes differ from the staged tree's, line endings included ({})".format(", ".join(drift.differing))`
- If `drift.unreadable`: `"cannot be read or compared ({})".format(", ".join(drift.unreadable))`
- If `drift.error`: `"git cannot compare the worktree against the staged tree ({})".format(drift.error)`

Joined with `"; "`:
- **Pre-run (`_preflight`):**
  - When `drift.differing` or `drift.unreadable`:
    `"the worktree holds tracked files whose {}: stage or normalize the landing tree first"` — e.g.:
    - differing: `landing: REFUSED - the worktree holds tracked files whose bytes differ from the staged tree's, line endings included (notes.txt): stage or normalize the landing tree first`
    - unreadable: `landing: REFUSED - the worktree holds tracked files that cannot be read or compared (notes.txt): fix or remove the blockage first` (when both differing and unreadable occur, join both clauses: `"the worktree holds tracked files: bytes differ from the staged tree's, line endings included (...); cannot be read or compared (...): stage or normalize the landing tree first"`)
  - When only `drift.error`:
    `landing: REFUSED - git cannot compare the worktree against the staged tree (<error>)`
- **Post-run (`_green`):**
  - Preserves the `"the suite moved the tree it ran on (...): no landing record"` frame already pinned by `tests/test_landing_checks.py:404`:
    - when `drift.ok` (only `after != before`, e.g. suite staged a change): `"the suite moved the tree it ran on (staged {} -> {}; worktree changes none): no landing record"`
    - when `not drift.ok`: `"the suite moved the tree it ran on (staged {} -> {}; {}): no landing record".format(before, after, "; ".join(_drift_parts(drift)))`

**Existing test impact:** Only one assertion in the entire repository matches the old pre-run phrasing: `tests/test_landing_checks.py:415` (`assert "tracked changes the index does not (notes.txt)" in capsys.readouterr().err`). Update it to assert `"bytes differ from the staged tree's, line endings included (notes.txt)"` and `not _record(repo).exists()`.

### Landing record on refusal
- **Pre-run refusal:** `_preflight` returns before `run_suite` and never calls `write_record`. No landing record is written.
- **Post-run refusal:** `_preflight` already ran `clear_record(root)` before `run_suite`, and `_green` returns `_refuse(...)` before `write_record`. No landing record is written, and any earlier green record is gone.

---

## 4. Untracked Files and Unreadable Files

- **Untracked files (not refused):** Unchanged from today, per `## Trust`. Neither `git ls-files -z --stage` nor `git diff -z --name-only` lists untracked files. An untracked file (LF, CRLF, binary, or gitignored) present before the run or created by the suite during the run is never read, compared, or refused.
- **Files git cannot read or compare (refused, naming the file):** Fail closed before and after the run:
  1. **Unreadable working file** (`OSError` other than `FileNotFoundError` — e.g. `PermissionError`, `IsADirectoryError` when a directory replaces a tracked file, or size changing mid-read): caught in Step 2 (before `git diff` runs, so a POSIX `git diff` failure cannot swallow the filename!) and reported in `drift.unreadable`, naming the file.
  2. **Deleted tracked file** (`FileNotFoundError`): reported in `drift.differing`, naming the file.
  3. **Git failure or unreadable staged blob** (non-zero exit from `ls-files`, `diff`, `config`, `check-attr`, or `checkout-index`, e.g. missing/corrupt blob object or unreadable index/config): reported in `drift.error` carrying git's trimmed stderr (which names the failing path/object when git reports one), never read as unchanged.

---

## 5. The Eight Boolean-Literal Call Sites in `kitlib/landing.py` (Decision D4)

Verified by running `.venv/Scripts/python.exe project-trajectory/scripts/flag_axis.py --root .`:

```
flag_axis: project-trajectory/scripts/kitlib/landing.py - 0 flag function(s); 8 boolean-literal call site(s):
  line 288 Verdict, line 290 Verdict, line 298 Verdict, line 305 Verdict,
  line 311 Verdict, line 315 Verdict, line 322 Verdict, line 329 Verdict
flag_axis: WARN - project-trajectory/scripts/kitlib/landing.py above its stamped reading:
  boolean-literal call sites 0 -> 8 (+8)
```

All eight sites sit in `verify_record` (`project-trajectory/scripts/kitlib/landing.py`, lines 288–329):

| # | Line | Current call | Fix (keyword arguments, D4) |
|---|---|---|---|
| 1 | 288 | `Verdict(False, refusal="git cannot name the landing record's path")` | `Verdict(ok=False, refusal="git cannot name the landing record's path")` |
| 2 | 290 | `Verdict(False, refusal="no landing record at {}: ...".format(path))` | `Verdict(ok=False, refusal="no landing record at {}: ...".format(path))` |
| 3 | 298 | `Verdict(False, refusal="the landing record at {} is unreadable ({})".format(path, exc))` | `Verdict(ok=False, refusal="the landing record at {} is unreadable ({})".format(path, exc))` |
| 4 | 305 | `Verdict(False, refusal="the landing record at {} is malformed ({})".format(path, exc))` | `Verdict(ok=False, refusal="the landing record at {} is malformed ({})".format(path, exc))` |
| 5 | 311 | `Verdict(False, refusal="the landing record at {} is malformed: {}".format(path, why))` | `Verdict(ok=False, refusal="the landing record at {} is malformed: {}".format(path, why))` |
| 6 | 315 | `Verdict(False, refusal="the landing record at {} is not green (exit status {})".format(path, data["exit_status"]))` | `Verdict(ok=False, refusal="the landing record at {} is not green (exit status {})".format(path, data["exit_status"]))` |
| 7 | 322 | `Verdict(False, refusal="the landing record at {} names tree {}, ...".format(path, data["tree"], tree))` | `Verdict(ok=False, refusal="the landing record at {} names tree {}, ...".format(path, data["tree"], tree))` |
| 8 | 329 | `Verdict(True, data)` | `Verdict(ok=True, record=data)` |

**Why keyword arguments (over helpers/constants):** `flag_axis.py` (lines 12–18, 121–125) counts only positional boolean literals in `node.args` and deliberately excludes keyword arguments because the parameter name documents the value at the call site. Switching all eight calls to `ok=False` / `ok=True, record=data` keeps `Verdict`'s signature and callers untouched, drops `kitlib/landing.py` from `8` to `0`, and leaves `docs/flag-axis-baseline` untouched (its stamped reading for `kitlib/landing.py` is already `0`). All new code in `kitlib/landing.py` and `landing_checks.py` introduces zero flag functions and zero positional boolean-literal call sites, so `check_readability.py --root .` reports none new.

---

## 6. Spine Rows and `RESYNC_PACK.md` Entry (Decision D5)

### Why `SR-252` is NOT amended
`SR-252` (`docs/requirements/system-requirements.toml`, lines 2047–2060) already requires the harness to *"run the landing suite a project declares once on the staged landing tree before the landing commit, recording a passing run against that tree's identity"* and its acceptance criteria already state *"a red, interrupted or moved-tree landing run leaves no landing record"*. Defining what makes a working tree match or differ from the staged tree (byte-for-byte against each staged entry's checked-out form under declared file attributes and checkout settings, line endings included, failing closed on unreadable tracked entries, ignoring untracked files) is the design-level realization of *"on the staged landing tree"*. `LLR-615`'s tightened clause neither exceeds nor contradicts `SR-252`. Leaving `SR-252` untouched also avoids conflict with `WI-1122`, which is amending `SR-252` concurrently.

### Sitting status & voiding note
On branch base `3fd239e26`, `LLR-615` and `TC-731` are `status = "Drafted"`. Both were accepted by the thirty-second sitting (`WI-1121`) waiting parent-first on `SR-252`. **Amending `LLR-615` and `TC-731` voids WI-1121's ACCEPT of their prior text** (`HANDOFF.md` §9: take a flip only from the latest verdict that judged the row's current text). Therefore:
- WI-1120 edits prose cells only — it never flips `status` and never writes `docs/archive/last_accepted/`.
- WI-1120's Deliverable explicitly lists `LLR-615` and `TC-731` as owed to the next adjudication sitting (as first acceptances if still `Drafted` at landing, or as text-only amendments to `Accepted` rows if WI-1122's sitting already took their prior flips before WI-1120 merges), and notes that WI-1121's prior ACCEPT of `LLR-615` and `TC-731` is voided by these amendments.
- No new rows are minted from `LLR 624–626` or `TC 744–746`: `LLR-615` already owns the pre-run and post-run working-tree comparison, so splitting the byte-level definition out would divide one obligation across two rows.

### Verification against the three row rules
Both proposed rows below were validated in-memory (`D:/rt1120/check_rows.py`) against this repository's own `trace_text` (`no_code_findings`, `no_code_tokens`, `provenance_findings`, `form_findings` with `Status="Accepted"`, `ears_advisories`) and `absolute_terms.absolute_advisories`: **0 findings across all 7 checks**.
- **Rule 1 (No code names):** Zero `.py` filenames, modules, functions, symbols, CLI flags, git subcommands, config keys, or test names in any cell.
- **Rule 2 (One obligation per row, every clause tested):** Every clause of `LLR-615` (pre-run & post-run comparison of regular files byte-for-byte against staged checked-out bytes, binary/non-converted files, symlinks, submodules, unreadable entries, untracked files not refused, plus all existing tier/stage/skip/record clauses) maps 1-to-1 to a case in `TC-731`.
- **Rule 3 (Child within parent):** `LLR-615` stays strictly within `SR-252`'s *"once on the staged landing tree"* obligation; `TC-731` verifies `LLR-615` and `SR-252` only.

### Full amended text of `LLR-615` (`docs/requirements/low-level-requirements.toml`)

```toml
[design.LLR-615]
sr_refs = ["SR-252"]
title = "The landing step runs the declared suite once on the staged tree and records only a green run on a tree that did not move"
detail = "Before anything runs, the landing step compares each tracked entry in the working tree against its staged checked-out form under the repository's declared file attributes and checkout settings (regular files byte for byte against their staged blob's checked-out bytes, binary or non-converted files byte for byte, symbolic links and submodules against their staged targets, and untracked files not refused): it refuses without a record, naming the file, when a tracked entry's working form differs from its staged checked-out form by content or by line endings alone, or when a tracked entry cannot be read or compared. It reads the staged tree's identity, deletes the worktree's landing record, and runs the declared suite once in the working tree, a tier placeholder in its line standing for the tier the route names or the full tier when none is named, and a stage placeholder standing for the stage the work item pins its checks to, given as the gate's stage argument, or for nothing when none is pinned, every other part of the line run as declared, streaming its output; a pinned stage the line has no placeholder for refuses the run before the suite starts, naming the pin and the line, and writes no record. On a nonzero exit, or when interrupted, it writes no record and refuses. On exit zero it refuses without a record a run whose output reports a skipped step, by the one reading of those lines the merge slot's full gate refuses too, and it reads the staged tree and runs the same working-tree comparison again, refusing without a record and naming the file or cause when the staged tree moved or a tracked entry's working form differs from its staged checked-out form, by content or by line endings alone, or when a tracked entry cannot be read or compared; otherwise it writes, all at once, an untracked record in the worktree's own version-control directory carrying the work item, the staged tree's identity, the suite, the run's last output line as its summary, exit status zero, the escape log's location and the time, and prints the pass and the landing commit's trailer line, the tree's identity, the suite and the summary, read from the record it wrote."
rationale = "A default version-control comparison normalizes line endings before comparing, so a working copy whose line endings alone differ from its staged blob's checked-out form would let the suite run on bytes the recorded tree does not hold; comparing working entries against their staged checked-out form before and after the run keeps the record honest for the tree it names, and refusing a tracked entry that cannot be read or compared fails closed while leaving untracked fixture files outside the staged tree unrefused. Deleting the record before the run means a red, killed or unfinished run can never leave an earlier green record behind. Keeping the record under the version-control directory leaves the working tree clean and gives each parallel worktree its own."
test_refs = "TC-731"
status = "Drafted"
phase = 6
constrains = ["IF-330", "IF-315"]
```

### Full amended text of `TC-731` (`docs/test/test-cases.toml`)

```toml
[test.TC-731]
verifies = ["SR-252", "LLR-615"]
level = "Integration"
method = "On a squash landing staged in a real repository with explicit file attributes, run the landing step with a clean tree both under attribute-driven line-ending conversion and with no line-ending conversion; with an untracked file present before the run and created during the run; with a passing suite whose line names the tier, unnamed and named; with a line taking the stage, unpinned and pinned to a stage above the derived one, and a line with no place for a pin; with a line taking the stage beside a quoted argument holding repeated spaces, unpinned and pinned; with failing suites, one naming its failing test and one naming none, after an earlier green record was written; with a run killed mid-suite; with a passing suite whose output reports a skipped step, and the merge slot's full gate over the same report; with suites that stage an edit, that leave an unstaged content edit, that leave a line-ending-only edit on a tracked file, and that leave a tracked file unreadable; before the run, with a tracked content edit, with a line-ending-only mismatch (carriage-return line-feed where line-feed is declared, line-feed where carriage-return line-feed is declared, and mixed line endings), with a binary or non-converted file clean and differing by line-ending bytes, with a symbolic link clean and differing, with a submodule clean and dirty, with an unreadable tracked file, and when the version-control comparison itself fails; and with a record write whose final replace fails."
tier = "Smoke"
expected = "Satisfies SR-252 through LLR-615: the clean runs with and without line-ending conversion and the runs with an untracked file pass, writing one untracked record carrying the work item, the staged tree, the suite, the summary line, exit status zero, the escape log's location and the time, and printing the suite's output, the pass and the trailer line the record gives, the suite having run at the full tier unless another was named; the unpinned run's suite receives no stage and the pinned run's its stage, while the line with no place for the pin refuses before its suite runs and leaves no record; the quoted argument reaches the suite byte for byte, the line changing only at the placeholder; each failing run, the killed run, the suite reporting a skipped step and each tree-moving, content-editing, line-ending-changing or file-blocking suite leave no record and refuse, naming the file where one differs or cannot be read, and the full gate over the skipped step refuses too; the earlier green record is gone; before the run, each content mismatch, each line-ending-only mismatch, the altered binary file, the altered symbolic link, the dirty submodule, the unreadable tracked file and the failed version-control comparison each refuse before the suite runs, naming the file or cause and writing no record, while the clean binary file, clean symbolic link and clean submodule pass; and the failed write leaves no record."
automated = "Yes"
status = "Drafted"
phase = 6
evidence = "<regenerated by trace.py --regen-evidence from tests/test_landing_checks.py Implements: TC-731>"
```

### Full `RESYNC_PACK.md` entry (added under `## 3. What changed over time`, before `## 5. Promotion`)
Anchor `[since <base>]` at `default_base(.)` (currently `3fd239e26`; update if rebased onto a newer trunk commit before merge so `scripts/check_resync.py` passes):

```markdown
### The landing step refuses working-tree byte and line-ending differences from the staged tree [since 3fd239e26]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Before running the declared landing suite, and again after it exits zero, `scripts/landing_checks.py` now compares every tracked entry in the working tree against its staged checked-out form via `scripts/kitlib/landing.py` (`worktree_staged_diff`), under the repository's `.gitattributes` and git checkout configuration (`core.autocrlf`, `core.eol`, `filter`, `ident`, `working-tree-encoding`). Previously, the step used `git diff --name-only`, which normalizes line endings before comparing and could pass a working copy whose bytes differed from its staged blob's checked-out form by line endings alone. Regular files are compared byte for byte against their staged blob's checked-out bytes (binary and `-text` files byte for byte), symbolic links and submodules against their staged targets, unreadable tracked files and failed version-control comparisons refuse naming the file or cause, and untracked files remain unrefused. No landing record is written on any refusal. `scripts/kitlib/landing.py` also replaces eight positional boolean literals in `verify_record` with keyword arguments (readability only; no interface change).

**Forced migrations: none.** No configuration file (`docs/process.toml`, `docs/stack.ini`) changes. On Windows with `core.autocrlf = true` and `.gitattributes` declaring `* text=auto eol=lf`, a file written with CRLF in the working tree while staged as LF will now be refused before the landing suite runs (normalize the working copy — e.g. `git checkout -- <path>` or rewrite with LF — and re-run the landing step).

**What to do.** Overwrite the two kit-owned scripts.

**Kit-owned files — overwrite:** `scripts/landing_checks.py`, `scripts/kitlib/landing.py`.

**Project-owned files — edit:** none.
```

---

## 7. `## Trust` Input-State -> Test Matrix (Red-First & Portable Fixtures, Decision D6)

### Portable fixture rule (identical with or without `core.autocrlf`)
Every new test in `tests/test_landing_checks.py` creates its own scratch git repository via a small helper `_attr_repo(tmp_path, *, autocrlf="true", attrs=...)` that:
1. Explicitly sets `git config core.autocrlf <autocrlf>` (and `core.eol native` / `core.symlinks false` where specified) inside the scratch repo so the host machine's global `~/.gitconfig` or `/etc/gitconfig` never changes test outcomes on Windows, Linux, or macOS.
2. Commits an explicit `.gitattributes` (default: `* text=auto eol=lf\n*.ps1 text eol=crlf\n*.bin binary\n`, or omitted for the no-conversion test).
3. Writes fixture bytes exclusively with `Path.write_bytes(...)` (never `write_text` without `newline`), and after staging/committing re-checks out tracked files cleanly (`git checkout -- .`) before planting any mismatch.

All new tests carry `"""Implements: TC-731"""` in `tests/test_landing_checks.py`.

| # | `## Trust` / brief input state | Test function in `tests/test_landing_checks.py` | Red on current code? | One-line breakage target proving the test bites |
|---|---|---|---|---|
| 1 | Clean tree with attribute-driven conversion (`autocrlf=true` & `autocrlf=false`; LF text + CRLF `.ps1` + binary `.bin`) | `test_clean_tree_passes_under_attribute_conversion_with_or_without_autocrlf` (parametrized `autocrlf in ("true", "false")`) | Green (regression pin; proves no false refusal on the 13 `*.ps1`/`*.cmd` CRLF files) | Flip `_files_equal` comparison (`!=` -> `==`) or remove `_might_convert` CRLF branch -> clean tree fails |
| 2 | Clean tree with no line-ending conversion (Linux/macOS adopter: `autocrlf=false`, no `.gitattributes`, holding both LF-staged and CRLF-staged files) | `test_clean_tree_with_no_line_ending_conversion_passes` | Green (regression pin; also asserts `_compare_checked_out` is not called on the fast path) | Force `_might_convert` to reject CRLF blobs or invert `raw_oid != oid` -> fails |
| 3 | Pre-run: CRLF where LF is declared (`notes.txt` staged LF under `* text=auto eol=lf`, disk rewritten `\r\n`, tested for `autocrlf="true"` and `"false"`) | `test_line_ending_only_mismatch_refuses_before_the_run` (parametrized: `crlf-in-lf`, `lf-in-crlf`, `mixed-in-lf`) | **YES — RED** (`git diff --name-only` returns `[]` and suite runs!) | Bypass raw-OID check (`raw_oid != oid` removed) -> `crlf-in-lf` & `mixed-in-lf` pass wrongly |
| 4 | Pre-run: LF where CRLF is declared (`script.ps1` staged LF under `*.ps1 text eol=crlf`, disk rewritten `\n`) | same parametrized test (`lf-in-crlf`) | **YES — RED** (`git diff --name-only` returns `[]` and suite runs!) | Drop `eol_val == "crlf"` from `_might_convert` -> `lf-in-crlf` passes wrongly |
| 5 | Pre-run: mixed line endings (`notes.txt` staged LF, disk rewritten `b"a\nb\r\n"`) | same parametrized test (`mixed-in-lf`) | **YES — RED** (`git diff --name-only` returns `[]` and suite runs!) | Drop raw-OID mismatch check -> `mixed-in-lf` passes wrongly |
| 6 | Pre-run: content difference | existing `test_tracked_changes_the_index_does_not_hold_refuse_before_the_run` (updated for new refusal wording + `not _record(repo).exists()`) | Green (existing) | Skip `differing` check in `_preflight` -> suite runs wrongly |
| 7 | Post-run: suite leaves line-ending-only change on a tracked file (`LANDING_MODE="dirty-eol"` rewrites `notes.txt` to CRLF; `"dirty-eol-crlf"` rewrites `script.ps1` to LF), after an earlier green record was planted | `test_a_suite_leaving_line_ending_only_changes_refuses_with_no_record` (parametrized `dirty-eol`, `dirty-eol-crlf`) | **YES — RED** (exits 0 and writes a green record!) | Call old `git diff --name-only` in `_green` instead of `worktree_staged_diff` -> exits 0 and writes record |
| 8 | Post-run: suite stages edit or leaves unstaged content edit | existing `test_a_suite_that_moves_the_tree_refuses_and_writes_no_record` (`mode` in `stage`, `dirty`; also assert filename `notes.txt` in stderr for `dirty`) | Green (existing) | Drop `not drift.ok` in `_green` -> `dirty` writes record |
| 9 | Binary / non-converted file (`*.bin binary` with no NUL bytes): clean CRLF passes; altered `\r\n` -> `\n` refuses naming `data.bin` | `test_binary_file_is_compared_byte_for_byte` | Green on altered (`git diff` catches `-text`), pins clean binary + byte-level check | Treat `text == "unset"` as skipped in `worktree_staged_diff` -> altered binary passes |
| 10 | Legacy `i/crlf` blob under `* text=auto eol=lf` (clean checkout keeps CRLF -> passes; rewriting to LF -> refuses) | `test_legacy_crlf_blob_under_text_auto_matches_git_checkout` | **YES — RED** on the LF-rewrite arm (and proves no false refusal on clean checkout, unlike Method A) | Substitute Method A heuristic -> clean arm fails; skip `raw_oid != oid` -> LF-rewrite arm fails |
| 11 | Symlink (`120000`, `core.symlinks=false` on all OSes; plus `core.symlinks=true` on non-Windows): clean (including dangling target) passes; altered target refuses naming `link` | `test_symlink_clean_passes_and_altered_refuses` | Green on altered, pins symlink handling + dangling-symlink safety | Skip `mode == b"120000"` in `worktree_staged_diff` -> altered symlink (when `diff` bypassed) or dangling symlink breaks |
| 12 | Submodule (`160000`): clean submodule passes; dirty submodule worktree or moved HEAD refuses naming `sub` | `test_submodule_clean_passes_and_dirty_refuses` | Green (pins `git diff` integration for `160000`) | Drop `git diff -z --name-only` call -> dirty submodule passes wrongly |
| 13 | Unreadable tracked file — before AND after the run (D6): (a) directory replacing `notes.txt` (real FS, all OSes) pre-run & post-run (`LANDING_MODE="block-file"`); (b) `PermissionError` reading `notes.txt` via `monkeypatch` on `_blob_oid_of_file` (all OSes) pre-run & post-run, plus real `chmod 0o000` when `os.name == "posix" and os.geteuid() != 0` | `test_unreadable_tracked_file_refuses_naming_it_before_and_after_the_run` | **YES — RED** (on current code, `PermissionError` on a stat-clean file is unseen, or a failing `git diff` prints `"git cannot say"` without naming `notes.txt`) | Ignore `OSError` in Step 2 -> unreadable file passes wrongly |
| 14 | Git itself cannot read or compare (missing staged blob during `checkout-index` on a converting file, and failing `git ls-files` / `git diff`) | `test_git_comparison_failure_refuses_fail_closed` | **YES — RED** on missing-blob `checkout-index` failure (current `git diff` exited 0 on stat-clean missing blob!) | Return `WorktreeDiff((), ())` on non-zero git exit -> passes wrongly |
| 15 | Untracked file (CRLF untracked file present before run, and untracked CRLF file written by suite during run): NOT refused | `test_untracked_files_are_not_refused_before_or_after_the_run` | Green (pins untracked ruling) | Include `ls-files --others` -> untracked file wrongly refused |

---

## 8. Commit Plan, Whole-Tree Tests, Close-Out, and Landing

### Commit sequence (each commit green under `run_menu.py iterate` and `scripts/check_resync.py`)

1. **Commit 1 — Readability fix in `project-trajectory/scripts/kitlib/landing.py` (behaviour-preserving):**
   - Change the 8 positional boolean literals in `verify_record` (lines 288–329) to `Verdict(ok=False, ...)` / `Verdict(ok=True, record=data)`.
   - Add an accurate initial `RESYNC_PACK.md` entry anchored at `default_base(.)` (`3fd239e26`) so `scripts/check_resync.py` passes on Commit 1.
   - Run: `tests/test_landing_checks.py`, `flag_axis.py --root .` (confirm `kitlib/landing.py` drops from `8` to `0` and `flag_axis: OK` or no landing warning), `check_readability.py --root .`, and `run_menu.py iterate`.

2. **Commit 2 — Worktree-vs-staged-tree byte comparison + `## Trust` tests + final `RESYNC_PACK.md` entry:**
   - **Red-first capture (before editing code, recorded in `docs/plans/WI-1120/record.md`):** add the new tests in `tests/test_landing_checks.py` and run `.venv/Scripts/python.exe -m pytest -q tests/test_landing_checks.py` against the unmodified `landing_checks.py` / `kitlib/landing.py` to capture the exact red failures for items 3, 4, 5, 7, 10, 13, 14 above.
   - Implement `WorktreeDiff` and `worktree_staged_diff` (with helpers) in `project-trajectory/scripts/kitlib/landing.py`; wire `_preflight` and `_green` in `project-trajectory/scripts/landing_checks.py` with the §3 refusal wording; update the one assertion at `tests/test_landing_checks.py:415`.
   - Replace Commit 1's `RESYNC_PACK.md` entry with the complete §6 entry (same `[since <base>]` anchor).
   - **One-line breakage proofs (recorded in `docs/plans/WI-1120/record.md`):** verify each `## Trust` test turns red on a targeted one-line breakage (and revert each breakage).
   - Run: `tests/test_landing_checks.py`, `tests/test_integrate_station.py`, `flag_axis.py --root .`, `check_readability.py --root .`, and `run_menu.py iterate`.

3. **Commit 3 — Spine row amendments (`LLR-615`, `TC-731`, text only):**
   - Update `LLR-615` (`detail`, `rationale`) in `docs/requirements/low-level-requirements.toml` and `TC-731` (`method`, `expected`) in `docs/test/test-cases.toml` verbatim per §6; regenerate `TC-731`'s `evidence` cell via `trace.py --regen-evidence` (never touch `status` or `docs/archive/last_accepted/`).
   - Run: `trace.py --strict`, `check_trajectory.py --strict`, `tests/test_no_code_row_text.py`, `run_menu.py iterate`.

4. **Commit 4 — Build record & whole-tree verification (`docs/plans/WI-1120/record.md`):**
   - Run the whole-tree tests at the tip:
     - `tests/test_landing_checks.py`
     - `tests/test_integrate_station.py`
     - `tests/test_dogfood_sync.py`
     - `tests/test_import_layers.py`
     - `tests/test_module_size_ratchet.py`
     - `tests/test_complexity_ratchet.py`
     - `tests/test_resync_pack.py`
     - `tests/test_smoke_budget.py` (confirm smoke membership stays within `max-tests = 4315`, if `[smoke-budget]` is still live; no re-stamp expected, ~15 tests added against ~94 headroom)
     - `tests/test_no_code_row_text.py`
   - Run the strict checks:
     - `python project-trajectory/scripts/trace.py --strict`
     - `python project-trajectory/scripts/check_trajectory.py --strict`
     - `python project-trajectory/scripts/check_docs.py --root . --stale`
     - `python scripts/check_resync.py`
     - `python project-trajectory/scripts/check_readability.py --root .`
     - `python project-trajectory/scripts/flag_axis.py --root .`
   - Check LF line endings on every changed file (`git ls-files --eol` -> `w/lf` for all LF-declared files, including `docs/plans/WI-1120/plan.md` and `docs/plans/WI-1120/record.md`).
   - Write `docs/plans/WI-1120/record.md` with: red-first captures, one-line breakage table, readability output (`0` new call sites), whole-tree test results, Done-when item-by-item accounting, and the explicit list of rows owed to the next sitting (`LLR-615`, `TC-731`, noting WI-1121's prior ACCEPT is voided).

### Close-out and landing
- After independent review passes, land `maint/wi-1120` onto trunk (`git merge --squash maint/wi-1120`, regenerate views with `trunk_step.py --root . --regen`, verify `git ls-files --eol` shows no CRLF working copy on LF-declared files).
- **This row's own landing runs the changed `landing_checks.py`:** `python project-trajectory/scripts/landing_checks.py --work-item WI-1120 --tip maint/wi-1120`, then `python project-trajectory/scripts/landing_checks.py --verify`, and commit with the `Landing-Checks:` trailer printed by `--verify`.
- Queue `LLR-615` and `TC-731` for the next adjudication sitting (never flipping them from WI-1121's prior verdict).

---

## 9. Decisions for the Coordinator

- **D1 — Comparison method:** Adopt **Method C** (hybrid `git ls-files -z --stage` + Python chunked raw-blob SHA-1/SHA-256 + `git diff -z --name-only` + `git config --list -z` / `git check-attr -z --stdin` + selective `git checkout-index --prefix=<tmp>/ -z --stdin` only when `raw_oid != staged_oid`, `_might_convert` holds, or entry is a symlink; ~1.0 s warm on 6,309 files, 100% exact against Git's checkout engine), rejecting `ls-files --eol` (Method A, false-refuses legacy `i/crlf` and false-passes `ident`/`filter`/`working-tree-encoding`), full `checkout-index -a` (Method B, 52.3 s warm per check / ~105 s pre+post), `cat-file --batch --filters` (upstream Git 2.49.0 size-header framing bug), and suite-on-export (Method D).
- **D2 — One home:** Place `WorktreeDiff` and `worktree_staged_diff(root)` in `project-trajectory/scripts/kitlib/landing.py` (`CMP-007`, beside `staged_tree`), called by both `_preflight` and `_green` in `landing_checks.py`, leaving `kitlib/git.py` (`CMP-006`) untouched.
- **D3 — Refusal wording:** Update pre-run refusal wording to name the file(s) and state `"bytes differ from the staged tree's, line endings included (...)"` (and separately name unreadable tracked files or git comparison failures), mirror the same details inside the post-run `"the suite moved the tree it ran on (...): no landing record"` message, and update the single existing test assertion (`tests/test_landing_checks.py:415`).
- **D4 — Eight boolean-literal call sites:** Fix all eight `Verdict(...)` calls in `kitlib/landing.py`'s `verify_record` (lines 288–329) using keyword arguments (`Verdict(ok=False, refusal=...)` and `Verdict(ok=True, record=data)`), keeping `Verdict`'s signature unchanged and dropping `kitlib/landing.py`'s flag-axis count from 8 to 0.
- **D5 — Spine rows & sitting impact:** Amend `LLR-615` and `TC-731` in place (mint zero new rows from LLR 624–626 / TC 744–746), leave `SR-252` untouched, and record in WI-1120's Deliverable that amending `LLR-615` and `TC-731` voids WI-1121's ACCEPT of their prior text so both go to the next sitting.
- **D6 — Portable unreadable-file coverage:** Drive the unreadable-tracked-file Trust state portably across Windows, Linux, and macOS via (a) a real filesystem blockage (tracked file replaced by a directory, pre-run and post-run), (b) an injected `PermissionError` on the working-file read seam (pre-run and post-run; plus real `chmod 0o000` on non-root POSIX), and (c) a real missing-blob / failing-git comparison refusal.

## The coordinator's answers (2026-12-07)

- **D1: Method C, confirmed,** with one condition. Its fast path rests on a
  claim about git's checkout (the "might convert" decision: when git can
  emit bytes that differ from the staged blob). Every branch of that
  decision gets a test that builds a scratch repository with the attribute
  or configuration in question, runs git's own checkout of the staged
  entry, and asserts the decision agrees with what git produced; so a git
  version that converts where the decision says it does not fails a test
  rather than passing a landing. Where the decision is unsure, it answers
  "might convert" (git decides), as the plan says.
- **D2: confirmed.** The helper's home is the landing module, beside the
  staged-tree reader. Watch the module-size and complexity ratchets: if the
  module would cross its cap, split the comparison into a sibling module in
  the same component, with the reason in the record, rather than raising a
  baseline.
- **D3: confirmed.** The pre-run and post-run refusals name each differing
  file (cut to a readable count with the total, if many) and say the bytes
  differ from the staged tree's, line endings included; an unreadable file
  or a failed git comparison is named as such; no record is written.
- **D4: confirmed.** Keyword arguments at the eight call sites; the
  readability step reports none new.
- **D5: confirmed,** with the timing stated. LLR-615 and TC-731 are
  amended, text only, under the three row rules; SR-252 untouched. Their
  status at the merge decides how the next sitting sees them: if the
  thirty-third sitting has accepted SR-252 and its act flipped them by then,
  they are amendments owed; if not, they are first acceptances again. The
  coordinator decides which when merging; the Deliverable lists both rows as
  owed to the next sitting either way.
- **D6: confirmed.** Skip the real permission case where it cannot bite
  (running as root, or on Windows), with the reason in the skip.

**Building beside you:** WI-1113's builder in `D:/ai-template-wt-wi1113`
and WI-1122's branch in `D:/ai-template-wt-wi1122` (under review). Neither
touches the landing module or its tests. Do not merge trunk into your
branch; the coordinator merges.

**Write every file with LF line endings** and check with
`git ls-files --eol <path>` before each commit. This row's own subject is
that check, so its branch must pass it.

Ids for the build: none expected (LLR 624 to 626 and TC 744 to 746 held
for a row the build finds it needs; stop and ask before minting).
