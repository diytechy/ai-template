+++
id = "WI-1111"
title = "A commit passes the iterate checks, and a landing runs the unfiltered suite once (test-tiers B1)"
workstream = "process"
sr_refs = []
needs = []
specref = "docs/plans/2026-11-11-test-tiers/README.md"
buildtier = "medium"
safety_class = "ordinary"
priority = 9
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator at the
operator's direction, as the next work item after WI-1104 ("put it on
priority so it's the next work item so that future development / iteration
is more fluid"). It is B1 of the test-tiers review
(`docs/plans/2026-11-11-test-tiers/HANDOFF.md` §6), whose two decisions the
operator ruled on 2026-11-11 and which no row has carried since ("the §6
functional changes (B1 first) are not yet rows"):

- **D6 (what a commit must pass):** `[required-checks] commit` becomes
  `"iterate"` (operator: "the recommendation is fine"; the name `iterate`
  ruled the same day: the whole commit check is the lints, the tests the
  change names and the canary set; "canary set" names the fixed part only).
- **D7 (what a landing must pass):** the unfiltered suite once per landing,
  declared as `[required-checks] landing` with a reader (operator: "the
  recommendation is fine"). The README's decision list ties the two: take
  the landing run with the commit switch or not at all, since once a commit
  runs a selection the landing is the only place a missed dependency is
  caught.

**Why.** The per-commit check is the smoke tier, defined by what a test
costs rather than what it shows, and opt-out: every new test joins it unless
its module is listed in `tests/conftest.py` `SLOW_MODULES`. So it grows with
the code and is re-tiered by hand when it outgrows its budget (WI-281,
WI-496, WI-652, WI-869, WI-940, and WI-1039 on 2026-12-06, which moved 253
cases out to bring it from about 660 to about 400 CPU seconds). The review
measured that 69% of 1,489 lane commits change only records and the state
the lints hold, yet each ran the whole tier (README §6).

**What already exists on trunk** (the prototype, `b5ea4d29c`, repo-local, no
shipped file): `scripts/check_iterate.py` (selection from the diff: changed
test files, the tests naming a changed script, the spine's module-to-test
links, the tests naming a changed non-Python file; narrowing a shared module
by the definitions touched; records-only changes run the lints alone;
widening to the in-process tier for `pytest.ini`, conftest hooks and the
like), `tests/canary.txt` (16 nodes, one per capability, capped by
`CANARY_MAX`), `tests/test_check_iterate.py`, and `docs/stack.ini` `[run]
iterate` and its `[check-suites]` line. `docs/process.toml` still reads
`[required-checks] commit = "smoke"`. A `check_iterate.py --print` plan over
WI-1039's merge ran clean on trunk at filing.

**What reads `[required-checks] commit` today** (grep at filing):
`integrate.py`'s commit-check declaration (the lane attestation runs the
named suite, then the row's derived test files), `kitlib/expected_failure.py`
(the expected-failure marker names the suite), `review_set.py`'s docstring,
and `scripts/check_smoke_budget.py`'s docstring. The queue drill's builders
are told in their briefs to run `run_menu.py smoke`; the drill lands by hand
(`git merge`, then `run_menu.py smoke` on trunk), not through the merge slot.

**Known limit, not this row's.** `check_trajectory.py --strict` re-walks
every loop commit in history and takes two to five minutes, and the commit
hook runs it again (README §7; test-tiers B2). Until that lands, an iterate
run is lint-bound at about that, however small the change. B2 is a separate
row, not filed by this one. Retiring the smoke tier's bookkeeping
(`SLOW_MODULES`, `max-tests`, `[smoke-budget]`: B3) waits until the switch
has run for a while; this row keeps the smoke tier as the widening fallback,
unchanged.

## Scope answers

- **S1.** One deliverable in two halves that land together (D7's tie): the
  commit switch and the landing run. Neither lands alone.
- **S2.** Authority moves in this repository only: what a commit must pass
  here becomes the iterate suite, and the landing gains a required run. The
  commit hook's own floor steps are unchanged (B7 is a later row).
- **S3.** This repository's checks and its repo-local instructions
  (`CLAUDE.md`'s "Self-test before claiming done", the queue-drill
  hand-off's builder rules and landing steps). The shipped kit's default and
  its adopter-facing text are not changed by this row: `check_iterate.py`
  is a repo-local tool an adopter does not have. Where a shipped skill's
  text (for example `session-protocol` §3, `coordinator-cycle`'s recipes,
  `kit-builder.md`) tells this repository's builders to run the smoke tier,
  the plan says whether the repo-local rule governs or the shipped text
  changes with a RESYNC entry, as a decision. README §8's proposed passages
  are the input either way. The input space is closed in `## Trust`: every
  state of the two keys and of the landing record has its ruling there, and
  the promise is bounded to this repository's supported routes (PROCESS.md
  §6).
- **S4.** `planmode = "single"`: the landing reader is new behaviour (where
  it runs, how it is recorded, how an escape is counted), and the readers of
  the commit key must each be shown to run the iterate suite.
- **S5.** The selection's rules, the canary set's membership and
  `check_iterate.py`'s behaviour are taken as they stand on trunk; a defect
  found in them is fixed only if the switch cannot land without it, and
  named otherwise. **The architectural delta:** one new configuration input
  (`[required-checks] landing` in `docs/process.toml`, naming a suite
  declared in `docs/stack.ini` `[check-suites]`); two new records (the
  landing record and the escape record, `## Trust`); one new reader, the
  landing step. The landing step and its records are repo-local tooling
  under `scripts/`, beside `check_iterate.py` and `check_smoke_budget.py`,
  which sit outside every component of `docs/requirements/components.toml`
  and outside the spine: no component boundary, interface or design row
  changes, and no LLR is re-cut. The kit's existing readers of
  `[required-checks] commit` (in CMP-007's and CMP-008's scripts) read the
  new value through their existing code; if the plan finds one must change
  to run the iterate suite, it names that script's component, its
  interfaces and the design rows it amends, as a decision before the
  build.
- **S6.** Nothing waits on it; WI-1032 (which moves `[smoke-budget]`) and
  B2/B3 come after.

## Trust

PROCESS.md §3, "When a guard is owed". The two keys and the landing record
decide what a commit and a landing must pass, so what enters them is
authority.

- **Producers.** `docs/process.toml` `[required-checks]` and
  `docs/stack.ini` `[check-suites]` are person-edited configuration, changed
  only by a reviewed commit. The landing record is written only by the
  landing step, after the landing suite's run ends, naming the work item,
  the tree it ran on (the staged landing tree's object id), the suite, and
  the run's summary line and exit status. The escape record is written only
  by the landing step, from a red landing run (below).
- **A failed or missing write, and every input state (fail closed).**
  - `commit` absent, empty, or naming a suite `[check-suites]` does not
    declare: refused by the existing reader, naming the file and the key, as
    today (this row changes the value, not the reader's rules).
  - `landing` absent, empty, or naming an undeclared suite: the landing
    step refuses before running anything, naming the file and the key. This
    repository declares it, so an absent key is a misconfiguration, never
    "no landing check".
  - The landing suite's run red, interrupted, or not finished: no landing
    record is written as green, and the landing is refused: no landing
    commit is made from that tree.
  - A landing record naming another tree than the one being landed (the
    tree moved after the run), unreadable, or absent: the landing is
    refused, naming the cause. A green run is evidence only for the exact
    tree it ran on.
  - A red landing run on a test that the iterate checks of the work's own
    commits did not run: recorded as an escape (the test, the changed paths,
    the work item) before the refusal is reported. An escape is a fact for
    the selector's tuning, never a reason to widen the commit default
    (README §4).
- **Consumers.** The commit key: the lane attestation's commit-check
  declaration (`project-trajectory/scripts/integrate.py`) and the
  expected-failure marker (`project-trajectory/scripts/kitlib/expected_failure.py`).
  The landing key and record: the landing step, and the landing routes this
  repository uses, which the plan names by path (the queue drill's hand
  merge, `docs/plans/2026-11-21-queue-drill/HANDOFF.md` §7, and the
  coordinator recipe's landing line).
- **Bound (PROCESS.md §6).** The promise covers commits and landings made
  through this repository's routes. A merge made by hand outside the landing
  step, a hook bypass, or a hand-edited landing record is outside it; the
  plan says whether the commit hook can see a landing commit that lacks its
  record and, if it can, reports it.

## Done-when

- [ ] `docs/process.toml` `[required-checks] commit = "iterate"`, and every
      reader of the key runs the iterate suite: shown by a real run of each
      route (the lane attestation's commit checks; the expected-failure
      marker's suite name), quoted. A records-only change runs the lints
      and no test; a one-script change runs the tests it names and the
      canary set; a change the selection cannot map widens and says so.
- [ ] `[required-checks] landing` is declared, naming the unfiltered suite
      as a check suite in `docs/stack.ini` `[check-suites]`, and it has a
      reader: the landing route this repository uses runs it once, on the
      tree that lands, and writes the landing record. Every input state of
      `## Trust` is driven by a test that fails on the code before it: an
      absent or undeclared key, a red or unfinished run, a record for
      another tree, an absent record, each refusing the landing and naming
      the cause.
- [ ] An escape is counted: a landing red on a test that the iterate checks
      of that work's commits did not run is recorded as an escape, with the
      test and the changed path that should have selected it, in one named
      home the landing record points at.
- [ ] Measured and quoted in the Deliverable, on a quiet box: for a
      records-only change, a one-script change and a shared-module change,
      the iterate run's wall time and test count beside the smoke tier's
      (README §6's method).
- [ ] The repo-local instructions say what a commit and a landing now run
      (`CLAUDE.md`, the queue-drill hand-off's builder rules and §7), with
      the shipped-text decision of S3 applied.
- [ ] `tests/test_check_iterate.py`, the tests of every reader touched,
      `test_dogfood_sync`, `test_import_layers` and the commit-check route's
      own tests pass; a new reader has tests that fail on the code before
      it.
