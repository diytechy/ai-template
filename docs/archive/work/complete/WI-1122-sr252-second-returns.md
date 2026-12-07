+++
id = "WI-1122"
title = "SR-252 and TC-727 answer the thirty-second sitting: widening stated as LLR-611 does, skipped-step run named"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1121"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1122`, cut at `14036d681`, from
this spec alone (`planmode = "none"`), with the commit hooks on. No id was
minted, no status moved, no snapshot was taken, and there is no decisions
record. The [build record](../../../plans/WI-1122/record.md) holds each
changed cell's full before and after text (section 2), the choices the build
made (3), the clause-to-test table (4), the breakage runs (5), the audit (6),
the row rules (7), the tests run (8) and what is reported (9).

- `6fdeb3972`: SR-252 and TC-727, the new test and the added assertion,
  TC-727's evidence regenerated from the tags, the generated views.
- `6e464b084`: the build record and this close-out.
- The commit after it: review round 1 (below).

**Done-when 1: SR-252.** Each change, before -> after (every other clause
kept):

- `requirement`, return point 1: "... a stack with no change selector
  running its declared smoke tier and canary set; and shall run the landing
  suite ..." -> "... a stack with no change selector running its declared
  smoke tier and canary set. On a stack with a change selector, when the
  selection cannot be trusted, the change touching the shared test harness
  configuration, a test-fixture hook or fixture code outside a named helper,
  or the comparison base being unavailable, or when a wide run is explicitly
  asked for, the commit check suite shall run the declared smoke tier and
  then the canary set and say why; a changed behaviour file no test names
  shall be reported as unmapped, neither widening the run nor failing it.
  The delivered harness shall run the landing suite ...".
- `requirement`, return point 4: "Wherever a landing suite is declared" ->
  "Where a landing suite is declared".
- `requirement`, return point 3: "one of a stack with no change selector
  shall ship neither and keep its smoke suite" -> "... shall ship no starter
  canary set and keep its smoke suite".
- `acceptance_criteria`, return point 1: "a change the selection cannot map
  runs the smoke tier and the canary set and says why;" -> "on a stack with
  a change selector, a change to the shared test harness configuration, a
  test-fixture hook or fixture code outside a named helper, an unavailable
  comparison base and an explicit wide request each run the smoke tier and
  then the canary set and say why, and a changed behaviour file no test
  names is reported as unmapped and neither widens the run nor fails it;".
- `acceptance_criteria`, return point 2: "a red, interrupted or moved-tree
  landing run leaves no landing record;" -> "a red, interrupted or
  moved-tree landing run, or one that exits zero while its output reports a
  skipped step, leaves no landing record;".
- `rationale`, return point 4: "The fan-out re-stamp is intentional: the
  nine design rows ..." -> "fan-out re-stamp: the nine design rows ...", the
  reason kept word for word (the nine decisions, and merging two would put
  two obligations in one row). One sentence added after "... stands in for
  the full verdict.": "A selection that cannot be trusted widens and says
  why, so a guessed subset never passes silently, while a behaviour file no
  test names is reported rather than widened on, since widening would add no
  test that names it."
- `acceptance_criteria`, from the audit (Done-when 3): "..., which does not
  read the list;" -> "..., which does not read the list, a dangling list
  being one with an entry naming a test file that does not exist or, on a
  stack with a change selector, an entry that is not a test node, names a
  test its file does not define or names a parametrized case the test
  runner does not collect;"; and "a landing setting that is empty or names
  an undeclared suite refuses before anything runs, and an absent one leaves
  the landing routes as they were;" -> "a landing setting or the suite line
  it names that cannot be read or is empty, a landing setting that is not
  text, and one naming an undeclared suite each refuse before anything runs,
  and an absent landing setting leaves the landing routes as they were;".

The four widening conditions are LLR-611's, read in the iterate step before
they were written. The widening sentence opens "On a stack with a change
selector" because a probe showed that with no selector a wide request over a
change of records alone runs the lints alone (LLR-612's clause, which the
code follows), so the unscoped sentence would state more than the code does
(record section 3).

**Done-when 2: TC-727.** No existing test drove parseable fixture code
outside a named helper (the fixture tests drove a named helper, a hook and
unreadable code), so one was added: a real repository commits a fixture
file holding a fixture and a module-level statement; a change inside the
fixture's definition, a named helper in the code, selects the one test
naming it and does not widen; a change to the module-level statement widens
("tests/conftest.py changed outside a named helper"), runs the smoke tier
and then the canary set, and prints the reason. The real-repository
unmapped test gained one assertion, that its plan does not widen, for
SR-252's new "neither widens". Before -> after:

