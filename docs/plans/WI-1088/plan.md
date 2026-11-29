# WI-1088 plan, revision 3: IF-075, IF-271, IF-274 and IF-275 each gain a constraining design row

Written in the worktree `D:/ai-template-wt-wi1088`, branch `maint/wi-1088`,
cut from `refactor_again` at `5c89676de`. `planmode = "single"`: revision 1
(`54a0bc559`) was the plan alone, written before any build. The coordinator
answered it, and revision 2 records that answer and narrows the plan to it
before the build starts. Revision 3 records the coordinator's ruling on a
blocker the build met in cluster 2.

## Revision 3: LLR-564's test case (the coordinator's ruling, 2026-11-29)

**The blocker.** §2.6 had TC-317 and TC-339 gain LLR-564. Both are
`Accepted`, and an accepted test case may not verify a row that is not (the
parent-first rule), so the strict check refused the link:
`parent-first: TC-317 (Accepted) is accepted under LLR-564 (Drafted), which
is not`, the same for TC-339, and a third finding that TC-317 cited LLR-564
without its parent SR-237.

**The ruling.** Where it differs, it replaces §2.5, §2.6, §5 and §6:

- **TC-665, a new `Drafted` case,** verifies SR-237 and LLR-564. It is in
  the smoke tier, and carries §2.6's TC-339 method and expected text, with
  two additions: the close-down's wrap-up adjudication (N43) and a disabled
  route. The blackout tests drive it: the claim, hook,
  shell-reading, close-down and window-check tests, the guard-on test and
  N37. "TC-664 only" was the plan's count, not a limit, and TC-665 is inside
  the brief's TC range.
- **TC-317 gains SR-237, not LLR-564.** This is a routed link change, so an
  act is owed. TC-317's expected text states the armed blackout's hook
  denials at any dial. Once those leave LLR-300, no row it verified would
  state them, so without SR-237 the case would over-claim (rule 3). No other
  part of TC-317 changes.
- **TC-339 is untouched.** It already verifies SR-237, so its hook-denial
  clauses have a row, and none of its accepted cells moves.
- **LLR-564 keeps "every row's, enabled or not".** The code reads the
  model-CLI names from every route row and never reads the enable-list, so
  the clause is enforced. A new test drives it: a disabled route's CLI is
  still denied inside the window (TC-665).
- **The LLR-564 links on TC-317 and TC-339 that §2.6 wanted** go into "Found,
  not fixed", marked optional. TC-665 already verifies LLR-564, and both
  cases reach the blackout through SR-237, so a later link would be tidiness,
  not coverage.

The ids this branch mints become LLR-564, LLR-565, TC-664 and TC-665.

## Revision 2: the coordinator's rulings

The coordinator answered §8's decisions on 2026-11-29. Each ruling is
recorded here as given, and the sections below follow it.

- **D1: the alternative is taken, so cluster 1 leaves this item.** LLR-270
  for IF-272 and IF-273 moves to its own work item, **WI-1090**. That is
  §1's 81-clause rewrite and its 36 new tests or assertions. The coordinator
  files WI-1090 on trunk with `needs = ["WI-1088"]` and §1 as its starting
  material. This branch does not touch LLR-270, its test cases (TC-266 to
  TC-268, TC-322, TC-329, TC-341, TC-351, TC-364) or the retained-session
  keep's tests. IF-272 and IF-273 stay reached through their naming cases
  until WI-1090 lands. §1 stays in place, marked as moved.
- **D2, D3, D4 and D15** concern LLR-270 alone. They go to WI-1090 with
  cluster 1 and are not ruled here.
- **D5, D6 and D7: confirmed.** LLR-300 is re-cut, and the blackout pause
  moves to a new `Drafted` LLR-564 under SR-237. LLR-300 keeps its id,
  title, parents and the admission fact. Nothing is retired. IF-274's
  parse-failure answer is stated and tested.
- **D8: confirmed.** IF-075's row is a new `Drafted` LLR-565 stating both
  calls, and LLR-271 is not linked. The spec left the row to the plan, and
  touching LLR-271 would re-open the SR-178 clash. LLR-271's undriven clauses
  go in "Found, not fixed" (item 6).
- **D9 to D14: confirmed as proposed:**
  - LLR-565 sits under SR-146 and SR-203 (D9);
  - it claims neither the operator's page nor the operator's brief (D10);
  - no naming case is stripped (D11);
  - each new test of an existing behaviour is shown red first against a
    one-line breakage, and the failing line is quoted (D12);
  - TC-664's new tests go in a new smoke module,
    `tests/test_acceptance_model.py` (D13);
  - existing drivers are re-tagged rather than test-case texts amended
    (D14).
- **"Found, not fixed" items 1 to 6** go into the Deliverable's "Found, not
  fixed" as written, and the coordinator files them after the merge. Item 5
  (IF-247 and IF-248 on LLR-290) also goes on WI-1090's list.

So this branch builds clusters 2 and 3 only, one commit each, in the spec's
order. The ids it mints are LLR-564, LLR-565 and TC-664 (TC-665 joined them
at revision 3). WI-1090 is the
coordinator's id, minted on trunk; this branch names it in prose only and
never writes it into a registry or the id watermark.

**Read in full:** the spec `docs/work/queued/WI-1088-six-naming-case-ifs.md`
and its scope critique `docs/reviews/2026-11-28-scope-critiques/WI-1088.md`.
From WI-1024: its closed spec, including "The six interfaces reached through
a naming test case alone" and "Found, not fixed"; slice 3 §6 items 3 and 4
(IF-271 to IF-275, LLR-300 and LLR-270); slice 4 §6 item 2 (IF-075: why
LLR-484 cannot state it, LLR-271's assumption call); and slice 4 §7 (the
findings slices kept meeting: over-claims and observables nobody asserted).
From WI-1071's plan: §5 (LLR-300's clause accounting) and D8 (LLR-300 left
whole).

**Rows read:** LLR-270, LLR-300, LLR-301, LLR-322, LLR-423, LLR-140,
LLR-271, LLR-272, LLR-273, LLR-484, LLR-167, LLR-118, LLR-259 and LLR-240;
SR-146, SR-140, SR-178, SR-203, SR-157, SR-227, SR-229, SR-230, SR-237,
SR-238 and SR-239; IF-075 and IF-271 to IF-275; and every test case
verifying LLR-270, LLR-300 or LLR-271, or naming one of the six interfaces.
Those are TC-161, TC-266 to TC-269, TC-315 to TC-317, TC-322, TC-329,
TC-339, TC-341, TC-345, TC-351, TC-364, TC-370, TC-448 and TC-571.

**Code read:** `session_keep.py`: the module contract; the configuration,
coverage, store, lock, marker and lease code; the blackout, pre-launch,
bookkeeping, keep-warm and review code; and the record reader.
`session_service.py`: `KeepWarmer`, the ping's call, and how its log is
recorded. `coordinator_guard.py`: the module contract, the claim refusal,
the hook entry point and each handler, the blackout close-down, the window
check, and `main`. `trace.py`: the IF-075 contract, `reaccept_model`,
`_owes_first`, `sr_chain_drifts`, `_spine_stamps`, the cell grouping and
`assumption_owing_model`. In `adjudicate_brief.py` and `amendment_brief.py`,
the code that reads the model. In `kitlib/spine.py` and `coherence.py`,
interface reach, the coverage routes and the repeat check.

**Measured with scratch drivers outside the repository** (`D:/rt1088`):
`show.py` prints registry rows, and `clauses.py` splits a row into
sentences. Five read-only passes mapped every clause of LLR-270 (three
passes), of the IF-075 model and of LLR-271 to the tests that drive it,
reading each test's assertions; I spot-checked their findings against the
code. The worktree was never patched, and `git status` was clean before
this commit.

## Ids

