# Plan: WI-1157 — cognitive complexity for PowerShell

- **Work item:** `WI-1157` (spec `docs/work/queued/WI-1157-ps-cognitive-complexity.md`)
- **Spec of record:** `docs/specs/modularity-port.md`, "WI-1157: cognitive
  complexity for PowerShell"
- **Critique record:** `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`
- **Operator ruling, 2026-12-12** (Peter, in the session that briefed this
  build): "Ideally it checks powershell files. Why would it fail if no ps
  files are found? Why not just skip as not applicable?" It replaces the
  spec's gating and re-stamp lines for PowerShell not read (section 4).
- **Branch:** `maint/wi-1157`, cut from `1a8763869` (WI-1153's reader on it)
- **Ids:** LLR 646 to 670 and 680 to 700, TC 768 to 790 and 800 to 820,
  IF 339 to 360, SR 256 to 260 (the brief's ranges).
- **Planner:** written by the builder.

This plan settles the choices the spec leaves to the builder. What the effort
doc states is the effort doc's and is not restated.

## 1. Where the metrics are computed

`duplicates/ps_helper.ps1` already parses every listed file once. Each
function record it writes gains three fields, computed over the same parse:

| Field | Meaning |
|---|---|
| `top` | no enclosing function or class method: the function gets a census row |
| `cognitive` | its cognitive complexity, nested functions and script blocks scored into it |
| `sloc` | the lines of its extent that hold a token other than a comment, a newline, a line continuation or the end of input |

No second `pwsh` process runs. The reader's cache is keyed on the helper's
digest, so the changed helper invalidates every cached result once, and the
complexity census and the duplicate finder then share one cache.
`ps_reader` gains `read_results(root, rels)` (the cache-then-one-run step
`prepare` did) and `not_read(rel, results, failed)`, the one statement of
when a file is not read and why; the reader's `prepare` and `read` call them.

## 2. The scoring rules (in the helper)

Over every node under the function (the function itself excluded):

- `if`: 1 plus nesting, plus 1 for each `elseif` and 1 for an `else`;
- `for`, `foreach`, `while`, `do`/`while`, `do`/`until`, each `catch`,
  `trap`, the ternary and `switch`: 1 plus nesting (a whole `switch` once,
  whatever its case count);
- `-and`, `-or`, `-xor`: 1 for each run of one operator (a binary expression
  whose parent is not a binary expression with the same operator), so a
  parenthesis starts a new run, as in the Python census;
- nesting is the count of enclosing structures whose nested part holds the
  node: the clause bodies and `else` of an `if`, a loop's body, a `switch`'s
  clause bodies and `default`, a `catch` or `trap` body, a ternary's two arms,
  and every script block and nested function (which take the nesting
  increment and no base increment). A condition is not nested.

**`switch` takes the nesting increment.** The effort doc's list puts
`switch` with `elseif` and `else` as a flat +1; SonarSource's rules (which the
spec names) and the Python census (`_h_match`, 1 plus nesting) both charge it
nesting. Both readings score a top-level `switch` 1, which is what the
Done-when pins. This build follows Sonar and the Python census and corrects the
effort doc's line; recorded as `docs/decisions/maint-wi-1157.toml#D-001`.

Not scored (as the spec's S7 and the effort doc's enumeration leave them out):
pipeline chain operators `&&` and `||`, labelled `break` and `continue`, and
recursion.

## 3. The census (in `check_complexity.py`)

- `POWERSHELL_INCLUDE` holds `.ps1` and `.psm1` under
  `project-trajectory/scripts/` and `tests/`, the Python census's surface.
  The command's default include is `DEFAULT_INCLUDE` plus it;
  `DEFAULT_INCLUDE` stays Python, so `flag_axis.py`, which parses its files
  as Python, keeps its surface. An `--include` glob matching a `.ps1` or
  `.psm1` file reads it as PowerShell.
- `census(root, includes, unread=None)`: files ending `.ps1`/`.psm1` are read
  through `ps_reader` in one pass; each top-level function is a row
  `(path, name, cognitive, sloc)`; a file's distinct top-level function names
  (case-blind) are its public symbols. Each file not read is appended to
  `unread` as `(path, why)` when the caller passes a list.
- The repository's own `scripts/dev-setup.ps1` sits outside that surface, as
  `scripts/*.py` does.

## 4. PowerShell not read (the operator's ruling)

`pwsh` absent, `pwsh` failing, or a file failing to parse:

- every mode prints one notice per file not read,
  `check_complexity: NOTICE - <path>: PowerShell not read (<why>); its rows are
  not measured`;
- **reporting:** the notice, the rest of the census as usual;
- **gating** (warn and enforce): the notice; the stamped rows of the unread
  files are left out of the comparison, every measured row is compared as
  before, and nothing about the unread files fails the run;
- **re-stamp:** the stamped rows of the unread files are carried over exactly
  (score, SLOC and reason), the measured rows re-stamped;
- an unstamped repository: the notice and the bare census;
- a repository with no PowerShell file: no notice, no change.

## 5. Tests (test first; each scoring rule and each mode broken by one line, the red line quoted in the Deliverable)

`tests/test_check_complexity_ps.py`:

- scoring, through real `pwsh` (skipping with "pwsh not installed" where it
  is absent): a ten-case `switch` scores 1; each of `if`, the loops, `catch`,
  `trap`, the ternary and `switch` scores 1 plus nesting; `elseif` and `else`
  are flat; logical runs; script blocks and nested functions nest, and a
  nested function has no row; `try` and `finally` are free; SLOC leaves out
  comments, comment-based help and blank lines;
- the census, parametrized over the stub and real `pwsh`: rows, SLOC and
  public symbols; re-stamp then enforce passes and a growth fails;
- not read (stub or `pwsh` hidden): each mode as section 4, and a tree with no
  PowerShell prints no notice.

`tests/fake_pwsh.py` (the test-only stub) gains the three fields: `top` by
extent nesting, `sloc` from its tokens, and `cognitive` from a
`# cognitive: N` comment in the function (the stub is not a parser), so the
Python side's census and modes are tested without `pwsh`.

## 6. Rows

- LLR-206 (Accepted) re-cut, text only, to name PowerShell beside Python and
  the not-read ruling; owed to a sitting.
- IF-188 (Drafted) gains the PowerShell rows and the not-read list in its
  answer; its notes name the reader it consumes.
- New Drafted rows: an LLR for the helper's metrics and scoring rules, an LLR
  for the census's PowerShell rows and the not-read modes; a TC for each.
- `docs/dependencies.md`'s `pwsh` row: "a notice, not a failure" for the
  complexity census.
- `docs/complexity-baseline` re-stamped with the PowerShell rows over the
  threshold, with a reason; the RESYNC entry anchored `[since 1a8763869]`.
