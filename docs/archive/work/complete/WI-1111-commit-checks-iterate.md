+++
id = "WI-1111"
title = "The kit ships the iterate commit checks and a landing that runs the full suite once; this repo runs on them (B1)"
workstream = "process"
sr_refs = ["SR-006"]
needs = ["WI-1112"]
specref = ""
buildtier = "medium"
safety_class = "gate"
priority = 9
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1111` in the plan's four ordered commits (D9), each green
on its own: `13f0faab4` (the iterate checks and the canary set ship),
`fb7beb241` (the landing step, its shared reader, the merge slot and the
hook; SR-252 and its rows), `e3c584ff0` (this repo's commits pass the
iterate checks), `8d964a06f` (the shipped prose and this repo's
instructions). The [build record](../../../plans/WI-1111/record.md) holds every
row's full text, the clause-by-clause accounting, each Trust state's test and
red line, the departures from the [plan](../../../plans/WI-1111/plan.md) and
the measurement.

**Done-when, item by item.**

1. *The iterate step ships; the prototype retires onto it.*
   `project-trajectory/scripts/iterate_checks.py` (CMP-007) carries the
   prototype's selection and reads its layout from `docs/stack.ini` (`[paths]`
   and the new `[iterate]`); `scripts/check_iterate.py` is deleted and this
   repo's `[run] iterate` runs the shipped step. `[check-suites] iterate` is in
   the template and here. Records alone run the lints and no test; a
   one-script change runs the tests naming it and the canary set; an
   unmappable change widens to the smoke tier and the canary set and says why;
   a stack with no selector runs its lints, smoke tier and canary set, and
   refuses an undeclared test command or smoke tier before running (LLR-611,
   LLR-612; TC-727, TC-728; `tests/test_check_iterate.py`).
2. *The canary mechanism ships; this repo's 16-node list runs on it.* The
   list (`[iterate] canary_list`), its inclusive cap (`canary_max`, 20), the
   `canary` marker in the shipped `pytest.ini`, and the check that refuses an
   absent, empty, duplicated, over-cap or dangling list on every run; a fresh
   Python scaffold ships a starter list and test, a non-Python one neither
   (LLR-613, TC-729).
3. *`[required-checks] landing` ships with its readers.* The landing step
   `landing_checks.py` runs the named suite once on the staged landing tree
   and writes the untracked landing record bound to that tree; the merge
   slot's refresh runs it and the slot merges only on a record that holds for
   the tip's tree; the hand landing (recipes §3) runs it and `--verify`. Every
   Trust state is driven by a test, each shown red by a one-line breakage
   (record §4 and §6) (LLR-614 to 616, LLR-618; TC-730 to 732, TC-734).
4. *An escape is counted in one named home the record points at.* The
   escape log, `kit-landing-escapes.toml` under the common git directory; the
   record's `escape_log` names it; every run prints the running count, and
   `--escapes` lists it (LLR-617, TC-733). What it cannot see: no per-commit
   iterate record is kept, so a test an earlier commit's narrower selection
   skipped but the whole change selects is not an escape; and a runner that
   names no failing test records nothing.
5. *This repo runs on them, each reader shown by a real run.*
   `[required-checks] commit = "iterate"` and `landing = "landing"`
   (`[check-suites] landing` is `python -m pytest -q -n auto`). The commit
   reader `record-checks` uses: `commit suite: python
   project-trajectory/scripts/run_menu.py iterate | refusal: None`
   (`kitlib.expected_failure.read_commit_check_settings('.')`, at
   `8d964a06f`). The landing reader: `LandingSuite(status='declared',
   suite='landing', command='python -m pytest -q -n auto', refusal='')`;
   `landing_checks.py --verify` on the tree before any landing run: `landing:
   REFUSED - no landing record at ...kit-landing-record.toml: run the landing
   step on the staged tree` (exit 1); `--escapes`: `0 escape(s) recorded`.
   The iterate checks ran for real in the three measured runs below; the
   merge slot's landing ran for real in
   `tests/test_integrate_station.py::test_a_declared_landing_suite_runs_at_the_refresh_and_its_trailer_rides_the_merge`.
   This work item's own landing is the first the new step governs.
6. *Measured on a quiet box* (every load sample under 25%), one run at a
   time, at `58666fb69` (rebuilt as `8d964a06f`; record §8 item 12):
   records alone: iterate **25.8 s**, 0 tests, against the smoke checks'
   **111.8 s**, 4,216 tests; one script (`flag_axis.py`): **33.0 s**, 37
   tests, against **113.3 s**; a shared module (`agent_common.py`, narrowed
   from 47 test files to 3 by the definition touched): **58.1 s**, 114 tests,
   against **113.7 s**. <!-- fig: cmd="sh D:/rt1111/scr/measure.sh (run_menu.py iterate, run_menu.py smoke per change)" rev=8d964a06f -->
7. *The prose says what a commit and a landing run.* `session-protocol` §3,
   the `coordinator-cycle` recipes §3 and §6 (three copies each),
   `PROCESS_OPTIONS.md`'s phase cadence (+370 bytes), `GLOSSARY.md`,
   `.claude/agents/kit-builder.md`, `CLAUDE.md`'s self-test paragraph (-279
   bytes, 7,773 of 8,500), and the queue-drill hand-off's §4 step 6, §5 rule 5
   and §7. The RESYNC entry "The iterate commit checks, the canary set and the
   landing run ship in the kit [since 413eac3]" is written. The rows are
   listed for the sitting below.
8. *The tests pass.* Per commit, every module importing a changed module
   (record §7): commit 1, 87 modules, `2 failed, 3361 passed, 21 skipped in
   1588.26s`, both the scaffold's starter canary moving two pass counts, then
   fixed (`2 passed`); commit 2, 98 modules, `5 failed, 3538 passed, 6 skipped
   in 3936.10s`, then fixed (`67 passed, 2 skipped`; `384 passed, 1 skipped`;
   `34 passed`); commit 3, `979 passed, 1 skipped in 213.61s`; commit 4,
   `1169 passed, 1 skipped in 155.93s` and `174 passed in 7.83s`. At the tip,
   `test_dogfood_sync`, `test_import_layers`, `test_module_size_ratchet`,
   `test_complexity_ratchet`, the commit-check route's own tests
   (`test_check_iterate`, `test_landing_checks`, `test_integrate_station`,
   `test_expected_failure`, `test_check_smoke_budget`) and 11 more modules:
   `732 passed, 2 skipped in 387.83s (0:06:27)`; `trace.py --strict`,
   `check_trajectory.py --strict`, `check_docs.py` and `check_resync.py`
   clean. The unfiltered suite was not run: the landing runs it.

**Rows for the sitting.** First acceptances, parent first: SR-252, then
LLR-611 to LLR-618, then TC-727 to TC-734; IF-329 to IF-332 (Drafted).
**Acts owed for automated adjudication (amended `Accepted` rows, text
only):** LLR-006 (`detail`) and TC-006 (`method`, `expected`). Amended
`Drafted` rows, no act owed: IF-022 (`data`), IF-037 (`data`), IF-315
(`requestors`). SR-006 is not amended (D6).

**Departures and held items** are in the record (§8, §9): the rows landed with
the code in commit 2; the lints run beside the tests; the base stays `HEAD`;
the widened run is two runs; the shipped landing line carries `{tier}` and
`{stage}`.

**Review round 1: Sol (code) two MAJORs and two MINORs, Sol (registries) the same two MAJORs and one MINOR, Neon low the same MAJOR; fixed in `8fd4819e2`, `bfb072616`, `ca4f7b182`, `54c49973a` and `2437eae1f`.** Ruling by ruling (record §12): (1) the merge slot hands
the `checks_stage` pin to the landing step, a `{stage}` in the suite's line
takes it, and a pinned landing whose line cannot take it is refused; (2) a
landing run reporting a skipped step is refused, by the full gate's own
reading, now in the shared reader; (3) a widened run's escapes are judged
against the smoke tier and the canary set it ran; (4) a parametrized canary
entry is checked against its file's collected node ids; (5) an unavailable
comparison base widens the iterate checks. Each fix's test was red on the
code before it, and each one-line breakage of it red (R1-* runs). Rows
changed in text: LLR-613, LLR-615, LLR-616, LLR-617, TC-727, TC-729,
TC-731, TC-732, TC-733 and IF-332 (all Drafted, still first acceptances).
Tests: `integrate.py`'s importers with the landing and iterate tests and
the whole-tree tests (55 modules): `2389 passed, 3 skipped in 2519.52s`;
the byte caps `3 passed`; `trace.py --strict`, `check_trajectory.py
--strict` and `check_resync.py` clean; `run_menu.py iterate --base
fb45ffd61`: `1147 passed, 2 skipped in 299.48s`, `iterate: passed`.

**Review round 2:** Neon low APPROVE; Sol one MINOR (command whitespace), fixed in the commit that records this line ("WI-1111: review round 2: the landing step changes only the stage placeholder of a suite's line"): the placeholder alone is replaced, every other byte of the declared line reaches the shell as written, and a quoted argument holding repeated spaces is driven unpinned and pinned (red on the code before); LLR-615 and TC-731 say so. `tests/test_landing_checks.py`: `38 passed in 48.65s`; `trace.py --strict` and `check_trajectory.py --strict` clean.

**Review round 3** (narrow, over `20e7db672..b18693e43`): Sol and Neon
low APPROVE, no findings.

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator at the
operator's direction ("put it on priority so it's the next work item so that
future development / iteration is more fluid"). It follows WI-1112 (test-tiers
B2, the trajectory check's history walk), which the operator put first the
same day. It is B1 of the test-tiers review
(`docs/plans/2026-11-11-test-tiers/HANDOFF.md` §6), whose two decisions the
operator ruled on 2026-11-11 and which no row has carried since:

- **D6 (what a commit must pass):** the iterate checks (operator: "the
  recommendation is fine"; the name `iterate` ruled the same day: the whole
  commit check is the lints, the tests the change names and the canary set;
  "canary set" names the fixed part only).
- **D7 (what a landing must pass):** the unfiltered suite once per landing,
  declared as `[required-checks] landing` with a reader (operator: "the
  recommendation is fine"). The README ties the two: once a commit runs a
  selection, the landing is the only place a missed dependency is caught.

**Shipped, not repo-only (the operator, 2026-12-06).** The first version of
this spec scoped the change to this repository, because the 2026-11-11
prototype was built repo-local. The operator corrected that: "all tooling
here is typically intended to be taken from the template that's provided ...
I would expect the canary semantics and test sequences, the 'iterate'
semantics and the test segregation to apply to both this repo and the
template it provides. Almost everything developed in this repo should be
based on its own template." This row therefore ships the iterate checks,
the canary set and the landing run in the kit, and this repository then
runs on the shipped versions.

**Why.** This repository's per-commit check is its smoke tier, which is
opt-out: every new test joins it unless its module is listed in
`tests/conftest.py` `SLOW_MODULES`. So it grows with the code and is
re-tiered by hand (WI-281, WI-496, WI-652, WI-869, WI-940, and WI-1039 on
2026-12-06, which moved 253 cases out to bring it from about 660 to about
400 CPU seconds). The review measured that 69% of 1,489 lane commits change
only records and the state the lints hold, yet each ran the whole tier
(README §6).

**What exists today.**
- *In the kit:* `[tiers]` in `project-trajectory/stack.ini.template`
  (smoke, full, release, all; stack-native selectors);
  `[check-suites] smoke` and `[required-checks] commit = "smoke"` in the
  templates; the shipped `pytest.ini` uses **opt-in** `@smoke` marks (an
  unmarked test runs only in the full tier). The template's
  `[required-checks]` comment says "A landing is not a setting: the merge
  slot runs the full gate (`check.py --tier all`) on the refreshed tree".
  The readers of `[required-checks] commit`: `integrate.py`'s
  `record-checks` (the lane attestation) and `kitlib/expected_failure.py`.
- *In this repository only* (the prototype, `b5ea4d29c`):
  `scripts/check_iterate.py` (selection from the diff: changed test files,
  the tests naming a changed script, the spine's module-to-test links, the
  tests naming a changed non-Python file; narrowing a shared module by the
  definitions touched; records-only changes run the lints alone; widening
  for `pytest.ini`, conftest hooks and the like), `tests/canary.txt` (16
  nodes, one per capability), the `canary` marker and `CANARY_MAX` in
  `tests/conftest.py`, `tests/test_check_iterate.py`, and `[run] iterate` in
  `docs/stack.ini`. This repository lands by hand (the queue drill's
  `git merge`, then `run_menu.py smoke` on trunk), not through the merge
  slot. Its `pytest.ini` and conftest are **opt-out**, the inverse of the
  template, a divergence its own `pytest.ini` comment records.

**Not this row's.** The trajectory check's history walk (B2) is WI-1112.
Bringing this repository's test segregation onto the template's (retiring
`SLOW_MODULES`, `max-tests` and `[smoke-budget]`, and moving to the
template's opt-in marks: B3) is a later row; this row keeps the smoke tier as
the widening fallback, unchanged, in both.

## Scope answers

- **S1.** One deliverable, landing together (D7's tie): the iterate checks
  and the canary set as shipped kit capabilities, the landing run as a
  shipped kit setting with its reader, and this repository switched onto
  both.
- **S2.** Authority: for an adopter, what a commit must pass is the suite its
  `[required-checks] commit` names, as today; the kit adds the `iterate`
  suite and makes `landing` a setting the landing routes read. For this
  repository, `commit = "iterate"` and `landing` names the unfiltered suite.
  The commit hook's own floor steps are unchanged (B7 is a later row).
- **S3.** Shipped: the iterate step moves into `project-trajectory/scripts/`
  (its prototype in `scripts/` is retired, this repository calling the
  shipped one); the canary mechanism (the list, its cap, its marker) ships
  with the templates; `[check-suites] iterate` and `landing` lines and
  `[required-checks] landing` ship in the templates, with the comment that
  says a landing is not a setting rewritten; the shipped prose that tells a
  builder what to run (`session-protocol` §3, `coordinator-cycle`'s recipes,
  `kit-builder.md`, `PROCESS_OPTIONS.md`'s phase cadence; README §8 is the
  input) changes; a RESYNC entry tells an adopter what changes and what is
  theirs to choose. **Stack neutrality:** the kit's tiers are stack-native
  selectors; the iterate selection reads Python imports and script loads,
  so it serves the reference stack (Python and pytest, the shipped
  `pytest.ini`), and the plan states what a stack with no selector gets
  (its declared smoke tier and its canary set, never a silent empty run).
  **Adopters' existing values:** a re-sync does not rewrite an adopter's
  `[required-checks] commit`; the plan says what a new scaffold's default
  is and what the RESYNC entry asks of an existing adopter. The input space
  is closed in `## Trust`, bounded to the kit's supported routes (PROCESS.md
  §6).