From the brief's ranges, LLR 564 to 570 and TC 664 to 670, I mint **LLR-564**
(the blackout pause carved out of LLR-300, §2), **LLR-565** (IF-075's
acceptance model, §3) and **TC-664** (LLR-565's test case). After that I run
`trace.py --root . --bump-ids`. No SR, IF, DA, SUR or WI id is minted, and
IF-075's row needs no new SR (§3.2).

## Measured at the base, `5c89676de`

    interface coverage: 239 interface(s): 233 through a constraining design row, 0 through a constraining requirement, 6 through a naming test case, 0 by observation alone, 0 unreached
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="5c89676de" -->

`trace.py --root . --strict` exits 0 with `interfaces=239
interface-findings=0`, and it reports no repeated name. LLR-300 has no
`constrains` cell. LLR-270 constrains nothing, and nor does any requirement
(no SR carries `constrains`).

---

## 1. Cluster 1: LLR-270 for IF-272 and IF-273 (moved to WI-1090)

**Moved to WI-1090 (D1's alternative); kept as that item's starting
material.** Nothing in this section is built on this branch. Its
decisions D2, D3, D4 and D15 are WI-1090's to settle, and its tests (§1.5)
are not counted in §4 to §7.

### 1.1 What the two interfaces carry, and what LLR-270 states today

**IF-272, the primary checkout's output directory.** Its contract
(`session_keep.py`) says the directory is the parent of the git common
directory when that directory is named `.git`, else the root given (git
unavailable, or no repository). It is the one home of that lookup: the
adjudicator store, the coordinator lease and the session spool all live
under it. The lookup takes one git call per root and is remembered for the
life of the process.

- LLR-270 already says: "primary_out_dir resolves the primary checkout's
  out/ directory from the git common directory; ... so it outlives a lane
  worktree."
- It must gain: the fallback to the root itself (I1).
- The lookup caching (once per root, WI-874) is a performance property, not
  in IF-272's contract, so it is not added. Its test stays as it is.

**IF-273, the directory lock.** Its contract: the lock creates the
directory, holds `directory/.lock` (created exclusively; one older than two
minutes is stale and taken over), yields the directory, and raises busy past
the wait. A create refused as access denied is retried as held; any other
refusal is raised at once. Busy names the lock path, plus the access refusal
when the last attempt met one. The coordinator's lease uses the same lock.

- LLR-270 already says: the lock is the shared primitive; it is created
  exclusively and stale after two minutes; the access-denied retry; the busy
  refusal "naming an access refusal when that was the last"; the other
  refusal raised.
- It must gain:
  - the lock creates its directory and deletes its file on release (I3);
  - busy names the lock file (I4);
  - the coordinator's lease is among its users (I5).
- C14, "stale after two minutes", is stated but **driven by no test**
  (§1.4).

### 1.2 The shape: LLR-270 amended in place (D1, D2)

LLR-270 already carries the decision for both interfaces. By the spec's
rule ("an amendment ... where that row already carries the decision"), and
by WI-1024's answer 2, LLR-270 is the row. Three other shapes were
considered:

- **Carving the store location and lock into a new row,** with LLR-270
  pointing at it. This touches LLR-270 anyway, and the whole row still owes
  rule 1's scrub and rule 2's accounting, so it saves nothing and adds a
  row.
- **A new row with LLR-270 left untouched.** This states the lock's rules
  twice, which is the "focused row restating LLR-270's clauses" that answer
  2 barred.
- **Leaving IF-272 and IF-273 on their naming cases.** That is the deferral
  this item exists to end.

**The cost, measured, because it is larger than slice 3's estimate.**
Touching LLR-270 puts the whole row under the three rules:

- **Rule 1:** about 80 code-shaped tokens are scrubbed from an
  11,429-character `detail`.
- **Rule 3:** every enforced clause is kept. That is 81 clauses, C1 to C81,
  numbered in §1.4, plus I1 to I5.
- **Rule 2:** every clause must be driven by a test that one of its test
  cases names (TC-266 to TC-268, TC-322, TC-329, TC-341, TC-351, TC-364).
  The three mapping passes, as counted in §1.4's table, found:
  - 44 of the 81 clauses driven today, six of them once narrowed to the
    code;
  - 36 with a gap that a new test or assertion closes;
  - one (C7) driven only by tests another test case names, closed by
    re-tags (C8, C42 and C67 also need a re-tag, beside a new assertion);
  - seven worded beyond what the code does, narrowed: C10, C19, C33, C37,
    C59, C64 and C70.

Rules 2 and 3 together leave one route for an enforced, untested clause: a
test. So cluster 1 is a full rewrite with 36 new tests or assertions (N1 to
N36) and six re-tags (§1.4, §1.5).

The coordinator may prefer to take cluster 1 out of this item into its own
(D1). The other two clusters do not depend on it, but the spec's order puts
it first.

**LLR-270 stays one row (D2).** Its rationale makes it one obligation:
"retention is one more thing a call does, not a second launch path". Its
CONFIG, STORE, LAUNCH, AFTER, KEEP-WARM and REVIEW parts are the stages of
that one keep. Splitting it would re-cut its eight test cases, which is a
separate item. The risk: a sitting may return it on rule 2's "one
obligation".

### 1.3 LLR-270, amended, in full

`sr_refs` is unchanged (`["SR-227", "SR-238", "SR-239"]`); so are `status`
(`Accepted`), `phase` (`6`) and `test_refs`.

```toml
[design.LLR-270]
title = "The keep operation retains adjudicator and loop reviewer sessions through the session service's ordinary calls, inert at dial 0"
detail = """CONFIGURATION. The keep operation reads the process configuration's adjudicator table: the reset percent, an integer from 0 to 100; the retained brief classes; the keep-warm minutes; and the same-artifact reset. A missing table, or a value outside its type or range, reads as that setting's default. An adjudication is covered only on a named route, with no review scope, for a retained brief class while the reset percent is above 0; a loop review round, in either review phase, only on a named route with a non-empty scope while the reviewer reset percent is above 0. A call that is not covered gets no keep, decided before the runner's version or the store is read: no session id is minted, no resume argument is added, no store is written, and the launch, its arguments and its environment, equals a fresh session's; at a reset percent of 0 no keep-warm is built. For a covered call, planning prepares the selected route's launch (LLR-305) before it takes a keep, so a refused preparation takes no lease and creates no home, and it hands the keep the selected route, the prepared family and the prepared launch, without which no keep is built. THE STORE. The primary checkout's runtime directory is the untracked output directory in the parent of the git common directory when that directory is named .git, and in the checkout root given otherwise (git gives no answer, or the root is in no repository), so a lane worktree resolves its primary checkout's directory; the retained-session store is that directory's adjudicator child, one record per family, route, account and scope, so a record outlives the lane worktree that wrote it. The directory lock is the one exclusive-file lock of every per-clone runtime store under that directory, the coordinator's lease included: it creates its directory, holds a lock file there created exclusively, and deletes that file when its holder leaves. A lock file older than two minutes is stale and is taken over. A create of the lock file refused as access denied reads as the lock held and is retried within the wait, as an existing lock is; a lock still held when the wait ends is refused as busy, the refusal naming the lock file and, when the last create was refused as access denied, that refusal; any other refusal of the create is raised after one attempt. The store lock is that lock on the retained-session store, and every write of a retained-session record holds it, each record written whole through its own temporary file and a replace. STORE MARKERS. A lease release, a bookkeeping, an abandonment and a scope retirement are each first published without the lock, as one whole store marker beside the record, named by the record and a hash of its publisher: the call's lease holder, or a fresh retirement id for a scope retirement. A marker names the record's identity, its publisher, the session id, the generation, when it was published and its kind: a bookkeeping with the call's raw observation, a release, or a retirement with its reason. The publisher then applies its marker under the store lock within a bounded wait, or the marker stands for the next locked read; a publication that fails raises and leaves no marker. THE LEASE. A record carries a lease naming its holder and when it expires. A keep takes it for the adjudication's wall deadline plus 300 seconds and, while another call holds the route's lease, waits up to its lease wait and then runs the adjudication unretained, saying why; bookkeeping and abandonment release it. Where no record exists, the keep writes, under the store lock and before the launch, a lease-only record holding the family, route, account and lease, so a first mint holds the route; the first call's bookkeeping completes that record, and its abandonment removes it when the first mint raises. A lease that expired without being released means its holder is still running past it or has crashed, so its session is never reused: a keep or a keep-warm lease retires it with the reason lease expired unreleased and drops the stale lease, and the launch mints fresh; a crashed first call's lease-only record, which holds no session id, is retired the same way. BLACKOUT. At the first keep after a blackout window, an active or draining record with no last use, or last used before the most recent window's end, is retired with the reason blackout, before the same-artifact, drain and chain-continuity rules. No keep-warm ping is taken inside a window; after one, the keep-warm retires a due session last used before the window's end the same way before it takes any lease, and leaves a session another call's live lease holds to that call. BEFORE A LAUNCH, under the lock: a retired, absent or lease-only record mints, and only an active or draining record resumes. With the same-artifact reset on, an adjudicator session that judged the work item being launched retires. An active session drains when its governing inputs changed: the three agent guides at the repository root, the process configuration, every skill file in the two agent tools' skill directories, the template of every brief class the retained classes name (its wired override text, else its shipped file), with the act brief's template for a class that acts, and the tier questions' home whenever a retained class composes it (the amendment, first-acceptance and combined briefs); or when its runner's version, read at planning and known, differs from the one it was minted under. A draining session retires at a clear point, where the work item being launched continues no chain the session judged and neither a queued adjudication nor an active row is in such a chain; otherwise it resumes. A work item is in such a chain when its lineage, the transitive closure of its Predecessors and Supersedes links through the work registry (a cycle ending where it closes), holds an item the session judged, so a re-adjudication naming only the worker an adjudication sent back is in that adjudication's chain. THE LAUNCH. A retained call is an ordinary call of the session service. It resumes in its runner's own resume form, the codex runner's without its working-directory or ephemeral options; a mint hands the claude runner the session id before launch, and the codex and opencode runners report theirs in their output stream. It launches under LLR-305's launch environment: the selected account's home for a qualified entry, and the ambient environment for an unqualified one, which has no account home and retains under that ambient environment; no family has a home of its own. The prepared launch supplies the family, template, model, tier and resolved executable, so the version probe and the launch run one runner. A retained record's identity is its family, route, account and scope; a record lacking an account, or naming another, reads as no record and the call mints once. AFTER A CALL, when its bookkeeping marker is applied: the call's session id, its reported occupancy and window, and its percent are folded into the record, and the work item joins those it judged. A non-zero exit, a timeout or a reported error retires the session at once, except an authentication failure, which records the failed call, releases only its lease and leaves the session record unchanged; an occupancy percent at the dial or above drains it, the OPENAI family's dial capped at 85. A call's observation lands only while the record still carries that call's own lease, and a resumed call's only on the live session and generation it resumed; landing drops that lease in the same whole-record write. A record another call took over, by its lease or as a successor after a stale-lease retirement, is left alone, and the call lands on nothing with the reset reason store moved on, whether that call still runs or has finished. The call's accounting gains its session generation and reset reason. Bookkeeping never raises busy: a deferred one reports the reset reason pending and the call's own session generation. A launch that raises retires the session it resumed; a first mint that raises removes its lease-only record. UNDER CONTENTION. Every locked read, by a keep, a release, a bookkeeping, an abandonment, a scope retirement or a keep-warm lease, reads the clock first, then folds the record's pending markers in publication order, then applies the stale-lease rule, so no reader retires a lease whose release was published before it observed the expiry. A release drops its publisher's lease; a retirement retires only the live session and generation it names, and drops a lease only when its publisher holds it; a bookkeeping lands under the rule above, and one that no longer lands releases its holder's lease if that lease is still held. Every marker therefore takes effect at most once, so a marker left by a failed delete is inert on a later locked or lockless read. A lease-only record a fold leaves without a lease is removed. Each applied or spent marker is deleted by its own name, never another's; an unreadable marker stays and holds back expiry retirement on that read; a malformed marker is deleted with one line on standard error. The lockless readers, which find the routes due a keep-warm ping and the record a review pins, fold the same markers without deleting them: a pending bookkeeping or release leaves a record eligible for keep-warm, while a pending retirement makes it neither due nor pinned. KEEP-WARM. With the reset percent and the keep-warm minutes both on, the dispatcher builds a keep-warm from the routing registry and ticks it on its polls. A ping is due for an active ANTHROPIC adjudicator session idle the keep-warm minutes while lanes are out, and is taken only on a route whose runner bounds a call to one turn, the claude runner, so a route served through any other runner is never pinged. Under the lock and before any lease, the keep-warm prepares the selected route; a refused preparation, or a prepared family other than the record's, skips the ping without a lease, and otherwise the ping carries the prepared family and home. The ping, an ordinary call with the keep-warm role and source and a one-word acknowledgement prompt, bounded to one turn and a 300-second wall, runs on its own thread, so the tick never waits; one ping runs at a time, and a due ping while one is in flight is skipped and said. The dispatcher's own thread records a finished ping's session log between polls, as any call is recorded, to the primary-checkout spool when the dispatcher runs from the primary checkout, and only over a clean trunk; otherwise it holds the log and says so. At the run's end a ping in flight is waited out and recorded by the same clean-trunk rule, and over a dirty trunk its log is not written and the reason is printed and returned. A ping whose launch could not end its process tree hands that failure, with the finished call, to the dispatcher's thread, and the tick that sees it, or the run's end, raises it: over a clean trunk after recording the call, a failure to record riding as its context; over a dirty trunk unrecorded, the hold not deferring it. Any other failure of the ping is recorded as an error call and the run continues. REVIEW. The reviewer table has one reader: a reset percent that is an integer from 0 to 100 and not a boolean, and a persisted final reviewer only while that percent is positive; an absent, unreadable, unparseable or ill-typed setting reads as off and fresh. A loop draw's review retention gives its scope, stage and pin: no scope for a phase that is no review, a lane with no claim base, or the reviewer dial off; a narrow round keeps the iteration stage; a full round retires the lane's live iteration records through retirement markers, which the lockless pin honours at once and the next locked read applies, and runs unretained with a fresh final reviewer, or on the final stage with a persisted one. The pin is a live record of the settled scope, read with its pending markers folded; a pin that is unavailable falls through to ordinary selection. A scoped record skips the same-artifact reset, drains at the reviewer percent, is at a clear point at every round, and is never due a keep-warm ping. The store's one reader, for loads and scans alike, accepts only the lease-only, first-call-retired and full shapes its writers produce, with every field its consumers read typed and each optional occupancy, use or compaction field of the type its writer gives it, filed under its identity's own name; any other object, or an absent or unreadable file, is no record and the call mints. The loop keeps a review draw's scope, stage and once-resolved review template text in its routing state, and passes the scope and that text to a keep only for a review."""
rationale = """Retention is one more thing a call does, not a second launch path, so resume, occupancy, reset and keep-warm all go through the session service's launch and recording steps, and the rules and the store sit in their own module beside the service rather than in the roles. The layer ships off because turning it on is the operator's decision after it has been verified on the machine it runs on, and at the off dial the launch is exactly a fresh session's. The lock and the lease exist because a lane's worker and the dispatcher both reach the one store and the one transcript: a torn record or two calls resuming one session at once corrupts the state every later judgement reads. The clear point reads the queue and the lanes rather than the item alone because a draining session that retires while a successor of its own verdict is still queued breaks the round trip the layer exists for. The keep-warm ping is off the dispatcher's thread so a slow ping cannot stall the merges, and its record is on it so its commit is serialised with them. A qualified account home keeps its retained transcript out of a person's own sessions, while an unqualified entry retains in its ambient launch environment; a long-lived credential is read only for the launch that needs it, so no retained record becomes a credential store. The review class uses the existing store, lease and service homes rather than a copy; scoped identity keeps its records distinct from adjudicator records and preserves empty-scope filenames."""
constrains = ["IF-272", "IF-273"]
```

The rationale changes in one phrase: "act and record", which names the
service's two step functions, becomes "the session service's launch and
recording steps". The title changes the same way.

**How rule 1 was applied (D15).** Each function, constant, flag and
exception name is replaced by the behaviour it names. File names are
paraphrased:

- `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` become "the three agent guides at
  the repository root";
- `docs/process.toml` becomes "the process configuration";
- the two `SKILL.md` globs become "every skill file in the two agent tools'
  skill directories".

The runners stay named by their executables (claude, codex, opencode), as
LLR-300 keeps Bash and PowerShell; they are products, not code symbols. The
family values (ANTHROPIC, OPENAI) and the work registry's
Predecessors and Supersedes cells are registry vocabulary.

### 1.4 LLR-270's clause accounting

C1 to C81 are the live row's clauses in order: the full list, with the
three passes' notes, is the scratch file `D:/rt1088/llr270_clauses.md`. I1
to I5 are what IF-272 and IF-273 carry. "SK" is
`tests/test_session_keep.py`, whose module tag names TC-266 and TC-268, so
every test in it counts. Other modules count through a per-test tag. A row
marked **new** is a new test or assertion, listed in §1.5. Each is shown red
against a one-line breakage of the code it pins (D12).

| Clause | Kept as | Driven by (TC) |
|---|---|---|
| C1 reads the four settings | kept | SK `test_the_shipped_dial_is_off_and_this_repo_shares_its_structure` (percent, classes); minutes via `test_blackout_window.py::test_a_keep_warm_tick_first_after_the_window_retires_and_never_refreshes` (TC-341); the same-artifact setting read from the table: **new** N1 |
| C2 malformed setting reads default | kept; "out-of-type" becomes "outside its type or range", which is what the code's dial reader does (a boolean is no dial) | SK `test_a_missing_or_malformed_table_reads_as_the_off_dial` (missing table, string percent); each other ill-typed or out-of-range setting: **new** N2 |
| C3 adjudication coverage | kept, **gains** "with no review scope" (the code's `not scope`) | SK `test_only_a_retained_adjudication_class_is_kept`, `test_with_the_review_dial_off_nothing_changes` (scoped adjudication refused), `test_at_dial_zero_a_first_call_writes_no_lease` (TC-329); the named-route condition: **new** N3 |
| C4 not covered: no version or store read, fresh launch | kept | SK `test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session` (no version read, argv, environment, no flags, no store); that no store is read: **new** N4 (an assertion added to that test) |
| C5 no keep-warm at dial 0 | kept | SK `test_the_dispatcher_keeps_nothing_warm_at_dial_zero` |
| C6 review coverage | kept ("in either review phase") | SK `test_with_the_review_dial_off_nothing_changes`, `test_two_iteration_rounds_resume_one_review_session` (TC-351); the second review phase and the named route: **new** N3 |
| C7 prepared before the keep; refusal takes no lease, makes no home | kept | `test_adjudicator_token.py::test_a_route_declaring_a_competing_credential_is_refused_before_launch` (TC-330) and `::test_a_token_that_cannot_be_read_refuses_before_launch` (TC-324): **re-tagged** TC-267 |
| C8 hands route, family and launch, required | kept ("without which no keep is built") | route: SK `test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope` (TC-351); launch and family: `test_adjudicator_token.py::test_the_probe_and_the_launch_run_the_one_prepared_executable` (TC-330, **re-tagged** TC-267); the required launch: **new** N5 |
| C9 directory from the git common directory | kept | SK `test_one_store_operation_resolves_the_primary_checkout_at_most_once` (lane and primary share `primary/out/adjudicator`) |
| I1 fallback to the root given | **gained** | **new** N6 (no git answer; a common directory not named `.git`) |
| C10 one record per route, outlives a lane | **narrowed** to "one record per family, route, account and scope" (the record name hashes all four) | the same SK test (written from the lane, read at the primary); SK `test_the_empty_scope_keeps_the_adjudicators_file_name` (TC-351) |
| C11 one lock; the store lock applies it | kept | SK access-refusal tests (TC-267) drive the directory lock; SK `test_the_store_lock_excludes_a_second_holder` (TC-317); that the store lock is the directory lock on the store: **new** N7 |
| I5 the coordinator's lease uses it | **gained** | **new** N7 (holding the directory lock on the lease directory makes the lease take wait and refuse) |
| I3 creates the directory, deletes the file on release | **gained** | SK `test_a_lock_create_refused_once_as_access_denied_is_retried_and_taken` (TC-267: the directory did not exist; the lock is held inside; gone after) |
| C12 every record write holds the store lock | kept | SK `test_a_raising_launch_under_a_held_store_lock_still_retires_its_session`, `test_retire_scope_under_contention_retires_on_the_next_read`, `test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes` (TC-267), `test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained` (TC-329); the keep-warm lease under a held lock: **new** N8 |
| C13 created exclusively | kept | SK `test_the_store_lock_excludes_a_second_holder` |
| C14 stale after two minutes, taken over | kept | **new** N9: no test ages a lock file today |
| C15 access denied retried | kept | SK `test_a_lock_create_refused_once_as_access_denied_is_retried_and_taken` (TC-267) |
| C16 busy, naming the access refusal | kept | SK `test_a_lock_create_refused_as_access_denied_past_the_wait_is_busy_and_named` (TC-267) |
| I4 busy names the lock file | **gained** | the same test (asserts the lock path in the message) |
| C17 other refusal raised after one attempt | kept | SK `test_any_other_lock_create_refusal_is_raised_at_once` (TC-267) |
| C18 temporary file and replace | kept | SK `test_records_are_written_through_their_own_temporary_file` shows no temporary file is left; that the write is a replace of a temporary file in the store: **new** N10 |
| C19 every release, bookkeeping and retirement published first | **narrowed** to "a lease release, a bookkeeping, an abandonment and a scope retirement". The retirements decided under the lock (stale lease, pre-launch, blackout, after-call reset) are written directly by the locked reader | SK contention tests (TC-267) for bookkeeping, release, auth-failure release and scope retirement; abandonment at SK `test_a_raising_launch_under_a_held_store_lock_still_retires_its_session` |
| C20 named by record and publisher hash; fresh scope-retire id | kept | SK `test_a_reader_never_deletes_a_marker_it_did_not_apply` (TC-267); a fresh id for each scope retirement: **new** N11 |
| C21 what a marker names | kept | SK `test_retire_scope_under_contention_retires_on_the_next_read` (publisher, session, generation), `test_accounts.py::test_a_marker_names_its_account_and_another_accounts_read_ignores_it` (TC-364), SK deferred-bookkeep tests (the raw observation lands) |
| C22 applied within a bounded wait, or stands | kept ("a bounded wait" for the constant's name) | SK `test_a_first_adjudication_mints_and_the_next_resumes` (immediate apply), the deferred tests (TC-267) |
| C23 failed publication raises, leaves no marker | kept | SK `test_a_failed_publication_raises_to_the_caller` (TC-267) |
| C24 lease for deadline plus 300 s | kept | SK `test_an_expired_unreleased_lease_retires_the_session_rather_than_reusing_it`; `test_coordinator_adjudicate.py::test_the_loop_composes_the_same_keep_request_as_before` (TC-322: lease seconds are the deadline plus 300) |
| C25 waits, then unretained, saying why | kept | SK `test_an_adjudication_waits_out_a_keep_warm_lease_then_runs_unretained` |
| C26 bookkeeping and abandonment release | kept | SK `test_a_first_adjudication_mints_and_the_next_resumes`, `test_a_raising_retained_launch_retires_the_session` |
| C27 lease-only record before launch | kept | SK `test_two_concurrent_first_calls_mint_one_session_and_run_one_unretained` (TC-329) |
| C28 completed, or removed on a raising first mint | kept | SK `test_a_first_mint_that_raises_removes_its_lease_only_record` (TC-329) |
| C29 expired lease retired by a keep and a keep-warm lease | kept | keep: SK `test_an_expired_unreleased_lease_retires_the_session_rather_than_reusing_it`; keep-warm lease: **new** N12 |
| C30 crashed first call's lease-only record | kept | SK `test_a_crashed_first_calls_lease_expires_and_is_retired` (TC-329) |
| C31 blackout retirement, before the other rules | kept | `test_blackout_window.py::test_the_first_keep_call_after_a_window_retires_by_the_predicate`, `::test_a_draining_sessions_chain_does_not_survive_the_window` (TC-267, TC-341); before the same-artifact and drain rules: **new** N13 |
| C32 no ping inside a window | kept | `test_blackout_window.py::test_no_keep_warm_ping_fires_inside_the_window` (TC-341) |
| C33 keep-warm applies the retirement before a lease | **narrowed** to "a due session", plus the leased-session exception the code holds. The keep-warm only retires a record that is due: an active ANTHROPIC record with a last use | `test_blackout_window.py::test_a_keep_warm_tick_first_after_the_window_retires_and_never_refreshes` (TC-341: retired, never refreshed; the leased session is left alone) |
| C34 which records mint or resume | kept | SK `test_a_first_adjudication_mints_and_the_next_resumes`, `test_a_draining_session_retires_at_a_clear_point`, `test_a_draining_session_resumes_while_its_chain_has_a_queued_adjudication` |
| C35 same-artifact reset | kept ("an adjudicator session": the code skips it for a scoped one, C79) | SK `test_the_same_artifact_guard_retires_before_rejudging` |
| C36 governing inputs drain | kept, **gains** the act brief's template for a class that acts (the code adds it) | `CLAUDE.md`: SK `test_changed_governing_inputs_drain_the_session`. `.claude` skills: SK `test_a_changed_loaded_skill_drains_the_session`. Shipped template, override and act template: `test_coordinator_adjudicate.py` (TC-322). Not driven: `AGENTS.md`, `GEMINI.md`, the process configuration, `.agents` skills (**new** N14), and the questions home for the first-acceptance and combined classes (**new** N15) |
| C37 runner version drains | **narrowed** to a version "known" (an unreadable version never drains) | SK `test_cli_version_drift_drains_the_session`, `test_the_runner_version_is_read_for_a_retained_launch` |
| C38 clear point | kept | SK queued-adjudication, active-lane, continuing-item and clear-point tests; that a queued non-adjudication row does not hold the session: **new** N16 |
| C39 lineage | kept | SK `test_the_lineage_is_followed_through_supersession_and_survives_a_cycle`, `test_a_re_adjudication_naming_only_the_worker_keeps_the_chain_open` |
| C40 resume and mint forms | kept; the flags scrubbed and "uuid4" dropped by rule 1 ("hands the claude runner the session id before launch") | SK `test_a_first_adjudication_mints_and_the_next_resumes` (each runner's forms), `test_codex_resume_drops_a_working_directory_and_ephemeral_flag` |
| C41 launch environment | kept | qualified home and no family home: SK `test_a_retained_codex_route_runs_under_its_dedicated_home_and_reads_occupancy`; an unqualified retained launch under the ambient environment: **new** N17 |
| C42 one runner from the prepared launch | kept | `test_adjudicator_token.py::test_a_retained_call_launches_its_prepared_route_not_the_callers`, `::test_the_probe_and_the_launch_run_the_one_prepared_executable`, `::test_a_row_changed_after_selection_launches_the_selected_row` (TC-330): **re-tagged** TC-267; family and tier taken from the prepared launch: **new** N18 (an assertion) |
| C43 identity; account | kept | `test_accounts.py::test_a_record_written_before_accounts_is_not_its_own_and_mints_once`, `::test_another_accounts_record_is_never_resumed` (TC-364); SK `test_a_record_naming_another_scope_reads_as_no_record` |
| C44 unqualified: no account home | kept | **new** N17 |
| C45 what bookkeeping folds | kept ("reported occupancy and window": the code copies those only when reported) | SK `test_a_first_adjudication_mints_and_the_next_resumes` (session, occupancy, judged), `test_a_session_under_the_dial_stays_active` (percent); the window: **new** N19 |
| C46 exit, timeout or error retires | kept | SK `test_an_errored_session_retires_at_once` (error, exit); a timeout with exit 0: **new** N20 |
| C47 authentication failure | kept | `test_adjudicator_token.py::test_an_auth_failure_records_the_call_failed_and_keeps_the_session` (TC-267) |
| C48 crest drains, codex capped | kept ("at the dial or above", the code's `>=`) | SK `test_cresting_the_dial_drains_and_does_not_retire`, `test_the_codex_dial_is_clamped_to_its_own_compaction_limit`; exactly at the dial: **new** N21 |
| C49 lands only on its own lease; a resumed call on its generation | kept | SK `test_a_crashed_first_calls_lease_expires_and_is_retired` (TC-329), `test_an_overrun_calls_late_bookkeep_never_frees_its_successors_lease` (TC-267); a resumed call whose generation moved: **new** N22 |
| C50 taken-over record left alone | kept | SK `test_a_late_first_mint_never_replaces_the_session_that_took_its_lease_over` (TC-329), the overrun test (TC-267) |
| C51 accounting columns | kept | SK `test_a_first_adjudication_mints_and_the_next_resumes`, `test_cresting_the_dial_drains_and_does_not_retire` |
| C52 never busy; deferred reports pending | kept | SK `test_a_bookkept_call_under_contention_keeps_its_observation_and_resumes` (TC-267); a deferred mint's own generation: **new** N23 |
| C53 a raising launch | kept | SK `test_a_raising_retained_launch_retires_the_session`, `test_a_first_mint_that_raises_removes_its_lease_only_record` (TC-329) |
| C54 clock, markers in order, stale rule | kept | SK `test_a_reader_that_saw_expiry_after_a_release_was_published_does_not_retire` (TC-267), the one-clock tests; publication order: **new** N24 |
| C55 release drops its publisher's lease | kept | the same test; SK `test_a_reader_never_deletes_a_marker_it_did_not_apply` |
| C56 retirement's reach | kept | SK `test_a_retire_marker_spares_a_newer_session_and_a_lease_it_does_not_hold`, `test_a_replayed_retire_is_inert` (TC-267) |
| C57 a bookkeeping that no longer lands releases its own lease | kept | landing: SK deferred test (TC-267); the release when still held: **new** N25 |
| C58 at most once, inert replay | kept | SK replay tests (TC-267) on locked reads; a lockless read: **new** N26 |
| C59 leaseless lease-only removed | **narrowed** to "a lease-only record a fold leaves without a lease" (the code removes it only then) | SK `test_a_first_mint_that_raises_removes_its_lease_only_record`; `test_adjudicator_token.py::test_an_auth_failure_on_a_first_mint_leaves_no_record` (TC-267) |
| C60 deleted by own name | kept | SK `test_a_reader_never_deletes_a_marker_it_did_not_apply` (TC-267) |
| C61 unreadable marker stays | kept | SK `test_an_unreadable_marker_stays_and_holds_back_the_expired_lease` (TC-267) |
| C62 malformed marker deleted, one line | kept ("on standard error") | SK `test_a_malformed_marker_is_deleted_with_one_line_and_read_as_absent` (TC-267) |
| C63 lockless readers fold, never delete | kept | pending release still due: SK `test_a_release_marker_never_makes_keep_warm_skip_the_record` (TC-267). Pending retire never pinned, never due: SK scope and abandon tests. A pending bookkeeping still eligible: **new** N27 |
| C64 built when minutes on; ticked per poll | **narrowed** "once per dispatcher poll" to "on its polls" (the loop skips the tick while a fatal event drains); kept "from the routing registry" | SK `test_the_dispatcher_keeps_nothing_warm_at_dial_zero`, `test_the_dispatcher_builds_its_warmer_from_the_routing_registry`; that the dispatcher's poll ticks it: **new** N28 |
| C65 when a ping is due | kept | SK `test_keep_warm_is_due_only_for_an_active_anthropic_session_with_work` |
| C66 one-turn runner only | kept | SK `test_keep_warm_pings_only_a_route_whose_adapter_bounds_one_turn`; `test_accounts.py::test_keep_warm_pings_only_enabled_entries_whose_account_resolves` (TC-364) |
| C67 prepared under the lock; skips; carries family and home | kept | refusal skips: `test_adjudicator_token.py::test_a_keep_warm_ping_passes_the_token_or_skips_and_keeps_the_session` (TC-268). Family mismatch: `::test_keep_warm_never_warms_a_record_of_another_family` (TC-330, **re-tagged** TC-268). Under the lock, and the carried family and home: **new** N29 |
| C68 the ping's properties | kept; the role and source name the keep-warm, "one-word acknowledgement prompt" for `ack` | SK `test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it` (role, source, one turn, own thread, an ordinary call); the prompt and the 300 s wall: **new** N30 (assertions) |
| C69 one at a time | kept | the same test |
| C70 log recorded between polls, clean trunk | **narrowed**: "never committed" becomes "as any call is recorded, to the primary-checkout spool when the dispatcher runs from the primary checkout". Recording decides from the root, and a lane-rooted warmer commits | SK `test_a_finished_ping_waits_for_a_clean_trunk_to_be_recorded`, `test_a_keep_warm_ping_from_the_primary_checkout_spools_its_log`, `test_the_warmer_reads_the_trunk_through_the_shared_dirty_check` |
| C71 run's end | kept | SK `test_the_run_end_records_a_ping_still_in_flight`, `test_the_run_end_records_a_finished_ping_only_over_a_clean_trunk` (printed and returned); that the log is not written over a dirty trunk: **new** N31 |
| C72 unended process tree raised | kept ("could not end its process tree" for the exception's name) | SK `test_a_ping_whose_tree_cannot_be_ended_is_recorded_then_raised`, `test_a_failed_recording_never_replaces_the_unended_tree`, `test_over_a_dirty_trunk_the_unended_tree_is_raised_unrecorded` (TC-268); unrecorded over a dirty trunk: **new** N31 |
| C73 other ping failure recorded | kept | SK `test_an_ordinary_ping_failure_is_still_recorded_and_swallowed` (TC-268) |
| C74 reviewer table's one reader | kept | SK `test_a_malformed_reviewer_dial_reads_off_and_fresh`, `test_a_persisted_final_reviewer_reads_fresh_with_retention_off`, `test_a_malformed_final_reviewer_turns_retention_off_through_the_draw`; out-of-range percents and an unreadable file: **new** N32 |
| C75 no scope cases | kept | SK `test_with_the_review_dial_off_nothing_changes`, `test_a_lane_with_no_claim_base_retains_no_reviewer` (TC-351), `test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope` (TC-351) |
| C76 narrow round's stage | kept | SK `test_review_retention_names_the_stage_it_settled` (TC-351) |
| C77 full round | kept | SK `test_the_gating_round_in_fresh_mode_mints_fresh_and_retires_the_iteration`, `test_persisted_mode_resumes_only_the_final_reviewers_scope`, `test_retire_scope_under_contention_retires_on_the_next_read` (TC-351, TC-267) |
| C78 the pin | kept | SK `test_an_unavailable_final_route_falls_back_and_mints` (TC-351), the scope tests |
| C79 scoped record's rules | kept | never due: SK `test_keep_warm_never_pings_a_reviewer_record` (TC-351). Clear at every round: SK `test_a_changed_reviewer_template_drains_the_retained_reviewer` (TC-351). The same-artifact skip and the drain at the reviewer percent: **new** N33, N34 |
| C80 the one record reader | kept ("first-call-retired" for the variant's name) | SK `test_every_record_variant_the_store_writes_reads_back`, `test_a_record_of_the_wrong_shape_is_no_record_at_its_own_name`, `test_a_misfiled_or_non_object_record_is_no_record_for_every_scan`, `test_a_mistyped_optional_field_is_no_record_and_the_resumed_review_mints` (TC-351); an unreadable or non-JSON record file: **new** N35 |
| C81 the loop's routing state | kept | SK `test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope` (scope), `test_a_review_rounds_brief_and_identity_share_one_template_read` (TC-351, TC-322); `test_coordinator_adjudicate.py::test_the_loop_composes_the_same_keep_request_as_before` (TC-322: only for a review); the stage kept: **new** N36 (an assertion) |

**Rule 3, against SR-227, SR-238 and SR-239.**

- Every clause is kept or narrowed to the code. Each narrowing (C10, C19,
  C33, C37, C59, C64, C70) states less than the live row did, so none can
  exceed a parent.
- The gains (the scope condition, I1, I3 to I5, the act template) state
  what the code does under SR-227's "write the retention state only whole,
  by one writer at a time" and its drain on "the inputs it judges under
  change". I5 adds no obligation of the coordinator's: it says only that the
  lease uses the same lock.
- **The eight test cases, against the reworded row:**
  - None states more than LLR-270 now does. TC-268's "writes its session
    log to the primary-checkout spool without a commit on the tick's own
    thread" matches the narrowed C70, since its dispatcher runs from the
    primary checkout.
  - No test case's text is amended, so rule 1 does not reach their
    inherited names (TC-266's dial keys, TC-267's environment variable,
    TC-268's exception name, TC-322's test names). Their `evidence` cells
    regenerate: a traced cell no sitting judges, the slice-4 precedent.
- **Recorded:** nothing in LLR-270 is cut.

### 1.5 The tests cluster 1 would add (for WI-1090)

Moved here from §6 at revision 2, unchanged, so WI-1090 starts from them.

**`tests/test_session_keep.py`** (smoke, module-tagged
TC-266/TC-268). Store and lock tests also carry `Implements: TC-267`.

| Test | Clause | Breakage shown red |
|---|---|---|
| N1 `test_the_keep_configuration_reads_each_adjudicator_setting` | C1 | the same-artifact setting not read |
| N2 `test_each_malformed_adjudicator_setting_reads_its_default` (parametrized: a boolean percent, 150, -1, a non-list retained classes value, a string minutes value, a string same-artifact value) | C2 | the dial reader accepting a boolean |
| N3 `test_a_call_on_no_named_route_or_outside_its_scope_is_never_kept` (an adjudication and both review phases on an empty route; the second review phase covered with a scope) | C3, C6 | the named-route check dropped |
| N4 an assertion in `test_at_dial_zero_an_adjudication_launches_exactly_as_a_fresh_session`: the store's reader patched to raise | C4 | planning reading the store first |
| N5 `test_a_keep_is_never_built_without_its_prepared_launch` | C8 | the prepared field given a default |
| N6 `test_outside_a_repository_the_runtime_directory_is_under_the_root_given` (no git answer; a common directory not named `.git`) | I1 | the fallback returning the common directory's parent |
| N7 `test_the_store_and_the_coordinator_lease_share_the_one_directory_lock` | C11, I5 | the store lock given its own lock file |
| N8 `test_a_keep_warm_lease_meeting_a_held_store_lock_writes_nothing` | C12 | the keep-warm lease taken without the lock |
| N9 `test_a_lock_file_older_than_two_minutes_is_taken_over` (and one younger than two minutes holds) | C14 | the stale age set to never |
| N10 `test_a_record_is_written_through_a_temporary_file_and_a_replace` | C18 | a direct write to the record's path |
| N11 `test_each_scope_retirement_publishes_its_own_marker` | C20 | a fixed retirement id |
| N12 `test_a_keep_warm_tick_retires_an_expired_unreleased_lease` | C29 | the stale-lease rule skipped for the keep-warm lease |
| N13 `test_the_blackout_retirement_comes_before_the_same_artifact_and_drain_rules` (in `tests/test_blackout_window.py`, smoke, TC-341) | C31 | the blackout check moved after the pre-launch rules |
| N14 `test_changed_governing_inputs_drain_the_session` parametrized over the other two agent guides, the process configuration and an `.agents` skill | C36 | one input dropped from the governing list |
| N15 `test_the_questions_home_joins_the_first_acceptance_and_combined_identities` (in `tests/test_coordinator_adjudicate.py`, smoke, TC-322) | C36 | the questions home joined for the amendment class only |
| N16 `test_a_queued_non_adjudication_row_never_holds_a_draining_session` | C38 | any queued row counted |
| N17 `test_an_unqualified_retained_route_retains_under_the_ambient_environment` (in `tests/test_accounts.py`, smoke, TC-364) | C41, C44 | an ambient keep given an account home |
| N18 an assertion in `test_adjudicator_token.py::test_a_retained_call_launches_its_prepared_route_not_the_callers` (re-tagged TC-267): family and tier from the prepared launch | C42 | the keep's family taken from the caller |
| N19 an assertion in `test_a_first_adjudication_mints_and_the_next_resumes`: the window folded | C45 | the window not copied |
| N20 `test_a_timed_out_call_retires_its_session_at_exit_zero` | C46 | the timeout ignored |
| N21 an assertion in `test_cresting_the_dial_drains_and_does_not_retire`: exactly at the dial | C48 | `>=` made `>` |
| N22 `test_a_resumed_calls_observation_never_lands_on_another_generation` | C49 | the generation check dropped |
| N23 an assertion in the deferred-bookkeeping test: a deferred mint reports its own next generation | C52 | the deferred generation taken from the record |
| N24 `test_markers_fold_in_publication_order` | C54 | markers folded by name |
| N25 `test_a_bookkeeping_that_no_longer_lands_releases_its_own_lease` | C57 | the release dropped |
| N26 `test_a_replayed_marker_is_inert_on_a_lockless_read` | C58 | the lockless fold ignoring the lease check |
| N27 `test_a_pending_bookkeeping_leaves_the_record_due_for_keep_warm` | C63 | the lockless fold treating a bookkeeping as a retirement |
| N28 `test_a_dispatcher_poll_ticks_its_keep_warm_with_lanes_out` (in `tests/test_dispatch.py`, slow, TC-268) | C64 | the tick call removed |
| N29 `test_the_keep_warm_prepares_under_the_lock_and_carries_the_prepared_family` | C67 | the preparation moved before the lock |
| N30 assertions in `test_a_keep_warm_ping_is_one_bounded_turn_off_the_tick_and_recorded_on_it`: the ping's prompt and 300 s wall | C68 | the wall changed |
| N31 assertions in the two dirty-trunk run-end tests: the spool holds no log | C71, C72 | the log written before the dirty check |
| N32 `test_a_malformed_reviewer_dial_reads_off_and_fresh` parametrized over 101, -1 and an unreadable file | C74 | the range check dropped |
| N33 `test_a_scoped_record_skips_the_same_artifact_reset` | C79 | the scope exemption dropped |
| N34 `test_a_scoped_record_drains_at_the_reviewer_percent` | C79 | the adjudicator percent used |
| N35 `test_an_unreadable_record_file_is_no_record_and_the_call_mints` | C80 | a decode error raised |
| N36 an assertion in `test_the_loop_draw_pins_a_narrow_round_and_its_launch_keeps_its_scope`: the routing state keeps the stage | C81 | the stage not stored |

**Re-tags (one docstring line each).** `test_adjudicator_token.py` gains
TC-267 on five tests:

- `test_a_route_declaring_a_competing_credential_is_refused_before_launch`;
- `test_a_token_that_cannot_be_read_refuses_before_launch`;
- `test_the_probe_and_the_launch_run_the_one_prepared_executable`;
- `test_a_retained_call_launches_its_prepared_route_not_the_callers`;
- `test_a_row_changed_after_selection_launches_the_selected_row`.

It gains TC-268 on `test_keep_warm_never_warms_a_record_of_another_family`.

---

## 2. Cluster 2: LLR-300 for IF-271, IF-274 and IF-275, and its re-cut

### 2.1 What the three interfaces carry, and what LLR-300 states today

**IF-271, the claim refusal call** (`claim_refusal(root, env=None)`).

- Its contract:
  - It returns the refusal text, naming the reason, or nothing.
  - It asks the blackout window first, before the dial, at any dial.
  - Outside the window it admits while the guard is off, and otherwise
    returns the context guard's decision.
  - It reads the caller from the agent tool's session variable (LLR-423's,
    IF-277).
  - The dispatcher's claim asks the window alone.
- The code refuses with no lease held, for a caller that is not the holder,
  and while the drain is latched. It reads and latches the holder's
  transcript itself.
- LLR-300 states:
  - the window refusal first, on every route, the dispatcher exempt only
    from the context guard;
  - "the claim refusal refuses with no lease held or a claimant that is not
    the holder, and reads and latches the holder's transcript itself";
  - the dispatch lock's bypass.
- It must gain:
  - that the guard-off claim admits without reading or writing the lease;
  - that it refuses while the drain is latched (implied today, never
    stated);
  - that each refusal names its reason and recovery action, which SR-229's
    acceptance asks ("each refuse, naming the recovery action").

**IF-274, the hook event read from standard input.**

- Its contract: one JSON object per call, carrying the event name, session,
  transcript, and where the event provides them the subagent id, the end
  reason, the compaction trigger and the tool's name and input. "Stdin that
  does not parse is reported on stderr and answered with nothing; the exit
  is 0."
- LLR-300 states what each event does: the holder's own payload is
  measured; a session start's successor take; the compaction record.
- It must gain:
  - that the hook reads one event and acts by its name;
  - **the parse-failure answer: input that does not parse is reported on
    standard error and answered with nothing.**
- The exit 0 is LLR-301's (IF-281: "the hook operation exits 0 whatever it
  reads").

**IF-275, the hook's answer on standard output.**

- Its contract:
  - One line of JSON, carrying the event name and the added text, printed
    only when the guard has something to add; otherwise nothing is
    printed.
  - Inside the window, a deny decision with its reason for the listed
    launch forms and for an unreadable command line.
- LLR-300 states the injected instructions and the denials.
- It must gain that the answer is one line, printed only when there is
  something to add.

### 2.2 The re-cut: yes, the blackout pause leaves LLR-300 (D5, D6)

**Why now.** Every row I amend must meet rule 2's "one obligation per row".
LLR-300 already holds two:

- **SR-229's claim admission under the context guard.** This is the
  occupancy reading, the lease, the latch, the claim refusal and the hook
  answers that carry the latch. The rationale calls it "one admission
  fact".
- **SR-237's pause of new model work inside a blackout window.** This is
  the hooks' denial of the main session's launches with its shell reading,
  the close-down instruction and its cadence, and the window check. It is
  no part of the context guard's admission fact.

WI-1071's D8 kept LLR-300 whole and recorded this exact risk ("the blackout
hook denials are arguably SR-237's own"). Linking IF-274 and IF-275 makes
it visible: a sitting asking whether LLR-300's text states what the hook
answer carries would read two decisions under one id. LLR-300 is
re-accepted here anyway, so this is the moment.

**The cut.**

- **LLR-564, new (`Drafted`, under SR-237),** takes the blackout pause:
  - the hooks act at every dial;
  - the closed denial list and the shell reading;
  - the model-CLI names from the routing registry. No row states this
    today, yet TC-339 asserts it, so this closes a gap where a test case
    states more than its rows;
  - the window check's exit;
  - the close-down instruction and its cadence.
- **LLR-300 keeps its id, title and parents (SR-229, SR-237).** It keeps
  the admission fact, including the blackout *claim* refusal, which is
  SR-229's own clause ("refuse a new claim inside that window on every
  route at any context-guard dial"). It gains the three interfaces'
  clauses.
- **No row is retired:**
  - What stays in LLR-300 is what its title already names.
  - Keeping the id keeps TC-315, TC-316, TC-345 and TC-370 pointed without
    a routed change.
  - Retiring LLR-300 for copies would re-point all six of its test cases
    and ask a sitting to accept a duplicate of text it has accepted.
  - Every clause LLR-300 drops lands, worded as before, in LLR-564. The
    clause accounting (§2.5) shows each one's new home, so the sitting
    reads both rows side by side.

**Not a finer cut (D6).** A cut that also split the lease from the
occupancy reading and the claim refusal would give four rows and link IF-274
and IF-275 to three of them each. It would re-point five of the six test
cases. Its rationale-level unit would also be smaller than the decision the
rationale argues ("the context reading and lease are one admission fact").
The two-row cut follows the SR boundary, SR-229 against SR-237, and needs
two routed changes.

**What the cut costs.** TC-317 and TC-339 each gain LLR-564 in `verifies`
(a routed change, owed). TC-339's text also loses the hook event name
"SessionStart" under rule 1 and gains the per-session cadence its new test
drives.

### 2.3 LLR-300, amended, in full

`title`, `sr_refs` (`["SR-229", "SR-237"]`), `rationale`, `status`, `phase`
and `test_refs` are unchanged.

```toml
[design.LLR-300]
detail = "The guard reads the declared coordinator threshold and window: a non-positive, out-of-range or malformed threshold is off and a malformed window reads as the default. The occupancy reading takes the newest valid assistant usage after the live transcript branch's latest compaction boundary, never a sidechain record, counting input and cached input; a record whose usage is malformed, partial or zero is skipped, and no valid usage reads as unknown, never zero. A primary-checkout lease names one coordinator session and its transcript. A take refuses while another session holds the lease; the operator's release frees the lease and the operator's clear unlatches it, each requiring and recording the operator's reason; the hand-back accepts only the holder session and a handoff carrying a session prompt, frees the lease, and records the handoff; it refuses another or unnamed caller, whatever handoff it names, while naming the operator's release; it refuses the holder's own pending relaunch request, while a previous holder's request does not block it and is left for the session end's refusal of a foreign request; with the guard off it returns before reading or writing. Elapsed time never transfers ownership. A session start installs a session as holder, unlatched, only when it presents the successor token the holder's exit wrote into the lease, and restates a latched drain to the holder's own resumed start. Only the holder's own hook payload on the holder's transcript is measured, never a subagent's. The drain latches when the unrounded reading reaches the threshold and is retained through lower readings, compaction and resume; it ends only through the owner's clear, the operator's release, the holder's hand-back, or a successor take. The claim refusal answers a claim with the refusal, naming its reason, or with nothing when the claim may proceed. The blackout-window refusal runs before the dial on every claim route, including the dispatcher, naming the window's end in UTC; the dispatcher remains exempt only from the context guard. Outside a window, with the guard off, the claim refusal admits without reading or writing the lease. With the guard on, it refuses with no lease held, naming the take; for a claimant that is not the holder, an unnamed one included, naming the holder and the operator's release; and while the holder's drain is latched, naming the close-out and the relaunch request; it reads and latches the holder's transcript itself, so a refusal never depends on a hook having run; a claim holding the dispatch lock never consults it. The hook reads one event from standard input and acts on its event name; input that does not parse is reported on standard error and answered with nothing. Its answer is one line on standard output carrying the event's name and the text the guard injects, printed only when the guard has something to add: outside a blackout window, with the guard off or for a call that is not the holder's own, nothing is printed. Hook responses inject the latch instruction once and bounded reminders thereafter; inside a blackout window the latch is still recorded, but the blackout close-down (LLR-564), which requests no relaunch, is injected in its place. Before a compaction the guard records its trigger, the occupancy and the latch and request state, and the compaction classification reports missed-threshold, manual and during-drain cases. Before recording a holder, the lease take refuses an inactive commit floor and records no holder. After identifying a session, the lease take first reads the guard hooks' state and records no holder unless it reads none or on, or a terminal consent installs them and the re-read reads on; without a terminal at absent, or at occupied, it refuses naming the consent step or the hooks to move."
constrains = ["IF-271", "IF-274", "IF-275"]
```

### 2.4 LLR-564, new, in full

```toml
[design.LLR-564]
sr_refs = ["SR-237"]
title = "Inside a blackout window the guard's hooks deny the main session's model launches and tell it to close down"
detail = "While a blackout window is armed, the guard's hooks act at every context-guard dial. They deny the closed list of the main session's subagent-launch call, subagent-message call, Bash or PowerShell model-CLI command word, and a Bash or PowerShell line unreadable only because of an unclosed single quote, unclosed double quote, unclosed POSIX dollar quote, unclosed POSIX backtick substitution, unclosed dollar-parenthesis substitution, or unclosed PowerShell here-string; a subagent's call is never denied, and a denial's reason names the window's end, and for an unreadable line that the line cannot be read. The model-CLI command words are the executables the routing registry's launch templates start with, every row's, enabled or not. One quote-aware shell reading per dialect reads quoted values as the shell does, and treats quoted separators, comments and here-document and here-string bodies as data. It finds the model-CLI command word after leading variable assignments, the timeout and env prefixes, the shell's reserved words, the chain operators and the call operator, and in substitutions written in the line or inside double quotes. It reads a PowerShell assignment to a variable as running its right-hand command, while a quoted or variable right-hand value stays data. A form outside this list gets no dedicated recognition: it may incidentally match this reading, and carries no guarantee either way. The guard's window check exits nonzero inside an armed window. At every session start inside a window, hooks inject the blackout close-down instruction; each main session's monitored events inject it at that session's first monitored event in the window and every twentieth thereafter, counted per session per window: bring each open lane to its pause point, using a wrap-up adjudication for an active claim where needed; write the handoff naming each lane and its next obligation; request no relaunch; and end the session."
rationale = "A blackout pauses new model work, and in an attended run the coordinating session is where such work starts: its subagent launches, its messages to subagents and its model command lines. Denying those forms in the main session whatever the context guard's dial, and telling it the close-down at its start and at a bounded cadence, keeps the lanes at their pause points without stopping a subagent already at work; a line the reading cannot parse is refused rather than read as no launch, since a failed reading is no evidence that nothing starts."
test_refs = "TC-317; TC-339"
status = "Drafted"
phase = "6"
constrains = ["IF-274", "IF-275"]
```

### 2.5 Clause accounting: LLR-300 and LLR-564

**Moved verbatim, or with only the subject restated, from LLR-300 to
LLR-564:**

- "While a window is armed, hooks act at every dial and deny the closed
  list ..."
- the four sentences of the shell reading;
- the residue sentence;
- "The guard's window check exits nonzero inside an armed window";
- the close-down injection sentence and its cadence.

**Newly stated in LLR-564:** the subagent exemption, the denial's reason,
and the model-CLI names. Each is a behaviour TC-339 already asserts.

**Kept in LLR-300:** every other clause, word for word.

**Gained by LLR-300:** the claim refusal's answer, its guard-off arm, its
latched arm, and each refusal's recovery naming; the hook's read and
parse-failure answer; the answer's shape.

| Row | Clause | Driven by (TC) |
|---|---|---|
| LLR-300 | the clauses kept word for word | WI-1071 §5's accounting, unchanged: TC-315's thirteen tests; TC-316's tests by name; TC-317 (malformed threshold over `"half"`, -5, 150; the lane-worktree lease; the claim's own reading; the dispatch lock); TC-345 (hooks state at the take); TC-370 (the inactive floor) |
| LLR-300 | the refusal or nothing | `test_coordinator_guard.py::test_the_holders_claim_below_threshold_passes` (TC-316) and the refusal tests below |
| LLR-300 | blackout claim refusal first, on every route; dispatcher exempt only from the guard | `test_blackout_window.py::test_a_claim_inside_the_window_is_refused_with_the_guard_off`, `::test_the_dispatchers_claim_is_refused_inside_the_window` (TC-317, TC-339), `::test_the_dispatchers_context_guard_exemption_is_unchanged` (TC-317) |
| LLR-300 | **gained:** guard off admits without reading or writing the lease | `test_coordinator_guard.py::test_off_means_off_claims_pass_and_hooks_do_nothing` (TC-317: no refusal, and no runtime directory is created) |
| LLR-300 | no lease, naming the take | `::test_with_no_lease_held_a_claim_refuses_naming_the_take` (TC-316) |
| LLR-300 | not the holder, unnamed included, naming the holder and the release | `::test_a_non_holders_claim_refuses_naming_the_holder_and_the_release` (TC-316) |
| LLR-300 | **gained:** latched, naming the close-out and the relaunch request | `::test_the_crossing_replys_claim_refuses_with_no_hook_run` (TC-317) asserts "drain mode is latched"; the recovery naming: **new** N38 (an assertion added to that test) |
| LLR-300 | reads and latches itself; dispatch lock never consults | the same test (latched at 52%); `::test_the_live_dispatchers_claim_route_is_untouched` (TC-317) |
| LLR-300 | **gained:** one event from standard input, acted on by name | `test_coordinator_guard_e2e.py::test_the_hook_cli_reads_stdin_and_prints_its_output` (TC-317: a parsed resumed start answers with the latched drain) |
| LLR-300 | **gained: IF-274's parse failure, reported on standard error and answered with nothing** | the same test: `{not json` gives exit 0, empty standard output, and "hook error" on standard error |
| LLR-300 | **gained:** one line, only when there is something to add | the same test (one JSON line); `::test_the_no_op_hook_imports_no_route_or_cli_module` (TC-317: guard off and a non-holder each print nothing); `test_coordinator_guard.py::test_a_subagent_and_another_sessions_hook_calls_are_no_ops` (TC-316) |
| LLR-300 | the in-window replacement of the latch text (now pointing at LLR-564) | `test_blackout_window.py::test_reopening_the_same_session_with_both_drains_needs_the_operators_clear` (TC-316) |
| LLR-564 | hooks act at every dial | guard off: `test_blackout_window.py::test_the_hooks_deny_each_launch_form_with_the_guard_off` (TC-317, TC-339); guard on: `::test_reopening_the_same_session_with_both_drains_needs_the_operators_clear`, **re-tagged** TC-339 |
| LLR-564 | the closed list; subagent never denied; reason names the end, and why for an unreadable line | `::test_the_hooks_deny_each_launch_form_with_the_guard_off` (reason holds the window's end), `::test_an_unreadable_command_line_is_denied_inside_the_window` ("cannot read", all seven forms), `::test_a_subagents_call_is_never_denied` (TC-339) |
| LLR-564 | model-CLI names from the routing registry | `::test_the_cli_names_come_from_the_route_registry`, `::test_a_json_array_template_names_its_cli` (TC-339) |
| LLR-564 | the shell reading and assignments | `::test_a_quoted_launch_form_is_denied`, `::test_a_quoted_operator_is_not_a_command_boundary`, `::test_the_one_reading_keeps_quoted_text_in_its_word`, `::test_the_hooks_allow_everything_else` (TC-339) |
| LLR-564 | the residue sentence | a disclaimer that claims no behaviour, so it needs no test, as in WI-1071 |
| LLR-564 | window check exits nonzero | `::test_the_window_check_subcommand_exits_nonzero_inside` (TC-339) |
| LLR-564 | close-down at every start; first and every twentieth monitored event; its content | `::test_session_start_and_the_monitored_events_tell_the_close_down`, `::test_a_tool_outside_the_matcher_hears_the_close_down_after_the_call` (TC-339) |
| LLR-564 | counted per session per window | **new** N37: a second main session is told at its own first event, and a later window restarts the count. No test drives this today |

**Rule 3.**

- **LLR-300** loses only clauses that move to LLR-564, and gains only
  clauses SR-229 states: admission with the guard off "proceeds without
  reading or writing guard state"; a claim from a latched holder refuses;
  each refusal names the recovery action. The hook's input and answer are
  the observation path SR-229's rationale chose ("a latched single-holder
  admission boundary ... every claim must remain protected when an event is
  missed").
- **LLR-564** against SR-237: denying a main session's launches and telling
  it the close-down is "starting no model work inside the window except an
  adjudication needed to bring an active lane to that point, ... preserving
  each claimed lane at its committed pause point". The wrap-up adjudication
  is named in the close-down text. The window check is a launch script's
  "no model starts".
- **TC-317 and TC-339, against LLR-300, LLR-564, LLR-140 and their SRs:**
  - TC-317's "hooks act at any dial" and denials are LLR-564's, and its
    hook command-line clause is now LLR-300's.
  - TC-317 also names IF-272 and IF-273 for the lane worktree's locking,
    which is LLR-270's. It verifies neither, so it names them where it
    differs from its rows (left as is, §4).
  - TC-316's in-window latch stays LLR-300's.

### 2.6 TC-317 and TC-339, amended

**TC-317:**

- `verifies` becomes `["SR-156", "SR-229", "LLR-300", "LLR-140", "LLR-564",
  "IF-271", "IF-272", "IF-273", "IF-274", "IF-275"]`. That is a routed
  change, owed.
- `method` and `expected` are unchanged. They name no code, and each clause
  is driven by a test in their evidence.

**TC-339:**

```toml
[test.TC-339]
verifies = ["SR-229", "LLR-300", "LLR-564", "IF-271", "IF-274", "IF-275", "SR-237"]
method = "Exercise claims and hooks during blackout with the context guard off, and the hooks once with it on. Exercise quote-aware shell reading, PowerShell assignments to a variable (plain, typed, scoped, comma list, compound operator) with command, quoted and variable right-hand sides, here-document and here-string bodies, and unreadable-line denial. Assert every session start inside a window provides the close-down instruction and, for each main session, its first monitored event in that window and every twentieth thereafter provide it, a second session and a later window each counted afresh; assert that the route registry supplies model-CLI names and that the window check exits nonzero inside a window."
expected = "Claims refuse on both routes and hooks deny only declared main-session launch forms. Quote-aware words, PowerShell assignments to a variable whose right-hand side runs a model are denied; here-document and here-string bodies and quoted or variable right-hand values are allowed; unreadable shell input is denied. The close-down instruction appears at every session start inside a window and, for each main session, at its first monitored event in that window and every twentieth thereafter, counted per session and per window, and with the guard on it replaces the drain instruction; it names each lane's handoff obligation, instructs no relaunch before the session ends, and model-CLI names follow the route registry. The window check exits nonzero inside the window."
```

The other cells are unchanged. The text moves:

- `SessionStart` becomes "session start" (rule 1);
- it gains the guard-on run, the per-session and per-window count, and the
  window check (each driven by a test it names: the re-tagged test, N37,
  and the window-check test already tagged TC-339).

TC-316, TC-315, TC-345 and TC-370 are not touched.

---

## 3. Cluster 3: IF-075's row

### 3.1 What IF-075 carries, and who reads it

**The two calls (the contract in `trace.py`).** `reaccept_model` is "the
ONE computation of what a spine row owing an operator act looks like
against its copy": per requirement, the chain rows, each row's changed
cells before and after, and the baselines. It returns structured entries
"so every renderer consumes this model and none re-derives it". Its parts:

- `snapshot=None` falls back to the first-acceptance arm alone;
- "an EMPTY model is a real answer";
- its sibling, `assumption_owing_model`, gives each owing assumption and
  surrogate as (id, why, moved cells, chain), "an empty list is again a
  real answer".

**Requestors:**

- CMP-008: the first-acceptance brief (`adjudicate_brief`) and the
  amendment brief (`amendment_brief`), the judging briefs;
- CMP-009: the operator's open-items page.

The operator's re-acceptance brief is the owner's own renderer.

**What rows state today:**

- LLR-484 (SR-178): the link arm, "as it lists a row whose accepted text
  moved", and the three cell groups.
- LLR-273 (SR-178, SR-146): the stamps.
- LLR-272 (SR-157): that a row with no Status owes a first acceptance.
- LLR-259 (SR-139): the released and held split.
- LLR-118 (SR-049): that the page reads the model, never re-derives.
- LLR-271 (SR-178): the owing rule for needs and assumptions, and that the
  page reads "the one model" the assumption section renders.
- LLR-240 (SR-203): the assumption chain.

**What no row states:**

- the model as the one computation;
- its first-acceptance arm for spine chains;
- the entry kind;
- which rows an entry lists;
- the no-record and absent-requirement answers;
- the empty answer;
- for the assumption call: the chain and the empty list.

### 3.2 The row: one new `Drafted` row, LLR-565, under SR-146 and SR-203 (D8, D9)

**The parent, argued.**

- **SR-146** ("every prompt the delivered loop launches ... a shipped,
  reviewable file with strictly filled slots"; "an unknown or unfilled slot
  is a refusal and an attended render writes no brief") is the parent of
  the spine half. The model is the evidence the judging briefs fill their
  rows slot from, and an empty model is what leaves that slot unfillable,
  so the brief refuses rather than renders hollow. SR-146 is already the
  briefs' evidence parent: LLR-167, with the briefs' derivations, sits
  under it, and LLR-273 states a property of this very model under it.
  TC-161, the naming case, verifies SR-146.
- **SR-203** ("the delivered acceptance brief shall present each assumption
  and surrogate awaiting acceptance with the requirements citing it, the
  needs it serves, the crossings ..., the test cases ..., and its
  falsifier"; "a brief for a batch holding no assumption or surrogate is
  unchanged") is the parent of the assumption half. That model is exactly
  that presentation's data, and its empty list is the unchanged brief.

**Why it cannot exceed them.**

- The row states the model only as what those briefs compose from:
  - the judging briefs' rows (SR-146);
  - the acceptance brief's assumption section (SR-203).
- It claims neither the operator's page nor the operator's re-acceptance
  brief; LLR-118, LLR-259 and LLR-271 state those.
- Listing a row that awaits its first acceptance is the first-acceptance
  brief's own question under SR-146, and SR-203's "awaiting acceptance". It
  is not a report of moved text, so it does not meet SR-178's "a row below
  acceptance has no claim to fall from and is not reported", which is why
  slice 4 found LLR-484 could not take it.
- The moved rows are LLR-484's arm, pointed at rather than restated.

**Rejected parents:**

- **SR-178:** slice 4's finding; the first-acceptance arm would read as a
  report it excludes.
- **SR-140:** it records acceptances, and its rationale assigns "REPORTING
  text that has moved away from the record" to SR-178. The model reads the
  record; it does not record.
- **SR-157:** the traceability verdict; nothing here is a finding.
- **SR-139:** acceptance authority; LLR-259 already takes the model's use
  there.

**Why a new row and not LLR-271 for the assumption call (D8, departing
from the spec's leaning, "beside LLR-271").** Linking LLR-271 touches it,
and then the whole row owes the three rules:

- **Rule 3.** LLR-271 states, under SR-178 alone, that "a Drafted row, a
  row with no status cell" owe an act. That is the clash slice 4 found for
  LLR-484, which a re-acceptance would put before a sitting again.
- **Rule 2.** The mapping pass found eight of LLR-271's fourteen clauses
  not driven by its own test cases (TC-269, TC-448), or only partly
  driven:
  - the general form over any tiers, driven only by TC-161's tests;
  - the section outside the collapsed block;
  - the brief's full cells for an undrifted need;
  - "nothing when none owes", driven only by TC-235's golden;
  - the freshness window held open while a need owes, driven by nothing;
  - the act naming a need;
  - the unanchored rule, driven only by TC-167's test;
  - the page and brief agreeing.
- **A clause the brief itself contradicts.** LLR-271's "an act that does
  not name a drifted need ... leaves it at its recorded text and names it
  owed" sits against the brief's own sentence, "until then an act copying
  the needs registry is refused" (`trace.py`). It also sits against the
  markdown needs file's refusal (TC-297).

Re-cutting LLR-271 is larger than the assumption call it would cover.
LLR-565 states that call in one sentence, pointing at LLR-271's owing rule
and LLR-240's chain. The spec's alternative stays open to the coordinator
(D8).

**Narrowed to the code (D10).**

- The first-acceptance brief takes from the model *which requirements'
  chains owe a first acceptance*. It then re-walks each chain itself
  (`spine_chain`) and marks a row as the question by `Drafted` alone. So it
  does not mark a row with no Status, which the model counts as owing.
  That is found, not fixed (§8).
- The amendment brief takes its *chained moved rows* from the model, and
  its removed rows from the record's own removed-rows reader.
- Neither "never re-derives" nor "the entries marked a first acceptance"
  is claimed. The second is unobservable, since an entry marked a
  re-acceptance holds no Drafted row, so rule 2 cuts it.

### 3.3 LLR-565 and TC-664, new, in full

```toml
[design.LLR-565]
sr_refs = ["SR-146", "SR-203"]
title = "What owes an acceptance act is computed once, as the model the judging and acceptance briefs compose their rows from"
detail = "The acceptance model is the one computation of the spine rows owing an act, measured against their recorded copies, and the judging briefs compose their rows from it: the first-acceptance brief takes from it the requirements whose chains owe a first acceptance, and the amendment brief its chained moved rows. It gives one entry per requirement whose chain, the requirement with every design row beneath it and their test cases, holds a row owing an act: a row reading Drafted, or carrying no status, owes its first acceptance, even under an accepted requirement that has not moved; a row claiming acceptance whose accepted cells or adjudicated links moved from its recorded copy owes a sitting, as LLR-484 states. An entry is marked a first acceptance when the requirement or any row of its chain owes one, and a re-acceptance otherwise. Measured against an existing record, an entry lists only the rows of its chain that moved or owe: a changed row with its moved cells before and after in LLR-484's three groups, a row the requirement's recorded chain lacks as added, a recorded row the live registry no longer carries as removed, and a row owing its first acceptance with no cell moved as drafted. With no record at all nothing is compared, so only a row owing its first acceptance lists a chain, and the entry states that the repository has accepted nothing and lists every row of the chain; a listed requirement the existing record lacks is stated as awaiting its first acceptance, every row of its chain listed. Each entry carries the stamp of each spine registry's recorded copy (LLR-273). Beside it, the assumption model gives each assumption and surrogate the owing rule lists (LLR-271) with its identity, why it owes, its moved cells and the chain LLR-240 states, and the acceptance brief's assumption section renders that model. Either model empty is an answer, not a failure: nothing is owed, and a judging brief whose scope it leaves empty refuses, naming that scope (LLR-167)."
rationale = "A second derivation of what is owed would let two briefs disagree about which rows a session judges or an operator accepts; computing it once, as data, leaves each brief to render the same answer, and keeps an empty answer distinguishable from a failed one, so a brief with nothing to judge refuses rather than renders hollow. A row awaiting its first acceptance is listed beside a moved one because a first acceptance is the brief's own question, not a report that text moved, which LLR-484 states for the moved rows."
test_refs = "TC-664"
status = "Drafted"
phase = "6"
constrains = ["IF-075"]
```

```toml
[test.TC-664]
verifies = ["SR-146", "SR-203", "LLR-565"]
level = "Unit"
method = "Read the acceptance model over requirement, design-row and test-case rows with no recorded copy and with one: a Drafted design row two levels below an accepted requirement, a test case with no status, an accepted requirement whose text moved, a design row whose adjudicated link alone moved, a row added to and a row removed from a recorded chain, a Drafted row identical to its recorded copy, a requirement the existing record lacks, an accepted chain with nothing moved, and a tree where nothing owes. Read the assumption model over an owing assumption and surrogate and over none. Compose the first-acceptance and amendment briefs over the model, and again once every scoped row is settled."
tier = "Full"
expected = "Each owing chain is one entry under its requirement, marked a first acceptance when a row of it owes one and a re-acceptance otherwise; against the record an entry lists the changed row with its moved cells, the added, removed and drafted rows, and no unmoved row that owes nothing; with no record only the chains owing a first acceptance are listed, each stating that nothing has been accepted and listing every chain row; the requirement the record lacks is stated as awaiting its first acceptance with every chain row; each entry carries each registry's recorded-copy stamp; the assumption model gives each owing row its identity, why, moved cells and chain, and nothing when none owes; the first-acceptance brief shows the chain the model names and the amendment brief the moved row, and once every scoped row is settled each refuses naming its scope."
automated = "Yes"
status = "Drafted"
phase = "6"
```

The `evidence` cell is generated. `tier` is Full because some of the tests
it names sit in slow modules (`test_trace_briefs`, `test_snapshot_readers`,
`test_adjudicate_brief`).

**LLR-565's clause accounting** (every test listed gains the tag
`Implements: TC-664`; re-tags are traced changes):

| Clause | Driven by |
|---|---|
| the judging briefs compose from it: first-acceptance chains, amendment moved rows | `test_adjudicate_brief.py::test_the_first_acceptance_brief_carries_the_WHOLE_CHAIN` (TC-161); `test_amendment_brief_links.py::test_the_brief_shows_each_moved_link_beside_its_accepted_cells` (TC-161) |
| one entry per requirement, chain through grandchildren and test cases | `test_requirement_tree.py::test_the_re_acceptance_model_owes_a_drafted_grandchilds_first_acceptance` (untagged today); `test_routed_link_owed.py::test_the_model_lists_the_moved_chains_and_not_the_unjudged_one` (TC-571); `test_trace_briefs.py::test_reaccept_brief_never_labels_a_drafted_rows_cells_accepted` |
| Drafted owes, under an accepted unmoved requirement too | `test_trace_briefs.py::test_reaccept_brief_owes_a_drafted_llr_under_an_accepted_undrifted_sr`, `::test_reaccept_brief_stays_silent_for_an_accepted_undrifted_chain` (its negative) |
| no status owes | `test_snapshot_readers.py::test_a_row_missing_its_status_or_phase_cell_is_an_integrity_finding` (TC-270) |
| moved accepted cell or link owes a sitting | `test_trace_briefs.py::test_reaccept_brief_shows_before_after_and_added_rows`; `test_routed_link_owed.py::test_a_link_moved_alone_puts_its_chain_in_the_model` (TC-571) |
| marked a first acceptance or a re-acceptance | the first: `test_requirement_tree.py` test above. The re-acceptance kind is asserted on no model today: **new** N39 |
| against a record: changed, added, removed, drafted; an unmoved row left out | changed and added: `test_trace_briefs.py::test_reaccept_brief_shows_before_after_and_added_rows` (which also shows unmoved rows emit nothing). Removed: `::test_a_released_rungs_re_acceptance_renders_its_diff_in_the_collapsed_block`. Drafted with no cell moved is driven only by the live-census test, which goes vacuous once TC-532 is accepted: **new** N40 |
| no record: first-acceptance arm only, "accepted nothing", every row | `test_trace_briefs.py::test_a_brief_with_no_assumption_owing_is_byte_identical_to_the_golden` (the golden holds the reason and whole rows); `::test_reaccept_brief_empty_when_nothing_is_modified` (no record, all accepted: nothing listed) |
| requirement the record lacks: awaiting its first acceptance, every row | **new** N41; no test asserts it today |
| each registry's copy stamp | `test_snapshot_readers.py::test_the_operators_brief_and_open_items_name_each_registrys_own_copy` (TC-271) |
| assumption model: identity, why, moved cells, chain; the section renders it | `test_open_items_assumptions.py::test_the_page_renders_the_briefs_model_and_counts_it` (TC-448: the model's ids are the brief's headings); the chain's contents and the moved cells read off the model itself: **new** N42 |
| either model empty is an answer; a judging brief's scope refusal | spine: `test_trace_briefs.py::test_reaccept_brief_empty_when_nothing_is_modified` (exit 0, the nothing-owed lines) and `test_adjudicate_brief.py::test_the_first_acceptance_brief_REFUSES_once_the_rows_are_ruled` (TC-161). Assumption: **new** N42 (an empty list over none owing) |

TC-161 keeps naming IF-075 (§4).

---

## 4. The naming cases and the repeat check (Done-when 2)

The strict repeat check reports a name only when **every** design row and
requirement the case verifies constrains it (`coherence.repeat_findings`).
No requirement constrains anything, and each naming case verifies at least
one requirement:

| Case | Names | Verifies | Repeats? |
|---|---|---|---|
| TC-161 | IF-075 | SR-146, LLR-167 | no: SR-146 constrains nothing |
| TC-316 | IF-274, IF-275 | SR-229, LLR-300 | no: SR-229 |
| TC-317 | IF-271 to IF-275 | SR-156, SR-229, LLR-300, LLR-140, LLR-564 | no: the SRs, and LLR-140 constrains none of them |
| TC-339 | IF-271, IF-274, IF-275 | SR-229, SR-237, LLR-300, LLR-564 | no: the SRs |

TC-267 (IF-273) and TC-317 (IF-272 and IF-273) stay as they are: with
cluster 1 moved to WI-1090 (revision 2, D1), they remain those two
interfaces' only reach, and WI-1090 settles them.

**No strip is owed, and none is made (D11).** A strip of a name that does
not repeat would be a routed change to an accepted case for no finding.
After the build, the coverage line should read:

    interface coverage: 239 interface(s): 237 through a constraining design row, 0 through a constraining requirement, 2 through a naming test case, 0 by observation alone, 0 unreached

The two through a naming test case are IF-272 and IF-273. This figure is
predicted, not measured; the Deliverable quotes the measured line.

---

## 5. Every row change and the acts owed

| Row | Change | Cells | Act owed |
|---|---|---|---|
| LLR-300 | amended (`Accepted`) | `detail`; routed `constrains` gains IF-271, IF-274, IF-275 | re-acceptance (MEANING: clauses moved to LLR-564 and gained) and the link |
| LLR-564 | new (`Drafted`) | all | first acceptance |
| TC-317 | amended (`Accepted`) | routed `verifies` gains LLR-564 | the link |
| TC-339 | amended (`Accepted`) | `method`, `expected`; routed `verifies` gains LLR-564 | re-acceptance and the link |
| LLR-565 | new (`Drafted`) | all | first acceptance |
| TC-664 | new (`Drafted`) | all | first acceptance |

That is six rows, one sitting (LLR-270 left with cluster 1, revision 2's
D1). No status is flipped and no snapshot is taken. The other rows touched
change only in their generated `evidence` cells, a traced cell that is not
routed:

- **New and re-tagged tests:** TC-339 (N37 and the re-tag). TC-317 gains an
  assertion (N38), which adds no test.
- **Re-tags:** TC-161, TC-235, TC-252, TC-270, TC-271, TC-448 and TC-571
  keep their tags; each re-tagged test gains TC-664 beside them.

The registries change, so the hook's view regeneration runs
(`trunk_step.py --root . --regen`) before each cluster's commit. No shipped
file changes, so no RESYNC entry is owed.

---

## 6. The tests, by module, red first

Each test or assertion below pins a behaviour the code already has, so none
can be red on the base tree. Each is shown red against a one-line breakage
of the code it pins, by a scratch runner outside the repository: a
byte-exact replace, one node run, then restore and `git status` clean. The
failing line goes in the Deliverable (D12; WI-1071's D1, slice 4 §7). No
shipped code changes.

**Cluster 2:**

- N37 `test_the_close_down_count_is_kept_per_session_and_per_window` (in
  `tests/test_blackout_window.py`, smoke, TC-339). Breakage: the cadence
  key losing its session.
- N38: an assertion in
  `test_coordinator_guard.py::test_the_crossing_replys_claim_refuses_with_no_hook_run`
  (TC-317) that the latched refusal names the close-out and the relaunch
  request. Breakage: the latched refusal's recovery sentence removed.
- Re-tag: `test_blackout_window.py::test_reopening_the_same_session_with_both_drains_needs_the_operators_clear`
  gains TC-339.

**Cluster 3: a new module, `tests/test_acceptance_model.py`** (smoke,
in-process, `Implements: TC-664`):

- N39 `test_an_entry_with_no_row_owing_a_first_acceptance_is_a_re_acceptance`.
  Breakage: the kind always "accept".
- N40 `test_a_drafted_row_unchanged_since_its_record_is_listed_as_drafted`.
  Breakage: `or drafted` dropped from the listing gate.
- N41 `test_a_requirement_the_record_lacks_awaits_its_first_acceptance_with_every_row`.
  Breakage: the absent requirement compared as present.
- N42 `test_the_assumption_model_gives_each_owing_row_its_chain_and_nothing_when_none_owes`.
  Breakage: the empty early return removed.

The fourteen existing tests named in §3.3's table gain `Implements: TC-664`.

**The modules run** (brief rule 5): every module holding a test tagged with
a test case touched:

- the TC-317 and TC-339 modules: `test_coordinator_guard`,
  `test_coordinator_guard_e2e`, `test_blackout_window`, and
  `test_session_keep` (one of its tests carries TC-317; it is run, not
  changed);
- the TC-664 modules: `test_acceptance_model`, `test_requirement_tree`,
  `test_routed_link_owed`, `test_trace_briefs`, `test_snapshot_readers`,
  `test_adjudicate_brief`, `test_amendment_brief_links`,
  `test_open_items_assumptions`;
- `tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`,
  `tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py`, and the
  evidence check.

They run with `-n 6`, with `--basetemp` under `D:/rt1088`. After each
cluster I run `trace.py --root . --strict` and `check_trajectory.py --root .
--strict`, then `run_menu.py smoke` once at the end.

**Smoke membership.** The tier holds 4,070 tests of `max-tests = 4235`. The
new smoke items come to five (cluster 1's estimated 42 left with it,
revision 2's D1):

- cluster 2: N37, one; N38 is an assertion and adds no item;
- cluster 3: N39 to N42, four.

That makes about 4,075, under the cap, so no re-stamp is expected. If the
measured count crosses it, the stamp is re-taken at about 4% over the
count, with the reason (brief rule 16).

---

## 7. Commits

1. **The plan, revision 1** (`54a0bc559`).
2. **The plan, revision 2, and the spec narrowed** to the four interfaces,
   with cluster 1's move to WI-1090 noted (revision 2, D1).
3. **Cluster 2:** LLR-300, LLR-564, TC-317, TC-339, N37, N38 and the
   re-tag; the ids bumped.
4. **Cluster 3:** LLR-565, TC-664, `tests/test_acceptance_model.py` and the
   re-tags; the ids bumped.
5. **The close-out:** the Deliverable, the move to complete, `specref`
   cleared, `check_docs`, and the log fragment.

Cluster 1's commit left with it for WI-1090.

Each commit is preceded by the view regeneration, and each passes the hook.

---

## 8. Decisions for the coordinator

Revision 1's list, kept as asked. The coordinator's answer to each is at the
top, under "Revision 2: the coordinator's rulings".

- **D1. Cluster 1 is a full in-place rewrite of LLR-270, at its measured
  size** (§1.2): a scrubbed `detail` of 12,711 characters (the live one
  holds 11,429), all 81 clauses kept with seven narrowed, seven gains, 36
  new tests or assertions, and six re-tags. The alternative is to take cluster 1 out to its own work item;
  clusters 2 and 3 do not depend on it.
- **D2. LLR-270 stays one row** (the keep operation, as its rationale
  argues). A split would re-cut its eight test cases. The risk: a sitting
  returns it on "one obligation".
- **D3. LLR-270's seven narrowings** (C10, C19, C33, C37, C59, C64, C70)
  are MEANING changes for the sitting. Each states less than the live row,
  to match the code.
- **D4. LLR-270's gains:** the adjudication's no-scope condition; IF-272's
  fallback to the root (I1); IF-273's directory creation and lock-file
  deletion (I3), the busy refusal naming the lock file (I4) and the lease
  among its users (I5); the act brief's template among the governing
  inputs; a range check named beside the type check (C2).
- **D5. LLR-300 is re-cut:** the blackout pause moves to a new LLR-564
  under SR-237. LLR-300 keeps its id, title, parents and the admission fact,
  including the blackout claim refusal. Nothing is retired. TC-317 and
  TC-339 gain LLR-564 (routed); TC-339's text is scrubbed and extended.
- **D6. No finer cut of LLR-300** (§2.2).
- **D7. LLR-300's gains:**
  - the claim refusal's answer, its guard-off arm, its latched arm, and
    each refusal's recovery action;
  - the hook's one-event read;
  - **IF-274's parse-failure answer, stated and tested**;
  - the answer's one line, printed only when there is something to add.
- **D8. IF-075's row is a new LLR-565 stating both calls, and LLR-271 is
  not linked.** This departs from the spec's leaning, "beside LLR-271". The
  reason: touching LLR-271 re-opens the SR-178 clash slice 4 found, and
  eight of its clauses not driven by its own test cases, one contradicted
  by the brief's own text. The alternative, LLR-271 linked and re-cut, is
  the coordinator's to choose.
- **D9. LLR-565's parents are SR-146 and SR-203** (§3.2). SR-178, SR-140,
  SR-157 and SR-139 are rejected.
- **D10. LLR-565 claims neither the operator's page nor the operator's
  brief,** and narrows the first-acceptance brief to the requirements it
  takes from the model. The brief marks rows by Drafted alone, so a row
  with no Status is never marked as its question (found, not fixed).
- **D11. No naming case is stripped.** Each also verifies a requirement
  that constrains nothing, so none repeats (§4).
- **D12. Red first:** each new test of an existing behaviour is shown red
  against a one-line breakage, and the failing line is quoted in the
  Deliverable.
- **D13. TC-664's new tests go in a new smoke module,**
  `tests/test_acceptance_model.py`. Smoke membership reaches about 4,117 of
  4,235.
- **D14. Re-tags rather than test-case text amendments** for LLR-270's
  test cases and TC-664's existing drivers. This is the slice-3 and slice-4
  pattern; their texts state fewer observables than their rows.
- **D15. Rule-1 vocabulary in LLR-270:** the agent guides, the process
  configuration and the skill directories are paraphrased; the runner
  executables (claude, codex, opencode), the family values and the
  Predecessors and Supersedes cells are kept as vocabulary.

**Found, not fixed** (for the coordinator to file or close):

1. The first-acceptance brief marks a chain row as the question by `Drafted`
   alone (`adjudicate_brief`), so a row with no Status, which the model
   counts as owing, is never marked.
2. The re-acceptance brief tells the reader that "an act copying the needs
   registry is refused" until a drifted need is ruled (`trace.py`). The
   act in fact leaves it owed on the TOML needs registry.
3. A failed record write leaves its temporary file (`_write_whole` has no
   cleanup).
4. Stale code text in `session_keep.py` and `session_service.py`:
   - IF-248's contract says the keep-warm lease retires a session with no
     last use; it retires only due sessions, which have one.
   - `KeepWarmer`'s docstring says the ping's log is committed; it is
     spooled from the primary checkout.
   - "The run's end" is an exit handler (`atexit`), so a raise there does
     not change the exit status.
5. IF-247 and IF-248 stay on LLR-290's partial statement (slice 3 §6
   item 5). LLR-270 states both but is not linked to them here, which is
   outside this item's six. Revision 2: this item also goes on WI-1090's
   list.
6. LLR-271's eight undriven or partly driven clauses (§3.2), if D8 stands.
