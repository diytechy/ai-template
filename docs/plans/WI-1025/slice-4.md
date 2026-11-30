# WI-1025 slice 4: the record

The fourth of the five slices the plan ([plan.md](plan.md), section 4) sets
out: the contract-body migration for CMP-008, every `Contract IF-NNN:` body it
owns that slice 3 did not already migrate (67 bodies), with IF-271 to IF-275
(their destinations resolved since WI-1088 and WI-1090 merged: LLR-300,
LLR-564 and LLR-270), and IF-179, whose cell is rewritten to the call grammar
in one commit and whose body is introduced equal to that cell in the next
(plan 3.5 and D17). It also carries what slice 3's rulings left to this slice
(slice 3's section 22): IF-196's held-status clauses into LLR-246, with
IF-196's `constrains` link, and the two requestor behaviours of slice 3's
section 18.2, item 3. Built on `maint/wi-1025` from trunk at `af48c5cdd`
(slice 3 merged and its sitting's act taken). The spec stays in
`docs/work/queued/` until slice 5 (D8); this file stands in for the
Deliverable until then, as slices 1 to 3's records did. [Slice 3's
record](slice-3.md) is this record's model and its sections 17 to 22 hold the
coordinator's rulings this slice inherits; [slice 2's record](slice-2.md),
section 19, holds the earlier ones; [slice 1's record](slice-1.md) describes
the mechanism: the reader, the generated cell, the hand-over check and the
`call`-form advisory.

## 1. What slice 4 did

Each of the 67 bodies was split into clauses and each clause classed by the
plan's method (section 3.2), as slices 2 and 3 did: **F**, the form, stays in
the body and its cell is generated from it; **S**, a binding name, stays in
the module's docstring outside the body; **C**, commentary, leaves the body
(kept as plain prose where it helps a reader); **B**, behaviour, takes one
disposition: **M** (the constraining row states it; the row's words are
quoted), **E** (another row states it; quoted), **A-T** (written into the
row, a test its case names already driving it, an untagged test taking the
case's tag), **A-N** (written into the row, with a new test shown red against
a one-line breakage), **X** (false of the code: dropped, the code's real
behaviour stated beside it, listed for the coordinator) or **D7** (proposed
to the coordinator as a docstring exception, kept as plain prose outside the
body worded "pending the coordinator's ruling"; section 18 batches them).
IF-179's old cell is classed the same way, as the body it never had.

Every crossing `call` form is now `request: ...; answer: ...` naming no
symbol, and the 16 internal `call` rows take the same shape (D10); every
slice 4 cell is its body's form, written by the kit's one cell writer. The
regeneration command rewrites every stale cell, so, as in slices 2 and 3,
each group's cells were written through the same writer
(`arch_tags.write_cells` over `contract_home.forms_regen`, the scratch driver
`regen4.py`) for that group's interfaces alone, in the commit that changes
their bodies. No slice 4 interface row is `Accepted`, so no cell change is
owed to the acceptance record.

**Every touched row settled in its group.** As the brief asks, each row a
group amends carries its whole clause-to-test table in that group's section
(old and new clauses), and each clause no test drove was driven there by a
new test, or cut as CLARITY (a purpose, a rationale, a convention, a fact
about this repository: each cut listed for the coordinator), or, where the
code does not meet it, brought back with its text unchanged (section 19).
Each clause written into a row was read against the row's parent
requirements (the eighteenth sitting's lesson, WI-1096): where a clause
narrows what its parent states, the record says so (section 19).

**The commits.** One per group of constraining rows, in the order below.
The groups are the components of the graph joining each body to its
constraining rows at the base, joined by component and script family, so
every constraining row is amended in exactly one commit with every body it
constrains. Group 2 also carries group 3's two edits to LLR-340 and TC-370
(IF-246's lease clause), so that LLR-340 is amended once; group 8 carries no
body, only LLR-246 and IF-196's link; group 9's commit rewrites IF-179's
cell and the commit after it introduces IF-179's body (section 11).

| Group | Bodies | Constraining rows | Rows amended |
|---|---|---|---|
| 1. The coordinator's lease and guard | IF-271, IF-274, IF-275, IF-278, IF-279, IF-280, IF-281 | LLR-300, LLR-564, LLR-301 | LLR-301, LLR-322 |
| 2. Integration, the trunk step, the station, the landing rules and the commit hooks | IF-080, IF-154, IF-081, IF-155, IF-156, IF-168, IF-093, IF-094, IF-308, IF-297 | LLR-140, LLR-137, LLR-056, LLR-358, LLR-340 | LLR-140, LLR-137, LLR-358, LLR-340 |
| 3. The session service and its adapters | IF-245, IF-246, IF-282 | LLR-347, LLR-269, LLR-305 | LLR-347, LLR-269, LLR-305 |
| 4. The keep-warm lease | IF-272, IF-273, IF-247, IF-248, IF-266 | LLR-270, LLR-290 | LLR-270, LLR-290 |
| 5. The coordinator's adjudication, the sitting and the act | IF-283, IF-284, IF-285, IF-321, IF-115, IF-287, IF-296 | LLR-306, LLR-310, LLR-338 | LLR-306 |
| 6. Verdicts, disputes, re-judging, the review brief and the scoreboard | IF-046, IF-047, IF-160, IF-228, IF-290, IF-322, IF-288, IF-289, IF-175 | LLR-046, LLR-254, LLR-314, LLR-313, LLR-207 | LLR-254, LLR-313 |
| 7. Intake, Done-when, decisions, the plan gate and adoption | IF-229, IF-243, IF-244, IF-242, IF-286, IF-326, IF-255, IF-256, IF-295, IF-294, IF-303, IF-304; the planner's and the mint's behaviours slice 3 left (IF-078, IF-092) | LLR-255, LLR-264, LLR-265, LLR-262, LLR-307, LLR-283, LLR-337, LLR-335, LLR-345 | LLR-255, LLR-264, LLR-265, LLR-337, LLR-345 |
| 8. The held-status refusal | none (IF-196's held clauses, and its link) | LLR-246 | LLR-246 |
| 9. The agent loop, its configuration and its common surfaces | IF-015, IF-253, IF-045, IF-162, IF-163, IF-179 (its cell; its body in the next commit), IF-189, IF-224, IF-098, IF-291, IF-269, IF-305, IF-306, IF-307, IF-186 | LLR-028, LLR-280, LLR-044, LLR-075, LLR-339, LLR-259, LLR-162, LLR-316, LLR-293, LLR-294, LLR-355, LLR-151 | LLR-028, LLR-280, LLR-044, LLR-259, LLR-355 |

**The population at the base** (measured at `af48c5cdd`, matching the
plan's figures for slice 4, with the destinations of IF-271 to IF-275 now
resolved): 67 bodies, all owned by CMP-008, plus IF-179 (no body); 80,866
characters, 340 sentences; 16 crossing `call` rows (IF-179 among them) and
16 internal ones; 42 constraining design rows, all `Accepted`. Every slice 4
interface row is `Drafted`. At the base 67 cells were stale, all of them
slice 4's.
<!-- fig: cmd="m4.py (a scratch driver over contract_home.surface_bodies, contract_home.effective_contracts and tomllib) at the worktree" rev="af48c5cdd" -->

**How the groups were prepared.** As in slice 3, each group's
classification, its row and case text, its clause-to-test tables and its new
tests were drafted in scratch by a sub-pass of this builder working on one
group, which edited nothing in the repository and checked its package with
the scratch driver `check4.py` (the mechanical checks of section 13, run over
the package's edits in memory, now with the requirement-form rules' vague and
open-ended words added, the check slice 3's group 3 lacked). This builder
reviewed each package, applied it, ran its breakages and its tests, and
committed it.

## 2. Group 1: the coordinator's lease and guard

### 2.1 The bodies

#### IF-271 (call, CMP-008; LLR-300) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    `claim_refusal(root, env=None)` returns the refusal text,
    naming the reason, or None when a guarded claim may proceed. It asks
    `window_refusal(root)` first, before the dial: inside the blackout window
    it refuses, naming the window's UTC end, at any dial. Outside the window
    it returns None while `[coordinator] context_guard_pct` is 0, and
    otherwise the context guard's decision. The caller's session is read from
    `CLAUDE_CODE_SESSION_ID` in `env` (default the process environment). The
    live dispatcher's claim calls `window_refusal` alone: it is exempt from
    the context guard, not from the window.

New form (the generated cell, joined): request: a repository root and, optionally, the environment the caller's session is read from, the process's own when none is given; answer: nothing when the claim may proceed, else the refusal text naming its reason: the open blackout window and its end, no lease held, a caller that is not the lease holder, or the holder's latched drain

| Clause | Class | Disposition |
|---|---|---|
| "`claim_refusal(root, env=None)`" | S | a binding name: docstring prose outside the body; the call's name and signature: docstring prose outside the body |
| "returns the refusal text, naming the reason, or None when a guarded claim may proceed." | F | stays: the form; the answer: nothing, or the refusal naming its reason |
| "It asks `window_refusal(root)` first, before the dial:" | B | M, LLR-300: "The blackout-window refusal runs before the dial on every claim route, including the dispatcher" |
| "inside the blackout window it refuses, naming the window's UTC end, at any dial." | B | M, LLR-300: "The blackout-window refusal runs before the dial on every claim route, including the dispatcher, naming the window's end in UTC" |
| "Outside the window it returns None while `[coordinator] context_guard_pct` is 0," | B | M, LLR-300: "Outside a window, with the guard off, the claim refusal admits without reading or writing the lease." |
| "and otherwise the context guard's decision." | B | M, LLR-300: "With the guard on, it refuses with no lease held, naming the take; for a claimant that is not the holder, an unnamed one included, naming the holder and the operator's release; and while the holder's drain is latched, naming the close-out and the relaunch request" |
| "The caller's session is read from `CLAUDE_CODE_SESSION_ID` in `env`" | B | E, LLR-423: "The coordinator guard identifies a claim's caller by the session-identity variable the agent command-line tool exports to its tool processes" |
| "(default the process environment)." | F | stays: the form; the request's optional environment, the process's own when none is given |
| "The live dispatcher's claim calls `window_refusal` alone:" | B | M, LLR-300: "a claim holding the dispatch lock never consults it" |
| "it is exempt from the context guard, not from the window." | B | M, LLR-300: "the dispatcher remains exempt only from the context guard" |

#### IF-274 (cli, CMP-008; LLR-300, LLR-564) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    the hook's stdin is one JSON object carrying
    `hook_event_name`, `session_id` and `transcript_path`, with `agent_id`,
    `reason` and `trigger` where the event provides them, and on PreToolUse
    `tool_name` and `tool_input` (a shell tool's `command`). Stdin that does
    not parse is reported on stderr and answered with nothing; the exit is 0.

New form (the generated cell, joined): one JSON object on standard input carrying hook_event_name, session_id and transcript_path; agent_id, reason and trigger where the event provides them; and, on a pre-tool-use event, tool_name and tool_input, a shell tool's input carrying its command

| Clause | Class | Disposition |
|---|---|---|
| "the hook's stdin is one JSON object carrying `hook_event_name`, `session_id` and `transcript_path`," | F | stays: the form |
| "with `agent_id`, `reason` and `trigger` where the event provides them," | F | stays: the form |
| "and on PreToolUse `tool_name` and `tool_input` (a shell tool's `command`)." | F | stays: the form |
| "Stdin that does not parse is reported on stderr and answered with nothing;" | B | M, LLR-300: "input that does not parse is reported on standard error and answered with nothing" |
| "the exit is 0." | B | E, LLR-301: "and the hook operation exits 0 whatever it reads" |

#### IF-275 (stdout, CMP-008; LLR-300, LLR-564) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    a hook response is one line of JSON on stdout,
    `hookSpecificOutput` with `hookEventName` and `additionalContext`, printed
    only when the guard has context to add; otherwise nothing is printed.
    Inside the blackout window a main session's PreToolUse for a new `Agent`,
    a `SendMessage`, or a `Bash` or `PowerShell` command naming a model CLI
    as a command word (the line read with that shell's quoting) is refused:
    `permissionDecision` `deny` with its `permissionDecisionReason`. So is a
    shell command line that cannot be read (an unclosed quote, substitution
    or here-string), naming why. The hook refuses nothing else and always
    exits 0.

New form (the generated cell, joined): one line of JSON on standard output: an object whose hookSpecificOutput carries hookEventName and additionalContext; a refused tool call's carries hookEventName PreToolUse, permissionDecision deny and permissionDecisionReason, with additionalContext when the guard adds context beside the refusal

| Clause | Class | Disposition |
|---|---|---|
| "a hook response is one line of JSON on stdout, `hookSpecificOutput` with `hookEventName` and `additionalContext`," | F | stays: the form |
| "printed only when the guard has context to add;" | B | M, LLR-300: "Its answer is one line on standard output carrying the event's name and the text the guard injects, printed only when the guard has something to add" |
| "otherwise nothing is printed." | B | M, LLR-300: "outside a blackout window, with the guard off or for a call that is not the holder's own, nothing is printed" |
| "Inside the blackout window a main session's PreToolUse for a new `Agent`, a `SendMessage`, or a `Bash` or `PowerShell` command naming a model CLI as a command word" | B | M, LLR-564: "They deny the closed list of the main session's subagent-launch call, subagent-message call, Bash or PowerShell model-CLI command word" |
| "(the line read with that shell's quoting) is refused:" | B | M, LLR-564: "One quote-aware shell reading per dialect reads quoted values as the shell does" |
| "`permissionDecision` `deny` with its `permissionDecisionReason`." | F | stays: the form; the refusal's object: the decision and its reason |
| "So is a shell command line that cannot be read (an unclosed quote, substitution or here-string)," | B | M, LLR-564: "and a Bash or PowerShell line unreadable only because of an unclosed single quote, unclosed double quote, unclosed POSIX dollar quote, unclosed POSIX backtick substitution, unclosed dollar-parenthesis substitution, or unclosed PowerShell here-string" |
| "naming why." | B | D7 proposed (docstring prose outside the body, pending the coordinator): a refusal's wording, the kind the coordinator granted for slice 2's IF-169 (a reason "naming the dial and the value it read"): LLR-564 states that an unreadable line's reason names the window's end and says the line cannot be read ("and for an unreadable line that the line cannot be read", driven by the unreadable-line test, which asserts "cannot read" and the end), while the cause it also names is the shell reader's own message, which no consumer acts on and no test asserts |
| "The hook refuses nothing else" | B | M, LLR-564: "They deny the closed list of the main session's subagent-launch call" |
| "and always exits 0." | B | E, LLR-301: "and the hook operation exits 0 whatever it reads" |

#### IF-278 (env, CMP-008; LLR-301) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    `PT_COORDINATOR_TAKE` carries the successor token. A
    launcher sets it for the session it starts; at that session's
    `SessionStart` the guard takes the lease only when the token matches
    the successor token the lease recorded at the relaunch. An absent token
    takes nothing; a mismatched one takes nothing and is recorded as a
    refused take.

New form (the generated cell, joined): PT_COORDINATOR_TAKE, a string: the successor token

| Clause | Class | Disposition |
|---|---|---|
| "`PT_COORDINATOR_TAKE` carries the successor token." | F | stays: the form |
| "A launcher sets it for the session it starts;" | B | M, LLR-301: "exports the token in the successor-token variable for the successor's session-start take" |
| "at that session's `SessionStart` the guard takes the lease only when the token matches the successor token the lease recorded at the relaunch." | B | E, LLR-300: "A session start installs a session as holder, unlatched, only when it presents the successor token the holder's exit wrote into the lease" |
| "An absent token takes nothing;" | B | E, LLR-300: "only when it presents the successor token the holder's exit wrote into the lease" |
| "a mismatched one takes nothing" | B | E, LLR-300: "only when it presents the successor token the holder's exit wrote into the lease" |
| "and is recorded as a refused take." | B | A-T, LLR-301 gains "A session start presenting a successor token the lease did not record is recorded as a refused take."; driven by `tests/test_coordinator_guard.py::test_the_relaunched_successor_takes_the_lease_at_session_start`; the test asserts the refused take's event before the successor's take; it gains TC-318's tag |

#### IF-279 (cli, CMP-008; LLR-301) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    the guard starts a launcher, detached, as
    `coordinator-relaunch.{cmd,sh} REPO_ROOT PROMPT_FILE TOKEN`: the
    declared repo root, a prompt file holding the handoff's session prompt,
    and the successor token. The POSIX launcher reads the prompt file
    itself; the Windows launcher passes it back as
    `coordinator_guard.py exec-claude --prompt-file PROMPT_FILE`, which runs
    `claude` with the prompt as its one argument and exits with claude's
    code. A launcher that exits non-zero within the grace period is a
    failed launch, and the request is restored.

New form (the generated cell, joined): the relaunch launcher, started with three positional arguments: the declared repository root, a prompt file holding the handoff's session prompt, and the successor token; the Windows launcher calls back into the guard's command line as exec-claude --prompt-file followed by that prompt file

| Clause | Class | Disposition |
|---|---|---|
| "the guard starts a launcher, detached," | B | M, LLR-301: "invokes the platform launcher detached in the declared root with that file and token" |
| "as `coordinator-relaunch.{cmd,sh} REPO_ROOT PROMPT_FILE TOKEN`: the declared repo root, a prompt file holding the handoff's session prompt, and the successor token." | F | stays: the form; the launcher's three arguments; the launchers' file names leave the form for the class, the relaunch launcher, and stay as docstring prose |
| "The POSIX launcher reads the prompt file itself;" | B | M, LLR-301: "the POSIX one in a new terminal, the Windows one through the guard's prompt-file step" |
| "the Windows launcher passes it back as `coordinator_guard.py exec-claude --prompt-file PROMPT_FILE`," | F | stays: the form; the call back into the guard's command line; the script's file name leaves the form |
| "which runs `claude` with the prompt as its one argument" | B | M, LLR-301: "and starts the agent command-line tool with the prompt as one argument" |
| "and exits with claude's code." | B | A-N, LLR-301 gains "and exits with that tool's own exit code"; driven by `tests/test_coordinator_guard.py::test_the_prompt_file_step_exits_with_the_agent_tools_own_code`; breakage: the step returns 0 whatever the agent tool returns |
| "A launcher that exits non-zero within the grace period is a failed launch," | B | M, LLR-301: "waits through its grace period and confirms only a still-running launcher or one that exits zero" |
| "and the request is restored." | B | M, LLR-301: "and on any failure before launch confirmation restores the request" |

#### IF-280 (cli, CMP-008; LLR-301) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    the command line is `coordinator_guard.py [--root ROOT]`
    with one of `hook`, `status`, `take [--session S] [--transcript T]`,
    `release --reason R`, `clear --reason R`,
    `request-relaunch --handoff H [--session S]`,
    `handback --handoff H [--session S]`, `window-check`, or
    `hooks --example E [--offer]`, which prints `none`, `absent`, `on` or
    `occupied` for the guard hooks the inert config E registers against the
    machine-local `.claude/settings.local.json`; with `--offer` it instead
    asks at a terminal and, from `absent` after a yes, writes them, each bound
    to the interpreter the command runs on, printing only the skip line after
    a no.

New form (the generated cell, joined): the guard's command line: an optional --root naming the repository root, then one operation: hook; status; take, with an optional --session and an optional --transcript; release or clear, each with a required --reason; request-relaunch or handback, each with a required --handoff and an optional --session; window-check; hooks, with a required --example naming the inert hook configuration and an optional --offer taking no value; or exec-claude, with a required --prompt-file, the relaunch launcher's step, left out of the help

| Clause | Class | Disposition |
|---|---|---|
| "the command line is `coordinator_guard.py [--root ROOT]`" | F | stays: the form; the script's file name leaves the form for the class, the guard's command line |
| "with one of `hook`, `status`, `take [--session S] [--transcript T]`, `release --reason R`, `clear --reason R`, `request-relaunch --handoff H [--session S]`, `handback --handoff H [--session S]`, `window-check`, or `hooks --example E [--offer]`," | F | stays: the form; the operations and their flags; the form adds the launcher's prompt-file step, which the parser takes though its help leaves it out |
| "which prints `none`, `absent`, `on` or `occupied`" | B | A-T, LLR-322 gains "the guard's hooks reading prints that state's word"; driven by `tests/test_blackout_window.py::test_the_hook_opt_in_with_no_guard_hooks_changes_nothing`; `tests/test_blackout_window.py::test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written`; `tests/test_run_devsetup.py::test_the_hooks_command_reports_each_state_and_writes_nothing`; an E row: LLR-322 states the four states ("is one of none, absent, on or occupied") but not that the guard's reading prints the word; no slice 4 constraining row's parents cover the hooks reading (SR-032's), so the sentence goes to LLR-322, whose case already names the three tests |
| "for the guard hooks the inert config E registers against the machine-local `.claude/settings.local.json`;" | B | E, LLR-322: "The guard hooks' state over the shipped example and the machine-local settings is one of none, absent, on or occupied, with each guard event checked by the guard's command name" |
| "with `--offer` it instead asks at a terminal and, from `absent` after a yes, writes them," | B | E, LLR-322: "At absent, the developer-setup offer and the lease take each install the example's guard groups only after a terminal yes" |
| "each bound to the interpreter the command runs on," | B | E, LLR-322: "The install is bound to the running interpreter and keeps every other key and event" |
| "printing only the skip line after a no." | B | A-N, LLR-322 gains "after a no, the guard's own offer writes nothing, prints one line saying it skipped the hooks and changed nothing, and exits 0"; driven by `tests/test_blackout_window.py::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal`; breakage: the offer prints nothing after a no |

#### IF-281 (exit-code, CMP-008; LLR-301) in `project-trajectory/scripts/coordinator_guard.py`

Old body:

    the command line's exit code is 0 on success and 1 on a
    refusal, whose reason goes to stderr after "coordinator guard: "; a
    usage error exits 2; `hook` always exits 0. `window-check` exits 1 inside
    the blackout window and 0 outside it; `hooks` exits 1 at `occupied`
    (an unreadable or unparseable file included), naming the file, what is
    in the way and the fix, and `hooks --offer` also on no terminal or an
    install whose re-read is not `on`.

New form (the generated cell, joined): 0 success · 1 a refusal · 2 a command line the parser refuses · the launcher's prompt-file step: the agent command-line tool's own exit code

| Clause | Class | Disposition |
|---|---|---|
| "the command line's exit code is 0 on success and 1 on a refusal," | F | stays: the form; the alphabet |
| "whose reason goes to stderr after "coordinator guard: ";" | B | M, LLR-301: "and one that refuses prints its reason on standard error after the guard's own prefix and exits 1" |
| "a usage error exits 2;" | F | stays: the form; the alphabet |
| "`hook` always exits 0." | B | M, LLR-301: "and the hook operation exits 0 whatever it reads" |
| "`window-check` exits 1 inside the blackout window and 0 outside it;" | B | A-T, LLR-301 gains "hand-back, status and window check operations exit 0 when they succeed"; driven by `tests/test_blackout_window.py::test_the_window_check_subcommand_exits_nonzero_inside`; LLR-301's command-line sentence gains the window check among its operations, so its refusal exits 1; when it refuses is LLR-564's ("The guard's window check exits nonzero inside an armed window and zero outside it"); the test, already tagged TC-318, asserts 1 inside and 0 after |
| "`hooks` exits 1 at `occupied`" | B | A-T, LLR-322 gains "and exits 0, or 1 at occupied"; driven by `tests/test_blackout_window.py::test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written`; `tests/test_blackout_window.py::test_each_occupied_shape_refuses_and_writes_nothing`; `tests/test_blackout_window.py::test_the_hook_opt_in_with_no_guard_hooks_changes_nothing`; `tests/test_run_devsetup.py::test_the_hooks_command_reports_each_state_and_writes_nothing`; an E row, as for IF-280's printed word: the reading's exit codes join LLR-322, whose case names the four tests (1 at occupied; 0 at none, absent and on) |
| "(an unreadable or unparseable file included)," | B | A-N, LLR-322 gains "or a machine-local settings file that cannot be read or parsed"; driven by `tests/test_blackout_window.py::test_each_occupied_shape_refuses_and_writes_nothing`; `tests/test_blackout_window.py::test_a_settings_file_that_cannot_be_read_reads_occupied_and_nothing_is_written`; the unparseable side was driven (the occupied shapes' test, TC-345); the unreadable side is new; breakage: a settings file that cannot be read raises instead of reading occupied |
| "naming the file, what is in the way and the fix," | B | E, LLR-322: "At occupied, every route writes nothing and names the file, events, commands and fix" |
| "and `hooks --offer` also on no terminal" | B | A-N, LLR-322 gains "Without a terminal, the lease take and the guard's own offer each refuse and name the consent step, the offer exiting 1"; driven by `tests/test_blackout_window.py::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal`; breakage: with no terminal the install reads absent instead of refusing |
| "or an install whose re-read is not `on`." | B | A-N, LLR-322 gains "the lease take refuses without recording a holder and the guard's own offer exits 1"; driven by `tests/test_coordinator_guard.py::test_a_failed_offer_names_the_file_the_error_and_the_fix`; `tests/test_blackout_window.py::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal`; the failed write was driven (TC-345); the install that writes and does not read on is new |

### 2.2 Group 1's rows and cases

**LLR-301** (CLARITY; detail 2,354 to 2,510 characters: over 2,000). Gains three
clauses: the launcher's prompt-file step exits with the agent command-line
tool's own exit code (IF-279); a session start presenting a successor token the
lease did not record is recorded as a refused take (IF-278); and the window
check joins the command-line operations that exit 0 when they succeed and 1,
their reason on standard error after the guard's prefix, when they refuse
(IF-281; when it refuses is LLR-564's). No clause is corrected and none is cut;
every clause of the old text was already driven by a test TC-318 or TC-340
names. Parents: SR-230 (the successor at session exit) and SR-229 (admission);
no new clause narrows either (no applies-when, precondition or exception is
added). Clause to test (TC-318; its evidence and function tags; `CG` is
`tests/test_coordinator_guard.py`, `E2E` `tests/test_coordinator_guard_e2e.py`,
`BW` `tests/test_blackout_window.py`, `RD` `tests/test_run_devsetup.py`):

| Clause | Test |
|---|---|
| the session-prompt reading extracts the one fenced session prompt from a handoff | `CG::test_the_session_prompt_is_the_fenced_block_under_its_heading` |
| headings inside that fence are prompt text | `CG::test_a_heading_inside_the_prompt_fence_is_prompt_text` |
| the relaunch request refuses inside a blackout window | `BW::test_no_relaunch_is_written_inside_the_window` |
| otherwise it accepts only the lease holder and an existing handoff | `CG::test_only_the_holder_requests_a_relaunch_naming_a_real_handoff` |
| then writes a same-session request atomically | `CG::test_only_the_holder_requests_a_relaunch_naming_a_real_handoff`; `CG::test_a_relaunch_request_whose_write_fails_leaves_no_request` |
| inside a blackout window the session-end handling cancels a pending request and records blackout | `BW::test_a_pending_relaunch_at_session_end_inside_the_window_is_cancelled` |
| otherwise it acts only for a true exit by that holder in its declared repository | `CG::test_clear_and_resume_never_launch`; `CG::test_a_non_holders_or_subagents_end_never_launches`; `CG::test_a_foreign_request_is_refused_and_reported` (its repository parameter) |
| it rejects a foreign request | `CG::test_a_foreign_request_is_refused_and_reported` |
| it renames one request atomically to acquire it | `CG::test_two_concurrent_end_handlers_launch_once` |
| it holds the store lock from the acquisition until confirmation or restoration, so restoration never waits on the lock | `CG::test_a_failed_launch_restores_while_another_handler_wants_the_lock` |
| it writes a fresh successor token into the lease and the handoff prompt to a file | `CG::test_an_exit_launches_once_in_the_declared_root_with_the_prompt` |
| it invokes the platform launcher detached in the declared root with that file and token | `CG::test_the_launcher_runs_detached_in_the_repo_root` |
| on any failure before confirmation it restores the request and removes the token and the prompt file | `CG::test_a_failed_launch_restores_the_request`; `CG::test_a_failed_token_save_restores_the_request`; `CG::test_a_failed_prompt_write_restores_the_request`; `CG::test_a_launch_failing_with_any_error_restores_the_request` |
| the launch selects the Windows or POSIX launcher, waits through its grace period and confirms only a still-running launcher or one exiting zero | `CG::test_the_launcher_runs_detached_in_the_repo_root`; `CG::test_a_launcher_that_exits_non_zero_restores_the_request` |
| each launcher enters the declared root | `E2E::test_the_posix_launcher_runs_claude_in_the_root_with_the_prompt`; `E2E::test_the_windows_launcher_runs_the_guards_claude_step_in_the_root` |
| it resolves one interpreter: its virtual-environment candidate, then its development setup's runtime search, the first reporting Python 3.11 or later as its executable path | `RD::test_each_run_launcher_searches_what_its_dev_setup_searches`; `E2E::test_the_posix_launcher_checks_the_window_on_its_first_floor_interpreter` |
| it exits nonzero with guidance when none resolves | `E2E::test_the_posix_launcher_checks_the_window_on_its_first_floor_interpreter`; `E2E::test_the_windows_launcher_checks_the_window_on_its_interpreter_before_starting` (each asserts the no-interpreter guidance and a nonzero exit) |
| it runs the window check on that interpreter, starting nothing when it refuses | the same two |
| it exports the token in the successor-token variable for the session-start take | `E2E::test_the_windows_launcher_runs_the_guards_claude_step_in_the_root`; `CG::test_the_successor_takes_the_lease_through_pt_coordinator_take` |
| it starts the agent tool with the prompt as one argument, the POSIX one in a new terminal | `E2E::test_the_posix_launcher_runs_claude_in_the_root_with_the_prompt` |
| the Windows one through the guard's prompt-file step, which invokes the tool with the extracted prompt | `E2E::test_the_windows_launcher_runs_the_guards_claude_step_in_the_root`; `CG::test_exec_claude_passes_the_prompt_as_one_argument` |
| the prompt-file step exits with that tool's own exit code (new) | `CG::test_the_prompt_file_step_exits_with_the_agent_tools_own_code` (new) |
| a session start presenting a successor token the lease did not record is recorded as a refused take (new) | `CG::test_the_relaunched_successor_takes_the_lease_at_session_start` (gains TC-318's tag) |
| the guard's command line dispatches the guard operations | `E2E::test_the_guard_cli_takes_requests_releases_and_clears` |
| reopening a session with the context latch still set needs the operator's recorded clear | `BW::test_reopening_the_same_session_with_both_drains_needs_the_operators_clear` |
| the take, release, clear, relaunch request, hand-back and status operations exit 0 when they succeed | `E2E::test_the_guard_cli_takes_requests_releases_and_clears`; `CG::test_the_hand_back_command_line_maps_its_result_to_the_exit_code` |
| the window check among them (new): 1 inside an armed window, 0 after it | `BW::test_the_window_check_subcommand_exits_nonzero_inside` (already tagged TC-318) |
| one that refuses prints its reason on standard error after the guard's prefix and exits 1 | `E2E::test_the_guard_cli_takes_requests_releases_and_clears`; `CG::test_the_hand_back_command_line_maps_its_result_to_the_exit_code` |
| a usage error exits 2 | `E2E::test_the_guard_cli_takes_requests_releases_and_clears` (a release with no reason) |
| the hook operation exits 0 whatever it reads | `E2E::test_the_hook_cli_reads_stdin_and_prints_its_output` |

**LLR-322** (CLARITY; an E row, amended outside the group's constraining rows;
detail 1,368 to 1,780 characters). It constrains no interface and is verified by
TC-345. IF-280's and IF-281's bodies stated the guard's hooks command, whose
state and consent are LLR-322's (SR-032), more closely than LLR-322 does: the
reading prints the state's word and exits 0, or 1 at occupied; a machine-local
settings file that cannot be read or parsed is occupied; the guard's own offer
refuses without a terminal (naming the consent step, exit 1), writes nothing and
prints one skip line after a no (exit 0), exits 0 after a yes whose re-read is
on, and exits 1 after an install that fails or does not read on. They go to
LLR-322 rather than LLR-301, the constraining row, because LLR-301's parents
(SR-230, SR-229) cover the relaunch and the admission, not the hooks reading
and its offer; plan 3.2's E rule ("where it does not [state it], added to that
row"). No clause is corrected and none is cut. Parent: SR-032; no new clause
narrows it. Clause to test (TC-345; its evidence and function tags):

| Clause | Test |
|---|---|
| the state over the example and the machine-local settings is none, absent, on or occupied, each guard event checked by the guard's command name | `CG::test_the_hooks_reading_is_none_absent_on_or_occupied`; `CG::test_a_user_command_ending_in_the_guards_name_reads_as_the_guards` |
| the guard's hooks reading prints that state's word (new) | `RD::test_the_hooks_command_reports_each_state_and_writes_nothing` (each state); `BW::test_the_hook_opt_in_with_no_guard_hooks_changes_nothing` (none); `BW::test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written` (occupied) |
| and exits 0, or 1 at occupied (new) | `RD::test_the_hooks_command_reports_each_state_and_writes_nothing`; `BW::test_each_occupied_shape_refuses_and_writes_nothing` (its command-line route); `BW::test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written`; `BW::test_the_hook_opt_in_with_no_guard_hooks_changes_nothing` |
| a missing machine-local file, or all missing guard events, is absent | `CG::test_the_hooks_reading_is_none_absent_on_or_occupied` (absent file, empty object, events as empty lists) |
| a parsed null is occupied | `BW::test_each_occupied_shape_refuses_and_writes_nothing` (a null document, a null event) |
| a settings file that cannot be parsed is occupied (new) | `BW::test_each_occupied_shape_refuses_and_writes_nothing` (an unparseable file); `CG::test_the_hooks_reading_is_none_absent_on_or_occupied` (unparseable) |
| or cannot be read (new) | `BW::test_a_settings_file_that_cannot_be_read_reads_occupied_and_nothing_is_written` (new) |
| at absent, the developer-setup offer and the lease take install only after a terminal yes | `CG::test_at_a_terminal_the_take_asks_installs_and_takes_after_a_yes_and_refuses_after_a_no`; `RD::test_at_a_terminal_a_yes_installs_every_guard_group_keeping_other_keys`; `BW::test_a_declined_or_empty_or_eof_answer_writes_nothing_and_asks_again` |
| after a no the guard's own offer writes nothing, prints one skip line and exits 0 (new) | `BW::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` (new) |
| after a yes whose re-read is on it exits 0 (new) | the same |
| at a terminal the shared consent question is displayed before its answer is read | `RD::test_the_cli_take_at_a_pseudo_terminal_asks_and_installs`; `RD::test_the_cli_take_at_a_windows_console_asks_and_installs` |
| the install is bound to the running interpreter and keeps every other key and event | `BW::test_an_absent_install_binds_every_group_and_keeps_other_keys` |
| each route goes on only when a re-read reads on | `CG::test_a_consented_install_whose_write_fails_refuses_the_take` (its partial-file parameter); `BW::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` |
| without a terminal the lease take refuses and names the consent step | `CG::test_with_the_hooks_absent_and_no_terminal_the_take_refuses_naming_dev_setup`; `E2E::test_the_cli_take_with_the_hooks_absent_and_no_terminal_refuses` |
| and the guard's own offer refuses naming it, exiting 1 (new) | `BW::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` |
| on Windows a character device that is not a console is no terminal | `CG::test_a_stdin_on_the_null_device_is_no_terminal` |
| at occupied every route writes nothing and names the file, events, commands and fix | `BW::test_each_occupied_shape_refuses_and_writes_nothing`; `BW::test_a_user_command_beside_the_guards_reads_occupied_and_nothing_is_written`; `CG::test_an_occupied_slot_refuses_the_take`; `RD::test_an_occupied_slot_is_reported_and_never_offered` |
| a consented install that fails or re-reads other than on: the lease take refuses without recording a holder | `CG::test_a_consented_install_whose_write_fails_refuses_the_take` |
| and the guard's own offer exits 1 (new) | `CG::test_a_failed_offer_names_the_file_the_error_and_the_fix` (a failed write); `BW::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` (an install that does not read on) |
| each refusal names the file, error and fix | `CG::test_a_consented_install_whose_write_fails_refuses_the_take`; `CG::test_a_failed_offer_names_the_file_the_error_and_the_fix`; `BW::test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` |
| the developer-setup offer reports that refusal as missing | `RD::test_at_a_windows_console_a_failed_install_names_the_file_error_and_fix`; `RD::test_at_a_real_terminal_a_failed_install_names_the_file_error_and_fix` |
| a failed reader is reported missing, never none | `RD::test_a_failing_or_silent_hooks_reader_is_reported_missing_never_none` |
| no re-enable path exists | `BW::test_the_hooks_command_refuses_enable`; `CG::test_guard_hooks_holds_no_merge_or_ownership_code` |
| in this repository the committed settings hold no guard group, and the inert example declares every guard group at the repository guard path | `CG::test_the_guard_hooks_are_this_repos_opt_in_not_its_tracked_settings` |
| developer setup reports the state and, when absent, where it is offered | `RD::test_this_repos_readiness_report_names_the_hooks_opt_in` |

**Cases amended** (text only, each `Accepted`): TC-318's method gains the window
check among the command line's operations, the prompt-file step's exit code and
the refused take's record, and its subcommand and event names are scrubbed
("take, request-relaunch, handback" to "lease take, relaunch request,
hand-back"; "window-check" and "SessionEnd" to "the window check" and "the
session-end handling"); its expected states the three new clauses (method 830
to 1,077 characters, expected 209 to 468). TC-345's method gains the unreadable
and unparseable settings file, the hooks reading's exit code and the guard's own
offer with no terminal, after a no and after an install that does not read on;
its expected states each (method 326 to 600, expected 1,296 to 1,762). No case
states a clause another row owns.

The constraining rows this group does **not** amend (every clause of their
bodies M, E, F, S, C or D7, or A in another row): LLR-300 (IF-271, IF-274,
IF-275) and LLR-564 (IF-274, IF-275). LLR-423 is quoted as an E row (IF-271's
caller), not touched.

### 2.3 Group 1's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| with no terminal the install reads absent instead of refusing | `test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` | `AssertionError: assert 0 == 1` | 1 failed in 0.80s |
| the offer prints nothing after a no | `test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` | `AssertionError: assert '' == '  - skipped ...was changed\n'` | 1 failed in 0.75s |
| the offer's refusal exits 0 | `test_the_hooks_offer_exits_0_after_a_yes_or_a_no_and_1_without_a_terminal` | `AssertionError: assert 0 == 1` | 1 failed in 0.61s |
| a settings file that cannot be read raises instead of reading occupied | `test_a_settings_file_that_cannot_be_read_reads_occupied_and_nothing_is_written` | `PermissionError: [Errno 13] Permission denied: 'D:\\rt1025\\bt\\brk3\\test_a_settings_file_that_cann0\\repo\\.claude\\settings.local.json'` | 1 failed in 0.55s |
| the prompt-file step returns 0 whatever the agent tool returns | `test_the_prompt_file_step_exits_with_the_agent_tools_own_code` | `AssertionError: assert 0 == 7` | 1 failed in 0.80s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 1 commit" -->

### 2.4 Group 1's items for the coordinator

- **D7 proposed** (one): IF-275's "naming why" (a refused unreadable shell line's
  reason names the cause the shell reader gives). An error message's wording, the
  kind granted for slice 2's IF-169: LLR-564 already states, and the unreadable-
  line test drives, that the reason names the window's end and says the line
  cannot be read; the cause beside it is the shell reader's own message, which no
  consumer acts on and no test asserts. Kept as docstring prose "(pending the
  coordinator's ruling)". Not a purity clause.
- **X**: none. **CLARITY cuts**: none. **Brought back**: none.
- **An E row amended outside the group**: LLR-322 (the guard hooks' reading and
  consent, SR-032; verified by TC-345, constraining no interface) gains six
  clauses from IF-280's and IF-281's bodies, because LLR-301's parents (SR-230,
  SR-229) do not cover the hooks reading and its offer. The alternative is to put
  them in LLR-301 with SR-032 added to its parents, or to give IF-280 and IF-281
  a `constrains` link from LLR-322 (a routed traced change); neither is done.
- **SR amendments needed** (the eighteenth sitting's lesson): none. No clause
  added to LLR-301 or LLR-322 states an applies-when, precondition, exception or
  scope; SR-230, SR-229 and SR-032 were each read.
- **Form choices to confirm**: IF-274's and IF-275's forms name the agent tool's
  own JSON keys (its hook input's and response's), as the old cells did: they are
  the far party's tokens, not names the kit's scripts define, and neither row is a
  `call` row. IF-278's form names the environment variable, as an env form does.
  IF-280's form now lists the launcher's prompt-file operation, which the parser
  takes though its help leaves it out (the old body omitted it). IF-281's form
  adds the prompt-file step's code: it exits with the agent tool's own code, so
  the alphabet is not 0, 1 and 2 alone.
- **Found, not fixed**: TC-340's expected states that the guard command in
  injected instructions runs on the hook's own interpreter and the guard file's
  own absolute path, as typed in Bash and in PowerShell; no row TC-340 verifies
  (LLR-301, SR-230) states it, and no other design row does. TC-340 is not
  touched here.
- **Pins**: none. No test reads these bodies' prose or these interfaces' cells
  (`tests/test_frame_context.py` names IF-274, IF-275, IF-280 and IF-281 by id
  only); the guard's `--help` is argparse's fixed description, not the module
  docstring, so no help text changes; no twin copy of `coordinator_guard.py`'s
  docstring ships.
- **Smoke tier**: three new tests, all in smoke modules
  (`tests/test_blackout_window.py`, `tests/test_coordinator_guard.py`).

## 3. Group 2: integration, the trunk step, the station, the landing rules and the commit hooks

### 3.1 The bodies

#### IF-080 (exit-code, CMP-008; LLR-140) in `project-trajectory/scripts/integrate.py`

Old body:

    this module's CLI is the local integration seam, and each
    subcommand's refusal is the contract. `claim` performs the serial trunk
    claim — a queued spec moves to `docs/work/active/<branch>/` in one
    bookkeeping commit and the branch is cut from that commit — refusing
    before it writes anything on a declared pause, a dirty path it must write,
    an existing branch, an unsafe branch name, a non-ordinary spec or an
    off-frontier row. The operator's notes (the operator-only paths) are never
    rewritten: the move's relink passes them by, so they are never a path the
    claim must write and never a reason it refuses.
    `refresh` runs the station refresh on a claimed branch, refusing before
    its checks an undeclared expected-failure marker or a tree whose test files hold it, naming
    each file and its count. `record-checks` commits a
    lane's staged work carrying a `commit` record, refusing before any
    checks run on missing hooks, an undeclared commit checks or expected-failure marker, a
    worktree that holds work the index does not, or a test file whose expected-failure
    marker count rose outside the round's test set or fell without the lane's
    last commit record over the same set naming it, and committing nothing on
    failing checks or a named test's failure. `integrate` is the
    serial fail-closed merge queue: a `--no-ff` merge onto a candidate
    worktree, the trunk step folded in, then the DECLARED checks on the composed
    tree — a missing or empty declaration, or any SKIP in it, refuses — and
    the verdict gate with git-derived freshness before the fast-forward-only
    trunk advance; a lane whose changed Done-when no verdict or operator ruling
    binds is refused (WI-841). `done-when-hold` refuses a staged close of such
    a lane (the pre-commit hook's step), and on trunk any staged change of a
    claim copy's Done-when no verdict or ruling binds (WI-921); an index
    delta or a current branch git cannot read is refused too, naming why.
    `audit` is the non-merge
    product-commit window check. The
    trunk only ever moves inside the slot, to a branch whose own checks passed on
    exactly the tree being advanced, and nothing here ever pushes. Every
    subcommand exits nonzero on refusal with the reason named; the caller
    needs no other channel to know what happened.

New form (the generated cell, joined): each command (claim, refresh, record-checks, integrate, done-when-hold, audit): 0 done, or nothing to do · 1 refused, flagged or left incomplete, the reason named on the error stream · 2 a command line the parser refuses

| Clause | Class | Disposition |
|---|---|---|
| "this module's CLI is the local integration seam, and each subcommand's refusal is the contract." | C | leaves the body; what the seam is |
| "`claim` performs the serial trunk claim —" | B | M, LLR-140: "The claim's trunk commit goes through the shared bookkeeping commit" |
| "a queued spec moves to `docs/work/active/<branch>/` in one bookkeeping commit" | B | M, LLR-140: "each spec's link-aware move into the work registry's active directory for the branch" |
| "and the branch is cut from that commit —" | B | A-T, LLR-140 gains "and the branch is cut at the claim commit before trunk advances"; driven by `tests/test_integrate.py::test_claim_moves_the_spec_commits_the_trunk_and_cuts_the_branch`; `tests/test_bookkeeping.py::test_a_drift_after_the_branch_cut_leaves_a_claim_the_next_one_re_cuts`; the row said the branch is cut before trunk advances but not where; the first test asserts the branch at the claim commit (module-tagged by TC-132); the second, which gains TC-132's tag, shows the branch cut while trunk has not advanced |
| "refusing before it writes anything on a declared pause," | B | M, LLR-140: "It then runs the claim's refusal ladder before anything is written: a tracked pause" |
| "a dirty path it must write," | B | M, LLR-140: "a dirty path in that scope refuses by name before any step or checkout write" |
| "an existing branch," | B | M, LLR-140: "an existing branch that is not an abandoned claim" |
| "an unsafe branch name," | B | M, LLR-140: "an unsafe branch name" |
| "a non-ordinary spec" | B | dropped as false of the code: the claim refuses no spec for its safety class: the arm that refused a class other than ordinary was deleted when admission became the dispatcher's, and the ladder reads no class (LLR-151: 'the claim no longer refuses a work item whose safety class is not ordinary'); tests/test_integrate.py::test_a_spine_claim_succeeds_on_an_idle_station claims a spine row. The spec rungs the ladder does run are LLR-140's: a queued spec that is not exactly one file with readable frontmatter, a spec reference that does not resolve, the id in the status page's hand-authored prose |
| "or an off-frontier row." | B | M, LLR-140: "and an id off the ready frontier" |
| "The operator's notes (the operator-only paths) are never rewritten: the move's relink passes them by, so they are never a path the claim must write and never a reason it refuses." | B | A-T, LLR-140 gains "The operator's notes file is never among the files the move relinks, so the claim neither rewrites it nor refuses over an edit to it."; driven by `tests/test_bookkeeping.py::test_the_claim_never_rewrites_a_dirty_operator_scratchpad_naming_its_spec`; the test gains TC-132's tag (its module is tagged by TC-145, the bookkeeping commit's case) |
| "`refresh` runs the station refresh on a claimed branch," | B | M, LLR-140: "a refresh (a branch, at the check tier given, else the full gate checks)" |
| "refusing before its checks an undeclared expected-failure marker" | B | E, LLR-368: "every unavailable declaration state names the declaration, key, and cause" |
| "or a tree whose test files hold it, naming each file and its count." | B | E, LLR-368: "Before either landing checks, the tree it checks refuse every marked test file with its count" |
| "`record-checks` commits a lane's staged work carrying a `commit` record," | B | E, LLR-207: "One producer writes every passed-checks record: it fixes the staged tree before the checks" |
| "refusing before any checks run on missing hooks," | B | E, LLR-207: "The record-checks route refuses before the checks when commit hooks are off" |
| "an undeclared commit checks or expected-failure marker," | B | E, LLR-207: "refuses before either checks when either required declaration is unavailable" |
| "a worktree that holds work the index does not," | B | E, LLR-207: "the worktree is dirty (including untracked files)" |
| "or a test file whose expected-failure marker count rose outside the round's test set or fell without the lane's last commit record over the same set naming it," | B | E, LLR-368: "A raised count passes only when its test set names the path; a lowered count on a present path passes only when a verified reference record covers the same test set and the set names the path" |
| "and committing nothing on failing checks or a named test's failure." | B | E, LLR-207: "refuses failing checks or one that leaves the index or worktree off that tree" |
| "`integrate` is the serial fail-closed merge queue:" | B | M, LLR-140: "failing checks park the candidate and stop the queue rather than composing past it" |
| "a `--no-ff` merge" | B | M, LLR-140: "Integrating a finished branch merges it without fast-forward and without committing" |
| "onto a candidate worktree," | B | dropped as false of the code: the integrator holds no candidate worktree: the station refresh merges trunk into the branch in the lane's own worktree, and the merge slot merges the refreshed branch onto trunk in the trunk checkout (tests/test_integrate_station.py::test_claim_build_and_integrate_end_to_end asserts no integrator-owned worktree is left and the trunk is the only registration) |
| "the trunk step folded in," | B | M, LLR-140: "folds the trunk step into the merge commit" |
| "then the DECLARED checks on the composed tree —" | B | M, LLR-140: "runs the declared checks at the declared tier on the composed tree" |
| "a missing or empty declaration," | B | M, LLR-140: "A missing stack profile or an empty product test declaration refuses the merge" |
| "or any SKIP in it, refuses —" | B | M, LLR-140: "read fail-closed (a nonzero exit or any SKIP line refuses)" |
| "and the verdict gate with git-derived freshness" | B | M, LLR-140: "The gate is governed by tree identity: a verdict counts only while it names the branch's current non-record tree at the work tip" |
| "before the fast-forward-only trunk advance;" | B | M, LLR-140: "A passing branch advances trunk fast-forward only" |
| "a lane whose changed Done-when no verdict or operator ruling binds is refused (WI-841)." | B | E, LLR-309: "The merge refusal ladder asks the same predicate after its close records and refuses an unblessed changed closed checklist." |
| "`done-when-hold` refuses a staged close of such a lane (the pre-commit hook's step)," | B | E, LLR-309: "The pre-commit done-when-blessed step invokes the staged-close arm, which refuses an index move out of active when the index contains no binding blessing." |
| "and on trunk any staged change of a claim copy's Done-when no verdict or ruling binds (WI-921);" | B | E, LLR-309: "On the trunk, an ordinary commit that changes a claimed specification's Done-when is judged against its parent and refuses without a binding blessing." |
| "an index delta or a current branch git cannot read is refused too, naming why." | B | E, LLR-307: "An unreadable staged change set or branch identity holds naming the failed read" |
| "`audit` is the non-merge product-commit window check." | B | M, LLR-140: "The audit reads the trunk's first-parent, non-merge commits since the window's base revision" |
| "The trunk only ever moves inside the slot," | B | dropped as false of the code: the claim advances trunk by its bookkeeping commit outside the merge slot (LLR-140: 'the branch is cut at the claim commit before trunk advances'), holding the dispatch lock, not the slot; only the advance onto a branch, and the intake mint that follows it, run inside the slot. The module docstring's closing line outside the body says the same and is left (found, not fixed) |
| "to a branch whose own checks passed on exactly the tree being advanced," | B | M, LLR-140: "runs the declared checks at the declared tier on the composed tree" |
| "and nothing here ever pushes." | B | A-N, LLR-140 gains "The integrator never pushes."; driven by `tests/test_bookkeeping.py::test_the_integrator_never_pushes`; a git push in the claim's branch cut |
| "Every subcommand exits nonzero on refusal with the reason named;" | B | M, LLR-140: "each of them, refusing, prints the reason and exits nonzero." |
| "the caller needs no other channel to know what happened." | C | leaves the body; rationale |

#### IF-154 (cli, CMP-008; LLR-140) in `project-trajectory/scripts/integrate.py`

Old body:

    the argv surface, one required subcommand deep. `--root`
    (default the cwd) precedes the subcommand; `claim` requires `--wi` (exactly
    one id; an empty value or a list in any separator is refused by name) and
    `--branch`; `refresh` requires `--branch` and
    takes `--tier` (default `all`, the full gate checks); `record-checks` requires
    `--branch` and `--checks commit` and takes `--message-file`, and its tests are
    the row's derived set, never an argument; `integrate` takes
    `--tier` alone and drains every finished claimed branch there is;
    `done-when-hold` takes nothing and judges the index; `audit`
    requires `--since`, the window's base revision. Nothing here accepts a
    remote, push or force option: the only repository it can move is `--root`.

New form (the generated cell, joined): [--root DIR] before one required command: claim --wi ID --branch NAME, ID one work-item id; refresh --branch NAME [--tier TIER]; record-checks --branch NAME --checks commit [--message-file PATH]; integrate [--tier TIER]; done-when-hold, taking no argument; or audit --since REV; no remote, push or force option

| Clause | Class | Disposition |
|---|---|---|
| "the argv surface, one required subcommand deep." | F | stays: the form; the grammar: one required command |
| "`--root`" | F | stays: the form |
| "(default the cwd)" | B | M, LLR-140: "runs one command against the repository root it is given, or the working directory" |
| "precedes the subcommand;" | F | stays: the form; the grammar's order |
| "`claim` requires `--wi`" | F | stays: the form |
| "(exactly one id;" | F | stays: the form; the option's value |
| "an empty value or a list in any separator is refused" | B | E, LLR-151: "empty or multi-item input refuses before any move, commit, branch or worktree" |
| "by name)" | B | M, LLR-140: "each of them, refusing, prints the reason and exits nonzero." |
| "and `--branch`;" | F | stays: the form |
| "`refresh` requires `--branch` and takes `--tier`" | F | stays: the form |
| "(default `all`, the full gate checks);" | B | A-N, LLR-140 gains "a refresh (a branch, at the check tier given, else the full gate checks)"; driven by `tests/test_integrate.py::test_the_command_line_runs_each_command_at_its_root_with_its_defaults`; the refresh's default tier is smoke; the merge queue's default tier is smoke; the root's default is the documentation directory |
| "`record-checks` requires `--branch` and `--checks commit` and takes `--message-file`," | F | stays: the form |
| "and its tests are the row's derived set, never an argument;" | B | E, LLR-207: "it reads the commit checks and derived test set from the lane's own declarations, with no default" |
| "`integrate` takes `--tier` alone" | F | stays: the form |
| "and drains every finished claimed branch there is;" | B | A-T, LLR-140 gains "integrate (every finished claimed branch in turn, at the check tier given, else the full gate checks)"; driven by `tests/test_integrate_station.py::test_the_pessimistic_sequence_runs_when_a_lane_loses_the_race`; `tests/test_integrate.py::test_a_refused_branch_stops_the_queue_before_the_next`; the first drains two finished branches through the command line (module-tagged by TC-132); the second, new, holds the queue's stop and its control, every finished branch merged when none is refused |
| "`done-when-hold` takes nothing" | F | stays: the form |
| "and judges the index;" | B | E, LLR-309: "which refuses an index move out of active when the index contains no binding blessing" |
| "`audit` requires `--since`, the window's base revision." | F | stays: the form |
| "Nothing here accepts a remote, push or force option:" | F | stays: the form; the grammar holds no such option |
| "the only repository it can move is `--root`." | B | M, LLR-140: "runs one command against the repository root it is given" |

#### IF-081 (exit-code, CMP-008; LLR-137) in `project-trajectory/scripts/trunk_step.py`

Old body:

    the serial trunk lane's exit alphabet, and there are only two
    letters in it. 0 is all clean — every selected operation finished, or found
    nothing to do, which is the same answer here because a second run on a
    clean trunk is a no-op. 1 is ANY failure, with the offending file named on
    stderr: a fragment that fails validation, an unreadable merge order (off
    git the order cannot be read and is never invented), or a generator that
    returned nonzero and stopped the rest. There is no partial success to
    report — the compile is all-or-nothing and the regen halts at the first
    failure — because a failing trunk lane must halt claiming rather than fail
    open. It never commits, so the caller reading this code owns what is left
    staged.

New form (the generated cell, joined): 0 every selected operation finished or found nothing to do · 1 a failure, the offending fragment or generator named on the error stream · 2 a command line the parser refuses

| Clause | Class | Disposition |
|---|---|---|
| "the serial trunk lane's exit alphabet," | F | stays: the form |
| "and there are only two letters in it." | B | dropped as false of the code: a command line the argument parser refuses exits 2 (an unknown option, for one); the form lists it, LLR-137 now states it (MEANING), and tests/test_trunk_step.py::test_a_command_line_the_step_cannot_parse_exits_2 drives it |
| "0 is all clean —" | F | stays: the form |
| "every selected operation finished, or found nothing to do," | B | M, LLR-137: "The step exits 0 when every selected operation finished or found nothing to do" |
| "which is the same answer here because a second run on a clean trunk is a no-op." | B | M, LLR-137: "A fragment-free run is a clean idempotent no-op." |
| "1 is ANY failure," | B | M, LLR-137: "and 1 on any other failure" |
| "with the offending file named on stderr:" | B | M, LLR-137: "naming the offending fragment or generator on its error stream" |
| "a fragment that fails validation," | B | M, LLR-137: "Every fragment is validated first" |
| "an unreadable merge order (off git the order cannot be read and is never invented)," | B | M, LLR-137: "and an adding commit required, on the checked-out history" |
| "or a generator that returned nonzero and stopped the rest." | B | E, LLR-142: "stopping loudly at the first failure" |
| "There is no partial success to report — the compile is all-or-nothing" | B | M, LLR-137: "the compile is all-or-nothing on any validation error" |
| "and the regen halts at the first failure —" | B | E, LLR-142: "stopping loudly at the first failure" |
| "because a failing trunk lane must halt claiming rather than fail open." | C | leaves the body; rationale |
| "It never commits," | B | M, LLR-137: "Never commits; the caller owns the commit." |
| "so the caller reading this code owns what is left staged." | B | M, LLR-137: "Never commits; the caller owns the commit." |

#### IF-155 (cli, CMP-008; LLR-137) in `project-trajectory/scripts/trunk_step.py`

Old body:

    the argv surface of the trunk step. `--root` (default the cwd)
    names the repository; `--compile-log` selects the fold and `--regen` the
    re-derivation, and NEITHER flag runs both — compile first, because it can
    move docs/log.md, which the generators then read. `--dry-run` applies to
    whichever operations are selected: each prints what it would do and writes
    nothing. No flag selects a subset of fragments or of generated families,
    and none of them commits.

New form (the generated cell, joined): [--root DIR] [--compile-log] [--regen] [--dry-run], the three flags taking no value

| Clause | Class | Disposition |
|---|---|---|
| "the argv surface of the trunk step." | F | stays: the form |
| "`--root`" | F | stays: the form |
| "(default the cwd)" | B | A-N, LLR-137 gains "The step runs against the repository root it is given, else the working directory."; driven by `tests/test_trunk_step.py::test_given_no_root_the_step_runs_in_the_working_directory`; the root's default is the documentation directory, not the working directory |
| "names the repository;" | F | stays: the form |
| "`--compile-log` selects the fold and `--regen` the re-derivation," | B | M, LLR-137: "Asked for the compile, the regeneration, or neither, which runs both with the compile first, the step runs exactly those" |
| "and NEITHER flag runs both — compile first," | B | M, LLR-137: "or neither, which runs both with the compile first" |
| "because it can move docs/log.md, which the generators then read." | C | leaves the body; rationale |
| "`--dry-run` applies to whichever operations are selected: each prints what it would do and writes nothing." | B | M, LLR-137: "a dry run prints what each selected operation would do and writes nothing" |
| "No flag selects a subset of fragments or of generated families," | F | stays: the form; the grammar holds no such flag |
| "and none of them commits." | B | M, LLR-137: "Never commits; the caller owns the commit." |

#### IF-156 (file, CMP-008; LLR-137) in `docs/log.d/README.md`

Old body:

    the log fragment drop-box. One `*.md` file per session named
    `<id>-<slug>.md` — a nonempty slug is what makes the name unique, and a
    unique name is what makes the medium conflict-free across parallel
    branches. A fragment must open with a `## ` heading of its own and may not
    claim one of `docs/log.md`'s reserved section headings (`## Sittings`,
    `## Decisions log`, `## Audit log`), and it must be COMMITTED: order is
    read from the commit that ADDED each file, oldest first with the filename
    breaking ties, so an uncommitted fragment has no position. Links are
    written relative to THIS directory and are rebased one level up as the
    fragment lands in `docs/log.md`; anchors, URLs and root-absolute targets
    are left exactly as written. Dotfiles are not fragments (`.gitkeep` holds
    the empty directory).

New form (the generated cell, joined): the log fragment drop-box, a directory of Markdown fragments: one file per session, named by its id, a hyphen and a nonempty slug; each opening with a second-level heading of its own, none of the log's three reserved section headings (Sittings, Decisions log, Audit log); its relative links written relative to the drop-box; a dotfile is not a fragment

| Clause | Class | Disposition |
|---|---|---|
| "the log fragment drop-box." | F | stays: the form |
| "One `*.md` file per session named `<id>-<slug>.md` —" | F | stays: the form; the name grammar, as a member of the artifact's own layout; the file name pattern is written in words |
| "a nonempty slug" | F | stays: the form |
| "is what makes the name unique, and a unique name is what makes the medium conflict-free across parallel branches." | C | leaves the body; rationale |
| "A fragment must open with a `## ` heading of its own" | B | M, LLR-137: "an opening second-level heading" |
| "and may not claim one of `docs/log.md`'s reserved section headings (`## Sittings`, `## Decisions log`, `## Audit log`)," | B | M, LLR-137: "a reserved log section heading refused" |
| "and it must be COMMITTED:" | B | M, LLR-137: "and an adding commit required, on the checked-out history" |
| "order is read from the commit that ADDED each file, oldest first with the filename breaking ties," | B | M, LLR-137: "in the order of the commits that added them, oldest first, with the file name breaking a tie" |
| "so an uncommitted fragment has no position." | C | leaves the body; consequence of the clause above |
| "Links are written relative to THIS directory" | F | stays: the form |
| "and are rebased one level up as the fragment lands in `docs/log.md`;" | B | M, LLR-137: "Relative links are rebased from the fragment directory to the log's" |
| "anchors, URLs and root-absolute targets are left exactly as written." | B | A-T, LLR-137 gains "a bare anchor, a URL and a root-absolute target left as written"; driven by `tests/test_trunk_step.py::test_relative_links_are_rebased_out_of_log_d`; `tests/test_rule_sync.py::test_the_fragment_link_rebase_is_the_spec_moves`; both tagged by TC-130 |
| "Dotfiles are not fragments" | B | M, LLR-137: "Dotfiles and the directory's own readme are not fragments and are never removed." |
| "(`.gitkeep` holds the empty directory)." | C | leaves the body; what the scaffold's dotfile is for |

#### IF-168 (file, CMP-008; LLR-137) in `docs/log.d/README.md`

Old body:

    what MUTATES this drop-box, and there are exactly two acts.
    A session ADDS one file under the fragment grammar and touches no other:
    the unique name is what keeps the medium conflict-free across parallel
    branches, so a branch's only write here is its own. `trunk_step.py
    --compile-log` REMOVES each fragment it compiled — the unlink runs in the
    working tree once every ordered fragment has been appended, all-or-nothing
    with the append, and the caller stages and commits the deletion; the step
    itself never commits. A refused compile writes nothing and leaves every
    fragment on disk, `--dry-run` names what it would fold and deletes
    nothing, and dotfiles and `README.md` are outside the fragment set and are
    never removed.

New form (the generated cell, joined): the log fragment drop-box's two writes: a session adds one fragment under the fragment grammar, and the trunk step's log compile removes each fragment it appended

| Clause | Class | Disposition |
|---|---|---|
| "what MUTATES this drop-box, and there are exactly two acts." | F | stays: the form |
| "A session ADDS one file under the fragment grammar" | F | stays: the form |
| "and touches no other:" | C | leaves the body; the requestor's own behaviour; no promise of this seam, and nothing checks it |
| "the unique name is what keeps the medium conflict-free across parallel branches, so a branch's only write here is its own." | C | leaves the body; rationale |
| "`trunk_step.py --compile-log` REMOVES each fragment it compiled —" | B | M, LLR-137: "fragments are deleted after the append" |
| "the unlink runs in the working tree once every ordered fragment has been appended," | B | M, LLR-137: "fragments are deleted after the append" |
| "all-or-nothing with the append," | B | M, LLR-137: "the compile is all-or-nothing on any validation error" |
| "and the caller stages and commits the deletion; the step itself never commits." | B | M, LLR-137: "Never commits; the caller owns the commit." |
| "A refused compile writes nothing and leaves every fragment on disk," | B | M, LLR-137: "a refused compile leaving the log unchanged and every fragment in place" |
| "`--dry-run` names what it would fold and deletes nothing," | B | M, LLR-137: "a dry run prints what each selected operation would do and writes nothing" |
| "and dotfiles and `README.md` are outside the fragment set and are never removed." | B | M, LLR-137: "Dotfiles and the directory's own readme are not fragments and are never removed." |

#### IF-093 (call, CMP-008; LLR-056) in `project-trajectory/scripts/kitlib/station.py`

Old body:

    the terminal-outcome vocabulary as CONSTANTS a render may
    import. `OUTCOME_DIRS` is the immutable mapping of declaring `docs/work/`
    status directory to the outcome it asserts — `complete` -> MERGED,
    `cancelled` -> CANCELLED, `partial` -> PARTIAL — and only those three: the
    open folders are absent on purpose, so a lane closing into one names no
    outcome and the merge slot refuses it. `CHECKS_PASSED` is the passed-checks
    record's label the refresh and `record-checks` share. Constants only — no call into a
    service, no write — and the module depends on nothing else in `scripts/`, which is what
    lets a view read the vocabulary without importing the coordinator that
    claims lanes, merges branches and moves specs. It is the same table the
    merge slot classifies a finished lane by, so the picture and the decision
    cannot drift apart.

New form (the generated cell, joined): request: one import of the station's outcome vocabulary; answer: a read-only mapping from each of the three terminal status directories to the outcome it asserts (complete to merged, cancelled to cancelled, partial to partial), no open directory among them, and the passed-checks record's label

| Clause | Class | Disposition |
|---|---|---|
| "the terminal-outcome vocabulary as CONSTANTS a render may import." | F | stays: the form; the request (an import) and the answer's kind |
| "`OUTCOME_DIRS` is" | S | a binding name: docstring prose outside the body |
| "the immutable mapping of declaring `docs/work/` status directory to the outcome it asserts — `complete` -> MERGED, `cancelled` -> CANCELLED, `partial` -> PARTIAL —" | F | stays: the form; the answer; the path becomes the directories' class |
| "and only those three: the open folders are absent" | F | stays: the form |
| "on purpose," | C | leaves the body; rationale |
| "so a lane closing into one names no outcome" | B | E, LLR-182: "answers None for BOTH ways the set fails to name one - naming no declared directory, and naming two" |
| "and the merge slot refuses it." | B | A-T, LLR-140 gains "a finished branch whose claimed spec landed in no terminal directory, or in more than one, names no outcome and is refused, nothing merged"; driven by `tests/test_integrate_admission.py::test_a_close_into_an_OPEN_folder_names_no_outcome_at_all`; `tests/test_integrate_admission.py::test_a_claimed_spec_that_landed_TWICE_names_no_outcome_either`; `tests/test_integrate_admission.py::test_a_claimed_spec_that_landed_nowhere_names_no_outcome`; the merge slot's own behaviour, a CMP-008 row in this group: no row stated it (LLR-144's 'any open folder=handback' is stale, found not fixed); the three tests are module-tagged by TC-132 |
| "`CHECKS_PASSED` is" | S | a binding name: docstring prose outside the body |
| "the passed-checks record's label" | F | stays: the form |
| "the refresh and `record-checks` share." | B | E, LLR-207: "One producer writes every passed-checks record" |
| "Constants only —" | F | stays: the form; the answer's kind |
| "no call into a service, no write —" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 and slice 3's import clauses (IF-056, IF-314): no consumer observes it and no test drives it. Checked true: importing the station module runs only imports of the standard library and of the package's own configuration and ladder modules, an enum class, a read-only mapping, string constants and one compiled pattern; the configuration module's and the ladder module's top levels hold only imports, constants and compiled patterns; reading either constant calls nothing |
| "and the module depends on nothing else in `scripts/`," | B | E, LLR-181: "and the package imports no sibling at all" |
| "which is what lets a view read the vocabulary without importing the coordinator that claims lanes, merges branches and moves specs." | C | leaves the body; rationale |
| "It is the same table the merge slot classifies a finished lane by," | B | M, LLR-056: "read from the outcome vocabulary by which the merge slot classifies a finished lane" |
| "so the picture and the decision cannot drift apart." | C | leaves the body; rationale |

#### IF-094 (call, CMP-008; LLR-056) in `project-trajectory/scripts/schedule.py`

Old body:

    the classification TABLES as read-only vocabulary.
    `_KIND_CONCURRENCY` maps a declared kind to `parallel` or
    `CONCURRENCY_EXCLUSIVE` and `_KIND_RANK` maps the same kinds to their
    integer order; the two are keyed alike and read from each other never, so a
    caller can derive the exclusive kinds in rank order instead of restating the
    list. Constants only: no call, no write, and a re-ruled kind moves every
    derived rendering with no second edit.

New form (the generated cell, joined): request: one import of the scheduler's classification tables; answer: the concurrency table, mapping each declared kind to parallel or exclusive, and the rank table, mapping the same kinds to their integer order

| Clause | Class | Disposition |
|---|---|---|
| "the classification TABLES as read-only vocabulary." | F | stays: the form |
| "`_KIND_CONCURRENCY`" | S | a binding name: docstring prose outside the body |
| "maps a declared kind to `parallel` or `CONCURRENCY_EXCLUSIVE`" | F | stays: the form; the answer; the exclusive value's constant name is S |
| "and `_KIND_RANK`" | S | a binding name: docstring prose outside the body |
| "maps the same kinds to their integer order;" | F | stays: the form |
| "the two are keyed alike" | F | stays: the form |
| "and read from each other never," | C | leaves the body; a design note no consumer observes (neither table is derived from the other); kept as docstring prose |
| "so a caller can derive the exclusive kinds in rank order instead of restating the list." | B | M, LLR-056: "the spine-barrier note lists the exclusive kinds read from the scheduler's classification tables, in rank order" |
| "Constants only:" | F | stays: the form; the answer's kind |
| "no call, no write," | B | E, LLR-058: "The derivation and its command write no file and start no process, and importing the scheduler runs nothing" |
| "and a re-ruled kind moves every derived rendering with no second edit." | C | leaves the body; consequence of reading the tables rather than restating them (LLR-056's clause above) |

#### IF-308 (call, CMP-008; LLR-358) in `project-trajectory/scripts/landing_rules.py`

Old body:

    the parent-first commit judgement, offered as a call.
    `staged_parent_first_lines(root)` judges the index against HEAD (and
    MERGE_HEAD during a merge) and `commit_parent_first_lines(root, rev)` one
    commit against every parent of its commit object; both return refusal
    lines, `[]` when the tree passes, and both read through
    `parent_first_lines(root, bases, head)`. A line names the tree (`the
    index:` or `commit <sha10>:`) and an accepted child (`Accepted` or
    `Founded`) left under a declared parent that is not accepted, where the
    child's or the parent's status differs from that row's status in some
    parent tree (an absent row counting as a value), with its own remedy
    (`kitlib.spine.parent_first_line`). A tree whose name list touches no
    carrier of the need, requirement, design or test registry is not read
    further. A name list git cannot produce, or a commit-side registry that
    is listed but cannot be read or does not parse, is a refusal line naming
    it, never a skip; a parent-side registry that fails either way counts
    every status as moved; an absent registry is no rows. No HEAD yet, or a
    root commit, is not judged. Reads two trees and writes nothing.

New form (the generated cell, joined): request: a repository root, for the commit being made; or a repository root and one commit; or a repository root and a tree, the index or a revision, for its registries alone; answer: refusal lines, each naming its tree and either an accepted child left under a parent that is not accepted, with the remedy, or a change list or registry the judgement could not read, none when the tree passes; or, for the registries, each tier's rows and the registries that failed to read

| Clause | Class | Disposition |
|---|---|---|
| "the parent-first commit judgement, offered as a call." | F | stays: the form; the request's kind |
| "`staged_parent_first_lines(root)`" | S | a binding name: docstring prose outside the body |
| "judges the index against HEAD (and MERGE_HEAD during a merge)" | B | M, LLR-358: "The staged check applies it to the staged tree against its current parent and the merge parent" |
| "and `commit_parent_first_lines(root, rev)`" | S | a binding name: docstring prose outside the body |
| "one commit against every parent of its commit object;" | B | M, LLR-358: "the lane-commit walk applies it to every lane commit against every commit parent" |
| "both return refusal lines, `[]` when the tree passes," | F | stays: the form |
| "and both read through `parent_first_lines(root, bases, head)`." | S | a binding name: docstring prose outside the body; the shared reader's name |
| "A line names the tree (`the index:` or `commit <sha10>:`)" | B | M, LLR-358: "It prefixes a staged finding with the index: and a committed finding with commit <sha10>:." |
| "and an accepted child (`Accepted` or `Founded`) left under a declared parent that is not accepted," | B | E, LLR-357: "It emits one finding for each child that claims acceptance whose declared parent does not" |
| "where the child's or the parent's status differs from that row's status in some parent tree" | B | M, LLR-358: "returns a parent-first finding only when its child or parent status moved against at least one parent" |
| "(an absent row counting as a value)," | B | A-N, LLR-358 gains "a row absent from a comparison tree counts as moved against it"; driven by `tests/test_parent_first.py::test_a_row_absent_from_a_comparison_tree_counts_as_moved_against_it`; a row the comparison tree lacks reads as unmoved |
| "with its own remedy" | B | E, LLR-357: "renders that finding as <child> (<status>) is accepted under <parent> (<status>), which is not: accept <parent> in its own acceptance act, or return <child> to Drafted" |
| "(`kitlib.spine.parent_first_line`)." | S | a binding name: docstring prose outside the body; the renderer's name |
| "A tree whose name list touches no carrier of the need, requirement, design or test registry is not read further." | B | M, LLR-358: "Once any spine carrier changes, the commit judgement reads all four spine tiers at both trees" |
| "A name list git cannot produce," | B | M, LLR-358: "It returns a refusal when it cannot list the relevant difference" |
| "or a commit-side registry that is listed but cannot be read or does not parse, is a refusal line" | B | M, LLR-358: "when it cannot read or parse a current-side carrier" |
| "naming it, never a skip;" | B | A-T, LLR-358 gains "or a refusal naming the carrier"; driven by `tests/test_parent_first.py::test_a_commit_side_registry_that_cannot_be_read_or_does_not_parse_is_refused_by_name`; the test asserts the registry's path in the line (tagged by TC-397) |
| "a parent-side registry that fails either way counts every status as moved;" | B | M, LLR-358: "counts every resulting status as moved when a comparison-side carrier cannot be read or parsed" |
| "an absent registry is no rows." | B | M, LLR-358: "treats an absent current-side carrier as no rows and an absent comparison-side carrier as no rows that make every current-side status moved" |
| "No HEAD yet, or a root commit, is not judged." | B | M, LLR-358: "It returns no parent-first refusal for a true first commit" |
| "Reads two trees" | B | dropped as false of the code: the judgement reads the tree it judges and every comparison tree: a staged commit during a merge reads three (the index, the current parent and the merge parent), and a merge commit is read with each of its parents |
| "and writes nothing." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 3's IF-091 ('Each reads git and writes nothing'), whose readers this judgement shares: no consumer observes it and no test drives it. Checked true: the closure is git's changed-name listing, revision parsing, the commit-object read of the parents, the registry blob reads through the carrier (the readers slice 3 traced for IF-091: show, ls-tree, cat-file, diff only), the pure parent-first rule and its line renderer; no write, rename, removal, directory creation or process other than those reads |

#### IF-297 (call, CMP-008; LLR-340) in `project-trajectory/scripts/kitlib/commit_hooks.py`

Old body:

    hooks_refusal(root) -> None | refusal text.
    None when the checkout's commit hooks are on; otherwise one line naming
    the cause found and the step that repairs it: for the hooks path, the
    setup step that turns them on (setup, or dev-setup where a repository
    carries no setup script) and the git command it runs; for a missing hook,
    restoring it; for a hook without its mode bit, making it executable.
    Every agent route calls it before any work and refuses on a text.

New form (the generated cell, joined): request: a checkout's root; answer: none when its commit hooks are on, otherwise one refusal line naming the cause found and the step that repairs it

| Clause | Class | Disposition |
|---|---|---|
| "hooks_refusal(root) -> None \| refusal text." | S | a binding name: docstring prose outside the body; the call's signature; the form keeps its request and answer in words |
| "None when the checkout's commit hooks are on;" | B | M, LLR-340: "returns no refusal only when the resolved hooks directory is the hooks directory at the top of the checkout or of the primary checkout and both commit hooks can run" |
| "otherwise one line naming the cause found and the step that repairs it:" | B | M, LLR-340: "otherwise it returns a refusal naming the detected cause and its repair" |
| "for the hooks path, the setup step that turns them on" | B | M, LLR-340: "activation for an unsuitable hooks path or unavailable Git answer" |
| "(setup, or dev-setup where a repository carries no setup script) and the git command it runs;" | B | A-T, LLR-340 gains "naming the setup step that turns the hooks on, or the developer setup where a repository carries no setup step, and the Git command both run"; driven by `tests/test_commit_hooks.py::test_unset_hooks_path_is_not_on`; `tests/test_commit_hooks.py::test_another_directory_is_not_on`; both assert the setup script, the developer setup and the Git command in the refusal (tagged by TC-370); the repair's wording is the kind slice 2's ruling granted as a docstring exception, but a test its case names drives it, so it is stated |
| "for a missing hook, restoring it;" | B | M, LLR-340: "restoration for a missing hook" |
| "for a hook without its mode bit, making it executable." | B | M, LLR-340: "executable-mode repair for an unrunnable hook" |
| "Every agent route calls it before any work and refuses on a text." | B | M, LLR-340: "Each route applies that result before it creates route-specific work" |

### 3.2 Group 2's rows and cases

**LLR-140** (MEANING; detail 4,133 to 4,268 characters: over 2,000). Gains: the
branch is cut **at the claim commit** before trunk advances (IF-080); the
operator's notes file is never among the files the claim's move relinks, so the
claim neither rewrites it nor refuses over an edit to it (IF-080); a finished
branch whose claimed spec landed in no terminal directory, or in more than one,
names no outcome and is refused, nothing merged (IF-093's merge-slot clause,
the slot being this CMP-008 row's); the refresh and the merge queue check at the
tier given, else the full gate checks, and the merge queue takes every finished
claimed branch in turn (IF-154); the integrator never pushes (IF-080).
**Corrected to the code (MEANING):** the window audit's allowed set lacked the
id watermark, which the code admits (a trunk commit raising the mark is not
flagged). **CLARITY cuts:** "cheapest first" (a rationale for the ladder's
order), "under that helper's isolation and install contract" (a statement about
another row: the bookkeeping commit's contract is LLR-151's), "so it passes its
own floor" (a rationale), "it is what the closing session did" (a rationale),
and the trailer's rationale ("the trailer's writer is best-effort, so a stamp
the evidence outruns is a missed stamp rather than a forgery, and understating
cannot buy a merge the round files do not already buy"). Parent: SR-156, which
names no audit set, notes file, push or tier default; nothing it states is
narrowed. Clause to test (TC-132: `tests/test_integrate.py`,
`tests/test_integrate_admission.py`, `tests/test_integrate_station.py` and
`tests/test_integrate_record_checks.py` module-tagged, the blessing node in its
evidence, and four tests gaining its tag; TC-205's verdict-record nodes; TC-317's
and TC-370's guard and floor nodes):

| Clause | Test |
|---|---|
| with the guard enabled, a claim off the dispatcher's route meets the guard's refusal first | `tests/test_coordinator_guard.py::test_the_crossing_replys_claim_refuses_with_no_hook_run`; `tests/test_coordinator_guard.py::test_only_the_claim_consults_the_guard_so_close_out_passes` (TC-317) |
| with the guard off, no refusal | `tests/test_coordinator_guard.py::test_off_means_off_claims_pass_and_hooks_do_nothing` (TC-317) |
| the live dispatcher's route (holding the dispatch lock) is not guarded | `tests/test_coordinator_guard.py::test_the_live_dispatchers_claim_route_is_untouched` (TC-317) |
| no coordinator lease | `tests/test_coordinator_guard.py::test_with_no_lease_held_a_claim_refuses_naming_the_take` (gains TC-132's tag) |
| a caller other than the lease holder | `tests/test_coordinator_guard.py::test_a_non_holders_claim_refuses_naming_the_holder_and_the_release` (gains TC-132's tag) |
| a latched or threshold-crossing holder | `tests/test_coordinator_guard.py::test_the_crossing_replys_claim_refuses_via_the_pre_tool_use_reading`; `tests/test_coordinator_guard.py::test_the_crossing_replys_claim_refuses_with_no_hook_run` (TC-317) |
| the ladder runs before anything is written: a tracked pause | `tests/test_integrate.py::test_claim_refuses_while_the_tracked_pause_is_present` |
| an existing branch that is not an abandoned claim | `tests/test_integrate.py::test_claim_refuses_when_the_branch_already_exists`; `tests/test_integrate.py::test_a_crashed_claim_leaves_an_orphan_branch_the_next_claim_re_cuts` (the abandoned claim is re-cut) |
| an unsafe branch name | `tests/test_integrate.py::test_claim_refuses_a_branch_name_that_is_not_a_flat_claim_dir` |
| a queued spec that is not exactly one file with readable frontmatter | `tests/test_integrate.py::test_the_claim_refuses_a_queued_spec_that_is_not_one_file_with_readable_frontmatter` (new: no test drove the rung through the claim; none, two and no frontmatter) |
| a spec reference that does not resolve | `tests/test_integrate.py::test_claim_refuses_a_specref_that_does_not_resolve` |
| the id in the status page's hand-authored prose | `tests/test_integrate.py::test_claim_refuses_when_status_md_hand_prose_names_the_claimed_id` |
| an id off the ready frontier | `tests/test_integrate.py::test_claim_refuses_a_wi_that_is_not_on_the_ready_frontier` |
| the claim's trunk commit goes through the shared bookkeeping commit | `tests/test_integrate.py::test_claim_moves_the_spec_commits_the_trunk_and_cuts_the_branch` (the bookkeeping subject) |
| scoped to the spec's link-aware move into the branch's active directory, every file it relinks and the regeneration's writes | `tests/test_integrate.py::test_claim_runs_the_link_aware_move_ritual`; `tests/test_integrate.py::test_claim_moves_the_spec_commits_the_trunk_and_cuts_the_branch` |
| a dirty path in that scope refuses by name before any write | `tests/test_integrate.py::test_claim_refuses_a_dirty_path_it_must_write` |
| the branch is cut at the claim commit (new: "at the claim commit") | `tests/test_integrate.py::test_claim_moves_the_spec_commits_the_trunk_and_cuts_the_branch` (branch tip equals the claim commit) |
| before trunk advances | `tests/test_bookkeeping.py::test_a_drift_after_the_branch_cut_leaves_a_claim_the_next_one_re_cuts` (gains TC-132's tag: the cut branch exists while trunk did not advance) |
| the operator's notes file is never relinked, rewritten or a reason to refuse (new) | `tests/test_bookkeeping.py::test_the_claim_never_rewrites_a_dirty_operator_scratchpad_naming_its_spec` (gains TC-132's tag) |
| a claimed branch is finished when its tip holds no spec in its active directory | `tests/test_integrate.py::test_finished_is_the_move_to_complete_not_a_state_file` |
| a finished branch naming no outcome or two is refused, nothing merged (new) | `tests/test_integrate_admission.py::test_a_close_into_an_OPEN_folder_names_no_outcome_at_all`; `tests/test_integrate_admission.py::test_a_claimed_spec_that_landed_TWICE_names_no_outcome_either`; `tests/test_integrate_admission.py::test_a_claimed_spec_that_landed_nowhere_names_no_outcome` |
| integrating merges without fast-forward and without committing, folding the trunk step in | `tests/test_integrate_station.py::test_the_refresh_merges_trunk_in_regenerates_checks_then_commits` |
| the declared checks at the declared tier on the composed tree | `tests/test_integrate_station.py::test_claim_build_and_integrate_end_to_end`; `tests/test_integrate_station.py::test_the_checks_stage_key_reaches_check_py` |
| independent steps run concurrently; read fail-closed: a nonzero exit or any skipped step refuses | `tests/test_integrate.py::test_the_landing_checks_run_every_step_concurrently_and_read_fail_closed` (new: no test drove the concurrency or the skip refusal); `tests/test_integrate_station.py::test_failing_landing_checks_commit_nothing_and_leave_the_branch_clean` (nonzero) |
| the verdict gate at the declared review-rounds count | `tests/test_integrate_admission.py::test_verdict_is_not_required_at_review_policy_zero`; `tests/test_integrate_admission.py::test_a_required_verdict_absent_from_the_branch_refuses_by_name`; `tests/test_verdict_record.py::test_policy_two_requires_both_independent_verdicts` |
| over the branch's own round files | `tests/test_verdict_record.py::test_a_logged_reviewer_round_naming_this_tree_clears_the_gate` |
| a fresh full-lane round in either mode, or a final round only with retention on and the final reviewer persisted | `tests/test_verdict_record.py::test_a_final_round_clears_the_gate_only_with_both_dials_on`; `tests/test_verdict_record.py::test_in_persisted_mode_the_final_reviewers_resumed_round_clears_the_gate`; `tests/test_verdict_record.py::test_in_fresh_mode_a_resumed_full_round_still_holds_the_gate` |
| its scope from the lane's recorded claim base to the reviewed commit | `tests/test_verdict_record.py::test_the_gate_range_survives_a_trunk_refresh`; `tests/test_verdict_record.py::test_with_no_base_nothing_is_judged_and_only_a_verdict_judges` |
| a narrow round and a retained full round never admit | `tests/test_verdict_record.py::test_a_lane_with_only_narrow_rounds_does_not_clear_the_gate`; `tests/test_verdict_record.py::test_a_full_round_from_a_retained_session_does_not_clear_the_gate`; `tests/test_verdict_record.py::test_a_retained_full_round_never_clears_the_gate_in_persisted_mode` |
| governed by tree identity: a verdict counts only while it names the current non-record tree; no ordering rule, no time comparison | `tests/test_verdict_record.py::test_a_round_that_judged_an_earlier_tree_does_not_count`; `tests/test_verdict_record.py::test_a_record_only_commit_after_the_round_leaves_it_governing`; `tests/test_integrate_station.py::test_the_mechanical_refresh_does_not_stale_a_good_verdict` |
| an unreadable claim commit holds by name | `tests/test_verdict_record.py::test_a_lane_with_no_claim_commit_holds_and_names_it` |
| a narrow-only lane never clears | `tests/test_verdict_record.py::test_a_lane_with_only_narrow_rounds_does_not_clear_the_gate` |
| a phase whose latest round is invalid holds by name | `tests/test_verdict_record.py::test_a_partial_or_refusable_round_file_does_not_clear_the_gate` |
| an adjudication lane's owing a verdict is the dial, read through the scheduler's one function | `tests/test_verdict_record.py::test_the_dial_decides_when_an_adjudication_owes_a_round`; `tests/test_verdict_record.py::test_a_committing_adjudication_schedules_its_round_under_the_dial`; `tests/test_verdict_record.py::test_an_adjudication_lane_owing_no_round_merges_with_no_verdict_file` |
| over the same input: one declared precedence, terminal first | `tests/test_verdict_record.py::test_the_scheduler_and_the_gate_read_one_spec_copy` |
| the trailer: the newest at the tree under judgement | `tests/test_verdict_record.py::test_the_newest_trailer_at_a_tree_governs_the_cross_check` |
| refusing on a differing verdict word | `tests/test_verdict_record.py::test_a_trailer_contradicting_the_rounds_refuses` |
| or a round count above the evidence | `tests/test_verdict_record.py::test_a_trailer_OVERSTATING_the_governing_round_count_refuses` |
| never on one below it | `tests/test_verdict_record.py::test_a_trailer_UNDERSTATING_the_governing_round_count_does_not` |
| a passing branch advances trunk fast-forward only and is deleted | `tests/test_integrate_station.py::test_claim_build_and_integrate_end_to_end` |
| a failing candidate is parked | `tests/test_integrate_station.py::test_failing_landing_checks_commit_nothing_and_leave_the_branch_clean` |
| the audit: first-parent non-merge commits since the base; a path outside the allowed set flags its commit | `tests/test_integrate_admission.py::test_audit_flags_a_non_merge_trunk_commit_touching_product_paths`; `tests/test_integrate_admission.py::test_audit_allows_product_changes_that_arrive_by_a_no_ff_merge` |
| allowed: the work registry, the fragments, the log | `tests/test_integrate_admission.py::test_audit_passes_a_window_of_bookkeeping_commits_only` |
| the id watermark (corrected) | `tests/test_integrate_admission.py::test_audit_passes_a_trunk_commit_raising_the_id_watermark` (new) |
| the declared generated set | `tests/test_integrate_admission.py::test_audit_passes_a_trunk_commit_of_every_regen_output_under_the_shipped_list` |
| a missing stack profile or an empty product test declaration refuses the merge | `tests/test_integrate_admission.py::test_an_absent_stack_ini_is_a_refusal`; `tests/test_integrate_admission.py::test_a_declared_but_empty_test_command_is_a_refusal`; `tests/test_integrate_station.py::test_integrate_refuses_and_holds_the_trunk_when_the_checks_are_undeclared` |
| failing checks stop the queue rather than composing past it | `tests/test_integrate.py::test_a_refused_branch_stops_the_queue_before_the_next` (new: no test drove the stop) |
| the commit-floor refusal precedes the guard and the dispatch lock | `tests/test_hooks_on_routes.py::test_the_hooks_refusal_comes_before_the_coordinator_guards`; `tests/test_hooks_on_routes.py::test_claim_refuses_a_hookless_checkout_first` (TC-370) |
| the command line runs one command against the root given, or the working directory | `tests/test_integrate.py::test_the_command_line_runs_each_command_at_its_root_with_its_defaults` (new); `tests/test_integrate_station.py::test_integrate_is_a_noop_when_no_claimed_branch_has_finished` |
| a claim (one id and a branch) | `tests/test_integrate.py::test_a_multi_item_claim_refuses_before_any_state_change` |
| a refresh at the tier given, else the full gate checks (new: the default) | `tests/test_integrate.py::test_the_command_line_runs_each_command_at_its_root_with_its_defaults` (new); `tests/test_integrate_station.py::test_the_refresh_cli_is_the_lane_side_entry_point` |
| record checks (a branch and the commit check set) | `tests/test_integrate_record_checks.py::test_the_record_checks_cli_is_the_route_a_builder_calls` |
| integrate: every finished claimed branch in turn (new) | `tests/test_integrate_station.py::test_the_pessimistic_sequence_runs_when_a_lane_loses_the_race` (two branches, one run); `tests/test_integrate.py::test_a_refused_branch_stops_the_queue_before_the_next` (the control: both, then the audit) |
| at the tier given, else the full gate checks (new) | `tests/test_integrate.py::test_the_command_line_runs_each_command_at_its_root_with_its_defaults` (new) |
| the Done-when hold | `tests/test_done_when_blessing.py::test_an_edit_with_no_verdict_holds_the_dispatch_and_the_close` |
| the audit (the window's base) | `tests/test_integrate.py::test_the_command_line_runs_each_command_at_its_root_with_its_defaults` (new) |
| each, refusing, prints the reason and exits nonzero | `tests/test_integrate.py::test_claim_refuses_while_the_tracked_pause_is_present` (claim); `tests/test_integrate_station.py::test_the_refresh_cli_is_the_lane_side_entry_point` (refresh); `tests/test_integrate_record_checks.py::test_the_record_checks_cli_is_the_route_a_builder_calls` (record checks); `tests/test_integrate_station.py::test_integrate_refuses_and_holds_the_trunk_when_the_checks_are_undeclared` (integrate); `tests/test_done_when_blessing.py::test_an_edit_with_no_verdict_holds_the_dispatch_and_the_close` (the hold); `tests/test_integrate_admission.py::test_audit_flags_a_non_merge_trunk_commit_touching_product_paths` (the audit) |
| the integrator never pushes (new) | `tests/test_bookkeeping.py::test_the_integrator_never_pushes` (new, tagged TC-132: no git invocation in the integrator or a kit module it imports names the push subcommand) |

**LLR-137** (MEANING; detail 1,361 to 1,470). Gains: a bare anchor, a URL and a
root-absolute target are left as written when a fragment's links are rebased
(IF-156); the step runs against the repository root it is given, else the
working directory (IF-155). **Corrected (MEANING):** "1 on any failure" read a
command line the parser refuses as exit 1, while it exits 2; the row now says 2
for that and 1 for any other failure (IF-081's "only two letters" is X).
**CLARITY cuts:** "The artifact-regen half is LLR-142." (a statement about
another row) and "since it can move the log the generators read" (a rationale;
the order itself stays, driven). Parents SR-170 and SR-173 state neither exit
codes nor link forms; nothing is narrowed. Clause to test (TC-130: the
function-tagged nodes of `tests/test_trunk_step.py` and
`tests/test_rule_sync.py`):

| Clause | Test |
|---|---|
| compiles the fragments into the log through the log's shared appender | `tests/test_trunk_step.py::test_fragments_are_appended_through_the_shared_log_appender` |
| in the order of the adding commits, oldest first | `tests/test_trunk_step.py::test_fragments_compile_in_git_order_and_are_deleted` |
| the file name breaking a tie | `tests/test_trunk_step.py::test_fragments_added_by_one_commit_fold_in_file_name_order` |
| every fragment validated first: its name shape | `tests/test_trunk_step.py::test_one_bad_fragment_blocks_the_whole_batch` |
| an opening second-level heading | `tests/test_trunk_step.py::test_missing_heading_is_rejected` |
| a reserved section heading refused | `tests/test_trunk_step.py::test_reserved_section_headings_are_rejected` |
| an adding commit required on the checked-out history | `tests/test_trunk_step.py::test_uncommitted_fragment_is_a_loud_error` |
| or, while a merge is composed, on the branch being merged | `tests/test_trunk_step.py::test_a_merge_staged_fragment_compiles_from_merge_head_history` |
| relative links rebased from the fragment directory to the log's | `tests/test_trunk_step.py::test_relative_links_are_rebased_out_of_log_d`; `tests/test_rule_sync.py::test_the_fragment_link_rebase_is_the_spec_moves` |
| a bare anchor, a URL and a root-absolute target left as written (new) | `tests/test_trunk_step.py::test_relative_links_are_rebased_out_of_log_d`; `tests/test_rule_sync.py::test_the_fragment_link_rebase_is_the_spec_moves` |
| fragments deleted after the append | `tests/test_trunk_step.py::test_fragments_compile_in_git_order_and_are_deleted` |
| all-or-nothing on any validation error, the log unchanged and every fragment in place | `tests/test_trunk_step.py::test_one_bad_fragment_blocks_the_whole_batch`; `tests/test_trunk_step.py::test_uncommitted_fragment_is_a_loud_error` |
| dotfiles and the directory's readme are not fragments and never removed | `tests/test_trunk_step.py::test_fragments_compile_in_git_order_and_are_deleted` (the dotfile stays); `tests/test_trunk_step.py::test_the_directorys_readme_is_its_declaration_home_not_a_fragment` |
| never commits; the caller owns the commit | `tests/test_trunk_step.py::test_the_log_compile_never_commits_the_caller_owns_the_commit` |
| a fragment-free run is a clean idempotent no-op | `tests/test_trunk_step.py::test_no_fragments_is_a_clean_idempotent_noop`; `tests/test_trunk_step.py::test_second_run_is_idempotent` |
| runs against the root given, else the working directory (new) | `tests/test_trunk_step.py::test_given_no_root_the_step_runs_in_the_working_directory` (new) |
| asked for the compile, the regeneration or neither (both, compile first), runs exactly those | `tests/test_trunk_step.py::test_the_step_runs_the_operations_it_is_asked_for_compile_first` |
| a dry run prints each selected operation's plan and writes nothing | `tests/test_trunk_step.py::test_dry_run_plans_both_operations_without_writing` |
| exits 0 when every selected operation finished or found nothing to do | `tests/test_trunk_step.py::test_no_fragments_is_a_clean_idempotent_noop`; `tests/test_trunk_step.py::test_dry_run_plans_both_operations_without_writing` |
| 2 on a command line it cannot parse (corrected) | `tests/test_trunk_step.py::test_a_command_line_the_step_cannot_parse_exits_2` (new) |
| 1 on any other failure, naming the fragment or generator on the error stream | `tests/test_trunk_step.py::test_uncommitted_fragment_is_a_loud_error` (fragment); `tests/test_trunk_step.py::test_regen_fails_loudly_on_a_broken_generator` (generator) |
| a failed compile stops the step before the regeneration | `tests/test_trunk_step.py::test_the_step_runs_the_operations_it_is_asked_for_compile_first` |

**LLR-358** (CLARITY; detail 1,201 to 1,303). Gains: the refusal for a
current-side carrier it cannot read or parse **names the carrier** (IF-308's
"naming it"); a row absent from a comparison tree counts as moved against it
(IF-308's "an absent row counting as a value"). Parent SR-246 states the refusal
and "an absent comparison-side registry as no rows that make every current-side
status moved"; an absent row is the same rule at row grain, so nothing is
narrowed. Clause to test (TC-397: the function-tagged nodes of
`tests/test_parent_first.py` and `tests/test_parent_first_git.py`):

| Clause | Test |
|---|---|
| once any spine carrier changes, reads the four tiers at both trees | `tests/test_parent_first_git.py::test_a_commit_touching_no_registry_is_not_read`; `tests/test_parent_first_git.py::test_staging_an_accepted_child_under_a_drafted_parent_is_refused` |
| from the first listed carrier among TOML and legacy forms | `tests/test_parent_first.py::test_when_both_carriers_of_a_tier_exist_the_first_listed_decides`; `tests/test_parent_first_git.py::test_a_legacy_csv_carrier_is_judged_like_toml` |
| a finding only when the child or parent status moved against at least one parent | `tests/test_parent_first.py::test_a_child_design_row_is_refused_at_the_commit_only_where_a_status_moved`; `tests/test_parent_first_git.py::test_demoting_a_parent_under_an_accepted_child_is_refused`; `tests/test_parent_first_git.py::test_a_commit_moving_neither_row_passes_over_a_standing_case` |
| prefixes "the index:" and "commit <sha10>:" | `tests/test_parent_first_git.py::test_each_line_names_its_tree_before_the_relationship` |
| a refusal when it cannot list the difference | `tests/test_parent_first.py::test_a_diff_git_cannot_produce_is_a_refusal_not_a_skip` |
| a refusal naming the carrier it cannot read or parse on the current side (new: the naming) | `tests/test_parent_first.py::test_a_commit_side_registry_that_cannot_be_read_or_does_not_parse_is_refused_by_name` |
| an unreadable or unparseable comparison-side carrier counts every status moved | `tests/test_parent_first.py::test_a_parent_side_that_does_not_parse_counts_every_status_as_moved`; `tests/test_parent_first.py::test_an_unreadable_parent_side_counts_every_status_as_moved` |
| an absent current-side carrier is no rows | `tests/test_parent_first.py::test_a_tier_absent_on_the_commit_side_supplies_no_rows` |
| an absent comparison-side carrier is no rows, every current-side status moved | `tests/test_parent_first_git.py::test_a_registry_added_with_a_violation_is_refused` |
| a row absent from a comparison tree counts as moved (new) | `tests/test_parent_first.py::test_a_row_absent_from_a_comparison_tree_counts_as_moved_against_it` (new) |
| no refusal for a true first commit | `tests/test_parent_first_git.py::test_the_first_commit_is_not_judged`; `tests/test_parent_first_git.py::test_a_root_commit_is_not_judged` |
| nor for a tree changing no spine carrier | `tests/test_parent_first_git.py::test_a_commit_touching_no_registry_is_not_read` |
| nor for a commit moving neither status | `tests/test_parent_first_git.py::test_a_commit_moving_neither_row_passes_over_a_standing_case` |
| the staged check: against the current parent and the merge parent | `tests/test_parent_first_git.py::test_a_merge_assembling_a_violation_from_two_sides_is_refused`; `tests/test_parent_first_git.py::test_a_merge_bringing_a_standing_case_to_the_other_side_is_refused` |
| the lane-commit walk: every lane commit against every parent | `tests/test_parent_first.py::test_the_rule_rides_the_lane_commit_walk`; `tests/test_parent_first_git.py::test_a_lane_merge_commit_is_judged_against_every_parent`; `tests/test_parent_first_git.py::test_a_no_verify_lane_commit_with_a_violation_is_refused_at_the_slot` |
| the pre-commit hook runs the staged judgement as a commit step | `tests/test_parent_first.py::test_the_pre_commit_hook_runs_the_parent_first_step` |

**LLR-340** (CLARITY; detail 588 to 797). Gains IF-246's clause from group 4's package (a session launch refused for its hooks releases its retained session's lease), applied here so that the row is amended in one commit, and: the activation repair names
the setup step that turns the hooks on, or the developer setup where a
repository carries no setup step, and the Git command both run (IF-297; the
existing tests assert all three in the refusal). Parent SR-240 states the
refusal and its repair; nothing is narrowed. Clause to test (TC-370):

| Clause | Test |
|---|---|
| no refusal only when the resolved hooks directory is the top's of the checkout or the primary checkout and both hooks can run | `tests/test_commit_hooks.py::test_a_relative_githooks_is_on`; `tests/test_commit_hooks.py::test_an_absolute_githooks_is_on`; `tests/test_commit_hooks.py::test_a_linked_worktree_is_on_with_a_tracked_relative_githooks` |
| otherwise a refusal naming the cause and its repair: activation for an unsuitable hooks path | `tests/test_commit_hooks.py::test_unset_hooks_path_is_not_on`; `tests/test_commit_hooks.py::test_another_directory_is_not_on` |
| or an unavailable Git answer | `tests/test_commit_hooks.py::test_an_unanswering_git_is_not_on` |
| the activation naming the setup step, the developer setup where there is none, and the Git command (new) | `tests/test_commit_hooks.py::test_unset_hooks_path_is_not_on`; `tests/test_commit_hooks.py::test_another_directory_is_not_on` |
| restoration for a missing hook | `tests/test_commit_hooks.py::test_a_missing_hook_is_not_on` |
| executable-mode repair for an unrunnable hook | `tests/test_commit_hooks.py::test_a_non_executable_hook_is_not_on` (POSIX only: skipped on Windows, where git runs a hook with no mode bit) |
| each route applies the result before route-specific work | `tests/test_hooks_on_census.py::test_each_route_calls_the_check_first`; the `tests/test_hooks_on_routes.py` route nodes TC-370 names |
| a session launch distinguishes this refusal from a blackout refusal | `tests/test_hooks_on_routes.py::test_through_blackout_does_not_wait_out_a_hooks_refusal` |
| a session launch so refused releases its retained session's lease (new: IF-246's clause, group 4's, applied in this commit so that LLR-340 is amended once) | `tests/test_hooks_on_routes.py::test_act_refuses_a_hookless_checkout` (asserts the kept session's lease released) |

**Cases amended** (text only, each `Accepted`):

- **TC-130** (LLR-137), rewritten whole: it stated three clauses ("Run the
  trunk-step suite: ...") and an expected naming two ids. Its method now states
  each LLR-137 clause its tests drive, the two new ones and the corrected exit
  code included; its expected the contract (method 239 to 1,471, expected 67 to
  402).
- **TC-132** (LLR-140; it also verifies LLR-207, group 6's row), four targeted
  edits: the claim refusals gain the queued-spec rung and the guard's refusal
  first; the claim cuts the branch at the claim commit before trunk advances and
  leaves the operator's notes untouched; a branch naming no outcome or two is
  refused; the landing checks run concurrently and refuse a nonzero exit or a
  skipped step; the queue takes every finished branch and stops at a refused one;
  the audit passes a raised id watermark; the command line's root and tier
  defaults; and no git invocation pushes. "a --no-ff merge commit" is scrubbed to
  "a no-fast-forward merge commit" (method 1,300 to 2,169; expected unchanged).
- **TC-370** (LLR-340; it also verifies LLR-300, group 1's row), two targeted
  edits: the activation names the setup step, the developer setup and the Git
  command; and, from group 4's package, a session launch refused for its hooks
  releases its retained session's lease, in the method and the expected
  (method 890 to 1,047, expected 432 to 472).
- **TC-397** (LLR-358): the method gains a row absent from the comparison tree;
  the expected gains the registry named in a current-side refusal and the absent
  row judged as moved (method 524 to 563, expected 774 to 873).

No case states a clause another row owns.

The constraining row this group does **not** amend: **LLR-056** (IF-093,
IF-094): every clause of the two bodies is F, S, C, M, E or D7, or A in LLR-140
(the merge slot's refusal), which owns it.

### 3.3 Group 2's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the claim reads past an id with no queued spec | `test_the_claim_refuses_a_queued_spec_that_is_not_one_file_with_readable_frontmatter[none]` | `AttributeError: 'NoneType' object has no attribute 'read_text'` | 1 failed in 2.07s |
| the one lookup takes the first of two queued specs | `test_the_claim_refuses_a_queued_spec_that_is_not_one_file_with_readable_frontmatter[two]` | `assert '2 queued specs carry WI-401' in 'integrate: WARNING - WI-401 (docs/work/queued/WI-401-copy.md) declares no Done-when; its reviewer has no chec` | 1 failed in 3.00s |
| a spec with no frontmatter reads as an empty one | `test_the_claim_refuses_a_queued_spec_that_is_not_one_file_with_readable_frontmatter[no-frontmatter]` | `AssertionError: assert 'no +++ frontmatter' in 'integrate: REFUSED - WI-401 carries no SpecRef - an open WI without one fails R-E under --strict on ev` | 1 failed in 2.42s |
| the refresh's default tier is smoke | `test_the_command_line_runs_each_command_at_its_root_with_its_defaults` | `AssertionError: assert [('refresh', ...), 'abc1234')] == [('refresh', ...), 'abc1234')]` | 1 failed in 0.27s |
| the merge queue's default tier is smoke | `test_the_command_line_runs_each_command_at_its_root_with_its_defaults` | `AssertionError: assert [('refresh', ...), 'abc1234')] == [('refresh', ...), 'abc1234')]` | 1 failed in 0.30s |
| the integrator's default root is the documentation directory | `test_the_command_line_runs_each_command_at_its_root_with_its_defaults` | `AssertionError: assert [('refresh', ...), 'abc1234')] == [('refresh', ...), 'abc1234')]` | 1 failed in 0.37s |
| the landing checks run their steps one at a time | `test_the_landing_checks_run_every_step_concurrently_and_read_fail_closed` | `AssertionError: ['python', 'D:\\rt1025\\bt\\brk6\\test_the_landing_checks_run_ev0\\check.py', '--tier', 'smoke', '--trunk-lane']` | 1 failed in 0.28s |
| a skipped landing step passes | `test_the_landing_checks_run_every_step_concurrently_and_read_fail_closed` | `AssertionError: checks PASS (1 steps, tier smoke)` | 1 failed in 0.33s |
| a refused branch is passed over and the queue goes on | `test_a_refused_branch_stops_the_queue_before_the_next` | `AssertionError: assert 0 == 1` | 1 failed in 0.97s |
| the audit flags a commit raising the id watermark | `test_audit_passes_a_trunk_commit_raising_the_id_watermark` | `AssertionError: assert 1 == 0` | 1 failed in 2.85s |
| the claim's branch cut pushes | `test_the_integrator_never_pushes` | `AssertionError: assert ['integrate.py:904'] == []` | 1 failed in 0.68s |
| the trunk step's default root is the documentation directory | `test_given_no_root_the_step_runs_in_the_working_directory` | `AssertionError: assert 'WI-16-here.md' in 'trunk_step: compile-log — 0 fragments; nothing to do.\n'` | 1 failed in 1.36s |
| an unknown option is passed over rather than refused | `test_a_command_line_the_step_cannot_parse_exits_2` | `Failed: DID NOT RAISE SystemExit` | 1 failed in 1.37s |
| a row the comparison tree lacks reads as unmoved | `test_a_row_absent_from_a_comparison_tree_counts_as_moved_against_it` | `AssertionError: assert [] == ['the index: ...1 to Drafted']` | 1 failed in 0.25s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 2 commit" -->

### 3.4 Group 2's items for the coordinator

- **D7 proposed** (kept as docstring prose outside the body, "pending the
  coordinator's ruling"):
  - IF-093, "no call into a service, no write" (importing the vocabulary):
    purity, the kind granted for slice 2's IF-199 and slice 3's IF-056 and
    IF-314 import clauses; no consumer observes it and no test drives it.
    Checked true: the station module's top level is imports (the standard
    library and the package's configuration module, whose own top level imports
    the standard library and the ladder module), an enum class, a read-only
    mapping, string constants and one compiled pattern; the configuration and
    ladder modules' top levels are constants and compiled patterns; reading
    either constant calls nothing.
  - IF-308, "and writes nothing": purity, the kind granted for slice 3's IF-091
    ("Each reads git and writes nothing"), whose readers this judgement shares.
    Checked true: the closure is git's changed-name listing, revision parsing,
    the commit-object read of the parents (cat-file), the registry blob reads
    through the carrier (show, ls-tree; the readers slice 3 traced for IF-091),
    the pure parent-first rule and its line renderer; nothing writes, renames,
    removes, creates a directory or starts a process other than those reads.
- **X (false of the code, dropped)**:
  - IF-080, "a non-ordinary spec": the claim refuses no spec for its safety
    class; the arm was deleted when admission became the dispatcher's (LLR-151
    states it: "the claim no longer refuses a work item whose safety class is
    not ordinary"), and `tests/test_integrate.py::test_a_spine_claim_succeeds_on_an_idle_station`
    claims a spine row.
  - IF-080, "onto a candidate worktree": the integrator holds no candidate
    worktree; the refresh composes in the lane's worktree and the slot merges
    onto trunk in the trunk checkout.
  - IF-080, "The trunk only ever moves inside the slot": the claim advances
    trunk by its bookkeeping commit outside the slot, under the dispatch lock;
    only the advance onto a branch and the intake mint after it run inside the
    slot.
  - IF-081, "and there are only two letters in it": a command line the parser
    refuses exits 2; LLR-137 is corrected to say so (MEANING) and a new test
    drives it.
  - IF-308, "Reads two trees": a staged commit during a merge reads three trees,
    and a merge commit is read with each of its parents.
- **MEANING corrections to the code** (each driven by a new test): LLR-140's
  audit set gains the id watermark; LLR-137's exit clause gains 2 for a command
  line it cannot parse.
- **CLARITY cuts made** (seven): LLR-140's "cheapest first", "under that
  helper's isolation and install contract", "so it passes its own floor", "it
  is what the closing session did" and the trailer's best-effort rationale;
  LLR-137's "The artifact-regen half is LLR-142." and "since it can move the log
  the generators read".
- **Obligations brought back**: none. **SR amendments needed**: none (no clause
  written narrows SR-156, SR-170, SR-173, SR-246 or SR-240).
- **E rows quoted, not touched**: LLR-142 (the regeneration's halt), LLR-151
  (single-id claim input; the queue's restriction), LLR-181 (the package imports
  no sibling), LLR-182 (the outcome vocabulary's two failures), LLR-207 (the
  record-checks route, the one producer), LLR-307 (the unreadable staged change
  set), LLR-309 (the Done-when holds), LLR-357 (the parent-first finding and its
  rendered remedy), LLR-368 (the expected-failure mark), LLR-058 (importing the
  scheduler runs nothing). LLR-151, LLR-181, LLR-182 and LLR-207 name code; a
  slice that amends one must scrub it.
- **Shared cases**: TC-132 also verifies LLR-207 (group 6) and TC-370 also
  verifies LLR-300 (group 1); this group's edits to both are targeted
  substrings, to be merged with any edit those groups make. TC-132's remaining
  "a record-checks operation" names the command (LLR-207's part, left to group
  5's scrub).
- **Tags crossing cases**: four existing tests gain TC-132's tag: two in
  `tests/test_bookkeeping.py` (TC-145's module: the operator's notes and the
  branch cut before trunk advances) and two in `tests/test_coordinator_guard.py`
  (TC-316's: no lease, a caller other than the holder), since LLR-140's cases
  named no test driving those clauses.
- **New tests outside smoke**: four of the nine go in `tests/test_integrate.py`
  and one in `tests/test_integrate_admission.py`, both in `SLOW_MODULES`; each is
  in-process and fast. The two in-process queue and landing-check tests replace
  the slot's lock and reads (and the checks' process), so no lock descriptor is
  taken despite the module's note that `integrate()` runs only as a subprocess.
- **Found, not fixed**:
  - `integrate.py`'s module docstring, outside IF-080's body, says "Never
    pushes; the trunk only ever moves inside the slot, to a branch whose own
    checks passed on this exact tree"; its "only ever moves inside the slot" is
    the X above. Left.
  - LLR-144 (no constraining link) says the merge reads "any open folder=
    handback"; since every outcome became terminal, a close into an open folder
    names no outcome and the merge refuses it (LLR-140's new clause). LLR-145
    says "Every inbound link whose target resolves to the vacated path is
    redirected"; the move skips the operator's notes file
    (`tests/test_spec_move.py::test_the_operators_scratchpad_is_never_planned_or_rewritten`).
    LLR-182 says the outcome module "imports nothing"; it imports the standard
    library and the package's configuration module.
  - IF-308's old cell named a third call (`parent_first_tiers(root, prefix)`,
    the registries alone, which the act derivation reads) that its body never
    stated; the new form states it, so the cell keeps what it promised.
  - The drop-box directory also holds the retirement records' subdirectory
    (IF-257's), a third writer of the directory, outside the fragment set the
    compile reads; IF-168's form speaks of fragments.
  - `tests/test_bookkeeping.py::test_the_integrator_never_pushes` is a census of
    literal git words in the integrator and the kit modules it imports
    directly; a push built from a variable argument list, or in a module
    reached only indirectly, is outside it.
- **Pins**: none found. No test pins these bodies' prose or a source line of
  the changed files, and no test copies the live registry and edits one of
  these cells. `integrate.py` and `trunk_step.py` build `--help` from the module
  docstring, so their contract paragraphs change for the RESYNC entry's
  help-text sentence; the generated CLI and interface references move with the
  trunk step's regeneration. `docs/log.d/README.md`'s contract comment has no
  template twin (the scaffold lays only the directory's dotfile).
  `tests/test_acceptance_record.py` asserts `landing_rules.py` carries
  "Contracts: IF-308 " and "Contract IF-308:", both kept.
- **The complexity ratchet** (found at the commit): the never-push census's
  first helper measured cognitive complexity 19 against the ratchet's 15; it
  is split into two small helpers (the string literals among a call's
  arguments, and whether a word list carries the push subcommand), the census
  unchanged; the test passes and still fails against its breakage (the row
  above).

## The rest of this record

The remaining groups' sections and the closing sections (the counts, the mechanical checks, the rows and cases amended, the acts owed, the tests run, the D7 proposals, the clauses brought back and found-not-fixed) follow in the slice's later commits.
