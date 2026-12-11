# WI-1151 build record: the frame checks judge every reference once a frame declares anything; SR-159's carve-out keeps LLR-041's rules

Built on the maintenance branch `maint/wi-1151`, at `0d404e86a` (tree
`2eade5360`), from [the spec](../../archive/work/complete/WI-1151-frame-vacuity-one-rule.md)
(`planmode = "none"`), its specref, the forty-sixth sitting's verdict
([`001-ADJUDICATE-0268e06.md`](../../reviews/wi-1150-adjudicate-46th-sitting/001-ADJUDICATE-0268e06.md)),
and the coordinator's brief `D:/rt1151/brief-1151.md`. One builder session,
with the commit hooks on. No id was minted, no status moved, no snapshot was
taken in the worktree, and there is no decisions record: every call made
here is stated by a row or is about conducting the run. Scratch for every
figure below is under `D:/rt1151/build/` (logs, the scripts, the breakage
harness); section 10 is the run table every quoted figure points at.

## 1. The commits

| Commit | Tree | What |
|---|---|---|
| `9cd13e291` (C1) | `73e524453` | the gate change in `project-trajectory/scripts/trace.py`; the tests (the old-gate test replaced, three new); TC-182's regenerated `evidence`; the module-size re-stamp; the RESYNC entry; the views |
| `5ae9f25f5` (C2) | `5b209bc02` | LLR-187's `detail`, SR-159's `acceptance_criteria`, TC-182's `method`; the views |
| C3 | | this close-out: this record, the Deliverable, the move to `docs/archive/work/complete/`, the cleared `specref`, the log fragment, the views |

## 2. The spec's facts, read against the code at `0d404e86a`

Each fact the spec's Context states was read in the code and the tests
before building on it; none was found false.

- The tie-back resolver and the requirement join each returned at once
  when the declared crossings were empty (`if not bif_ids:` in each).
- The frame resolver judges whatever references the frame declares, and
  its own guard (crossings or relationships with no entity) is a finding.
- The report's frame section printed its clean line ("... every crossing
  Entity, relationship From/To and IF tie-back resolves.") whenever the
  frame declared any row and the frame class held no finding. The probe
  (run X0, section 6) shows it over a frame of one entity with a tie-back
  and a requirement each naming `B-99`: `1 entity, 0 boundary-crossing and
  0 relationship row(s); every crossing Entity, relationship From/To and IF
  tie-back resolves.`
- A project declaring no frame drew no finding, advisory or section from
  the two rules (both gated on the empty crossing set, which an absent or
  empty registry also gives): today's behaviour, as the spec says. The
  working sets drop the `-000` example rows before any rule reads them, so
  the scaffolded registry is a registry declaring no row.

One reading note, not a false fact: the frame class also carries findings
from rules outside this row (the stakeholder list's, SR-189, and a need's
source pointers, SR-190, join it), so the report's frame section can still
print for a project declaring no frame when one of those rules fires. The
frame's own rules and the requirement join draw nothing there, which is
what the spec, LLR-187 and TC-182 state; LLR-187's report clause keeps its
accepted words ("absent when the frame declares nothing and nothing is
found"), which say exactly that.

## 3. C1: the gate change

Two gates moved to one condition, computed once at the call site:

```diff
-def sr_boundary_findings(srs, bifs, ifs):
+def sr_boundary_findings(srs, bifs, ifs, framed):
 ...
     bif_ids = {r["B-ID"] for r in bifs}
-    if not bif_ids:
+    if not framed:
         return findings, advisories

-def tieback_findings(ifs, bifs):
+def tieback_findings(ifs, bifs, framed):
 ...
     bif_ids = {r["B-ID"] for r in bifs}
-    if not bif_ids:
+    if not framed:
         return out

 # in analyze
+    framed = bool(exts or bifs or rels)
-    sr_frame, sr_frame_advisories = sr_boundary_findings(srs, bifs, ifs)
+    sr_frame, sr_frame_advisories = sr_boundary_findings(srs, bifs, ifs, framed)
 ...
     frame_backlink_findings = (
-        frame_findings(exts, bifs, rels) + tieback_findings(ifs, bifs) + sr_frame
-    ) + (system_failures + stk_failures)
+        frame_findings(exts, bifs, rels) + tieback_findings(ifs, bifs, framed)
+    ) + (sr_frame + system_failures + stk_failures)
```

`framed` is the condition the report section already used (`exts or bifs
or rels`). The frame class's list keeps its order (the regrouping only
keeps the line inside 88 columns). Both functions' docstrings now state the
one condition, and `analyze`'s call-site comment says the rules judge once
the frame declares any row; that comment lost one line so `analyze` stays
at its 240-line composer budget (`tests/test_trace_coherence.py`). Every
other behaviour is kept: the frame resolver's own guard is untouched, the
report section is untouched, and the advisories are computed as before
once the gate opens. The call sites are the only ones (the two functions
are called only inside `analyze`).