- **S4.** `planmode = "single"`: the shipped selector's stack contract, the
  landing reader, its record and the escape count are design.
- **S5.** **The architectural delta:** a shipped iterate step (its component
  by its `Component:` header, CMP-007's gate harness or the component the
  plan argues); the canary mechanism; one new configuration input
  (`[required-checks] landing`, naming a suite in `[check-suites]`); two
  new records (the landing record and the escape record, `## Trust`); the
  landing routes (the merge slot's landing in `integrate.py`, and the hand
  landing the coordinator recipe describes) reading the new key. The plan
  names every interface added or changed and every design row amended; new
  rows are minted `Drafted` under SR-006 from the ranges below, with their
  test cases, and go to a sitting. If the behaviour needs a new SR, the plan
  argues it as a decision.
- **S6.** Needs WI-1112, which lands first by the operator's order
  (2026-12-06) and makes the iterate checks' lints cheaper; no other
  prerequisite.

## Trust

PROCESS.md §3, "When a guard is owed". `[required-checks]` and the landing
record decide what a commit and a landing must pass, so what enters them is
authority.

- **Producers.** `docs/process.toml` `[required-checks]` and
  `docs/stack.ini` `[check-suites]` are person-edited configuration, changed
  only by a reviewed commit. The landing record is written only by the kit's
  landing step, after the landing suite's run ends, naming the work item,
  the tree it ran on (the staged landing tree's object id), the suite, and
  the run's summary line and exit status. The escape record is written only
  by the landing step, from a red landing run (below).
- **A failed or missing write, and every input state (fail closed).**
  - `commit` absent, empty, or naming a suite `[check-suites]` does not
    declare: refused by the existing reader, naming the file and the key, as
    today.
  - `landing` absent: the plan states the shipped meaning (for an adopter
    whose file predates it, the landing routes behave as today, which the
    RESYNC entry says). `landing` empty or naming an undeclared suite: the
    landing step refuses before running anything, naming the file and the
    key. This repository declares it.
  - The landing suite's run red, interrupted, or not finished: no landing
    record is written as green, and the landing is refused: no landing
    commit is made from that tree.
  - A landing record naming another tree than the one being landed (the
    tree moved after the run), unreadable, or absent: the landing is
    refused, naming the cause. A green run is evidence only for the exact
    tree it ran on.
  - A red landing run on a test outside the iterate selection: recorded as
    an escape (the test, the changed paths, the work item) before the
    refusal is reported. **The source of truth** is one selection the
    landing step computes itself, at landing, with the selector of the tree
    being landed, over the work's whole change (its merge base with the
    trunk to its tip), plus the canary set: a red test outside it is an
    escape. The step records that selection beside the escape. It does not
    re-derive what each earlier commit ran (no per-commit record is kept),
    so a test an earlier commit's narrower selection skipped but the whole
    change selects is not an escape; the Deliverable says so. An escape is a
    fact for the selector's tuning, never a reason to widen the commit
    default (README §4).
  - A canary list over its cap, or naming a test that does not exist:
    refused by the check that reads it, naming the list. A canary list
    absent or empty while the suite in use is `iterate`: refused, naming the
    file (never an iterate run without its canary set). A new scaffold ships
    a starter list; an adopter keeping `commit = "smoke"` is unaffected, and
    the RESYNC entry says to write the list before switching.
