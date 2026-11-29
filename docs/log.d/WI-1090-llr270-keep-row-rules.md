## 2026-11-29 — WI-1090: LLR-270, the keep operation's design row, is rewritten under the row rules and constrains IF-272 and IF-273

Built on `maint/wi-1090` (cut from `refactor_again` at `87131a323`) under
the plan `docs/plans/WI-1090/plan.md`, revision 2. Revision 1 was the plan
alone (`efbb4037a`). The coordinator approved it as proposed (D1 to D13),
and revision 2 records that. The spec's Deliverable holds the per-item
record, the red-first lines and the acts owed.

- **LLR-270 stays one row, amended in place** (D1), opening with its one
  obligation. It now constrains IF-272 and IF-273, and its text states
  each contract: the output directory's fallback to the root, and the
  directory lock's creation, exclusive file, two-minute take-over,
  access-denied retry, busy refusal naming the lock file, and deletion.
- **Rule 1:** every code name scrubbed; the runner executables, family
  values, work-registry cells, `.git`, the reset-reason values and
  SR-239's audit columns are kept as vocabulary.
- **Rules 2 and 3:** all 81 clauses kept, none cut, seven narrowed to the
  code (C10, C19, C33, C37, C59, C64, C70, MEANING), and the gains listed
  in the Deliverable, among them C82 to C85 and five half-closed
  conditions given their other side. WI-1088's gain naming the
  coordinator's lease among the lock's users was dropped (D4).
- **The fourteenth sitting's rule** (a row is judged by its test cases'
  text): TC-266, TC-267, TC-268, TC-329 and TC-351 are amended in text
  (D5), each rewritten under the three rules, so every LLR-270 clause is
  stated by a case and asserted by a test it names. TC-322, TC-341 and
  TC-364 are unchanged.
- **Tests:** 40 new tests or assertions (N1 to N40), each red first
  against a one-line breakage; about 45 existing tests re-tagged.
- **Coverage:** `interface coverage: 239 interface(s): 239 through a constraining design row, 0 through a constraining requirement, 0 through a naming test case, 0 by observation alone, 0 unreached`.
  No naming case was dropped: neither TC-267 nor TC-317 repeats.

  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="30009f464" -->
- **Acts owed** (one sitting): re-acceptance of LLR-270 (MEANING, with
  its `constrains` link) and of TC-266, TC-267, TC-268, TC-329 and TC-351
  (MEANING). No status moved, no snapshot, no id minted, no RESYNC entry.
- **IF-247 and IF-248 stay unlinked** (D7): IF-248's contract body is
  stale on the keep-warm lease (for F-5's migration); IF-247 could be
  linked in a later row.
- **Byte deltas on budgeted files:** none.

**Review round 1** (over 87131a323..1e26b56e6): OpenAI Sol (gpt-6.1-sol, low, via codex exec) VERDICT: CHANGES-REQUESTED findings=2 (both test-determinism MINORs, fixed in a97941c15); Gemini Hydrogen (prose) VERDICT: APPROVE findings=0.

- **N24** (`test_markers_fold_in_publication_order`) searched 1,000
  candidate hashes for a publisher whose marker name sorted below a random
  lease holder's, so `next()` could raise with the code correct. **Fix:**
  the call's lease holder and the retirement's publisher are fixed
  (`adjudicate:the-call`, `scope-retire:later`), chosen so the
  retirement's marker name sorts before the bookkeeping's though it is
  published after; the test asserts that order before relying on it. It
  still proves the markers fold in publication order, not name order.
- **N39** (`test_the_run_end_waits_out_a_ping_still_in_flight`) released
  the ping on a 0.3-second timer, which could fire before the run's end
  began to wait. **Fix:** the ping's runner waits on an event the run's
  end sets from inside its join, so the ping can finish only once the
  wait has begun; the test asserts the ping was alive when the wait began
  and that its recording landed after it. No sleep-based timing.
- **Red again against the original breakages:** markers folded by name,
  `assert (10 == 30)`; the run's end joining for 0 s, `assert [] == [True]`.
- **Determinism:** the two tests run 20 times in a shell loop (no repeat
  or random-order plugin is installed): `20 runs of the two fixed tests:
  20 passed, 0 failed`.
- **Tests:** `tests/test_session_keep.py` whole, `213 passed in 28.00s`;
  `run_menu.py smoke` once: the coverage line as above, `check_trajectory:
  clean (1089 work item(s), 964 done (89%), 37 cancelled, graph acyclic).`,
  `check_docs: OK - 3791 doc(s), 3874 intra-repo link(s), 0 broken.`,
  `check_resync: OK, no shipped path changed`, `4129 passed, 3 skipped,
  16 warnings in 124.91s (0:02:04)`, `smoke exit 0` (the CPU warning,
  723.2 s against 540, is warn-only as before).
- Only the two tests changed: no row, tag or evidence cell moved, and no
  act is added.

**Review round 2** (narrow, over 1e26b56e6..c9308bf6e): OpenAI Sol VERDICT: CHANGES-REQUESTED findings=1 (N39's red made deterministic, fixed in 753417174).

- **The finding:** round 1's join wrapper released the ping before
  calling the real join, so under the zero-second breakage the ping could
  still finish in time and the broken code pass.
- **The fix:** the wrapper releases the ping only for a real wait (a
  timeout of None or above 0). For a zero timeout the ping stays blocked,
  so the run's end returns before any recording. Cleanup, in a `finally`
  after the assertions, releases the ping and joins its thread.
- **Red against the zero-second breakage,** every time: `assert [] ==
  [True]`; `20 runs of N39 under the zero-second breakage: 20 red, 0
  green` (the code restored after, `git status` clean of it).
- **Green:** `20 runs of N39: 20 passed, 0 failed`;
  `tests/test_session_keep.py` whole, `213 passed in 28.02s`.
- Only the one test changed; no row, tag or evidence cell moved.
- **Review round 3** (narrow, over c9308bf6e..dce205dd0): Sol APPROVE, findings=0.
