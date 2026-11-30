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

## The rest of this record

The remaining groups' sections and the closing sections (the counts, the mechanical checks, the rows and cases amended, the acts owed, the tests run, the D7 proposals, the clauses brought back and found-not-fixed) follow in the slice's later commits.
