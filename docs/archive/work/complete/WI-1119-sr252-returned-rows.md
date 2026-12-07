+++
id = "WI-1119"
title = "SR-252 and its returned rows answer the thirty-first sitting: refusal bounded, thresholds stated, scaffolding split"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1118"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1119`, cut at `8b308aecb`, from
this spec alone (`planmode = "none"`: its Context settles the three choices
the returns left open), with the commit hooks on. LLR-619 and TC-735 were
minted from the brief's ranges (`trace.py --bump-ids`: LLR 618 -> 619, TC
734 -> 735); no status moved, no snapshot was taken, and there is no
decisions record. The [build record](../../../plans/WI-1119/record.md) holds
every changed cell's before and after text, the choices the build made, the
clause-to-test table of each case touched, the breakage runs, the check of
the five accepted rows and the tests run.

- `f49aefa32`: the rows, the new and rewritten tests, the re-tags, the
  `Implements:` lines, the RESYNC entry, the regenerated views.
- The commit after it: the build record and this close-out.

**Done-when 1: SR-252.** `requirement`: "a capped canary set"; the refusal
bounded, "Wherever a landing suite is declared, the kit's landing routes, the
landing step and the merge slot, shall refuse a landing no such record
covers, the merge slot's one exemption being an adjudication branch, whose
refresh runs no checks"; "the commit hook's report on a landing commit no
such record covers shall be advisory, refusing nothing"; and the scaffold
sentence, "A new scaffold of a stack with a change selector shall ship a
starter canary set and name the commit check suite as its commit suite, and
one of a stack with no change selector shall ship neither and keep its smoke
suite as its commit suite." `acceptance_criteria`: the canary-list refusal
qualified ("except on a stack with no change selector that declares a
stack-native canary command, which does not read the list"), the scaffold
clause, the record refusal bounded to the landing step and the merge slot
with the adjudication exemption, and the hook's report a warning that
refuses nothing. `hat_refs` gains `FIRST-RUN-ADOPTER`. `rationale`: why a
new scaffold ships its starter set (its commit suite must pass as generated,
as SR-010 asks, and an absent canary list refuses), why the refusal is
bounded and what the hook can and cannot see, why the adjudication branch is
exempt, and the fan-out at nine design rows. "Fixed-size" is gone.

**Done-when 2: the design rows.** LLR-611: "The breadth limit is twelve test
files" (twelve or fewer kept, more trimmed) and "The hub threshold is 150 test
functions" (more than 150 narrowed, 150 or fewer kept whole); the rationale
says both are fixed values read from no declaration. Both were confirmed in
the shipped iterate step before the row was written (module constants twelve
and 150, read from no declaration). LLR-613, now "The canary list is capped
and checked before any lint or test runs", keeps the canary configuration
and its pre-run checks, its scaffold sentence cut. LLR-619 (new, `Drafted`,
under SR-252, verified by TC-735) carries the scaffold obligation, worded
from LLR-613's cut sentence and checked against the scaffolder's code; it
constrains IF-014, IF-022, IF-037 and IF-329, each a crossing its detail
states (record section 3: IF-022 and IF-329 stay on LLR-613 as well, which
reads them, while LLR-619 writes them into a new scaffold; IF-014 is the
scaffold's written files, IF-037 the process settings naming the commit
suite). The two `Implements:` lines in `project-trajectory/scripts/bootstrap.py`
that cited LLR-613 for the scaffold behaviour cite LLR-619, with the
comment-only RESYNC entry "The scaffolder's starter canary set cites the
design row that now states it [since 8b308aecb]" (WI-1104's precedent).
LLR-616 was written after reading the merge slot (the merge-ready check, the
in-slot pessimistic refresh, the landing-record check before the merge, the
passed-checks record's `landing`/`none` sets); the code matched the spec's
reading. Its trigger is "a branch whose lane declares a landing suite", with
"The merge slot refreshes a branch that is not merge-ready in the slot
before merging it" and "the one exemption is an adjudication branch, whose
refresh runs no checks and which merges with no landing record", so "no
other branch whose lane declares a landing suite merges without a verified
record"; the reader "answers every input with a verdict, an unreadable or
malformed record included"; the rationale names the records that gate (the
refresh's passed-checks record, checked against the tree and parent it
names, and the landing record) and the one never read as a gate (the landing
trailer a commit carries). Every row was checked under the three row rules
(record section 7).

**Done-when 3: the cases.** The interfaces each design row constrains left
the `verifies` cells: IF-022 from TC-727 and TC-728; IF-022 and IF-329 from
TC-729; IF-022 and IF-037 from TC-730; IF-330 and IF-315 from TC-731; IF-330
and IF-332 from TC-732; IF-331 and IF-315 from TC-733; IF-330 from TC-734.
TC-727 gains a real-repository run whose selected test fails while the lint
passes (the run fails) and the four boundary fixtures, the values stated as
literals (twelve and thirteen files naming a non-source file; 150 and 151
test functions), where the existing tests build theirs from the step's
constants and pass whatever the constant holds. TC-729 counts no sixteen:
this repository's list is non-empty, within its declared cap and collected
by the test runner exactly; its tier is now `Smoke` (its slow evidence left
with the scaffold tests). Its scaffold clauses are TC-735's (new, `Drafted`,
verifying SR-252 and LLR-619, `Full`), the two scaffold tests in
`tests/test_profile.py` re-tagged to it. TC-732 gains each of the record's
seven fields holding the wrong type (and a truth value as the exit status),
a never-refreshed lane declaring a landing suite (refreshed in the slot, its
record verified, merged with the trailer; a failing suite and a record lost
after the slot's refresh each merge nothing), and an adjudication lane
declaring one (merged with no landing record). TC-734 gains a merge on the
declared trunk (no record and another tree's warn, a matching one is
silent). Each case's evidence was regenerated from the tags. Every new test
passed on the code first, then failed under a one-line breakage, the file
restored and `git status` unchanged after each (record section 5):

<!-- fig: cmd="python -I D:/rt1119/breakage.py . (one byte-exact replace per row, one pytest node, restore)" rev="f49aefa32, 2026-12-07" -->
- twelve files: `BROAD_MENTION = 12` -> `11`, `assert (1 == 12)`, `1 failed
  in 0.40s`; -> `13`, "Left contains 12 more items", `1 failed in 0.22s`
  (the existing symbolic test passed under both);
- 150 functions: `HUB_FUNCTIONS = 150` -> `149`, `assert (1 == 2)`, `1
  failed in 0.21s`; -> `151`, the filler kept, `1 failed in 0.30s` (the
  existing symbolic test passed under both);
- the failing test step ignored (`worst = worst or (0 if label == "tests"
  else code)`): the run exits 0, `1 failed in 7.04s` (the failing-lint test
  passed);
- this repository's list naming a module helper: `15 tests collected` of 16,
  `1 failed in 1.70s`;
- the reader's type check dropped: `AttributeError: 'int' object has no
  attribute 'strip'`, `1 failed in 10.03s`; its truth-value exclusion
  dropped: `AssertionError: ('exit_status', False)`, `1 failed in 11.11s`;
- no in-slot refresh: "still not merge-ready after its in-slot refresh", `1
  failed in 25.86s`; the pre-merge refusal dropped: the lost-record lane
  merged, `1 failed in 76.06s (0:01:16)`; no adjudication exemption: "the
  landing record of wi-401 does not hold", `1 failed in 22.75s`;
- a merge not seen (`for name in ("SQUASH_MSG",):`): `assert 'WARN: ...' in
  ''`, `1 failed in 7.88s` (the squash test passed).

**Done-when 4: no behaviour changed.** The one kit script this branch
changes, `project-trajectory/scripts/bootstrap.py`, has the same syntax tree
as at the base once docstrings are removed: `.venv/Scripts/python.exe -I
D:/rt1119/ast_same.py . 8b308aecb HEAD project-trajectory/scripts` printed
`same 1 differs 0`. <!-- fig: cmd="python -I D:/rt1119/ast_same.py . 8b308aecb HEAD project-trajectory/scripts" rev=f49aefa32 -->

**Done-when 5: the rows for one sitting, and the checks.**
`trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exit 0 (`orphans=0 integrity=0 ... interface-findings=0`; `check_trajectory:
clean (1117 work item(s), 993 done (89%), 37 cancelled, graph acyclic).`).

| Row | Cells written | Act |
|---|---|---|
| SR-252 (`Drafted`, returned) | `hat_refs`, `requirement`, `rationale`, `acceptance_criteria` | first acceptance |
| LLR-611 (`Drafted`, returned) | `detail`, `rationale` | first acceptance |
| LLR-613 (`Drafted`, returned) | `title`, `detail`, `rationale` | first acceptance |
| LLR-616 (`Drafted`, returned) | `detail`, `rationale` | first acceptance |
| LLR-619 (`Drafted`, new) | every cell | first acceptance |
| TC-727 (`Drafted`, returned) | `verifies`, `method`, `expected`, `evidence` | first acceptance |
| TC-728 (`Drafted`, returned) | `verifies` | first acceptance |
| TC-729 (`Drafted`, returned) | `verifies`, `method`, `tier`, `expected`, `evidence` | first acceptance |
| TC-730, TC-731, TC-733 (`Drafted`, returned) | `verifies` | first acceptance |
| TC-732 (`Drafted`, returned) | `verifies`, `method`, `expected`, `evidence` | first acceptance |
| TC-734 (`Drafted`, returned) | `verifies`, `method`, `expected`, `evidence` | first acceptance |
| TC-735 (`Drafted`, new) | every cell | first acceptance |

LLR-612, LLR-614, LLR-615, LLR-617 and LLR-618 were accepted by WI-1118 and
wait on SR-252 (parent-first); each was read against the new SR-252 (record
section 6), none exceeds or contradicts it, and none was changed, so none is
named for judging again. All of the above go to one sitting, SR-252 first.
No `Accepted` row was amended, so no re-acceptance is owed.

**The tests run.** The eight new and rewritten tests on the code first: `8
passed in 38.88s`. The commit set, 31 modules (the modules of every case
touched, every importer of `bootstrap`, the modules `trace.py --tests-for
bootstrap` adds, the whole-tree modules, and the RESYNC, row-text and
smoke-budget modules): `954 passed, 1 skipped in 915.90s (0:15:15)`.
`run_menu.py iterate` on the committed tree: the four lints `ok`, `617
passed in 168.91s (0:02:48)`, `iterate: passed in 169.5s wall.` The commit
hook: `RESULT: PASS`. The smoke tier's membership: `4226/9579 tests
collected`, under `max-tests = 4315`, so no re-stamp.
<!-- fig: derived="each figure's command and revision are in the build record's section 8 (docs/plans/WI-1119/record.md)" -->

**Deviations from the spec:** none. Within it: TC-729's tier moved to
`Smoke`, and LLR-619 constrains four interfaces, each argued in the record.

**Found, not fixed** (record section 9): the merge slot's second reading
against the tip's tree needs a lane worktree, so a merge-ready branch whose
worktree was removed by hand after its refresh merges on its refresh's
verification alone (the row and the code agree; a candidate for a later
row); and "fixed-size" survives in IF-329's rationale and in shipped and
live prose outside this row's scope.

**Review round 1** (over `8b308aecb..400bbefc6`): Gemini Neon at low effort
(`gemini-4-neon-low` via `agy`) APPROVE, no findings; OpenAI Sol at low
effort (`gpt-6.1-sol` via `codex exec`) one MINOR: TC-732's method and
expected said the wrong-typed records were read through the verification
mode, which exits nonzero, while the new test drives only the shared reader,
and the verification mode is driven for the absent and other-tree records.
The coordinator ruled to narrow the cells to the evidence, adding no test.
Fixed in the commit that records this line ("WI-1119: review round 1: TC-732
states the wrong-typed records' evidence as the shared reader's"): the method
reads the absent, unreadable, cut-off, field-missing, wrong-typed and red
records through the shared reader, and the absent, green, moved-tree and
named-tree records through the verification mode, which reads through that
reader; the expected says the shared reader refuses each of the first set,
naming the record and its cause, and the verification mode exits nonzero,
naming the cause, for the absent and moved-tree records, and holds the green
one for its tree, staged or named, printing its trailer line. Every LLR-616
clause is still driven by a test TC-732 names, and the cells name no code.
TC-732 stays `Drafted`, a first acceptance.

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-first sitting (WI-1118), which judged WI-1111's rows. It
blessed LLR-006 and TC-006 (re-accepted, seq 232) and accepted LLR-612,
LLR-614, LLR-615, LLR-617 and LLR-618, which stay `Drafted` waiting on their
parent SR-252 (parent-first). It returned the rest; this row carries every
return line (the specref is the verdict), as WI-1102 carried the
twenty-first sitting's. The scope critique (2026-12-07,
`docs/reviews/2026-12-07-scope-critiques/WI-1119.md`) asked that the three
choices the returns left open be settled here rather than in a plan; each is
settled below from the code as it stands.

- **SR-252:** its `requirement` says "refusing any landing that record does
  not cover", an absolute its child LLR-618 contradicts (the commit hook
  only reports a hand landing commit, and cannot see a fast-forward or a
  plain merge); its `acceptance_criteria` say "an absent ... canary list
  refuses" where LLR-613 exempts a no-selector stack declaring a
  stack-native canary command; and "capped" against "fixed-size". Bound the
  refusal to the kit's landing routes (the landing step and the merge slot),
  distinct from the hook's advisory report, and state the one landing the
  merge slot lets through without a record: an adjudication branch, whose
  refresh runs no checks. Qualify the canary refusal; keep "capped". SR-252
  also gains the scaffold clause LLR-613's split needs (below).
- **LLR-611:** names "the breadth limit" and "the hub threshold" without
  their values. **Settled from the code:** the breadth limit is twelve test
  files (a non-source file named by more than twelve test files keeps only
  the tests naming the repository's own copy) and the hub threshold is 150
  test functions (the tests naming a source module are narrowed when they
  hold more than 150). Both are fixed by the harness and read from no
  declaration, so no declaration of either can be invalid. The row states
  both values and that they are fixed; TC-727 gains a fixture at each value
  and one past it (row rule 2). Making either a declared setting is not this
  row.
- **LLR-613:** bundles scaffold generation with canary validation, and SR-252
  never asks for scaffolding. **Settled:** SR-252 gains one clause for what a
  new scaffold ships (a stack with a change selector: a starter canary set
  and the commit check suite as its commit suite; a stack without one:
  neither, its smoke suite kept), adds `FIRST-RUN-ADOPTER` to its
  `hat_refs`, and its rationale says why (a new scaffold's commit suite must
  pass as generated, as SR-010 asks of every scaffold, and an absent canary
  list refuses). The scaffold obligation moves onto its own design row,
  LLR-619 under SR-252, verified by TC-735; LLR-613 keeps the canary
  configuration and its pre-run validation. No other parent is argued.
- **LLR-616:** "Before merging a branch whose tip records landing checks"
  conflicts with its previous sentence and its rationale (a trailer is never
  a gate), and "never raising" is mechanism. **Settled from the code:** the
  merge slot refreshes any branch that is not merge-ready before it merges,
  and that refresh runs the landing step wherever the lane declares a
  landing suite; the record check before the merge then applies wherever
  the lane declares a landing suite, except an adjudication branch whose
  refresh ran no checks. State the trigger as that policy condition (the
  lane declares a landing suite, the adjudication exemption named); say that
  a branch never refreshed is refreshed in the slot first, so no branch
  whose lane declares a landing suite merges without a verified record; and
  state the reader clause in contract voice (the reader answers every input
  with a verdict). No code change is expected: if the code is found to
  differ from this reading, stop and report.
- **TC-727 to TC-734:** each lists in `Verifies` an interface its design row
  already constrains (remove those links). Further: TC-727 lacks a failing
  test step case (the run fails) and, with LLR-611's values stated, a
  fixture at each value and one past it; TC-729 hardcodes this repository's
  count of sixteen (assert non-empty, within the cap, all collected) and
  hands its scaffold clauses to TC-735; TC-732 lacks a wrong-typed field,
  an unrefreshed branch whose lane declares a landing suite (refreshed in
  the slot and its record verified before it merges, or refused when the
  record does not hold) and the adjudication exemption; TC-734 lacks the
  positive merge on the declared trunk (a missing or stale record warns, a
  matching one is silent).

**Not in this row** (both critics, 2026-12-07): the landing step's
working-tree gap found at WI-1111's landing (it binds its record to the
staged tree but runs the suite on the working tree, and a working copy
differing from its staged blob only by line endings passes its
unstaged-change check), and the eight boolean-literal call sites the
readability step reported in the landing module, are WI-1120's, a code row
filed beside this one. LLR-615 is not amended here.

## Scope answers

- **S1.** One deliverable: every returned row answered so the next sitting
  can accept SR-252 and all its children, parent first. Rows the sitting
  accepted (LLR-612, LLR-614, LLR-615, LLR-617, LLR-618) are not touched
  unless an answer here changes what they cite; one that needs a word
  changed is changed and named for the sitting, which judges it again.
- **S2.** No authority moves and no behaviour changes: every answer above
  states the code's existing behaviour, and the new tests drive behaviour
  the code already has. A test the code cannot pass stops the build and is
  reported. Docstrings change only where an `Implements:` line follows the
  scaffold obligation from LLR-613 to LLR-619.
- **S3.** The rows named above, LLR-619 and TC-735; nothing else.
- **S4.** `planmode = "none"`: each return line names its change, and the
  three choices the returns left open (LLR-611's values and their source,
  the scaffold row's parent, LLR-616's trigger) are settled above from the
  code.
- **S5.** No new component or interface. One new design row and one new
  test case (LLR-619, TC-735); LLR-619's `constrains` cell names only
  interfaces already in the registry that its scaffold obligation crosses.
- **S6.** Needs WI-1118 (the verdict).

## Ids

LLR 619 to 620, TC 735 to 737 (the scaffold row and its case; spares).

## Done-when

- [x] SR-252 rewritten to its return line: the refusal bounded to the
      landing step and the merge slot with the adjudication exemption
      stated, the hook's report named as advisory, the canary refusal
      qualified for a no-selector stack declaring a stack-native canary
      command, "capped" throughout; the scaffold clause added, with
      `FIRST-RUN-ADOPTER` in its `hat_refs`.
- [x] LLR-611 states the breadth limit (twelve test files) and the hub
      threshold (150 test functions) as fixed values; LLR-613 keeps the
      canary configuration and validation alone; LLR-619 carries the
      scaffold obligation under SR-252, verified by TC-735; LLR-616's
      trigger is the lane's declared landing suite with the adjudication
      exemption and the in-slot refresh, its reader clause in contract
      voice. Every row under the three row rules.
- [x] TC-727 to TC-734 answered: redundant interface links removed;
      TC-727's failing test step and its four boundary fixtures; TC-729's
      count removed and its scaffold clauses on TC-735; TC-732's wrong-typed
      field, unrefreshed branch and adjudication exemption; TC-734's merge
      on the declared trunk. Each new test fails on a one-line breakage,
      quoted.
- [x] No behaviour changed: every changed Python file under
      `project-trajectory/scripts/` has the same syntax tree as at the base
      once docstrings are removed.
- [x] The Deliverable lists every row for one sitting (SR-252, the returned
      rows, LLR-619 and TC-735 as first acceptances; LLR-612, LLR-614,
      LLR-615, LLR-617 and LLR-618 named as waiting on SR-252, and any whose
      text changed named for judging again); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