trace.py's SLOC moved 3914 -> 3915 (the `framed` line), and the
module-size baseline is re-stamped with that reason
(`tests/test_module_size_ratchet.py`, "Maintenance branch maint/wi-1151;
reviewed bump"). The complexity ratchet did not move.

**The clean line, confirmed by reading.** The section prints the clean
line only when `exts or bifs or rels` holds and the frame class is empty.
That condition is now `framed`, so the tie-back resolver has judged every
tie-back cell of every interface row and the requirement join every
`Boundary-Refs` value; the frame resolver has judged every crossing's
entity and both parties of every relationship, or, with no entity, raised
its guard finding whenever a crossing or relationship exists. So the clean
line prints only when every reference was judged and none failed. Test (a)
shows it for each reference alone (section 5).

## 4. The changed cells, before and after

### LLR-187 `detail` (`docs/requirements/low-level-requirements.toml`), C2

Before, at `9cd13e291`:

```text
The traceability check resolves the declared frame's references: each crossing's entity and each relationship's from and to parties against the declared entities, and each interface's to-external and from-external tie-back against the declared crossings. An unresolved reference is a finding naming the row, the cell and the reference, and it joins the strict failure set. A frame declaring crossings or relationships but no entity is itself a finding that joins the strict failure set, not a vacuous pass, because every reference in it would otherwise resolve to silence; a frame declaring nothing, and an absent frame registry, draw no finding, and no tie-back is judged while the frame declares no crossing. The requirement join reads each system requirement's boundary references: one naming an undeclared crossing is a finding naming the requirement and the crossing, and it joins the strict failure set; the count of requirements naming no crossing, the declared crossings no requirement names, and the declared crossings no interface tie-back realizes are one advisory line each, each list naming every such crossing, and none changes the exit code; with no frame registry the join reports nothing. The report carries one frame section, absent when the frame declares nothing and nothing is found: one line giving the entity, crossing and relationship counts and saying every reference resolves when the frame class holds no finding, and otherwise each finding of the class on its own line. An interface naming no owner, and one naming neither requestors nor consumers, are this row's observables, each one advisory naming the row that leaves the exit code alone; the interface tier's required-cell and far-side rules raise them and remain their own rows'.
```

After, at `5ae9f25f5`:

```text
The traceability check resolves the declared frame's references: each crossing's entity and each relationship's from and to parties against the declared entities, and each interface's to-external and from-external tie-back against the declared crossings. An unresolved reference is a finding naming the row, the cell and the reference, and it joins the strict failure set. A frame declaring crossings or relationships but no entity is itself a finding that joins the strict failure set, not a vacuous pass, because every reference in it would otherwise resolve to silence. The requirement join reads each system requirement's boundary references: one naming an undeclared crossing is a finding naming the requirement and the crossing, and it joins the strict failure set; the count of requirements naming no crossing, the declared crossings no requirement names, and the declared crossings no interface tie-back realizes are one advisory line each, each list naming every such crossing, and none changes the exit code. A project declaring no frame, meaning no frame registry or one declaring no entity, crossing or relationship, draws no frame finding, no requirement-join finding, no advisory line and no frame section; once the frame declares any entity, crossing or relationship, every tie-back and every requirement boundary reference is judged. The report carries one frame section, absent when the frame declares nothing and nothing is found: one line giving the entity, crossing and relationship counts and saying every reference resolves when the frame class holds no finding, and otherwise each finding of the class on its own line. An interface naming no owner, and one naming neither requestors nor consumers, are this row's observables, each one advisory naming the row that leaves the exit code alone; the interface tier's required-cell and far-side rules raise them and remain their own rows'.
```

### SR-159 `acceptance_criteria` (`docs/requirements/system-requirements.toml`), C2

Before, at `9cd13e291`:

```text
Malformed or unresolvable IF rows are findings; undeclared endpoints, uncovered cross-component edges, invalid spec citations and an oversized top view warn plain and fail --strict; declared opt-outs and small or absent inventories are vacuous; declared seams render without changing the verdict. The rules and their opt-outs are read off their declaration sites, not restated here: the interface and component id shapes and the off-spine back-link to the spine sit on the always-on integrity floor and join --strict, their required-field entries and enums staying advisory by the recorded warn-first sequencing; the connectivity rules join every module of the generated architecture inventory against the declared interface endpoints (a module resolving to no endpoint is the "connectivity undeclared" warn), report a cross-component import no declared interface covers and a spec interface citation resolving to neither a declared seam nor the intra-module escape, and hold the top view to its declared bound (warn plain, error under --strict); two declared opt-outs and a per-module source/sink honesty valve carve the layer out. A connectivity rule added at one of those sites is in this row's scope by default. Carved out of that default (operator ruling 2026-08-15, second-read M1): the interface endpoint cells, the owner and the far side, are SR-162's observables — that every interface identifies its boundary endpoints is SN-037's need, stated there in the need's own words — while the generic required-field checker those cells ride stays SR-157's; a rule landing at those two cells belongs to those rows, not this one.
```

After, at `5ae9f25f5`:

```text
Malformed or unresolvable IF rows are findings; undeclared endpoints, uncovered cross-component edges, invalid spec citations and an oversized top view warn plain and fail --strict; declared opt-outs and small or absent inventories are vacuous; declared seams render without changing the verdict. The rules and their opt-outs are read off their declaration sites, not restated here: the interface and component id shapes and the off-spine back-link to the spine sit on the always-on integrity floor and join --strict, their required-field entries and enums staying advisory by the recorded warn-first sequencing; the connectivity rules join every module of the generated architecture inventory against the declared interface endpoints (a module resolving to no endpoint is the "connectivity undeclared" warn), report a cross-component import no declared interface covers and a spec interface citation resolving to neither a declared seam nor the intra-module escape, and hold the top view to its declared bound (warn plain, error under --strict); two declared opt-outs and a per-module source/sink honesty valve carve the layer out. A connectivity rule added at one of those sites is in this row's scope by default. Carved out of that default (operator ruling 2026-08-15, second-read M1), at the interface endpoint cells, the owner and the far side: that an interface names an owner and a far side is SR-162's observable — that every interface identifies its boundary endpoints is SN-037's need, stated there in the need's own words — and the owner's presence rides the generic required-field checker, which stays SR-157's, while the endpoint-form rule and the rule against naming both or neither far side are this row's interface-tier rules, held by LLR-041; a new connectivity rule landing at those two cells belongs to SR-162 or SR-157, not this one.
```

### TC-182 `method` (`docs/test/test-cases.toml`), C2

Before, at `9cd13e291`:

```text
Five claims, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one as its from party and as its to party, and an interface tie-back naming an undeclared crossing on its to-external side and on its from-external side are each reported naming the row, the cell and the reference, and each joins the strict failure set, a tie-back's read off the frame class's own finding line because the fixture's interface row draws findings of its own; a clean frame is silent, and the report's frame section reads out its counts. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings and relationships but NO entity is a finding in its own right that fails the strict run, listed in the report's frame section, which does not print the clean line over it. VACUITY THAT IS REAL: a frame declaring nothing draws no finding and passes the strict run; an absent frame registry draws no frame finding and the report carries no frame section; a tie-back is not judged while the frame declares no crossing; and the requirement-side rule reports nothing without a frame registry. THE REQUIREMENT JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding and a declared one is clean; over a frame of two crossings that no requirement names and no tie-back realizes, the uncovered-requirement count, the crossings named by no requirement and the realization gap are each exactly one advisory line, each list naming both crossings, and the strict run exits zero. THE INTERFACE'S ENDPOINTS: an interface row naming no owner, and one naming neither requestors nor consumers, are each one advisory naming the row and the strict run exits zero — the observable is this parent's while the checkers that raise it are the interface tier's own, so the assertion is on the message and the exit code together.
```

After, at `5ae9f25f5`:

```text
Five claims, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one as its from party and as its to party, and an interface tie-back naming an undeclared crossing on its to-external side and on its from-external side are each reported naming the row, the cell and the reference, and each joins the strict failure set, a tie-back's read off the frame class's own finding line because the fixture's interface row draws findings of its own; a clean frame is silent, and the report's frame section reads out its counts. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings and relationships but NO entity is a finding in its own right that fails the strict run, listed in the report's frame section, which does not print the clean line over it. VACUITY THAT IS REAL: only a project declaring no frame is vacuous. A frame declaring entities and no crossing has its references judged: an interface tie-back and a requirement boundary reference each naming an undeclared crossing are each a strict finding, and the report's frame section does not print its clean line over either; a frame registry declaring nothing, with one requirement naming a crossing and one naming none, draws no frame finding, no requirement-join finding, no advisory line and no frame section and passes the strict run, and an interface tie-back naming a crossing draws no frame finding there either; an absent frame registry draws the same. THE REQUIREMENT JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding and a declared one is clean; over a frame of two crossings that no requirement names and no tie-back realizes, the uncovered-requirement count, the crossings named by no requirement and the realization gap are each exactly one advisory line, each list naming both crossings, and the strict run exits zero. THE INTERFACE'S ENDPOINTS: an interface row naming no owner, and one naming neither requestors nor consumers, are each one advisory naming the row and the strict run exits zero — the observable is this parent's while the checkers that raise it are the interface tier's own, so the assertion is on the message and the exit code together.
```

### TC-182 `evidence` (`docs/test/test-cases.toml`), C1

Before (17 parts), at `0d404e86a`:

```text
tests/test_external_frame.py::test_a_clean_frame_produces_no_finding
tests/test_external_frame.py::test_a_crossing_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_a_relationship_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING
tests/test_external_frame.py::test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass
tests/test_external_frame.py::test_a_frame_declaring_NOTHING_stays_vacuous
tests/test_external_frame.py::test_the_frame_rules_are_VACUOUS_without_the_registry
tests/test_external_frame.py::test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding
tests/test_external_frame.py::test_an_SR_naming_a_DECLARED_crossing_is_clean
tests/test_external_frame.py::test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error
tests/test_external_frame.py::test_the_realization_gap_is_REPORTED_and_never_gated
tests/test_external_frame.py::test_the_SR_boundary_rule_is_vacuous_without_a_frame
tests/test_external_frame.py::test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS
tests/test_external_frame.py::test_a_tieback_is_vacuous_when_no_crossing_is_declared
tests/test_external_frame.py::test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each
tests/test_trace_interfaces.py::test_a_missing_owner_is_the_required_field_rule_not_a_second_one
tests/test_trace_interfaces.py::test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn
```

After (19 parts), at `9cd13e291`:

```text
tests/test_external_frame.py::test_a_clean_frame_produces_no_finding
tests/test_external_frame.py::test_a_crossing_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_a_relationship_naming_an_undeclared_entity_is_a_FINDING
tests/test_external_frame.py::test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING
tests/test_external_frame.py::test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass
tests/test_external_frame.py::test_a_frame_declaring_NOTHING_stays_vacuous
tests/test_external_frame.py::test_the_frame_rules_are_VACUOUS_without_the_registry
tests/test_external_frame.py::test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding
tests/test_external_frame.py::test_an_SR_naming_a_DECLARED_crossing_is_clean
tests/test_external_frame.py::test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error
tests/test_external_frame.py::test_the_realization_gap_is_REPORTED_and_never_gated
tests/test_external_frame.py::test_the_SR_boundary_rule_is_vacuous_without_a_frame
tests/test_external_frame.py::test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS
tests/test_external_frame.py::test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each
tests/test_trace_interfaces.py::test_a_missing_owner_is_the_required_field_rule_not_a_second_one
tests/test_trace_interfaces.py::test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn
tests/test_external_frame.py::test_a_frame_declaring_entities_and_no_crossing_judges_every_reference
tests/test_external_frame.py::test_a_frame_registry_declaring_no_row_draws_nothing_from_the_frame
tests/test_external_frame.py::test_an_absent_frame_registry_draws_nothing_from_the_frame
```

The SR-159 cell changes in its last sentence only: the 1,216 characters
before "Carved out of that default" are byte-identical (checked through
`tomllib`). LLR-187's detail loses its three vacuity clauses (the tail of
the guard sentence after "resolve to silence", and the join sentence's
"; with no frame registry the join reports nothing") and gains the one
condition as its own sentence; every other clause keeps its words. TC-182's
method changes its VACUITY THAT IS REAL claim only. The one claim the gate
change made false, "a tie-back is not judged while the frame declares no
crossing", leaves with it; every other claim still holds. `expected`
("Satisfies the acceptance folded into LLR-187 (parent SR-162)") carries
no signal-vocabulary claim and is unchanged, and the evidence carries test
node ids only, regenerated from the tags (run E1).

