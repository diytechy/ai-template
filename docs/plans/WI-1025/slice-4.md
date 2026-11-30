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

## 4. Group 3: the session service and its adapters

### 4.1 The bodies

#### IF-245 (call, CMP-008; LLR-347) in `project-trajectory/scripts/session_adapters.py`

Old body:

    the per-CLI adapter surface. `adapter_for(argv)` returns the
    adapter for the executable `argv[0]` names (claude, codex or opencode by
    basename prefix, case-insensitive), else the plain adapter. Every adapter
    carries `cli` (its name, "" for the plain one) and five calls:
    `prepare(argv)` returns `(argv, scratch)` with the CLI's structured-output
    flags added once (codex `--json` and an `--output-last-message` temp file,
    whose path is `scratch`; opencode `--format json`); `final_text(stream,
    scratch, code)` returns the session's result text and removes the scratch
    file; `raw_usage(stream)` returns the CLI's usage-bearing events as a JSON
    array whose members are the CLI's own lines, byte for byte, or "" when it
    emitted none (claude's raw usage is the whole result event line verbatim;
    the line carries result text, so the log writer redacts header values);
    `usage(stream)` returns the usage record, one dict with exactly the keys
    of `USAGE_KEYS` for every CLI: the OpenTelemetry GenAI usage names pinned
    by `OTEL_SEMCONV`, input counted inclusive of cached input, the derived
    `fresh-input-tokens`, `cost-usd`, `raw-usage`, `usage-scope`, and the
    `cli` and `semconv` columns, a count the CLI does not report being ""
    (never 0); `context(stream, env, session_id)` returns
    `(session_id, used, window, pct)`, the context occupancy of the session's
    LATEST model request, each field "" where the CLI does not report it.
    The adapter reads the environment the call composed and never selects,
    replaces or infers an account home. The account home variables are an
    adapter fact (WI-798): `HOME_VARIABLES` per CLI (claude
    `CLAUDE_CONFIG_DIR`, codex `CODEX_HOME`, opencode `XDG_DATA_HOME` and
    `OPENCODE_CONFIG`, gemini `GEMINI_CLI_HOME`), `home_env(cli, home)` their
    values for one home, `cli_named(executable)` the CLI an executable
    launches, and `TOKEN_VARIABLES` the variable a token-account CLI reads its
    long-lived token from (claude `CLAUDE_CODE_OAUTH_TOKEN`).
    The Claude Code transcript reader: `claude_session(home, session_id)`
    reads the one session its caller names under the Claude home `home`
    (`<home>/projects/*/<id>.jsonl` and its `<id>/subagents/` transcripts
    and metas, never writing there) and returns a `SessionRead`: the
    session's own invocation, then each sub-agent's by depth and id, each
    with its identity, its final messages (each message id counted once, at
    its last record) and its open last message's id (a last message with no
    stop record, unless a sub-agent's finish notice in the session's
    transcripts was written at or after it); the refusals
    (`TranscriptRefused`, naming the file and the field of a shape outside
    the closed one, `TRANSCRIPT_TYPES` the record types it knows); and the
    transcripts named absent. `transcript_usage(messages)` returns the usage
    record of a run of counted messages, scoped `contribution`.
    `CLAUDE_RESULT_COUNTS_SUBAGENTS` states whether a `claude -p` result's
    usage already includes its sub-agents' (it does not). `claude_home(env)`
    is the ambient Claude home (the claude home variable when `env` sets
    it, else `~/.claude`), and `transcript_time(value)` the one parse of a
    transcript timestamp (an aware datetime, or None).

New form (the generated cell, joined): request: a launch's argument list; an executable's name; a runner and an account home; a Claude home and one session's identity; a run of counted transcript messages; an environment; or a transcript timestamp; answer: the adapter for the runner the argument list launches, else the plain adapter, carrying its runner's name (empty for the plain one) and answering: the argument list prepared with its runner's structured-output flags, and a scratch path or none; from a captured stream, a scratch path and an exit code, the session's result text; from a stream, the runner's usage-bearing events as a JSON array of its own lines, or empty when there are none, and the usage record, one set of columns for every runner (the runner, the convention pin, the provider, the response model, the conversation, the inclusive input, cache-read, cache-write, output and reasoning counts, the fresh input, the cost, the usage scope and the raw usage), each count a number or empty; and, from a stream, an environment and a session identity, the latest request's session identity, context used, context window and percent, each empty where the runner does not report it; or the runner an executable launches, or none; or the runner's account-home variables with their values for that home; or the variable a token-account runner reads its long-lived token from; or one session's read: the session's own invocation and each sub-agent's, each with its identity, its final messages and its open last message's identity, then the refusals, each naming a file and a field, and the transcripts named absent; or the usage record of the run, scoped to a contribution; or whether a print-mode result's usage already counts its sub-agents'; or the ambient Claude home; or the timestamp as an aware instant, or none

| Clause | Class | Disposition |
|---|---|---|
| "the per-CLI adapter surface." | C | leaves the body; what the seam is |
| "`adapter_for(argv)`" | S | a binding name: docstring prose outside the body; the selection call's name and signature |
| "returns the adapter for the executable `argv[0]` names (claude, codex or opencode by basename prefix, case-insensitive), else the plain adapter." | B | E, LLR-266: "picks the adapter by the basename prefix of the executable argv launches (claude, codex, opencode, case-insensitive), else a plain adapter that changes nothing" |
| "Every adapter carries `cli` (its name, "" for the plain one)" | F | stays: the form |
| "and five calls:" | F | stays: the form; the answer's calls; the count is not carried into the form, since an adapter also answers the keep's mint, resume and one-turn calls and the compaction call, which are other seams' forms (the keep's, IF-266's) |
| "`prepare(argv)` returns `(argv, scratch)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "with the CLI's structured-output flags added once (codex `--json` and an `--output-last-message` temp file, whose path is `scratch`; opencode `--format json`);" | B | E, LLR-266: "prepare(argv) adds the runner's structured-output flags once: codex gets both --json and an -o/--output-last-message temp file; opencode gets --format json" |
| "`final_text(stream, scratch, code)` returns the session's result text" | F | stays: the form; the call's answer (its name: docstring prose) |
| "and removes the scratch file;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): a scratch-file cleanup no consumer relies on: the codex last-message file is the kit's own temporary file, and nothing reads it after the result is taken (slice 2's 'writes nothing where nothing could be written' kind, its converse). Checked true: the codex adapter's result read deletes the file (the plain and opencode adapters have no scratch file), and the service's launch step calls the same read on a launch that raises. One untagged unit test in the headless-launch module drives the helper; the alternative is A-T in LLR-026, the codex last-message file's row, with that test taking TC-026's tag and TC-026 stating it (section items) |
| "`raw_usage(stream)` returns the CLI's usage-bearing events as a JSON array whose members are the CLI's own lines, byte for byte," | B | E, LLR-266: "raw_usage(stream) returns the usage-bearing events (codex's events carrying a usage object, opencode's step_finish events) as a JSON array whose members are the runner's own lines, byte for byte" |
| "or "" when it emitted none" | F | stays: the form; the answer's empty value |
| "(claude's raw usage is the whole result event line verbatim;" | B | E, LLR-268: "raw-usage is the whole result event line verbatim" |
| "the line carries result text, so the log writer redacts header values);" | B | E, LLR-268: "That line carries the result text, so the log writer redacts header values (LLR-177)" |
| "`usage(stream)` returns the usage record, one dict with exactly the keys of `USAGE_KEYS` for every CLI:" | B | E, LLR-268: "usage(stream) returns one dict with exactly the USAGE_KEYS columns for every runner" |
| "the OpenTelemetry GenAI usage names pinned by `OTEL_SEMCONV`," | F | stays: the form; the record's columns (the pin's name: docstring prose) |
| "input counted inclusive of cached input," | B | E, LLR-268: "input_tokens = fresh + cache read + cache write over the parts reported" |
| "the derived `fresh-input-tokens`, `cost-usd`, `raw-usage`, `usage-scope`, and the `cli` and `semconv` columns," | F | stays: the form; the record's columns |
| "a count the CLI does not report being "" (never 0);" | B | E, LLR-268: "an unreported count is "" rather than 0" |
| "`context(stream, env, session_id)` returns `(session_id, used, window, pct)`, the context occupancy of the session's LATEST model request," | B | E, LLR-267: "context(stream, env, session_id) returns (session_id, used, window, pct) for the session's final model request" |
| "each field "" where the CLI does not report it." | B | E, LLR-267: "each field empty where the runner does not report it" |
| "The adapter reads the environment the call composed and never selects, replaces or infers an account home." | B | E, LLR-266: "composed environment and does not select, replace or infer an account home" |
| "The account home variables are an adapter fact (WI-798):" | C | leaves the body; a design note and a work-item citation |
| "`HOME_VARIABLES` per CLI" | S | a binding name: docstring prose outside the body; the table's name |
| "(claude `CLAUDE_CONFIG_DIR`, codex `CODEX_HOME`, opencode `XDG_DATA_HOME` and `OPENCODE_CONFIG`, gemini `GEMINI_CLI_HOME`)," | C | leaves the body; a fact about each runner's own tool: the variable it reads its user layer from; kept as docstring prose beside the table; that a qualified launch carries the account home through them is LLR-305's ('applying the route pairs, the account pairs, the home and the token') |
| "`home_env(cli, home)` their values for one home," | F | stays: the form; the call's answer (its name: docstring prose) |
| "`cli_named(executable)` the CLI an executable launches," | F | stays: the form; the call's answer (its name: docstring prose) |
| "and `TOKEN_VARIABLES` the variable a token-account CLI reads its long-lived token from" | F | stays: the form; the lookup's answer (its name: docstring prose) |
| "(claude `CLAUDE_CODE_OAUTH_TOKEN`)." | C | leaves the body; a fact about the claude runner: the variable it reads a long-lived token from; kept as docstring prose |
| "The Claude Code transcript reader:" | C | leaves the body; what the second half of the seam is |
| "`claude_session(home, session_id)`" | S | a binding name: docstring prose outside the body; the reader's name and signature |
| "reads the one session its caller names under the Claude home `home`" | F | stays: the form; the request |
| "(`<home>/projects/*/<id>.jsonl` and its `<id>/subagents/` transcripts and metas," | C | leaves the body; a fact about Claude Code's own transcript layout, kept as docstring prose; that two project directories holding the session are refused naming both is LLR-353's |
| "never writing there)" | B | A-N, LLR-347 gains "and the reader writes nothing under the provider home it reads"; driven by `tests/test_claude_transcripts.py::test_reading_a_session_writes_nothing_under_the_claude_home`; breakage: the reader writes a marker file into the home it reads |
| "and returns a `SessionRead`:" | S | a binding name: docstring prose outside the body; the answer's type name |
| "the session's own invocation," | F | stays: the form |
| "then each sub-agent's by depth and id," | B | A-T, LLR-347 gains "A session's read lists the session's own invocation first, then each sub-agent's by depth and then by agent identity,"; driven by `tests/test_claude_transcripts.py::test_a_session_with_nested_agents_yields_four_invocations_with_their_identities`; the test asserts the four invocations in that order: the session's own at depth 0, the depth-1 agent, then the two depth-2 agents in agent-identity order |
| "each with its identity," | B | E, LLR-348: "An invocation represents the session transcript or one sub-agent transcript, retaining its session identity, agent identity, parent identity, depth, agent type, model and timestamps" |
| "its final messages (each message id counted once, at its last record)" | B | M, LLR-347: "and takes each message id's last record" |
| "and its open last message's id (a last message with no stop record," | B | M, LLR-347: "Only a transcript's last message may remain open; it is named" |
| "unless a sub-agent's finish notice in the session's transcripts was written at or after it);" | B | M, LLR-347: "for a sub-agent's last message, the session's transcripts hold a notice that the agent finished written at or after that message" |
| "the refusals (`TranscriptRefused`, naming the file and the field of a shape outside the closed one," | B | E, LLR-352: "It refuses one malformed or missing record, meta, pairing or sub-agent entry per transcript, naming its file and field" |
| "`TRANSCRIPT_TYPES` the record types it knows);" | B | E, LLR-352: "The reader accepts only declared record types" |
| "and the transcripts named absent." | F | stays: the form; the answer's third part |
| "`transcript_usage(messages)` returns the usage record of a run of counted messages," | F | stays: the form; the call's answer (its name: docstring prose) |
| "scoped `contribution`." | B | E, LLR-354: "contribution scope" |
| "`CLAUDE_RESULT_COUNTS_SUBAGENTS` states whether a `claude -p` result's usage already includes its sub-agents'" | F | stays: the form; the constant's answer (its name: docstring prose) |
| "(it does not)." | C | leaves the body; a fact about Claude Code's print-mode result, probed on one version and kept as docstring prose beside the constant; what the ingest does with the declared value is LLR-351's ('Its sub-agent transcripts are excluded only when the declared result-coverage constant says the service result includes them; otherwise they are recorded separately') |
| "`claude_home(env)` is the ambient Claude home" | F | stays: the form; the call's answer (its name: docstring prose) |
| "(the claude home variable when `env` sets it, else `~/.claude`)," | B | E, LLR-353: "The command selects the ambient provider home from its environment or default location and never selects an account home" |
| "and `transcript_time(value)` the one parse of a transcript timestamp" | C | leaves the body; a design note: the one parse (its name: docstring prose) |
| "(an aware datetime, or None)." | F | stays: the form; the answer |

#### IF-246 (call, CMP-008; LLR-269) in `project-trajectory/scripts/session_service.py`

Old body:

    the session service's call surface. `Call` is the data a role
    hands over: `root`, `role`, the route's command `template` with `model` and
    `prompt`, the route's `provider`, `tier`, `route_id`, `source_event` and
    `attempt_id`, any further log `attribution`, the launch `env`, the wall
    `timeout` and `idle_timeout`, the console `on_line` renderer, `attached`
    for a hands-on sitting, an optional `runner` standing in for the launch,
    an optional `keep` (from `keep_for`) naming the retained session the
    call resumes or mints, and `wi`, the work item an adjudication is for,
    carried apart from the keep. `act(call, metrics=None)` returns an `Outcome` (`root`, `code`,
    `text`, `timed_out`, `stream`, `metrics`): `text` is the CLI's result as
    its adapter reads it, `stream` the whole captured output, and `metrics`
    the call's accounting, filled into a caller-owned dict so a call that
    raises is still accounted before the exception propagates; a command
    template that cannot be built raises ValueError before anything is
    accounted. `resume`, a thread id, launches the call in its CLI's resume
    form with no retained session and accounts it `session-mode = resumed`;
    a call naming both `keep` and `resume` raises ValueError before anything
    is accounted. `record(outcome, meta, ..., report=None)` writes one session
    log from the caller's row overlaid by the outcome's accounting, and the
    raw stream to `raw_dir/raw_name` when given. Where the log goes is derived
    from the root alone (`lane_branch`): in a claimed lane, a linked worktree
    on a branch whose own committed tree or trunk's still holds a claim under
    `docs/work/active/<branch>/` (trunk's covers a lane closed under
    close-first and not yet merged), it is written to `docs/iteration/` and
    committed; from any other root (the primary checkout on any branch, a
    detached HEAD, a branch neither readable tree shows claimed, or a root
    whose worktree records cannot be read; a claim read that cannot be read
    adds no claim) it is written to the primary checkout's spool,
    `out/sessions/spool/` (`spool_dir`), and nothing is committed; a spool that cannot be written raises OSError. It returns
    the log's path and fills a caller-owned `report` dict with `path`,
    `spooled`, `committed` and the telemetry commit's `refusal` text ("" for
    none), so a refused commit is never read as success. `lane_wis(root)`
    returns the lane's claimed work item ids on either tree. A standard call's
    log is named `call_<invocation id>-<YYYYmmdd>-<HHMMSS>.log`, which
    `is_call_log(name)` accepts and no gate-log name matches. `call(call,
    between=None, report=None)` is `act` then `record` with the standard
    row, recording even when the launch raised (a Ctrl-C recorded
    INTERRUPTED), and returns the `Outcome`; a caller's `between` is called
    with the Outcome (None when the launch raised) after `act` and before the
    log is written, for every call that is recorded, and `report` is the
    caller-owned dict `record` fills. A call with a
    `keep` (from `plan_keep`) launches in its retained session's resume or
    mint form under its account's home (none for an ambient entry), is bookkept into that session's
    record, and retires it if its launch raises; `one_turn` bounds the call to
    one turn where the runner can. `KeepWarmer`, built by `keep_warmer(root,
    cfg)` only when the dial and keep-warm are on, is the dispatcher's
    non-blocking keep-warm (see its docstring). Inside the blackout window
    (`agent_common.blackout_at`) `act`, and so `call`, raises
    `BlackoutRefused` before anything is built, accounted, recorded or
    launched, for every call but one whose role is ADJUDICATE and whose `wi`
    has an active claim in the primary checkout's registry; a refused
    retained call's lease is released. `through_blackout(launch)` is the
    loop's handling: it waits the window out and retries the launch. In a
    checkout whose commit floor is inactive (its commit hooks are not on,
    `kitlib.commit_hooks`), `act`, and so `call`, raises `HooksOffRefused`
    first, for every call, the same way: before anything is built,
    accounted, recorded or launched, a refused retained call's lease
    released; it is not a `BlackoutRefused`, so `through_blackout` does not
    wait it out.

New form (the generated cell, joined): request: a call: its repository root and role, the route's command template with its model and prompt, the route's provider, tier and route identity, the source event, the attempt identity and any further log attribution, the launch environment, the wall and idle deadlines, the console line renderer, whether it is attached to the terminal, an optional stand-in for the launch, an optional retained session it resumes or mints, an optional thread it resumes unretained, whether it is bounded to one turn, and the work item an adjudication is for; then, to record it, the outcome with the caller's log row and optionally its log directory, a raw-stream directory and name, a session and a label, and a report to fill; or, for the call step, a call with an optional step to run between launch and record and a report to fill; or a launch to retry; or a repository root, alone or with its retention settings; or a file name; answer: the call's outcome: the root, the exit code, the result text, the deadline that ended it, if any, the whole captured stream and the call's accounting; or a refusal inside the blackout window, a refusal of a checkout whose commit hooks are not on, or a refusal of a command template that cannot be built or of a call naming both a retained session and a thread; then the written log's path, with the report filled with that path, whether the log was spooled or committed and the commit's refusal text, empty for none; or the call step's outcome; or the launch's answer once the window lets it run; or the primary checkout's spool directory, the claimed lane's branch or none, the lane's claimed work items, or the dispatcher's keep-warm or none; or whether the name is a standard call's log name: call, the invocation identity, then the date and time

| Clause | Class | Disposition |
|---|---|---|
| "the session service's call surface." | C | leaves the body; what the seam is |
| "`Call` is the data a role hands over:" | B | M, LLR-269: "A role hands the service a call carrying only the data that call differs by" |
| "`root`, `role`, the route's command `template` with `model` and `prompt`, the route's `provider`, `tier`, `route_id`, `source_event` and `attempt_id`, any further log `attribution`, the launch `env`, the wall `timeout` and `idle_timeout`, the console `on_line` renderer, `attached` for a hands-on sitting," | F | stays: the form; the request's members (their field names: docstring prose) |
| "an optional `runner` standing in for the launch," | F | stays: the form; a request member |
| "an optional `keep` (from `keep_for`) naming the retained session the call resumes or mints," | F | stays: the form; a request member (the planner's name: docstring prose) |
| "and `wi`, the work item an adjudication is for, carried apart from the keep." | F | stays: the form; a request member |
| "`act(call, metrics=None)` returns an `Outcome` (`root`, `code`, `text`, `timed_out`, `stream`, `metrics`):" | S | a binding name: docstring prose outside the body; the launch step's name and signature and the outcome's field names; the outcome's parts are the form |
| "`text` is the CLI's result as its adapter reads it," | B | M, LLR-269: "reads the final text through the adapter" |
| "`stream` the whole captured output," | F | stays: the form; the outcome's part |
| "and `metrics` the call's accounting," | F | stays: the form; the outcome's part |
| "filled into a caller-owned dict so a call that raises is still accounted before the exception propagates;" | B | M, LLR-269: "a launch that raises is accounted with unavailable usage and re-raised" |
| "a command template that cannot be built raises ValueError before anything is accounted." | B | A-N, LLR-269 gains "A command template that cannot be built is refused before anything is accounted or launched, and the call step records nothing for it."; driven by `tests/test_session_service.py::test_a_template_that_cannot_be_built_is_refused_before_anything_is_accounted`; breakage: the launch step accounts the call's identity before it builds the command line |
| "`resume`, a thread id," | F | stays: the form; a request member |
| "launches the call in its CLI's resume form" | B | A-T, LLR-269 gains "launches the call in its runner's resume form and"; driven by `tests/test_session_service.py::test_a_resumed_call_launches_the_resume_form_and_logs_resumed`; the test is named by TC-384's evidence and stands in TC-265's module; TC-265 already states the resume form |
| "with no retained session" | B | M, LLR-269: "without retaining that identifier" |
| "and accounts it `session-mode = resumed`;" | B | M, LLR-269: "records the resumed session mode" |
| "a call naming both `keep` and `resume` raises ValueError before anything is accounted." | B | M, LLR-269: "a non-empty resumed thread identifier is refused with retained-session input before accounting" |
| "`record(outcome, meta, ..., report=None)`" | S | a binding name: docstring prose outside the body; the record step's name and signature |
| "writes one session log from the caller's row overlaid by the outcome's accounting," | B | M, LLR-269: "The record step writes one session log from the caller's row overlaid by that accounting" |
| "and the raw stream to `raw_dir/raw_name` when given." | B | M, LLR-269: "writes the raw stream to the file the caller names when it names one" |
| "Where the log goes is derived from the root alone (`lane_branch`):" | B | M, LLR-269: "The record step commits a log only from a claimed linked worktree" |
| "in a claimed lane, a linked worktree on a branch whose own committed tree or trunk's still holds a claim under `docs/work/active/<branch>/` (trunk's covers a lane closed under close-first and not yet merged)," | B | M, LLR-269: "including a worktree whose branch claim has closed while the shared tree still carries its active work" |
| "it is written to `docs/iteration/`" | B | A-T, LLR-269 gains "writing it there to the directory its caller names, else to the worktree's iteration directory"; driven by `tests/test_session_service.py::test_a_refused_telemetry_commit_is_reported_to_the_caller`; `tests/test_session_service.py::test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file`; `tests/test_session_service.py::test_outside_a_lane_a_callers_log_directory_is_not_used`; the iteration directory and the caller's directory in a lane are driven by the first two (TC-265's module); the other side, 'a caller's directory unused' outside a lane (added in the same sentence, after the spool clause), by a new test (breakage: a caller's directory is used outside a lane) |
| "and committed;" | B | M, LLR-269: "and makes its own telemetry commit" |
| "from any other root (the primary checkout on any branch, a detached HEAD, a branch neither readable tree shows claimed," | B | M, LLR-269: "from the shared checkout, a detached checkout, or an unclaimed branch, it writes the log to the primary checkout's spool" |
| "or a root whose worktree records cannot be read;" | B | M, LLR-269: "it spools only when neither readable tree establishes the linked worktree's claim" |
| "a claim read that cannot be read adds no claim)" | B | M, LLR-269: "An unreadable claim read adds no claim" |
| "it is written to the primary checkout's spool," | B | M, LLR-269: "it writes the log to the primary checkout's spool" |
| "`out/sessions/spool/` (`spool_dir`)," | S | a binding name: docstring prose outside the body; the spool's directory and the call that answers it: docstring prose |
| "and nothing is committed;" | B | M, LLR-269: "commits nothing" |
| "a spool that cannot be written raises OSError." | B | M, LLR-269: "A spool write failure raises without a commit" |
| "It returns the log's path" | F | stays: the form; the record step's answer |
| "and fills a caller-owned `report` dict with `path`, `spooled`, `committed` and the telemetry commit's `refusal` text ("" for none)," | B | M, LLR-269: "the record step handing a caller that asks the log's path, whether it was spooled or committed, and the commit's refusal" |
| "so a refused commit is never read as success." | C | leaves the body; rationale |
| "`lane_wis(root)` returns the lane's claimed work item ids on either tree." | F | stays: the form; the call's answer (its name: docstring prose) |
| "A standard call's log is named `call_<invocation id>-<YYYYmmdd>-<HHMMSS>.log`," | B | M, LLR-269: "named for the call's invocation id" |
| "which `is_call_log(name)` accepts" | F | stays: the form; the name test's answer (its name: docstring prose); the name's shape stays in the form |
| "and no gate-log name matches." | B | M, LLR-269: "Standard call-log names remain distinct from gate-log names" |
| "`call(call, between=None, report=None)` is `act` then `record` with the standard row," | B | M, LLR-269: "The call step is the launch step then the record step with the standard call row" |
| "recording even when the launch raised (a Ctrl-C recorded INTERRUPTED)," | B | M, LLR-269: "recording an interrupted or failed launch too" |
| "and returns the `Outcome`;" | F | stays: the form; the call step's answer |
| "a caller's `between` is called with the Outcome (None when the launch raised) after `act` and before the log is written, for every call that is recorded," | B | M, LLR-269: "a step its caller hands it runs with the launch's outcome, or with none when the launch raised, after the launch and before the log is written" |
| "and `report` is the caller-owned dict `record` fills." | F | stays: the form; a request member |
| "A call with a `keep` (from `plan_keep`) launches in its retained session's resume or mint form" | B | E, LLR-270: "A retained call is an ordinary call of the session service. It resumes in its runner's own resume form" |
| "under its account's home (none for an ambient entry)," | B | E, LLR-270: "the selected account's home for a qualified entry, and the ambient environment for an unqualified one, which has no account home" |
| "is bookkept into that session's record," | B | E, LLR-270: "AFTER A CALL, when its bookkeeping marker is applied: the call's session id, its reported occupancy and window, and its percent are folded into the record" |
| "and retires it if its launch raises;" | B | E, LLR-270: "A launch that raises retires the session it resumed" |
| "`one_turn` bounds the call to one turn where the runner can." | B | E, LLR-270: "is taken only on a route whose runner bounds a call to one turn" |
| "`KeepWarmer`, built by `keep_warmer(root, cfg)`" | S | a binding name: docstring prose outside the body; the keep-warm's class and builder |
| "only when the dial and keep-warm are on," | B | E, LLR-270: "With the reset percent and the keep-warm minutes both on, the dispatcher builds a keep-warm" |
| "is the dispatcher's non-blocking keep-warm (see its docstring)." | B | E, LLR-270: "runs on its own thread, so the tick never waits" |
| "Inside the blackout window (`agent_common.blackout_at`) `act`, and so `call`, raises `BlackoutRefused` before anything is built, accounted, recorded or launched," | B | E, LLR-317: "act reads the blackout decision before building, accounting, recording or launching a call" |
| "for every call but one whose role is ADJUDICATE and whose `wi` has an active claim in the primary checkout's registry;" | B | E, LLR-317: "During a window it admits only an ADJUDICATE call carrying a work item whose primary-checkout registry claim is active" |
| "a refused retained call's lease is released." | B | E, LLR-317: "every other call raises BlackoutRefused and releases any retained lease" |
| "`through_blackout(launch)` is the loop's handling: it waits the window out and retries the launch." | B | E, LLR-317: "through_blackout waits for a refusal's end and retries the caller's attempt" |
| "In a checkout whose commit floor is inactive (its commit hooks are not on, `kitlib.commit_hooks`), `act`, and so `call`, raises `HooksOffRefused` first, for every call," | B | E, LLR-340: "Each route applies that result before it creates route-specific work" |
| "the same way: before anything is built, accounted, recorded or launched," | B | E, LLR-340: "Each route applies that result before it creates route-specific work" |
| "a refused retained call's lease released;" | B | A-T, LLR-340 gains "a session launch so refused releases its retained session's lease"; driven by `tests/test_hooks_on_routes.py::test_act_refuses_a_hookless_checkout`; LLR-340 is group 2's row (it constrains IF-297): the builder moves this edit and TC-370's into group 2's package if group 2 amends LLR-340 |
| "it is not a `BlackoutRefused`, so `through_blackout` does not wait it out." | B | E, LLR-340: "and a session launch distinguishes this refusal from a blackout refusal" |

#### IF-282 (call, CMP-008; LLR-305) in `project-trajectory/scripts/session_service.py`

Old body:

    the adjudication request and the sign-in probe, the surface
    the loop's route and the coordinator's entry point share.
    `AdjudicationRequest` carries `root`, the brief class `brief`, `route`
    (the registry row the caller SELECTED; None: no route), the work item
    `wi`, `role` (default ADJUDICATE), the operator's `prompt_templates`
    overrides (None: the shipped templates), the call's wall `deadline`
    in seconds (None: 7200), the `scope` a loop review round is kept under
    ("" for an adjudication; WI-887), and the `account` its entry names
    (None: the ambient login; WI-798). `adjudication_keep(request)` returns the
    Keep the call launches under, or None where the `[adjudicator]` dial (or,
    for a review round, the `[reviewer]` dial) does not cover it; its lease is the deadline plus 300 s, and its governing
    template identity covers the templates of every class the dial retains,
    so switching between retained classes does not drain the session, or,
    for a review round, the reviewer template its brief is built from.
    `signin_status(root, account, row=None, env=None, run=None)` reads an
    account's readiness from its own source only, with no model call and
    nothing created (WI-798): `ambient` for an ambient entry (no account; no
    kit-held home and no sign-in gate); for a token account (one declaring a
    `token_file_variable`, OI-110 (b)) `signed-in` exactly when the file that
    variable names is present, readable and not empty, else `missing` (an
    unset variable included), nothing run; for a login account `missing`
    when its home is absent, else its CLI's status command (`claude auth
    status`, `codex login status`) run under the launch's composed
    environment less the credential, only its documented answers reading
    `signed-in` or `missing`, any other answer, failure or timeout
    `unknown`. `launch_credential(account)` returns `{<the CLI's token
    variable>: token}` (claude `CLAUDE_CODE_OAUTH_TOKEN`), read at that
    launch from the account's declared file (`{}` for an ambient entry or a
    login account), or raises `SigninRefused`. A covered call whose account
    does not read `signed-in` raises `SigninRefused` before any lease is
    taken. THE ONE LAUNCH-ENVIRONMENT RULE (`_launch_parts`, composed once per
    call): the ambient environment, then the route's declared env, then the
    account's declared env, then the account home's variables
    (`session_adapters.home_env` over `session_keep.account_home`), then the
    credential; a name both the route's and the account's env declare, or a
    route env declaring its CLI's home variable under an account, is refused
    before launch. Every launch site takes it: an unretained launch through
    `launch_env(root, row, account)` / `entry_env(root, registry, entry)`,
    a retained one through `prepare_launch`, and the version and sign-in
    probes and keep-warm through the prepared launch. The kit creates a
    token account's home, empty, never a login account's: an absent login
    home refuses the launch naming the command that provisions it
    (`provision_command`). Every retained launch, an adjudication on either
    route or a keep-warm ping, is prepared by `prepare_launch(root, row,
    account)` from the registry row and account its caller SELECTED (the
    loop's from the registry it drew from, the coordinator's resolved entry,
    the warmer's own); the registry is not read again. It returns a
    `Prepared` launch from that one snapshot (its
    family, template, model and tier, which the call launches and is
    accounted as; the route's and the account's declared pairs, never a
    merged environment; the credential; the account home; and the ONE
    executable, an absolute path resolved
    there once on the `PATH` of the composed launch environment, a name with
    a directory part taken against the root). The runner-version probe
    (`cli_version(prepared)`) and the launch both run that executable and
    never resolve the command name again. The probe runs under
    `probe_env(prepared)`, the composed launch environment less the
    credential's names, so it never receives the token. It raises
    `SigninRefused` when the runner does not resolve on that `PATH`
    (`RUNNER_REFUSAL`, naming the runner and whether the `PATH` is the
    route's declared one or the ambient one), when the token cannot be read,
    or when the route or the declared account declares a source its CLI
    ranks above the account's own (`COMPETING_CREDENTIALS[cli]`, any value;
    names compared by `agent_route.env_name_key`, case-insensitively on
    Windows) or a token account's template carries `--bare`
    (`refuse_competing`). A token refusal names dev-setup and the
    variable or the conflict, never the path or the token; nothing signs in,
    nothing is stripped silently, and nothing falls back to OAuth, the
    ambient login, a fresh session or another account's home.
    `compose_env(ambient, prepared)` is a retained launch's
    environment, and `call.env` is not consulted: the ambient environment
    less every name the launch sets and, under a declared account, every
    source its CLI ranks above the account's own home or token
    (`COMPETING_CREDENTIALS[cli]`, by `agent_route.env_name_key`; an ambient
    entry withholds none), or, for a CLI whose sources are open-ended
    (opencode), only its declared base (`BASE_ENVIRONMENT[cli]`) and the
    kit's own names (`KIT_INHERITED`), then the route's and the account's declared pairs, the home and the token, the
    launch's one environment credential. The redaction removes every
    verbatim occurrence of the credential's exact value from each physical
    output line and from the captured stream, before the result, the usage,
    the session log, the raw log or the retention record reads it. An
    occurrence the launched process writes in another representation
    (escaped, encoded, or split across lines) is not removed: no standard
    encoder produces one for the token's ASCII characters (Python's
    `json.dumps` and Node's `JSON.stringify` leave them unescaped), so only
    the launched process can emit one by its own choice, and it already holds
    the token (the bound below). BOUNDS, not covered: credential sources the
    CLI reads from settings files (`apiKeyHelper`, a settings `env` block, a
    managed gateway sign-in); and the launched process itself, which holds
    the token as it held the OAuth credential file in that home before, so
    its own transcript in the home and its tool subprocesses can see it.

New form (the generated cell, joined): request: an adjudication request: the repository root, the brief class, the selected route row or none, the work item, the role (adjudicate when none), the operator's prompt-template overrides (none for the shipped templates), the wall deadline in seconds (7200 when none), the scope a review round is kept under (empty for an adjudication) and the account its entry names (none for the ambient login); or a repository root and an account, optionally with a route row, an environment and a status-command runner; or an account; or a repository root, a route row and an account, or a repository root, a registry and an entry; or a prepared launch; or an ambient environment and a prepared launch; answer: the retained session the call launches under, or none where retention does not cover it; or the account's readiness: ambient, signed in, missing or unknown; or the account's launch credential, its runner's token variable and the token, or nothing for an ambient entry or a login account; or the launch environment of an unretained launch, or none to inherit the ambient one; or the prepared launch: its family, template, model and tier, the route's and the account's declared pairs, the credential, the account home's variables and one absolute executable; or the runner's version line, empty when it cannot be read; or the probe environment; or the retained launch's environment, or none when it sets nothing; each refusal a sign-in refusal naming the account or the runner and why

| Clause | Class | Disposition |
|---|---|---|
| "the adjudication request and the sign-in probe, the surface the loop's route and the coordinator's entry point share." | C | leaves the body; what the seam is and who calls it |
| "`AdjudicationRequest` carries `root`, the brief class `brief`, `route` (the registry row the caller SELECTED;" | B | M, LLR-305: "The adjudication request carries the root, the brief, the selected route row, the work item, the role, the prompt-template overrides, the deadline, the scope and the account" |
| "None: no route)," | F | stays: the form; the member's absent value |
| "the work item `wi`, `role` (default ADJUDICATE), the operator's `prompt_templates` overrides (None: the shipped templates), the call's wall `deadline` in seconds (None: 7200), the `scope` a loop review round is kept under ("" for an adjudication;" | F | stays: the form; the request's members and their documented defaults (field names: docstring prose) |
| "WI-887)," | C | leaves the body; a work-item citation |
| "and the `account` its entry names (None: the ambient login;" | F | stays: the form; a request member and its absent value |
| "WI-798)." | C | leaves the body; a work-item citation |
| "`adjudication_keep(request)` returns the Keep the call launches under," | F | stays: the form; the call's answer (its name: docstring prose) |
| "or None where the `[adjudicator]` dial (or, for a review round, the `[reviewer]` dial) does not cover it;" | B | E, LLR-270: "A call that is not covered gets no keep" |
| "its lease is the deadline plus 300 s," | B | E, LLR-270: "A keep takes it for the call's wall deadline plus 300 seconds" |
| "and its governing template identity covers the templates of every class the dial retains," | B | M, LLR-305: "for an adjudication it keeps the retained-class identity" |
| "so switching between retained classes does not drain the session," | B | E, LLR-270: "so a call of any retained class judges under one identity" |
| "or, for a review round, the reviewer template its brief is built from." | B | M, LLR-305: "for a review it returns the once-resolved reviewer template text the brief is built from" |
| "`signin_status(root, account, row=None, env=None, run=None)`" | S | a binding name: docstring prose outside the body; the probe's name and signature |
| "reads an account's readiness from its own source only," | C | leaves the body; a summary of the clauses that follow, each classed below |
| "with no model call" | C | leaves the body; a fact about the runners' status commands, which read the home and call no model; which command is run, and that a token account's probe runs none, are LLR-305's ('For a login account's home, only documented command-and-exit pairs count'; 'its probe runs no command') |
| "and nothing created" | B | M, LLR-305: "A login account's home resolves without being created" |
| "(WI-798):" | C | leaves the body; a work-item citation |
| "`ambient` for an ambient entry" | F | stays: the form; a reading of the answer's alphabet |
| "(no account; no kit-held home and no sign-in gate);" | B | E, LLR-336: "an unqualified entry has its route env only and no kit-held home or sign-in gate" |
| "for a token account (one declaring a `token_file_variable`, OI-110 (b))" | C | leaves the body; what a token account is (LLR-336's account tables) and an open-item citation |
| "`signed-in` exactly when the file that variable names is present, readable and not empty," | B | M, LLR-305: "A token account is signed in exactly when the file its declared token-file variable names is present, readable and nonempty" |
| "else `missing` (an unset variable included)," | B | A-T, LLR-305 gains "and missing otherwise, an unset variable included"; driven by `tests/test_adjudicator_token.py::test_the_claude_probe_reads_the_token_file_and_runs_nothing`; named by TC-323, whose method already states 'otherwise missing' |
| "nothing run;" | B | M, LLR-305: "its probe runs no command" |
| "for a login account `missing` when its home is absent," | B | A-T, LLR-305 gains "and an absent home reads missing with nothing run"; driven by `tests/test_coordinator_adjudicate.py::test_the_probe_resolves_the_home_without_creating_it`; named by TC-323, whose method already states 'an absent home as missing without creating it' |
| "else its CLI's status command" | B | M, LLR-305: "For a login account's home, only documented command-and-exit pairs count" |
| "(`claude auth status`, `codex login status`)" | C | leaves the body; the runners' own status commands, facts about their tools; kept as docstring prose |
| "run under the launch's composed environment less the credential," | B | E, LLR-336: "qualified launch, version/sign-in probe and keep-warm use its environment rule" |
| "only its documented answers reading `signed-in` or `missing`," | B | M, LLR-305: "only documented command-and-exit pairs count" |
| "any other answer, failure or timeout `unknown`." | B | M, LLR-305: "another answer, failure or timeout is unknown" |
| "`launch_credential(account)` returns `{<the CLI's token variable>: token}`" | F | stays: the form; the call's answer (its name: docstring prose) |
| "(claude `CLAUDE_CODE_OAUTH_TOKEN`)," | C | leaves the body; a fact about the claude runner (IF-245's table) |
| "read at that launch from the account's declared file" | B | M, LLR-305: "from that row and the selected entry's account it derives the family, template, model, tier, route environment, account environment, account home and launch credential" |
| "(`{}` for an ambient entry or a login account)," | F | stays: the form; the answer's empty value |
| "or raises `SigninRefused`." | B | M, LLR-305: "An absent, unreadable or empty token file refuses before a lease" |
| "A covered call whose account does not read `signed-in` raises `SigninRefused` before any lease is taken." | B | A-T, LLR-305 gains "A retained call whose account does not read signed in is refused before any launch or lease, naming the setup action."; driven by `tests/test_coordinator_adjudicate.py::test_the_coordinator_route_refuses_a_retained_launch_not_signed_in`; `tests/test_coordinator_adjudicate.py::test_the_loop_route_refuses_a_retained_launch_not_signed_in`; named by TC-324, whose method and expected already state it; SR-227 states it |
| "THE ONE LAUNCH-ENVIRONMENT RULE (`_launch_parts`, composed once per call):" | S | a binding name: docstring prose outside the body; the rule's composing function; 'the one rule' is a design note |
| "the ambient environment, then the route's declared env, then the account's declared env, then the account home's variables (`session_adapters.home_env` over `session_keep.account_home`), then the credential;" | B | M, LLR-305: "then applying the route pairs, the account pairs, the home and the token as the launch's one environment credential" |
| "a name both the route's and the account's env declare, or a route env declaring its CLI's home variable under an account, is refused before launch." | B | E, LLR-336: "home-variable route envs, and route/account environment conflicts are named errors with no ambient or unqualified fallback" |
| "Every launch site takes it: an unretained launch through `launch_env(root, row, account)` / `entry_env(root, registry, entry)`, a retained one through `prepare_launch`, and the version and sign-in probes and keep-warm through the prepared launch." | B | E, LLR-336: "qualified launch, version/sign-in probe and keep-warm use its environment rule" |
| "The kit creates a token account's home, empty, never a login account's:" | B | E, LLR-336: "only token-account homes are created, empty" |
| "an absent login home refuses the launch naming the command that provisions it (`provision_command`)." | B | A-T, LLR-305 gains "At launch an absent login account home is refused, naming the sign-in command that provisions it under that home."; driven by `tests/test_accounts.py::test_a_login_account_with_no_home_is_refused_naming_its_provisioning`; named by TC-362, whose text gains the clause |
| "Every retained launch, an adjudication on either route or a keep-warm ping, is prepared by `prepare_launch(root, row, account)` from the registry row and account its caller SELECTED" | B | M, LLR-305: "Launch preparation reads no registry: from that row and the selected entry's account it derives" |
| "(the loop's from the registry it drew from, the coordinator's resolved entry, the warmer's own);" | C | leaves the body; who calls it |
| "the registry is not read again." | B | M, LLR-305: "No registry reread" |
| "It returns a `Prepared` launch from that one snapshot (its family, template, model and tier," | F | stays: the form; the answer (its type name: docstring prose) |
| "which the call launches and is accounted as;" | B | M, LLR-305: "the launch step launches and accounts the selected row rather than the caller's copies" |
| "the route's and the account's declared pairs, never a merged environment; the credential; the account home;" | F | stays: the form; the answer's parts |
| "and the ONE executable, an absolute path resolved there once on the `PATH` of the composed launch environment," | B | M, LLR-305: "resolved once to an absolute executable on that environment's search path" |
| "a name with a directory part taken against the root)." | B | A-N, LLR-305 gains "a runner token with a directory part being taken against the repository root instead"; driven by `tests/test_adjudicator_token.py::test_a_runner_named_with_a_directory_part_resolves_against_the_root`; breakage: a runner token with a directory part is left relative to the working directory |
| "The runner-version probe (`cli_version(prepared)`) and the launch both run that executable" | B | M, LLR-305: "The runner-version probe and the retained launch run that executable" |
| "and never resolve the command name again." | B | M, LLR-305: "resolved once" |
| "The probe runs under `probe_env(prepared)`, the composed launch environment less the credential's names, so it never receives the token." | B | M, LLR-305: "The probe environment is the prepared environment with the launch credential withheld" |
| "It raises `SigninRefused` when the runner does not resolve on that `PATH` (`RUNNER_REFUSAL`, naming the runner and whether the `PATH` is the route's declared one or the ambient one)," | B | M, LLR-305: "failure refuses before a lease and names the runner and the declared or ambient search path" |
| "when the token cannot be read," | B | M, LLR-305: "An absent, unreadable or empty token file refuses before a lease" |
| "or when the route or the declared account declares a source its CLI ranks above the account's own (`COMPETING_CREDENTIALS[cli]`, any value;" | B | M, LLR-305: "its route or account environment may not declare a credential source its runner ranks above its account home" |
| "names compared by `agent_route.env_name_key`, case-insensitively on Windows)" | B | M, LLR-305: "names compare under platform case rules" |
| "or a token account's template carries `--bare` (`refuse_competing`)." | B | M, LLR-305: "only a token account's template may not carry the runner's bare-mode flag" |
| "A token refusal names dev-setup and the variable" | B | M, LLR-305: "naming the declared variable and the setup step" |
| "or the conflict," | B | A-T, LLR-305 gains "a token account's competing-credential refusal names what was declared and the setup step"; driven by `tests/test_adjudicator_token.py::test_a_route_declaring_a_competing_credential_is_refused_before_launch`; named by TC-330, whose text gains the clause; the test asserts the declared name (a competing source, the token variable or the bare-mode flag) and the setup step in the refusal |
| "never the path or the token;" | B | M, LLR-305: "but never its path or value" |
| "nothing signs in, nothing is stripped silently, and nothing falls back to OAuth, the ambient login, a fresh session or another account's home." | B | M, LLR-305: "No registry reread, fallback or automatic sign-in occurs" |
| "`compose_env(ambient, prepared)` is a retained launch's environment," | S | a binding name: docstring prose outside the body; the composing call's name and signature |
| "and `call.env` is not consulted:" | B | A-N, LLR-305 gains "a retained launch never consults the environment its caller hands it"; driven by `tests/test_adjudicator_token.py::test_a_retained_launch_never_consults_the_callers_environment`; breakage: a retained launch composes its environment from the caller's environment |
| "the ambient environment less every name the launch sets and, under a declared account, every source its CLI ranks above the account's own home or token (`COMPETING_CREDENTIALS[cli]`, by `agent_route.env_name_key`;" | B | M, LLR-305: "The launch environment is composed" |
| "an ambient entry withholds none)," | B | E, LLR-270: "the ambient environment for an unqualified one" |
| "or, for a CLI whose sources are open-ended (opencode), only its declared base (`BASE_ENVIRONMENT[cli]`) and the kit's own names (`KIT_INHERITED`)," | B | M, LLR-305: "For a qualified OpenCode account, the environment starts from its declared platform and network-transport base plus the kit-owned names" |
| "then the route's and the account's declared pairs, the home and the token, the launch's one environment credential." | B | M, LLR-305: "then applying the route pairs, the account pairs, the home and the token as the launch's one environment credential" |
| "The redaction removes every verbatim occurrence of the credential's exact value from each physical output line and from the captured stream, before the result, the usage, the session log, the raw log or the retention record reads it." | B | M, LLR-305: "The launch step redacts each verbatim occurrence of the credential value from physical output lines and the captured stream before the result, usage, logs or records consume it" |
| "An occurrence the launched process writes in another representation (escaped, encoded, or split across lines) is not removed:" | B | M, LLR-305: "escaped, encoded and line-split representations are outside that bound" |
| "no standard encoder produces one for the token's ASCII characters (Python's `json.dumps` and Node's `JSON.stringify` leave them unescaped), so only the launched process can emit one by its own choice, and it already holds the token (the bound below)." | C | leaves the body; rationale |
| "BOUNDS, not covered: credential sources the CLI reads from settings files (`apiKeyHelper`, a settings `env` block, a managed gateway sign-in);" | B | M, LLR-305: "settings-file credential sources are outside this boundary" |
| "and the launched process itself, which holds the token as it held the OAuth credential file in that home before, so its own transcript in the home and its tool subprocesses can see it." | C | leaves the body; a bound and its rationale: the redaction's sinks are LLR-305's (physical output lines and the captured stream), so the launched process's own writes in the account home lie outside them; no promise |

### 4.2 Group 3's rows and cases

**LLR-347** (CLARITY; detail 958 to 1,140 characters). Gains one sentence
from IF-245: "A session's read lists the session's own invocation first, then
each sub-agent's by depth and then by agent identity, and the reader writes
nothing under the provider home it reads." The order was driven already
(A-T); the read that writes nothing is driven by a new test (A-N). One
standing clause, "orders messages by first appearance", had no test that
distinguishes first from last appearance (a message's records sit together in
every fixture), so it is tested now. Clause to test (TC-386, TC-387, TC-388,
TC-389; each test tagged by its function or named in its case's evidence):

| Clause | Test |
|---|---|
| accepts usage only from assistant message usage | `tests/test_claude_transcripts.py::test_the_parents_tool_result_summary_is_never_read` |
| orders messages by first appearance | `tests/test_claude_transcripts.py::test_messages_are_ordered_by_their_first_appearance` (new: a moved stop record leaves its message first) |
| takes each message id's last record | `tests/test_claude_transcripts.py::test_each_invocation_usage_is_its_unique_message_sum`; `tests/test_claude_transcripts.py::test_a_repeated_record_adds_nothing` |
| a message is final when a non-null stop reason occurs | `tests/test_claude_transcripts.py::test_an_open_last_message_is_named_and_not_counted` |
| or a later assistant message follows | `tests/test_claude_transcripts.py::test_a_message_without_a_stop_record_is_final_once_a_later_message_follows` |
| or, for a sub-agent's last message, a notice written at or after it: a task notification naming the agent | `tests/test_claude_transcripts.py::test_a_background_agents_task_notice_makes_its_last_message_final` |
| or, for an agent its spawner waited on, the spawner's tool result for its call | `tests/test_claude_transcripts.py::test_a_finished_agents_unstopped_hand_back_is_counted_at_its_last_record` |
| a notice older than the message is no evidence ("at or after") | `tests/test_claude_transcripts.py::test_an_agent_with_no_evidence_of_finishing_keeps_its_last_message_open` |
| a session's own transcript is never finished by a notice | `tests/test_claude_transcripts.py::test_no_finish_notice_finishes_the_sessions_own_last_message` |
| only a transcript's last message may remain open; it is named and not counted | `tests/test_claude_transcripts.py::test_an_open_last_message_is_named_and_not_counted` |
| nor crossed by a cursor | `tests/test_usage_ingest.py::test_an_open_message_is_recorded_once_final_and_the_contributions_equal_the_completed_transcript` |
| a final message without a stop record is counted at its last record as partial | `tests/test_claude_transcripts.py::test_a_finished_agents_unstopped_hand_back_is_counted_at_its_last_record`; `tests/test_claude_transcripts.py::test_a_message_without_a_stop_record_is_final_once_a_later_message_follows` |
| reasoning empty unless every counted message reports it | `tests/test_claude_transcripts.py::test_each_invocation_usage_is_its_unique_message_sum` (the agent counting an unstopped message has none) |
| the record sums fresh input, cache read, cache write and output | `tests/test_claude_transcripts.py::test_each_invocation_usage_is_its_unique_message_sum`; `tests/test_claude_transcripts.py::test_the_main_sum_equals_the_clis_own_result` |
| selects the last non-synthetic counted model | `tests/test_claude_transcripts.py::test_the_response_model_is_the_last_counted_model_not_named_synthetic` |
| identifies the cli and provider | `tests/test_usage_ingest.py::test_one_ingest_records_four_logs_with_the_usage_vocabulary` |
| the session's own invocation first, then each sub-agent's by depth and then by agent identity (new) | `tests/test_claude_transcripts.py::test_a_session_with_nested_agents_yields_four_invocations_with_their_identities` (the depth-0, depth-1 and two depth-2 invocations in that order, the two depth-2 agents in identity order) |
| the reader writes nothing under the provider home it reads (new) | `tests/test_claude_transcripts.py::test_reading_a_session_writes_nothing_under_the_claude_home` (new) |

**LLR-269** (CLARITY; detail 2,994 to 3,305 characters: over 2,000). Gains
three clauses from IF-246: a command template that cannot be built is refused
before anything is accounted or launched, and the call step records nothing
for it (A-N); in a claimed linked worktree the log is written to the
directory its caller names, else to the worktree's iteration directory, and a
caller's directory is not used outside a lane (A-T for the lane, with a new
test for the other side); and an unretained resume identifier launches the
call in its runner's resume form (A-T). Clause to test (TC-265, module-tagged
on `tests/test_session_service.py`; TC-351; TC-384):

| Clause | Test |
|---|---|
| a role hands the service only the data a call differs by (root, role, template, model, prompt, provider, tier, route id, source event, attempt id, attribution, environment, deadlines, renderer, attached) | `tests/test_session_service.py::test_act_launches_through_the_adapter_and_accounts_the_call` |
| the service owns every launch and record step | `tests/test_session_service.py::test_only_the_service_launches_a_provider_runner`; `tests/test_session_service.py::test_only_the_service_writes_a_session_log` |
| the launch step builds the command line, lets the runner's adapter prepare it, reads the final text through the adapter | `tests/test_session_service.py::test_act_launches_through_the_adapter_and_accounts_the_call` (a codex call returns its last-message text) |
| launches it headless or, attached, to the terminal | `tests/test_session_service.py::test_act_launches_through_the_adapter_and_accounts_the_call`; `tests/test_session_service.py::test_a_ctrl_c_in_an_attached_sitting_persists_a_complete_record` |
| fills the accounting: invocation id, timestamps, wall seconds, exit code, timeout kind | `tests/test_session_service.py::test_act_launches_through_the_adapter_and_accounts_the_call`; `tests/test_session_service.py::test_a_timeout_keeps_partial_usage_and_its_kind`; `tests/test_session_service.py::test_each_call_gets_a_new_invocation_id` |
| the usage record with its usage source and status: known, partial, unavailable | `tests/test_session_service.py::test_act_launches_through_the_adapter_and_accounts_the_call` (known); `tests/test_session_service.py::test_a_timeout_keeps_partial_usage_and_its_kind` (partial); `tests/test_session_service.py::test_a_failed_spawn_is_accounted_with_unavailable_usage` (unavailable) |
| the latest request's session id and context occupancy | `tests/test_session_service.py::test_call_records_one_log_with_the_usage_record_and_the_raw_stream` |
| a launch that raises is accounted with unavailable usage and re-raised | `tests/test_session_service.py::test_a_runner_exception_is_accounted_then_reraised` |
| a command template that cannot be built is refused before anything is accounted or launched, the call step recording nothing (new) | `tests/test_session_service.py::test_a_template_that_cannot_be_built_is_refused_before_anything_is_accounted` (new) |
| the record step writes one log from the caller's row overlaid by the accounting, the whole stream its transcript | `tests/test_session_service.py::test_call_records_one_log_with_the_usage_record_and_the_raw_stream`; `tests/test_session_service.py::test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file` |
| writes the raw stream to the file the caller names | `tests/test_session_service.py::test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file` |
| makes its own telemetry commit | `tests/test_session_service.py::test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file` |
| the call step is the launch then the record with the standard row, named for the invocation id | `tests/test_session_service.py::test_call_records_one_log_with_the_usage_record_and_the_raw_stream` |
| recording an interrupted or failed launch too | `tests/test_session_service.py::test_a_ctrl_c_in_an_attached_sitting_persists_a_complete_record` |
| a caller's step runs with the outcome, or none when the launch raised, before the log is written | `tests/test_session_service.py::test_call_runs_the_callers_seam_between_act_and_record` |
| the worker loop, the hands-on sitting, the route probe and the dual-plan hats launch through it; no other module calls the launch or the log writer | `tests/test_session_service.py::test_only_the_service_calls_the_headless_or_attached_launch`; `tests/test_session_service.py::test_only_the_service_writes_a_session_log` |
| the session mode, fresh unless a retained session resumes or an unretained thread is resumed, and the keep scope | `tests/test_session_keep.py::test_two_iteration_rounds_resume_one_review_session`; `tests/test_session_keep.py::test_an_unretained_call_logs_a_fresh_unscoped_session`; `tests/test_session_service.py::test_a_resumed_call_launches_the_resume_form_and_logs_resumed` |
| audit columns no gate or scheduler reads | `tests/test_session_service.py::test_no_gate_or_scheduler_names_the_session_mode_or_keep_scope_column` |
| commits a log only from a claimed linked worktree, the close-first case included | `tests/test_codex_call_git.py::test_lane_ness_follows_the_written_predicate_and_the_close_first_case`; `tests/test_session_service.py::test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file` |
| there to the directory its caller names, else to the worktree's iteration directory (new) | `tests/test_session_service.py::test_the_worker_record_takes_the_callers_row_and_the_raw_stream_file` (the caller's directory); `tests/test_session_service.py::test_a_refused_telemetry_commit_is_reported_to_the_caller` (the iteration directory) |
| the shared checkout, a detached checkout or an unclaimed branch spools and commits nothing | `tests/test_session_service.py::test_a_call_outside_a_lane_spools_its_log_and_commits_nothing`; `tests/test_codex_call_git.py::test_concurrent_calls_from_one_detached_checkout_each_spool_their_own_log`; `tests/test_codex_call_git.py::test_lane_ness_follows_the_written_predicate_and_the_close_first_case` (the unclaimed branch) |
| a caller's directory unused outside a lane (new) | `tests/test_session_service.py::test_outside_a_lane_a_callers_log_directory_is_not_used` (new) |
| an unreadable claim read adds no claim; it spools only when neither readable tree establishes the claim | `tests/test_session_service.py::test_an_unreadable_lane_reading_spools` (both readings); `tests/test_codex_call_git.py::test_lane_ness_follows_the_written_predicate_and_the_close_first_case` (the trunk-unreadable rows) |
| a spool write failure raises without a commit | `tests/test_session_service.py::test_an_unwritable_spool_raises_and_commits_nothing` |
| a refused telemetry commit is reported; the caller is handed the path, spooled or committed, and the refusal | `tests/test_session_service.py::test_a_refused_telemetry_commit_is_reported_to_the_caller`; `tests/test_session_service.py::test_a_call_outside_a_lane_spools_its_log_and_commits_nothing` (the report) |
| a resumed thread with retained-session input is refused before accounting | `tests/test_session_service.py::test_a_call_with_both_keep_and_resume_is_refused_before_accounting` |
| an unretained resume launches the runner's resume form (new) and records the resumed mode without retaining it | `tests/test_session_service.py::test_a_resumed_call_launches_the_resume_form_and_logs_resumed` |
| standard call-log names distinct from gate-log names | `tests/test_session_service.py::test_the_standard_call_log_name_is_never_a_gate_log_name` |

**LLR-305** (CLARITY; detail 3,456 to 4,037 characters: over 2,000). Gains
seven clauses from IF-282, five driven by tests its cases already name (A-T)
and two by new tests (A-N): a token account reads missing otherwise, an unset
variable included; an absent login home reads missing with nothing run; at
launch an absent login account home is refused, naming the sign-in command
that provisions it under that home; a retained call whose account does not
read signed in is refused before any launch or lease, naming the setup action
(SR-227 states it; TC-324 already did); a token account's competing-credential
refusal names what was declared and the setup step; a retained launch never
consults the environment its caller hands it (new test); and a runner token
with a directory part is taken against the repository root (new test).
Clause to test (TC-322, TC-323, TC-324, TC-330, TC-362, TC-365):

| Clause | Test |
|---|---|
| the request carries root, brief, selected row, work item, role, overrides, deadline, scope, account | `tests/test_coordinator_adjudicate.py::test_the_loop_composes_the_same_keep_request_as_before` |
| both callers compose it once; the keep step derives the governing templates, then plans with the selected row | `tests/test_coordinator_adjudicate.py::test_the_loop_composes_the_same_keep_request_as_before` |
| preparation reads no registry and derives family, template, model, tier, environments, home and credential from the row and the account | `tests/test_adjudicator_token.py::test_a_row_changed_after_selection_launches_the_selected_row`; `tests/test_adjudicator_token.py::test_a_retained_call_launches_its_prepared_route_not_the_callers` |
| a token account is signed in exactly when its file is present, readable and nonempty | `tests/test_adjudicator_token.py::test_the_claude_probe_reads_the_token_file_and_runs_nothing`; `tests/test_accounts.py::test_the_signin_probe_reads_a_token_account_from_its_file_only` |
| and missing otherwise, an unset variable included (new) | `tests/test_adjudicator_token.py::test_the_claude_probe_reads_the_token_file_and_runs_nothing` (unset and absent read missing); `tests/test_coordinator_adjudicate.py::test_the_probe_resolves_the_home_without_creating_it` |
| its probe runs no command | `tests/test_adjudicator_token.py::test_the_claude_probe_reads_the_token_file_and_runs_nothing` |
| a login account's home resolves without being created | `tests/test_coordinator_adjudicate.py::test_the_probe_resolves_the_home_without_creating_it` |
| an absent home reads missing with nothing run (new) | `tests/test_coordinator_adjudicate.py::test_the_probe_resolves_the_home_without_creating_it` |
| at launch an absent login home is refused naming the sign-in that provisions it (new) | `tests/test_accounts.py::test_a_login_account_with_no_home_is_refused_naming_its_provisioning` |
| only documented command-and-exit pairs count: the Codex pairs, blank lines and the path-alias warning aside | `tests/test_coordinator_adjudicate.py::test_the_probe_reports_signed_in_missing_or_unknown`; `tests/test_coordinator_adjudicate.py::test_an_undocumented_probe_answer_is_unknown` |
| the Claude pairs | `tests/test_accounts.py::test_the_claude_status_reader_takes_only_its_documented_pairs` |
| another answer, failure or timeout is unknown | `tests/test_coordinator_adjudicate.py::test_a_probe_that_fails_or_times_out_reports_unknown`; `tests/test_coordinator_adjudicate.py::test_an_undocumented_probe_answer_is_unknown` |
| an absent, unreadable or empty token file refuses before a lease, naming the variable and the setup step, never the path or value | `tests/test_adjudicator_token.py::test_a_token_that_cannot_be_read_refuses_before_launch`; `tests/test_accounts.py::test_a_token_account_whose_token_cannot_be_read_is_refused_before_its_home` |
| a retained call not reading signed in is refused before any launch or lease, naming the setup action (new) | `tests/test_coordinator_adjudicate.py::test_the_coordinator_route_refuses_a_retained_launch_not_signed_in`; `tests/test_coordinator_adjudicate.py::test_the_loop_route_refuses_a_retained_launch_not_signed_in` |
| a declared competing source is refused, for every declared account | `tests/test_accounts.py::test_a_login_account_whose_route_or_account_declares_a_competing_source_is_refused`; `tests/test_accounts.py::test_a_gemini_login_account_whose_route_declares_a_vertex_source_is_refused`; `tests/test_adjudicator_token.py::test_a_route_declaring_a_competing_credential_is_refused_before_launch`; `tests/test_adjudicator_token.py::test_a_route_declaring_the_ambient_value_is_still_refused` |
| a token account may not declare its token variable | `tests/test_adjudicator_token.py::test_a_route_declaring_a_competing_credential_is_refused_before_launch` (the token variable's case) |
| only a token account's template may not carry the bare-mode flag | `tests/test_accounts.py::test_only_a_token_accounts_template_is_refused_for_the_bare_flag`; `tests/test_adjudicator_token.py::test_keep_warm_with_a_bare_route_is_refused_before_any_lease` |
| a token account's competing-credential refusal names what was declared and the setup step (new) | `tests/test_adjudicator_token.py::test_a_route_declaring_a_competing_credential_is_refused_before_launch` |
| names compare under platform case rules | `tests/test_adjudicator_token.py::test_the_name_key_folds_case_on_windows_semantics_only` |
| settings-file credential sources are outside this boundary | a bound, no obligation: nothing to drive (items) |
| the launch environment: the names the launch sets and the competing names removed, then the route pairs, the account pairs, the home and the token | `tests/test_adjudicator_token.py::test_competing_ambient_credentials_never_reach_the_retained_launch`; `tests/test_accounts.py::test_a_qualified_login_launch_withholds_every_ambient_credential_its_cli_ranks_above_the_home`; `tests/test_accounts.py::test_a_token_account_launch_carries_only_its_own_token`; `tests/test_adjudicator_token.py::test_the_token_is_read_at_launch_and_never_logged` |
| a retained launch never consults the environment its caller hands it (new) | `tests/test_adjudicator_token.py::test_a_retained_launch_never_consults_the_callers_environment` (new) |
| the runner is the template's first token after substitution, resolved once to an absolute executable on the search path | `tests/test_adjudicator_token.py::test_the_runner_resolves_after_the_template_substitution`; `tests/test_adjudicator_token.py::test_the_probe_and_the_launch_run_the_one_prepared_executable` |
| a token with a directory part taken against the repository root (new) | `tests/test_adjudicator_token.py::test_a_runner_named_with_a_directory_part_resolves_against_the_root` (new) |
| failure refuses before a lease, naming the runner and the declared or ambient path | `tests/test_adjudicator_token.py::test_a_runner_not_on_the_launch_path_is_refused_before_any_lease` |
| the version probe and the launch run that executable; the selected row is launched and accounted, not the caller's copies | `tests/test_adjudicator_token.py::test_the_probe_and_the_launch_run_the_one_prepared_executable`; `tests/test_adjudicator_token.py::test_a_retained_call_launches_its_prepared_route_not_the_callers`; `tests/test_adjudicator_token.py::test_a_keep_warm_ping_launches_one_route_snapshot` |
| the probe environment withholds the credential | `tests/test_adjudicator_token.py::test_the_version_probe_never_receives_the_credential`; `tests/test_adjudicator_token.py::test_the_version_probe_runs_under_the_prepared_environment` |
| verbatim occurrences redacted from output lines and the stream before the result, usage, logs or records | `tests/test_adjudicator_token.py::test_an_echoed_token_is_redacted_from_every_sink`; `tests/test_adjudicator_token.py::test_the_token_is_read_at_launch_and_never_logged` |
| escaped, encoded and line-split representations outside that bound | a bound, no obligation: nothing to drive (items) |
| a qualified OpenCode account starts from its declared base and the kit-owned names, then the pairs and the home, never the ambient environment | `tests/test_accounts.py::test_a_qualified_opencode_launch_starts_from_the_declared_base`; `tests/test_accounts.py::test_a_qualified_opencode_launch_keeps_the_kit_owned_names`; `tests/test_accounts.py::test_a_key_declared_for_a_qualified_opencode_launch_is_carried` |
| an OpenCode account declaring its auth-content variable is refused | `tests/test_accounts.py::test_a_qualified_opencode_entry_declaring_its_auth_content_is_refused` |
| no registry reread, fallback or automatic sign-in | `tests/test_adjudicator_token.py::test_a_row_changed_after_selection_launches_the_selected_row` (no reread); `tests/test_coordinator_adjudicate.py::test_the_coordinator_route_refuses_a_retained_launch_not_signed_in` (no fresh launch, no home, no record); `tests/test_adjudicator_token.py::test_the_claude_probe_reads_the_token_file_and_runs_nothing` (no sign-in run) |
| the governing-template step: a review's once-resolved reviewer template, an adjudication's retained-class identity, the role passed by the keep step | `tests/test_coordinator_adjudicate.py::test_a_retained_reviewers_identity_is_its_own_template`; `tests/test_session_keep.py::test_a_review_rounds_brief_and_identity_share_one_template_read`; `tests/test_coordinator_adjudicate.py::test_switching_retained_classes_with_nothing_edited_keeps_the_session` |
| an actable retained set's identity covers the act brief, by its override text, else its shipped text | `tests/test_coordinator_adjudicate.py::test_the_identity_covers_the_act_brief_for_an_actable_retained_class` |

**LLR-340** (group 2's row, constraining IF-297): IF-246's clause "a session launch so refused releases its retained session's lease" (A-T, driven by `tests/test_hooks_on_routes.py::test_act_refuses_a_hookless_checkout`, which TC-370 names) was applied in group 2's commit with group 2's own edits, so that the row is amended once; its whole clause-to-test table is group 2's.

**Cases amended** (text only, each `Accepted`):

- **TC-265** (method, 2,371 to 2,689): states the unbuildable template's
  refusal before accounting with no log or commit, the worker's log written to
  the directory it names, a lane's log by default in its iteration directory,
  and a caller's directory going unused outside a lane; its code names (a
  process-open class, a shell-system call, a checked-output call) are scrubbed
  to prose.
- **TC-386** (method 220 to 425, expected 143 to 265): states the invocation
  order and the read writing nothing under the provider home.
- **TC-330** (method 1,218 to 1,534, expected 259 to 485): its method listed
  sixteen test names and a command-line flag; it now states, in contract
  prose, each LLR-305 clause its tests drive, the two new tests' clauses and
  the competing refusal's naming, and states no keep-warm clause of LLR-270
  (its keep-warm tests stay tagged; the case now states only their LLR-305
  side: a bare-mode refusal before any lease and one route snapshot).
- **TC-362** (method 136 to 181, expected 61 to 202): states the absent login
  home's refusal naming its provisioning, the home left uncreated.
- **TC-370** (group 2's case): its statement of the lease released on a hooks
  refusal went in with group 2's commit.
- Unchanged: TC-323 already states the token account's "otherwise missing" and
  the absent login home's "missing without creating it"; TC-324 already states
  the not-signed-in refusal before state changes; TC-387 already states the
  first-appearance order its new test drives.

No case states a clause another row owns. The constraining rows of this group
are all amended (LLR-347, LLR-269, LLR-305).

### 4.3 Group 3's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the transcript reader writes a marker file into the home it reads | `test_reading_a_session_writes_nothing_under_the_claude_home` | `AssertionError: assert {'projects': ...ue, b''), ...} == {'projects': ...ue, b''), ...}` | 1 failed in 0.36s |
| messages are ordered by their last appearance | `test_messages_are_ordered_by_their_first_appearance` | `AssertionError: assert ['msg_011CgD8...pWkCdQhKKdqc'] == ['msg_011CgD8...TuoWCqnyQJtZ']` | 1 failed in 0.29s |
| the launch step accounts the call's identity before it builds the command line | `test_a_template_that_cannot_be_built_is_refused_before_anything_is_accounted` | `AssertionError: assert {'invocation-...ent': '', ...} == {}` | 1 failed in 0.58s |
| a caller's log directory is used outside a lane | `test_outside_a_lane_a_callers_log_directory_is_not_used` | `AssertionError: assert WindowsPath('D:/rt1025/bt/brk3/test_outside_a_lane_a_callers_0/logs') == WindowsPath('D:/rt1025/bt/brk3/test_outside_a_lane_a_c` | 1 failed in 0.51s |
| a runner token with a directory part is left relative to the working directory | `test_a_runner_named_with_a_directory_part_resolves_against_the_root` | `session_service.SigninRefused: keep [ANTHROPIC]: refused before launch: the runner 'runners\\claude.cmd' is not found on the ambient PATH. Install it ` | 1 failed in 0.51s |
| a retained launch composes its environment from the caller's environment | `test_a_retained_launch_never_consults_the_callers_environment` | `AssertionError: assert 'CALLER_ONLY_1025' not in {'CALLER_ONLY_1025': 'from-the-caller', 'CLAUDE_CONFIG_DIR': 'D:\\rt1025\\bt\\brk5\\user-config\\0e85` | 1 failed in 0.49s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 3 commit" -->

### 4.4 Group 3's items for the coordinator

- **D7 proposed**: IF-245's "and removes the scratch file" (the codex adapter's
  result read deletes its own temporary last-message file). A cleanup no
  consumer relies on: nothing reads the file after the result is taken.
  Checked true of the code: the codex adapter's result read deletes the file;
  the plain and opencode adapters make none; the launch step calls the same
  read on a launch that raises. Not quite "no test drives it": an untagged unit
  test in `tests/test_session_stdin.py`
  (`test_codex_lastmsg_read_reads_then_deletes`) drives the helper. The
  alternative is A-T in LLR-026, the row that owns the codex last-message
  file ("A Codex session also captures that tool's own last-message file as
  the result"), that test taking TC-026's tag and TC-026 stating it; that puts
  LLR-026 (1,624 characters, slice 2's row) and TC-026 before a sitting whole.
  LLR-347, the constraining row, is the transcript reader's (SR-244) and is no
  home for it. Kept as docstring prose "pending the coordinator's ruling".
- **Rows of another group**: LLR-340 and TC-370 are group 2's (LLR-340
  constrains IF-297). IF-246's "a refused retained call's lease released" on a
  hooks refusal is stated by no row (LLR-317's lease release is the blackout's
  alone); it is A-T in LLR-340, and the builder applied the two edits in group
  6's commit.
- **Judgements to confirm**:
  1. IF-246's "or a root whose worktree records cannot be read" is M on
     LLR-269's "it spools only when neither readable tree establishes the
     linked worktree's claim": with the worktree records unreadable no tree is
     read, so none establishes the claim
     (`tests/test_session_service.py::test_an_unreadable_lane_reading_spools[worktree-records]`
     drives it under TC-384). The alternative is an A clause naming the
     worktree records.
  2. IF-246's "raises `HooksOffRefused` first, for every call" is E on
     LLR-340's "Each route applies that result before it creates
     route-specific work", the blackout read being the launch route's own
     work. No test drives the precedence when both refusals hold; the
     alternative is A-N in LLR-340 (a hookless checkout inside a blackout
     window refuses as hooks-off).
  3. IF-245's "five calls" is F with the count left out of the form: an
     adapter also answers the keep's mint, resume and one-turn calls and the
     compaction call, which are other seams' forms (the keep's, IF-266's), so
     "five" counts this seam's calls, not the adapter's.
  4. IF-245's per-runner home and token variable names and Claude Code's
     transcript layout, and IF-282's status command names, are C: facts about
     the runners' own tools, kept as docstring prose beside the tables.
- **Bounds with nothing to drive**: LLR-305's "settings-file credential
  sources are outside this boundary" and "escaped, encoded and line-split
  representations are outside that bound" state what the guarantee does not
  cover; no test can drive a non-obligation. Kept as written; not proposed for
  a cut (each narrows what a reader may rely on, which a cut would widen).
- **The eighteenth sitting's lesson, checked**: no clause written here narrows
  its parent. LLR-347's two (SR-244) add a guarantee and an order; LLR-269's
  unbuildable-template clause is consistent with SR-222's "every model session
  it launches" (nothing launches), and the caller's directory going unused
  outside a lane with SR-243's "writes its log without a shared commit";
  LLR-305's not-signed-in refusal is SR-227's own clause, and the others
  narrow nothing SR-227 or SR-239 states. One existing clause, not written
  here, does: LLR-269's "An unreadable claim read adds no claim; it spools
  only when neither readable tree establishes the linked worktree's claim"
  spools a lane whose claim cannot be read, while SR-243's acceptance
  criteria say a session "in such claimed work ... commits with that work"
  and do not state the unreadable case. A sitting reading LLR-269 whole may
  return it as narrowing SR-243; the candidate SR text, if the coordinator
  wants it: SR-243's criteria gain "A claim that cannot be read establishes no
  claimed work, so its session's log is written without a commit."
- **X**: none. **CLARITY cuts**: none. **Obligations brought back**: none.
- **E rows quoted, not touched**: LLR-266, LLR-267, LLR-268 and LLR-317 (each
  names code: a slice that amends one must scrub it), LLR-336 (names a cell
  key), LLR-348, LLR-351, LLR-352, LLR-353, LLR-354, and LLR-270 (group 4's
  row: IF-246 and IF-282 quote eleven of its phrases: "A retained call is an
  ordinary call of the session service. It resumes in its runner's own resume
  form", "the selected account's home for a qualified entry, and the ambient
  environment for an unqualified one, which has no account home", "AFTER A
  CALL, when its bookkeeping marker is applied: ...", "A launch that raises
  retires the session it resumed", "is taken only on a route whose runner
  bounds a call to one turn", "With the reset percent and the keep-warm
  minutes both on, the dispatcher builds a keep-warm", "runs on its own
  thread, so the tick never waits", "A call that is not covered gets no
  keep", "A keep takes it for the call's wall deadline plus 300 seconds", "so
  a call of any retained class judges under one identity", "the ambient
  environment for an unqualified one"; if group 4 rewords LLR-270, the
  builder re-checks these quotes).
- **Found, not fixed**: TC-330's expected names "the account home's CLI
  transcript" as excluded, which LLR-305 states only by the redaction's sinks
  (output lines and the captured stream); true, left. TC-370 is shared by
  groups 1 (LLR-300), 2 and 6 (LLR-140, LLR-340).
- **Pins**: none. No test pins the three bodies' prose or reads either
  module's docstring (one reads a method's), neither module builds `--help`
  from its docstring (neither has a command line), no source line of either is
  pinned, no template or dogfood twin carries the bodies, and no test copies
  the live interface registry and edits IF-245's, IF-246's or IF-282's cell
  (`tests/test_accounts.py` names IF-245 in two comments only).

## 5. Group 4: the keep-warm lease

### 5.1 The bodies

#### IF-272 (call, CMP-008; LLR-270) in `project-trajectory/scripts/session_keep.py`

Old body:

    `primary_out_dir(root)` returns the primary checkout's
    `out/` directory: the parent of the git common directory when that
    directory is named `.git`, else `root` itself (git unavailable, or not a
    repository).

New form (the generated cell, joined): request: a repository root; answer: the primary checkout's untracked output directory

| Clause | Class | Disposition |
|---|---|---|
| "`primary_out_dir(root)`" | S | a binding name: docstring prose outside the body; the call's name and signature; kept as docstring prose |
| "returns the primary checkout's `out/` directory:" | F | stays: the form; the answer; the directory is named by its class, the primary checkout's untracked output directory, not its path |
| "the parent of the git common directory when that directory is named `.git`," | B | M, LLR-270: "The primary checkout's output directory is the untracked output directory in the parent of the git common directory when that directory is named .git" |
| "else `root` itself (git unavailable, or not a repository)." | B | M, LLR-270: "and in the root given otherwise (git gives no answer, or the root is in no repository)" |

#### IF-273 (call, CMP-008; LLR-270) in `project-trajectory/scripts/session_keep.py`

Old body:

    `dir_lock(directory, wait=10.0)` is an exclusive-file
    context manager: it creates `directory`, holds `directory/.lock` (created
    exclusively; one older than two minutes is stale and taken over), yields
    `directory`, and raises StoreBusy when the lock stays held past `wait`.
    The exclusive create is read once per attempt. Created, the lock is the
    caller's. Refused as existing, it is held and the stale rule applies.
    Refused as access denied (a `PermissionError`, which Windows returns
    while a holder's delete of the lock is still running), it is held and
    retried within `wait` like an existing lock. Any other refusal is raised
    as itself, at once. So an attempt reads the lock as the caller's, as held
    by an existing lock, or as held by an access refusal, and only the last
    attempt's reading is kept: past `wait`, StoreBusy names the lock path
    and, when the last create was refused as access denied, that refusal.

New form (the generated cell, joined): request: a directory and a wait in seconds; answer: the directory, created and held under its exclusive lock file until the holder leaves; or a busy refusal naming the lock file, with the last create's access-denied refusal when there was one; or any other refusal of the lock file's create, as itself

| Clause | Class | Disposition |
|---|---|---|
| "`dir_lock(directory, wait=10.0)`" | S | a binding name: docstring prose outside the body; the call's name, its signature and its default wait; kept as docstring prose |
| "is an exclusive-file" | B | M, LLR-270: "The directory lock is the exclusive-file lock of a named runtime-store directory" |
| "context manager:" | F | stays: the form; the answer's kind: the directory, held for the caller's block until it leaves |
| "it creates `directory`," | B | M, LLR-270: "it creates the directory" |
| "holds `directory/.lock` (created exclusively;" | B | M, LLR-270: "holds a lock file there created exclusively" |
| "one older than two minutes is stale and taken over)," | B | M, LLR-270: "A lock file older than two minutes is stale and is taken over" |
| "yields `directory`," | F | stays: the form; the answer: the directory |
| "and raises StoreBusy when the lock stays held past `wait`." | B | M, LLR-270: "a lock still held when the wait ends is refused as busy" |
| "The exclusive create is read once per attempt." | C | leaves the body; how one attempt is read; each reading the next clauses give is LLR-270's; kept as docstring prose |
| "Created, the lock is the caller's." | B | M, LLR-270: "holds a lock file there created exclusively" |
| "Refused as existing, it is held and the stale rule applies." | B | M, LLR-270: "A lock file older than two minutes is stale and is taken over; a younger one is held." |
| "Refused as access denied" | B | M, LLR-270: "A create of the lock file refused as access denied reads as the lock held" |
| "(a `PermissionError`, which Windows returns while a holder's delete of the lock is still running)," | C | leaves the body; the platform's reason for the refusal and the exception's name; kept as docstring prose |
| "it is held and retried within `wait` like an existing lock." | B | M, LLR-270: "reads as the lock held and is retried within the wait, as an existing lock is" |
| "Any other refusal is raised as itself, at once." | B | M, LLR-270: "any other refusal of the create is raised after one attempt" |
| "So an attempt reads the lock as the caller's, as held by an existing lock, or as held by an access refusal, and only the last attempt's reading is kept:" | C | leaves the body; a summary of the three readings above; which refusal the busy refusal names is the next clause; kept as docstring prose |
| "past `wait`, StoreBusy names the lock path and, when the last create was refused as access denied, that refusal." | B | M, LLR-270: "a lock still held when the wait ends is refused as busy, the refusal naming the lock file and, when the last create was refused as access denied, that refusal" |

#### IF-247 (file, CMP-008; LLR-270, LLR-290) in `project-trajectory/scripts/session_keep.py`

Old body:

    the retained-session record, one JSON object per route and
    account at `out/adjudicator/<FAMILY>-<hash of the route id, then a NUL and
    the scope when not empty, then a NUL, `account=` and the account when not
    empty>.json` under the primary checkout (the git common directory's
    parent, else the root given); a loop review session (WI-887) has a scope,
    the adjudicator none. Its identity is `family`, `route_id`, `account`
    (WI-798: "" for the person's ambient login, else the declared account the
    call's entry names) and, when not empty, `scope`, kept verbatim; a record
    lacking `account` (written before accounts) or naming another reads as
    not its own, so the next launch mints once; `session_id` is the
    runner's own id, `generation` counts the sessions this route has minted,
    `state` is `active`, `draining` or `retired`, `reset_reason` says why it
    left `active`, `judged` lists the work items it has judged, `cli_version`
    is the runner's `--version` when it was minted, `lease` is `{holder,
    until}` while one call owns it, and `governing_hash`, `window`,
    `occupancy`, `pct`, `started`, `last_used` and `last_used_epoch` record
    what it was last seen under. Codex records also keep `input_total` and
    `request_prompt` as comparison baselines, `compacted` and
    `compaction_source` (reported, inferred or empty). A fresh generation has
    no prior compaction or comparison baseline. A route's first covered call
    writes a LEASE-ONLY record (`family`, `route_id`, `account` and `lease`, no session
    yet) before it launches, so a second first call meets the lease; its
    bookkeeping completes the record and its abandonment removes it.
    Every read-modify-write holds the store lock
    (`out/adjudicator/.lock`, created exclusively, stale after two minutes);
    a record is written whole through its own temporary file and a replace; a
    file that does not parse, or names another family, route, account or
    scope, reads as no session. Beside a record lie its pending STORE MARKERS (WI-858),
    `<record stem>.<hash of the publisher id>.mark`, one JSON object each,
    written whole without the lock: `family`, `route_id`, `account`, `scope`,
    `publisher`, `session_id`, `generation`, `published` and `kind`
    (`bookkeep` with the call's `observation`, `release`, or `retire` with
    its `reason`). A locked read applies and deletes them; a record can lag
    them until then.

New form (the generated cell, joined): the retained-session store, one JSON object per record, a record per family, route, account and scope, named by its family in capitals and a hash of its route id, its scope when not empty and its account when not empty; a record's identity is family, route_id, account (empty for the ambient login, else the entry's declared account) and, when not empty, scope, each verbatim; a lease-only record holds its identity and its lease, an object of holder and until, and nothing else; a first-call-retired record adds state (retired) and reset_reason; a full record adds session_id (the runner's own), generation, state (active, draining or retired), reset_reason, judged (work-item ids), cli_version (the runner's version), governing_hash and, optionally, the lease, started, window, occupancy, pct, last_used and last_used_epoch, and, for a codex session, rollout_requests, request_prompt (an integer or null), input_total, compacted and compaction_source (reported, inferred or empty); beside a record, its store markers, one JSON object each, named by the record's name and a hash of its publisher, holding family, route_id, account, scope, publisher, session_id, generation, published and kind: bookkeep with the call's observation, release, or retire with its reason

| Clause | Class | Disposition |
|---|---|---|
| "the retained-session record, one JSON object per route and account" | F | stays: the form; the artifact's class and format; the form gives the record's whole identity (family, route, account and scope) |
| "at `out/adjudicator/" | B | M, LLR-270: "The retained-session store is a directory under it holding one record per family, route, account and scope" |
| "<FAMILY>-<hash of the route id, then a NUL and the scope when not empty, then a NUL, `account=` and the account when not empty>.json`" | F | stays: the form; the record's name inside the store's layout, in words: its family and a hash of its route id, its scope and its account |
| "under the primary checkout (the git common directory's parent, else the root given);" | B | M, LLR-270: "The primary checkout's output directory is the untracked output directory in the parent of the git common directory when that directory is named .git, and in the root given otherwise" |
| "a loop review session (WI-887) has a scope," | B | M, LLR-270: "a loop review round, in either review phase, only on a named route with a non-empty scope" |
| "the adjudicator none." | B | M, LLR-270: "an empty scope naming the route's adjudicator record" |
| "Its identity is `family`, `route_id`, `account`" | B | M, LLR-270: "A retained record's identity is its family, route, account and scope" |
| "(WI-798: "" for the person's ambient login, else the declared account the call's entry names)" | F | stays: the form; the account key's values; the work-item citation leaves |
| "and, when not empty, `scope`, kept verbatim;" | F | stays: the form; the scope key, present when not empty, verbatim |
| "a record lacking `account` (written before accounts) or naming another reads as not its own, so the next launch mints once;" | B | M, LLR-270: "a record lacking an account, or naming another, reads as no record and the call mints once" |
| "`session_id` is the runner's own id," | F | stays: the form; the key and its value's domain |
| "`generation` counts the sessions this route has minted," | B | M, LLR-270: "a mint's generation is one more than the record's last, so a route's first session is generation 1" |
| "`state` is `active`, `draining` or `retired`," | F | stays: the form; the key and its alphabet |
| "`reset_reason` says why it left `active`," | F | stays: the form; the key and its value's domain |
| "`judged` lists the work items it has judged," | B | M, LLR-270: "and the work item joins those it judged" |
| "`cli_version` is the runner's `--version` when it was minted," | F | stays: the form; the key and its value's domain (the runner's version at its mint); the drain rule that reads it is LLR-270's |
| "`lease` is `{holder, until}`" | F | stays: the form; the key and its shape |
| "while one call owns it," | B | M, LLR-270: "the store, its lock and the record's lease keep one call on a session and one writer on a record at a time" |
| "and `governing_hash`, `window`, `occupancy`, `pct`, `started`, `last_used` and `last_used_epoch` record what it was last seen under." | F | stays: the form; the keys |
| "Codex records also keep `input_total`" | B | M, LLR-290: "exec turn sums are retained only as a running-total baseline" |
| "and `request_prompt` as comparison baselines," | B | M, LLR-290: "The rollout request cursor and latest prompt baseline live in the retained record" |
| "`compacted` and `compaction_source` (reported, inferred or empty)." | F | stays: the form; the keys and the source's alphabet; when each is set is LLR-290's |
| "A fresh generation has no prior compaction or comparison baseline." | B | A-N, LLR-290 gains "and never pass to a session minted in its place"; driven by `tests/test_session_keep.py::test_codex_a_minted_session_carries_no_compaction_from_the_one_it_replaces`; the baseline half is M on LLR-290's "a kit reset starts a new comparison"; the new test drives both; breakage: a minted session's record carries the retired one's fields |
| "A route's first covered call writes a LEASE-ONLY record" | B | M, LLR-270: "Where no record exists, the keep writes, under the store lock and before the launch, a lease-only record holding the record's identity and the lease" |
| "(`family`, `route_id`, `account` and `lease`, no session yet)" | F | stays: the form; the lease-only record's keys |
| "before it launches, so a second first call meets the lease;" | B | M, LLR-270: "so a first mint holds the route" |
| "its bookkeeping completes the record and its abandonment removes it." | B | M, LLR-270: "the first call's bookkeeping completes that record, and its abandonment removes it when the first mint raises" |
| "Every read-modify-write holds the store lock" | B | M, LLR-270: "every write of a retained-session record holds it" |
| "(`out/adjudicator/.lock`, created exclusively," | B | M, LLR-270: "The store lock is the directory lock on the retained-session store" |
| "stale after two minutes);" | B | M, LLR-270: "A lock file older than two minutes is stale and is taken over" |
| "a record is written whole through its own temporary file and a replace;" | B | M, LLR-270: "each record written whole through its own temporary file and a replace" |
| "a file that does not parse," | B | M, LLR-270: "accepts only the lease-only, first-call-retired and full shapes its writers produce" |
| "or names another family, route, account or scope," | B | M, LLR-270: "filed under its identity's own name" |
| "reads as no session." | B | M, LLR-270: "is no record and the call mints" |
| "Beside a record lie its pending STORE MARKERS (WI-858)," | B | M, LLR-270: "as one whole store marker beside the record" |
| "`<record stem>.<hash of the publisher id>.mark`," | F | stays: the form; the marker's name inside the store's layout, in words |
| "one JSON object each," | F | stays: the form; the marker's format |
| "written whole without the lock:" | B | M, LLR-270: "are each first published without the lock, as one whole store marker beside the record" |
| "`family`, `route_id`, `account`, `scope`, `publisher`, `session_id`, `generation`, `published` and `kind`" | F | stays: the form; the marker's keys |
| "(`bookkeep` with the call's `observation`, `release`, or `retire` with its `reason`)." | F | stays: the form; the kinds and each kind's own key |
| "A locked read applies" | B | M, LLR-270: "then folds the record's pending markers in publication order" |
| "and deletes them;" | B | M, LLR-270: "Each applied or spent marker is deleted by its own name" |
| "a record can lag them until then." | B | M, LLR-270: "or the marker stands for the next locked read" |

#### IF-248 (call, CMP-008; LLR-270, LLR-290) in `project-trajectory/scripts/session_keep.py`

Old body:

    the keep call surface the session service composes.
    `keep_config(root)` reads `[adjudicator]` and `[reviewer]` as a
    `KeepConfig`; `applies(cfg, role, brief, route_id, scope="")` says whether
    the operation covers a call (an adjudication with no scope, or a review
    round with one under the review dial); `keep_for(root, cfg, role=, brief=,
    family=, route_id=, wi=, rows=, cli_version=, template_paths=,
    template_texts=, lease_seconds=, lease_wait=, prepared=, scope=,
    account=)` returns
    the `Keep` the call resumes or mints, holding the record's lease, or None when the layer does not apply or
    the lease stays held past `lease_wait`. Every `Keep` carries its
    `prepared` launch (the session service's `prepare_launch`), a REQUIRED
    field, so no retained launch can be built unvalidated; `keep_argv(adapter, argv, keep)` is the resume or
    mint argv; `keep_bookkeep(root, keep, minted, outcome, reported_error=,
    *, compaction=, auth_failed=)` folds a finished call in, applies the reset
    rules, releases the lease and returns the `session-gen` and `reset-reason`
    columns and, with a codex observation supplied as `compaction=`,
    `compacted` and `compaction-source`; with `auth_failed` (the runner
    refused the credential) it changes nothing but releasing the call's lease
    (`keep_release`) and returns the session's generation (blank for a mint)
    and an empty `reset-reason`. `keep_abandon(root, keep, reason)` retires
    the session of a launch that raised. `keep_release(root, keep)` releases
    the call's lease and leaves its session's record as it was (a first
    mint's lease-only record is removed). Each of the three, and
    `retire_scope`, PUBLISHES a store marker first (`publish_marker`, no
    lock) and then applies it if the store lock is had within `APPLY_WAIT`;
    otherwise the next locked read (`load_honoured`: the clock, then the
    markers in publication order, then the stale-lease rule) applies it, and
    the lockless reads fold it in (`fold_marker`) without deleting it. None
    raises StoreBusy; a deferred bookkeeping returns `reset-reason`
    `pending` and the call's own `session-gen`; a failed publication raises
    OSError.
    `take_warm_lease(root, cfg, now=, work_pending=, holder=, prepare=)`
    returns `(keep, reason)` for the next due keep-warm ping, `reason` naming
    why a due ping cannot run now; `prepare(route_id, account)` returns
    `(prepared, reason)` and is asked under the lock before any lease is taken, so a
    refused ping holds nothing; a prepared row whose family differs from the
    record's session is refused there too (`_prepare_warm`), and a warmed
    Keep takes the prepared row's family and its account's home. The blackout window
    (WI-834): `take_warm_lease` returns `(None, None)` inside it, and both it
    and `keep_for` first retire a live session last used before the end of
    the most recent window that ended (or with no last use), reset reason
    `blackout` (`retire_after_blackout`), so the next call mints; a session
    another call's live lease holds is left to that call, its bookkept last
    use deciding at the next keep. A scoped record is never pinged.
    `review_retention(root, worker, phase, narrow)` returns a
    `ReviewRetention(scope, stage, pin)` for a loop review round: the
    iteration scope and stage for a narrow round; for a gating round, after
    retiring the lane's iteration session (`retire_scope`), no scope in
    fresh mode or the final scope and stage in persisted mode; and for any
    scope, the pin of its live entry. `scoped_route(root, scope)` is the
    live entry (route, qualified by its account) kept under a scope, or None. A malformed or misfiled record
    is no record to every load and scan (`_read_record`).

New form (the generated cell, joined): request: a repository root, for the keep settings; the settings with a call's role, brief class, route and review scope, for whether the keep covers it; the settings with a call's role, brief class, family, route, work item, work rows, runner version, governing template paths and texts, lease length and wait, prepared launch, review scope and account, for its keep; a runner adapter, an argument list and a keep, for its launch arguments; a keep with the session id its call reported, the call's outcome, whether it reported an error, its compaction observation and whether its credential was refused, for its bookkeeping; a keep with a reason, for its abandonment; a keep, for its release; the settings with the clock, whether work is pending, a lease holder, a launch preparation and, optionally, the entries still enabled and a lease length, for the next keep-warm ping; a worker, a review phase and whether the round is narrow, for its review retention; a review scope, for the entry kept under it, or with a reason, for its retirement; each with the repository root where it reads the store; answer: the adjudicator and reviewer settings; whether the call is covered; the keep the call resumes or mints, holding the record's lease, or none; the resume or mint arguments with the session id a mint hands the runner, or none; the call's session generation and reset reason, with its compacted flag and compaction source for a compaction observation; nothing for an abandonment, a release or a retirement; the keep-warm ping's keep and the reason a due ping cannot run, either or both none; the round's scope, stage and preferred entries; the live entry kept under the scope, its route qualified by its account, or none

| Clause | Class | Disposition |
|---|---|---|
| "the keep call surface the session service composes." | C | leaves the body; what the seam is and who calls it |
| "`keep_config(root)` reads `[adjudicator]`" | B | M, LLR-270: "The keep operation reads the process configuration's adjudicator table" |
| "and `[reviewer]` as a `KeepConfig`;" | B | M, LLR-270: "The reviewer table has one reader" |
| "`applies(cfg, role, brief, route_id, scope="")`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "says whether the operation covers a call (an adjudication with no scope, or a review round with one under the review dial);" | B | M, LLR-270: "An adjudication is covered only on a named route, with no review scope, for a retained brief class while the reset percent is above 0; a loop review round, in either review phase, only on a named route with a non-empty scope while the reviewer reset percent is above 0" |
| "`keep_for(root, cfg, role=, brief=, family=, route_id=, wi=, rows=, cli_version=, template_paths=, template_texts=, lease_seconds=, lease_wait=, prepared=, scope=, account=)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "returns the `Keep` the call resumes or mints, holding the record's lease," | B | M, LLR-270: "the call resumes or mints its retained session" |
| "or None when the layer does not apply" | B | M, LLR-270: "A call that is not covered gets no keep" |
| "or the lease stays held past `lease_wait`." | B | M, LLR-270: "while another call holds the record's lease or the store lock stays held, waits up to its lease wait and then runs the call unretained, saying what holds it" |
| "Every `Keep` carries its `prepared` launch (the session service's `prepare_launch`), a REQUIRED field, so no retained launch can be built unvalidated;" | B | M, LLR-270: "and it hands the keep the selected route, the prepared family and the prepared launch, without which no keep is built" |
| "`keep_argv(adapter, argv, keep)` is the resume or mint argv;" | B | M, LLR-270: "It resumes in its runner's own resume form, the codex runner's without its working-directory or ephemeral options; a mint hands the claude runner the session id before launch" |
| "`keep_bookkeep(root, keep, minted, outcome, reported_error=, *, compaction=, auth_failed=)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "folds a finished call in," | B | M, LLR-270: "the call's session id, its reported occupancy and window, and its percent are folded into the record" |
| "applies the reset rules," | B | M, LLR-270: "A non-zero exit, a timeout or a reported error retires the session at once" |
| "releases the lease" | B | M, LLR-270: "bookkeeping and abandonment release it" |
| "and returns the `session-gen` and `reset-reason` columns" | B | M, LLR-270: "The call's accounting gains its session generation and reset reason." |
| "and, with a codex observation supplied as `compaction=`, `compacted` and `compaction-source`;" | B | M, LLR-290: "Retained bookkeeping records the compacted flag and its source in the call's compacted and compaction-source columns" |
| "with `auth_failed` (the runner refused the credential) it changes nothing but releasing the call's lease (`keep_release`)" | B | M, LLR-270: "except an authentication failure, which records the failed call, releases only its lease and leaves the session record unchanged" |
| "and returns the session's generation (blank for a mint) and an empty `reset-reason`." | B | A-N, LLR-270 gains "its accounting carrying the resumed session's generation, or none for a mint, and no reset reason"; driven by `tests/test_adjudicator_token.py::test_an_auth_failure_records_the_call_failed_and_keeps_the_session`; `tests/test_adjudicator_token.py::test_an_auth_failure_on_a_mint_reports_no_generation_and_no_reset_reason`; an E row's addition (LLR-270 states the bookkeeping): the resumed side is driven by the existing test (TC-267's tag), the mint side by a new one; breakage: a mint's authentication failure reports the keep's generation |
| "`keep_abandon(root, keep, reason)` retires the session of a launch that raised." | B | M, LLR-270: "A launch that raises retires the session it resumed" |
| "`keep_release(root, keep)` releases the call's lease and leaves its session's record as it was" | B | M, LLR-270: "A release drops its publisher's lease" |
| "(a first mint's lease-only record is removed)." | B | M, LLR-270: "A lease-only record a fold leaves without a lease is removed." |
| "Each of the three, and `retire_scope`, PUBLISHES a store marker first (`publish_marker`, no lock)" | B | M, LLR-270: "A lease release, a bookkeeping, an abandonment and a scope retirement are each first published without the lock, as one whole store marker beside the record" |
| "and then applies it if the store lock is had within `APPLY_WAIT`;" | B | M, LLR-270: "The publisher then applies its marker under the store lock within a bounded wait" |
| "otherwise the next locked read (`load_honoured`: the clock, then the markers in publication order, then the stale-lease rule) applies it," | B | M, LLR-270: "reads the clock first, then folds the record's pending markers in publication order, then applies the stale-lease rule" |
| "and the lockless reads fold it in (`fold_marker`) without deleting it." | B | M, LLR-270: "fold the same markers without deleting them" |
| "None raises StoreBusy;" | B | M, LLR-270: "or the marker stands for the next locked read" |
| "a deferred bookkeeping returns `reset-reason` `pending` and the call's own `session-gen`;" | B | M, LLR-270: "a deferred one reports the reset reason pending and the call's own session generation" |
| "a failed publication raises OSError." | B | M, LLR-270: "a publication that fails raises and leaves no marker" |
| "`take_warm_lease(root, cfg, now=, work_pending=, holder=, prepare=)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "returns `(keep, reason)` for the next due keep-warm ping," | F | stays: the form; the answer: the ping's keep and a reason |
| "`reason` naming why a due ping cannot run now;" | B | M, LLR-270: "a refused preparation skips the ping without a lease, saying why" |
| "`prepare(route_id, account)` returns `(prepared, reason)`" | S | a binding name: docstring prose outside the body; the preparation step's signature, which the request carries |
| "and is asked under the lock before any lease is taken, so a refused ping holds nothing;" | B | M, LLR-270: "Under the lock and before any lease, the keep-warm prepares the selected route; a refused preparation skips the ping without a lease" |
| "a prepared row whose family differs from the record's session is refused there too (`_prepare_warm`)," | B | M, LLR-270: "a prepared family other than the record's skips it without a lease, saying why" |
| "and a warmed Keep takes the prepared row's family and its account's home." | B | M, LLR-270: "otherwise the ping carries the prepared family and home and resumes the record's session" |
| "The blackout window (WI-834):" | C | leaves the body; a heading and a work-item citation |
| "`take_warm_lease` returns `(None, None)` inside it," | B | M, LLR-270: "No keep-warm ping is taken inside a window" |
| "and both it" | B | M, LLR-270: "after one, the keep-warm retires a due session last used before the window's end the same way before it takes any lease" |
| "and `keep_for` first retire a live session last used before the end of the most recent window that ended" | B | M, LLR-270: "At the first keep after a blackout window, an active or draining record with no last use, or last used before the most recent window's end, is retired with the reason blackout" |
| "(or with no last use)," | B | dropped as false of the code: the clause gives the no-last-use retirement to the keep-warm lease and the keep alike; the keep-warm lease retires only a due session, and a session is due only when it records a last use (its idle time is measured from it), so the keep-warm never retires a session with no last use; only the keep does. LLR-270 already states each side as the code has it: the keep's ("an active or draining record with no last use, or last used before the most recent window's end, is retired with the reason blackout") and the keep-warm's ("the keep-warm retires a due session last used before the window's end"); the queue's consistency check found it, and WI-1090's plan (section 4) recorded it |
| "reset reason `blackout` (`retire_after_blackout`), so the next call mints;" | B | M, LLR-270: "is retired with the reason blackout" |
| "a session another call's live lease holds is left to that call," | B | M, LLR-270: "and leaves a session another call's live lease holds to that call" |
| "its bookkept last use deciding at the next keep." | C | leaves the body; a consequence: the holder's bookkeeping records its last use, which the next keep's blackout rule reads; kept as docstring prose |
| "A scoped record is never pinged." | B | M, LLR-270: "and is never due a keep-warm ping" |
| "`review_retention(root, worker, phase, narrow)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "returns a `ReviewRetention(scope, stage, pin)` for a loop review round:" | B | M, LLR-270: "A loop draw's review retention gives its scope, stage and pin" |
| "the iteration scope and stage for a narrow round;" | B | M, LLR-270: "a narrow round keeps the iteration stage" |
| "for a gating round, after retiring the lane's iteration session (`retire_scope`)," | B | M, LLR-270: "a full round retires the lane's live iteration records through retirement markers" |
| "no scope in fresh mode or the final scope and stage in persisted mode;" | B | M, LLR-270: "and runs unretained with a fresh final reviewer, or on the final stage with a persisted one" |
| "and for any scope, the pin of its live entry." | B | M, LLR-270: "The pin is a live record of the settled scope, read with its pending markers folded" |
| "`scoped_route(root, scope)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "is the live entry (route, qualified by its account) kept under a scope, or None." | F | stays: the form; the answer: the entry or none; that it is a live record is the clause before |
| "A malformed or misfiled record is no record to every load and scan (`_read_record`)." | B | M, LLR-270: "The store's one reader, for loads and scans alike, accepts only the lease-only, first-call-retired and full shapes its writers produce" |

#### IF-266 (call, CMP-008; LLR-290) in `project-trajectory/scripts/session_adapters.py`

Old body:

    retained-call compaction observations. `compaction(stream,
    env, session_id)` returns an empty mapping for other runners; codex returns
    `reported` (a compacted rollout entry), `prompts` (rollout request inputs)
    and `totals` (exec turn.completed running inputs). The keep operation owns
    differencing across calls and clears its baseline on a kit reset.

New form (the generated cell, joined): request: a finished call's output stream, its launch environment and its session id; answer: for the codex runner, whether that session's rollout holds a compacted entry, the rollout's per-request prompt input counts in request order and the running input totals of the stream's completed turns; for any other runner, nothing

| Clause | Class | Disposition |
|---|---|---|
| "retained-call compaction observations." | C | leaves the body; what the seam is |
| "`compaction(stream, env, session_id)`" | S | a binding name: docstring prose outside the body; the call's name and signature |
| "returns an empty mapping for other runners;" | F | stays: the form; the answer for any runner but codex: nothing |
| "codex returns `reported` (a compacted rollout entry)," | F | stays: the form; the answer's first part |
| "`prompts` (rollout request inputs)" | F | stays: the form; the answer's second part |
| "and `totals` (exec turn.completed running inputs)." | F | stays: the form; the answer's third part |
| "The keep operation owns differencing across calls" | B | M, LLR-290: "otherwise inferred from any decrease across consecutive new rollout requests, starting with the stored latest prompt baseline and the first new request" |
| "and clears its baseline on a kit reset." | B | M, LLR-290: "a kit reset starts a new comparison" |

### 5.2 Group 4's rows and cases

**The constraining rows, and the link this group proposes.** LLR-290 constrains IF-247,
IF-248 and IF-266 (the codex compaction row); LLR-270 constrains IF-272 and IF-273. The
coordinator asked whether LLR-270 should constrain IF-247 too. **It should**, and IF-248
with it:

- LLR-290 states only the codex compaction fields of IF-247's record and the compaction
  columns of IF-248's bookkeeping. Every other behaviour IF-247's body carried (where the
  store lives, a record's identity and the account rule, the lease-only first record, the
  store lock, the whole-record write, the one reader, the markers beside a record and their
  application) is LLR-270's, sentence for sentence: 24 of IF-247's 27 behavioural clauses
  land on LLR-270. So LLR-270's stated behaviour is across IF-247's surface, the plan's test
  for a `constrains` link (3.2, E). The same holds for IF-248, the keep call surface: 40 of
  its 42 behavioural clauses are LLR-270's (the settings, the coverage, the keep, the
  bookkeeping, the release and abandonment, the markers, the keep-warm lease, the blackout
  and the review retention).
- The cases already join them: TC-267, TC-329 and TC-351 verify IF-247 beside LLR-270, and
  TC-266, TC-267, TC-341 and TC-351 verify IF-248 beside it.
- WI-1090's plan (section 4) left both unlinked for this migration and recorded the
  follow-up: linking then would have set LLR-270 against IF-248's false "(or with no last
  use)" clause (dropped here as X, below) and made it gain IF-247's record format, about ten
  format clauses. Under F-5 the format stays in IF-247's form, so linking now adds no
  clause to LLR-270.
- **The cost:** a `constrains` link is an adjudicated link, so LLR-270 (14,087 characters
  after this group) owes a sitting whole, its every clause read. The text this group adds
  to it (one clause, below) owes the same sitting anyway. Its whole clause-to-test table is
  below: 89 entries, every one driven by a test one of its eight cases names, none
  undriven, none cut, built on WI-1090's accounting of the row (its C1 to C85).

**Applied:** the builder added `IF-247` and `IF-248` to LLR-270's `constrains` in this group's commit (routed traced changes, owed to the sitting with the row; the brief left IF-247's link to this slice's judgement, and IF-248's rests on the same reasoning and on WI-1090's recorded follow-up, so the coordinator is asked to confirm both). IF-247's and IF-248's LLR-270 clauses are therefore classed **M**; were IF-248's link ruled out, its 39 would read E on the same quotes.

**LLR-270** (CLARITY; detail 13,988 to 14,087 characters: over 2,000; and its two new
`constrains` links, proposed). Gains, in its AFTER A CALL part, that an authentication
failure's accounting carries "the resumed session's generation, or none for a mint, and no
reset reason" (IF-248's "returns the session's generation (blank for a mint) and an empty
reset-reason"; an E row's addition, since LLR-270, not LLR-290, states the bookkeeping).
The resumed side was already driven by
`tests/test_adjudicator_token.py::test_an_auth_failure_records_the_call_failed_and_keeps_the_session`
(tagged TC-267); the mint side by a new test. SR-227's clause ("an authentication failure
records the failed call and leaves its session record unchanged") is not narrowed. Clause
to test (TC-266, TC-267, TC-268, TC-322, TC-329, TC-341, TC-351, TC-364; SK
`tests/test_session_keep.py` is module-tagged TC-266, TC-268 and TC-303, so its every test
is named by two of LLR-270's cases; every other node carries its case's function tag or is
named in its evidence; each node checked to exist and to be named, `table270.py`):

| Clause | Test |
|---|---|
| a covered call's session is retained as one more step of that call, through the session service's ordinary launch and recording steps; the call resumes or mints its retained session | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes` |
| the store, its lock and the record's lease keep one call on a session and one writer on a record at a time | `tests/test_session_keep.py::test_the_store_lock_excludes_a_second_holder`; `tests/test_session_keep.py::test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained` |
| at a reset percent of 0 the layer is inert | `tests/test_session_keep.py::test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session` |
| the kit ships the layer off: the template declares both reset percents 0 and a fresh final reviewer | `tests/test_session_keep.py::test_the_shipped_dial_is_off_and_this_repo_shares_its_structure`; `tests/test_session_keep.py::test_the_shipped_reviewer_dial_is_off_and_fresh` |
| the adjudicator table's four settings are read: the reset percent (an integer 0 to 100), the retained classes, the keep-warm minutes, the same-artifact reset | `tests/test_session_keep.py::test_the_keep_configuration_reads_each_adjudicator_setting` |
| a missing table, or a value outside its type or range, reads as that setting's default | `tests/test_session_keep.py::test_a_missing_or_malformed_table_reads_as_the_off_dial`; `tests/test_session_keep.py::test_each_malformed_adjudicator_setting_reads_its_default` |
| an adjudication is covered only on a named route, with no review scope, for a retained class while the percent is above 0 | `tests/test_session_keep.py::test_only_a_retained_adjudication_class_is_kept`; `tests/test_session_keep.py::test_a_call_on_no_named_route_or_outside_its_scope_is_never_kept` |
| a loop review round, in either phase, only on a named route with a non-empty scope while the reviewer percent is above 0 | `tests/test_session_keep.py::test_a_call_on_no_named_route_or_outside_its_scope_is_never_kept`; `tests/test_session_keep.py::test_with_the_review_dial_off_nothing_changes` |
| a call not covered gets no keep, decided before the runner's version or the store is read: nothing minted, no resume argument, no store written, a fresh session's launch, arguments and environment | `tests/test_session_keep.py::test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session`; `tests/test_session_keep.py::test_the_loop_retains_nothing_at_the_shipped_dial`; `tests/test_session_keep.py::test_at_dial_zero_a_first_call_writes_no_lease` |
| at a reset percent of 0 no keep-warm is built | `tests/test_session_keep.py::test_the_dispatcher_keeps_nothing_warm_at_dial_zero` |
| planning prepares the selected route's launch before it takes a keep: a refused preparation takes no lease and creates no home | `tests/test_adjudicator_token.py::test_a_route_declaring_a_competing_credential_is_refused_before_launch`; `tests/test_adjudicator_token.py::test_a_token_that_cannot_be_read_refuses_before_launch` |
| it hands the keep the selected route, the prepared family and the prepared launch, without which no keep is built | `tests/test_adjudicator_token.py::test_a_retained_call_launches_its_prepared_route_not_the_callers`; `tests/test_session_keep.py::test_a_keep_is_never_built_without_its_prepared_launch` |
| the primary checkout's output directory: the parent of the git common directory when it is named .git, so a lane worktree resolves its primary checkout's | `tests/test_session_keep.py::test_one_store_operation_resolves_the_primary_checkout_at_most_once` |
| and the root given otherwise (git gives no answer, or the root is in no repository) | `tests/test_session_keep.py::test_outside_a_repository_the_output_directory_is_the_roots` |
| the store a directory under it, one record per family, route, account and scope, an empty scope naming the adjudicator record, outliving the lane worktree | `tests/test_session_keep.py::test_the_empty_scope_keeps_the_adjudicators_file_name`; `tests/test_session_keep.py::test_a_second_lane_on_the_same_route_does_not_resume_the_first`; `tests/test_accounts.py::test_another_accounts_record_is_never_resumed`; `tests/test_session_keep.py::test_one_store_operation_resolves_the_primary_checkout_at_most_once` |
| the directory lock creates the directory, holds a lock file created exclusively, deletes it when its holder leaves | `tests/test_session_keep.py::test_a_lock_create_refused_once_as_access_denied_is_retried_and_taken`; `tests/test_session_keep.py::test_the_store_lock_excludes_a_second_holder` |
| a lock file older than two minutes is stale and taken over; a younger one is held | `tests/test_session_keep.py::test_a_lock_file_older_than_two_minutes_is_taken_over_and_a_younger_one_holds` |
| a create refused as access denied reads as held and is retried within the wait | `tests/test_session_keep.py::test_a_lock_create_refused_once_as_access_denied_is_retried_and_taken` |
| a lock still held when the wait ends is refused as busy, naming the lock file and, after an access-denied create, that refusal | `tests/test_session_keep.py::test_a_lock_create_refused_as_access_denied_past_the_wait_is_busy_and_named` |
| any other refusal of the create is raised after one attempt | `tests/test_session_keep.py::test_any_other_lock_create_refusal_is_raised_at_once` |
| the store lock is the directory lock on the store, and every record write holds it | `tests/test_session_keep.py::test_the_store_lock_is_the_directory_lock_on_the_store`; `tests/test_session_keep.py::test_a_keep_warm_lease_meeting_a_held_store_lock_writes_nothing` |
| each record written whole through its own temporary file and a replace | `tests/test_session_keep.py::test_records_are_written_through_their_own_temporary_file`; `tests/test_session_keep.py::test_a_record_is_written_through_a_temporary_file_and_a_replace` |
| a release, a bookkeeping, an abandonment and a scope retirement are first published without the lock, as one whole marker beside the record | `tests/test_session_keep.py::test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes`; `tests/test_session_keep.py::test_an_auth_failure_release_under_contention_never_retires_the_session`; `tests/test_session_keep.py::test_a_raising_launch_under_a_held_store_lock_still_retires_its_session`; `tests/test_session_keep.py::test_retire_scope_under_contention_retires_on_the_next_read` |
| named by the record and a hash of its publisher: the lease holder, or a fresh retirement id for a scope retirement | `tests/test_session_keep.py::test_a_reader_never_deletes_a_marker_it_did_not_apply`; `tests/test_session_keep.py::test_each_scope_retirement_publishes_its_own_whole_marker` |
| a marker names the record's identity, its publisher, session, generation, publication time and kind (a bookkeeping with the raw observation, a release, a retirement with its reason) | `tests/test_session_keep.py::test_each_scope_retirement_publishes_its_own_whole_marker`; `tests/test_accounts.py::test_a_marker_names_its_account_and_another_accounts_read_ignores_it` |
| the publisher applies its marker within a bounded wait, or the marker stands for the next locked read | `tests/test_session_keep.py::test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes` |
| a publication that fails raises and leaves no marker | `tests/test_session_keep.py::test_a_failed_publication_raises_to_the_caller` |
| a record carries a lease naming its holder and when it expires; a keep takes it for the call's wall deadline plus 300 seconds | `tests/test_coordinator_adjudicate.py::test_the_loop_composes_the_same_keep_request_as_before`; `tests/test_session_keep.py::test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained` |
| while another call holds the lease or the store lock stays held, the keep waits up to its lease wait, then runs unretained saying what holds it | `tests/test_session_keep.py::test_an_adjudication_waits_out_a_keep_warm_lease_then_runs_unretained`; `tests/test_session_keep.py::test_a_first_call_whose_lock_create_is_refused_as_access_denied_runs_unretained` |
| bookkeeping and abandonment release it | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes`; `tests/test_session_keep.py::test_a_raising_retained_launch_retires_the_session` |
| where no record exists, a lease-only record holding the identity and the lease is written under the lock before the launch | `tests/test_session_keep.py::test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained` |
| the first call's bookkeeping completes it; its abandonment removes it when the first mint raises | `tests/test_session_keep.py::test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained`; `tests/test_session_keep.py::test_a_first_mint_that_raises_removes_its_lease_only_record` |
| an expired unreleased lease's session is never reused: a keep or a keep-warm lease retires it (lease expired unreleased), drops the stale lease, and the launch mints | `tests/test_session_keep.py::test_an_expired_unreleased_lease_retires_the_session_rather_than_reusing_it`; `tests/test_session_keep.py::test_a_keep_warm_lease_retires_an_expired_unreleased_lease` |
| a crashed first call's lease-only record is retired the same way | `tests/test_session_keep.py::test_a_crashed_first_calls_lease_expires_and_is_retired` |
| at the first keep after a blackout window, a live record with no last use or last used before the window's end retires (blackout), before the same-artifact, drain and chain rules | `tests/test_blackout_window.py::test_the_first_keep_call_after_a_window_retires_by_the_predicate`; `tests/test_blackout_window.py::test_a_draining_sessions_chain_does_not_survive_the_window`; `tests/test_blackout_window.py::test_the_blackout_retirement_comes_before_the_same_artifact_and_drain_rules` |
| no keep-warm ping inside a window | `tests/test_blackout_window.py::test_no_keep_warm_ping_fires_inside_the_window` |
| after one, the keep-warm retires a due session last used before the window's end before any lease, and leaves a session another call's live lease holds to that call | `tests/test_blackout_window.py::test_a_keep_warm_tick_first_after_the_window_retires_and_never_refreshes` |
| before a launch, under the lock: a retired, absent or lease-only record mints; only an active or draining record resumes | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes`; `tests/test_session_keep.py::test_a_draining_session_retires_at_a_clear_point`; `tests/test_session_keep.py::test_a_first_mint_that_raises_removes_its_lease_only_record` |
| with the same-artifact reset on, a session that judged the item retires; with it off, nothing retires | `tests/test_session_keep.py::test_the_same_artifact_guard_retires_before_rejudging`; `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes` |
| an active session drains when its governing inputs change: the three guides, the process configuration, every skill file in the two tools' directories | `tests/test_session_keep.py::test_changed_governing_inputs_drain_the_session`; `tests/test_session_keep.py::test_a_changed_loaded_skill_drains_the_session` |
| the template of every retained class (override text, else shipped), the act brief's for a class that acts, the questions home where a class composes it; one identity for every retained class; a class with no template adds nothing | `tests/test_session_keep.py::test_the_loop_folds_the_adjudication_template_into_the_governing_inputs`; `tests/test_coordinator_adjudicate.py::test_the_identity_covers_each_class_and_nothing_for_a_class_without_a_template`; `tests/test_coordinator_adjudicate.py::test_switching_retained_classes_with_nothing_edited_keeps_the_session`; `tests/test_coordinator_adjudicate.py::test_editing_another_retained_class_template_drains_the_session`; `tests/test_coordinator_adjudicate.py::test_an_operator_override_still_drains_the_session`; `tests/test_coordinator_adjudicate.py::test_the_identity_covers_the_act_brief_for_an_actable_retained_class`; `tests/test_coordinator_adjudicate.py::test_the_questions_home_joins_the_first_acceptance_and_combined_identities` |
| or when its runner's version, read at planning, differs from its mint's, both known; an unknown version drains nothing | `tests/test_session_keep.py::test_cli_version_drift_drains_the_session`; `tests/test_session_keep.py::test_the_runner_version_is_read_for_a_retained_launch`; `tests/test_session_keep.py::test_an_unknown_runner_version_drains_nothing` |
| otherwise it stays active | `tests/test_session_keep.py::test_a_session_under_the_dial_stays_active` |
| a draining session retires at a clear point (no chain continued, no queued adjudication or active row in one); otherwise it resumes | `tests/test_session_keep.py::test_a_draining_session_resumes_while_its_chain_has_a_queued_adjudication`; `tests/test_session_keep.py::test_a_draining_session_resumes_while_a_lane_is_out_on_its_chain`; `tests/test_session_keep.py::test_a_draining_session_resumes_for_an_item_that_continues_its_chain`; `tests/test_session_keep.py::test_a_draining_session_retires_at_a_clear_point`; `tests/test_session_keep.py::test_a_queued_non_adjudication_row_never_holds_a_draining_session` |
| the chain is the transitive lineage through Predecessors and Supersedes, a cycle ending; a re-adjudication naming only the worker is in its chain | `tests/test_session_keep.py::test_the_lineage_is_followed_through_supersession_and_survives_a_cycle`; `tests/test_session_keep.py::test_a_re_adjudication_naming_only_the_worker_keeps_the_chain_open`; `tests/test_session_keep.py::test_launching_the_re_adjudication_itself_continues_the_chain` |
| a retained call is an ordinary call of the session service | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes` |
| it resumes in its runner's resume form, codex's without its working-directory or ephemeral options; a mint hands claude the id; codex and opencode report theirs | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes`; `tests/test_session_keep.py::test_codex_resume_drops_a_working_directory_and_ephemeral_flag` |
| it launches under the launch environment: a qualified entry's account home; an unqualified one's ambient environment, with no account home; no family has a home of its own | `tests/test_session_keep.py::test_a_retained_codex_route_runs_under_its_dedicated_home_and_reads_occupancy`; `tests/test_session_keep.py::test_an_unqualified_retained_route_retains_under_the_ambient_environment` |
| the prepared launch supplies family, template, model, tier and executable, so the probe and the launch run one runner | `tests/test_adjudicator_token.py::test_a_retained_call_launches_its_prepared_route_not_the_callers`; `tests/test_adjudicator_token.py::test_the_probe_and_the_launch_run_the_one_prepared_executable` |
| a record's identity is its family, route, account and scope; one lacking an account, or naming another, reads as no record and the call mints once | `tests/test_accounts.py::test_a_record_written_before_accounts_is_not_its_own_and_mints_once`; `tests/test_accounts.py::test_another_accounts_record_is_never_resumed`; `tests/test_session_keep.py::test_a_record_naming_another_scope_reads_as_no_record` |
| after a call: its session id, reported occupancy and window and its percent fold into the record; the work item joins those judged | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes` |
| a mint's generation is one more than the record's last; a route's first session is generation 1 | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes`; `tests/test_session_keep.py::test_a_draining_session_retires_at_a_clear_point` |
| a non-zero exit, a timeout or a reported error retires the session at once | `tests/test_session_keep.py::test_an_errored_session_retires_at_once`; `tests/test_session_keep.py::test_a_timed_out_call_retires_its_session_at_exit_zero`; `tests/test_adjudicator_token.py::test_another_failure_still_retires_the_session` |
| except an authentication failure: the failed call recorded, only its lease released, the session record unchanged | `tests/test_adjudicator_token.py::test_an_auth_failure_records_the_call_failed_and_keeps_the_session`; `tests/test_session_keep.py::test_an_auth_failure_release_under_contention_never_retires_the_session` |
| (new) its accounting carrying the resumed session's generation, or none for a mint, and no reset reason | `tests/test_adjudicator_token.py::test_an_auth_failure_records_the_call_failed_and_keeps_the_session`; `tests/test_adjudicator_token.py::test_an_auth_failure_on_a_mint_reports_no_generation_and_no_reset_reason` |
| an occupancy at the dial or above drains it, the OPENAI dial capped at 85; one below leaves it active | `tests/test_session_keep.py::test_cresting_the_dial_drains_and_does_not_retire`; `tests/test_session_keep.py::test_the_codex_dial_is_clamped_to_its_own_compaction_limit`; `tests/test_session_keep.py::test_a_session_under_the_dial_stays_active` |
| an observation lands only while the record carries the call's own lease, a resumed call's only on its live session and generation; landing drops that lease | `tests/test_session_keep.py::test_an_overrun_calls_late_bookkeep_never_frees_its_successors_lease`; `tests/test_session_keep.py::test_a_resumed_calls_observation_never_lands_on_another_generation`; `tests/test_session_keep.py::test_a_replayed_bookkeep_marker_never_frees_a_newer_holders_lease` |
| a record another call took over is left alone, the call landing on nothing with the reason store moved on, running or finished | `tests/test_session_keep.py::test_a_late_first_mint_never_replaces_the_session_that_took_its_lease_over`; `tests/test_session_keep.py::test_an_overrun_calls_late_bookkeep_never_frees_its_successors_lease`; `tests/test_session_keep.py::test_a_crashed_first_calls_lease_expires_and_is_retired` |
| the call's accounting gains its session generation and reset reason | `tests/test_session_keep.py::test_a_first_adjudication_mints_and_the_next_resumes` |
| bookkeeping never raises busy: a deferred one reports pending and the call's own generation | `tests/test_session_keep.py::test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes` |
| a launch that raises retires the session it resumed; a first mint that raises removes its lease-only record | `tests/test_session_keep.py::test_a_raising_retained_launch_retires_the_session`; `tests/test_session_keep.py::test_a_first_mint_that_raises_removes_its_lease_only_record` |
| every locked read reads the clock, folds the pending markers in publication order, then applies the stale-lease rule | `tests/test_session_keep.py::test_a_reader_that_saw_expiry_after_a_release_was_published_does_not_retire`; `tests/test_session_keep.py::test_markers_fold_in_publication_order` |
| a release drops its publisher's lease; a retirement retires only the live session and generation it names and drops a lease only its publisher holds | `tests/test_session_keep.py::test_a_replayed_release_is_inert`; `tests/test_session_keep.py::test_a_release_marker_never_makes_keep_warm_skip_the_record`; `tests/test_session_keep.py::test_a_retire_marker_spares_a_newer_session_and_a_lease_it_does_not_hold` |
| a bookkeeping that no longer lands releases its holder's lease if still held | `tests/test_session_keep.py::test_a_bookkeeping_that_no_longer_lands_releases_its_own_lease` |
| every marker takes effect at most once: a marker a failed delete left is inert on a later locked or lockless read | `tests/test_session_keep.py::test_a_replayed_bookkeep_marker_never_frees_a_newer_holders_lease`; `tests/test_session_keep.py::test_after_a_failed_unlink_two_competing_resumed_calls_get_one_session`; `tests/test_session_keep.py::test_a_replayed_release_is_inert`; `tests/test_session_keep.py::test_a_replayed_retire_is_inert`; `tests/test_session_keep.py::test_a_replayed_scope_retirement_spares_the_next_reviewer`; `tests/test_session_keep.py::test_a_replayed_marker_is_inert_on_a_lockless_read` |
| a lease-only record a fold leaves without a lease is removed | `tests/test_adjudicator_token.py::test_an_auth_failure_on_a_first_mint_leaves_no_record` |
| each applied or spent marker is deleted by its own name; an unreadable marker stays and holds back expiry retirement; a malformed one is deleted with one line on standard error | `tests/test_session_keep.py::test_a_reader_never_deletes_a_marker_it_did_not_apply`; `tests/test_session_keep.py::test_an_unreadable_marker_stays_and_holds_back_the_expired_lease`; `tests/test_session_keep.py::test_a_malformed_marker_is_deleted_with_one_line_and_read_as_absent` |
| the lockless readers fold the markers without deleting them: a pending bookkeeping or release leaves a record due; a pending retirement makes it neither due nor pinned | `tests/test_session_keep.py::test_a_release_marker_never_makes_keep_warm_skip_the_record`; `tests/test_session_keep.py::test_a_pending_bookkeeping_leaves_the_record_due_for_keep_warm`; `tests/test_session_keep.py::test_retire_scope_under_contention_retires_on_the_next_read`; `tests/test_session_keep.py::test_a_keep_warm_ping_under_contention_leaves_no_lease_and_stays_warm` |
| with the percent and the minutes on, the dispatcher builds a keep-warm from the routing registry and ticks it on its polls | `tests/test_session_keep.py::test_the_dispatcher_builds_its_warmer_from_the_routing_registry`; `tests/test_dispatch.py::test_a_dispatcher_poll_ticks_its_keep_warm_with_lanes_out` |
| a ping is due only for an active ANTHROPIC adjudicator session idle the minutes while lanes are out | `tests/test_session_keep.py::test_keep_warm_is_due_only_for_an_active_anthropic_session_with_work` |
| and taken only on a route whose runner bounds a call to one turn | `tests/test_session_keep.py::test_keep_warm_pings_only_a_route_whose_adapter_bounds_one_turn` |
| under the lock and before any lease the keep-warm prepares the route: a refused preparation skips without a lease, saying why, the record as it was | `tests/test_adjudicator_token.py::test_a_keep_warm_ping_passes_the_token_or_skips_and_keeps_the_session`; `tests/test_session_keep.py::test_the_keep_warm_prepares_under_the_lock_and_carries_the_prepared_family` |
| a prepared family other than the record's skips it without a lease, saying why | `tests/test_adjudicator_token.py::test_keep_warm_never_warms_a_record_of_another_family` |
| a due session another call's live lease holds is skipped, naming the holder | `tests/test_session_keep.py::test_keep_warm_skips_a_session_an_adjudication_holds` |
| otherwise the ping carries the prepared family and home and resumes the record's session | `tests/test_session_keep.py::test_the_keep_warm_prepares_under_the_lock_and_carries_the_prepared_family`; `tests/test_session_keep.py::test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it` |
| the ping: an ordinary call with the keep-warm role and source, a one-word prompt, one turn, a 300-second wall, on its own thread so the tick never waits | `tests/test_session_keep.py::test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it` |
| one ping at a time; a due ping while one is in flight is skipped and said; each skip or hold said once while it stays true | `tests/test_session_keep.py::test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it`; `tests/test_session_keep.py::test_keep_warm_skips_with_its_reason_when_an_adjudication_holds_the_lease`; `tests/test_session_keep.py::test_a_finished_ping_waits_for_a_clean_trunk_to_be_recorded` |
| the dispatcher's thread records a finished ping's log between polls, to the primary-checkout spool from the primary checkout, only over a clean trunk; else it holds and says so | `tests/test_session_keep.py::test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it`; `tests/test_session_keep.py::test_a_keep_warm_ping_from_the_primary_checkout_spools_its_log`; `tests/test_session_keep.py::test_a_finished_ping_waits_for_a_clean_trunk_to_be_recorded`; `tests/test_session_keep.py::test_the_warmer_reads_the_trunk_through_the_shared_dirty_check` |
| at the run's end a ping in flight is waited out and recorded by the clean-trunk rule; over a dirty trunk no log, the reason printed and returned | `tests/test_session_keep.py::test_the_run_end_records_a_ping_still_in_flight`; `tests/test_session_keep.py::test_the_run_end_waits_out_a_ping_still_in_flight`; `tests/test_session_keep.py::test_the_run_end_records_a_finished_ping_only_over_a_clean_trunk` |
| a ping whose launch could not end its process tree: the next tick or the run's end raises it, after recording over a clean trunk, unrecorded over a dirty one | `tests/test_session_keep.py::test_a_ping_whose_tree_cannot_be_ended_is_recorded_then_raised`; `tests/test_session_keep.py::test_over_a_dirty_trunk_the_unended_tree_is_raised_unrecorded`; `tests/test_session_keep.py::test_a_failed_recording_never_replaces_the_unended_tree` |
| any other ping failure is recorded as an error call and the run continues | `tests/test_session_keep.py::test_an_ordinary_ping_failure_is_still_recorded_and_swallowed` |
| the reviewer table's one reader: an integer percent 0 to 100, not a boolean; a persisted final reviewer only while positive; anything else off and fresh | `tests/test_session_keep.py::test_a_malformed_reviewer_dial_reads_off_and_fresh`; `tests/test_session_keep.py::test_each_malformed_reviewer_setting_reads_off_and_fresh`; `tests/test_session_keep.py::test_a_persisted_final_reviewer_reads_fresh_with_retention_off`; `tests/test_session_keep.py::test_a_malformed_final_reviewer_turns_retention_off_through_the_draw` |
| a draw's retention gives scope, stage and pin: no scope for a phase that is no review, a lane with no claim base, or the dial off | `tests/test_session_keep.py::test_with_the_review_dial_off_nothing_changes`; `tests/test_session_keep.py::test_a_lane_with_no_claim_base_retains_no_reviewer`; `tests/test_session_keep.py::test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope` |
| a narrow round keeps the iteration stage | `tests/test_session_keep.py::test_review_retention_names_the_stage_it_settled` |
| a full round retires the lane's iteration records through retirement markers the lockless pin honours at once, and runs unretained fresh, or on the final stage persisted | `tests/test_session_keep.py::test_the_gating_round_in_fresh_mode_mints_fresh_and_retires_the_iteration`; `tests/test_session_keep.py::test_persisted_mode_resumes_only_the_final_reviewers_scope`; `tests/test_session_keep.py::test_retire_scope_under_contention_retires_on_the_next_read` |
| the pin is a live record of the settled scope, its markers folded; an unavailable pin falls through to ordinary selection | `tests/test_session_keep.py::test_two_iteration_rounds_resume_one_review_session`; `tests/test_session_keep.py::test_an_unavailable_final_route_falls_back_and_mints`; `tests/test_accounts.py::test_a_scoped_records_pin_is_its_qualified_entry` |
| a scoped record skips the same-artifact reset, drains at the reviewer percent, is at a clear point every round, and is never due a ping | `tests/test_session_keep.py::test_a_scoped_record_skips_the_same_artifact_reset`; `tests/test_session_keep.py::test_a_scoped_record_drains_at_the_reviewer_percent`; `tests/test_session_keep.py::test_keep_warm_never_pings_a_reviewer_record` |
| the store's one reader accepts only the lease-only, first-call-retired and full shapes, typed, filed under their own name; anything else is no record and the call mints | `tests/test_session_keep.py::test_every_record_variant_the_store_writes_reads_back`; `tests/test_session_keep.py::test_a_record_of_the_wrong_shape_is_no_record_at_its_own_name`; `tests/test_session_keep.py::test_a_misfiled_or_non_object_record_is_no_record_for_every_scan`; `tests/test_session_keep.py::test_a_live_record_missing_a_field_its_consumers_read_mints_fresh`; `tests/test_session_keep.py::test_a_mistyped_optional_field_is_no_record_and_the_resumed_review_mints`; `tests/test_session_keep.py::test_an_unreadable_record_file_is_no_record_and_the_call_mints` |
| the loop keeps a review draw's scope, stage and once-resolved template text in its routing state, passing the scope and text to a keep only for a review | `tests/test_session_keep.py::test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope`; `tests/test_session_keep.py::test_a_review_rounds_brief_and_identity_share_one_template_read`; `tests/test_coordinator_adjudicate.py::test_the_loop_composes_the_same_keep_request_as_before` |

**LLR-290** (CLARITY; detail 1,344 to 1,393 characters). Gains, beside "Once recorded,
the compacted flag and its source hold for every later call of that retained session,
though the call shows no new evidence", their other side: they "never pass to a session
minted in its place" (IF-247's "A fresh generation has no prior compaction or comparison
baseline"; the baseline half was already stated, "a kit reset starts a new comparison").
No test drove the flag's half: `test_codex_kit_reset_discards_prompt_comparison` resets a
session that never compacted, and its new session reads no rollout, so a carried-over flag
or baseline would pass it. The new test infers a compaction in the first session, resets
it by the same-artifact rule, and gives the new session a rollout of its own whose rising
requests end below the old baseline: nothing is inferred and the record holds the new
session's own cursor and baseline. SR-227 is not narrowed. Clause to test (TC-303;
`tests/test_session_keep.py` module-tagged, and the one adapter test TC-303's evidence
names):

| Clause | Test |
|---|---|
| the codex adapter reads compacted entries and per-request input counts from the rollout of exactly the call's thread | `tests/test_session_keep.py::test_codex_reported_rollout_compaction_takes_precedence`; `tests/test_session_keep.py::test_codex_rollout_prompt_drop_labels_inference`; `tests/test_session_keep.py::test_codex_unrelated_rollout_cannot_report_compaction` |
| under the codex home the launch environment names, or codex's own default home when it names none | `tests/test_session_keep.py::test_codex_context_and_compaction_receive_same_ambient_environment`; `tests/test_session_adapters.py::test_codex_occupancy_falls_back_to_codexs_default_home` |
| and the running input totals of the exec stream's completed turns | `tests/test_session_keep.py::test_codex_legacy_record_learns_running_total_before_inference`; `tests/test_session_keep.py::test_codex_multiple_exec_totals_without_rollout_cannot_infer` |
| bookkeeping records the compacted flag and its source in the call's compacted and compaction-source columns and in the retained record | `tests/test_session_keep.py::test_codex_rollout_prompt_drop_labels_inference`; `tests/test_session_keep.py::test_codex_reported_rollout_compaction_takes_precedence` |
| reported for a rollout entry | `tests/test_session_keep.py::test_codex_reported_rollout_compaction_takes_precedence` |
| otherwise inferred from any decrease across consecutive new rollout requests, from the stored latest prompt baseline and the first new request | `tests/test_session_keep.py::test_codex_scans_every_new_rollout_request_from_stored_baseline`; `tests/test_session_keep.py::test_codex_rollout_request_drop_is_inferred_without_reported_entry`; `tests/test_session_keep.py::test_codex_equal_prompt_is_not_compaction`; `tests/test_session_keep.py::test_codex_rollout_prompt_drop_labels_inference` |
| only rollout per-request prompts drive inference; without a readable rollout no new inference; exec turn sums kept only as a running-total baseline | `tests/test_session_keep.py::test_codex_multiple_exec_totals_without_rollout_cannot_infer`; `tests/test_session_keep.py::test_codex_multi_request_exec_turn_then_smaller_turn_cannot_infer`; `tests/test_session_keep.py::test_codex_legacy_record_learns_running_total_before_inference` |
| the rollout request cursor and latest prompt baseline live in the retained record, so old requests are not rechecked | `tests/test_session_keep.py::test_codex_legacy_rollout_learns_baseline_without_rechecking_old_drop`; `tests/test_session_keep.py::test_codex_reported_replaces_inferred_and_holds_on_new_drop` |
| a kit reset starts a new comparison | `tests/test_session_keep.py::test_codex_kit_reset_discards_prompt_comparison`; `tests/test_session_keep.py::test_codex_a_minted_session_carries_no_compaction_from_the_one_it_replaces` |
| a resumed legacy record lacking a rollout cursor first learns the latest prompt and cursor before inferring | `tests/test_session_keep.py::test_codex_legacy_rollout_learns_baseline_without_rechecking_old_drop`; `tests/test_session_keep.py::test_codex_legacy_record_learns_running_total_before_inference` |
| reported evidence takes precedence over inferred | `tests/test_session_keep.py::test_codex_reported_replaces_inferred_and_holds_on_new_drop`; `tests/test_session_keep.py::test_codex_reported_rollout_compaction_takes_precedence` |
| once recorded, the flag and its source hold for every later call of that session, though the call shows no new evidence | `tests/test_session_keep.py::test_codex_inferred_compaction_holds_on_later_rising_requests` |
| (new) and never pass to a session minted in its place | `tests/test_session_keep.py::test_codex_a_minted_session_carries_no_compaction_from_the_one_it_replaces` |
| a reported entry replaces an inferred source; an inferred drop never replaces a reported one | `tests/test_session_keep.py::test_codex_reported_replaces_inferred_and_holds_on_new_drop` |

**Cases amended** (text only, each `Accepted`):

- **TC-267**'s method gains, in its authentication-failure clause, "its accounting
  carrying the resumed session's generation, or none for a mint, and no reset reason"
  (6,346 to 6,445 characters; its expected, 869, is unchanged: "every ruled reset rule
  holds").
- **TC-303**'s method gains "the session minted after an inferred compaction carries
  neither the compacted flag nor its source, its own rising requests, the last below the
  retired session's baseline, inferring nothing" and states a clause of LLR-290 its tests
  drove but its text did not: "the rollout is read under the codex home the launch
  environment names, or codex's own default home when it names none"; "through act" (the
  session service's call, by its code name) is scrubbed to "through the session service's
  ordinary call" (1,183 to 1,528). Its expected gains "and no compaction carried into the
  session minted after it" (113 to 172).

No case states a clause another row owns. LLR-270's other six cases are unchanged.

The constraining rows this group does not amend: none (LLR-270 and LLR-290 are the
group's two rows, and both gain text).

### 5.3 Group 4's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a minted session's record carries the retired session's fields, its compaction among them | `test_codex_a_minted_session_carries_no_compaction_from_the_one_it_replaces` | `assert True is False` | 1 failed in 0.87s |
| a mint's authentication failure reports the keep's generation | `test_an_auth_failure_on_a_mint_reports_no_generation_and_no_reset_reason` | `AssertionError: assert 0 == ''` | 1 failed in 0.58s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 4 commit" -->

### 5.4 Group 4's items for the coordinator

- **The `constrains` links (the coordinator's question): LLR-270 to IF-247, and to IF-248
  beside it**, added by the builder in this group's commit, with the reason and the cost
  above (LLR-270 read whole at the sitting; its table is complete). If IF-248's link is
  ruled out, its 39 M clauses on LLR-270 read E on the same quotes (and its A-N clause
  stays in LLR-270); IF-247's 24 would too were its link ruled out.
- **X (false of the code, dropped)**: IF-248's "(or with no last use)", the blackout
  retirement attributed to the keep-warm lease and the keep alike. The keep-warm lease
  retires only a due session, and a session is due only when it records a last use (its
  idle time is measured from it), so the keep-warm never retires a session with no last
  use; the keep does. LLR-270 already states each side as the code has it ("an active or
  draining record with no last use, or last used before the most recent window's end, is
  retired" at the first keep; "the keep-warm retires a due session last used before the
  window's end"), so nothing is lost. The queue's consistency check (HANDOFF section 3.8)
  and WI-1090's plan (section 4) found it.
- **A clause added to a 14,087-character row**: LLR-270's authentication-failure accounting
  (above). The row owes its sitting anyway once the links land; if the coordinator rules
  both links out, this one clause is the only reason LLR-270 goes to a sitting, and the
  alternative is to state nothing (the accounting column on an authentication failure, which
  only the session log records); it is not a docstring-exception candidate, since the
  resumed side is driven by a test.
- **IF-247's old body was incomplete, not false**: it named the codex baselines
  `input_total` and `request_prompt` but not the rollout request cursor
  (`rollout_requests`), which the record carries and LLR-290 states; the new form lists all
  three.
- **D7 proposals**: none. **CLARITY cuts**: none. **Obligations brought back**: none.
  **SR amendments needed**: none (no clause narrows SR-227, SR-238 or SR-239).
- **E rows touched**: LLR-270, for IF-248 (an E row while its link is unruled).
- **Found, not fixed**: `test_codex_kit_reset_discards_prompt_comparison` cannot fail on a
  carried-over flag or baseline (its first session never compacts and its second reads no
  rollout); the new test drives both halves, and the old one is left as it is.
- **Pins**: none. No test pins these bodies' prose or a source line in `session_keep.py` or
  `session_adapters.py`, no test edits these interfaces' registry cells, neither module
  builds `--help` text from its docstring, and the module size ratchet counts no docstring
  line. `docs/interface-reference.md` is regenerated by the trunk step. The two new tests
  join smoke modules (2 more smoke items).

## 6. Group 5: the coordinator's adjudication, the sitting and the act

### 6.1 The bodies

#### IF-283 (cli, CMP-008; LLR-306) in `project-trajectory/scripts/coordinator_adjudicate.py`

Old body:

    the coordinator's adjudication command line, its arguments.
    `adjudicate --brief-file F --brief CLASS --wi WI-N --verdict PATH
    [--route ID] [--root DIR] [--timeout SECONDS]` runs only from a lane:
    DIR must be a linked worktree (not the primary checkout) on a branch that
    holds a claim under `docs/work/active/<branch>/`, so the session log's
    commit rides the lane and never lands on trunk. PATH must not exist: its
    missing parent directories are created, then it is created empty and
    exclusively before the launch, so no other call can claim it, and only
    what this call's session writes into it is read; a call refused before
    its launch removes it (the directories stay), and one that launched
    leaves it, written or empty, for inspection.
    It reads the composed brief from F (UTF-8) and launches it on the
    enabled entry ID (a registry id, or `ROUTE@ACCOUNT`; default
    `ANTHROPIC-OPUS-STRONG@ADJUDICATOR`, the strong Anthropic route on the
    declared token account ADJUDICATOR, WI-798), which must resolve against
    `docs/agents.toml` (its route a row, its account declared for that
    route's CLI, the registry free of errors) and be named on
    `docs/agents-enabled`, as an ADJUDICATE call of brief class CLASS for
    WI-N, under that entry's account by the one launch-environment rule,
    retained where the `[adjudicator]` dial covers it, and writes and commits
    the call's session log.
    `act --verdict PATH --wi WI-N [--route ID] [--root DIR] [--timeout
    SECONDS]` runs only from a lane, as `adjudicate` does, with no
    uncommitted change in it: it composes the act brief from the verdict at
    PATH (repo-relative) and its binding as committed at the lane's HEAD,
    launches it on the enabled entry ID as `adjudicate` resolves it, under
    that entry's account by the same launch-environment rule, as an
    ADJUDICATE call for WI-N, retained where the `[adjudicator]` dial
    retains the verdict's bound class and fresh otherwise, and writes and
    commits the call's session log. It reserves no verdict path, writes no
    binding and records no outcome.
    `signin [--route ID] [--root DIR] [--retained]` prints the sign-in
    probe's reading for the account of entry ID (default the adjudicator's),
    creating nothing and making no model call: for a token account whether
    the long-lived token file its `token_file_variable` names can be read,
    never the token or its path; for a login account its own home's status
    command. With `--retained` it reads `off`, probing nothing, while the
    `[adjudicator]` dial leaves retention off.

New form (the generated cell, joined): three commands: adjudicate --brief-file F --brief CLASS --wi WI-N --verdict PATH [--route ID] [--root DIR] [--timeout SECONDS], F a file holding the composed brief in UTF-8 and CLASS one of the declared brief classes; act --verdict PATH --wi WI-N [--route ID] [--root DIR] [--timeout SECONDS], PATH relative to the repository root or an absolute path inside it; and signin [--route ID] [--root DIR] [--retained], --retained taking no value; ID an enabled entry, a registry id or ROUTE@ACCOUNT, by default ANTHROPIC-OPUS-STRONG@ADJUDICATOR; SECONDS an integer

| Clause | Class | Disposition |
|---|---|---|
| "the coordinator's adjudication command line, its arguments." | C | leaves the body; what the seam is |
| "`adjudicate --brief-file F --brief CLASS --wi WI-N --verdict PATH [--route ID] [--root DIR] [--timeout SECONDS]`" | F | stays: the form; the form adds what the code takes: CLASS one of the declared brief classes, SECONDS an integer |
| "runs only from a lane:" | B | M, LLR-306: "The coordinator's adjudication entry point runs only from a claimed lane worktree" |
| "DIR must be a linked worktree (not the primary checkout) on a branch that holds a claim under `docs/work/active/<branch>/`," | B | A-T, LLR-306 gains "a linked worktree whose branch holds a claim, never the primary checkout,"; driven by `tests/test_coordinator_adjudicate.py::test_a_primary_checkout_root_is_refused_before_launch`; `tests/test_coordinator_adjudicate.py::test_a_worktree_whose_branch_holds_no_claim_is_refused`; `tests/test_coordinator_adjudicate.py::test_a_root_outside_any_repository_is_refused`; the three tests are tagged by TC-321, which now states the clause; the path leaves (a path) |
| "so the session log's commit rides the lane and never lands on trunk." | C | leaves the body; rationale; that the log is committed only from a claimed linked worktree is LLR-269's |
| "PATH must not exist:" | B | M, LLR-306: "so an existing or concurrently reserved path or binding, or one whose parent cannot be created, also refuses" |
| "its missing parent directories are created," | B | M, LLR-306: "it creates the verdict path's missing parent directories" |
| "then it is created empty and exclusively before the launch," | B | M, LLR-306: "and then the path itself, empty and exclusively" |
| "so no other call can claim it," | B | M, LLR-306: "so an existing or concurrently reserved path or binding" |
| "and only what this call's session writes into it is read;" | B | M, LLR-306: "As its last pre-launch checks it creates the verdict path's missing parent directories and then the path itself, empty and exclusively" |
| "a call refused before its launch removes it (the directories stay)," | B | M, LLR-306: "a pre-launch refusal removes only the reservation and binding this call created and leaves any directory it created" |
| "and one that launched leaves it, written or empty, for inspection." | B | M, LLR-306: "A launched call leaves its verdict file, empty or written, for inspection" |
| "It reads the composed brief from F (UTF-8)" | F | stays: the form; the value of F |
| "and launches it on the enabled entry ID" | B | M, LLR-306: "launches and records an adjudication call with coordinator attribution" |
| "(a registry id, or `ROUTE@ACCOUNT`;" | F | stays: the form |
| "default `ANTHROPIC-OPUS-STRONG@ADJUDICATOR`," | F | stays: the form; the default entry; LLR-306 says the default route is declared here |
| "the strong Anthropic route on the declared token account ADJUDICATOR," | C | leaves the body; a gloss of the default's id; kept as docstring prose |
| "WI-798)," | C | leaves the body; a work-item citation |
| "which must resolve against `docs/agents.toml` (its route a row," | B | M, LLR-306: "It also refuses an unusable route" |
| "its account declared for that route's CLI," | B | E, LLR-336: "ROUTE@ACCOUNT resolves only to a declared account with the route CLI" |
| "the registry free of errors)" | B | M, LLR-306: "registry error" |
| "and be named on `docs/agents-enabled`," | B | A-T, LLR-306 gains "one the agent registry does not hold or the enable list does not name,"; driven by `tests/test_coordinator_adjudicate.py::test_an_unknown_route_or_one_off_the_enable_list_is_refused`; `tests/test_coordinator_adjudicate.py::test_the_adjudicator_resolves_its_enabled_entry`; both tagged by TC-321, which now states the clause |
| "as an ADJUDICATE call of brief class CLASS for WI-N," | B | E, LLR-305: "The adjudication request carries the root, the brief, the selected route row, the work item" |
| "under that entry's account by the one launch-environment rule," | B | M, LLR-306: "the same account as its judging turn" |
| "retained where the `[adjudicator]` dial covers it," | B | E, LLR-270: "An adjudication is covered only on a named route, with no review scope, for a retained brief class while the reset percent is above 0" |
| "and writes and commits the call's session log." | B | M, LLR-306: "launches and records an adjudication call with coordinator attribution" |
| "`act --verdict PATH --wi WI-N [--route ID] [--root DIR] [--timeout SECONDS]`" | F | stays: the form |
| "runs only from a lane, as `adjudicate` does," | B | M, LLR-306: "An act invocation from a claimed clean lane" |
| "with no uncommitted change in it:" | B | M, LLR-306: "It refuses before launch for a lane, route, uncommitted lane change, or act-derivation refusal" |
| "it composes the act brief from the verdict at PATH" | B | M, LLR-306: "derives a complete later-turn brief from the verdict and binding committed at HEAD" |
| "(repo-relative)" | F | stays: the form; PATH's type; the form adds the code's other admitted shape, an absolute path inside the root |
| "and its binding as committed at the lane's HEAD," | B | M, LLR-306: "derives a complete later-turn brief from the verdict and binding committed at HEAD" |
| "launches it on the enabled entry ID as `adjudicate` resolves it," | B | M, LLR-306: "and launches and logs the adjudicator call" |
| "under that entry's account by the same launch-environment rule," | B | M, LLR-306: "The adjudicator act turn runs under the resolved entry" |
| "as an ADJUDICATE call for WI-N," | B | E, LLR-305: "The adjudication request carries the root, the brief, the selected route row, the work item" |
| "retained where the `[adjudicator]` dial retains the verdict's bound class and fresh otherwise," | B | M, LLR-306: "plans retention by that verdict class" |
| "and writes and commits the call's session log." | B | M, LLR-306: "and launches and logs the adjudicator call" |
| "It reserves no verdict path," | B | M, LLR-306: "without reserving a verdict" |
| "writes no binding" | B | A-T, LLR-306 gains "without reserving a verdict, writing a binding or recording an outcome"; driven by `tests/test_coordinator_act.py::test_the_act_turn_writes_no_binding_and_reserves_no_path`; the row said the act reserves no verdict and records no outcome; it now says it writes no binding either, as SR-231's criteria and TC-321 already do |
| "and records no outcome." | B | M, LLR-306: "recording an outcome" |
| "`signin [--route ID] [--root DIR] [--retained]`" | F | stays: the form |
| "prints the sign-in probe's reading for the account of entry ID" | B | M, LLR-306: "and the command also exposes a sign-in reading" |
| "(default the adjudicator's)," | B | M, LLR-306: "its sign-in reading identifies the adjudicator entry" |
| "creating nothing and making no model call:" | B | A-N, LLR-306 (the sign-in sentence added for IF-283's signin, its last clause: it creates no account home and launches no model session); driven by `tests/test_accounts.py::test_the_sign_in_reading_creates_no_home_and_launches_no_session`; breakages: the reading launches a session; the reading creates the account's home |
| "for a token account whether the long-lived token file its `token_file_variable` names can be read," | B | E, LLR-305: "A token account is signed in exactly when the file its declared token-file variable names is present, readable and nonempty" |
| "never the token or its path;" | B | A-T, LLR-306 gains "The sign-in reading names the account of the entry it is given and the account's kind, token or login, with its status, and never a token or its path: a token account's reading also names the variable locating its token file, a login account reading missing names the command that provisions it, an unqualified entry reads ambient and an entry that does not resolve reads unknown, naming why; asked for the retained reading while the adjudicator dial leaves retention off, it reads off and probes nothing; and it creates no account home and launches no model session."; driven by `tests/test_accounts.py::test_the_signin_probe_reads_a_token_account_from_its_file_only`; tagged by TC-365, which now states it |
| "for a login account its own home's status command." | B | E, LLR-305: "For a login account's home, only documented command-and-exit pairs count" |
| "With `--retained` it reads `off`, probing nothing, while the `[adjudicator]` dial leaves retention off." | B | A-T, LLR-306 (the sign-in sentence added for IF-283's signin: asked for the retained reading while the adjudicator dial leaves retention off, it reads off and probes nothing); driven by `tests/test_blackout_window.py::test_the_sign_in_reading_is_off_while_retention_is_off`; the test gains TC-365's tag (it was TC-344's alone); TC-365 states it |

#### IF-284 (exit-code, CMP-008; LLR-306) in `project-trajectory/scripts/coordinator_adjudicate.py`

Old body:

    the command's exit codes. `adjudicate` exits 0 for a valid
    verdict; 1 for a call that failed, timed out or reported an error result
    (`session_service.call_succeeded`), or a missing (still
    empty) or invalid verdict; 2, before anything launches, for a root that
    is not a lane, an unusable route, a brief file that cannot be read or
    decoded, a brief whose judged-text identity lines are not the one block
    its composer wrote, a PATH that exists or cannot be reserved, or a launch the
    blackout window refuses (the session service admits only an
    adjudication of a work item whose claim is active there); and 7 (needs an
    operator) when the launch is refused because its account cannot
    authenticate (a token that cannot be read, a login home absent or not
    signed in) or its environment conflicts. `act` exits 0 only when
    the call succeeded, HEAD then carries in full every act the verdict
    authorizes, and nothing under docs/reviews/ changed; 1 otherwise after a
    launch; 2, before anything launches, for a root that is not a lane, an
    unusable route, a lane with uncommitted changes, a verdict that is not
    accepted at HEAD, owes no act or judged a row in a state no act explains,
    or a launch the blackout window refuses; and 7 as `adjudicate`. `signin`
    exits 0.

New form (the generated cell, joined): adjudicate: 0 a valid verdict written by a successful call · 1 a failed call, or a missing or invalid verdict · 2 a refusal before launch, the blackout window's among them, or a command line the parser refuses · 7 a launch refused because its account cannot authenticate or its launch environment conflicts; act: 0 the act complete · 1 a launched call that did not complete it · 2 and 7 as for adjudicate; signin: 0, or 2 for a command line the parser refuses

| Clause | Class | Disposition |
|---|---|---|
| "the command's exit codes." | C | leaves the body; what the seam is |
| "`adjudicate` exits 0 for a valid verdict;" | F | stays: the form |
| "1 for a call that failed," | F | stays: the form |
| "timed out or reported an error result" | B | M, LLR-306: "A non-zero exit, timeout or reported error result returns the failed-call outcome through IF-284 without reading the verdict" |
| "(`session_service.call_succeeded`)," | S | a binding name: docstring prose outside the body; the derivation's name; kept as docstring prose |
| "or a missing" | F | stays: the form |
| "(still empty)" | B | M, LLR-306: "after a successful call, an empty reservation is a missing verdict recorded failed" |
| "or invalid verdict;" | F | stays: the form |
| "2, before anything launches," | F | stays: the form; the form adds the parser's refusal of a command line, exit 2 |
| "for a root that is not a lane," | B | M, LLR-306: "runs only from a claimed lane worktree" |
| "an unusable route," | B | M, LLR-306: "It also refuses an unusable route" |
| "a brief file that cannot be read or decoded," | B | M, LLR-306: "or unreadable or undecodable brief through that interface" |
| "a brief whose judged-text identity lines are not the one block its composer wrote," | B | E, LLR-359: "it refuses, naming each line and writing no binding, a brief carrying a line of that shape outside one block of distinct rows, or any such line when it requests no amendment" |
| "a PATH that exists or cannot be reserved," | B | M, LLR-306: "so an existing or concurrently reserved path or binding, or one whose parent cannot be created, also refuses" |
| "or a launch the blackout window refuses" | B | E, LLR-317: "During a window it admits only an ADJUDICATE call carrying a work item whose primary-checkout registry claim is active" |
| "(the session service admits only an adjudication of a work item whose claim is active there);" | B | E, LLR-317: "During a window it admits only an ADJUDICATE call carrying a work item whose primary-checkout registry claim is active" |
| "and 7 (needs an operator) when the launch is refused because its account cannot authenticate" | F | stays: the form; the code's meaning |
| "(a token that cannot be read," | B | E, LLR-305: "An absent, unreadable or empty token file refuses before a lease" |
| "a login home absent or not signed in)" | B | E, SR-227: "refuse either retained route when a dedicated-home reading is other than signed in before any launch" |
| "or its environment conflicts." | B | E, LLR-336: "and route/account environment conflicts are named errors with no ambient or unqualified fallback" |
| "`act` exits 0 only when the call succeeded," | F | stays: the form |
| "HEAD then carries in full every act the verdict authorizes, and nothing under docs/reviews/ changed;" | B | M, LLR-306: "it succeeds only after a successful call leaves no authorized act owed and no changed verdict record, otherwise fails" |
| "1 otherwise after a launch;" | F | stays: the form |
| "2, before anything launches, for a root that is not a lane," | B | M, LLR-306: "It refuses before launch for a lane, route, uncommitted lane change, or act-derivation refusal" |
| "an unusable route," | B | M, LLR-306: "It refuses before launch for a lane, route, uncommitted lane change, or act-derivation refusal" |
| "a lane with uncommitted changes," | B | M, LLR-306: "uncommitted lane change" |
| "a verdict that is not accepted at HEAD, owes no act or judged a row in a state no act explains," | B | E, LLR-338: "An uncommitted, unbound, non-accepted or invalid verdict, a class deriving no act, a verdict with no remaining authorized act, or an acceptance without an acceptance record refuses the whole derivation naming why" |
| "or a launch the blackout window refuses;" | B | E, LLR-317: "During a window it admits only an ADJUDICATE call carrying a work item whose primary-checkout registry claim is active" |
| "and 7 as `adjudicate`." | B | M, LLR-306: "and a sign-in refusal reports its distinct result" |
| "`signin` exits 0." | F | stays: the form |

#### IF-285 (stdout, CMP-008; LLR-306) in `project-trajectory/scripts/coordinator_adjudicate.py`

Old body:

    the command's stdout readings. `adjudicate` prints the
    call's keep, its exit, and, for a call that SUCCEEDED
    (`session_service.call_succeeded`: exit 0, within its deadline, and no
    error result the CLI reported), the verdict file at PATH with its
    validity under the brief class's grammar, or that the verdict is missing
    when the call left its reservation empty; any other call prints that it
    failed and that its verdict is not read. `act` prints its keep and exit,
    then the acts still owed at HEAD after the call, the paths it changed
    under docs/reviews/, or `act: complete`; a refusal prints `act: refused:`
    and why, naming the uncommitted paths or the inconsistent row. `signin`
    prints one line
    `signin [<ACCOUNT>] <token|login>: <status>` (status `signed-in`,
    `missing` or `unknown`; `signin [-] retained: off` under `--retained` with retention off;
    an unverified Claude login appends ` (unverified)` and a line saying it
    is printed, not refused; a login account reading missing adds the
    command that provisions it), `signin [-] ambient: ambient` for an
    unqualified entry, or `signin [-] unresolved: unknown (<why>)`.

New form (the generated cell, joined): adjudicate and act each print a keep line, keep: none (the dial does not retain this call); a fresh session, keep: minting a retained session, or keep: resuming <session> (generation <n>), then <command>: exit <code>, with (timed out) appended for a call that timed out; adjudicate then prints adjudicate: the call failed; its verdict is not read, or adjudicate: verdict missing: the call wrote nothing to <path>, or the verdict between a --- verdict <path> --- line and a --- end verdict --- line and then adjudicate: verdict valid or adjudicate: verdict <why it is not>; act then prints act: the call failed when it did, act: owed after the call: <acts>, act: wrote under <the review records' directory>: <paths>, or act: complete; a refusal before launch is <command>: refused: <why>, and a sign-in refusal <command>: <the launch's refusal>; signin prints signin [<account>] <token|login>: <status>, the status signed-in, missing or unknown, with (unverified) appended for an unverified login, then, for a token account, signin [<account>]: token_file_variable <variable>, for a login account reading missing, signin [<account>]: provision it yourself: <command>, and for an unverified login, signin [<account>]: UNVERIFIED: <why it is printed, not refused>; or one line, signin [-] ambient: ambient, signin [-] retained: off, or signin [-] unresolved: unknown (<why>)

| Clause | Class | Disposition |
|---|---|---|
| "the command's stdout readings." | C | leaves the body; what the seam is |
| "`adjudicate` prints the call's keep, its exit," | B | M, LLR-306: "It prints the call's retention, a fresh session, a retained session minted or one resumed, and the call's exit" |
| "and, for a call that SUCCEEDED" | B | M, LLR-306: "then, for a successful call, the verdict it wrote with its validity or that it wrote none" |
| "(`session_service.call_succeeded`:" | S | a binding name: docstring prose outside the body; the derivation's name; kept as docstring prose |
| "exit 0, within its deadline, and no error result the CLI reported)," | B | M, LLR-306: "a successful call - exit 0, in deadline, and no reported error result" |
| "the verdict file at PATH with its validity" | B | M, LLR-306: "the verdict it wrote with its validity" |
| "under the brief class's grammar," | B | E, LLR-310: "a single-kind verdict has no kind-form section and exactly one complete line for its kind" |
| "or that the verdict is missing when the call left its reservation empty;" | B | M, LLR-306: "or that it wrote none" |
| "any other call prints that it failed and that its verdict is not read." | B | M, LLR-306: "and, for a failed call, that its verdict is not read" |
| "`act` prints its keep and exit," | B | M, LLR-306: "it prints the call's retention and exit" |
| "then the acts still owed at HEAD after the call," | B | M, LLR-306: "then the acts still owed after the call" |
| "the paths it changed under docs/reviews/," | B | M, LLR-306: "and the review records the call changed" |
| "or `act: complete`;" | B | M, LLR-306: "or that the act is complete" |
| "a refusal prints `act: refused:` and why," | F | stays: the form; the refusal line's grammar |
| "naming the uncommitted paths" | B | M, LLR-306: "naming the relevant input" |
| "or the inconsistent row." | B | E, LLR-338: "any unrecognized state or unmatched tier refuses the whole derivation naming the row" |
| "`signin` prints one line" | B | dropped as false of the code: signin prints the status line and then, for a token account, a second line naming the variable that locates its token file, for a login account reading missing a line naming the command that provisions it, and for an unverified login a line saying it is printed, not refused; the form states each line |
| "`signin [<ACCOUNT>] <token\|login>: <status>` (status `signed-in`, `missing` or `unknown`;" | F | stays: the form |
| "`signin [-] retained: off`" | F | stays: the form |
| "under `--retained` with retention off;" | B | A-T, LLR-306 (the sign-in sentence added for IF-283's signin: asked for the retained reading while the adjudicator dial leaves retention off, it reads off and probes nothing); driven by `tests/test_blackout_window.py::test_the_sign_in_reading_is_off_while_retention_is_off`; tagged TC-365 (group 5) |
| "an unverified Claude login appends ` (unverified)` and a line saying it is printed, not refused;" | B | E, LLR-336: "an unverified non-ambient Claude login is printed, not refused" |
| "a login account reading missing adds the command that provisions it)," | B | A-T, LLR-306 (the sign-in sentence added for IF-283's signin: a login account reading missing names the command that provisions it); driven by `tests/test_accounts.py::test_the_signin_probe_reads_a_login_account_from_its_own_home`; tagged by TC-365 |
| "`signin [-] ambient: ambient` for an unqualified entry," | B | A-T, LLR-306 (the sign-in sentence added for IF-283's signin: an unqualified entry reads ambient); driven by `tests/test_accounts.py::test_the_signin_probe_names_an_ambient_or_unresolved_entry`; tagged by TC-365 |
| "or `signin [-] unresolved: unknown (<why>)`." | B | A-T, LLR-306 (the sign-in sentence added for IF-283's signin: an entry that does not resolve reads unknown, naming why); driven by `tests/test_accounts.py::test_the_signin_probe_names_an_ambient_or_unresolved_entry`; tagged by TC-365 |

#### IF-321 (file, CMP-008; LLR-306) in `project-trajectory/scripts/coordinator_adjudicate.py`

Old body:

    the verdict an adjudicator writes for `adjudicate`, the file
    its session fills from outside the kit. Its path is PATH, which
    `adjudicate` creates empty and exclusively before the launch, so no other
    call can claim it. It is read only after a call that exits 0 within its
    deadline and reports no error result: it is then the verdict, judged
    under the brief class's grammar, and a reservation still empty is a
    missing verdict. After any other call it is not read. A launched call
    leaves the file, written or empty, for inspection.

New form (the generated cell, joined): the adjudication verdict: a text file at the verdict path the judging command was given, in its brief class's verdict grammar

| Clause | Class | Disposition |
|---|---|---|
| "the verdict an adjudicator writes for `adjudicate`," | F | stays: the form; the artifact's class |
| "the file its session fills from outside the kit." | C | leaves the body; who writes it; the requestors cell names the agent tool |
| "Its path is PATH," | F | stays: the form; where the artifact sits: the path the judging command was given |
| "which `adjudicate` creates empty and exclusively before the launch," | B | M, LLR-306: "and then the path itself, empty and exclusively" |
| "so no other call can claim it." | B | M, LLR-306: "so an existing or concurrently reserved path or binding" |
| "It is read only after a call that exits 0 within its deadline and reports no error result:" | B | M, LLR-306: "A non-zero exit, timeout or reported error result returns the failed-call outcome through IF-284 without reading the verdict" |
| "it is then the verdict," | B | M, LLR-306: "then validates the verdict" |
| "judged under the brief class's grammar," | B | E, LLR-310: "a single-kind verdict has no kind-form section and exactly one complete line for its kind" |
| "and a reservation still empty is a missing verdict." | B | M, LLR-306: "after a successful call, an empty reservation is a missing verdict recorded failed" |
| "After any other call it is not read." | B | M, LLR-306: "without reading the verdict" |
| "A launched call leaves the file, written or empty, for inspection." | B | M, LLR-306: "A launched call leaves its verdict file, empty or written, for inspection" |

#### IF-115 (call, CMP-008; LLR-310) in `project-trajectory/scripts/adjudicate_brief.py`

Old body:

    `compose(root, row, verdict_path, prompt_templates)` returns
    `(text, None)` when the row's brief could be filled IN FULL, else
    `(None, reason)`. The brief is chosen by the row's DECLARED brief cell, not
    inferred from its reference cell, because that inference is ambiguous — two
    different judgements can carry the same reference. ALL-OR-NOTHING is the
    whole contract: every assembler fills its template's slots from a real
    derivation or returns a reason, an operator override that declares slots the
    evidence cannot fill is a refusal too, and the caller therefore never
    receives a partially-filled judge's brief. The reason is named so the caller
    can act on it, and what the caller owes in return is the fail-closed half: a
    row declaring a brief this cannot compose is HELD for an operator, never
    dispatched as ordinary work, because a judge briefed as a builder ends its
    session done like any other and the miss is silent. The amendment brief
    states the identity of each row's accepted text it shows for judgement,
    one `JUDGED-TEXT: <row id> <digest>` line per row, and none for a row it
    lists as context for a moved link, together as one block; `bind_pending`
    records those lines in the binding (IF-287) and `record_outcome` keeps
    them when it rewrites the outcome, so a held CLARITY act is bound to the
    text judged. A composed brief of any kind whose text reads as identity
    lines other than exactly the ones its composer wrote, as one block of
    distinct rows (a line of that shape in a shown cell, a later section or a
    template; a composer's line its template moved off the start of a line),
    or whose identity block ends its text, is refused, naming each such
    line's row and where it sits; and `bind_pending` raises ValueError for a prompt whose
    identity lines are not one block of distinct rows, or that carries any
    while requesting no amendment, so text added to a composed brief after
    its composition can neither add an identity nor replace one.
    The dispute brief names the findings file it was composed over on its
    `FINDINGS-FILE:` line (IF-290); `bind_pending` records that path in the
    binding and `record_outcome` keeps it the same way.

New form (the generated cell, joined): request: a repository root, an adjudication row, its verdict path and, optionally, the operator's prompt overrides; or a verdict path, its brief class, its composed prompt and whether the binding is created exclusively; or a repository root, a verdict path, its brief class, its requested kinds or none to read them back from the binding, whether the call succeeded and the session; answer: the brief the row declares, filled in full, or the reason it cannot be; or the kinds the prompt requests, with the binding written beside the verdict, its outcome pending, or nothing written when it requests none, refused when its judged-text identity lines are not the one block its composer wrote or the binding cannot be written; or recorded, or failed with the reason, the binding rewritten with that outcome and committed

| Clause | Class | Disposition |
|---|---|---|
| "`compose(root, row, verdict_path, prompt_templates)`" | S | a binding name: docstring prose outside the body; the call; kept as docstring prose |
| "returns `(text, None)` when the row's brief could be filled IN FULL, else `(None, reason)`." | F | stays: the form; the answer: the brief filled in full, or the reason it cannot be |
| "The brief is chosen by the row's DECLARED brief cell," | B | E, LLR-167: "The row's declared `Brief` cell selects the brief's template" |
| "not inferred from its reference cell, because that inference is ambiguous — two different judgements can carry the same reference." | C | leaves the body; rationale; kept as docstring prose |
| "ALL-OR-NOTHING is the whole contract: every assembler fills its template's slots from a real derivation or returns a reason," | B | E, LLR-167: "Every shipped brief, the Done-when and combined briefs included, is composed whole by its own evidence derivation or refused with a reason, never in part" |
| "an operator override that declares slots the evidence cannot fill is a refusal too," | B | E, LLR-167: "The brief is filled under the prompt loader's strict check, which refuses an unknown slot and an unfilled declared one" |
| "and the caller therefore never receives a partially-filled judge's brief." | B | E, LLR-167: "never in part" |
| "The reason is named" | B | E, LLR-167: "or refused with a reason" |
| "so the caller can act on it," | C | leaves the body; rationale |
| "and what the caller owes in return is the fail-closed half: a row declaring a brief this cannot compose is HELD for an operator, never dispatched as ordinary work," | B | E, LLR-167: "A refusal is a hold, never a fallback: the loop prints the reason on its stop banner and exits asking for an operator, running no session, so a judge is never briefed as a builder" |
| "because a judge briefed as a builder ends its session done like any other and the miss is silent." | C | leaves the body; rationale |
| "The amendment brief states the identity of each row's accepted text it shows for judgement, one `JUDGED-TEXT: <row id> <digest>` line per row," | B | E, LLR-359: "An amendment brief renders one judged-text identity line for each row it shows for judgement" |
| "and none for a row it lists as context for a moved link," | B | E, LLR-167: "it states one judged-text identity line per row shown for judgement (LLR-359) and none for a listed row" |
| "together as one block;" | B | E, LLR-359: "together as one block" |
| "`bind_pending` records those lines in the binding (IF-287)" | B | E, LLR-359: "Reservation writes the identities of that one block in the binding" |
| "and `record_outcome` keeps them when it rewrites the outcome," | B | E, LLR-359: "and rewriting the binding as recorded or failed preserves them" |
| "so a held CLARITY act is bound to the text judged." | C | leaves the body; rationale; that a held re-acceptance needs the bound identity is LLR-359's |
| "A composed brief of any kind whose text reads as identity lines other than exactly the ones its composer wrote, as one block of distinct rows (a line of that shape in a shown cell, a later section or a template; a composer's line its template moved off the start of a line)," | B | E, LLR-359: "A composed brief of any kind whose text reads as identity lines other than exactly the ones its composer wrote, as one block naming each row once, is refused at composition" |
| "or whose identity block ends its text," | B | E, LLR-359: "A brief whose identity block ends its text is refused too" |
| "is refused, naming each such line's row and where it sits;" | B | E, LLR-359: "naming the row each differing line names and where it sits" |
| "and `bind_pending` raises ValueError for a prompt whose identity lines are not one block of distinct rows, or that carries any while requesting no amendment," | B | E, LLR-359: "it refuses, naming each line and writing no binding, a brief carrying a line of that shape outside one block of distinct rows, or any such line when it requests no amendment" |
| "so text added to a composed brief after its composition can neither add an identity nor replace one." | B | E, LLR-359: "so text added to a composed brief after its composition can neither add an identity nor replace one" |
| "The dispute brief names the findings file it was composed over on its `FINDINGS-FILE:` line (IF-290);" | B | M, LLR-310: "A dispute binding also records the findings file its composed brief names" |
| "`bind_pending` records that path in the binding" | B | M, LLR-310: "It is written by the one writer in the same call as the requested ids, on either route" |
| "and `record_outcome` keeps it the same way." | B | M, LLR-310: "The outcome rewrite carries it unchanged, as it carries the identity cell" |

#### IF-287 (call, CMP-008; LLR-310) in `project-trajectory/scripts/kitlib/sitting.py`

Old body:

    a combined sitting's grammar. `SITTING` is the brief class and
    `KINDS` the kinds it composes, in section order; `scopes(tokens)` returns
    `({kind: [ids]}, [malformed tokens])` for `<kind>:<id>` tokens;
    `sections(text)` returns `[(kind, section text)]` in file order for a
    verdict's `## <kind>` headings, `[]` for a single-kind verdict;
    `claim_scope(meta)` is the ONE reader of a claimed row's brief and scope,
    `(brief, {kind: [ids]}, [malformed tokens])`, normalized by
    `declared_brief`/`scope_tokens` exactly as the adjudication route reads
    them; `brief_scope(meta, kind)` is its ids for one kind, `bounds_acts(meta)`
    whether the row bounds its lane's acts, and `malformed_refusal(metas)` the
    merge's refusal of a malformed combined scope; `own_section(text,
    kind, keyword)` is one kind's own part of a verdict, or None when that is
    ambiguous; `GRAMMAR` holds the machine line of each kind it composes
    and its own `SITTING:` line; `parse(text, brief, kinds)` is the ONE
    parser of a verdict file into `{kind: (label, fields)}` (exactly one
    complete machine line per kind; a combined sitting judged against its
    requested kinds), which the coordinator's verdict check and the Done-when
    holds both consume; `requested_path`/`render_requested`/`read_requested`
    are the binding of a sitting's requested kinds beside its verdict;
    `write_binding` is its one writer and `recorded`/`recorded_at` the one
    reader every consumer of a verdict goes through (round 11). A binding may
    also carry the identity cell, `rows = <ID>=sha256:<16 lowercase hex>`
    joined by `;`, naming each row its brief showed with the digest of that
    row's accepted text: `render_requested(..., identities)` and
    `write_binding(..., identities)` write it only when identities are given,
    `read_requested` ignores it, `read_identities(text)` returns
    `({id: digest}, None)`, or `(None, reason)` for no cell, a malformed
    token or a repeated id, and `recorded_identities(root, rev, verdict)` is
    the one reader of a RECORDED verdict's bound identities, `(None,
    reason)` for a verdict `recorded_at` does not read as recorded. A dispute
    binding may also carry the findings-file record cell, `findings_file =
    <repo-relative path>`, naming the findings file its brief was composed
    over: `render_requested(..., findings_file)` and `write_binding(...,
    findings_file)` write it only when a path is given, `read_requested`
    ignores it, and `read_findings_file(text)` returns the path, or None for
    no cell or an empty one; `judged_rows(parsed)` is the ONE reader of the
    rows a recorded verdict authorizes an act on - an ACCEPT row, a CLARITY
    row, and a MEANING row only with its bless mark - which the merge's
    backing checks and the act assembler both read. `review_line(text)`
    is the ONE reader of a review round's `VERDICT:` line, which the attended
    filing boundary and the merge gate's round reader both consume. Pure
    functions over text, except `write_binding` (one file) and `recorded_at`
    (git reads).

New form (the generated cell, joined): request: a combined row's scope tokens; a verdict's text; a claimed row's front matter, with a kind or without one; the claimed rows' front matter; a verdict's text, a kind and that kind's machine keyword; a verdict's text, its brief class and its requested kinds; a verdict path; a verdict path, a brief class, its kinds, an outcome, whether the binding is to be created and, optionally, the judged rows' identities and a dispute's findings file; a binding's text; a verdict and its binding, as texts or read at a commit or the index; a recorded verdict's parts; or a review round's text; answer: the combined brief class, the kinds it composes in section order, and each kind's machine line with the sitting line; the scope's row ids by kind and its malformed tokens; the verdict's kind sections in file order, none for a single-kind verdict; the row's brief, its row ids by kind and its malformed tokens, read as the adjudication route reads them, or its ids for that kind or none, and whether it bounds its lane's acts; the merge's refusal of a malformed combined scope, or none; that kind's own part of the verdict, or none when that is ambiguous; each judged kind's label and fields, or a refusal; the binding's path beside the verdict; the binding written, its brief class, kinds and outcome, then, when given, its findings file and its identity cell naming each judged row's id with its digest, sha256 and 16 lowercase hex digits, the entries semicolon-joined, refused as the file system refuses the write, a binding that exists among them when it is to be created; the binding's brief class, kinds and outcome, pending when it records none, or none when the text is no binding, its judged rows' digests or a refusal for no identity cell, more than one, a malformed entry or a repeated row, and its findings file, or none for no record or an empty one; each part of a verdict whose binding records it recorded and that parses against that binding, with its label, fields, text and row rulings, or none, and the identities such a verdict's binding records, or a refusal; each kind and row an accepting, clarity or blessed meaning ruling authorizes an act on; or the round's verdict label and finding count, or a refusal

| Clause | Class | Disposition |
|---|---|---|
| "a combined sitting's grammar." | C | leaves the body; what the seam is |
| "`SITTING` is the brief class and `KINDS` the kinds it composes, in section order;" | F | stays: the form; the names leave as docstring prose (S); the answer stays |
| "`scopes(tokens)` returns `({kind: [ids]}, [malformed tokens])` for `<kind>:<id>` tokens;" | F | stays: the form; the call's name leaves as docstring prose (S) |
| "`sections(text)` returns `[(kind, section text)]` in file order for a verdict's `## <kind>` headings, `[]` for a single-kind verdict;" | F | stays: the form; the call's name leaves as docstring prose (S) |
| "`claim_scope(meta)` is the ONE reader of a claimed row's brief and scope," | B | M, LLR-310: "Ordinary and mixed lanes consume the same claimed-row reader at the merge" |
| "`(brief, {kind: [ids]}, [malformed tokens])`," | F | stays: the form |
| "normalized by `declared_brief`/`scope_tokens` exactly as the adjudication route reads them;" | B | M, LLR-310: "and the route’s normalized brief cannot give one consumer authority another does not see" |
| "`brief_scope(meta, kind)` is its ids for one kind," | F | stays: the form; the call's name leaves as docstring prose (S) |
| "`bounds_acts(meta)` whether the row bounds its lane's acts," | F | stays: the form; the call's name leaves as docstring prose (S) |
| "and `malformed_refusal(metas)` the merge's refusal of a malformed combined scope;" | B | M, LLR-310: "A combined class accepts only amendment:<id>, first-acceptance:<id> and done-when:<id> Adjudicates tokens" |
| "`own_section(text, kind, keyword)` is one kind's own part of a verdict, or None when that is ambiguous;" | F | stays: the form; the call's name leaves as docstring prose (S) |
| "`GRAMMAR` holds the machine line of each kind it composes and its own `SITTING:` line;" | F | stays: the form; the constant's name leaves as docstring prose (S) |
| "`parse(text, brief, kinds)` is the ONE parser of a verdict file into `{kind: (label, fields)}`" | B | M, LLR-310: "One parser reads machine lines one physical line at a time" |
| "(exactly one complete machine line per kind;" | B | M, LLR-310: "and has across the whole file exactly one complete line per bound kind and one SITTING line, and no line for another kind; a single-kind verdict has no kind-form section and exactly one complete line for its kind" |
| "a combined sitting judged against its requested kinds)," | B | M, LLR-310: "A combined sitting names exactly the kinds bound at reservation in the requested-kinds binding beside its verdict" |
| "which the coordinator's verdict check and the Done-when holds both consume;" | C | leaves the body; who calls it (the requestors) |
| "`requested_path`/`render_requested`/`read_requested` are the binding of a sitting's requested kinds beside its verdict;" | B | M, LLR-310: "the requested-kinds binding beside its verdict" |
| "`write_binding` is its one writer" | B | M, LLR-310: "the binding writer is its one writer" |
| "and `recorded`/`recorded_at` the one reader every consumer of a verdict goes through" | B | M, LLR-310: "later consumers use the recorded-verdict reader, which returns only an accepted, bound, valid verdict and each part's row rulings" |
| "(round 11)." | C | leaves the body; history |
| "A binding may also carry the identity cell, `rows = <ID>=sha256:<16 lowercase hex>` joined by `;`," | F | stays: the form; the binding's identity cell, stated in the form's answer |
| "naming each row its brief showed with the digest of that row's accepted text:" | B | E, LLR-359: "Reservation writes the identities of that one block in the binding" |
| "`render_requested(..., identities)` and `write_binding(..., identities)` write it only when identities are given," | F | stays: the form; the binding written carries the cell when given; the names leave (S) |
| "`read_requested` ignores it," | F | stays: the form; the reader's answer is the brief class, kinds and outcome alone |
| "`read_identities(text)` returns `({id: digest}, None)`, or `(None, reason)` for no cell, a malformed token or a repeated id," | F | stays: the form; the answer and its refusals; the form adds the code's fourth, more than one identity cell |
| "and `recorded_identities(root, rev, verdict)` is the one reader of a RECORDED verdict's bound identities," | B | E, LLR-359: "A held CLARITY re-acceptance is actable only when the accepted binding's identity equals the committed row's digest" |
| "`(None, reason)` for a verdict `recorded_at` does not read as recorded." | F | stays: the form; the answer's refusal |
| "A dispute binding may also carry the findings-file record cell, `findings_file = <repo-relative path>`, naming the findings file its brief was composed over:" | B | M, LLR-310: "A dispute binding also records the findings file its composed brief names" |
| "`render_requested(..., findings_file)` and `write_binding(..., findings_file)` write it only when a path is given," | B | M, LLR-310: "A brief that names none binds none" |
| "`read_requested` ignores it," | F | stays: the form; the reader's answer is the brief class, kinds and outcome alone |
| "and `read_findings_file(text)` returns the path, or None for no cell or an empty one;" | B | M, LLR-310: "which every reader reads as absent" |
| "`judged_rows(parsed)` is the ONE reader of the rows a recorded verdict authorizes an act on" | B | M, LLR-310: "One reader of the rows a recorded verdict authorizes, a MEANING row only when so marked, serves both the merge and the act assembler" |
| "- an ACCEPT row, a CLARITY row, and a MEANING row only with its bless mark -" | B | M, LLR-310: "Every row an adjudication merge act flips needs an ACCEPT ruling in an accepted first-acceptance part, and every row it re-accepts needs a CLARITY ruling, or a MEANING ruling carrying the bless mark" |
| "which the merge's backing checks and the act assembler both read." | B | M, LLR-310: "serves both the merge and the act assembler" |
| "`review_line(text)` is the ONE reader of a review round's `VERDICT:` line," | B | M, LLR-310: "The same grammar's review-line reader is the one reader of a review VERDICT line" |
| "which the attended filing boundary and the merge gate's round reader both consume." | B | M, LLR-310: "the filing boundary refuses every other form and the merge reader treats it as no verdict" |
| "Pure functions over text, except `write_binding` (one file) and `recorded_at` (git reads)." | B | dropped as false of the code: the exceptions are not the only ones: the reader of a recorded verdict's bound identities reads its verdict and binding from git as the recorded reader does, and the module's branch-verdict listing and its two merge refusals read git too; the rest are functions over text |

#### IF-296 (call, CMP-008; LLR-338) in `project-trajectory/scripts/adjudicate_act.py`

Old body:

    the act assembler's call surface, which the coordinator's
    entry point consumes.
    `owed_acts(root, verdict, rev="HEAD")` returns `(acts, None)`, where
    `acts` is `{"amendment": {"reaccepts": [ids], "verdict": bool},
    "first-acceptance": {"accepts": {registry: [ids]}}}` in that order, each
    part present only when something is owed there, the amendment part also
    carrying `"retires": [ids]`, the re-accepted ids absent from the committed
    registries, only when one is owed, and the first-acceptance part
    `"waiting": {id: [(parent, status)]}`, the owed flips that wait on an
    unaccepted parent (never in `accepts`, which is empty only when every
    flip waits beside an owed amendment), only when one waits, or
    `(None, reason)` for
    a verdict that is not committed at `rev`, has no binding there, records
    a pending or failed outcome, is not valid against its binding, is of a
    class that owes no act, owes no act, owes no act that can be taken
    because every flip it still owes waits (each named with its parents),
    or judged a row whose committed
    state is inconsistent (named), a parent-first registry that cannot be
    read or does not parse at `rev` (named) while a flip is owed,
    or a held CLARITY row whose accepted text
    differs from the identity the verdict's binding records for it - the
    binding has no identity cell, a malformed one, does not name the row, or
    names another digest (the row, the bound digest and the committed digest
    named); `act_values(root, verdict, wi,
    rev="HEAD")` is the act brief's slot values from it, and
    `compose_act(root, verdict, wi, prompt_templates=None)` the act brief
    filled from them at HEAD, an operator override under `ADJUDICATE-ACT`
    winning, or `(None, reason)`; `left_owed(root, verdict, rev="HEAD")` is
    None when `rev` carries every act the verdict authorizes in full, else
    the acts still owed there, each waiting flip marked `waiting on` its
    parents, or the derivation's refusal, and
    `bound_brief(root, verdict, rev="HEAD")` the brief class a recorded,
    actable verdict's binding records, or None. Reads git, the shipped
    template and the repository's scripts layout (`agent_brief.scripts_dir`)
    only; writes nothing.

New form (the generated cell, joined): request: a repository root, a verdict path and a commit, the head by default, and, for the act brief and its slot values, the work item its commit trailer names; answer: the acts the verdict authorizes that the commit does not carry in full, an amendment part, its rows to re-accept, the retirements among them and whether the act names the verdict, before a first-acceptance part, its rows to flip by registry and the owed flips that wait on an unaccepted parent, each with its parents and their status, each part present only when something is owed there; or the act brief's slot values; or the act brief filled from them at the head; each of these, or a refusal naming why; or none when the commit carries every authorized act in full, else the acts still owed there, each waiting flip marked with its parents, or the derivation's refusal; or the brief class a recorded, actable verdict's binding records, or none

| Clause | Class | Disposition |
|---|---|---|
| "the act assembler's call surface, which the coordinator's entry point consumes." | C | leaves the body; what the seam is, and who consumes it |
| "`owed_acts(root, verdict, rev="HEAD")`" | S | a binding name: docstring prose outside the body; the call; kept as docstring prose |
| "returns `(acts, None)`, where `acts` is `{"amendment": {"reaccepts": [ids], "verdict": bool}, "first-acceptance": {"accepts": {registry: [ids]}}}`" | F | stays: the form; the answer, in words; the mapping's literal shape is kept as docstring prose |
| "in that order," | B | M, LLR-338: "The derived acts list amendment before first acceptance" |
| "each part present only when something is owed there," | F | stays: the form |
| "the amendment part also carrying `"retires": [ids]`," | F | stays: the form |
| "the re-accepted ids absent from the committed registries," | B | M, LLR-338: "A re-accept of a row absent from the committed registries is a retirement" |
| "only when one is owed," | B | M, LLR-338: "it is owed while its recorded copy holds the row and taken once the copy does not" |
| "and the first-acceptance part `"waiting": {id: [(parent, status)]}`," | F | stays: the form |
| "the owed flips that wait on an unaccepted parent" | B | M, LLR-338: "A waiting flip stays owed: the brief does not list it for flipping and names it with each parent it waits on and that parent's status" |
| "(never in `accepts`," | B | M, LLR-338: "the brief does not list it for flipping" |
| "which is empty only when every flip waits beside an owed amendment)," | B | M, LLR-338: "A verdict whose every remaining act is a waiting flip refuses the whole derivation, naming each waiting row and its parents" |
| "only when one waits," | F | stays: the form |
| "or `(None, reason)` for" | F | stays: the form; the refusal, part of the answer |
| "a verdict that is not committed at `rev`, has no binding there, records a pending or failed outcome, is not valid against its binding," | B | M, LLR-338: "An uncommitted, unbound, non-accepted or invalid verdict" |
| "is of a class that owes no act," | B | M, LLR-338: "a class deriving no act" |
| "owes no act," | B | M, LLR-338: "a verdict with no remaining authorized act" |
| "owes no act that can be taken because every flip it still owes waits (each named with its parents)," | B | M, LLR-338: "A verdict whose every remaining act is a waiting flip refuses the whole derivation, naming each waiting row and its parents" |
| "or judged a row whose committed state is inconsistent (named)," | B | M, LLR-338: "any unrecognized state or unmatched tier refuses the whole derivation naming the row" |
| "a parent-first registry that cannot be read or does not parse at `rev` (named) while a flip is owed," | B | M, LLR-338: "and a registry among them that cannot be read or does not parse refuses the whole derivation naming it" |
| "or a held CLARITY row whose accepted text differs from the identity the verdict's binding records for it - the binding has no identity cell, a malformed one, does not name the row, or names another digest (the row, the bound digest and the committed digest named);" | B | E, LLR-359: "A held CLARITY re-acceptance is actable only when the accepted binding's identity equals the committed row's digest, and an absent, malformed or unequal identity yields a refusal before launch naming the row, an unequal one naming both digests" |
| "`act_values(root, verdict, wi, rev="HEAD")` is the act brief's slot values from it," | F | stays: the form; the call's name leaves as docstring prose (S) |
| "and `compose_act(root, verdict, wi, prompt_templates=None)` the act brief filled from them at HEAD," | F | stays: the form; the call's name leaves as docstring prose (S) |
| "an operator override under `ADJUDICATE-ACT` winning," | B | D7 proposed (docstring prose outside the body, pending the coordinator): no consumer relies on it and no test drives it: the one caller, the coordinator's act turn, composes with no override, so the parameter is never passed; stating it would amend LLR-338 (a 2,623-character row, every clause then read whole) for a path nothing reaches |
| "or `(None, reason)`;" | F | stays: the form |
| "`left_owed(root, verdict, rev="HEAD")` is None when `rev` carries every act the verdict authorizes in full, else the acts still owed there, each waiting flip marked `waiting on` its parents, or the derivation's refusal," | B | M, LLR-338: "At a revision, the later-act derivation reports the acts a verdict still owes, marking each waiting flip with each parent it waits on, or its refusal, and reports no outstanding act only when every authorized act is taken" |
| "and `bound_brief(root, verdict, rev="HEAD")` the brief class a recorded, actable verdict's binding records, or None." | B | M, LLR-338: "It identifies the retained class from an accepted actable verdict binding" |
| "Reads git, the shipped template and the repository's scripts layout (`agent_brief.scripts_dir`) only;" | B | dropped as false of the code: not only those: for an absolute verdict path the derivation resolves that path and the root on the file system to make the path repository-relative (a path outside the root is refused); the docstring prose now lists what it reads, adding no promise |
| "writes nothing." | B | D7 proposed (docstring prose outside the body, pending the coordinator): "writes nothing" where nothing could be written, the kind slice 2's IF-017 and slice 3's IF-091 were granted; checked true of the five calls and everything they call: the committed rows and recorded copies, the dial, the verdict and its binding, the parent-first registries and the acceptance record's presence are read through git show and cat-file, the act template through the prompt loader's read, and the scripts layout by one existence check; no write, rename, directory creation, removal or writing git command is on any path |

### 6.2 Group 5's rows and cases

**LLR-306** (CLARITY; detail 2,987 to 3,655 characters: over 2,000). Gains four
clauses and loses one. Gains: what a claimed lane worktree is, a linked
worktree whose branch holds a claim, never the primary checkout (IF-283); that
an unusable route is one the agent registry does not hold or the enable list
does not name (IF-283); that the act turn writes no binding (IF-283; SR-231's
criteria and TC-321 already said so); and one sentence on the sign-in reading
(IF-283, IF-285): it names the entry's account, the account's kind and its
status, never a token or its path; a token account's reading names the
variable locating its token file; a login account reading missing names the
command that provisions it; an unqualified entry reads ambient and an entry
that does not resolve reads unknown, naming why; the retained reading reads off
and probes nothing while retention is off; and the reading creates no account
home and launches no model session. Cut as CLARITY: "its exclusive binding is
made through the shared request binder" (how the code is arranged; the binding
having one writer is LLR-310's). Every other clause stands. Clause to test
(TC-321 and TC-365; neither module is module-tagged, so each node is tagged
`Implements: TC-321` or `TC-365` or named in the case's evidence; new tests
marked):

| Clause | Test |
|---|---|
| runs only from a claimed lane worktree, a linked worktree whose branch holds a claim, never the primary checkout (new), else refuses before launch | `tests/test_coordinator_adjudicate.py::test_a_primary_checkout_root_is_refused_before_launch`; `tests/test_coordinator_adjudicate.py::test_a_worktree_whose_branch_holds_no_claim_is_refused`; `tests/test_coordinator_adjudicate.py::test_a_root_outside_any_repository_is_refused`; the act turn's: `tests/test_coordinator_act.py::test_the_act_command_refuses_each_trust_input_before_launch` |
| refuses an unusable route, one the registry does not hold or the enable list does not name (new) | `tests/test_coordinator_adjudicate.py::test_an_unknown_route_or_one_off_the_enable_list_is_refused`; `tests/test_coordinator_adjudicate.py::test_the_adjudicator_resolves_its_enabled_entry` |
| an invalid account, a registry error | `tests/test_accounts.py::test_the_adjudicator_refuses_a_registry_error_an_undeclared_account_or_an_unreadable_list` |
| an unreadable or undecodable brief | `tests/test_coordinator_adjudicate.py::test_an_undecodable_brief_is_refused_with_the_usage_exit` |
| its sign-in reading identifies the adjudicator entry's account | `tests/test_run_devsetup.py::test_the_sign_in_is_reported_signed_in_missing_or_off` (the reading taken with no entry named names account ADJUDICATOR) |
| creates the missing parents, then the path, empty and exclusively | `tests/test_coordinator_adjudicate.py::test_a_verdict_path_under_a_missing_directory_is_reserved_and_launches`; `tests/test_coordinator_adjudicate.py::test_two_calls_naming_one_verdict_path_never_share_its_verdict` |
| creates its requested-kinds binding beside it exclusively | `tests/test_done_when_blessing.py::test_the_entry_point_binds_the_requested_kinds_beside_the_verdict` |
| an existing or concurrently reserved path or binding, or one whose parent cannot be created, refuses | `tests/test_coordinator_adjudicate.py::test_a_failed_call_reusing_a_verdict_path_does_not_return_success` (exists); `tests/test_coordinator_adjudicate.py::test_two_calls_naming_one_verdict_path_never_share_its_verdict` (reserved); `tests/test_coordinator_adjudicate.py::test_a_verdict_path_that_cannot_be_reserved_is_refused` (parent); `tests/test_done_when_blessing.py::test_a_refused_reservation_leaves_a_binding_it_does_not_own` (binding) |
| a pre-launch refusal removes only the reservation and binding this call created, leaving any directory it created | `tests/test_coordinator_adjudicate.py::test_a_call_refused_before_launch_releases_its_reservation`; `tests/test_done_when_blessing.py::test_a_refused_reservation_leaves_a_binding_it_does_not_own`; `tests/test_blackout_window.py::test_the_coordinators_adjudication_reports_a_refusal` |
| composes the shared request, plans the keep, launches and records an adjudication call with coordinator attribution | `tests/test_coordinator_adjudicate.py::test_the_coordinator_route_writes_one_session_log_per_call`; `tests/test_coordinator_adjudicate.py::test_a_second_coordinator_adjudication_resumes_the_first` |
| validates the verdict and records accepted only when the validation and a successful call (exit 0, in deadline, no reported error result) both hold, otherwise failed | `tests/test_coordinator_adjudicate.py::test_a_missing_or_invalid_verdict_is_recorded_failed_and_a_valid_one_recorded` (new: no test of this case asserted the binding's outcome for an invalid verdict); `tests/test_done_when_blessing.py::test_a_call_reporting_an_error_is_failed_on_both_routes` |
| commits that binding in its own telemetry commit | `tests/test_done_when_blessing.py::test_the_entry_point_commits_its_recorded_binding_in_its_own_telemetry_commit` |
| prints the call's retention, a fresh session, a minted one or one resumed, and the call's exit | `tests/test_coordinator_adjudicate.py::test_the_judging_turn_names_a_fresh_or_a_resumed_keep` (new: the judging turn's fresh and resumed lines were driven by no test); `tests/test_coordinator_adjudicate.py::test_the_adjudicate_reading_names_the_keep_the_exit_and_the_verdict` (minted, exit) |
| for a successful call the verdict and its validity, or that it wrote none; for a failed call that its verdict is not read | `tests/test_coordinator_adjudicate.py::test_the_adjudicate_reading_names_the_keep_the_exit_and_the_verdict` |
| a non-zero exit, timeout or reported error result returns the failed-call outcome without reading the verdict | `tests/test_coordinator_adjudicate.py::test_a_nonzero_exit_or_a_timeout_fails_whatever_file_exists`; `tests/test_done_when_blessing.py::test_a_call_reporting_an_error_is_failed_on_both_routes` |
| after a successful call, an empty reservation is a missing verdict recorded failed | `tests/test_coordinator_adjudicate.py::test_a_missing_or_invalid_verdict_is_recorded_failed_and_a_valid_one_recorded` (new); `tests/test_coordinator_adjudicate.py::test_the_adjudicate_reading_names_the_keep_the_exit_and_the_verdict` (its exit and line) |
| a launched call leaves its verdict file, empty or written | `tests/test_coordinator_adjudicate.py::test_two_calls_naming_one_verdict_path_never_share_its_verdict` (empty); `tests/test_coordinator_adjudicate.py::test_a_failed_call_leaves_its_written_verdict_for_inspection` (new: no test asserted the written half) |
| the act turn runs under the resolved entry's declared account, the judging turn's, so a retained act continues that session | `tests/test_coordinator_act.py::test_an_act_turn_on_the_default_entry_launches_under_its_accounts_environment`; `tests/test_coordinator_act.py::test_an_act_turn_resumes_the_session_its_sitting_keyed_under_the_entrys_account` |
| the default route is declared by IF-283, every command outcome by IF-283 and IF-284 | `tests/test_coordinator_adjudicate.py::test_the_shipped_entry_point_defaults_to_the_strong_anthropic_route`; the outcomes by the exit tests in this table |
| the command exposes a sign-in reading | `tests/test_accounts.py::test_the_signin_probe_reads_a_token_account_from_its_file_only` |
| the reading names the entry's account, its kind and status, never a token or its path (new) | `tests/test_accounts.py::test_the_signin_probe_reads_a_token_account_from_its_file_only`; `tests/test_accounts.py::test_the_signin_probe_reads_a_login_account_from_its_own_home` |
| a token account's reading names the variable locating its token file (new) | `tests/test_accounts.py::test_the_signin_probe_reads_a_token_account_from_its_file_only` |
| a login account reading missing names its provisioning command (new) | `tests/test_accounts.py::test_the_signin_probe_reads_a_login_account_from_its_own_home` |
| an unqualified entry reads ambient; an entry that does not resolve reads unknown, naming why (new) | `tests/test_accounts.py::test_the_signin_probe_names_an_ambient_or_unresolved_entry` |
| the retained reading reads off and probes nothing while retention is off (new) | `tests/test_blackout_window.py::test_the_sign_in_reading_is_off_while_retention_is_off` (gains TC-365's tag; it was TC-344's alone) |
| the reading creates no account home and launches no model session (new) | `tests/test_accounts.py::test_the_sign_in_reading_creates_no_home_and_launches_no_session` (new) |
| the act turn derives a complete later-turn brief from the verdict and binding committed at the head | `tests/test_coordinator_act.py::test_a_retained_and_a_fresh_act_turn_take_the_same_act_from_one_verdict`; `tests/test_coordinator_act.py::test_an_act_interrupted_between_flip_and_snapshot_is_refused_dirty_then_rerun_in_full` |
| plans retention by that verdict class | `tests/test_coordinator_act.py::test_a_retained_and_a_fresh_act_turn_take_the_same_act_from_one_verdict`; `tests/test_coordinator_act.py::test_an_act_turn_resumes_the_session_its_sitting_keyed_under_the_entrys_account` |
| launches and logs the call without reserving a verdict, writing a binding (new) or recording an outcome | `tests/test_coordinator_act.py::test_the_act_turn_writes_no_binding_and_reserves_no_path` |
| refuses before launch for a lane, route, uncommitted change or act-derivation refusal, naming the input | `tests/test_coordinator_act.py::test_the_act_command_refuses_each_trust_input_before_launch` |
| prints its retention and exit, then the acts still owed and the review records changed, or that the act is complete | `tests/test_coordinator_act.py::test_a_retained_and_a_fresh_act_turn_take_the_same_act_from_one_verdict` (keep, exit, complete); `tests/test_coordinator_act.py::test_the_act_turn_reports_success_only_when_no_listed_act_is_left` (owed); `tests/test_coordinator_act.py::test_an_act_turn_that_writes_under_docs_reviews_does_not_succeed` (written) |
| succeeds only when a successful call leaves no authorized act owed and no changed verdict record, otherwise fails | the same three; `tests/test_coordinator_act.py::test_a_combined_act_commits_its_amendment_act_before_its_first_acceptance_act` |
| a sign-in refusal reports its distinct result | `tests/test_coordinator_act.py::test_a_retained_act_turn_whose_account_is_not_signed_in_is_refused_apart` |
| under the loop marker every launched prompt ends with loop provenance, after its binding is read | `tests/test_coordinator_act.py::test_under_the_loop_marker_every_launched_prompt_ends_with_the_loop_session_line`; `tests/test_coordinator_act.py::test_without_the_marker_no_prompt_carries_the_line` |
| the reservation, validation and deadline conditions are the judging turn's; the act turn's are its completion conditions | `tests/test_coordinator_act.py::test_the_act_turn_writes_no_binding_and_reserves_no_path`; `tests/test_coordinator_act.py::test_the_act_turn_reports_success_only_when_no_listed_act_is_left` |

**Cases amended** (text only, each `Accepted`). **TC-321**'s method listed
seventeen test names and a test-file name and spoke of IF-283 and IF-284; it is
rewritten in contract voice (method 2,436 to 1,994 characters; expected 1,330 to
2,990: over 2,000). It now states each LLR-306 clause its tests drive: what a
claimed lane worktree is, the route the registry does not hold or the enable
list does not name, the concurrent reservation, the parent that cannot be
created and the binding another call wrote, the release on a sign-in or a
blackout refusal, the fresh, minted and resumed keep lines of the judging
turn, the binding recorded or failed by the call's success and the verdict's
validity, the verdict file left written or empty, an entry's own enable-list
line as its consent, the act turn's completion report, and the loop marker
over each brief class and the act brief. Nothing it stated is dropped.
**TC-365** (method 227 to 537, expected 71 to 563) gains the sign-in readings
and states the new clause: the reading names the account, its kind and status,
never the token or its path; the token variable; the provisioning command; the
ambient and the unresolved entry; the retained reading off; no home created and
no session launched. No case states a clause another row owns.

The constraining rows this group does **not** amend (every clause of their
bodies M, E, F, S, C, X or D7, or A in another row): **LLR-310** (IF-115,
IF-287; 3,770 characters) and **LLR-338** (IF-296; 2,623).

### 6.3 Group 5's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the judging turn reports a fresh session as minting | `test_the_judging_turn_names_a_fresh_or_a_resumed_keep` | `AssertionError: assert 'keep: none (the dial does not retain this call); a fresh session' in ['keep: minting a retained session', 'adjudicate: exit 0'` | 1 failed in 1.57s |
| the judging turn reports a resumed session as minting | `test_the_judging_turn_names_a_fresh_or_a_resumed_keep` | `AssertionError: ['keep: minting f39c0b76-53f8-4010-bed6-51dec7f9798e (generation 1)', 'adjudicate: exit 0', '--- verdict D:\\rt1025\\b...s_a_0\\kept\\` | 1 failed in 3.23s |
| a failed call removes the verdict it wrote | `test_a_failed_call_leaves_its_written_verdict_for_inspection` | `FileNotFoundError: [Errno 2] No such file or directory: 'D:\\rt1025\\bt\\brk2\\test_a_failed_call_leaves_its_0\\lane\\verdict-1.md'` | 1 failed in 1.50s |
| every outcome is recorded, valid verdict or not | `test_a_missing_or_invalid_verdict_is_recorded_failed_and_a_valid_one_recorded` | `AssertionError: assert ['recorded', ...', 'recorded'] == ['failed', 'f...', 'recorded']` | 1 failed in 2.61s |
| the sign-in reading launches a session | `test_the_sign_in_reading_creates_no_home_and_launches_no_session` | `AssertionError: the sign-in reading launched a session` | 1 failed in 0.64s |
| the sign-in reading creates the account's home | `test_the_sign_in_reading_creates_no_home_and_launches_no_session` | `AssertionError: TOK` | 1 failed in 0.33s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 5 commit" -->

### 6.4 Group 5's items for the coordinator

- **D7 proposed** (kept as docstring prose outside the body, worded "pending
  the coordinator's ruling"):
  - IF-296, "an operator override under `ADJUDICATE-ACT` winning": no consumer
    relies on it and no test drives it. The one caller, the coordinator's act
    turn, composes the act brief with no override, so the parameter is never
    passed. Stating it would amend LLR-338 (2,623 characters, every clause then
    read whole) for a path nothing reaches.
  - IF-296, "writes nothing.": "writes nothing" where nothing could be written
    (slice 2's IF-017 and slice 3's IF-091 kinds). Checked true of the five
    calls and everything they call: the committed rows and recorded copies
    (`acceptance_record.rows_at` through `_tier_reads`, `git show`), the dial
    (`kauthority.dial_at`, `git show`), the verdict and its binding
    (`ksitting.recorded_at`, `recorded_identities`, `git show`), the
    parent-first registries (`landing_rules.parent_first_tiers`, `git show`),
    the acceptance record's presence (`git cat-file -t`), the act template
    (`prompts.load`, a read) and the scripts layout (`agent_brief.scripts_dir`,
    one `is_file`). No write, rename, directory creation, removal or writing
    git command is on any path.
- **X (false of the code, dropped)**:
  - IF-285, "`signin` prints one line": the command prints the status line and
    then, for a token account, a line naming the variable that locates its
    token file; for a login account reading missing, a line naming its
    provisioning command; for an unverified login, a line saying it is printed,
    not refused. The form states each line.
  - IF-287, "Pure functions over text, except `write_binding` (one file) and
    `recorded_at` (git reads).": the exceptions are not the only ones.
    `recorded_identities` reads its verdict and binding from git as
    `recorded_at` does, and `branch_verdicts`, `unrecorded_refusal` and
    `uncovered_refusal` read git too. The rest are functions over text (each
    helper checked: `adjudicates_tokens`, `blessed_rows`, `row_rulings`).
  - IF-296, "Reads git, the shipped template and the repository's scripts
    layout (`agent_brief.scripts_dir`) only;": for an absolute verdict path,
    the derivation resolves that path and the root on the file system
    (`Path.resolve`, which reads links) to make it repository-relative. The
    module's docstring prose now says what it reads, adding no promise.
- **CLARITY cut made**: LLR-306, "its exclusive binding is made through the
  shared request binder" (how the code is arranged; that the binding has one
  writer is LLR-310's).
- **Obligations brought back**: none.
- **SR check (the eighteenth sitting's lesson)**: LLR-306's parents are
  SR-227, SR-231 and SR-209. The lane clause is SR-231's own criterion ("from
  the primary checkout, an unclaimed worktree or outside a repository refuses
  before launch"). The act turn's "writes no binding" is SR-231's ("writes no
  binding or outcome"). The sign-in reading narrows nothing (a reading, not a
  refusal). One for the coordinator: **the route clause** spells out the row's
  existing refusal of "an unusable route" (an entry the registry does not hold
  or the enable list does not name). Neither SR-231 nor SR-227 states a route
  condition, and nor did they for the existing refusal. If the coordinator
  wants the parent to carry it, a proposal for SR-231's requirement: "...
  shall, regardless of the declared adjudicator retention dial, run only from
  a claimed lane worktree on an entry the agent registry resolves and the
  enable list names, and read success only from ...". It is not in
  `amend_g4.py`.
- **E rows quoted, not touched**: LLR-167 (IF-115's brief choice, all-or-nothing,
  hold, identity lines; it names code: `Brief`, `Adjudicates`), LLR-270
  (IF-283's retention coverage; 13,988 characters), LLR-305 (the request's
  parts, the token and login probes, the token refusal), LLR-317 (IF-284's
  blackout refusal; it names code: `BlackoutRefused`, `through_blackout`),
  LLR-336 (the account's CLI, environment conflicts, the unverified login
  printout), LLR-338 (IF-284's and IF-285's act-derivation refusals), LLR-359
  (IF-115's, IF-284's, IF-287's and IF-296's identity clauses), LLR-310 (the
  grammar a verdict is judged under, for IF-285 and IF-321), and SR-227 (the
  login-home sign-in refusal behind IF-284's exit 7; LLR-305 states only the
  token half).
- **Found, not fixed**:
  - LLR-305 states the token account's sign-in refusal but not the login
    account's (a dedicated home absent or not reading signed in); SR-227 states
    it and TC-324's tests drive it.
  - The act brief's override is never passed (D7 above), yet LLR-305 has the
    retained session's governing identity cover "the act brief, by its wired
    override text when present". An override wired into the loop's prompt map
    drains the session though the coordinator's act turn never composes with
    it.
  - The IF-285 and IF-283 forms keep the literal line and argument tokens the
    command prints and takes, `token_file_variable` among them (a stdout
    line's literal text, not a symbol named as code).
- **Pins**: none in the scripts. No test pins these docstrings' prose or line
  numbers (`tests/test_generated_newlines.py` pins one site, in the open-items
  generator; `tests/test_stack_profile.py` pins the stack profile's headers),
  and the coordinator's `--help` is a fixed description, not its docstring.
  `tests/test_frame_context.py` names IF-283, IF-284, IF-285 and IF-321 by id
  for their frame crossings, which read no data cell. No test copies the live
  interface registry and edits one of these seven cells. The size ratchet
  counts no docstring lines. No twin copy: the four modules are shipped
  scripts with no template.
- **Test placement**: the three new judging-turn tests go in
  `tests/test_coordinator_adjudicate.py` after
  `test_the_adjudicate_reading_names_the_keep_the_exit_and_the_verdict`; the
  sign-in test in `tests/test_accounts.py` after
  `test_the_signin_probe_names_an_ambient_or_unresolved_entry`. Both modules
  are in-process and outside `SLOW_MODULES`, so the four join the smoke tier.
- **A new test made to see its breakage** (found by the builder's breakage
  run): the sign-in test first replaced the launch calls on the suite's own
  loaded copy of the session service, which is another module instance than
  the one the coordinator's command reaches, so a launch planted in the
  command still passed (`1 passed`). It now replaces them on the module the
  command itself reaches, and the planted launch fails it (the red-first row
  above); the home half was red from the start.

## 7. Group 6: verdicts, disputes, re-judging, the review brief and the scoreboard

### 7.1 The bodies

#### IF-046 (call, CMP-008; LLR-046) in `project-trajectory/scripts/score_reviews.py`

Old body:

    agent_loop imports this module for the round's scoring pass
    and consumes five names. `parse_verdict(text)` turns one verdict block into
    its typed findings and verdict word; `substance(verdict, root, other=,
    providers=)` returns the mechanical [0,1] components and their family
    breakdown; `merge_verdict(verdicts)` folds several reviewers into one
    verdict plus a contradiction flag; `fired_tripwires(...)` returns the
    non-scored hard stops; `record_round(path, round_info, provider_substance)`
    appends the decayed tally to the scoreboard file. `parse_verdict` has a
    second importer: integrate's merge slot reads `.verdict` off it to require
    an APPROVE per merged row, so this parse is load-bearing at a gate even
    though the SCORES never are. Every one of them is ADVISORY: nothing here
    selects a route or fails a gate — the caller's declared policy does — and
    the scoreboard is decayed advisory state, never a source of truth. Severity
    hygiene and the anti-gaming tripwires are returned as gates, never folded
    into a score, and length never scores positively.

New form (the generated cell, joined): request: one review verdict block's text and, optionally, the model it is credited to; or one parsed verdict with the repository root and, optionally, the other reviewer's parsed verdict and the two reviewers' families; or a round's parsed verdicts, optionally with the implementer's changed paths and the prior round's rejected and total finding counts; or the scoreboard's location, the round's record and each provider's substance for the round; answer: the verdict's findings, each a bullet whose bracket names a declared severity (blocker, major or minor, in any case) with its anchor, issue and change, and its verdict word and declared count, neither of those two when the shared review-line reader refuses the verdict line; or the substance, one number from 0 to 1; or the merged verdict word, none when no reviewer gave one, and whether the reviewers contradicted each other; or the names of the tripwires that fired; or each provider's decayed substance and round count and the round history, once the round is recorded

| Clause | Class | Disposition |
|---|---|---|
| "agent_loop imports this module for the round's scoring pass and consumes five names." | C | leaves the body; who calls it; kept as docstring prose |
| "`parse_verdict(text)`" | S | a binding name: docstring prose outside the body; the parse call's name and parameter, kept as docstring prose |
| "turns one verdict block into its typed findings and verdict word;" | F | stays: the form; the parse's request and answer; the form adds the declared count and the refused verdict line the shared reader gives none for |
| "`substance(verdict, root, other=, providers=)`" | S | a binding name: docstring prose outside the body; the scoring call's name and parameters |
| "returns the mechanical [0,1] components and their family breakdown;" | B | dropped as false of the code: the call returns one number from 0 to 1, the mean of the components it has (anchored precision, actionability, corroboration and, when a follow-up diff is supplied, the confirmed rate); it returns neither the components nor a family breakdown, which the loop's scoring pass assembles itself; the form states the one number |
| "`merge_verdict(verdicts)`" | S | a binding name: docstring prose outside the body; the merge call's name and parameter |
| "folds several reviewers into one verdict plus a contradiction flag;" | F | stays: the form; the merge's request and answer |
| "`fired_tripwires(...)`" | S | a binding name: docstring prose outside the body; the tripwire call's name |
| "returns the non-scored hard stops;" | B | M, LLR-046: "treats tripwires as gates" |
| "`record_round(path, round_info, provider_substance)`" | S | a binding name: docstring prose outside the body; the recording call's name and parameters |
| "appends the decayed tally to the scoreboard file." | B | M, LLR-046: "decays the tally of each provider the round scores by the declared factor before adding that provider's substance for the round, appends the round to the history and rewrites the scoreboard" |
| "`parse_verdict` has a second importer: integrate's merge slot reads `.verdict` off it to require an APPROVE per merged row," | C | leaves the body; who calls it and what the merge slot does with the word (the merge slot's verdict rule is LLR-140's); kept as docstring prose |
| "so this parse is load-bearing at a gate even though the SCORES never are." | C | leaves the body; rationale; kept as docstring prose |
| "Every one of them is ADVISORY: nothing here selects a route or fails a gate" | B | M, LLR-046: "Computes advisory substance components and decay history" |
| "— the caller's declared policy does —" | C | leaves the body; who decides: the caller's declared policy |
| "and the scoreboard is decayed advisory state," | B | M, LLR-046: "Computes advisory substance components and decay history" |
| "never a source of truth." | C | leaves the body; a framing |
| "Severity hygiene and the anti-gaming tripwires are returned as gates, never folded into a score," | B | M, LLR-046: "Severity hygiene rides the same non-scored gate path as the anti-gaming tripwires" |
| "and length never scores positively." | B | M, LLR-046: "never rewards length" |

#### IF-047 (file, CMP-008; LLR-046) in `project-trajectory/scripts/score_reviews.py`

Old body:

    the review record. One `*.md` verdict file per reviewer per
    round under `docs/reviews/`, each carrying its findings in the log's block
    form — one line per finding, `[SEVERITY]` then the anchor then the issue
    then the concrete change — and closing with one machine line,
    `VERDICT: APPROVE|CHANGES-REQUESTED findings=N`, which is the only line a
    reader parses. A declared finding count that disagrees with the counted
    finding lines is a tripwire, not a score.

New form (the generated cell, joined): the review record, Markdown, one file per reviewer per round: one finding line per finding, a bullet whose bracket names BLOCKER, MAJOR or MINOR in any case, then the anchor, the issue and the concrete change, a bullet whose bracket holds any other word being prose; and exactly one verdict line, VERDICT: then APPROVE or CHANGES-REQUESTED, then findings= and the declared count

| Clause | Class | Disposition |
|---|---|---|
| "the review record." | F | stays: the form |
| "One `*.md` verdict file per reviewer per round" | F | stays: the form; the artifact by its class: Markdown, one file per reviewer per round |
| "under `docs/reviews/`," | C | leaves the body; the records' home directory: a path leaves the form; kept as docstring prose |
| "each carrying its findings in the log's block form — one line per finding, `[SEVERITY]` then the anchor then the issue then the concrete change —" | F | stays: the form; the finding line's grammar; the form adds the declared severities and that another bracketed bullet is prose, as the cell had it |
| "and closing with" | C | leaves the body; the reviewer template's convention: it writes the verdict line last, and no reader requires its position (the shared reader takes the one verdict line wherever it stands); kept as docstring prose |
| "one machine line, `VERDICT: APPROVE\|CHANGES-REQUESTED findings=N`," | F | stays: the form; the verdict line's grammar |
| "which is the only line a reader parses." | B | dropped as false of the code: the verdict parse also reads every finding line (a bullet whose bracket names a declared severity), whose count and anchors the scorer judges, and the optional model header line, and the filing check reads the opening line naming the reviewed commit; the verdict line is the only machine line, not the only line read |
| "A declared finding count that disagrees with the counted finding lines is a tripwire, not a score." | B | M, LLR-046: "a declared count that differs from the number of finding lines fires the count-mismatch tripwire" |

#### IF-160 (file, CMP-008; LLR-046) in `project-trajectory/scripts/score_reviews.py`

Old body:

    `docs/reviews/scoreboard.txt`, written by this scorer and by
    nothing else. A four-line `#` banner naming its writer, then one
    `provider <name> substance=<float> rounds=<int>` line per provider in
    sorted order, then one `round <n> verdict= tier= margin= primary=
    tripwire= contradiction=` line per recorded round in order. Recording a
    round first reads the standing tallies back, then rewrites the whole file —
    the standing tallies decayed by a declared factor, the new round appended
    — LF on every platform, so the same inputs give the same bytes. It is
    ADVISORY state: nothing here auto-selects the next round's routing, and no
    gate takes it as evidence.

New form (the generated cell, joined): the review scoreboard, plain text with LF line ends: a four-line comment banner naming its writer; one `provider <name> substance=<decimal> rounds=<integer>` line per provider, sorted by name; one `round <n> verdict=<word> tier=<tier> margin=<number> primary=<provider> tripwire=<0|1> contradiction=<0|1>` line per recorded round, numbered from 1 in recorded order

| Clause | Class | Disposition |
|---|---|---|
| "`docs/reviews/scoreboard.txt`," | F | stays: the form; the artifact by its class, the review scoreboard; the path leaves the form and is kept as docstring prose |
| "written by this scorer and by nothing else." | C | leaves the body; who writes it: the row's owner cell |
| "A four-line `#` banner naming its writer," | F | stays: the form |
| "then one `provider <name> substance=<float> rounds=<int>` line per provider in sorted order," | F | stays: the form |
| "then one `round <n> verdict= tier= margin= primary= tripwire= contradiction=` line per recorded round in order." | F | stays: the form; each field's value as the writer prints it |
| "Recording a round first reads the standing tallies back," | B | M, LLR-046: "Recording a round reads the scoreboard's standing per-provider tallies" |
| "then rewrites the whole file —" | B | M, LLR-046: "appends the round to the history and rewrites the scoreboard" |
| "the standing tallies decayed by a declared factor," | B | M, LLR-046: "decays the tally of each provider the round scores by the declared factor before adding that provider's substance for the round" |
| "the new round appended —" | B | M, LLR-046: "appends the round to the history" |
| "LF on every platform," | F | stays: the form; the line ends |
| "so the same inputs give the same bytes." | B | M, LLR-046: "scoreboard round trips are deterministic" |
| "It is ADVISORY state: nothing here auto-selects the next round's routing," | B | M, LLR-046: "Computes advisory substance components and decay history" |
| "and no gate takes it as evidence." | C | leaves the body; who reads it; kept as docstring prose |

#### IF-228 (call, CMP-008; LLR-254) in `project-trajectory/scripts/rejudge.py`

Old body:

    the checkpoint re-judge decision, as calls.
    `observation_test_cases(root, rev)` returns the test-case rows at the
    commit `rev` names whose `Automated` reads No, the `-000` example excluded.
    `checkpoint_for(root, rev, tc)` selects the case's explicit checkpoint,
    or merge for file/component triggers and a missing case.
    `due_cases(root, rev, now=None, *, checkpoint="merge")` returns, per due case in registry order, a
    dict of `tc`, `row`, `why` (one of `WHY_NEVER`, `WHY_CHANGED`,
    `WHY_EXPIRED`, `WHY_TRIGGER`), `digest` (the inputs digest at `rev`, `""` for none),
    `record` (the latest record or None) and `changed` (the declared inputs
    named as changed). `checkpoint_drafts(root, rev, checkpoint, now=None,
    rows=None)` returns the intake drafts for the due cases that have no open
    re-judge item in the work-item registry (`rows`, read from `root` when not
    given): one per case, kind `adjudication`, brief `rejudge`, `adjudicates`
    the case, its title carrying the case id, the digest prefix, the
    checkpoint and the commit. `checkpoint` is one of `CHECKPOINTS` (merge, release, stage-gate), else
    ValueError. `now` is the instant a result's expiry is compared with (the
    clock when not given). Every call reads git only, extracting each revision
    it reads once, streamed and in pathspec chunks; an input is read at its
    normalized path, one naming a path outside the repository is never read,
    and a committed link is excluded as the writer excludes it. A revision git
    cannot resolve, or a registry at it that does not parse, raises
    RejudgeError.

New form (the generated cell, joined): request: a repository root and a revision; for one case's checkpoint, also its test case id; for the due cases, also optionally the instant a result's expiry is compared with and the checkpoint; for the drafts, also the checkpoint (merge, release or stage-gate) and optionally the instant and the work registry's rows; answer: the observation test cases' rows at the revision, in registry order; or the checkpoint the case answers to; or, per due case in registry order, its id, its row, why it is due (no result recorded, declared inputs changed, result expired or declared trigger fired), the inputs digest at the revision (empty for none), its latest record or none, and the declared inputs named as changed or the fired trigger; or one re-judge draft per due case with no open re-judge item, an adjudication row briefed to re-judge and adjudicating the case, its title naming the case, why it is due, the digest prefix, the checkpoint and the commit; refused when the checkpoint is not one of the three, the revision names no commit, or the test-case registry at it does not parse

| Clause | Class | Disposition |
|---|---|---|
| "the checkpoint re-judge decision, as calls." | C | leaves the body; what the seam is |
| "`observation_test_cases(root, rev)`" | S | a binding name: docstring prose outside the body; the call's name and parameters |
| "returns the test-case rows at the commit `rev` names" | B | M, LLR-254: "reads the observation test cases at a given revision" |
| "whose `Automated` reads No," | B | E, LLR-233: "A test case is an observation test case when its Automated cell reads No: that cell alone is read." |
| "the `-000` example excluded." | B | A-T, LLR-254 gains "the template's example case, its id ending -000, never among them"; driven by `tests/test_rejudge.py::test_the_observation_cases_are_read_at_the_revision` |
| "`checkpoint_for(root, rev, tc)`" | S | a binding name: docstring prose outside the body; the call's name and parameters |
| "selects the case's explicit checkpoint, or merge for file/component triggers and a missing case." | B | M, LLR-254: "A case answers to the checkpoint its trigger cell names when that is the release or stage-gate checkpoint, and to the merge checkpoint otherwise" |
| "`due_cases(root, rev, now=None, *, checkpoint="merge")`" | S | a binding name: docstring prose outside the body; the call's name and parameters, the checkpoint's default among them |
| "returns, per due case in registry order, a dict of `tc`, `row`, `why` (one of `WHY_NEVER`, `WHY_CHANGED`, `WHY_EXPIRED`, `WHY_TRIGGER`), `digest` (the inputs digest at `rev`, `""` for none), `record` (the latest record or None) and `changed` (the declared inputs named as changed)." | F | stays: the form; the answer, in words: each due case's id, row, reason, digest, latest record and named inputs or fired trigger; the key and constant names are kept as docstring prose |
| "`checkpoint_drafts(root, rev, checkpoint, now=None, rows=None)`" | S | a binding name: docstring prose outside the body; the call's name and parameters |
| "returns the intake drafts for the due cases" | F | stays: the form |
| "that have no open re-judge item in the work-item registry" | B | M, LLR-254: "The checkpoint's drafts draft each due case once, suppressing an open item by its typed Brief and Adjudicates cells, never by title" |
| "(`rows`, read from `root` when not given):" | B | A-T, LLR-254 gains "the open items read from the rows the caller hands or else from the work registry as the checkout holds it"; driven by `tests/test_rejudge.py::test_an_open_item_found_by_its_typed_cells_suppresses_a_second_draft`; `tests/test_rejudge.py::test_the_rows_a_caller_hands_stand_in_for_the_work_registry`; A-T for the checkout's registry (the existing test writes the open and closed items into the checkout uncommitted and hands no rows); the handed rows' side is driven by a new test, red first: the handed rows are ignored for the checkout's registry |
| "one per case, kind `adjudication`, brief `rejudge`, `adjudicates` the case," | F | stays: the form; the draft's typed cells |
| "its title carrying the case id, the digest prefix, the checkpoint and the commit." | F | stays: the form; the draft's title; the form adds why it is due, which the title carries too; LLR-254 states the case id and the digest prefix as well: "its title carries the case id and the inputs-digest prefix" |
| "`checkpoint` is one of `CHECKPOINTS` (merge, release, stage-gate)," | F | stays: the form; the request's checkpoint values; the constant's name is kept as docstring prose |
| "else ValueError." | B | A-T, LLR-254 gains "a checkpoint other than the merge, release or stage-gate checkpoint is refused"; driven by `tests/test_rejudge.py::test_an_undeclared_checkpoint_is_refused` |
| "`now` is the instant a result's expiry is compared with" | B | A-T, LLR-254 gains "An expiry is judged against the instant the caller gives"; driven by `tests/test_rejudge.py::test_an_expired_result_gets_one_draft` |
| "(the clock when not given)." | B | A-N, LLR-254 gains "or the current time when it gives none"; driven by `tests/test_rejudge.py::test_with_no_instant_given_an_expiry_is_judged_against_the_clock`; the default instant is a fixed past one instead of the current time |
| "Every call reads git only," | B | dropped as false of the code: the drafts' open-item guard reads the work registry as the checkout holds it when the caller hands no rows (LLR-254 now states it, above), and each call that judges a revision writes a scratch directory it extracts that revision into; the cases, records, policy and inputs are read at the revision through git, which LLR-254 states: "Which cases are due is read from the committed inputs and records at the revision" |
| "extracting each revision it reads once," | B | A-T, LLR-254 gains "Each revision the decision reads is extracted once, whatever the number of cases and inputs"; driven by `tests/test_rejudge.py::test_one_snapshot_per_revision_whatever_the_case_count`; `tests/test_rejudge.py::test_a_result_judged_at_the_checkpoint_reuses_its_snapshot` |
| "streamed" | B | D7 proposed (docstring prose outside the body, pending the coordinator): how the archive travels (through a pipe, never held in memory whole): a design note no consumer observes and no test drives; checked true: the archive is read from the git process's output stream member by member |
| "and in pathspec chunks;" | B | A-T, LLR-254 gains "however many inputs are declared, they are asked of git in bounded chunks with the answer unchanged"; driven by `tests/test_rejudge.py::test_the_pathspec_is_chunked_and_the_answer_is_unchanged` |
| "an input is read at its normalized path," | B | E, LLR-233: "An input inside the repository is read as the repository-relative path it names, in forward slashes with its inner climbs resolved" |
| "one naming a path outside the repository is never read," | B | E, LLR-233: "and an escaping input names no path" |
| "and a committed link is excluded as the writer excludes it." | B | M, LLR-254: "Committed links are excluded by the observation writer's own link predicate." |
| "A revision git cannot resolve, or a registry at it that does not parse," | B | A-N, LLR-254 gains "A revision that names no commit, or a test-case registry at it that does not parse, is refused rather than read as having nothing due."; driven by `tests/test_rejudge.py::test_a_revision_naming_no_commit_or_an_unparseable_registry_is_refused`; the revision that names no commit is passed on unresolved; the unparseable registry reads as holding no case |
| "raises RejudgeError." | S | a binding name: docstring prose outside the body; the refusal's exception name; the refusal is in the form's answer |

#### IF-290 (call, CMP-008; LLR-314) in `project-trajectory/scripts/kitlib/dispute.py`

Old body:

    the dispute grammar `adjudicate_brief` calls. Text in,
    values or a refusal out: no file read, no git, no process. `read_findings(
    text, where)` returns `({"range": str, "findings": [{id, held_by, finding,
    position}]}, None)` for a findings file in the shape below, else `(None,
    why)` naming `where` and the cause. `request_line(ids)` returns the brief's
    `DISPUTE: findings=<ids>` line, and `requested_ids(brief_text)` reads the
    ids back off the first such line, `()` when there is none, so the request a
    brief renders is the request its verdict is judged against. `file_line(
    path)` returns the brief's `FINDINGS-FILE: <path>` line, naming the
    findings file the brief was composed over, and `requested_file(
    brief_text)` reads the path back off the first such line, None when there
    is none or it is empty. `parse(text,
    requested, where)` returns `({id: (ruling, reason class or None, reason)},
    None)` for a verdict ruling every requested finding exactly once and
    nothing else, else `(None, why)`.

New form (the generated cell, joined): request: a findings file's text and where it was read from; or the finding ids a brief requests; or the findings file's path; or a composed brief's text; or a verdict's text, the finding ids its brief requested and where it was read from; answer: the findings file's range and each finding's id, holder, finding text and position, or a refusal naming where and why; or the brief's request line naming those ids; or the brief's findings-file line naming that path; or the ids the brief's first request line names, none when it carries none; or the path its first findings-file line names, none when it carries none or names nothing; or each requested finding's ruling, its dismissal reason class or none, and its reason, or a refusal saying why

| Clause | Class | Disposition |
|---|---|---|
| "the dispute grammar" | F | stays: the form |
| "`adjudicate_brief` calls." | C | leaves the body; who calls it; kept as docstring prose |
| "Text in, values or a refusal out:" | F | stays: the form |
| "no file read, no git, no process." | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted for slice 2's IF-199 ("The function is pure"); checked: the module imports only the regular-expression and TOML parsers, and each of its functions works on the strings it is handed (the TOML parse of the findings text, line splits, partitions and pattern matches), so no file is opened, no git runs and no process starts; no consumer observes it and no test drives it |
| "`read_findings( text, where)`" | S | a binding name: docstring prose outside the body; the call's name and parameters |
| "returns `({"range": str, "findings": [{id, held_by, finding, position}]}, None)`" | F | stays: the form; the answer, in words |
| "for a findings file in the shape below," | B | M, LLR-314: "The shared dispute grammar accepts one TOML findings file holding only a non-empty range and a non-empty list of findings" |
| "else `(None, why)` naming `where` and the cause." | F | stays: the form; the refusal in the answer, naming where the text came from and why |
| "`request_line(ids)`" | S | a binding name: docstring prose outside the body; the call's name and parameter |
| "returns the brief's `DISPUTE: findings=<ids>` line," | F | stays: the form; the request line, in words |
| "and `requested_ids(brief_text)`" | S | a binding name: docstring prose outside the body; the call's name and parameter |
| "reads the ids back off the first such line," | B | M, LLR-314: "the requested ids are read from a brief's first DISPUTE findings line" |
| "`()` when there is none," | F | stays: the form; the answer's none |
| "so the request a brief renders is the request its verdict is judged against." | C | leaves the body; rationale; kept as docstring prose |
| "`file_line( path)`" | S | a binding name: docstring prose outside the body; the call's name and parameter |
| "returns the brief's `FINDINGS-FILE: <path>` line, naming the findings file the brief was composed over," | B | M, LLR-314: "The composed brief's findings-file line names the findings file the brief was composed over" |
| "and `requested_file( brief_text)`" | S | a binding name: docstring prose outside the body; the call's name and parameter |
| "reads the path back off the first such line," | B | M, LLR-314: "its first such line supplies the path" |
| "None when there is none or it is empty." | B | M, LLR-314: "and no line or an empty one supplies none" |
| "`parse(text, requested, where)`" | S | a binding name: docstring prose outside the body; the call's name and parameters |
| "returns `({id: (ruling, reason class or None, reason)}, None)`" | F | stays: the form; the answer, in words |
| "for a verdict ruling every requested finding exactly once and nothing else," | B | M, LLR-314: "accepts only one FIX, SUCCESSOR, DISMISS, or ESCALATE ruling with a reason for every requested id" |
| "else `(None, why)`." | B | M, LLR-314: "Missing, duplicate, unrequested, malformed, or incomplete content refuses" |

#### IF-322 (file, CMP-008; LLR-314) in `project-trajectory/scripts/kitlib/dispute.py`

Old body:

    the dispute verdict an adjudicator writes, the surface its
    session fills from outside the kit. One `RULING:` line per finding id
    the brief requested, each on its own physical line, and no other
    `RULING:` line: FIX, SUCCESSOR or ESCALATE with its reason on the same
    line, or DISMISS with one reason class (out-of-scope, refuted or
    not-worth-cost) and its reason. A verdict that misses, repeats or adds a
    ruling, or holds one outside that set, is refused whole by `parse`, and
    no ruling is defaulted. THE VERDICT below spells the lines.

New form (the generated cell, joined): the dispute verdict: one ruling line per finding id its brief requested, each on its own physical line, leading indentation aside, and no other ruling line: RULING: <id> FIX <reason>, RULING: <id> SUCCESSOR <reason>, RULING: <id> ESCALATE <reason>, or RULING: <id> DISMISS <out-of-scope|refuted|not-worth-cost> <reason>

| Clause | Class | Disposition |
|---|---|---|
| "the dispute verdict" | F | stays: the form |
| "an adjudicator writes, the surface its session fills from outside the kit." | C | leaves the body; who writes it: the row's requestor cell |
| "One `RULING:` line per finding id the brief requested, each on its own physical line, and no other `RULING:` line:" | F | stays: the form |
| "FIX, SUCCESSOR or ESCALATE with its reason on the same line, or DISMISS with one reason class (out-of-scope, refuted or not-worth-cost) and its reason." | F | stays: the form |
| "A verdict that misses, repeats or adds a ruling, or holds one outside that set, is refused whole" | B | M, LLR-314: "Missing, duplicate, unrequested, malformed, or incomplete content refuses" |
| "by `parse`," | S | a binding name: docstring prose outside the body; the one reader's name, kept as docstring prose |
| "and no ruling is defaulted." | B | M, LLR-314: "no value is defaulted" |
| "THE VERDICT below spells the lines." | C | leaves the body; a pointer to the module's prose; kept |

#### IF-288 (cli, CMP-008; LLR-313) in `project-trajectory/scripts/review_brief.py`

Old body:

    the attended launcher's command line, its arguments.
    `review --wi WI-N --base REV --sha REV --scope narrow|full
    --scratch DIR --out FILE [--findings ROUND] [--rubric RUBRIC] [--stance
    ordinary|convergence] [--python EXE] [--root DIR]` writes one review
    round's brief to FILE: the shipped reviewer template strictly filled with
    the work item's spec, the range BASE..SHA (both resolved to full commits
    on DIR's branch, BASE an ancestor of SHA), the scope, the row's derived
    test set (`review_set.derive` over DIR, its refusal refusing the render;
    an empty set renders no test command and says why), the scratch area and
    the verdict path under it. A narrow round names the round
    file ROUND whose findings it answers; a full-lane round names none. The
    stance is `ordinary` by default, which adds nothing; `convergence` adds
    one fixed ROUND FACTS line after the range line, and its reading-scope
    command also leaves out `docs/decisions` and `docs/plans/*/critique-*`
    (WI-911). The brief is written only when SHA, or a commit beneath it
    that only record-only commits separate from it, carries a verified
    `checks=commit` record whose tests digest is that of the derived set,
    a record for another set refusing with both digests; the command then
    prints the recorded commit and that digest. `critique --wi
    WI-N --rubric RUBRIC --scratch DIR --out FILE [--root DIR]` writes the
    shipped critique template strictly filled with the work item's spec,
    RUBRIC and the registries the critic reads beside the spec, each named by
    its repo path and marked "(absent here)" when DIR lacks it: the component
    and interface registries, the derived architecture, the runtime flows and
    the dependency ledger. `file --review VERDICT --sha
    REV --scope narrow|full [--phase REVIEW-A|REVIEW-B] [--root DIR]` writes
    VERDICT, once it is bound to SHA's full commit (`Reviewed: <sha>` first),
    carries exactly one line whose keyword, in any case, is `VERDICT`, and that
    line is exactly `VERDICT: <APPROVE|CHANGES-REQUESTED> findings=<digits>`
    with a count that matches its finding lines, and names a finding when it
    requests changes, as the lane's next round file
    `docs/reviews/<branch>/NNN-<phase>-<sha7>[-narrow].md`, for a branch whose
    round file `kitlib.verdict.round_file` reads back as that branch's scope.
    THE SINGLE PLAN (WI-913):
    `plan --wi WI-N --scratch DIR --out FILE [--revise] [--root
    DIR]` writes the shipped single-plan template strictly filled with the
    work item's spec, its Done-when as `D1..Dn` clauses, the inputs the plan
    cites and the planner's one output path under DIR; `--revise` adds the
    committed plan and the latest filed critique's findings. `critique
    --plan --sha REV ...` writes the critique template over the plan at the
    commit REV, its spec and the coverage report the coverage gate writes
    under DIR over the Done-when (the second round also over the first
    critique's finding ids, which the revised plan must answer), its verdict
    opening `Reviewed: <REV>`, the second round in convergence stance.
    `plan-file --wi WI-N --dispute-findings PATH --positions FILE [--root
    DIR]` writes, at the cap, the dispute findings file PATH from HEAD's
    filed second critique: each BLOCKER and MAJOR finding under the `F#` the
    gate reads it by, its text verbatim, and the position FILE declares for
    it on an `F#: <position>` line, FILE naming exactly those ids.
    `plan-file --wi WI-N --critique VERDICT --sha REV [--root DIR]` files VERDICT, once it passes
    the `file` checks against REV (an ancestor of HEAD whose tree holds a
    plan whose `DELTA:` is `none` or `within`), as the next
    `docs/plans/<WI>/critique-<n>.md`, at most two; `plan-file --wi WI-N
    --pass [--dispute VERDICT]` writes `docs/plans/<WI>/pass.toml`
    (`kitlib.plan_pass`'s grammar) when HEAD holds the latest critique and
    any dispute verdict as filed and every check of `plan_gate.record_problems`
    and the coverage gate passes.

New form (the generated cell, joined): five commands, each also taking [--root <lane worktree>]: review --wi <work item> --base <revision> --sha <revision> --scope narrow|full --scratch <directory> --out <file> [--findings <round file>] [--rubric <rubric>] [--stance ordinary|convergence] [--python <interpreter>]; critique --wi <work item> --rubric <rubric> --scratch <directory> --out <file> [--plan --sha <revision>]; file --review <verdict file> --sha <revision> --scope narrow|full [--phase REVIEW-A|REVIEW-B]; plan --wi <work item> --scratch <directory> --out <file> [--revise]; plan-file --wi <work item> with one of --critique <verdict file> --sha <revision>, --pass [--dispute <verdict file>], or --dispute-findings <path> --positions <file of one F#: position line per finding>

| Clause | Class | Disposition |
|---|---|---|
| "the attended launcher's command line, its arguments." | F | stays: the form |
| "`review --wi WI-N --base REV --sha REV --scope narrow\|full --scratch DIR --out FILE [--findings ROUND] [--rubric RUBRIC] [--stance ordinary\|convergence] [--python EXE] [--root DIR]`" | F | stays: the form |
| "writes one review round's brief to FILE:" | B | M, LLR-313: "The review render strictly fills the shipped reviewer template" |
| "the shipped reviewer template strictly filled with the work item's spec, the range BASE..SHA" | B | M, LLR-313: "The review render strictly fills the shipped reviewer template with the work-item specification, the lane range" |
| "(both resolved to full commits on DIR's branch, BASE an ancestor of SHA)," | B | A-T, LLR-313 gains "each revision to a full commit and the base required to be an ancestor of the reviewed commit"; driven by `tests/test_review_brief_git.py::test_the_command_line_refuses_a_lane_the_git_reads_reject`; `tests/test_review_brief_git.py::test_a_review_render_exits_zero_and_writes_only_the_brief` |
| "the scope," | B | A-T, LLR-313 gains "whether the round is full-lane or narrow"; driven by `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts`; `tests/test_review_brief.py::test_a_narrow_round_names_the_findings_it_answers` |
| "the row's derived test set" | B | A-T, LLR-313 gains "its test command runs the row's derived test set"; driven by `tests/test_review_brief_git.py::test_the_render_lists_the_derived_files`; `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` |
| "(`review_set.derive` over DIR," | S | a binding name: docstring prose outside the body; the derivation's call |
| "its refusal refusing the render;" | B | E, LLR-341: "a derivation refusal keeps the derivation's text whole and reports the reviewed commit and the record-checks step; it writes no brief" |
| "an empty set renders no test command and says why)," | B | M, LLR-313: "an empty derived set is a valid round, renders no test command, and states that the row touches no code" |
| "the scratch area" | B | M, LLR-313: "the scratch location" |
| "and the verdict path under it." | B | A-T, LLR-313 gains "a verdict destination under that scratch location"; driven by `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` |
| "A narrow round names the round file ROUND whose findings it answers; a full-lane round names none." | B | M, LLR-313: "A review round accepts only a full-lane review with no prior findings or a narrow review that names the prior findings file." |
| "The stance is `ordinary` by default, which adds nothing;" | B | M, LLR-313: "A review round is ordinary by default or convergence: ordinary emits no stance line" |
| "`convergence` adds one fixed ROUND FACTS line after the range line," | B | M, LLR-313: "while convergence emits one fixed stance line after the range" |
| "and its reading-scope command also leaves out `docs/decisions` and `docs/plans/*/critique-*`" | B | M, LLR-313: "An ordinary review reading scope reads the delegated-decisions record and filed plan critiques, while a convergence scope excludes both" |
| "(WI-911)." | C | leaves the body; a work-item citation |
| "The brief is written only when SHA, or a commit beneath it that only record-only commits separate from it, carries a verified `checks=commit` record whose tests digest is that of the derived set," | B | E, LLR-341: "The review render resolves the reviewed commit and searches that commit, then its first-parent ancestors only while their non-record identities remain equal, for one verified commit-check record whose test digest equals the digest of the derived test set." |
| "a record for another set refusing with both digests;" | B | E, LLR-341: "both digests for a test-set mismatch" |
| "the command then prints the recorded commit and that digest." | B | E, LLR-341: "A successful render reports the recorded commit and digest." |
| "`critique --wi WI-N --rubric RUBRIC --scratch DIR --out FILE [--root DIR]`" | F | stays: the form |
| "writes the shipped critique template strictly filled with the work item's spec, RUBRIC" | B | M, LLR-313: "the critique render strictly fills the shipped critique template with the work-item specification and named rubric" |
| "and the registries the critic reads beside the spec, each named by its repo path and marked "(absent here)" when DIR lacks it: the component and interface registries, the derived architecture, the runtime flows and the dependency ledger." | B | M, LLR-313: "The scope critique names the component and interface registries, derived architecture, runtime flows, and dependency ledger, marking an absent registry" |
| "`file --review VERDICT --sha REV --scope narrow\|full [--phase REVIEW-A\|REVIEW-B] [--root DIR]`" | F | stays: the form |
| "writes VERDICT, once it is bound to SHA's full commit (`Reviewed: <sha>` first)," | B | M, LLR-313: "Filing accepts only a verdict bound to the reviewed full commit" |
| "carries exactly one line whose keyword, in any case, is `VERDICT`, and that line is exactly `VERDICT: <APPROVE\|CHANGES-REQUESTED> findings=<digits>`" | B | M, LLR-313: "accepts exactly one line whose keyword, in any case, is VERDICT, in exactly the canonical form VERDICT: <APPROVE\|CHANGES-REQUESTED> findings=<digits>" |
| "with a count that matches its finding lines," | B | M, LLR-313: "whose count matches the finding lines the review scorer reads from declared-severity brackets" |
| "and names a finding when it requests changes," | B | M, LLR-313: "and whose changes request names a finding" |
| "as the lane's next round file `docs/reviews/<branch>/NNN-<phase>-<sha7>[-narrow].md`," | B | M, LLR-313: "A filed round takes the lane's next ordinal round file name" |
| "for a branch whose round file `kitlib.verdict.round_file` reads back as that branch's scope." | B | M, LLR-313: "filing writes only a recorded verdict as that round record when the round reader reads its lane path back as that lane's scope" |
| "THE SINGLE PLAN (WI-913):" | C | leaves the body; a heading and a work-item citation |
| "`plan --wi WI-N --scratch DIR --out FILE [--revise] [--root DIR]`" | F | stays: the form |
| "writes the shipped single-plan template strictly filled with the work item's spec, its Done-when as `D1..Dn` clauses, the inputs the plan cites and the planner's one output path" | B | M, LLR-313: "A single-plan brief strictly fills the shipped single-plan template with the specification, ordered Done-when clauses, required registry references, and one planner output path" |
| "under DIR;" | B | A-N, LLR-313 gains "one planner output path under the scratch location the command is given"; driven by `tests/test_plan_pass.py::test_the_plan_command_names_the_planners_output_under_its_scratch_area`; the planner's output path is composed without the scratch area |
| "`--revise` adds the committed plan and the latest filed critique's findings." | B | M, LLR-313: "a revision additionally labels the committed plan and latest filed critique findings as claims under judgement" |
| "`critique --plan --sha REV ...`" | F | stays: the form |
| "writes the critique template over the plan at the commit REV, its spec" | B | M, LLR-313: "A first plan critique is bound to its named lane commit" |
| "and the coverage report" | B | M, LLR-313: "includes coverage over the Done-when alone" |
| "the coverage gate writes under DIR" | B | A-N, LLR-313 gains "Each plan critique writes its coverage report, and names its verdict path, under the scratch location the command is given."; driven by `tests/test_plan_filing.py::test_the_plan_critique_writes_its_coverage_report_under_the_scratch_area`; the coverage report is written beside the scratch area instead of under it |
| "over the Done-when" | B | M, LLR-313: "includes coverage over the Done-when alone" |
| "(the second round also over the first critique's finding ids, which the revised plan must answer)," | B | M, LLR-313: "A second plan critique is bound to its named lane commit, includes coverage over the Done-when and the first critique's finding identifiers, never their text" |
| "its verdict opening `Reviewed: <REV>`," | B | M, LLR-313: "opens with that commit" |
| "the second round in convergence stance." | B | M, LLR-313: "uses convergence stance" |
| "`plan-file --wi WI-N --dispute-findings PATH --positions FILE [--root DIR]`" | F | stays: the form |
| "writes, at the cap, the dispute findings file PATH from HEAD's filed second critique:" | B | M, LLR-313: "At the cap, a dispute findings file is written only from the committed second critique" |
| "each BLOCKER and MAJOR finding under the `F#` the gate reads it by, its text verbatim," | B | M, LLR-313: "giving each blocking and major finding the identifier of its position among all critique findings, its text verbatim" |
| "and the position FILE declares for it" | B | M, LLR-313: "and a declared position" |
| "on an `F#: <position>` line," | F | stays: the form; the positions file's line grammar |
| "FILE naming exactly those ids." | B | M, LLR-313: "it refuses another identifier set or an existing file" |
| "`plan-file --wi WI-N --critique VERDICT --sha REV [--root DIR]`" | F | stays: the form |
| "files VERDICT, once it passes the `file` checks against REV" | B | M, LLR-313: "A critique record is filed only when it is bound to an ancestor that holds the plan and has the verdict form" |
| "(an ancestor of HEAD whose tree holds a plan whose `DELTA:` is `none` or `within`)," | B | M, LLR-313: "a missing or beyond delta" |
| "as the next `docs/plans/<WI>/critique-<n>.md`, at most two;" | B | M, LLR-313: "or a third round" |
| "`plan-file --wi WI-N --pass [--dispute VERDICT]`" | F | stays: the form |
| "writes `docs/plans/<WI>/pass.toml`" | B | M, LLR-313: "a pass record is written only from committed cited records" |
| "(`kitlib.plan_pass`'s grammar)" | S | a binding name: docstring prose outside the body; the pass record's grammar's module |
| "when HEAD holds the latest critique and any dispute verdict as filed" | B | M, LLR-313: "a pass record is written only from committed cited records" |
| "and every check of `plan_gate.record_problems`" | B | A-T, LLR-313 gains "that the plan gate's own pass-record checks accept"; driven by `tests/test_plan_filing.py::test_a_pass_record_is_refused_once_the_plans_delta_reads_beyond`; `tests/test_plan_filing.py::test_a_first_change_request_allows_one_revision_and_never_passes`; the first test is new (it drives the delta half of LLR-313's existing clause too); the second exists |
| "and the coverage gate passes." | B | M, LLR-313: "passing plan coverage" |

#### IF-289 (exit-code, CMP-008; LLR-313) in `project-trajectory/scripts/review_brief.py`

Old body:

    the command's exit codes. 0 when the brief is written or the
    review, critique, dispute findings file or pass record is filed; 2 when the call is refused (an
    unfilled template slot, a missing spec, plan, critique or Done-when, an
    unreadable or empty named input, a root not on a branch, a revision that
    is not a commit or a base that is not an ancestor, a branch that is not a
    review scope, a reviewed commit with no such record (the refusal
    names the commit, the cause and the record-checks command), a review that fails
    the IF-288 checks, a review round whose
    stance is not one of `ordinary` or `convergence`, a narrow round in the
    convergence stance, a
    convergence round over a reviewer template whose reading-scope command it
    cannot narrow, or a plan step the IF-288 plan rules refuse). A refusal writes no
    requested brief or review record.

New form (the generated cell, joined): 0 a brief written, or a review, critique, dispute findings file or pass record filed · 2 refused, a command line the parser refuses included

| Clause | Class | Disposition |
|---|---|---|
| "the command's exit codes." | F | stays: the form |
| "0 when the brief is written or the review, critique, dispute findings file or pass record is filed;" | F | stays: the form |
| "2 when the call is refused" | F | stays: the form; the form adds the parser's refusal of a command line, exit 2 too |
| "(an unfilled template slot, a missing spec, plan, critique or Done-when, an unreadable or empty named input," | B | M, LLR-313: "It refuses a missing specification, Done-when, plan or critique, or an unfilled slot" |
| "a root not on a branch, a revision that is not a commit or a base that is not an ancestor," | B | A-T, LLR-313 gains "so a root on no branch, a revision naming no commit and a base outside that ancestry each refuse"; driven by `tests/test_review_brief_git.py::test_the_command_line_refuses_a_lane_the_git_reads_reject` |
| "a branch that is not a review scope," | B | M, LLR-313: "when the round reader reads its lane path back as that lane's scope" |
| "a reviewed commit with no such record (the refusal names the commit, the cause and the record-checks command)," | B | E, LLR-341: "The refusal reports the reviewed commit, cause" |
| "a review that fails the IF-288 checks," | B | M, LLR-313: "Filing accepts only a verdict bound to the reviewed full commit" |
| "a review round whose stance is not one of `ordinary` or `convergence`, a narrow round in the convergence stance," | B | M, LLR-313: "refuses a narrow scope or unknown stance before writing a brief" |
| "a convergence round over a reviewer template whose reading-scope command it cannot narrow," | B | M, LLR-313: "a convergence render refuses a reviewer template whose reading-scope command does not carry the review-record exclusion exactly once" |
| "or a plan step the IF-288 plan rules refuse)." | B | M, LLR-313: "and 2 when it refuses" |
| "A refusal writes no requested brief or review record." | B | M, LLR-313: "a refusal writing no requested brief or record" |

#### IF-175 (call, CMP-008; LLR-207) in `project-trajectory/scripts/kitlib/verdict.py`

Old body:

    the verdict record, as functions two independent readers call
    to reach ONE answer. `tree_identity` (and its pure half `fold_listing`)
    gives the non-record tree identity a verdict names, and
    `governing_identity` — over `governing_rev` / `refresh_passed_checks` — gives
    the rev that identity is measured at, so neither reader chooses its own
    (`work_tip` is the tip-only peel the `reset --hard` shares, deliberately
    NOT the same walk);
    `format_trailer` / `parse_trailer` the `Review-Verdict:` machine half;
    `round_file` / `session_log` the two name grammars `docs/reviews/` and
    `docs/iteration/`
    carry, and `ROLLUP_DIR` the one directory under `docs/reviews/` that is no
    review scope; `branch_paths` / `log_history` / `review_logs` / `logged_rounds` /
    `round_entries`
    the round evidence a branch holds, restricted to FULL-LANE rounds a fresh
    logged reviewer session produced over the lane's claim base to its reviewed
    commit (`format_scope` / `gating_span`, WI-884), or in persisted-final-
    reviewer mode a `final` round the loop drew under the final reviewer's
    own stage (WI-887), and COMMITTED, read as it
    committed them, and to the tree under judgement, a round the filing check
    (`filing_refusal`) refuses read as invalid evidence; `parse_range` /
    `session_range` / `range_paths` a session's
    recorded range and what it changed, and `scope_offenders` /
    `session_scope_offenders` / `review_scope_refusal` what a REVIEW session
    may change - its own verdict file and nothing else, one rule for the live
    loop and the merge slot; `declared_phases` / `phases_owed` the phase span
    a review policy declares and which of those phases a tree has no verdict
    for (never drawn, or whose latest round is invalid evidence) — the resume's
    question, weaker than the gate's demand for an APPROVE only on a dissent,
    so the two readers share a span without pretending to share a threshold;
    `branch_trailers` the verified trailers on
    the branch's own commits, in commit order;
    `read_passed_checks` / `passed_checks` / `tests_digest` the passed-checks
    record's grammar, its verifier and the one tests digest; and
    `commit_passed_checks` the review walk: a verified `commit` record whose
    tests digest matches, at the commit or beneath it through commits whose
    non-record identity is unchanged (the step `governing_rev` takes), the
    first verified record deciding, so another set or another digest refuses
    rather than being walked past; `format_failed_record` / `parse_failed_record`
    the failed-checks record a build's session log header carries, keyed by the build
    sha a failed run of the commit checks refused, `failed_record` whether a build already has
    one, and `failed_rounds` the count: the distinct failed builds since the last
    verified `commit` record, an unreadable log counting toward the cap,
    never away from it; and `mechanical_close` the one close-shape reader,
    whose optional relink oracle (injected by the adoption-record rule)
    admits only the close's byte-exact inbound relinks outside `docs/work/`,
    while the peel (`mechanical_close_peel`) calls it without that
    oracle. Pure functions plus thin reads through
    `kitlib.git`, so nothing here writes and nothing imports a sibling service —
    the verdict parser arrives as an ARGUMENT rather than an import, which is
    what keeps this leaf free of an edge back into the scoring layer. Every
    function answers `None` where git had nothing to say and NEVER decides what
    that means: the merge slot reads it as a refusal, the loop's review-owed
    derivation as "assume a round is owed", and both directions are toward more
    review. The contract this row exists to hold is the SINGULARITY — a second
    reader of round evidence anywhere else is a finding against this row.

New form (the generated cell, joined): request: a repository root with, depending on the reading, a revision, a branch and its claim base, a verdict text, a session log's text, a set of test paths, the declared review count, or a verdict parser the caller supplies; answer: the non-record tree identity a verdict names and the revision it is measured at; the review-verdict trailer's text and its reading; a round file's and a session log's name fields; the round evidence a branch holds, as phase, ordinal and verdict entries at the identity under judgement, a round the filing check refuses an entry with no verdict; a session's recorded range and the paths it changed, and the paths a review session changed beyond its own verdict file; the declared review phases and those a tree still owes; the branch's verified trailers in commit order; the passed-checks record's fields, its verification and a test set's digest; the verified commit-checks record standing for a reviewed commit, or why none does; the failed-checks record's fields, whether a build has one, and the count of failed builds since the last verified commit record; whether a commit is the machinery's own mechanical close; and a verdict text's row rulings and the rows it blesses; none where git has nothing to say

| Clause | Class | Disposition |
|---|---|---|
| "the verdict record, as functions two independent readers call to reach ONE answer." | C | leaves the body; what the seam is and why it is one (the readers are the merge slot and the loop); kept as docstring prose |
| "`tree_identity`" | S | a binding name: docstring prose outside the body; the identity call's name |
| "(and its pure half `fold_listing`)" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity of the listing fold: checked, it folds the entries it is handed with SHA-256 and reads nothing (no git, file or process; its one call is the record-path test, a byte comparison); no consumer observes it, and the identity tests that call it over synthetic listings with no repository show it rather than assert it; stating it would amend LLR-207, a 7,799-character row; slice 2's IF-199 kind ("The function is pure") |
| "gives the non-record tree identity a verdict names," | B | M, LLR-207: "The tree identity folds the raw NUL-delimited recursive tree listing after dropping the review-record, log-fragment and iteration-record directories, and is a 64-hex SHA-256 identity." |
| "and `governing_identity` — over `governing_rev` / `refresh_passed_checks` —" | S | a binding name: docstring prose outside the body; the governing identity's calls |
| "gives the rev that identity is measured at," | B | M, LLR-207: "The governing identity composes the read-only walk and the tree identity for the branch tip or an explicit revision" |
| "so neither reader chooses its own" | C | leaves the body; rationale; kept as docstring prose |
| "(`work_tip`" | S | a binding name: docstring prose outside the body; the tip peel's name |
| "is the tip-only peel the `reset --hard` shares," | B | M, LLR-207: "The reset path's tip peel removes only a verified refresh at the tip" |
| "deliberately NOT the same walk);" | B | M, LLR-207: "The two peels are not the same peel" |
| "`format_trailer` / `parse_trailer`" | S | a binding name: docstring prose outside the body; the trailer pair's names |
| "the `Review-Verdict:` machine half;" | B | M, LLR-207: "The trailer, written and read by one pair, carries `Review-Verdict: APPROVE\|CHANGES-REQUESTED rounds=<N> tree=<64 hex>`." |
| "`round_file` / `session_log`" | S | a binding name: docstring prose outside the body; the two name readers |
| "the two name grammars `docs/reviews/` and `docs/iteration/` carry," | F | stays: the form; the answer: a round file's and a session log's name fields; the directories leave the form |
| "and `ROLLUP_DIR`" | S | a binding name: docstring prose outside the body; the rollup directory's constant |
| "the one directory under `docs/reviews/` that is no review scope;" | B | E, LLR-208: "generated, checked, never an input" |
| "`branch_paths` / `log_history` / `review_logs` / `logged_rounds` / `round_entries`" | S | a binding name: docstring prose outside the body; the round evidence's readers |
| "the round evidence a branch holds," | F | stays: the form |
| "restricted to FULL-LANE rounds a fresh logged reviewer session produced" | B | M, LLR-207: "the gating span admits a fresh full scope in either mode" |
| "over the lane's claim base to its reviewed commit" | B | M, LLR-207: "They retain only a gating span whose base equals the caller's claim base and whose reviewed commit the round file names." |
| "(`format_scope` / `gating_span`," | S | a binding name: docstring prose outside the body; the scope pair's names |
| "WI-884)," | C | leaves the body; a work-item citation |
| "or in persisted-final-reviewer mode a `final` round the loop drew under the final reviewer's own stage" | B | M, LLR-207: "or a final scope only where reviewer retention is on and the final reviewer is persisted" |
| "(WI-887)," | C | leaves the body; a work-item citation |
| "and COMMITTED, read as it committed them," | B | E, LLR-262: "The logged rounds read each round at the end of its session's recorded range, and only when that range changed the round file: a later commit rewriting the file changes nothing the gate counts, a file its session never committed is no round" |
| "and to the tree under judgement," | B | M, LLR-207: "The round entries retain only rounds whose reviewed revision governs the identity under judgement" |
| "a round the filing check (`filing_refusal`) refuses read as invalid evidence;" | B | M, LLR-207: "An unreadable or refused round is an entry with no verdict" |
| "`parse_range` / `session_range` / `range_paths`" | S | a binding name: docstring prose outside the body; the range readers' names |
| "a session's recorded range and what it changed," | B | E, LLR-262: "the range is read back from the log, the review logs yield the gating span with it, and the paths the range changed are listed with renames split" |
| "and `scope_offenders` / `session_scope_offenders` / `review_scope_refusal`" | S | a binding name: docstring prose outside the body; the scope rule's names |
| "what a REVIEW session may change - its own verdict file and nothing else," | B | E, LLR-262: "The scope rule names every changed path other than the review session's own verdict file, the round file named for the session's train, ordinal and logged phase under any reviewed commit and tag" |
| "one rule for the live loop and the merge slot;" | B | E, LLR-262: "then asks the same rule of every review session log the branch committed" |
| "`declared_phases` / `phases_owed`" | S | a binding name: docstring prose outside the body; the phase readers' names |
| "the phase span a review policy declares" | B | M, LLR-207: "The declared phases clamp the configured independent-review count to the available review phases." |
| "and which of those phases a tree has no verdict for (never drawn, or whose latest round is invalid evidence)" | B | M, LLR-207: "The phases owed are the declared phases whose latest entry is missing or invalid evidence" |
| "— the resume's question, weaker than the gate's demand for an APPROVE only on a dissent," | B | M, LLR-207: "a dissent is served" |
| "so the two readers share a span without pretending to share a threshold;" | C | leaves the body; rationale; kept as docstring prose |
| "`branch_trailers`" | S | a binding name: docstring prose outside the body; the trailer reader's name |
| "the verified trailers on the branch's own commits, in commit order;" | B | M, LLR-207: "The branch's trailers are each verified against their carrier's governing identity and returned as the ordered trailer sequence per tree." |
| "`read_passed_checks` / `passed_checks` / `tests_digest`" | S | a binding name: docstring prose outside the body; the passed-checks record's calls |
| "the passed-checks record's grammar, its verifier and the one tests digest;" | B | M, LLR-207: "its verifier returns fields only when tree and work equal the commit's own tree and first parent and its checks field is in that set" |
| "and `commit_passed_checks`" | S | a binding name: docstring prose outside the body; the review walk's name |
| "the review walk: a verified `commit` record whose tests digest matches, at the commit or beneath it through commits whose non-record identity is unchanged" | B | E, LLR-341: "searches that commit, then its first-parent ancestors only while their non-record identities remain equal, for one verified commit-check record whose test digest equals the digest of the derived test set" |
| "(the step `governing_rev` takes)," | C | leaves the body; a design note: the step the governing walk takes; kept |
| "the first verified record deciding, so another set or another digest refuses rather than being walked past;" | B | E, LLR-341: "another check set, another test set, a changed non-record path, or no verified record among the first 64 commits the search examines, the reviewed commit included, produces a refusal" |
| "`format_failed_record` / `parse_failed_record`" | S | a binding name: docstring prose outside the body; the failed-checks record's pair |
| "the failed-checks record a build's session log header carries, keyed by the build sha a failed run of the commit checks refused," | B | E, LLR-343: "A failed-checks record identifies its build commit and summary" |
| "`failed_record`" | S | a binding name: docstring prose outside the body; the reader's name |
| "whether a build already has one," | F | stays: the form |
| "and `failed_rounds`" | S | a binding name: docstring prose outside the body; the count's name |
| "the count:" | F | stays: the form |
| "the distinct failed builds since the last verified `commit` record," | B | E, LLR-343: "the count uses distinct recorded build commits since the newest verified commit record" |
| "an unreadable log counting toward the cap, never away from it;" | B | E, LLR-343: "An unreadable session log counts as one failure" |
| "and `mechanical_close`" | S | a binding name: docstring prose outside the body; the close-shape reader's name |
| "the one close-shape reader," | C | leaves the body; a design note: one reader the peel and the adoption-record rule share; kept |
| "whose optional relink oracle (injected by the adoption-record rule) admits only the close's byte-exact inbound relinks outside `docs/work/`," | B | E, LLR-345: "each changed path outside the work-item folders exactly the inbound relink written by those moves as determined by the shared byte-exact relink reading" |
| "while the peel (`mechanical_close_peel`) calls it without that oracle." | B | M, LLR-207: "a no-renames changed-path stream lying wholly under the work registry" |
| "Pure functions plus thin reads through `kitlib.git`," | B | dropped as false of the code: the review-log reader also reads the reviewer dials from the process configuration file as the checkout holds it, not through git (through the kit's one reader of that table); every other read goes through git, and nothing writes (the D7 proposal below) |
| "so nothing here writes" | B | D7 proposed (docstring prose outside the body, pending the coordinator): "writes nothing" where the module only reads: checked, its git calls are cat-file, diff, log, ls-tree, merge-base, rev-parse and show, none of which writes an object or a ref, and its one file read (the reviewer dials) opens for reading; it opens nothing for writing and starts no other process; no consumer relies on it and no test drives it (slice 2's IF-017 kind) |
| "and nothing imports a sibling service —" | C | leaves the body; a design note about the module's imports; kept |
| "the verdict parser arrives as an ARGUMENT rather than an import," | B | M, LLR-207: "through a verdict parser the caller supplies" |
| "which is what keeps this leaf free of an edge back into the scoring layer." | C | leaves the body; rationale; kept as docstring prose |
| "Every function answers `None` where git had nothing to say" | F | stays: the form; the answer's none, for the calls that read git |
| "and NEVER decides what that means:" | B | M, LLR-207: "Readers treat unavailable repository answers according to their own fail-closed contract." |
| "the merge slot reads it as a refusal, the loop's review-owed derivation as "assume a round is owed", and both directions are toward more review." | C | leaves the body; the requestors' own behaviour; no promise of this seam; kept as docstring prose |
| "The contract this row exists to hold is the SINGULARITY — a second reader of round evidence anywhere else is a finding against this row." | C | leaves the body; a review instruction no checker reads; kept as docstring prose |

### 7.2 Group 6's rows and cases

**LLR-254** (CLARITY; detail 1,091 to 1,709 characters). Gains, from IF-228's
body: the template's example case (its id ending -000) is never among the
observation cases read; a checkpoint other than merge, release or stage-gate is
refused; an expiry is judged against the instant the caller gives, or the
current time when it gives none; each revision the decision reads is extracted
once, whatever the number of cases and inputs, and the inputs are asked of git
in bounded chunks with the answer unchanged; a revision that names no commit,
or a test-case registry at it that does not parse, is refused rather than read
as having nothing due; and the open items the drafts are suppressed by are the
rows the caller hands, or else the work registry as the checkout holds it.
**Cut as CLARITY**: "The checkpoint re-judge decision sits beside the
consolidation census, and the intake imports it." (where the code sits and who
imports it: a fact about this repository; the sentence's subject moves into the
next one). Every new clause sits within SR-215 (the checkpoints it names are
the three; a refusal of an unreadable revision is the fail-closed reading of
"Inputs and policy are read at the checkpoint revision"; the open items are
neither inputs nor policy), so no SR changes. Clause to test (TC-247;
`tests/test_rejudge.py` is module-tagged by TC-247, TC-248 and TC-306):

| Clause | Test |
|---|---|
| the decision reads the observation test cases at a given revision | `tests/test_rejudge.py::test_the_observation_cases_are_read_at_the_revision` |
| the template's example case, its id ending -000, never among them (new) | `tests/test_rejudge.py::test_the_observation_cases_are_read_at_the_revision` (`TC-000`, which reads Automated No, is not returned) |
| a case answers to the release or stage-gate checkpoint its trigger cell names, and to the merge checkpoint otherwise | `tests/test_rejudge.py::test_checkpoint_for_maps_explicit_triggers` (file, component and empty triggers and an absent case answer merge) |
| a checkpoint other than merge, release or stage-gate is refused (new) | `tests/test_rejudge.py::test_an_undeclared_checkpoint_is_refused` |
| which cases are due is read from the committed inputs and records at the revision | `tests/test_rejudge.py::test_inputs_are_read_at_the_revision_not_the_working_tree`; `tests/test_rejudge.py::test_an_uncommitted_policy_change_moves_nothing` |
| the cadence decision applies the configured closed-work-item floor and the declared trigger | `tests/test_rejudge.py::test_trigger_waits_for_closed_work_floor`; `tests/test_rejudge.py::test_floor_alone_does_not_fire_trigger`; `tests/test_rejudge.py::test_case_floor_can_raise_but_not_lower_default` |
| an expiry is judged against the instant the caller gives (new) | `tests/test_rejudge.py::test_an_expired_result_gets_one_draft` |
| or the current time when it gives none (new) | `tests/test_rejudge.py::test_with_no_instant_given_an_expiry_is_judged_against_the_clock` (new; the clock injected) |
| a case with no record, and an expired record, are due at once; neither waits for the floor | `tests/test_rejudge.py::test_first_judgement_and_expiry_bypass_trigger_and_floor`; `tests/test_rejudge.py::test_a_case_with_no_result_gets_one_draft`; `tests/test_rejudge.py::test_an_expired_result_gets_one_draft` |
| without a trigger, a changed input digest is due subject to the floor | `tests/test_rejudge.py::test_trigger_waits_for_closed_work_floor` (the empty-trigger case) |
| without inputs, only absence and expiry make a case due | `tests/test_rejudge.py::test_a_case_declaring_no_inputs_is_judged_by_expiry_and_absence_alone` |
| each revision the decision reads is extracted once, whatever the number of cases and inputs (new) | `tests/test_rejudge.py::test_one_snapshot_per_revision_whatever_the_case_count`; `tests/test_rejudge.py::test_a_result_judged_at_the_checkpoint_reuses_its_snapshot` |
| the inputs are asked of git in bounded chunks with the answer unchanged (new) | `tests/test_rejudge.py::test_the_pathspec_is_chunked_and_the_answer_is_unchanged` |
| a revision that names no commit, or a test-case registry at it that does not parse, is refused (new) | `tests/test_rejudge.py::test_a_revision_naming_no_commit_or_an_unparseable_registry_is_refused` (new) |
| the drafts draft each due case once, suppressing an open item by its typed cells, never by title | `tests/test_rejudge.py::test_an_open_item_found_by_its_typed_cells_suppresses_a_second_draft` |
| the open items are the rows the caller hands (new) | `tests/test_rejudge.py::test_the_rows_a_caller_hands_stand_in_for_the_work_registry` (new) |
| or else the work registry as the checkout holds it (new) | `tests/test_rejudge.py::test_an_open_item_found_by_its_typed_cells_suppresses_a_second_draft` (its items are written uncommitted and no rows are handed); the new test's second half |
| a draft names the case, the reason, the rubric and the changed inputs or the fired trigger | `tests/test_rejudge.py::test_a_changed_input_gets_one_draft_naming_the_case_and_the_input`; `tests/test_rejudge.py::test_trigger_waits_for_closed_work_floor` (the fired trigger and the rubric line) |
| its title carries the case id and the inputs-digest prefix | `tests/test_rejudge.py::test_a_changed_input_gets_one_draft_naming_the_case_and_the_input` |
| committed links are excluded by the observation writer's own link predicate | `tests/test_rejudge.py::test_a_committed_link_is_not_content`; `tests/test_rejudge.py::test_a_directory_link_to_itself_is_harmless`; `tests/test_rejudge.py::test_a_path_git_records_as_a_link_is_a_link_whatever_the_checkout_wrote` |
| no model runs | `tests/test_rejudge.py::test_no_agent_command_is_spawned` |

**LLR-313** (CLARITY; detail 4,445 to 4,941 characters: over 2,000). Gains,
from IF-288's and IF-289's bodies: the review brief states whether the round is
full-lane or narrow, its verdict destination lies under the scratch location,
and its test command runs the row's derived test set; each revision is resolved
to a full commit, so a root on no branch, a revision naming no commit and a base
outside the ancestry each refuse; each plan critique writes its coverage report,
and names its verdict path, under the scratch location; the planner's output
path lies under the scratch location; and the pass record's cited records must
pass the plan gate's own pass-record checks. Four clauses the row already
stated had no driving test its cases name (a review rubric rendered; the
critique render's unfilled-slot refusal; a spec declaring no Done-when; a first
critique's coverage failure at render) and one more (the pass record's passing
delta) none that isolated it: each now has a new test, red first. No clause is
cut and none is corrected. Every new clause sits within SR-146 (strictly filled
briefs), SR-235 (bound records) and SR-154, so no SR changes. Clause to test
(TC-333's tests carry its function tag; TC-419's are named by its evidence):

| Clause | Test |
|---|---|
| a review round accepts only a full-lane review with no prior findings or a narrow one naming the prior findings file | `tests/test_review_brief.py::test_a_narrow_round_names_the_findings_it_answers`; `tests/test_review_brief.py::test_a_narrow_round_without_findings_and_a_full_one_with_them_are_refused` |
| the review render strictly fills the shipped reviewer template with the specification and the lane range | `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` |
| and whether the round is full-lane or narrow (new) | `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` (`FULL-LANE`); `tests/test_review_brief.py::test_a_narrow_round_names_the_findings_it_answers` (`NARROW round`) |
| the scratch location | `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` (the basetemp and the ceiling under it) |
| an optional review rubric | `tests/test_review_brief.py::test_a_named_review_rubric_renders_in_the_brief` (new: no test rendered a present rubric) |
| a verdict destination under that scratch location (new) | `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` |
| its test command runs the row's derived test set (new) | `tests/test_review_brief_git.py::test_the_render_lists_the_derived_files`; `tests/test_review_brief.py::test_a_rendered_review_brief_carries_the_kit_clauses_and_the_lane_facts` |
| an empty derived set is a valid round, renders no test command and says the row touches no code | `tests/test_review_brief.py::test_an_empty_set_renders_no_pytest_line_and_says_why`; `tests/test_review_brief_git.py::test_an_empty_set_renders_no_pytest_line_and_says_why` |
| listed evidence and reported gaps render beside the test command | `tests/test_review_brief.py::test_the_sets_notes_render_beside_its_test_command` |
| the critique render strictly fills the shipped critique template with the specification and the named rubric | `tests/test_review_brief.py::test_the_scope_critique_carries_ruling_twos_questions_and_its_rubric` |
| both refuse a missing specification | `tests/test_review_brief.py::test_a_named_input_that_is_not_there_refuses` (the review); `tests/test_review_brief.py::test_the_critique_render_refuses_a_missing_spec` |
| an unreadable or empty named input | `tests/test_review_brief.py::test_an_empty_or_missing_named_input_refuses`; `tests/test_review_brief.py::test_a_named_input_that_is_not_there_refuses` |
| or an unfilled template slot, before a brief is written | `tests/test_review_brief.py::test_an_unfilled_slot_refuses_and_no_brief_is_written` (the review); `tests/test_review_brief.py::test_the_scope_critique_refuses_an_unfilled_slot_and_writes_no_brief` (new: no test drove the critique's half) |
| filing accepts only a verdict bound to the reviewed full commit | `tests/test_review_brief.py::test_a_malformed_review_is_refused_and_nothing_is_filed` (the `Reviewed` case) |
| after the shared reader accepts exactly one VERDICT line, in any case, in exactly the canonical form | `tests/test_review_brief.py::test_a_filed_coordinator_review_appears_in_the_rollup`; `tests/test_review_brief.py::test_a_malformed_review_is_refused_and_nothing_is_filed` |
| whose count matches the finding lines the scorer reads from declared-severity brackets | `tests/test_review_brief.py::test_a_bracketed_word_that_is_not_a_severity_never_refuses_a_filing`; `tests/test_review_brief.py::test_a_malformed_review_is_refused_and_nothing_is_filed` |
| and whose changes request names a finding | `tests/test_review_brief.py::test_a_malformed_review_is_refused_and_nothing_is_filed` (the `no finding` case) |
| a filed round takes the lane's next ordinal round file name | `tests/test_review_brief.py::test_a_filed_coordinator_review_appears_in_the_rollup`; `tests/test_review_brief_git.py::test_filing_a_review_exits_zero_and_writes_only_the_round_file` |
| filing writes only when the round reader reads the lane path back as the lane's scope | `tests/test_review_brief.py::test_a_filed_coordinator_review_appears_in_the_rollup`; `tests/test_review_brief_git.py::test_filing_a_review_exits_zero_and_writes_only_the_round_file` |
| the lane's commits are resolved on a branch, each revision to a full commit and the base an ancestor of the reviewed commit (full commit new) | `tests/test_review_brief_git.py::test_a_review_render_exits_zero_and_writes_only_the_brief` (abbreviated revisions render full); `tests/test_review_brief_git.py::test_the_command_line_refuses_a_lane_the_git_reads_reject` |
| so a root on no branch, a revision naming no commit and a base outside that ancestry each refuse (new) | `tests/test_review_brief_git.py::test_the_command_line_refuses_a_lane_the_git_reads_reject` (detached, not-a-commit, not-an-ancestor) |
| a first plan critique is bound to its named lane commit, includes coverage over the Done-when alone and opens with that commit | `tests/test_plan_filing.py::test_the_plan_critique_renders_over_the_committed_plan_and_its_coverage` |
| and refuses a missing rubric, plan or specification | `tests/test_plan_filing.py::test_the_plan_critique_refuses_a_missing_input_and_writes_nothing` |
| a missing or beyond delta | `tests/test_plan_filing.py::test_the_plan_critique_refuses_a_missing_input_and_writes_nothing` (beyond); `tests/test_plan_filing.py::test_a_plan_with_a_missing_or_beyond_delta_is_never_filed` |
| a coverage failure | `tests/test_plan_filing.py::test_the_first_plan_critique_refuses_a_plan_the_coverage_gate_fails` (new: the existing coverage test drives the pass form, not the critique) |
| or a third round | `tests/test_plan_filing.py::test_at_the_cap_a_recorded_dismissal_of_every_blocking_finding_passes` (a third critique refused) |
| a second plan critique is bound to its commit, covers the Done-when and the first critique's finding ids, never their text, and uses convergence stance | `tests/test_plan_filing.py::test_the_second_plan_critique_is_in_convergence_and_never_sees_the_first` |
| and refuses a revision leaving a first-critique finding neither covered nor excluded | `tests/test_plan_filing.py::test_the_second_critique_refuses_a_revision_that_misses_a_first_finding` |
| each plan critique writes its coverage report, and names its verdict path, under the scratch location (new) | `tests/test_plan_filing.py::test_the_plan_critique_writes_its_coverage_report_under_the_scratch_area` (new) |
| a single-plan brief strictly fills the shipped template with the specification, ordered Done-when clauses, registry references and one planner output path | `tests/test_plan_pass.py::test_the_planner_brief_carries_the_clauses_the_contract_and_the_delta_question`; `tests/test_plan_pass.py::test_the_planner_brief_names_each_input_by_its_registry` |
| the planner output path under the scratch location (new) | `tests/test_plan_pass.py::test_the_plan_command_names_the_planners_output_under_its_scratch_area` (new) |
| a revision labels the committed plan and the latest filed critique's findings as claims under judgement | `tests/test_plan_pass.py::test_the_revision_brief_asks_the_delta_question_again_and_labels_its_inputs` |
| it refuses a missing specification, plan or critique | `tests/test_plan_pass.py::test_the_planner_brief_refuses_a_missing_input` |
| a missing Done-when | `tests/test_plan_pass.py::test_the_planner_brief_refuses_a_spec_declaring_no_done_when` (new: no test drove it) |
| or an unfilled slot | `tests/test_plan_pass.py::test_the_planner_brief_refuses_an_unfilled_slot` |
| a critique record is filed only bound to an ancestor holding the plan, in the verdict form | `tests/test_plan_filing.py::test_a_critique_outside_the_verdict_format_is_refused_and_nothing_is_written`; `tests/test_plan_filing.py::test_a_filed_critique_exits_zero_and_writes_only_its_record` |
| a pass record is written only from committed cited records | `tests/test_plan_filing.py::test_the_pass_form_refuses_while_head_lacks_the_critique_it_cites`; `tests/test_plan_filing.py::test_at_the_cap_an_uncommitted_dispute_verdict_is_refused`; `tests/test_plan_filing.py::test_the_pass_form_reads_a_committed_critique_through_line_ending_conversion` |
| that the plan gate's own pass-record checks accept (new) | `tests/test_plan_filing.py::test_a_pass_record_is_refused_once_the_plans_delta_reads_beyond` (new); `tests/test_plan_filing.py::test_a_first_change_request_allows_one_revision_and_never_passes` |
| passing plan coverage | `tests/test_plan_filing.py::test_a_plan_the_coverage_gate_fails_never_passes` |
| and a passing delta | `tests/test_plan_filing.py::test_a_pass_record_is_refused_once_the_plans_delta_reads_beyond` (new: no test isolated the delta) |
| after an acceptance or an accepted dismissal of every blocking and major second-round finding | `tests/test_plan_filing.py::test_a_minor_only_change_request_passes`; `tests/test_plan_filing.py::test_at_the_cap_a_recorded_dismissal_of_every_blocking_finding_passes`; `tests/test_plan_filing.py::test_at_the_cap_anything_but_a_recorded_dismissal_is_refused`; `tests/test_plan_filing.py::test_at_the_cap_two_blocking_findings_with_one_dismissed_are_refused` |
| at the cap, a dispute findings file only from the committed second critique, each blocking and major finding under its position's id, verbatim, with a declared position | `tests/test_plan_filing.py::test_at_the_cap_a_major_after_a_minor_is_disputed_under_its_own_number` |
| it refuses another identifier set or an existing file | `tests/test_plan_filing.py::test_the_dispute_findings_file_refuses_ids_other_than_the_blocking_ones`; `tests/test_plan_filing.py::test_the_dispute_findings_file_is_never_written_over_an_existing_one` |
| the second plan critique's brief never carries the first's verdict or any finding's text | `tests/test_plan_filing.py::test_the_second_plan_critique_is_in_convergence_and_never_sees_the_first` |
| ordinary by default, with no stance line; convergence one fixed line after the range | `tests/test_review_brief.py::test_a_convergence_round_renders_the_one_fixed_stance_line`; `tests/test_review_brief.py::test_an_absent_stance_renders_the_ordinary_round`; `tests/test_review_brief.py::test_a_convergence_brief_carries_the_stance_and_its_marking` |
| refusing a narrow scope or unknown stance before writing a brief | `tests/test_review_brief.py::test_a_narrow_round_refuses_the_convergence_stance` |
| an ordinary reading scope reads the decisions record and filed plan critiques; a convergence scope excludes both | `tests/test_review_brief.py::test_only_a_convergence_brief_leaves_the_decisions_record_and_critiques_out_of_its_reading_scope`; `tests/test_review_brief_git.py::test_an_ordinary_review_reads_the_decisions_record` |
| a convergence render refuses a template whose reading-scope command lacks the exclusion exactly once | `tests/test_review_brief.py::test_only_a_convergence_brief_leaves_the_decisions_record_and_critiques_out_of_its_reading_scope` (the bare template) |
| the scope critique names the five registries, marking an absent one | `tests/test_review_brief.py::test_the_scope_critique_names_the_registries_beside_the_spec`; `tests/test_review_brief.py::test_the_scope_rubric_names_every_registry_the_critique_brief_renders` |
| the single-plan brief and scope critique render their registry lines from one declared set | `tests/test_plan_pass.py::test_the_planner_brief_names_each_input_by_its_registry`; `tests/test_review_brief.py::test_the_scope_critique_names_the_registries_beside_the_spec` (one line shape, label and path, the same absence mark) |
| a plan critique ties every severity class to reachability; a rare or contrived path is minor at most | `tests/test_plan_filing.py::test_the_plan_critique_brief_ties_severity_to_reachability` |
| its confirming round's new finding is blocking only when a reachable fail-open, data-loss or Done-when gap | `tests/test_plan_filing.py::test_the_second_plan_critique_is_in_convergence_and_never_sees_the_first` |
| a convergence-tagged finding line is filed and counted as one finding | `tests/test_review_brief.py::test_a_convergence_tagged_finding_files_with_its_count_unchanged` |
| exit 0 when it writes a brief or files a review, a critique, a dispute findings file or a pass record | `tests/test_review_brief_git.py::test_a_review_render_exits_zero_and_writes_only_the_brief`; `tests/test_plan_pass.py::test_the_plan_command_names_the_planners_output_under_its_scratch_area` (new); `tests/test_review_brief_git.py::test_filing_a_review_exits_zero_and_writes_only_the_round_file`; `tests/test_plan_filing.py::test_a_filed_critique_exits_zero_and_writes_only_its_record`; `tests/test_plan_filing.py::test_the_dispute_findings_file_refuses_ids_other_than_the_blocking_ones` (its exit 0); `tests/test_plan_filing.py::test_the_pass_form_refuses_while_head_lacks_the_critique_it_cites` (its exit 0) |
| and 2 when it refuses, writing no requested brief or record | `tests/test_review_brief_git.py::test_the_command_line_refuses_a_lane_the_git_reads_reject`; `tests/test_plan_pass.py::test_the_command_writes_nothing_when_the_brief_refuses`; `tests/test_plan_filing.py::test_the_plan_critique_refuses_a_missing_input_and_writes_nothing` |

**Cases amended** (text only, each `Accepted`): **TC-247**'s method (797 to
1,436 characters) now states the example case left out, the instant injected
when none is given, the open items read from the rows handed or the checkout's
registry, the refused checkpoint, revision and registry, and the once-per-revision
and chunked reads; "checkpoint_drafts", a function name, is scrubbed. **TC-333**'s
method (2,564 to 2,280) drops its list of sixteen test function names (the
behaviours it ran are stated in the sentences that follow it) and states the
scope, the verdict destination, the test command and the rubric in the review
brief, the critique's unfilled-slot refusal, the plan command's exit 0 and output
path, the missing-Done-when refusal, and in the full suite the first critique's
coverage refusal, the coverage report under the scratch area and the beyond
delta's pass refusal; its expected (2,920 to 3,436) states the same results, and
the backticks around the canonical verdict line are dropped. TC-419 already
states "renders the derived set", the test command's new clause, so it is
unchanged. No case states a clause another row owns.

The constraining rows this group does **not** amend (every clause of their
bodies M, E, F, S, C, X or D7): **LLR-046** (IF-046, IF-047, IF-160), **LLR-207**
(IF-175; 7,799 characters, left whole: its clauses took 18 M, and IF-175's other
behaviour lands in LLR-208, LLR-262, LLR-341, LLR-343 and LLR-345, none amended),
**LLR-314** (IF-290, IF-322).

### 7.3 Group 6's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a named review rubric is never rendered | `test_a_named_review_rubric_renders_in_the_brief` | `AssertionError: assert 'review rubric for this round: `docs/rubrics/review.md`' in 'You are an INDEPENDENT reviewer launched by the unattended coordin` | 1 failed in 0.37s |
| the scope critique fills its template by plain replacement, leaving a slot unfilled | `test_the_scope_critique_refuses_an_unfilled_slot_and_writes_no_brief` | `Failed: DID NOT RAISE PromptError` | 1 failed in 0.32s |
| a spec declaring no Done-when renders an empty clause list | `test_the_planner_brief_refuses_a_spec_declaring_no_done_when` | `Failed: DID NOT RAISE BriefError` | 1 failed in 0.36s |
| the planner's output path is composed without the scratch area | `test_the_plan_command_names_the_planners_output_under_its_scratch_area` | `assert '`D:/rt1025/bt/brk3/test_the_plan_command_names_th0/scratch/WI-950-plan.md`' in "You are the PLANNER for one claimed work item, WI-950 â€” A ro` | 1 failed in 0.33s |
| a plan critique over a plan the coverage gate fails renders anyway | `test_the_first_plan_critique_refuses_a_plan_the_coverage_gate_fails` | `AssertionError: assert 0 == 2` | 1 failed in 2.44s |
| the coverage report is written beside the scratch area | `test_the_plan_critique_writes_its_coverage_report_under_the_scratch_area` | `AssertionError: assert False` | 1 failed in 2.45s |
| the pass-record checks let a beyond delta through | `test_a_pass_record_is_refused_once_the_plans_delta_reads_beyond` | `AssertionError: Regex pattern did not match.` | 1 failed in 3.93s |
| a revision that names no commit is passed on unresolved | `test_a_revision_naming_no_commit_or_an_unparseable_registry_is_refused` | `Failed: DID NOT RAISE RejudgeError` | 1 failed in 3.07s |
| an unparseable test-case registry reads as holding no case | `test_a_revision_naming_no_commit_or_an_unparseable_registry_is_refused` | `Failed: DID NOT RAISE RejudgeError` | 1 failed in 3.54s |
| the rows a caller hands are ignored for the checkout's work registry | `test_the_rows_a_caller_hands_stand_in_for_the_work_registry` | `AssertionError: assert {'TC-002', 'TC-003'} == {'TC-003'}` | 1 failed in 3.15s |
| with no instant given, expiry is judged at a fixed past instant | `test_with_no_instant_given_an_expiry_is_judged_against_the_clock` | `AssertionError: assert {} == {'TC-002': 'r...sult expired'}` | 1 failed in 3.78s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 6 commit" -->

### 7.4 Group 6's items for the coordinator

- **D7 proposed** (kept as docstring prose, "pending the coordinator's ruling"):
  - IF-228 "streamed": how the archive travels (through a pipe, never held in
    memory whole); a design note no consumer observes and no test drives.
    Checked true: the archive is read member by member from the git process's
    output stream.
  - IF-290 "no file read, no git, no process.": purity (slice 2's IF-199 kind).
    Checked true: the dispute module imports only the regular-expression and
    TOML parsers, and each function works on the strings it is handed (the TOML
    parse of the findings text, line splits, partitions, pattern matches); no
    file is opened, no git runs, no process starts.
  - IF-175 "(and its pure half `fold_listing`)": purity of the listing fold.
    Checked true: it folds the entries it is handed with SHA-256, its one call
    the record-path test, a byte comparison; no git, file or process. The
    identity tests call it over synthetic listings with no repository, which
    shows the purity rather than asserting it; stating it would amend LLR-207
    (7,799 characters, and TC-205's 8,000-character method names code).
  - IF-175 "so nothing here writes": "writes nothing" where the module only
    reads (slice 2's IF-017 kind). Checked true: its git calls are cat-file,
    diff, log, ls-tree, merge-base, rev-parse and show, none of which writes an
    object or a ref; its one file read (the reviewer dials, through the kit's
    one reader of that table) opens for reading; nothing is opened for writing
    and no other process starts.
- **X (false of the code, dropped; the code's behaviour beside it)**:
  - IF-046 "returns the mechanical [0,1] components and their family breakdown":
    the scoring call returns one number from 0 to 1, the mean of the components
    it has; the loop's scoring pass assembles any family breakdown itself.
  - IF-047 "which is the only line a reader parses": the verdict parse also
    reads every finding line and the optional model header, and the filing check
    reads the opening line naming the reviewed commit; the verdict line is the
    only machine line, not the only line read.
  - IF-228 "Every call reads git only": the drafts' open-item guard reads the
    work registry as the checkout holds it when no rows are handed (LLR-254 now
    states it), and each judging call writes a scratch directory it extracts the
    revision into; the cases, records, policy and inputs are read through git.
  - IF-175 "Pure functions plus thin reads through `kitlib.git`": the review-log
    reader also reads the reviewer dials from the process configuration as the
    checkout holds it, not through git. No other docstring or comment in the
    module repeats the claim.
- **CLARITY cut made**: LLR-254's "sits beside the consolidation census, and the
  intake imports it" (a fact about where the code sits and who imports it).
- **SR amendments needed**: none. No new clause narrows its parent: LLR-254's
  under SR-215 adds a refusal of what cannot be read, the example row's
  exclusion and the open items' source (open items are neither inputs nor
  policy, which SR-215 reads at the revision); LLR-313's under SR-146, SR-154 and
  SR-235 add where a brief's paths lie and a refusal of an unresolvable lane.
  The sitting may read "the open items ... as the checkout holds it" beside
  SR-215's "Inputs and policy are read at the checkpoint revision"; they do not
  conflict.
- **Obligations brought back**: none.
- **E rows quoted, not touched**: LLR-208 (IF-175's rollup directory), LLR-233
  (IF-228's Automated cell and input paths), LLR-262 (IF-175's committed rounds,
  ranges and scope rule), LLR-341 (IF-288's and IF-289's record search, IF-175's
  review walk), LLR-343 (IF-175's failed-checks record and count), LLR-345
  (IF-175's relink oracle). LLR-262 and LLR-208 name code in their own text
  (a log header's literal, a path, a flag); a slice that amends one must scrub it.
- **Requestor behaviours classed C**: IF-046's loop import and merge-slot use;
  IF-175's merge slot and loop reading an absent answer.
- **Found, not fixed**:
  - `rejudge.py`'s module docstring says "This module drafts and writes nothing";
    it writes a scratch directory per judged revision (removed after), and files
    nothing. True in the sense meant (it files nothing); not reworded.
  - TC-205's method names code (the peel and close functions, the loop's round
    completion, the bookkeeping commit producer); untouched because LLR-207 is
    not amended. A slice that amends LLR-207 or TC-205 must scrub it.
  - TC-333's expected keeps "Per-commit brief renders and their stated refusals
    remain in the smoke tier", a fact about test tiering rather than behaviour;
    left as the accepted text had it.
- **Pins**: no test copies the live registry and edits one of this group's
  cells (the only test files naming these interfaces, `tests/test_frame_context.py`
  and `tests/test_agent_loop_policy.py`, name the ids, not the cells). No test
  pins these bodies' prose or line numbers. `review_brief.py`'s `--help` prints
  its whole module docstring (`description=__doc__`), so IF-288's and IF-289's
  contract paragraphs change in that help (the RESYNC entry's help-text
  sentence); the other four modules build no help from their docstring
  (`score_reviews.py` prints a fixed description; the verdict, dispute and
  re-judge modules have no command line of their own). No body here has a
  template or dogfood twin.
- **Tiers**: `tests/test_rejudge.py` and `tests/test_plan_filing.py` are in
  `tests/conftest.py`'s `SLOW_MODULES`; the four new tests in
  `tests/test_review_brief.py` and `tests/test_plan_pass.py` join the smoke tier.

## 8. Group 7: intake, Done-when, decisions, the plan gate and adoption

### 8.1 The bodies

#### IF-229 (cli, CMP-008; LLR-255) in `project-trajectory/scripts/intake.py`

Old body:

    the release checkpoint, as a command.
    `intake.py [--root <dir>] rejudge --checkpoint release [--rev <commit>]`
    files, as one bookkeeping commit, one queued `rejudge` adjudication row
    per observation test case due at the commit (HEAD by default) that has no
    open re-judge row, and exits 0 naming how many it minted; a refusal (an
    unresolvable commit, a dirty path inside the mint's scope, any mint
    refusal) mints nothing, prints `intake: <reason>` to stderr and exits 1.
    An uncommitted edit outside the mint's scope is neither committed nor
    discarded. The release checklist names this command as a required item.
    `release` is the only checkpoint it accepts: the merge checkpoint runs only
    inside the merge slot, once per merged work item.

New form (the generated cell, joined): the root option taking a directory, given before the command; the re-judge command, with its required checkpoint option taking release or stage-gate and its revision option taking a commit

| Clause | Class | Disposition |
|---|---|---|
| "the release checkpoint, as a command." | C | leaves the body; what the seam is |
| "`intake.py [--root <dir>] rejudge --checkpoint release [--rev <commit>]`" | F | stays: the form; the argument grammar, its checkpoint values as the parser takes them: release or stage-gate |
| "files, as one bookkeeping commit," | B | E, LLR-151: "The shared bookkeeping commit, the one trunk-side write the claim and the intake mint both make" |
| "one queued `rejudge` adjudication row" | B | M, LLR-255: "The re-judge mint files them through the mint path" |
| "per observation test case due at the commit" | B | E, LLR-254: "Which cases are due is read from the committed inputs and records at the revision" |
| "(HEAD by default)" | B | A-T, LLR-255 gains "The command judges the commit it is given, else HEAD."; driven by `tests/test_rejudge.py::test_the_release_subcommand_mints_for_an_expired_result_once`; `tests/test_rejudge.py::test_stage_gate_trigger_is_filed_through_the_cli_not_at_merge`; the release test passes no commit and is answered at HEAD; the stage-gate test passes one; the module is tagged by TC-248 |
| "that has no open re-judge row," | B | E, LLR-254: "The checkpoint's drafts draft each due case once, suppressing an open item by its typed Brief and Adjudicates cells, never by title" |
| "and exits 0 naming how many it minted;" | B | M, LLR-255: "The command exits 0 naming how many rows it minted" |
| "a refusal (an unresolvable commit," | B | A-N, LLR-255 gains "a commit it cannot resolve and a mint refusal each mint nothing, print the reason on standard error, prefixed with the intake's name, and exit 1"; driven by `tests/test_rejudge.py::test_a_commit_the_rejudge_command_cannot_resolve_mints_nothing_and_exits_1`; breakage: a commit the re-judge check cannot resolve reads as nothing due |
| "a dirty path inside the mint's scope," | B | E, LLR-151: "and refuses by name a dirty path inside it before writing anything" |
| "any mint refusal) mints nothing," | B | M, LLR-255: "a commit it cannot resolve and a mint refusal each mint nothing" |
| "prints `intake: <reason>` to stderr" | B | A-N, LLR-255 (the clause added for IF-229's unresolvable commit: the reason on standard error, prefixed with the intake's name); driven by `tests/test_rejudge.py::test_a_commit_the_rejudge_command_cannot_resolve_mints_nothing_and_exits_1`; breakage: a refused standard-error line loses the intake's name |
| "and exits 1." | B | M, LLR-255: "and exit 1" |
| "An uncommitted edit outside the mint's scope is neither committed nor discarded." | B | A-T, LLR-255 gains "Filing goes through the mint path's staging, which stages and restores only what it wrote, so an uncommitted edit outside the mint's scope is neither committed nor discarded."; driven by `tests/test_rejudge.py::test_the_release_subcommand_mints_for_an_expired_result_once`; the row's earlier clause said the staging "has to stage and restore only what it wrote before this runs in a checkout holding uncommitted edits"; it is restated as what the staging does |
| "The release checklist names this command as a required item." | B | M, LLR-255: "carries a required item naming the release command" |
| "`release` is the only checkpoint it accepts:" | B | dropped as false of the code: the command accepts the release and the stage-gate checkpoints (the parser's choices are every checkpoint but the merge one) and refuses only the merge checkpoint, as LLR-255 states ("given the stage-gate checkpoint the stage-gate-preparation entry"); tests/test_rejudge.py::test_stage_gate_trigger_is_filed_through_the_cli_not_at_merge files through it |
| "the merge checkpoint runs only inside the merge slot, once per merged work item." | B | M, LLR-255: "and the command refuses a merge checkpoint, which only the merge slot runs" |

#### IF-243 (cli, CMP-008; LLR-264) in `project-trajectory/scripts/intake.py`

Old body:

    the consolidation census, as a command.
    `intake.py [--root <dir>] consolidate [--dry-run]` prints the census's
    candidate set, its digests and its pre-filter findings, then mints the one
    queued `consolidate` adjudication row through the mint's bookkeeping commit
    and exits 0; with `--dry-run` it mints nothing. When the census proposes
    nothing it prints the census's reason and exits 0, because nothing to
    consolidate is the healthy answer; a mint refusal prints
    `intake: <reason>` to stderr and exits 1.

New form (the generated cell, joined): the root option taking a directory, given before the command; the consolidation command, with its dry-run flag taking no value

| Clause | Class | Disposition |
|---|---|---|
| "the consolidation census, as a command." | C | leaves the body; what the seam is |
| "`intake.py [--root <dir>] consolidate [--dry-run]`" | F | stays: the form; the argument grammar |
| "prints the census's candidate set, its digests and its pre-filter findings," | B | M, LLR-264: "Otherwise it prints the candidate set, its Digests pair and each pre-filter finding" |
| "then mints the one queued `consolidate` adjudication row" | B | E, LLR-210: "The queue-overlap pre-filter's judgement half, as a producer of one adjudication row rather than a warn." |
| "through the mint's bookkeeping commit" | B | E, LLR-151: "The shared bookkeeping commit, the one trunk-side write the claim and the intake mint both make" |
| "and exits 0;" | B | M, LLR-264: "then mints the one row through the mint and exits 0" |
| "with `--dry-run` it mints nothing." | B | M, LLR-264: "Its dry run prints the same census and mints nothing." |
| "When the census proposes nothing it prints the census's reason and exits 0," | B | M, LLR-264: "When the census proposes nothing it prints the census's reason on standard output and exits 0." |
| "because nothing to consolidate is the healthy answer;" | C | leaves the body; rationale |
| "a mint refusal prints `intake: <reason>` to stderr and exits 1." | B | A-T, LLR-264 gains "a mint refusal prints its reason on standard error, prefixed with the intake's name, and exits 1"; driven by `tests/test_intake.py::test_a_refused_consolidation_mint_says_why_on_stderr_and_exits_1`; the row said "prints on standard error"; the test asserts the line opens with the intake's name; TC-260 already states it ("its reason on stderr prefixed") |

#### IF-244 (cli, CMP-008; LLR-265) in `project-trajectory/scripts/intake.py`

Old body:

    the merge-slot intake, re-run by hand.
    `intake.py [--root <dir>] sweep [--before <sha>] [--after <sha>]
    [--branch <label>] [--with-terminal | --merged WI-###[;WI-###]]` mints what
    a landed merge owed, as one bookkeeping commit, idempotent by exact-title
    dedup. A range judges the diff triggers and the merge checkpoint at
    `--after`; `--merged` adds the closes of exactly the named rows, each
    outcome read from the one terminal folder holding it, which is what a merge
    made outside the slot owes, and needs a range of two different commits and
    the `--branch` the merge landed from, whose claim the Done-when check reads
    (a row with no claim there is named on stderr); `--with-terminal`, or no
    range at all, judges every close on file. A `--merged` row no single
    terminal folder holds, a `--merged` without its range or branch, or any
    mint refusal, mints nothing and exits 1 with `intake: <reason>`.

New form (the generated cell, joined): the root option taking a directory, given before the command; the sweep command, with its before and after options each taking a commit, its branch option taking a label, and either the terminal-scan flag, taking no value, or the merged option taking work-item ids joined by semicolons, never both

| Clause | Class | Disposition |
|---|---|---|
| "the merge-slot intake, re-run by hand." | C | leaves the body; what the seam is |
| "`intake.py [--root <dir>] sweep [--before <sha>] [--after <sha>] [--branch <label>] [--with-terminal \| --merged WI-###[;WI-###]]`" | F | stays: the form; the argument grammar and its one exclusion |
| "mints what a landed merge owed," | B | M, LLR-265: "runs the merge slot's intake over the range with an outcomes map holding exactly the named rows" |
| "as one bookkeeping commit," | B | E, LLR-151: "The shared bookkeeping commit, the one trunk-side write the claim and the intake mint both make" |
| "idempotent by exact-title dedup." | B | M, LLR-265: "Idempotent by the mint's exact-title dedup, like every sweep." |
| "A range judges the diff triggers and the merge checkpoint at `--after`;" | B | M, LLR-265: "beside the range's diff triggers (the amendment and first-acceptance rows) and the merge checkpoint's re-judge drafts at the range's later end" |
| "`--merged` adds the closes of exactly the named rows," | B | M, LLR-265: "runs the merge slot's intake over the range with an outcomes map holding exactly the named rows" |
| "each outcome read from the one terminal folder holding it," | B | M, LLR-265: "each one's outcome is read from the one terminal folder holding its spec (complete, partial or cancelled)" |
| "which is what a merge made outside the slot owes," | C | leaves the body; rationale |
| "and needs a range of two different commits and the `--branch` the merge landed from," | B | M, LLR-265: "the sweep refuses it without both range ends, when the two name one commit, and without the branch" |
| "whose claim the Done-when check reads" | B | M, LLR-265: "The branch is the claim identity the Done-when check reads" |
| "(a row with no claim there is named on stderr);" | B | M, LLR-265: "and one whose claim is not there gets one standard-error line naming the row, the branch and why the check did not run" |
| "`--with-terminal`, or no range at all, judges every close on file." | B | A-T, LLR-265 gains "a range asking for the terminal scan judges every close on file beside the range"; driven by `tests/test_intake.py::test_with_terminal_asks_the_terminal_scan_back`; `tests/test_intake.py::test_a_bare_sweep_still_walks_the_terminal_folders`; the bare sweep's half was stated ("the bare sweep still judges every close on file"); the range's terminal scan was not; its test gains TC-261's tag |
| "A `--merged` row no single terminal folder holds," | B | M, LLR-265: "A named row in no terminal folder, or in more than one, refuses the whole sweep by name and mints nothing." |
| "a `--merged` without its range or branch," | B | M, LLR-265: "a refusal of a named-row sweep, for its range, its branch or a row's terminal folder" |
| "or any mint refusal," | B | A-N, LLR-265 gains "and a refusal of any sweep's mint each mint nothing and exit 1 with the reason on standard error, prefixed with the intake's name"; driven by `tests/test_intake.py::test_a_sweep_whose_mint_refuses_mints_nothing_and_exits_1_saying_why`; breakage: a sweep's mint refusal exits 0 |
| "mints nothing and exits 1 with `intake: <reason>`." | B | A-N, LLR-265 (the clause added for IF-244's mint refusal: each mints nothing and exits 1 with the reason on standard error, prefixed with the intake's name); driven by `tests/test_intake.py::test_a_sweep_whose_mint_refuses_mints_nothing_and_exits_1_saying_why`; breakage: a refused standard-error line loses the intake's name |

#### IF-242 (call, CMP-008; LLR-262) in `project-trajectory/scripts/kitlib/done_when.py`

Old body:

    a spec's Done-when as comparable items. `items` / `has_done_when`
    read a spec text; `changes` compares a claim-time text with a later one
    and returns `("changed", claim item)` / `("added", later item)` pairs;
    `describe` renders them as the lines the reviewer's brief and the minted
    adjudication both quote; `claimed_text` reads the claim-time copy out of
    git at a rev. Pure functions plus one thin read through `kitlib.git`; an
    unreadable claim copy is None, and each caller says what that means.

New form (the generated cell, joined): request: a specification's text; or a claim-time specification text and a later one; or the changes found; or a repository root, a revision, a branch and a work-item id; answer: the text's Done-when items in order, or whether it has any; each claim-time item no later item carries, marked changed, then each later item carrying none, marked added; one quoted line per change; or the claim-time copy's text, none when it is absent or cannot be read

| Clause | Class | Disposition |
|---|---|---|
| "a spec's Done-when as comparable items." | F | stays: the form; what the answer is |
| "`items` / `has_done_when`" | S | a binding name: docstring prose outside the body |
| "read a spec text;" | F | stays: the form; the request and the answer's kind; what an item is is LLR-262's |
| "`changes`" | S | a binding name: docstring prose outside the body |
| "compares a claim-time text with a later one" | B | M, LLR-262: "The comparison reads a claim-time text against a later one after stripping ticks, strikethrough and whitespace" |
| "and returns `("changed", claim item)` / `("added", later item)` pairs;" | B | M, LLR-262: "and every claim-time item not carried is reported as changed and every later item carrying none as added" |
| "`describe`" | S | a binding name: docstring prose outside the body |
| "renders them as the lines" | F | stays: the form; the answer: one quoted line per change |
| "the reviewer's brief" | B | M, LLR-262: "When a review round is composed, the brief gains a block quoting each change between the spec in the lane's active directory at the lane's base and the lane's own copy." |
| "and the minted adjudication both quote;" | B | M, LLR-262: "with Adjudicates naming the closed work item and Context quoting each change" |
| "`claimed_text`" | S | a binding name: docstring prose outside the body |
| "reads the claim-time copy out of git at a rev." | F | stays: the form; the request (root, revision, branch, item) and the answer |
| "Pure functions plus one thin read through `kitlib.git`;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted (slice 2's IF-199, slice 3's section 17); checked: the four text calls reach only the registry's Done-when section reader and string normalization (no file, git, environment or write call in their closure), and the claim-copy read reaches git alone, a lossless tree listing and one show, through the kit's git helpers; no consumer relies on it and no test drives it |
| "an unreadable claim copy is None," | F | stays: the form; the answer: none when the copy is absent or cannot be read |
| "and each caller says what that means." | C | leaves the body; the requestors' own behaviour (LLR-262 and LLR-307 state what each hold point and the merge-time mint do with it) |

#### IF-286 (call, CMP-008; LLR-307) in `project-trajectory/scripts/kitlib/done_when.py`

Old body:

    a Done-when change's blessing. `digest(wi_id, claimed,
    current)` binds the current items, each claim-time item it only ticks or
    evidences read as that item; `covering(root, rev)` reads every bound
    verdict line (`DONE-WHEN: <outcome> ... digest=<d>`) under the review
    records and every owner-ruled `done_when` digest in the decisions records,
    at a commit or (rev None) the index; `blessing_owed(root, rev, wi_id,
    claimed, current)` is None when nothing changed or a covering verdict or
    ruling binds the text, else `(digest, changes)` (`blessing` also returns
    the covering entry, for the merge-time mint); `lane_hold(root, rev,
    base, branch, wi_ids)` is the hold reason for a lane's tree, or None. An
    unreadable tree reads as uncovered: the hold fails closed.
    `staged_hold(root, current_branch, trunk_name, lane_base, relinked)` is
    the hold for the commit being made (WI-921): each claim-copy change its
    index delta carries (`classify_delta`: any entry but a lone `A`) is
    judged by `lane_hold` - on the claim's own branch only a close, against
    the lane's integration base; on trunk every change, close or not,
    against HEAD, the commit's parent; elsewhere a close, against HEAD. The
    trunk is asked for once whenever a change is listed, so an undeclared
    trunk refuses every listed change, and never for a delta listing none. One
    change is not a change (WI-925): a claim copy's lone modification whose
    staged bytes are exactly the inbound relink of the spec moves out of
    `active/` the same delta carries, as the injected `relinked(old, new,
    path, remap)` oracle reads it (the caller passes
    `spec_move.exact_relink`; this module imports no script); a real edit
    beside the relink, an unreadable blob or bytes that are not UTF-8 stay
    a change. An index delta or a current branch git cannot read holds,
    naming why; off a git work tree nothing is judged. `staged_changes(root)`
    is `(changes, why)`, so no caller reads an unreadable delta as no
    change. Every path the reader classifies or looks up is read losslessly
    (`kitlib.git.git_paths`), so a path git would quote is judged like any
    other.

New form (the generated cell, joined): request: a work-item id with its claim-time and current specification texts; or a repository root with a commit, or none for the index; or a root, a commit or the index, a work-item id and the two texts; or a root, a commit or the index, the lane's claim base, its branch and work-item ids; or a root with readers of the current branch, the trunk's name and the lane's integration base, and a relink reader; or a root alone; answer: the digest binding the current items; or each digest a recorded Done-when verdict or an operator ruling in that tree binds, with its outcome and where it is; or none when nothing changed or a verdict or ruling binds the text, else the digest and the changes, the covering entry beside them for the merge-time mint; or the lane tree's hold reason, or none; or the hold reason for the commit being made, or none; or the claim-copy changes the index carries, with the reason they cannot be read

| Clause | Class | Disposition |
|---|---|---|
| "a Done-when change's blessing." | F | stays: the form; what the seam is |
| "`digest(wi_id, claimed, current)`" | S | a binding name: docstring prose outside the body |
| "binds the current items, each claim-time item it only ticks or evidences read as that item;" | B | M, LLR-307: "The blessing reads each current Done-when item that only ticks or evidences a claim-time item as that claim-time item, and its digest binds the work-item id and those items as sha256: and 16 hex characters." |
| "`covering(root, rev)`" | S | a binding name: docstring prose outside the body |
| "reads every bound verdict line (`DONE-WHEN: <outcome> ... digest=<d>`) under the review records" | B | M, LLR-307: "The cover reads verdict lines under the review records only through the one recorded-verdict reader" |
| "and every owner-ruled `done_when` digest in the decisions records," | B | M, LLR-307: "An operator-confirmed or operator-overruled decision entry carrying that digest also covers" |
| "at a commit or (rev None) the index;" | F | stays: the form; the request: a commit, or none for the index |
| "`blessing_owed(root, rev, wi_id, claimed, current)`" | S | a binding name: docstring prose outside the body |
| "is None when nothing changed or a covering verdict or ruling binds the text, else `(digest, changes)`" | B | M, LLR-307: "A blessing is owed when a readable current specification differs from a readable claim and has no cover" |
| "(`blessing` also returns the covering entry, for the merge-time mint);" | S | a binding name: docstring prose outside the body; the second call's name; the covering entry is in the form's answer |
| "`lane_hold(root, rev, base, branch, wi_ids)` is the hold reason for a lane's tree, or None." | B | M, LLR-307: "the lane hold compares a lane's claim at its base with its current or closed copy at the requested revision" |
| "An unreadable tree reads as uncovered: the hold fails closed." | B | M, LLR-307: "an unreadable claim, unreadable current copy, or claimed row with no current active or closed specification holds naming why" |
| "`staged_hold(root, current_branch, trunk_name, lane_base, relinked)`" | S | a binding name: docstring prose outside the body |
| "is the hold for the commit being made (WI-921):" | F | stays: the form; the answer; the work-item citation leaves |
| "each claim-copy change its index delta carries (`classify_delta`: any entry but a lone `A`)" | B | M, LLR-307: "For the commit being made, a staged entry for a claimed specification other than a lone addition is a change" |
| "is judged by `lane_hold` -" | S | a binding name: docstring prose outside the body; the call it judges through |
| "on the claim's own branch only a close, against the lane's integration base;" | B | M, LLR-307: "On the claim's own branch, only a close is judged against the lane's integration base" |
| "on trunk every change, close or not, against HEAD, the commit's parent;" | B | M, LLR-307: "on the declared trunk, the branch the policy home names, in any worktree, every listed change is judged against the commit's parent" |
| "elsewhere a close, against HEAD." | B | M, LLR-307: "elsewhere, only a close is judged against the current commit" |
| "The trunk is asked for once whenever a change is listed," | B | M, LLR-307: "The trunk is read once whenever a claim-copy change is listed" |
| "so an undeclared trunk refuses every listed change," | B | M, LLR-307: "an undeclared trunk holds every listed change naming the declaration" |
| "and never for a delta listing none." | B | M, LLR-307: "while a delta listing no claim-copy change never reads it" |
| "One change is not a change (WI-925):" | C | leaves the body; a framing and a work-item citation |
| "a claim copy's lone modification whose staged bytes are exactly the inbound relink of the spec moves out of `active/` the same delta carries," | B | M, LLR-307: "A claimed specification's lone modification is not a change when its staged bytes are exactly the inbound link redirect caused by another specification's move from active into a terminal home that the same staged change carries" |
| "as the injected `relinked(old, new, path, remap)` oracle reads it (the caller passes `spec_move.exact_relink`; this module imports no script);" | S | a binding name: docstring prose outside the body; the injected reader's signature and the caller's binding; the import note is a layering fact the import-layer rules hold |
| "a real edit beside the relink, an unreadable blob or bytes that are not UTF-8 stay a change." | B | M, LLR-307: "any other modification, a real edit beside the redirect, an unreadable blob, or bytes that are not UTF-8 is a change" |
| "An index delta or a current branch git cannot read holds, naming why;" | B | M, LLR-307: "An unreadable staged change set or branch identity holds naming the failed read" |
| "off a git work tree nothing is judged." | B | M, LLR-307: "while outside a version-controlled work tree nothing is judged" |
| "`staged_changes(root)` is `(changes, why)`," | S | a binding name: docstring prose outside the body; the reader's name; its answer is in the form |
| "so no caller reads an unreadable delta as no change." | B | M, LLR-307: "An unreadable staged change set or branch identity holds naming the failed read" |
| "Every path the reader classifies or looks up is read losslessly (`kitlib.git.git_paths`), so a path git would quote is judged like any other." | B | M, LLR-307: "Every path the staged-change reader classifies and every claim or current copy it looks up is read from a lossless, unquoted record listing, so a path that would otherwise be quoted is judged like any other." |

#### IF-326 (call, CMP-008; LLR-307) in `project-trajectory/scripts/kitlib/done_when.py`

Old body:

    the width every text digest is cut to. `_DIGEST_CHARS` is
    the count of lowercase hex characters a sha256 digest keeps after its
    `sha256:` prefix (16); `digest` cuts to it, and a module writing another
    text digest that a verdict or ruling binds reads it here.

New form (the generated cell, joined): request: nothing; answer: the count of lowercase hex characters a text digest keeps after its sha256 prefix, sixteen

| Clause | Class | Disposition |
|---|---|---|
| "the width every text digest is cut to." | F | stays: the form; what the answer is |
| "`_DIGEST_CHARS` is" | S | a binding name: docstring prose outside the body |
| "the count of lowercase hex characters a sha256 digest keeps after its `sha256:` prefix (16);" | F | stays: the form; the answer |
| "`digest` cuts to it," | B | M, LLR-307: "and its digest binds the work-item id and those items as sha256: and 16 hex characters." |
| "and a module writing another text digest that a verdict or ruling binds reads it here." | C | leaves the body; the requestors' own behaviour (CMP-006's digest writers); no promise of this seam |

#### IF-255 (file, CMP-008; LLR-283) in `project-trajectory/scripts/kitlib/decisions.py`

Old body:

    the delegated-decisions record, as a FILE. One TOML file per
    delegated run at `docs/decisions/<run>.toml`, a `/` in the run's name
    becoming `-` and no other character rewritten (a name carrying `#` or a
    character git refuses has no record), committed on the lane's branch by the
    session that made the calls and read off that branch's tree by the merge
    slot. A top-level `high_risk` list of entry ids names the entries the
    writer judges deserve the operator's eyes first (empty when none). Each
    decision is a table
    `[decision.D-<digits>]` carrying `decided`, `alternative`, `reversal_cost`
    and `why_not_escalated` as non-blank text and `review` as text, empty until
    the operator writes a note in place, and may carry `operator`, the operator's
    verdict: `confirmed` or `overruled`, absent meaning not yet seen
    (`operator_state` reads it). An overruled entry's `review` note states the
    direction instead and is not blank. `reviewed` is retired: a format
    finding wherever it appears, never read, and the entry carrying it reads
    as not yet seen. A work item cites an entry as
    `docs/decisions/<run>.toml#D-<digits>`. Other keys are the writer's and
    are not judged; an entry id ending `-000` is inert.

New form (the generated cell, joined): the delegated-decisions record, TOML, one file per delegated run under the decisions directory, named for the run: a top-level high_risk list of entry ids, empty when none; one decision table per entry, keyed by an id of the shape D, a hyphen and digits, carrying decided, alternative, reversal_cost and why_not_escalated as text, review as text, and optionally operator, confirmed or overruled; a work item cites an entry as the record's path, a hash and the entry's id

| Clause | Class | Disposition |
|---|---|---|
| "the delegated-decisions record, as a FILE." | F | stays: the form |
| "One TOML file per delegated run at `docs/decisions/<run>.toml`," | F | stays: the form; the artifact by its class; the path becomes the decisions directory |
| "a `/` in the run's name becoming `-` and no other character rewritten" | B | M, LLR-283: "each / in the name becoming - and no other character rewritten" |
| "(a name carrying `#` or a character git refuses has no record)," | B | M, LLR-283: "a run name carrying any other character outside the shared run-name alphabet is refused, naming the run and each such character" |
| "committed on the lane's branch by the session that made the calls" | C | leaves the body; the writer's own act, which the session note instructs; no promise of this seam |
| "and read off that branch's tree by the merge slot." | B | E, LLR-284: "It then reads record_path(branch) off the branch's tree with git show." |
| "A top-level `high_risk` list of entry ids" | F | stays: the form |
| "names the entries the writer judges deserve the operator's eyes first" | C | leaves the body; the writer's judgement; how a reader orders them is the review queue's (LLR-283) |
| "(empty when none)." | F | stays: the form |
| "Each decision is a table `[decision.D-<digits>]` carrying `decided`, `alternative`, `reversal_cost` and `why_not_escalated`" | F | stays: the form |
| "as non-blank text and `review` as text," | B | M, LLR-283: "a required key (what was decided, the alternative passed over, the reversal cost, why it was not escalated, and the review note) absent or not a string, one of the first four blank after trimming" |
| "empty until the operator writes a note in place," | C | leaves the body; the writer's and the operator's conventions, which the session note states (LLR-283) |
| "and may carry `operator`, the operator's verdict: `confirmed` or `overruled`," | F | stays: the form |
| "absent meaning not yet seen" | B | M, LLR-283: "not yet seen is each entry whose operator value is absent or unrecognized" |
| "(`operator_state` reads it)." | S | a binding name: docstring prose outside the body |
| "An overruled entry's `review` note states the direction instead" | C | leaves the body; what the operator writes |
| "and is not blank." | B | M, LLR-283: "an overruled entry with a blank review note" |
| "`reviewed` is retired: a format finding wherever it appears," | B | M, LLR-283: "a retired reviewed key" |
| "never read, and the entry carrying it reads as not yet seen." | B | M, LLR-283: "every entry carrying the retired reviewed key whatever operator value it carries" |
| "A work item cites an entry as `docs/decisions/<run>.toml#D-<digits>`." | B | M, LLR-283: "An entry's citation is its record's path, #, and its id" |
| "Other keys are the writer's and are not judged;" | B | M, LLR-283: "other entry keys are not judged" |
| "an entry id ending `-000` is inert." | B | M, LLR-283: "an id ending -000 is skipped wherever it appears" |

#### IF-256 (call, CMP-008; LLR-283) in `project-trajectory/scripts/kitlib/decisions.py`

Old body:

    the delegated-decisions record, as a CALL. `MODES` is the
    dial's alphabet (`off`, `record`, `escalate-first`); `REQUIRED_KEYS` the
    entry's required keys; `record_path(run)` the file's repo-relative path,
    raising `ValueError` for a run name no record can carry (`#` or a
    character git refuses);
    `record_findings(text)` one finding per defect IF-255 names, `[]` for a
    sound record, never raising; `owed(mode, outcomes)` whether a close under
    the dial `mode`, with at least one claimed row closed, owes a record;
    `missing_record_refusal(mode, run)` the merge slot's refusal of such a
    close with no record at its run's path, or with a run name no record
    can carry;
    `session_note(mode, run)` the instruction a delegated session is handed,
    `""` under `off`; `operator_state(value)` `confirmed`, `overruled`, `""` for
    the absent key (not yet seen), or None for a value it does not recognize;
    `review_queue(text)` the entries not yet seen and the entries overruled,
    each high-risk first, and the count confirmed; `citation(rel, entry_id)`
    the token a work item cites an entry by and `citations(text)` every such
    token in a text; `newly_overruled(before, after)` the entries overruled in
    `after` and not in `before`, raising `ValueError` when `after` does not
    parse; `overrule_sync_lines(changed, before, after)` one refusal line per
    entry a diff (`changed`, its paths) newly overrules with no queued or
    active work item spec among `changed` citing it in its `after` text, and
    one per changed record whose `after` text does not parse, `before(path)`
    and `after(path)` reading the parent and resulting tree (None for an absent
    path); `migrate_text(text)` the record with the retired key rewritten
    (complete top-level assignments only, the result re-parsed and refused
    unless only the verdict keys changed), and the ids it could not rewrite.
    Pure functions of
    their arguments: no file, git or environment read (the readers
    `overrule_sync_lines` is handed are the caller's).

New form (the generated cell, joined): request: a run's name; or a record's text; or the recording dial with a close's outcomes, or the dial with a run's name; or an operator value; or a record's path with an entry id; or a text to search; or a record's text before and after; or a diff's changed paths with readers of each path's text in the parent and the resulting tree, none for an absent path; answer: the record's path, refused for a run name no record can carry; or one format finding per defect, none for a sound record; or whether the close owes a record, the merge slot's refusal of an owed close with no record, or the instruction a delegated session is handed, empty under the off dial; or the operator's reading, confirmed, overruled, empty for an absent value or none for a value it does not recognize; or the entries not yet seen and those overruled, hoisted entries first, with the count confirmed; or an entry's citation, or every citation in the text; or the entries newly overruled, refused when the after text does not parse; or one refusal line per newly overruled entry no changed open work item cites and per changed record that does not parse; or the record's text with the retired key rewritten and the ids left unrewritten, refused for a text that does not parse or a rewrite that changes more than the verdict keys; and the dial's values, off, record and escalate-first, and the entry's required keys

| Clause | Class | Disposition |
|---|---|---|
| "the delegated-decisions record, as a CALL." | F | stays: the form |
| "`MODES` is" | S | a binding name: docstring prose outside the body |
| "the dial's alphabet (`off`, `record`, `escalate-first`);" | F | stays: the form |
| "`REQUIRED_KEYS`" | S | a binding name: docstring prose outside the body |
| "the entry's required keys;" | F | stays: the form |
| "`record_path(run)`" | S | a binding name: docstring prose outside the body |
| "the file's repo-relative path," | F | stays: the form |
| "raising `ValueError` for a run name no record can carry (`#` or a character git refuses);" | B | M, LLR-283: "a run name carrying any other character outside the shared run-name alphabet is refused, naming the run and each such character" |
| "`record_findings(text)`" | S | a binding name: docstring prose outside the body |
| "one finding per defect IF-255 names," | B | M, LLR-283: "and otherwise one finding per defect" |
| "`[]` for a sound record," | F | stays: the form |
| "never raising;" | B | M, LLR-283: "The findings never raise." |
| "`owed(mode, outcomes)`" | S | a binding name: docstring prose outside the body |
| "whether a close under the dial `mode`, with at least one claimed row closed, owes a record;" | B | M, LLR-283: "A close owes a record under the record or escalate-first dial with at least one outcome, whatever the outcome, a partial close included." |
| "`missing_record_refusal(mode, run)`" | S | a binding name: docstring prose outside the body |
| "the merge slot's refusal of such a close with no record at its run's path, or with a run name no record can carry;" | B | M, LLR-283: "The merge slot's refusal of an owed close with no record names the run, its record path and the dial, or, for a refused run name, the run and why it was refused" |
| "`session_note(mode, run)`" | S | a binding name: docstring prose outside the body |
| "the instruction a delegated session is handed, `""` under `off`;" | B | M, LLR-283: "The session note is empty under the off dial and otherwise the instruction naming the run's record path" |
| "`operator_state(value)`" | S | a binding name: docstring prose outside the body |
| "`confirmed`, `overruled`, `""` for the absent key (not yet seen), or None for a value it does not recognize;" | B | M, LLR-283: "The operator-state reading is confirmed, overruled, the empty reading for an absent operator value, or no reading for any other value" |
| "`review_queue(text)`" | S | a binding name: docstring prose outside the body |
| "the entries not yet seen and the entries overruled," | B | M, LLR-283: "The review queue gives the entries not yet seen, the entries overruled and the count confirmed" |
| "each high-risk first," | B | M, LLR-283: "orders hoisted entries first and then by id" |
| "and the count confirmed;" | B | M, LLR-283: "The review queue gives the entries not yet seen, the entries overruled and the count confirmed" |
| "`citation(rel, entry_id)`" | S | a binding name: docstring prose outside the body |
| "the token a work item cites an entry by" | B | M, LLR-283: "An entry's citation is its record's path, #, and its id" |
| "and `citations(text)`" | S | a binding name: docstring prose outside the body |
| "every such token in a text;" | B | M, LLR-283: "the citations in a text are the set of tokens naming a record under the decisions directory, #, and D- with digits, whose id is not followed by a digit" |
| "`newly_overruled(before, after)`" | S | a binding name: docstring prose outside the body |
| "the entries overruled in `after` and not in `before`," | B | M, LLR-283: "The newly overruled entries between a before and an after text are, in id order, those whose written operator value is overruled in the parseable after text but not in the parseable before text" |
| "raising `ValueError` when `after` does not parse;" | B | M, LLR-283: "and an after side that does not parse is refused, naming the parse error" |
| "`overrule_sync_lines(changed, before, after)`" | S | a binding name: docstring prose outside the body |
| "one refusal line per entry a diff (`changed`, its paths) newly overrules with no queued or active work item spec among `changed` citing it in its `after` text," | B | E, LLR-303: "it reads the resulting text only of queued or active specifications changed in that diff and returns parse refusals before one missing-citer refusal line when none cites that exact token" |
| "and one per changed record whose `after` text does not parse," | B | E, LLR-303: "and one refusal line for each record in the resulting tree that does not parse, naming the record and parse error" |
| "`before(path)` and `after(path)` reading the parent and resulting tree (None for an absent path);" | F | stays: the form; the request's readers |
| "`migrate_text(text)`" | S | a binding name: docstring prose outside the body |
| "the record with the retired key rewritten (complete top-level assignments only," | B | E, LLR-304: "replaces a complete bare or quoted top-level reviewed assignment in a decision entry with operator = "confirmed"" |
| "the result re-parsed and refused unless only the verdict keys changed)," | B | E, LLR-304: "re-parses the result and raises ValueError unless it is the same data" |
| "and the ids it could not rewrite." | B | E, LLR-304: "migrate_text computes left ids from parsed data" |
| "Pure functions of their arguments: no file, git or environment read" | B | M, LLR-283: "and reads no file, git or environment" |
| "(the readers `overrule_sync_lines` is handed are the caller's)." | C | leaves the body; who supplies the readers; kept as docstring prose |

#### IF-295 (exit-code, CMP-008; LLR-337) in `project-trajectory/scripts/plan_gate.py`

Old body:

    the plan gate's step, as a command.
    `plan_gate.py [--root <dir>]` judges the commit being made in the
    checkout at `<dir>` (default: the working directory) and, on a squash
    landing, each lane commit it carries. It prints one step line, `FAIL`
    with each hold (the row held, and the remedy) or `ok`, and exits 1 when
    any commit is held, else 0. It reads git and the lane's records and
    writes nothing. `check.py` runs it as the built-in `plan-gate` step.
    It judges a commit made on a branch named for a claim folder and, on a
    squash landing, each carried lane commit that such a branch contains. It
    does not judge a build commit made on a detached HEAD in a lane worktree,
    a lane merged into trunk by hand (a merge finished by commit, or one git
    commits itself, for which git runs no pre-commit hook), a squash whose
    commits only an alias branch contains, a squash after `git stash` has
    removed the squash message, or a landing made by copying files. No
    landing recipe makes any of these; under process.md §6, "Review threat
    model", they are residue.

New form (the generated cell, joined): invoked with an optional root option taking a checkout directory: 0 the commit being made is not held · 1 a commit it judges is held · 2 a command line the parser refuses

| Clause | Class | Disposition |
|---|---|---|
| "the plan gate's step, as a command." | C | leaves the body; what the seam is |
| "`plan_gate.py [--root <dir>]`" | F | stays: the form; the invocation |
| "judges the commit being made in the checkout at `<dir>`" | B | M, LLR-337: "over the commit being made in the checkout it is given" |
| "(default: the working directory)" | B | A-T, LLR-337 gains "else the working directory"; driven by `tests/test_plan_gate.py::test_a_build_without_a_pass_record_is_refused_at_the_hook_and_the_landing`; `tests/test_plan_gate.py::test_the_gate_command_judges_the_checkout_it_is_given_else_the_working_directory`; the first test runs the step from the lane with no checkout given; the new test drives both halves (breakages: the command judges the working directory whatever checkout it is given; given none, it judges the working directory's parent) |
| "and, on a squash landing, each lane commit it carries." | B | M, LLR-337: "squash-carried lane commits" |
| "It prints one step line, `FAIL` with each hold" | B | M, LLR-337: "the gate prints one step line, FAIL with each hold" |
| "(the row held," | B | A-T, LLR-337 gains "a hold on a claimed row naming that row"; driven by `tests/test_plan_gate.py::test_the_gate_command_prints_fail_and_exits_1_then_ok_and_exits_0`; the test asserts the held row's id on the FAIL line |
| "and the remedy)" | B | D7 proposed (docstring prose outside the body, pending the coordinator): a line's wording, the kind the coordinator granted (slice 3's IF-196 "naming the tree, the row, its rung and the dial"): only the build-output hold carries the remedy text, and no test asserts it |
| "or `ok`, and exits 1 when any commit is held, else 0." | B | M, LLR-337: "and exits 1 when a commit is held and 0 otherwise" |
| "It reads git and the lane's records and writes nothing." | B | D7 proposed (docstring prose outside the body, pending the coordinator): "writes nothing", the kind the coordinator granted (slice 3's IF-091 "Each reads git and writes nothing"); checked statically through the command's call closure (the gate, the pass record's reader, the dispute, sitting, verdict and station readers, the relink text calls, the trunk-name and base readers, the settings reader): git is run as diff, ls-tree, rev-list, rev-parse, merge-base, diff-tree, show and branch listing only, the process settings and git's squash message are read, and the only output is the step line; no write, rename, removal or directory creation |
| "`check.py` runs it as the built-in `plan-gate` step." | C | leaves the body; the requestor's own behaviour (the check harness); no promise of this seam |
| "It judges a commit made on a branch named for a claim folder" | B | M, LLR-337: "The gate reads only rows claimed by the lane's own active folder at the claim base." |
| "and, on a squash landing, each carried lane commit that such a branch contains." | B | M, LLR-337: "a squashed tip that no local branch contains is held by name while the landing tree carries any single or out-of-set claim copy" |
| "It does not judge a build commit made on a detached HEAD in a lane worktree, a lane merged into trunk by hand (a merge finished by commit, or one git commits itself, for which git runs no pre-commit hook), a squash whose commits only an alias branch contains, a squash after `git stash` has removed the squash message, or a landing made by copying files." | C | leaves the body; residue: routes outside the supported landing recipes, under the process's review threat model; no promise to any consumer; kept as docstring prose |
| "No landing recipe makes any of these; under process.md §6, "Review threat model", they are residue." | C | leaves the body; kept as docstring prose with the list it qualifies |

#### IF-294 (call, CMP-008; LLR-335) in `project-trajectory/scripts/kitlib/adoption.py`

Old body:

    `parse_block(data, at)`, `disposed_id(title,
    disposition=True)` and `record_ids(data, where)` return `(value,
    refusal)`; `row_refusal(specs, adopted, disposed)` judges a
    caller-supplied listing of `(relpath, read)` entries and returns a
    refusal string or None; `record_change(parents, record, request, moved,
    close, invalid)`, `parents` one `(record, request)` pair per parent,
    returns a refusal string or None for one spec's record across one
    commit. These calls parse the adoption block, the event identity and the
    record, and judge caller-supplied open specifications. They write no state and invoke no git; LLR-335 owns the
    eligibility rule and LLR-345 the commit rule they serve.

New form (the generated cell, joined): request: an adoption block's parsed data and where it sits; or a row's title and whether it is a disposition row's; or a specification's parsed front matter and where it sits; or a listing of specifications, each a path and a reader of its text, with an adopted id and the disposed row; or one record and request per parent with the commit's record and request, whether the specification moved into the completed-work folder, whether the commit is the close's own and the validation's refusal; answer: the adopted id, the disposed row's id or the recorded ids, none where no record is held, or a refusal in its place; or a refusal, or none when the listing accepts the adoption; or the refusal for that specification's record across the commit, or none

| Clause | Class | Disposition |
|---|---|---|
| "`parse_block(data, at)`, `disposed_id(title, disposition=True)` and `record_ids(data, where)`" | S | a binding name: docstring prose outside the body |
| "return `(value, refusal)`;" | F | stays: the form |
| "`row_refusal(specs, adopted, disposed)`" | S | a binding name: docstring prose outside the body |
| "judges a caller-supplied listing of `(relpath, read)` entries and returns a refusal string or None;" | F | stays: the form |
| "`record_change(parents, record, request, moved, close, invalid)`, `parents` one `(record, request)` pair per parent," | S | a binding name: docstring prose outside the body; the call and its parameters; the request is in the form |
| "returns a refusal string or None for one spec's record across one commit." | B | E, LLR-345: "A commit that changes an adoption record or moves a requesting specification into the completed-work folder or its archived counterpart is admitted only when it is the close's own commit or carries an existing record with its request unchanged in some parent." |
| "These calls parse the adoption block," | B | M, LLR-335: "A disposition adoption is a fenced TOML block containing exactly one distinct, well-formed successor id." |
| "the event identity" | B | M, LLR-335: "The disposed row is resolved from the title's one event token." |
| "and the record," | B | M, LLR-335: "writes the validated ids, in request order, as the closed specification's record" |
| "and judge caller-supplied open specifications." | B | M, LLR-335: "validation accepts exactly one strict-UTF-8, parseable specification that is open in draft, queued or active state and whose supersedes value names the disposed row" |
| "They write no state and invoke no git;" | B | D7 proposed (docstring prose outside the body, pending the coordinator): purity, the kind the coordinator granted (slice 2's IF-199, slice 3's section 17); checked: the module imports only the regular-expression module and the registry's front-matter parser, whose closure is string and TOML parsing alone; the static call-closure walk over the five calls flags no file, git, subprocess, environment or write call; a listing's reader is the caller's, called as handed; no consumer relies on it and no test drives it |
| "LLR-335 owns the eligibility rule and LLR-345 the commit rule they serve." | C | leaves the body; row citations |

#### IF-303 (call, CMP-008; LLR-345) in `project-trajectory/scripts/adoption_record.py`

Old body:

    the adoption record, as calls the close and the lane-commit
    walk make. `tree_specs(root, rev)` lists the work specs in the tree of
    `rev` as `(relpath, read)` entries, `read()` the spec's strict UTF-8
    text; `validate_at(root, rev, title, owes, adoptions)` returns
    `(record, refusal)`, the record the request's validated ids in block
    order, validated in the tree of `rev`; `commit_adoption_record_lines(root,
    rev)` returns one refusal line per record change the commit `rev` makes
    against its parents that only the close may make, `[]` when it makes
    none. The operator reads named git trees and writes nothing.

New form (the generated cell, joined): request: a repository root and a commit; or a root, a commit, a row's title, whether it is a disposition row's and its adoption requests; or a root and one commit; answer: the work specifications in that commit's tree, each a path with a reader of its strict UTF-8 text; or the request's ids validated in that tree, in block order, as the record, none with no adoption, or a refusal; or one refusal line per adoption-record change the commit makes against its parents that only the close may make, none when it makes none

| Clause | Class | Disposition |
|---|---|---|
| "the adoption record, as calls the close and the lane-commit walk make." | C | leaves the body; what the seam is and who calls it |
| "`tree_specs(root, rev)`" | S | a binding name: docstring prose outside the body |
| "lists the work specs in the tree of `rev` as `(relpath, read)` entries, `read()` the spec's strict UTF-8 text;" | F | stays: the form |
| "`validate_at(root, rev, title, owes, adoptions)`" | S | a binding name: docstring prose outside the body |
| "returns `(record, refusal)`," | F | stays: the form |
| "the record the request's validated ids in block order," | B | E, LLR-335: "writes the validated ids, in request order, as the closed specification's record" |
| "validated in the tree of `rev`;" | B | E, LLR-335: "The close validates in the tree that becomes its commit parent" |
| "`commit_adoption_record_lines(root, rev)`" | S | a binding name: docstring prose outside the body |
| "returns one refusal line per record change the commit `rev` makes against its parents that only the close may make," | B | M, LLR-345: "Every other record change, a carried record whose request changed or was removed, or a requesting move without a record is refused." |
| "`[]` when it makes none." | F | stays: the form |
| "The operator reads named git trees and writes nothing." | B | D7 proposed (docstring prose outside the body, pending the coordinator): "writes nothing", the kind the coordinator granted (slice 3's IF-091 "Each reads git and writes nothing"); checked statically through the three calls' closure (the module's readers, the adoption calls, the intake's disposition-section parser, the verdict module's close-shape readers, the git helpers): git is run as show, ls-tree, diff, log, rev-parse, cat-file and merge-base only, and git's squash message is read; no write, rename, removal or directory creation; no consumer relies on it and no test drives it |

#### IF-304 (exit-code, CMP-008; LLR-345) in `project-trajectory/scripts/adoption_record.py`

Old body:

    the adoption-record step, as a command.
    `adoption_record.py [--root <dir>]` judges the commit being made in the
    checkout at `<dir>` (default: the working directory): the index against
    HEAD, and against MERGE_HEAD while a merge is in progress, and, on a
    squash landing, each lane commit it carries. It prints one step line,
    `FAIL` with each refusal or `ok`, and exits 1 when any record change is
    refused, else 0. It writes nothing. `check.py` runs it as the built-in
    `adoption-record` step.

New form (the generated cell, joined): invoked with an optional root option taking a checkout directory: 0 no record change is refused · 1 a record change is refused · 2 a command line the parser refuses

| Clause | Class | Disposition |
|---|---|---|
| "the adoption-record step, as a command." | C | leaves the body; what the seam is |
| "`adoption_record.py [--root <dir>]`" | F | stays: the form; the invocation |
| "judges the commit being made in the checkout at `<dir>`" | B | M, LLR-345: "over the commit being made in the checkout it is given" |
| "(default: the working directory):" | B | A-T, LLR-345 gains "else the working directory"; driven by `tests/test_adoption_record.py::test_a_record_staged_on_trunk_is_refused_by_the_hook_step`; `tests/test_adoption_record.py::test_the_step_prints_fail_or_ok_with_its_exit`; the first test runs the step through the check harness from the checkout with none given; the second gives the checkout in process, from the kit's own working directory |
| "the index against HEAD, and against MERGE_HEAD while a merge is in progress," | B | M, LLR-345: "A merge is judged only on the changes absent from every parent, under that same rule." |
| "and, on a squash landing, each lane commit it carries." | B | M, LLR-345: "including their squash handling" |
| "It prints one step line, `FAIL` with each refusal or `ok`, and exits 1 when any record change is refused, else 0." | B | M, LLR-345: "the rule prints one step line, FAIL with each refusal or ok, and exits 1 when it refuses a record change and 0 otherwise" |
| "It writes nothing." | B | D7 proposed (docstring prose outside the body, pending the coordinator): "writes nothing", the kind the coordinator granted (slice 3's IF-091); the same closure as IF-303's plus the command's console set-up and its one step line on standard output; no file is written |
| "`check.py` runs it as the built-in `adoption-record` step." | C | leaves the body; the requestor's own behaviour (the check harness); no promise of this seam |

### 8.2 Group 7's rows and cases

**LLR-255** (MEANING; detail 1,303 to 1,445 characters). Gains: the command judges
the commit it is given, else HEAD (IF-229's "HEAD by default", A-T); a commit it
cannot resolve is refused like a mint refusal, and each refusal's reason on
standard error is prefixed with the intake's name (IF-229, A-N). Corrected: "read
through the pure re-judge decision" loses "pure" (the decision reads git and
hashes files at the revision; SR-215 says only that it runs no model), and the
staging clause, which read as a precondition ("has to stage and restore only what
it wrote before this runs in a checkout holding uncommitted edits"), now says what
the staging does: it stages and restores only what it wrote, so an uncommitted edit
outside the mint's scope is neither committed nor discarded (IF-229, A-T). Cut as
CLARITY: "are a person's acts, so" (a rationale). Scrubbed: "the shipped
gate-advance skill" (a skill's name) is "the shipped skill for advancing a stage
gate". Parent SR-215 states the checkpoints and the one-open-item rule; nothing
added narrows it. Clause to test (TC-248; `tests/test_rejudge.py` and
`tests/test_intake.py` module-tagged, the evidence nodes):

| Clause | Test |
|---|---|
| the merge slot's intake adds the merge checkpoint's drafts at the merged commit, once per merged work item | `tests/test_intake.py::test_a_merge_changing_an_observation_input_mints_one_rejudge_item` |
| the re-judge mint files them through the mint path | same; `tests/test_rejudge.py::test_the_release_subcommand_mints_for_an_expired_result_once` |
| the release checkpoint is the release-preparation entry | `tests/test_rejudge.py::test_the_release_subcommand_mints_for_an_expired_result_once` |
| the stage-gate checkpoint is the stage-gate-preparation entry | `tests/test_rejudge.py::test_stage_gate_trigger_is_filed_through_the_cli_not_at_merge` |
| the command refuses a merge checkpoint | `tests/test_rejudge.py::test_the_cli_refuses_a_manual_merge_checkpoint` |
| the command judges the commit it is given (new) | `tests/test_rejudge.py::test_stage_gate_trigger_is_filed_through_the_cli_not_at_merge` (given a commit) |
| else HEAD (new) | `tests/test_rejudge.py::test_the_release_subcommand_mints_for_an_expired_result_once` (given none) |
| each preparation prompted where the person preparing works: the release checklist's required item naming the command and the due count, read through the re-judge decision | `tests/test_rejudge.py::test_the_release_checklist_carries_the_required_rejudge_item` |
| the release checklist is a view that may not import the intake | `tests/test_import_layers.py::test_a_view_never_imports_a_lifecycle_service` |
| the shipped skill for advancing a stage gate names the stage-gate command as a required step | `tests/test_skills_index.py::test_gate_advance_names_the_stage_gate_rejudge_step` |
| the minted row's brief and verdict entries where its kind requires them | `tests/test_rejudge.py::test_a_minted_rejudge_row_composes_its_brief_and_demands_its_verdict` |
| the staging stages and restores only what it wrote; an uncommitted edit outside the scope neither committed nor discarded (restated) | `tests/test_rejudge.py::test_the_release_subcommand_mints_for_an_expired_result_once` (the edit survives uncommitted and is not in the mint commit) |
| exits 0 naming how many rows it minted, or that nothing is due without an open row | `tests/test_rejudge.py::test_the_release_command_names_its_count_and_a_refused_mint_exits_1` |
| a mint refusal mints nothing, its reason on standard error, exit 1 | same |
| a commit it cannot resolve likewise (new) | `tests/test_rejudge.py::test_a_commit_the_rejudge_command_cannot_resolve_mints_nothing_and_exits_1` (new) |
| the reason prefixed with the intake's name (new) | same (new) |

**LLR-264** (CLARITY; detail 614 to 484 characters). Gains: the mint refusal's
reason on standard error is prefixed with the intake's name (IF-243, A-T; TC-260
already states it, "its reason on stderr prefixed"). Cut as CLARITY: "because no
overlap, an already-judged queue state and a judgement already over these rows are
ordinary answers" (a rationale); "the one allocator of a work-item id, as one
bookkeeping commit" (statements other rows own: the mint's allocation is LLR-153's,
the shared bookkeeping commit LLR-151's, and IF-243's "through the mint's
bookkeeping commit" is E there). Scrubbed: "consolidate command" (the command's
name) is "consolidation command". Clause to test (TC-260; its evidence nodes, each
function-tagged):

| Clause | Test |
|---|---|
| the consolidation command runs the census over the checkout's work registry | `tests/test_intake.py::test_the_consolidation_census_dry_run_names_the_cluster_and_mints_nothing` |
| proposing nothing, it prints the census's reason on standard output and exits 0 | `tests/test_intake.py::test_the_consolidation_census_says_why_it_proposes_nothing`; `tests/test_intake.py::test_the_consolidation_census_mints_one_row_then_says_why_not_again` (the second run) |
| otherwise it prints the candidate set, its Digests pair and each pre-filter finding | `tests/test_intake.py::test_the_consolidation_census_dry_run_names_the_cluster_and_mints_nothing` (ids, finding); `tests/test_intake.py::test_the_consolidation_census_mints_one_row_then_says_why_not_again` (the digests) |
| then mints the one row through the mint and exits 0 | `tests/test_intake.py::test_the_consolidation_census_mints_one_row_then_says_why_not_again` |
| a mint refusal prints its reason on standard error, prefixed with the intake's name, and exits 1 (prefix new) | `tests/test_intake.py::test_a_refused_consolidation_mint_says_why_on_stderr_and_exits_1` |
| its dry run prints the same census and mints nothing | `tests/test_intake.py::test_the_consolidation_census_dry_run_names_the_cluster_and_mints_nothing` |

**LLR-265** (CLARITY; detail 1,770 to 1,922 characters). Gains: a range asking for
the terminal scan judges every close on file beside the range (IF-244, A-T; the
test gains TC-261's tag); a refusal of any sweep's mint mints nothing and exits 1,
and each refusal's reason is prefixed with the intake's name (IF-244, A-N).
Clause to test (TC-261; its evidence nodes, each function-tagged):

| Clause | Test |
|---|---|
| given the range's ends, the branch and the rows closed, the sweep runs the merge slot's intake over the range with exactly the named rows | `tests/test_intake.py::test_merged_mints_what_the_named_rows_owe_and_nothing_else` |
| each outcome read from the one terminal folder holding the spec | same; `tests/test_intake.py::test_merged_mints_every_arm_the_slot_would_have_for_a_hand_merge` |
| the early-close dispositions, clean-close spot checks and drafted rows for those rows and no others | `tests/test_intake.py::test_merged_mints_every_arm_the_slot_would_have_for_a_hand_merge`; `tests/test_intake.py::test_merged_mints_what_the_named_rows_owe_and_nothing_else` |
| beside the range's diff triggers | same two |
| and the merge checkpoint's re-judge drafts at the range's later end | `tests/test_intake.py::test_a_sweep_after_a_hand_merge_runs_the_merge_checkpoint` |
| refused without both range ends, when the two name one commit, and without the branch | `tests/test_intake.py::test_merged_needs_a_real_range_and_the_lane_branch` |
| a named row whose claim is in the branch's claim folder is checked against it | `tests/test_intake.py::test_merged_mints_every_arm_the_slot_would_have_for_a_hand_merge` |
| one whose claim is not there gets one standard-error line naming the row, the branch and why | `tests/test_intake.py::test_merged_says_by_name_when_the_done_when_arm_cannot_run` |
| the branch names the mint commit either way; a range or history sweep hands the check no claim identity | `tests/test_intake.py::test_a_history_sweep_naming_a_branch_labels_its_commit_and_runs_no_done_when_check` |
| a named row in no terminal folder, or in more than one, refuses the whole sweep by name, minting nothing | `tests/test_intake.py::test_merged_refuses_a_row_no_terminal_folder_holds`; `tests/test_intake.py::test_merged_refuses_a_row_two_terminal_folders_hold` |
| naming rows and asking for the terminal scan are mutually exclusive | `tests/test_intake.py::test_merged_and_with_terminal_are_one_question_asked_two_ways` |
| the range shape without either judges no close | `tests/test_intake.py::test_a_range_sweep_mints_the_range_and_touches_no_terminal_folder` |
| a range asking for the terminal scan judges every close on file beside the range (new) | `tests/test_intake.py::test_with_terminal_asks_the_terminal_scan_back` (gains TC-261's tag) |
| the bare sweep judges every close on file | `tests/test_intake.py::test_a_bare_sweep_still_walks_the_terminal_folders` |
| idempotent by the mint's exact-title dedup | `tests/test_intake.py::test_a_range_sweep_run_twice_mints_nothing_the_second_time`; the named-row test's second run |
| a sweep that mints exits 0 naming the count; one with nothing to mint says so | `tests/test_intake.py::test_a_range_sweep_mints_the_range_and_touches_no_terminal_folder`; `tests/test_intake.py::test_a_range_sweep_run_twice_mints_nothing_the_second_time` |
| a named-row refusal (range, branch, terminal folder) mints nothing, exit 1, reason on standard error | `tests/test_intake.py::test_merged_refuses_a_row_no_terminal_folder_holds`; `tests/test_intake.py::test_merged_needs_a_real_range_and_the_lane_branch` |
| a refusal of any sweep's mint likewise (new) | `tests/test_intake.py::test_a_sweep_whose_mint_refuses_mints_nothing_and_exits_1_saying_why` (new) |
| each reason prefixed with the intake's name (new) | same (new: the mint refusal and a named-row refusal) |

**LLR-337** (CLARITY; detail 2,356 to 2,468 characters: over 2,000). Gains: the
step judges the commit being made in the checkout it is given, else the working
directory (IF-295's default, A-T and A-N); a hold on a claimed row names that row
(IF-295's "the row held", A-T). Scrubbed: "the plan-gate step" (the step's name) is
"the plan gate's commit-time step". Three standing clauses had no driver among
TC-367's tests and are driven now: the gate's holds on an unreadable claim folder
listing, claim copy, diff and lane commit's parents (a new test; the unreadable
record was driven); a pass record whose delta is not the plan's own line (a new
test); and the second-round dismissal rule, driven by two of the filing step's
tests that ask the same pass rule the gate asks (they gain TC-367's tag; the first
also builds on the dismissed record and the gate admits it). Clause to test
(TC-367; its evidence nodes, function-tagged, and the tagged filing tests):

| Clause | Test |
|---|---|
| the gate reads only rows claimed by the lane's own active folder at the claim base | `tests/test_plan_gate.py::test_another_lanes_single_claim_copy_does_not_hold_this_lane`; `tests/test_plan_gate.py::test_a_lane_editing_its_own_planmode_is_still_held` |
| the closed planmode set: absent, empty, none and dual not gated, single gated, every other value held by name | `tests/test_plan_gate.py::test_the_planmode_set_is_closed` |
| a value that is not a string held by name | `tests/test_plan_gate.py::test_a_non_string_planmode_holds_at_the_hook_and_the_landing`; `tests/test_plan_pass.py::test_a_non_string_planmode_is_outside_the_set_and_named` |
| the pre-record change set: the record homes and the claimed row's own specification | `tests/test_plan_gate.py::test_each_record_home_passes_before_any_record` |
| a close: the move to a closed folder with its report and byte-exact inbound-link redirects | `tests/test_plan_gate.py::test_a_close_of_the_row_passes_before_any_record` |
| as a merge's own changes, the compiled change log and the regenerated views | `tests/test_plan_gate.py::test_a_refresh_merge_of_a_partial_closed_lane_passes` |
| every other own change is build output | `tests/test_plan_gate.py::test_a_build_without_a_pass_record_is_refused_at_the_hook_and_the_landing`; `tests/test_plan_gate.py::test_a_refresh_merge_of_a_partial_closed_lane_passes` (a regenerated view outside a merge) |
| build output refused unless a parent holds a pass record binding the row, plan digest and Done-when digest | `tests/test_plan_gate.py::test_a_build_without_a_pass_record_is_refused_at_the_hook_and_the_landing`; `tests/test_plan_gate.py::test_a_build_after_its_pass_record_is_not_refused_anywhere`; `tests/test_plan_gate.py::test_a_record_naming_another_row_or_digest_holds`; `tests/test_plan_gate.py::test_a_plan_edited_after_its_record_is_refused_until_a_new_record_binds_it` |
| a changed pass record judged against its first parent | `tests/test_plan_gate.py::test_a_pass_record_committed_with_its_critique_is_refused_and_the_two_commit_order_passes` |
| its nine-key grammar complete | `tests/test_plan_pass.py::test_a_partial_or_extra_keyed_record_is_malformed`; `tests/test_plan_pass.py::test_a_record_renders_and_reads_back_through_one_grammar` |
| its delta none or within | `tests/test_plan_pass.py::test_a_record_outside_its_grammar_is_malformed_and_never_written` (beyond); `tests/test_plan_pass.py::test_the_delta_line_is_one_typed_line_from_a_closed_set` |
| and the plan's own line | `tests/test_plan_gate.py::test_a_pass_record_whose_delta_is_not_the_plans_line_is_refused` (new) |
| its digests match the parent's plan and Done-when | `tests/test_plan_gate.py::test_a_pass_record_whose_digests_its_parent_does_not_support_is_refused` |
| its cited critique byte-identical in that parent | `tests/test_plan_gate.py::test_a_pass_record_committed_with_its_critique_is_refused_and_the_two_commit_order_passes` |
| bound to its reviewed commit and accepted by the verdict grammar | `tests/test_plan_gate.py::test_a_pass_record_whose_critique_reviewed_another_plan_is_refused`; `tests/test_plan_gate.py::test_a_build_after_its_pass_record_is_not_refused_anywhere` |
| its dispute pair both present or both empty | `tests/test_plan_pass.py::test_a_record_outside_its_grammar_is_malformed_and_never_written` (the dispute alone); `tests/test_plan_pass.py::test_a_record_renders_and_reads_back_through_one_grammar` (both empty) |
| a cited critique only round one or two; any other round no record | `tests/test_plan_pass.py::test_a_critique_round_past_the_cap_is_no_critique`; `tests/test_plan_pass.py::test_a_critique_round_is_read_only_under_its_own_plan_home` |
| a second-round non-approval needs an accepted dismissal of every blocking and major finding | `tests/test_plan_filing.py::test_at_the_cap_a_recorded_dismissal_of_every_blocking_finding_passes`; `tests/test_plan_filing.py::test_at_the_cap_two_blocking_findings_with_one_dismissed_are_refused` (both gain TC-367's tag) |
| at filing and commit creation the reviewed tree holds the bound plan bytes and Done-when digest | `tests/test_plan_gate.py::test_a_pass_record_whose_critique_reviewed_another_plan_is_refused`; `tests/test_plan_gate.py::test_a_pass_record_whose_critique_reviewed_another_done_when_is_refused` |
| the gate judges the staged lane change | `tests/test_plan_gate.py::test_a_build_without_a_pass_record_is_refused_at_the_hook_and_the_landing` |
| squash-carried lane commits | `tests/test_plan_gate.py::test_a_squash_landing_is_judged_through_the_shared_walk` |
| landing lane commits oldest first | `tests/test_plan_gate.py::test_the_merge_slot_asks_the_gate_of_each_lane_commit` |
| a squashed tip no local branch contains held by name | `tests/test_plan_gate.py::test_a_squash_no_local_branch_contains_is_held_by_name` |
| a merge compared with every parent | `tests/test_plan_gate.py::test_a_merge_is_judged_by_what_neither_parent_carried` |
| holds unreadable claim copies, diffs, listings, records or parents | `tests/test_plan_gate.py::test_a_claim_listing_claim_copy_diff_or_parents_git_cannot_read_holds` (new: listing, claim copy, diff, parents); `tests/test_plan_gate.py::test_absent_unreadable_and_malformed_records_hold` (records) |
| trunk and a lane with no single row not gated | `tests/test_plan_gate.py::test_trunk_commits_and_a_lane_with_no_single_row_are_not_judged` |
| a tick or evidence does not move the Done-when digest | `tests/test_plan_gate.py::test_a_done_when_edit_unbinds_and_a_tick_does_not` |
| with the trunk undeclared, a branch whose HEAD holds no claim folder is judged at HEAD; any other refused naming the declaration | `tests/test_plan_gate.py::test_a_branch_holding_no_claim_folder_is_judged_at_head_with_the_trunk_undeclared`; `tests/test_plan_gate.py::test_a_claimed_single_lane_with_the_trunk_undeclared_gets_one_hold_naming_it` |
| run as its commit-time step over the commit being made in the checkout it is given (new wording) | `tests/test_plan_gate.py::test_the_gate_command_judges_the_checkout_it_is_given_else_the_working_directory` (new: given the lane, run from trunk) |
| else the working directory (new) | same (given none, from the lane and from trunk); `tests/test_plan_gate.py::test_a_build_without_a_pass_record_is_refused_at_the_hook_and_the_landing` (the step from the lane) |
| one step line, FAIL with each hold or ok, exit 1 when held and 0 otherwise | `tests/test_plan_gate.py::test_the_gate_command_prints_fail_and_exits_1_then_ok_and_exits_0`; `tests/test_plan_gate.py::test_the_shipped_hooks_floor_refuses_an_unplanned_build` |
| a hold on a claimed row names that row (new) | `tests/test_plan_gate.py::test_the_gate_command_prints_fail_and_exits_1_then_ok_and_exits_0` |

**LLR-345** (CLARITY; detail 1,375 to 1,445 characters). Gains: the step judges the
commit being made in the checkout it is given, else the working directory
(IF-304's default, A-T). Scrubbed: "the adoption-record step" (the step's name) is
"the adoption record's commit-time step". Clause to test (TC-383; its evidence
nodes, function-tagged):

| Clause | Test |
|---|---|
| a record change, or a requesting move into either completed-work folder, admitted only as the close's own commit or carrying an existing record with its request unchanged in a parent | `tests/test_adoption_record.py::test_the_closes_own_commit_passes`; `tests/test_adoption_record.py::test_a_later_commit_carrying_the_record_unchanged_passes`; `tests/test_adoption_record.py::test_a_requesting_spec_moved_into_complete_without_a_record_is_refused` |
| a merge judged only on changes absent from every parent | `tests/test_adoption_record.py::test_a_refresh_merge_carrying_trunks_record_passes` |
| the close's own commit: one readable parent, paired moves from one claim folder, no created or destroyed path outside them, the composed subject, outside paths exactly the inbound relinks by the shared byte-exact reading | `tests/test_adoption_record.py::test_a_real_close_relinking_a_file_outside_docs_work_passes_the_rider_and_the_squash_hook`; `tests/test_adoption_record.py::test_a_hand_written_record_beside_the_same_relink_is_refused`; `tests/test_adoption_record.py::test_a_hand_close_writing_a_record_is_refused`; `tests/test_disposition_adoption.py::test_the_close_shape_admits_outside_paths_only_through_the_oracle` |
| its record equals its request and every adopted id is valid in the parent tree | `tests/test_adoption_record.py::test_a_close_shaped_commit_whose_record_differs_from_the_request_is_refused`; `tests/test_adoption_record.py::test_a_close_shaped_commit_whose_adoption_fails_in_the_parent_tree_is_refused` |
| the tree under judgement read strictly; a parent whose specification or record does not parse holds no record | `tests/test_adoption_record.py::test_a_malformed_record_is_refused_and_the_commit_dropping_it_is_not` |
| a parent git cannot read refused and named | `tests/test_adoption_record.py::test_a_parent_behind_a_shallow_boundary_is_refused_by_name` |
| every other record change, a carried record whose request changed or was removed, a requesting move without a record, refused | `tests/test_adoption_record.py::test_a_record_written_in_a_lane_commit_is_refused_at_the_slot`; `tests/test_adoption_record.py::test_a_record_changed_later_is_refused`; `tests/test_adoption_record.py::test_a_record_removed_later_is_refused`; `tests/test_adoption_record.py::test_a_request_rewritten_under_a_carried_record_is_refused` |
| the rule applies to the lane-commit walk and the staged commit check, with their squash handling | `tests/test_adoption_record.py::test_the_record_rule_rides_the_lane_commit_walk`; `tests/test_adoption_record.py::test_a_record_staged_on_trunk_is_refused_by_the_hook_step`; `tests/test_adoption_record.py::test_a_squash_landing_is_judged_through_the_shared_walk`; `tests/test_adoption_record.py::test_a_rebased_lanes_squash_landing_is_admitted`; `tests/test_adoption_record.py::test_a_squash_whose_index_edits_the_tips_record_is_refused` |
| run as its commit-time step over the commit being made in the checkout it is given (new wording) | `tests/test_adoption_record.py::test_the_step_prints_fail_or_ok_with_its_exit` (given the checkout, in process, from the kit's own working directory) |
| else the working directory (new) | `tests/test_adoption_record.py::test_a_record_staged_on_trunk_is_refused_by_the_hook_step` (the harness runs the step from the checkout with none given) |
| one step line, FAIL with each refusal or ok, exit 1 on a refusal and 0 otherwise | `tests/test_adoption_record.py::test_the_step_prints_fail_or_ok_with_its_exit` |

**Cases amended** (text only, each `Accepted`): TC-248's method and expected now
state every LLR-255 clause its tests drive, the commit given or HEAD, the
unresolvable commit's refusal and the prefixed reason, the exit lines, the minted
row's brief and the layer rule; "closed-WI floor" reads "closed-work-item floor"
and the skill's name is scrubbed (method 868 to 1,374, expected 195 to 441).
TC-261's method gains the range's terminal scan and the refused mint with its
prefixed reason, its expected the same two (method 1,507 to 1,844, expected 204 to
342). TC-367's method loses the two test names it named and gains the undeclared
trunk's two runs in words, the dismissal at the cap, the delta that is not the
plan's line, the unreadable listing, copy, diff and parents, and the command's
checkout; its expected gains the same and the step line (method 972 to 1,453,
expected 1,323 to 1,898). TC-383's method and expected lose the path
`docs/work` ("the work-item folders") and gain the strict reading of the tree under
judgement, the step's checkout and its step line, which no case stated before
(method 532 to 757, expected 365 to 585). No case states a clause another row owns.

The constraining rows this group does **not** amend (every clause of their bodies
M, E, F, S, C, X or D7): LLR-262 (IF-242), LLR-307 (IF-286, IF-326), LLR-283
(IF-255, IF-256), LLR-335 (IF-294).

### 8.3 Group 7's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the claim folder's listing git cannot read holds nothing | `test_a_claim_listing_claim_copy_diff_or_parents_git_cannot_read_holds[listing]` | `AssertionError: []` | 1 failed in 1.66s |
| a claim copy git cannot read holds nothing | `test_a_claim_listing_claim_copy_diff_or_parents_git_cannot_read_holds[claim copy]` | `AssertionError: []` | 1 failed in 1.71s |
| a diff git cannot read reads as no change | `test_a_claim_listing_claim_copy_diff_or_parents_git_cannot_read_holds[diff]` | `AssertionError: []` | 1 failed in 1.88s |
| a lane commit whose parents git cannot read holds nothing | `test_a_claim_listing_claim_copy_diff_or_parents_git_cannot_read_holds[parents]` | `AssertionError: None` | 1 failed in 1.76s |
| a commit the re-judge check cannot resolve reads as nothing due | `test_a_commit_the_rejudge_command_cannot_resolve_mints_nothing_and_exits_1` | `AssertionError: assert 0 == 1` | 1 failed in 3.69s |
| a refused stderr line loses the intake's name | `test_a_commit_the_rejudge_command_cannot_resolve_mints_nothing_and_exits_1` | `AssertionError: the release re-judge check: 'no-such-commit' names no commit` | 1 failed in 2.92s |
| a sweep's mint refusal exits 0 | `test_a_sweep_whose_mint_refuses_mints_nothing_and_exits_1_saying_why` | `AssertionError: assert 0 == 1` | 1 failed in 4.30s |
| a refused stderr line loses the intake's name (the sweep) | `test_a_sweep_whose_mint_refuses_mints_nothing_and_exits_1_saying_why` | `AssertionError: the intake mint writes paths that carry uncommitted edits: docs/id-watermark - commit or set them aside, then re-run (the intake mint ` | 1 failed in 4.03s |
| the command judges the working directory whatever checkout it is given | `test_the_gate_command_judges_the_checkout_it_is_given_else_the_working_directory` | `AssertionError:   ok    plan-gate  no `single` row of this lane builds before its plan passes` | 1 failed in 2.18s |
| given no checkout, the command judges the working directory's parent | `test_the_gate_command_judges_the_checkout_it_is_given_else_the_working_directory` | `AssertionError:   ok    plan-gate  no `single` row of this lane builds before its plan passes` | 1 failed in 2.97s |
| a pass record's delta is not compared with the plan's line | `test_a_pass_record_whose_delta_is_not_the_plans_line_is_refused` | `assert False` | 1 failed in 3.99s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 7 commit" -->

### 8.4 Group 7's items for the coordinator

- **D7 proposed** (each kept as docstring prose "pending the coordinator's ruling"):
  - IF-242: "Pure functions plus one thin read through `kitlib.git`": purity.
    Checked: the four text calls (`items`, `has_done_when`, `changes`, `describe`)
    reach only the registry's Done-when section reader and string normalization,
    with no file, git, environment or write call in their closure; the claim-copy
    read reaches git alone, through the kit's git helpers: a lossless `ls-tree`
    listing and one `show`.
  - IF-294: "They write no state and invoke no git": purity. Checked: the module
    imports only `re` and the registry's front-matter parser (string and TOML
    parsing); the static call-closure walk over the five calls flags no file, git,
    subprocess, environment or write call; a listing's `read()` is the caller's.
  - IF-295: "and the remedy" (the hold line's wording): only the build-output hold
    carries it, and no test asserts it.
  - IF-295: "It reads git and the lane's records and writes nothing": checked
    statically through the command's closure. Git runs only as `diff`, `ls-tree`,
    `rev-list`, `rev-parse`, `merge-base`, `diff-tree`, `show` and
    `branch --show-current`; the process settings and git's squash message are
    read; the only output is the step line. There is no write, rename, removal or
    directory creation.
  - IF-303: "The operator reads named git trees and writes nothing": checked
    statically through the three calls' closure (the module's readers, the adoption
    calls, the intake's disposition-section parser, the verdict module's close-shape
    readers). Git runs only as `show`, `ls-tree`, `diff`, `log`, `rev-parse`,
    `cat-file` and `merge-base`, git's squash message is read, and nothing is
    written.
  - IF-304: "It writes nothing": IF-303's closure plus the command's console set-up
    and its one step line on standard output; no file is written.
- **X (false of the code, dropped)**: IF-229's "`release` is the only checkpoint it
  accepts": the command accepts the release and the stage-gate checkpoints (the
  parser offers every checkpoint but the merge one) and refuses only the merge
  checkpoint, as LLR-255 already states;
  `tests/test_rejudge.py::test_stage_gate_trigger_is_filed_through_the_cli_not_at_merge`
  files through the stage-gate checkpoint. The old cell carried the same error
  ("rejudge --checkpoint release"); the regenerated cell is the corrected form.
- **CLARITY cuts made**: LLR-255: "are a person's acts, so" (a rationale). LLR-264:
  "because no overlap, an already-judged queue state and a judgement already over
  these rows are ordinary answers" (a rationale); "the one allocator of a work-item
  id, as one bookkeeping commit" (statements LLR-153 and LLR-151 own).
- **MEANING corrections**: LLR-255's "the pure re-judge decision" loses "pure" (the
  decision reads git and hashes files at the revision; SR-215 says it runs no
  model, which stays true); its staging clause is restated from a precondition to
  what the staging does. SR-215 states neither, so no SR is amended.
- **SR amendments needed (the sitting's lesson)**: none. No clause added here
  states an applies-when, a precondition, an exception or a scope narrower than
  its parent. The checkout default, the commit default, the refusals, the prefix
  and the range's terminal scan each add a case inside SR-215's, SR-220's,
  SR-154's and SR-148's obligations.
- **IF-078's planner filing its plan rows queued (slice 3, 18.2 item 3)**: the
  owning CMP-008 row already states it. LLR-096 (the serialized dual-plan
  disposition, SR-155): "SELECT files the children as queued specs that pass the
  registry validator". It is driven by
  `tests/test_dual_plan_round.py::test_full_round_unattended_selects_and_files`
  (TC-098, which verifies LLR-096), and by
  `tests/test_plan_artifacts.py::test_filed_rows_are_ra_compliant_queued`
  (TC-074, the filer's row LLR-074, which says "appends registry-valid selected
  child WIs" but not "queued"). E, no amendment: nothing for the coordinator but
  to confirm.
- **IF-092's unified mint restoring what it wrote on a refusal (slice 3, 18.2 item
  3)**: no G7 row owns it, and no row states it. The mint writes in the
  bookkeeping commit's scratch worktree, so a converter refusal of one of its rows
  returns the refusal with nothing filed, no commit made and the checkout as it
  was. Two candidate owners, both outside G7:
  - **LLR-153**, the unified mint's own row (SR-174, SR-228; TC-147, whose
    `tests/test_intake.py` is module-tagged). Proposed text: "A refusal while the
    mint writes, a row the converter refuses among them, mints nothing: no row is
    filed, no commit is made and the checkout is left as it was." Its test is
    written and passes against the tree:
    `tests/test_intake.py::test_a_row_the_converter_refuses_mints_nothing_and_leaves_the_checkout`
    (in `tests_g7.py` as `PROPOSED_TESTS`, with its breakage in `cases_g7.py` as
    `PROPOSAL_CASES`: "a row the converter refuses is skipped, the rest
    committed"). TC-147 would state it. Cost: LLR-153 is long (4,557
    characters) and names code throughout (`next_wi_id`,
    `trace.read_watermark`, `context_block`, `flip_verified`,
    `adjudication_action`, `_apply_flips`, paths), so amending it means a whole
    scrub and a whole clause-to-test table.
  - **LLR-151**, the shared bookkeeping commit's row (G8's, constraining IF-186),
    as "a refusal from the step installs nothing and commits nothing". This is
    cheaper if G8 amends LLR-151 anyway. The same test, under TC-145, would need a
    function tag, because `tests/test_intake.py` is not TC-145's module.
  - Or leave it unstated as the requestor's behaviour (slice 3 classed it C).
    The coordinator's choice.
- **Judgement to confirm**: IF-286's "An unreadable tree reads as uncovered: the
  hold fails closed" is M on LLR-307's hold-naming-why clause ("an unreadable
  claim, unreadable current copy, or claimed row with no current active or closed
  specification holds naming why"). The cover read itself, at a tree git cannot
  read, answers no cover, so the blessing stays owed ("A blessing is owed when ...
  has no cover"). LLR-307 does not say in words that a cover git cannot read is
  no cover. Stating it would amend a 3,537-character row and its case TC-325,
  which names thirty-three test functions in its method text and would need a full scrub.
- **E rows quoted, not touched**: LLR-151 (IF-229's, IF-243's and IF-244's
  bookkeeping commit; IF-229's dirty-path refusal), LLR-210 (IF-243's
  adjudication row), LLR-254 (IF-229's due cases and open-item suppression),
  LLR-284 (IF-255's merge-slot read; it names code: `record_path(branch)`,
  `git show`), LLR-303 (IF-256's overrule sync; it names code), LLR-304
  (IF-256's migration; it names code), LLR-335 (IF-303's validation), LLR-345
  (IF-294's record change; amended here for IF-304). A slice that amends LLR-284,
  LLR-303 or LLR-304 must scrub it.
- **Found, not fixed**:
  - TC-260, untouched, names a flag in its text (`--dry-run`) and quotes the
    prefix in backticks.
  - TC-325 and TC-328 (LLR-307's and LLR-262's cases), untouched, name test
    functions in their method text.
  - LLR-262 (4,868 characters) and LLR-283 (4,378), untouched, name no code, but
    LLR-262 quotes the log's header syntax (`# commits: before..after`).
- **Pins**: no test pins any of the twelve bodies' prose or their cells' text or
  shape. `tests/test_frame_context.py` lists IF-229, IF-243 and IF-244 by id only.
  `intake.py` builds its `--help` from its whole module docstring (argparse
  `description=__doc__`), so the help prints the three new forms and their prose
  (the RESYNC entry's help-text sentence). `plan_gate.py` and
  `adoption_record.py` build theirs from the first paragraph only, which is
  unchanged. No body here has a template or dogfood twin.
- **The complexity ratchet** (found by the builder before the commit): the
  plan gate's unreadable-read test measured cognitive complexity 16 against
  the ratchet's 15; its hook-side readers moved into two small module-level
  helpers (a git reader that refuses chosen arguments, and the choice of what
  the hook cannot read), the test's four cases unchanged; each still fails
  against its breakage (the rows above, rerun after the change).

## 9. Group 8: the held-status refusal

### 9.1 The bodies

No body is migrated in this group: its clauses, held as docstring prose since slice 3, are classed in 9.2 with LLR-246's table.

### 9.2 Group 8's rows and cases

No body is migrated in this group: IF-196's body went in slice 3 (group 7). The
coordinator's ruling on slice 3's section 18.1, item 3 (section 22, ruling 4)
gives IF-196 a `constrains` link from LLR-246 (the builder added it to LLR-246's
`constrains` cell: a routed traced change the sitting judges) and states in
LLR-246 the four clauses slice 3 held in the held-status module's docstring as
"Pending slice 4 (LLR-246)". That paragraph is removed from the docstring: the
paragraph above it already says the refusal and the held-rung rule are
LLR-246's.

| Clause (held as docstring prose) | Class | Disposition |
|---|---|---|
| "a delta git cannot read is `[]`;" | B | withdrawn by the coordinator's ruling (section 24, ruling 2): not stated by LLR-246, since the kit does not state a fail-open as an accepted obligation; kept as plain docstring prose beside IF-196's body, saying that an unreadable delta currently reads as no status move and is refused in the marked arm only by the claim half's listing line. Its test, `tests/test_held_status.py::test_a_delta_git_cannot_read_is_no_status_move`, was shown red (9.3) and then removed with the clause |
| "a list git cannot produce and a search git cannot run are lines naming them;" | B | A-N, LLR-246 gains "A changed-path list git cannot produce, and a search git cannot run for a verdict's binding, each yield a refusal line naming the base or the row."; driven by `tests/test_held_status.py::test_a_list_git_cannot_produce_is_a_line_naming_its_base` and `tests/test_held_status_git.py::test_a_verdict_search_git_cannot_run_is_a_line_naming_the_row`; breakages: the listing failure gives no line; a failed verdict search reads as no binding |
| "a base side that fails counts every accepting row as a claim;" | B | A-N, LLR-246 gains "while a base side that cannot be read or does not parse reads as holding no rows, so every acceptance-claiming row of the side judged counts as a claim against it"; driven by `tests/test_held_status_git.py::test_a_base_side_that_does_not_parse_counts_every_accepting_row_as_a_claim`; breakage: a failed base side reads as the judged side |
| "and the marked arm's refusal has no exception." | B | A-N, LLR-246 gains "the marked arm grants no exception and refuses every held copy claim, a CLARITY re-acceptance bound to its judged text included", and its clause granting the exception to every held claim is corrected to the arms (MEANING, below); driven by `tests/test_held_status_git.py::test_the_marked_arm_refuses_a_bound_CLARITY_reacceptance_the_lane_rule_admits`; breakage: the marked arm applies the lane rule's exception |

**LLR-246** (MEANING; detail 3,378 to 3,686 characters, 3,738 before the coordinator's ruling withdrew the unread-delta clause (section 24): over 2,000; it gains
IF-196 in its `constrains` cell). Rewritten whole in contract voice, every code
name scrubbed (the two call signatures, the rung maps' module path and the
coordinator's re-export, the dial reader, the working-tree reader, the loop
refusal's composition, the claim's, the mint's, the bookkeeping commit's, the
residue writer's and the telemetry writer's function names, the step's name,
and git's two plumbing command names), each clause kept. It gains three of the
four clauses above (the coordinator's ruling withdrew the unread delta, section 24). **Corrected (MEANING):** the row said "A held claim is refused
unless it is a copy claim whose live Status is unchanged and accepting on both
sides, equals its copy at the commit, and has an accepted CLARITY amendment
verdict binding its equal accepted-text digest", granting the exception to
every held claim. The code grants it at landing alone: the lane rule (the
merge slot's lane-commit walk, which an admitted squash runs too, and a
non-admitted squash's one-commit reading of its index) asks the exception of
each copy claim, while the marked arm (the hook step's judgement of a commit
made under the loop marker outside a claimed lane, and every loop writer's)
appends every held copy claim with no exception. The clause now reads "At
landing a held claim is refused unless ...; the marked arm grants no exception
and refuses every held copy claim, a CLARITY re-acceptance bound to its judged
text included", and the dial sentence defines the marked arm on first use.
Its parents agree: SR-208 grants the exception only to "a lane's acceptance
claim" and refuses a marked autonomous commit outside a lane that "makes a
held acceptance claim" with none; SR-228 limits a held re-acceptance to a
CLARITY verdict and grants no path. One cut (CLARITY): "(re-exported by
agent_common as ACCEPTANCE_RUNGS)", how the coordinator module shares the one
table (a fact about this repository's code; its test still pins it). Clause to
test (TC-241; `tests/test_integrate_admission.py` module-tagged by TC-241,
`tests/test_held_status.py` and `tests/test_held_status_git.py` function-tagged,
two `tests/test_loop_provenance.py` nodes in its evidence):

| Clause | Test |
|---|---|
| the status-move reading reports every change to an off-spine status cell between two trees | `tests/test_integrate_admission.py::test_the_claim_writer_refuses_a_tree_carrying_a_held_status_change` (the tree the claim is about to commit against HEAD) |
| or between a base and the index | `tests/test_integrate_admission.py::test_the_held_status_pre_commit_step_judges_only_a_marked_commit` |
| a row added or removed with a status included | `tests/test_held_status_git.py::test_a_marked_commit_adding_or_removing_a_held_status_row_is_refused` |
| the needs file is read for its stakeholder tier | `tests/test_integrate_admission.py::test_a_stakeholder_status_is_held_at_the_needs_rung` |
| ~~a delta git cannot read is reported as no move~~ (withdrawn by the coordinator's ruling, section 24; its test removed) | none |
| the refusal names each move whose registry's rung the dial holds | `tests/test_integrate_admission.py::test_the_held_status_pre_commit_step_judges_only_a_marked_commit` (registry, row and rung named); `tests/test_held_status_git.py::test_a_marked_held_SN_demotion_outside_a_lane_is_refused` |
| the rung maps place the assumptions registry at DevStg-Boundary | `tests/test_loop_provenance.py::test_the_rung_map_names_every_off_spine_status_registry` |
| and the needs file, needs and stakeholders alike, at DevStg-Needs | `tests/test_held_status_git.py::test_a_lane_accepting_a_held_SN_with_its_copy_is_refused` (a need at DevStg-Needs); `tests/test_integrate_admission.py::test_a_stakeholder_status_is_held_at_the_needs_rung` (a stakeholder at DevStg-Needs, released below it) |
| an unmapped registry reads held | `tests/test_held_status.py::test_an_unmapped_registry_is_held`; `tests/test_integrate_admission.py::test_a_registry_missing_from_the_rung_map_is_held` |
| every live judgement reads the dial committed in a named tree, or staged in the index | `tests/test_loop_provenance.py::test_the_live_dial_reads_the_current_spelling_silently_from_a_chosen_tree` (a chosen commit, HEAD, and the index) |
| reading it as the acceptance level's working-tree reader does | same test (the working-tree reader gives the same rung) |
| an absent or unrecognised dial as the most-held rung | same test (the retired ordinal, key and enum, an unrecognised value, no policy); `tests/test_integrate_admission.py::test_the_pre_commit_step_holds_a_retired_dial_as_the_writers_do` |
| printing nothing | same two tests (nothing on either stream; no RETIRED line) |
| no live judgement reads the working file | `tests/test_integrate_admission.py::test_the_writers_and_the_slot_read_the_committed_dial_not_the_working_file` |
| every loop writer, under the loop marker, runs the refusal on the exact tree it is about to commit, immediately before it commits | `tests/test_held_status_git.py::test_each_loop_writer_outside_a_lane_refuses_a_held_acceptance` (claim, mint, telemetry; HEAD unchanged) |
| against the dial committed on trunk | same test, and `tests/test_held_status_git.py::test_a_handback_commit_outside_a_lane_refuses_a_held_status_move` (the trunk's committed dial) |
| the claim and the mint each commit through the one bookkeeping commit, which checks after writing the tree and before committing it | `tests/test_integrate_admission.py::test_the_claim_writer_refuses_a_tree_carrying_a_held_status_change`; `tests/test_integrate_admission.py::test_the_mint_writer_refuses_a_tree_carrying_a_held_status_change` (each refuses the tree it wrote, HEAD unchanged, its own write restored) |
| against the dial committed in the commit's parent | `tests/test_integrate_admission.py::test_the_writers_and_the_slot_read_the_committed_dial_not_the_working_file` (the claim) |
| every handback commit, the residue writer's included | `tests/test_held_status_git.py::test_a_handback_commit_outside_a_lane_refuses_a_held_status_move` (the handback writers' one commit, which the residue writer commits through) |
| and the telemetry commit | `tests/test_integrate_admission.py::test_the_telemetry_writer_refuses_a_tree_carrying_a_held_status_change`; `tests/test_held_status_git.py::test_each_loop_writer_outside_a_lane_refuses_a_held_acceptance[telemetry]` |
| the refusal fires only outside a claimed lane: a handback commit inside a lane passes, its lane judged at landing | `tests/test_held_status_git.py::test_a_marked_commit_inside_a_lane_passes_at_commit_and_is_judged_at_landing` |
| a step in the pre-commit hook's failing set | `tests/test_integrate_admission.py::test_the_held_status_pre_commit_step_judges_only_a_marked_commit` (the hook's failing-set line) |
| judges a squash landing by its lane commits | `tests/test_held_status_git.py::test_a_squash_landing_is_judged_by_its_lane_commits` |
| armed when the loop marker is set outside a claimed lane, judges a session commit through the hook, the index against the dial committed at HEAD | `tests/test_held_status_git.py::test_the_same_commit_marked_is_refused_by_the_hook_step`; `tests/test_integrate_admission.py::test_the_held_status_pre_commit_step_judges_only_a_marked_commit` |
| during a merge, the staged result against its first parent, less each status a merged side already carries | `tests/test_integrate_admission.py::test_the_held_status_step_judges_a_merge_by_what_neither_side_had` |
| a person's commit with no loop marker, other than a squash landing, is not judged where it is made | `tests/test_held_status_git.py::test_an_unmarked_plain_trunk_commit_accepting_a_held_row_passes`; `tests/test_held_status_git.py::test_a_squash_landing_is_judged_by_its_lane_commits[unmarked]` |
| every lane is judged at landing | `tests/test_held_status_git.py::test_loop_coordinator_and_reclaimed_lanes_are_judged_alike`; `tests/test_integrate_admission.py::test_a_person_s_own_lane_is_judged_like_any_other` |
| a held acceptance claim: a live status move into acceptance, a born-accepted row | `tests/test_held_status.py::test_a_live_flip_into_acceptance_is_a_claim` |
| an acceptance-cell or Status movement in its copy, or a copied accepted row's retirement | `tests/test_held_status.py::test_a_copy_entry_move_or_retirement_is_a_claim`; `tests/test_held_status_git.py::test_a_held_retirement_is_refused` |
| a claim only when present against every parent | `tests/test_held_status_git.py::test_a_refresh_merge_carrying_trunks_acceptances_lands` |
| the held set is every tier of the snapshotted registries, an unmapped registry held | `tests/test_held_status.py::test_HELD_TIERS_equals_the_snapshotted_tiers`; `tests/test_held_status.py::test_an_unmapped_registry_is_held` |
| the lane rule judges each lane commit after the parent-first rule | `tests/test_held_status.py::test_the_rule_rides_the_lane_commit_walk` |
| the merge slot and an admitted squash both run it | `tests/test_held_status_git.py::test_a_lane_accepting_a_held_SN_with_its_copy_is_refused`; `tests/test_held_status_git.py::test_a_squash_landing_is_judged_by_its_lane_commits` |
| a non-admitted squash judges its index as one lane commit | `tests/test_held_status_git.py::test_a_squash_not_admitted_is_judged_as_one_commit` |
| the dial at trunk HEAD for a landing | `tests/test_integrate_admission.py::test_the_writers_and_the_slot_read_the_committed_dial_not_the_working_file` (the slot) |
| and at the commit's parent for the marked arm | `tests/test_integrate_admission.py::test_the_pre_commit_step_holds_a_retired_dial_as_the_writers_do` (the dial committed at HEAD, the commit's parent) |
| at landing, the exception: a copy claim | `tests/test_held_status_git.py::test_a_held_CLARITY_reacceptance_bound_to_the_exact_text_lands`; `tests/test_held_status_git.py::test_a_held_CLARITY_act_carrying_an_edited_Drafted_sibling_lands` |
| whose live Status is unchanged and accepting on both sides | `tests/test_held_status_git.py::test_a_first_draft_under_a_bound_CLARITY_verdict_is_no_exception` |
| equal to its copy at the commit | `tests/test_held_status_git.py::test_a_copy_unequal_to_its_live_row_is_no_exception` |
| with an accepted CLARITY amendment verdict | `tests/test_held_status_git.py::test_an_unrecorded_or_unruled_CLARITY_binding_is_no_exception` (failed and pending outcomes, another row ruled); `tests/test_held_status_git.py::test_an_absent_or_unreadable_CLARITY_verdict_is_no_exception` |
| binding its equal accepted-text digest | `tests/test_held_status_git.py::test_held_text_changed_after_its_CLARITY_verdict_is_refused_at_the_slot`; `tests/test_held_status_git.py::test_a_binding_with_no_identity_cell_is_refused` |
| the marked arm grants no exception, refusing a bound CLARITY re-acceptance (new) | `tests/test_held_status_git.py::test_the_marked_arm_refuses_a_bound_CLARITY_reacceptance_the_lane_rule_admits` (new) |
| an unreadable or unparseable live registry or copy on the side judged yields a refusal naming it | `tests/test_held_status_git.py::test_an_unreadable_or_unparseable_registry_or_copy_is_refused_by_name` |
| a base side that cannot be read or does not parse reads as no rows, every acceptance-claiming row a claim (new) | `tests/test_held_status_git.py::test_a_base_side_that_does_not_parse_counts_every_accepting_row_as_a_claim` (new; the Drafted row is not) |
| a changed-path list git cannot produce is a line naming the base (new) | `tests/test_held_status.py::test_a_list_git_cannot_produce_is_a_line_naming_its_base` (new; the lane rule's line, and the marked arm refusing on it) |
| a search git cannot run for a verdict's binding is a line naming the row (new) | `tests/test_held_status_git.py::test_a_verdict_search_git_cannot_run_is_a_line_naming_the_row` (new) |
| the merge slot runs no separate held-status rung for loop lanes | `tests/test_held_status.py::test_the_slot_no_longer_runs_a_loop_lane_held_status_rung` |
| under the loop marker, a commit outside a claimed lane, other than a squash landing, is refused when it moves a held status | `tests/test_held_status_git.py::test_a_marked_held_SN_demotion_outside_a_lane_is_refused`; `tests/test_held_status_git.py::test_a_marked_commit_adding_or_removing_a_held_status_row_is_refused` |
| or makes a held acceptance claim | `tests/test_held_status_git.py::test_the_same_commit_marked_is_refused_by_the_hook_step`; `tests/test_held_status_git.py::test_each_loop_writer_outside_a_lane_refuses_a_held_acceptance` |
| a marked commit inside a lane is judged at landing | `tests/test_held_status_git.py::test_a_marked_commit_inside_a_lane_passes_at_commit_and_is_judged_at_landing` |
| an unmarked plain trunk commit is not judged | `tests/test_held_status_git.py::test_an_unmarked_plain_trunk_commit_accepting_a_held_row_passes` |
| a row tagged both MEANING and CLARITY reads MEANING | `tests/test_held_status_git.py::test_an_unrecorded_or_unruled_CLARITY_binding_is_no_exception[ruled MEANING then CLARITY]` and `[ruled CLARITY then MEANING]` |
| a MEANING+BLESS ruling is no exception | `tests/test_held_status_git.py::test_a_held_MEANING_BLESS_reacceptance_is_refused` |

Every clause is driven; none is brought back. The five new tests carry
TC-241's function tag, as both modules' TC-241 tests do.

**Cases amended** (text only, `Accepted`): **TC-241**'s method (2,086 to
2,675 characters; 2,748 before the ruling's withdrawal) gains the four new clauses as driven (a base side whose
needs file does not parse read as holding no rows, an accepted need then a
claim and a Drafted one not; a list
git cannot produce and a verdict search git cannot run each a line naming the
base or the row, the marked arm refusing on the listing line) and the marked
arm refusing a staged CLARITY re-acceptance bound to its exact text that the
lane rule admits on the same tree. Its expected (839 to 1,289; 1,346 before the ruling) corrects "A
held claim is refused unless ..." to the arms, as LLR-246 now reads, and
states the base side, the listing and the search (the unread delta withdrawn by the ruling, section 24). It names
no code. It states no clause another row owns.

### 9.3 Group 8's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| the off-spine move walk reports a move when git cannot answer | `test_a_delta_git_cannot_read_is_no_status_move` | `AssertionError: assert [{'registry':... 'after': ''}] == []` | 1 failed in 0.31s |
| a changed-path list git cannot produce gives no line | `test_a_list_git_cannot_produce_is_a_line_naming_its_base` | `AssertionError: []` | 1 failed in 0.29s |
| a verdict search git cannot run reads as no binding | `test_a_verdict_search_git_cannot_run_is_a_line_naming_the_row` | `AssertionError: commit b056f26a9f: stakeholder-needs SN-001 claims acceptance on a held rung (DevStg-Needs; operator_accepts_through = DevStg-Release)` | 1 failed in 17.58s |
| a base side that fails reads as the judged side | `test_a_base_side_that_does_not_parse_counts_every_accepting_row_as_a_claim` | `AssertionError: ('SN-001', '')` | 1 failed in 9.45s |
| the marked arm applies the lane rule's exception | `test_the_marked_arm_refuses_a_bound_CLARITY_reacceptance_the_lane_rule_admits` | `AssertionError:` | 1 failed in 15.70s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 8 commit" -->

### 9.4 Group 8's items for the coordinator

- **The constrains link (added by the builder in this group's commit):** LLR-246 gains IF-196 in its
  `constrains` cell (IF-196 stays constrained by LLR-249 as well). A routed
  traced change, owed to the sitting with the row.
- **The docstring edit (applied by the builder):** the held-status module's "Pending slice 4
  (LLR-246): ..." paragraph is removed (DOCSTRING_EDITS); the paragraph above
  it already names LLR-246 as the refusal's row. No test pins it, the module
  builds no help text, and the line-number pin (`tests/test_generated_newlines.py`)
  is in another file.
- **MEANING correction:** LLR-246's exception clause, as above; TC-241's
  expected likewise. Both now agree with SR-208, which grants the exception to
  a lane's claim only.
- **CLARITY cut:** "(re-exported by agent_common as ACCEPTANCE_RUNGS)" (how the
  coordinator module shares the one table: a fact about this repository's code).
- **Judgement, SR-208 (the sitting's lesson):** the new "a delta git cannot read
  is reported as no move" is a fail-open of the status-move reading; SR-208
  states no git-failure condition. In the marked arm the same failure is
  refused by the claim half's listing line (both halves list the same diff
  against the same base), so a commit is not admitted by it in practice, but no
  code ties the two reads together. No SR amendment proposed; the coordinator
  may prefer the move half to fail closed (a code change) or SR-208 to say so.
  The other three new clauses refuse more (the base side, the two lines) or
  follow SR-208 (the marked arm's no exception), so none narrows a parent.
- **D7:** none. **X:** none. **Brought back:** none. **E rows touched:** none.
- **Found, not fixed:** (1) The handback writers read the dial committed at the
  trunk checkout's HEAD, while LLR-246 also says the marked arm reads the dial
  at the commit's parent; the two agree when the handback's worktree is cut
  from trunk's HEAD, as every test's is, and the row states both as it did
  before. (2) The held-status module's move refusal (`held_status_refusal`)
  has no caller in the kit's scripts, only an export list in a test; the marked
  arm composes the same per-move lines itself. (3) A row entering its copy
  accepted is a copy claim in the code; LLR-246 reads it as "a Status movement
  in its copy" (from absent), unchanged.
- **Pins:** none. No test reads LLR-246's or TC-241's text, the removed
  paragraph, or an interface cell of IF-196.
- **Smoke:** the two in-process tests join the smoke tier (+2);
  `tests/test_held_status_git.py` is in `SLOW_MODULES` (+3 outside it).

## 10. Group 9: the agent loop, its configuration and its common surfaces

### 10.1 The bodies

#### IF-015 (git, CMP-008; LLR-028) in `project-trajectory/scripts/agent_loop.py`

Old body:

    the unattended coordinator's effect on the repository it runs
    in. A plain launch drives the claim / work / merge cycle by COMMITTING to
    its own checkout and never pushing while the declared push policy is
    `operator`, which is what ships — advancing the remote stays an operator act. A
    per-checkout kernel advisory lock refuses a second coordinator in the same
    worktree rather than letting two of them interleave commits. The stop is
    always named by an exit code: 0 DONE, 2 preflight or config failure, 3
    BLOCKED, 4 stall abort, 5 WAITING on a rate limit, 6 iteration budget
    exhausted while still running, 7 NEEDS-OPERATOR, 8 paused on the tracked pause
    file, 9 REVIEW-OWED, 11 RESTART after the imported Python source moves, 12
    the commit-check failure cap when the lane's consecutive failed rounds reach
    it, checked at run start for a resumed lane and after each recorded failure (10 remains
    retired). A restart stops at the session/admission boundary and
    preserves the branch evidence for a fresh launcher invocation. Preflight
    refuses to start iteration 1 — rather than hanging or committing under a
    wrong identity — when the agent executable is missing, the working directory
    is not a git repository, or a privacy-checked repo's effective author email
    is not in the exempt allowlist.

New form (the generated cell, joined): the checkout the coordinator runs in, which it advances by its own commits; the coordinator's stop, named by one exit code: 0 done · 2 a preflight, configuration or command-line refusal · 3 blocked · 4 stall · 5 waiting on a usage limit · 6 iteration budget exhausted while still running · 7 needs the operator · 8 paused · 9 review owed · 11 restart for moved coordinator code · 12 the commit-check failure cap

| Clause | Class | Disposition |
|---|---|---|
| "the unattended coordinator's effect on the repository it runs in." | F | stays: the form; what crosses: the checkout the coordinator writes |
| "A plain launch drives the claim / work / merge cycle by COMMITTING to its own checkout" | B | E, LLR-143: "merges each finished branch through the serial merge slot" |
| "and never pushing while the declared push policy is `operator`," | B | E, LLR-143: "Never pushes." |
| "which is what ships — advancing the remote stays an operator act." | C | leaves the body; a fact about the shipped default and a rationale |
| "A per-checkout kernel advisory lock" | B | E, LLR-029: "Takes an OS advisory lock the kernel releases on process death, so no stale-pid file wedges the next run. The lock scope is per-worktree" |
| "refuses a second coordinator in the same worktree" | B | E, LLR-030: "Refuses a second coordinator holding the same per-worktree lock" |
| "rather than letting two of them interleave commits." | B | E, LLR-030: "preventing a two-writer race" |
| "The stop is always named by an exit code:" | B | M, LLR-028: "The coordinator stops with the exit code assigned to the end state it reached" |
| "0 DONE, 2 preflight or config failure, 3 BLOCKED, 4 stall abort, 5 WAITING on a rate limit, 6 iteration budget exhausted while still running, 7 NEEDS-OPERATOR, 8 paused on the tracked pause file, 9 REVIEW-OWED, 11 RESTART after the imported Python source moves, 12 the commit-check failure cap" | F | stays: the form; the code alphabet, each code with its one-phrase meaning; the form adds that the argument parser's refusal of a command line is also 2 |
| "when the lane's consecutive failed rounds reach it," | B | E, LLR-343: "the cap decision returns exit 12 at the maximum and reports the count" |
| "checked at run start for a resumed lane and after each recorded failure" | B | E, LLR-343: "At run start and after each committed failed-checks record, the cap decision returns exit 12 at the maximum and reports the count." |
| "(10 remains retired)." | C | leaves the body; history: a retired code |
| "A restart stops at the session/admission boundary and preserves the branch evidence for a fresh launcher invocation." | B | A-T, LLR-028 gains "A coordinator whose own imported code has moved stops at its next session or claim boundary with the restart code: it claims nothing further, and each claimed assignment stays claimed, with no hand-back, its committed work left on its branch for the next launch."; driven by `tests/test_coordinator_code_drift.py::test_worker_rechecks_after_a_blackout_wait`; `tests/test_dispatch.py::test_code_drift_stops_before_a_new_claim`; `tests/test_dispatch.py::test_a_code_restart_parks_the_assignment_without_a_handback`; `tests/test_dispatch.py::test_restart_drain_preserves_other_finished_lane_for_fresh_code`; the three dispatcher tests gain TC-028's tag |
| "Preflight refuses to start iteration 1" | B | E, LLR-027: "Refuses a non-git dir, a missing agent CLI, or a private author under privacy-check with a typed nonzero exit rather than hanging." |
| "— rather than hanging or committing under a wrong identity —" | C | leaves the body; rationale |
| "when the agent executable is missing, the working directory is not a git repository, or a privacy-checked repo's effective author email is not in the exempt allowlist." | B | E, LLR-027: "Refuses a non-git dir, a missing agent CLI, or a private author under privacy-check" |

#### IF-253 (file, CMP-008; LLR-280) in `project-trajectory/scripts/agent_loop.py`

Old body:

    the per-model guardrails payloads a repository may vendor
    beside its default core. A file `docs/guardrails/core.<substring>.md`, the
    substring one or more characters, is a payload for every model whose name
    contains that substring, matched case-insensitively as the guardrails policy
    matches. When several match, the longest substring wins and equal lengths
    fall to name order. The payload replaces `core.md` for that session: its
    BEGIN/END KIT CORE block is injected when it carries one, else the whole
    file. A session the policy does not guard reads no payload, and an
    unreadable chosen file is treated as an absent core. The kit ships no
    payload and names no model; the file names are the repository's.

New form (the generated cell, joined): per-model guardrails payloads a repository may vendor beside its default guardrails core: Markdown files, each named as the default core is with a model-name substring of one or more characters before its extension, each optionally carrying a block between KIT CORE begin and end markers

| Clause | Class | Disposition |
|---|---|---|
| "the per-model guardrails payloads a repository may vendor beside its default core." | F | stays: the form |
| "A file `docs/guardrails/core.<substring>.md`, the substring one or more characters," | F | stays: the form; the payload file's naming, stated without the path or the file name |
| "is a payload for every model whose name contains that substring," | B | M, LLR-280: "reads the first one the guardrails policy's own matcher matches against the model name" |
| "matched case-insensitively as the guardrails policy matches." | B | M, LLR-280: "the guardrails policy's own matcher" |
| "When several match, the longest substring wins and equal lengths fall to name order." | B | M, LLR-280: "orders their substrings longest first and then by name" |
| "The payload replaces `core.md` for that session:" | B | M, LLR-280: "reads the first one the guardrails policy's own matcher matches against the model name, reading the default core when none matches or no model is named" |
| "its BEGIN/END KIT CORE block is injected when it carries one," | B | M, LLR-280: "The block between the KIT CORE markers is extracted from the chosen file as from the default core" |
| "else the whole file." | B | A-T, LLR-280 gains "a file carrying no such block being read whole"; driven by `tests/test_guardrails_payload.py::test_the_longest_matching_substring_selects_the_payload`; the broad payload carries no block and is read whole |
| "A session the policy does not guard reads no payload," | B | M, LLR-280: "Whether a session is guarded stays that composition's call on the policy, made before the payload is read." |
| "and an unreadable chosen file is treated as an absent core." | B | M, LLR-280: "an unreadable chosen file reads as no core" |
| "The kit ships no payload and names no model;" | B | E, SR-223: "the kit ships no payload of its own, and so names no model to the selection" |
| "the file names are the repository's." | C | leaves the body; kept as docstring prose |

#### IF-045 (file, CMP-008; LLR-044) in `docs/agents.toml`

Old body:

    the pair-row model registry — one `[agent.<ID>]` table per
    model-by-route pair. `family` is the identity key (who trained the model),
    with `model` and `version` beside it; `tier` is `strong`, `medium` or
    `quick`, and a legacy `weak` reads as `quick`; `cmd_template` carries the
    `{model}` and optional `{prompt}` substitution slots, and a template with no
    `{prompt}` takes the prompt on stdin; `env` is a `KEY=value` list merged over
    the inherited environment, where empty means the ambient environment; `notes`
    is the failure-context text echoed at a missing-CLI or cooldown page. The
    table IS the allow matrix: a router is a second pair row with its own id. A
    second account is an `[account.<ID>]` table (`cli`, `notes`, an optional
    `env`, an optional `token_file_variable`, `verified`) named by a qualified
    enable-list entry `ROUTE@ACCOUNT`; every entry cools on its own. An
    account id names the account's home, so it is `[A-Z0-9][A-Z0-9-]*` and
    never a Windows device name, and its fields are strings. The route id is
    a join key and is never parsed, and a legacy `Provider` column reads as
    `family`. The selectable pool is this registry composed against the
    ordered enable-list file; an absent enable-list turns managed routing off.

New form (the generated cell, joined): the pair-row model registry, TOML: one agent table per model-by-route pair, keyed by its route id, carrying family (who trained the model), model, version, tier (strong, medium or quick), cmd_template (the command, with a model slot and an optional prompt slot), env (a list of KEY=value entries) and notes (the route's failure-context text), a router being a second pair row with its own id; and one account table per second account, keyed by its account id (a capital letter or digit, then capitals, digits and hyphens, never a Windows device name), carrying cli, notes, an optional env, an optional token_file_variable and verified, each a string, the account named by an enable-list entry that qualifies a route with it after an at sign

| Clause | Class | Disposition |
|---|---|---|
| "the pair-row model registry — one `[agent.<ID>]` table per model-by-route pair." | F | stays: the form |
| "`family` is the identity key (who trained the model), with `model` and `version` beside it;" | F | stays: the form |
| "`tier` is `strong`, `medium` or `quick`," | F | stays: the form |
| "and a legacy `weak` reads as `quick`;" | B | A-T, LLR-044 gains "a legacy weak tier reading as quick"; driven by `tests/test_agent_route.py::test_weak_is_a_legacy_alias_for_quick`; the test gains TC-046's tag |
| "`cmd_template` carries the `{model}` and optional `{prompt}` substitution slots," | F | stays: the form |
| "and a template with no `{prompt}` takes the prompt on stdin;" | B | E, LLR-026: "when the command template carries no prompt slot (the default for both provider tools), delivers the prompt on the child's standard input" |
| "`env` is a `KEY=value` list" | F | stays: the form |
| "merged over the inherited environment," | B | M, LLR-044: "merges a row's environment entries over the inherited environment into its launch" |
| "where empty means the ambient environment;" | B | A-T, LLR-044 gains "an empty list leaving it the inherited one"; driven by `tests/test_agent_loop_env.py::test_empty_env_inherits_the_ambient_environment`; `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id` |
| "`notes` is the failure-context text" | F | stays: the form |
| "echoed at a missing-CLI or cooldown page." | B | A-T, LLR-044 gains "A row's notes are shown beside it on the operator's pool page and beside the preflight refusal that names its command-line tool absent."; driven by `tests/test_agent_route.py::test_pool_context_lists_state_and_notes`; `tests/test_agent_loop_review.py::test_preflight_missing_cli_carries_notes_hint`; both tests gain TC-046's tag |
| "The table IS the allow matrix:" | C | leaves the body; a framing of the table's role |
| "a router is a second pair row with its own id." | F | stays: the form |
| "A second account is an `[account.<ID>]` table (`cli`, `notes`, an optional `env`, an optional `token_file_variable`, `verified`)" | F | stays: the form |
| "named by a qualified enable-list entry `ROUTE@ACCOUNT`;" | F | stays: the form |
| "every entry cools on its own." | B | M, LLR-044: "selection, preference and cooldowns carry that entry rather than its bare route id" |
| "An account id names the account's home," | C | leaves the body; why the id is so constrained: the account boundary is LLR-336's and LLR-305's |
| "so it is `[A-Z0-9][A-Z0-9-]*` and never a Windows device name, and its fields are strings." | F | stays: the form; the account id's grammar and the fields' type; a table breaking them is a named registry error (LLR-336: "malformed tables are named registry errors and dropped") |
| "The route id is a join key and is never parsed," | B | A-T, LLR-044 gains "reading a row's family, model and version from its own columns and never out of its id"; driven by `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id` |
| "and a legacy `Provider` column reads as `family`." | B | M, LLR-044: "a legacy provider column reading as the family" |
| "The selectable pool is this registry composed against the ordered enable-list file;" | B | M, LLR-044: "a registry row is read only through the entry's route" |
| "an absent enable-list turns managed routing off." | B | M, LLR-044: "An absent enable list holds no entry" |

#### IF-162 (file, CMP-008; LLR-044) in `docs/agents-enabled`

Old body:

    the enable-list, and the CONSENT surface for managed model
    selection — routing is on when this file holds at least one entry line and
    off when it is absent, empty or all comments; one that exists but cannot be
    read is an error, never routing off. One entry per line in preference
    order: a registry id, or a version-less token resolved against the model
    registry to the exact id, else the newest row in its Family-Model line,
    optionally qualified `@ACCOUNT` by an account table of docs/agents.toml
    whose cli is the route's (WI-798; unqualified = the person's ambient
    login); optionally followed by whitespace-separated
    `<PHASE>=<int>` draw weights over BUILD|REVIEW|CRITIQUE|DESIGN-CHECK, an
    unannotated entry weighing 1 everywhere. Blank lines and `#` lines are
    skipped, so this header is not part of the list. An unresolvable token, a
    malformed annotation and two lines resolving to one id with different
    weights each fail preflight loudly, naming the offending line — never a
    silent fall-back to the single-model path.

New form (the generated cell, joined): the enable list, plain text: one entry per line in preference order, an entry being a registry id or a version-less token, optionally qualified by an account id after an at sign, then optionally whitespace-separated draw weights, each PHASE=weight with PHASE one of BUILD, REVIEW (both reviewer legs), CRITIQUE, DESIGN-CHECK or ADJUDICATE and the weight a non-negative integer, an unannotated entry weighing 1 in every phase; blank lines and lines opening with a hash are not entries

| Clause | Class | Disposition |
|---|---|---|
| "the enable-list, and the CONSENT surface for managed model selection —" | B | M, LLR-044: "the consent surface whose presence turns managed selection on is the enable list" |
| "routing is on when this file holds at least one entry line" | B | M, LLR-044: "the consent surface whose presence turns managed selection on is the enable list" |
| "and off when it is absent," | B | M, LLR-044: "An absent enable list holds no entry" |
| "empty or all comments;" | B | A-N, LLR-044 gains "nor does an empty one or one holding only blank and comment lines"; driven by `tests/test_agent_route.py::test_an_empty_or_comment_only_enable_list_leaves_managed_selection_off`; comment lines read as entries |
| "one that exists but cannot be read is an error, never routing off." | B | M, LLR-044: "one that exists but cannot be read is refused as an error rather than read as absent" |
| "One entry per line in preference order:" | B | M, LLR-044: "Each enable-list line is one entry, in preference order" |
| "a registry id, or a version-less token" | F | stays: the form |
| "resolved against the model registry to the exact id, else the newest row in its Family-Model line," | B | A-T, LLR-044 gains "an entry naming a row's id resolving to that row and any other token to the newest row whose family and model it names"; driven by `tests/test_agent_route.py::test_resolve_exact_id_precedence`; `tests/test_agent_route.py::test_resolve_versionless_newest_skips_preview`; the exact-id test gains TC-046's tag |
| "optionally qualified `@ACCOUNT`" | F | stays: the form |
| "by an account table of docs/agents.toml whose cli is the route's" | B | E, LLR-336: "ROUTE@ACCOUNT resolves only to a declared account with the route CLI" |
| "(WI-798;" | C | leaves the body; a work-item citation |
| "unqualified = the person's ambient login);" | B | E, LLR-336: "an unqualified entry has its route env only and no kit-held home or sign-in gate" |
| "optionally followed by whitespace-separated `<PHASE>=<int>` draw weights over BUILD\|REVIEW\|CRITIQUE\|DESIGN-CHECK," | F | stays: the form; the annotation grammar; the form names the phase vocabulary the parse accepts, which also holds ADJUDICATE (the old list was short of the code) |
| "an unannotated entry weighing 1 everywhere." | F | stays: the form; the documented default |
| "Blank lines and `#` lines are skipped," | F | stays: the form; the comment grammar |
| "so this header is not part of the list." | C | leaves the body; a remark about this file |
| "An unresolvable token, a malformed annotation and two lines resolving to one id with different weights each fail preflight loudly, naming the offending line —" | B | A-T, LLR-044 gains "An entry that resolves to no row, a malformed draw-weight annotation, and two lines resolving to one row with different weights are each an error naming the entry, and an enable-list error fails the launch's preflight."; driven by `tests/test_agent_route.py::test_resolve_token_unresolvable`; `tests/test_agent_route.py::test_malformed_annotation_fails_preflight_naming_the_line`; `tests/test_agent_route.py::test_conflicting_id_redeclaration_fails_but_identical_dedups`; `tests/test_agent_loop_review.py::test_enabled_id_not_in_registry_fails_preflight`; three tests gain TC-046's tag |
| "never a silent fall-back to the single-model path." | C | leaves the body; rationale |

#### IF-163 (file, CMP-008; LLR-075) in `docs/status.md`

Old body:

    the forward-only blackboard's HAND-AUTHORED bytes — everything
    outside the GENERATED STATUS marker pair — read as data by the kit's checks
    and by a resuming session; the block between the markers is its writer's
    own row. Markdown with `##` sections: `## Current State` is the section a
    stopping coordinator excerpts into its exit banner (the generated block
    rides inside that excerpt as the writer's bytes). Only what must happen
    NEXT belongs here — what already happened lives in log.md — so a work-item
    id recorded closed must not appear in the hand-authored prose, and a claim
    naming one there is refused; inside the generated block that rule stands
    down, because the generated frontier legitimately names queued ids.

New form (the generated cell, joined): the status page's hand-authored text: Markdown with second-level sections, a Current State section among them, everything outside the generated-status marker pair, the block between the markers being another writer's

| Clause | Class | Disposition |
|---|---|---|
| "the forward-only blackboard's HAND-AUTHORED bytes — everything outside the GENERATED STATUS marker pair —" | F | stays: the form |
| "read as data by the kit's checks and by a resuming session;" | C | leaves the body; who reads it |
| "the block between the markers is its writer's own row." | F | stays: the form; the block is another surface's |
| "Markdown with `##` sections:" | F | stays: the form |
| "`## Current State` is the section" | F | stays: the form; a section the page carries |
| "a stopping coordinator excerpts into its exit banner (the generated block rides inside that excerpt as the writer's bytes)." | B | D7 proposed (docstring prose outside the body, pending the coordinator): the content of the coordinator's stop banner, a message the operator reads: the kind the coordinator granted as a message's wording (slice 2's IF-169 and IF-018); no consumer parses the banner and no test drives the excerpt, and no row states the banner, so stating it would touch a coordinator row (LLR-028's parent states typed outcomes, not the banner) for a line a person reads |
| "Only what must happen NEXT belongs here — what already happened lives in log.md —" | C | leaves the body; a convention; kept as docstring prose |
| "so a work-item id recorded closed must not appear in the hand-authored prose," | B | M, LLR-075: "Finds the ids of done work items in the hand-authored part of the status page, outside its generated block, reporting each as a warning in the plain check and as an error that fails the strict check" |
| "and a claim naming one there is refused;" | B | E, LLR-140: "or the id named in the hand-authored prose of the status page" |
| "inside the generated block that rule stands down," | B | M, LLR-075: "stands down inside the generated block" |
| "because the generated frontier legitimately names queued ids." | C | leaves the body; rationale |

#### IF-179 (call, CMP-008; LLR-339), no body at the base; its body goes in `project-trajectory/scripts/agent_common.py`

Old cell (no body stated it):

    git(root, *argv) -> (code, out); trunk_name(root) -> the declared trunk's name, or raises TrunkUndeclared naming the key

New form (the cell rewritten in group 8's commit, the body introduced equal to it in the next): request: a repository root and a git argument list, or a repository root alone; answer: git's exit code and its output, git's error output joined after it when the exit code is not zero; or the declared trunk's name, or a refusal naming the declaration and the line to write

| Clause | Class | Disposition |
|---|---|---|
| "git(root, *argv)" | S | a binding name: docstring prose outside the body; the git call's name and signature |
| "-> (code, out);" | F | stays: the form; the answer: git's exit code and output |
| "trunk_name(root)" | S | a binding name: docstring prose outside the body; the trunk reader's name and signature |
| "-> the declared trunk's name," | F | stays: the form |
| "or raises TrunkUndeclared" | S | a binding name: docstring prose outside the body; the refusal's exception name; the refusal itself is the form's |
| "naming the key" | B | M, LLR-339: "an absent, non-text or empty declaration, or one that names no local branch, is refused naming the declaration by every reader that judges or writes against the trunk" |

#### IF-189 (call, CMP-008; LLR-339) in `project-trajectory/scripts/agent_common.py`

Old body:

    `default_base(root)`, the integration base a claimed branch's
    change is read from by the per-change readability report: the merge base of
    HEAD with the declared trunk, in a single checkout as in a linked worktree;
    HEAD on an unrelated history, None on an unborn HEAD — which the caller
    treats as an unreadable change rather than an empty one; and
    `TrunkUndeclared` when the trunk's declaration cannot be read.

New form (the generated cell, joined): request: a repository root; answer: the commit the checkout's tip last shares with the declared trunk, the checkout's own tip when they share none, or none on a checkout with no commit; or a refusal naming the trunk's declaration

| Clause | Class | Disposition |
|---|---|---|
| "`default_base(root)`," | S | a binding name: docstring prose outside the body |
| "the integration base" | F | stays: the form; the answer's kind |
| "a claimed branch's change is read from by the per-change readability report:" | C | leaves the body; who calls it: the requestor's use |
| "the merge base of HEAD with the declared trunk, in a single checkout as in a linked worktree;" | B | M, LLR-339: "A lane's integration base is its merge base with the declared trunk, in a single checkout as in a linked worktree" |
| "HEAD on an unrelated history," | B | M, LLR-339: "with no merge base, as on a history sharing no commit with the trunk, it is the checkout's own tip" |
| "None on an unborn HEAD —" | B | M, LLR-339: "and a checkout with no commit has none" |
| "which the caller treats as an unreadable change rather than an empty one;" | C | leaves the body; the requestor's own behaviour; no promise of this seam |
| "and `TrunkUndeclared` when the trunk's declaration cannot be read." | B | M, LLR-339: "an absent, non-text or empty declaration, or one that names no local branch, is refused naming the declaration by every reader that judges or writes against the trunk" |

#### IF-224 (call, CMP-008; LLR-259) in `project-trajectory/scripts/agent_common.py`

Old body:

    `operator_accepts_spine(docs, registry)`, read by the operator's
    acceptance brief to set apart the owing chains the operator-acceptance dial
    releases to an adjudicator: True (held) for a spine registry whose rung the
    dial holds and for one no rung map names, False for a released one. The
    brief asks it once per spine tier per rendering and keeps no rung table of
    its own. The intake mint asks it once per row a sitting ruled MEANING, so
    each row is read at its own rung.

New form (the generated cell, joined): request: a documentation directory and a spine registry's path or name; answer: whether the declared operator-acceptance level holds that registry's rows for the operator, held or released

| Clause | Class | Disposition |
|---|---|---|
| "`operator_accepts_spine(docs, registry)`," | S | a binding name: docstring prose outside the body |
| "read by the operator's acceptance brief to set apart the owing chains the operator-acceptance dial releases to an adjudicator:" | B | M, LLR-259: "The operator's acceptance brief asks the shared acceptance-dial predicate once per spine tier" |
| "True (held) for a spine registry whose rung the dial holds" | B | M, LLR-259: "takes the tiers the declared acceptance level releases" |
| "and for one no rung map names," | B | A-T, LLR-259 gains "The predicate answers a registry no rung map names as held."; driven by `tests/test_acceptance_level.py::test_operator_accepts_spine_is_DERIVED_and_fails_safe`; the test gains TC-252's tag |
| "False for a released one." | B | M, LLR-259: "takes the tiers the declared acceptance level releases" |
| "The brief asks it once per spine tier per rendering and keeps no rung table of its own." | B | M, LLR-259: "asks the shared acceptance-dial predicate once per spine tier (requirements, design rows and test cases), each tier's registry taken from the spine's registry list, and takes the tiers the declared acceptance level releases; the brief holds no rung table of its own" |
| "The intake mint asks it once per row a sitting ruled MEANING, so each row is read at its own rung." | C | leaves the body; the requestor's own behaviour (the intake mint, CMP-008, whose rows are group 7's); no promise of this seam; kept as docstring prose |

#### IF-098 (call, CMP-008; LLR-162) in `project-trajectory/scripts/prompts.py`

Old body:

    the generated prompt catalogue's row source. `catalog_rows()`
    returns `(key, file, slots, digest)` for every shipped prompt whose file is
    present, sorted by key, and the catalogue reads nothing but it and
    `fragment_rows()` — so the document cannot disagree with the loader about what ships or with what
    slots. A key whose file is absent is omitted from the rows and reported by
    `preflight`, not rendered as a blank entry. `fragment_rows()` returns
    `(file, slot, digest)` for every composed fragment in `KIT_FRAGMENTS` (a
    file a brief composes into a slot at render time), digested over the same
    normalized text; a fragment that is absent, unreadable or empty after its
    notes raises `PromptError` rather than being omitted or digested as empty.

New form (the generated cell, joined): request: nothing; answer: one row per shipped prompt whose template is present, sorted by key, giving its key, its file, its slot names sorted and joined by semicolons, and its digest; or one row per composed fragment, sorted by file, giving its file, the slot it fills and its digest, refused with a prompt error naming a fragment that is absent, unreadable or empty

| Clause | Class | Disposition |
|---|---|---|
| "the generated prompt catalogue's row source." | C | leaves the body; what the seam is |
| "`catalog_rows()`" | S | a binding name: docstring prose outside the body |
| "returns `(key, file, slots, digest)`" | F | stays: the form |
| "for every shipped prompt whose file is present, sorted by key," | B | M, LLR-162: "The catalogue's prompt rows give, sorted by key, each shipped prompt's key, file, slots and digest" |
| "and the catalogue reads nothing but it and `fragment_rows()` —" | B | E, LLR-164: "it takes no arguments and reads only the shipped templates and composed fragments" |
| "so the document cannot disagree with the loader about what ships or with what slots." | C | leaves the body; rationale |
| "A key whose file is absent is omitted from the rows" | B | D7 proposed (docstring prose outside the body, pending the coordinator): a defence for a kit missing a template it ships, outside the supported workflows: every declared key has a shipped file (pinned by the prompt suite's every-declared-key test) and the launch preflight refuses a missing one (LLR-162, M below); no consumer relies on the omission and no test drives it; slice 3's IF-316 "or the generator is not beside this script" was granted on the same ground. Stating it in LLR-162 would also narrow SR-146's "the catalogue lists every shipped prompt with its digest" |
| "and reported by `preflight`," | B | M, LLR-162: "the launch preflight turns a missing template into a launch-time refusal" |
| "not rendered as a blank entry." | B | D7 proposed (docstring prose outside the body, pending the coordinator): the same defence as the omission above, its other half |
| "`fragment_rows()`" | S | a binding name: docstring prose outside the body |
| "returns `(file, slot, digest)`" | F | stays: the form |
| "for every composed fragment in `KIT_FRAGMENTS`" | B | M, LLR-162: "The kit declares each composed fragment and the slot it fills" |
| "(a file a brief composes into a slot at render time)," | C | leaves the body; what a fragment is |
| "digested over the same normalized text;" | B | M, LLR-162: "digest its normalized text" |
| "a fragment that is absent, unreadable or empty after its notes raises `PromptError` rather than being omitted or digested as empty." | B | M, LLR-162: "and refuse with the prompt error when it is absent, unreadable or empty rather than omitting it or digesting it as empty" |

#### IF-291 (call, CMP-008; LLR-316) in `project-trajectory/scripts/agent_policy.py`

Old body:

    blackout_at(docs, t=None) is the single policy-reading boundary for the blackout window. It returns Blackout(window, at, end, last_end): end is the exclusive end of the interval containing at, if any; last_end is the most recent interval end at or before at.

New form (the generated cell, joined): request: a documentation directory and, optionally, a UTC instant, the current one when none is given; answer: the declared blackout value, the instant, the exclusive end of the enabled interval holding the instant or none, and the most recent interval end at or before the instant or none

| Clause | Class | Disposition |
|---|---|---|
| "blackout_at(docs, t=None)" | S | a binding name: docstring prose outside the body |
| "is the single policy-reading boundary for the blackout window." | B | M, LLR-316: "The blackout reading is the sole reader of the declared blackout value." |
| "It returns Blackout(window, at, end, last_end):" | S | a binding name: docstring prose outside the body; the result's type and fields; the form states what each holds |
| "end is the exclusive end of the interval containing at, if any;" | B | M, LLR-316: "whether the instant is inside an enabled interval, that interval's exclusive end" |
| "last_end is the most recent interval end at or before at." | B | M, LLR-316: "the most recent interval end at or before the instant" |

#### IF-269 (call, CMP-008; LLR-293, LLR-294) in `project-trajectory/scripts/observation_cadence.py`

Old body:

    Cadence(root, revision, snapshot, checkpoint, git) reads the committed
    process policy and git history through git(root, *args), whose result has
    returncode and byte stdout. eligible(row, since, checkpoint) returns whether
    the closed-WI floor and declared trigger permit another judgement; since is
    the commit adding the last record. An empty trigger leaves input digest
    comparison to rejudge. observation_rubric_findings(rows) returns missing-reference
    warnings; examples and automated cases are excluded. Invalid policy or
    unreadable history raises ValueError.

New form (the generated cell, joined): request: a repository root, the checkpoint revision, a directory holding that revision's tree, the checkpoint's kind and a git runner answering an exit code and byte output; then an observation case, the commit that added its latest record and the checkpoint's kind; or the test-case rows; answer: whether the work-item floor and the case's trigger permit another judgement, refused when the policy floor is malformed, the trigger unknown, the latest record has no adding commit or the history cannot be read; or one warning per real observation case citing no rubric

| Clause | Class | Disposition |
|---|---|---|
| "Cadence(root, revision, snapshot, checkpoint, git)" | S | a binding name: docstring prose outside the body |
| "reads the committed process policy" | B | M, LLR-293: "The cadence decision reads the process policy at the committed checkpoint" |
| "and git history" | B | M, LLR-293: "counts the distinct work-item ids added to the terminal archive since the commit that added the latest observation record" |
| "through git(root, *args), whose result has returncode and byte stdout." | F | stays: the form; the request's git runner and what it answers; its name and signature stay as prose |
| "eligible(row, since, checkpoint)" | S | a binding name: docstring prose outside the body |
| "returns whether the closed-WI floor and declared trigger permit another judgement;" | B | M, LLR-293: "Its eligibility answer applies the greater of the default and the case's floor, then the case's trigger" |
| "since is the commit adding the last record." | F | stays: the form; a request argument |
| "An empty trigger leaves input digest comparison to rejudge." | B | M, LLR-293: "An omitted trigger leaves the comparison of input digests to the re-judge decision." |
| "observation_rubric_findings(rows)" | S | a binding name: docstring prose outside the body |
| "returns missing-reference warnings;" | B | M, LLR-294: "The rubric advisory returns one warning for each real observation case omitting its rubric reference, naming the case." |
| "examples and automated cases are excluded." | B | M, LLR-294: "Automated and example cases are excluded." |
| "Invalid policy or unreadable history raises ValueError." | B | M, LLR-293: "a malformed policy, an unknown trigger and unreadable history each raise an error" |

#### IF-305 (cli, CMP-008; LLR-355) in `project-trajectory/scripts/usage_ingest.py`

Old body:

    the usage-ingest command line.
    `usage_ingest.py [--session ID] [--root DIR]` ingests the session ID,
    else the one `CLAUDE_CODE_SESSION_ID` names, from the ambient Claude
    home (`CLAUDE_CONFIG_DIR` when set, else `~/.claude`); it never selects
    an account home. DIR (default the working directory) is the root the
    contributions are recorded from.

New form (the generated cell, joined): [--session ID] [--root DIR], each optional and taking one value: the session identity to ingest, and the root the contributions are recorded from

| Clause | Class | Disposition |
|---|---|---|
| "the usage-ingest command line." | F | stays: the form |
| "`usage_ingest.py [--session ID] [--root DIR]`" | F | stays: the form; the argument grammar, the script's name dropped |
| "ingests the session ID," | B | E, LLR-353: "It selects an explicit session" |
| "else the one `CLAUDE_CODE_SESSION_ID` names," | B | E, LLR-353: "or the ambient session identity when none is given" |
| "from the ambient Claude home (`CLAUDE_CONFIG_DIR` when set, else `~/.claude`);" | B | E, LLR-353: "The command selects the ambient provider home from its environment or default location" |
| "it never selects an account home." | B | E, LLR-353: "and never selects an account home" |
| "DIR" | F | stays: the form |
| "(default the working directory)" | B | A-N, LLR-355 gains "recording from the working directory when given no root"; driven by `tests/test_usage_ingest.py::test_a_run_given_no_root_records_from_the_working_directory`; the root's default is another directory |
| "is the root the contributions are recorded from." | F | stays: the form; what the value is |

#### IF-306 (stdout, CMP-008; LLR-355) in `project-trajectory/scripts/usage_ingest.py`

Old body:

    the command's stdout readings. It prints one line per
    invocation, naming the role, agent type and agent id: `recorded`
    (message count, input and output totals, `known` or `partial`, the
    log's path, and spooled, committed or commit refused), `unchanged`,
    `open <message id>` (the transcript's last message, left for a later
    ingest), `skipped` (with the service log that recorded the session),
    `refused`, `absent`, or `parent unresolved`. A transcript refused for
    its shape is printed as `refused <file>: <field>`, with no prefix.

New form (the generated cell, joined): one line per reading, each but a shape refusal opening with the invocation's role, agent type and agent id (a dash for one it lacks) and a colon, then one of: recorded, the message count, the input and output totals, known or partial, the log's path and spooled, committed or commit refused with its reason; unchanged; open and the transcript's last message id; skipped, with the service log holding the session; refused and the reason; absent and the transcript's path; or parent unresolved and the parent's agent id; a transcript refused for its shape is one line, refused, its file, a colon and its field

| Clause | Class | Disposition |
|---|---|---|
| "the command's stdout readings." | F | stays: the form |
| "It prints one line per invocation, naming the role, agent type and agent id:" | B | M, LLR-355: "each invocation's line naming its role, agent type and agent id" |
| "`recorded` (message count, input and output totals, `known` or `partial`, the log's path, and spooled, committed or commit refused), `unchanged`, `open <message id>`" | F | stays: the form; the line grammar |
| "(the transcript's last message, left for a later ingest)," | B | E, LLR-347: "Only a transcript's last message may remain open; it is named and is neither counted nor crossed by a cursor." |
| "`skipped` (with the service log that recorded the session), `refused`, `absent`, or `parent unresolved`." | F | stays: the form; the line grammar |
| "A transcript refused for its shape is printed as `refused <file>: <field>`, with no prefix." | B | M, LLR-355: "while a transcript refused for its shape is named by its file and field" |

#### IF-307 (exit-code, CMP-008; LLR-355) in `project-trajectory/scripts/usage_ingest.py`

Old body:

    the command's exit codes. Exit 0 when nothing was
    refused or absent and no commit was refused (an `open` line does not
    change it), 1 on a refusal, an absent transcript or a refused record
    commit, and 2 when no session is named.

New form (the generated cell, joined): 0 nothing refused or absent and no record commit refused · 1 a refusal, an absent transcript or a refused record commit · 2 no session selected, or a command line the parser refuses

| Clause | Class | Disposition |
|---|---|---|
| "the command's exit codes." | F | stays: the form |
| "Exit 0 when nothing was refused or absent and no commit was refused" | B | M, LLR-355: "It exits zero when no refusal, absence or record-commit refusal occurred" |
| "(an `open` line does not change it)," | B | M, LLR-355: "It exits zero when no refusal, absence or record-commit refusal occurred" |
| "1 on a refusal, an absent transcript or a refused record commit," | B | M, LLR-355: "one when any occurred" |
| "and 2 when no session is named." | B | M, LLR-355: "and two when no session was selected" |

#### IF-186 (call, CMP-008; LLR-151) in `project-trajectory/scripts/bookkeeping.py`

Old body:

    the shared trunk bookkeeping commit, by importer.
    `commit(root, scope, write, message, *, label, before_advance=None)` returns
    `(sha, None)` once trunk has advanced to a commit holding exactly the paths
    the step changed inside its scope plus the regeneration, or `(None,
    refusal)` with the reason named: an inactive commit floor, the checkout's
    commit hooks not on (`kitlib.commit_hooks`; refused first, nothing read or
    written), a dirty in-scope path (nothing written), a
    refusal from `scope`, `write` or `before_advance`, a failed regeneration, a
    git failure, an in-scope path edited in the checkout or a trunk that moved
    while the step or `before_advance` ran (nothing installed), or - under the loop marker - a
    tree that would change a status the acceptance level holds for an operator,
    judged before `commit-tree`; an exception from the step propagates with a
    note saying what it left. `scope` is the paths the step may write, or a
    callable `scope(scratch) -> (paths, refusal)` that plans them over HEAD in
    the scratch; the pre-check and the commit use that one plan.
    `write(scratch)` performs the step in a scratch worktree cut from HEAD,
    where the regeneration also runs the kit's committed scripts, so neither
    writes in the checkout and an uncommitted edit there, to an input or to a
    generator the repository carries, reaches nothing they read. Under the loop marker the commit's
    message carries the `Loop-Session` trailer. A path outside the scope is
    never touched or committed. A path inside it is guarded at the pre-check
    and again immediately before the install, after `before_advance`; the one
    window left is the install itself, where an edit landing on a path the commit writes can be
    overwritten, and a refusal inside the install restores what it wrote,
    leaving and naming any path edited since. `message` is the commit message,
    or a zero-argument callable that builds it once the writes are done. The
    claim and the intake mint are the callers, and neither stages, restores or
    advances trunk by any other route.

New form (the generated cell, joined): request: a repository root; the paths the step may write, or a plan of them made over the committed tree; the step, writing in a scratch worktree cut from the committed tree; the commit message, or a builder of it called once the writes are done; a label; and, optionally, a step run before trunk advances; answer: the new trunk commit, or a refusal naming its reason: the commit hooks not on, a dirty path the step may write, the plan's, the step's or the before-advance step's own refusal, a failed regeneration, a git failure, a path the step may write edited in the checkout or a trunk that moved while the step ran, or, under the loop marker, a tree changing a status the acceptance level holds for an operator; or the step's own exception, noting what it left

| Clause | Class | Disposition |
|---|---|---|
| "the shared trunk bookkeeping commit, by importer." | C | leaves the body; what the seam is |
| "`commit(root, scope, write, message, *, label, before_advance=None)`" | S | a binding name: docstring prose outside the body |
| "returns `(sha, None)` once trunk has advanced" | F | stays: the form; the answer: the new trunk commit |
| "to a commit holding exactly the paths the step changed inside its scope plus the regeneration," | B | M, LLR-151: "it commits exactly the paths the step changed inside its scope plus what the regeneration derives from them" |
| "or `(None, refusal)` with the reason named:" | F | stays: the form; the refusal, named |
| "an inactive commit floor, the checkout's commit hooks not on (`kitlib.commit_hooks`;" | F | stays: the form; a refusal kind; the module's name leaves the body |
| "refused first, nothing read or written)," | B | E, LLR-340: "Each route applies that result before it creates route-specific work" |
| "a dirty in-scope path (nothing written)," | B | M, LLR-151: "refuses by name a dirty path inside it before writing anything" |
| "a refusal from `scope`, `write` or `before_advance`, a failed regeneration, a git failure," | F | stays: the form; refusal kinds |
| "an in-scope path edited in the checkout or a trunk that moved while the step or `before_advance` ran (nothing installed)," | B | M, LLR-151: "After the caller's pre-advance step it refuses by name, installing nothing, an in-scope path edited in the checkout or a trunk that moved" |
| "or - under the loop marker - a tree that would change a status the acceptance level holds for an operator," | F | stays: the form; a refusal kind |
| "judged before `commit-tree`;" | B | E, LLR-246: "which runs the check after writing the tree and before committing it, against the dial committed in the commit's parent" |
| "an exception from the step propagates with a note saying what it left." | F | stays: the form; the answer's other arm: the step's exception reaches the caller, noted |
| "`scope` is the paths the step may write, or a callable `scope(scratch) -> (paths, refusal)` that plans them over HEAD in the scratch;" | F | stays: the form; the request: the paths or a plan of them; the callable's name and shape stay as prose |
| "the pre-check and the commit use that one plan." | B | M, LLR-151: "plans the paths its step may write over the committed tree, so an uncommitted edit neither narrows nor widens that plan" |
| "`write(scratch)` performs the step in a scratch worktree cut from HEAD," | B | M, LLR-151: "It performs the step and the trunk step's regeneration in a scratch worktree cut from the committed tree" |
| "where the regeneration also runs the kit's committed scripts," | B | M, LLR-151: "running the regeneration's committed copy wherever the repository carries the kit" |
| "so neither writes in the checkout and an uncommitted edit there, to an input or to a generator the repository carries, reaches nothing they read." | B | M, LLR-151: "so no uncommitted edit in the checkout reaches or shapes what it commits" |
| "Under the loop marker the commit's message carries the `Loop-Session` trailer." | B | E, LLR-248: "the claim and the mint do so through bookkeeping._commit_object, the commit helper both share" |
| "A path outside the scope is never touched or committed." | B | M, LLR-151: "a path outside the scope is never committed" |
| "A path inside it is guarded at the pre-check and again immediately before the install, after `before_advance`;" | B | M, LLR-151: "After the caller's pre-advance step it refuses by name, installing nothing, an in-scope path edited in the checkout" |
| "the one window left is the install itself, where an edit landing on a path the commit writes can be overwritten," | C | leaves the body; a stated limit of the guard, no promise; kept as docstring prose |
| "and a refusal inside the install restores what it wrote, leaving and naming any path edited since." | B | M, LLR-151: "a refusal inside the install restoring what it wrote while leaving and naming any path edited there" |
| "`message` is the commit message, or a zero-argument callable that builds it once the writes are done." | F | stays: the form; the request: the message or its builder |
| "The claim and the intake mint are the callers," | C | leaves the body; who calls it |
| "and neither stages, restores or advances trunk by any other route." | B | M, LLR-151: "The shared bookkeeping commit, the one trunk-side write the claim and the intake mint both make" |

### 10.2 Group 9's rows and cases

**LLR-028** (CLARITY; detail 402 to 665 characters). Gains "A coordinator whose
own imported code has moved stops at its next session or claim boundary with the
restart code: it claims nothing further, and each claimed assignment stays
claimed, with no hand-back, its committed work left on its branch for the next
launch." (IF-015's restart clause; no row stated when a restart stops or what it
leaves). Rule 3: SR-028 asks a typed outcome code for each end state; the restart
is one, and what it leaves narrows nothing the SR states. Clause to test (TC-028;
`tests/test_agent_loop.py` module-tagged, the nodes its evidence names, and three
dispatcher tests that gain TC-028's tag):

| Clause | Test |
|---|---|
| sites the obligation in the coordinator loop as three mechanisms | the three below |
| the outcome ladder resolves every session end state to one typed code | `tests/test_agent_loop.py::test_error_session_reads_error_not_no_commit`; `tests/test_agent_loop.py::test_plain_text_nonzero_exit_reads_error`; `tests/test_agent_loop.py::test_limit_hit_backs_off_without_counting_stall` |
| the zero-commit HEAD guard | `tests/test_agent_loop.py::test_zero_commit_repo_is_guarded` |
| the stall fork's all-ERROR verdict is an unavailable agent, not a work stall | `tests/test_agent_loop.py::test_all_error_stall_names_an_agent_error`; `tests/test_agent_loop.py::test_mixed_no_commit_and_error_stall_stays_generic` |
| the coordinator stops with the exit code assigned to the end state it reached, so its caller reads why from the code | done, `tests/test_agent_loop_worker.py::test_worker_builds_assignment_and_exits_done`; preflight, `tests/test_agent_loop.py::test_cmd_map_broken_entry_fails_preflight`; blocked, `tests/test_agent_loop.py::test_blocked_exit`; stall, `tests/test_agent_loop.py::test_stall_guard_aborts_after_no_commit_sessions`; waiting, `tests/test_agent_loop.py::test_limit_hit_backs_off_without_counting_stall`; budget, `tests/test_agent_loop.py::test_budget_ceiling`; needs operator, `tests/test_agent_loop_review.py::test_two_top_tier_failures_page_the_operator`; paused, `tests/test_dispatch.py::test_a_pause_with_nothing_in_flight_exits_paused_at_once`; review owed, `tests/test_agent_loop_review.py::test_reviewer_outage_parks_review_owed_then_resume_draws_the_round`; restart, `tests/test_coordinator_code_drift.py::test_worker_rechecks_after_a_blackout_wait`; cap, `tests/test_agent_loop_review_gate.py::test_the_failure_count_survives_a_resume_to_the_cap_and_exits_12` |
| a coordinator whose code moved stops at its next session boundary with the restart code (new) | `tests/test_coordinator_code_drift.py::test_worker_rechecks_after_a_blackout_wait` |
| or at its next claim boundary, claiming nothing further (new) | `tests/test_dispatch.py::test_code_drift_stops_before_a_new_claim` (tagged) |
| each claimed assignment stays claimed, with no hand-back (new) | `tests/test_dispatch.py::test_a_code_restart_parks_the_assignment_without_a_handback` (tagged) |
| its committed work left on its branch for the next launch (new) | `tests/test_dispatch.py::test_restart_drain_preserves_other_finished_lane_for_fresh_code` (tagged: a finished lane's work stays on its branch, neither refreshed nor merged, its claim directory kept) |

**LLR-280** (CLARITY; 702 to 750). Gains "a file carrying no such block being
read whole" (IF-253's "else the whole file": the row said the block is extracted
"as from the default core", and no row states the default core's own rule, the
block when present, else the file). Clause to test (TC-290;
`tests/test_guardrails_payload.py`, the nodes its evidence names):

| Clause | Test |
|---|---|
| the reader lists the payloads vendored beside the default core, each a core file named for a model-name substring | `tests/test_guardrails_payload.py::test_the_longest_matching_substring_selects_the_payload` |
| orders their substrings longest first and then by name | the same; `tests/test_guardrails_payload.py::test_equal_length_substrings_fall_to_name_order` |
| reads the first one the guardrails policy's own matcher matches against the model name | `tests/test_guardrails_payload.py::test_the_longest_matching_substring_selects_the_payload` |
| the default core when none matches or no model is named | the same; `tests/test_guardrails_payload.py::test_the_kit_ships_no_payload_so_every_model_gets_the_default_core` |
| the block between the KIT CORE markers extracted from the chosen file | `tests/test_guardrails_payload.py::test_the_longest_matching_substring_selects_the_payload` (the narrow payload's block, without its noise) |
| a file carrying no such block read whole (new) | the same (the broad payload, carrying no block, comes back whole) |
| an unreadable chosen file reads as no core, which the composition reports once and runs past | `tests/test_guardrails_payload.py::test_an_unreadable_chosen_payload_reads_as_no_core_and_the_session_runs_past_it` |
| whether a session is guarded stays the composition's call on the policy, made before the payload is read | `tests/test_guardrails_payload.py::test_a_guarded_session_carries_its_payload_and_the_policy_still_decides` |

**LLR-044** (CLARITY; 1,026 to 1,768). Gains, from IF-045's and IF-162's bodies:
a row's family, model and version read from its own columns, never out of its id;
a legacy weak tier read as quick; an entry naming a row's id resolving to that
row and any other token to the newest row of the family and model it names;
the environment entries merged over the inherited environment, an empty list
leaving the launch the inherited one; an empty enable list, or one of blank and
comment lines only, holding no entry, so managed selection stays off; an
unresolved entry, a malformed draw-weight annotation and two lines resolving to
one row with different weights each an error naming the entry, an enable-list
error failing the launch's preflight; and a row's notes shown on the operator's
pool page and beside the missing-tool preflight refusal. Rule 3: see the SR
amendment item below (SR-154's "presence"). Clause to test (TC-046; the nodes its
evidence names and seven tests that gain its tag):

| Clause | Test |
|---|---|
| parses the agent registry's pair rows and the enable list's tokens | `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id`; `tests/test_agent_route.py::test_enable_list_is_ordered_and_skips_comments` |
| a row's family, model and version from its own columns, never out of its id (new) | `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id` |
| a legacy weak tier reads as quick (new) | `tests/test_agent_route.py::test_weak_is_a_legacy_alias_for_quick` (tagged) |
| resolves versions | `tests/test_agent_route.py::test_resolve_versionless_newest_skips_preview` |
| an entry naming a row's id resolves to that row, any other token to the newest row of its family and model (new) | `tests/test_agent_route.py::test_resolve_exact_id_precedence` (tagged); `tests/test_agent_route.py::test_resolve_versionless_newest_skips_preview` |
| merges a row's environment entries over the inherited environment into its launch | `tests/test_agent_route.py::test_family_column_and_env_parse`; `tests/test_agent_loop_env.py::test_pair_row_env_is_merged_into_the_launch` |
| an empty list leaves the launch the inherited environment (new) | `tests/test_agent_loop_env.py::test_empty_env_inherits_the_ambient_environment`; `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id` |
| selects by tier, family, cooldown and order | `tests/test_agent_route.py::test_select_honors_preference_order_and_tier`; `tests/test_agent_route.py::test_select_reviewer_heterogeneity_wins_over_phase_preference`; `tests/test_agent_route.py::test_acct2_row_cools_down_independently` |
| a legacy provider column reads as the family | `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id` (its fixture carries the legacy header) |
| selection tiers up and never down | `tests/test_agent_route.py::test_select_tiers_up_never_down` |
| honors family preference with documented fallback | `tests/test_agent_route.py::test_select_prefers_a_different_provider_but_degrades`; `tests/test_agent_route.py::test_select_reviewer_heterogeneity_wins_over_phase_preference` |
| resolves a version-less token deterministically | `tests/test_agent_route.py::test_resolve_versionless_newest_skips_preview` |
| reports no available route honestly rather than guessing | `tests/test_agent_route.py::test_select_none_when_all_cooled`; `tests/test_agent_route.py::test_resolve_token_unresolvable`; `tests/test_agent_route.py::test_select_tiers_up_never_down` |
| the pair rows are the agent registry's | `tests/test_agent_route.py::test_load_registry_parses_columns_not_the_id` |
| the consent surface whose presence turns managed selection on is the enable list | `tests/test_agent_route.py::test_absent_registry_and_enable_list_are_empty`; `tests/test_agent_loop_review.py::test_absent_enable_list_keeps_legacy_behavior`; the new test's last arm (one entry line turns it on) |
| an absent enable list holds no entry, so managed selection is off | `tests/test_accounts.py::test_an_unreadable_enable_list_is_an_error_and_an_absent_one_is_routing_off` |
| nor does an empty one or one of blank and comment lines only (new) | `tests/test_agent_route.py::test_an_empty_or_comment_only_enable_list_leaves_managed_selection_off` (new) |
| one that exists but cannot be read is refused as an error rather than read as absent | `tests/test_accounts.py::test_an_unreadable_enable_list_is_an_error_and_an_absent_one_is_routing_off` |
| each enable-list line is one entry, in preference order | `tests/test_agent_route.py::test_enable_list_is_ordered_and_skips_comments`; `tests/test_agent_route.py::test_select_honors_preference_order_and_tier` |
| selection, preference and cooldowns carry the entry, a registry row read only through the entry's route | `tests/test_agent_route.py::test_selection_and_preference_return_entries`; `tests/test_agent_route.py::test_cooldowns_key_on_the_entry_not_its_route` |
| an unqualified entry key is its route id; a qualified one the route id and an account id joined by an at sign | `tests/test_agent_route.py::test_an_unqualified_entry_is_keyed_by_its_route_id`; `tests/test_agent_route.py::test_acct2_row_cools_down_independently` |
| an entry resolving to no row is an error naming it (new) | `tests/test_agent_route.py::test_resolve_token_unresolvable` |
| a malformed draw-weight annotation is an error naming it (new) | `tests/test_agent_route.py::test_malformed_annotation_fails_preflight_naming_the_line` (tagged) |
| two lines resolving to one row with different weights are an error naming it (new) | `tests/test_agent_route.py::test_conflicting_id_redeclaration_fails_but_identical_dedups` (tagged) |
| an enable-list error fails the launch's preflight (new) | `tests/test_agent_loop_review.py::test_enabled_id_not_in_registry_fails_preflight` (tagged: exit 2, the unresolved entry named) |
| a row's notes are shown beside it on the operator's pool page (new) | `tests/test_agent_route.py::test_pool_context_lists_state_and_notes` (tagged) |
| and beside the preflight refusal naming its command-line tool absent (new) | `tests/test_agent_loop_review.py::test_preflight_missing_cli_carries_notes_hint` (tagged) |

**LLR-259** (CLARITY; 1,347 to 1,407). Gains "The predicate answers a registry no
rung map names as held." (IF-224's unmapped arm; no row stated the shared spine
predicate's answer for a registry no rung map names). Rule 3: SR-139 resolves
every unreadable or out-of-range input toward more operator involvement; held is
that direction. Clause to test (TC-252; `tests/test_trace_briefs.py`, file-level
and by name, and the acceptance-level test that gains TC-252's tag):

| Clause | Test |
|---|---|
| the brief asks the shared predicate once per spine tier, each tier's registry from the spine's list, and takes the tiers the level releases | `tests/test_trace_briefs.py::test_a_released_rungs_chain_renders_in_full_collapsed_under_its_label`; `tests/test_trace_briefs.py::test_the_shipped_default_dial_holds_every_chain_and_collapses_none` |
| the brief holds no rung table of its own | file-level (`tests/test_trace_briefs.py`, TC-252), as WI-1024's slice 3 recorded it |
| the predicate answers a registry no rung map names as held (new) | `tests/test_acceptance_level.py::test_operator_accepts_spine_is_DERIVED_and_fails_safe` (tagged; arm 3, at the most permissive level) |
| a chain is released when a row owes an act and every owing row is on a released tier; one held owing row, or none owing, keeps it held | `tests/test_trace_briefs.py::test_a_released_rungs_chain_renders_in_full_collapsed_under_its_label`; `tests/test_trace_briefs.py::test_the_shipped_default_dial_holds_every_chain_and_collapses_none` |
| every owing chain renders: held ones in the operator's section, and with every chain released a line saying no held chain owes an act; one closed details block labelled "Waiting for automated adjudication", ids in its summary, each released chain in full | `tests/test_trace_briefs.py::test_a_dial_releasing_every_rung_leaves_the_operator_a_stated_empty_ask`; `tests/test_trace_briefs.py::test_a_released_rungs_re_acceptance_renders_its_diff_in_the_collapsed_block`; `tests/test_trace_briefs.py::test_a_released_rungs_chain_renders_in_full_collapsed_under_its_label` |
| the page's title claims no operator act; its signing instruction covers only the sections outside the block | `tests/test_trace_briefs.py::test_a_released_rungs_chain_renders_in_full_collapsed_under_its_label` |
| a level releasing no spine tier renders no collapsed block, every owing chain in the operator's section | `tests/test_trace_briefs.py::test_the_shipped_default_dial_holds_every_chain_and_collapses_none` |

**LLR-355** (CLARITY; 487 to 544). Gains "recording from the working directory
when given no root" (IF-305's default). Clause to test (TC-389, TC-390, TC-391,
TC-394, the nodes their evidence names, and the new test, tagged TC-394):

| Clause | Test |
|---|---|
| accepts an optional session identity and root | `tests/test_usage_ingest.py::test_the_ambient_session_id_is_ingested_when_none_is_named`; every `--session`/`--root` ingest |
| recording from the working directory when given no root (new) | `tests/test_usage_ingest.py::test_a_run_given_no_root_records_from_the_working_directory` (new) |
| recorded, unchanged and open outcomes, each line naming role, agent type and agent id | `tests/test_usage_ingest.py::test_recorded_unchanged_and_open_lines_name_each_invocations_role_type_and_id` |
| skipped | `tests/test_usage_ingest.py::test_a_service_recorded_session_skips_its_main_transcript` |
| refused | `tests/test_usage_ingest.py::test_a_torn_earlier_log_refuses_that_invocation_naming_it`; `tests/test_usage_ingest.py::test_an_unknown_shape_exits_nonzero_and_records_nothing_for_that_transcript` |
| absent | `tests/test_usage_ingest.py::test_an_absent_transcript_is_named` |
| unresolved-parent | `tests/test_usage_ingest.py::test_an_unresolved_parent_is_named_on_its_agents_lines` |
| a transcript refused for its shape named by its file and field | `tests/test_usage_ingest.py::test_an_unknown_shape_exits_nonzero_and_records_nothing_for_that_transcript` |
| exits zero with no refusal, absence or record-commit refusal | `tests/test_usage_ingest.py::test_recorded_unchanged_and_open_lines_name_each_invocations_role_type_and_id`; `tests/test_usage_ingest.py::test_a_service_recorded_session_skips_its_main_transcript` |
| one when any occurred | `tests/test_usage_ingest.py::test_an_unknown_shape_exits_nonzero_and_records_nothing_for_that_transcript`; `tests/test_usage_ingest.py::test_an_absent_transcript_is_named`; `tests/test_usage_ingest_git.py::test_a_refused_record_commit_exits_one_and_names_the_refusal` |
| two when no session was selected | `tests/test_usage_ingest.py::test_no_session_is_a_usage_error` |

**Cases amended** (text only, each `Accepted`): TC-028's method and expected gain
the restart: the dispatcher with its code moved before a claim, a worker stopping
for moved code and a lane so stopping beside a finished sibling, and what each
leaves (method 396 to 559, expected 388 to 664). TC-290's method is rewritten
with its code names scrubbed (the reader and composer named by role, the payload
file and the mapping table in words) and gains the broad payload carrying no
block, read whole, the name-order tie and the unreadable payload's two halves,
which its evidence's tests already drive; its expected gains the whole-file read
(method 1,183 to 1,440, expected 314 to 390). TC-046's method and expected, which
said only "Run pair-row parsing, resolution, Env, cooldown, family
preference/fallback, and tier-selection cases" and "Every routing rule is
deterministic and legacy Provider registries remain compatible", now state each
LLR-044 clause its tests drive (method 102 to 1,428, expected 85 to 264).
TC-252's method and expected gain the predicate's unmapped arm (1,323 to 1,452;
362 to 422). TC-394's method and expected gain the run given no root (203 to 218;
333 to 399). No case states a clause another row owns.

The constraining rows this group does **not** amend (every clause of their
bodies M, E, F, S, C or D7, or A in another row): LLR-075 (IF-163), LLR-151
(IF-186), LLR-162 (IF-098), LLR-293 and LLR-294 (IF-269), LLR-316 (IF-291),
LLR-339 (IF-179, IF-189).

### 10.3 Group 9's new tests, red first

Each new test passed against the tree, then failed against a one-line breakage of the code it
drives (one byte-exact replace, the module's bytecode cleared, one test by node id, the source
restored in the same process):

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| comment lines read as entries | `test_an_empty_or_comment_only_enable_list_leaves_managed_selection_off` | `AssertionError: '# preference order\n\n#   OPENAI-SOL\n'` | 1 failed in 0.49s |
| the root's default is another directory | `test_a_run_given_no_root_records_from_the_working_directory` | `AssertionError: assert set() == {'a9702b22-87...6bcb0f50ff5b'}` | 1 failed in 0.73s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace per row, one pytest node, restore" rev="the worktree ahead of the group 9 commit" -->

### 10.4 Group 9's items for the coordinator

- **D7 proposed** (kept as docstring prose outside the body, "pending the
  coordinator's ruling"):
  - IF-163, "a stopping coordinator excerpts into its exit banner (the generated
    block rides inside that excerpt as the writer's bytes)": the stop banner's
    content, a message the operator reads (the kind granted as a message's
    wording, slice 2's IF-169 and IF-018); no consumer parses the banner, no test
    drives the excerpt, and no row states the banner (LLR-028's parent states
    typed outcomes, not the banner's text).
  - IF-098, "A key whose file is absent is omitted from the rows" and "not
    rendered as a blank entry": a defence for a kit missing a template it ships,
    outside the supported workflows (every declared key has a shipped file,
    pinned by `tests/test_prompts.py::test_every_declared_prompt_key_has_a_shipped_file`,
    and the launch preflight refuses a missing one, LLR-162, M); no consumer
    relies on the omission and no test drives it; slice 3's IF-316 "or the
    generator is not beside this script" was granted on the same ground. Stating
    it in LLR-162 would also narrow SR-146's "the catalogue lists every shipped
    prompt with its digest". Not a purity clause.
- **X (false of the code)**: none. IF-162's annotation grammar listed the phases
  BUILD, REVIEW, CRITIQUE and DESIGN-CHECK, while the parse also accepts
  ADJUDICATE; it is form (F), and the new form states the code's vocabulary.
- **CLARITY cuts made**: none. **Obligations brought back**: none.
- **SR amendment needed (the eighteenth sitting's lesson)**: SR-154's acceptance
  criteria say "the declared consent surface's presence is what turns managed
  selection on — absent, managed selection is off and no row is resolved;
  present, exactly one row resolves per in-process phase and tier". The code turns
  managed selection on only for an enable list holding at least one entry line:
  an empty list, or one of blank and comment lines only, is present and leaves it
  off (LLR-044's new clause, driven by the new test). Proposed text, in
  `amend_g8.py`'s `SR_PROPOSALS` (not applied): "the declared consent surface's
  presence, holding at least one entry, is what turns managed selection on —
  absent, or holding no entry, managed selection is off and no row is resolved;
  present with an entry, exactly one row resolves per in-process phase and tier".
  The alternative is to leave LLR-044's new clause out and the body clause as a
  D7 proposal; the code meets SR-154 only if "presence" is read as an entry's.
- **IF-224's intake-mint clause, for group 7**: "The intake mint asks it once per
  row a sitting ruled MEANING, so each row is read at its own rung" is CMP-008's
  own behaviour (the intake mint) described in IF-224's body. Classed C (the
  requestor's own behaviour) here, kept as docstring prose; group 7 owns the
  mint's rows and may state it there, as the coordinator ruled for IF-078's and
  IF-092's requestor clauses.
- **E rows quoted that a later group may rewrite**: LLR-140 (IF-163's claim
  refusal, "or the id named in the hand-authored prose of the status page") and
  LLR-340 (IF-186's hooks refusal, "Each route applies that result before it
  creates route-specific work") constrain group 2's bodies, and LLR-246 (IF-186's
  held-status check, "which performs the check between write-tree and
  commit-tree against the dial committed in the commit's parent") is group 8's,
  which scrubs its code names. If either group rewords those words, the quote
  here must be re-pointed to the new words before the slice's closing check.
- **E rows quoted that name code, untouched**: LLR-143 (IF-015's push and cycle
  clauses) and LLR-248 (IF-186's trailer clause); a slice that amends either must
  scrub it.
- **IF-179's introduction (the commit after this group's)**: the body goes in
  the agent-common module's docstring beside IF-189's and IF-224's bodies, equal
  to the cell this group writes, with the prose in `PROSE["IF-179"]`; its
  `Contracts:` line ("IF-189, IF-224 — the interface seams this module declares")
  should gain IF-179 in that commit. The body introduced must equal the parent's
  cell under the normalization (the hand-over's introduction state), and the
  cell then regenerated to the body's line breaks is a pure reflow (D6).
- **Found, not fixed**: the agent-loop module docstring's "Exit codes:"
  paragraph, outside IF-015's body, lists the codes through 11 and leaves out 12
  (the commit-check failure cap) and the argument parser's 2; the module
  docstring prints whole in `--help`. Left as it is.
- **The status page (IF-163)** is trunk-owned working surface; its body is
  rewritten in the comment block at its head, with no work-item id in the new
  prose. Its line budget already warns (614 lines against 160) and is warn-only.
- **Pins**: none found. No test pins any of the fourteen bodies' prose, a
  source line of these modules (the line-number pin is the open-items
  generator's) or any of the fifteen cells by text or shape; the three header
  files (the agent registry, the enable list, the status page) have no template
  twin carrying a contract body (the agent registry's template carries none).
  `tests/test_frame_context.py` lists IF-305 to IF-307 by id only. Two scripts
  print their whole docstring in `--help` (the agent loop, the prompt loader), so
  their contract paragraphs change for the RESYNC entry's help-text sentence;
  the usage ingest prints only its first paragraph, unchanged.

## 11. IF-179's body, introduced

IF-179 (call, CMP-008 to CMP-009; LLR-339) was the one live interface with
no body at the plan's base. Plan 3.5 and D17 bring its form to a body by the
hand-over's own route: group 9's commit rewrote its cell to the call grammar
through the kit's one cell writer (no body in either tree: the cell is
authored and unchecked), and the commit after it introduces the body in the
agent-common module, beside IF-189's and IF-224's, equal to that cell (the
hand-over's introduction state). The module's `Contracts:` line now names
IF-179 too. IF-179's old cell is classed in group 9's section (10.1) as the
body it never had.

The body:

    Contract IF-179: request: a repository root and a git argument list, or a
        repository root alone; answer: git's exit code and its output, git's error
        output joined after it when the exit code is not zero; or the declared
        trunk's name, or a refusal naming the declaration and the line to write

    `git(root, *args)` runs git in the repository and returns `(returncode, text)`;
    `trunk_name(root)` returns the declared trunk's name or raises
    `TrunkUndeclared`.

The cell was then regenerated through the same writer, for IF-179 alone, to
carry the body's line breaks: the same form under the normalization, so a
pure reflow (D6) and no change to the cell's form in the introducing commit.

The checks, with the introducing commit's changes staged:

- the hand-over over the index (`contract_home.staged_handover_lines`): no
  line (the body introduced equals the parent's cell);
- the reader: IF-179's form is its body's, and every cell in the registry is
  its body's form (`contract_home.stale_contract_rows`: none; the
  interface advisories over the whole registry: none);
- `trace.py --root . --strict`: exit 0; `interface coverage: 239
  interface(s): 239 through a constraining design row, 0 through a
  constraining requirement, 0 through a naming test case, 0 by observation
  alone, 0 unreached`; no call-form advisory and no stale form cell is left,
  so neither cut line prints;
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1094 work item(s), 969 done (89%), 37 cancelled, graph acyclic).`;
- the tests a docstring or a registry cell can move (the line-number and
  body-prose pins, the contract reader, the hand-over's git tests, the owner
  and generator modules, the interface rules, the dogfood sync, the layer,
  size and complexity ratchets, the stage record, the frame context, and the
  modules naming the agent-common module or IF-179), 20 modules, `-n 6`:
  `756 passed, 2 skipped in 243.76s (0:04:03)`. The change is the
  agent-common module's docstring and one cell's line breaks, so group 9's
  full set (section 17), run on the same code, was not repeated; the closing
  run covers it.
<!-- fig: cmd="contract_home.staged_handover_lines; trace.py --root . --strict; check_trajectory.py --root . --strict; python -m pytest -q -n 6 <the 20 modules>" rev="the worktree at 7569a3cc9 with the introducing commit's changes, before that commit" -->

## 12. The counts

| What | Count |
|---|---:|
| bodies migrated | 67 |
| IF-179's old cell, classed as the body it never had (its body introduced, section 11) | 1 |
| clauses classed (the 68 above and IF-196's four held clauses, section 9) | 1,358 |
| F (form, stays) | 279 |
| S (a binding name, docstring prose) | 120 |
| C (commentary, leaves) | 127 |
| B (behaviour) | 832 |
| B: M (the constraining row states it) | 545 |
| B: E (another row states it) | 167 |
| B: A-T (added; an existing test drives it) | 57 |
| B: A-N (added; a new test, red first), IF-196's four among them | 30 |
| B: X (false of the code; dropped, section 20) | 14 |
| B: D7 (proposed docstring exceptions, section 18) | 19 |
| design rows amended (all `Accepted`, text only) | 25 |
| design rows gaining a `constrains` link (LLR-270: IF-247 and IF-248; LLR-246: IF-196) | 2 |
| system requirements amended | 0 (four proposed, section 19.3) |
| test cases with text amended (all `Accepted`) | 26 |
| test cases whose generated evidence alone moved | 1 (TC-387) |
| new tests | 46 |
| existing tests gaining a case's tag | 20 |
| new tests the builder changed after the sub-passes' packages (sections 3.4, 6.4, 8.4) | 3 |
<!-- fig: derived="stats4.py (a scratch driver) over the nine data modules this record's tables are rendered from and group 8's held clauses, and git diff af48c5cdd over tests/ and the registries" -->

Slice 4's behavioural clauses fall 66% M, 20% E, 10% A (7% A-T, 4% A-N), 2%
X and 2% D7, against slice 3's 69% M, 18% E, 7% A, 2% X and 4% D7 or
brought back, and the plan's sample (60% M, 16% E, 24% A). Of the 42
constraining rows at the base, 23 gain text; LLR-322 (an E row, the guard's
hooks reading and offer, group 1) and LLR-246 (the held-status row slice 3's
ruling 4 sent here, group 8) beside them: 25 rows to a sitting, against the
plan's estimate of about 40 for slice 4.

## 13. The mechanical checks (plan 3.6)

Run over each group's package before its commit, and over the whole slice at
its tip (`check4.py`, a scratch driver outside the repository, reading the
tree through `contract_home.effective_contracts`,
`contract_home.call_form_findings`, `gen_arch_map.defined_names`,
`trace_text`'s requirement-form patterns and `tomllib`):

| Check | Result at the tip |
|---|---|
| no file path and no requirement, design, test, interface, work-item or open-item id or date in any of the 68 forms | 0 findings |
| every crossing `call` form (16, IF-179's among them) passes the grammar and names no defined name written as code; the 16 internal `call` forms take the same shape (D10) | 0 findings |
| every slice 4 cell is the generated form (byte-equal to the reader's form) | 68 of 68 current |
| every touched row's and case's text (25 design rows, 26 cases) passes the code-name scan | 0 findings |
| the requirement-form rules' vague and open-ended words, a 'shall' in a design row and a work-item or open-item id, over every touched row and case (the check slice 3's group 3 lacked) | 0 findings |
| every M and E quote is a substring of its row's current text | 712 quotes, 0 missing |
| every A clause's text is in its row | 75 texts and IF-196's four, 0 missing (the other A clauses point to a sentence another clause added) |
| every A clause's test exists and is named by a case verifying its row (module tag, function tag or evidence) | 0 missing |
| every touched row's clause-to-test table | complete in its group's section |
| the interface advisories and the stale report over the whole registry | 0 call-form advisories, 0 stale cells (none on any interface, slice 4's or another's) |
| the hand-over at each commit (the hook's contract-handover step) | passed at each of the ten commits, IF-179's introduction among them |
<!-- fig: cmd="check4.py G1 G6 G2 G3 G4 G5 G7 G9 G8 --applied, and contract_home.interface_form_advisories and stale_contract_rows over the whole registry (scratch drivers outside the repository)" rev="the worktree at the slice's tip" -->

## 14. Rows amended

Each is `Accepted`, amended in its `detail`, text only; each drifts and is
owed to a sitting. MEANING marks a row whose existing text was corrected to
the code as well as extended; CLARITY a row extended with clauses its tests
already held or now hold, or cut of a purpose, rationale, history or fact
about this repository (section 19.4). Sizes are the `detail` cell's
characters, base to tip.

| Row | Bodies (group) | Kind | Size |
|---|---|---|---:|
| LLR-301 | IF-278, IF-279, IF-280, IF-281 (1) | CLARITY | 2,354 to 2,510 |
| LLR-322 | IF-280's and IF-281's hooks clauses (1, an E row) | CLARITY | 1,368 to 1,780 |
| LLR-140 | IF-080, IF-154, and IF-093's merge-slot clause (2) | MEANING (the window audit admits the id watermark) | 4,133 to 4,268 |
| LLR-137 | IF-081, IF-155, IF-156, IF-168 (2) | MEANING (exit 2 for a command line the parser refuses) | 1,361 to 1,470 |
| LLR-358 | IF-308 (2) | CLARITY | 1,201 to 1,303 |
| LLR-340 | IF-297 (2); IF-246's lease clause (3) | CLARITY | 588 to 797 |
| LLR-347 | IF-245 (3) | CLARITY | 958 to 1,140 |
| LLR-269 | IF-246 (3) | CLARITY | 2,994 to 3,305 |
| LLR-305 | IF-282 (3) | CLARITY | 3,456 to 4,037 |
| LLR-270 | IF-247, IF-248, IF-272, IF-273 (4); `constrains` gains IF-247 and IF-248 | CLARITY | 13,988 to 14,087 |
| LLR-290 | IF-247, IF-248, IF-266 (4) | CLARITY | 1,344 to 1,393 |
| LLR-306 | IF-283, IF-284, IF-285, IF-321 (5) | CLARITY | 2,987 to 3,655 |
| LLR-254 | IF-228 (6) | CLARITY | 1,091 to 1,709 |
| LLR-313 | IF-288, IF-289 (6) | CLARITY | 4,445 to 4,941 |
| LLR-255 | IF-229 (7) | MEANING (the re-judge decision is not "pure"; the staging clause restated as what the staging does) | 1,303 to 1,445 |
| LLR-264 | IF-243 (7) | CLARITY | 614 to 484 |
| LLR-265 | IF-244 (7) | CLARITY | 1,770 to 1,922 |
| LLR-337 | IF-295 (7) | CLARITY | 2,356 to 2,468 |
| LLR-345 | IF-303, IF-304 (7) | CLARITY | 1,375 to 1,445 |
| LLR-246 | IF-196's held clauses (8); `constrains` gains IF-196 | MEANING (the CLARITY exception is the landing's alone; the marked arm grants none) | 3,378 to 3,686 (3,738 before section 24's ruling withdrew one clause) |
| LLR-028 | IF-015 (9) | CLARITY | 402 to 665 |
| LLR-280 | IF-253 (9) | CLARITY | 702 to 750 |
| LLR-044 | IF-045, IF-162 (9) | CLARITY | 1,026 to 1,768 |
| LLR-259 | IF-224 (9) | CLARITY | 1,347 to 1,407 |
| LLR-355 | IF-305, IF-306, IF-307 (9) | CLARITY | 487 to 544 |
<!-- fig: derived="stats4.py over the registries at the tip against af48c5cdd" -->

**Over 2,000 characters**: LLR-270 (14,087), LLR-313 (4,941), LLR-140
(4,268), LLR-305 (4,037), LLR-246 (3,686), LLR-306 (3,655), LLR-269 (3,305),
LLR-301 (2,510), LLR-337 (2,468).

The constraining rows the slice did **not** amend (every clause of their
bodies M, E, F, S, C, X or D7, or A in another row): LLR-046, LLR-056,
LLR-075, LLR-151, LLR-162, LLR-207, LLR-262, LLR-283, LLR-293, LLR-294,
LLR-300, LLR-307, LLR-310, LLR-314, LLR-316, LLR-335, LLR-338, LLR-339,
LLR-564. No system requirement was amended by this builder: no row the slice corrected to the
code had a parent stating the old behaviour (LLR-140's SR-156, LLR-137's
SR-170 and SR-173, LLR-255's SR-215 and LLR-246's SR-208 and SR-228 state
none of the corrected clauses); four SR amendments were proposed to the
coordinator instead (section 19.3), and its ruling applied three (SR-154,
SR-231, SR-243; section 24).

**Links added.** LLR-270 now constrains IF-247 and IF-248 as well as IF-272
and IF-273 (group 4: the brief left IF-247's link to this slice's judgement,
and IF-248's rests on the same reasoning and on WI-1090's recorded
follow-up), and LLR-246 constrains IF-196 (group 8: slice 3's ruling 4).
Each is a routed traced change owed to the sitting with its row.

**Hat-Refs.** The trajectory check warns, for each amended row, that its
`detail` moved while its `Hat-Refs` stayed put. Each is left deliberately, as
in slices 2 and 3: every amendment states behaviour of a surface the row
already constrained (or, for LLR-322 and LLR-246, a check the row already
owned), so no perspective is gained or lost; the sitting reads the hats with
the row.

## 15. Test cases amended

All `Accepted`, text only (`method`, `expected`), each owed to the sitting
with its rows: TC-028, TC-046, TC-130, TC-132, TC-241, TC-247, TC-248,
TC-252, TC-261, TC-265, TC-267, TC-290, TC-303, TC-318, TC-321, TC-330,
TC-333, TC-345, TC-362, TC-365, TC-367, TC-370, TC-383, TC-386, TC-394,
TC-397; and, by the coordinator's rulings, TC-145 and TC-384 (section
24). Each now states every clause its row gained that its tests drive;
where a case named code (a file, a flag, a function, a test name, a record
key), the name is scrubbed (TC-046, TC-130, TC-321 and TC-333 are rewritten
whole in contract voice). No case states a clause another row owns. Their
generated `evidence` cells follow the test tags (no act owed for a generated
cell); TC-387's evidence alone moved.

## 16. Acts owed

For automated adjudication, each amended accepted row, by id and cell:

- **design rows, `detail`**: LLR-028, LLR-044, LLR-137, LLR-140, LLR-246,
  LLR-254, LLR-255, LLR-259, LLR-264, LLR-265, LLR-269, LLR-270, LLR-280,
  LLR-290, LLR-301, LLR-305, LLR-306, LLR-313, LLR-322, LLR-337, LLR-340,
  LLR-345, LLR-347, LLR-355, LLR-358 (25 rows).
- **design rows, `constrains`** (adjudicated links): LLR-270 (IF-247 and
  IF-248 added) and LLR-246 (IF-196 added), each beside its `detail` above.
- **system requirements**: SR-154 (`acceptance_criteria`), SR-231
  (`requirement`) and SR-243 (`acceptance_criteria`), by the coordinator's
  ruling (section 24).
- **test cases, `method` and `expected`**: the 28 of section 15 (TC-145
  and TC-384 by the rulings).
- **interface rows, `data`**: none. Every slice 4 interface row is
  `Drafted`, so its regenerated cell owes no act.

No status was moved, no id minted, no snapshot taken.

## 17. The tests run

Per group, before its commit, the modules importing a changed module (by
import, by the suite's script loader or by file name), the modules holding
the tests tagged with each touched case, the line-pin, prose-pin, layer,
size, complexity, sync, contract and interface modules, and the modules that
read the live registries (builder rule 5), `-n 6`, `--basetemp` outside the
repository:

- group 1: 38 modules: `1 failed, 1747 passed, 17 skipped, 15 warnings in 1330.38s (0:22:10)`; the one failure, `tests/test_derive_stage.py::test_this_repo_s_committed_stage_is_current`, read the stage record's fingerprint after the evidence cells were regenerated and before the trunk step's regeneration ran again; after it: `32 passed in 96.07s (0:01:36)`
- group 2: 88 modules: `3687 passed, 4 skipped, 15 warnings in 3064.04s (0:51:04)`
- group 3: 36 modules: `1691 passed, 1 skipped, 15 warnings in 642.03s (0:10:42)`
- group 4: 39 modules: `1884 passed, 1 skipped, 15 warnings in 964.08s (0:16:04)`
- group 5: 50 modules: `2578 passed, 17 skipped, 15 warnings in 2272.70s (0:37:52)`
- group 6: 49 modules: `1965 passed, 1 skipped, 15 warnings in 1804.26s (0:30:04)`
- group 7: 70 modules: `3235 passed, 1 skipped, 15 warnings in 3239.39s (0:53:59)`
- group 8: 29 modules: `1063 passed, 1 skipped, 15 warnings in 1592.13s (0:26:32)`
- group 9: 94 modules: `4062 passed, 19 skipped, 15 warnings in 3071.65s (0:51:11)`
- IF-179's introduction (section 11): 20 modules: `756 passed, 2 skipped in 243.76s (0:04:03)`
<!-- fig: cmd="python -m pytest -q -n 6 <each group's modules, listed by imp4.py, and the registry readers>" rev="the worktree ahead of each group's commit" -->

Before each group's commit, `trace.py --root . --strict` exited 0 and
`check_trajectory.py --root . --strict` was clean (the brief's guard against
slice 3's red strict check), and the scanned row and case texts held none of
the requirement-form rules' words (section 13). The two cut lines fell group
by group, call-form advisories then stale form cells: 191 and 67 at the base;
191 and 60 after group 1; 177 and 50 after group 2; 177 and 47 after group 3;
177 and 42 after group 4; 136 and 35 after group 5; 57 and 26 after group 6;
24 and 14 after groups 7 and 8; none after group 9 (IF-179's rewritten cell,
with no body yet, is no stale cell and draws no advisory).
<!-- fig: cmd="trace.py --root . --strict before each group's commit" rev="the worktree ahead of each group's commit" -->

**The closing run** (builder rule 5's set over the whole slice, with the
closing commit's changes in the tree but this record's closing sections):
175 modules, the union of the nine groups' sets, the registry readers, the always-run set and the RESYNC pack's tests, `-n 6`: `6590 passed, 23 skipped, 15 warnings in 6065.99s (1:41:05)`.
<!-- fig: cmd="python -m pytest -q -n 6 <the closing set>" rev="the worktree at aa503bf7d with the RESYNC entry added, before the closing commit" -->

**The traceability and trajectory checks at the tip**, with the closing
commit's changes in the tree:

- `trace.py --root . --strict`: exit 0. The coverage line: `interface
  coverage: 239 interface(s): 239 through a constraining design row, 0
  through a constraining requirement, 0 through a naming test case, 0 by
  observation alone, 0 unreached`. The two cut lines print no more: no
  call-form advisory and no stale form cell is left anywhere in the registry
  (191 and 67 at the base, slice 3's tip; each fell by slice 4's share, 191
  and 67, every one of them on a slice 4 interface). `Traceability: SN=31
  SR=141 LLR=382 TC=459 orphans=0 integrity=0 verified-mechanized=134
  verified-demonstrated=7 verified-vouched=0 drafts=8 budgets=4
  budget-findings=0 components=4 component-findings=0 interfaces=239
  interface-findings=0 ac-advisories=1 paraphrase-advisories=1.`
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1094 work item(s), 969 done (89%), 37 cancelled, graph acyclic).`; its
  stale-cell warning no longer prints (67 cells at the base). At each
  group's commit the hook's run of the same check warned once for each
  amended accepted row and case (the amendment owes a fresh read, section
  16) and again for each amended row (`Hat-Refs`, section 14).
- `scripts/check_resync.py --root .`: exit 0, `check_resync: OK, 33 shipped
  path(s) changed; entry anchored at
  af48c5cdd286ddfed200e6adf76f641a165099a8`.
<!-- fig: cmd="trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root ." rev="the worktree at aa503bf7d with the closing commit's changes, before that commit" -->

**The smoke run**: `run_menu.py smoke`, once, at the tip with the closing commit's changes in the tree: exit 0. Both strict checks printed the lines above, then `check_docs: OK - 3810 doc(s), 3886 intra-repo link(s), 0 broken.`, then `check_resync: OK, 33 shipped path(s) changed; entry anchored at af48c5cdd286ddfed200e6adf76f641a165099a8`, and the tier: `4230 passed, 3 skipped, 15 warnings in 113.85s (0:01:53)` (membership 4,233, under `max-tests = 4235`, so no re-stamp; two places are left). The report-only line: `smoke budget: CPU 730.8 s vs 540 s cpu-seconds; wall 114.6 s vs 600 s wall-seconds; meter windows-job; 24 logical CPUs -> OVER` (slice 3 measured 841.0 s).
<!-- fig: cmd="run_menu.py smoke" rev="the worktree at aa503bf7d with the closing commit's changes, before that commit" -->

## 18. D7 proposals, ruled

Each clause below is kept as plain docstring prose outside its body, claimed
by no row. Each was worded "pending the coordinator's ruling" until the
coordinator granted all nineteen (section 24, ruling 1); each now reads as
ordinary prose. None was decided by this builder. The kinds are those slices 2 and 3 show granted (purity,
"writes nothing" where nothing could be written, a message's wording, a
design note no consumer observes, a defence outside the supported
workflows); each reason is the sub-pass's, checked by this builder.

| Group | Interface | Clause | Why it is proposed |
|---|---|---|---|
| 1 | IF-275 | "naming why." | a refusal's wording (slice 2's IF-169 kind): LLR-564 states, and a test drives, that an unreadable shell line's reason names the window's end and says the line cannot be read; the shell reader's own cause beside it is a message no consumer acts on and no test asserts |
| 2 | IF-093 | "no call into a service, no write" | import purity (slice 3's IF-056 and IF-314 import clauses): no consumer observes it and no test drives it |
| 2 | IF-308 | "and writes nothing." | "writes nothing" where nothing could be written (slice 3's IF-091 kind, whose readers this judgement shares) |
| 3 | IF-245 | "and removes the scratch file;" | a cleanup of the kit's own temporary file, which nothing reads after the result is taken. Not strictly "no test drives it": an untagged unit test (`tests/test_session_stdin.py::test_codex_lastmsg_read_reads_then_deletes`) drives the helper; the alternative is A-T in LLR-026 (slice 2's row, 1,624 characters, which owns the codex last-message file), the test taking TC-026's tag and TC-026 stating it, which puts LLR-026 and TC-026 before a sitting |
| 5 | IF-296 | "an operator override under `ADJUDICATE-ACT` winning," | no consumer relies on it and no test drives it: the one caller, the coordinator's act turn, composes with no override; stating it would amend LLR-338 (2,623 characters) for a path nothing reaches |
| 5 | IF-296 | "writes nothing." | "writes nothing" where nothing could be written (slice 2's IF-017 and slice 3's IF-091 kinds) |
| 6 | IF-228 | "streamed" | how the revision's archive travels (through a pipe, never held in memory whole): a design note no consumer observes and no test drives |
| 6 | IF-290 | "no file read, no git, no process." | purity (slice 2's IF-199 kind) |
| 6 | IF-175 | "(and its pure half `fold_listing`)" | purity of the listing fold; stating it would amend LLR-207 (7,799 characters) |
| 6 | IF-175 | "so nothing here writes" | "writes nothing" where the module only reads (slice 2's IF-017 kind) |
| 7 | IF-242 | "Pure functions plus one thin read through `kitlib.git`;" | purity (slice 2's IF-199 kind) |
| 7 | IF-295 | "and the remedy)" | a hold line's wording (slice 3's IF-196 line-wording kind): only the build-output hold carries it, and no test asserts it |
| 7 | IF-295 | "It reads git and the lane's records and writes nothing." | "writes nothing" (slice 3's IF-091 kind) |
| 7 | IF-294 | "They write no state and invoke no git;" | purity (slice 2's IF-199 kind) |
| 7 | IF-303 | "The operator reads named git trees and writes nothing." | "writes nothing" (slice 3's IF-091 kind) |
| 7 | IF-304 | "It writes nothing." | "writes nothing" (slice 3's IF-091 kind) |
| 9 | IF-163 | "a stopping coordinator excerpts into its exit banner (the generated block rides inside that excerpt as the writer's bytes)." | the stop banner's content, a message the operator reads (slice 2's IF-169 and IF-018 kinds); no consumer parses the banner, no test drives the excerpt, and no row states the banner |
| 9 | IF-098 | "A key whose file is absent is omitted from the rows" | a defence for a kit missing a template it ships, outside the supported workflows (slice 3's IF-316 kind): every declared key has a shipped file (a test pins it) and the launch preflight refuses a missing one (LLR-162); stating it in LLR-162 would also narrow SR-146's "every shipped prompt" |
| 9 | IF-098 | "not rendered as a blank entry." | the other half of the same defence |

19 proposals: the eleven purity, read-only and "writes nothing" clauses
among them were each checked true before being proposed (18.1), as slice 3's
ruling 1 asks, and IF-245's removal was read in the code.

### 18.1 The purity and read-only clauses, checked

Each was checked three ways where it applies: the sub-pass's reading of the
call closure (its reason, in the group's section); a static call-closure walk
through the kit's own modules (`purity_static.py`, slice 3's scratch driver),
flagging any file, filesystem, git, subprocess, environment, argv, print or
write call on the way; and a scan of each closure's string constants for a
git subcommand that writes (`commit`, `commit-tree`, `update-ref`,
`hash-object`, `add`, `write-tree`, `checkout`, `worktree`, `merge`, `push`,
`fetch`, `reset`, `stash`, `branch`, `tag`, `notes`, `rm`, `mv`, `apply`,
`update-index`, `read-tree`, `-w` and the like; `gitwrites.py`, a scratch
driver). The two import clauses were checked by importing the module in a
fresh interpreter, from an empty directory, under an audit hook recording
every non-Python file open, process start, removal, rename, directory
creation and environment change.

| Interface | Clause | What was checked | Result |
|---|---|---|---|
| IF-093 | importing the station vocabulary: no call, no write | the fresh-interpreter import of the station module (and the scheduler's) under the audit hook: no event | true |
| IF-308 | the parent-first judgement writes nothing | the closures of the staged, commit and registry calls: no write call flagged; the only write-shaped git word, `commit`, is the commit-object read (`cat-file commit`) | true |
| IF-296 | the act derivation writes nothing | the closures of the five calls: reads only (`git show`, `cat-file`, the prompt template's read, one `is_file`, the path resolution the X clause names); no write-shaped git word | true |
| IF-290 | the dispute grammar: no file read, no git, no process | the six calls' closures: no flagged call | true |
| IF-175 | the listing fold is pure | its closure: no flagged call | true |
| IF-175 | nothing in the verdict module writes | every public call's closure: no write call; the only write-shaped words, `commit`, are a passed-checks record's check-set value, not a git subcommand | true |
| IF-242 | the Done-when readers: pure, plus one git read | the four text calls' closures: string normalization only; the claim-copy read reaches git alone | true |
| IF-295 | the plan gate reads git and the lane's records, writes nothing | the command's closure: no write call; the only write-shaped word, `branch`, is `branch --show-current`, a read | true |
| IF-294 | the adoption calls write no state, invoke no git | the five calls' closures: no flagged call. The walk missed the caller-supplied reader: the listing's judgement calls the `read` of each entry its caller hands it, and the adoption record's validation hands one that runs `git show` (review round 1, section 24.8) | true of the calls themselves; false transitively, so the prose is qualified (24.8) |
| IF-303 | the adoption record's calls read named trees, write nothing | the three calls' closures: no write call; the one write-shaped word, `commit`, is `cat-file commit` | true |
| IF-304 | the adoption record's command writes nothing | the command's closure (IF-303's and the console set-up): no write call | true |
| IF-245 | the codex result read removes its scratch file | read in the code: the codex adapter's result read deletes the file it created (the plain and opencode adapters create none) | true |
<!-- fig: cmd="purity_static.py, gitwrites.py and importaudit.py (scratch drivers outside the repository) over the closures named" rev="the worktree at the slice's tip" -->

## 19. Clauses brought back, judgements to confirm, SR amendments proposed, and the CLARITY cuts

### 19.1 Brought back, the row text unchanged

No obligation a touched row states was found unmet by the code. Two
requestor behaviours slice 3 left for this slice, and one more of the same
kind, have no row in this slice to state them:

1. **IF-078's planner filing its plan rows queued** (slice 3, 18.2 item 3):
   already stated by LLR-096, the dual-plan disposition's row ("SELECT files
   the children as queued specs that pass the registry validator"), driven by
   `tests/test_dual_plan_round.py::test_full_round_unattended_selects_and_files`
   under TC-098. E, no amendment; the coordinator is asked to confirm.
2. **IF-092's unified mint restoring what it wrote on a refusal** (slice 3,
   18.2 item 3): no row states it. The mint writes in the bookkeeping
   commit's scratch worktree, so a converter refusal of one of its rows
   returns the refusal with nothing filed, no commit made and the checkout as
   it was. Its owning row is LLR-153, the unified mint's (SR-174, SR-228;
   TC-147, whose module is tagged), outside every group: a 4,557-character
   row that names code throughout, so amending it means a whole scrub and a
   whole clause-to-test table. Proposed text: "A refusal while the mint
   writes, a row the converter refuses among them, mints nothing: no row is
   filed, no commit is made and the checkout is left as it was." Its test is
   written and passes against the tree, held in scratch
   (`tests/test_intake.py::test_a_row_the_converter_refuses_mints_nothing_and_leaves_the_checkout`,
   with its breakage "a row the converter refuses is skipped, the rest
   committed"). The alternatives are a clause in LLR-151 (the bookkeeping
   commit's row: "a refusal from the step installs nothing and commits
   nothing"; the test would need TC-145's function tag), or leaving it the
   requestor's behaviour (C), as slice 3 classed it.
3. **IF-224's intake-mint clause** ("The intake mint asks it once per row a
   sitting ruled MEANING, so each row is read at its own rung"): the same
   kind, CMP-008's own mint described in the acceptance-level read's body;
   classed C (group 9), kept as docstring prose; its row would be LLR-153
   too.

### 19.2 Judgements for the coordinator to confirm

1. **LLR-270 constrains IF-247 and IF-248** (group 4). The brief asked
   whether LLR-270 is IF-247's constraining row: 24 of IF-247's 27
   behavioural clauses are LLR-270's sentence for sentence, and the cases
   already join them (TC-267, TC-329 and TC-351 verify IF-247 beside
   LLR-270). 40 of IF-248's 42 are LLR-270's too, and WI-1090's plan
   (section 4) recorded both links as this migration's follow-up, deferred
   only because IF-248's body then held the clause now dropped as X and
   IF-247's would have added its record format, which now stays in IF-247's
   form. This builder added both links; if IF-248's is ruled out, its 39
   clauses read E on the same quotes.
2. **LLR-322 amended as an E row** (group 1): the guard's hooks reading and
   offer (IF-280's and IF-281's six clauses) went to LLR-322 (SR-032), not to
   LLR-301, whose parents (SR-230, SR-229) cover the relaunch and admission,
   not the hooks. The alternatives are SR-032 among LLR-301's parents, or a
   `constrains` link from LLR-322 to IF-280 and IF-281.
3. **Group 3's four**: IF-246's unreadable worktree records are M on
   LLR-269's "spools only when neither readable tree establishes the linked
   worktree's claim"; IF-246's hooks refusal coming first is E on LLR-340's
   "Each route applies that result before it creates route-specific work" (no
   test drives the precedence when both a hooks and a blackout refusal hold);
   IF-245's "five calls" is form with the count left out (the adapter also
   answers other seams' calls); the runners' own variable names, transcript
   layout and status commands are C, kept as prose.
4. **IF-286's unreadable tree** reads as uncovered: M on LLR-307's "an
   unreadable claim, unreadable current copy, or claimed row with no current
   active or closed specification holds naming why" (group 7); stating "a
   cover git cannot read is no cover" in words would amend a 3,537-character
   row and scrub TC-325, which names thirty-three test functions.
5. **Forms holding a far party's tokens** (group 1): IF-274's and IF-275's
   forms name the agent tool's own hook keys, which are not names the kit's
   scripts define (neither row is a `call` row); IF-280's form lists the
   launcher's prompt-file operation, which the parser takes though its help
   hides it; IF-281's alphabet adds the agent tool's own exit code for that
   step. The same holds for IF-283's and IF-285's literal argument and line
   tokens (group 5).
6. **LLR-254's open items from the checkout** (group 6): the row now says the
   re-judge drafts' open items are read from the rows the caller hands or
   else from the work registry as the checkout holds it, beside SR-215's
   "Inputs and policy are read at the checkpoint revision"; open items are
   neither inputs nor policy, so the two do not conflict.
7. **LLR-305's two bounds** (group 3): "settings-file credential sources are
   outside this boundary" and "escaped, encoded and line-split
   representations are outside that bound" state what the guarantee does not
   cover; no test can drive a non-obligation, and a cut would widen what a
   reader may rely on. Kept.

### 19.3 SR amendments proposed (the eighteenth sitting's lesson), ruled

Each clause written into a row was read against its parent requirements.
Four places where a parent does not state a condition a design row states
are brought here rather than left for the sitting. The coordinator ruled
(section 24, ruling 2): SR-154's, SR-243's and SR-231's are applied as
written; for SR-208 no amendment, and LLR-246's unread-delta clause is
withdrawn to docstring prose.

1. **SR-154** (group 9). LLR-044 gains, driven by a new test, that an enable
   list that is present but empty, or holds only blank and comment lines,
   leaves managed selection off. SR-154's acceptance criteria say "the
   declared consent surface's presence is what turns managed selection on —
   absent, managed selection is off and no row is resolved; present, exactly
   one row resolves per in-process phase and tier", so a sitting reading
   LLR-044 whole may find it narrowing its parent. Proposed: "the declared
   consent surface's presence, holding at least one entry, is what turns
   managed selection on — absent, or holding no entry, managed selection is
   off and no row is resolved; present with an entry, exactly one row
   resolves per in-process phase and tier". The alternative is to leave
   LLR-044's clause out and keep the body clause as a docstring exception.
2. **SR-243** (group 3). Not a clause this slice wrote: LLR-269's existing
   "An unreadable claim read adds no claim; it spools only when neither
   readable tree establishes the linked worktree's claim" spools a lane whose
   claim cannot be read, a case SR-243's criteria ("in such claimed work ...
   commits with that work") do not state. LLR-269 is touched, so a sitting
   reads it whole. Candidate: SR-243's criteria gain "A claim that cannot be
   read establishes no claimed work, so its session's log is written without
   a commit."
3. **SR-231** (group 5). LLR-306's new clause spells out its existing refusal
   of "an unusable route" (an entry the registry does not hold or the enable
   list does not name); neither SR-231 nor SR-227 states a route condition.
   Candidate: SR-231's requirement "... shall, regardless of the declared
   adjudicator retention dial, run only from a claimed lane worktree on an
   entry the agent registry resolves and the enable list names, and read
   success only from ...".
4. **SR-208** (group 8), a judgement rather than text: LLR-246's new "a delta
   git cannot read is reported as no move" is a fail-open of the status-move
   reading, and SR-208 states no git-failure condition. In the marked arm the
   same failure is refused by the claim half's listing line (both halves list
   the same diff against the same base), so no commit is admitted by it in
   practice, but no code ties the two reads together. The coordinator may
   prefer SR-208 to say so, or the move half to fail closed (a code change).

### 19.4 The CLARITY cuts made

Each cut removes a purpose, a rationale, a statement about another row, or a
fact about this repository, and no obligation; each is made in the row's
text and listed here so the coordinator can restore one. Thirteen in seven
rows:

| Row (group) | Cut |
|---|---|
| LLR-140 (2) | "cheapest first" (a rationale for the ladder's order); "under that helper's isolation and install contract" (a statement about LLR-151's row); "so it passes its own floor" and "it is what the closing session did" (rationales); the trailer's rationale ("the trailer's writer is best-effort, so a stamp the evidence outruns is a missed stamp rather than a forgery, and understating cannot buy a merge the round files do not already buy") |
| LLR-137 (2) | "The artifact-regen half is LLR-142." (a statement about another row); "since it can move the log the generators read" (a rationale; the order stays, driven) |
| LLR-306 (5) | "its exclusive binding is made through the shared request binder" (how the code is arranged; that the binding has one writer is LLR-310's) |
| LLR-254 (6) | "sits beside the consolidation census, and the intake imports it" (where the code sits and who imports it) |
| LLR-255 (7) | "are a person's acts, so" (a rationale) |
| LLR-264 (7) | "because no overlap, an already-judged queue state and a judgement already over these rows are ordinary answers" (a rationale); "the one allocator of a work-item id, as one bookkeeping commit" (LLR-153's and LLR-151's statements) |
| LLR-246 (8) | "(re-exported by agent_common as ACCEPTANCE_RUNGS)" (how the code shares one table) |

## 20. Found, not fixed

1. **Body clauses dropped as false of the code (X)**, fourteen, each stated
   beside its clause in its group's table and none given to a row:

   | Group | Interface | Clause | The code |
   |---|---|---|---|
   | 2 | IF-080 | "a non-ordinary spec" | the claim refuses no spec for its safety class: that arm was deleted when admission became the dispatcher's (LLR-151 says so), and a spine row is claimed on an idle station |
   | 2 | IF-080 | "onto a candidate worktree," | the integrator holds no candidate worktree: the refresh composes in the lane's own worktree and the merge slot merges onto trunk in the trunk checkout |
   | 2 | IF-080 | "The trunk only ever moves inside the slot," | the claim advances trunk by its bookkeeping commit outside the slot, under the dispatch lock; only the advance onto a branch and the intake mint after it run inside the slot |
   | 2 | IF-081 | "and there are only two letters in it." | a command line the parser refuses exits 2; LLR-137 now says so (MEANING) and a new test drives it |
   | 2 | IF-308 | "Reads two trees" | a staged commit during a merge reads three trees (the index, the current parent and the merge parent), and a merge commit is read with each of its parents |
   | 4 | IF-248 | "(or with no last use)," | the keep-warm lease retires only a due session, and a session is due only when it records a last use; only the keep retires one with none (LLR-270 states both sides; the queue's consistency check and WI-1090's plan found it) |
   | 5 | IF-285 | "`signin` prints one line" | it prints the status line and then, for a token account, a line naming the variable that locates its token file; for a login account reading missing, a line naming its provisioning command; for an unverified login, a line saying it is printed, not refused |
   | 5 | IF-287 | "Pure functions over text, except `write_binding` (one file) and `recorded_at` (git reads)." | the reader of a recorded verdict's bound identities reads git as the recorded reader does, and the branch-verdict listing and the two merge refusals read git too |
   | 5 | IF-296 | "Reads git, the shipped template and the repository's scripts layout (`agent_brief.scripts_dir`) only;" | for an absolute verdict path the derivation also resolves that path and the root on the file system; the module's prose now lists those reads, adding no promise |
   | 6 | IF-046 | "returns the mechanical [0,1] components and their family breakdown;" | the scoring call returns one number from 0 to 1, the mean of the components it has; the loop's scoring pass assembles any breakdown itself |
   | 6 | IF-047 | "which is the only line a reader parses." | the verdict parse also reads every finding line and the optional model header, and the filing check reads the opening line naming the reviewed commit |
   | 6 | IF-228 | "Every call reads git only," | the drafts' open-item guard reads the work registry as the checkout holds it when no rows are handed (LLR-254 now states it), and each judging call writes a scratch directory it extracts the revision into |
   | 6 | IF-175 | "Pure functions plus thin reads through `kitlib.git`," | the review-log reader also reads the reviewer dials from the process configuration as the checkout holds it, not through git |
   | 7 | IF-229 | "`release` is the only checkpoint it accepts:" | the command accepts the release and the stage-gate checkpoints and refuses only the merge checkpoint, as LLR-255 states |

2. **Docstring prose outside a body repeating an X clause, left**: the
   integrator's module docstring's "the trunk only ever moves inside the
   slot" (group 2); the re-judge module's "This module drafts and writes
   nothing", which writes a scratch directory per judged revision and files
   nothing (group 6); the agent loop's "Exit codes:" paragraph, which leaves
   out 12 (the commit-check failure cap) and the parser's 2, and which prints
   in `--help` (group 9).
3. **Rows outside the slice found stale**: LLR-144's "any open folder=
   handback" (a close into an open folder now names no outcome and the merge
   refuses it, LLR-140's new clause); LLR-145's "every inbound link ... is
   redirected" (the move skips the operator's notes file); LLR-182's "imports
   nothing" (the outcome module imports the standard library and the
   package's configuration module) (group 2). TC-340's expected states that
   the guard command in injected instructions runs on the hook's own
   interpreter and the guard file's absolute path, which no design row states
   (group 1).
4. **A case's text beside its row**: TC-330's expected names "the account
   home's CLI transcript" as excluded, which LLR-305 states only through the
   redaction's sinks (group 3); TC-333's expected keeps "Per-commit brief
   renders and their stated refusals remain in the smoke tier", a fact about
   test tiering (group 6).
5. **The sign-in refusal's login half** (group 5): LLR-305, as group 3 left
   it, states the absent login home's refusal and that a retained call whose
   account does not read signed in is refused before any launch or lease;
   whether that is all of SR-227's login half is for the sitting reading
   LLR-305. And the act brief's override is never passed (IF-296's D7), while
   LLR-305 has the retained identity cover "the act brief, by its wired
   override text when present".
6. **Held status** (group 8): the handback writers read the dial committed at
   the trunk checkout's HEAD while LLR-246 says the marked arm reads it at the
   commit's parent (the two agree when the worktree is cut from trunk's
   HEAD, as every test's is); the module's move refusal has no caller in the
   kit's scripts; a row entering its copy accepted is a copy claim, which
   LLR-246 reads as "a Status movement in its copy".
7. **Tests**: `tests/test_session_keep.py::test_codex_kit_reset_discards_prompt_comparison`
   cannot fail on a carried-over flag or baseline (group 4's new test drives
   both halves); the never-push census (group 2) reads literal git words in
   the integrator and the kit modules it imports directly, so a push built
   from a variable argument list, or reached indirectly, is outside it.
8. **The drop-box** (group 2): the log fragments' directory also holds the
   retirement records' subdirectory, a third writer outside the fragment set
   IF-168's form speaks of. IF-308's old cell named a third call (the
   registries-only reader) its body never stated; the new form states it.
9. **Rows quoted as E that name code, untouched**: LLR-151, LLR-181, LLR-182,
   LLR-207 (group 2); LLR-266, LLR-267, LLR-268, LLR-317, LLR-336 (group 3);
   LLR-167 (group 5); LLR-208, LLR-262 (group 6; and TC-205's method); LLR-284,
   LLR-303, LLR-304 (group 7; and TC-260's, TC-325's and TC-328's text);
   LLR-143, LLR-248 (group 9). A slice that amends one must scrub it.
10. **Three new tests changed by this builder before their commits**: the
    never-push census's helper and the plan gate's unreadable-read test were
    split to stay under the complexity ratchet (sections 3.4 and 8.4), and
    the sign-in test was made to replace the launch calls on the service
    module the command reaches, after its breakage first passed (section
    6.4).
11. **The smoke tier** stands at 4,233 collected against `max-tests = 4235`
    (slice 3's tip: 4,209): this slice's in-process tests took 24 of the 26
    places, so no re-stamp is made, and two places are left.
<!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="the worktree at the slice's tip" -->

## 21. The sitting's size

Not estimated from the plan's per-row measure, as the brief asks. What a
sitting would read: **25 accepted design rows** (section 14; their `title`
and `detail` about 64,500 characters, LLR-270's 14,087 among them), **26
accepted test cases** (section 15; their `method` and `expected` about 59,400
characters), the **two adjudicated links** (LLR-270's and LLR-246's), and,
once per interface the amended rows constrain, its old body and new form:
**42 interfaces** (IF-015, IF-045, IF-080, IF-081, IF-154, IF-155, IF-156,
IF-162, IF-168, IF-196, IF-224, IF-228, IF-229, IF-243, IF-244, IF-245,
IF-246, IF-247, IF-248, IF-253, IF-266, IF-272, IF-273, IF-278, IF-279,
IF-280, IF-281, IF-282, IF-283, IF-284, IF-285, IF-288, IF-289, IF-295,
IF-297, IF-303, IF-304, IF-305, IF-306, IF-307, IF-308, IF-321; IF-196's
body is slice 3's, unchanged here, and its four held clauses are group 8's).
No system requirement is owed. The touched rows over 2,000 characters:
**LLR-270 (14,087), LLR-313 (4,941), LLR-140 (4,268), LLR-305 (4,037),
LLR-246 (3,686), LLR-306 (3,655), LLR-269 (3,305), LLR-301 (2,510) and
LLR-337 (2,468)**; the cases over 2,000 in a cell: TC-267 (method 6,445),
TC-333 (expected 3,436), TC-321 (expected 2,990), TC-241 (method 2,748),
TC-265 (method 2,689) and TC-132 (method 2,169). The untouched long rows of
the slice (LLR-207 at 7,799, LLR-262 at 4,868, LLR-283 at 4,378, LLR-300 at
3,806, LLR-310 at 3,770, LLR-307 at 3,537) owe nothing. The coordinator
dry-composes the brief and decides the split; the groups are independent (no
constraining row spans two; LLR-340 is amended once, in group 2's commit), so
any split along group lines keeps each row with every body it constrains.
Group 4 alone (LLR-270 and LLR-290 with five interfaces) is the heaviest. The
SR proposals of section 19.3 should be ruled before the sitting, since a
sitting that reads LLR-044 and LLR-269 whole would return them otherwise.
<!-- fig: derived="closing figures over the registries at the tip: the amended rows' title and detail, the amended cases' method and expected, and the interfaces each amended row constrains" -->

## 22. The RESYNC entry

The entry "The kit's coordination machinery's contract bodies are their
forms [since af48c5cdd]" is added to the kit's RESYNC pack, in slices 2 and
3's shape, since the RESYNC check counts changed shipped paths, not
behaviour, and refuses a slice that changes a shipped script without one.
What it claims was checked against the scripts the slice changes:

- **No exit code, output form or command line changed.** Each of the 33
  changed Python modules under the kit's scripts has the same syntax tree at
  the base and at the tip once its docstrings are set aside (`astsame.py`, a
  scratch driver, run before each group's commit and over the slice: `same
  with docstrings removed: 33`, `DIFFERENT: []`); no other shipped path
  changed but the RESYNC pack itself.
- **The help text.** Each changed script with a command line was run with
  `--help` from a copy of the base's scripts (`git archive af48c5cdd`) and
  from the tree (`helpcmp.py`, a scratch driver, comparing with whitespace
  normalized). Seven differ: the agent loop, the intake, the integrator, the
  prompt catalogue, the review brief, the scheduler and the trunk step, each
  of which builds its help from its module docstring; each difference is a
  contract paragraph stating its form and the short prose paragraph the body
  rewrite placed after it, the rest of the docstring unchanged by
  construction (the rewrite replaces only each body's lines). Six print
  unchanged help (the adoption record, the coordinator's adjudication, the
  coordinator guard, the plan gate, the review scorer and the usage ingest:
  a fixed description or a first paragraph the slice left alone); the other
  twenty changed modules have no command line. The held-status module's
  removed paragraph is in a module with no command line.
- `scripts/check_resync.py --root .`: section 17.

## 23. For the coordinator to rule (ruled: section 24)

1. The 19 D7 proposals (section 18), IF-245's with its caveat (a test drives
   it).
2. The four SR amendments (section 19.3): SR-154's text, SR-243's and
   SR-231's candidates, and SR-208's judgement.
3. The two links (19.2, item 1): LLR-270 to IF-247, decided here as the brief
   allowed, and to IF-248, by the same reasoning.
4. IF-092's mint restore (19.1, item 2): LLR-153 (with a whole scrub),
   LLR-151, or the requestor's behaviour as slice 3 classed it; and IF-224's
   mint clause with it (item 3).
5. Confirm IF-078 as E on LLR-096 (19.1, item 1), LLR-322 as an E row
   (19.2, item 2) and the other judgements of 19.2.
6. The fourteen X drops (section 20, item 1), and whether the docstring prose
   repeating three of them (item 2) is corrected as slice 3's ruling 1
   corrected `analyze`'s.
7. The thirteen CLARITY cuts (19.4).
8. The sitting's split (section 21).

## 24. The coordinator's rulings (2026-11-30)

The coordinator ruled on section 23, and this builder applied the rulings in
the commit that carries this section, on top of `b7ffc5711`. The changes are
to docstrings and one docs header, three system requirements', one design
row's and three cases' text, one test removed and one landed, the RESYNC entry
and this record. No status moved, no id was minted and no snapshot was taken.
The spec stays in `docs/work/queued/` until slice 5 (D8).

### 24.1 The rulings

| # | Ruling | Applied |
|---|---|---|
| 1 | D7 (section 18): all 19 granted as plain docstring prose outside the body, "pending the coordinator's ruling" removed; 18.1's checks satisfy the condition for the purity and read-only clauses; IF-245's cleanup granted despite its untagged test (hygiene no consumer relies on, not worth putting LLR-026 and TC-026 before a sitting) | The 17 markers holding the 19 clauses are removed from thirteen scripts and the status page's header; each clause now reads as ordinary prose. Six prose paragraphs were re-wrapped where removing a marker joined two lines past 79 characters (the adoption record, the adoption calls, the dispute grammar, the verdict readers, the plan gate, the re-judge decision); no word but the markers changed |
| 2 | SR amendments (19.3), text only, each SR `Accepted` and drifting: SR-154's acceptance criteria as proposed; SR-243's candidate in its criteria; SR-231's route condition in its requirement. SR-208: no amendment; LLR-246's "a delta git cannot read is reported as no move" withdrawn from the row and kept as plain docstring prose beside IF-196's body, saying plainly that an unreadable delta reads as no status move and is refused in the marked arm only by the claim half's listing line; the coordinator records the fail-open in the queue-drill hand-off; LLR-246's table and TC-241's text re-checked | SR-154 (criteria 2,047 to 2,111): "the declared consent surface's presence, holding at least one entry, is what turns managed selection on — absent, or holding no entry, managed selection is off and no row is resolved; present with an entry, exactly one row resolves per in-process phase and tier". SR-243 (criteria 1,073 to 1,180; 1,289 after review round 1 reworded the sentence to LLR-269's condition, 24.8): after "A session started from the shared checkout, a detached checkout, or an unclaimed branch writes its log without a shared commit." it gains "A claim that cannot be read establishes no claimed work, so its session's log is written without a commit." SR-231 (requirement 498 to 565): "run only from a claimed lane worktree on an entry the agent registry resolves and the enable list names, and read success only from ...". LLR-246 (3,738 to 3,686) no longer states the unread delta; its clause-to-test table (section 9.2) marks the clause withdrawn and every other clause driven as before. TC-241 (method 2,748 to 2,675; expected 1,346 to 1,289) no longer states it. The held-status module's docstring gains, after IF-196's paragraph: "An unreadable delta currently reads as no status move: the status-move readings answer no move when git cannot read the delta. In the marked arm such a commit is refused only by the claim half's listing line, which lists the same diff against the same base; nothing ties the two reads together." The test that drove the withdrawn clause, `tests/test_held_status.py::test_a_delta_git_cannot_read_is_no_status_move` (shown red in 9.3), is removed with it: a TC-241 test asserting the fail-open would keep it an obligation by another route, and the code change the coordinator records will reverse it. The rulings check is 24.2 |
| 3 | Links (19.2, item 1): LLR-270 constrains IF-247 and IF-248, both confirmed | none needed |
| 4 | IF-092's mint restore (19.1, item 2): E on LLR-151's "a refusal from the step installs nothing and commits nothing" (the mint writes through the bookkeeping commit), no amendment to LLR-151; the held test landed, red first, tagged TC-145; TC-145's text states the clause, its code names scrubbed. IF-224's intake-mint clause (item 3): C, kept as prose | `tests/test_intake.py::test_a_row_the_converter_refuses_mints_nothing_and_leaves_the_checkout` is in the tree, carrying TC-145's function tag (the module is TC-147's); red first, below. TC-145's method (1,892 to 2,171) ends "and the unified mint, which writes through the same bookkeeping commit, is all or nothing: a refusal while it writes, a row the converter refuses among them, files nothing, commits nothing and leaves the checkout as it was", and its expected (67 to 164) reads "Satisfies SR-156's acceptance criteria through LLR-151's contract; a refusal while the mint writes files nothing, commits nothing and leaves the checkout as it was." Its code names are scrubbed: a keyword argument (the dispatcher's in-process claim "declaring the lock held"), a directory pattern (the branch's active directory), "stderr" (the error stream) and a column's internal name (its acceptance criteria). **For the coordinator:** the quoted words "a refusal from the step installs nothing and commits nothing" are group 7's proposed text, not LLR-151's current text; the row states the clause through "It performs the step and the trunk step's regeneration in a scratch worktree cut from the committed tree ... so no uncommitted edit in the checkout reaches or shapes what it commits" and "it removes the scratch worktree on success, refusal and crash", which leave the checkout as it was, but no LLR-151 sentence says in words that a step's refusal commits nothing. As ruled, LLR-151 is not amended; the E rests on those two sentences |
| 5 | Confirmed: IF-078 as E on LLR-096; LLR-322 as the E row for IF-280's and IF-281's clauses; 19.2's items 3 to 7 as classed | none needed |
| 6 | The 14 X drops confirmed; correct the three docstring passages repeating them (section 20, item 2); check the syntax trees and the RESYNC entry's help claim | The integrator's module docstring: "Never pushes. The claim's bookkeeping commit advances the trunk under the dispatch lock, outside the slot; inside the slot the trunk moves only to a branch whose own checks passed on this exact tree, then by the intake mint that follows it." The re-judge module's: "This module drafts and files nothing (it writes only a scratch directory per judged revision, removed after)". The agent loop's "Exit codes:" paragraph now reads "2 preflight/config failure (incl. the inert unfilled slot), or a command line the parser refuses" and ends "· 12 the lane's commit checks failed for the declared number of consecutive rounds." (re-wrapped). The integrator's and the agent loop's `--help` now differ beyond their contract paragraphs, so the RESYNC entry says so (24.3) |
| 7 | The 13 CLARITY cuts confirmed | none needed |
| 8 | The sitting's split: the coordinator dry-composes after the merge | none needed |

### 24.2 The amended SRs, read both ways (rule 3)

Each amended SR was read against its children (the design rows citing it)
and its needs, and the condition each gained is driven by a test a case
verifying the SR names, which that case now states:

| SR | Its needs | Its children | The new condition's driver |
|---|---|---|---|
| SR-154 | SN-026, SN-024, SN-006 | LLR-044, LLR-045, LLR-046, LLR-048, LLR-081, LLR-082, LLR-344, LLR-262, LLR-313, LLR-337, LLR-336 | `tests/test_agent_route.py::test_an_empty_or_comment_only_enable_list_leaves_managed_selection_off`, tagged TC-046, which verifies SR-154 and states it (group 9) |
| SR-243 | SN-026 | LLR-269, LLR-346 | `tests/test_session_service.py::test_an_unreadable_lane_reading_spools` (both readers) and, after review round 1 (24.8), `tests/test_codex_call_git.py::test_lane_ness_follows_the_written_predicate_and_the_close_first_case` (its trunk-unreadable rows), each tagged TC-384, which verifies SR-243; TC-384 did not state it, so its method gains "and a claimed lane whose worktree records or claim reads cannot be read" and its expected the SR's sentence (method 762 to 835, expected 754 to 861) |
| SR-231 | SN-025 | LLR-306, LLR-338 | the judging turn's refusals of a route the registry does not hold and one the enable list does not name, in `tests/test_coordinator_adjudicate.py` (TC-321's module, which TC-321 states, group 5) |

- **The children.** LLR-044 now states the empty-list clause SR-154 gained,
  and no other child of SR-154 says that presence alone turns managed
  selection on (LLR-336 says an unreadable enable list is a named error,
  which stands). LLR-269's unreadable-claim clause, the reason for SR-243's
  sentence, now sits inside its parent; LLR-346 states nothing about claims.
  LLR-306 states the unusable-route refusal SR-231 now carries; LLR-338
  states no route condition. No child exceeds or contradicts its amended
  parent.
- **The needs.** SR-231's route condition and SR-243's sentence narrow
  nothing SN-025 and SN-026 state. **One for the coordinator:** SN-026 says
  the roster carries "a separate consent surface, whose presence turns
  managed selection on", the words SR-154 held before this ruling; SR-154 now
  refines "presence" to presence holding an entry, as the code does. A
  sitting reading SR-154 may read that as narrowing SN-026. No need was
  amended (the rulings did not reach the need tier); SN-026 would need the
  same words if the coordinator wants the need to state the condition too.
- **SR-208** (not amended): with the unread delta withdrawn, LLR-246 states
  no git-failure condition SR-208 lacks; its other three new clauses refuse
  more or follow SR-208 (section 9.4).

### 24.3 The RESYNC entry

Amended so it holds after the rulings: the help paragraphs carry "the
statements the kit's coordinator granted as docstring exceptions"; the help
prose around them is unchanged "but for two corrections to what the code
always did" (the integrator's trunk-move sentence and the agent loop's exit
codes 12 and 2); the re-judge module's docstring says what it writes; and the
held-status paragraph's four statements are three in the design row and a
fourth, "an unreadable delta currently reads as no status move", plain prose
beside its body, a known gap rather than an obligation. Each changed script
was run with `--help` from a copy of the base's scripts and from the tree:
the agent loop's and the integrator's differ by their contract paragraphs and
those corrections; the plan gate's prints its first paragraph, which the
re-wrapping left alone; the others as section 22 says.

### 24.4 Red first

| Breakage | Test | Failing assertion | Result |
|---|---|---|---|
| a row the converter refuses is skipped, the rest committed | `test_a_row_the_converter_refuses_mints_nothing_and_leaves_the_checkout` | `AssertionError: None` | 1 failed in 2.89s |
<!-- fig: cmd="brk.py (a scratch runner outside the repository): one byte-exact replace, one pytest node, restore" rev="the worktree at b7ffc5711 with the rulings' changes, before their commit" -->

The test passes against the tree: `1 passed in 1.46s`.

### 24.5 The checks

With this commit's changes in the tree, the generated views regenerated
(`trunk_step.py --regen`) and the evidence cells regenerated (TC-145's and
TC-241's):

- `astsame.py af48c5cdd`: `same with docstrings removed: 33`, `DIFFERENT:
  []`; the one non-Python shipped path changed is the RESYNC pack.
- `trace.py --root . --strict`: exit 0. `interface coverage: 239
  interface(s): 239 through a constraining design row, 0 through a
  constraining requirement, 0 through a naming test case, 0 by observation
  alone, 0 unreached`; no call-form advisory and no stale form cell is left;
  `Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0 integrity=0
  verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=8
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=239 interface-findings=0 ac-advisories=1
  paraphrase-advisories=1.`
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1094 work item(s), 969 done (89%), 37 cancelled, graph acyclic).`
- `scripts/check_resync.py --root .`: exit 0, `check_resync: OK, 33 shipped
  path(s) changed; entry anchored at
  af48c5cdd286ddfed200e6adf76f641a165099a8`.
- The ruled rows' and cases' text (SR-154, SR-231, SR-243, LLR-246, TC-145,
  TC-241, TC-384) scanned for code names and the requirement-form rules'
  words: none but the rung vocabulary (`DevStg-...`), and one `shall` in each
  amended requirement, no modal.
- The tests: the modules holding TC-145's, TC-241's and TC-384's tests (`tests/test_intake.py`, the held-status and session-service modules among them) and those of the other cases section 15 names for the changed rows, the modules reading the agent loop's and the integrator's docstrings or `--help` text, the re-judge, plan-gate, adoption-record and prompt modules, the stage record, the RESYNC pack's and the smoke budget's modules, the registry readers and rule 5's whole-tree set (layers, size and complexity ratchets, dogfood sync, line and prose pins): 58 modules, `-n 6`: `2421 passed, 2 skipped, 15 warnings in 2365.86s (0:39:25)`.
- The smoke tier: `4232/9133 tests collected` against `max-tests = 4235`
  (the removed test was in a smoke module, the landed one is in a slow
  module), so no re-stamp; three places are left.
<!-- fig: cmd="astsame.py af48c5cdd; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; python -m pytest -q -n 6 <the rulings' modules>; python -m pytest -q -m smoke --collect-only" rev="the worktree at b7ffc5711 with the rulings' changes, before their commit" -->

### 24.6 The counts as they stand

| What | Count |
|---|---:|
| B: M | 545 |
| B: E (IF-092's mint restore, a slice 3 interface's clause, is ruled E on LLR-151 and counted in no body above) | 167 |
| B: A-T | 57 |
| B: A-N (IF-196's unread delta withdrawn) | 29 |
| B: withdrawn from LLR-246 to plain docstring prose by ruling 2 | 1 |
| B: X | 14 |
| B: D7 granted | 19 |
| design rows amended (LLR-246 now 3,686) | 25 |
| system requirements amended (SR-154, SR-231, SR-243) | 3 |
| test cases amended (TC-145 and TC-384 joining the 26) | 28 |
| new tests (the unread-delta test removed, the mint's landed) | 46 |
| existing tests gaining a case's tag | 20 |
| smoke tier membership | 4,232 of 4,235 |

### 24.7 Acts owed, as they stand

- **design rows, `detail`**: the 25 of section 16 (LLR-246 at 3,686).
- **design rows, `constrains`**: LLR-270 (IF-247, IF-248) and LLR-246
  (IF-196).
- **system requirements**: SR-154 (`acceptance_criteria`), SR-231
  (`requirement`), SR-243 (`acceptance_criteria`).
- **test cases, `method` and `expected`**: the 26 of section 15, TC-145 and
  TC-384.
- **interface rows, `data`**: none.

The sitting now also reads the three SRs (about 6,100 characters of
requirement and criteria among them, SR-154's criteria at 2,111 the longest) and TC-145
and TC-384 (TC-145's method 2,171); SR-154's reading beside SN-026 is the
one item 24.2 leaves for the coordinator.

### 24.8 Review round 1 (2026-11-30)

The round covered the slice through `8bcf6dbcf`. Three reviewers: Sol on the
code half (`APPROVE`, no findings), Neon (low) on the prose (`APPROVE`, no
findings), and Sol on the registry and document half, which returned two
MINOR findings. The coordinator adopted both. The fix is the commit that
carries this subsection.

| # | Finding | Fix |
|---|---|---|
| 1 | IF-294's granted prose "They write no state and invoke no git" is false transitively: the listing's judgement calls the reader its caller supplies, and the adoption record's validation supplies one that runs `git show` | The adoption calls' docstring now reads "They write no state and invoke no git themselves; the `read` a caller supplies in the listing may (the adoption record's validation supplies one that reads a spec out of a commit's tree with `git show`)." Section 18.1's IF-294 line now says the closure walk missed the caller-supplied reader. Every other granted purity, read-only and "writes nothing" clause was re-checked for the same blind spot (below) |
| 2 | SR-243's new sentence over-promised: the claim reading unions both trees, so the record still commits when the other tree establishes the claim | SR-243's added criterion now reads "A claim read that fails adds no claim: a session's log still commits with its work when the other, readable tree establishes the claim, and is written without a commit only when neither readable tree establishes it." (criteria 1,180 to 1,289), LLR-269's condition ("An unreadable claim read adds no claim; it spools only when neither readable tree establishes the linked worktree's claim"). TC-384 says the same, as its tests drive it: its method gains "a claimed lane whose worktree records cannot be read; and a claimed lane whose claim read fails in trunk's tree, with the claim held on the branch and with it closed there, or fails in both trees", and its expected "A claim read that fails adds no claim: a session in a lane whose other, readable tree establishes the claim is in claimed work and its log commits with that work, and its log is written without a commit when no readable tree establishes the claim, as when both claim reads fail or the worktree records that identify the lane cannot be read." (method 835 to 959, expected 861 to 1,095). The drivers, both tagged TC-384: `tests/test_codex_call_git.py::test_lane_ness_follows_the_written_predicate_and_the_close_first_case` (trunk unreadable with the claim on the branch: a lane; trunk unreadable with the claim closed there: none) and `tests/test_session_service.py::test_an_unreadable_lane_reading_spools` (worktree records unreadable; both claim reads failing: the log spools) |

**Rule 3 for SR-243, again.** SR-243's sentence now states LLR-269's
condition and no more, so the child neither exceeds nor contradicts it, and
the other child, LLR-346, states nothing about claims. TC-384 verifies SR-243,
LLR-346, LLR-269 and IF-246; its new text states only what SR-243 and
LLR-269 state, with the worktree-records case read under LLR-269's
"neither readable tree establishes the linked worktree's claim", as the
coordinator confirmed (19.2, item 3).

**The blind spot, re-checked.** For each granted purity, read-only and
"writes nothing" clause, the call closure (section 18.1's walk) was searched
for a parameter a function calls, a callable bound from the data a caller
hands it, and a default argument that is not a constant (`callables.py`, a
scratch driver), and each callable found was traced to what the kit's callers
supply:

| Interface | Clause | Callables and defaults in the closure | Result |
|---|---|---|---|
| IF-093 | importing the station vocabulary: no call, no write | none: the module's top level is constants | true |
| IF-308 | the parent-first judgement writes nothing | none called; one default, the carrier suffixes, a module constant | true |
| IF-296 | the act derivation writes nothing | the prompt loader's strict check raises the exception class its caller passes; the carrier suffixes default, a constant | true |
| IF-290 | the dispute grammar: no file read, no git, no process | none | true |
| IF-175 | the listing fold is pure | none | true |
| IF-175 | nothing in the verdict module writes | the verdict parser every caller supplies (the review scorer's verdict parse: no flagged call), the relink oracle (the spec move's exact relink: bytes in, no flagged call) and the close test's own blob reader (`git cat-file blob`) | true |
| IF-242 | the Done-when readers: pure, plus one git read | none | true |
| IF-294 | the adoption calls write no state, invoke no git | the listing entries' `read`, which the adoption record's validation supplies as a `git show` of a named tree | false transitively; qualified (finding 1) |
| IF-295 | the plan gate reads git and the lane's records, writes nothing | the lane walk's rule (the gate's own rider, inside the walk), the verdict parser (as above) and the relink rewrite's target (the spec move's own) | true |
| IF-303 | the adoption record reads named git trees, writes nothing | the close test (the verdict module's, with the exact-relink oracle and its `git cat-file` blob reader), the listing readers (`git show` of a named tree) | true: every supplied callable reads a named tree and none writes |
| IF-304 | the adoption record's command writes nothing | IF-303's, and the lane walk's rule (its own) | true |

The checks, with the fix's changes in the tree and the generated views
regenerated (`trunk_step.py --regen`):

- `astsame.py af48c5cdd`: `same with docstrings removed: 33`, `DIFFERENT:
  []`; the RESYNC entry holds as written (the adoption calls build no help
  text, and the qualified statement stays a granted one).
- `trace.py --root . --strict`: exit 0, `interface coverage: 239
  interface(s): 239 through a constraining design row, 0 through a
  constraining requirement, 0 through a naming test case, 0 by observation
  alone, 0 unreached`; no call-form advisory and no stale form cell;
  `Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0 integrity=0
  verified-mechanized=134 verified-demonstrated=7 verified-vouched=0 drafts=8
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=239 interface-findings=0 ac-advisories=1
  paraphrase-advisories=1.`
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1094 work item(s), 969 done (89%), 37 cancelled, graph acyclic).`
- `scripts/check_resync.py --root .`: exit 0, `check_resync: OK, 33 shipped
  path(s) changed; entry anchored at
  af48c5cdd286ddfed200e6adf76f641a165099a8`.
- SR-243's and TC-384's new text scanned for code names and the
  requirement-form rules' words: none; SR-243's requirement keeps one
  `shall`.
- The tests: the modules holding TC-384's tests, the adoption modules' tests
  and rule 5's whole-tree set: 32 modules, `-n 6`: `1319 passed, 1 skipped, 15 warnings in 522.89s (0:08:42)`.
<!-- fig: cmd="callables.py; astsame.py af48c5cdd; trace.py --root . --strict; check_trajectory.py --root . --strict; scripts/check_resync.py --root .; python -m pytest -q -n 6 <the round's modules>" rev="the worktree at 8bcf6dbcf with the round 1 fix, before its commit" -->
