+++
id = "WI-1152"
title = "A shipped duplicate finder (identical, similar, behaviour and rule modes, digest-pinned suppressions) supersedes the dupes census"
workstream = "process"
sr_refs = ["SR-182", "SR-216"]
needs = []
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1152`, cut from `claude_online` at
`a8c6e378c`, from the single plan `docs/plans/WI-1152/plan.md`, with the
commit hooks on. No status moved to Accepted, no snapshot was taken, no sitting
was run and there is no decisions record. The spec of record was
`docs/specs/modularity-port.md`, "WI-1152: the duplicate finder" (the specref
is cleared at close, as a terminal work item's is).

Reviewed by an independent Claude Opus session only (cloud: no agy/Codex); a cross-family review is still owed before this merges to refactor_again.

**Commits.**

- `7d693a089`: the plan.
- `483c6f72d`: the finder (`project-trajectory/scripts/check_duplicates.py` and
  `scripts/duplicates/`), its tests (red first: 30 failed on the missing
  module), the census switch, the retirement of `check_dupes_census.py` and
  its tests, the shipping rows, the RESYNC entry, the rows and test cases with
  evidence regenerated and the marks raised, and the regenerated views.
- `bba6f8d86`: the `[dupes-census]` re-stamp, alone, with its reason.
- `415629778`: this close-out, the build record, the log fragment, the
  spec's move and the regenerated views.
- `338b63c72`: `ruff format` over the finder and its tests, alone (ruff was
  not installed at the build; the hook's format step now runs).
- `2a103595d`: review round 1's ten fixes, their tests and the amended rows.
- The commit after it: review round 1's record, here, in the log fragment and
  in the build record.

**What shipped.** One command, `check_duplicates.py`, and one package beside
it, `duplicates/` (units, readers, python_reader, join, modes, declared,
suppress, rules, scope, report), stdlib only. The modes are identical,
similar, behaviour and rule; the declared files are
`docs/duplicates-rules.toml` and `docs/duplicates-reviewed.toml`, both
optional; the options are `--mode`, `--changed-since`, `--skip-tests`,
`--format text|json|md`, `--code-map`, `--emit-suppressions`, `--census` and
`--strict` (accepted, changes nothing). Every report exits 0; an unresolvable
`--changed-since` ref, a named path that does not exist or an argument error
exits 2 with nothing on stdout. Each module is under the module-size
threshold (the largest, `python_reader.py`, is 473 lines after review round
1), every function under the cognitive-complexity threshold (`check_complexity: OK - 164 row(s)
over 15, unchanged from baseline.`), and the package imports only the stdlib
and `kitlib`, so neither ratchet takes an entry.

**The language seam (for WI-1153).** A reader is a `units.Reader` with
`family`, `extensions`, `read(path, text) -> [Unit]`, `blank(text) -> text`
and `is_test(path)` (a default it may extend; review round 1);
`duplicates/readers.py` lists the readers and `reader_for(path)` picks one by
extension. `units.py` states what a reader fills in a unit's `calls` and
`is_method`, and that the rules file's `exclude` must cover a vendored tree.
Every mode works on `Unit` records alone and compares within one family, so a
new language is one reader and one line in `READERS`.

**Done-when 1 (the modes).** Proved by `tests/test_check_duplicates.py`
(TC-836 to TC-840): renamed locals, docstrings and annotations still match,
and a mapping pattern's `**rest` capture is a renamed local; a 6-way behaviour
clone gives 15 pairs; `json.load` makes no local `load` a wrapper; nested and
wrapper (`f()`, `self.f()`) pairs are skipped; a looser mode never repeats a
stricter mode's pair; the exact join returns the pairs a comparison of every
pair returns.

**Done-when 2 (suppressions).** `tests/test_check_duplicates_declared.py`
(TC-841): an emitted entry suppresses and a body edit re-opens it, naming the
entry and the member; a fork entry never re-opens; both marks or neither is
one problem naming the entry and the mark; a grown group names the entry; a
stale entry is listed on a full-tree run only; malformed files and entries
are problems, never raised; `--skip-tests` drops test findings after
suppression, so the entry stays matched.

**Done-when 3 (`--changed-since`).** TC-843 and TC-844: a non-ASCII untracked
path and a changed tracked file under a root inside the repository are read
relative to that root; committed, staged and unstaged changes each count; an
unresolvable ref exits 2 with no report.

**Done-when 4 (rules and code map).** TC-842: fingerprints in comments and
docstrings are ignored; a full-tree run reports an owner glob matching no
file; `--code-map` renders each concern's owners and open overlaps, as text
and as JSON.

**Done-when 5 (the census).** `[step:dupes-census]` runs
`check_duplicates.py --root . --census`; `tests/test_check_duplicates_census.py`
(TC-190) keeps the retired census's above, below, unchanged, unstamped and
no-tree cases, warn-only under `--strict`. `check_dupes_census.py` and
`tests/test_check_dupes_census.py` are deleted and recorded in
`docs/declared-absences`; its complexity-baseline row and mapping exclusion are
gone. The re-stamp is `bba6f8d86`: 2/2/32 -> 5/5/45. The stamp had already drifted
under the retired measure (4/4/41 at `7d693a089`: the two classes the WI-821
stamp named, plus `contract_home._changed_paths` / `row_text_gate._changed`
and `iterate_checks._env` / `landing_checks._env`); the identical mode's local
renaming adds `check_perf.absolute_breach` / `regression_breach`, whose bodies
differ only in a parameter's name.

**Done-when 6 (rows).** LLR-195's detail is re-cut (the census is the
identical mode over the script tree, counted as before, reading no reviewed
entry); TC-190's method follows the new census tests. SR-182 is unchanged.
New Drafted rows LLR-709 (units and the reader seam), LLR-710 (identical),
LLR-711 (similar), LLR-712 (behaviour and the exact join), LLR-713 (pair
filters), LLR-714 (the reviewed file), LLR-715 (rule mode and code map) and
LLR-716 (scope, formats and exit codes; parents SR-182 and SR-216), and
Drafted test cases TC-836 to TC-844, evidence regenerated. Marks raised to
LLR 716 and TC 844. `trace.py --strict` and `check_trajectory.py --strict` are
clean.

**Tests run** (no `-n`: pytest-xdist is not installed here; the unfiltered
suite was not run): every test module naming a changed module or file, in
three shards, `634 passed`, `428 passed, 1 skipped` with one stale-stage
failure fixed by the regeneration (`tests/test_derive_stage.py`: `35 passed`)
and `620 passed, 3 skipped` with one failure,
`test_every_anchor_names_a_commit_that_really_exists`, which fails because
this clone is shallow (the 23 anchors it names predate this branch).

**Rows owed to a sitting.** LLR-195 (`detail`) and TC-190 (`method`, and its
regenerated `evidence`): accepted rows amended, text only, each still
`Accepted` and drifting. The new rows LLR-709 to LLR-716 and TC-836 to TC-844
are Drafted and wait for their first acceptance.

**Breakage runs.** Each test was run against a one-line breakage in a scratch
copy of the tree, and each went red; the
[build record](../../../plans/WI-1152/record.md) quotes every failing line,
the tests run and the checks. Four tests stayed green on their first breakage and were tightened
before the commit: the four-feature floor (new three-feature and one-shared
fixtures), the nested filter (a holder whose overlap passes the thresholds),
the both-or-neither entry (the problem names the mark) and the change base
under an inner root (a changed tracked file, which needs the relative diff).
A new exact-join test went red when the prefix was cut to one feature.

**Deviations from the plan.** The reader registry lives in
`duplicates/readers.py`, not `units.py`, to break an import cycle. The rows
landed in the code commit, not after the re-stamp: the test files' TC tags
make `check_trajectory.py --strict` fail without them.

**Review round 1 (Opus, cloud).** An independent Claude Opus review of the
branch found eight minor findings and two nits; the coordinator adopted
every one, and each was fixed test-first in `2a103595d`, its test run red
against a one-line breakage (the build record, section 4, quotes each):

1. `--code-map` dropped the run's problems, notices and absent inputs in
   text and Markdown: a malformed rules file gave "code map, 0 concern(s)"
   alone. The code map now ends with them in every format, as the findings
   report does.
2. The Python reader split lines with `str.splitlines()`, so a form feed, an
   information separator, NEL or a Unicode line separator shifted a unit's
   digest and the rule scan's blanking. It now reads CRLF and a lone CR as
   LF, as the parser does, and splits on LF only.
3. A file too deeply nested to normalize raised an uncaught
   `RecursionError`. It is now a read notice naming the file, and the rest of
   the tree is reported.
4. `--emit-suppressions` minted a new id for a re-opened finding, so the
   finding stayed open and the new entry read stale. It now emits the
   re-opened entry, same id and reason, with fresh digests, marked as its
   replacement; and a second entry with an earlier one's mode and member set
   is a problem naming both, only the earlier applying.
5. The test tag was a Python-named predicate in `scope.py`, outside the
   reader. It is now the reader's own `is_test`, with a default on
   `units.Reader` (the Python reader adds `conftest.py`); `units.py`
   documents the `calls`/`is_method` contract and states that the rules
   file's `exclude` must cover a vendored tree. Of the two choices offered
   (document it, or skip `node_modules` by default) the documentation is the
   smaller and was taken: it changes no walk.
6. A wrapper was judged by the callee's bare name alone. A bare-name call
   now makes a wrapper only from the callee's own file or through an import
   resolving to its module (a relative import resolved, an alias undone),
   and a `self.`/`cls.` call only from the callee's own class.
7. The RESYNC entry told adopters to switch `[step:dupes-census]` and
   re-stamp, but the census is this repo's own sensor, hardwired to
   `project-trajectory/scripts`. It now gives adopters the finder as a tool,
   with nothing to switch or re-stamp, and keeps a carried
   `check_dupes_census.py` theirs.
8. Docstrings of the scopes nested in a unit counted toward its code lines
   and features; they no longer do.
9. LLR-709 said code lines are the physical lines a statement occupies; the
   code counts the lines a body node starts or ends on. The Drafted row's
   text was the smaller fix.
10. The repeat-id check remembered only valid tables' ids; it now remembers
    every raw id.

The census reads 5/5/45 after the fixes, so `[dupes-census]` is not
re-stamped. Rows amended, text only, all Drafted: LLR-709, LLR-713, LLR-714
and LLR-715, and TC-836, TC-840, TC-841 and TC-842 (method, expected,
regenerated evidence). No accepted row was amended in this round.

Reviewed by an independent Claude Opus session only (cloud: no agy/Codex); a
cross-family review is still owed before this merges to refactor_again.

## Context

Filed on trunk on 2026-12-11 at the operator's word, given in a session working
in a downstream repo. The kit measures one kind of duplication: identical
function bodies in its own scripts, as a count (SR-182). The modularity-port
effort doc's gap table names five more:

- near-identical functions;
- functions written differently that do one job;
- concerns found outside their registered owner;
- suppressions that re-open when a body changes;
- findings scoped to a change.

All are built and reviewed downstream. This row ships them for Python, in one
script, and retires `check_dupes_census.py` so the measure keeps one home. The
specref states every behaviour. It stays warn-first: D-7 and OI-58 rule that
duplication is measured and never gated, and no mode here gains a gate.

## Scope answers

- **S1.** One deliverable: the finder for Python, with its rules and reviewed
  files, replacing the census. The code, tests and census switch land
  unattended. LLR-195's re-cut is an accepted row amended, so it shows as
  drift; the Deliverable lists it as owed to a sitting, which follows the
  close. Other languages are WI-1153.
- **S2.** No authority moves.
  - Every report exits 0, whatever it finds.
  - A usage error exits 2 and writes no report: an unresolvable
    `--changed-since` ref, or a named path that does not exist.
  - `[step:dupes-census]` keeps its warn-first contract, and the re-stamp is the
    reviewed hand commit SR-182 already prescribes.
- **S3.** The input space is enumerated:
  - the Python functions, methods and nested functions under the declared tree,
    after the `exclude` globs. A file that fails to parse or decode is
    reported as a notice and skipped.
  - one rules file and one reviewed file, both TOML. Their names and homes
    follow the kit's carrier conventions, and the builder states them. Each
    is optional. A missing file reads as empty.
  - A file that fails to parse, or has the wrong root shape, is reported as a
    problem and read as empty.
  - Each entry is validated on its own: a malformed entry is reported and
    skipped.
- **S4.** `planmode = "single"`: it promises behaviour over an input space (every
  function under the tree) and touches the census step.
- **S5.** One new script, two new declared files (rules, reviewed) with the
  fields the effort doc lists, and a changed census command.
  - **The census:** its output still compares the duplicated-function-body
    count against the `[dupes-census]` stamp, warn-only. Above, below and
    unstamped are reported exactly as today. The count now comes from the
    identical mode's normalization, so the stamp is re-stamped once.
  - **The rows:** SR-182's words still hold, so it does not change. LLR-195,
    which names the present body measure, is re-cut.
- **S6.** No `needs`. No third-party package: stdlib only.
- **S7.** The modes, files and options are those the effort doc lists; nothing
  else.

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both CHANGES-REQUESTED.
Every finding was adopted, in S1, S2, S3, S5 and the Done-when. In the
confirming round, Hydrogen approved. Sol found that TOML has no null, so a fork
is now `fork = true`, adopted in the effort doc and the Done-when. The record is
`docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [x] Each mode finds what the effort doc states and skips what it states:
      - renamed locals and a mapping pattern's `**rest` still match;
      - a 6-way behaviour clone gives 15 pairs;
      - `json.load` does not make a local `load` a wrapper;
      - nested and wrapper pairs are skipped.

      Each is proved by a test, and each test by a one-line breakage, quoted.
- [x] Suppressions behave as stated:
      - a member's body edit re-opens the finding;
      - a fork entry (`fork = true`, no digests) never re-opens, and an entry
        with both a fork mark and digests, or neither, is reported malformed;
      - a grown group names its entry;
      - stale entries are reported only on full-tree runs;
      - malformed entries and malformed files are reported, not raised;
      - `--skip-tests` keeps a test entry live.
- [x] `--changed-since` handles a non-ASCII path and a root inside the repo. An
      unresolvable ref exits 2 with no report.
- [x] The rule mode ignores fingerprints in comments and docstrings. A full-tree
      run reports an owner glob matching no file. `--code-map` renders owners
      and open overlaps.
- [x] `[step:dupes-census]` runs the finder, and reports above, below and
      unstamped against `[dupes-census]` as before, warn-only.
      `check_dupes_census.py` and its tests are gone. The stamp is re-stamped
      in its own commit, with the reason.
- [x] LLR-195 is re-cut and TCs for the behaviours above are drafted, with
      evidence regenerated. SR-182 is unchanged. The Deliverable lists LLR-195
      as owed to a sitting. The RESYNC entry is written, and
      `trace.py --strict` and `check_trajectory.py --strict` are clean.
