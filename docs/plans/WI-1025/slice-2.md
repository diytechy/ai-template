# WI-1025 slice 2: the record

The second of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the contract-body migration for CMP-007, CMP-009, the four `external:`
rows and the ten interfaces their shared design rows bring forward. Built on
`maint/wi-1025` from trunk at `f8b91907a` (slice 1 merged, with WI-1088's and
WI-1090's rows). The spec stays in `docs/work/queued/` until slice 5 (D8);
this file stands in for the Deliverable until then, as slice 1's record did.
The coordinator ruled so on 2026-11-29 (ruling 2): D8 stands, and the
Deliverable, the spec's move and the log fragment wait for slice 5.
Section 19 records the coordinator's rulings on this record's open items
and round 1's review findings, and the fix range that applies them.
Slice 1's record ([slice-1.md](slice-1.md)) describes the mechanism this slice
runs on: the reader, the generated cell, the hand-over check and the
`call`-form advisory.

## 1. What slice 2 did

Each of the 75 bodies was split into clauses and each clause classed by the
plan's method (section 3.2): **F**, the form, stays in the body and its cell is
generated from it; **S**, a binding name, stays in the module's docstring
outside the body; **C**, commentary, leaves the body (kept as plain prose
where it helps a reader); **B**, behaviour, takes one disposition: **M** (the
constraining row states it; the row's words are quoted), **E** (another row
states it; quoted), **A-T** (written into the row, a test its case names
already driving it) or **A-N** (written into the row, with a new test shown
red against a one-line breakage). Two further dispositions record what the
method did not foresee:

- **X**: the clause is false of the code (a stale body). It is dropped, with
  the code's actual behaviour stated beside it; no row is given a false claim.
- **D7**: a clause proposed to the coordinator as a docstring exception (plan
  D7, Revision 2). It stays as plain prose outside the body, claimed by no
  row, until the coordinator rules; section 15 batches them.

Every crossing `call` form is now `request: ...; answer: ...` naming no
symbol; every slice 2 cell is its body's form, written by the kit's one cell
writer. The cells of the other slices' interfaces are untouched: the
regeneration command rewrites every stale cell, so the slice's cells were
written through the same writer (`arch_tags.write_cells` over
`contract_home.forms_regen`) for the slice's interfaces alone.

**The commits.** One per group of constraining rows, so that every accepted row
the slice amends is amended in exactly one commit with every body it
constrains: the brief's grouping (CMP-007's files, CMP-009's, the `external:`
rows, the brought-forward ten) would have amended a shared row in two
commits, each owing a complete clause-to-test table. Groups 6 and 7 share
one commit (they amend no row in common, but were built together in the same
three registries). Each group's section below lists its bodies, its rows and
cases, its tests and its breakage runs.

| Group | Bodies | Constraining rows amended |
|---|---|---|
| 1. The harness, its hooks and the stack profile | IF-013, IF-040, IF-144, IF-197, IF-267, IF-134, IF-135, IF-022, IF-068, IF-194 | LLR-006, LLR-007, LLR-020, LLR-247 |
| 2. The documentation, budget, stub, reference, coverage, figure and need-form checks | IF-002, IF-030, IF-003, IF-029, IF-004, IF-147, IF-167, IF-031, IF-006, IF-026, IF-008, IF-028, IF-072, IF-069, IF-070, IF-086, IF-121 | LLR-012, LLR-013, LLR-014, LLR-016, LLR-098, LLR-146 |
| 3. The privacy scan, the declared policy, vendored copies and the subagent gate | IF-005, IF-043, IF-148, IF-298, IF-037, IF-016, IF-036, IF-032, IF-020, IF-151, IF-169, IF-170, IF-038 | LLR-493, LLR-031, LLR-022, LLR-040 |
| 4. The document parse, the readability report, the test-first order, the assumption gate and the flag axis | IF-077, IF-187, IF-188, IF-198, IF-199, IF-230, IF-239, IF-240 | LLR-077, LLR-256, LLR-257, LLR-242, LLR-261 |
| 5. The scaffold, the dev-setup operation and the generators | IF-039, IF-014, IF-292, IF-293, IF-017, IF-139, IF-140, IF-142, IF-012, IF-149, IF-033 | LLR-011, LLR-009, LLR-121, LLR-320, LLR-024, LLR-199, LLR-039 |
| 6. The operator surfaces, the release checklist, the skills index and the status views | IF-074, IF-018, IF-034, IF-019, IF-254, IF-011, IF-088, IF-227, IF-164, IF-035 | LLR-118, LLR-033, LLR-281, LLR-130, LLR-258, LLR-124, LLR-279 |
| 7. The run menu and the agent tool's surfaces | IF-048, IF-049, IF-157, IF-158, IF-041, IF-277 | LLR-047, LLR-026, LLR-423 |

**The population at the base** (re-measured at `f8b91907a`, matching the
plan's figures for slice 2): 75 bodies, 65 owned by CMP-007, CMP-009 or an
external party and 10 brought forward; 48,463 characters, 279 sentences; 6
crossing `call` rows (IF-028, IF-077, IF-088, IF-142, IF-194, IF-199); 45
constraining design rows, all `Accepted`.
<!-- fig: cmd="m2.py (a scratch driver over contract_home.surface_bodies and tomllib) at the worktree" rev="f8b91907a" -->

## 2. Group 1: the harness, its hooks and the stack profile

### 2.1 The bodies

#### IF-013 (exit-code, CMP-007; LLR-006) in `project-trajectory/scripts/check.py`

Old body:

    SR-006's obligation delivered as a CLI here. Runs a gate's declared
    steps as subprocesses and exits nonzero on any required failure,
    degrading only to a reported SKIP — never to a silent pass.

New form (the generated cell, joined): 0 pass · 1 fail · 2 usage

| Clause | Class | Disposition |
|---|---|---|
| "SR-006's obligation delivered as a CLI here." | C | leaves the body; a requirement citation |
| "Runs a gate's declared steps" | B | M, LLR-006: "Builds the required-step plan per gate and tier" |
| "as subprocesses" | C | leaves the body; how the harness runs a step; a mechanism the exit code's reader does not see |
| "and exits nonzero on any required failure," | B | M, LLR-006: "and nonzero, ending on its RESULT: FAIL line, when any step fails" |
| "degrading only to a reported SKIP — never to a silent pass." | B | M, LLR-006: "A required tool that is absent fails its step, naming the tool, and only the lenient mode reads it as a skip" |

#### IF-040 (exit-code, CMP-007; LLR-006) in `project-trajectory/scripts/check.py`

Old body:

    the freshness/integrity floor a git hook consumes as an exit
    code. `--run-steps a,b,...` runs the named steps concurrently under
    `--run-step`'s lenient semantics and reports EVERY step's result, exiting 1
    if any FAILs and 0 otherwise; `--run-step NAME` is the same for one step. A
    missing tool is SKIP and exits 0, so a repo whose toolchain is not installed
    can still commit, while a staled generated artifact or a failed integrity
    step refuses the commit. An explicit `--stage` builds the step at that rung;
    otherwise the plan is built at `all`.

New form (the generated cell, joined): named steps: 0 every one passed or skipped · 1 any failed

| Clause | Class | Disposition |
|---|---|---|
| "the freshness/integrity floor a git hook consumes as an exit code." | C | leaves the body; who calls it |
| "`--run-steps a,b,...` runs the named steps" | B | M, LLR-006: "Run over named steps, as the commit floor runs it, each named step runs leniently" |
| "concurrently" | B | D7 proposed (docstring prose outside the body, pending the coordinator): how the named steps are scheduled; no consumer of the exit code observes it and no test drives it |
| "under `--run-step`'s lenient semantics and reports EVERY step's result," | B | M, LLR-006: "each named step runs leniently: its result is reported" |
| "exiting 1 if any FAILs and 0 otherwise;" | B | M, LLR-006: "the run exits nonzero when any named step fails and 0 otherwise" |
| "`--run-step NAME` is the same for one step." | B | M, LLR-006: "Run over named steps, as the commit floor runs it, each named step runs leniently" |
| "A missing tool is SKIP and exits 0," | B | M, LLR-006: "a missing tool reads as a SKIP that does not fail the run" |
| "so a repo whose toolchain is not installed can still commit," | C | leaves the body; rationale |
| "while a staled generated artifact or a failed integrity step refuses the commit." | B | M, LLR-006: "the run exits nonzero when any named step fails" |
| "An explicit `--stage` builds the step at that rung; otherwise the plan is built at `all`." | B | A-T, LLR-006 gains "A named-step run builds its steps at the rung it is given, and at every rung when it is given none."; driven by `tests/test_check_harness.py::test_step_stage_honours_an_explicit_stage` |

#### IF-144 (exit-code, CMP-007; LLR-516) in `project-trajectory/scripts/check.py`

Old body:

    the reporting protocol every delivered checker honours, composed here
    into one verdict. A finding names its location — the at-fault row and
    cell, `file:line`, or the module — unless it is population-level and no
    single location exists; it carries a severity from the closed set
    OK / SKIP / WARN / FAIL; an advisory class never reaches the exit code; a
    declared strict flag is the only promotion from warning to failure; and an
    absent optional input exits zero and names the absence. Per-class severity
    stays each requirement's own declaration — this fixes the protocol, never
    the disposition.

New form (the generated cell, joined): severity: OK · SKIP · WARN · FAIL

| Clause | Class | Disposition |
|---|---|---|
| "the reporting protocol every delivered checker honours, composed here into one verdict." | C | leaves the body; what the seam is |
| "A finding names its location — the at-fault row and cell, `file:line`, or the module — unless it is population-level and no single location exists;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): LLR-516's rationale: "The location and severity parts of the same protocol are judged at review, since a checker emits findings from many sites and one planted finding drives one of them"; each checker's own row states what its findings name |
| "it carries a severity from the closed set OK / SKIP / WARN / FAIL;" | F | stays: the form |
| "an advisory class never reaches the exit code;" | B | M, LLR-516: "Every shipped checker exits 0 on an advisory finding" |
| "a declared strict flag is the only promotion from warning to failure;" | B | M, LLR-516: "where the checker declares a strict flag, the same run with it exits 1" |
| "and an absent optional input exits zero and names the absence." | B | M, LLR-516: "each checker exits 0 and prints a line naming what it found absent" |
| "Per-class severity stays each requirement's own declaration — this fixes the protocol, never the disposition." | B | M, LLR-516: "that declaration is the class's severity, each requirement's own disposition rather than the protocol" |

#### IF-197 (exit-code, CMP-007; LLR-247) in `project-trajectory/scripts/check.py`

Old body:

    the loop provenance floor a commit-msg hook consumes as an
    exit code. `--loop-trailer MSGFILE` exits 0 when the loop marker is not
    set, a person's commit, or when the message's last `Loop-Session`
    trailer is well-formed and names the marked session; it exits 1 naming
    the commit's subject when the marker is set and the trailer is missing,
    malformed or names another session. The rule is `kitlib.provenance`'s,
    so it is the one the merge slot re-checks a lane's range by.

New form (the generated cell, joined): --loop-trailer MSGFILE: 0 unmarked, or a valid trailer naming the marked session · 1 marked and the trailer missing, malformed or naming another session

| Clause | Class | Disposition |
|---|---|---|
| "the loop provenance floor a commit-msg hook consumes as an exit code." | C | leaves the body; who calls it |
| "`--loop-trailer MSGFILE` exits 0 when the loop marker is not set, a person's commit," | B | M, LLR-247: "exits 0 when the marker is not set or the refusal finds nothing" |
| "or when the message's last `Loop-Session` trailer is well-formed and names the marked session;" | B | M, LLR-247: "parsing a message returns its last trailer's session or none" |
| "it exits 1 naming the commit's subject when the marker is set and the trailer is missing, malformed or names another session." | B | M, LLR-247: "The refusal names the commit's subject when the trailer is missing, malformed, or names another session" |
| "The rule is `kitlib.provenance`'s," | B | M, LLR-247: "The loop's provenance rule lives in the kit's shared package" |
| "so it is the one the merge slot re-checks a lane's range by." | B | E, LLR-248: "re-checks the commits of every loop lane whoever runs the slot" |

#### IF-267 (cli, CMP-007; LLR-291) in `project-trajectory/scripts/check.py`

Old body:

    --path-triggered runs only steps declaring nonempty paths,
    except smoke, selected by the same rung-or-path rule as ordinary gates.
    Unknown changes run them. Smoke remains in the manually run commit checks
    and ordinary gate plans. The hook reads the normal results and exit status.

New form (the generated cell, joined): --path-triggered, taking no value

| Clause | Class | Disposition |
|---|---|---|
| "--path-triggered" | F | stays: the form |
| "runs only steps declaring nonempty paths, except smoke," | B | M, LLR-291: "which runs only the path-declaring steps but smoke selected by that same rule" |
| "selected by the same rung-or-path rule as ordinary gates." | B | M, LLR-291: "Selection is at or above the step's declared starting rung OR a matching changed path." |
| "Unknown changes run them." | B | M, LLR-291: "Failed or empty change reads run all path-declaring steps." |
| "Smoke remains in the manually run commit checks and ordinary gate plans." | B | M, LLR-291: "smoke stays in the manually run commit checks and remains rung- or path-selected at ordinary gates" |
| "The hook reads the normal results and exit status." | C | leaves the body; the hook's own reading, IF-040's form |

#### IF-134 (exit-code, CMP-007; LLR-019) in `project-trajectory/hooks/pre-commit`

Old body:

    git invokes this hook at commit time with no arguments; exit 0
    admits the staged write into governed state, any nonzero exit refuses the
    commit, and the failing check is named on stderr. `git commit --no-verify`
    skips the invocation entirely, so this seam admits only the writes a
    session routes through git's own floor.

New form (the generated cell, joined): invoked by git at commit with no argument: 0 admits the commit · nonzero refuses it

| Clause | Class | Disposition |
|---|---|---|
| "git invokes this hook at commit time with no arguments; exit 0 admits the staged write into governed state, any nonzero exit refuses the commit," | F | stays: the form |
| "and the failing check is named" | B | E, LLR-006: "Run over named steps, as the commit floor runs it, each named step runs leniently: its result is reported" |
| "on stderr." | B | dropped as false of the code: the floor's step lines are the harness's report on standard output; the hook writes no line naming a failing step to standard error |
| "`git commit --no-verify` skips the invocation entirely," | C | leaves the body; a fact about git |
| "so this seam admits only the writes a session routes through git's own floor." | C | leaves the body; rationale |

#### IF-135 (exit-code, CMP-007; LLR-020) in `project-trajectory/hooks/pre-push`

Old body:

    git invokes this hook before a push with the remote name and
    URL on argv and the outgoing ref pairs on stdin; exit 0 releases the push
    and any nonzero exit refuses it, naming the offending range on stderr.
    `git push --no-verify` skips the invocation, so the refusal binds only a
    session that routes through git's own floor.

New form (the generated cell, joined): invoked by git before a push with the remote name and URL as arguments and the outgoing ref pairs on standard input: 0 releases the push · nonzero refuses it

| Clause | Class | Disposition |
|---|---|---|
| "git invokes this hook before a push with the remote name and URL on argv and the outgoing ref pairs on stdin; exit 0 releases the push and any nonzero exit refuses it," | F | stays: the form |
| "naming the offending range on stderr." | B | A-T, LLR-020 gains "A refused push names, on the error stream, the outgoing ref whose range holds the finding."; driven by `tests/test_pre_push_hook.py::test_multi_ref_push_scans_every_ref` |
| "`git push --no-verify` skips the invocation," | C | leaves the body; a fact about git |
| "so the refusal binds only a session that routes through git's own floor." | C | leaves the body; rationale |

#### IF-022 (file, CMP-007; LLR-007) in `docs/stack.ini`

Old body:

    the declared product toolchain a gate run is planned from.
    `[paths]` names the source and test roots; `[product]` the format, lint and
    test commands; `[coverage]` the global floor and the coverage arguments
    appended at a covered tier; `[tiers]` the per-tier test selector;
    `[arch-map] mode` the AST-inventory mode, `symbols` or `files`, and
    `[arch-map] headers` the files outside `[paths] src` whose headers the
    contract scan and the component census read, whitespace-separated;
    `[readability]` the per-change readability measures, `measures` naming
    what runs and `gating` the declared ones whose worsening refuses;
    `[check-suites]` the named sets of checks, one `<name> = <shell line>`
    each, of which docs/process.toml `[required-checks] commit` names the
    one `integrate.py record-checks` runs on a commit, and `[product]
    expected_failure_marker` the text of the strict expected-failure
    marker, matched with whitespace ignored; the named suite and the
    marker have no default, so an absent key or empty value refuses (the
    marker refuses a record-checks run and a refresh alike); and each
    `[step:<name>]` section adds a project step with its `command`, the
    `from-stage` rung it runs at or above, and an optional `layer` and `lane`.
    `{py}`, `{src}`, `{tests}`, `{coverage}` and `{tier}` expand in every
    command. An absent file, section or key falls through to the harness's
    built-in default; a malformed section, an unknown arch-map mode or a step
    shadowing a built-in name exits loudly instead of being dropped, and a step
    whose declared tool is missing is reported as a skip that fails the run
    outside the lenient mode.

New form (the generated cell, joined): the stack profile, INI: [paths] the source and test roots; [product] the format, lint and test commands and expected_failure_marker, the expected-failure marker's text; [coverage] the global floor and the coverage arguments; [tiers] one test selector per tier; [arch-map] mode, symbols or files, and headers, the whitespace-separated files outside the source root; [readability] measures, the measure names to run, and gating, the declared ones that gate; [check-suites] one <name> = <shell line> per named set of checks; and one [step:<name>] section per project step, with its command, its from-stage rung and an optional layer and lane; a command may carry the placeholders {py}, {src}, {tests}, {coverage} and {tier}

| Clause | Class | Disposition |
|---|---|---|
| "the declared product toolchain a gate run is planned from." | B | M, LLR-007: "resolves each step's command from that profile" |
| "`[paths]` names the source and test roots; `[product]` the format, lint and test commands; `[coverage]` the global floor and the coverage arguments" | F | stays: the form |
| "appended at a covered tier;" | B | A-N, LLR-007 gains "The test command carries the profile's coverage arguments at a tier that measures coverage, and none at a tier that does not."; driven by `tests/test_stack_profile.py::test_coverage_threshold_comes_from_the_profile`; `tests/test_stack_profile.py::test_a_tier_measuring_no_coverage_carries_no_coverage_arguments`; N for the second half (the smoke tier); the first test drives the covered half |
| "`[tiers]` the per-tier test selector; `[arch-map] mode` the AST-inventory mode, `symbols` or `files`, and `[arch-map] headers` the files outside `[paths] src`" | F | stays: the form |
| "whose headers the contract scan and the component census read, whitespace-separated;" | B | E, LLR-398: "and every file the scan profile's declared header list names" |
| "`[readability]` the per-change readability measures, `measures` naming what runs and `gating` the declared ones" | F | stays: the form |
| "whose worsening refuses;" | B | E, LLR-256: "The exit is nonzero only for a worsening in a measure the profile declares gating." |
| "`[check-suites]` the named sets of checks, one `<name> = <shell line>` each," | F | stays: the form |
| "of which docs/process.toml `[required-checks] commit` names the one `integrate.py record-checks` runs on a commit," | B | E, LLR-207: "it reads the commit checks and derived test set from the lane's own declarations, with no default" |
| "and `[product] expected_failure_marker` the text of the strict expected-failure marker," | F | stays: the form |
| "matched with whitespace ignored;" | B | E, LLR-368: "after ASCII whitespace is removed from the declared text and file bytes" |
| "the named suite and the marker have no default, so an absent key or empty value refuses" | B | E, LLR-207: "the commit-check declaration is absent or empty" |
| "(the marker refuses a record-checks run" | B | E, LLR-207: "refuses before either checks when either required declaration is unavailable" |
| "and a refresh alike);" | B | E, LLR-368: "both are read from one parse of the tree the verb runs on; every unavailable declaration state names the declaration, key, and cause" |
| "and each `[step:<name>]` section adds a project step with its `command`, the `from-stage` rung it runs at or above," | B | M, LLR-007: "A project step the profile declares joins the plan with its command, from the stage it names" |
| "and an optional `layer` and `lane`." | F | stays: the form |
| "`{py}`, `{src}`, `{tests}`, `{coverage}` and `{tier}` expand in every command." | B | E, LLR-386: "splits every stack.ini step command through it before substituting the placeholders" |
| "An absent file, section or key falls through to the harness's built-in default;" | B | M, LLR-007: "an absent profile, section or key falls back to the harness's built-in reference" |
| "a malformed section, an unknown arch-map mode or a step shadowing a built-in name exits loudly instead of being dropped," | B | E, LLR-008: "Rejects a malformed profile, non-integer coverage threshold, or missing declared binary with a clear loud failure" |
| "and a step whose declared tool is missing is reported as a skip that fails the run outside the lenient mode." | B | E, LLR-006: "A required tool that is absent fails its step, naming the tool, and only the lenient mode reads it as a skip" |

#### IF-068 (file, CMP-007; LLR-495) in `docs/stack.ini`

Old body:

    the `[agent-loop]` section declares the session engine's dials
    in one home instead of a copy per launcher: `model`, the fallback tier used
    when managed routing is off, and `model-map`, the per-phase fallback map
    written `PLAN=...,BUILD=...`. Each dial resolves by the precedence CLI flag,
    then the matching `AGENT_*` environment slot, then this file, then the
    built-in default. A blank value, an absent key, an absent section and an
    unreadable file all fall through rather than failing, and a declared
    worker-count dial is ignored.

New form (the generated cell, joined): [agent-loop]: model, a model tier, and model-map, a per-phase map written PLAN=...,BUILD=...

| Clause | Class | Disposition |
|---|---|---|
| "the `[agent-loop]` section declares the session engine's dials" | F | stays: the form |
| "in one home instead of a copy per launcher:" | C | leaves the body; rationale |
| "`model`, the fallback tier" | F | stays: the form |
| "used when managed routing is off," | B | D7 proposed (docstring prose outside the body, pending the coordinator): which of two selection mechanisms consults the dial: with managed selection on the route decides (LLR-044's enable list); no test drives the managed-on side, and the model dial's own resolution is LLR-495's |
| "and `model-map`, the per-phase fallback map written `PLAN=...,BUILD=...`." | F | stays: the form |
| "Each dial resolves by the precedence CLI flag, then the matching `AGENT_*` environment slot, then this file," | B | M, LLR-495: "each resolve from the command line, else the environment's slot for that dial, else the stack profile's agent-loop section" |
| "then the built-in default." | B | M, LLR-495: "with none of them set there is no model" |
| "A blank value, an absent key, an absent section and an unreadable file all fall through rather than failing," | B | M, LLR-495: "An absent or malformed profile, a profile without the agent-loop section, and a blank value each read as no declaration." |
| "and a declared worker-count dial is ignored." | B | D7 proposed (docstring prose outside the body, pending the coordinator): a retired key nothing reads; no consumer relies on its being read and no test drives the engine's worker count from it |

#### IF-194 (call, CMP-008; LLR-247) in `project-trajectory/scripts/kitlib/provenance.py`

Old body:

    the loop's provenance vocabulary, by importer. `LOOP_TRAILER`
    and `LOOP_SESSION_ENV` name the trailer key and the marker variable.
    `format_loop_trailer(session)` renders the trailer line and raises
    ValueError on a session the grammar refuses; `parse_loop_trailer(message)`
    returns the session the message's LAST `Loop-Session` trailer names, or
    None when it carries none or the last is malformed;
    `loop_trailer_refusal(message, session)` returns a refusal naming the
    commit's subject when the trailer is missing, malformed, or (with a
    session given) names another session, else None. `loop_session()` reads the
    marker, `mark_loop_process()` sets it once per run keeping a well-formed
    inherited one, and `with_loop_trailer(message, session=None)` returns the
    message with the trailer appended to its trailer block when a session is
    given or the marker is set, and unchanged otherwise.
    `loop_writer_commit(message, branch)` is True when the message carries a
    well-formed trailer and a subject one of the loop's own writers composes
    (`LOOP_WRITER_SUBJECTS`) for `branch`; `reclaim_subject(branch)` composes
    the attended re-claim's subject, `reclaim: <branch> (attended)`;
    `loop_lane_window(commits, claimed, branch, boundary)` takes a lane's
    `(sha, message, parents, tree)` records oldest first, whether its claim
    carries the trailer, and a map of each parent outside the range to its
    tree, and returns None for a lane never marked or the records the trailer
    rule judges: those inside the open window, which opens at a loop claim or
    a loop-writer commit and closes at a re-claim (one parent, an unchanged
    tree, this branch's subject, no `Loop-Session` trailer).

New form (the generated cell, joined): request: a session; a commit message, with a session or none; a branch; or a lane's commit records oldest first (each its id, message, parents and tree), whether its claim carries the trailer, and the tree of each parent outside the range; answer: the trailer's key and the marker variable's name; for a session, its one trailer line, refused when the trailer grammar refuses the session; for a message, the session its last trailer names or none, a refusal naming the commit's subject or none, the message with the trailer joined to its trailer block or unchanged, and whether it is one of the loop's writers' commits for a branch; for a branch, the attended re-claim's subject, reclaim: <branch> (attended); for a lane, none when it was never marked, else the records the trailer rule judges

| Clause | Class | Disposition |
|---|---|---|
| "the loop's provenance vocabulary, by importer." | C | leaves the body; what the seam is |
| "`LOOP_TRAILER` and `LOOP_SESSION_ENV`" | S | a binding name: docstring prose outside the body |
| "name the trailer key and the marker variable." | F | stays: the form |
| "`format_loop_trailer(session)`" | S | a binding name: docstring prose outside the body |
| "renders the trailer line" | F | stays: the form |
| "and raises ValueError on a session the grammar refuses;" | B | A-T, LLR-247 gains "a session the trailer grammar refuses being refused"; driven by `tests/test_loop_provenance.py::test_format_and_parse_round_trip` |
| "`parse_loop_trailer(message)`" | S | a binding name: docstring prose outside the body |
| "returns the session the message's LAST `Loop-Session` trailer names, or None when it carries none or the last is malformed;" | B | M, LLR-247: "parsing a message returns its last trailer's session or none" |
| "`loop_trailer_refusal(message, session)`" | S | a binding name: docstring prose outside the body |
| "returns a refusal naming the commit's subject when the trailer is missing, malformed," | B | M, LLR-247: "The refusal names the commit's subject when the trailer is missing, malformed, or names another session" |
| "or (with a session given) names another session," | B | A-T, LLR-247 gains "with no session given, any well-formed trailer passes it"; driven by `tests/test_loop_provenance.py::test_a_trailer_naming_another_session_is_refused_naming_the_subject` |
| "else None." | B | M, LLR-247: "or the refusal finds nothing" |
| "`loop_session()` reads the marker, `mark_loop_process()`" | S | a binding name: docstring prose outside the body |
| "sets it once per run" | B | M, LLR-247: "set the marker in their own process environment once per run" |
| "keeping a well-formed inherited one," | B | A-N, LLR-247 gains "a run that inherits a well-formed marker keeps it, and one that inherits a malformed marker replaces it"; driven by `tests/test_loop_provenance.py::test_marking_a_run_keeps_a_well_formed_inherited_marker_and_replaces_a_malformed_one`; see the breakage table |
| "and `with_loop_trailer(message, session=None)`" | S | a binding name: docstring prose outside the body |
| "returns the message with the trailer appended to its trailer block when a session is given or the marker is set, and unchanged otherwise." | B | A-T, LLR-247 gains "A commit message is given the trailer, joined to its trailer block, when a session is given or the marker is set, and is left unchanged otherwise."; driven by `tests/test_loop_provenance.py::test_the_trailer_joins_the_existing_trailer_block_git_reads`; `tests/test_loop_provenance.py::test_the_handback_close_and_telemetry_writers_carry_the_trailer` |
| "`loop_writer_commit(message, branch)`" | S | a binding name: docstring prose outside the body |
| "is True when the message carries a well-formed trailer and a subject one of the loop's own writers composes (`LOOP_WRITER_SUBJECTS`) for `branch`;" | B | E, LLR-248: "a well-formed trailer and a subject a loop writer composes" |
| "`reclaim_subject(branch)`" | S | a binding name: docstring prose outside the body |
| "composes the attended re-claim's subject, `reclaim: <branch> (attended)`;" | B | E, LLR-248: "The re-claim subject has one composer, which the coordinator's procedure and the reader use." |
| "`loop_lane_window(commits, claimed, branch, boundary)`" | S | a binding name: docstring prose outside the body |
| "takes a lane's `(sha, message, parents, tree)` records oldest first, whether its claim carries the trailer, and a map of each parent outside the range to its tree," | F | stays: the form |
| "and returns None for a lane never marked" | B | E, LLR-248: "a lane never marked has no window" |
| "or the records the trailer rule judges: those inside the open window, which opens at a loop claim or a loop-writer commit and closes at a re-claim (one parent, an unchanged tree, this branch's subject, no `Loop-Session` trailer)." | B | E, LLR-248: "The window opens at a loop claim or a marked loop-writer commit and closes at an attended re-claim with exactly one parent, a tree equal to that parent's, this branch's re-claim subject exactly, and no provenance trailer at all." |

### 2.2 Group 1's rows and cases

**LLR-006** (CLARITY and MEANING; detail 695 to 828 characters). Gains the named-step
rung ("A named-step run builds its steps at the rung it is given, and at every
rung when it is given none."). One existing clause is corrected to the code:
"reports SKIP(missing) with a nonzero exit when a required tool is absent"
becomes "A required tool that is absent fails its step, naming the tool, and
only the lenient mode reads it as a skip": outside the lenient mode the
harness reports the step `FAIL` with `command ... not found` (or `module(s)
... not importable`), never `SKIP(missing)`, which is what SR-006's
acceptance criteria state ("fails the gate with guidance ..., degraded to a
reported SKIP only under the explicit lenient mode"). Clause to test (TC-006;
`tests/test_check_harness.py` module-tagged):

| Clause | Test |
|---|---|
| builds the plan per gate and tier | `tests/test_check_harness.py::test_step_plan_wiring` |
| an absent required tool fails its step, naming it | `tests/test_check_harness.py::test_missing_command_is_designed_failure` (`FAIL`, `not found`) |
| only the lenient mode reads it as a skip | same test (lenient `SKIP`); `tests/test_stack_profile.py::test_run_step_missing_tool_is_skip_not_block` |
| the plan listing still names every step | `tests/test_check_harness.py::test_the_plan_listing_names_a_step_whose_tool_is_absent` (new) |
| a gate run reports each step's result | `tests/test_check_harness.py::test_jobs_parallel_plan_matches_sequential` |
| exits 0 on its PASS line when no step fails | `tests/test_check_harness.py::test_minimal_project_passes` |
| nonzero on its FAIL line when any step fails | `tests/test_check_harness.py::test_failing_test_fails_the_harness` |
| named steps run leniently, each result reported | `tests/test_check_harness.py::test_run_steps_reports_every_failure` |
| a missing tool skips without failing the named run | `tests/test_stack_profile.py::test_run_step_missing_tool_is_skip_not_block` |
| the named run exits nonzero when a named step fails, 0 otherwise | `test_run_steps_reports_every_failure`; `test_run_steps_batch_passes_on_clean_project` |
| a name no step carries fails the run naming it | `tests/test_check_harness.py::test_run_steps_unknown_name_fails_loudly` |
| the named-step rung (new) | `tests/test_check_harness.py::test_step_stage_honours_an_explicit_stage` |
| "The work-branch lane skip is LLR-141 ..." | a pointer, not a clause |

**LLR-007** (CLARITY; 377 to 503). Gains "The test command carries the
profile's coverage arguments at a tier that measures coverage, and none at a
tier that does not." Clause to test (TC-007; `tests/test_stack_profile.py`
module-tagged): the format, lint and test commands
(`test_list_reflects_a_swapped_command`, `test_tier_expression_threads_through_to_the_test_step`,
`test_run_step_executes_the_resolved_path`); the tier selectors
(`test_tier_expression_threads_through_to_the_test_step`); the coverage
settings and the covered tier's arguments (`test_coverage_threshold_comes_from_the_profile`);
none at the smoke tier (`test_a_tier_measuring_no_coverage_carries_no_coverage_arguments`, new);
the architecture-map mode (`test_arch_map_invalid_mode_fails_loudly`); each
step's command from the profile (`test_profile_missing_binary_hits_the_run_step_guard`,
`test_reference_profile_matches_builtin_plan_every_tier`); a project step from
its stage (`test_extra_step_is_stage_scoped`); an absent profile, section or
key (`test_absent_profile_list_matches_reference_profile`, `test_list_reflects_a_swapped_command`).

**LLR-020** (CLARITY; 273 to 371). Gains "A refused push names, on the error
stream, the outgoing ref whose range holds the finding."; "under
privacy-check" becomes "with the privacy check on" (a file's name scrubbed).
Clause to test (TC-020; `tests/test_pre_push_hook.py` module-tagged): a secret
(`test_secrets_floor_blocks_a_key_in_range`); a private identity
(`test_lint_layer_blocks_before_reviewer`); the ref named
(`test_multi_ref_push_scans_every_ref`); no scripts directory: exit 1, the
repair steps named, the scan neither run nor skipped
(`test_pre_push_honors_kit_scripts_dir`;
`test_with_no_kit_scripts_the_push_is_refused_with_exit_1_and_nothing_scanned`, new:
the earlier test asserted a nonzero exit, not 1, and no test showed the scan
not run).

**LLR-247** (CLARITY; 858 to 1,216). Gains: a session the trailer grammar
refuses is refused when rendered; with no session given any well-formed
trailer passes the refusal; a message is given the trailer, joined to its
trailer block, when a session is given or the marker is set, and is left
unchanged otherwise; a run keeps a well-formed inherited marker and replaces a
malformed one. "the harness's loop-trailer check" becomes "the harness's
trailer check" (a flag's name scrubbed). Clause to test (TC-242;
`tests/test_loop_provenance.py` module-tagged):

| Clause | Test |
|---|---|
| the rule lives in the shared package | every test of `tests/test_loop_provenance.py` reads it there (`from kitlib import provenance`) |
| which imports no sibling script | `tests/test_bootstrap.py::test_bootstrap_imports_only_the_common_package` |
| the trailer key and the marker variable | `test_the_trailer_joins_the_existing_trailer_block_git_reads`; `test_a_child_the_loops_main_entry_starts_sees_the_marker` |
| one trailer line; a refused session is refused (new) | `test_format_and_parse_round_trip` |
| parsing returns the last trailer's session or none | `test_the_last_trailer_wins`; `test_a_missing_trailer_is_refused_naming_the_subject` |
| the refusal names the subject: missing, malformed, another session | `test_a_missing_trailer_is_refused_naming_the_subject`; `test_a_malformed_trailer_is_refused_naming_the_subject`; `test_a_trailer_naming_another_session_is_refused_naming_the_subject` |
| with no session given any well-formed trailer passes (new) | `test_a_trailer_naming_another_session_is_refused_naming_the_subject` |
| the trailer joined, or the message unchanged (new) | `test_the_trailer_joins_the_existing_trailer_block_git_reads`; `test_the_handback_close_and_telemetry_writers_carry_the_trailer` |
| the trailer check: 0 unmarked or clean, 1 printing the refusal | `test_the_trailer_check_exits_1_printing_the_refusal_only_for_a_marked_bad_message` (new: the hook tests asserted git's nonzero exit, not 1); `tests/test_pre_commit_hook.py::test_commit_msg_hook_holds_a_loop_commit_to_its_provenance_trailer` |
| the dispatcher's run and the loop's main entry set the marker, children inherit it | `test_a_child_the_dispatcher_starts_sees_the_marker`; `test_a_child_the_loops_main_entry_starts_sees_the_marker` |
| outside interactive mode | **no test** (section 16) |
| once per run, never in a launcher script, not a person's shell | `test_a_child_the_loops_main_entry_starts_sees_the_marker`; `test_the_launcher_scripts_never_set_the_marker` |
| an inherited marker kept or replaced (new) | `test_marking_a_run_keeps_a_well_formed_inherited_marker_and_replaces_a_malformed_one` |

**Cases amended** (text only): TC-006's method and expected, which said only
"a missing required tool fails with SKIP(missing)", now state each LLR-006
clause its tests drive; TC-007's, which named the profile's file, now state
the commands, the selectors, the coverage tiers, the mode, the project step
and the fallbacks; TC-020's state the leaks, the named ref and the exact
refusal; TC-242's method gains the inherited marker, the unchanged message and
the trailer check's exit codes, its expected the one-marker rule, and "the
commit-msg hook" becomes "the commit-message hook".

### 2.3 Group 1's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage
of the code it drives (a byte-exact replace, the module's bytecode cleared,
one test by node id, the source restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| coverage arguments joined at every tier | `test_a_tier_measuring_no_coverage_carries_no_coverage_arguments` | `AssertionError:   - tests+coverage   [product] [>=DevStg-Impl]  <python> -m pytest -q --cov=src --cov-fail-un` | 1 failed in 4.06s |
| the plan listing drops a step whose tool is absent | `test_the_plan_listing_names_a_step_whose_tool_is_absent` | `AssertionError: Plan at stage all (tier all):` | 1 failed in 4.47s |
| an inherited well-formed marker is replaced | `test_marking_a_run_keeps_a_well_formed_inherited_marker_and_replaces_a_malformed_one` | `AssertionError: assert ('20261129T143723Z-3454ab' == '20260926T101500Z-a1b2c3'` | 1 failed in 0.33s |
| a malformed inherited marker is kept | `test_marking_a_run_keeps_a_well_formed_inherited_marker_and_replaces_a_malformed_one` | `AssertionError: assert ('not a session!' != 'not a session!')` | 1 failed in 0.33s |
| the hook goes on past an unfound scripts directory | `test_with_no_kit_scripts_the_push_is_refused_with_exit_1_and_nothing_scanned` | `AssertionError: pre-push: cannot find the kit scripts dir (KIT_SCRIPTS_DIR or scripts/)` | 1 failed in 6.14s |
| the trailer check exits 2 on a refusal | `test_the_trailer_check_exits_1_printing_the_refusal_only_for_a_marked_bad_message` | `AssertionError: check: REFUSED - commit 'fix the widget' carries no Loop-Session trailer - a commit the loop makes ends with `Loop-Session: <session>`` | 1 failed in 0.44s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 1 commit" -->

### 2.4 Group 1's items for the coordinator

- **D7 proposals** (kept as docstring prose outside the bodies): IF-040
  "concurrently"; IF-144's location clause; IF-068's "used when managed
  routing is off" and "a declared worker-count dial is ignored" (section 15).
- **An undriven clause in a touched row**: LLR-247's "outside interactive
  mode" (the dispatcher's run and the loop's main entry set the marker outside
  interactive mode); no test runs either in interactive mode and reads the
  marker. Cut, or test (section 16).
- **SR-006's text** says the harness reports `SKIP(missing)` for an absent
  required tool; the code reports `FAIL` outside the lenient mode, as SR-006's
  own acceptance criteria say. SR-006 is not amended here (found, not fixed).

## 3. Group 2: the documentation, budget, stub, reference, coverage, figure and need-form checks

### 3.1 The bodies

#### IF-002 (exit-code, CMP-007; LLR-012) in `project-trajectory/scripts/check_docs.py`

Old body:

    LLR-012's obligation delivered as a CLI here. Exits 1 on a
    broken intra-repo link, a root-README finding, or — under
    `--strict-orphans` — a genuine orphan, and 0 otherwise; every other class
    this scan reports (orphan warnings, the staleness hint, the status-surface
    structure warnings) prints and never touches the exit code. An absent
    optional input is a clean skip, not a failure, so a fresh scaffold passes.

New form (the generated cell, joined): 0 pass · 1 a broken link, a root README finding, or an orphan under the strict-orphans flag

| Clause | Class | Disposition |
|---|---|---|
| "LLR-012's obligation delivered as a CLI here." | C | leaves the body; a requirement citation |
| "Exits 1 on a broken intra-repo link," | B | M, LLR-012: "A dead intra-repository link or an absent project-vision tag fails" |
| "a root-README finding (the vision tag absent)" | B | M, LLR-012: "A dead intra-repository link or an absent project-vision tag fails" |
| "a root-README finding (the vision tag repeated)" | B | E, SR-158: "an absent or repeated vision declaration" |
| "a root-README finding (a need citation)" | B | A-T, LLR-012 gains "a root README citing a need the needs registry lacks, or leaving one of its Must or Should needs uncited"; driven by `tests/test_check_docs.py::test_inventory_uncovered_must_fails_by_default`; `tests/test_check_docs.py::test_inventory_bad_citation_fails` |
| "or — under `--strict-orphans` — a genuine orphan," | B | E, SR-158: "orphans gating only under their declared strict flag" |
| "(genuine: outside the declared orphan classes)" | B | M, LLR-012: "with the declared orphan allowlist as the reviewed carve-out" |
| "and 0 otherwise;" | B | M, LLR-012: "a clean document set passes" |
| "every other class this scan reports (orphan warnings," | B | M, LLR-012: "A document no link path reaches from an entry document is an orphan, which warns unless orphans are made strict" |
| "the staleness hint," | B | M, LLR-012: "In its staleness mode it hints at each document that links a file other than a document committed more recently than itself, and only warns" |
| "the status-surface structure warnings) prints and never touches the exit code." | B | A-T, LLR-012 gains "its warnings on the status page's structure never fail the run"; driven by `tests/test_check_docs.py::test_status_budget_warns_but_never_fails` |
| "An absent optional input is a clean skip, not a failure," | B | E, LLR-516: "each checker exits 0 and prints a line naming what it found absent" |
| "so a fresh scaffold passes." | C | leaves the body; rationale |

#### IF-030 (file, CMP-009; LLR-012) in `docs/README.md`

Old body:

    the hand-written documentation tree, offered as one navigable
    set — the repo's root-level `*.md` files plus everything under `docs/`.
    Every intra-repo link and same-file anchor in it must resolve; a doc no path
    reaches from an entry root is an orphan unless a declared orphan class
    covers it; the root README carries the singleton `PROJECT-VISION:` tag
    exactly once and cites every Must/Should stakeholder need; and a doc linking
    a non-doc file committed more recently than the doc itself is reported as a
    staleness hint. A broken link and a missing or duplicated vision tag are
    hard findings; an orphan warns; the staleness hint never reaches an exit
    code. History under `docs/archive/` is exempt from the orphan and staleness
    rules and link-checked like everything else.

New form (the generated cell, joined): the hand-written documentation set: the root Markdown files and everything under the documentation directory, offered as one navigable set, the root README carrying the singleton PROJECT-VISION: tag

| Clause | Class | Disposition |
|---|---|---|
| "the hand-written documentation tree, offered as one navigable set — the repo's root-level `*.md` files plus everything under `docs/`." | F | stays: the form |
| "Every intra-repo link" | B | M, LLR-012: "Resolves intra-repository links" |
| "and same-file anchor in it must resolve;" | B | A-T, LLR-012 gains "a link's anchor must name a heading of the document it points into"; driven by `tests/test_check_docs.py::test_broken_anchor_fails` |
| "a doc no path reaches from an entry root is an orphan" | B | A-T, LLR-012 gains "A document no link path reaches from an entry document is an orphan"; driven by `tests/test_check_docs.py::test_orphan_warns_by_default_and_fails_when_strict`; `tests/test_check_docs.py::test_reachable_doc_is_not_orphan` |
| "unless a declared orphan class covers it;" | B | M, LLR-012: "with the declared orphan allowlist as the reviewed carve-out" |
| "the root README carries the singleton `PROJECT-VISION:` tag" | B | M, LLR-012: "requires the project-vision tag" |
| "exactly once" | B | E, SR-158: "an absent or repeated vision declaration" |
| "and cites every Must/Should stakeholder need;" | B | A-T, LLR-012 (the README need clause, above); driven by `tests/test_check_docs.py::test_inventory_uncovered_must_fails_by_default` |
| "and a doc linking a non-doc file committed more recently than the doc itself is reported as a staleness hint." | B | A-T, LLR-012 gains "In its staleness mode it hints at each document that links a file other than a document committed more recently than itself, and only warns"; driven by `tests/test_check_docs.py::test_staleness_prints_hint_not_warn` |
| "A broken link and a missing" | B | M, LLR-012: "A dead intra-repository link or an absent project-vision tag fails" |
| "or duplicated vision tag are hard findings;" | B | E, SR-158: "an absent or repeated vision declaration" |
| "an orphan warns;" | B | M, LLR-012: "A document no link path reaches from an entry document is an orphan, which warns unless orphans are made strict" |
| "the staleness hint never reaches an exit code." | B | M, LLR-012: "In its staleness mode it hints at each document that links a file other than a document committed more recently than itself, and only warns" |
| "History under `docs/archive/` is exempt from the orphan and staleness rules" | B | A-T, LLR-012 gains "A document under the archive directory is never an orphan and draws no staleness hint, while its links are checked like any other."; driven by `tests/test_check_docs.py::test_archive_doc_not_orphaned_but_live_doc_is`; `tests/test_check_docs.py::test_archive_stale_hint_suppressed_but_live_still_hinted` |
| "and link-checked like everything else." | B | A-T, LLR-012 (the archive clause, above); driven by `tests/test_check_docs.py::test_archive_broken_link_still_fails` |

#### IF-003 (exit-code, CMP-007; LLR-013) in `project-trajectory/scripts/check_flows.py`

Old body:

    the harness runs this CLI as one gate step and reads its exit
    code: 0 the Runtime flows section is present, carries at least `--require`
    mermaid diagrams, every diagram cites an SR or LLR id, and every cited
    SR/LLR/SN/TC id exists in the registries; 1 any of those fails, with one
    `check_flows: FAIL - ...` line per problem naming it; 2 a usage error. A
    missing doc and a doc whose section heading was deleted both fail — the
    document TITLE does not satisfy the heading — so the step cannot pass by
    finding nothing to check. `-000` placeholder ids satisfy the cites-an-id
    rule and are never validated, until `--no-placeholders` flags them instead.

New form (the generated cell, joined): 0 pass · 1 findings · 2 usage

| Clause | Class | Disposition |
|---|---|---|
| "the harness runs this CLI as one gate step and reads its exit code:" | C | leaves the body; who calls it |
| "0 the Runtime flows section is present, carries at least `--require` mermaid diagrams, every diagram cites an SR or LLR id, and every cited SR/LLR/SN/TC id exists in the registries; 1 any of those fails" | B | M, LLR-013: "a malformed flow fails and a conformant document passes" |
| "(the section is present)" | B | A-T, LLR-013 gains "The document must hold a section headed Runtime flows inside it, the document's own title not counting;"; driven by `tests/test_check_flows.py::test_missing_section_fails`; `tests/test_check_flows.py::test_titled_runtime_flows_with_deleted_section_fails` |
| "(carries at least `--require` mermaid diagrams)" | B | A-N, LLR-013 gains "that section must hold at least the required number of mermaid diagrams, one unless more are required;"; driven by `tests/test_check_flows.py::test_fewer_diagrams_than_required_fails`; see the breakage table |
| "(every diagram cites an SR or LLR id)" | B | A-T, LLR-013 gains "each diagram must cite a requirement or design-row id;"; driven by `tests/test_check_flows.py::test_diagram_without_ids_fails` |
| "(every cited SR/LLR/SN/TC id exists in the registries)" | B | A-T, LLR-013 gains "and every id it cites must exist in the registries."; driven by `tests/test_check_flows.py::test_unknown_id_fails` |
| "with one `check_flows: FAIL - ...` line per problem naming it;" | B | A-T, LLR-013 gains "Each problem fails the run on a line of its own naming it."; driven by `tests/test_check_flows.py::test_unknown_id_fails` |
| "2 a usage error." | F | stays: the form |
| "A missing doc" | B | E, LLR-516: "the runtime-flows check's document is what it checks, so its absence fails the run naming the document rather than passing over nothing" |
| "and a doc whose section heading was deleted both fail — the document TITLE does not satisfy the heading —" | B | A-T, LLR-013 (the section clause, above); driven by `tests/test_check_flows.py::test_titled_runtime_flows_with_deleted_section_fails` |
| "so the step cannot pass by finding nothing to check." | C | leaves the body; rationale |
| "`-000` placeholder ids satisfy the cites-an-id rule and are never validated," | B | A-T, LLR-013 gains "A placeholder id satisfies the citing rule and is not looked up, unless the no-placeholders mode is set, which reports each one as a finding."; driven by `tests/test_check_flows.py::test_fresh_scaffold_template_section_passes` |
| "until `--no-placeholders` flags them instead." | B | A-T, LLR-013 (the placeholder clause, above); driven by `tests/test_registry_checks.py::test_check_flows_no_placeholders_flags_cited_000`; untagged: the test gains TC-013's tag |

#### IF-029 (file, CMP-009; LLR-013) in `docs/runtime-flows.md`

Old body:

    the authored runtime-flow narrative, read as a checked
    structure. A heading named "Runtime flows" INSIDE the document opens the
    section (the document title does not count), the section holds at least one
    fenced mermaid diagram, and every diagram cites at least one SR or LLR id
    that exists in the registries. A cited `-000` placeholder id satisfies the
    citation rule and is never resolved, so a fresh scaffold passes from the start; the
    no-placeholders mode instead flags every such cite. Each heading owning a
    mermaid fence is one titled flow, which is the unit the dashboard embeds
    and the export summarizes.

New form (the generated cell, joined): the authored runtime-flow document, read as a checked structure: a heading named Runtime flows inside the document opens the section; the section holds fenced mermaid diagrams, each citing requirement or design-row ids; each heading owning a mermaid fence is one titled flow

| Clause | Class | Disposition |
|---|---|---|
| "the authored runtime-flow narrative, read as a checked structure." | F | stays: the form |
| "A heading named "Runtime flows" INSIDE the document opens the section" | F | stays: the form |
| "(the document title does not count)," | B | A-T, LLR-013 (the section clause); driven by `tests/test_check_flows.py::test_titled_runtime_flows_with_deleted_section_fails` |
| "the section holds at least one fenced mermaid diagram," | B | A-T, LLR-013 (the required-diagrams clause: one by default); driven by `tests/test_check_flows.py::test_missing_section_fails`; `tests/test_check_flows.py::test_fewer_diagrams_than_required_fails` |
| "and every diagram cites at least one SR or LLR id" | B | A-T, LLR-013 (the citing clause); driven by `tests/test_check_flows.py::test_diagram_without_ids_fails` |
| "that exists in the registries." | B | A-T, LLR-013 (the existence clause); driven by `tests/test_check_flows.py::test_unknown_id_fails` |
| "A cited `-000` placeholder id satisfies the citation rule and is never resolved," | B | A-T, LLR-013 (the placeholder clause); driven by `tests/test_check_flows.py::test_fresh_scaffold_template_section_passes` |
| "so a fresh scaffold passes from the start;" | C | leaves the body; rationale |
| "the no-placeholders mode instead flags every such cite." | B | A-T, LLR-013 (the placeholder clause); driven by `tests/test_registry_checks.py::test_check_flows_no_placeholders_flags_cited_000` |
| "Each heading owning a mermaid fence is one titled flow," | F | stays: the form |
| "which is the unit the dashboard embeds and the export summarizes." | C | leaves the body; who reads it |

#### IF-004 (stdout, CMP-007; LLR-014) in `project-trajectory/scripts/check_perf.py`

Old body:

    the harness runs this CLI as one gate step and reads what it
    prints. Every budget that is not clean gets one line — `check_perf:
    <status> - <PB-ID> <metric>: <reason>` — naming its absolute or regression
    verdict and the measured number against the budget or the baseline band; a
    `Gate=fail` budget with no measurement this run is reported WARN rather
    than passing over in silence. The run then closes on exactly one summary
    line, `check_perf: OK - <summary>` or `check_perf: FAIL - <summary>`. The
    vacuous cases speak in the same voice rather than printing nothing: no
    budget rows is `OK - no performance budgets to compare`, and budgets with
    no metrics file is `SKIP -` naming the path the product measurement step
    owes.

New form (the generated cell, joined): one line per budget that fails or warns, check_perf: <status> - <PB-ID> <metric>: <reason>; then one summary line, check_perf: OK - <summary> or check_perf: FAIL - <summary>; with no budget rows the one line check_perf: OK - no performance budgets to compare, and with no metrics file one check_perf: SKIP - line naming where the metrics were expected

| Clause | Class | Disposition |
|---|---|---|
| "the harness runs this CLI as one gate step and reads what it prints." | C | leaves the body; who calls it |
| "Every budget that is not clean gets one line — `check_perf: <status> - <PB-ID> <metric>: <reason>` —" | B | M, LLR-014: "Each in-tier budget that fails or warns prints a line naming its status, its budget id, its metric and the reason" |
| "naming its absolute or regression verdict" | B | M, LLR-014: "its metric and the reason" |
| "and the measured number against the budget or the baseline band;" | B | dropped as false of the code: the reason names the budget or the baseline it was compared with, never the measured value (the comparator's reason text; the report's table carries the measured value) |
| "a `Gate=fail` budget with no measurement this run is reported WARN" | B | M, LLR-014: "A fail-level budget with no measurement this run prints a WARN line naming it and marked as a skip" |
| "rather than passing over in silence." | C | leaves the body; rationale |
| "The run then closes on exactly one summary line, `check_perf: OK - <summary>` or `check_perf: FAIL - <summary>`." | B | M, LLR-014: "The run closes on an OK or FAIL summary line counting the in-tier budgets, the failures, the warnings and the skips" |
| "The vacuous cases speak in the same voice rather than printing nothing:" | C | leaves the body; rationale |
| "no budget rows is `OK - no performance budgets to compare`," | B | M, LLR-014: "a project with no budget rows prints one OK line saying so" |
| "and budgets with no metrics file is `SKIP -` naming the path the product measurement step owes." | B | M, LLR-014: "budgets with no metrics file print one SKIP line naming where the metrics were expected" |

#### IF-147 (exit-code, CMP-007; LLR-014) in `project-trajectory/scripts/check_perf.py`

Old body:

    the gate verdict the harness reads back from this CLI. 0
    covers every non-breaching outcome — no budget rows at all, budgets with no
    metrics file, a clean comparison, and any number of WARN or SKIP results,
    including a `Gate=fail` budget this run did not measure. 1 is returned only
    when at least one in-tier result is FAIL: a `Gate=fail` budget past its
    absolute budget for its `Direction`, or regressed beyond its `Tolerance`
    band against the committed baseline. The `--update-baseline` writer arm
    compares nothing and returns 1 when there are no metrics to write from.

New form (the generated cell, joined): 0 OK, SKIP or WARN · 1 a fail-level budget breached in the run tier, or the baseline update with no metrics

| Clause | Class | Disposition |
|---|---|---|
| "the gate verdict the harness reads back from this CLI." | C | leaves the body; who calls it |
| "0 covers every non-breaching outcome — no budget rows at all, budgets with no metrics file," | B | A-T, LLR-014 gains "A run with no budget rows, or with budgets and no metrics file, exits 0."; driven by `tests/test_check_perf.py::test_no_real_budgets_passes`; `tests/test_check_perf.py::test_budgets_present_but_no_metrics_skips` |
| "a clean comparison, and any number of WARN or SKIP results, including a `Gate=fail` budget this run did not measure." | B | M, LLR-014: "A comparison exits 1 only when an in-tier budget fails, and 0 for every other outcome, warnings and skips included" |
| "1 is returned only when at least one in-tier result is FAIL:" | B | M, LLR-014: "A comparison exits 1 only when an in-tier budget fails" |
| "a `Gate=fail` budget past its absolute budget for its `Direction`," | B | A-T, LLR-014 gains "A measured value breaches its absolute budget when it is above it for a lower-better budget and below it for a higher-better one."; driven by `tests/test_check_perf.py::test_evaluate_covers_absolute_regression_tier_and_skip` |
| "or regressed beyond its `Tolerance` band against the committed baseline." | B | M, LLR-014: "the committed baseline and fails beyond tolerance at the row's block or warn level" |
| "The `--update-baseline` writer arm compares nothing" | B | M, LLR-014: "The baseline update compares nothing" |
| "and returns 1 when there are no metrics to write from." | B | M, LLR-014: "with no metrics to write from it prints that it cannot update the baseline, naming where the metrics were expected, and exits 1" |

#### IF-167 (file, CMP-007; LLR-014) in `project-trajectory/scripts/check_perf.py`

Old body:

    `docs/test/perf-report.md`, rewritten whole by every run that
    reaches a comparison and written by no other — the no-budgets, no-metrics
    and `--update-baseline` arms return before it. `--report` moves the path
    and changes nothing else. It carries one table row per in-tier budget —
    status, PB id, metric, measured, baseline, delta against baseline, budget,
    direction, gate — then a findings list naming the reason for each FAIL and
    WARN. A regenerated composite; the reviewed truth is the budgets registry
    and the baseline diff.

New form (the generated cell, joined): the performance report, Markdown: one table row per in-tier budget giving its status, budget id, metric, measured value, baseline, delta against the baseline, budget, direction and gate; then a findings list naming the reason for each failing and each warning budget

| Clause | Class | Disposition |
|---|---|---|
| "`docs/test/perf-report.md`," | C | leaves the body; the path: becomes the class |
| "rewritten whole" | B | A-N, LLR-014 gains "The report is written whole, replacing any earlier one,"; driven by `tests/test_check_perf.py::test_the_report_is_rewritten_whole_at_the_location_given`; see the breakage table |
| "by every run that reaches a comparison" | B | M, LLR-014: "A run that reaches a comparison writes the performance report" |
| "and written by no other — the no-budgets, no-metrics and `--update-baseline` arms return before it." | B | M, LLR-014: "the no-budgets, no-metrics and baseline-update runs write no report" |
| "`--report` moves the path and changes nothing else." | B | A-N, LLR-014 gains "at the location the run is given, else at its default location."; driven by `tests/test_check_perf.py::test_the_report_is_rewritten_whole_at_the_location_given`; see the breakage table |
| "It carries one table row per in-tier budget — status, PB id, metric, measured, baseline, delta against baseline, budget, direction, gate — then a findings list naming the reason for each FAIL and WARN." | F | stays: the form |
| "A regenerated composite;" | F | stays: the form |
| "the reviewed truth is the budgets registry and the baseline diff." | C | leaves the body; rationale |

#### IF-031 (file, CMP-006; LLR-014) in `docs/requirements/performance-budgets.csv`

Old body:

    the performance-budget registry as a CSV medium. One row
    per budget under the header `PB-ID, Metric, Refs, Budget, Unit,
    Tolerance, Direction, Tier, Gate, Owner, Notes`; `Refs` back-links the
    SR, LLR or module path the budget bounds and an unknown ref is a
    finding; `Direction` is `lower-better` or `higher-better`; `Gate` is
    `warn` or `fail`; `Tier` names the run tier the budget is compared in
    (Smoke, Full or Release). The comparator reads each in-tier row
    against the measured-metrics JSON and the committed baseline; a
    `-000` id is the shipped example and inert; an absent file is no
    budgets. This leading `#` block is a comment header every kit reader
    strips before the header row, never data.

New form (the generated cell, joined): the performance-budget registry, comma-separated: a leading # comment block, then the header PB-ID, Metric, Refs, Budget, Unit, Tolerance, Direction, Tier, Gate, Owner, Notes and one row per budget; Refs names the requirement or design rows the budget bounds; Direction is lower-better or higher-better; Gate is warn or fail; Tier is the run tier it is compared in, Smoke, Full or Release

| Clause | Class | Disposition |
|---|---|---|
| "the performance-budget registry as a CSV medium. One row per budget under the header `PB-ID, Metric, Refs, Budget, Unit, Tolerance, Direction, Tier, Gate, Owner, Notes`;" | F | stays: the form |
| "`Refs` back-links the SR, LLR" | F | stays: the form |
| "or module path the budget bounds" | B | dropped as false of the code: a module path no longer resolves: each Refs entry must be a real requirement or design-row id (LLR-005) |
| "and an unknown ref is a finding;" | B | E, LLR-005: "an unresolvable or empty Refs is a finding" |
| "`Direction` is `lower-better` or `higher-better`; `Gate` is `warn` or `fail`; `Tier` names the run tier the budget is compared in (Smoke, Full or Release)." | F | stays: the form |
| "The comparator reads each in-tier row against the measured-metrics JSON and the committed baseline;" | B | M, LLR-014: "Compares the measured metrics to the declared budgets and the committed baseline" |
| "a `-000` id is the shipped example and inert;" | B | M, LLR-014: "the example row being no budget" |
| "an absent file is no budgets." | B | M, LLR-014: "an absent registry holding none" |
| "This leading `#` block is a comment header" | F | stays: the form |
| "every kit reader strips before the header row, never data (the comparator)" | B | M, LLR-014: "It reads the budget registry's rows past the registry's leading comment block" |
| "every kit reader strips before the header row, never data (the owner's own readers)" | C | leaves the body; the owner's readers are not across this seam, whose far side is the comparator alone |

#### IF-006 (exit-code, CMP-007; LLR-016) in `project-trajectory/scripts/check_stubs.py`

Old body:

    LLR-016's obligation delivered as a CLI here. It lists the
    public symbols whose bodies do nothing, writes a composite report, and
    prints one WARN line per finding. WARN-FIRST: findings exit 0, and only
    `--strict` turns the same findings into exit 1, because the real call is the
    human inspection the criterion names and a legitimately tiny pure function
    must not be mistaken for an unfinished one. A stub's shape is
    language-specific, so this ships product-layer, outside the required floor —
    a repo that does not wire it pays nothing.

New form (the generated cell, joined): 0 pass or warn · 1 a stub found under the strict flag

| Clause | Class | Disposition |
|---|---|---|
| "LLR-016's obligation delivered as a CLI here." | C | leaves the body; a requirement citation |
| "It lists the public symbols whose bodies do nothing," | B | M, LLR-016: "for public functions, and the public methods of public classes, whose body after an optional docstring is only a pass statement, only raises the not-implemented error, is only an ellipsis or only a return of nothing, or holds the docstring alone" |
| "writes a composite report," | B | A-T, LLR-016 gains "Each run writes a report listing each stub it found and the shape of its body."; driven by `tests/test_check_stubs.py::test_stub_flagged_but_warn_first` |
| "and prints one WARN line per finding." | B | M, LLR-016: "without it each stub prints a warning line" |
| "WARN-FIRST: findings exit 0," | B | M, LLR-016: "without it each stub prints a warning line and the run exits 0" |
| "and only `--strict` turns the same findings into exit 1," | B | M, LLR-016: "Under its strict mode a detected stub fails the run with exit 1" |
| "because the real call is the human inspection the criterion names and a legitimately tiny pure function must not be mistaken for an unfinished one." | C | leaves the body; rationale |
| "A stub's shape is language-specific, so this ships product-layer, outside the required floor — a repo that does not wire it pays nothing." | C | leaves the body; where it is wired, and why |

#### IF-026 (file, CMP-006; LLR-016) in `project-trajectory/scripts/README.md`

Old body:

    the same root read as the STUB-DETECTION surface, by an
    independent walk. Each `*.py` offers its public functions and methods, and
    one whose body after an optional docstring does nothing at all is listed.
    Warn-first: found stubs exit zero, and only the strict flag makes them fail,
    so a legitimately tiny function is never mistaken for an unfinished one.

New form (the generated cell, joined): the source root read as the stub-detection surface: each Python file offers its public functions and methods

| Clause | Class | Disposition |
|---|---|---|
| "the same root read as the STUB-DETECTION surface," | F | stays: the form |
| "by an independent walk." | C | leaves the body; how it is read |
| "Each `*.py` offers its public functions and methods," | F | stays: the form |
| "and one whose body after an optional docstring does nothing at all is listed." | B | M, LLR-016: "whose body after an optional docstring is only a pass statement, only raises the not-implemented error, is only an ellipsis or only a return of nothing, or holds the docstring alone" |
| "Warn-first: found stubs exit zero," | B | M, LLR-016: "without it each stub prints a warning line and the run exits 0" |
| "and only the strict flag makes them fail," | B | M, LLR-016: "Under its strict mode a detected stub fails the run with exit 1" |
| "so a legitimately tiny function is never mistaken for an unfinished one." | C | leaves the body; rationale |

#### IF-008 (stdout, CMP-007; LLR-038) in `project-trajectory/scripts/check_doc_refs.py`

Old body:

    LLR-038's obligation delivered as a CLI here. Prints the
    dangling findings it can defend, the untraced count it cannot, and the
    per-tier totals, naming every finding by `file:line` and the token at
    fault. WARN-FIRST: the run exits 0 with findings printed unless `--strict`,
    which gates on DANGLING alone — an untraced path is counted and reported and
    never gates. A tier with no scannable input skips cleanly rather than
    failing, so a non-Python stack and a scaffold with no registries both pass.

New form (the generated cell, joined): on standard error, one check_doc_refs: WARN - line per dangling finding, naming its file and line and the token at fault; on standard output, a line saying the symbol tier is skipped when there is no symbol inventory, then one summary line, check_doc_refs: OK - ... or check_doc_refs: <n> dangling reference(s), each giving the untraced count when there is one

| Clause | Class | Disposition |
|---|---|---|
| "LLR-038's obligation delivered as a CLI here." | C | leaves the body; a requirement citation |
| "Prints the dangling findings it can defend," | B | M, LLR-038: "Each dangling finding is printed naming the token at fault" |
| "the untraced count it cannot," | B | M, LLR-038: "the untraced count is printed on every run" |
| "and the per-tier totals," | B | dropped as false of the code: the run prints one dangling count across the tiers, never a total per tier |
| "naming every finding by `file:line` and the token at fault." | F | stays: the form |
| "WARN-FIRST: the run exits 0 with findings printed unless `--strict`," | B | M, LLR-038: "It is warn-first, exiting 0 with its findings printed" |
| "which gates on DANGLING alone — an untraced path is counted and reported and never gates." | B | M, LLR-038: "its strict mode exits 1 on a dangling finding, an untraced path never gating" |
| "A tier with no scannable input skips cleanly rather than failing (the symbol tier)" | B | M, LLR-038: "With no scanned inventory (the files mode) the symbol tier skips cleanly while the path tier still runs" |
| "(a scaffold with no registries)" | B | E, LLR-516: "run on a project tree holding none of its optional inputs, each checker exits 0 and prints a line naming what it found absent" |
| "so a non-Python stack and a scaffold with no registries both pass." | C | leaves the body; rationale |

#### IF-028 (call, CMP-006; LLR-038) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    the `sym:` ORACLE. `scan_inventory(src_roots, strict=False)`
    yields one `(rel, summary, imports, contracts, rows)` record per module of
    the declared src tree; its public FUNCTION rows are the inventory a
    `sym:<module>.<name>` reference is held to. A module that cannot be read or
    parsed is recorded as a parse error instead of ending the walk, so one
    broken file costs its own rows rather than the run.

New form (the generated cell, joined): request: the declared source roots, and whether a module that cannot be read ends the walk; answer: one record per module of the source tree, its path, summary, imports, contract declarations and public function rows, a module that will not parse recorded with a parse-error summary

| Clause | Class | Disposition |
|---|---|---|
| "the `sym:` ORACLE." | C | leaves the body; what a caller uses it for |
| "`scan_inventory(src_roots, strict=False)`" | S | a binding name: docstring prose outside the body |
| "yields one `(rel, summary, imports, contracts, rows)` record per module of the declared src tree;" | F | stays: the form |
| "its public FUNCTION rows are the inventory a `sym:<module>.<name>` reference is held to." | B | M, LLR-038: "A symbol reference, naming a module and a public name, is resolved against the public-symbol inventory scanned from the source's syntax tree, a module's tail name mapping to its public top-level functions" |
| "A module that cannot be ... parsed is recorded as a parse error" | F | stays: the form |
| "instead of ending the walk, so one broken file costs its own rows rather than the run." | B | M, LLR-038: "a module that does not parse contributes no name, costing only the references into it while the rest of the scan still answers" |
| "A module that cannot be read ... instead of ending the walk" | B | E, LLR-023: "a module that cannot be decoded fails the regeneration, while a reader taking the same walk as data drops it" |
| "(a module that cannot be read) is recorded as a parse error" | B | dropped as false of the code: a module that cannot be read is dropped from the data walk, or ends the strict walk; only a module that will not parse is recorded, with a parse-error summary |

#### IF-072 (file, CMP-007; LLR-038) in `docs/declared-absences`

Old body:

    the paths this repo deliberately does not carry, one
    `<path> — <reason>` entry per line, with blank lines and `#` comments
    ignored. A reference in prose to a listed path is reclassified as untraced
    with the declared reason quoted back, in place of dangling. Fail-soft in the
    safe direction: an absent file, and a line carrying no separator, declare
    nothing and leave the path dangling, so a malformed entry can never silence
    real rot. A reason opening `LIFECYCLE:` declares a path whose presence is a
    legal state and is exempt from the materialize guard; any other listed path
    that exists on disk is a finding.

New form (the generated cell, joined): the declared absences: one <path> — <reason> entry per line, blank lines and # comments ignored

| Clause | Class | Disposition |
|---|---|---|
| "the paths this repo deliberately does not carry, one `<path> — <reason>` entry per line, with blank lines and `#` comments ignored." | F | stays: the form |
| "A reference in prose to a listed path is reclassified as untraced with the declared reason quoted back, in place of dangling." | B | M, LLR-038: "a reference to a path it lists, one path and its reason per line, is reported untraced with that reason quoted rather than dangling" |
| "Fail-soft in the safe direction:" | C | leaves the body; rationale |
| "an absent file" | B | E, LLR-387: "An absent file yields nothing." |
| "and a line carrying no separator, declare nothing and leave the path dangling," | B | M, LLR-038: "a line carrying no reason separator declares nothing" |
| "so a malformed entry can never silence real rot." | C | leaves the body; rationale |
| "A reason opening `LIFECYCLE:` declares a path whose presence is a legal state and is exempt from the materialize guard;" | B | E, LLR-276: "A declared absence whose destination is present is stale_entry unless its reason opens with the LIFECYCLE: marker, which declares that presence a legal state" |
| "any other listed path that exists on disk is a finding." | B | E, LLR-203: "its honesty half reports a declared exclusion whose destination has since materialized" |

#### IF-069 (exit-code, CMP-007; LLR-098) in `project-trajectory/scripts/check_coverage.py`

Old body:

    LLR-098's obligation delivered as a CLI here — the gate verdict
    the harness reads back. FAIL-CLOSED in four directions, each exiting 1: a
    declared module measured below its floor, a DECLARED floor whose module is
    absent from the report, a malformed floors file, and a corrupt report — a
    declaration whose subject vanished from measurement must never quietly
    pass. 0 is returned when every floor holds, when none is declared, when the
    report is absent because the run measured nothing, and when `--tier` names
    one of `--skip-tiers` — that tier skip taken WITHOUT reading the report, so
    a stale one an earlier covered run left behind cannot be graded as a current
    pass. Every module judged is named on stdout, but the verdict is the code.

New form (the generated cell, joined): 0 every floor holds, or nothing was measured · 1 below floor, absent module, or corrupt input

| Clause | Class | Disposition |
|---|---|---|
| "LLR-098's obligation delivered as a CLI here — the gate verdict the harness reads back." | C | leaves the body; a requirement citation; who calls it |
| "FAIL-CLOSED in four directions, each exiting 1: a declared module measured below its floor," | B | M, LLR-098: "fails on any module below its floor" |
| "a DECLARED floor whose module is absent from the report," | B | M, LLR-098: "fails on any module below its floor or absent from the report" |
| "a malformed floors file," | B | M, LLR-098: "fails loudly on a malformed floor line" |
| "and a corrupt report" | B | A-T, LLR-098 gains "A coverage report it cannot read fails the run too."; driven by `tests/test_check_coverage.py::test_cli_fails_loudly_on_corrupt_report_percent` |
| "— a declaration whose subject vanished from measurement must never quietly pass." | C | leaves the body; rationale |
| "0 is returned when every floor holds," | B | M, LLR-098: "all floors holding exits 0" |
| "when none is declared," | B | M, LLR-098: "is a no-op with an empty census" |
| "when the report is absent because the run measured nothing," | B | A-T, LLR-098 gains "A skip exits 0"; driven by `tests/test_check_coverage.py::test_cli_skips_when_report_absent` |
| "and when `--tier` names one of `--skip-tiers` — that tier skip taken WITHOUT reading the report," | B | A-T, LLR-098 gains "a run at a tier declared as measuring no coverage skips without reading the report"; driven by `tests/test_check_coverage.py::test_cli_skips_when_tier_does_not_measure_coverage` |
| "so a stale one an earlier covered run left behind cannot be graded as a current pass." | C | leaves the body; rationale |
| "Every module judged is named on stdout," | B | A-N, LLR-098 gains "Every module it judges is named on its own line, a held floor as well as a failed one."; driven by `tests/test_check_coverage.py::test_cli_names_each_module_it_judges`; see the breakage table |
| "but the verdict is the code." | C | leaves the body; rationale |

#### IF-070 (file, CMP-007; LLR-098) in `docs/coverage-floors`

Old body:

    the per-module line-coverage census. One non-comment line is a
    repo-relative module path, whitespace, and the minimum line-coverage
    percent; blank lines and `#` comments, whole-line or trailing, are ignored,
    so a floor can carry its why-note. A declared module measured below its
    floor fails the comparator, and so does a declared module absent from the
    coverage report — a floor whose module vanished from measurement is never a
    quiet pass. A malformed line fails it too. No declared floor at all, an
    absent report, or a run at a tier that measures no coverage exits zero.

New form (the generated cell, joined): the per-module line-coverage census: one line per module, a repository-relative module path, whitespace and the minimum line-coverage percent; blank lines and # comments, whole-line or trailing, ignored

| Clause | Class | Disposition |
|---|---|---|
| "the per-module line-coverage census. One non-comment line is a repo-relative module path, whitespace, and the minimum line-coverage percent; blank lines and `#` comments, whole-line or trailing, are ignored," | F | stays: the form |
| "so a floor can carry its why-note." | C | leaves the body; rationale |
| "A declared module measured below its floor fails the comparator," | B | M, LLR-098: "fails on any module below its floor" |
| "and so does a declared module absent from the coverage report" | B | M, LLR-098: "fails on any module below its floor or absent from the report" |
| "— a floor whose module vanished from measurement is never a quiet pass." | C | leaves the body; rationale |
| "A malformed line fails it too." | B | M, LLR-098: "fails loudly on a malformed floor line" |
| "No declared floor at all," | B | M, LLR-098: "is a no-op with an empty census" |
| "an absent report," | B | A-T, LLR-098 (the skip clause); driven by `tests/test_check_coverage.py::test_cli_skips_when_report_absent` |
| "or a run at a tier that measures no coverage exits zero." | B | A-T, LLR-098 (the tier clause); driven by `tests/test_check_coverage.py::test_cli_skips_when_tier_does_not_measure_coverage` |

#### IF-086 (exit-code, CMP-007; LLR-146) in `project-trajectory/scripts/check_figures.py`

Old body:

    the declared-figure provenance verdict, delivered as a CLI. It
    reports every `fig:` marker that does not name its provenance — a measured
    figure missing `cmd=` or `rev=`, a derived figure missing `derived=` — over
    the root and `docs/**` Markdown surface plus `docs/stack.ini`, naming the
    file and line of each. It ships WARN-FIRST: exit 0 with the findings
    printed, exit 1 only under `--strict`. The claim it makes is DECLARED
    figures carry provenance, never that all figures do: detection is opt-in by
    marker, an unmarked figure is out of scope, a `fig-ok` line is prose about
    the convention, and a marker whose values are wholly placeholder tokens
    declares nothing. It never runs a recorded command and never re-derives a
    number — presence, never truth.

New form (the generated cell, joined): 0 findings printed, warn-first · 1 findings under the strict flag

| Clause | Class | Disposition |
|---|---|---|
| "the declared-figure provenance verdict, delivered as a CLI." | C | leaves the body; what the seam is |
| "It reports every `fig:` marker that does not name its provenance — a measured figure missing `cmd=` or `rev=`, a derived figure missing `derived=` —" | B | M, LLR-146: "must carry a non-empty command and a non-empty, wordful revision (the revision bare or quoted), or a non-empty derivation" |
| "over the root and `docs/**` Markdown surface plus `docs/stack.ini`," | B | M, LLR-146: "Scans the root Markdown files and every Markdown file under the documentation directory" |
| "naming the file and line of each." | B | A-T, LLR-146 gains "Each finding names its file and line"; driven by `tests/test_check_figures.py::test_docs_tree_is_scanned_beside_the_root` |
| "It ships WARN-FIRST: exit 0 with the findings printed," | B | M, LLR-146: "It is warn-first, exiting 0 with its findings printed" |
| "exit 1 only under `--strict`." | B | M, LLR-146: "and its strict mode exits 1" |
| "The claim it makes is DECLARED figures carry provenance, never that all figures do:" | C | leaves the body; rationale |
| "detection is opt-in by marker, an unmarked figure is out of scope," | B | M, LLR-146: "Each opt-in figure marker is judged on its own attributes" |
| "a `fig-ok` line is prose about the convention," | B | M, LLR-146: "lines carrying the figure exemption marker are exempt" |
| "and a marker whose values are wholly placeholder tokens declares nothing." | B | M, LLR-146: "a marker is grammar prose that declares nothing only when every attribute value is wholly a placeholder token" |
| "It never runs a recorded command and never re-derives a number — presence, never truth." | B | A-N, LLR-146 gains "It reads a figure's provenance by its presence alone and runs no command a marker records."; driven by `tests/test_check_figures.py::test_a_figures_recorded_command_is_never_run`; first M in the sentence ruling 4 cut, then C; the coordinator's ruling on section 19.4 (item 6) restores the obligation in contract voice; red first in section 19.6 |

#### IF-121 (exit-code, CMP-007; LLR-494) in `project-trajectory/scripts/check_need_form.py`

Old body:

    the need-form verdict, delivered as a CLI. It scans SN `need`
    cells only — never `why`, never `acceptance`, never a `-000` example — and
    reports the row and the offending phrase for each of three token classes:
    an internal repo path, an implementation-only identifier, and a process
    citation. A token listed in `docs/need-form-allow` with a reason is
    silenced; a malformed allow line declares nothing, so a broken entry can
    only fail to silence a finding and never silence one by accident. An absent
    registry is a clean skip; a registry that is present but yields zero
    scannable `need` cells is reported VACUOUS, never clean, because zero rows
    reading as a clean tier on exactly the registry this guards is the false
    pass the harness exists to prevent. Severity is WARN-FIRST at every stage
    in the shipped wiring — exit 0 with findings printed; `--strict` is a
    per-repo choice and exits 1.

New form (the generated cell, joined): 0 warn-first · 1 under the strict flag

| Clause | Class | Disposition |
|---|---|---|
| "the need-form verdict, delivered as a CLI." | C | leaves the body; what the seam is |
| "It scans SN `need` cells only — never `why`, never `acceptance`," | B | E, SR-150: "reporting nothing for acceptance or engineering-requirement cells" |
| "never a `-000` example —" | B | E, LLR-166: "with every example row unless the caller asks for them left out" |
| "and reports the row and the offending phrase for each of three token classes: an internal repo path, an implementation-only identifier, and a process citation." | B | E, SR-150: "contains an internal path, an implementation-only identifier or a process citation, naming the row and the offending phrase" |
| "A token listed in `docs/need-form-allow` with a reason is silenced;" | B | E, SR-150: "exempting a name declared on a reviewed exception list that ships empty" |
| "a malformed allow line declares nothing," | B | E, LLR-170: "a line authored with a plain hyphen, or with no separator at all, declares nothing" |
| "so a broken entry can only fail to silence a finding and never silence one by accident." | C | leaves the body; rationale |
| "An absent registry is a clean skip;" | B | E, LLR-170: "an absent registry stays the pre-scaffold clean skip" |
| "a registry that is present but yields zero scannable `need` cells is reported VACUOUS, never clean," | B | E, LLR-170: "is reported VACUOUS rather than clean" |
| "because zero rows reading as a clean tier on exactly the registry this guards is the false pass the harness exists to prevent." | C | leaves the body; rationale |
| "Severity is WARN-FIRST at every stage in the shipped wiring —" | B | E, LLR-170: "Wired as check.py's need-form step at every stage with NO --strict promotion" |
| "exit 0 with findings printed;" | B | M, LLR-494: "The need-form check exits 0 at its default severity, whatever it reports" |
| "`--strict` is a per-repo choice" | C | leaves the body; rationale |
| "and exits 1." | B | M, LLR-494: "In its strict mode it exits 1 when it reports a finding, an exception-list line its grammar cannot read, or a present registry with no need cell to scan" |

### 3.2 Group 2's rows and cases

**LLR-012** (MEANING; 466 to 954). Gains: a link's anchor must name a heading
of the document it points into; a root README citing a need the needs registry
lacks, or leaving one of its Must or Should needs uncited, fails; what an
orphan is (no link path from an entry document); the status page's structure
warnings never fail the run; an archived document is never an orphan and
draws no staleness hint, while its links are checked. One clause is corrected
to the code: "in its staleness mode checks generated-document freshness"
becomes "In its staleness mode it hints at each document that links a file
other than a document committed more recently than itself, and only warns":
the staleness mode compares a hand-written document's commit with the
non-document files it links, and prints a hint, never a finding. Clause to
test (TC-012; `tests/test_check_docs.py` module-tagged): links
(`test_broken_file_link_fails`, `test_reachable_doc_is_not_orphan`); anchors
(`test_broken_anchor_fails`); the vision tag (`test_missing_vision_tag_fails`);
the README needs (`test_inventory_uncovered_must_fails_by_default`,
`test_inventory_bad_citation_fails`); a clean set (`test_clean_scaffold_passes`);
the DevStg-Reqs step (`test_harness_runs_doc_navigability_at_g1`); orphans and
their strict mode (`test_orphan_warns_by_default_and_fails_when_strict`,
`test_reachable_doc_is_not_orphan`); the allowlist
(`test_expected_orphan_never_fails_even_under_strict`); the staleness hint
(`test_staleness_prints_hint_not_warn`); the status structure
(`test_status_budget_warns_but_never_fails`); the archive
(`test_archive_doc_not_orphaned_but_live_doc_is`,
`test_archive_stale_hint_suppressed_but_live_still_hinted`,
`test_archive_broken_link_still_fails`). Complete.

**LLR-013** (CLARITY; 201 to 716). Its "structural contract" is stated: the
section headed Runtime flows inside the document (the title not counting), the
required number of mermaid diagrams (one by default), each diagram citing a
requirement or design-row id, every cited id existing, one line per problem,
the placeholder rule and the no-placeholders mode. Clause to test (TC-013;
`tests/test_check_flows.py` module-tagged): a malformed flow fails, a
conformant one passes (`test_diagram_without_ids_fails`,
`test_real_flow_with_known_ids_passes`); the default input
(`test_real_flow_with_known_ids_passes`); the section and the title
(`test_missing_section_fails`, `test_titled_runtime_flows_with_deleted_section_fails`);
the diagram count (`test_fewer_diagrams_than_required_fails`, new); a citing id
(`test_diagram_without_ids_fails`); an existing id and its named line
(`test_unknown_id_fails`); placeholders (`test_fresh_scaffold_template_section_passes`;
`tests/test_registry_checks.py::test_check_flows_no_placeholders_flags_cited_000`,
which gains TC-013's tag). Complete.

**LLR-014** (MEANING; 1,854 to 2,132: over 2,000). Gains: a run with no budget
rows, or with no metrics file, exits 0; a measured value breaches its absolute
budget above it when lower-better and below it when higher-better; the report
is written whole, replacing any earlier one, at the location given, else its
default. One clause is corrected to the code: "The step is wired into the
harness at DevStg-Impl, per its declared gates in the stack profile" loses
"per its declared gates in the stack profile": the step's rung is fixed in the
harness at DevStg-Impl, and no stack profile declares it. Clause to test
(TC-014; `tests/test_check_perf.py` module-tagged), the 30 existing clauses as
the read-only pass tabled them (each driven, the exceptions below), and the new
ones: the no-rows and no-metrics exits (`test_no_real_budgets_passes`,
`test_budgets_present_but_no_metrics_skips`); the direction
(`test_evaluate_covers_absolute_regression_tier_and_skip`); the report whole and
its location (`test_the_report_is_rewritten_whole_at_the_location_given`, new).
**Undriven existing clauses** (section 16): a warn-level budget regressed
beyond its tolerance (only the absolute warn breach is driven); the FAIL
summary line (only its counts are pinned); the summary's count of in-tier
budgets; and "the baseline update is the reviewed acceptance path for an
intended regression", a statement of purpose.

**LLR-016** (CLARITY; 491 to 570). Gains "Each run writes a report listing each
stub it found and the shape of its body." Clause to test (TC-016;
`tests/test_check_stubs.py` module-tagged): each stub shape
(`test_stub_kind_recognizes_every_shape`); public functions and public
classes' methods, private names skipped (`test_find_stubs_scope_and_skips`,
`test_skips_private_and_abstract_and_overload`); the optional docstring
(`test_stub_kind_recognizes_every_shape`;
`tests/test_rule_sync.py::test_the_leading_docstring_test_is_the_stdlibs`);
abstract and overloaded skipped (`test_skips_private_and_abstract_and_overload`);
strict exit 1 (`test_strict_gates_when_stubs_present`); a warning line and exit
0 (`test_stub_flagged_but_warn_first`); clean source
(`test_substantive_only_passes`); the report (`test_stub_flagged_but_warn_first`).
**Undriven**: "at the declared gate" (no test runs the detector as a harness
step at a gate; section 16).

**LLR-098** (CLARITY; 567 to 810). Gains: a report it cannot read fails the
run; a skip exits 0; a run at a tier declared as measuring no coverage skips
without reading the report; every judged module is named on its own line.
Clause to test (TC-101; `tests/test_check_coverage.py` module-tagged): the
census and its comments (`test_load_floors_parses_and_ignores_comments`); the
report's percentages (`test_load_report_absent_is_none_and_parses_percent`);
a breach (`test_cli_fails_on_a_breach`); an absent module
(`test_cli_fails_when_declared_module_absent_from_report`); an absent report
(`test_cli_skips_when_report_absent`); an empty census
(`test_cli_noop_when_no_floors_declared`); a malformed line
(`test_cli_fails_loudly_on_malformed_floors`); all holding
(`test_cli_passes_when_all_floors_hold`); a corrupt report
(`test_cli_fails_loudly_on_corrupt_report_percent`); the tier skip
(`test_cli_skips_when_tier_does_not_measure_coverage`); each module named
(`test_cli_names_each_module_it_judges`, new). **Partly driven**: "its path
normalized" (`test_module_percent_matches_exact_suffix_and_backslash` builds
the normalized map itself, so the report reader's separator normalization is
not run; section 16).

**LLR-146** (MEANING; 1,242 to 1,275). Gains "Each finding names its file and
line". One clause is corrected to the code: "a non-empty, wordful command and
revision pair" becomes "a non-empty command and a non-empty, wordful
revision": only the revision is held to carry a word character. Clause to test
(TC-140; `tests/test_check_figures.py` module-tagged): the 28 clauses the
read-only pass tabled, each driven, and the file and line
(`test_docs_tree_is_scanned_beside_the_root`); the generated trees skipped
through the reference check's walk (`test_the_surface_is_walked_by_the_reference_checks_own_walk`;
`tests/test_check_doc_refs.py::test_generated_linguist_tree_is_not_linted`,
which gains TC-140's tag). **Not a testable clause**: "Presence only, never
truth: re-derivation is rung 2, deliberately not built" states what the check
does not do (section 16).

**Cases amended** (text only): TC-012 (it said only "a broken link or missing
vision tag fails --stale"; now each clause, and the flag's name is gone);
TC-013 (each structural rule); TC-014 (the direction, the report's location
and wholeness); TC-016 (each shape, the scope, the modes, the report; "at the
declared gate" dropped, no test driving it); TC-101 (the corrupt report, the
tier skip, the named modules; the script's name scrubbed); TC-140 (the file
and line, the generated tree; "--strict", the stack profile's and the review
records' paths scrubbed).

### 3.3 Group 2's new tests, red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the diagram count is not compared with the requirement | `test_fewer_diagrams_than_required_fails` | `AssertionError: check_flows: OK - 1 flow diagram(s), 2 requirement id(s) cited, all known.` | 1 failed in 4.94s |
| the report is appended to, not rewritten | `test_the_report_is_rewritten_whole_at_the_location_given` | `AssertionError: A LINE AN EARLIER RUN LEFT` | 1 failed in 4.36s |
| the given report location is ignored | `test_the_report_is_rewritten_whole_at_the_location_given` | `AssertionError: A LINE AN EARLIER RUN LEFT` | 1 failed in 4.01s |
| a held floor is not named | `test_cli_names_each_module_it_judges` | `AssertionError: ['  FAIL   30.00 <   40.0  project-trajectory/scripts/subagent_gate.py', 'check_coverage: FAIL - 1/2 module floor(s) breached (the glo` | 1 failed in 0.37s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 2 commit" -->

### 3.4 Group 2's items for the coordinator

- **Stale clauses dropped** (X, section 17): IF-004's "the measured number
  against the budget or the baseline band"; IF-008's "per-tier totals"; IF-028's
  "a module that cannot be read ... is recorded as a parse error"; IF-031's
  "or module path".
- **Undriven or partly driven clauses in touched rows** (section 16): LLR-014's
  warn-level regression, FAIL summary line, in-tier count and statement of
  purpose; LLR-016's "at the declared gate"; LLR-098's path normalization;
  LLR-146's "Presence only, never truth" sentence.
- **LLR-038's "the untraced count is printed on every run"** (not touched by this
  slice): the reference check prints the untraced count only when there is one
  (found, not fixed).

## 4. Group 3: the privacy scan, the declared policy, vendored copies and the subagent gate

### 4.1 The bodies

#### IF-005 (stdout, CMP-007; LLR-493) in `project-trajectory/scripts/check_privacy.py`

Old body:

    the harness runs this CLI (`--repo`, the tracked-file sweep)
    and reads what it prints. Every leak is named on stdout as
    `<location>: [<label>] <excerpt>` — the location being `<path>:<line>`, a
    `commit message:<n>`, or the scanned range — followed by one summary line
    that states the finding count and which layers ran. A clean run prints one
    line naming the scan and the layers, never silence: the always-on secrets
    floor and the identity/PII classes each report whether they were armed
    (`docs/process.toml` `[policies] secrets_scan` / `privacy_check`), so a
    dark run cannot be mistaken for a clean one.

New form (the generated cell, joined): one line per leak, <location>: [<label>] <excerpt>, the location a file's path and line, commit message:<n>, or the commit it was found in; then one summary line counting the findings and naming the scan and the layers that ran; a clean run's one line naming the scan and the layers

| Clause | Class | Disposition |
|---|---|---|
| "the harness runs this CLI (`--repo`, the tracked-file sweep) and reads what it prints." | C | leaves the body; who calls it |
| "Every leak is named on stdout as `<location>: [<label>] <excerpt>` — the location being `<path>:<line>`, a `commit message:<n>`," | F | stays: the form |
| "(every leak is named)" | B | M, LLR-493: "prints on its own line naming its location (a tracked file's path and line, the line of a commit message file, or the commit) and its class label" |
| "or the scanned range —" | B | dropped as false of the code: a leak found in an outgoing range is located at the commit it was found in, or as uncommitted; no line is located at the range |
| "followed by one summary line that states the finding count and which layers ran." | B | M, LLR-493: "the run then prints one summary line counting the findings and naming the scan and the layers that ran" |
| "A clean run prints one line naming the scan and the layers, never silence:" | B | M, LLR-493: "a clean run prints one clean line naming the scan and the layers" |
| "the always-on secrets floor" | B | E, SR-017: "the floor runs with privacy-check off, and is disabled only by an explicit secrets_scan = false." |
| "and the identity/PII classes" | B | E, LLR-018: "Adds the PII/identity classes when docs/process.toml [policies] privacy_check is on" |
| "each report whether they were armed (`docs/process.toml` `[policies] secrets_scan` / `privacy_check`)," | B | M, LLR-493: "naming the scan and the layers that ran" |
| "so a dark run cannot be mistaken for a clean one." | C | leaves the body; rationale |

#### IF-043 (exit-code, CMP-007; LLR-493) in `project-trajectory/scripts/check_privacy.py`

Old body:

    the pre-push hook invokes this CLI with `--range` over the
    outgoing commit range and blocks on the exit code alone: 0 clean, 1 one or
    more findings, 2 the scan could not be performed (git refused the range, an
    unreadable message file, an unresolvable author identity). Only 0 admits
    the push. One Scanner compiles both leak classes for the run — the secrets
    floor always, the identity/PII patterns when the privacy dial arms them —
    and scan_diff_text walks the `git log -p` output for the single verdict
    this exit code carries, so both hook branches read one engine.

New form (the generated cell, joined): 0 clean · 1 findings · 2 scan not performed

| Clause | Class | Disposition |
|---|---|---|
| "the pre-push hook invokes this CLI with `--range` over the outgoing commit range" | C | leaves the body; who calls it |
| "and blocks on the exit code alone:" | B | E, LLR-020: "blocks a push that would publish a secret, or a private identity with the privacy check on" |
| "0 clean, 1 one or more findings," | B | M, LLR-493: "A scan it runs exits 1 when it printed a finding and 0 when it found none." |
| "2 the scan could not be performed (git refused the range," | B | A-N, LLR-493 gains "A scan it cannot perform exits 2, scanning nothing and naming what failed on the error stream: a git read that fails, outside a repository or over a range it cannot resolve;"; driven by `tests/test_check_privacy.py::test_a_range_git_cannot_resolve_is_not_scanned`; `tests/test_check_privacy.py::test_a_staged_scan_outside_a_repository_is_not_scanned`; see the breakage table |
| "an unreadable message file," | B | A-N, LLR-493 gains "a commit message file it cannot read;"; driven by `tests/test_check_privacy.py::test_an_unreadable_message_file_is_not_scanned`; see the breakage table |
| "an unresolvable author identity)." | B | A-N, LLR-493 gains "or, with the privacy layer on, an author identity it cannot resolve."; driven by `tests/test_check_privacy.py::test_an_author_identity_git_cannot_resolve_is_not_judged`; see the breakage table |
| "Only 0 admits the push." | C | leaves the body; the hook's reading of the code |
| "One Scanner compiles both leak classes for the run —" | S | a binding name: docstring prose outside the body |
| "the secrets floor always," | B | E, LLR-017: "Always-on scan of staged diff/message/outgoing range for PEM/token/key patterns, independent of the privacy toggle." |
| "the identity/PII patterns when the privacy dial arms them —" | B | E, LLR-018: "Adds the PII/identity classes when docs/process.toml [policies] privacy_check is on" |
| "and scan_diff_text walks the `git log -p` output for the single verdict this exit code carries, so both hook branches read one engine." | C | leaves the body; how the code is shared; the git read is IF-032's form |

#### IF-148 (exit-code, CMP-007; LLR-493) in `project-trajectory/scripts/check_privacy.py`

Old body:

    the gate verdict the harness reads back from the `--repo`
    sweep. 0 is returned when both layers are disarmed and nothing is scanned,
    and when the sweep over every tracked text file finds no leak; 1 when one
    or more findings were printed. This arm cannot return 2: git is consulted
    only to LIST the tracked files, and a tree that is not a checkout falls
    back to a filesystem walk skipping the VCS and generated directories — the
    file list changes, the verdict alphabet does not. Only 0 admits the gate
    step.

New form (the generated cell, joined): 0 clean, or both layers off · 1 one or more findings in the tracked-file sweep

| Clause | Class | Disposition |
|---|---|---|
| "the gate verdict the harness reads back from the `--repo` sweep." | C | leaves the body; who calls it |
| "0 is returned when both layers are disarmed and nothing is scanned," | B | M, LLR-493: "With both layers off it scans nothing, says so and exits 0." |
| "and when the sweep over every tracked" | B | M, LLR-493: "A scan it runs exits 1 when it printed a finding and 0 when it found none." |
| "text file" | B | A-N, LLR-493 gains "The sweep reads no binary file,"; driven by `tests/test_check_privacy.py::test_the_sweep_off_a_checkout_skips_binary_files_and_tool_directories`; see the breakage table |
| "finds no leak; 1 when one or more findings were printed." | B | M, LLR-493: "A scan it runs exits 1 when it printed a finding and 0 when it found none." |
| "This arm cannot return 2:" | F | stays: the form |
| "git is consulted only to LIST the tracked files," | C | leaves the body; how the sweep finds its files |
| "and a tree that is not a checkout falls back to a filesystem walk" | B | A-T, LLR-493 gains "and outside a git checkout it reads the files under the root in place of the tracked ones,"; driven by `tests/test_check_privacy.py::test_repo_sweep_fresh_scaffold_passes_then_seeded_leak_fails` |
| "skipping the VCS and generated directories —" | B | A-N, LLR-493 gains "less the version-control, output-cache, dependency, virtual-environment and bytecode-cache directories."; driven by `tests/test_check_privacy.py::test_the_sweep_off_a_checkout_skips_binary_files_and_tool_directories`; see the breakage table |
| "the file list changes, the verdict alphabet does not." | B | E, LLR-516: "while its repository sweep, the mode the harness runs, exits 0 there" |
| "Only 0 admits the gate step." | C | leaves the body; the harness's reading of the code |

#### IF-298 (stdout, CMP-007; LLR-031) in `project-trajectory/scripts/check_privacy.py`

Old body:

    the three git hooks invoke this CLI with `--hook-policy`
    and read one answer on stdout, written with no newline: `privacy=off`,
    `privacy=on review=require`, `privacy=on review=warn-unwired`,
    `refuse=mixed` (`[policies] privacy_check` and the legacy
    `docs/privacy-check` both present) or `refuse=unreadable` (the policy
    file is present but cannot be read or parsed; the cause goes to stderr).
    The answer comes from one parse of `docs/process.toml`, the same parse
    `read_privacy_enabled` reads, and the exit is 0 on every answer. A
    nonzero exit or any other answer is refused by the hook.

New form (the generated cell, joined): one answer on standard output with no newline: privacy=off · privacy=on review=require · privacy=on review=warn-unwired · refuse=mixed · refuse=unreadable, its cause on standard error; exit 0 with every answer

| Clause | Class | Disposition |
|---|---|---|
| "the three git hooks invoke this CLI with `--hook-policy`" | C | leaves the body; who calls it |
| "and read one answer on stdout, written with no newline: `privacy=off`, `privacy=on review=require`, `privacy=on review=warn-unwired`, `refuse=mixed`" | F | stays: the form |
| "(`[policies] privacy_check` and the legacy `docs/privacy-check` both present)" | B | E, SR-137: "A dial declared in both homes produces a refusal naming the key and both homes at every guarded entry point" |
| "or `refuse=unreadable` (the policy file is present but cannot be read or parsed;" | B | M, LLR-031: "An unreadable or unparseable declaration is a distinct outcome, never a default." |
| "the cause goes to stderr)." | B | A-T, LLR-031 gains "An unreadable declaration's answer carries its cause on the error stream."; driven by `tests/test_process_config.py::test_every_hook_refuses_an_unreadable_policy_file` |
| "The answer comes from one parse of `docs/process.toml`," | B | M, LLR-031: "All policy enforcers, including the agent layer, obtain a declared policy answer from one parsed representation." |
| "the same parse `read_privacy_enabled` reads," | S | a binding name: docstring prose outside the body |
| "and the exit is 0 on every answer." | F | stays: the form |
| "A nonzero exit or any other answer is refused by the hook." | B | E, LLR-021: "A hook acts only on an exact answer; a mixed or unreadable declaration, a failed read or any other answer refuses the commit or push, naming the cause." |

#### IF-037 (file, CMP-008; LLR-031) in `docs/process.toml`

Old body:

    the one home for this repo's policy dials. `[authority]`
    carries the operator-acceptance rung and the review holds, `[policies]` the
    push, review-round, privacy and secrets dials, `[checks]` the
    check-enablement toggles, `[required-checks]` the check suite a commit
    must pass, by the name docs/stack.ini `[check-suites]` gives it, and
    `[build]` the commit-check failure cap. Every reader, the git hooks included,
    takes one TOML parse of the file, so a dotted key, an inline table or a
    multi-line string reads as the parser reads it; a file that does not parse
    is refused rather than defaulted. A dial
    resolves to this file first, then to its legacy one-word file for the length
    of the migration window, then to the built-in default — and a repo declaring
    one dial in both homes is refused at preflight rather than silently
    resolved. A value of the wrong type is refused at the same point.

New form (the generated cell, joined): the process settings, TOML: [authority] the operator-acceptance rung and the review holds; [policies] the push, review-round, privacy and secrets dials; [checks] the check-enablement toggles; [required-checks] the check suite a commit must pass, by the name the stack profile's check suites give it; [build] the commit-check failure cap

| Clause | Class | Disposition |
|---|---|---|
| "the one home for this repo's policy dials. `[authority]` carries the operator-acceptance rung and the review holds, `[policies]` the push, review-round, privacy and secrets dials, `[checks]` the check-enablement toggles, `[required-checks]` the check suite a commit must pass, by the name docs/stack.ini `[check-suites]` gives it, and `[build]` the commit-check failure cap." | F | stays: the form |
| "Every reader, the git hooks included, takes one TOML parse of the file," | B | M, LLR-031: "All policy enforcers, including the agent layer, obtain a declared policy answer from one parsed representation." |
| "so a dotted key, an inline table or a multi-line string reads as the parser reads it;" | B | E, LLR-155: "Valid TOML syntax, including dotted keys, inline tables and multi-line strings, is not a refusal condition." |
| "a file that does not parse is refused rather than defaulted." | B | M, LLR-031: "An unreadable or unparseable declaration is a distinct outcome, never a default." |
| "A dial resolves to this file first, then to its legacy one-word file" | B | E, LLR-155: "reads a dial from that parse with its legacy declaration as fallback" |
| "for the length of the migration window," | B | E, LLR-040: "falling back to the legacy one-word declaration through the migration window" |
| "then to the built-in default —" | B | A-T, LLR-031 gains "A dial declared in neither home reads as its built-in default."; driven by `tests/test_process_config.py::test_declared_policy_prefers_the_toml_then_the_legacy_file_then_the_default`; untagged: the test gains TC-031's tag |
| "and a repo declaring one dial in both homes is refused at preflight rather than silently resolved." | B | E, LLR-155: "returns refusal text rather than raising for a duplicate declaration, a wrong-typed value or an out-of-range value" |
| "A value of the wrong type is refused at the same point." | B | E, LLR-155: "returns refusal text rather than raising for a duplicate declaration, a wrong-typed value or an out-of-range value" |
| "(the old cell, not the body) a privacy gate key outside [policies] reads as gate on, and a reviewer key there as review required" | B | M, LLR-031: "A privacy gate declaration the parse holds outside the policies table reads as gate on, whatever its value or any direct or legacy gate declaration; a privacy reviewer declaration it holds there reads as reviewer required" |

#### IF-016 (stdout, CMP-007; LLR-022) in `project-trajectory/scripts/check_vendored.py`

Old body:

    an adopting repo runs this CLI and reads what it prints. Each
    vendored file that does not match its pinned upstream gets one line —
    `check_vendored: WARN - vendored file missing: <path>`, or a drift line
    naming the local path and the upstream it was compared against — and the
    run closes on one summary line: OK when every copy matches, a finding count
    when it does not, `FAIL` only under `--strict`. Warn-first is the default
    posture: drift exits 0 unless `--strict` is passed. Nothing is fetched into
    the workspace and nothing is auto-updated — the comparison is in memory,
    and a fetch failure degrades to a clean per-file skip, so an offline run or
    a CI without egress reports the same shape rather than blocking. An absent
    manifest, or one declaring no files, prints its reason and exits 0.

New form (the generated cell, joined): one line per missing or drifted copy, check_vendored: WARN - vendored file missing: <path> or a line naming the local path and the upstream it was compared with; one check_vendored: skipped <path> line per copy whose source could not be fetched, giving the reason; then one summary line, OK, a finding count, or FAIL under the strict flag

| Clause | Class | Disposition |
|---|---|---|
| "an adopting repo runs this CLI and reads what it prints." | C | leaves the body; who calls it |
| "Each vendored file that does not match its pinned upstream gets one line — `check_vendored: WARN - vendored file missing: <path>`, or a drift line naming the local path and the upstream it was compared against —" | B | M, LLR-022: "each copy missing or differing from its source prints one warning line naming it" |
| "and the run closes on one summary line: OK when every copy matches, a finding count when it does not," | B | M, LLR-022: "OK when every copy matches and a count of the findings when one does not" |
| "`FAIL` only under `--strict`." | B | M, LLR-022: "under its strict mode a missing or differing copy makes the summary a FAIL line and the exit 1" |
| "Warn-first is the default posture: drift exits 0 unless `--strict` is passed." | B | M, LLR-022: "and exits 0; under its strict mode a missing or differing copy makes the summary a FAIL line and the exit 1" |
| "Nothing is fetched into the workspace and nothing is auto-updated —" | B | A-N, LLR-022 gains "A run writes nothing to the project: a drifted copy is left as it is."; driven by `tests/test_check_vendored.py::test_a_drift_run_writes_nothing`; see the breakage table |
| "the comparison is in memory," | C | leaves the body; how |
| "and a fetch failure degrades to a clean per-file skip," | B | M, LLR-022: "A source it cannot fetch skips that copy rather than failing" |
| "so an offline run or a CI without egress reports the same shape rather than blocking." | C | leaves the body; rationale |
| "An absent manifest, or one declaring no files, prints its reason (an absent manifest)" | B | E, LLR-516: "each checker exits 0 and prints a line naming what it found absent" |
| "(one declaring no files, prints its reason)" | B | A-N, LLR-022 gains "A manifest declaring no copy prints that there is nothing to check."; driven by `tests/test_check_vendored.py::test_a_manifest_declaring_no_copy_says_so`; see the breakage table |
| "and exits 0." | B | M, LLR-022: "a project declaring no vendored copy exits 0" |

#### IF-036 (bytes, external:upstream docs; LLR-022) in `project-trajectory/scripts/check_vendored.py`

Old body:

    our reading of the upstream sources, stated here because
    the upstream's header is not ours to write. The manifest
    (`docs/guardrails/UPSTREAM` by default) declares a raw URL base and one
    `<local path> <upstream path>` pair per vendored file; each upstream is
    fetched over HTTPS with a timeout and compared to the local copy by
    content digest, line endings canonicalised for text so a checkout's CRLF
    is not drift. A fetch that fails for any network reason is reported by
    name as unverified, never counted as drift; an absent manifest, or one
    declaring no files, prints its reason and exits 0.

New form (the generated cell, joined): our reading of the upstream sources: the manifest's base = <raw URL base> line and one <local path> = <upstream path> line per vendored copy; each upstream fetched over HTTPS from the base and its path

| Clause | Class | Disposition |
|---|---|---|
| "our reading of the upstream sources," | F | stays: the form |
| "stated here because the upstream's header is not ours to write." | C | leaves the body; rationale |
| "The manifest (`docs/guardrails/UPSTREAM` by default)" | C | leaves the body; the path: becomes the class |
| "declares a raw URL base and one `<local path> <upstream path>` pair per vendored file;" | F | stays: the form; written as the manifest's real line grammar |
| "each upstream is fetched over HTTPS" | F | stays: the form |
| "with a timeout" | B | D7 proposed (docstring prose outside the body, pending the coordinator): how long a fetch may take; no consumer relies on it and no test drives it (the plan's own example of a docstring exception) |
| "and compared to the local copy by content digest, line endings canonicalised for text" | B | A-T, LLR-022 gains "A copy differs from its source when their contents differ, a text file's line endings made canonical on both sides first and any other file compared byte for byte."; driven by `tests/test_check_vendored.py::test_the_same_content_matches_across_line_endings`; `tests/test_check_vendored.py::test_genuinely_different_content_still_differs`; `tests/test_check_vendored.py::test_a_binary_vendored_file_is_hashed_exactly`; `tests/test_check_vendored.py::test_a_no_nul_binary_is_not_normalized`; round 1, finding 1: first recorded F; the rule decides what counts as drift, so it is behaviour |
| "so a checkout's CRLF is not drift." | C | leaves the body; rationale |
| "A fetch that fails for any network reason is reported by name as unverified," | B | A-N, LLR-022 gains "and names it on a skip line giving the reason,"; driven by `tests/test_check_vendored.py::test_an_unfetchable_copy_is_named_on_its_skip_line_giving_the_reason`; round 1, findings 2 and 3: the test now injects the failure (no socket, no timeout) and asserts the reason; its breakage is in section 19 |
| "never counted as drift;" | B | M, LLR-022: "A source it cannot fetch skips that copy rather than failing" |
| "an absent manifest, or one declaring no files, prints its reason" | B | E, LLR-516: "each checker exits 0 and prints a line naming what it found absent" |
| "and exits 0." | B | M, LLR-022: "a project declaring no vendored copy exits 0" |

#### IF-032 (git, external:git; LLR-017) in `project-trajectory/scripts/check_privacy.py`

Old body:

    our reading of git's surface, stated here because git's
    own header is not ours to write. The tracked-file sweep needs no git; the
    staged arm reads `git diff --cached --no-color --unified=0` as the diff to
    scan, the commit-message arm reads the message file the hook hands it, and
    the range arm reads `git log --no-color --unified=0 -p <range> --` as one
    text of diffs and messages. A git call that fails — no repository, a
    range it cannot resolve — is exit 2, the scan not performed, never a clean
    verdict over nothing.

New form (the generated cell, joined): our reading of git: the staged diff, read with no context lines and no colour; the commit message file the hook passes; an outgoing range's patches and messages as one text, read with no context lines and no colour

| Clause | Class | Disposition |
|---|---|---|
| "our reading of git's surface," | F | stays: the form |
| "stated here because git's own header is not ours to write." | C | leaves the body; rationale |
| "The tracked-file sweep needs no git;" | B | E, LLR-516: "while its repository sweep, the mode the harness runs, exits 0 there" |
| "the staged arm reads `git diff --cached --no-color --unified=0` as the diff to scan, the commit-message arm reads the message file the hook hands it, and the range arm reads `git log --no-color --unified=0 -p <range> --` as one text of diffs and messages." | F | stays: the form |
| "A git call that fails — no repository, a range it cannot resolve — is exit 2, the scan not performed, never a clean verdict over nothing." | B | E, LLR-493: "A scan it cannot perform exits 2, scanning nothing and naming what failed on the error stream: a git read that fails, outside a repository or over a range it cannot resolve;" |

#### IF-020 (exit-code, CMP-007; LLR-040) in `project-trajectory/scripts/subagent_gate.py`

Old body:

    the PreToolUse hook's verdict. It resolves the declared policy
    for the call; `deny` exits 2 and every other decision exits 0. It FAILS
    OPEN by design: any internal error resolves to `allow` and records why,
    because a broken gate must never wedge the tools. Supervision, not
    security — a model that can edit files can remove this.

New form (the generated cell, joined): 0 allow, ask or defer · 2 deny

| Clause | Class | Disposition |
|---|---|---|
| "the PreToolUse hook's verdict." | C | leaves the body; what the seam is |
| "It resolves the declared policy for the call;" | B | M, LLR-040: "A pure decision maps a tool call's name, the declared gate policy and an allow override to allow, ask, deny or defer" |
| "`deny` exits 2 and every other decision exits 0." | B | M, LLR-040: "a deny exiting 2 and every other decision 0" |
| "It FAILS OPEN by design: any internal error resolves to `allow` and records why," | B | M, LLR-040: "Any error fails open, allowing the call and logging why" |
| "because a broken gate must never wedge the tools." | C | leaves the body; rationale |
| "Supervision, not security — a model that can edit files can remove this." | C | leaves the body; rationale |

#### IF-151 (cli, CMP-007; LLR-040) in `project-trajectory/scripts/subagent_gate.py`

Old body:

    the invocation surface the agent CLI drives. The hook takes no
    arguments; one PreToolUse tool-call JSON object arrives on stdin and only
    `tool_name` (its `toolName` spelling accepted) is read out of it — an empty
    stdin reads as `{}`, and a call naming no spawn tool is not this gate's
    business. A malformed payload never reaches a decision: the read is wrapped,
    so a JSON error allows the call and appends the reason to the log.

New form (the generated cell, joined): no argument; one tool-call JSON object on standard input, of which only the tool name is read, under tool_name or toolName

| Clause | Class | Disposition |
|---|---|---|
| "the invocation surface the agent CLI drives." | C | leaves the body; who calls it |
| "The hook takes no arguments; one PreToolUse tool-call JSON object arrives on stdin and only `tool_name` (its `toolName` spelling accepted) is read out of it —" | F | stays: the form |
| "an empty stdin reads as `{}`," | B | A-N, LLR-040 gains "An empty payload names no tool, so the call is deferred."; driven by `tests/test_subagent_gate.py::test_an_empty_payload_is_deferred`; see the breakage table |
| "and a call naming no spawn tool is not this gate's business." | B | M, LLR-040: "deferring every call that names neither of the agent tool's two subagent-spawn tools" |
| "A malformed payload never reaches a decision: the read is wrapped, so a JSON error allows the call and appends the reason to the log." | B | M, LLR-040: "Any error fails open, allowing the call and logging why" |

#### IF-169 (stdout, CMP-007; LLR-040) in `project-trajectory/scripts/subagent_gate.py`

Old body:

    the verdict as a payload the agent CLI reads. One line of
    JSON on stdout: a `hookSpecificOutput` object carrying `hookEventName`
    fixed at `PreToolUse`, `permissionDecision` set to `allow`, `ask` or
    `deny`, and `permissionDecisionReason` naming the dial and the value it
    read. Nothing at all is printed for a call this gate defers — a tool
    outside the spawn set is not its business — and nothing is printed on the
    fail-open path: an internal error leaves its reason in the decision log
    and emits no payload. The payload IS the decision, so a consumer that
    reads it needs no second channel.

New form (the generated cell, joined): one JSON line: a hookSpecificOutput object carrying hookEventName PreToolUse, permissionDecision allow · ask · deny, and permissionDecisionReason

| Clause | Class | Disposition |
|---|---|---|
| "the verdict as a payload the agent CLI reads." | C | leaves the body; what the seam is |
| "One line of JSON on stdout: a `hookSpecificOutput` object carrying `hookEventName` fixed at `PreToolUse`, `permissionDecision` set to `allow`, `ask` or `deny`, and `permissionDecisionReason`" | F | stays: the form |
| "(printed for each allow, ask or deny)" | B | M, LLR-040: "It prints the decision as the agent tool's permission-decision payload" |
| "naming the dial and the value it read." | B | D7 proposed (docstring prose outside the body, pending the coordinator): the reason's wording: a declared value's reason names the dial and its value, the override's names the override and an unparseable configuration's names the parse failure; the agent tool acts on the decision, not the reason, and no test reads it |
| "Nothing at all is printed for a call this gate defers — a tool outside the spawn set is not its business —" | B | M, LLR-040: "and prints nothing for a deferred call" |
| "and nothing is printed on the fail-open path: an internal error leaves its reason in the decision log and emits no payload." | B | A-N, LLR-040 gains "A failure is recorded in the decision log as naming no tool, with the decision allow and a reason saying the gate failed open, and prints nothing."; driven by `tests/test_subagent_gate.py::test_a_failure_is_logged_as_failing_open_and_prints_nothing`; see the breakage table |
| "The payload IS the decision, so a consumer that reads it needs no second channel." | C | leaves the body; rationale |

#### IF-170 (file, CMP-007; LLR-040) in `project-trajectory/scripts/subagent_gate.py`

Old body:

    the decision trail, one line per decision. Each decision
    that is not a defer appends one TAB-SEPARATED line — the PreToolUse tool
    name, the decision word, the reason — to `subagent-gate.log` under the
    kit's `out/` cache, UTF-8 with a single newline per record, the directory
    created on first write. The fail-open arm writes `?` for the tool and
    `allow` for the decision, with a reason opening `gate error, failing
    open`: that token is the only thing separating it from a routine allow,
    and the line count is the decision count. The append is BEST-EFFORT — an
    OSError is swallowed and can never change the verdict, the exit code or
    the payload. A cache, never a tracked artifact: truncating it loses
    history and nothing else.

New form (the generated cell, joined): the gate's decision log under the kit's output cache, UTF-8, one record per line ending in a single newline: the tool name, the decision word and the reason, tab-separated; a cache, never tracked

| Clause | Class | Disposition |
|---|---|---|
| "the decision trail, one line per decision. Each decision that is not a defer appends one TAB-SEPARATED line" | B | M, LLR-040: "each decision but a defer is appended to the gate's decision log as one tab-separated line naming the tool and the decision" |
| "— the PreToolUse tool name, the decision word, the reason — to `subagent-gate.log` under the kit's `out/` cache, UTF-8 with a single newline per record," | F | stays: the form |
| "the directory created on first write." | B | A-T, LLR-040 gains "The decision log is created, with its directory, when absent,"; driven by `tests/test_subagent_gate.py::test_hook_denies_and_exits_2` |
| "The fail-open arm writes `?` for the tool and `allow` for the decision, with a reason opening `gate error, failing open`:" | B | A-N, LLR-040 (the failure record clause, above); driven by `tests/test_subagent_gate.py::test_a_failure_is_logged_as_failing_open_and_prints_nothing`; see the breakage table |
| "that token is the only thing separating it from a routine allow, and the line count is the decision count." | B | M, LLR-040: "each decision but a defer is appended to the gate's decision log as one tab-separated line naming the tool and the decision" |
| "The append is BEST-EFFORT — an OSError is swallowed and can never change the verdict, the exit code or the payload." | B | A-N, LLR-040 gains "and a log it cannot write leaves the decision, its exit code and its payload unchanged."; driven by `tests/test_subagent_gate.py::test_an_unwritable_log_changes_no_decision`; see the breakage table |
| "A cache, never a tracked artifact:" | F | stays: the form |
| "truncating it loses history and nothing else." | C | leaves the body; rationale |

#### IF-038 (file, CMP-008; LLR-040) in `docs/process.toml`

Old body:

    the subagent-spawn policy, `[checks] subagent_gate`, over the
    closed alphabet `off` allows every spawn, `ask` defers each spawn to
    acceptance, `deny` refuses it. It ships visible at `off` — an opt-in dial
    readable without being armed — and an undeclared key reads as `off`. A file
    that is present but does not parse reads `ask`, resolved against any legacy
    one-word declaration to whichever of the two is more restrictive; an absent
    file allows. The `SUBAGENT_GATE=allow` launcher environment slot overrides
    the declaration for a deliberately supervised run.

New form (the generated cell, joined): [checks] subagent_gate: off · ask · deny

| Clause | Class | Disposition |
|---|---|---|
| "the subagent-spawn policy, `[checks] subagent_gate`, over the closed alphabet" | F | stays: the form |
| "`off` allows every spawn," | B | M, LLR-040: "The dial off, or no dial declared in either home, allows a spawn" |
| "`ask` defers each spawn to acceptance," | B | M, LLR-040: "ask asks for acceptance" |
| "`deny` refuses it." | B | M, LLR-040: "deny refuses it" |
| "It ships visible at `off` —" | B | A-T, LLR-040 gains "The shipped process configuration declares the dial at off."; driven by `tests/test_rule_sync.py::test_the_shipped_template_declares_every_checks_dial_at_todays_default`; untagged: the test gains TC-043's tag |
| "an opt-in dial readable without being armed —" | C | leaves the body; rationale |
| "and an undeclared key reads as `off`." | B | M, LLR-040: "or no dial declared in either home, allows a spawn" |
| "A file that is present but does not parse reads `ask`," | B | M, LLR-040: "a process configuration that is present but does not parse asks" |
| "resolved against any legacy one-word declaration to whichever of the two is more restrictive;" | B | M, LLR-040: "or refuses where the legacy declaration denies" |
| "an absent file allows." | B | M, LLR-040: "no dial declared in either home, allows a spawn" |
| "The `SUBAGENT_GATE=allow` launcher environment slot overrides the declaration" | B | M, LLR-040: "applies the allow override set in its environment" |
| "for a deliberately supervised run." | C | leaves the body; rationale |

### 4.2 Group 3's rows and cases

**LLR-493** (CLARITY; 554 to 1,062). Gains: a scan it cannot perform exits 2,
scanning nothing and naming what failed on the error stream (a git read that
fails, outside a repository or over a range it cannot resolve; a commit
message file it cannot read; with the privacy layer on, an author identity it
cannot resolve); the sweep reads no binary file and, outside a git checkout,
reads the files under the root less the version-control, output-cache,
dependency, virtual-environment and bytecode-cache directories. IF-032's
exit-2 clause is E to this text. Clause to test (TC-586; per-test tags): each
leak on its line with its location and label
(`test_secrets_floor_runs_with_privacy_off`, `test_range_mode_catches_history_and_messages`,
`test_secrets_floor_in_repo_and_range_modes_with_privacy_off`,
`test_repo_sweep_fresh_scaffold_passes_then_seeded_leak_fails`, and
`test_message_mode_scans_a_commit_message_file`, which gains TC-586's tag for
the message's label); the summary and the clean line
(`test_a_sweep_names_the_scan_and_the_layers_that_ran_clean_or_not`); both
layers off (`test_secrets_scan_off_opts_out`); exit 1 or 0 (the same sweep
test); exit 2 per cause (`test_a_range_git_cannot_resolve_is_not_scanned`,
`test_a_staged_scan_outside_a_repository_is_not_scanned`,
`test_an_unreadable_message_file_is_not_scanned`,
`test_an_author_identity_git_cannot_resolve_is_not_judged`, all new); the
sweep's files (`test_repo_sweep_fresh_scaffold_passes_then_seeded_leak_fails`;
`test_the_sweep_off_a_checkout_skips_binary_files_and_tool_directories`, new).
**Partly driven**: a commit message's leak location (`commit message:<n>`) is
asserted by no test, only its label (section 16).

**LLR-031** (CLARITY; 1,010 to 1,147). Gains: a dial declared in neither home
reads as its built-in default; an unreadable declaration's answer carries its
cause on the error stream. Clause to test (TC-031): the 22 clauses the
read-only pass tabled, the new ones driven by
`tests/test_process_config.py::test_declared_policy_prefers_the_toml_then_the_legacy_file_then_the_default`
(gains TC-031's tag) and `test_every_hook_refuses_an_unreadable_policy_file`;
`test_the_hook_answer_and_the_checker_agree_in_process`, which drives the
unreadable answer's token, gains TC-031's tag. **Undriven existing clauses**
(section 16): a gate declaration outside the policies table beside a legacy
gate declaration; a direct reviewer declaration beside a copy under another
table; "an unreadable declaration requires the reviewer"; the "only when that
key is absent" side of the legacy record; the mixed answer's token (only the
hooks' refusal of it is asserted).

**LLR-022** (CLARITY; 501 to 686). Gains: an unfetchable copy is named on a
skip line giving the reason; a manifest declaring no copy says there is
nothing to check; a run writes nothing to the project, a drifted copy left as
it is. Clause to test (TC-022; `tests/test_check_vendored.py` module-tagged):
drift (`test_drift_warns_and_strict_fails`); missing
(`test_missing_vendored_file_warns`); OK (`test_matching_copy_is_ok`); the
count and exit 0, the strict FAIL and exit 1 (`test_drift_warns_and_strict_fails`,
`test_missing_vendored_file_warns`); the skip (`test_offline_degrades_to_skip`;
`test_an_unfetchable_copy_is_named_on_its_skip_line`, new, which round 1
found depending on a socket and a timeout and replaced by
`test_an_unfetchable_copy_is_named_on_its_skip_line_giving_the_reason`, the
failure injected and the reason asserted: section 19); no manifest
(`test_no_manifest_is_a_noop`); an empty manifest
(`test_a_manifest_declaring_no_copy_says_so`, new); nothing written
(`test_a_drift_run_writes_nothing`, new). **Partly driven**: a missing copy's
warning line is asserted to say "missing", not to name the copy (section 16;
driven in the fix range). Round 1 moved IF-036's comparison rule into this
row (section 19).

**LLR-040** (CLARITY; 1,136 to 1,550). Gains: an empty payload is deferred; a
failure is logged as naming no tool, the decision allow and a reason saying
the gate failed open, and prints nothing; the log is created with its
directory; an unwritable log changes no decision, exit or payload; the shipped
process configuration declares the dial at off. Clause to test (TC-043;
`tests/test_subagent_gate.py` module-tagged): the 19 clauses the read-only
pass tabled, each driven; the new ones by `test_an_empty_payload_is_deferred`,
`test_a_failure_is_logged_as_failing_open_and_prints_nothing`,
`test_an_unwritable_log_changes_no_decision` (all new), `test_hook_denies_and_exits_2`
(the directory) and
`tests/test_rule_sync.py::test_the_shipped_template_declares_every_checks_dial_at_todays_default`
(gains TC-043's tag).

**Cases amended** (text only): TC-586 (the exit 2 causes and the sweep's
files); TC-031 (the default and the cause; its expected had been the bare
"Satisfies SR-031 AcceptanceCriteria"); TC-022 (each clause, the suite's name
gone); TC-043 (each clause; the code names `Task/Agent`, `permissionDecision`
and `SUBAGENT_GATE` scrubbed, and "under ask defers", which the code does not
do, corrected to "ask asks").

### 4.3 Group 3's new tests, red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a range git cannot resolve reads as no finding | `test_a_range_git_cannot_resolve_is_not_scanned` | `AssertionError: check_privacy: git log failed for range 'no-such-ref..HEAD' (is this a git repo with that range?)` | 1 failed in 5.26s |
| a staged read that fails reads as no finding | `test_a_staged_scan_outside_a_repository_is_not_scanned` | `AssertionError: check_privacy: git diff --cached failed (not a git repo?)` | 1 failed in 4.12s |
| an unreadable message file reads as empty | `test_an_unreadable_message_file_is_not_scanned` | `AssertionError: check_privacy: clean (commit message; secrets floor).` | 1 failed in 4.13s |
| an unresolved author identity is judged clean | `test_an_author_identity_git_cannot_resolve_is_not_judged` | `AssertionError: assert 0 == 2` | 1 failed in 0.19s |
| the sweep reads binary files | `test_the_sweep_off_a_checkout_skips_binary_files_and_tool_directories` | `AssertionError: blob.bin:1: [home-dir path] <a home-directory path>` | 1 failed in 5.84s |
| the walk skips no tool directory | `test_the_sweep_off_a_checkout_skips_binary_files_and_tool_directories` | `AssertionError: .venv/x.txt:1: [home-dir path] <a home-directory path>` | 1 failed in 5.77s |
| a drifted copy is rewritten from upstream | `test_a_drift_run_writes_nothing` | `AssertionError: check_vendored: OK - vendored copies match the pinned upstream.` | 1 failed in 0.43s |
| an empty manifest prints no reason | `test_a_manifest_declaring_no_copy_says_so` | `AssertionError: assert 'nothing to check' in ''` | 1 failed in 0.39s |
| the skip line drops the copy's name | `test_an_unfetchable_copy_is_named_on_its_skip_line` | `AssertionError: check_vendored: skipped a copy (network unavailable: timed out)` | 1 failed in 1.41s |
| an empty payload is a parse failure | `test_an_empty_payload_is_deferred` | `AssertionError: assert not True` | 1 failed in 0.27s |
| the failure path prints a payload | `test_a_failure_is_logged_as_failing_open_and_prints_nothing` | `AssertionError: {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow", "permissionDecisionReason": "gate error"}}` | 1 failed in 0.27s |
| the failure record names a tool | `test_a_failure_is_logged_as_failing_open_and_prints_nothing` | `AssertionError: Task	allow	gate error, failing open: Expecting value: line 1 column 1 (char 0)` | 1 failed in 0.28s |
| a log write failure escapes | `test_an_unwritable_log_changes_no_decision` | `AssertionError: Traceback (most recent call last):` | 1 failed in 0.27s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 3 commit" -->

### 4.4 Group 3's items for the coordinator

- **D7 proposals**: IF-036's "with a timeout"; IF-169's "naming the dial and
  the value it read" (section 15).
- **A stale clause dropped**: IF-005's "or the scanned range" (section 17).
- **Undriven or partly driven clauses in touched rows** (section 16): LLR-493's
  commit-message location; LLR-031's five; LLR-022's missing-copy naming.
- **IF-037's old cell** carried a behaviour its body did not (the privacy keys
  outside the policies table); it is recorded as a clause of IF-037 and is M
  in LLR-031.

## 5. Group 4: the document parse, the readability report, the test-first order, the assumption gate and the flag axis

### 5.1 The bodies

#### IF-077 (call, CMP-007; LLR-077) in `project-trajectory/scripts/check_docs.py`

Old body:

    `parse_doc(path) -> {"links": ..., "anchors": ...}` — one
    Markdown document's outbound links and the anchor set it exposes, the
    anchors produced by THIS module's slugifier. A caller resolving the anchor
    half of a `doc#anchor` reference joins on that set rather than writing a
    second slugifier, so the same reference can never resolve here and dangle
    there. The import is safely OPTIONAL: this module is absent from a partial
    scaffold, and a caller that cannot import it is expected to degrade to the
    path half alone rather than fail.

New form (the generated cell, joined): request: one Markdown document's path; answer: its outbound links and the anchor set it exposes

| Clause | Class | Disposition |
|---|---|---|
| "`parse_doc(path) -> {"links": ..., "anchors": ...}` —" | S | a binding name: docstring prose outside the body |
| "one Markdown document's outbound links and the anchor set it exposes," | F | stays: the form |
| "the anchors produced by THIS module's slugifier." | B | M, LLR-077: "read from the documentation link check's own parse of that document" |
| "A caller resolving the anchor half of a `doc#anchor` reference joins on that set rather than writing a second slugifier," | B | M, LLR-077: "A SpecRef's anchor names a heading of its Markdown document, read from the documentation link check's own parse of that document" |
| "so the same reference can never resolve here and dangle there." | C | leaves the body; rationale |
| "The import is safely OPTIONAL: this module is absent from a partial scaffold," | C | leaves the body; where the module ships |
| "and a caller that cannot import it is expected to degrade to the path half alone rather than fail." | B | A-N, LLR-077 gains "Where the documentation link check cannot be loaded, a SpecRef's anchor is not judged while its path still is."; driven by `tests/test_trajectory.py::test_specref_anchor_is_not_judged_without_the_link_check`; see the breakage table |

#### IF-187 (exit-code, CMP-007; LLR-256) in `project-trajectory/scripts/check_readability.py`

Old body:

    the per-change readability verdict the harness reads back from
    a `[step:readability]`. It reads `[readability]` from the stack profile:
    `measures`, the names to run, and `gating`, the declared measures whose
    worsening refuses. Each worsening is one stdout line naming the measure, the
    part and the delta — WARN for a reporting-only measure, FAIL for a gating
    one — and one summary line follows. A name no adapter measures, and a
    gating name `measures` does not declare, and a gating name for a measure
    that is report-only by its own contract, each print one WARN line naming
    it; a change that cannot be read prints one SKIP line per declared measure
    saying why it was not evaluated. Exit 1 only when a gating measure
    worsened; exit 0 for everything else, those lines included. argparse's
    own exit 2 for a malformed command line is the one other code.

New form (the generated cell, joined): 1 a gating measure worsened · 0 otherwise · 2 a malformed command line

| Clause | Class | Disposition |
|---|---|---|
| "the per-change readability verdict" | F | stays: the form |
| "the harness reads back from a `[step:readability]`." | C | leaves the body; who calls it |
| "It reads `[readability]` from the stack profile: `measures`, the names to run," | B | M, LLR-256: "reads the declared measures from the stack profile's readability section, a list of measure names" |
| "and `gating`, the declared measures whose worsening refuses." | B | M, LLR-256: "The exit is nonzero only for a worsening in a measure the profile declares gating." |
| "Each worsening is one stdout line naming the measure, the part and the delta" | B | M, LLR-256: "Each worsening prints one line naming the measure, the part and the delta" |
| "— WARN for a reporting-only measure, FAIL for a gating one —" | B | A-T, LLR-256 gains "on standard output, marked WARN for a reporting-only measure and FAIL for a gating one,"; driven by `tests/test_check_readability.py::test_a_worsening_in_a_reporting_only_measure_exits_zero`; `tests/test_check_readability.py::test_a_worsening_in_a_gating_measure_exits_nonzero` |
| "and one summary line follows." | B | A-T, LLR-256 gains "and one summary line counting the worsenings follows."; driven by `tests/test_check_readability.py::test_an_injected_second_measure_reports_beside_complexity_in_one_report` |
| "A name no adapter measures," | B | A-T, LLR-256 gains "A declared name no adapter measures, and a gating name the declared measures do not include, each print one line naming it."; driven by `tests/test_check_readability.py::test_an_unknown_measure_is_reported_by_name_and_exits_zero` |
| "and a gating name `measures` does not declare," | B | A-T, LLR-256 (the naming clause, above); driven by `tests/test_check_readability.py::test_an_undeclared_gating_name_is_reported_by_name_and_exits_zero` |
| "and a gating name for a measure that is report-only by its own contract, each print one WARN line naming it;" | B | E, LLR-261: "a profile naming it gating gets one WARN line and no refusal" |
| "a change that cannot be read prints one SKIP line per declared measure saying why it was not evaluated." | B | A-T, LLR-256 gains "A change that cannot be read prints one SKIP line for each declared measure, naming it and saying the change could not be read"; driven by `tests/test_check_readability.py::test_an_unreadable_change_is_a_skip_that_exits_zero` |
| "Exit 1 only when a gating measure worsened; exit 0 for everything else," | F | stays: the form |
| "those lines included." | B | M, LLR-256: "The exit is nonzero only for a worsening in a measure the profile declares gating." |
| "argparse's own exit 2 for a malformed command line is the one other code." | F | stays: the form |

#### IF-188 (call, CMP-007; LLR-256) in `project-trajectory/scripts/check_complexity.py`

Old body:

    the complexity measure's own parts, which the per-change
    readability report calls instead of copying. `census(root, includes)`
    scores every function under `root`; `functions(tree)` is its naming rule,
    one `(qualified name, node)` per census row; `read_baseline(path)` reads
    the stamped debt; `compare(over, old)` returns `(grew, improved)`.
    `BASELINE` and `DEFAULT_THRESHOLD` are the carrier path and the threshold a
    baseline is stamped at. `source_paths(root, includes)` is the file walk
    under both the census and the flag-axis count. The caller holds no copy of any of them, so a
    function the report calls worse is one this census calls worse.

New form (the generated cell, joined): request: a source root and include patterns, a parsed module, a baseline's location, or the rows over the threshold with the stamped rows; answer: every function's complexity score, one qualified name and node per census row, the stamped debt, the files under the root the patterns include, or the rows that grew and those that improved; with the baseline carrier's location and the threshold a baseline is stamped at

| Clause | Class | Disposition |
|---|---|---|
| "the complexity measure's own parts," | F | stays: the form |
| "which the per-change readability report calls instead of copying." | B | M, LLR-256: "the complexity adapter calls the complexity census's own census, baseline reader and comparison rather than copying them" |
| "`census(root, includes)`" | S | a binding name: docstring prose outside the body |
| "scores every function under `root`;" | F | stays: the form |
| "`functions(tree)` is its naming rule, one `(qualified name, node)` per census row; `read_baseline(path)` reads the stamped debt; `compare(over, old)` returns `(grew, improved)`. `BASELINE` and `DEFAULT_THRESHOLD` are the carrier path and the threshold a baseline is stamped at." | F | stays: the form; the names are S, kept outside the body |
| "`source_paths(root, includes)` is the file walk" | F | stays: the form |
| "under both the census and the flag-axis count." | B | E, LLR-261: "It walks files through the complexity census's file walk" |
| "The caller holds no copy of any of them (the census, the baseline reader, the comparison)," | B | M, LLR-256: "the complexity adapter calls the complexity census's own census, baseline reader and comparison rather than copying them" |
| "(the naming rule and the file walk)" | B | E, LLR-261: "each function the complexity census names (module-level functions and a class's methods, named as the census names them)" |
| "(the carrier path and the threshold)" | B | D7 proposed (docstring prose outside the body, pending the coordinator): that the two constants are read through the census module rather than copied: a design note no consumer observes, and no test drives it |
| "so a function the report calls worse is one this census calls worse." | C | leaves the body; rationale |

#### IF-198 (exit-code, CMP-007; LLR-257) in `project-trajectory/scripts/check_test_first.py`

Old body:

    the test-first verdict the harness reads back from the
    `test-first` step. Each requirement with a test case accepted for it after
    its implementation landed, or not accepted, prints one WARN line naming the
    requirement, the implementation commit, every late acceptance commit and
    every test case not accepted, with the warning that their results may not
    reflect the intended behaviour, and one summary line follows; a history with none prints one OK line. An unreadable history, and
    a declared start that cannot be read, each print one WARN line saying the
    order was not judged and that this is not a pass. A requirement whose
    order rests on an acceptance with no exact date is named on its WARN line as
    one whose order cannot be read, and counts in the summary. The exit is 0
    for every one of those. `--strict` prints FAIL instead of WARN and exits 1 for each
    of them but the OK line; the shipped step never passes it. argparse's own
    exit 2 for a malformed command line is the one other code.

New form (the generated cell, joined): 0 every report: none, a finding, an unreadable history or an unreadable declared start · 1 any of them but none, under the strict flag · 2 a malformed command line

| Clause | Class | Disposition |
|---|---|---|
| "the test-first verdict the harness reads back from the `test-first` step." | C | leaves the body; who calls it |
| "Each requirement with a test case accepted for it after its implementation landed, or not accepted, prints one" | B | M, LLR-257: "the check reports each one accepted for it after the landing, naming the requirement, the implementation commit and each such acceptance commit" |
| "WARN" | B | A-T, LLR-257 gains "Each requirement it reports prints one line marked WARN, or FAIL in its strict mode,"; driven by `tests/test_check_test_first.py::test_the_printed_report_names_the_requirement_and_every_commit`; `tests/test_check_test_first.py::test_the_strict_report_marks_each_line_fail`; N for the strict half |
| "line naming the requirement, the implementation commit, every late acceptance commit and every test case not accepted, with the warning that their results may not reflect the intended behaviour," | B | M, LLR-257: "by name, on one line carrying the warning that those test cases' results may not reflect the intended behaviour" |
| "and one summary line follows; a history with none prints one OK line." | B | A-N, LLR-257 gains "and the report closes on one summary line counting the requirements it reported, or, with none to report, on one OK line."; driven by `tests/test_check_test_first.py::test_the_report_closes_on_its_count_or_on_one_ok_line`; see the breakage table |
| "An unreadable history," | B | M, LLR-257: "are reported as unreadable, never as a pass" |
| "and a declared start that cannot be read, each print one WARN line saying the order was not judged and that this is not a pass." | B | A-N, LLR-257 gains "A declared start that cannot be read, like a history that cannot be read, prints one line, marked WARN or in its strict mode FAIL, saying the order was not judged and that this is not a pass."; driven by `tests/test_check_test_first.py::test_an_unreadable_declared_start_is_not_judged_never_passing`; see the breakage table |
| "A requirement whose order rests on an acceptance with no exact date is named" | B | M, LLR-257: "otherwise the requirement is reported as unread, never as a pass" |
| "on its WARN line as one whose order cannot be read, and counts in the summary." | B | A-N, LLR-257 gains "a requirement whose order cannot be read saying so on its line and counting among those reported"; driven by `tests/test_check_test_first.py::test_the_report_closes_on_its_count_or_on_one_ok_line`; see the breakage table |
| "The exit is 0 for every one of those." | F | stays: the form |
| "`--strict` prints FAIL instead of WARN" | B | A-N, LLR-257 (the marking clause, above); driven by `tests/test_check_test_first.py::test_the_strict_report_marks_each_line_fail`; see the breakage table |
| "and exits 1 for each of them but the OK line;" | F | stays: the form |
| "the shipped step never passes it." | B | M, LLR-257: "in its strict mode, which that built-in step does not pass" |
| "argparse's own exit 2 for a malformed command line is the one other code." | F | stays: the form |

#### IF-199 (call, CMP-006; LLR-257) in `project-trajectory/scripts/gen_arch_map.py`

Old body:

    the back-link GRAMMAR, offered for reading history.
    `backlink_ids(line)` returns the spine ids one line of text declares, and
    `IMPLEMENTS_MARKER` and `BACKLINK_EXTS` name the declaration token and the
    file types the reverse-coverage scan reads. A caller applying them to the
    lines a commit adds counts exactly what the coverage scan and the map
    count, so an implementation's landing read from history cannot disagree
    with either about what a declaration is. The function is pure: text in,
    ids out.

New form (the generated cell, joined): request: one line of text; answer: the spine ids that line declares; with the declaration token and the file types the reverse-coverage scan reads

| Clause | Class | Disposition |
|---|---|---|
| "the back-link GRAMMAR, offered for reading history." | C | leaves the body; what a caller uses it for |
| "`backlink_ids(line)`" | S | a binding name: docstring prose outside the body |
| "returns the spine ids one line of text declares," | F | stays: the form |
| "and `IMPLEMENTS_MARKER` and `BACKLINK_EXTS`" | S | a binding name: docstring prose outside the body |
| "name the declaration token and the file types the reverse-coverage scan reads." | F | stays: the form |
| "A caller applying them to the lines a commit adds counts exactly what the coverage scan" | B | M, LLR-257: "in a file type the reverse back-link scan reads, a back-link line naming it or one of its design rows, read with the one back-link grammar that scan defines" |
| "and the map count," | B | E, LLR-204: "backlink_ids is the ONE definition of a purpose declaration" |
| "so an implementation's landing read from history cannot disagree with either about what a declaration is." | C | leaves the body; rationale |
| "The function is pure:" | B | D7 proposed (docstring prose outside the body, pending the coordinator): that the grammar reads no file and keeps no state: an implementation property no consumer observes beyond the answer itself, and no test drives it (the plan's sample, IF-089, "or D7") |
| "text in, ids out." | F | stays: the form |

#### IF-230 (exit-code, CMP-007; LLR-242) in `project-trajectory/scripts/check_assumption_gate.py`

Old body:

    the assumption gate's steps, as a command.
    `check_assumption_gate.py --step <STEPS member> [--root <dir>]` prints one
    line per finding, `FAIL: <finding>` with the gate on (`[checks]
    assumption_gate = true`) or `ADVISORY: <finding>` otherwise (the
    `assumption-gate` step's reach-caused advisories become one `ADVISORY:`
    count line while no stakeholder is agreed), then, when the tree lacks an
    input the step reads (`READS`), one unlabelled line `<step>: absent, read
    as empty: <name>, ...` naming each, in `INPUTS` order, which is no finding
    and never sets the exit code, then a summary line naming the step, and
    exits 1 when a finding FAILS, else 0. It reads
    the registries under `<root>/docs`, and for `assumption-evidence` the
    observation records and the acceptance acts accepting risks; it writes
    nothing. `check.py` runs it as the built-in steps of the same names.

New form (the generated cell, joined): --step assumption-gate|crossing-allocation|interface-allocation|assumption-evidence [--root]: FAIL: or ADVISORY: lines, a line naming absent registries, a summary line; 1 when the gate is on and a finding stands, else 0

| Clause | Class | Disposition |
|---|---|---|
| "the assumption gate's steps, as a command." | F | stays: the form |
| "`check_assumption_gate.py --step <STEPS member> [--root <dir>]`" | F | stays: the form; the script's name is dropped |
| "prints one line per finding, `FAIL: <finding>` with the gate on (`[checks] assumption_gate = true`)" | B | M, LLR-242: "with the gate on, each finding prints as a failure line and the step exits 1" |
| "or `ADVISORY: <finding>` otherwise" | B | M, LLR-242: "with it off the same findings print as advisories and the step passes" |
| "(the `assumption-gate` step's reach-caused advisories become one `ADVISORY:` count line while no stakeholder is agreed)," | B | M, LLR-242: "only the reach-caused advisories (those absent when the same judgement runs with an empty reach) are folded into one advisory line counting them while no stakeholder is agreed" |
| "then, when the tree lacks an input the step reads (`READS`), one unlabelled line `<step>: absent, read as empty: <name>, ...` naming each, in `INPUTS` order," | B | A-T, LLR-242 gains "Each of the gate's steps prints, before its summary line, one line naming each registry it reads that the project lacks, in a fixed order, and no such line when it lacks none;"; driven by `tests/test_assumption_gate_absent.py::test_each_step_names_every_registry_it_reads_on_a_tree_holding_none`; `tests/test_assumption_gate_absent.py::test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other` |
| "which is no finding and never sets the exit code," | B | A-T, LLR-242 gains "that line is no finding, carries no failure label and leaves the exit as the findings set it."; driven by `tests/test_assumption_gate_absent.py::test_each_step_names_every_registry_it_reads_on_a_tree_holding_none`; `tests/test_checker_census_driven.py::test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict` |
| "then a summary line naming the step," | B | M, LLR-242: "each run ending on a summary line naming the step" |
| "and exits 1 when a finding FAILS, else 0." | F | stays: the form |
| "It reads the registries under `<root>/docs`," | B | A-T, LLR-242 gains "A step reads the registries of the project root it is given and writes nothing."; driven by `tests/test_assumption_gate_absent.py::test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other`; `tests/test_assumption_gate_absent.py::test_each_step_names_every_registry_it_reads_on_a_tree_holding_none` |
| "and for `assumption-evidence` the observation records and the acceptance acts accepting risks;" | B | E, LLR-243: "the step reads the observation records and each accepted risk's acceptance act to compute those readings" |
| "it writes nothing." | B | A-T, LLR-242 (the reading clause, above); driven by `tests/test_assumption_gate_absent.py::test_each_step_names_every_registry_it_reads_on_a_tree_holding_none` |
| "`check.py` runs it as the built-in steps of the same names." | B | M, LLR-242: "The harness gains a built-in assumption-gate step at the DevStg-Boundary threshold, named among its built-in steps" |

#### IF-239 (call, CMP-007; LLR-261) in `project-trajectory/scripts/flag_axis.py`

Old body:

    the flag-axis measure's own parts, which the per-change
    readability report calls instead of copying. `reading(tree)` is one
    module's `Reading`: `functions`, one `(name, flags)` per flag function in
    census order, and `sites`, one `(line, callee)` per boolean-literal call
    site. `compare(now, row)` is None unless a count rose above the stamped
    `(functions, sites)` row (None reads as `(0, 0)`), and otherwise the delta
    text naming each count that rose. `read_baseline(path)` reads the stamped
    rows as `{path: (functions, sites)}`, empty when unstamped. `BASELINE` is
    the carrier path.

New form (the generated cell, joined): request: one parsed module, a reading with its stamped row, or the baseline's location; answer: the module's flag functions as name and flags and its boolean-literal call sites as line and callee, nothing or a delta naming each count that rose, or the stamped rows by module path; with the baseline carrier's location

| Clause | Class | Disposition |
|---|---|---|
| "the flag-axis measure's own parts, which the per-change readability report calls instead of copying." | B | M, LLR-261: "The readability report's flag-axis adapter runs the reading and the comparison over each touched Python module" |
| "`reading(tree)` is one module's `Reading`: `functions`, one `(name, flags)` per flag function" | F | stays: the form; the names are S, kept outside the body |
| "in census order," | B | A-N, LLR-261 gains "A reading lists a module's flag functions in the order the census names them"; driven by `tests/test_flag_axis.py::test_a_reading_lists_flag_functions_in_census_order`; see the breakage table |
| "and `sites`, one `(line, callee)` per boolean-literal call site." | F | stays: the form |
| "`compare(now, row)` is None unless a count rose above the stamped `(functions, sites)` row" | B | M, LLR-261: "Its comparison returns nothing unless a count rose above the module's stamped row in the flag-axis baseline" |
| "(None reads as `(0, 0)`)," | B | M, LLR-261: "an absent row reading as zero" |
| "and otherwise the delta text naming each count that rose." | B | M, LLR-261: "and otherwise the delta naming each count that rose" |
| "`read_baseline(path)` reads the stamped rows as `{path: (functions, sites)}`," | F | stays: the form |
| "empty when unstamped." | B | A-N, LLR-261 gains "an unstamped baseline reads as no rows"; driven by `tests/test_flag_axis.py::test_an_unstamped_baseline_reads_as_no_rows`; see the breakage table |
| "`BASELINE` is the carrier path." | F | stays: the form |

#### IF-240 (cli, CMP-007; LLR-261) in `project-trajectory/scripts/flag_axis.py`

Old body:

    the flag-axis report's command line. `--root` (default the
    working directory), `--include GLOB` (repeatable; default the complexity
    census's surface), `--baseline PATH` (default `docs/flag-axis-baseline`)
    and `--restamp`, which rewrites the baseline from the current reading.
    It prints one SKIP line per included file it cannot read or parse and
    goes on. Without `--restamp` it prints one line per counted module, then one total
    line against the stamped rows, then one WARN line per module above its row
    or one OK line. It exits 0 in every case; argparse's own exit 2 for a
    malformed command line is the one other code.

New form (the generated cell, joined): --root DIR · --include GLOB, repeatable · --baseline PATH · --restamp, taking no value; exit 0 always, 2 a malformed command line

| Clause | Class | Disposition |
|---|---|---|
| "the flag-axis report's command line. `--root`" | F | stays: the form |
| "(default the working directory)," | B | A-N, LLR-261 gains "Run directly, it reads the project root it is given, else the working directory, and the files the include patterns it is given name, else the complexity census's surface,"; driven by `tests/test_flag_axis.py::test_with_no_root_or_include_it_reads_the_census_surface_of_the_working_directory`; see the breakage table |
| "`--include GLOB` (repeatable;" | F | stays: the form |
| "default the complexity census's surface)," | B | A-N, LLR-261 (the reading clause, above); driven by `tests/test_flag_axis.py::test_with_no_root_or_include_it_reads_the_census_surface_of_the_working_directory`; see the breakage table |
| "`--baseline PATH`" | F | stays: the form |
| "(default `docs/flag-axis-baseline`)" | B | A-T, LLR-261 gains "against the baseline it is given, else the kit's flag-axis baseline."; driven by `tests/test_flag_axis.py::test_a_restamp_records_each_counted_module_and_reads_back_level` |
| "and `--restamp`," | F | stays: the form |
| "which rewrites the baseline from the current reading." | B | M, LLR-261: "its re-stamp rewrites the baseline" |
| "It prints one SKIP line per included file it cannot read or parse and goes on." | B | M, LLR-261: "Run directly, the flag-axis report prints one SKIP line per included file it cannot read or parse and goes on" |
| "Without `--restamp`" | B | A-N, LLR-261 gains "A re-stamp prints one line saying how many rows it stamped, in place of the report."; driven by `tests/test_flag_axis.py::test_a_restamp_prints_its_count_in_place_of_the_report`; see the breakage table |
| "it prints one line per counted module, then one total line against the stamped rows," | B | M, LLR-261: "one line per counted module and one total line against the stamped rows" |
| "then one WARN line per module above its row" | B | A-T, LLR-261 gains "then one WARN line for each module above its stamped row, or one OK line when none is"; driven by `tests/test_flag_axis.py::test_a_reading_above_its_stamped_row_warns_and_still_exits_zero`; `tests/test_flag_axis.py::test_a_report_with_no_module_above_its_row_ends_on_one_ok_line`; N for the OK half |
| "or one OK line." | B | A-N, LLR-261 (the WARN or OK clause, above); driven by `tests/test_flag_axis.py::test_a_report_with_no_module_above_its_row_ends_on_one_ok_line`; see the breakage table |
| "It exits 0 in every case;" | B | M, LLR-261: "and exits 0 in every case" |
| "argparse's own exit 2 for a malformed command line is the one other code." | F | stays: the form |

### 5.2 Group 4's rows and cases

**LLR-077** (CLARITY; 458 to 569). Gains "Where the documentation link check
cannot be loaded, a SpecRef's anchor is not judged while its path still is."
Clause to test (TC-077; per-test tags): the ten clauses the read-only pass
tabled, each driven, and the new one by
`tests/test_trajectory.py::test_specref_anchor_is_not_judged_without_the_link_check`
(new). **Partly driven**: "names the nearest similar heading where there is
one": no test drives a dangling anchor with no near heading (section 16).

**LLR-256** (CLARITY; 898 to 1,292). Gains: each worsening line on standard
output, marked WARN for a reporting-only measure and FAIL for a gating one, and
a summary line counting the worsenings; a declared name no adapter measures,
and a gating name the declared measures do not include, each print one line
naming it; a change that cannot be read prints one SKIP line per declared
measure. Clause to test (TC-249; `tests/test_check_readability.py`
module-tagged): the 14 clauses the read-only pass tabled, and the new ones by
`test_a_worsening_in_a_reporting_only_measure_exits_zero`,
`test_a_worsening_in_a_gating_measure_exits_nonzero`,
`test_an_injected_second_measure_reports_beside_complexity_in_one_report`,
`test_an_unknown_measure_is_reported_by_name_and_exits_zero`,
`test_an_undeclared_gating_name_is_reported_by_name_and_exits_zero` and
`test_an_unreadable_change_is_a_skip_that_exits_zero` (one measure declared, so
"for each declared measure" is driven for one). **Undriven**: "A measure
cannot join until it can name the part it worsened." (section 16).

**LLR-257** (CLARITY; 4,445 to 4,942: over 2,000, the slice's largest row).
Gains: each reported requirement's line marked WARN, or FAIL in the strict
mode, an unread one saying so and counted; the summary line, or one OK line; a
declared start that cannot be read prints one line saying the order was not
judged and that this is not a pass. Clause to test (TC-250 and its siblings;
`tests/test_check_test_first.py` module-tagged TC-250): the 63 clauses the
read-only pass tabled, and the new ones by
`test_the_printed_report_names_the_requirement_and_every_commit`,
`test_the_strict_report_marks_each_line_fail`,
`test_the_report_closes_on_its_count_or_on_one_ok_line` and
`test_an_unreadable_declared_start_is_not_judged_never_passing` (all three new).
**Undriven existing clauses** (section 16; the row is the slice's heaviest
exposure): "found by the act ledger's one history walk widened to those
copies" and "through the shared row reader and acceptance-act rule" (how the
code is built); "each commit's copies are read against every parent's" (no
merge in the tests changes the record on both sides); "in this repository the
cut is the vocabulary move, which reached trunk at the declared start" (a fact
about this repository); a commit that adds a new pair with no ledger entry; a
commit whose parent's ledger is malformed; a declaring line landing on a side
branch (ordered at its merge); "a rewrite that keeps the start on trunk is read
as the history it now is"; and the sameness of the back-link grammar with the
scan's (only a two-id line is driven).

**LLR-242** (CLARITY; 1,501 to 1,851). Gains: each step prints, before its
summary line, one line naming each registry it reads that the project lacks,
in a fixed order, and none when it lacks none; that line is no finding,
carries no failure label and leaves the exit as the findings set it; a step
reads the registries of the project root it is given and writes nothing.
Clause to test (TC-237 and TC-639): the 22 clauses the read-only pass tabled,
and the new ones by
`tests/test_assumption_gate_absent.py::test_each_step_names_every_registry_it_reads_on_a_tree_holding_none`,
`tests/test_assumption_gate_absent.py::test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other`
and
`tests/test_checker_census_driven.py::test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict`,
all three already in TC-639's evidence. **Undriven at the gate**: "sharing one
of its need references" and "the class the requirement classifier already
gives it" (only the classifier's own tests, tagged to another case, drive the
shared-need rule; section 16).

**LLR-261** (CLARITY; 1,466 to 2,000). Gains: the WARN or OK line; run
directly, the root, the include patterns and the baseline it is given, else
the working directory, the census's surface and the kit's baseline; a
re-stamp prints only its count line; a reading lists flag functions in the
census's order; an unstamped baseline reads as no rows. Clause to test
(TC-256; `tests/test_flag_axis.py` module-tagged): the 23 clauses the read-only
pass tabled, and the new ones by
`test_a_reading_above_its_stamped_row_warns_and_still_exits_zero`,
`test_a_report_with_no_module_above_its_row_ends_on_one_ok_line`,
`test_with_no_root_or_include_it_reads_the_census_surface_of_the_working_directory`,
`test_a_restamp_records_each_counted_module_and_reads_back_level` (the
default baseline), `test_a_restamp_prints_its_count_in_place_of_the_report`,
`test_a_reading_lists_flag_functions_in_census_order` and
`test_an_unstamped_baseline_reads_as_no_rows` (five new). **Not a testable
clause**: "which is downward-only by convention" (section 16).

**Cases amended** (text only): TC-077 (each SpecRef case; it said only "Run
Deliverable/status coherence and strict open-SpecRef cases"); TC-249 (the
marks, the summary, the named names, the SKIP line); TC-250 (the report's
lines; "--strict" scrubbed twice); TC-639 (the fixed order of the registries
named); TC-256 (the order, the unstamped baseline, the defaults, the
re-stamp's line, the OK line; "subprocess", a module's name, scrubbed).

**Two tests re-pinned to the form** (a deliberate change, as slice 1's body
grammar change was): `tests/test_check_readability.py::test_the_stack_profile_contract_names_the_readability_section`
asserted the stack profile's body named the section as `` `[readability]` ``,
backticked; the form names it `[readability]`, so the assertion now reads the
header without the backticks. `tests/test_expected_failure.py::test_the_contract_names_the_key_and_its_refusal`
asserted the body stated "whitespace ignored" and "the marker refuses a
record-checks run and a refresh alike", the behaviour this slice moves to
LLR-368 and LLR-207 (E in IF-022's table); renamed
`test_the_contract_names_the_marker_key`, it asserts the form names the key in
its product section, and TC-421's generated evidence follows the rename. Both
were broken by group 1's commit and are repaired in this group's commit: group
1's run did not include either module (section 14).

### 5.3 Group 4's new tests, red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| an unloadable link check makes every anchor dangle | `test_specref_anchor_is_not_judged_without_the_link_check` | `assert ['WI-001: Spe...n rewritten)'] == []` | 1 failed in 0.33s |
| the strict mode keeps the WARN mark | `test_the_strict_report_marks_each_line_fail` | `AssertionError: test-first: WARN - SR-001 landed at 25b8479506 (its first declaring line); 2 test case(s) were accepted after it: TC-001 at b206a85540` | 1 failed in 6.44s |
| a reported history closes on no count | `test_the_report_closes_on_its_count_or_on_one_ok_line` | `AssertionError: ['test-first: WARN - SR-001 landed at 4df047752f (its first declaring line); the order against TC-001 (no act on recor...root (no [che` | 1 failed in 1.96s |
| a clean history's line is not an OK line | `test_the_report_closes_on_its_count_or_on_one_ok_line` | `AssertionError: ['test-first: no requirement accepted since the root (no [checks] test_first_since declared) has a test case accepted after its implem` | 1 failed in 5.34s |
| an unread order is not named on its line | `test_the_report_closes_on_its_count_or_on_one_ok_line` | `AssertionError: ['test-first: WARN - SR-001 landed at e37d6ecde3 (its first declaring line); the order against TC-001 (no act on recor...e declared) h` | 1 failed in 2.00s |
| an unreadable start is judged as none | `test_an_unreadable_declared_start_is_not_judged_never_passing` | `AssertionError: ['test-first: WARN - SR-001 landed at 4cf3e987d2 (its first declaring line); 2 test case(s) were accepted after it: TC...e declared) h` | 1 failed in 6.16s |
| a reading sorts its flag functions by name | `test_a_reading_lists_flag_functions_in_census_order` | `AssertionError: ['Job.run', 'alpha', 'zeta']` | 1 failed in 0.19s |
| an unstamped baseline is an error | `test_an_unstamped_baseline_reads_as_no_rows` | `FileNotFoundError: [Errno 2] No such file or directory: '<tmp>\\brk7\\test_an_unstamped_baseline_rea0\\no-such-baseline'` | 1 failed in 0.20s |
| with no include the walk reads every module | `test_with_no_root_or_include_it_reads_the_census_surface_of_the_working_directory` | `AssertionError: ['flag_axis: elsewhere/b.py - 1 flag function(s): export(strict, verbose); 0 boolean-literal call site(s)', 'flag_axis...WARN - projec` | 1 failed in 0.19s |
| a re-stamp prints the report too | `test_a_restamp_prints_its_count_in_place_of_the_report` | `AssertionError: ['flag_axis: re-stamped 1 row(s) -> docs/flag-axis-baseline', 'flag_axis: src/a.py - 1 flag function(s): export(strict...(s) in 1 modu` | 1 failed in 0.20s |
| a report with none above prints no OK line | `test_a_report_with_no_module_above_its_row_ends_on_one_ok_line` | `AssertionError: ['flag_axis: src/a.py - 1 flag function(s): export(strict, verbose); 0 boolean-literal call site(s)', 'flag_axis: total - 1 flag funct` | 1 failed in 0.19s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 4 commit" -->

### 5.4 Group 4's items for the coordinator

- **D7 proposals**: IF-188's "(the readability report holds no copy of) the
  carrier path and the threshold"; IF-199's "The function is pure" (section 15).
- **Undriven clauses in touched rows** (section 16): LLR-077's "where there is
  one"; LLR-256's joining rule; LLR-257's nine; LLR-242's two classifier
  clauses; LLR-261's convention. LLR-257 carries the most, and a sitting
  reading it whole will see them; cutting the five that state how the code is
  built or a fact about this repository, and testing the four that are
  behaviour, is the builder's proposal.

## 6. Group 5: the scaffold, the dev-setup operation and the generators

### 6.1 The bodies

#### IF-039 (bytes, CMP-009; LLR-171) in `project-trajectory/registries/README.md`

Old body:

    the blank registry TEMPLATES a scaffold is built from — one
    `*.template.toml` or `*.template.csv` per tier, copied VERBATIM into the
    target repo's own registry paths. The copy is write-once: an existing
    destination is skipped rather than overwritten, so re-running the scaffold
    over a live repo never clobbers authored content. A force flag overrides
    that for every destination except the id watermark, whose whole content is
    history and which nothing in the tree could rebuild. Each template ships a
    `-000` example row, which every loader skips, so a freshly scaffolded
    registry reads empty and nothing gates on the example.

New form (the generated cell, joined): the blank registry templates a scaffold is built from: one TOML or comma-separated template per tier, each holding an example row, copied byte for byte to the project's registry paths

| Clause | Class | Disposition |
|---|---|---|
| "the blank registry TEMPLATES a scaffold is built from — one `*.template.toml` or `*.template.csv` per tier," | F | stays: the form |
| "copied VERBATIM" | F | stays: the form; the identity rule of the bytes |
| "into the target repo's own registry paths." | B | E, LLR-010: "Writes the mapped kit files into the destination root" |
| "The copy is write-once: an existing destination is skipped rather than overwritten," | B | E, LLR-011: "Skips an existing file unless the overwrite is requested" |
| "so re-running the scaffold over a live repo never clobbers authored content." | C | leaves the body; rationale |
| "A force flag overrides that for every destination" | B | E, LLR-011: "Skips an existing file unless the overwrite is requested" |
| "except the id watermark," | B | A-T, LLR-011 gains "the overwrite never replaces the id watermark"; driven by `tests/test_id_watermark_driven.py::test_force_never_overwrites_a_live_repos_marks`; untagged: the test gains TC-011's tag |
| "whose whole content is history and which nothing in the tree could rebuild." | C | leaves the body; rationale |
| "Each template ships a `-000` example row," | F | stays: the form |
| "which every loader skips," | B | E, LLR-166: "with every example row unless the caller asks for them left out" |
| "so a freshly scaffolded registry reads empty and nothing gates on the example." | C | leaves the body; rationale |

#### IF-014 (bytes, CMP-009; LLR-010) in `project-trajectory/scripts/bootstrap.py`

Old body:

    SR-010's obligation delivered as a CLI here — the kit's
    crossing into a downstream repo. It copies the templates into the
    destination under their working names, renaming `*.template.*` and creating
    the layout the process expects, and is IDEMPOTENT without `--force`: an
    existing file is never overwritten, so re-running to pick up kit updates
    cannot clobber a filled-in registry. Every run STAMPS what it wrote — the
    kit's committed identity and the resolved profile — and refuses to stamp a
    real revision from a dirty or non-checkout kit tree, so a scaffold's
    provenance is either true or plainly unknown. Omission never renumbers: an
    omitted section keeps its heading and a resolvable stub, so a citation to a
    numbered section means the same thing in every adopted repo.

New form (the generated cell, joined): the kit's templates and files written into the destination root, each template under its working name, the .template part of its name dropped

| Clause | Class | Disposition |
|---|---|---|
| "SR-010's obligation delivered as a CLI here — the kit's crossing into a downstream repo." | C | leaves the body; a requirement citation; what the seam is |
| "It copies the templates into the destination" | B | M, LLR-010: "Writes the mapped kit files into the destination root" |
| "under their working names, renaming `*.template.*`" | F | stays: the form |
| "and creating the layout the process expects," | B | M, LLR-010: "Writes the mapped kit files into the destination root so the generated harness passes out of the box" |
| "and is IDEMPOTENT without `--force`: an existing file is never overwritten," | B | E, LLR-011: "Skips an existing file unless the overwrite is requested" |
| "so re-running to pick up kit updates cannot clobber a filled-in registry." | C | leaves the body; rationale |
| "Every run STAMPS what it wrote — the kit's committed identity" | B | E, LLR-121: "stamps the kit-version record with the kit's short commit and its date, marked dirty on an uncommitted kit tree" |
| "and the resolved profile —" | B | A-T, LLR-009 gains "The scaffold records the profile it resolved"; driven by `tests/test_profile.py::test_node_scaffold_gates_python_artifacts_and_appends_checklist` |
| "and refuses to stamp a real revision from a dirty" | B | E, LLR-121: "marked dirty on an uncommitted kit tree" |
| "or non-checkout kit tree," | B | A-T, LLR-121 gains "and unknown for a kit that is not a git checkout"; driven by `tests/test_bootstrap.py::test_non_git_kit_copy_warns_that_the_scaffold_has_no_resync_anchor` |
| "so a scaffold's provenance is either true or plainly unknown." | C | leaves the body; rationale |
| "Omission never renumbers: an omitted section keeps its heading and a resolvable stub," | B | A-T, LLR-009 gains "a region a profile omits keeps its heading and a stub saying it was omitted"; driven by `tests/test_profile.py::test_every_profile_permutation_scaffolds_and_passes` |
| "so a citation to a numbered section means the same thing in every adopted repo." | C | leaves the body; rationale |

#### IF-292 (cli, CMP-009; LLR-320) in `project-trajectory/scripts/dev-setup.template.sh`

Old body:

    a bare run invokes this script as --for-run from the repository
    root once before its menu, handing it as --python the interpreter it
    resolved for the menu (omitted when it resolved none); the PowerShell
    twin, dev-setup.ps1, takes the same call as -ForRun and -Python.

New form (the generated cell, joined): --for-run, then --python and an interpreter path when the launcher resolved one; the PowerShell twin spells them -ForRun and -Python

| Clause | Class | Disposition |
|---|---|---|
| "a bare run invokes this script" | B | E, LLR-047: "invoke the development setup's readiness operation for a bare run once before the menu" |
| "as --for-run" | F | stays: the form |
| "from the repository root" | B | E, LLR-047: "The no-argument launchers change to the repository root" |
| "once before its menu," | B | E, LLR-047: "invoke the development setup's readiness operation for a bare run once before the menu" |
| "handing it as --python the interpreter it resolved for the menu (omitted when it resolved none);" | B | E, LLR-047: "handing it that interpreter when one resolves" |
| "the PowerShell twin, dev-setup.ps1, takes the same call as -ForRun and -Python." | F | stays: the form; the twin's file name is dropped |

#### IF-293 (exit-code, CMP-009; LLR-320) in `project-trajectory/scripts/dev-setup.template.sh`

Old body:

    exit 0 says that handed interpreter satisfies the runtime
    floor; nonzero leaves the menu unopened after setup guidance. Both twins
    answer alike.

New form (the generated cell, joined): 0 the handed interpreter meets the runtime floor · nonzero it does not, or none was handed

| Clause | Class | Disposition |
|---|---|---|
| "exit 0 says that handed interpreter satisfies the runtime floor; nonzero" | F | stays: the form |
| "leaves the menu unopened" | B | E, LLR-047: "a nonzero result prints guidance and leaves the menu unopened" |
| "after setup guidance." | B | M, LLR-320: "otherwise, including when none is handed, exits 1 with the step to take" |
| "Both twins answer alike." | B | A-T, LLR-320 gains "Its POSIX and PowerShell forms answer alike."; driven by `tests/test_run_devsetup.py::test_the_check_for_run_checks_only_the_interpreter_it_is_handed` |

#### IF-017 (stdout, CMP-009; LLR-024) in `project-trajectory/scripts/gen_cases.py`

Old body:

    LLR-024's obligation delivered as a CLI here, and a crossing
    out of the kit. Given one `--spec` string it derives the values worth
    testing per dimension — a range contributes its bounds plus any listed
    interior points, a set one representative per class, a bool both — and
    combines them by the declared strategy, defaulting to pairwise above two
    dimensions. The cases are printed on stdout in the requested format and
    nothing is written: the output is text for a human or a registry to take up.
    The spec grammar is the one the requirement registry's permutations cell
    uses, so a cell lifts straight into `--spec`, and the same spec always
    yields the same cases.

New form (the generated cell, joined): the generated cases on standard output, in the requested format: table, params, toml or csv

| Clause | Class | Disposition |
|---|---|---|
| "LLR-024's obligation delivered as a CLI here, and a crossing out of the kit." | C | leaves the body; a requirement citation |
| "Given one `--spec` string" | F | stays: the form |
| "it derives the values worth testing per dimension —" | B | M, LLR-024: "Parses the Permutations grammar" |
| "a range contributes its bounds plus any listed interior points," | B | A-T, LLR-024 gains "A range contributes its bounds and any interior points it lists,"; driven by `tests/test_gen_cases.py::test_range_interior_points_are_not_boundaries` |
| "a set one representative per class," | B | A-N, LLR-024 gains "a set one value per class"; driven by `tests/test_gen_cases.py::test_a_set_contributes_one_value_per_class`; see the breakage table |
| "a bool both —" | B | A-T, LLR-024 gains "and a boolean both values;"; driven by `tests/test_gen_cases.py::test_boundary_corners_localize_dimensions` |
| "and combines them by the declared strategy," | B | M, LLR-024: "(range/set/bool with @full\|@pairwise\|@boundaries) and emits the concrete case set" |
| "defaulting to pairwise above two dimensions." | B | A-N, LLR-024 gains "with no strategy declared, more than two dimensions combine pairwise and fewer in full, and the same spec always yields the same cases."; driven by `tests/test_gen_cases.py::test_no_strategy_above_two_dimensions_is_pairwise_and_repeatable`; see the breakage table |
| "The cases are printed on stdout in the requested format" | F | stays: the form |
| "and nothing is written:" | B | D7 proposed (docstring prose outside the body, pending the coordinator): that the generator writes no file, where it has nothing to write (the plan's own example of a docstring exception: "writes nothing" where nothing could be written) |
| "the output is text for a human or a registry to take up." | C | leaves the body; who reads it |
| "The spec grammar is the one the requirement registry's permutations cell uses," | B | M, LLR-024: "Parses the Permutations grammar" |
| "so a cell lifts straight into `--spec`," | C | leaves the body; rationale |
| "and the same spec always yields the same cases." | B | A-N, LLR-024 (the default clause, above); driven by `tests/test_gen_cases.py::test_no_strategy_above_two_dimensions_is_pairwise_and_repeatable`; see the breakage table |

#### IF-139 (exit-code, CMP-009; LLR-199) in `project-trajectory/scripts/gen_components.py`

Old body:

    the derived view's generator, delivered as a CLI. A plain run
    writes the view with explicit LF endings and exits 0, printing where it
    wrote or that the file was already current. `--check` writes nothing and
    exits 1 when the committed view is missing or stale — naming the command
    that regenerates it — and 0 when it is current. A repo that declares no
    real `CMP-###` row and carries no view is VACUOUS: exit 0, nothing written,
    so an optional layer nobody opted into can never fail a gate. `--root` and
    `--out` relocate the read and the write.

New form (the generated cell, joined): 0 current or vacuous · 1 stale or missing

| Clause | Class | Disposition |
|---|---|---|
| "the derived view's generator, delivered as a CLI." | C | leaves the body; what the seam is |
| "A plain run writes the view" | B | M, LLR-199: "The view is written to the generated component file" |
| "with explicit LF endings" | B | A-T, LLR-199 gains "A plain run writes the view with LF line ends and exits 0,"; driven by `tests/test_gen_components.py::test_the_written_file_is_LF_and_reproducible` |
| "and exits 0," | B | A-T, LLR-199 (the plain-run clause, above); driven by `tests/test_gen_components.py::test_check_reds_on_a_stale_view_and_greens_once_regenerated` |
| "printing where it wrote or that the file was already current." | B | A-N, LLR-199 gains "saying where it wrote the view or that the view was already current."; driven by `tests/test_gen_components.py::test_a_plain_run_says_where_it_wrote_or_that_the_view_was_current`; see the breakage table |
| "`--check` writes nothing" | B | A-N, LLR-199 gains "The freshness check writes nothing,"; driven by `tests/test_gen_components.py::test_the_check_writes_nothing_and_names_the_regeneration`; see the breakage table |
| "and exits 1 when the committed view is missing" | B | A-T, LLR-199 gains "fails when the committed view is missing,"; driven by `tests/test_gen_components.py::test_check_reds_when_the_view_is_missing_entirely` |
| "or stale" | B | M, LLR-199: "a freshness check compares the file with a regeneration, failing when they differ" |
| "— naming the command that regenerates it —" | B | A-N, LLR-199 gains "naming the command that regenerates it,"; driven by `tests/test_gen_components.py::test_the_check_writes_nothing_and_names_the_regeneration`; see the breakage table |
| "and 0 when it is current." | B | A-T, LLR-199 gains "and passes when the view is current."; driven by `tests/test_gen_components.py::test_check_reds_on_a_stale_view_and_greens_once_regenerated` |
| "A repo that declares no real `CMP-###` row and carries no view is VACUOUS: exit 0, nothing written," | B | M, LLR-199: "With no real component row and no view on disk, the generator exits 0 and writes nothing." |
| "so an optional layer nobody opted into can never fail a gate." | C | leaves the body; rationale |
| "`--root` and `--out` relocate the read and the write." | B | A-N, LLR-199 gains "The view is read from the project root a run is given and written where it is told, else to its default location."; driven by `tests/test_gen_components.py::test_the_view_is_written_where_the_run_is_told`; see the breakage table |

#### IF-140 (file, CMP-009; LLR-199) in `project-trajectory/scripts/gen_components.py`

Old body:

    the derived view itself — a TOML document carrying one
    `[derived]` census table, one `[component_view.CMP-###]` table per declared
    component (`name`, `sr_refs`, `sr_shared_refs`, `llr_refs`, `hat_refs`,
    `modules`, `seam_internal_refs`, `seam_boundary_refs`) and one `[unplaced]`
    table naming the requirements, design rows and seams that reach no
    component; the census counts the unplaced design rows too. Every
    collection is sorted and nothing reads a clock or the environment, so the
    byte-compare behind `--check` is stable in any clone. It carries no
    maturity, standing or acceptance cell, ever, and nothing in it may be cited
    as evidence that an operator blessed anything.

New form (the generated cell, joined): the component view, TOML: one [derived] census table; one [component_view.CMP-###] table per declared component, keys name, sr_refs, sr_shared_refs, llr_refs, hat_refs, modules, seam_internal_refs and seam_boundary_refs; one [unplaced] table

| Clause | Class | Disposition |
|---|---|---|
| "the derived view itself — a TOML document carrying one `[derived]` census table, one `[component_view.CMP-###]` table per declared component (`name`, `sr_refs`, `sr_shared_refs`, `llr_refs`, `hat_refs`, `modules`, `seam_internal_refs`, `seam_boundary_refs`) and one `[unplaced]` table" | F | stays: the form |
| "naming the requirements, design rows and seams that reach no component;" | B | M, LLR-199: "A requirement reaching no component appears once in the counted unplaced table" |
| "the census counts the unplaced design rows too." | B | E, LLR-403: "each unplaced row in its unplaced table, counted in its census" |
| "Every collection is sorted" | B | A-N, LLR-199 gains "Every list in the view is sorted, and two renders of one tree are identical."; driven by `tests/test_gen_components.py::test_every_list_in_the_view_is_sorted`; `tests/test_gen_components.py::test_the_written_file_is_LF_and_reproducible`; N for the sorting; the reproducing test drives the second half |
| "and nothing reads a clock or the environment," | B | A-T, LLR-199 (the sorted clause, above); driven by `tests/test_gen_components.py::test_the_written_file_is_LF_and_reproducible` |
| "so the byte-compare behind `--check` is stable in any clone." | C | leaves the body; rationale |
| "It carries no maturity, standing or acceptance cell, ever," | B | M, LLR-199: "No acceptance or maturity cell appears in the view." |
| "and nothing in it may be cited as evidence that an operator blessed anything." | C | leaves the body; rationale |

#### IF-142 (call, CMP-006; LLR-199) in `project-trajectory/scripts/spine_carrier.py`

Old body:

    gen_components reads all four of its source registries —
    components, system-requirements, low-level-requirements and interfaces —
    through load(), so each answers whichever carrier is live and the rows
    arrive under today's column names. The placement view passes
    keep_examples=False so a scaffold's inert `-000` rows never enter it; the
    "does this repo name any component at all" probe keeps them and filters by
    id itself.

New form (the generated cell, joined): request: the components, system-requirement, design-row or interface registry's path, and whether its example rows are kept; answer: that registry's rows under today's column names

| Clause | Class | Disposition |
|---|---|---|
| "gen_components reads all four of its source registries — components, system-requirements, low-level-requirements and interfaces —" | F | stays: the form |
| "through load()," | S | a binding name: docstring prose outside the body |
| "so each answers whichever carrier is live" | B | E, LLR-166: "A registry named under either suffix resolves to its live carrier file" |
| "and the rows arrive under today's column names." | F | stays: the form |
| "The placement view passes keep_examples=False" | S | a binding name: docstring prose outside the body |
| "so a scaffold's inert `-000` rows never enter it;" | B | M, LLR-199: "no example row of those registries enters it" |
| "the "does this repo name any component at all" probe keeps them and filters by id itself." | B | M, LLR-199: "With no real component row and no view on disk, the generator exits 0 and writes nothing." |

#### IF-012 (exit-code, CMP-009; LLR-039) in `project-trajectory/scripts/gen_okf.py`

Old body:

    the freshness verdict `--check` returns to the harness. It
    regenerates the bundle in memory, writes nothing, and byte-compares against
    the tree: a differing file, a missing one and an EXTRA file under the
    output dir each exit 1, naming the first twenty on stderr; every byte
    matching exits 0. 0 is also the answer when the export is opted out
    (`docs/process.toml` `[checks] okf_export`, or the legacy `docs/okf-export`
    carrying the word `off`) and when there are no real registry rows and no
    bundle on disk, so a fresh scaffold and a non-adopter pay nothing. The
    write mode returns 0 whatever it wrote or pruned.

New form (the generated cell, joined): 0 current, vacuous or opted out · 1 a differing, missing or extra bundle file, under the freshness check

| Clause | Class | Disposition |
|---|---|---|
| "the freshness verdict `--check` returns to the harness." | C | leaves the body; who calls it |
| "It regenerates the bundle in memory," | C | leaves the body; how the check compares |
| "writes nothing," | B | A-N, LLR-039 gains "The freshness check writes nothing"; driven by `tests/test_gen_okf.py::test_the_freshness_check_writes_nothing`; see the breakage table |
| "and byte-compares against the tree: a differing file," | B | M, LLR-039: "The freshness check fails after a registry edit" |
| "a missing one" | B | M, LLR-039: "on a missing bundle file" |
| "and an EXTRA file under the output dir each exit 1," | B | M, LLR-039: "and on a hand-added extra file" |
| "naming" | B | A-T, LLR-039 gains "and names each differing, missing or extra file on the error stream."; driven by `tests/test_gen_okf.py::test_check_trips_on_a_guide_edit_and_a_missing_bundle_file` |
| "the first twenty" | B | D7 proposed (docstring prose outside the body, pending the coordinator): how many names the error lists before it stops (the plan's own example of a docstring exception) |
| "on stderr;" | B | A-T, LLR-039 (the naming clause, above); driven by `tests/test_gen_okf.py::test_check_trips_on_a_guide_edit_and_a_missing_bundle_file` |
| "every byte matching exits 0." | B | M, LLR-039: "and passes again after regeneration" |
| "0 is also the answer when the export is opted out (`docs/process.toml` `[checks] okf_export`," | B | M, LLR-039: "The process settings' bundle opt-out silences the step" |
| "or the legacy `docs/okf-export` carrying the word `off`)" | B | M, LLR-039: "where the process settings declare no bundle choice, a legacy one-word opt-out file reading off silences it too" |
| "and when there are no real registry rows and no bundle on disk," | B | M, LLR-039: "A registry holding only example rows passes silently" |
| "so a fresh scaffold and a non-adopter pay nothing." | C | leaves the body; rationale |
| "The write mode returns 0 whatever it wrote or pruned." | B | A-T, LLR-039 gains "Its write mode exits 0"; driven by `tests/test_gen_okf.py::test_write_mode_prunes_and_check_flags_extras` |

#### IF-149 (file, CMP-009; LLR-039) in `project-trajectory/scripts/gen_okf.py`

Old body:

    `docs/okf/`, the bundle this module is the sole writer of —
    one markdown file per concept under a per-tier directory, with JSON-scalar
    YAML frontmatter, the spine links rendered as ordinary markdown links,
    per-tier `index.md` tables, a root `index.md`, and `UPSTREAM.md` pinning
    the targeted spec version. Every file opens with a GENERATED banner naming
    it a reference copy, its source registry and the regen command, so no
    bundle file can be mistaken for the reviewed truth. Sorted rows and no
    clock or timestamp field, so an unchanged tree reproduces the bytes
    exactly; the write mode prunes files the registries no longer produce and
    removes any directory they empty.

New form (the generated cell, joined): the knowledge bundle, a directory of Markdown files: one per concept under its tier's directory, each carrying a generated banner (a reference copy, its source registry, its regeneration command) and JSON-scalar YAML front matter, its spine links as Markdown links; a table index per tier, a root index and a pin of the targeted format version

| Clause | Class | Disposition |
|---|---|---|
| "`docs/okf/`, the bundle this module is the sole writer of —" | C | leaves the body; the path: becomes the class; who writes it |
| "one markdown file per concept under a per-tier directory, with JSON-scalar YAML frontmatter, the spine links rendered as ordinary markdown links, per-tier `index.md` tables, a root `index.md`, and `UPSTREAM.md` pinning the targeted spec version. Every file opens with a GENERATED banner naming it a reference copy, its source registry and the regen command," | F | stays: the form; file names become classes |
| "so no bundle file can be mistaken for the reviewed truth." | C | leaves the body; rationale |
| "Sorted rows and no clock or timestamp field," | B | M, LLR-039: "sorted and deterministic with no timestamp" |
| "so an unchanged tree reproduces the bytes exactly;" | C | leaves the body; rationale |
| "the write mode prunes files the registries no longer produce" | B | M, LLR-039: "and prunes a file the bundle no longer holds" |
| "and removes any directory they empty." | B | A-T, LLR-039 gains "and removes a directory its pruning empties."; driven by `tests/test_gen_okf.py::test_prune_removes_emptied_tier_directory` |

#### IF-033 (file, CMP-006; LLR-039) in `docs/requirements/README.md`

Old body:

    the same registries read as the source of a typed-concept
    export — one concept per row per tier plus a per-tier index, joined with the
    derived summaries of the process documents. Every tier is absent-tolerant, so
    a repo missing a registry contributes no concepts for it rather than failing.

New form (the generated cell, joined): the spine registries read as the source of a typed-concept export

| Clause | Class | Disposition |
|---|---|---|
| "the same registries" | C | leaves the body; a pointer to the header's other bodies |
| "read as the source of a typed-concept export —" | F | stays: the form |
| "one concept per row per tier" | B | M, LLR-039: "builds one file per real registry row" |
| "plus a per-tier index," | B | M, LLR-039: "beside per-tier and root indexes" |
| "joined with the derived summaries of the process documents." | B | M, LLR-039: "A process-guides tier gives each present guide document a title and summary taken from its first heading and paragraph" |
| "Every tier is absent-tolerant, so a repo missing a registry contributes no concepts for it rather than failing." | B | M, LLR-039: "a registry the repository does not carry contributes no file and no index entry for its tier, the run going on without it" |

### 6.2 Group 5's rows and cases

**LLR-011** (CLARITY; 38 to 108). Gains "the overwrite never replaces the id
watermark"; "unless --force" becomes "unless the overwrite is requested" (a
flag's name scrubbed). IF-039's and IF-014's write-once clauses are E to it.
Clause to test (TC-011; `tests/test_bootstrap.py` module-tagged): skips unless
the overwrite (`test_knowledge_pack_materialization_is_write_once_and_forceable`,
`test_rerun_skips_existing_files`, `test_force_overwrites_existing_files`);
never the watermark
(`tests/test_id_watermark_driven.py::test_force_never_overwrites_a_live_repos_marks`,
which gains TC-011's tag); the title's stamp (`test_scaffold_stamps_kit_version`).

**LLR-121** (MEANING; 115 to 208). An E row for IF-014's non-checkout clause,
touched for the first time: "write_kit_version stamps docs/kit-version (SHA +
date, -dirty on an uncommitted kit tree) so a re-sync is diffable" becomes "The
scaffold writer stamps the kit-version record with the kit's short commit and
its date, marked dirty on an uncommitted kit tree, and unknown for a kit that
is not a git checkout, so a re-sync is diffable" (a function's and a file's
names scrubbed). Clause to test (TC-011): the record written
(`test_scaffold_stamps_kit_version`); the short commit, the date and the dirty
mark (`test_the_kit_stamp_is_the_short_sha_and_date_marked_dirty_for_a_changed_tree`,
new: no test had driven the date or the dirty mark); unknown off a checkout
(`test_non_git_kit_copy_warns_that_the_scaffold_has_no_resync_anchor`).

**LLR-009** (CLARITY; 132 to 281). An E row for IF-014's profile record and
omission stub, touched for the first time: gains "The scaffold records the
profile it resolved, and a region a profile omits keeps its heading and a stub
saying it was omitted"; "file/skill set per stack+domain scope" and
"files-mode arch-map" are reworded without code shapes. Clause to test
(TC-009; `tests/test_profile.py` module-tagged): the file set per stack
(`test_python_and_default_scaffolds_keep_pytest_ini`); per domain, and the
skill set per stack and domain (`tests/test_bootstrap.py::test_knowledge_library_is_opt_in_by_declared_domain`,
`::test_scope_matcher_is_tag_intersection`,
`::test_domain_skills_require_matching_explicit_opt_in`, each gaining TC-009's
tag); the Python-only files omitted
(`test_node_scaffold_gates_python_artifacts_and_appends_checklist`); the files
mode seeded (`tests/test_stack_profile.py::test_non_python_stack_seeds_files_mode_and_starts_fresh`,
gains TC-009's tag); the profile record
(`test_node_scaffold_gates_python_artifacts_and_appends_checklist`); the
omitted region's heading and stub (`test_every_profile_permutation_scaffolds_and_passes`).

**LLR-320** (CLARITY; 692 to 737). Gains "Its POSIX and PowerShell forms answer
alike." Clause to test (TC-343; per-test tags): the 13 clauses the read-only
pass tabled, and the new one by
`tests/test_run_devsetup.py::test_the_check_for_run_checks_only_the_interpreter_it_is_handed`
(parametrized over both forms). **Undriven existing clauses** (section 16):
"querying a workstation tool only once it is found present"; a handed
interpreter below the floor exiting 1 (every test hands the running
interpreter or none).

**LLR-024** (CLARITY; 114 to 369). Gains: a range's bounds and interior points,
a set's one value per class, a boolean's two values; with no strategy, more
than two dimensions pairwise and fewer in full; the same spec, the same cases.
Clause to test (TC-024; `tests/test_gen_cases.py` module-tagged): the range
(`test_range_interior_points_are_not_boundaries`); the set
(`test_a_set_contributes_one_value_per_class`, new); the boolean
(`test_boundary_corners_localize_dimensions`); the full and boundaries
strategies' parse and the full product
(`test_the_full_and_boundaries_strategies_parse_and_expand`, new: the read-only
pass found neither driven); the pairwise cover
(`test_pairwise_covers_all_pairs_with_documented_count`); the default and the
repetition (`test_no_strategy_above_two_dimensions_is_pairwise_and_repeatable`,
new); the case set emitted (`test_toml_format_matches_the_shipped_registry_schema`).

**LLR-199** (CLARITY; 1,836 to 2,310: over 2,000). Gains: a plain run writes LF
and exits 0, saying where it wrote or that the view was current; the freshness
check writes nothing, fails on a missing view naming the regeneration command,
passes when current; the view is read from the root given and written where
told; every list is sorted and two renders are identical. Clause to test
(TC-195, TC-460, TC-465): the 28 clauses the read-only pass tabled, the one
untagged (an unplaced design row listed and counted) driven by
`tests/test_llr_trace_cells.py::test_the_views_show_where_each_design_row_sits`,
which gains TC-195's tag; the new ones by
`test_the_written_file_is_LF_and_reproducible`,
`test_check_reds_on_a_stale_view_and_greens_once_regenerated`,
`test_check_reds_when_the_view_is_missing_entirely`,
`test_a_plain_run_says_where_it_wrote_or_that_the_view_was_current`,
`test_the_check_writes_nothing_and_names_the_regeneration`,
`test_the_view_is_written_where_the_run_is_told` and
`test_every_list_in_the_view_is_sorted` (four new).

**LLR-039** (CLARITY; 1,404 to 1,576). Gains: the freshness check writes
nothing and names each stale file on the error stream; the write mode exits 0
and removes a directory its pruning empties. Clause to test (TC-042;
`tests/test_gen_okf.py` module-tagged): the 28 clauses the read-only pass
tabled, two of its gaps now driven by
`test_every_link_resolves_and_an_index_lists_its_rows_sorted` (new: every link
resolves inside the bundle; the rows sorted), and the new clauses by
`test_the_freshness_check_writes_nothing` (new),
`test_check_trips_on_a_guide_edit_and_a_missing_bundle_file`,
`test_write_mode_prunes_and_check_flags_extras` and
`test_prune_removes_emptied_tier_directory`. **Undriven existing clauses**
(section 16): "which YAML reads as scalars" (a fact about YAML; the tests parse
the values as JSON); "its body the row's prose"; "inline links stripped so
nothing dangles" (the bundle's links all resolve, but no guide in the fixture
carries an inline link in its first paragraph).

**Cases amended** (text only): TC-011 (the watermark, the stamp's commit,
date, dirty mark and unknown; "--force" and the record's path scrubbed);
TC-009 (each clause; "files-mode arch-map" reworded); TC-343 (both forms;
"PATH" written as the search path); TC-024 (each clause; it said only "the
spec grammar expands to the expected case set"); TC-195 (the runs); TC-042
(the check, the write mode, the links, the sort).

### 6.3 Group 5's new tests, red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the stamp drops the dirty mark | `test_the_kit_stamp_is_the_short_sha_and_date_marked_dirty_for_a_changed_tree` | `AssertionError: assert ('abc1234 2026-11-29', True) == ('abc1234-dir...-11-29', True)` | 1 failed in 0.27s |
| the set grammar is dropped | `test_a_set_contributes_one_value_per_class` | `SystemExit: unrecognized dimension type: 'enc=set{utf8,utf16,latin1}'` | 1 failed in 0.31s |
| the full strategy is not recognized | `test_the_full_and_boundaries_strategies_parse_and_expand` | `AssertionError: # Dimensional analysis` | 1 failed in 0.46s |
| no strategy is pairwise at any size | `test_no_strategy_above_two_dimensions_is_pairwise_and_repeatable` | `AssertionError: assert 'strategy: full' in '# Dimensional analysis\n  - a (2 values): *true*, *false*   (* = boundary)\n  - b (3 values): x, y, z\n  s` | 1 failed in 0.76s |
| a plain run says nothing | `test_a_plain_run_says_where_it_wrote_or_that_the_view_was_current` | `AssertionError: assert '' == 'gen_componen....derived.toml'` | 1 failed in 0.30s |
| the check writes the missing view | `test_the_check_writes_nothing_and_names_the_regeneration` | `AssertionError: assert 0 == 1` | 1 failed in 0.25s |
| a given location is ignored | `test_the_view_is_written_where_the_run_is_told` | `AssertionError: assert False` | 1 failed in 0.27s |
| components are written in reverse order | `test_every_list_in_the_view_is_sorted` | `AssertionError: ['CMP-002', 'CMP-001']` | 1 failed in 0.27s |
| the check regenerates the bundle | `test_the_freshness_check_writes_nothing` | `AssertionError: gen_okf: wrote 2 / pruned 0 -> docs/okf (17 file(s) total).` | 1 failed in 6.16s |
| rows are emitted in file order | `test_every_link_resolves_and_an_index_lists_its_rows_sorted` | `AssertionError: ['SR-010', 'SR-001']` | 1 failed in 5.98s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 5 commit" -->

### 6.4 Group 5's items for the coordinator

- **D7 proposals**: IF-017's "nothing is written"; IF-012's "the first twenty"
  (section 15).
- **Two E rows touched for the first time** (LLR-009, LLR-121): each was read
  whole, scrubbed of code names, and given a test for every clause.
- **Undriven clauses in touched rows** (section 16): LLR-320's two; LLR-039's
  three.

## 7. Group 6: the operator surfaces, the release checklist, the skills index and the status views

### 7.1 The bodies

#### IF-074 (file, CMP-009; LLR-118) in `project-trajectory/scripts/gen_open_items.py`

Old body:

    the generated operator decision surface at `docs/open-items.html` —
    the one document the operator reads to rule. It carries, in this order: a card
    per `Status=pending` open-item row a queued or claimed work item's `needs`
    cites (the one-line, the blast radius, the options, the recommendation and
    the queued or claimed rows it holds), with an integrity notice naming each
    pending row no queued or claimed row cites, linked to its registry record,
    in place of any empty-queue claim; an acceptance
    and re-acceptance section listing every SR that owes a first acceptance or
    whose chain has drifted from the accepted snapshot, and every stakeholder
    need and stakeholder owing an acceptance or a re-accept, and every
    assumption and surrogate owing one — the rows the brief's assumption
    section renders, each closed by the requirements relying on it, or for a
    surrogate the assumptions naming it — with the whole chain's
    (or the need's or assumption's moved cells') per-cell before/after, a
    first-acceptance row's cells whole, unchanged runs collapsible, additions and deletions
    marked, and THE BASELINE REVISION PRINTED ON EVERY SECTION so an empty
    section reads as *check the baseline* and never as *nothing changed*,
    closed by the audit list of every act-ledger entry that names a verdict
    (newest first, its rows and its verdict file; "None recorded." when there
    is none); and, last, the pending-operator-actions pointer projection,
    closed by a notice naming each format finding of a delegated-decisions
    record by its file and entry when a record carries one. It lists no
    delegated-decisions entry: the operator reads those in their records.
    It renders and owns no second
    opinion: the queue comes from `pending.open_item_queue`, the record
    findings from `pending.decision_records`, the archaeology and cell comparison from
    `trace.reaccept_model`, the owing needs from
    `baseline_snapshot.needs_owing`, the owing assumptions and surrogates from
    `trace.assumption_owing_model` and the pointers from `pending.pending_block`, so
    where this view and the
    `trace.py --accept` brief disagree the brief is authoritative and this is
    the bug. `--check` byte-compares the regenerated document against the
    committed one — a pure function of the committed tree, deterministic and
    LF, so the compare holds in any clone.

New form (the generated cell, joined): the operator decision surface, HTML with LF line ends: in order, a card per cited pending open item (its one-line, blast radius, options, recommendation and the queued or claimed rows it holds) with an integrity notice naming each uncited pending item; the acceptance and re-acceptance section, each row with its cells' before and after; the audit list of act-ledger entries naming a verdict, each with its rows and verdict file; and, last, the pending operator actions with any delegated-decisions record findings

| Clause | Class | Disposition |
|---|---|---|
| "the generated operator decision surface at `docs/open-items.html` — the one document the operator reads to rule." | C | leaves the body; the path: becomes the class; who reads it |
| "It carries, in this order:" | B | M, LLR-118: "The page renders, in this order" |
| "a card per `Status=pending` open-item row a queued or claimed work item's `needs` cites" | B | M, LLR-118: "the pending open items that queued or claimed work items cite in their needs, as decision briefs beside the queued or claimed rows citing them" |
| "(the one-line, the blast radius, the options, the recommendation and the queued or claimed rows it holds)," | F | stays: the form |
| "with an integrity notice naming each pending row no queued or claimed row cites, linked to its registry record," | B | M, LLR-118: "preceded by an integrity notice naming and linking the pending items that no queued or claimed row cites" |
| "in place of any empty-queue claim;" | B | M, LLR-118: "the page claiming an empty queue only when there is neither" |
| "an acceptance and re-acceptance section listing every SR that owes a first acceptance or whose chain has drifted from the accepted snapshot," | B | M, LLR-118: "every SR whose chain holds a row owing a first acceptance or drifted from the accepted snapshot" |
| "and every stakeholder need and stakeholder owing an acceptance or a re-accept," | B | M, LLR-118: "every stakeholder need and stakeholder owing an act" |
| "and every assumption and surrogate owing one — the rows the brief's assumption section renders," | B | M, LLR-118: "every assumption and surrogate owing a first acceptance or drifted from the accepted snapshot, the rows the acceptance brief's assumption section renders" |
| "each closed by the requirements relying on it, or for a surrogate the assumptions naming it —" | B | M, LLR-118: "followed by the requirements relying on it with their title and text, or for a surrogate the assumptions naming it" |
| "with the whole chain's (or the need's or assumption's moved cells') per-cell before/after, a first-acceptance row's cells whole," | B | M, LLR-118: "each with its cells whole or its moved cells before and after" |
| "unchanged runs collapsible, additions and deletions marked," | B | A-T, LLR-118 gains "Within a row's cells, unchanged runs collapse and additions and deletions are marked."; driven by `tests/test_gen_open_items.py::test_collapse_toggle_is_wired_to_the_unchanged_runs`; `tests/test_gen_open_items.py::test_sr_text_renders_when_only_a_child_row_was_amended` |
| "and THE BASELINE REVISION PRINTED ON EVERY SECTION so an empty section reads as *check the baseline*" | B | dropped as false of the code: the baseline revision is no longer printed on each section, and an empty section says that no cell differs from the accepted snapshot (LLR-118); the page's tests assert the old wording absent |
| "and never as *nothing changed*," | B | M, LLR-118: "never reading as nothing changed" |
| "closed by the audit list of every act-ledger entry that names a verdict (newest first, its rows and its verdict file; "None recorded." when there is none);" | B | M, LLR-118: "the audit list of every act-ledger entry naming a verdict, newest first, or None recorded" |
| "and, last, the pending-operator-actions pointer projection," | B | M, LLR-118: "and, last, the pending owner actions" |
| "closed by a notice naming each format finding of a delegated-decisions record by its file and entry when a record carries one." | B | E, LLR-283: "The operator page renders those findings, by file and entry, as a notice closing the pending operator actions" |
| "It lists no delegated-decisions entry: the operator reads those in their records." | B | M, LLR-118: "the page listing no delegated-decisions entry" |
| "It renders and owns no second opinion: the queue comes from `pending.open_item_queue`, the record findings from `pending.decision_records`, the archaeology and cell comparison from `trace.reaccept_model`, the owing needs from `baseline_snapshot.needs_owing`, the owing assumptions and surrogates from `trace.assumption_owing_model` and the pointers from `pending.pending_block`," | B | M, LLR-118: "are read from the derivations the acceptance brief and the pending-action read model use, never re-derived" |
| "so where this view and the `trace.py --accept` brief disagree the brief is authoritative and this is the bug." | B | M, LLR-118: "so where this view and the acceptance brief disagree, this view is the defect" |
| "`--check` byte-compares the regenerated document against the committed one —" | B | A-T, LLR-118 gains "Its freshness check regenerates the page and compares it with the committed page, line endings aside, failing when they differ."; driven by `tests/test_gen_open_items.py::test_check_bites_on_drift_and_reproduces_the_stamped_baseline`; `tests/test_gen_open_items.py::test_check_is_agnostic_to_the_checkouts_line_endings` |
| "a pure function of the committed tree, deterministic and LF," | F | stays: the form |
| "so the compare holds in any clone." | C | leaves the body; rationale |

#### IF-018 (file, CMP-009; LLR-033) in `project-trajectory/scripts/gen_release_checklist.py`

Old body:

    the human release checklist, written as a Markdown document
    whose ordinary items are `- [ ] <ID> — <what to confirm> (refs)`. It collects
    exactly the rows a machine cannot honestly close: stakeholder needs and
    their acceptance intent, system specifications whose verification method is
    Demonstration, Manual or Inspection, release-tier and manual test cases,
    the declared interface seams, and the performance budgets whose runtime
    tier never fails a gate. Its assumptions section lists each active Accepted
    assumption and any assumption with no falsifier, once each, marked
    `- [ ] ASSUMPTION <DA-ID> — <falsifier question> (method: <TC IDs>)`.
    Checking an assumption asserts only that it has not been falsified; this
    generator sets nothing, and a person sets standing. Its release-hygiene
    section always carries one required item naming
    `intake.py rejudge --checkpoint release` and the
    number of observation test cases due at HEAD, or why that number could not
    be read. `--phase` narrows to the listed phases while the
    foundation phase is never deferred; `--version` files the output under
    `docs/releases/checklist-<X>.md`, `--out` overrides the path, and the
    default is `docs/release-checklist.md`. Every optional registry is
    absent-tolerant, so a repo without one simply has no section for it. The
    output is a generated RECORD: regenerate it per release and keep the ticked
    copy as the sign-off artifact.

New form (the generated cell, joined): the release checklist, Markdown: items - [ ] <ID> — <what to confirm> (refs); assumption items - [ ] ASSUMPTION <DA-ID> — <falsifier question> (method: <TC IDs>)

| Clause | Class | Disposition |
|---|---|---|
| "the human release checklist, written as a Markdown document whose ordinary items are `- [ ] <ID> — <what to confirm> (refs)`." | F | stays: the form |
| "It collects exactly the rows a machine cannot honestly close:" | C | leaves the body; rationale |
| "stakeholder needs and their acceptance intent," | B | M, LLR-033: "a section of the stakeholder needs, each with its acceptance intent" |
| "system specifications whose verification method is Demonstration, Manual or Inspection," | B | M, LLR-033: "one of the system requirements whose verification method is Demonstration, Manual or Inspection" |
| "release-tier and manual test cases," | B | M, LLR-033: "one of the release-tier test cases and the test cases not automated" |
| "the declared interface seams," | B | M, LLR-033: "one of the interface rows whose owner is not an external party and which an external party requests or consumes" |
| "and the performance budgets whose runtime tier never fails a gate." | B | M, LLR-033: "a performance-budgets section listing each warn-tier budget's id and allocation" |
| "Its assumptions section lists each active Accepted assumption and any assumption with no falsifier, once each," | B | E, LLR-296: "emit a separate assumptions section with one ASSUMPTION DA-id item per active Accepted row or row with no falsifier" |
| "marked `- [ ] ASSUMPTION <DA-ID> — <falsifier question> (method: <TC IDs>)`." | F | stays: the form |
| "Checking an assumption asserts only that it has not been falsified;" | B | E, LLR-296: "checking a box asserts only not falsified" |
| "this generator sets nothing," | B | E, LLR-296: "Checklist generation writes no registry" |
| "and a person sets standing." | B | E, LLR-296: "a person sets standing" |
| "Its release-hygiene section always carries one required item naming `intake.py rejudge --checkpoint release` and the number of observation test cases due at HEAD," | B | E, LLR-255: "The release checklist, a view that may not import the intake, carries a required item naming the release command and the count of observation cases due at the release checkpoint" |
| "or why that number could not be read." | B | D7 proposed (docstring prose outside the body, pending the coordinator): what the item says when the count cannot be read: an error path's wording no consumer acts on and no test drives |
| "`--phase` narrows to the listed phases" | B | A-T, LLR-033 gains "A phase filter keeps only the listed phases' items, always keeping the foundation phase's."; driven by `tests/test_gen_release_checklist.py::test_phase_filter_drops_deferred_and_keeps_foundation` |
| "while the foundation phase is never deferred;" | B | A-T, LLR-033 (the phase clause, above); driven by `tests/test_gen_release_checklist.py::test_phase_filter_drops_deferred_and_keeps_foundation` |
| "`--version` files the output under `docs/releases/checklist-<X>.md`," | B | A-T, LLR-033 gains "The checklist is written to its default location, to a copy stamped with the release when a version is given, or to the location the run is given."; driven by `tests/test_gen_release_checklist.py::test_version_writes_the_release_stamped_copy`; untagged: the test gains TC-033's tag |
| "`--out` overrides the path," | B | A-T, LLR-033 (the location clause, above); driven by `tests/test_rejudge.py::test_the_release_checklist_carries_the_required_rejudge_item`; untagged: the test gains TC-033's tag |
| "and the default is `docs/release-checklist.md`." | B | A-T, LLR-033 (the location clause, above); driven by `tests/test_gen_release_checklist.py::test_absent_registries_still_produce_a_sane_checklist` |
| "Every optional registry is absent-tolerant," | B | M, LLR-033: "A registry the repository does not carry contributes no item" |
| "so a repo without one simply has no section for it." | B | dropped as false of the code: only the interface and budget sections are left out; the needs, requirement and test-case sections each say they have none (LLR-033), and the tests assert that line |
| "The output is a generated RECORD:" | F | stays: the form |
| "regenerate it per release and keep the ticked copy as the sign-off artifact." | C | leaves the body; how to use it |

#### IF-034 (file, CMP-006; LLR-033) in `docs/requirements/README.md`

Old body:

    the registries read as the release checklist's source — the
    stakeholder needs and their acceptance intent, the system requirements whose
    verification is a human method, the release-tier and manual test cases, the
    declared interface seams, and the performance budgets whose warn tier never
    fails a gate. Each optional registry is absent-tolerant and simply
    contributes no section.

New form (the generated cell, joined): the registries read as the release checklist's source

| Clause | Class | Disposition |
|---|---|---|
| "the registries read as the release checklist's source —" | F | stays: the form |
| "the stakeholder needs and their acceptance intent," | B | M, LLR-033: "a section of the stakeholder needs, each with its acceptance intent" |
| "the system requirements whose verification is a human method," | B | M, LLR-033: "one of the system requirements whose verification method is Demonstration, Manual or Inspection" |
| "the release-tier and manual test cases," | B | M, LLR-033: "one of the release-tier test cases and the test cases not automated" |
| "the declared interface seams," | B | M, LLR-033: "one of the interface rows whose owner is not an external party and which an external party requests or consumes" |
| "and the performance budgets whose warn tier" | B | M, LLR-033: "a performance-budgets section listing each warn-tier budget's id and allocation" |
| "never fails a gate." | B | E, LLR-014: "A comparison exits 1 only when an in-tier budget fails, and 0 for every other outcome, warnings and skips included" |
| "Each optional registry is absent-tolerant" | B | M, LLR-033: "A registry the repository does not carry contributes no item" |
| "and simply contributes no section." | B | dropped as false of the code: the needs, requirement and test-case sections stay and say they have none; only the interface and budget sections are left out (LLR-033) |

#### IF-019 (file, CMP-009; LLR-025) in `project-trajectory/scripts/gen_skills_index.py`

Old body:

    this module is the sole writer of `skills/INDEX.csv`, and the
    file's shape is the contract: a one-line GENERATED banner comment, then a
    header row and one data row per skill under the fixed COLUMNS order —
    name, scope, stacks, domains, phases, tags, description — list values
    rendered space-joined. Rows come from the `SKILL.md` frontmatter alone, so
    the index is a pure function of the source tree and never a second place to
    author applicability. It is written as bytes with LF endings on every
    platform, keeping the committed file diff-free across checkouts.

New form (the generated cell, joined): the skills index, comma-separated, UTF-8 with LF line ends: a one-line generated banner comment, a header row, then one row per skill under the columns name, scope, stacks, domains, phases, tags, description, list values joined by spaces

| Clause | Class | Disposition |
|---|---|---|
| "this module is the sole writer of `skills/INDEX.csv`," | C | leaves the body; the path: becomes the class; who writes it |
| "and the file's shape is the contract:" | C | leaves the body; what the seam is |
| "a one-line GENERATED banner comment, then a header row and one data row per skill" | F | stays: the form |
| "under the fixed COLUMNS order —" | S | a binding name: docstring prose outside the body |
| "name, scope, stacks, domains, phases, tags, description — list values rendered space-joined." | F | stays: the form |
| "Rows come from the `SKILL.md` frontmatter alone," | B | M, LLR-025: "Reads each skill's applicability front matter from its entry document and regenerates the skills index from it" |
| "so the index is a pure function of the source tree" | B | M, LLR-025: "The regenerated index reflects the current front matter" |
| "and never a second place to author applicability." | C | leaves the body; rationale |
| "It is written as bytes with LF endings on every platform," | F | stays: the form |
| "keeping the committed file diff-free across checkouts." | C | leaves the body; rationale |

#### IF-254 (exit-code, CMP-009; LLR-281) in `project-trajectory/scripts/gen_skills_index.py`

Old body:

    `--check`'s exit code, the whole of it. It exits 1 when a
    skill's description is under DESCRIPTION_FLOOR characters, printing one
    SHORT line per such skill that names it, its length and the floor, before
    comparing anything. It then re-renders the index in memory, compares with
    line endings normalized — row content, not the checkout's newline
    convention — and exits 1 with a STALE line naming the path when they
    differ. It exits 0 when the index is fresh and every description clears
    the floor, and 0 when the skills directory is absent, which is reported,
    so a repo that vendors no skills pays nothing.

New form (the generated cell, joined): 0 the index is fresh and every description is at or over the floor, or there is no skills directory · 1 a stale index or a description under the floor, under the check

| Clause | Class | Disposition |
|---|---|---|
| "`--check`'s exit code, the whole of it." | C | leaves the body; what the seam is |
| "It exits 1 when a skill's description is under DESCRIPTION_FLOOR characters, printing one SHORT line per such skill that names it, its length and the floor," | B | M, LLR-281: "it prints one line marked SHORT for each skill whose description is under the floor, naming the skill, its length and the floor, and then exits 1 without comparing the index" |
| "before comparing anything." | B | M, LLR-281: "The check applies the floor before it compares the index" |
| "It then re-renders the index in memory," | C | leaves the body; how the check compares |
| "compares with line endings normalized — row content, not the checkout's newline convention —" | B | A-N, LLR-281 gains "The index is compared row by row, line endings aside:"; driven by `tests/test_skills_index.py::test_the_check_compares_the_index_line_endings_aside`; see the breakage table |
| "and exits 1 with a STALE line naming the path when they differ." | B | A-N, LLR-281 gains "a stale index fails the check with exit 1 on a line naming the index's path, and a current one passes with exit 0;"; driven by `tests/test_skills_index.py::test_a_stale_index_fails_the_check_naming_its_path_and_a_fresh_one_passes`; round 1, finding 5: first recorded E to LLR-025, which states no reporting obligation; its breakage is in section 19 |
| "It exits 0 when the index is fresh and every description clears the floor," | B | M, LLR-281: "a description at the floor passes" |
| "and 0 when the skills directory is absent, which is reported," | B | A-N, LLR-281 gains "a project with no skills directory passes the check, saying so."; driven by `tests/test_skills_index.py::test_a_project_with_no_skills_directory_passes_the_check_saying_so`; see the breakage table |
| "so a repo that vendors no skills pays nothing." | C | leaves the body; rationale |

#### IF-011 (exit-code, CMP-009; LLR-130) in `project-trajectory/scripts/gen_trajectory.py`

Old body:

    the dashboard generator's verdict, delivered as a CLI. A plain
    run regenerates the root `PROJECT_STATE.html` from the work-item registry,
    the spine registries and the live source tree. `--check` writes nothing and
    exits 1 when the registry is invalid or the committed HTML is stale.
    `--status` splices the derived-facts snapshot and the pending-operator-actions
    projection into the marked blocks of `docs/status.md`, byte-comparing both
    under `--check` and passing vacuously per file when the file is absent or
    has no marker pair. The freshness compare EXCLUDES the git-derived as-of
    stamp, so re-rendering at a later commit is not a change; everything else is
    deterministic (sorted inputs, fixed layout passes, no clock). An absent or
    placeholder-only registry renders nothing and exits 0.

New form (the generated cell, joined): 0 clean or vacuous · 1 an invalid registry, or a stale dashboard or status snapshot under the freshness check

| Clause | Class | Disposition |
|---|---|---|
| "the dashboard generator's verdict, delivered as a CLI." | C | leaves the body; what the seam is |
| "A plain run regenerates the root `PROJECT_STATE.html` from the work-item registry, the spine registries and the live source tree." | B | E, LLR-035: "Renders one self-contained root HTML file, the root project-state view" |
| "`--check` writes nothing" | B | A-N, LLR-130 gains "The freshness check writes nothing."; driven by `tests/test_gen_trajectory.py::test_the_freshness_check_writes_nothing`; see the breakage table |
| "and exits 1 when the registry is invalid" | B | E, LLR-035: "when the check's loader or graph validation reports a finding it prints each on its own error line and exits 1, writing no view" |
| "or the committed HTML is stale." | B | M, LLR-130: "The dashboard's freshness check fails when the committed dashboard is stale or missing" |
| "`--status` splices the derived-facts snapshot" | B | E, LLR-035: "through its status mode the status page's generated block" |
| "and the pending-operator-actions projection into the marked blocks of `docs/status.md`," | B | dropped as false of the code: the status mode splices the status snapshot alone, into the status page's one marker pair; the pending block is the operator surface's region (LLR-198) |
| "byte-comparing both under `--check`" | B | E, LLR-124: "the status freshness gate byte-compares it on the trunk" |
| "and passing vacuously per file when the file is absent or has no marker pair." | B | E, LLR-124: "A status page that is absent, or carries no marker pair, is left untouched and passes" |
| "The freshness compare EXCLUDES the git-derived as-of stamp, so re-rendering at a later commit is not a change;" | B | M, LLR-130: "with the git-derived as-of stamp left out of the comparison, so a difference in the stamp alone is not stale" |
| "everything else is deterministic" | B | E, LLR-079: "Repeated generation is byte-identical" |
| "(sorted inputs, fixed layout passes, no clock)." | C | leaves the body; how |
| "An absent or placeholder-only registry renders nothing and exits 0." | B | E, LLR-035: "with no work item it renders nothing and says the registry is vacuously clean" |

#### IF-088 (call, CMP-009; LLR-198) in `project-trajectory/scripts/pending.py`

Old body:

    the dispatcher's exit banner calls `operator_cards(root)` — the
    same `pending_items(root)` read model the dashboard and the generated
    open-items surface render, minus the tracked-pause kind, whose pause has
    its own earlier exit. Each item is a `PendingItem(kind, line)`: a `kind` of
    `spine` or `pause`, and the rendered markdown bullet a human reads. The
    kind is a FIELD, so the one caller that discriminates never parses prose to
    make a control-flow decision. The derivation is a pure function of the
    committed tree — sorted, no clocks — so the banner and the operator surfaces
    can never disagree about what is blocking, and the import is deferred: this
    seam costs nothing until an exit banner asks for it.

New form (the generated cell, joined): request: a repository root; answer: the operator cards, the pending items less the pause, each with its kind, spine, and its rendered line

| Clause | Class | Disposition |
|---|---|---|
| "the dispatcher's exit banner calls" | C | leaves the body; who calls it |
| "`operator_cards(root)` — the same `pending_items(root)`" | S | a binding name: docstring prose outside the body |
| "read model the dashboard and the generated open-items surface render," | B | M, LLR-198: "The dashboard status snapshot, the generated operator surface and the dispatcher's exit banner all read this derivation" |
| "minus the tracked-pause kind," | B | M, LLR-198: "the operator cards are the model less the pause" |
| "whose pause has its own earlier exit." | C | leaves the body; the caller's own flow |
| "Each item is a `PendingItem(kind, line)`: a `kind` of `spine` or `pause`, and the rendered markdown bullet a human reads. The kind is a FIELD," | F | stays: the form; the names are S, kept outside the body; round 1, finding 4: the form states the cards' kind as spine alone, since the pause is excluded |
| "so the one caller that discriminates never parses prose to make a control-flow decision." | C | leaves the body; rationale |
| "The derivation is a pure function of the committed tree —" | B | M, LLR-198: "Its two committed-tree-pure, clock-free sources" |
| "sorted," | B | D7 proposed (docstring prose outside the body, pending the coordinator): the order of the items: the banner counts the cards and no consumer acts on their order; no test drives it |
| "no clocks —" | B | M, LLR-198: "Its two committed-tree-pure, clock-free sources" |
| "so the banner and the operator surfaces can never disagree about what is blocking," | C | leaves the body; rationale |
| "and the import is deferred: this seam costs nothing until an exit banner asks for it." | C | leaves the body; the caller's import |

#### IF-227 (call, CMP-009; LLR-258) in `project-trajectory/scripts/traj_parse.py`

Old body:

    the per-need assumption view's data, which the gen_trajectory
    facade reads and hands to `traj_views.need_assumption_block`.
    `need_assumptions(root)` returns `{need id: {"assumptions", "joint",
    "coincident", "unclassified"}}` for every need, each assumption a dict of `id`, `text`,
    `status`, `standing`, `falsifier`, `cases` (the test case ids naming it in
    `Assumption-Refs`, which can falsify it) and `citing` (the need's
    requirement ids citing it), listed once in first-cited order; `joint`
    lists each joint requirement and its siblings, `coincident` is a bool and
    `unclassified` a list of requirement ids. It returns `{}` when the
    assumptions registry is absent or holds only the template's `-000` rows,
    which is the view's omit condition, so a project without the tier renders
    byte-identically. No evidence level is read: an assumption carries none.

New form (the generated cell, joined): request: a repository root; answer: for every need, its assumptions (each with id, text, status, standing, falsifier, the cases naming it and the requirements citing it), its joint requirements with their siblings, whether it is coincident and its unclassified requirements; none where the project holds no assumption

| Clause | Class | Disposition |
|---|---|---|
| "the per-need assumption view's data, which the gen_trajectory facade reads and hands to `traj_views.need_assumption_block`." | C | leaves the body; who calls it |
| "`need_assumptions(root)`" | S | a binding name: docstring prose outside the body |
| "returns `{need id: {"assumptions", "joint", "coincident", "unclassified"}}` for every need," | F | stays: the form |
| "(for every need)" | B | M, LLR-258: "gives, for each need, the assumptions cited by its requirements, each once" |
| "each assumption a dict of `id`, `text`, `status`, `standing`, `falsifier`, `cases` (the test case ids naming it in `Assumption-Refs`, which can falsify it) and `citing` (the need's requirement ids citing it)," | B | M, LLR-258: "with its status, its standing, its falsifier, the test cases naming it in Assumption-Refs and the requirements citing it" |
| "listed once" | B | M, LLR-258: "the assumptions cited by its requirements, each once" |
| "in first-cited order;" | B | A-N, LLR-258 gains "listed in the order the need's requirements first cite them,"; driven by `tests/test_traj_views.py::test_a_needs_assumptions_come_in_the_order_its_requirements_first_cite_them`; see the breakage table |
| "`joint` lists each joint requirement and its siblings," | B | A-T, LLR-258 gains "with each joint requirement and its siblings,"; driven by `tests/test_traj_views.py::test_need_assumptions_derives_each_need_s_premises_once` |
| "`coincident` is a bool and `unclassified` a list of requirement ids." | F | stays: the form |
| "It returns `{}` when the assumptions registry is absent" | B | M, LLR-258: "With no assumptions registry the block is empty" |
| "or holds only the template's `-000` rows," | B | A-T, LLR-258 gains "and a registry holding only example rows reads as none."; driven by `tests/test_traj_views.py::test_with_no_assumptions_registry_the_page_is_byte_identical_to_the_golden` |
| "which is the view's omit condition, so a project without the tier renders byte-identically." | B | M, LLR-258: "the generated page is byte-identical to the stored page without it" |
| "No evidence level is read:" | B | M, LLR-258: "no evidence level is shown" |
| "an assumption carries none." | C | leaves the body; rationale |

#### IF-164 (file, CMP-009; LLR-124) in `project-trajectory/scripts/traj_status.py`

Old body:

    the generated region of `docs/status.md` — the block between
    the GENERATED STATUS markers, and nothing outside them. It carries derived
    facts only: a banner naming the command that regenerates it, the derived
    stage line with its per-phase detail, one spine line (SN/SR/LLR/TC counts,
    drafts, seams, components), the open items a queued or claimed work item
    cites (one line each, naming the rows they hold) with any uncited pending
    item named beside them and the count of delegated decisions left to
    review, then the dependency-ready frontier in build order and the Blocked
    list (each row an
    open item holds, beside each pending item that holds it), so a closed row
    drops out of the file on the next run. Deterministic — sorted inputs, no clock — and written
    LF on every platform, so `--check` byte-compares it and reports STALE rather
    than writing. A status.md that is absent or carries no marker pair is left
    untouched and passes vacuously; a duplicated marker is refused rather than
    spliced ambiguously.

New form (the generated cell, joined): the status page's generated region, Markdown with LF line ends, between its one pair of GENERATED STATUS markers: a banner naming its regeneration command; the derived stage line with its per-phase detail; one spine line counting needs, requirements, design rows and test cases, drafts, seams and components; the open items a queued or claimed work item cites, one line each naming the rows it holds, with any uncited pending item and the count of delegated decisions left to review; the dependency-ready frontier in build order; and the Blocked list, each held row beside the item holding it

| Clause | Class | Disposition |
|---|---|---|
| "the generated region of `docs/status.md` — the block between the GENERATED STATUS markers," | F | stays: the form; the path: becomes the class |
| "and nothing outside them." | B | A-T, LLR-124 gains "The block holds only derived facts, sorted and read from no clock, and the hand-written text around its markers is left as it is;"; driven by `tests/test_traj_status.py::test_status_splices_derived_facts`; untagged: the test gains TC-060's tag |
| "It carries derived facts only:" | B | A-T, LLR-124 (the derived clause, above); driven by `tests/test_traj_status.py::test_status_splices_derived_facts` |
| "a banner naming the command that regenerates it, the derived stage line with its per-phase detail, one spine line (SN/SR/LLR/TC counts, drafts, seams, components), the open items a queued or claimed work item cites (one line each, naming the rows they hold) with any uncited pending item named beside them and the count of delegated decisions left to review, then the dependency-ready frontier in build order and the Blocked list (each row an open item holds, beside each pending item that holds it)," | F | stays: the form |
| "so a closed row drops out of the file on the next run." | C | leaves the body; a consequence of the derivation |
| "Deterministic — sorted inputs, no clock —" | B | A-T, LLR-124 (the derived clause, above); driven by `tests/test_traj_status.py::test_status_open_items_projection_and_ordering`; untagged: the test gains TC-060's tag |
| "and written LF on every platform," | F | stays: the form |
| "so `--check` byte-compares it" | B | M, LLR-124: "the status freshness gate byte-compares it on the trunk" |
| "and reports STALE rather than writing." | B | A-T, LLR-124 gains "the freshness gate reports a stale block rather than writing it."; driven by `tests/test_traj_status.py::test_status_check_fresh_and_stale`; untagged: the test gains TC-060's tag |
| "A status.md that is absent or carries no marker pair is left untouched and passes vacuously;" | B | A-T, LLR-124 gains "A status page that is absent, or carries no marker pair, is left untouched and passes,"; driven by `tests/test_traj_status.py::test_status_vacuous_without_markers_or_file`; untagged: the test gains TC-060's tag |
| "a duplicated marker is refused rather than spliced ambiguously." | B | A-N, LLR-124 gains "and one whose marker is duplicated is refused."; driven by `tests/test_traj_status.py::test_a_duplicated_status_marker_is_refused`; see the breakage table |

#### IF-035 (file, CMP-009; LLR-279) in `project-trajectory/skills/README.md`

Old body:

    one skill is one directory holding a `SKILL.md` whose leading
    `---` frontmatter block carries the agent-facing `name` (lowercase-hyphen,
    equal to the directory name) and `description`, plus this kit's
    applicability axes `scope`, `stacks`, `domains`, `phases` and `tags`. A list
    value is written `[a, b, c]` and a scalar is bare; only that shape is
    parsed, so a skill needing richer YAML is out of scope for both readers. The
    set is walked at scaffold time to select which skills a repo receives, and
    scanned again to regenerate the flat `INDEX.csv`, one row per skill, so
    applicability can be read without opening every `SKILL.md`. Every other file
    in the directory belongs to the skill (a reference it cites) and
    materializes with it, byte for byte, to the same relative path.

New form (the generated cell, joined): one skill, a directory holding its entry document, whose leading --- front matter carries name (lowercase and hyphenated, the directory's name), description, and the applicability axes scope, stacks, domains, phases and tags, a list written [a, b, c] and a scalar bare; every other file in the directory belongs to the skill, at its relative path

| Clause | Class | Disposition |
|---|---|---|
| "one skill is one directory holding a `SKILL.md` whose leading `---` frontmatter block carries the agent-facing `name` (lowercase-hyphen, equal to the directory name) and `description`, plus this kit's applicability axes `scope`, `stacks`, `domains`, `phases` and `tags`. A list value is written `[a, b, c]` and a scalar is bare;" | F | stays: the form |
| "only that shape is parsed," | B | D7 proposed (docstring prose outside the body, pending the coordinator): what the front-matter reader does not read: a limit no consumer relies on beyond the shape the form states, and no test drives richer YAML |
| "so a skill needing richer YAML is out of scope for both readers." | C | leaves the body; rationale |
| "The set is walked at scaffold time to select which skills a repo receives," | B | E, LLR-009: "Selects the file and skill set per stack and domain scope" |
| "and scanned again to regenerate the flat `INDEX.csv`, one row per skill," | B | E, LLR-025: "Reads each skill's applicability front matter from its entry document and regenerates the skills index from it" |
| "so applicability can be read without opening every `SKILL.md`." | C | leaves the body; rationale |
| "Every other file in the directory belongs to the skill" | B | M, LLR-279: "A skill's copy names every file under its directory" |
| "(a reference it cites)" | C | leaves the body; an example |
| "and materializes with it," | B | M, LLR-279: "each paired with its destination at the same relative path under the agent's skills directory" |
| "byte for byte," | B | A-T, LLR-279 gains "byte for byte,"; driven by `tests/test_skill_materialization.py::test_a_multi_file_skill_materializes_whole_and_passes_the_drift_check` |
| "to the same relative path." | B | M, LLR-279: "each paired with its destination at the same relative path under the agent's skills directory" |

### 7.2 Group 6's rows and cases

**LLR-118** (CLARITY; 1,793 to 2,007: over 2,000). Gains: within a row's
cells, unchanged runs collapse and additions and deletions are marked; the
freshness check regenerates the page and compares it with the committed one,
line endings aside. Clause to test (TC-123, TC-448): the clauses the read-only
pass tabled; seven tests it found untagged gain TC-123's tag
(`tests/test_snapshot_readers.py::test_a_drifted_need_has_its_card_on_the_open_items_page`,
`::test_a_first_acceptance_need_and_stakeholder_show_their_cells_in_full`;
`tests/test_decisions_to_review.py::test_the_findings_notice_closes_section_three`,
`::test_sound_records_and_no_records_put_no_notice_on_the_page`,
`::test_the_page_lists_no_entry_and_has_no_decisions_section`,
`::test_an_unrecognized_value_reads_as_not_yet_seen_and_is_reported`;
`tests/test_gen_trajectory_pending.py::test_the_operator_surface_reads_the_model_not_the_render_facade`);
the new clauses by `test_collapse_toggle_is_wired_to_the_unchanged_runs`,
`test_sr_text_renders_when_only_a_child_row_was_amended`,
`test_check_bites_on_drift_and_reproduces_the_stamped_baseline` and
`test_check_is_agnostic_to_the_checkouts_line_endings`. **Undriven existing
clauses** (section 16): the order of the blocks inside the acceptance band; the
integrity notice "preceded by" the briefs (no position asserted); the page's
SR cards compared with the acceptance model's rows.

**LLR-033** (CLARITY; 778 to 1,016). Gains: a phase filter keeps the listed
phases, always the foundation phase; the checklist's three locations. Clause to
test (TC-033): the 11 clauses the read-only pass tabled, the untagged
not-automated case
(`tests/test_gen_release_checklist.py::test_tc_citing_only_an_llr_follows_the_parent_sr_phase`)
gaining TC-033's tag, the two undriven interface halves (an external consumer;
an external owner) now driven by
`test_an_interface_an_external_party_consumes_is_listed_and_one_it_owns_is_not`
(new); the new clauses by `test_phase_filter_drops_deferred_and_keeps_foundation`,
`test_version_writes_the_release_stamped_copy` and
`tests/test_rejudge.py::test_the_release_checklist_carries_the_required_rejudge_item`
(both gaining TC-033's tag), and `test_absent_registries_still_produce_a_sane_checklist`
(the default location). Complete.

**LLR-281** (CLARITY; 576 to 698). Gains: the index compared row by row, line
endings aside; no skills directory passes, saying so. Clause to test (TC-291;
per-test tags): the floor's value (`test_the_floor_is_one_hundred_characters`,
new: the read-only pass found the 100 undriven); the rule's rationale ("room for
a trigger and an effect") is a reason, not a clause; the floor before the
comparison (`test_the_floor_is_checked_before_the_index_is_compared`); the SHORT
line (`test_check_refuses_a_description_under_the_floor`); exit 1 without
comparing (`test_the_floor_is_checked_before_the_index_is_compared`); at the
floor passes (`test_check_refuses_a_description_under_the_floor`); regeneration
applies no floor (the same); the new clauses by
`test_the_check_compares_the_index_line_endings_aside` and
`test_a_project_with_no_skills_directory_passes_the_check_saying_so` (both new).

**LLR-130** (CLARITY; 297 to 333). Gains "The freshness check writes nothing."
Clause to test (TC-079; per-test tags): the five clauses the read-only pass
tabled, each driven, and `tests/test_gen_trajectory.py::test_the_freshness_check_writes_nothing`
(new).

**LLR-258** (CLARITY; 667 to 830). Gains: the first-cited order; each joint
requirement with its siblings; a registry of example rows reads as none.
Clause to test (TC-251; `tests/test_traj_views.py` module-tagged): the 13
clauses the read-only pass tabled; the new ones by
`test_a_needs_assumptions_come_in_the_order_its_requirements_first_cite_them`
(new), `test_need_assumptions_derives_each_need_s_premises_once` and
`test_with_no_assumptions_registry_the_page_is_byte_identical_to_the_golden`.
**Undriven**: "as well as its colour" (section 16).

**LLR-124** (CLARITY; 402 to 731). Gains: derived facts only, sorted and
clock-free, the hand-written text kept; a stale block reported, not written;
an absent page or one with no marker pair untouched and passing; a duplicated
marker refused. Clause to test (TC-060): the read-only pass found most of the
existing clauses driven only by tests outside TC-060; each gains TC-060's tag:
the trunk step's regeneration writes it
(`tests/test_bookkeeping.py::test_an_operator_edit_while_the_regeneration_is_blocked_survives_and_refuses`),
after the stage derivation (`tests/test_trunk_step_plan.py::test_regen_runs_in_declared_dependency_order`),
from the recorded stage (`tests/test_traj_status.py::test_stage_facts_reads_only_the_recorded_stage`),
the byte compare (`tests/test_traj_status.py::test_status_check_fresh_and_stale`),
on the trunk and skipped on a work branch
(`tests/test_check_lane.py::test_freshness_step_runs_when_not_on_a_work_branch`,
`::test_freshness_step_is_skipped_with_notice_on_a_work_branch`); the new
clauses by `test_status_splices_derived_facts`,
`test_status_open_items_projection_and_ordering`,
`test_status_check_fresh_and_stale`, `test_status_vacuous_without_markers_or_file`
(each gaining TC-060's tag) and `test_a_duplicated_status_marker_is_refused`
(new). **Undriven or not a clause** (section 16): "read by the person (EXT-006)
across B-09", a statement of whom the snapshot serves; "a work branch never
commits the artifact".

**LLR-279** (CLARITY; 485 to 499). Gains "byte for byte". Clause to test
(TC-289): every file named, its destination (`test_a_multi_file_skill_materializes_whole_and_passes_the_drift_check`,
`test_the_delivery_inventory_lists_a_skills_companion_file`); the chosen agents
only (`tests/test_bootstrap.py::test_agents_claude_materializes_kit_skills_and_inert_hook`,
gaining TC-289's tag); byte for byte (the first). **Undriven** (section 16):
"write-once" for a skill's copy; "so the scaffold copy and the inventory read
one statement of what a skill ships", a statement of design.

**Cases amended** (text only): TC-123 (the collapse and marks, the line
endings, the needs' cards, the records' notice, the pointers; the generator's
and a function's names scrubbed, "--check" too); TC-033 (each clause; it
named the generator's file and stated one budget case); TC-291 (the value, the
comparison, the absent directory); TC-079 (the check writes nothing;
"--check" scrubbed); TC-251 (the order, the joint requirement, example rows);
TC-060 (each clause; four code names scrubbed); TC-289 (the chosen agent; four
code names and the entry document's file name scrubbed).

### 7.3 Group 6's new tests, red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the index comparison keeps the line endings | `test_the_check_compares_the_index_line_endings_aside` | `AssertionError: assert 1 == 0` | 1 failed in 0.20s |
| no skills directory passes silently | `test_a_project_with_no_skills_directory_passes_the_check_saying_so` | `AssertionError: assert 'no skills dir' in ''` | 1 failed in 0.21s |
| the floor is 99 characters | `test_the_floor_is_one_hundred_characters` | `AssertionError: assert 'SHORT - one:' in 'gen_skills_index: STALE - <tmp>\\brk2\\test_the_floor_is_one_hundred_0\\short\\skills\\INDEX.csv do` | 1 failed in 0.21s |
| the status splice accepts a duplicated marker | `test_a_duplicated_status_marker_is_refused` | `AssertionError: gen_trajectory: status snapshot regenerated -> docs/status.md` | 1 failed in 0.56s |
| an assumption list is sorted by id | `test_a_needs_assumptions_come_in_the_order_its_requirements_first_cite_them` | `AssertionError: assert ['DA-001', 'DA-002'] == ['DA-002', 'DA-001']` | 1 failed in 0.31s |
| the checklist drops externally consumed interfaces | `test_an_interface_an_external_party_consumes_is_listed_and_one_it_owns_is_not` | `AssertionError: # Release Checklist — (unreleased)` | 1 failed in 4.68s |
| the checklist lists an externally owned interface | `test_an_interface_an_external_party_consumes_is_listed_and_one_it_owns_is_not` | `AssertionError: # Release Checklist — (unreleased)` | 1 failed in 4.86s |
| the check writes the stale dashboard | `test_the_freshness_check_writes_nothing` | `AssertionError: the check wrote the missing dashboard` | 1 failed in 0.72s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 6 commit" -->

### 7.4 Group 6's items for the coordinator

- **D7 proposals**: IF-018's "or why that number could not be read"; IF-088's
  "sorted"; IF-035's "only that shape is parsed" (section 15).
- **Stale clauses dropped** (X, section 17): IF-074's baseline revision on
  every section; IF-018's and IF-034's "no section for it"; IF-011's pending
  projection spliced into the status page.
- **Undriven clauses in touched rows** (section 16): LLR-118's three; LLR-258's
  colour; LLR-124's two; LLR-279's two.

## 8. Group 7: the run menu and the agent tool's surfaces

### 8.1 The bodies

#### IF-048 (stdout, CMP-009; LLR-047) in `project-trajectory/scripts/run_menu.py`

Old body:

    the text this surface emits. `--list` prints one capability
    per line as name, TAB, description (the description empty when none is
    declared) in declaration order — parse-stable, and empty output rather
    than prose when nothing is declared, so an agent reads zero lines instead
    of guidance. The menu path instead prints a numbered list, one capability
    per line with its description after an em dash, and re-prompts on an
    invalid pick; a launch echoes the composed shell line as `Running: <line>`
    before handing it to the shell. The "no run capability wired yet" guidance
    and an unknown-name report go to stderr, never to the listing.

New form (the generated cell, joined): the list form's lines: one capability per line, its name, a tab and its description, empty when none is declared; the menu's lines: a numbered list, one capability per line with its description after an em dash; a launch's line: Running: <line>

| Clause | Class | Disposition |
|---|---|---|
| "the text this surface emits." | C | leaves the body; what the seam is |
| "`--list` prints one capability per line as name, TAB, description (the description empty when none is declared)" | F | stays: the form |
| "in declaration order —" | B | M, LLR-047: "in declaration order" |
| "parse-stable," | C | leaves the body; rationale |
| "and empty output rather than prose when nothing is declared," | B | A-T, LLR-047 gains "The list form prints nothing and exits 0 over an absent or empty run section,"; driven by `tests/test_run_menu.py::test_list_on_empty_run_is_empty_and_exit_0`; untagged: the test gains TC-047's tag |
| "so an agent reads zero lines instead of guidance." | C | leaves the body; rationale |
| "The menu path instead prints a numbered list," | B | M, LLR-047: "With no argument it prints the numbered menu" |
| "one capability per line with its description after an em dash," | F | stays: the form |
| "and re-prompts on an invalid pick;" | B | A-N, LLR-047 gains "The menu asks again after a pick naming no capability,"; driven by `tests/test_run_menu.py::test_the_menu_asks_again_after_a_pick_naming_no_capability`; see the breakage table |
| "a launch echoes the composed shell line as `Running: <line>`" | F | stays: the form |
| "before handing it to the shell." | B | A-T, LLR-047 gains "and a launch prints the line it composed before running it."; driven by `tests/test_run_menu.py::test_direct_launch_runs_command_and_passes_args` |
| "The "no run capability wired yet" guidance" | B | A-T, LLR-047 gains "while the menu and a named launch print guidance on the error stream and exit 1,"; driven by `tests/test_run_menu.py::test_absent_run_section_prints_guidance_and_exits_1` |
| "and an unknown-name report go to stderr, never to the listing." | B | A-T, LLR-047 gains "An unknown name is reported on the error stream with the declared names,"; driven by `tests/test_run_menu.py::test_unknown_name_exits_2` |

#### IF-049 (file, CMP-007; LLR-047) in `docs/stack.ini`

Old body:

    the `[run]` section declares the launch capabilities the
    run launchers present — one `<name> = <command>` line per capability, in
    declaration order, each value a full shell line, plus an optional
    `<name>.desc` one-line description. An absent or empty section is the
    declared no-capability state: the listing mode prints nothing and exits 0,
    while the interactive and direct paths print guidance and exit 1.

New form (the generated cell, joined): [run]: one <name> = <command> line per capability, each value a full shell line, and an optional <name>.desc line, its one-line description

| Clause | Class | Disposition |
|---|---|---|
| "the `[run]` section declares the launch capabilities" | F | stays: the form |
| "the run launchers present —" | C | leaves the body; who reads it |
| "one `<name> = <command>` line per capability," | F | stays: the form |
| "in declaration order," | B | M, LLR-047: "in declaration order" |
| "each value a full shell line, plus an optional `<name>.desc` one-line description." | F | stays: the form |
| "An absent or empty section is the declared no-capability state: the listing mode prints nothing and exits 0," | B | A-T, LLR-047 (the list-form clause); driven by `tests/test_run_menu.py::test_list_on_empty_run_is_empty_and_exit_0`; untagged: the test gains TC-047's tag |
| "while the interactive" | B | M, LLR-047: "an absent or empty run section prints guidance and exits 1" |
| "and direct paths print guidance and exit 1." | B | A-T, LLR-047 (the guidance clause); driven by `tests/test_run_menu.py::test_absent_stack_ini_prints_guidance_and_exits_1`; untagged: the test gains TC-047's tag |

#### IF-157 (cli, CMP-009; LLR-047) in `project-trajectory/scripts/run_menu.py`

Old body:

    the argv the platform launchers forward verbatim. No argument
    opens the interactive menu; `--list` selects the machine listing; a bare
    `<capability>` name launches that capability, and everything after it is
    trailing DATA — appended to the declared shell line quoted for the platform
    shell, so a value carrying spaces, quotes or a shell operator arrives as
    one literal argument instead of splitting or executing. `--file` overrides
    which stack.ini the `[run]` section is read from (default docs/stack.ini).

New form (the generated cell, joined): no argument, the interactive menu · --list, the machine listing · <capability> [args...], a launch, the arguments after the name appended as data · --file <path>, the stack profile read

| Clause | Class | Disposition |
|---|---|---|
| "the argv the platform launchers forward verbatim." | C | leaves the body; who calls it |
| "No argument opens the interactive menu; `--list` selects the machine listing; a bare `<capability>` name launches that capability, and everything after it is trailing DATA —" | F | stays: the form |
| "appended to the declared shell line" | B | M, LLR-047: "the launch runs the declared line through the shell" |
| "quoted for the platform shell, so a value carrying spaces, quotes or a shell operator arrives as one literal argument instead of splitting or executing." | B | A-T, LLR-047 gains "The arguments after a capability's name are appended to its line quoted for the platform's shell, each arriving as one literal argument."; driven by `tests/test_run_menu.py::test_trailing_data_arg_reaches_program_as_one_literal_token`; untagged: the test gains TC-047's tag |
| "`--file` overrides which stack.ini the `[run]` section is read from" | F | stays: the form |
| "(default docs/stack.ini)." | B | A-T, LLR-047 gains "The run section is read from the project's stack profile, or from the one the run is given."; driven by `tests/test_run_menu.py::test_list_is_stable_name_tab_desc`; `tests/test_run_menu.py::test_a_named_stack_profile_is_the_one_read`; N for the given-profile half |

#### IF-158 (exit-code, CMP-009; LLR-047) in `project-trajectory/scripts/run_menu.py`

Old body:

    the exit code the launchers hand back as their own. A launched
    capability's own code passes straight through, unexamined. `--list` exits
    0, and so does quitting the menu with `q`/`quit`/an empty pick. 1 means
    nothing could be launched: no `[run]` section, an empty one, a malformed
    stack.ini, or a menu whose input closed before a pick. 2 means the named
    capability is not declared, and the declared names are reported. Nothing
    here maps a child's failure onto a code of its own.

New form (the generated cell, joined): the launched capability's own code, passed through · 0 the listing, or a quit from the menu · 1 nothing could be launched · 2 an unknown name

| Clause | Class | Disposition |
|---|---|---|
| "the exit code the launchers hand back as their own." | C | leaves the body; who reads it |
| "A launched capability's own code passes straight through, unexamined." | B | M, LLR-047: "passes the child's exit code straight through" |
| "`--list` exits 0," | B | A-T, LLR-047 gains "the list form exits 0,"; driven by `tests/test_run_menu.py::test_list_is_stable_name_tab_desc` |
| "and so does quitting the menu with `q`/`quit`/an empty pick." | B | A-T, LLR-047 gains "exits 0 on a quit or an empty pick"; driven by `tests/test_run_menu.py::test_menu_quit_is_clean`; `tests/test_run_menu.py::test_the_menu_quits_on_quit_and_on_an_empty_pick`; the first is untagged and gains TC-047's tag; N for quit and the empty pick |
| "1 means nothing could be launched:" | F | stays: the form |
| "no `[run]` section, an empty one," | B | M, LLR-047: "an absent or empty run section prints guidance and exits 1" |
| "a malformed stack.ini," | B | A-N, LLR-047 gains "as does a stack profile that will not parse"; driven by `tests/test_run_menu.py::test_a_stack_profile_that_will_not_parse_exits_1`; see the breakage table |
| "or a menu whose input closed before a pick." | B | A-T, LLR-047 gains "and exits 1 when its input closes before a pick"; driven by `tests/test_run_menu.py::test_menu_does_not_hang_on_closed_stdin` |
| "2 means the named capability is not declared," | B | M, LLR-047: "an unknown name exiting 2" |
| "and the declared names are reported." | B | A-N, LLR-047 (the unknown-name clause); driven by `tests/test_run_menu.py::test_an_unknown_name_is_reported_with_the_declared_names`; see the breakage table |
| "Nothing here maps a child's failure onto a code of its own." | B | M, LLR-047: "passes the child's exit code straight through" |

#### IF-041 (cli, external:agent CLI; LLR-026) in `project-trajectory/scripts/agent_session.py`

Old body:

    our reading of the configured agent CLI, stated here because
    the CLI's own header is not ours to write. The registry row's command
    template is substituted per token: `{model}` with the routed model and,
    where the template carries `{prompt}`, the prompt on the command line;
    with no `{prompt}` the prompt is piped to the child's stdin, which is the
    path every shipped template takes. A Windows `.cmd`/`.bat` shim with a
    prompt in argv is refused before launch, because cmd.exe may reparse it.
    The session is one headless child: its exit code, captured output and a
    timed-out flag come back, and the typed result is read from the CLI's
    JSON output (a stream-json result line, or the last-message file) — a
    child that emits none is a session with no typed outcome, reported as
    such rather than guessed.

New form (the generated cell, joined): our reading of the agent command line: the route's command template, its model slot replaced by the routed model and its prompt slot, where it has one, by the prompt; the prompt on standard input otherwise; answered by one headless child's exit code, captured output and timed-out flag, and the typed result the tool writes as JSON, a stream result line or a last-message file

| Clause | Class | Disposition |
|---|---|---|
| "our reading of the configured agent CLI," | F | stays: the form |
| "stated here because the CLI's own header is not ours to write." | C | leaves the body; rationale |
| "The registry row's command template is substituted per token: `{model}` with the routed model and, where the template carries `{prompt}`, the prompt on the command line; with no `{prompt}` the prompt is piped to the child's stdin," | F | stays: the form |
| "which is the path every shipped template takes." | B | M, LLR-026: "when the command template carries no prompt slot (the default for both provider tools)" |
| "A Windows `.cmd`/`.bat` shim with a prompt in argv is refused before launch," | B | A-T, LLR-026 gains "A Windows batch shim whose command line would carry the prompt is refused before launch."; driven by `tests/test_session_stdin.py::test_build_argv_refuses_prompt_placeholder_for_windows_batch_shim`; untagged: the test gains TC-026's tag |
| "because cmd.exe may reparse it." | C | leaves the body; a fact about another party's tool |
| "The session is one headless child:" | B | M, LLR-026: "Runs the agent command-line tool headless" |
| "its exit code, captured output" | F | stays: the form |
| "and a timed-out flag come back," | B | A-T, LLR-026 gains "A session a deadline ends reports which deadline ended it."; driven by `tests/test_session_stdin.py::test_run_session_idle_deadline_kills_a_silent_child` |
| "and the typed result is read from the CLI's JSON output (a stream-json result line, or the last-message file) —" | F | stays: the form |
| "a child that emits none is a session with no typed outcome, reported as such rather than guessed." | B | E, LLR-028: "the outcome ladder that resolves every session end state to one typed code" |

#### IF-277 (env, external:agent CLI; LLR-423, LLR-424) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    our reading of the agent CLI's process environment, stated
    here because the CLI's documentation is not ours. A Bash child of a
    Claude Code session sees that session's id in `CLAUDE_CODE_SESSION_ID`,
    and a hook process sees the project root in `CLAUDE_PROJECT_DIR`. The
    guard takes the caller's session from the first (an explicit `--session`
    wins) and its default `--root` from the second (else `.`). An absent
    session id is an unnamed caller, which a guarded claim refuses.

New form (the generated cell, joined): our reading of the agent tool's environment: the session identity variable its tool child processes see and the project-root variable its hook processes see, each a string, named as the tool names them

| Clause | Class | Disposition |
|---|---|---|
| "our reading of the agent CLI's process environment," | F | stays: the form |
| "stated here because the CLI's documentation is not ours." | C | leaves the body; rationale |
| "A Bash child of a Claude Code session sees that session's id in `CLAUDE_CODE_SESSION_ID`, and a hook process sees the project root in `CLAUDE_PROJECT_DIR`." | F | stays: the form; written as the tool's variables by their role, the names left to the tool |
| "The guard takes the caller's session from the first" | B | M, LLR-423: "The coordinator guard identifies a claim's caller by the session-identity variable the agent command-line tool exports to its tool processes" |
| "(an explicit `--session` wins)" | B | A-N, LLR-423 gains "A guard command given a session on its command line takes that session as its caller's in place of the variable's."; driven by `tests/test_coordinator_guard.py::test_a_session_the_command_is_given_wins_over_the_variable`; see the breakage table |
| "and its default `--root` from the second" | B | M, LLR-424: "acts on the repository root it is given, else on the project-root variable the agent command-line tool sets for its hook processes" |
| "(else `.`)." | B | M, LLR-424: "else on the working directory" |
| "An absent session id is an unnamed caller," | B | M, LLR-423: "a variable under any other name identifies no one" |
| "which a guarded claim refuses." | B | E, LLR-300: "for a claimant that is not the holder, an unnamed one included, naming the holder and the operator's release" |

### 8.2 Group 7's rows and cases

**LLR-047** (CLARITY; 2,429 to 3,169: over 2,000, the slice's second-largest
row). Gains: the list form over an absent or empty section prints nothing and
exits 0, while the menu and a named launch print guidance on the error stream
and exit 1, as does a profile that will not parse; an unknown name is reported
with the declared names, exiting 2; the menu asks again after a pick naming no
capability, exits 0 on a quit or an empty pick and 1 when its input closes; the
list form exits 0; a launch prints its composed line; the trailing arguments
arrive each as one literal argument; the run section is read from the
project's profile or the one given. Clause to test (TC-047, TC-342; per-test
tags): the 37 clauses the read-only pass tabled; four tests it found untagged
gain TC-047's tag (`test_list_on_empty_run_is_empty_and_exit_0`,
`test_absent_stack_ini_prints_guidance_and_exits_1`,
`test_trailing_data_arg_reaches_program_as_one_literal_token`,
`test_menu_quit_is_clean`); the "empty run section prints guidance and exits
1" clause it found undriven is now driven by
`test_an_empty_run_section_prints_guidance_for_the_menu_and_a_named_launch`
(new); the new clauses by
`test_the_menu_asks_again_after_a_pick_naming_no_capability`,
`test_the_menu_quits_on_quit_and_on_an_empty_pick`,
`test_an_unknown_name_is_reported_with_the_declared_names`,
`test_a_named_stack_profile_is_the_one_read`,
`test_a_stack_profile_that_will_not_parse_exits_1` (five new),
`test_menu_does_not_hang_on_closed_stdin`, `test_list_is_stable_name_tab_desc`,
`test_direct_launch_runs_command_and_passes_args` (the composed line) and
`test_unknown_name_exits_2`. **Undriven existing clauses** (section 16): the
Windows construction of the prepended directory (the interpreter's own
directory); the POSIX directory being per-launch and temporary; the Windows
command processor searching the line's working directory first (stated as
outside the guarantee); a Windows line declaring python; the launchers'
virtual-environment candidates; the no-argument launchers changing to the
repository root.

**LLR-026** (CLARITY; 1,560 to 1,708). Gains: a Windows batch shim whose
command line would carry the prompt is refused before launch; a session a
deadline ends reports which deadline ended it. Clause to test (TC-026, TC-374):
the 27 clauses the read-only pass tabled; five tests it found untagged gain
TC-026's tag (`tests/test_session_stdin.py::test_run_session_delivers_stdin_input`,
`::test_build_argv_no_placeholder_routes_to_stdin`,
`::test_run_session_without_stdin_input_gives_eof_not_hang`,
`::test_codex_session_reads_last_message_not_transcript`,
`::test_run_session_wall_timeout_keeps_its_historical_shape`); the new clauses
by `::test_build_argv_refuses_prompt_placeholder_for_windows_batch_shim`
(gains TC-026's tag) and `::test_run_session_idle_deadline_kills_a_silent_child`.
**Undriven existing clauses** (section 16): "the default for both provider
tools"; "written from a background thread"; the dispatcher's sessions in scope
(only the worker path is driven); the retired status-file read (driven only
indirectly); an interruption during the launch being outside the kill; a wall
deadline ending the session's process tree; the 10 s bound (tests patch it to
0.3 s).

**LLR-423** (CLARITY; 192 to 307; its title too). Gains "A guard command given
a session on its command line takes that session as its caller's in place of
the variable's", the title now "The coordinator guard identifies its caller by
the agent tool's session variable, or by the session a command is given".
Clause to test (TC-533): the variable (`test_the_guard_reads_its_caller_from_the_agent_tools_session_variable`,
`test_a_claim_names_its_caller_by_claude_code_session_id`); another name
identifies no one (the same); the given session
(`test_a_session_the_command_is_given_wins_over_the_variable`, new). Complete.

**Cases amended** (text only): TC-047 (the new clauses' scenarios and
outcomes); TC-026 (the new clauses, and its method rewritten: it named eight
test functions and three code names, `CmdTemplate`, `build_argv` and
`run_session`, each scrubbed); TC-533 (the hand-back with and without the
given session).

### 8.3 Group 7's new tests, red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the menu ends on a pick naming no capability | `test_the_menu_asks_again_after_a_pick_naming_no_capability` | `AssertionError:` | 1 failed in 0.45s |
| only q quits | `test_the_menu_quits_on_quit_and_on_an_empty_pick` | `AssertionError: ('quit` | 1 failed in 0.44s |
| the unknown-name report drops the declared names | `test_an_unknown_name_is_reported_with_the_declared_names` | `AssertionError: run_menu: no capability named 'nope'.serve, build` | 1 failed in 0.42s |
| the named profile is ignored | `test_a_named_stack_profile_is_the_one_read` | `AssertionError: serve	start the app` | 1 failed in 0.42s |
| a profile that will not parse reads as no capability | `test_a_stack_profile_that_will_not_parse_exits_1` | `AssertionError:` | 1 failed in 0.44s |
| the variable wins over the given session | `test_a_session_the_command_is_given_wins_over_the_variable` | `AssertionError: assert 1 == 0` | 1 failed in 0.61s |
| an empty section exits 0 under the menu and a launch | `test_an_empty_run_section_prints_guidance_for_the_menu_and_a_named_launch` | `AssertionError: ([], "run_menu: no run capabilities declared yet.` | 1 failed in 0.51s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 7 commit" -->

### 8.4 Group 7's items for the coordinator

- **Undriven clauses in touched rows** (section 16): LLR-047's six (Windows and
  POSIX launch mechanics and the launchers' search); LLR-026's seven.
- **IF-277's "an explicit --session wins"** names the guard's lease commands,
  which take `--session`; a claim reads the environment only. It is A in
  LLR-423 with a new test, as the plan's sample (entry 13) proposed, and
  LLR-423's title widens to match; the alternative home, LLR-301 (WI-1088's
  row), was not touched.

## 9. The counts

| What | Count |
|---|---:|
| bodies migrated | 75 |
| clauses classed | 783 |
| F (form, stays) | 120 |
| S (a binding name, docstring prose) | 21 |
| C (commentary, leaves) | 134 |
| B (behaviour) | 508 |
| B: M (the constraining row states it) | 249 |
| B: E (another row states it) | 90 |
| B: A-T (added; an existing test drives it) | 97 |
| B: A-N (added; a new test, red first) | 49 |
| B: X (false of the code; dropped, section 17) | 10 |
| B: D7 (docstring exceptions, granted, section 15) | 13 |
| design rows amended (all `Accepted`, text only) | 36 |
| of those, rows constraining a slice 2 body | 33 |
| of those, rows a body's clause reached as E (LLR-009, LLR-011, LLR-121) | 3 |
| system requirements amended (`Accepted`, text only: SR-006, ruling 5) | 1 |
| test cases with text amended (all `Accepted`) | 35 |
| test cases whose generated evidence alone moved (TC-421, a renamed node) | 1 |
| new tests | 94 (52 in groups 1 to 7, 42 in the fix range) |
| tests replaced (round 1, finding 2) or made deterministic (ruling on 19.4, item 7) | 2 |
| existing tests gaining a case's tag | 42 |
| tests re-pinned to a form (section 5.2; one renamed) | 2 |
<!-- fig: derived="stats.py (a scratch driver) over the seven data modules this record's tables are rendered from, and git diff f8b91907a over tests/ and the registries" -->

Round 1 moved three clauses (section 19.2): IF-036's comparison rule from F to
A-T in LLR-022, IF-254's stale line from E (LLR-025) to A-N in LLR-281, and,
with ruling 4's cut of LLR-146's last sentence, IF-086's "presence, never
truth" clause from M to C (brought back, section 19.4); the coordinator's
ruling on that item restored the obligation in contract voice, and the clause
is now A-N in LLR-146 (section 19.6).

The plan's sample (section 3.3) found 60% M, 16% E and 24% A among behavioural
clauses; slice 2 finds 49% M, 18% E, 28% A (19% A-T, 9% A-N), 2% X and 3% D7.
The plan's extrapolation for the whole migration (about 950 behavioural
clauses, about 230 A, about 85 new tests) is consistent with slice 2's share
(507 B over 75 bodies, 143 A, 52 new tests, a few of them driving clauses
the touched rows already held undriven).

## 10. The mechanical checks (plan 3.6)

Run before each group's commit and over the whole slice at its tip
(`check2.py`, a scratch driver outside the repository, reading the tree
through `contract_home.effective_contracts`, `contract_home.call_form_findings`,
`gen_arch_map.defined_names` and `tomllib`):

| Check | Result at the tip |
|---|---|
| no file path and no requirement, design, test, interface, work-item or open-item id or date in any of the 75 forms | 0 findings |
| every crossing `call` form (IF-028, IF-077, IF-088, IF-142, IF-194, IF-199) passes the grammar and names no defined name written as code | 0 findings |
| every slice 2 cell is the generated form (byte-equal to the reader's form) | 75 of 75 current |
| every touched row's and case's text passes the code-name scan | 0 findings (one platform name, `macOS`, in LLR-047, is the scan's false positive) |
| every M and E quote is a substring of its row's current text | 340 quotes, 0 missing |
| every A clause's text is in its row | 116 texts, 0 missing (the other 30 A clauses point to a sentence another clause added) |
| every touched row's clause-to-test table | complete but for the clauses section 16 lists |
<!-- fig: cmd="check2.py C1 C2 C3 C4 C5 C6 C7 (a scratch driver outside the repository)" rev="the worktree at the slice's tip" -->

## 11. Rows amended

Each is `Accepted`, amended in its `detail` (LLR-423 in its `title` too), text
only; each drifts and is owed to a sitting. MEANING marks a row whose existing
text was corrected to the code as well as extended; CLARITY a row extended with
clauses its tests already held or now hold. Sizes are the `detail` cell's
characters, base to tip.

| Row | Bodies (group) | Kind | Size |
|---|---|---|---:|
| LLR-006 | IF-013, IF-040 (1) | MEANING (the absent tool fails its step) | 695 to 828 |
| LLR-007 | IF-022 (1) | CLARITY | 377 to 503 |
| LLR-020 | IF-135 (1) | CLARITY | 273 to 371 |
| LLR-247 | IF-197, IF-194 (1) | CLARITY | 858 to 1,216 |
| LLR-012 | IF-002, IF-030 (2) | MEANING (the staleness mode's hint) | 466 to 954 |
| LLR-013 | IF-003, IF-029 (2) | CLARITY | 201 to 716 |
| LLR-014 | IF-004, IF-147, IF-167, IF-031 (2) | MEANING (the stack-profile gate clause) | 1,854 to 2,132 |
| LLR-016 | IF-006, IF-026 (2) | CLARITY | 491 to 570 |
| LLR-098 | IF-069, IF-070 (2) | CLARITY | 567 to 810 |
| LLR-146 | IF-086 (2) | MEANING (only the revision is wordful) | 1,242 to 1,275 |
| LLR-493 | IF-005, IF-043, IF-148, IF-032 (3) | CLARITY | 554 to 1,062 |
| LLR-031 | IF-298, IF-037 (3) | CLARITY | 1,010 to 1,147 |
| LLR-022 | IF-016, IF-036 (3) | CLARITY | 501 to 686 |
| LLR-040 | IF-020, IF-151, IF-169, IF-170, IF-038 (3) | CLARITY | 1,136 to 1,550 |
| LLR-077 | IF-077 (4) | CLARITY | 458 to 569 |
| LLR-256 | IF-187, IF-188 (4) | CLARITY | 898 to 1,292 |
| LLR-257 | IF-198, IF-199 (4) | CLARITY | 4,445 to 4,942 |
| LLR-242 | IF-230 (4) | CLARITY | 1,501 to 1,851 |
| LLR-261 | IF-239, IF-240 (4) | CLARITY | 1,466 to 2,000 |
| LLR-011 | IF-039, IF-014 (5, E row) | CLARITY | 38 to 108 |
| LLR-121 | IF-014 (5, E row) | MEANING (unknown off a checkout; names scrubbed) | 115 to 208 |
| LLR-009 | IF-014 (5, E row) | CLARITY | 132 to 281 |
| LLR-320 | IF-293 (5) | CLARITY | 692 to 737 |
| LLR-024 | IF-017 (5) | CLARITY | 114 to 369 |
| LLR-199 | IF-139, IF-140, IF-142 (5) | CLARITY | 1,836 to 2,310 |
| LLR-039 | IF-012, IF-149, IF-033 (5) | CLARITY | 1,404 to 1,576 |
| LLR-118 | IF-074 (6) | CLARITY | 1,793 to 2,007 |
| LLR-033 | IF-018, IF-034 (6) | CLARITY | 778 to 1,016 |
| LLR-281 | IF-254 (6) | CLARITY | 576 to 698 |
| LLR-130 | IF-011 (6) | CLARITY | 297 to 333 |
| LLR-258 | IF-227 (6) | CLARITY | 667 to 830 |
| LLR-124 | IF-164, IF-011 (6) | CLARITY | 402 to 731 |
| LLR-279 | IF-035 (6) | CLARITY | 485 to 499 |
| LLR-047 | IF-048, IF-049, IF-157, IF-158, IF-292, IF-293 (7) | CLARITY | 2,429 to 3,169 |
| LLR-026 | IF-041 (7) | CLARITY | 1,560 to 1,708 |
| LLR-423 | IF-277 (7) | CLARITY (title widened) | 192 to 307 |

**Over 2,000 characters**: LLR-257 (4,942), LLR-047 (3,169), LLR-199 (2,310),
LLR-014 (2,132), LLR-118 (2,007) and LLR-261 (2,000). The constraining rows the
slice did **not** amend (every clause of their bodies M, E, F, S, C, X or D7,
or A in another row): LLR-010, LLR-017, LLR-019, LLR-025, LLR-038, LLR-171,
LLR-198, LLR-291, LLR-424, LLR-494, LLR-495, LLR-516.

**Hat-Refs.** The trajectory check warns, for each of the 36 rows, that its
`detail` moved while its `Hat-Refs` stayed put. Each is left deliberately:
every amendment states behaviour of a surface the row already constrained,
drawn from the body of an interface it already constrained (or, for the three
E rows, stated already), so no perspective is gained or lost; the sitting
reads the hats with the row.

**The fix range's changes** (rulings 4 and 5, and round 1). Each is text only,
and each is owed to the sitting with the rest. Sizes run from the base to the
fix range's tip; the table above gives the slice's first tip.

| Row | Change | Kind | Size |
|---|---|---|---:|
| LLR-014 | cut "the baseline update is the reviewed acceptance path for an intended regression" | CLARITY (a statement of purpose) | 1,854 to 2,052 |
| LLR-022 | gains the comparison rule (round 1, finding 1): "A copy differs from its source when their contents differ, a text file's line endings made canonical on both sides first and any other file compared byte for byte." | CLARITY (A-T) | 501 to 850 |
| LLR-026 | cut "and the former status-file resume read is retired rather than coexisting with them" | MEANING: it removes the obligation that no session resumes from the former status file | 1,560 to 1,624 |
| LLR-039 | cut "which YAML reads as scalars" | CLARITY (a fact about YAML) | 1,404 to 1,547 |
| LLR-047 | cut the Windows working-directory sentence ("On Windows the command processor searches the line's working directory before the search path, ... the prepended directory governs the search."); and, by the ruling on 19.4, cut "and a line meant to run on Windows declares python" | CLARITY, each (a fact about the Windows command processor and a limit of the guarantee, which no kit code guards; an authoring instruction no code reads) | 2,429 to 2,819 |
| LLR-124 | cut "The snapshot is an output of the kit in operation, read by the person (EXT-006) across B-09"; and, by the ruling on 19.4, cut "A work branch never commits the artifact." | CLARITY (whom the snapshot serves); MEANING (it removes the obligation that a work branch never commits the status block, which nothing enforces: section 17, item 11) | 402 to 596 |
| LLR-146 | "Presence only, never truth: re-derivation is rung 2, deliberately not built." becomes "It reads a figure's provenance by its presence alone and runs no command a marker records." (ruling 4 cut it; the ruling on 19.4 restored the obligation without the rung-2 framing, A-N) | CLARITY (the obligation stays: presence alone, no recorded command run; the unbuilt rung leaves) | 1,242 to 1,289 |
| LLR-257 | cut "found by the act ledger's one history walk widened to those copies"; "through the shared row reader and acceptance-act rule"; "in this repository the cut is the vocabulary move, which reached trunk at the declared start"; "a rewrite that keeps the start on trunk is read as the history it now is" | CLARITY, each (how the code finds its commits; the reader it shares; a fact about this repository; a sentence stating nothing beyond reading the history there is) | 4,445 to 4,652 |
| LLR-016 | cut "at the declared gate" (the ruling on 19.4) | MEANING: the row stops promising that a gate runs the detector, which none does (section 17, item 10) | 491 to 547 |
| LLR-242 | "fails every requirement not recorded coincident" becomes "fails every requirement neither recorded coincident nor joint, a joint requirement still passing there" (the ruling on 19.4, A-N) | CLARITY (the half-closed sentence closed on the side the gate already keeps) | 1,501 to 1,906 |
| LLR-320 | "querying a workstation tool only once it is found present and reporting an absent one as missing" becomes "reporting an absent workstation tool as missing ..., and its PowerShell form queries a tool only once it has found it present" (the ruling on 19.4) | MEANING: it removes the obligation for the POSIX form, which reads git's hooks-path setting without finding git first (section 17, item 12) | 692 to 762 |
| LLR-493 | the location gains "the line of a commit message file" (the ruling on 19.4, A-T) | CLARITY (the existing behaviour stated) | 554 to 1,097 |
| LLR-261 | cut "which is downward-only by convention" | CLARITY (a convention) | 1,466 to 1,962 |
| LLR-279 | cut "so the scaffold copy and the inventory read one statement of what a skill ships" | CLARITY (a purpose) | 485 to 418 |
| LLR-281 | gains the stale index (round 1, finding 5): "a stale index fails the check with exit 1 on a line naming the index's path, and a current one passes with exit 0" | CLARITY (A-N) | 576 to 809 |
| SR-006 | `requirement`: a missing tool fails the gate naming the tool, reported as a skip only under the explicit lenient mode, where it said "reporting SKIP(missing)"; so it agrees with LLR-006 and its own acceptance criteria. Its two inherited paths (the strictness selector's file and the claim directory) are scrubbed (ruling 5) | MEANING (corrected to the code) | 491 to 546 |

Over 2,000 characters at the fix range's tip: LLR-257 (4,652), LLR-047 (2,819),
LLR-199 (2,310), LLR-014 (2,052) and LLR-118 (2,007); LLR-261 falls to 1,962.


## 12. Test cases amended

All `Accepted`, text only (`method`, `expected`), each owed to the sitting with
its rows: TC-006, TC-007, TC-020, TC-242 (group 1); TC-012, TC-013, TC-014,
TC-016, TC-101, TC-140 (2); TC-586, TC-031, TC-022, TC-043 (3); TC-077, TC-249,
TC-250, TC-639, TC-256 (4); TC-011, TC-009, TC-343, TC-024, TC-195, TC-042
(5); TC-123, TC-033, TC-291, TC-079, TC-251, TC-060, TC-289 (6); TC-047,
TC-026, TC-533 (7). Each now states every clause its row gained that its tests
drive; where a case named code (a file, a flag, a function, a test name, an
environment variable), the name is scrubbed. The generated `evidence` cells of
these and of TC-421 (a renamed node) follow the test tags (no act
owed for a generated cell). No case states a clause another row owns.

The fix range amended eighteen of them again, text only, so that each states
the clauses its new tests drive (section 16 and round 1): TC-014, TC-022,
TC-026, TC-031, TC-042, TC-047, TC-077, TC-101, TC-123, TC-242, TC-249,
TC-250, TC-251, TC-289, TC-291, TC-343, TC-586, TC-639; and, after the rulings
on section 19.4, TC-140 too, with TC-022, TC-343, TC-586 and TC-639 again
(section 19.6). No other case moved.

## 13. Acts owed

For automated adjudication, each amended accepted row, by id and cell:

- **design rows, `detail`**: LLR-006, LLR-007, LLR-009, LLR-011, LLR-012,
  LLR-013, LLR-014, LLR-016, LLR-020, LLR-022, LLR-024, LLR-026, LLR-031,
  LLR-033, LLR-039, LLR-040, LLR-047, LLR-077, LLR-098, LLR-118, LLR-121,
  LLR-124, LLR-130, LLR-146, LLR-199, LLR-242, LLR-247, LLR-256, LLR-257,
  LLR-258, LLR-261, LLR-279, LLR-281, LLR-320, LLR-423 (and its `title`),
  LLR-493 (36 rows).
- **system requirement, `requirement`**: SR-006 (ruling 5).
- **test cases, `method` and `expected`**: the 35 of section 12.
- **interface rows, `data`**: none owed; all 75 are `Drafted` (IF-312, the one
  `Accepted` interface, is slice 3's and untouched).

No status was moved, no id minted, no snapshot taken.

## 14. The tests run

Per group, before its commit, the modules importing a changed module and the
modules holding the tests tagged with each touched case (builder rule 5),
`-n 6`, `--basetemp` outside the repository:

- group 1: `377 passed, 1 skipped in 254.01s (0:04:14)` (the harness, the
  profile, both hooks, the provenance, the contract and interface modules);
- group 2: `516 passed in 172.26s (0:02:52)`;
- group 3: `500 passed, 1 skipped in 235.33s (0:03:55)`;
- group 4: `1 failed, 599 passed in 323.66s (0:05:23)`, the one failure
  `tests/test_check_readability.py::test_the_stack_profile_contract_names_the_readability_section`,
  a test group 1's body change broke and group 1's run did not include (it and
  its twin in `tests/test_expected_failure.py` are re-pinned in section 5.2);
  both modules then `65 passed` and `1 passed`;
- group 5: `565 passed, 16 skipped in 239.12s (0:03:59)`;
- group 6: `558 passed, 1 skipped in 1123.57s (0:18:43)` (24 modules: the
  operator surfaces, the release checklist, the skills index, the trajectory
  generator, the status views, the trunk step, the bookkeeping and lane
  checks, the contract and interface modules);
- group 7: `1497 passed, 19 skipped in 339.33s (0:05:39)` (26 modules: the run
  menu, the guard and its end-to-end module, the session modules, the
  stack profile, the scaffold, whose module holds group 6's newly tagged
  TC-289 test, the readability and marker modules, the contract modules).
<!-- fig: cmd="python -m pytest -q -n 6 <each group's modules, named in its section>" rev="the worktree ahead of each group's commit" -->

**The fix range's runs** are in section 19.5.

**The closing run** (builder rule 5's set over the whole slice, at the groups 6
and 7 commit): 190 modules (every module importing a changed module, by
import, by the suite's script loader or by file name; every module holding a
test tagged with a touched case; the layer, size, complexity and sync
modules), `-n 6`: `1 failed, 6447 passed, 22 skipped, 16 warnings in
5290.50s (1:28:10)`. The one failure,
`tests/test_generated_newlines.py::test_the_one_non_literal_site_in_the_kit_is_lf`,
pins the line of one write site in the open-items generator, which group 6's
body change moved (1656 to 1638, docstring lines only above it); the closing
commit re-pins it, recording the move in the test's history comment as its
convention asks: the module then `10 passed in 1.85s`. Group 6's run had not
included the module, which reads every kit script and loads none by name
(section 17, item 9).

**The traceability and trajectory checks at the tip** (after the groups 6 and
7 commit):

- `trace.py --root . --strict`: exit 0. The coverage line: `interface
  coverage: 239 interface(s): 239 through a constraining design row, 0 through
  a constraining requirement, 0 through a naming test case, 0 by observation
  alone, 0 unreached`. The two cut lines: `... +492 more call-form
  advisory(ies) in the report (502 in all)` (533 at the base: 31 fewer) and
  `... +153 more stale form cell(s) in the report (163 in all)` (238 at the
  base: 75 fewer, one per slice 2 body). Of the 502 and the 163, none is on a
  slice 2 interface (the same readers, run over every row and filtered to the
  75). `Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0 integrity=0
  verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=8
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=239 interface-findings=0 ac-advisories=1
  paraphrase-advisories=1.`
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1091 work item(s), 967 done (89%), 37 cancelled, graph acyclic).`; its one
  stale line now `check_trajectory: WARN - 163 interface data cell(s) are not
  the form the body one file states for each; ...` (238 at the base). At each
  group's commit the hook's run of the same check warned once for each amended
  accepted row and case (36 and 35: the amendment owes a fresh read, section
  13) and again for each amended row (`Hat-Refs`, section 11).
- `scripts/check_resync.py --root .`: **exit 1**, each of the 36 shipped paths
  the slice changed refused with `no RESYNC_PACK.md entry added for this
  change` (section 17, item 8).

**The smoke run**: `run_menu.py smoke`, once, at the tip with the closing
commit's re-pin in the tree: **exit 1**, stopped at the RESYNC entry check
(section 17, item 8), before the tier. Ahead of it both strict checks passed
with the lines quoted above, then `check_docs: OK - 3801 doc(s), 3881
intra-repo link(s), 0 broken.`, then the 36 `check_resync: REFUSED ...` lines.
The tier step the chain did not reach was run once by itself
(`scripts/check_smoke_budget.py --mode warn`): `4170 passed, 3 skipped, 16
warnings in 107.57s (0:01:47)` (membership 4173, under `max-tests = 4235`, so
no re-stamp), and the report-only line `smoke budget: CPU 671.4 s vs 540 s
cpu-seconds; wall 108.2 s vs 600 s wall-seconds; meter windows-job; 24
logical CPUs -> OVER` (slice 1 measured 641.2 s and 650.5 s).

## 15. D7 proposals, granted

Each clause below is kept as plain docstring prose outside its body, claimed by
no row. The coordinator granted all thirteen on 2026-11-29 (ruling 3), and the
fix range rewords each script's prose from "pending the coordinator's ruling"
to "granted by the coordinator".

| Interface | Clause | Why it is proposed | Ruling |
|---|---|---|---|
| IF-040 | the named steps run "concurrently" | scheduling; no consumer of the exit code observes it | granted (coordinator, 2026-11-29) |
| IF-144 | a finding names its location unless population-level | LLR-516's rationale leaves the location part of the protocol to review; each checker's own row states what its findings name | granted (coordinator, 2026-11-29) |
| IF-068 | `model` is the tier used "when managed routing is off" | which selection mechanism consults the dial; the managed-on side has no test, and the dial's own resolution is LLR-495's | granted (coordinator, 2026-11-29) |
| IF-068 | "a declared worker-count dial is ignored" | a retired key nothing reads | granted (coordinator, 2026-11-29) |
| IF-036 | each upstream is fetched "with a timeout" | the plan's own example of a docstring exception | granted (coordinator, 2026-11-29) |
| IF-169 | the payload's reason "naming the dial and the value it read" | the reason's wording, which is not uniform (an override's names the override, a parse failure's the failure); the agent tool acts on the decision | granted (coordinator, 2026-11-29) |
| IF-188 | the readability report holds no copy of the two constants | a design note no consumer observes | granted (coordinator, 2026-11-29) |
| IF-199 | "The function is pure" | the plan's own sample (IF-089) proposes purity as a D7 candidate | granted (coordinator, 2026-11-29) |
| IF-017 | "nothing is written" | the plan's own example: "writes nothing" where nothing could be written | granted (coordinator, 2026-11-29) |
| IF-012 | the check names "the first twenty" stale files | the plan's own example: how many names an error prints | granted (coordinator, 2026-11-29) |
| IF-018 | the hygiene item says "why that number could not be read" | an error path's wording no consumer acts on | granted (coordinator, 2026-11-29) |
| IF-088 | the items are "sorted" | the order of the banner's cards; the banner counts them | granted (coordinator, 2026-11-29) |
| IF-035 | "only that shape is parsed" | a limit no consumer relies on beyond the shape the form states | granted (coordinator, 2026-11-29) |

## 16. Undriven clauses in touched rows, for the coordinator

A sitting reads each touched row whole. Each clause below was in the row
before slice 2 and has no test its case names that drives it (the read-only
passes' tables, each checked against the tests). Each was brought here to be
cut or tested; none is left silent. The coordinator ruled on 2026-11-29
(ruling 4): each proposal stands (LLR-016 tested, not cut; LLR-047's
platform branches driven by simulating the platform; LLR-026 driven with
injected clocks or fakes, the retired read cut). The last column gives what
the fix range did. Every test named there is new unless it says otherwise,
is tagged with the row's case, and is shown red first in section 19.3. Each cut
is in section 11. A clause found false of the code was brought back to the
coordinator unchanged (section 19.4).

| Row | Clause | Proposal | Outcome (fix range) |
|---|---|---|---|
| LLR-247 | the marker is set "outside interactive mode" | test | driven: `tests/test_loop_provenance.py::test_the_loops_main_entry_marks_its_process_only_outside_interactive_mode` (an interactive run sets no marker; the non-interactive run does) |
| LLR-014 | a warn-level budget regressed beyond tolerance | test | driven: `tests/test_check_perf.py::test_a_warn_level_regression_beyond_tolerance_warns_and_does_not_fail` |
| LLR-014 | the FAIL summary line; the summary's in-tier count | test | driven: `tests/test_check_perf.py::test_a_failing_run_closes_on_a_fail_summary_counting_only_in_tier_budgets` |
| LLR-014 | "the baseline update is the reviewed acceptance path for an intended regression" | cut | cut (CLARITY: a statement of purpose) |
| LLR-016 | the detector runs "at the declared gate" | test the declared step (ruling) | false of the code, brought back (19.4); **ruled: cut** (MEANING, section 11; section 17, item 10) |
| LLR-098 | the report's paths normalized | test | driven: `tests/test_check_coverage.py::test_report_keys_with_backslashes_or_a_leading_dot_match_the_census` |
| LLR-146 | "Presence only, never truth: re-derivation is rung 2, deliberately not built" | cut | cut, then **ruled: the obligation restored** without the rung-2 framing, "It reads a figure's provenance by its presence alone and runs no command a marker records.", driven by `tests/test_check_figures.py::test_a_figures_recorded_command_is_never_run` (CLARITY, section 11) |
| LLR-493 | a commit message's leak location | test | driven for an outgoing range: `tests/test_check_privacy.py::test_a_leak_in_an_outgoing_commit_message_names_that_commit`; for a commit message file, **ruled: stated** ("the line of a commit message file", A-T), driven by `tests/test_check_privacy.py::test_a_leak_in_a_commit_message_file_is_located_at_its_message_line`, now tagged |
| LLR-031 | a gate declaration outside the policies table beside a legacy one | test | driven: `tests/test_process_config.py::test_a_misplaced_gate_reads_on_whatever_the_legacy_gate_file_says` (the parse reads gate on and no hook answers gate off; the hook answers the mixed declaration, 19.4) |
| LLR-031 | a direct reviewer declaration beside a copy | test | driven: `tests/test_process_config.py::test_a_reviewer_copy_elsewhere_requires_the_reviewer_over_a_direct_opt_down` |
| LLR-031 | "an unreadable declaration requires the reviewer" | test | driven: `tests/test_process_config.py::test_an_unreadable_policy_file_requires_the_reviewer_over_a_legacy_opt_down` |
| LLR-031 | the legacy record "only when that key is absent" | test | driven: `tests/test_process_config.py::test_the_legacy_review_record_answers_only_when_the_key_is_absent` |
| LLR-031 | the mixed answer's token | test | driven: `tests/test_process_config.py::test_a_mixed_declaration_answers_the_one_mixed_token` |
| LLR-022 | a missing copy's warning line names it | test | driven: `tests/test_check_vendored.py::test_a_missing_copy_is_named_on_its_warning_line` |
| LLR-077 | the nearest heading "where there is one" | test | driven: `tests/test_trajectory.py::test_specref_anchor_with_no_similar_heading_gets_no_suggestion` (the other side by `test_specref_anchor_report_names_the_nearest_heading`, already tagged) |
| LLR-256 | "A measure cannot join until it can name the part it worsened." | test the refusal | driven: `tests/test_check_readability.py::test_a_measure_that_cannot_name_the_part_it_worsened_cannot_join_the_report` (the refusal is a raised error) |
| LLR-257 | the history walk's construction; the shared reader; this repository's cut; a rewrite keeping the start | cut | cut, each CLARITY: how the code finds its commits, which reader it shares, a fact about this repository, and a rewrite "read as the history it now is", which states nothing beyond reading the history there is |
| LLR-257 | copies read against every parent | test | driven: `tests/test_check_test_first.py::test_a_merge_is_read_against_each_parent_and_dates_nothing_a_branch_dated` |
| LLR-257 | a new pair with no act | test | driven: `tests/test_check_test_first.py::test_a_record_change_adding_a_new_pair_with_no_act_is_a_gap` |
| LLR-257 | a malformed parent ledger | test | driven: `tests/test_check_test_first.py::test_a_commit_whose_parents_ledger_is_malformed_is_a_gap` |
| LLR-257 | a declaring line landing on a side branch | test | driven: `tests/test_check_test_first.py::test_a_declaring_line_added_on_a_side_branch_lands_at_its_merge` |
| LLR-242 | the joint class's shared need and the classifier's class, at the gate | test at the gate | driven: `tests/test_assumption_gate.py::test_only_a_sibling_sharing_a_need_exempts_a_requirement_at_the_gate` |
| LLR-261 | "which is downward-only by convention" | cut | cut (CLARITY: a convention) |
| LLR-320 | a workstation tool queried only once found present | test | **ruled: narrowed** to the PowerShell form, driven by `tests/test_run_devsetup.py::test_without_git_the_check_reports_it_missing_and_the_run_reaches_its_menu` (existing, tagged, and stated by TC-343); the POSIX form's report of an absent tool by `tests/test_run_devsetup.py::test_without_git_the_posix_check_for_run_reports_it_and_keeps_its_result` (MEANING, section 11; section 17, item 12) |
| LLR-320 | a handed interpreter below the floor exits 1 | test | driven, both forms: `tests/test_run_devsetup.py::test_the_check_for_run_refuses_a_handed_interpreter_below_the_floor` |
| LLR-039 | "which YAML reads as scalars" | cut | cut (CLARITY: a fact about YAML) |
| LLR-039 | the body the row's prose | test | driven: `tests/test_gen_okf.py::test_each_bundle_files_body_is_its_rows_prose` |
| LLR-039 | inline links stripped | test | driven: `tests/test_gen_okf.py::test_a_guides_summary_and_title_strip_inline_links` |
| LLR-118 | the blocks' order inside the acceptance band | test | driven: `tests/test_gen_open_items_render.py::test_the_operator_page_renders_its_blocks_in_the_stated_order` |
| LLR-118 | the notice "preceded by" the briefs | test | driven: `tests/test_gen_open_items_render.py::test_the_integrity_notice_comes_before_the_briefs` |
| LLR-118 | the SR cards compared with the acceptance model | test | driven: `tests/test_gen_open_items_render.py::test_the_pages_sr_cards_are_the_acceptance_models_owing_rows` |
| LLR-258 | "as well as its colour" | test | driven: `tests/test_traj_views.py::test_a_falsified_assumption_keeps_its_colour_beside_its_label` |
| LLR-124 | "read by the person (EXT-006) across B-09" | cut | cut (CLARITY: whom the snapshot serves) |
| LLR-124 | "a work branch never commits the artifact" | test | unenforced, brought back (19.4); **ruled: cut** (MEANING, section 11; section 17, item 11) |
| LLR-279 | the copy is "write-once" | test | driven: `tests/test_skill_materialization.py::test_the_agent_layer_copy_is_write_once` |
| LLR-279 | "so the scaffold copy and the inventory read one statement" | cut | cut (CLARITY: a purpose) |
| LLR-047 | the Windows prepended directory | test, simulating the platform | driven: `tests/test_run_menu.py::test_on_windows_a_launch_puts_the_interpreters_own_directory_first` |
| LLR-047 | the POSIX directory per launch (and its shims) | test, simulating the platform | driven: `tests/test_run_menu.py::test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first` |
| LLR-047 | the Windows working-directory search | cut unless a guard | cut (CLARITY: a fact about the Windows command processor and a limit of the guarantee; no kit code guards it) |
| LLR-047 | a Windows line declaring python | test | not a behaviour of any code, brought back (19.4); **ruled: cut** (CLARITY, section 11) |
| LLR-047 | the launchers' virtual-environment candidates | test | driven: `tests/test_run_devsetup.py::test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search`, over the three launchers and their kit templates (the POSIX launchers run through Git's shell on this machine and branch on no platform) |
| LLR-047 | changing to the repository root | test | driven: `tests/test_run_devsetup.py::test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root`, over the same six |
| LLR-026 | "the default for both provider tools" | test | driven: `tests/test_session_stdin.py::test_both_provider_tools_default_templates_deliver_the_prompt_on_stdin` |
| LLR-026 | "written from a background thread" | test, with fakes | driven: `tests/test_session_stdin.py::test_the_prompt_is_written_from_a_background_thread_then_stdin_closes` |
| LLR-026 | the dispatcher's sessions | test | driven: `tests/test_session_keep.py::test_the_dispatchers_keep_warm_session_takes_its_prompt_on_stdin` and `tests/test_session_stdin.py::test_the_dispatcher_launches_each_worker_with_stdin_closed` |
| LLR-026 | the retired status-file read | cut (ruling) | cut (MEANING: it removes the obligation that no session resumes from the former status file) |
| LLR-026 | an interruption during the launch | test, with fakes | driven: `tests/test_session_stdin.py::test_an_interruption_ends_the_tree_only_once_the_session_is_supervised` |
| LLR-026 | a wall deadline ending the session's process tree | test, on a virtual clock | driven: `tests/test_session_stdin.py::test_a_deadline_ends_the_sessions_group_or_job_on_a_virtual_clock` (wall and idle, each platform simulated) |
| LLR-026 | the 10 s bound | test, on a virtual clock | driven: `tests/test_session_stdin.py::test_the_kill_waits_out_a_survivor_for_ten_seconds_then_raises_naming_it`; no clause needed real timing |

## 17. Found, not fixed

1. **Stale body clauses dropped (X).** Ten clauses were false of the code and
   are dropped rather than given to a row: IF-134's "on stderr" (the floor's
   step lines are the harness's report on standard output); IF-004's "the
   measured number" (the reason names the budget or baseline, not the measured
   value); IF-008's "per-tier totals" (one dangling count); IF-028's "a module
   that cannot be read ... is recorded as a parse error" (it is dropped, or ends
   the strict walk); IF-031's "or module path" (a reference must be a
   requirement or design-row id); IF-005's "or the scanned range" (a leak is
   located at its commit); IF-074's baseline revision on every section;
   IF-018's and IF-034's "no section for it" (three sections say they have
   none); IF-011's pending projection spliced into the status page.
2. **Five accepted rows corrected to the code** (MEANING, section 11): LLR-006
   (an absent tool fails its step, not `SKIP(missing)`), LLR-012 (the staleness
   mode's hint, not generated-document freshness), LLR-014 (no stack-profile
   gate for the budget step), LLR-146 (only the revision is held wordful) and
   LLR-121 (a kit that is not a git checkout is stamped unknown).
   SR-006's text said `SKIP(missing)` while its acceptance criteria said what
   the code does. **Ruling 5:** SR-006 amended to agree (section 11).
3. **LLR-038's "the untraced count is printed on every run"** (not touched): the
   reference check prints the count only when there is one. **Ruling 7:** no
   change in this slice.
4. **Group 1's commit broke two tests** that pinned the stack profile's body
   prose (section 5.2); they are re-pinned to the form in group 4's commit, so
   group 1's to group 3's commits (`c1efa2fb8`, `12c783d67`, `f71f8fd3c`) carry
   them red. **Ruling 6:** no squash; this item records them.
5. **`tests/test_migrate_vocabulary_record.py`** carries an unused import
   (`pytest`, F401) on trunk; the strict lint reports it. Not this slice's.
   **Ruling 7:** no change in this slice.
6. **The IF-037 cell** carried a behaviour its body did not (the privacy keys
   outside the policies table); it is a clause of IF-037's table, M in LLR-031.
7. **The regeneration command rewrites every stale cell**, not a slice's: the
   slice wrote its cells through the same writer for its interfaces alone (the
   command would have rewritten the other 163 stale cells too, the later
   slices' and the out-of-scope interfaces', IF-312's among them, which is
   `Accepted`). A scoped form of the command (interfaces named, or a
   component) would serve slices 3 and 4; it is not built here. **Ruling 7:**
   no change; slices 3 and 4 write their cells through the writer for their
   own interfaces, as this slice did.
8. **The RESYNC entry check refuses the slice** (exit 1, 36 shipped paths). The
   plan (section 8) gives WI-1025 two entries, slice 1's and slice 5's, and the
   brief owes one only for a change an adopter sees. The slice changes no
   behaviour an adopter sees: each changed shipped Python module's syntax tree,
   docstrings removed, is identical at the base and the tip; the two hooks and
   the dev-setup template differ only in comment lines; the other three are
   directory READMEs. (Twenty-five of the scripts build their help text from
   their docstring, so an adopter's `--help` prints the shorter body and the
   behaviour sentences no longer; that is text a person reads, not a form a
   tool parses.) The check counts shipped paths,
   not behaviour, so it cannot pass without an entry. For the coordinator: add
   an entry at the merge, or rule the check's refusal accepted for slices 2 to
   4. Should an entry be wanted, the builder proposes: "The kit's checks',
   generators' and run menu's contract bodies are their forms [since
   `f8b91907a`]": *What changed.* The `Contract IF-###:` bodies in the kit's
   check, generator, run-menu, session and guard scripts, its two hooks, its
   dev-setup template and three READMEs now state each interface's form alone;
   the behaviour they described is stated in the kit's design rows. *What to
   do.* Nothing: no exit code, output or command line changed; a project that
   copied a kit body into its own registry's cell regenerates the cell (slice
   1's entry, step 1). The builder did not write it, since the plan and the
   brief owe none. **Ruling 1:** the entry is added, anchored at `f8b91907a`,
   from this draft, saying also that the behaviour is stated in the design
   rows and the interface reference, and, as round 2 corrected it, that the
   contract paragraphs in the twenty-five scripts' docstring-built `--help` now
   state forms alone while the help prose around them is unchanged;
   `scripts/check_resync.py --root .` passes (sections 19.5 and 19.7).
9. **Group 6's commit broke one test** that pins a source line number
   (section 14, the closing run). `fa41639dd` carries it red; the closing
   commit re-pins it. Builder rule 5's importer search cannot find such a
   test: it reads every kit script by walking the directory. **Ruling 6:** no
   squash; this item records it.
10. **No gate runs the stub detector**; a project that wants it adds its own
    step. LLR-016's "at the declared gate" is cut (the coordinator's ruling on
    section 19.4, item 1).
11. **Nothing enforces that a work branch never commits the status block**: the
    freshness steps skip on a claimed work branch, the staged-divergence step
    has no branch logic, the status writer checks no branch and the merge slot
    admits generated paths; the landing's regeneration overwrites what a branch
    committed. LLR-124's sentence is cut (item 2).
12. **The POSIX dev-setup form reads git's hooks-path setting without finding
    git first** (harmless: the error is discarded inside a test). LLR-320 is
    narrowed to the PowerShell form for that clause (item 3).
13. **A misplaced privacy gate key beside a legacy gate record** reads gate on
    in the parse, and every hook answers the mixed declaration, never gate off.
    No change (item 9).

## 18. The sitting's size

Re-measured after rulings 4 and 5 and round 1. 37 accepted rows are owed (36
design rows and SR-006), with 35 cases. Their text now comes to about 99K
characters, up from 94K before the fix range: the cases grew with the clauses
their new tests drive, and the cuts shrank some rows. By the plan's measure
(about 7K a row and 2K a migrated interface) that is about 410K. **Ruling 8:**
two sittings, by component, as proposed:

- (a) CMP-007's checks, groups 1 to 4, with SR-006 beside LLR-006: 20 rows (19
  design rows and SR-006) and 48 interfaces, about 235K;
- (b) CMP-009's generators, the run menu and the `external:` rows, groups 5 to
  7: 17 rows and 27 interfaces, about 175K. LLR-047 sits in (b) with the
  bodies it constrains.

The heaviest rows are still LLR-257 (4,652) and LLR-047 (2,871). The clauses
brought back in section 19.4 should be ruled before the sitting, since a
sitting that reads those rows whole would return them otherwise.
<!-- fig: derived="7K x 20 + 2K x 48 and 7K x 17 + 2K x 27, per the plan's section 4 measure; the row, requirement and case text from stats.py and the requirement registry at the fix range's tip" -->

## 19. The coordinator's rulings and round 1 (2026-11-29)

The coordinator ruled on this record's open items. Round 1 of the review, over
`f8b91907a..6aace6fbb`, returned five minor findings, and the coordinator
adopted all five. The fix range applies both. It is the commits after
`6aace6fbb`, up to and including the one that carries this section. Each
change is text, tests or docstrings only. No status moved, no id was minted
and no snapshot was taken.

### 19.1 The rulings

| # | Ruling | Applied |
|---|---|---|
| 1 | a RESYNC entry, anchored at `f8b91907a`, from section 17 item 8's draft, saying that the twenty-five scripts whose `--help` is built from the docstring now print the form alone (round 2 corrected this to the contract paragraphs of that help text, 19.6), and that the behaviour is stated in the design rows and the interface reference | the entry "The kit's checks', generators' and run menu's contract bodies are their forms [since f8b91907a]" is added to the kit's RESYNC pack; the RESYNC check passes (19.5) |
| 2 | D8 stands: no Deliverable, spec move or log fragment until slice 5 | none made; the record's head says so |
| 3 | the thirteen D7 proposals granted | section 15 marks each row; the eleven docstring and comment passages holding them are reworded from "pending the coordinator's ruling" to "granted by the coordinator" |
| 4 | section 16's proposals stand: LLR-016 tested, not cut; LLR-047's platform branches driven by simulating the platform; LLR-026 driven with injected clocks or fakes, the retired read cut; each cut marked in section 11; each new test red first and named by a case that states its clause; a clause false of the code brought back | section 16's last column: 37 clauses driven (40 new tests, one existing test), 12 cuts (10 CLARITY, 2 MEANING) and 6 brought back (19.4) |
| 5 | SR-006 amended so that its missing-tool clause reads as the code and its acceptance criteria do | sections 11 and 13 |
| 6 | no squash of group 1's and group 6's red commits | section 17, items 4 and 9 |
| 7 | no change in this slice to LLR-038's count line, the scoped regeneration command or the unused import | section 17, items 3, 5 and 7 |
| 8 | two sittings, re-measured | section 18 |

### 19.2 Round 1's findings

| # | Finding | Fix |
|---|---|---|
| 1 | IF-036's body kept the comparison rule (content digest; a text file's line endings made canonical first; a binary file's bytes exact), which decides what counts as drift | the body keeps the manifest grammar and the fetch over HTTPS from the base and its path; the rule moves into LLR-022 in contract voice, A-T: the text side and the binary side are each driven by tests already in the case's module (`test_the_same_content_matches_across_line_endings`, `test_genuinely_different_content_still_differs`, `test_a_binary_vendored_file_is_hashed_exactly`, `test_a_no_nul_binary_is_not_normalized`); TC-022 states it; the cell is regenerated; group 3's IF-036 table (section 4.1) is corrected |
| 2 | `test_an_unfetchable_copy_is_named_on_its_skip_line` connected to a local port with a one-second timeout | replaced by `test_an_unfetchable_copy_is_named_on_its_skip_line_giving_the_reason`: the fetch failure is injected in process, so no socket opens and no timeout runs |
| 3 | LLR-022's "skip line giving the reason" was undriven | the replacement test asserts the whole skip line with the injected failure's reason; TC-022 states it; red first: "the skip line drops the reason the fetch gave" (19.3) |
| 4 | IF-088's form said each card is "spine or pause", though the operator cards exclude every pause item | the form states the cards' kind as spine alone; the cell is regenerated; group 6's IF-088 entry (section 7.1) is corrected |
| 5 | IF-254's "exits 1 with a STALE line naming the path" was recorded E to LLR-025's "a drifted index is detectable", which states no reporting obligation | LLR-281, the row constraining IF-254, gains "a stale index fails the check with exit 1 on a line naming the index's path, and a current one passes with exit 0", driven by `tests/test_skills_index.py::test_a_stale_index_fails_the_check_naming_its_path_and_a_fresh_one_passes` (new, red first against two breakages); TC-291 states it; group 6's disposition (section 7.1) is corrected to A-N |

### 19.3 The new tests, red first

As in sections 2.3 to 8.3: each new test passed against the tree, then failed
against a one-line breakage of the code it drives (one byte-exact replace, the
module's bytecode cleared, one test by node id, the source restored in the
same process). Read-only sub-passes, briefed by this builder, wrote section
16's tests and their breakages, five areas at once. This builder checked each
test against its clause, each tag against the case, and each breakage's
result before the commit. The last table is this builder's own: round 1's
fixes, and one breakage of the provider templates the session area could not
make.

**LLR-247, LLR-014, LLR-098, LLR-493 and LLR-077 (the harness, the budget, coverage and privacy checks, the SpecRef anchor)**: 7 breakages, each `1 failed`.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the loop's main entry marks its process in interactive mode too | `test_the_loops_main_entry_marks_its_process_only_outside_interactive_mode` | `AssertionError: (['--interactive'], ['20261129T181406Z-fcc500'])` | 1 failed in 0.41s |
| a regression beyond tolerance fails whatever the row's level | `test_a_warn_level_regression_beyond_tolerance_warns_and_does_not_fail` | `AssertionError: ['check_perf: FAIL - PB-001 Metric PB-001: regressed vs baseline 500MiB', 'check_perf: FAIL - 1 in-tier budget(s): 1 fail, 0 warn, 0 s` | 1 failed in 0.28s |
| the summary counts every budget row, out-of-tier ones included | `test_a_failing_run_closes_on_a_fail_summary_counting_only_in_tier_budgets` | `AssertionError: ['check_perf: FAIL - PB-001 Metric PB-001: exceeds budget 500MiB', 'check_perf: WARN - PB-002 Metric PB-002: exceeds b...fail, 1 warn,` | 1 failed in 0.25s |
| the coverage report's file keys are kept unnormalized | `test_report_keys_with_backslashes_or_a_leading_dot_match_the_census` | `AssertionError: assert [('project-tr...e, 'MISSING')] == [('project-tr..., 60.0, 'OK')]` | 1 failed in 0.29s |
| a commit-message file's leak no longer names its message line | `test_a_leak_in_a_commit_message_file_is_located_at_its_message_line` | `AssertionError: ['commit message', 'commit message']` | 1 failed in 0.25s |
| a range's commit-message leak no longer names its commit | `test_a_leak_in_an_outgoing_commit_message_names_that_commit` | `AssertionError: ['(uncommitted)', '(uncommitted)']` | 1 failed in 1.47s |
| the nearest-heading search has no similarity cutoff, so every dangling anchor gets a suggestion | `test_specref_anchor_with_no_similar_heading_gets_no_suggestion` | `AssertionError: WI-001: SpecRef 'docs/specs/effort.md#quarterly-budget-xyz' names no such heading in docs/specs/effort.md (did you mean #rollout-plan?` | 1 failed in 0.27s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the fix range's commit" -->

**LLR-031, LLR-256, LLR-257, LLR-242 and LLR-320 (the policy parse, the readability report, the test-first order, the assumption gate, dev-setup)**: 18 breakages, each `1 failed`.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a privacy gate held outside [policies] reads off instead of on | `test_a_misplaced_gate_reads_on_whatever_the_legacy_gate_file_says[copy-false]` | `AssertionError: assert False is True` | 1 failed in 0.44s |
| a direct [policies] declaration wins over a privacy copy the parse holds elsewhere | `test_a_reviewer_copy_elsewhere_requires_the_reviewer_over_a_direct_opt_down[copy-opts-down-copy-under-checks]` | `AssertionError: assert 'warn-unwired' == 'require'` | 1 failed in 0.33s |
| an unreadable policy file falls through to the legacy review record | `test_an_unreadable_policy_file_requires_the_reviewer_over_a_legacy_opt_down[malformed]` | `AssertionError: malformed` | 1 failed in 0.32s |
| a direct privacy_review other than the opt-down lets the legacy record answer | `test_the_legacy_review_record_answers_only_when_the_key_is_absent[declared-require]` | `AssertionError: assert 'warn-unwired' == 'require'` | 1 failed in 0.32s |
| the hook answer's mixed token is misspelt | `test_a_mixed_declaration_answers_the_one_mixed_token[direct-false-legacy-true]` | `AssertionError: assert 'refuse=mixd' == 'refuse=mixed'` | 1 failed in 0.33s |
| the hook answer never answers mixed | `test_a_mixed_declaration_answers_the_one_mixed_token[direct-true-legacy-false]` | `AssertionError: assert 'privacy=on review=require' == 'refuse=mixed'` | 1 failed in 0.35s |
| a worsening that names no part is printed instead of refused | `test_a_measure_that_cannot_name_the_part_it_worsened_cannot_join_the_report[empty-part]` | `Failed: DID NOT RAISE ValueError` | 1 failed in 1.74s |
| a commit's copies are read against its first parent only | `test_a_merge_is_read_against_each_parent_and_dates_nothing_a_branch_dated` | `AssertionError: ['b973f0a31b89aa73c1a5b9bd5a2c8059568b2430', '104dc19f5550b40b1b97b34b6644ab997e9359a8']` | 1 failed in 7.62s |
| a new pair is not counted toward a gap | `test_a_record_change_adding_a_new_pair_with_no_act_is_a_gap` | `AssertionError: []` | 1 failed in 4.57s |
| a commit whose own ledger reads is an act although its parent's is malformed | `test_a_commit_whose_parents_ledger_is_malformed_is_a_gap` | `AssertionError: []` | 1 failed in 6.20s |
| the landing walk follows side branches, not the first-parent line | `test_a_declaring_line_added_on_a_side_branch_lands_at_its_merge` | `AssertionError: assert '2004d0a83bdb...e7a2378eeca8a' == 'fdbe7e0cb058...57799534fd3b0'` | 1 failed in 4.64s |
| the gate takes any Delivered-With entry as joint, not the classifier's class | `test_only_a_sibling_sharing_a_need_exempts_a_requirement_at_the_gate` | `AssertionError: assert 0 == 1` | 1 failed in 0.30s |
| the classifier takes a sibling sharing no need as joint | `test_only_a_sibling_sharing_a_need_exempts_a_requirement_at_the_gate` | `AssertionError: assert 0 == 1` | 1 failed in 0.35s |
| the PowerShell form queries git before it is found present | `test_without_git_the_check_reports_it_missing_and_the_run_reaches_its_menu` | `AssertionError: dev-setup - profile=all tier=run` | 1 failed in 6.27s |
| the POSIX form queries git's version before it is found present | `test_without_git_the_posix_check_for_run_reports_it_and_keeps_its_result` | `AssertionError: dev-setup — profile=all tier=run` | 1 failed in 6.19s |
| the POSIX form reports an absent git as present | `test_without_git_the_posix_check_for_run_reports_it_and_keeps_its_result` | `AssertionError: dev-setup — profile=all tier=run` | 1 failed in 7.50s |
| the POSIX form takes a handed interpreter without checking the floor | `test_the_check_for_run_refuses_a_handed_interpreter_below_the_floor[sh]` | `AssertionError: dev-setup — profile=all tier=run` | 1 failed in 5.94s |
| the PowerShell form takes a handed interpreter without checking the floor | `test_the_check_for_run_refuses_a_handed_interpreter_below_the_floor[ps1]` | `AssertionError: dev-setup - profile=all tier=run` | 1 failed in 5.86s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the fix range's commit" -->

**LLR-039, LLR-118, LLR-258 and LLR-279 (the bundle, the operator page, the assumption view, the skill copy)**: 7 breakages, each `1 failed`.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| LLR-039 (a): an SR file's body drops the row's Requirement prose | `test_each_bundle_files_body_is_its_rows_prose` | `AssertionError: ('system-requirements/SR-001.md', ['The kit shall export the records a reviewer selects.'], '` | 1 failed in 0.34s |
| LLR-039 (b): the guide summary keeps inline links and images (inline strip made a no-op) | `test_a_guides_summary_and_title_strip_inline_links` | `AssertionError: ---` | 1 failed in 0.29s |
| LLR-118 (a): the audit list renders before the SR chains, needs and assumptions | `test_the_operator_page_renders_its_blocks_in_the_stated_order` | `AssertionError: [(7862, 'decision brief'), (8916, 'SR chain'), (10354, 'needs and stakeholders'), (11284, 'assumptions and surrogates'), (8543, 'audit` | 1 failed in 0.45s |
| LLR-118 (b): the integrity notice renders after the brief cards | `test_the_integrity_notice_comes_before_the_briefs` | `AssertionError: </p><article class="card" id="OI-5"><h3><span class="rid">OI-5</span><span>OI-5 title</span></h3><div class="field"><span class="k">On` | 1 failed in 0.34s |
| LLR-118 (c): the page re-derives the owing set (first acceptances only), dropping the model's drifted SR | `test_the_pages_sr_cards_are_the_acceptance_models_owing_rows` | `AssertionError: assert {'SR-002'} == {'SR-001', 'SR-002'}` | 1 failed in 0.92s |
| LLR-258: the FALSIFIED label renders without the coloured flag class (words kept, colour lost) | `test_a_falsified_assumption_keeps_its_colour_beside_its_label` | `assert '<strong class="da-flag">FALSIFIED</strong>' in 'DA-002</strong> <strong>FALSIFIED</strong> The operator reads every verdict. <span class="da-f` | 1 failed in 0.38s |
| LLR-279: the agent layer's skill copy always overwrites (force passed as True) | `test_the_agent_layer_copy_is_write_once` | `AssertionError: ['.claude/skills/two/references/extra.md', '.claude/skills/two/SKILL.md', '.claude/settings.json.example']` | 1 failed in 0.31s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the fix range's commit" -->

**LLR-047 (the run menu's launch and the run launchers, each platform simulated in process)**: 20 breakages, each `1 failed`.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| Windows prepends the interpreter directory's parent instead of its own directory | `test_on_windows_a_launch_puts_the_interpreters_own_directory_first` | `AssertionError: ['<venv>', '<tmp>\\brkD0\\test_on_windows_a_launch_puts_0\\rest']` | 1 failed in 0.28s |
| Windows takes the POSIX shim branch (platform test misreads nt) | `test_on_windows_a_launch_puts_the_interpreters_own_directory_first` | `AssertionError: ['<tmp>\\brkD1\\test_on_windows_a_launch_puts_0\\tmp\\run-menu-fl4q1vtx', '<tmp>\\brkD1\\test_on_windows_a_launch_pu` | 1 failed in 0.27s |
| the interpreter directory is appended last on PATH instead of first | `test_on_windows_a_launch_puts_the_interpreters_own_directory_first` | `AssertionError: ['<tmp>\\brkD2\\test_on_windows_a_launch_puts_0\\rest', '<venv-scripts>']` | 1 failed in 0.27s |
| POSIX shims exec a bare python3 instead of the interpreter's exact path | `test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first` | `AssertionError: exec python3 "$@"` | 1 failed in 0.30s |
| POSIX writes no python3 shim (bare python3 not made exact) | `test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first` | `AssertionError: {'python': (False, 493, '#!/bin/sh` | 1 failed in 0.29s |
| POSIX shims are written without execute permission | `test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first` | `AssertionError: (False, '0o644')` | 1 failed in 0.28s |
| POSIX construction is a symlink to the interpreter rather than a shim | `test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first` | `AssertionError: (True, '0o755')` | 1 failed in 0.28s |
| POSIX shims go in one fixed directory, never fresh per launch nor removed | `test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first` | `AssertionError: ['<tmp>\\brkD7\\test_on_posix_each_launch_puts0\\tmp', '<tmp>\\brkD7\\test_on_posix_each_launch_puts0\\tmp']` | 1 failed in 0.27s |
| live run.sh probes its venv candidates after the ordinary search | `test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search[run.sh-live]` | `AssertionError: ('<python>', 'MENU-UNDER <python>` | 1 failed in 0.98s |
| live run.sh (reached through run.command) probes its venv candidates last | `test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search[run.command-live]` | `AssertionError: ('<python>', 'MENU-UNDER <python>` | 1 failed in 0.88s |
| live run.cmd probes its venv candidate after the ordinary search | `test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search[run.cmd-live]` | `AssertionError: ('<python>', 'MENU-UNDER <python>` | 1 failed in 0.67s |
| template run.sh probes its venv candidates after the ordinary search | `test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search[run.sh-template]` | `AssertionError: ('<python>', 'MENU-UNDER <python>` | 1 failed in 0.69s |
| template run.sh (reached through run.command) probes its venv candidates last | `test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search[run.command-template]` | `AssertionError: ('<python>', 'MENU-UNDER <python>` | 1 failed in 0.81s |
| template run.cmd probes its venv candidate after the ordinary search | `test_a_run_launcher_takes_the_repository_venv_before_its_ordinary_search[run.cmd-template]` | `AssertionError: ('<python>', 'MENU-UNDER <python>` | 1 failed in 0.60s |
| live run.sh no longer changes to its own directory | `test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root[run.sh-live]` | `AssertionError: sh: scripts/dev-setup.sh: No such file or directory` | 1 failed in 0.70s |
| live run.command no longer changes to its own directory | `test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root[run.command-live]` | `AssertionError: <tmp>/brkD15/test_a_bare_run_started_elsewh0/repo/run.command: line 8: <tmp>/brkD15/test_a_bare_run_started_elsewh0/else` | 1 failed in 0.37s |
| live run.cmd no longer changes to its own directory | `test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root[run.cmd-live]` | `AssertionError: Windows PowerShell 5.1` | 1 failed in 0.65s |
| template run.sh no longer changes to its own directory | `test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root[run.sh-template]` | `AssertionError: sh: scripts/dev-setup.sh: No such file or directory` | 1 failed in 0.63s |
| template run.command no longer changes to its own directory | `test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root[run.command-template]` | `AssertionError: <tmp>/brkD18/test_a_bare_run_started_elsewh0/repo/run.command: line 10: <tmp>/brkD18/test_a_bare_run_started_elsewh0/els` | 1 failed in 0.37s |
| template run.cmd no longer changes to its own directory | `test_a_bare_run_started_elsewhere_checks_and_opens_its_menu_at_the_root[run.cmd-template]` | `AssertionError: Windows PowerShell 5.1` | 1 failed in 0.66s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the fix range's commit" -->

**LLR-026 (the headless session, on fakes and a virtual clock)**: 15 breakages, each `1 failed`.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a template with no prompt slot no longer routes the prompt to stdin | `test_both_provider_tools_default_templates_deliver_the_prompt_on_stdin` | `AssertionError: claude` | 1 failed in 0.66s |
| the prompt is written inline on the caller's thread, not a feeder thread | `test_the_prompt_is_written_from_a_background_thread_then_stdin_closes` | `AssertionError: fed on the caller` | 1 failed in 0.66s |
| the feeder leaves stdin open after the prompt (flush, no close) | `test_the_prompt_is_written_from_a_background_thread_then_stdin_closes` | `AssertionError: assert [('write', 'THE-PROMPT')] == [('write', 'T...close', None)]` | 1 failed in 1.67s |
| the session service's launch drops the stdin prompt (keep-warm ping) | `test_the_dispatchers_keep_warm_session_takes_its_prompt_on_stdin[no-slot]` | `assert -3 == -1` | 1 failed in 0.87s |
| a session with no stdin prompt gets an open stdin pipe, not DEVNULL | `test_the_dispatchers_keep_warm_session_takes_its_prompt_on_stdin[prompt-slot]` | `assert -1 == -3` | 1 failed in 1.95s |
| the dispatcher's worker launch inherits stdin instead of closing it | `test_the_dispatcher_launches_each_worker_with_stdin_closed` | `AssertionError: assert [(['worker', ...aunches_e0'})] == [(['worker', ...'stdin': -3})]` | 1 failed in 0.60s |
| an interruption during the launch is routed to the tree kill | `test_an_interruption_ends_the_tree_only_once_the_session_is_supervised[during-the-launch]` | `assert [None] == []` | 1 failed in 0.67s |
| an interruption under supervision no longer ends the tree | `test_an_interruption_ends_the_tree_only_once_the_session_is_supervised[under-supervision]` | `assert [] == [<test_sessio...0232781FF710>]` | 1 failed in 0.71s |
| the POSIX kill signals the direct child only, not its process group | `test_a_deadline_ends_the_sessions_group_or_job_on_a_virtual_clock[wall-posix]` | `OSError: 10.0s after the kill: a process still in the session's process group 4242` | 1 failed in 0.58s |
| the Windows kill never terminates the session's job | `test_a_deadline_ends_the_sessions_group_or_job_on_a_virtual_clock[wall-nt]` | `OSError: session child 4242 still running 10.0s after the kill` | 1 failed in 0.77s |
| the POSIX kill signals a group other than the session's | `test_a_deadline_ends_the_sessions_group_or_job_on_a_virtual_clock[idle-posix]` | `OSError: session child 4242 still running 10.0s after the kill` | 1 failed in 0.66s |
| a deadline no longer ends the tree (the finally's kill skipped) | `test_a_deadline_ends_the_sessions_group_or_job_on_a_virtual_clock[idle-nt]` | `AssertionError: assert [] == [(('terminate...-4242'), 2.0)]` | 1 failed in 0.70s |
| the tree-end bound is 5 s, not 10 s | `test_the_kill_waits_out_a_survivor_for_ten_seconds_then_raises_naming_it[posix]` | `OSError: 5.0s after the kill: a process still in the session's process group 4242` | 1 failed in 0.54s |
| the tree-end bound is 20 s, not 10 s | `test_the_kill_waits_out_a_survivor_for_ten_seconds_then_raises_naming_it[nt]` | `assert '10.0s after the kill' in "the session tree of child 4242 was not ended: 20.0s after the kill: 1 processes still in the session's job"` | 1 failed in 0.49s |
| a survivor past the bound no longer makes the kill raise | `test_the_kill_waits_out_a_survivor_for_ten_seconds_then_raises_naming_it[nt]` | `Failed: DID NOT RAISE TreeNotEnded` | 1 failed in 0.46s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the fix range's commit" -->

**round 1 (LLR-022, LLR-281) and LLR-026's provider templates**: 6 breakages, each `1 failed`.

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the skip line drops the reason the fetch gave | `test_an_unfetchable_copy_is_named_on_its_skip_line_giving_the_reason` | `AssertionError: ['check_vendored: skipped docs/guardrails/core.md (network unavailable: )', 'check_vendored: OK - vendored copies match the pinned ups` | 1 failed in 0.25s |
| a missing copy's warning line names no copy | `test_a_missing_copy_is_named_on_its_warning_line` | `AssertionError: ['check_vendored: WARN - vendored file missing.', 'check_vendored: 1 finding(s) (warn-only).']` | 1 failed in 0.25s |
| the stale line names no path | `test_a_stale_index_fails_the_check_naming_its_path_and_a_fresh_one_passes` | `AssertionError: ['gen_skills_index: STALE - the index does not match the SKILL.md files; run `python scripts/gen_skills_index.py`.']` | 1 failed in 0.22s |
| a stale index passes the check | `test_a_stale_index_fails_the_check_naming_its_path_and_a_fresh_one_passes` | `AssertionError: assert 0 == 1` | 1 failed in 0.22s |
| the claude provider's default template carries a prompt slot | `test_both_provider_tools_default_templates_deliver_the_prompt_on_stdin` | `AssertionError: claude` | 1 failed in 0.39s |
| the codex provider's default template carries a prompt slot | `test_both_provider_tools_default_templates_deliver_the_prompt_on_stdin` | `AssertionError: codex` | 1 failed in 0.35s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the fix range's commit" -->

### 19.4 Brought back to the coordinator, unchanged

Each of these was found while driving a section 16 clause. Its row text is left
as it was, pending a ruling.

1. **LLR-016's "at the declared gate" is false of the code.** No gate declares
   the stub detector as a step. The harness's own comment says it is not
   wired into the required floor and is left out of the default plan, and
   neither the kit's stack profile nor its template declares a stub step. It
   runs only where a project declares its own step for it. The builder
   proposed cutting "at the declared gate" (MEANING), or declaring the step
   (a code change). **Ruled: cut** (19.6).
2. **LLR-124's "A work branch never commits the artifact" is enforced by
   nothing.** The freshness steps skip on a claimed work branch. The
   staged-divergence step has no branch logic. The status writer checks no
   branch, and the merge slot admits generated paths in a lane's changes. The
   rule holds only in effect, because the landing regenerates the block over
   whatever the branch committed. The builder proposed cutting it (MEANING),
   or restating it as that regeneration at the landing, with a test. **Ruled:
   cut** (19.6).
3. **LLR-320's "querying a workstation tool only once it is found present"**
   is true of the PowerShell form. The POSIX form reads git's hooks-path
   setting without first finding git, in two places. The effect is harmless,
   since the error is discarded inside a test, but it is not what the clause
   says. The new tests drive the version query, which both forms guard. The
   builder proposed narrowing the clause to the version query, or guarding
   the POSIX form's read (a code change). **Ruled: narrowed** to the
   PowerShell form (19.6).
4. **LLR-047's "a line meant to run on Windows declares python"** is an
   instruction to whoever writes a run line. No kit code reads a run line's
   interpreter name. The builder proposed cutting it (CLARITY: an authoring
   instruction). **Ruled: cut** (19.6).
5. **LLR-493's location for a commit message file.** A leak found in a commit
   message file is named by its message line. The row's "(a tracked file's
   path and line, or the commit)" does not include that. The test that drives
   it, `tests/test_check_privacy.py::test_a_leak_in_a_commit_message_file_is_located_at_its_message_line`,
   is in the tree untagged. The builder proposes that the parenthetical gain
   "the line of a commit message file", the test take TC-586's tag, and
   TC-586 state it. **Ruled: stated** (A-T), the test tagged (19.6).
6. **LLR-146's cut sentence** was the row's statement of IF-086's body clause
   "It never runs a recorded command and never re-derives a number". No row
   states that clause now, so the record classes it C. The builder proposes
   either leaving it out, as the cut intends, or restating it in contract
   voice, as a check that runs no command a marker records, with a test.
   **Ruled: restored**, with a new test (19.6).

For information, not for a ruling:

7. **LLR-031.** With a misplaced privacy gate declaration and a legacy gate
   record both present, the parse reads gate on, as the row says. Every hook
   answers with the mixed declaration, which is one of the answers the row
   lists, and never with gate off. The test asserts both. **Ruled:**
   found-not-fixed, no change (section 17, item 13).
8. **LLR-242.** The row's "A frame with no assumptions registry therefore fails
   every requirement not recorded coincident" leaves out that a joint
   requirement still passes with no registry, as the gate's own docstring
   says. The sub-pass that drove the joint clause found this. **Ruled:**
   closed on both sides, with a new test (19.6).
9. **`tests/test_check_vendored.py::test_offline_degrades_to_skip`** predates
   the slice. It opens the same unreachable local port with a one-second
   timeout that finding 2's test did. **Ruled:** made deterministic in the
   same way (19.6).

### 19.5 The tests and checks

All of these were run on the fix range's changes in the tree, before its
commits:

- **Builder rule 5's set for the fix range**: 121 modules, `-n 6`: `4458
  passed, 21 skipped in 4845.69s (1:20:45)`. The set is every module importing
  a script whose docstring changed; every module holding a test tagged with a
  case the range amends; the nineteen edited test modules; the RESYNC pack's
  tests; the layer, size, complexity and sync modules; and the newline-site,
  contract-header, contract, interface and stack-profile modules. It is not
  the closing run's 190 again, which the coordinator ruled out.
- **Each area's edited modules, run whole after its tests were written**: the
  harness and check modules `153 passed` and `48 passed`; the policy,
  readability, test-first, gate and dev-setup modules `358 passed, 16
  skipped` (the skips are POSIX-only tests that predate the range); the
  generator modules `120 passed`; the run menu and dev-setup modules `147
  passed, 18 skipped` (none of the skips a new test); the session modules
  `256 passed`; the vendored-copy module `17 passed`; the skills-index module
  `14 passed`.
- **`trace.py --root . --strict`**: exit 0. The coverage line is unchanged:
  `interface coverage: 239 interface(s): 239 through a constraining design
  row, 0 through a constraining requirement, 0 through a naming test case, 0
  by observation alone, 0 unreached`. So are the two cut lines, `... +492 more
  call-form advisory(ies) in the report (502 in all)` and `... +153 more stale
  form cell(s) in the report (163 in all)`. The range regenerated two slice 2
  cells, IF-036's and IF-088's, so each stays its body's form, and none of the
  502 or the 163 is a slice 2 interface.
- **`check_trajectory.py --root . --strict`**: exit 0, `check_trajectory: clean
  (1091 work item(s), 967 done (89%), 37 cancelled, graph acyclic).`, with its
  stale line at 163.
- **`scripts/check_resync.py --root .`**: exit 0, `check_resync: OK, 36
  shipped path(s) changed; entry anchored at
  f8b91907ad577ae2c81f2997298fcf333007cd59`.
- **`run_menu.py smoke`, once**: exit 0. Both strict checks printed the lines
  above, then `check_docs: OK - 3801 doc(s), 3881 intra-repo link(s), 0
  broken.`, the RESYNC check's OK line, and the tier: `4179 passed, 3 skipped,
  16 warnings in 124.30s (0:02:04)` (membership 4182, under `max-tests =
  4235`, so no re-stamp). The report-only line: `smoke budget: CPU 698.6 s vs
  540 s cpu-seconds; wall 125.0 s vs 600 s wall-seconds; meter windows-job; 24
  logical CPUs -> OVER`.
<!-- fig: cmd="python -m pytest -q -n 6 <the 121 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; run_menu.py smoke" rev="the worktree at 6aace6fbb with the fix range's changes, before its commits" -->

### 19.6 The rulings on section 19.4, and round 2

The coordinator ruled on each item of section 19.4. Round 2 of the review,
over `6aace6fbb..7a4ea7c0a`, returned one minor finding, which the coordinator
adopted. The commits after `7a4ea7c0a`, up to and including the one that
carries this subsection, apply both. They are text, tests and the RESYNC
pack only. No script changed, no status moved and no id was minted.

| # | Ruling on 19.4 | Applied |
|---|---|---|
| 1 | LLR-016: cut "at the declared gate" (MEANING); found-not-fixed: no gate runs the stub detector | cut (section 11); section 17, item 10 |
| 2 | LLR-124: cut "a work branch never commits the artifact" (MEANING); found-not-fixed: nothing enforces it | cut (section 11); section 17, item 11 |
| 3 | LLR-320: narrow the clause to the PowerShell form, driven by the existing test, which its case names and states; found-not-fixed: the POSIX form reads git's hooks-path setting without finding git | narrowed (section 11, MEANING); TC-343 states it; section 17, item 12 |
| 4 | LLR-047: cut the "declares python" instruction (CLARITY) | cut (section 11) |
| 5 | LLR-493: state the commit-message-file case (A-T); tag the existing test; the case states it | the location gains "the line of a commit message file"; the test carries TC-586's tag; TC-586 states it; IF-005's quote follows the row |
| 6 | LLR-146: restore the obligation without the rung-2 framing, with a new test, red first; IF-086's clause from C to A-N; section 11's entry judged anew | "It reads a figure's provenance by its presence alone and runs no command a marker records."; `tests/test_check_figures.py::test_a_figures_recorded_command_is_never_run` (new); TC-140 states it; section 11 now CLARITY |
| 7 | `test_offline_degrades_to_skip`: the same in-process failure injection as its neighbour | converted: no socket, no timeout; red first below |
| 8 | LLR-242: close the no-registry sentence with the joint requirement passing there, with a test, and the case stating it | "fails every requirement neither recorded coincident nor joint, a joint requirement still passing there"; `tests/test_assumption_gate.py::test_with_no_assumptions_registry_a_joint_requirement_still_passes_the_gate` (new); TC-639 states it |
| 9 | the misplaced gate key's "mixed, never off": found-not-fixed, no change | section 17, item 13 |

**Round 2's finding.** The RESYNC entry overclaimed the help text. It said
the scripts that build `--help` from their docstring now print the form
alone. But the vendored-copy check, for one, passes its whole module
docstring, so its help still prints the prose around the contract paragraphs.
The entry now says that the contract paragraphs in that help text state forms
alone, and that the help prose around them is unchanged. Its "what to do" now
points to the design rows and the interface reference for the behaviour those
paragraphs used to state. The RESYNC check still passes (19.7).

**Red first.** The new tests and the converted one, as in 19.3:

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the check runs the command a marker records | `test_a_figures_recorded_command_is_never_run` | `AssertionError: the recorded command was run` | 1 failed in 0.41s |
| a requirement is joint only while an assumptions registry is declared | `test_with_no_assumptions_registry_a_joint_requirement_still_passes_the_gate` | `AssertionError: ['FAIL: SR SR-001 relies on assumption DA-001, which is not a declared assumption', 'FAIL: SR SR-002 relies on assumpt...absent, read ` | 1 failed in 0.28s |
| an unfetchable copy is compared instead of skipped | `test_offline_degrades_to_skip` | `AttributeError: 'NoneType' object has no attribute 'decode'` | 1 failed in 0.21s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the commit after 7a4ea7c0a" -->

The two existing tests the rulings name (items 3 and 5) were already shown red against a one-line breakage in 19.3; their rows, repeated:

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a commit-message file's leak no longer names its message line | `test_a_leak_in_a_commit_message_file_is_located_at_its_message_line` | `AssertionError: ['commit message', 'commit message']` | 1 failed in 0.25s |
| the PowerShell form queries git before it is found present | `test_without_git_the_check_reports_it_missing_and_the_run_reaches_its_menu` | `AssertionError: dev-setup - profile=all tier=run` | 1 failed in 6.27s |

### 19.7 The tests and checks after the rulings on 19.4

All were run with these commits' changes in the tree, before they were
committed. Smoke was not run again: the coordinator asked for it only if the
set went red, and it did not.

- **Builder rule 5's set for these commits**: 35 modules, `-n 6`: `881 passed,
  19 skipped in 328.31s (0:05:28)`. The set is the four edited test modules;
  every module holding a test tagged with TC-016, TC-022, TC-047, TC-060,
  TC-140, TC-343, TC-586 or TC-639; the RESYNC pack's tests; and the layer,
  size, complexity and sync modules. No script changed.
- **`trace.py --root . --strict`**: exit 0. The coverage line is unchanged:
  `interface coverage: 239 interface(s): 239 through a constraining design
  row, 0 through a constraining requirement, 0 through a naming test case, 0
  by observation alone, 0 unreached`. So are the call-form line, `... +492
  more call-form advisory(ies) in the report (502 in all)`, and the stale line,
  `... +153 more stale form cell(s) in the report (163 in all)`.
- **`check_trajectory.py --root . --strict`**: exit 0, `check_trajectory: clean
  (1091 work item(s), 967 done (89%), 37 cancelled, graph acyclic).`, with its
  stale line at 163.
- **`scripts/check_resync.py --root .`**, after round 2's edit to the entry:
  exit 0, `check_resync: OK, 36 shipped path(s) changed; entry anchored at
  f8b91907ad577ae2c81f2997298fcf333007cd59`.
<!-- fig: cmd="python -m pytest -q -n 6 <the 35 modules>; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root ." rev="the worktree at 7a4ea7c0a with these commits' changes, before they were committed" -->

## 20. The review

Three rounds, each read by OpenAI Sol (`gpt-6.1-sol`, low, via `codex exec`)
and Gemini Hydrogen (prose, through the Antigravity CLI), as the queue drill's
coordinator ran them on 2026-11-29.

- **Round 1**, over `f8b91907a..6aace6fbb`, Sol in two halves (code; registries
  and documents). Hydrogen: `VERDICT: APPROVE findings=0`. Sol, code half:
  `CHANGES-REQUESTED findings=3`. Sol, registry and document half:
  `CHANGES-REQUESTED findings=2`. All five were adopted and fixed (19.2). The
  coordinator also confirmed that each of the 34 changed scripts has the same
  syntax tree at base and tip once docstrings are removed, and that the two
  hooks and the dev-setup template differ only in comment lines.
- **Round 2**, narrow, over `6aace6fbb..7a4ea7c0a`. Hydrogen:
  `VERDICT: APPROVE findings=0`. Sol: `CHANGES-REQUESTED findings=1` (the
  RESYNC entry overclaimed the help text). Adopted and fixed (19.6).
- **Round 3**, narrow, over `7a4ea7c0a..91f55d828`. Sol:
  `VERDICT: APPROVE findings=0`. Hydrogen: `VERDICT: APPROVE findings=0`.

Slice 2 is ready to merge. Its rows and cases go to two sittings (section 18).