Every cell text was written by exact replacement (`D:/rt1151/build/c2_rows.py`),
which asserts each replaced phrase occurs once and then reads every
registry back through `tomllib`, requiring the one targeted cell to equal
its intended text and every other cell to be unchanged.

**A wording correction before C2 was committed.** The first write said
"each endpoint's form" in SR-159 (the spec's words). The strict trace then
differed from the base's by one line, `480 absolute-term advisories (SN 31,
SR 140, LLR 309)` becoming `481 ... SR 141 ...`: the warn-only
absolute-term heuristic read "each endpoint" as an absolute over no closed
domain. It became "the endpoint-form rule", the brief's own phrase, and
the strict trace is again byte-identical to the base's (run S2).

## 5. The cell-by-cell identity check, and the four frame states' tests

`D:/rt1151/build/cellcheck.py` parses each registry at two revisions with
`tomllib` and compares every cell of every row.

C1 against the base (run I1): `docs/test/test-cases.toml: 1 cell(s)
changed, 4459 cell(s) identical` (`test.TC-182.evidence`); the needs (223),
requirements (1790), design (2846), interfaces (1904) and frame (80)
registries `0 cell(s) changed`.

C2 against C1 (run I2):

```text
docs/requirements/stakeholder-needs.toml: 0 cell(s) changed, 223 cell(s) identical
docs/requirements/system-requirements.toml: 1 cell(s) changed, 1789 cell(s) identical
   changed: requirement.SR-159.acceptance_criteria
