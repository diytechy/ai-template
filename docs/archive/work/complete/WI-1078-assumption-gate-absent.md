+++
id = "WI-1078"
title = "The assumption gate names each absent registry it would read, as IF-144's absent-input part asks"
workstream = "process"
specref = ""
sr_refs = ["SR-006"]
needs = ["WI-1075"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1078`, cut from `refactor_again`
at `8c534943e`, with the commit hooks on, under the plan
[`docs/plans/WI-1078/plan.md`](../../../plans/WI-1078/plan.md) (revision 1).
The coordinator approved it on 2026-11-28 before any build. D1 was confirmed,
with the step-to-registries map kept directly beside the step's reads. D2
to D4 and D6 to D9 were confirmed. D5 was narrowed: IF-230 is an interface
row, so its `data` keeps the command form and its `notes` the policy key,
each amended only to add the new line. Only TC-639 was minted. No status
moved, no snapshot was taken, and there is no decisions record: IF-230 as
amended states every choice, or the choice is about conducting the run.

- `884b66a72`: the plan.
- `43b950c22`: the build: the tests, the code, IF-230, TC-639, the
  regenerated views and the RESYNC entry.
- The commit after it: this close-out.

**Done-when 1: each step names each registry it reads that the tree
lacks.** Before its summary line, a step run on such a tree prints one
unlabelled line, `<step>: absent, read as empty: <path>, ...`. The paths
follow one fixed order: the needs file, the requirements, the design rows,
the test cases, the frame, the assumptions registry, the interface registry,
and then `docs/test/observations/` for the observation records.
`check_assumption_gate.py` gains `INPUTS` (each input, with the carrier
suffix sets the loader resolves it under), `READS` (the inputs each step
reads, directly beside `step_findings`) and `absent_inputs`. `main` prints
the line when the list is not empty. The module docstring and its
`Contract IF-230` body say so. The table was confirmed from the code with
one correction: `assumption-evidence` does not read the frame, because
`_evidence_findings` reads as framed whatever the crossings are. Each file is
one input, and so is the records' directory. The acceptance acts and the
source scan are not registries, and they are not named. A file present under
any carrier its tiers are read from is not named, even when it holds no row.
A registry the step does not read is never named. A tree holding every
registry a step reads prints as today. This repository's output for all four
steps is byte-identical before and after (sha256 `d36523cf...f535a6` both).

**Done-when 2: none present, or partly present.** On a tree holding none of
a step's registries, the step exits 0 with no failure label, with the gate
off and with it on. The naming is read from the file system after the load.
It takes neither the rows nor the findings and reaches one `print`, so every
finding, its label, the fold, the count and the exit code stay as they were.
The census drives the enabled gate on a tree with a frame, a requirement
that is not coincident and no assumptions registry. It still fails, exiting
1 with today's failure line and summary line; only the naming line is added.
The same tree with the gate off gives the advisory and exit 0, and gets the
same added line.

**Done-when 3: coverage bound.** The shipped steps on the trees the kit
produces or supports (PROCESS.md section 6, "Review threat model"). The
tests drive the empty tree, partial trees and a tree holding every registry
with no row. Each supported carrier of the needs file and the requirements
is driven as present. Measured as well: the fresh scaffold names only
`docs/test/observations/` on `assumption-evidence`, and this repository
names nothing.

**Done-when 4: the census.** `tests/test_checker_census.py`: the gate's
step tuple became `GATE_READS`, each step's registries in output order, and
its absent-input entry now pins `<step>: absent, read as empty: <all its
registries>` per step. `tests/test_checker_census_driven.py`: one new
function, placed after the advisory test,
`test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict`.
It pins both runs of Done-when 2 line for line. Only the gate's lines
changed; no shared census code changed.

**Done-when 5: the rows and RESYNC.** IF-230 (`Drafted`): `data` gains
", a line naming absent registries" (186 to 219 characters; the trace
check's advisory 160 ceiling was already crossed at 186). `notes` gains "The
line naming absent registries is printed only when the tree lacks a
registry the step reads, and names each such registry; it is not a finding
and never changes the exit code." TC-639 (new, `Drafted`, verifying LLR-242,
which constrains IF-230; review round 1 dropped IF-230 from its `verifies`)
holds the new tests. No `Accepted` row is amended. LLR-242's and
TC-237's "reports nothing" read as "reports no finding": their runs with no
frame already print a summary line. LLR-516 and TC-613 are unchanged. The
RESYNC entry, anchored `[since 8c534943e]`, names the new line and the fresh
scaffold's one changed step.

**Red first** (the tests before the code, at `884b66a72`'s tree):

- `FAILED tests/test_assumption_gate_absent.py::test_each_step_names_every_registry_it_reads_on_a_tree_holding_none`
- `FAILED tests/test_assumption_gate_absent.py::test_a_step_names_each_registry_it_reads_that_the_tree_lacks_and_no_other`
- `FAILED tests/test_checker_census_driven.py::test_an_absent_optional_input_exits_zero_and_is_named[check_assumption_gate]`
  (`assert (0, False, []) == (0, True, [])`)
- `FAILED tests/test_checker_census_driven.py::test_the_assumption_gate_names_its_absent_registry_and_keeps_its_verdict`
- `4 failed, 6 passed in 3.26s`. The "summary alone" test was green by
  design: it pins what must not change, and it is red against a
  `.toml`-only detection.

**Tests run, after:**

<!-- fig: cmd="python -m pytest -q -p no:cacheprovider --basetemp D:/rt1078/pt/red|green tests/test_assumption_gate_absent.py tests/test_checker_census.py <the gate's three driven census cases>; python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1078/pt/modules <the eleven modules>" rev="884b66a72 plus the uncommitted tests (red), 43b950c22's tree (after), 2026-11-28" -->
- The new tests and the gate's census cases: `10 passed in 4.75s`.
- The module set: `test_assumption_gate_absent.py`, both census modules,
  `test_assumption_gate.py`, `test_assumption_rules.py`,
  `test_check_harness.py`, `test_if_owner_component.py` (the ones `trace.py
  --tests-for check_assumption_gate` lists),
  `test_module_size_ratchet.py`, `test_import_layers.py`,
  `test_complexity_ratchet.py`, `test_dogfood_sync.py`: `335 passed, 2
  skipped in 240.70s (0:04:00)`. The two skips are an empty parameter set
  in `test_dogfood_sync.py` and a coverage-run-only case in
  `test_check_harness.py`; neither is this change's.
- `trace.py --root . --strict`: exit 0, `orphans=0 integrity=0`. One new
  advisory, `repeat: TC-639 names IF-230, which every row it verifies
  already constrains (LLR-242)`, is reported and does not fail `--strict`.
  The strict check asks for no `test_refs` cell on LLR-242.
- `check_trajectory.py --root . --strict`: exit 0.
- `run_menu.py smoke`, on the close-out tree: exit 0. Its lints were
  clean: `check_trajectory: clean (1075 work item(s), 949 done (88%), 37
  cancelled, graph acyclic).`, `check_docs: OK - 3737 doc(s), 3851
  intra-repo link(s), 0 broken.`, and `check_resync: OK, 1 shipped path(s)
  changed; entry anchored at 8c534943e...`. The tier: `4023 passed, 3
  skipped, 17 warnings in 135.09s (0:02:15)`, 4,026 collected of 4,060.
  CPU 638.0 s against `cpu-seconds = 540`, which the checks report but do
  not judge.

<!-- fig: cmd="python project-trajectory/scripts/run_menu.py smoke" rev="43b950c22 plus the uncommitted close-out, 2026-11-28" -->

**Acts owed to automated adjudication.** First acceptances: **TC-639**
(new) and **IF-230** (`Drafted`, `data` and `notes` amended). No `Accepted`
row is amended, and no routed traced change is made to an `Accepted` row
(TC-639's link to LLR-242 lives on the new row).

**Review round 1** (`8c534943e..20e15d9a3`): Gemini Hydrogen (prose)
APPROVE, findings=0, noting the repeat advisory; OpenAI Sol (code and
prose) one MINOR: TC-639's `verifies` repeats IF-230, which LLR-242 already
constrains. Adopted by the coordinator: IF-230 dropped from TC-639's
`verifies`, so the repeat advisory above no longer prints; IF-230 is
reached through LLR-242's `constrains`. Review round 2 (narrow, over
`20e15d9a3..34f549dc9`): Sol APPROVE, findings=0.

**Left for the coordinator.** TC-639 is
appended after TC-613 at the end of `docs/test/test-cases.toml`, where a
sibling's new test case would also land, so that merge may need a hand
resolution.

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1075's Deliverable ("Found, not fixed", its D6; the specref). WI-1024's
slice 3 had listed it among IF-144's measurements; WI-1075's scope did not
carry it.

IF-144's fourth part: an absent optional input exits 0 and names the
absence. Measured at `2a1bff341` on an empty tree, the assumption gate's
step prints one line, `assumption-gate: 0 finding(s), the assumption gate
is off ([checks] assumption_gate), so none fails`, and exits 0. It names
its setting but not the requirement, need, frame or assumption registries
it found absent, so a reader cannot tell "nothing to check" from "nothing
wrong". WI-1075's census accepts the line because it names an absence (the
setting); LLR-516 asks that a run on a tree holding none of the checker's
optional inputs name what it found absent.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1078.md`): the naming is
added without changing what the gate fails (Accepted LLR-242 and IF-230
fail an enabled gate whose frame is declared and whose assumptions registry
is missing); the steps, their registries and the coverage bound are
stated; `planmode` is `single`.

