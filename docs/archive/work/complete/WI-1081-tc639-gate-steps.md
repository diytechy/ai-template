+++
id = "WI-1081"
title = "TC-639 names the assumption gate's four steps and verifies the rows whose obligations its tests drive"
workstream = "verification"
specref = ""
sr_refs = ["SR-006", "SR-205", "SR-206", "SR-212"]
needs = ["WI-1079"]
buildtier = "quick"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1081`, cut from `refactor_again`
at `38c34ddcb`, with the commit hooks on, under the plan
[`docs/plans/WI-1081/plan.md`](../../../plans/WI-1081/plan.md) (revision 1, its
"Coordinator's rulings" section added at the build). The coordinator approved
it on 2026-11-28 before any build: D1 to D3 and D5 to D9 confirmed, D4's
alternative taken (LLR-242's first sentence amended), D10 moot. No id was
minted, no status moved, no snapshot was taken, and there is no decisions
record: the rows as written state every choice, or the choice is about
conducting the run.

- `28617b510`: the plan.
- `1ac58b6de`: the build: TC-639, LLR-242's sentence, the regenerated views
  and the plan's rulings section.
- `ddd2b22b4`: the close-out.
- `2ec3650f2`: review round 1's fix (below).
- `db504b0f1`: round 1's record.
- The commit after it: round 2's record.

**Done-when 1: the four steps named, and `verifies`.** The spec's mapping
was confirmed from the code with no correction: the assumption-gate step is
LLR-242's boundary half, crossing allocation LLR-244's boundary arm,
interface allocation LLR-244's architecture arm, assumption evidence LLR-243's
release half (each step's branch, its rule's `Implements:` line and its rung
in `check.py`). The absent-registry line is none of them: the code ties it to
LLR-516 (`absent_inputs`), and IF-230 states it as the command's output.
TC-639's method now names each step by its design row's term alone: the
boundary half's step, the boundary arm's step, the architecture arm's step and
the release half's step. The printed step names are not used,
because no clause states a line's prefix and each name is also the step's
command-line value. `verifies` is now `LLR-242, LLR-516, IF-230`, the rows
whose clauses its tests drive:

- LLR-516: the empty-tree runs, which exit 0, print the naming line and print
  no failure label;
- LLR-242: the kept failure (a frame with no assumptions registry fails the
  requirement), advisory or failure by the setting, and each run ending on
  the summary line;
- IF-230: the line names each registry the step reads that the tree lacks,
  and only then; it is not a finding; it never changes the exit code; the step
  writes nothing; the output order.

LLR-243 and LLR-244 are not named: no test plants an assumption, an
interface-form requirement or an interface, so no clause of either is driven
(the coordinator confirmed this reading of the parenthetical, D2). Naming
IF-230 beside LLR-516, which does not constrain it, raises no repeat
advisory.

**Done-when 2: nothing beyond the verified rows.** Each clause of TC-639's
method and expected is stated by a verified row (the plan's section 3.1). The
absent-registry line on a tree holding none is LLR-516's, and on a partly
populated tree IF-230's. The kept failure is LLR-242's. Five clauses no
verified row states were cut. Four were cut at the build: the summary line's
count (twice), the project root's default, and "prints its summary line
alone", narrowed to "prints no such line". The tests still assert them. The
fifth was cut at review round 1. The build's method had described what each
step checks. For the boundary arm, the architecture arm and the release half,
those descriptions were obligations of LLR-244 and LLR-243, which TC-639 does
not verify. That was a clause no verified row stated, so the Deliverable's
first account of this item was wrong. The descriptions are cut, the boundary
half's with them so the four names read alike, and each step is now named by
its design row's term alone.

The sitting found TC-639 in tension with LLR-242's "reports nothing when the
project declares no frame". The plan stopped on it, and the coordinator ruled
the amendment (D4). LLR-242's `detail`, first sentence only, text only, now
reads "The boundary half of the assumption gate reports no finding when the
project declares no frame." Every other sentence and the status are unchanged.
TC-237 is not touched, and its "reports nothing" reads the same way. The
commit hook's two warnings on LLR-242 were expected:

- the amendment rides as snapshot drift until the re-acceptance below;
- `hat_refs` is left as it was on purpose, since a one-word clarification of
  the no-frame sentence moves no perspective.

**Done-when 3: the checks and the tests.** TC-639's tests were not changed.
The evidence cell was regenerated, not written by hand, and is unchanged.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1081/pt/modules tests/test_assumption_gate_absent.py tests/test_checker_census_driven.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py" rev="1ac58b6de's tree, 2026-11-28" -->
- The modules holding TC-639's tests (`test_assumption_gate_absent.py`, and
  `test_checker_census_driven.py` whole) and the four whole-tree modules:
  `98 passed, 1 skipped in 30.04s`. The skip is an empty parameter set in
  `test_dogfood_sync.py`, not this change's.
- `trace.py --root . --regen-evidence`: "trace: every evidence cell is
  current".
- `trace.py --root . --strict`: exit 0, `orphans=0 integrity=0`. Its advisory
  lines are byte-identical to the base's, none names TC-639, and there is no
  repeat advisory.
- `check_trajectory.py --root . --strict`: exit 0, "check_trajectory: clean
  (1078 work item(s), 952 done (88%), 37 cancelled, graph acyclic)."
- `run_menu.py smoke`, on the close-out tree: exit 0. Its lints were clean:
  `trace.py --strict` (`orphans=0 integrity=0`), "check_trajectory: clean
  (1078 work item(s), 953 done (88%), 37 cancelled, graph acyclic).",
  "check_docs: OK - 3750 doc(s), 3860 intra-repo link(s), 0 broken." and
  "check_resync: OK, no shipped path changed (base 38c34ddcb...)". The tier:
  `4050 passed, 3 skipped, 17 warnings in 346.68s (0:05:46)`. CPU was 1144.0 s
  against `cpu-seconds = 540` (wall 347.8 s against 600 s), which the checks
  report but do not judge.

<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="1ac58b6de plus the uncommitted close-out, 2026-11-28" -->

**Acts owed to automated adjudication.**

- **TC-639**: first acceptance (`Drafted`; its text and links changed).
- **LLR-242**: re-acceptance, for an amendment to an `Accepted` row's
  `detail` (its first sentence).

IF-230's first acceptance is still owed from WI-1078, unchanged here. No
routed traced change is made to an `Accepted` row: the new links live on
TC-639, which is `Drafted`.

**Review round 1** (the branch through `ddd2b22b4`).

- Gemini Hydrogen (prose): APPROVE, findings=0.
- OpenAI Sol (code and prose): CHANGES-REQUESTED, one MINOR, adopted by the
  coordinator as worded. TC-639's method described what the boundary arm's,
  architecture arm's and release half's steps check. Those are obligations
  stated by LLR-244 and LLR-243, not by any row TC-639 verifies, so Done-when
  2's every-clause condition was unmet despite this Deliverable's claim. Sol
  asked for the four design-term names to stay and the descriptions to go.
  Narrowing the text was preferred to adding links that no test drives.
- The coordinator's ruling: all four steps are named by their design-row
  terms alone, the boundary half's description dropped too so the names read
  alike. `verifies` stays LLR-242, LLR-516 and IF-230.
- The fix, `2ec3650f2`, cuts the four descriptions from TC-639's method. It
  also corrects the Done-when 1 and 2 accounts above, the log fragment, and
  the plan's clause table, section 4 text and D8. No test changed, and the
  evidence regenerated as current.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1081/pt/r1 tests/test_assumption_gate_absent.py tests/test_checker_census_driven.py; python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="2ec3650f2's tree, 2026-11-28" -->
After the fix:

- TC-639's modules: `42 passed in 22.66s`.
- `trace.py --root . --strict`: exit 0, `orphans=0 integrity=0`, its advisory
  lines byte-identical to the base's, none naming TC-639.
- `check_trajectory.py --root . --strict`: exit 0, "check_trajectory: clean
  (1078 work item(s), 953 done (88%), 37 cancelled, graph acyclic)."

**Review round 2** (narrow, over `ddd2b22b4..2ec3650f2`, round 1's finding
and the coordinator's ruling prepended, the rows TC-639 verifies given
whole): OpenAI Sol `VERDICT: APPROVE findings=0`; Gemini Hydrogen
`VERDICT: APPROVE findings=0`.

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from the
eleventh sitting's RETURN of TC-639 (WI-1079; its verdict, the specref,
and its `## Dispositions` draft, which this row carries; the sitting ran
on trunk, so the coordinator files its follow-up rather than leaving a
draft block for intake).

