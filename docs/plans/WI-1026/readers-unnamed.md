# WI-1026: readers in components the row does not name

The migration (the spec's Deliverable, Done-when 4) tagged a file only when
its component is one the row's side names. A file of another component (not
the owner's) that reads or calls the interface is an under-declared side: it
is not tagged, since a tag the row does not name is a strict finding, and the
row must name the component first. The coordinator accepted this reading
(2026-12-01); this list is for a later row, noted in the queue-drill hand-off.

Each entry is a candidate found with the test the migration used for the
tagged readers, run over the tree at `bce6607f6`:

- **a `call` row:** a file importing the row's home file and using a name the
  home's binding paragraph gives that row, or any importer where the home
  states one `call` row; a row whose paragraph names its one reader (the spine
  carrier's, the trajectory check's and the work-item converter's per-reader
  rows, IF-102 among them) has none by that test. Where a home's binding
  paragraphs share a name (the baseline snapshot's `SNAPSHOT_DIR` and
  `load_all`), the migration settled the tagged readers by hand; the
  candidates here are not so settled.
- **a file row read across the kit** (the test-case and open-items
  registries, the process settings, the stage record, the status page, the act
  ledger, the decisions records, the declared absences): a file whose code
  names the artifact's path, the scaffolder and its manifest excepted.
- **a command-line, exit-code or output row of a script:** a file whose code
  names the script's file, the scaffolder and its manifest excepted; a file
  naming the script to recognize it (the guard's hooks) is listed too.

A row whose data is one purpose's reading (a planning brief's registries, the
release checklist's sources, the gate's log, the coverage report) has no
reader of that purpose outside its named components by construction.

67 candidates over 38 interfaces: 30 by the `call` test, 7 by the file-row
test, 30 by the script test.

| Interface | Channel | Owner | Side names | Reading file | Its component |
|---|---|---|---|---|---|
| IF-001 | stdout | CMP-006 | CMP-007 | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-005 | stdout | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_common.py` | CMP-008 |
| IF-009 | exit-code | CMP-006 | CMP-007 | `project-trajectory/scripts/review_brief.py` | CMP-008 |
| IF-011 | exit-code | CMP-009 | CMP-007 | `project-trajectory/scripts/check_trajectory.py` | CMP-006 |
| IF-011 | exit-code | CMP-009 | CMP-007 | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-013 | exit-code | CMP-007 | external:downstream adopter | `project-trajectory/scripts/agent_brief.py` | CMP-008 |
| IF-013 | exit-code | CMP-007 | external:downstream adopter | `project-trajectory/scripts/integrate.py` | CMP-008 |
| IF-028 | call | CMP-006 | CMP-007 | `project-trajectory/scripts/traj_parse.py` | CMP-009 |
| IF-040 | exit-code | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_brief.py` | CMP-008 |
| IF-040 | exit-code | CMP-007 | CMP-007 | `project-trajectory/scripts/integrate.py` | CMP-008 |
| IF-042 | exit-code | CMP-006 | CMP-007 | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-043 | exit-code | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_common.py` | CMP-008 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/check_docs.py` | CMP-007 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/check_vocab.py` | CMP-007 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/intake.py` | CMP-008 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/integrate.py` | CMP-008 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/landing_rules.py` | CMP-008 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/schedule.py` | CMP-008 |
| IF-073 | file | CMP-006 | CMP-009, external:downstream adopter | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-075 | call | CMP-006 | CMP-009, CMP-008 | `project-trajectory/scripts/check_assumption_gate.py` | CMP-007 |
| IF-080 | exit-code | CMP-008 | external:downstream adopter | `project-trajectory/scripts/check.py` | CMP-007 |
| IF-089 | call | CMP-006 | CMP-008, CMP-007 | `project-trajectory/scripts/gen_open_items.py` | CMP-009 |
| IF-123 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/check_test_first.py` | CMP-007 |
| IF-123 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/gen_open_items.py` | CMP-009 |
| IF-123 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/pending.py` | CMP-009 |
| IF-124 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/check_test_first.py` | CMP-007 |
| IF-124 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/gen_open_items.py` | CMP-009 |
| IF-124 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/pending.py` | CMP-009 |
| IF-125 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/adjudicate_act.py` | CMP-008 |
| IF-125 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/adjudicate_brief.py` | CMP-008 |
| IF-125 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/amendment_brief.py` | CMP-008 |
| IF-125 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/check_test_first.py` | CMP-007 |
| IF-125 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/intake.py` | CMP-008 |
| IF-126 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/adjudicate_act.py` | CMP-008 |
| IF-126 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/adjudicate_brief.py` | CMP-008 |
| IF-126 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/amendment_brief.py` | CMP-008 |
| IF-126 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/check_test_first.py` | CMP-007 |
| IF-126 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/intake.py` | CMP-008 |
| IF-131 | call | CMP-006 | CMP-006 | `project-trajectory/scripts/check_doc_refs.py` | CMP-007 |
| IF-131 | call | CMP-006 | CMP-006 | `project-trajectory/scripts/review_set.py` | CMP-008 |
| IF-131 | call | CMP-006 | CMP-006 | `project-trajectory/scripts/traj_parse.py` | CMP-009 |
| IF-132 | call | CMP-006 | CMP-009 | `project-trajectory/scripts/check_doc_refs.py` | CMP-007 |
| IF-139 | exit-code | CMP-009 | CMP-007 | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-144 | exit-code | CMP-007 | external:downstream adopter | `project-trajectory/scripts/agent_brief.py` | CMP-008 |
| IF-144 | exit-code | CMP-007 | external:downstream adopter | `project-trajectory/scripts/integrate.py` | CMP-008 |
| IF-145 | exit-code | CMP-006 | CMP-007 | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-148 | exit-code | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_common.py` | CMP-008 |
| IF-154 | cli | CMP-008 | CMP-008, external:downstream adopter | `project-trajectory/scripts/check.py` | CMP-007 |
| IF-176 | call | CMP-006 | CMP-008 | `project-trajectory/scripts/gen_open_items.py` | CMP-009 |
| IF-190 | call | CMP-006 | CMP-006, CMP-009 | `project-trajectory/scripts/census.py` | CMP-008 |
| IF-197 | exit-code | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_brief.py` | CMP-008 |
| IF-197 | exit-code | CMP-007 | CMP-007 | `project-trajectory/scripts/integrate.py` | CMP-008 |
| IF-216 | call | CMP-006 | CMP-006 | `project-trajectory/scripts/check_assumption_gate.py` | CMP-007 |
| IF-233 | cli | CMP-006 | external:downstream adopter | `project-trajectory/scripts/check.py` | CMP-007 |
| IF-233 | cli | CMP-006 | external:downstream adopter | `project-trajectory/scripts/trunk_step.py` | CMP-008 |
| IF-267 | cli | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_brief.py` | CMP-008 |
| IF-267 | cli | CMP-007 | CMP-007 | `project-trajectory/scripts/integrate.py` | CMP-008 |
| IF-274 | cli | CMP-008 | external:agent CLI | `project-trajectory/scripts/kitlib/guard_hooks.py` | CMP-009 |
| IF-275 | stdout | CMP-008 | external:agent CLI | `project-trajectory/scripts/kitlib/guard_hooks.py` | CMP-009 |
| IF-279 | cli | CMP-008 | CMP-008 | `project-trajectory/scripts/kitlib/guard_hooks.py` | CMP-009 |
| IF-280 | cli | CMP-008 | external:agent CLI | `project-trajectory/scripts/kitlib/guard_hooks.py` | CMP-009 |
| IF-281 | exit-code | CMP-008 | external:agent CLI | `project-trajectory/scripts/kitlib/guard_hooks.py` | CMP-009 |
| IF-298 | stdout | CMP-007 | CMP-007 | `project-trajectory/scripts/agent_common.py` | CMP-008 |
| IF-315 | call | CMP-006 | CMP-008, CMP-009 | `project-trajectory/scripts/check_assumption_gate.py` | CMP-007 |
| IF-316 | call | CMP-006 | CMP-006, CMP-009 | `project-trajectory/scripts/check_assumption_gate.py` | CMP-007 |
| IF-316 | call | CMP-006 | CMP-006, CMP-009 | `project-trajectory/scripts/intake.py` | CMP-008 |
| IF-316 | call | CMP-006 | CMP-006, CMP-009 | `project-trajectory/scripts/observation_cadence.py` | CMP-008 |
