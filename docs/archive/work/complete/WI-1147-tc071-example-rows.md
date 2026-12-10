+++
id = "WI-1147"
title = "TC-071 plants example rows in its briefs' sources and declares a hat that applies to the work item"
workstream = "requirements"
sr_refs = ["SR-155"]
needs = ["WI-1146"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1147`, cut at `ecddb8e09`, from
this spec alone (`planmode = "none"`), with the commit hooks on, by one
builder. No id was minted, no status moved, no snapshot was taken in the
worktree, no code changed, and there is no decisions record. The
[build record](../../../plans/WI-1147/record.md) holds each changed cell's
before and after text, the phrase-by-phrase check against LLR-071, the
fixture facts, the breakage runs, the dry run and every run's command and
tree.

- `f760788f7`: TC-071's `method` and `expected`, its tests, the regenerated
  views.
- The commit after it: this close-out (the record, this Deliverable, the
  move, the log fragment).

**The fixture facts.** Each the spec states held: the assembly fixture
already held an example requirement row (SR-000, its requirement text
"ignored stub") and an example interface row (IF-000, its data "example
stub"); only the surface test tagged to TC-171 asserted their ids absent,
from the surface, and no TC-071 assertion checked a brief for them; the
round's fixture held no example row; and its roster's one hat applies
always. Both surfaces drop a row whose id ends `-000`, so the round's new
rows are SR-000 and IF-000. The arbiter's template declares neither surface
slot, so the arbiter's brief carries no example row by its template.

**Done-when 1 (D1): example rows.** TC-071's Method now ends: "Both
repositories also hold an example row in the requirement registry and one
in the interface registry, each with a marker in a cell the allowlist
carries for a real row: the requirement text and the interface's data."
Its Expected adds, after "so no sentinel appears in any.": "Neither example
row's marker appears in any planner, critic or arbiter brief." The round's
fixture gains SR-000 and IF-000, each holding its marker (IF-000 IF-001's
twin but for its id), and two new assertions (the requirement row's marker
and id absent; the interface row's marker and id absent) run over every
brief: the shipped-template and the override-template assemblies, each hat,
and every planner, critic and arbiter brief of the round. Each passes on
the code as it is and fails on a one-line breakage of the example-row
drop, then restored, `git status` unchanged. The shared rule (`- return
not row_id or row_id.endswith("-000")` / `+ return not row_id`) and the
requirement surface's use of it alone (`- if _skip(sid):` / `+ if not
sid:`) each turn the requirement row's assertion red (`AssertionError:
assert ('ignored stub' not in 'You are an ... contract.\n'`), and the
interface surface's alone (`- if _skip(iid):` / `+ if not iid:`) the
interface row's (`AssertionError: assert ('example stub' not in 'You are
an ... contract.\n'`), each time in the planner's and the critic's shipped
and override assemblies and the round test, with TC-171's surface test
beside them: `6 failed, 29 passed` each, and the round test alone `1
failed` each. The arbiter's cases stay green: its template declares no
surface slot.
<!-- fig: derived="run B2 in the build record's run table (docs/plans/WI-1147/record.md, section 9): python -I D:/rt1147/breakage.py <worktree> E1..E3 on the staged tree 77d9b5a1a" -->

**Done-when 2 (D2): a hat that applies.** TC-071's Method now reads "with a
hats roster declared that holds a hat applying to the work item, and the
work item's requirement reaching a component"; its Expected ends: "The
question of the hat applying to the work item appears in every planner
brief of the round and in no critic or arbiter brief." The assertion that
checks it, already present and unchanged:
`test_a_round_composes_each_brief_from_the_allowlist_alone`, `assert
HAT_ASKS in brief` over both planner briefs and `assert HAT_ASKS not in
brief` over both critic and both arbiter briefs, `HAT_ASKS` the question of
the round roster's one hat, which applies to the work item. Proved by the
roster's one hat made to apply to nothing (its applies-when `always` made
`tags contains "nothing"`, one line of the round's fixture):
`AssertionError: assert 'PERSPECTIVE-QUESTION-MARK?' in 'You are an
independent planner. ...'`, `1 failed, 34 passed`, so the perspective
conditions cannot hold on an empty block; the critic's brief given the
planner's perspective slots (`- "PLAN": plan_text[plan],` / `+ "PLAN":
plan_text[plan] + str(hat_slots),`) and the arbiter's (`+
"OPERATOR_PROMPT": (row.get("Title") or wi).strip() + str(hat_slots),`):
`assert 'PERSPECTIVE-QUESTION-MARK?' not in ...`, `1 failed, 34 passed`
each. Each file restored, `git status` unchanged. No assertion changed
for D2.
<!-- fig: derived="run B2 in the build record's run table (docs/plans/WI-1147/record.md, section 9): python -I D:/rt1147/breakage.py <worktree> H1..H3 on the staged tree 77d9b5a1a" -->

**Done-when 3: the rules, the evidence, the dry run, the row owed.** Each
new phrase is LLR-071's own (LLR-071's "example rows contribute nothing",
its surfaces' cells and its planner-only perspective block, whose hats
LLR-168 selects as those applicable; "question" is the roster's word for
the text a hat puts into the brief); no code names, no narrated change,
and every other phrase of TC-071 byte-exact (record, section 5). TC-071's
evidence regenerated from the tags: `trace: every evidence cell is
current` (its module). `check_resync: OK, no shipped path changed (base
ecddb8e0934a7192733bec44a44f4d25e6d48b13)`: the changed paths are the
repo's own test-case registry, its test module and generated views. In a
throwaway clone `D:/rt1147/dry` (run D1, `ecddb8e09` with commit 1's staged
diff applied, tree `77d9b5a1a`, `f760788f7`'s): `intake.py snapshot --reaccepts
TC-071` (`RE-ACCEPTED: TC-071 — recorded in the snapshot's stamp`), then
`trace.py --root . --strict`: exit 0, `Traceability: SN=31 SR=144 LLR=409
TC=489 orphans=0 integrity=0 ... budget-findings=0 components=4
component-findings=0 interfaces=250 interface-findings=0 ...`, no draft,
and no line naming TC-071 or LLR-071 (the one line naming SR-155 is its
standing no-Form advisory). The act's copy changed TC-071 alone and left
the record copy equal to the live registry.
<!-- fig: cmd="python project-trajectory/scripts/intake.py snapshot --reaccepts TC-071; python project-trajectory/scripts/trace.py --root . --strict" rev="ecddb8e09 + the staged diff of commit 1 (tree 77d9b5a1a)" -->

| Row | Cells written | Cells moved against its record copy | Act owed |
|---|---|---|---|
| TC-071 (`Accepted`, its amendment unblessed) | `method`, `expected` | Expected, Level, Method | amendment |

TC-071 goes to one amendment sitting whose preface shows SR-155's chain,
as accepted context not under judgement, verbatim from the registries at
the filing commit: SR-155; LLR-069, LLR-070, LLR-071, LLR-072, LLR-073,
LLR-074, LLR-076, LLR-095, LLR-096, LLR-132 and LLR-168; TC-069, TC-070,
TC-071, TC-072, TC-073, TC-074, TC-076, TC-097, TC-098, TC-162 and TC-759.
SR-155, LLR-071, LLR-168, LLR-639, TC-759, TC-171 and every other row are
unchanged, and no answer here changes what one says.

`trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exit 0 (run S1, on `f760788f7`'s tree: `Traceability: SN=31 SR=144 LLR=409
TC=489 orphans=0 integrity=0 ...`; `check_trajectory: clean (1144 work
item(s), 1024 done (90%), 37 cancelled, graph acyclic).`; run R2 on this
close-out: `check_trajectory: clean (1144 work item(s), 1025 done (90%), 37 cancelled, graph acyclic).` and `trace.py --strict` `orphans=0 integrity=0`).
<!-- fig: derived="runs S1 and R2 in the build record's run table (docs/plans/WI-1147/record.md, section 9)" -->

**The tests run.** Each figure is one run of the build record's run table
(section 9), with its command and tree. Commit 1 (`f760788f7`, tree
`77d9b5a1a`): R1, `run_menu.py iterate`, `51 passed in 26.27s`, `iterate:
passed in 26.9s wall.`; P1, the two modules, `78 passed in 2.75s`; M1, the
53 modules (the 49 naming the unmapped test-case registry, which hold the
two modules and one whole-tree test, and the other four whole-tree
tests), `2471 passed, 1 skipped, 7 warnings in 1985.04s (0:33:05)`. The
close-out: R2, records only, `iterate: no test - the change is records or lint-held state`, the four lints `ok`, `iterate: passed in 20.7s wall.`; P2, the two modules and the five whole-tree
tests, `146 passed, 1 skipped in 7.41s`.
<!-- fig: derived="runs R1, P1, M1, R2 and P2 in the build record's run table (docs/plans/WI-1147/record.md, section 9)" -->

**RESYNC:** none: no shipped path changed; `check_resync: OK, no shipped
path changed (base ecddb8e0934a7192733bec44a44f4d25e6d48b13)`.

**Deviations from the spec:** none.

**Found, not fixed:** nothing.

**Review.** Round 1, over `ecddb8e09..195b1514c`: Sol (the whole diff)
and Hydrogen high (the prose and registry text) each approved with no
findings. Nothing changed after the review but this record.

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator at the close
of the forty-fourth sitting (WI-1146, an independent Claude Opus session,
SR-155's chain shown beside the brief), which left TC-071's amendment
MEANING, not blessed, for the fourth time, naming two gaps (its D1 and D2)
and stating that the rest of the amended text matches LLR-071 and needs no
change. The specref's Dispositions are this row's source. LLR-071's text
needs no change.

**D1. Example rows.** TC-071's Expected says example rows are dropped
(LLR-071: "example rows contribute nothing"), but its Method plants nothing
in an example row. What the tests hold today (the coordinator's reading,
to be confirmed by the builder): the assembly fixture already writes an
example requirement row (SR-000, its requirement text "ignored stub") and
an example interface row (IF-000, its data "example stub"), and only a
surface test tagged to another test case asserts their ids absent from the
surface; no TC-071 assertion checks a brief for them, and the round's
fixture holds no example row. The Method holds an example row in the
requirement registry and one in the interface registry, in the assembled
briefs and in the round, each with a marker in a cell the allowlist
carries for a real row (the requirement text; the interface's data), and
the Expected states that neither marker appears in any planner, critic or
arbiter brief. Dropping the clause instead would leave LLR-071's example
rows clause verified by no test case in SR-155's chain.

**D2. A hat that applies.** "A hats roster declared" does not require a
declared hat to apply to the work item, so the perspective-block
conditions could hold on an empty block. The round's fixture already
declares a hat whose applies-when holds always, and the round test already
asserts its question in each planner brief and in no critic or arbiter
brief. The Method states that the roster holds a hat applying to the work
item, and the Expected names that hat's question as appearing in every
planner brief of the round and in no critic or arbiter brief. Text only,
unless the builder finds the test does not hold this.

Each new or changed assertion drives behaviour the code has, and is proved
by a one-line breakage; read the code and the tests (`tests/test_plan_briefs.py`)
and state any fact here found false before building on it. Nothing else in
TC-071 moves: the verdict's re-entry clause names the rest as matching
LLR-071.

## Scope answers

- **S1.** One deliverable: TC-071's amendment closed (SR-155), presented to
  one amendment sitting with SR-155's chain shown as at the forty-fourth.
- **S2.** No authority moves.
- **S3.** One test case's text and its tests; no code. Bounded to supported
  workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`, S4's cheap-test case: the row restates one
  test case's text over behaviour the code already has (an example row
  contributing nothing; a hat that applies reaching the planner's brief)
  and adds at most fixture rows and assertions; it adds no code path and
  constructs nothing a plan step would check, and each changed assertion is
  specified whole by one test and its one-line breakage.
- **S5.** No new component, interface or row; no row but TC-071 changes.
- **S6.** Needs WI-1146 (the verdict).

## Done-when

- [x] D1: TC-071's Method holds an example requirement row and an example
      interface row, each with a marker in a cell the allowlist carries for
      a real row, in the assembled briefs and in the round; its Expected
      states neither marker appears in any brief; the tests plant them and
      assert it, each new assertion proved by a one-line breakage, quoted.
- [x] D2: TC-071's Method states the roster holds a hat applying to the
      work item; its Expected names that hat's question in every planner
      brief of the round and in no critic or arbiter brief; the assertion
      that checks it is named, and proved by a one-line breakage, quoted.
- [x] Under the three row rules, each phrase LLR-071's or SR-155's own; the
      evidence regenerated; a dry run before the close-out (HANDOFF §9):
      TC-071 re-accepted with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted; the Deliverable lists TC-071 owed
      to one amendment sitting with SR-155's chain shown; `trace.py
      --strict` and `check_trajectory.py --strict` pass.
