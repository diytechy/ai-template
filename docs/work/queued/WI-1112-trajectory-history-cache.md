+++
id = "WI-1112"
title = "The trajectory check stops re-walking all history on every run, and scans the architecture once (test-tiers B2)"
workstream = "process"
sr_refs = ["SR-210"]
needs = []
specref = "docs/plans/2026-11-11-test-tiers/HANDOFF.md"
buildtier = "medium"
safety_class = "gate"
priority = 10
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator at the
operator's direction ("file it now, it sounds like that might be a very high
priority item, reading whole commit history is substantial"), as the next
work item after WI-1104, ahead of WI-1111. It is B2 of the test-tiers review
(`docs/plans/2026-11-11-test-tiers/HANDOFF.md` §6; README §7), never filed
until now.

**The cost.** The trajectory check (`project-trajectory/scripts/check_trajectory.py`,
CMP-006) runs twice on every commit: as the commit hook's `trajectory` step,
and again in the commit checks (`run_menu.py smoke`, and the iterate checks'
lints, WI-1111). The hook's step read 64.0 to 65.2 s on each of today's five
trunk and branch commits (2026-12-06, the box loaded by a builder), the
longest step of the hook's 29 by more than double. The review's profile of a
159 s `--strict` run (README §7) found:

| Share | What |
|---:|---|
| 56% | the held-status walk: every loop commit in history, about five git calls and two registry parses each |
| 14% | the architecture inventory: the same scan of every module, run several times |
| 10% | the test-tag findings: every test file parsed |

With the walk stubbed and the inventory computed once, the same run took
12.9 s.

**Why the walk can be cached.** LLR-249 (accepted, under SR-210, verified by
TC-243) says the trajectory check visits every non-merge commit the history
reaches, once each, judges each loop commit's status moves "against the dial
in that commit's own policy file", and reports each hit as an advisory that
leaves the exit code unchanged. A commit's answer depends only on that
commit and its first parent, which never change, and on the judging code. So
it can be computed once per commit and per version of the judging code, and
read back after that. The walk still grows with every loop commit; the
cached walk only reads the new ones.

**Why the inventory can be shared.** The architecture inventory
(`arch_inputs.arch_inventory`) is a pure function of the working tree within
one run, and its callers (the component, interface and seam findings, and
others `git grep` finds) each call it again.

**Shipped.** Both are kit scripts in CMP-006; an adopter's checks run the
same code, so the change reaches every adopter through re-sync.

## Scope answers

- **S1.** One deliverable: the trajectory check's run time, by two
  behaviour-preserving changes judged by one before-and-after measurement:
  (a) the held-status walk's per-commit answer is kept and reused; (b) the
  architecture inventory is computed once per run. They land together.
- **S2.** No authority moves. Every finding, advisory and exit code is the
  same before and after, on every input; the held-status advisory stays an
  advisory.
- **S3.** The shipped trajectory check and the modules it calls, in this
  repository and for every adopter. Coverage: identical output on every
  history, cold or warm, with the kept answers present, absent, unreadable,
  corrupt, or written by another version of the judging code (`## Trust`).
  **The operator's choice, before the build** (README §7 named the
  cache's home "the owner's call"): (i) keep the per-commit answers in an
  untracked file under the git directory (shared by worktrees), keyed by
  commit id and the judging code's digest; or (ii) move the held-status
  report out of the per-commit check into the run menu's audit. The plan
  recommends one with its reason; (ii) changes what LLR-249 states, so it
  is an amendment owed to a sitting.
- **S4.** `planmode = "single"`: the key, the invalidation rule and the
  sharing of the inventory are design; identity of output must be shown
  over the input space.
- **S5.** **The architectural delta:** under (i), one new piece of local,
  untracked state (the kept answers) owned by the trajectory check, in
  CMP-006, read and written by it alone; no interface, no tracked file, no
  new component. Under (ii), no new state; the report moves to the audit
  route. The inventory change adds no state beyond one run's memory. If
  LLR-249's text no longer states the behaviour (it says the check "visits
  every ... commit ... once each"), the plan writes its amendment, and any
  new design row and case it needs, from the ranges below; TC-243 follows.
- **S6.** Nothing waits on it; WI-1111's iterate checks run this lint, so
  they benefit.

## Trust

The held-status advisory never changes the exit code (LLR-249), so the kept
answers carry no authority over a commit; they must still never hide a
finding.

- **Producer.** Only the trajectory check writes the kept answers, after it
  has judged a commit, keyed by the commit id and the digest of the code
  that judged it.
- **A failed or missing write, and every input state.** Absent, unreadable,
  corrupt or partly written answers, an entry for another digest, or a
  failed write: the check judges that commit afresh, exactly as it does
  today, and reports the same advisories. A write failure never fails the
  check or changes its output. A kept answer is used only for the exact
  commit id and digest that produced it.
- **Consumers.** The trajectory check alone (the hook's step, the commit
  checks, the strict lint run); the plan names each call site by path.
- **Bound.** A hand-edited cache file is outside the promise; the file is
  never tracked and never shipped.

## Ids

Only if the plan proves it needs them: LLR 608 to 610, TC 724 to 726. No SR,
IF or WI id.

## Done-when

- [ ] Measured before, on a quiet box: `check_trajectory.py --strict`
      three times and the hook's `trajectory` step once, with a profile of
      one run naming the top costs, quoted in the plan.
- [ ] The operator's choice of S3 is applied. Under (i): a second run over
      an unchanged history reads every kept answer and judges no commit
      afresh; a new loop commit is judged once and kept.
- [ ] The architecture inventory is computed once per trajectory-check run,
      every consumer reading the same result.
- [ ] Identical output, shown: the full output of `check_trajectory.py
      --strict` on this repository before and after is byte-identical
      (advisories, findings, exit code), with a cold and a warm cache, and
      each input state of `## Trust` (absent, unreadable, corrupt, another
      digest, a failed write) is driven by a test that fails on the code
      before it or by a one-line breakage.
- [ ] Measured after, on the same quiet box: three `--strict` runs and the
      hook step, cold and warm, quoted beside the before figures in the
      Deliverable.
- [ ] LLR-249 and TC-243 amended if their text no longer states the
      behaviour (owed to a sitting); a RESYNC entry says what an adopter's
      checkout gains (the untracked cache's location, and that it may be
      deleted at any time). `test_dogfood_sync`, `test_import_layers`,
      `test_module_size_ratchet` (the trajectory check is in the exact
      line-count ratchet), `test_complexity_ratchet` and every module that
      imports a changed module pass.
