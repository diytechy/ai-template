+++
id = "WI-1087"
title = "TC-532 drives the repeat check where a verified system requirement already constrains the named interface"
workstream = "verification"
specref = ""
sr_refs = ["SR-157"]
needs = ["WI-1086"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1087`, cut from `refactor_again`
at `5c89676de`, with the commit hooks on and no plan phase
(`planmode = "none"`). No code changed. No id was minted, no status moved,
no snapshot was taken, and there is no decisions record: TC-532's text
states the one choice, and the rest is about conducting the run.

- `8d43248f5`: the test, TC-532's method, expected and regenerated
  evidence, and the regenerated views, in one commit.
- `ab993852e`: the close-out.
- The commit after it: review round 1's record.

**Done-when 1: TC-532's text.** Every clause the method and expected
stated before is kept word for word; each cell gains one sentence. The
method's: "In a second project, where a requirement constrains an
interface, report the repeated names over two cases naming it, one
verifying that requirement alone and one verifying it beside a design row
that constrains the interface too; then run the strict check over that
project." The expected's: "In the second project both cases' names are
reported, each naming its case, the interface and the rows it verifies (the
requirement, then the requirement and the design row), and the strict check
exits 1 with those two names its only findings." Checked against the rows
TC-532 verifies:

- LLR-422: a name is reported, naming the case, the interface and the rows,
  when it repeats every design row and system requirement the case
  verifies, and each reported name is a finding that fails the strict
  check. Each new clause is one of those. Nothing is claimed for the
  second project's integrity check or for a dropped name.
- SR-157: a rule violation reported naming its row, at the declared gate.

Neither cell names a code file, function, flag or test. The evidence was
regenerated with `trace.py --root . --regen-evidence` ("trace: evidence
regenerated for TC-532"), not written by hand, and now names both tests.

**Done-when 2: the test, red first.** `tests/test_constrains.py` gains
`test_a_name_a_verified_requirement_already_constrains_is_reported`, tagged
TC-532, beside the existing repeat test. Its project has SR-001 and the
design row LLR-001 below it both constraining IF-001. TC-001 verifies
SR-001 and names IF-001; TC-002 verifies SR-001 and LLR-001 and names
IF-001. The test asserts that the repeat check returns exactly those two
names, the first naming its rows as "(SR-001)" and the second as "(SR-001,
LLR-001)", and that the strict check exits 1 with those two its only
`FINDING` lines.

- Unchanged code: the new test passed (TC-532's two tests,
  `2 passed, 23 deselected in 3.46s`), so the row owes no code change, as
  the Context read.
- The breakage: in the repeat check (`repeat_findings` in
  `project-trajectory/scripts/coherence.py`),
  `constrains = _constrains_by_row(srs, llrs)` became
  `constrains = _constrains_by_row([], llrs)`, so it read no requirement's
  constrains cell. The new test failed at `tests\test_constrains.py:681`,
  `assert [] == ["TC-001 name...om its rows'"]`
  (`FAILED tests/test_constrains.py::test_a_name_a_verified_requirement_already_constrains_is_reported`;
  `1 failed, 1 passed, 23 deselected in 2.51s`). The existing TC-532 test
  still passed under the breakage, which is the gap the sitting named.
- Restored with `git checkout -- project-trajectory/scripts/coherence.py`;
  the two tests then gave `2 passed, 23 deselected in 2.69s`.

**Done-when 3: the checks and the tests.**

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1087/pt/modules tests/test_constrains.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py" rev="the build tree committed as 8d43248f5, 2026-11-28" -->
- The module holding TC-532's tests (`tests/test_constrains.py`, whole) and
  the four whole-tree modules: `81 passed, 1 skipped in 18.52s`. The skip
  is an empty parameter set in `tests/test_dogfood_sync.py`, not this
  change's. No code module changed, so no importer is owed.
- `trace.py --root . --strict`: exit 0, `orphans=0 integrity=0`. Its whole
  output is byte-identical to the base's (the same command with the change
  stashed); no line names TC-532 and there is no repeat finding.
- `check_trajectory.py --root . --strict`: exit 0, "check_trajectory: clean
  (1086 work item(s), 958 done (88%), 37 cancelled, graph acyclic)."
- The commit hook on `8d43248f5`: all 29 steps passed.
- `run_menu.py smoke`, on the close-out tree: exit 0. Its lints were clean:
  `trace.py --strict` (`orphans=0 integrity=0`), "check_trajectory: clean
  (1086 work item(s), 959 done (88%), 37 cancelled, graph acyclic).",
  "check_docs: OK - 3776 doc(s), 3872 intra-repo link(s), 0 broken." and
  "check_resync: OK, no shipped path changed (base 5c89676de...)". The tier:
  `4068 passed, 3 skipped, 16 warnings in 452.85s (0:07:32)`. CPU was
  1129.3 s against `cpu-seconds = 540` (wall 453.8 s against 600 s), which
  the checks report but do not judge. The tier's membership ratchet passed,
  so `max-tests` needed no re-stamp.

<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="8d43248f5 plus the uncommitted close-out, 2026-11-28" -->

**Acts owed to automated adjudication.**

- **TC-532**: first acceptance (`Drafted`; its method, expected and
  evidence changed).

No `Accepted` row is amended: LLR-422 and SR-157 are not touched.

**Review round 1** (over `5c89676de..ab993852e`): OpenAI Sol
(`gpt-6.1-sol`, low, via `codex exec`) `VERDICT: APPROVE findings=0`;
Gemini Hydrogen (prose) `VERDICT: APPROVE findings=0`.

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from the
thirteenth sitting's RETURN of TC-532 (WI-1086; its verdict is the
specref, and its `## Dispositions` draft is carried here; the sitting ran
on trunk, so the coordinator files its follow-up rather than leaving a
draft block for intake).

