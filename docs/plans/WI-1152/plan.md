# Plan: WI-1152 — the shipped duplicate finder supersedes the dupes census

- **Work item:** `WI-1152` (spec `docs/work/queued/WI-1152-duplicate-finder.md`)
- **Spec of record:** `docs/specs/modularity-port.md`, "WI-1152: the duplicate finder"
- **Critique record:** `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`
- **Branch:** `maint/wi-1152`, cut from `claude_online` at `a8c6e378c`
- **Ids:** LLR-709 to LLR-718 and TC-836 to TC-855 (the brief's ranges); no SR,
  IF or WI id.

This plan settles the choices the spec leaves to the builder and states them.
Everything the effort doc already states is the effort doc's; it is not
restated here.

## 1. Where the finder lives

One command, `project-trajectory/scripts/check_duplicates.py`, and one small
package beside it, `project-trajectory/scripts/duplicates/`, the shape the
dashboard's `rendering/` package already has: the command parses arguments
and prints; each module of the package owns one part.

| Module | Owns |
|---|---|
| `duplicates/units.py` | the unit record and the language-reader seam (`reader_for(path)`, `READERS`) |
| `duplicates/python_reader.py` | the Python reader: units, the identical key, the token stream, the behaviour features, local calls, the rule-scan blanking |
| `duplicates/join.py` | the exact weighted prefix-filtering join both the similar and behaviour modes use |
| `duplicates/modes.py` | the identical, similar and behaviour modes and the pair filters |
| `duplicates/declared.py` | reading the two TOML files: root shape, entry validation, problems |
| `duplicates/suppress.py` | applying the reviewed file: suppression, re-opening, growth, stale entries, emitted entries |
| `duplicates/rules.py` | the rule mode, the owner-glob finding and the code map |
| `duplicates/scope.py` | the tree walk, the test tag and `--changed-since` |
| `duplicates/report.py` | the text, JSON and Markdown renderings and the census comparison |

**The language seam (for WI-1153).** A reader is an object with
`family`, `extensions`, `read(path, text) -> [Unit]` and
`blank(text) -> text` (comments and docstrings blanked, line count kept).
`units.READERS` lists the readers; `reader_for(path)` picks one by extension,
and a file no reader claims is not read. Every mode works on `Unit` records
alone (the identical key, the token stream, the feature counts, the local
calls), and compares units only within one `family`, so WI-1153 adds a reader
and a line in `READERS` and touches no mode. Python's family is `python`,
extensions `.py` and `.pyw`, as the effort doc's table gives.

**Import layering.** The package imports the standard library and
`kitlib.config`/`kitlib.git` only; the command imports the package. `kitlib`
imports nothing of either, as its rule requires. Every module stays far under
the module-size threshold (1000 SLOC) and every function under the cognitive
complexity threshold (15), so neither ratchet takes an entry.

**The name.** `check_duplicates.py` joins the checker census
(`tests/test_checker_census.py`) in the census's place: the population stays
18, the count IF-144's notes give, so no interface row changes. The census's
old name `check_dupes.py` is a declared absence (D-7) and is not reused.

**It ships.** The title says shipped: the command and the package get
bootstrap `MAPPING` rows (parent SR-182), so an adopter runs it on its own
tree. The census step stays this repository's (`[step:dupes-census]` is in
`docs/stack.ini`, and `stack.ini.template` keeps its commented example).

## 2. The declared files

Both are TOML, optional and read from the repository root given by `--root`.
The kit's TOML carriers live under `docs/` (`docs/process.toml`,
`docs/decisions/*.toml`), so:

- **the rules file:** `docs/duplicates-rules.toml`
- **the reviewed file:** `docs/duplicates-reviewed.toml`

