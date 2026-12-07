---
name: session-protocol
description: Use when running a work-item (WI) or thread session in this template repo — how to read the plan, execute only the scoped work, pass the gates, write the session/WI log, and commit in this repo's style.
stacks: [any]
domains: [any]
phases: [dev, gate, release]
tags: [session, improvement-plan, workflow, commit-style, wi]
scope: this-repo
---

# Session protocol (this template repo)

How a WI/thread session runs here. The live homes: **`docs/status.md`** (what's
next), **`docs/work/`** (the WI registry — one spec file per item, status = its
directory), and
**`docs/log.md`** (the session/gate record). This skill is the fast path; the
process masters (`PROCESS.md` / `PROCESS_OPTIONS.md`) win when they disagree. The
kit's design history — the old thread specs and the WI-1.x log — is archived at
`docs/archive/IMPROVEMENT_PLAN.md` (context, not a working surface).

## 1. Read before doing

- Read `CLAUDE.md` (governs editing the kit) and `AGENTS.md` (the pointer stub).
- Read `docs/status.md` (the working surface — what's next) and the scoped WI's
  spec file under `docs/work/` (its directory is its status). The
  spec-of-record for a WI is what its `specref` points at (an SR and/or a plan doc); older landed work is in the
  archived plan. **Do only the scoped work** — no unrelated edits.
- If a stub is being revived, find and link its earlier backlogged form (search
  `docs/archive/scratch.md` + the stub threads) so the resolution is traceable.
- **Check `git status` first.** Residue in the working tree is from an
  interrupted session; reconcile it against the open WI's spec / Done-when
  *before* new work — verify-and-commit what is complete, discard what is not
  part of the scope, and record which in the log. (The unattended loop surfaces
  this into the session prompt; the judgment is yours — it never auto-stashes.)
- **Treat a declared-policy change as a status-staleness event.** In the same
  sitting, grep `docs/status.md` for pause/stop/acceptance
  language predicated on the old `gate_policy`, `push`, `review_rounds`, or
  `guardrails` value; point to `docs/process.toml` instead of paraphrasing it.

## 2. Respect the constraints

- **Byte budgets** on `AGENTS.template.md` (10,000) and `PROCESS.md` — see the
  `byte-budget-guard` skill. Push expansion to `PROCESS_OPTIONS.md` /
  `ADOPTING.md` / `EXAMPLE.md`.
- **Stdlib-only, cross-platform** kit scripts (Python 3.11+, Windows + POSIX).
- **Single source of truth:** state a fact once and link to it; don't paraphrase
  a rule into five files.

### Standing rules

Relocated here from `docs/status.md` (WI-477): they are durable doctrine, and
the working surface is forward-only — what must happen **next**, not what is
always true.

- **An id named in `docs/status.md`'s hand-authored prose CANNOT BE CLAIMED.**
  `integrate._status_prose_refusal` refuses it at claim time; generated blocks
  are exempt. Point at `docs/work/queued/` and let the generated frontier name
  ids.
- **Never revert a real fix, or sanction a check, to make a step pass.** Editing a
  declared list — a coverage floor, an orphan glob, a ratchet baseline — to
  clear a finding IS accepting what it measures. If a ratchet fires on
  legitimate work, re-stamp it deliberately and record the reason.
- **Signed claims + one-machine humility.** The recurring review-era defect was
  signed CLAIMS that pass every test (PROCESS_OPTIONS.md, "Signed
  measurements"), and **one machine is one data point** for any OS-behaviour or
  timing claim — state the condition, never the universal.
- **Measure on a tree whose line endings match the index.** Before trusting any
  byte count or hash, run `git ls-files --eol | grep 'w/crlf'` — only
  `*.ps1`/`*.cmd`/`*.bat` should appear.
- **Claiming runs through the integrator** (`integrate.py claim`); merges are
  its serial fail-closed queue, and a pause is a tracked `docs/work/pause`.
- **The coordinator's procedure has one home, the `coordinator-cycle` skill**
  (adjudication, rendered review briefs, the rework coverage gate, disputes).
- **A stopped lane CLOSES; it is never held by renaming its ref (OI-70).** The
  only sanctioned stop, save a planned operator-held step (process.md §5, "Open items"), is
  the partial close (§4): the spec moves to the terminal
  `docs/archive/work/partial/` with a handback report an adjudicator then judges
  (queue a successor, or mint an open item). Parking a lane by renaming its
  branch ref away from its `docs/work/active/<branch>/` claim is BANNED — a lane
  must close or it gets lost, as the wi508 hold nearly was — and
  `check_trajectory` reports any active claim with no matching branch ref.

## 3. End with the checks passing (gates)

Two sets of required checks, each named for the claim it supports. Run the one
the moment owes and paste the real output — never a pass you didn't produce:

```
run.cmd iterate                                          # Windows launcher
python project-trajectory/scripts/run_menu.py iterate    # from a shell
```

- **iterate**, before **each** commit (`[required-checks] commit = "iterate"`,
  the commit checks; `record-checks` runs the same suite on a lane): the strict
  lints of `docs/stack.ini` `[iterate] lints`, beside the tests this change
  names and the fixed-size canary set (`tests/canary.txt`, capped by
  `[iterate] canary_max`; a new entry past the cap replaces one, and an absent,
  empty, over-cap, duplicated or dangling list refuses). A change of records
  alone runs the lints and no test. A change the selection cannot map widens
  to the smoke tier and the canary set and says why; an unmapped file prints
  as information, not a failure. A pass says the change works, nothing more:
  the strict lints never run in the commit hook (review-churn ruling 6,
  2026-10-11), so they run here.
- **landing**, once per work item, on the staged landing tree before the
  landing commit (`[required-checks] landing`):
  `python project-trajectory/scripts/landing_checks.py --work-item WI-NNN
  --tip <lane>` runs the unfiltered suite (`[check-suites] landing`) and
  writes an untracked landing record bound to that exact tree;
  `landing_checks.py --verify` checks it right before the commit, which
  carries the `Landing-Checks:` line it prints. A red landing test outside
  the whole change's selection and the canary set is recorded as an escape
  (`landing_checks.py --escapes` lists them) before the refusal.

`run.cmd smoke` (`[run] smoke`) is the whole in-process tier with its lints,
the iterate checks' widening fallback; tiering is opt-out (`tests/conftest.py`
`SLOW_MODULES`), its membership is ratcheted by `tests/test_smoke_budget.py`
against `max-tests`, and `run.cmd audit` judges its seconds by hand and at
phase close, a breach filed as a re-tier row, never charged to a lane. Do not
run the unfiltered suite inside a build round: the landing runs it. The
full `check.py --gate <gate>` is the **gate checks** (unfiltered suite + coverage):
it belongs to gate advancement, phase close, and CI, not to each
mid-phase slice; `--jobs 0` runs its independent steps concurrently. A per-WI
slice inside a phase ends at the commit checks (PROCESS_OPTIONS.md, "Phase
cadence"). New behavior needs new tests
(`tests/`); update `test_bootstrap.py` file lists and `README.md` kit-contents /
`bootstrap.py` `MAPPING` when the scaffold surface changes.

**A session's scratch has one dated root** (WI-840). Every review and
full-suite run passes `--basetemp`, and every reproduction file goes, under
`review-tmp/<date>-<session>/` (`review-tmp` beside the lane worktrees is the
one scratch root the review sandbox may write). Reuse one name per kind of run
across rounds, never a fresh name per round: pytest empties a literal
`--basetemp` only when that name runs again. Delete the dated root once the
session's results are recorded.

## 4. Record the work

- Close the WI by MOVING its spec file to the terminal directory its outcome
  names, under the archive (WI-504, OI-55 ruled (a)) —
  `docs/archive/work/complete/` when it shipped, `docs/archive/work/cancelled/`
  when it never will, `docs/archive/work/partial/` when you could not finish
  (that one is TERMINAL too, and it owes an immutable per-close report under
  `docs/handbacks/`: the report IS the close event, and the disposition row an
  adjudicator gets keys on its path) — and filling
  its `## Deliverable` body (status is the directory, never a field — and a
  `partial/` close leaves the Deliverable EMPTY, because the report carries the
  record and the spec's definition is deliberately byte-identical), and
  record a session entry for `docs/log.md`: one-line summary, deliverables,
  **deviations from spec**, **byte deltas on budgeted files**, and the
  `pytest -q` totals (match the style already there). A **driven figure** in
  the fragment/Deliverable — a total, a census count, a timing — follows the
  declared-figure convention (process-options.md "Signed measurements",
  WI-392): its line carries the producing command + revision (or its
  derivation) under the `fig:` marker, held to presence by
  `check_figures.py`. **Where it goes:** on
  the serial trunk lane, append to `docs/log.md` directly; on a work branch,
  write it as a fragment `docs/log.d/<WI-id>-<slug>.md` (starting with its
  `## <YYYY-MM-DD> — <title>` heading; links authored relative to
  `docs/log.d/`) — `trunk_step.py` compiles fragments into the log in merge
  order and deletes them. Never hand-edit `docs/log.md` on a work branch. A
  session that ends owing the operator a decision **declares it** in the fragment —
  `Deferred open items: OI-45` (or `… none — <why>`), checked at the commit checks
  by `gen_open_items.py --check` (process.md §5, OI-41 ARM 2).
- **A delegated decisions record is the operator's to rule.** Write each entry
  of `docs/decisions/<run>.toml` with `review` empty and no `operator` key. The
  operator sets `operator = "confirmed"` or `"overruled"`; an overrule's commit
  states the new direction in `review` and files or amends a queued or active
  work item citing `docs/decisions/<run>.toml#D-NNN`, or the ruling-sync step
  and the merge slot refuse it (process-options.md, "Delegated decisions
  record").
- **Section order inside the spec file is load-bearing.**
  `check_trajectory.parse_spec_deliverable` clips the body at `## Context`, so
  a `## Deliverable` placed *after* Context parses as EMPTY and the close fails
  (R-A hard error). `## Deliverable` before `## Context`, always.
- **Order the close against the verdict round.** Under `review_rounds >= 1` the
  merge queue wants a verdict that NAMES the branch's current **non-record**
  tree (`docs/reviews/` + `docs/log.d/` + `docs/iteration/` are excluded;
  `docs/work/` is not), so any commit after it that CHANGES that tree buys
  another round — and one that does not, cannot.
  Close **first** — Deliverable filled, spec moved to its terminal folder, any
  accepting Status-change commit — and take the final verdict round **last**;
  never hand-merge trunk, since only the station's `refresh` commit is peeled.
  A correction the verdict itself demanded still costs a round: that is the gate
  working, not a defect (process-options.md, "The LLM-gate verdict protocol").
  **Do not hand-compile `docs/reviews/WI-<n>-REVIEW-A.md`.** Nothing in the kit
  writes it and the gate no longer asks for it: the round files a logged
  reviewer session produced ARE the record, and the readable per-scope summary
  is generated (`gen_verdict_rollup.py`). The legacy file never clears the
  gate: only a fresh full-lane round from the lane's claim base does, and a
  narrow round's verdict steers iteration only (WI-884).
- Update `docs/status.md` to point at what's next; don't leave a stale "next".
- **Coordinator close-out (the context guard, `[coordinator]` in
  `docs/process.toml`).** When the guard says drain mode is latched, the
  close-out is the same every time: (1) start no new claims or lanes (the
  claim refuses anyway); (2) bring every in-flight row to a safe point:
  land it, close it, or leave it committed on its lane and recorded in the
  handoff; (3) write `docs/status.md`, a handoff whose `## Session prompt`
  heading is followed by one fenced block the next session starts from, and a
  log fragment; (4) request the relaunch,
  `python project-trajectory/scripts/coordinator_guard.py request-relaunch --handoff <path>`,
  then end the session: the relaunch runs at its exit, never at `/clear` or
  `/resume`. Every other coordinator close-out, latched or not, that requests
  no relaunch ends instead by handing the lease back as its last act after the
  handoff, `coordinator_guard.py handback --handoff <path>`, so the next
  session's `take` succeeds, except the blackout close-down below.
- **The blackout close-down (`[policies] blackout`, at any guard dial).** Inside
  an armed window the hooks say so: claims refuse, and a new subagent, a
  resumed one and a model CLI are denied; a wrap-up adjudication of an active
  claim still runs through the session service. (1) Bring each open lane to its
  pause point, the last finished step whose evidence is committed; a lane
  whose next step is a review, rework or any launch the window refuses stops
  there, and the review cycle is not completed to reach a pause; a lane stays
  `active`, and a stop the operator must act on follows process.md §5, "Open items".
  (2) Write the
  handoff naming each lane and its next obligation. (3) End the session: no
  relaunch is requested inside the window (a pending one is cancelled at the
  exit), and the lease is kept, not handed back. To resume after the window,
  the operator reopens the same session (a context-threshold latch still set
  needs the operator's recorded `clear` too) or releases the lease and takes it
  in a fresh one. The handoff also classifies each compaction the
  lease recorded (`coordinator_guard.py status`) as a **missed threshold**
  (auto-compaction before the latch), a **manual** compaction, or a
  compaction **during the drain**. A coordinator session takes the lease with `coordinator_guard.py
  take`; a crashed holder's lease is freed only by the operator's recorded
  `release --reason`, and a latch only by the operator's recorded `clear`, the
  holder's hand-back or the relaunched successor's take.
- WI ordering is derived from the registry by `schedule.py` (the DAG +
  `Priority` + gate class), not a hand-curated `docs/next-wi` — that pointer
  is retired (WI-180; process-options.md "Unattended operation"). When
  filing or triaging a WI, set `BuildTier` deliberately: `quick` for mechanical,
  off-spine work; `medium` by default; `strong` only for design-shaping or
  spine-touching changes — the worker session reads it from the WI row. Do
  not silently downgrade a declared route mid-loop.

## 5. Commit in this repo's style

- **Logical commits** — one per deliverable/thread, then a body explaining the
  *why* and any deviation (see recent `git log`). **Two subject forms, and the
  session type picks which** — enforced by nothing, stated here once so the
  `git log` stops looking like two conventions fighting:
  - `WI-<n>: <imperative subject>` — a session executing ONE work item. The id
    is the subject's first token so the log greps by id.
  - `<category>: <imperative subject>` — everything with no single WI to name:
    a sitting, a sweep, a merge, a review round, a triage
    (`sitting:`, `docs:`, `spine:`, `review:`, `tests:`, `open-items:`).
    Prefer a category that already appears in `git log`; the set is open.
- **Attribution footers are fine here** — add `Co-Authored-By:` as usual (this
  repo is not anonymous). Omit them only in a privacy-restricted / anonymous repo,
  where a tool trailer is itself a leak (process-options.md "Commit identity &
  privacy").
- **Do not push** unless explicitly asked; branch is whatever the plan header's
  **Branch:** line names.
