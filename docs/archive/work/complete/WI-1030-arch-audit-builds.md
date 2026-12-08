+++
id = "WI-1030"
title = "Checks A and C, and the run menu's audit gains its architecture and hats parts with an independent critique"
workstream = "process"
sr_refs = ["SR-159", "SR-161"]
specref = ""
needs = ["WI-1021", "WI-1024", "WI-1025"]
buildtier = "medium"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1030`, cut from `refactor_again` at
`c0bf33e5c`, from the plan `docs/plans/WI-1030/plan.md` (`planmode =
"single"`, committed at `3b054eba7` with the coordinator's answers D1 to D7),
with the commit hooks on. The per-commit record, with every check's summary
line, red-first line and breakage proof, is `docs/plans/WI-1030/record.md`.
Ids minted from the brief's ranges only (SR 253; LLR 627 to 634; TC 747 to
754; IF 333 to 336), then `trace.py --root . --bump-ids`. No status moved, no
snapshot was taken, and there is no decisions record (no call here falls
outside a row).

- `547a58f64`: checks A and C, check A in the traceability check, SR-253,
  IF-333, LLR-627, LLR-628, TC-747, TC-748.
- `d45d31969`: the dashboard's advisory section.
- `e2fbff0c5`: the audit, its parts and halves, the filing; IF-334 to IF-336,
  LLR-629 to LLR-633, TC-749 to TC-753; IF-022 and TC-431 amended.
- `24563efa5`: the audit-critique skill; LLR-634, TC-754.
- `73a9379e3`: SR-253's fan-out re-stamp (the dry run's one advisory).
- `cd157641a`: the close-out.
- `4e35b35c0`: review round 1's fixes; the commit after it, its record.

**SR-253 (D5)**, `Drafted`, one `shall`: the value-domain defects and each
software component's dependency matrix reported as advice that changes no
verdict, naming every endpoint the matrix cannot place, and an on-demand audit
over a closed set of parts, each running its mechanical instruments into one
findings bundle, the architecture and perspectives parts then an independent
critique session from the enabled route pool (the ruled-cover part is
mechanical only), refusing when the pool holds no eligible route, filing
through intake and writing nothing to the requirement and architecture
registries. (Narrowed in review round 1 with SR-253's own text.)
Its needs are the ones item 12 serves: SN-040 (a repeatable account of why the
system is divided into its components, which checks A and C and the
architecture critique supply), SN-041 (a part changed without reworking
unrelated parts, which an under-decomposed component prevents) and SN-036
(each need examined from every relevant perspective, which the hats recheck
puts again after the roster changes). SN-023 and SN-024 were weighed and left
out: the dashboard section is a view of SR-253's checks, not a new obligation
on the dashboard, and SN-024 asks for adjudicated acceptance, which the audit
never gives. Its `hat_refs` are MAINTAINER (a decomposition whose reasons live
only in a session) and TEST-ENGINEER (evidence that hides its limits, which
the missing-endpoint list and the zero-input notices answer). Boundaries B-09
(the console reports and dashboard) and B-10 (the model runner the critiques
launch). SR-159 and SR-161 are not amended, and no new row cites them.

**Done-when 1, check A.** `arch_checks.domain_check` reads each interface's
effective form through the effective-contract reader and each design row's
`dimensions` cell through the permutation parser, and reports the three closed
classes (LLR-627): a duplicate label, case folded, in a braced list, a pipe
list, a middle-dot list of labels or integer codes, or a `set{}` dimension; a
catch-all (`unknown`, `other`, `misc`, `else`, `default`) with no declared
behaviour; and a boolean cluster, two `bool` dimensions, two boolean
declarations on a form, or two `whether` switches in one `;` clause (D1, the
row stating what it counts). A half with no input is a notice. `trace.py`
prints both as warnings, counts the findings on its summary line
(`domain-advisories=<n>`) and lists both in its report; `exit_code` is
unchanged. The dashboard's How (SW architecture) tab renders them. On this
tree: five boolean-cluster findings (IF-089, IF-200, IF-246, IF-248, IF-294)
and the notice that no design row declares a dimensions cell.
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev=73a9379e3 -->
Red first: `ERROR tests/test_arch_checks.py - FileNotFoundError: ...
arch_checks.py`; then `AttributeError: 'Findings' object has no attribute
'domain_advisories'`. Breakages (each restored byte-exact): the case fold, the
declared-behaviour arm, `BOOLEAN_MIN = 2 -> 3`, the zero-input notice, and the
console line in `trace.py` each turn one test red (record, commits 1 and 2).

**Done-when 2, check C.** `arch_checks.dependency_matrices` groups the
inventoried modules by their `Component:` headers, builds each software
component's import matrix, and reports its propagation cost, its hubs (total
intra-component degree at least three or a fifth of its modules rounded up),
its clusters and whether it is a candidate (two or more clusters, or more than
ten modules at a propagation cost of at least one fifth), ranked by
propagation cost times size (D2). Component-level edges come from the imports
between components and the interface rows (`file` rows' consumers and
requestors, every row's requestors), with the cycles among components. Every
endpoint it cannot place is named: an unresolved import, a module in no
component, an endpoint no file has taken with a role tag or naming its
owner's own component, an interface whose contract no source module states
(LLR-628). The dashboard renders it as a suggestion, each component's module
grid, hubs, clusters and unplaced endpoints, under a banner. On this tree
CMP-008 ranks first (56 modules, 201 import edges, propagation cost 0.25,
separable clusters), then CMP-009 and CMP-007; CMP-006 (43 modules, 0.17) is
no candidate.
<!-- fig: cmd="python -c (arch_checks.matrix_lines over arch_checks.dependency_matrices of the repository root, in process)" rev=547a58f64 -->
Breakages: the hub threshold (`>=` -> `>`), the coupling bound, the top-view
bound (`>` -> `>=`), the untaken-endpoint arm, the mutual-reachability cycle
test, the vacuous component's candidate flag, and the section's three guards
in the view and the facade each turn one test red.

**Done-when 3, the part set** (LLR-629, IF-336). `run.cmd audit` runs
`audit.py`: no argument runs `ruled-cover`, `arch` and `hats` in that order,
one name runs that part, and any other argument (the retired `smoke`
included), or a second one, exits 2 naming the set and writes no bundle;
through the run menu as directly (`run_menu.py` and the launchers unchanged:
the plan was right that they forward the argument). Breakage: `if len(parts)
== 1 and parts[0] in PARTS:` -> `if parts[0] in PARTS:` turns the refusal test
red.

**Done-when 4, the arch part** (LLR-630, LLR-631). Its mechanical half runs
the architecture rules (`trajectory_arch`'s, through
`arch_checks.architecture_findings`), checks A and C, `check_complexity.py
--mode report`, `check_readability.py`, `check_dupes_census.py` and
`gen_arch_map.py` (the map written into the bundle), then each line of the new
`[audit] tools` key (empty by default, D4), writing every step's command,
status, exit code and output to one bundle (`out/audit/<stamp>/bundle.json`
and `findings-bundle.md`); a declared program not on the path, or a module the
interpreter cannot find, is recorded `not-installed` and fails nothing.
Its judgement half launches one session on a brief naming the bundle, the map,
the registries, the runtime flows and `docs/rubrics/architecture-decomposition.md`
(anchors cited by id), asking for the components ranked by what a refactor
would gain. Breakages: the module probe (`-> return True`) and the excerpt
bound turn their tests red.

**Done-when 5, the hats part** (LLR-632). Its mechanical half runs `hats.py
audit`; its judgement half resolves the scope (`--needs all|SN-NNN[,...]`, an
unknown or example need refused, exit 2) and cuts the needs into batches
(`--batch-size`, four by default, D7; below one refused, exit 2), one session
per batch, each need with its requirements and its applicable perspectives
from the roster's evaluator; no roster or no live need launches nothing.
Breakages: `if size < 1:` -> `< 0` and the unknown-need list emptied each
turn the refusal test red.

**Done-when 6, the judgement halves** (LLR-633, IF-334, IF-335). The route
comes only from the enabled pool, the strong tier or `--route` (D7); an absent,
empty or comment-only `docs/agents-enabled` refuses with exit 2, naming the
file and how to enable a route ("add a route id from docs/agents.toml to
docs/agents-enabled, one entry per line"), with no fallback to `[agent-loop]`
(D3); the session runs through the session service; a session that changed a
file under `docs/requirements/`, `docs/test/` or `docs/runtime-flows.md` is
refused and files nothing; a clean session's `## Dispositions` blocks are
filed through `intake.file_audit_findings`, the one mint, an `[open_item]`
table minting its pending open item beside its work item, all or nothing.
Breakages: the empty-pool arm, the spine guard, the strong tier (`-> "quick"`),
the parse refusal and the mint call each turn their test red.