- **Consumers.** The commit key: `project-trajectory/scripts/integrate.py`
  (`record-checks`) and `project-trajectory/scripts/kitlib/expected_failure.py`.
  The landing key and record: the landing step, a new shipped script
  `project-trajectory/scripts/check_landing.py` (the plan may rename it,
  with its reason); the merge slot's landing in
  `project-trajectory/scripts/integrate.py` (`integrate` and its landing
  checks); and the hand landing of
  `project-trajectory/skills/coordinator-cycle/references/recipes.md`
  section 3, "Landing" (with its byte-equal copies under `.claude/skills/`
  and `.agents/skills/`). **One rule for all of them:** each consumer
  reads and verifies the landing record through one shared reader (one
  home): green, for the exact tree being landed, or the landing is
  refused naming the cause.
- **Bound (PROCESS.md §6).** The promise covers commits and landings made
  through the kit's routes. A merge made by hand outside the landing step,
  a hook bypass, or a hand-edited landing record is outside it; the plan
  says whether the commit hook can see a landing commit that lacks its
  record and, if it can, reports it.

## Ids

From these ranges only, minted `Drafted` (then `trace.py --bump-ids`): LLR
611 to 620, TC 727 to 740, IF 329 to 332. No SR unless the coordinator
confirms the plan's argument for one; no WI id.