docs/requirements/low-level-requirements.toml: 1 cell(s) changed, 2845 cell(s) identical
   changed: design.LLR-187.detail
docs/test/test-cases.toml: 1 cell(s) changed, 4459 cell(s) identical
   changed: test.TC-182.method
docs/requirements/interfaces.toml: 0 cell(s) changed, 1904 cell(s) identical
docs/requirements/external.toml: 0 cell(s) changed, 80 cell(s) identical
```

Per row, over the whole build, base to C2 (`D:/rt1151/build/rowcells.py`):

| Row | Cells changed | Cells byte-identical |
|---|---|---|
| SR-159 | `acceptance_criteria` (its last sentence) | `title`, `sn_refs`, `boundary_refs`, `hat_refs`, `requirement`, `rationale`, `priority`, `verification_method`, `status`, `phase`, `coincident`, `aspect` |
| LLR-187 | `detail` | `sr_refs`, `title`, `rationale`, `test_refs`, `status`, `phase` |
| TC-182 | `method`, `evidence` | `verifies`, `level`, `tier`, `expected`, `automated`, `status`, `phase` |
| SR-162, SR-157, LLR-041, LLR-003, SN-037 (read only) | none | every cell |

**The four frame states (S3) and their tests** (`tests/test_external_frame.py`,
each tagged `Implements: TC-182`):

| State | Test | What it asserts |
|---|---|---|
| (a) a registry declaring entities and no crossing | `test_a_frame_declaring_entities_and_no_crossing_judges_every_reference` (new; replaces the old-gate test) | over one entity: a requirement naming `B-99` alone gives `FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing B-99`, exit 1, and the frame section printed without its clean line; then a tie-back naming `B-99` alone gives `FINDING (frame): IF IF-001 InterfaceToExternal references unknown crossing B-99` and the section without its clean line |
| (b) a registry declaring no row | `test_a_frame_registry_declaring_no_row_draws_nothing_from_the_frame` (new) | SR-001 naming `B-99` and SR-002 naming none, both traced through the scaffold's design row and test case: exit 0, no `FINDING (frame)`, no `Boundary-Refs` line, no `->boundary coverage` line, no frame section; then a tie-back naming `B-99`: no `FINDING (frame)`, no `references unknown crossing`, no frame section |
| (c) an absent registry | `test_an_absent_frame_registry_draws_nothing_from_the_frame` (new) | the same as (b) |
| (d) a registry declaring crossings | today's tests, unchanged: `test_a_clean_frame_produces_no_finding`, `test_a_crossing_naming_an_undeclared_entity_is_a_FINDING`, `test_a_relationship_naming_an_undeclared_entity_is_a_FINDING`, `test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING`, `test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS`, `test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding`, `test_an_SR_naming_a_DECLARED_crossing_is_clean`, `test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error`, `test_the_realization_gap_is_REPORTED_and_never_gated`, `test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each` | as before |

The guard (crossings or relationships with no entity) stays held by
`test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`.
The existing absent- and empty-registry tests
(`test_a_frame_declaring_NOTHING_stays_vacuous`,
`test_the_frame_rules_are_VACUOUS_without_the_registry`,
`test_the_SR_boundary_rule_is_vacuous_without_a_frame`) each hold part of
(b) or (c) and stay; none held all of it (none ran a requirement naming no
crossing, so none could see the coverage line, and none ran a tie-back),
so (b) and (c) are new.

**The retired test.** `test_a_tieback_is_vacuous_when_no_crossing_is_declared`
asserted the exemption the parent does not grant ("references unknown
crossing" absent over a frame of one entity). Its claim is now false and it
is gone; (a) runs its fixture (the same entity and interface row) and
asserts the opposite.

**Three calls made in writing the tests**, each within the brief and
stated by TC-182's method:

- (a) runs each reference alone. With both in one run the exit code is
  1 whatever the gate does, because the interface row draws strict
  findings of its own (its owner a path, its party undeclared), and the
  requirement's finding would keep the clean line off even with the
  tie-back unjudged. Alone, the requirement's run makes exit 1 the frame's
  doing (it was 0 before the change), and the tie-back's run makes the
  absent clean line the tie-back's doing. The tie-back is read off the
  frame class's own line, as the existing tie-back test reads it.
- (b) and (c) also run an interface tie-back naming `B-99`, after the
  requirement run. Without it no test would see the tie-back gate stand
  down for a project declaring no frame (the retired test was the only
  vacuity test with a tie-back), and breakage K5 below would pass. That run
  reads the frame class's lines, not the exit code, for the reason above.
- (b) and (c) assert the absence of the one advisory line a project with no
  crossing could draw, the uncovered-requirement count. The other two
  advisories list declared crossings, and with none declared they cannot
  print whatever the gate does, so an assertion on them could never fail.

## 6. The red-first and breakage proofs

`D:/rt1151/build/breakage.py <id>` writes one breakage into
`project-trajectory/scripts/trace.py` ("before" writes the whole file as at
the base, the code before the gate change; "none" writes nothing), runs the
three new tests (`pytest -p no:cacheprovider -p no:xdist -q --tb=short
--basetemp D:/rt1151/pt/brk-<id>`) and the per-assertion probe
(`D:/rt1151/build/probe.py`, which builds each state's scaffold and
evaluates every assertion of the three tests separately), then restores the
file byte for byte and checks its sha256 (`08099055da14be6d` after every
run). It ran on the C1 test file (blob `e6accc1a0`) and trace.py (blob
`367f94830`), both as committed.

**Red first (run X0, the code before the gate change):** `1 failed, 2
passed in 16.35s`, the failure (a):

```text
E   assert 'FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing B-99' in 'WARNING (advisory): EXT EXT-001 has empty required field Description\nWARNING (advisory): EXT EXT-001 has empty requi...fied-mechanized=1 verified-demonstrated=0 verified-vouched=0 watermark-advisories=1. Report -> docs\\test\\report.md\n'
FAILED tests/test_external_frame.py::test_a_frame_declaring_entities_and_no_crossing_judges_every_reference
```

The probe, assertion by assertion (`probe-before.txt`):

```text
(a) entities and no crossing
 run 1: a requirement naming B-99
  FAIL  FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing B-99
  FAIL  exit 1 (was 0)
  PASS  frame section printed
  FAIL  frame section without its clean line
 run 2: the tie-back naming B-99 alone
  FAIL  FINDING (frame): IF IF-001 InterfaceToExternal references unknown crossing B-99
  PASS  frame section printed
  FAIL  frame section without its clean line
