+++
id = "WI-1090"
title = "LLR-270, the keep operation's design row, is rewritten under the row rules and constrains IF-272 and IF-273"
workstream = "requirements"
specref = ""
sr_refs = ["SR-157", "SR-227", "SR-238", "SR-239"]
needs = ["WI-1088"]
buildtier = "strong"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1090`, cut from `refactor_again`
at `87131a323`, with the commit hooks on, under the plan
`docs/plans/WI-1090/plan.md`. Revision 1 (`efbb4037a`) was the plan alone.
The coordinator approved it as proposed on 2026-11-29 (D1 to D13), and
revision 2 records that. No status moved, no snapshot was taken, no id was
minted, no shipped file changed (so no RESYNC entry), and no
`Contract IF-NNN:` body was edited. There is no decisions record: LLR-270
states every choice.

Commits, one per clause group (plan §9). In each, LLR-270's text is the
plan's for the groups reached and the live text for the rest, so every
part a commit states has its tests in the same commit:

- `efbb4037a`: the plan (revision 1).
- `9dcaabce2`: the runtime directory and the directory lock. LLR-270
  constrains IF-272 and IF-273; its title, rationale and test-refs cell
  change; the plan's revision 2.
- `182a06b35`: configuration, coverage and planning; TC-266 amended.
- `6dd13987b`: markers, lease, blackout, pre-launch rules, launch and
  bookkeeping; TC-267 and TC-329 amended.
- `0d0a746fc`: keep-warm; TC-268 amended.
- `30009f464`: review; TC-351 amended, LLR-270 complete.
- The commit after it: this close-out.

**1. IF-272 and IF-273 are named by a constraining design row (Done-when
1).** LLR-270's `constrains` cell is `["IF-272", "IF-273"]`. Its text
states what each contract carries:

- IF-272: the output directory is in the parent of the git common
  directory when that is named `.git`, and in the root given otherwise
  (git gives no answer, or the root is in no repository).
- IF-273: the lock creates its directory, holds a lock file created
  exclusively and deletes it when its holder leaves; a lock file older
  than two minutes is taken over and a younger one is held; a create
  refused as access denied is retried as held; past the wait it is refused
  as busy, naming the lock file and, after an access refusal, that
  refusal; any other refusal is raised after one attempt.

Each clause is driven by a test TC-267 names: N6 (the fallback, two
cases), N7 (the store lock is that lock on the store), N9 (taken over, or
held), the three lock-create tests (TC-267 already), and the store-lock
and primary-checkout tests, re-tagged.

**2. LLR-270 obeys the three row rules (Done-when 2).** One row, amended
in place (D1), opening with its one obligation. Its 11,429-character
`detail` is now the plan's 13,988-character text (§8.1), and the registry
was checked equal to the plan's blocks for LLR-270 and the five cases.

- **No code name.** Every function, constant, exception, flag and file
  name is replaced by the behaviour it names. Kept as vocabulary (D8):
  the runner executables, the family values, the Predecessors and
  Supersedes cells, `.git`, the reset-reason values, fresh and persisted,
  and SR-239's two audit columns.
- **Every clause kept** (81, none cut). **MEANING: seven narrowings,**
  each stating less than the live row, to match the code:
  - C10: one record per family, route, account and scope (the record's
    name hashes all four);
  - C19: the published kinds are a lease release, a bookkeeping, an
    abandonment and a scope retirement (the retirements decided under the
    lock are written directly);
  - C33: the keep-warm retires a *due* session after a window, and leaves
    a leased one to its holder;
  - C37: a version change drains only when both versions are known;
  - C59: a lease-only record is removed when a fold leaves it leaseless;
  - C64: the keep-warm is ticked on the dispatcher's polls;
  - C70: a ping's log is recorded as any call is, to the primary-checkout
    spool from the primary checkout.
- **Gains:**
  - I1, I3 and I4 (IF-272's fallback; the directory created and the lock
    file deleted; busy naming the lock file);
  - C82: the layer ships off (the template declares both reset percents
    0 and a fresh final reviewer);
  - C83: a mint's generation is one more than the record's last;
  - C84: a leased due session's skipped ping names the holder;
  - C85: each keep-warm skip or hold is said once while it stays true;
  - an adjudication is covered only with no review scope;
  - a value outside its range, as well as its type, reads as its default;
  - the unretained call's reason names what holds the lease;
  - the act brief's template among the governing inputs, one identity for
    every retained class, and nothing added by a class with no template;
  - a refused preparation leaves the record as it was, and the ping
    resumes the record's session;
  - an empty scope names the route's adjudicator record;
  - the reviewer reader's final-reviewer word;
  - the five half-closed conditions closed: a younger lock file is held;
    with the same-artifact reset off, having judged the item retires
    nothing; before a launch an otherwise unchanged session stays active;
    an unknown runner version drains nothing; below the dial a session
    stays active.
- **Dropped from the plan's starting point** (D4): the coordinator's
  lease is not stated among the directory lock's users; IF-273's contract
  does not carry it, and LLR-300 and TC-317 hold the lease's locking.
- **Every clause driven by a test its test cases name, and stated in
  their text.** Five accepted test cases are amended in text (D5), each
  rewritten under the three rules (inherited code names scrubbed, every
  clause owned by a row it verifies, every clause asserted by a test it
  names):
  - TC-266: configuration, coverage, the off dials, the reviewer reader;
    the repository's own keys and values dropped (no row states them);
  - TC-267: planning, store, lock, markers, lease, blackout, pre-launch
    rules, launch, bookkeeping, contention; an unretained codex call's
    occupancy (LLR-290's) dropped, and "without weakening ordinary chain
    continuity" (no named test pairs it);
  - TC-268: keep-warm; "releases its lease" becomes "no lease remaining"
    (the code takes none), and the unended tree's call is recorded "over
    a clean trunk", not "to the spool";
  - TC-329: "family, route id and lease" becomes "family, route, account
    and lease";
  - TC-351: review, with the outcomes of its three drive-only clauses.

  TC-322, TC-341 and TC-364 are unchanged; each was checked against the
  reworded row and neither exceeds nor contradicts it. Re-tags (D6): 88
  tests now carry TC-267 (29 before), 8 TC-268 (5), 28 TC-351 (22); the
  `test_session_keep.py` module tag is unchanged.

**3. The coverage line (Done-when 3).** Measured on the final tree:

    interface coverage: 239 interface(s): 239 through a constraining design row, 0 through a constraining requirement, 0 through a naming test case, 0 by observation alone, 0 unreached

<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="30009f464" -->

No naming case is dropped (D9): TC-267 (IF-273) verifies SR-227 and
TC-317 (IF-272, IF-273) verifies SR-156, SR-229 and SR-237, none of which
constrains them, so neither repeats every row it verifies; the strict
repeat check reports nothing. LLR-270 joins the warn-only companion-cell
advisory (D12).

**4. The acts owed (Done-when 4)**, for automated adjudication, one
sitting:

| Row | Cells | Act |
|---|---|---|
| LLR-270 (`Accepted`) | `title`, `detail`, `rationale`; routed `constrains` gains IF-272 and IF-273; traced test-refs corrected | re-acceptance (MEANING: the seven narrowings and the gains above) and the link |
| TC-266 (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |
| TC-267 (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |
| TC-268 (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |
| TC-329 (`Accepted`) | `method` | re-acceptance (MEANING: the account) |
| TC-351 (`Accepted`) | `method`, `expected` | re-acceptance (MEANING) |

TC-322, TC-341 and TC-364 change only in their generated `evidence`
cells. No routed cell of a test case moved.

On the close-out tree, `trace.py --root . --strict` exits 0 with
`interfaces=239 interface-findings=0`, and `check_trajectory.py --root .
--strict` exits 0: `check_trajectory: clean (1089 work item(s), 964 done
(89%), 37 cancelled, graph acyclic).` (963 before this spec moved, as the
smoke run below read it).

**Red first.** Each new test or assertion was shown red against a
one-line breakage of the code it pins (a byte-exact replace, the node run,
the file restored byte for byte, `git status` clean after every run). One
failing line each:

- N1 (the same-artifact setting not read): `assert KeepConfig(co...iewer='fresh') == KeepConfig(co...iewer='fresh')`
- N2 (a boolean accepted; the range check dropped; the list check dropped; the minutes taken as written; the type check dropped): `assert (True == 0)`, `assert (150 == 0)`, `assert (-1 == 0)`, `assert (('a', 'm', 'e...'d', 'm', ...) == ('disposition...evidence-gap')`, `assert ('30' == 0)`, `assert (True == False)`
- N3 (the named-route check dropped; the no-scope check dropped): `AssertionError: assert not True`
- N4 (planning reading the store first): `AssertionError: an uncovered call read the store`
- N5 (the keep's, then the hold's, prepared launch given a default): `Failed: DID NOT RAISE TypeError`
- N6 (the fallback no longer the root; the fallback returning the common directory's parent): `assert WindowsPath('…/out') == (WindowsPath('…/root') / 'out')`
- N7 (the store lock given its own lock file): `Failed: DID NOT RAISE StoreBusy`
- N8 (the keep-warm lease taken without the store lock): `assert (Keep(family='ANTHROPIC', …, holder='keep-warm:x', …) is None)`
- N9 (the stale age set to never; the age check dropped): `session_keep.StoreBusy: …\store\.lock`, `Failed: DID NOT RAISE StoreBusy`
- N10 (a direct write to the record's path): `assert (True and [])`
- N11 (a fixed retirement id): `assert (2 == 2 and 'scope-retire:fixed' != 'scope-retire:fixed')`
- N12 (the stale-lease rule skipped for the keep-warm lease): `assert (Keep(family='ANTHROPIC', …, holder='keep-warm:x', …) is None)`
- N13 (the blackout check moved after the pre-launch rules): `assert ('' == '' and 'same-artifact guard' == 'blackout'`
- N14 (each of AGENTS.md, GEMINI.md, the process configuration and the second tool's skills dropped): `assert 'active' == 'draining'` (four times)
- N15 (the questions home for the amendment class only): `assert WindowsPath('…/prompts/spine-questions.md') in [WindowsPath('…/adjudicate-first-acceptance.template.md'), …` (and the combined class)
- N16 (any queued row counted): `assert '159f87a4-504...-cf32be0181c9' == ''`
- N17 (an ambient keep given an account home): `assert ('' == '' and {'AMBIENT_HOME': 'x'} == {}`
- N18 (the keep's family and tier taken from the caller): `assert ('STALE-FAMILY', 'stale-tier') == ('ANTHROPIC', 'strong')`
- N19 (the window not copied): `assert '' == 1000000`
- N20 (the timeout ignored): `assert 'active' == 'retired'`
- N21 (`>=` made `>`): `assert 'active' == 'draining'`
- N22 (the generation check dropped from the landing rule): `assert '' == 'store moved on'`
- N23 (the deferred generation taken from the record; the stale-lease rule run before the markers fold): `assert (0, 'pending') == (1, 'pending')`, `assert ('lease' not in {…} and 'retired' == 'active'`
- N24 (markers folded by name): `assert (10 == 30)`
- N25 (the release dropped from a bookkeeping that no longer lands): `assert 'lease' not in {'account': '', …}`
- N26 (the fold dropping any holder's lease): `assert {'account': '...tion': 1, ...} == {'account': '...tion': 1, ...}`
- N27 (the lockless fold treating a bookkeeping as a retirement): `assert [] == [('ANTHROPIC-ROUTE', '')]`
- N28 (the dispatcher's keep-warm tick call removed): `assert (1 == 1 and 0 >= 2)`
- N29 (the preparation without the store lock; a lease taken first; the prepared home dropped): `assert (None is None and [(False, False)] == [(True, False)]`, `… [(True, True)] == [(True, False)]`, `assert {} == {'CLAUDE_CONFIG_DIR': 'h'}`
- N30 (the wall changed; the prompt changed): `assert [(600, 'ack')] == [(300, 'ack')]`, `assert [(300, 'ackno...p-warm ping')] == [(300, 'ack')]`
- N31 (the run's end, then the tick, recording before the dirty check): `assert not [WindowsPath('…/out/sessions/spool/call_….log')]` (three cases)
- N32 (the range check dropped; the boolean check dropped; the read error no longer caught): `assert (101, 'persisted') == (0, 'fresh')`, `assert (-1, 'fresh') == (0, 'fresh')`, `assert (True, 'persisted') == (0, 'fresh')`, `PermissionError: [Errno 13] Permission denied: '…\docs\process.toml'`
- N33 (the scope exemption dropped from the same-artifact guard): `assert ('')`
- N34 (the adjudicator percent used for a scoped record): `assert 'active' == 'draining'`
- N35 (a decode error raised by the record reader): `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte`
- N36 (the stage not stored in the routing state): `assert '' == 'iteration'`
- N37 (the known-version check dropped, now and at the mint): `assert 'draining' == 'active'` (twice)
- N38 (the phase, then the claim, left out of the scope): `assert 'wi-1@aaaaaaa...aaa:iteration' == 'wi-1@aaaaaaa...W-A:iteration'`, `assert 'wi-1@base:REVIEW-A:iteration' == 'wi-1@aaaaaaa...W-A:iteration'`
- N39 (the run's end no longer waits on the ping): `assert ([] == [1]`
- N40 (the account dropped from the lease-only record): `assert (2 == 2 and 2 == 1)`

The runs' full output is in `D:/rt1090/breakage-s2.out` to `breakage-s6.out` (scratch, outside the repository).

**Tests run** (brief rule 5; `-n 6`, `--basetemp` under `D:/rt1090`):

- Every module holding a test tagged with a touched case (TC-266, TC-267,
  TC-268, TC-322, TC-329, TC-341, TC-351, TC-364, and TC-303 and TC-317,
  whose modules these are), with `tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`
  and `tests/test_dogfood_sync.py`, run together: `test_accounts`,
  `test_adjudicator_token`, `test_blackout_window`,
  `test_coordinator_adjudicate`, `test_coordinator_guard`,
  `test_coordinator_guard_e2e`, `test_dispatch`, `test_session_adapters`
  and `test_session_keep`. No script changed, so no other importer is
  owed.

      764 passed, 1 skipped in 1056.05s (0:17:36)

- `run_menu.py smoke`, once, at the end (both strict lints, the docs
  staleness check, the RESYNC check, then the smoke tier):

      interface coverage: 239 interface(s): 239 through a constraining design row, 0 through a constraining requirement, 0 through a naming test case, 0 by observation alone, 0 unreached
      check_trajectory: clean (1089 work item(s), 963 done (88%), 37 cancelled, graph acyclic).
      check_docs: OK - 3790 doc(s), 3874 intra-repo link(s), 0 broken.
      check_resync: OK, no shipped path changed (base 87131a3233a75b38817f9fdc8022c0d5f7a1b6fa)
      4129 passed, 3 skipped, 16 warnings in 117.39s (0:01:57)
      smoke exit 0

  The smoke tier holds 4132 tests (4084 at the base, 48 new), under
  `max-tests = 4235`, so no re-stamp. The run's CPU warning (687.6 s
  against `cpu-seconds = 540`) is warn-only and was already over at
  WI-1088's run (727.1 s); it is the audit's, not this lane's.
- Each commit's own runs (the modules it touched, then `trace.py
  --strict`) were green before the hook, and each commit passed the hook.

**Deviations from the plan:**

- N17 lives in `tests/test_session_keep.py` (smoke) rather than
  `tests/test_accounts.py`; it drives the same clause.
- N32 is a new parametrized test beside the existing reviewer test,
  rather than a parametrization of it.
- N11 retires two lanes' scopes: a second retirement of the same record
  never sees it live (the first's pending marker makes the lockless read
  skip it), so the fresh id shows across two retirements.
- N23 also asserts that a pending bookkeeping applies before expiry
  retirement on the next locked read, which TC-267 states.
- N35 has one case: a record file that is a directory reads as no record,
  but the next write of the record then fails, so it is no minting case.
- N15 runs over two classes; N27's first breakage (in the shared fold)
  broke the test's setup, and it was re-shown in the lockless fold only.
- Several tests were shown red against more than one breakage (N2, N3,
  N5, N14, N29, N30, N31, N32, N37, N38), one per case or path.

**Found, not fixed** (for the coordinator to file or close):

1. TC-322 names test functions in its text. Its "configuration" in the
   request is asserted by no test it names: the keep-request test's
   planning stub drops it. The case is not touched here.
2. The module tag on `tests/test_session_keep.py` names all of its tests
   for TC-266, TC-268 and TC-303, so those cases name tests driving
   clauses they do not state. Narrowing it is a re-tag of the module and
   of TC-303's naming.
3. IF-247 and IF-248 stay on LLR-290's partial statement (WI-1088's item
   5, carried). The `Contract IF-248:` body says the keep-warm lease
   retires a session with no last use; it retires only due sessions,
   which have one. For F-5's migration of the keep operation's bodies.
   IF-247 could be linked to LLR-270 in a later row, once its record
   fields are stated there.
4. TC-341 drives its "keep-warm tick inside" the window through the
   keep-warm lease, not the dispatcher's tick (its method's procedure
   line). Its expected clause is still asserted.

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

**Review round 3** (narrow, over `c9308bf6e..dce205dd0`, N39's fix and its
record): OpenAI Sol `VERDICT: APPROVE findings=0`.

## Context

Filed on trunk on 2026-11-29 by the queue drill's coordinator, split out of
WI-1088 by the coordinator's ruling on that item's plan (its first
decision, the alternative taken).

WI-1088 gives a constraining design row to each of the six interfaces F-4
left reached through a naming test case alone (the specref: WI-1024's
Deliverable, "The six interfaces reached through a naming test case
alone"). Its first cluster was LLR-270 for IF-272 (the retained-session
store's location) and IF-273 (its lock). WI-1088's plan, revision 1,
measured that cluster and found it far larger than slice 3 estimated:
touching LLR-270 puts the whole row under the three row rules, and

- about 80 code-shaped tokens must be scrubbed from an 11,429-character
  `detail`;
- the row states 81 enforced clauses (C1 to C81) plus five the interfaces
  carry that it does not (I1 to I5), every one of which must be kept;
- 44 of the 81 are driven by a test one of its test cases names today, 36
  have a gap a new test or assertion closes, one is driven only by tests
  another test case names (re-tags), and seven are worded beyond what the
  code does and must be narrowed.

So the cluster is its own item: a full rewrite with about 36 new tests or
assertions and six re-tags. WI-1088 builds its other two clusters (LLR-300
with a new LLR-564; IF-075's new LLR-565) and leaves IF-272 and IF-273 on
their naming cases until this item lands.

**Starting material.** WI-1088's plan, section 1
(`docs/plans/WI-1088/plan.md`; on branch `maint/wi-1088` at `54a0bc559`
until WI-1088 merges, then on trunk): the two interfaces' contracts, the
shapes considered, LLR-270 amended in full, and the clause accounting
table. Its decisions on LLR-270 were left unruled by the split and come to
this item's plan to settle again against the code at its base:

- LLR-270 stays one row (the keep operation, as its rationale argues:
  "retention is one more thing a call does, not a second launch path"), or
  is split. A split re-cuts its eight test cases; the risk of keeping it
  whole is a sitting returning it on "one obligation".
- The seven narrowings, each a MEANING change for the sitting.
- The gains (the adjudication's no-scope condition; IF-272's fallback to
  the root; IF-273's directory creation and lock-file deletion, the busy
  refusal naming the lock file and the lease among its users; the act
  brief's template among the governing inputs; a range check named beside
  the type check).
- The vocabulary kept under the first row rule (runner executables, family
  values, the Predecessors and Supersedes cells) and what is paraphrased
  (the agent guides, the process configuration, the skill directories).

**Also from WI-1088's plan** ("Found, not fixed", item 5): IF-247 and
IF-248 stay on LLR-290's partial statement although LLR-270 states both.
The plan says whether this rewrite links them, or records why not.

The three row rules, as the drill's briefs state them: no code names in
row text, inherited ones included; one obligation per row, every clause
driven by a test its test case names or cut; a child neither exceeds nor
contradicts its parent, and a rewrite keeps every clause the code still
enforces.

Critiqued 2026-11-29 (Sol and Hydrogen, both APPROVE with no finding;
`docs/reviews/2026-11-29-scope-critiques/WI-1090.md`): `planmode` is
`single`.

## Done-when

- [x] IF-272 and IF-273 are each named by the constrains cell of a design
      row whose text states the behaviour its contract carries, each
      clause driven by a test that row's test case names.
- [x] LLR-270 (or the rows it is split into, as the plan argues) obeys the
      three row rules: no code name; every clause the code enforces kept,
      each narrowing listed as a MEANING change and each gain listed; every
      clause driven by a test one of its test cases names, red first
      against a one-line breakage where the behaviour is new to a test.
- [x] The coverage line reads 239 interfaces reached through a constraining
      design row or requirement and none through a naming case alone; a
      naming case left on IF-272 or IF-273 that then repeats every row it
      verifies is dropped (the repeat check is strict).
- [x] Every act owed is listed for automated adjudication;
      `trace.py --strict` and `check_trajectory --strict` are clean.