A missing file reads as empty and is named once as an absent optional input
(the checker protocol's absent-input part). A file that fails to parse, or
whose root shape is wrong, is one problem line and reads as empty. Each entry
is validated alone; a malformed one is one problem line and is skipped.

Rules file shape:

```toml
exclude = ["build/*"]            # optional; globs every mode skips

[[rule]]
id = "R-1"
concern = "reading the stack profile"
owner = ["project-trajectory/scripts/kitlib/config.py"]
allowed = [{ glob = "tests/*", reason = "fixtures write a profile" }]
scope = ["project-trajectory/scripts/*"]   # optional file-scope globs
fingerprints = ['configparser\.ConfigParser\(']
reason = "one home for the profile reader"
```

Reviewed file shape:

```toml
[[entry]]
id = "DUP-1"
mode = "identical"               # identical | similar | behavior
members = ["a.py::f", "b.py::g"]
reason = "two contracts on one body"
digests = { "a.py::f" = "0123456789abcdef", "b.py::g" = "fedcba9876543210" }
# or, for a confirmed fork:  fork = true   (and no digests)
```

Validation, each failure one problem line naming the entry: `id` a non-empty
string and unique; `mode` one of the three pair modes; `members` a list of two
or more distinct non-empty strings; `reason` a non-empty string; exactly one of
`digests` (a table whose keys are exactly the members and whose values are
strings) and `fork = true`. An entry with both, or neither, is malformed. A
rule finding is answered by an `allowed` glob in the rules file, not by a
reviewed entry, so `mode = "rule"` is malformed with that reason. Rules: `id`
and `concern` non-empty strings, `id` unique; `owner` a list of strings;
`allowed` a list of `{glob, reason}` tables with both non-empty; `scope` and
`fingerprints` lists of strings, each fingerprint a valid regular expression;
`reason` a non-empty string. Globs match the `/`-separated root-relative path
with `fnmatch` (`*` spans `/`), the convention the stack profile's step
`paths` already use.

## 3. Units, members and digests

- **The tree.** Positional paths (root-relative or absolute) when given, each
  of which must exist (else exit 2); otherwise the stack profile's
  `[paths] src` and `[paths] tests`, when declared; otherwise the root. The
  walk skips `__pycache__` and every directory whose name starts with `.`, and
  then the rules file's `exclude` globs.
- **A member** is named `<root-relative path>::<qualified name>`. A second
  definition of one qualified name in one file is suffixed `#2`, `#3`.
- **Code lines.** The distinct physical lines the body's statements occupy,
  read from the AST (every node's first and last line), the docstring
  excluded: a unit is compared only with at least 3.
- **The body digest** a reviewed entry pins: the first 16 hex characters of the
  SHA-256 of the unit's source text (from its `def` line to its last line,
  line endings normalized to `\n`). Any edit to the body, a comment included,
  changes it; a moved function whose text is unchanged keeps it.
- **A test unit** is one whose path has a `tests` or `test` directory part, or
  whose file name is `test_*.py`, `*_test.py` or `conftest.py`. A finding whose
  members are all test units is tagged `[test]` and listed last.

## 4. The modes, as built

- **identical:** the normalized AST of the parameters and the body (docstrings
  of the unit and of nested functions and classes dropped, annotations and
  type comments dropped, an annotated assignment read as a plain one) is
  dumped and hashed. Locals are renamed in order of first use, as the effort
  doc lists them; a name declared `global` or `nonlocal` is not a local. One
  finding per class of two or more units.
- **similar:** the token stream runs from the `def` keyword to the unit's end
  (decorators out, the docstring out, comments and layout out); a local name
  becomes `$v`, the unit's own name `$f`, a string `$s` and a number `$n`.
- **behaviour:** features are typed so two kinds never collide: `call:` the
  called name (`f` of `f()`, `attr` of `x.attr()`), `kw:` each keyword
  argument name passed, `param:` each own parameter name, `const:` each
  constant other than the docstring, `attr:` each attribute read. Counts are
  kept.
- **The join** (`join.py`) is one exact weighted-Jaccard self-join over
  `{feature: weight}` vectors, used by both modes (similar: each 5-token
  shingle weighted by its count, which is the multiset Jaccard; behaviour:
  each feature weighted by `log((n + 1) / df)` times its count). Features are
  ordered rarest first; a unit's prefix is the shortest leading part whose
  remaining weight is below `t` times its total less a relative epsilon, so a
  pair at or above `t` must share a feature in the first unit's prefix; the
  candidate's size must lie in `[t·|x|, |x|/t]` widened by the epsilon; every
  candidate is verified exactly and kept at `J ≥ t − ε`. No sampling.
- **Pair filters:** a pair a stricter mode reported (identical, then similar,
  then behaviour) is not repeated; a nested pair (one unit's qualified name
  extends the other's, same file) and a wrapper pair (one calls the other as
  `f()`, `self.f()` or `cls.f()`; a call through any other receiver, such as
  `json.load`, is not a call of a local `load`) are skipped.

## 5. Suppressions

An entry suppresses the finding of its mode whose member set equals the
entry's. A finding whose member set strictly contains an entry's (of the same
mode) is reported and names the entry it grew past. A digest entry whose
pinned digest differs from a member's current digest re-opens: the finding is
reported naming the entry and the changed member. A fork entry never re-opens.
Stale entries (matching no finding) are listed only on a full-tree run (no
positional path, no `--changed-since`) and only for the modes that ran; under
`--skip-tests` test findings are dropped after suppression, so an entry that
suppressed one is matched, not stale. `--emit-suppressions` prints a ready
`[[entry]]` for each open pair-mode finding, ids continuing after the file's
highest `DUP-<n>`, with its digests and a placeholder reason to replace.

## 6. Scope, output and exit codes

- `--changed-since REF`: the merge base of `REF` and `HEAD`, then
  `git diff --name-only -z --relative <base>` (committed, staged and unstaged
  changes against the working tree) and
  `git ls-files --others --exclude-standard -z` (untracked), both run in the
  root, so paths are relative to it even when it is a folder inside the
  repository. Read through `kitlib.git.git_paths` (NUL-separated, so non-ASCII
  names survive). A finding is kept when any member's file is in the set.
  An unresolvable ref, or a root git cannot read, is a usage error.
- `--format text|json|md` (default text); `--code-map` prints the ownership
  table (each rule: concern, owners, allowed, open overlaps) in that format
  in place of the findings report.
- `--mode` (repeatable; default all four) picks the modes.
- `--census` is the census: the identical mode over
  `<root>/project-trajectory/scripts`, every class counted (the reviewed file
  is not read: the census measures, it does not answer findings), as groups,
  redundant copies and redundant lines (each class's members after the first,
  in path and line order, by their `def`-to-end line spans, as the old
  census counted them), compared against `[dupes-census]` in
  `docs/stack.ini` with the old census's OK, WARN (above), re-stamp (below)
  and bare-reading (unstamped) lines, word for word but for the name.
- `--strict` is accepted and changes nothing: SR-182's acceptance names a
  strict run that still exits 0, and the step convention's command shape
  carries it. It is the one option the effort doc does not list; it adds no
  behaviour.
- **Exit codes:** every report exits 0. Exit 2 with nothing on stdout for an
  unresolvable `--changed-since`, a named path that does not exist, or an
  argument error.

## 7. The census switch and the re-stamp

- `[step:dupes-census]` keeps its name, stage, layer and paths and runs
  `check_duplicates.py --root . --census`; its `paths` name the new script and
  package in place of the old script, plus the two declared files.
- `check_dupes_census.py`, `tests/test_check_dupes_census.py`, its census and
  stack-profile cases, its complexity-baseline row and its mapping exclusion
  go; the declared-absences registry records both files.
- The stamp is re-stamped in its own commit, after the switch, with the
  reading on both sides and the reason: the identical mode renames locals,
  drops annotations and counts code lines, so it reads a different
  population.

## 8. The rows

- **LLR-195** (Accepted) is re-cut, text only: the census is the finder's
  identical mode over the kit's script tree, compared against the stamp,
  warn-only. Owed to a sitting. **SR-182 does not change.**
- **TC-190** (Accepted) names the retired test file as its evidence and
  describes the retired measure; its method and evidence follow the new
  census tests, text only, owed to the same sitting.
- **New design rows** (Drafted), parent SR-182 unless named: LLR-709 the
  units and the reader seam; LLR-710 identical; LLR-711 similar; LLR-712
  behaviour and the exact join; LLR-713 the pair filters; LLR-714 the reviewed
  file; LLR-715 the rule mode and the code map; LLR-716 the scope and the
  report (parent SR-216 for `--changed-since`, SR-182 for the rest). Their
  test cases (Drafted) from TC-836. `trace.py --bump-ids` records the marks.
- **RESYNC entry** for adopters: the census command changed, a new shipped
  command and package, two optional declared files.

## 9. Order of commits

1. this plan;
2. the finder, its tests (red first), the census switch, the retirement, the
   shipping rows, the RESYNC entry;
3. the re-stamp of `[dupes-census]`, alone, with the reason;
4. the rows (LLR-195 re-cut, TC-190 follow-up, the new rows and test cases,
   evidence regenerated, marks bumped);
5. the close-out (Deliverable, log fragment, spec moved).