```

Every new assertion of (a) is red; "frame section printed" is the
precondition that keeps the clean-line assertion from passing over a
skipped section, and holds before and after. (b) and (c) pass on the code
before the change: they state today's behaviour, which the spec says the
change keeps, so they cannot be red first; each of their assertions is
proved by the breakages below instead.

**Green (run X1, no breakage):** `3 passed in 16.93s`, every probe line
`PASS`.

**The breakages, each one line of the new gate** (`breakage-proofs.txt`,
`brk-<id>.txt`, `probe-<id>.txt`):

| Id | One line | pytest | Assertions the probe saw fail |
|---|---|---|---|
| K1 | the call site reverts to the crossing condition: `framed = bool(exts or bifs or rels)` -> `framed = bool(bifs)` | `1 failed, 2 passed in 16.40s` ((a)) | (a) run 1: the requirement's frame line, exit 1 (was 0), the clean line; run 2: the tie-back's frame line, the clean line |
| K2 | the tie-back's gate alone keys on crossings: `if not framed:` -> `if not bif_ids:` | `1 failed, 2 passed in 17.12s` ((a)) | (a) run 2: the tie-back's frame line, the clean line |
| K3 | the join's gate alone keys on crossings: `if not framed:` -> `if not bif_ids:` | `1 failed, 2 passed in 16.68s` ((a)) | (a) run 1: the requirement's frame line, exit 1 (was 0), the clean line |
| K4 | the call site arms a project declaring no frame: `framed = ...` -> `framed = True` | `2 failed, 1 passed in 15.58s` ((b), (c)) | (b) and (c), run 1: exit 0 (was 1), no frame finding, no `Boundary-Refs`, no coverage line, no frame section; run 2: no frame finding, no `references unknown crossing`, no frame section |
| K5 | the tie-back never stands down: `if not framed:` -> `if False:` | `2 failed, 1 passed in 17.03s` ((b), (c)) | (b) and (c), run 2: no frame finding, no `references unknown crossing`, no frame section |
| K6 | the join never stands down: `if not framed:` -> `if False:` | `2 failed, 1 passed in 17.01s` ((b), (c)) | (b) and (c), run 1: exit 0 (was 1), no frame finding, no `Boundary-Refs`, no coverage line, no frame section |

K2's and K5's lines as pytest printed them:

```text
K2: E   assert 'FINDING (frame): IF IF-001 InterfaceToExternal references unknown crossing B-99' in 'WARNING (advisory): EXT EXT-001 has empty required field Description\nWARNING (advisory): EXT EXT-001 has empty requi...rated=0 verified-vouched=0 interfaces=1 interface-findings=3 watermark-advisories=1. Report -> docs\\test\\report.md\n'
K5: E   AssertionError: assert 'FINDING (frame)' not in 'WARNING (ad...\report.md\n'
K5: E       FINDING (frame): IF IF-001 InterfaceToExternal references unknown crossing B-99
```

K4's and K6's (each test, run 1):

```text
E     WARNING (advisory): SR->boundary coverage: 1 of 2 requirement(s) name no crossing in Boundary-Refs (SN-037; ...)
E     FINDING (frame): SR SR-001 Boundary-Refs references unknown crossing B-99
E   assert 1 == 0
```

Every assertion of the three tests fails under at least one breakage except
the precondition "frame section printed". After each, the file's sha256
was the restored one.

## 7. The strict trace

`trace.py --root . --strict` on the base (run B0, `trace-base.txt`, 177
lines) and on each commit's tree: C1 (run S1), C2 (run S2) and the
close-out (run S3) are byte-identical to it.

```text
$ diff D:/rt1151/build/trace-base.txt D:/rt1151/build/trace-c1.txt && echo IDENTICAL
IDENTICAL
$ diff D:/rt1151/build/trace-base.txt D:/rt1151/build/trace-c2.txt && echo IDENTICAL-TO-BASE
IDENTICAL-TO-BASE
```

Its summary line, each time: `Traceability: SN=31 SR=144 LLR=409 TC=489
orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7
verified-vouched=0 budgets=4 budget-findings=0 components=4
component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1
paraphrase-advisories=2 domain-advisories=5.`, exit 0. This tree's frame
declares crossings, so nothing it judges moved.

## 8. The RESYNC entry

At the end of section 4 of `project-trajectory/RESYNC_PACK.md`: `### The
traceability check judges every interface tie-back and requirement boundary
reference once the frame declares any row [since 0d404e86a]`, with the
anchor note the pack's branch-base entries use ("Anchored at the branch's
base: the change lands in the commits after it."). What changed: the two
gates; a frame declaring entities or relationships and no crossing now
draws a strict frame finding for each tie-back or boundary reference naming
a crossing (both lines quoted) and `trace.py --strict` exits 1, with the
coverage advisories reported (only the uncovered-requirement count can
print with no crossing); a project declaring no frame, and a frame declaring
crossings, as before. What to do: nothing beyond the overwrite, unless the
adopter's frame declares entities or relationships and no crossing; then
each new finding is a dangling reference to fix or a crossing to declare.
Overwrite: `scripts/trace.py`; project-owned edits: none. `check_resync`
(run R1): `check_resync: OK, 1 shipped path(s) changed; entry anchored at
0d404e86a4312dba9cd7e2837e9d1917806837cb`.

## 9. The rows against the three row rules, and the dry run

**SR-159 against LLR-041, SR-157 and LLR-003** (read before the sentence
was written; all three unchanged, accepted). LLR-041 "holds every endpoint
to one of two forms" and states that "a row naming both or neither far side
is advisory": the two rules the new sentence names as this row's, held by
LLR-041. LLR-041 states no owner-presence rule, so the owner's presence
riding the generic required-field checker contradicts nothing in it; its
other rules at those cells (an owner naming several endpoints, a row whose
endpoints are all external parties, a retired cell) are not carved out and
stay in this row's default scope, which the sentence does not disown.
SR-157's acceptance names "the required cells and the closed vocabularies
(with the interface and component entries advisory by their own recorded
ruling)" and keeps a rule added at those sites in its scope by default, so
the owner's presence on its checker, and a new rule at the endpoint cells
belonging to it or to SR-162, agree with it. LLR-003 is SR-157's
required-field and closed-vocabulary design row for the spine tiers; it
says nothing of interface cells and contradicts nothing. No stop.

**Rule 1 (no code names).** None of the three cells names a function,
file, module, symbol, flag or test; the commit hook's added-code-name check
passed on C2 (run H2) and the strict trace's standing no-code list did not
move (run S2).

**Rule 2 (every clause tested).** LLR-187's new sentence: "draws no frame
finding, no requirement-join finding, no advisory line and no frame
section" over no registry and over a registry declaring no row is (c) and
(b); "once the frame declares any entity, crossing or relationship, every
tie-back and every requirement boundary reference is judged" is (a) for a
frame of entities and the (d) tests for a frame with crossings. Every other
clause of LLR-187 keeps its words and its tests (WI-1105's record, section
5, maps them; the only test retired is the one asserting the removed
exemption). TC-182's new claim is exactly (a), (b) and (c).

**Rule 3 (a child within its parent).** LLR-187 now states SR-162's one
condition in SR-162's words ("a project declaring no frame"), naming the
two forms of it the spec settles (no registry, or one declaring no entity,
crossing or relationship) and what it silences, which is SR-162's "no
resolution or coverage report" read as the frame finding, the join
finding, the advisory and the section. TC-182's vacuity claim follows both.
SR-159's sentence keeps the 2026-08-15 split between SR-162's observable
and SR-157's checker and now agrees with its own design row, LLR-041, and
with LLR-187, which already called the far-side rule the interface tier's
own row's. None of the three narrates a change.

**The dry run (run D1).** In a throwaway clone, `D:/rt1151/dry` (`git
clone --no-checkout` of the worktree's repository, checked out at C2
`5ae9f25f5`, tree `5b209bc02`), from the clone's root with the worktree's
venv Python (`D:/rt1151/build/dry-i.log`):

```text
$ python project-trajectory/scripts/intake.py snapshot --reaccepts SR-159,LLR-187,TC-182
intake: snapshot: 3 registry file(s) copied to docs/archive/last_accepted (RE-ACCEPTED: LLR-187, SR-159, TC-182 — recorded in the snapshot's stamp)
exit=0
$ python project-trajectory/scripts/trace.py --root . --strict
exit=0
Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5. Report -> docs\test\report.md
```

The strict trace's whole output is byte-identical to C2's (run S2). The
record copy against the live registries, row for row
(`D:/rt1151/build/copycheck.py`, the copy at C2 against the copy after the
act, then the copy against the live registry):

```text
docs/requirements/stakeholder-needs.toml: rows moved in the copy: []; copy rows differing from live: ['SN-037']; copy == live bytes: False
docs/requirements/system-requirements.toml: rows moved in the copy: ['SR-159']; copy rows differing from live: []; copy == live bytes: True
docs/requirements/low-level-requirements.toml: rows moved in the copy: ['LLR-187']; copy rows differing from live: []; copy == live bytes: True
docs/test/test-cases.toml: rows moved in the copy: ['TC-182']; copy rows differing from live: []; copy == live bytes: True
```

Only those three rows moved in the copy, and each of the three copies is
byte-identical to its live registry. SN-037 alone still differs: it was
blessed at the forty-sixth sitting and waits for the operator's signature,
outside this item. The act appended act 254 to `acts.toml` (`reaccepted =
["LLR-187", "SR-159", "TC-182"]`, `kept = []`) and one stamp line to the
record's `README.md`; nothing else in the clone changed. No finding, so
nothing changed after the dry run.

## 10. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is `py
-m pytest`. Every run of mine passed `-p no:cacheprovider`, `-n 6` (or no
pool) and a `--basetemp` under `D:/rt1151/pt/`. The iterate checks pick
their own worker count and temporary root; they ran as the brief names
them, `py project-trajectory/scripts/run_menu.py iterate`.
`PYTEST_DEBUG_TEMPROOT` was unset. A run "on a commit's tree" ran on the
working tree that commit then recorded, nothing written between (the tree
hash is `git write-tree` of the staged run tree, equal to the commit's).

C1's module set, 41 modules (`D:/rt1151/build/c1-modules.txt`): the 34
`trace.py --root . --tests-for project-trajectory/scripts/trace.py` lists
(`tests-for-trace.txt`; `tests/test_trace_interfaces.py` and
`tests/test_dogfood_sync.py` among them), with
`tests/test_external_frame.py`, `tests/test_seam_resolution.py`, the
whole-tree tests `tests/test_import_layers.py`,
`tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py` and
`tests/test_resync_pack.py`, and `tests/test_check_resync.py`. The focused
set (P2, P3): `tests/test_external_frame.py tests/test_trace_interfaces.py
tests/test_seam_resolution.py tests/test_import_layers.py
tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py
tests/test_dogfood_sync.py tests/test_resync_pack.py`.

| Run | Command | Tree | Figures |
|---|---|---|---|
| B0 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-base.txt`) | `0d404e86a` (tree `2eade5360`) | exit 0, 177 lines |
| P0 | `pytest tests/test_external_frame.py tests/test_trace_interfaces.py tests/test_seam_resolution.py -n 6 ... --basetemp D:/rt1151/pt/c0 -q` (`pytest-c0.txt`) | as B0 | `75 passed in 79.44s (0:01:19)` |
| X0 | `py -I -X utf8 D:/rt1151/build/breakage.py before` (`breakage-before-none.txt`, `brk-before.txt`, `probe-before.txt`) | C1's two files, trace.py as at the base | `1 failed, 2 passed in 16.35s`; section 6 |
| X1 | `... breakage.py none` (same files) | C1's two files | `3 passed in 16.93s`; every probe line `PASS` |
| K1 to K6 | `py -I -X utf8 D:/rt1151/build/breakage.py K1 K2 K3 K4 K5 K6` (`breakage-proofs.txt`) | as X1, one breakage at a time, restored | section 6: `1 failed, 2 passed` for K1 to K3, `2 failed, 1 passed` for K4 to K6; sha256 `08099055da14be6d` after each |
| E1 | `py project-trajectory/scripts/trace.py --root . --regen-evidence` | after the tests, before C1 | `trace: evidence regenerated for TC-182` (17 parts to 19) |
| M1 | `pytest <C1's 41 modules> -n 6 -p no:cacheprovider --basetemp D:/rt1151/pt/c1 -q` (`pytest-c1.txt`) | `9cd13e291` (tree `73e524453`) | `1550 passed, 2 skipped, 7 warnings in 1218.11s (0:20:18)`, exit 0 |
| S1 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-c1.txt`); `py project-trajectory/scripts/check_trajectory.py --root . --strict` | as M1 | exit 0, byte-identical to B0; `check_trajectory: clean (1148 work item(s), 1028 done (90%), 37 cancelled, graph acyclic).` |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c1.txt`) | as M1 | `iterate: 9 changed path(s) against 0d404e86a4`; `NARROWED project-trajectory/scripts/trace.py: 96 test files name it; kept 47 for the changed definition(s) analyze, sr_boundary_findings, tieback_findings`; `UNMAPPED docs/test/test-cases.toml`; `check_resync: OK, 1 shipped path(s) changed; entry anchored at 0d404e86a4312dba9cd7e2837e9d1917806837cb`; `check_docs: OK - 4022 doc(s), 3971 intra-repo link(s), 0 broken.`; the strict trace and `check_trajectory` `ok`; `tests \| 1921 passed, 1 skipped, 7 warnings in 419.85s (0:06:59)`; `iterate: passed in 420.6s wall.` |
| H1 | the commit hook (`commit-c1.log`) | committing `9cd13e291` | `RESULT: PASS`, 31 steps `PASS` (`format`: `470 files already formatted`); warnings: the dupes census's standing `4 group(s) ... vs the stamped baseline 2 / 2 / 32` and the standing work-item staleness lines |
| I1 | `py -I -X utf8 D:/rt1151/build/cellcheck.py <wt> 0d404e86a --to 9cd13e291 <registries>` (`I1.txt`) | C1 against the base | section 5 |
| S2a | the strict trace after the first write of the rows (not committed) | | one line differed from B0: `480` -> `481 absolute-term advisories (SN 31, SR 141, LLR 309)`; section 4 |
| S2 | as S1 (`trace-c2.txt`) | `5ae9f25f5` (tree `5b209bc02`) | exit 0, byte-identical to B0; `check_trajectory: clean (1148 work item(s), 1028 done (90%), 37 cancelled, graph acyclic).` |
| I2 | `... cellcheck.py <wt> 9cd13e291 --to 5ae9f25f5 <registries>` (`I2.txt`) | C2 against C1 | section 5 |
| P2 | `pytest <the focused set> -n 6 -p no:cacheprovider --basetemp D:/rt1151/pt/c2 -q` (`pytest-c2.txt`) | as S2 | `145 passed, 1 skipped in 90.17s (0:01:30)`, exit 0 |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c2.txt`) | as S2 | `iterate: 7 changed path(s) against 9cd13e2912`; `UNMAPPED docs/requirements/system-requirements.toml`, `UNMAPPED docs/test/test-cases.toml`; the four lints `ok` (`check_docs: OK - 4022 doc(s), 3971 intra-repo link(s), 0 broken.`); `tests \| 74 passed in 39.70s`; `iterate: passed in 40.3s wall.` |
| H2 | the commit hook (`commit-c2.log`) | committing `5ae9f25f5` | `RESULT: PASS`, 31 steps `PASS`; warnings: the three rows' "amended while Status stays put", the Hat-Refs reminders on SR-159 and LLR-187 (no lens moves; read and left), `WI-1016 and WI-1151 are both open and both answer SR-159`, the dupes census's standing one |
| D1 | the dry run (section 9) | `5ae9f25f5` in `D:/rt1151/dry` | `RE-ACCEPTED: LLR-187, SR-159, TC-182`; strict trace exit 0, byte-identical to S2; only SN-037 differs from its copy |
| R3 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c3.txt`) | the close-out's staged tree `b17eae4d7`, before R3's, S3's and P3's figures were written into this record, the Deliverable and the fragment | `iterate: 7 changed path(s) against 5ae9f25f5b`; `iterate: no test - the change is records or lint-held state`; `check_resync: OK, 1 shipped path(s) changed; entry anchored at 0d404e86a4312dba9cd7e2837e9d1917806837cb`; `check_docs: OK - 4024 doc(s), 3975 intra-repo link(s), 0 broken.`; the strict trace and `check_trajectory` `ok`; `iterate: passed in 22.9s wall.` |
| S3 | as S1 (`trace-c3.txt`) | as R3 | exit 0, byte-identical to B0; `check_trajectory: clean (1148 work item(s), 1029 done (90%), 37 cancelled, graph acyclic).` |
| P3 | `pytest <the focused set> -n 6 -p no:cacheprovider --basetemp D:/rt1151/pt/c3 -q` (`pytest-c3.txt`) | as R3 | `145 passed, 1 skipped in 117.41s (0:01:57)`, exit 0 |

Every figure the Deliverable and the fragment quote is one of these rows'.

## The coordinator's correction (after the build, before the review)

LLR-187's new sentence, as built at `5ae9f25f5`, ended its vacuity clause
"draws no frame finding, no requirement-join finding, no advisory line and
no frame section". The frame class also gathers the stakeholder-list and
need-source rules' findings, so the clause over-claimed. Corrected to
"draws no finding and no advisory line from the frame's resolution, its
tie-backs or the requirement join". The row's report clause states the
frame section's condition. No test changed: tests (b) and (c) assert
what the corrected sentence and the report clause both state.