- `method`: "... an explicit wide request and a harness configuration
  change, run the commit checks' command with a base revision that does not
  exist, and read the lints ..." -> "... an explicit wide request, a harness
  configuration change, and a committed fixture file that parses, changed
  first inside a fixture's definition and then in its module-level code
  outside every named helper; run the commit checks' command with a base
  revision that does not exist; and read the lints ...".
- `expected`: "each of the harness, the hook, the unreadable fixture code,
  the unavailable base" -> "each of the harness, the hook, the unreadable
  fixture code, the parseable fixture code outside every named helper, the
  unavailable base"; "while the fixture helper selects its users; the
  unnamed file is reported unmapped and the run passes;" -> "while the
  fixture helper and the fixture's definition, each a named helper, select
  the tests that name them; the unnamed file is reported unmapped, and the
  run neither widens nor fails;".
- `evidence`, regenerated (`trace.py --root . --regen-evidence`): gained
  `tests/test_check_iterate.py::test_a_named_fixture_selects_its_users_and_fixture_code_outside_one_widens`,
  lost none.

Both tests passed on the code first, then went red under a one-line
breakage of the iterate step (byte-exact replace, the one test run, the file
restored, `git status --porcelain` empty before and unchanged after):

<!-- fig: cmd="python -I D:/rt1122/breakage.py . (one byte-exact replace per row, one pytest node, restore)" rev="6fdeb3972, 2026-12-07" -->
- B1, the widening rule: `if not names or any(n.startswith("pytest_") for
  n in names):` -> `if change is None or any(...)`: the new test `assert
  (None == 'tests/conftest.py changed outside a named helper')`, `1 failed
  in 1.84s`; the fixture test that existed before passed under it, `1 passed
  in 0.15s`.
- B2, an unmapped file widening: `elif not hits:` -> `elif not hits and not
  setattr(self, "widen", path + " is unmapped"):`: the unmapped test `assert
  'notes.cfg is unmapped' is None`, `1 failed in 1.28s`.

**Done-when 3: the audit** (record section 6, both ways). Every SR-252
clause, requirement and criteria, has a child that states it, and no child
states an obligation SR-252 does not ask for. Two criteria were SR-252 wrong
against an accepted child and were changed in SR-252 (above): "dangling"
unqualified, where LLR-613 and the code check an entry on a stack with no
selector only for a missing test file; and the landing setting's refusals,
narrower than LLR-614's (an unparseable policy file, a non-table entry, a
value that is not text, an unparseable profile, an empty suite line). Child
clauses judged as refinements of an SR-252 clause and not written into its
criteria are listed for the coordinator (record section 9, item 4). Two
findings in accepted rows are reported, none fixed: LLR-611 and LLR-612
disagree on a wide request over a change of records alone with no selector
(the code follows LLR-612 and still prints the widening reason); and
LLR-611 does not state what a change inside a named fixture helper runs,
which TC-727 states (record section 9, items 1 and 2).

The coordinator's rulings on the two reports (review round 1):

1. LLR-611 is the row of the selection, which exists only on a stack with a
   change selector, and LLR-612 owns the stack with none, so they do not
   conflict. LLR-611 leaves unstated whether a wide request or a change of
   records alone wins on a stack with a selector, and SR-252 is equally
   silent, so they agree; and on a stack with no selector a wide request
   over a change of records alone prints a widening line while running the
   lints alone. Both are noted for a later row, not fixed: fixing LLR-611
   would void its ACCEPT.
2. TC-727's "the fixture helper selects its users" reads as within
   LLR-611's "through a shared test helper": no change.

**Done-when 4: no kit source, the checks, the rows for one sitting.**
`git diff --stat 14036d681 HEAD -- project-trajectory/` is empty, and
`.venv/Scripts/python.exe -I D:/rt1122/ast_same.py . 14036d681 HEAD
project-trajectory/scripts` printed `same 0 differs 0` (no changed kit
script at all). `trace.py --root . --strict` and `check_trajectory.py
--root . --strict` exit 0 (`orphans=0 integrity=0 ... interface-findings=0`;
`check_trajectory: clean (1119 work item(s), 995 done (89%), 37 cancelled,
graph acyclic).`).
<!-- fig: cmd="python -I D:/rt1122/ast_same.py . 14036d681 HEAD project-trajectory/scripts" rev=6fdeb3972 -->