TC-639 (`Drafted`, WI-1078) holds the tests of the assumption gate's
absent-registry line: on a tree lacking a registry a step reads, each of
the gate's four steps names it, exits 0 and prints no failure label, and a
partly populated enabled gate still fails. It verifies LLR-242 alone. The
sitting returned it: LLR-242 is the boundary half only and states no
absent-registry line (it says that half "reports nothing when the project
declares no frame"), while TC-639 speaks of "the assumption gate's four
steps" without naming them and leaves out the rows whose obligations it
drives: the other steps' design rows and the absent-input protocol
(LLR-516, accepted at the same sitting). WI-1078's review had dropped
IF-230 from its `verifies` as a repeat of LLR-242's link, which left the
row with that one target.

The gate's steps and their rows, inferred at filing from the rows' titles
and the gate's implements line (SR-205, SR-206, SR-212; LLR-242 to
LLR-244): the assumption-gate step is the boundary half (LLR-242, SR-205);
the crossing-allocation and interface-allocation steps are the boundary and
architecture arms (LLR-244, SR-212); the assumption-evidence step is the
release half (LLR-243, SR-206). The build confirms or corrects this from
the code before it changes TC-639.

## Done-when

- [x] TC-639 names each of the four steps in its text, and its `verifies`
      names every row whose obligation its tests drive: LLR-516 (the
      absent-input protocol: the naming, exit 0, no failure label) and the
      design row of each step it drives (LLR-242, LLR-243, LLR-244, as the
      code confirms), and no row whose obligation it does not drive.
- [x] TC-639 states nothing the rows it verifies do not: the
      absent-registry line is LLR-516's obligation, and the kept failure
      on a partly populated tree is LLR-242's; no accepted row is amended
      to make room for it unless the build shows one must be, in which case
      it stops and asks.
- [x] `trace.py --strict` passes with no repeat advisory for TC-639, the
      three row rules hold for TC-639's text, and the tests it names still
      pass.