**Done-when 7, the skill.** `project-trajectory/skills/audit-critique/SKILL.md`
(`scope: kit`, shaped like `render-dashboard-critique`) states both procedures
and the shared rules, citing the rubric by path and anchor ids and restating
none (LLR-634); `skills/INDEX.csv` regenerated; `.claude/` and `.agents/`
copies byte-identical. Breakages: an anchor restated, the dispositions rule
dropped and a drifted copy each turn their test red.

**Done-when 8, the tests.** `tests/test_arch_checks.py` (TC-747, TC-748) and
`tests/test_audit.py` (TC-749 to TC-754) cover each check A class, check C's
missing endpoints, the part selection and refusal, a declared tool that is
absent, and the empty-pool refusal (driven for real). No test calls a model:
the judgement halves launch through the session service onto a stand-in agent
script (the kit's fake-agent pattern). Every importer of a changed module ran
green, per commit, beside the iterate checks (record):
- commit 1: iterate `2282 passed, 3 skipped, 7 warnings in 449.06s`; the
  narrowed-away importers of `trace.py` and the manifest, `2 failed, 1913
  passed, 2 skipped in 1824.99s`, both reds this change's own and fixed, then
  `158 passed, 1 skipped in 31.14s`;
- commit 2: iterate `936 passed in 180.70s`; importers `537 passed, 1
  skipped in 299.14s`;
- commit 3: iterate `1350 passed, 17 skipped in 216.46s`; importers of
  `intake.py`, the audit and the templates `2473 passed, 1 skipped in
  2376.66s`;
- commit 4: iterate `387 passed in 54.08s`; skills importers `1045 passed, 2
  skipped in 363.23s`;
- commit 5: iterate `16 passed in 24.51s`.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate; python -m pytest <the importer modules listed in docs/plans/WI-1030/record.md> -q -n 6" rev="547a58f64..73a9379e3, each at its own commit" -->
Each commit's `trace.py --root . --strict` and `check_trajectory.py --root .
--strict` passed (`orphans=0 integrity=0 ... interface-findings=0`; `clean
(1125 work item(s), ...)`).

**Done-when 9, the RESYNC entry.** "The value-domain advisories and the
per-component dependency matrix, and the run menu's audit with its
architecture and perspectives parts [since c0bf33e5c]" (variant F): the two
checks, the dashboard section, the audit and its parts, the skill, and the
refusal with no route enabled and how to enable one (D3). Forced migrations:
none; the `[run] audit` line, the `[audit]` section and the `.gitignore` line
are optional lines an adopter adds to take the audit. The shipped template's
`[run]` is now active with the audit (D3), its examples still commented.
WI-1032, the configuration fold, will carry the new `[audit]` section (D4).

**The existing rows (D5(a)).** LLR-047 (the run menu forwards the part as one
argument), LLR-370 (it states the ruled-cover rule and report, not the audit),
LLR-168 and LLR-251 (the roster reader and `speaks_for`, read through the same
loader) stay true and are untouched. The change falsified TC-431 instead,
which said the declared audit action runs the report alone; it is amended
(below). IF-022 (`Drafted`) gains the `[audit] tools` clause in its contract
body and cell.

**The dry run** (before this close-out; the answers' condition). In a
throwaway clone of the branch at `73a9379e3` under `D:/rt1030/` (deleted after),
a scratch script set `status = "Accepted"` on SR-253, LLR-627 to LLR-634 and
TC-747 to TC-754, each read `Drafted` first, both registries re-parsed.
- Flips alone, `trace.py --root . --strict`: exit 1, seventeen `FINDING
  (acceptance record)` lines, one per flipped row (`... is ABSENT from the
  docs/archive/last_accepted snapshot`), `orphans=0`, no other finding.
- With the act's record copy written by the kit's own copy step
  (`baseline_snapshot.copy_live`, the step `intake.py snapshot` calls, run on
  the clone by the script; the act itself was not run; it left TC-431 owed,
  its amendment), then `trace.py --root . --strict`: exit 0, no FINDING line,
  `Traceability: SN=31 SR=143 LLR=403 TC=483 orphans=0 integrity=0
  verified-mechanized=136 verified-demonstrated=7 verified-vouched=0
  budgets=4 budget-findings=0 components=4 component-findings=0
  interfaces=249 interface-findings=0 ac-advisories=1 paraphrase-advisories=2
  domain-advisories=5`; `check_trajectory.py --root . --strict` `clean`.
  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict (SR-253, LLR-627..634, TC-747..754 flipped, the record copy written)" rev=73a9379e3 -->
- The first dry run, at `24563efa5`, gave the same exit 0 and one advisory,
  `SR SR-253 has 8 direct LLR children, over the declared bound of 7`, fixed
  by `73a9379e3` (SR-253's fan-out re-stamp) before this run. No form,
  orphan, contract-home or hand-over finding was armed by the flips.

**Acts owed, to ONE sitting.**
- First acceptances: SR-253; LLR-627, LLR-628, LLR-629, LLR-630, LLR-631,
  LLR-632, LLR-633, LLR-634; TC-747, TC-748, TC-749, TC-750, TC-751, TC-752,
  TC-753, TC-754.
- Amendment of an accepted row: TC-431, cells `method` ("Read the declared
  audit action: its one step runs the report and nothing else." -> "Read the
  declared audit action and the audit's ruled-cover part: the action runs the
  audit command, and that part's one step runs the report with its
  ruled-cover option and nothing else.") and `expected` ("the audit runs it
  alone" -> "the audit's ruled-cover part runs it alone").
- The interface rows IF-333 to IF-336 are new and `Drafted`, each stating its
  contract in a file of its owner (`arch_checks.py`, `audit_session.py`,
  `intake.py`, `audit.py`); IF-022 (`Drafted`) is amended. None is owed to
  the sitting by this item's brief.

**Review round 1** (range `c0bf33e5c..cd157641a`). Reviewers: Sol
(`gpt-6.1-sol`, reasoning effort low, via `codex exec`, a code half and a docs
half) and Neon (`gemini-4-neon-low`, via `agy`), Neon APPROVE. Sol's findings,
each adopted by the coordinator's ruling, and the fix commit `4e35b35c0`:

- [MAJOR] a declared `{py} -m absent_package.tool` made the module probe raise
  `ModuleNotFoundError` and aborted the audit. Ruling 1: any exception from the
  probe records the tool `not-installed` with the probe's error as the reason
  (`audit._missing`). Red first: `FAILED
  tests/test_audit.py::test_a_tool_whose_probe_fails_is_not_installed_with_its_reason`,
  `ModuleNotFoundError: No module named 'absent_package_wi1030'`. Breakages:
  the probe's `except Exception` narrowed to `ImportError`, and to
  `ValueError` (the empty-name probe), each `-> 1 failed in 0.86s`. LLR-630 and
  TC-750 state and drive it.
- [MINOR] a vacuous component's unplaced endpoints were dropped by both
  renderers, and a report holding only unplaced endpoints hid the dashboard
  section. Ruling 2: every component's endpoints are rendered, and such a
  section is kept. Red first: `FAILED
  tests/test_arch_checks.py::test_a_vacuous_owner_still_names_its_unplaced_endpoints`
  (`assert '  untaken endpoint: IF-001 consumers CMP-002, ...' in
  ['CMP-001: 1 module(s), vacuous', ...]`). Breakages, each `-> 1 failed`:
  the vacuous branch's endpoint lines in `matrix_lines` removed (0.25s); the
  vacuous `_component`'s `_unplaced(matrix)` -> `""` (0.27s); `shown` back to
  non-vacuous components only (0.27s); the guard without `report.missing`
  (0.30s). LLR-628 and TC-748 state and drive it.
- [MINOR] SR-253 gave every audit part a judgement session; `ruled-cover` has
  none. Ruling 3: its requirement and acceptance criteria give the judgement
  half to the architecture and perspectives parts only, one `shall` kept. No
  child or case said otherwise.
- [MINOR] LLR-634's rationale said the briefs reference the skill, while
  `audit_session.py` repeated its rules. Ruling 4: the skill is the rules'
  one home; each brief carries the skill's text whole, read from the skill
  file at launch (the kit's copy beside the scripts, else an agent's copy in
  the repository), then only its session's evidence; with no copy the
  judgement half refuses, exit 2. Red first: `FAILED
  tests/test_audit.py::test_each_brief_carries_the_skill_verbatim_and_no_second_copy`
  (`ValueError: too many values to unpack (expected 2)`) and `FAILED
  ...::test_a_brief_reads_an_agent_copy_and_refuses_with_no_skill`
  (`AttributeError: ... has no attribute 'KIT_SKILL'`). Breakages, each
  `-> 1 failed`: the kit's copy dropped from the copies tried (0.33s); the
  skill's text dropped from the brief (2.11s); the agent copies dropped
  (2.07s); the arch half's refusal skipped (`if why:` -> `if False:`, 2.74s);
  one rule restated in the composer's opening (2.12s). LLR-631, LLR-632,
  LLR-634, TC-751, TC-752 and IF-334's contract state it.

Checks after the fixes: `run_menu.py iterate` (16 changed paths against
`cd157641ad`): the four lints `ok` (`trace.py --strict` `Traceability: SN=31
SR=143 LLR=403 TC=483 orphans=0 integrity=0 ...`; `check_trajectory.py
--strict` `clean (1125 work item(s), 1005 done (89%), 37 cancelled, graph
acyclic).`), tests `327 passed in 40.09s`, `iterate: passed in 40.6s wall.`;
the changed modules' importers and the whole-tree set (`test_arch_checks.py`,
`test_audit.py`, `test_ruled_open_item_cover.py`, `test_import_layers.py`,
`test_module_size_ratchet.py`, `test_complexity_ratchet.py`,
`test_dogfood_sync.py`, `test_resync_pack.py`, `test_gen_trajectory.py`,
`test_dashboard_size_budget.py`, `test_bootstrap.py`), `-n 6`: `255 passed,
1 skipped in 106.67s (0:01:46)`; `check.py --path-triggered` `RESULT: PASS`.
The dry run again, at `4e35b35c0`: flips alone exit 1 with the seventeen
acceptance-record findings and no other; with the act's record copy (TC-431
left owed) exit 0, no FINDING line, `Traceability: SN=31 SR=143 LLR=403
TC=483 orphans=0 integrity=0 verified-mechanized=136 verified-demonstrated=7
verified-vouched=0 budgets=4 budget-findings=0 components=4
component-findings=0 interfaces=249 interface-findings=0 ac-advisories=1
paraphrase-advisories=2 domain-advisories=5`; `check_trajectory.py --strict`
`clean`.
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict (SR-253, LLR-627..634, TC-747..754 flipped, the record copy written)" rev=4e35b35c0 -->

**Where the plan was wrong, and what was built instead.**
- Check C's module matrices hold imports alone. The plan put interface
  `file` and requestor edges inside a component's matrix (`F`/`R` cells), but
  a file may not role-cite an interface its own component owns
  (`role_home`'s tag findings), so no such edge can be placed inside one
  component; they join the component-level edges and cycles, and an
  endpoint naming its owner's own component is named as unplaceable.
- No standalone open item. The plan filed `[open_item]` briefs alone as
  pending open items; the intake mints an open item only beside the work item
  that waits on it (a standalone exit no longer exists), so the audit files
  through the one `## Dispositions` parser and mint, unchanged.
- The RESYNC entry landed with the first commit, not the fourth: the iterate
  lints run `check_resync.py`, which refuses a change to a shipped file with
  no entry.
- The rows' parents: SR-253 alone (D5), not SR-159, SR-161, SR-046 or SR-154.
- The cases' tier is `Full`, not `Smoke`: the audit's tests drive subprocess
  and git flows, and the check tests generate the dashboard, so neither
  module is light under `pytest.ini`'s marking rule.
- `trace.py` grew 6 SLOC, not about 18, with one `domain` field: the
  `analyze` composer budget (240 lines, `test_trace_coherence.py`) refused the
  plan's two fields. `intake.py` grew 7 (D6).
- The plan's `--bundle-dir` is `--bundle`, and its `--no-file` was not built
  (`--mechanical-only` covers a run with no session).
- IF-336's requestor is the external adopter alone; the plan also named
  CMP-009, its own owner.
- The plan expected no change to `tests/test_run_devsetup.py`,
  `tests/test_ruled_open_item_cover.py`, the trace goldens or
  `check_complexity`'s census: the active `[run]` made the devsetup fixture's
  appended `[run]` a duplicate section, the ruled-cover test pinned the old
  audit line (TC-431), the goldens gained the new report section, and the
  commit hook refused five new functions over cognitive complexity 15, each
  decomposed rather than baselined.
- The plan's `Requests: IF-102` on `audit_session.py` was right: the
  cross-component rule requires it.

**Left for the coordinator.** The kit's `check_dupes_census` already warned
(4 groups over its stamped 2) before this change; none of the groups is in a
file this item touched. The spent-id advisory counts LLR-620 to LLR-626 and
TC-736 to TC-746 (other lanes' ranges, below this branch's marks) until those
lanes land.

Deferred open items: none (every call this item met is a coordinator answer,
D1 to D7, recorded in the plan).

## Context

Variant F's tenth row (F-10), filed on trunk on 2026-11-21 (queue-drill
HANDOFF §3.3). It is item 12's builds, which the plan sequences after item
11's migration. Item 12's text pieces landed in phase 1 (WI-979: the
`architecture-decomposition` rubric and skill, the `spine-questions.md`
pointer, the plan-decomposition question). Ruled in revision 35: F-call 7
(check A advisory first; check B waits for a real condition-table use;
check C only as a dashboard suggestion) and item 12's call: one `run.cmd
audit` with `arch` and `hats` parts, on demand only.

**Check A, well-formed value domains.** Over each interface's form, read
through the one effective-contract reader (WI-1025), and each LLR's
`dimensions` cell (WI-1024): duplicate labels, a catch-all with no declared
behaviour, and clusters of booleans standing in for one domain. Advisory.

**Check C, a dependency matrix per component.** From the import graph by
`Component:` header (WI-1021) plus interface file edges and requestor
edges, it suggests where a component is under-decomposed (W3 Autonomy
first). Noisy, so it is a dashboard suggestion only, and it reports missing
endpoints rather than assuming the import graph is complete.

**The audit.** Today `run.cmd audit` (`[run]` in `docs/stack.ini`) runs the
ruled-cover report (WI-1006, complete); its smoke-budget judgement retired
with WI-1113 (2026-12-07).
This row adds the `arch` and `hats` parts (Done-when 3 and 4). Each has a
mechanical half needing no model and a judgement half: an independent
critique session that files candidate work items or open items through
intake and never edits the spine. With an empty route pool, the judgement
half refuses rather than falling back (revision 8). The critique procedure
is a skill shaped like `render-dashboard-critique`.

## Scope answers

- **S1.** Deliverables, in order: (1) checks A and C, advisory; (2) the
  audit's `arch` and `hats` parts and the critique skill. (2) runs (1), so
  they share one lane; (1) may land alone if the lane splits.
- **S2.** No: advisory checks and an on-demand audit whose output is filed
  through intake; nothing gates.
- **S3.** Check A's findings are three enumerated classes; any other shape
  of domain is not judged by it. The audit's part names are a closed set
  (Done-when 3); any other argument is refused.
- **S4.** `single`: two checks, a run-menu action and a skill.
- **S5.** No change to the architecture; instruments for judging it. Its
  cross-component edges are the audit's launch of a critique session, its
  filing through `intake.py` (CMP-008), and check C's read of the import
  graph and headers (CMP-006). The lane's plan names the interface row each
  edge rides and declares a `Drafted` row where none covers it. Re-cut LLRs
  (text only, drifting): LLR-047 (the run menu reader), LLR-370 (the audit's
  ruled-cover part), and the hats LLRs LLR-168 and LLR-251; the plan
  completes the list.
- **S6.** `needs` WI-1021: check C groups the import graph by header;
  WI-1024: check A reads `dimensions`; WI-1025: check A reads forms
  through the effective-contract reader. WI-1006 is complete. No new
  package, tool or service. The optional third-party tools item 12 lists
  stay the adopter's to install and declare.

## Done-when

- [x] Check A reports each of its three classes over forms and dimensions,
      advisory, in `trace.py`'s advisory output and the dashboard.
- [x] Check C renders a per-component dependency matrix as a dashboard
      suggestion, naming missing endpoints.
- [x] `run.cmd audit` takes no argument or one part name from the closed
      set `ruled-cover`, `arch`, `hats` (the `smoke` part retired with
      WI-1113). With none it runs all three in that order; with one it runs
      that part; any other argument is refused, naming the set.
- [x] **The `arch` part.** Its mechanical half runs `trajectory_arch`,
      checks A and C, `check_complexity`, `check_readability`, the
      duplicates census and `gen_arch_map`, plus each tool on the run menu's
      declared audit-tool list (empty by default). It writes their output
      and exit codes to one findings bundle; a declared tool that is not
      installed is reported in the bundle, not failed. Its judgement half
      reads the bundle against `docs/rubrics/architecture-decomposition.md`
      and ranks components by what a refactor would gain.
- [x] **The `hats` part.** Its mechanical half runs `hats.py audit`. Its
      judgement half puts each need's applicable hats' questions to that
      need's SRs, a few needs per session (revision 24), for the scope
      named at launch: one need, a set, or all.
- [x] Each judgement half runs as an independent session from the enabled
      route pool, refusing on an empty pool, and files its findings through
      intake as candidate work items or open items; it writes nothing to the
      spine.
- [x] A critique skill states both judgement halves' procedure, citing the
      rubric rather than restating it; the skills index regenerates.
- [x] Tests cover each check A class, check C's missing-endpoint report,
      the part selection and refusal, a declared tool that is absent, and
      the empty-pool refusal; every importer of a changed module runs green.
- [x] A RESYNC entry (variant F) ships the audit parts in the run-menu
      template; adopters migrate nothing.