| Row | Cells written | Act |
|---|---|---|
| SR-252 (`Drafted`, returned) | `requirement`, `rationale`, `acceptance_criteria` | first acceptance |
| TC-727 (`Drafted`, returned) | `method`, `expected`, `evidence` | first acceptance |
| LLR-611 to LLR-619, TC-728 to TC-735 (`Drafted`, accepted by WI-1121) | none | waiting on SR-252 (parent-first); their text is unchanged, so their ACCEPT stands |

SR-252 and TC-727 go to one sitting, SR-252 first; its acceptance lets the
act take the seventeen waiting flips from WI-1121's verdict. No `Accepted`
row was amended, so no re-acceptance is owed.

**The tests run.** The new and amended tests on the code first: `2 passed
in 15.96s`. The commit set (`tests/test_check_iterate.py`, the five
whole-tree modules, `test_no_code_row_text`, `test_smoke_budget` and TC-730's
four tests): `162 passed, 1 skipped in 99.05s (0:01:39)`. `run_menu.py
iterate` on the tree commit 1 recorded: the four lints `ok`, `74 passed in
35.55s`, `iterate: passed in 36.1s wall.` The commit hook: `RESULT: PASS`.
The smoke tier's membership: `4227/9580 tests collected`, under `max-tests =
4315`, so no re-stamp.
<!-- fig: derived="each figure's command and revision are in the build record's section 8 (docs/plans/WI-1122/record.md)" -->

**Deviations from the spec:** none. Within it: SR-252's widening sentence
is scoped to a stack with a change selector, two further criteria changed
from the audit, the rationale gained the widening rule's reason, and the
existing unmapped test gained one assertion; each is argued in the record.

**Review round 1** (over `14036d681..6e464b084`): Gemini Neon at low effort
(`gemini-4-neon-low` via `agy`) APPROVE, no findings; OpenAI Sol at low
effort (`gpt-6.1-sol` via `codex exec`) one MINOR: the new test's smoke
selector matched no test in its fixture repository, so pytest exited 5, the
run stopped before the canary step, and the discarded exit status left the
claimed two-step run unverified. The coordinator ruled to adopt it, to give
the fixture repository a passing smoke-marked test, assert the run's exit
status and that the smoke step and then the canary step ran after the
widening line, and to fix any existing widening test with the same gap.
Fixed in the commit that records this paragraph ("WI-1122: review round 1:
the fixture-code widening test asserts both steps ran"): a helper writes a
passing smoke-marked test, and a second asserts the run passed and that,
after the `WIDE` line, the smoke tier and then the canary set each reported
`ok`. Two existing widening tests had the same gap and use both: the harness
configuration test (its run asserted only a nonzero exit, the smoke tier
selecting nothing; that check is kept, and a second run with the smoke test
asserts both steps) and the unavailable comparison base test (its run
asserted only that it was not a refusal). The other widening cases (the wide
request, the hook, unreadable fixture code) are driven at the plan, with no
run to verify; their runs are the same widened runs the three tests now
execute. The strengthened assertion goes red under a one-line breakage of
the iterate step that skips the canary step after the smoke step, the file
restored and `git status --porcelain` unchanged (the round's own
uncommitted test edit before and after):

<!-- fig: cmd="python -I D:/rt1122/breakage.py . B3 (one byte-exact replace, three pytest nodes, restore)" rev="6e464b084 plus the round's test edit, 2026-12-07" -->
- B3: `if code:` -> `if code or label == "smoke tier":`: the fixture-code
  test, the harness test and the unavailable-base test each `assert ['smoke
  tier'] == ['smoke tier', 'canary set']`, `1 failed in 4.15s`, `1 failed in
  6.79s`, `1 failed in 3.38s`.

The round's tests: the three strengthened tests `3 passed in 28.62s`;
`tests/test_check_iterate.py` with the five whole-tree modules,
`test_no_code_row_text` and `test_smoke_budget`: `150 passed, 1 skipped in
66.79s (0:01:06)`; `run_menu.py iterate` on the round's test change: the
four lints `ok`, `74 passed in 34.79s`, `iterate: passed in 35.4s wall.`
TC-727's text is unchanged, and no test was added (the smoke tier's
membership is unchanged).
<!-- fig: derived="each figure's command and revision are in the build record's section 10 (docs/plans/WI-1122/record.md)" -->

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-second sitting (WI-1121), which judged SR-252's chain whole as
WI-1119 answered the thirty-first. It accepted LLR-611 to LLR-619 and
TC-728 to TC-735, which stay `Drafted` waiting on SR-252 (parent-first), and
returned two rows; this row carries both return lines (the specref is the
verdict). It is the third sitting to return SR-252, each time for text the
earlier one did not reach; so this row also audits SR-252 against every
child clause by clause, to leave the next sitting nothing to find.

- **SR-252.**
  1. Its `acceptance_criteria` say "a change the selection cannot map runs
     the smoke tier and the canary set and says why", while LLR-611 (and
     TC-727) report a changed behaviour file no test names as unmapped,
     without widening and without failing, and widen only when the mapping
     cannot be trusted: the shared test harness configuration, a
     test-fixture hook or fixture code outside a named helper, an
     unavailable comparison base, or an explicit wide request. The
     `requirement` states no widening rule at all. State the widening rule
     in the `requirement` and align the criteria with LLR-611: the
     untrusted mapping widens and says why; an unmapped behaviour file is
     reported and neither widens nor fails.
  2. The criteria's no-record conditions ("a red, interrupted or
     moved-tree landing run leaves no landing record") omit an exit-zero
     run whose output reports a skipped step, which LLR-615 refuses and
     the `coincident` cell cites. Add it.
  3. The `requirement`'s "shall ship neither" follows one named item (a
     starter canary set). Name what is not shipped ("no starter canary
     set"), as the criteria and LLR-619 do.
  4. The `rationale`'s "The fan-out re-stamp is intentional:" becomes the
     declared token, `fan-out re-stamp: <reason>` (the adjudication
     brief's section 2(d)); and the `requirement`'s "Wherever a landing
     suite is declared" becomes "Where a landing suite is declared".
- **TC-727.** Its method and expected narrow LLR-611's "a test-fixture hook
  or fixture code outside a named helper" to a fixture hook and unreadable
  fixture code. State and drive parseable fixture code outside a named
  helper (for example a fixture definition or module-level code in a
  fixture file): name the existing test that drives it, or add one, proved
  by a one-line breakage.

**The audit.** Before the close, read SR-252's `requirement` and
`acceptance_criteria` clause by clause against LLR-611 to LLR-619, and each
child against SR-252 (row rule 3): every SR-252 clause has a child that
states it without exceeding or contradicting it, and no child states an
obligation SR-252 does not ask for. Record the table in the build record.
A mismatch found in a child that the thirty-second sitting accepted is
reported, not fixed: changing an accepted child's text voids its ACCEPT,
so the coordinator rules on it.

## Scope answers

- **S1.** One deliverable: SR-252 and TC-727 answered so the next sitting
  can accept SR-252 and TC-727, after which the act takes the seventeen
  waiting flips from the thirty-second sitting's verdict.
- **S2.** No authority moves and no behaviour changes: every answer states
  the code's existing behaviour. A test the code cannot pass stops the
  build and is reported.
- **S3.** SR-252 and TC-727 only. LLR-611 to LLR-619 and TC-728 to TC-735
  are not touched (their ACCEPT stands only while their text does).
- **S4.** `planmode = "none"`: each return line names its change.
- **S5.** No new component, interface or spine row.
- **S6.** Needs WI-1121 (the verdict).

## Ids

None expected. A new test needs none.

## Done-when

- [x] SR-252 rewritten to its four return points: the widening rule stated
      in the `requirement` and the criteria aligned with LLR-611; the
      skipped-step run among the no-record conditions; "no starter canary
      set" named; the `fan-out re-stamp:` token and "Where". Every other
      clause kept.
- [x] TC-727 states and drives parseable fixture code outside a named
      helper; a new test, if one is needed, fails on a one-line breakage,
      quoted.
- [x] The audit table (SR-252 against LLR-611 to LLR-619, both ways) in the
      build record, every mismatch in an accepted child reported, none
      fixed.
- [x] No kit source changed; `trace.py --strict` and
      `check_trajectory.py --strict` pass; the Deliverable lists SR-252 and
      TC-727 as owed to one sitting (first acceptances), and the seventeen
      rows waiting on SR-252.
