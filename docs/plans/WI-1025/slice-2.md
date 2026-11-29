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
| "It never runs a recorded command and never re-derives a number — presence, never truth." | B | M, LLR-146: "Presence only, never truth: re-derivation is rung 2, deliberately not built." |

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

## The rest of this record

The remaining groups' sections and the closing sections (the mechanical checks, the rows and cases amended, the acts owed, the tests run, the D7 proposals, the items for the coordinator and found-not-fixed) follow in the slice's later commits.
