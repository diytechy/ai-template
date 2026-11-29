+++
id = "WI-1092"
title = "LLR-564 states the window check's exit outside a window, and TC-665 drives the denial reasons and a subagent's call"
workstream = "verification"
specref = ""
sr_refs = ["SR-237"]
needs = ["WI-1091"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1092`, cut from `refactor_again`
at `87131a323`, with the commit hooks on. `planmode` is `none`, so the build
follows the four choices settled at filing. No shipped code changed, no id
was minted, no status moved and no snapshot was taken. There is no decisions
record: LLR-564 and TC-665 state every choice.

- `eb2c0469d`: the rows, the tags and the tests.
- `b40de40d2`: the close-out.
- The commit after it: TC-339 drops IF-274 and IF-275 from `verifies`, by
  the coordinator's ruling.

**1. LLR-564 (Done-when 1).** Two clauses change and nothing else does:

- "The guard's window check exits nonzero inside an armed window" gains
  "and zero outside it". The window-check test already asserted both exits
  (1 inside, 0 after the window) and already carried TC-665.
- "a denial's reason names the window's end" gains "in UTC". The code
  applies one rule: the window is read in UTC and every message prints its
  end in UTC. The denial tests now assert the end's date and time in UTC
  (red first, below). LLR-564 does not state the window check's message,
  so it states no time zone for it either.
- Rule 3: both clauses refine SR-237's "pause new model work until the
  window ends ... then resume eligible work after the window". The zero exit
  is a launch script's resume after the window.
- Rule 1: LLR-564 names no code.
- Rule 2 found one listed cause that no test exercised: the unclosed
  dollar-parenthesis substitution. The case meant for it,
  `echo "$(claude -p x"`, stops first at its unclosed double quote. The
  code enforces the clause, so it is tested, not cut (rule 3). A bare
  `echo $(claude -p x` now drives it. Three PowerShell cases drive the
  causes the text states for both shells: an unclosed double quote, an
  unclosed substitution and a double-quoted here-string.

**2. TC-665 (Done-when 2).** Its method and expected are rewritten, and its
evidence is regenerated from the tags (16 tests). The sitting's three gaps
are closed:

- **The denial reasons.** Each denial's reason names the window's end in
  UTC: the 14 launch forms, the 11 unreadable lines and the guard-on
  launch. An unreadable line's reason also says the line cannot be read.
- **A subagent's call.** The method drives a subagent's call of each
  denied form, and its unreadable line, with the guard off and on, and none
  is denied.
- **The window check.** It exits nonzero inside the window and zero after
  it.

Two clauses leave TC-665, and their three tests lose its tag. No LLR-300
case needed an amendment, because each clause is already stated by one of
them:

- **"Claims refuse on both routes."** TC-317 states it ("an armed blackout
  refuses claims on every route before the guard dial"), and so does the
  narrowed TC-339, with the same two tests.
- **"With the guard on it replaces the drain instruction."** TC-316 states
  it ("a context latch tripped inside the blackout window, and the latched
  holder's resumed start inside it, each record the latch and are told only
  the blackout close-down, never a relaunch request"). Its test is
  `test_reopening_the_same_session_with_both_drains_needs_the_operators_clear`.

Three more changes:

- **The hooks act at every dial.** "The hooks once with it on" was driven
  only by that drain test. The clause now has its own driver, the new
  `test_with_the_guard_on_the_hooks_still_deny_and_tell_the_close_down`:
  the holder's own launch is denied, naming the end, and its session start
  is told the close-down.
- **The matcher test, from TC-339.** It checks that each denied tool reaches
  the guard before its call.
- **"Every twentieth."** The test read the cadence from the guard's own
  constant, so any cadence passed. It now writes the count out.

Each clause and its drivers, all in `tests/test_blackout_window.py`:

| TC-665 clause | Driven by |
|---|---|
| only the declared main-session forms are denied | `test_the_hooks_deny_each_launch_form_with_the_guard_off`, `test_the_hooks_allow_everything_else` |
| never a subagent's call, guard off or on | `test_a_subagents_call_is_never_denied` (strengthened) |
| guard on: the holder's launch denied, its start told | `test_with_the_guard_on_the_hooks_still_deny_and_tell_the_close_down` (new) |
| the reason names the end in UTC; an unreadable line's says it cannot be read | the denial test, `test_an_unreadable_command_line_is_denied_inside_the_window`, the guard-on test |
| quote-aware words, PowerShell assignments, bodies and quoted values as data | `test_a_quoted_launch_form_is_denied`, `test_a_quoted_operator_is_not_a_command_boundary`, `test_the_one_reading_keeps_quoted_text_in_its_word` |
| unreadable input denied, each cause in each shell that has it | `test_an_unreadable_command_line_is_denied_inside_the_window` |
| each denied tool reaches the guard before its call | `test_every_denied_launch_reaches_the_pre_tool_use_matcher` |
| the close-down at every session start, then the first and every twentieth monitored event, and its content | `test_session_start_and_the_monitored_events_tell_the_close_down`, `test_a_tool_outside_the_matcher_hears_the_close_down_after_the_call` |
| counted per session and per window | `test_the_close_down_count_is_kept_per_session_and_per_window` |
| model-CLI names from the route registry, a disabled route's included | `test_the_cli_names_come_from_the_route_registry`, `test_a_json_array_template_names_its_cli`, `test_a_disabled_routes_cli_is_still_denied_inside_the_window` |
| the window check: nonzero inside, zero after | `test_the_window_check_subcommand_exits_nonzero_inside` |

**3. TC-339 (Done-when 3).** It is narrowed to the claim refusal on both
routes with the guard off. Its method now reads "Exercise claims inside an
armed blackout window with the context guard off, through the claim refusal
and through the dispatcher's claim holding the dispatch lock, and the claim
refusal again after the window".

Each clause it keeps is driven by a test it names:

- `test_a_claim_inside_the_window_is_refused_with_the_guard_off`: the
  refusal names the window and its end, and after the window, with the
  guard off, the claim is admitted.
- `test_the_dispatchers_claim_is_refused_inside_the_window`: the claim is
  refused, and the context guard's claim refusal is never consulted.

Its other 13 tests are TC-665's: 12 already carried TC-665, and the matcher
test is new to it. The narrowed row was checked against LLR-300, SR-229 and
SR-237 (rule 3). LLR-300 says: "The blackout-window refusal runs before the
dial on every claim route, including the dispatcher, naming the window's
end in UTC; the dispatcher remains exempt only from the context guard.
Outside a window, with the guard off, the claim refusal admits ...".
`level` and `tier` are unchanged.

**TC-339's `verifies`, by the coordinator's ruling.** The narrowed row no
longer exercised IF-274 or IF-275, the hook's input and answer, so naming
them over-claimed (rule 3). The build first left the cell alone, since it is
an accepted row's routed cell, and asked. The coordinator ruled on
2026-11-29 to drop both. The link change goes to the same sitting as the
text, as TC-317's SR-237 link did. `verifies` is now `SR-229, LLR-300,
IF-271, SR-237`.

- **IF-271 is kept.** Its contract is the claim refusal's answer:
  - the refusal text naming the reason, or nothing when the claim may
    proceed;
  - inside the window, asked before the dial and naming the window's end;
  - outside it with the guard off, nothing;
  - the dispatcher's claim asks the window alone.

  TC-339's two tests drive that answer. The first calls the claim refusal:
  inside the window it names the window and its end, and after the window,
  with the guard off, it answers nothing. The second shows the dispatcher's
  claim refused without the context guard's claim refusal being consulted.
- **Coverage does not move.** IF-274 and IF-275 stay reached through
  LLR-300's constrains cell, and the coverage line still reads 237 through a
  constraining design row and 2 through a naming test case.

**4. The checks and the acts owed (Done-when 4).**

- `trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=141 LLR=378
  TC=455 orphans=0 integrity=0 ... drafts=2 ... interfaces=239
  interface-findings=0 ...`. The coverage line is unchanged:
  `interface coverage: 239 interface(s): 237 through a constraining design
  row, 0 through a constraining requirement, 2 through a naming test case,
  0 by observation alone, 0 unreached`.

  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="eb2c0469d's tree" -->

  The same line came back after the ruling's `verifies` change, with exit 0
  and no repeated-name finding.

  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="the ruling's tree (b40de40d2 plus TC-339's verifies), 2026-11-29" -->
- `check_trajectory.py --root . --strict`: exit 0, `check_trajectory: clean
  (1089 work item(s), 963 done (88%), 37 cancelled, graph acyclic).`

  <!-- fig: cmd="python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="eb2c0469d's tree" -->

  After the close-out and the ruling: exit 0, `check_trajectory: clean
  (1089 work item(s), 964 done (89%), 37 cancelled, graph acyclic).`

  <!-- fig: cmd="python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="the ruling's tree (b40de40d2 plus TC-339's verifies), 2026-11-29" -->

The acts owed, for automated adjudication:

| Row | Change | Act owed |
|---|---|---|
| LLR-564 (`Drafted`) | `detail`: the window check's zero exit outside a window, and the denial reason's end in UTC | first acceptance |
| TC-665 (`Drafted`) | `method`, `expected`; `evidence` regenerated | first acceptance |
| TC-339 (`Accepted`) | `method`, `expected` (MEANING: narrowed to the claim refusal); `evidence` regenerated (2 tests, was 15); routed `verifies` drops IF-274 and IF-275 (the coordinator's ruling) | re-acceptance of the text amendment, and the link |

TC-339's `verifies` is the only routed cell that moved.

**Red first.** No shipped code changed, so each new assertion pins a
behaviour the code already has. Each was shown green, then red against a
one-line breakage of the code it pins. The breakage was a byte-exact
replace; the nodes were run; the file was then restored byte for byte, with
`git diff` clean (`D:/rt1092/breakage.py`).

| Assertion (`test_blackout_window.py`) | Breakage | Failing line |
|---|---|---|
| the denial test's end, now `until 2026-07-13 19:00 UTC` | the denial template's `until {end} UTC` removed | `AssertionError: assert 'until 2026-07-13 19:00 UTC' in 'BLACKOUT WINDOW: a new subagent is refused (the declared window 12:00-19:00 UTC). ...'` (all 14 forms). The old `"19:00 UTC"` still matched the declared window here |
| the unreadable test's end | the same | `assert ["echo 'unbal...de -p x', ...] == []` |
| the guard-on test's end | the same | `assert (True and 'until 2026-07-13 19:00 UTC' in 'BLACKOUT WINDOW: the model CLI claude is refused (the declared window 12:00-19:00 UTC). ...')` |
| a subagent's call of every form, at both dials | the subagent exemption kept only for the shell tools | `AssertionError: 0` / `assert [{'hook_event...essage', ...}] == []`. The old single-command assertion passed under it |
| the cadence written out | `REMINDER_EVERY = 19` | `assert [0, 19, 38] == [0, 20, 40]` |
| the guard-on test | the window handled only with the guard off | `assert (False)` |
| the bare unclosed substitution, in each shell | the unclosed `$(` read to the end instead of refused | `+     'echo $(claude -p x',` `+     'Write-Output $(claude -p x',`. The old quoted case passed under it |
| PowerShell's unclosed double quote | the unclosed `"` read to the end | `+     'echo "unbalanced; claude -p x',` `+     'Write-Output "unbalanced; claude -p x',` |
| PowerShell's double-quoted here-string | the unclosed here-string read to the end | `assert ["git commit -m @'\nno end; claude -p x", 'git commit -m @"\nno end; claude -p x'] == []` |

**The tests run** (builder rule 5).

- The three named modules, which hold every test tagged TC-665 or TC-339:
  `tests/test_blackout_window.py`, `tests/test_coordinator_guard.py` and
  `tests/test_coordinator_guard_e2e.py`. With them, the ratchets, layers and
  dogfood sync (`tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`,
  `tests/test_dogfood_sync.py`) and the evidence checks
  (`tests/test_evidence_join.py`, `tests/test_llr_trace_cells.py`), run
  together with `-n 6`: `336 passed, 1 skipped, 16 warnings in 68.82s
  (0:01:08)` on the close-out tree. The build tree, before a one-line
  reformat of the new test's signature, gave `336 passed, 1 skipped, 16
  warnings in 78.33s (0:01:18)`.

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1092/bt-mods <the nine modules above>" rev="the close-out tree, 2026-11-29; the build tree before eb2c0469d's reformat" -->
- No shipped module changed, so no importer runs are owed.
- `run_menu.py smoke` on the close-out tree: exit 0, the smoke tier
  `4082 passed, 3 skipped, 16 warnings in 144.08s (0:02:24)` (4,085
  collected). CPU 714.2 s is over `cpu-seconds = 540` and wall 144.8 s is
  under 600; both are reported only, on a box shared with sibling builds.

  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="the close-out tree, 2026-11-29" -->
- **Smoke tier membership:** 4,085 tests collected against
  `max-tests = 4235`. This branch adds one test, the guard-on test. No
  re-stamp.

  <!-- fig: cmd="python -m pytest -q -m smoke --collect-only" rev="eb2c0469d's tree (4085)" -->
- **After the ruling's `verifies` change**, run together with `-n 6`:
  - the routed-link readers `tests/test_routed_link_owed.py` and
    `tests/test_amendment_brief_links.py`;
  - the link-rule checks `tests/test_parent_first.py`,
    `tests/test_constrains.py` and `tests/test_trace_interfaces.py`;
  - the modules that read the live tree's `verifies`:
    `tests/test_trace_briefs.py`, `tests/test_spine_rules.py`,
    `tests/test_traj_panels.py`, `tests/test_traj_views.py`,
    `tests/test_trajectory_staged.py`, `tests/test_migrate_carrier.py`,
    `tests/test_derive_stage.py`, `tests/test_evidence_join.py` and
    `tests/test_llr_trace_cells.py`;
  - TC-339's module, `tests/test_blackout_window.py`;
  - the layers, ratchets and dogfood sync.

  Result: `649 passed, 1 skipped, 16 warnings in 248.49s (0:04:08)`.

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1092/bt-links <the nineteen modules above>" rev="the ruling's tree (b40de40d2 plus TC-339's verifies), 2026-11-29" -->

  `run_menu.py smoke` on that tree: exit 0, the smoke tier `4082 passed, 3
  skipped, 16 warnings in 140.33s (0:02:20)`. CPU 699.0 s is over 540 and
  wall 140.9 s is under 600, both reported only.

  <!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="the ruling's tree (b40de40d2 plus TC-339's verifies), 2026-11-29" -->

**Byte deltas on budgeted files:** none (no budgeted file touched).

**Review round 1** (over `87131a323..f3a741313`): OpenAI Sol
(`gpt-6.1-sol`, low, via `codex exec`) `VERDICT: APPROVE findings=0`;
Gemini Hydrogen (prose) `VERDICT: APPROVE findings=0`.

## Context

Filed on trunk on 2026-11-29 by the queue drill's coordinator, from the
fourteenth sitting's RETURN of LLR-564 and TC-665 (WI-1091; its verdict is
the specref, and its `## Dispositions` draft is carried here; the sitting
ran on trunk, so the coordinator files its follow-up rather than leaving a
draft block for intake).

LLR-564 (`Drafted`, WI-1088) is the blackout pause carved out of LLR-300:
during an armed blackout window, at any context-guard dial, the main
session's model launches are denied with a reason, a subagent's call never
is, shell lines are read quote-aware, the window check exits nonzero
inside a window, and the close-down instruction is injected at every
session start and every twentieth monitored event per session per window.
TC-665 (`Drafted`) is its test case. The sitting returned both:

- **LLR-564's window check is half-closed.** It states only that the check
  exits nonzero inside an armed window, so an implementation that always
  exits nonzero satisfies the text. The code exits 0 outside a window, and
  the existing window-check test already asserts both exits.
- **TC-665 under-verifies and over-reaches.** Its method and expected do
  not assert LLR-564's denial reasons (naming the window's end, and for an
  unreadable line that the line cannot be read), do not drive a subagent's
  call, and check the window check only inside a window; and they carry
  claim-refusal and drain-latch-replacement clauses that belong to LLR-300.
- **TC-339 duplicates the moved obligations.** TC-339 (`Accepted`) still
  states the blackout hook denials, the quote-aware reading and the
  close-down cadence beside LLR-300 and SR-237, with evidence overlapping
  TC-665's, although those obligations now live in LLR-564.

**Choices settled at filing.**
1. LLR-564's text gains the window check's exit outside a window (zero)
   beside the nonzero exit inside one. The window-end timezone is stated
   only if the code enforces one rule for it; otherwise the text stays
   silent on it. No code change is expected.
2. TC-665's method and expected assert the denial reasons (the window's
   end; an unreadable line's cause), drive a subagent's call and assert it
   is never denied, and assert the window check's exit on both sides of a
   window. Its claim-refusal and drain-latch-replacement clauses, and their
   tags, leave it (LLR-300's test cases already state them; if one does
   not, it moves to the LLR-300 case that should).
3. TC-339 is narrowed to what LLR-300 and SR-237 state about claims during
   a blackout (the claim refusal on both routes, with the guard off); its
   hook-denial, shell-reading and close-down clauses and their evidence
   move to TC-665. TC-339 is `Accepted`, so its narrowing is a text
   amendment owed to the next sitting; it keeps every clause still driven
   by a test it names.
4. Each test TC-665 then names drives a clause it states, and each clause
   it states is driven by one of them, red first against a one-line
   breakage for any assertion new to a test.

`planmode` is `none`: the change is two test cases' text, one design row's
text and test tags, over behaviour the code already has.

Critiqued 2026-11-29 (Sol and Hydrogen, both APPROVE with no finding;
`docs/reviews/2026-11-29-scope-critiques/WI-1092.md`).

## Done-when

- [x] LLR-564 states the window check's exit inside and outside an armed
      window; LLR-564 states nothing SR-237 does not, and names no code.
- [x] TC-665 asserts LLR-564's denial reasons, a subagent's call never
      denied, and the window check's exit on both sides of a window, and
      carries no clause LLR-300 owns; every clause is driven by a test it
      names, each new assertion shown red against a one-line breakage.
- [x] TC-339 states only what LLR-300 and SR-237 state about claims during
      a blackout, every remaining clause driven by a test it names; the
      moved clauses and evidence are TC-665's.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists the acts owed: LLR-564 and TC-665 for a first
      acceptance, TC-339's amendment.
