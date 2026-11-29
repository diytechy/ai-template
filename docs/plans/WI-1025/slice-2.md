# WI-1025 slice 2: the record

The second of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the contract-body migration for CMP-007, CMP-009, the four `external:`
rows and the ten interfaces their shared design rows bring forward. Built on
`maint/wi-1025` from trunk at `f8b91907a` (slice 1 merged, with WI-1088's and
WI-1090's rows). The spec stays in `docs/work/queued/` until slice 5 (D8);
this file stands in for the Deliverable until then, as slice 1's record did.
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
commits, each owing a complete clause-to-test table. Each group's section
below lists its bodies, its rows and cases, its tests and its breakage runs.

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

## The rest of this record

The remaining groups' sections and the closing sections (the mechanical checks, the rows and cases amended, the acts owed, the tests run, the D7 proposals, the items for the coordinator and found-not-fixed) follow in the slice's later commits.
