+++
id = "WI-1097"
title = "SR-201 and SR-202 state the assumption tier's frame condition that LLR-238, LLR-239 and their cases already state"
workstream = "requirements"
specref = ""
sr_refs = ["SR-201", "SR-202", "SR-191"]
needs = ["WI-1096"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1097`, cut from `refactor_again`
at `09d0a5d4d`, with the commit hooks on and no plan phase
(`planmode = "none"`). No code or test changed. No id was minted, no status
moved, no snapshot was taken, and there is no decisions record: the two SR
cells state the one choice, which the spec settled at filing.

- `7d36adcbf`: SR-201's and SR-202's acceptance criteria, and the
  regenerated views, in one commit.
- The commit after it: the close-out.

**Done-when 1: the two SR cells.** Each row's acceptance criteria keep
every clause word for word and gain one closing clause. No other cell or
row changed.

- SR-201: "the report is made only where the project's frame declares a
  crossing for an assumption to land on, and with none declared, as in a
  project declaring no frame, nothing is reported."
- SR-202: "an unproven reading is reported only where the project's frame
  declares a crossing for an assumption to land on, and with none declared,
  as in a project declaring no frame, it is not reported."

Why these cells and this scope:

- **The acceptance criteria, not the requirement.** TC-233's and TC-234's
  expected cells already list the condition as part of "SR-201's
  acceptance" and "SR-202's acceptance", so the clause now sits where those
  cases say it does. The tier's accepted siblings carry a vacuity condition
  the same way, in the acceptance criteria alone (SR-193, SR-194, SR-205).
- **SR-202 conditions the report, not the reading.** The release gate
  (SR-206) reads an accepted risk's reading in every project, whatever the
  frame declares: its evidence step (`_evidence_findings` in
  `project-trajectory/scripts/check_assumption_gate.py`) says "SR-206
  exempts no project from the release gate". Conditioning the reading would
  have narrowed what SR-206 relies on. So the reading clauses stay
  unconditioned, and only the report waits for a declared crossing, which
  is what LLR-239 conditions too.
- **The three row rules.** Neither clause names a code file, function,
  flag or test, and neither restates SR-191's rationale. The clause in each
  row is driven by a test its case names (rule 2):
  `test_worklist_and_unproven_risk_report_only_where_a_crossing_is_declared`
  in `tests/test_assumption_rules.py`. TC-234 names it by node. TC-233 names
  its module, which carries TC-233's tag, and the test sits in TC-233's
  section. It asserts both reports beside a declared crossing and
  `observed([]) == ([], [])` with none declared.
- **Status and hats.** Both rows stay `Accepted` and now drift. The
  operator brief (`docs/ratify/CURRENT.md`) lists them beside LLR-238 and
  LLR-239. The commit hook's Hat-Refs warning on both rows was read and
  Hat-Refs left deliberately: `TEST-ENGINEER` stays the lens for a clause
  that scopes when a report is made, and this row is confined to the two
  cells.

**Red first.** The text has no behaviour of its own, and the test driving
the clause already existed, so the red shows that this test drives it. In
the composed observation rule (`observation_evidence_findings` in
`project-trajectory/scripts/assumption_rules.py`), `if not bifs:` became
`if False:`. The test then failed at `tests\test_assumption_rules.py:1685`,
`assert ([], ['assump...ce was read']) == ([], [])`: with no crossing
declared, DA-001's worklist line and DA-002's unproven-risk line were both
reported (`1 failed in 0.23s`). The code was restored with
`git checkout -- project-trajectory/scripts/assumption_rules.py`, and the
test gave `1 passed in 0.14s`.

**Done-when 2: the wording check.**

- **The code's condition.** The composed observation rule returns no
  advisory when the set of declared crossings is empty, which silences both
  the falsification worklist and the unproven-risk advisory. The set is
  empty in two cases: when no frame is declared, because the registry
  loader answers an empty list for an absent registry, and when a frame is
  declared with no crossing.
- **SR-191's condition.** "Where a project declares its frame ..." and "a
  project declaring no frame is vacuous".
- **Where they differ, and how the wording covers both.** On a frame
  declared with no crossing, SR-191's applies-when is met if read
  literally, but the code is silent. The new wording keys on the crossing,
  as the code does: "only where the project's frame declares a crossing for
  an assumption to land on". So a frame declaring none reports nothing. Its
  "as in a project declaring no frame" names SR-191's vacuous case as one
  instance of "none declared". Both corners are covered: no frame (SR-191's
  case and the code's), and a frame with no crossing (the code's case, the
  one SR-191's rationale describes as "no crossing for an assumption to land
  on").
- **Other rows against the new wording.** LLR-238, LLR-239, TC-233, TC-234
  and TC-500, which is SR-202's other child, all agree with it (see below).
  SR-201 and SR-202 have no other child. SR-191 does not disagree: in the
  one corner, the two rows are narrower than its applies-when, not broader,
  so nothing they report falls outside the tier. One related observation
  needs no change. SR-191's text keys the tier on a declared frame, while
  its child LLR-219 keys it on a declared crossing ("Vacuous when the frame
  declares no crossing, as when no frame is declared"). The eighteenth
  sitting blessed LLR-219 against SR-191 at its current text, so this row
  owes nothing there.

**Rule 3 both ways.**

| Check | Finding |
|---|---|
| LLR-238 within SR-201 | Its "reported only where the frame declares a crossing; with none declared nothing is listed" is now SR-201's own closing clause. Its other clauses (each citing requirement, need and Assumption-Refs case once; a failing record as evidence, never writing the standing; advisory, and counted once through the boundary gate when the gate is on) are SR-201's first, second and fourth clauses. It no longer exceeds. |
| TC-233 within SR-201 and LLR-238 | Its "nothing listed where the frame declares no crossing" (expected) and "nothing is listed with none declared" (method) now match SR-201's clause and LLR-238's. The rest was already within. |
| LLR-239 within SR-202 | Its "An unproven accepted risk is reported only where the frame declares a crossing; with none declared it is not reported" is now SR-202's own closing clause. The reading it defines stays unconditioned, as SR-202's reading clauses are. It no longer exceeds. |
| TC-234 within SR-202, LLR-239, IF-217 and IF-220 | Its "an unproven risk is reported only where the frame declares a crossing" (expected) and "reported beside a declared crossing and not with none declared" (method) now match SR-202's clause and LLR-239's. The two interfaces carry no frame condition, and the case does not attribute one to them. |
| TC-500 within SR-202 and LLR-239 | It words the advisory in five histories whose fixture frame declares a crossing (B-01), and it claims nothing for a project with none. It neither exceeds nor contradicts. |
| SR-201 serves SN-043 and SN-008 | SN-043: where the frame declares a crossing, the worklist is unchanged. With none declared, no assumption has a declared crossing to land on, so the tier records no premise for the report to name (SR-191's applies-when; LLR-219 makes the tier's rules vacuous there). SN-008: the report is advisory until the gate is on, and the release gate reads a falsified relied-on assumption whatever the frame declares, so the condition hides no failure from a pass verdict. It still serves both. |
| SR-202 serves SN-043 and SN-029 | The reading is unchanged in every project: bound to the texts at the act, reopened by a failed sample or a changed text, restored only by a reviewed re-acceptance. It still feeds the release gate. Only the advisory waits for a declared crossing. It still serves both. |

**Done-when 3: the checks and the tests.**

<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="the build tree committed as 7d36adcbf (trace) and the close-out tree (check_trajectory), 2026-11-30" -->
- `trace.py --root . --strict`: exit 0. Its summary line ends
  `orphans=0 integrity=0 ... ac-advisories=1 paraphrase-advisories=1`.
  Its whole output is byte-identical to the base's (the same command at
  `09d0a5d4d`), so the two clauses add no advisory: there are still 450
  absolute-term advisories (SR 135).
- `check_trajectory.py --root . --strict`, on the close-out tree: exit 0,
  "check_trajectory: clean (1094 work item(s), 970 done (89%), 37
  cancelled, graph acyclic)." None of its 206 WARN lines names WI-1097,
  SR-201 or SR-202.

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1097/pt/modules tests/test_dogfood_sync.py tests/test_trace_briefs.py tests/test_trace_hats.py tests/test_assumption_rules.py tests/test_accepted_risk.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py" rev="the build tree committed as 7d36adcbf, 2026-11-30" -->
- The modules that read this repository's system-requirement registry
  (`tests/test_dogfood_sync.py`, and `tests/test_trace_briefs.py` and
  `tests/test_trace_hats.py`, which load the live registries); the modules
  holding the tests of the cases verifying the two rows (TC-233's
  `tests/test_assumption_rules.py`; TC-234's and TC-500's
  `tests/test_accepted_risk.py`); and the three whole-tree modules of
  builder rule 5 (`tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`):
  `328 passed, 1 skipped in 56.96s`. The skip is an empty parameter set in
  `tests/test_dogfood_sync.py`, not this change's. No code module changed,
  so no importer is owed.
- The commit hook on `7d36adcbf` passed. Four of its WARN lines name
  SR-201 and SR-202: each row's amendment riding as drift, and the Hat-Refs
  reminder read above.
- `scripts/check_resync.py`: "check_resync: OK, no shipped path changed
  (base 09d0a5d4d...)", so no RESYNC entry is owed.
- No smoke run: no script or test changed.

**Acts owed to automated adjudication.** These are for the next sitting,
which per the eighteenth sitting's dispositions sits SR-201 and SR-202
together with, or before, the four rows they parent.

| Row | Cells | Act |
|---|---|---|
| SR-201 (`Accepted`) | `acceptance_criteria` | re-acceptance (MEANING: the report confined to a frame declaring a crossing) |
| SR-202 (`Accepted`) | `acceptance_criteria` | re-acceptance (MEANING: the unproven-reading report confined to a frame declaring a crossing) |
| LLR-238 (`Accepted`) | `detail` | still owed from the eighteenth sitting, unchanged here |
| TC-233 (`Accepted`) | `method`, `expected` | still owed from the eighteenth sitting, unchanged here |
| LLR-239 (`Accepted`) | `detail` | still owed from the eighteenth sitting, unchanged here |
| TC-234 (`Accepted`) | `method`, `expected` | still owed from the eighteenth sitting, unchanged here |

**Review** (the coordinator, 2026-11-30): round 1 over `09d0a5d4d..3508cceb8`,
OpenAI Sol at low effort and Gemini Neon at low effort, each given the
rows the change relies on (SR-191, SR-206, the four children and TC-500)
and asked to judge the two wording choices: both APPROVE, no findings.

## Context

Filed on trunk on 2026-11-30 by the queue drill's coordinator, from the
eighteenth sitting (WI-1096, the specref). The sitting blessed 40 of WI-1025
slice 3's 44 amendments and left four MEANING, unblessed: LLR-238 and TC-233
(parent SR-201, the falsification worklist) and LLR-239 and TC-234 (parent
SR-202, the unproven accepted risk). Each now states that its report is
made only where the frame declares a crossing, and nothing is reported with
none declared; SR-201 and SR-202 state no such condition, so the sitting
read the design rows as narrowing their parents. Its dispositions offer two
ways out: amend the two SRs, or remove the restriction from the rows and
the code.

**The choice, settled here (the coordinator, 2026-11-30): amend the SRs.**
The restriction is not new behaviour. It is SR-191's applies-when for the
whole assumption tier ("Where a project declares its frame ...", "a
project declaring no frame is vacuous"; its rationale: "Without a declared
frame there is no crossing for an assumption to land on, so the tier
applies only where a frame is declared"), and the code already cites it
("Silent when the frame declares no crossing (SR-191's applies-when)").
Removing it would report assumptions that, by SR-191's own acceptance
criteria, cannot land anywhere. So SR-201 and SR-202 say what SR-191 says,
and the four rows stand as they are.

## Scope answers

- **S1.** One deliverable: two SR cells, text only.
- **S2.** No new authority: requirement text.
- **S3.** The condition is SR-191's, stated once there; SR-201 and SR-202
  carry it as their own applies-when in SR-191's terms, without restating
  SR-191's rationale.
- **S4.** `planmode = "none"`: two cells, the choice settled above.
- **S5.** No state, boundary or code change.
- **S6.** Needs WI-1096 (closed): the sitting whose verdict this answers.

Critiqued 2026-11-30 (Sol one MINOR, adopted: the row is confined to the
two SR cells; Neon low APPROVE with no finding;
`docs/reviews/2026-11-30-scope-critiques/WI-1097.md`).

## Done-when

- [x] SR-201 and SR-202 each state that they apply where the project's
      frame declares a crossing for an assumption to land on (SR-191's
      applies-when), in the requirement or the acceptance criteria, worded
      so that LLR-238's and LLR-239's "only where the frame declares a
      crossing" is the parent's own condition. Text only: both stay
      `Accepted` and drift, owed to the next sitting with LLR-238, LLR-239,
      TC-233 and TC-234. No other cell or row changes in this row: a row
      the check below finds disagreeing with the new wording is described
      in the Deliverable and scoped separately before anything changes it.
- [x] The wording is checked against the code's condition (an empty set of
      declared crossings silences both reports) and against SR-191's ("a
      project declaring no frame is vacuous"): where they differ (a frame
      declared with no crossing), the Deliverable says how the new wording
      covers both.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; no
      shipped file changes, so no RESYNC entry.