## Done-when

- [x] The iterate step ships in the kit (`project-trajectory/scripts/`),
      this repository's prototype retired onto it, with `[check-suites]
      iterate` in the template and this repository. A records-only change
      runs the lints and no test; a one-script change runs the tests it
      names and the canary set; a change the selection cannot map widens
      and says so; a stack with no selector gets the plan's stated fallback.
      Each driven by a test.
- [x] The canary mechanism ships (the list, its cap, its marker, the check
      that refuses an over-cap or dangling list), and this repository's
      16-node list runs on it.
- [x] `[required-checks] landing` ships and has its readers: the landing
      step runs the suite it names once, on the tree that lands, and writes
      the landing record; the merge slot's landing and the hand landing
      read it. Every input state of `## Trust` is driven by a test that
      fails on the code before it.
- [x] An escape is counted in one named home the landing record points at.
- [x] This repository runs on them: `[required-checks] commit = "iterate"`
      and `landing` set, each reader shown by a real run, quoted.
- [x] Measured and quoted in the Deliverable, on a quiet box: for a
      records-only change, a one-script change and a shared-module change,
      the iterate run's wall time and test count beside the smoke tier's
      (README §6's method).
- [x] The shipped prose of S3 and this repository's instructions
      (`CLAUDE.md`'s "Self-test before claiming done", the queue-drill
      hand-off's builder rules and landing steps) say what a commit and a
      landing run; the RESYNC entry is written; the rows minted and amended
      are listed for the sitting.
- [x] The tests of every changed module and reader, `test_dogfood_sync`,
      `test_import_layers`, `test_module_size_ratchet`,
      `test_complexity_ratchet` and the commit-check route's own tests pass.