## Done-when

- [x] Each of the gate's four steps (IF-230: the assumption gate, crossing
      allocation, interface allocation and assumption evidence) names in its
      output each registry it reads that the tree lacks. Read from the code
      at `5fc138f56`: the assumption-gate step reads the requirements, the
      needs file (needs and stakeholders), the external frame (entities and
      crossings) and the assumptions registry (assumptions and surfaces);
      crossing allocation, the requirements, the assumptions registry and
      the frame's crossings; interface allocation, the requirements, the
      interface registry, the design rows and the test cases; assumption
      evidence, the assumptions registry, the frame's crossings, the needs,
      the test cases, the requirements and the observation records. The
      plan confirms this table by reading the code. A registry a step does
      not read is never named by it, and a tree holding every registry a
      step reads prints as today.
- [x] On a tree holding none of a step's registries (LLR-516's absent-input
      case), the step exits 0 and prints no failure label. On a partly
      populated tree the gate's findings, their severity and its exit code
      are unchanged: only the naming is added, so an enabled gate that fails
      today on a missing registry (LLR-242, IF-230) still fails.
- [x] Coverage bound: the shipped steps, on project trees the kit produces
      or supports (PROCESS.md §6, "Review threat model").
- [x] WI-1075's census pins the new phrase in the assumption gate's
      absent-input cases, red first against today's output, and a partly
      populated enabled-gate case shows the failure kept.
- [x] Any row stating the gate's output stays true (amended in text only
      under the row rules); a RESYNC entry if the shipped output changes in
      a way an adopter could parse.