TC-532 (`Drafted`, F-4) is the repeat check's test case: a test case's
interface name that every row it verifies already constrains is a finding
under the strict check. LLR-422 (`Accepted` at the same sitting) states
the rule for design rows and system requirements alike: the name is
reported when it repeats every design row and system requirement the case
verifies. TC-532's cases cover two constraining design rows, a
constraining beside a non-constraining design row, and a constraining
design row beside a system requirement that constrains nothing; no case
has a verified system requirement whose constrains cell includes the
named interface. So an implementation that never reads a requirement's
constrains cell passes every case, and the requirement half of LLR-422
goes undriven.

**Choice settled at filing.** One positive case is added: a test case
naming an interface that a verified system requirement constrains, alone
and beside a constraining design row, reported naming the case, the
interface and the rows, and failing the strict check. Nothing in the check
changes; this row corrects a test case and adds the test that drives its
missing half. `planmode` is `none`: the change is one test and one test
case's text, over a rule LLR-422 already states and the code already
enforces (read at `b912c3250`: the repeat check builds its table of
constrained interfaces from the requirements' and the design rows'
constrains cells alike, so a verified requirement's cell is read; only the
test is missing). If the new test nonetheless fails on unchanged code, the
build stops and reports, since the row would then owe a code change.

**One deliverable** (critique, 2026-11-28): the test and the test case's
text land together in one commit, the test first, shown red against a
deliberate breakage that ignores a requirement's constrains cell.

Critiqued 2026-11-28 (GPT-6 Luna, standing in for Sol, and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1087.md`): `planmode` is
`none`.

## Done-when

- [x] TC-532's `method` and `expected` state a positive case where a test
      case names an interface already constrained by a verified system
      requirement (alone, and beside a constraining design row), asserting
      the repeated name is reported naming the case, the interface and the
      rows, and fails the strict check; TC-532 states nothing LLR-422 and
      SR-157 do not.
- [x] A test TC-532 names drives that case, shown to fail against an
      implementation that ignores a system requirement's constrains cell
      (a deliberate breakage, restored).
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; TC-532
      is listed in the Deliverable as owed a first acceptance.
