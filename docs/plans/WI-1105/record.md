# WI-1105 build record: SR-162 and SN-037 stop requiring an interface signal type, and LLR-187 names no code

Built on the maintenance branch `maint/wi-1105`, at `5f6de1146` (trunk
`ce0cf371c` plus the approved plan), from [the plan](plan.md) and the
coordinator's answers D1 to D10 at its end, every decision as recommended
(D3 is (b)). One builder session, from the brief `D:/rt1105/brief-1105.md`,
with the commit hooks on. No id was minted, no status moved, no snapshot was
taken in the worktree, and there is no decisions record: every call made
here is the plan's or a row's. Scratch for every figure below is under
`D:/rt1105/build/` (logs, the build scripts, the breakage harness); section
9 is the run table every quoted figure points at.

## 1. The commits

| Commit | Tree | What |
|---|---|---|
| `3084cde7e` (C1) | `1aa5d833a` | SN-037's `acceptance`; SR-162's `requirement`, `acceptance_criteria` and `rationale`; SR-159's carve-out sentence (D3 (b)); LLR-187's `title` and `detail`; the spec's `sr_refs` gains SR-159; the regenerated views |
| `72516d754` (C2) | `5cf24f081` | TC-182's `method` and its regenerated `evidence`; new tests A and B, two tightened assertions, three tags, the channel test untagged, two test comments corrected; the views |
| `27ab43f0c` (C3) | `fc55f02a2` | three comments and one docstring in `project-trajectory/scripts/trace.py`; the RESYNC entry |
| C4 | | this close-out: this record, the Deliverable, the move to `docs/archive/work/complete/`, the cleared `specref`, the log fragment, the views |

Every cell text written is the plan's own (its `text` blocks, read off
`plan.md` by `D:/rt1105/build/plan_texts.py` and written by exact
replacement, `D:/rt1105/build/c1_rows.py` and `c2_tc182.py`; each written
cell was then read back through `tomllib` and compared equal to its block:
`D:/rt1105/build/verify_c1.py`, and for TC-182 the inline check in run E2).

## 2. C1: the changed cells, before and after

Before is `5f6de1146`; after is `3084cde7e`. The spec's front matter also
moved in C1: `sr_refs = ["SR-162"]` became `sr_refs = ["SR-162", "SR-159"]`
(D3).

### SN-037 `acceptance` (`docs/requirements/stakeholder-needs.toml`)

Before:

```text
Every system-requirement input and output references a declared interface; every referenced interface identifies its boundary endpoints and whether its signal is discrete or variable; every declared component-boundary crossing has an interface row; unresolved references, uncovered crossings and incompatible signal types are mechanical findings. A reviewed change that alters one side of the requirement/interface relationship must include or explicitly justify the corresponding change on the other side.
```

After:

```text
Every system-requirement input and output references a declared interface; every referenced interface identifies its boundary endpoints; every declared component-boundary crossing has an interface row; unresolved references and uncovered crossings are mechanical findings. A reviewed change that alters one side of the requirement/interface relationship must include or explicitly justify the corresponding change on the other side.
```

### SR-162 `requirement` (`docs/requirements/system-requirements.toml`)

Before:

```text
The delivered harness shall resolve every system-requirement boundary reference, and every declared interface's endpoint pair and signal type, against the declared external frame — an unresolvable crossing failing the strict trace naming the row — reporting requirements naming no crossing, crossings named by no requirement, declared crossings with no realizing interface row, an interface declaring no endpoint pair or no signal type from the closed discrete/variable vocabulary, and a seam joined to a counterpart whose signal type is incompatible with its own, each as an advisory, and staying vacuous for a project declaring no frame.
```

After:

```text
The delivered harness shall resolve every system-requirement boundary reference and every interface tie-back against the declared external frame's crossings, and every crossing's entity and every relationship's two parties against the frame's entities — an unresolvable reference failing the strict trace naming the row — reporting requirements naming no crossing, crossings named by no requirement, declared crossings with no realizing interface row, and an interface naming no owner or no far side, each as an advisory, the frame's resolution and coverage staying vacuous for a project declaring no frame.
```

### SR-162 `acceptance_criteria` (`docs/requirements/system-requirements.toml`)

Before:

```text
A Boundary-Refs value naming an undeclared crossing joins the strict failure set naming the row; the uncovered-requirement count, the crossings named by no requirement, and the realization gap are each one advisory line; an interface row carrying no endpoint pair, or a signal value outside the closed discrete/variable vocabulary, is reported naming the row; two joined seams whose declared signal types are incompatible are reported naming both rows; entity and relationship references in the frame registry resolve; a project declaring no frame is vacuous.
```

After:

```text
A Boundary-Refs value naming an undeclared crossing joins the strict failure set naming the row, and so does an interface tie-back naming an undeclared crossing; the uncovered-requirement count, the crossings named by no requirement, and the realization gap are each one advisory line; an interface row naming no owner, or neither requestors nor consumers, is reported naming the row without failing the strict trace; entity and relationship references in the frame registry resolve; a project declaring no frame draws no resolution or coverage report.
```

### SR-162 `rationale` (`docs/requirements/system-requirements.toml`)

Before:

```text
Realizes SN-037 — every promised behavior's entry and exit locatable at a declared boundary, unresolved references mechanical findings, in the need's own words. SN-037 had no citing SR even though the machinery is already delivered (the frame registry, the boundary-reference field, the resolution and coverage rules); this row is the obligation that machinery enforces. Severity split deliberately: resolution hard, coverage advisory — the ruled warn-first sequencing while the corpus converges. The row also carries SN-037's SIGNAL-TYPING half — "every referenced interface identifies its boundary endpoints and whether its signal is discrete or variable ... incompatible signal types are mechanical findings". That half had ZERO textual occurrence in the SR layer while `orphans=0` held, even though the interface registry already carries a `signal` cell on every row (many of them typed `variable` by a recorded default with a re-type note, which is exactly the state a check is owed for). NAMED RESIDUAL, stated rather than quietly dropped: the need's last clause — that a reviewed change altering one side of the requirement/interface relationship carries or justifies the corresponding change on the other — is a REVIEW obligation this row does not claim to mechanize.
```

After:

```text
Realizes SN-037 — every promised behavior's entry and exit locatable at a declared boundary, unresolved references mechanical findings, in the need's own words. SN-037 had no citing SR even though the machinery is already delivered (the frame registry, the boundary-reference field, the resolution and coverage rules); this row is the obligation that machinery enforces. Severity split deliberately: resolution hard, coverage advisory — the ruled warn-first sequencing while the corpus converges. An interface meets the frame through its tie-back, the crossing it realizes, so the tie-back is the interface reference resolved here; the need's clause that every interface identifies its boundary endpoints is met by its owner and its far side, and a row missing either is reported warn-first, like the interface tier's other required cells. Signal typing is no longer a need. The operator ruled it out of SN-037 — the clause that each interface says whether its signal is discrete or variable, and the clause that incompatible signal types are mechanical findings — so this row claims neither, and no cell, form or channel reading stands in for the distinction: the interface registry stopped carrying a signal cell when its row became one owner, its far side and a typed statement, and no join ever compared two seams' signal types. NAMED RESIDUAL, stated rather than quietly dropped: the need's last clause — that a reviewed change altering one side of the requirement/interface relationship carries or justifies the corresponding change on the other — is a REVIEW obligation this row does not claim to mechanize; SR-185 carries it.
```

### SR-159 `acceptance_criteria` (`docs/requirements/system-requirements.toml`)

Before:

```text
Malformed or unresolvable IF rows are findings; undeclared endpoints, uncovered cross-component edges, invalid spec citations and an oversized top view warn plain and fail --strict; declared opt-outs and small or absent inventories are vacuous; declared seams render without changing the verdict. The rules and their opt-outs are read off their declaration sites, not restated here: the interface and component id shapes and the off-spine back-link to the spine sit on the always-on integrity floor and join --strict, their required-field entries and enums staying advisory by the recorded warn-first sequencing; the connectivity rules join every module of the generated architecture inventory against the declared interface endpoints (a module resolving to no endpoint is the "connectivity undeclared" warn), report a cross-component import no declared interface covers and a spec interface citation resolving to neither a declared seam nor the intra-module escape, and hold the top view to its declared bound (warn plain, error under --strict); two declared opt-outs and a per-module source/sink honesty valve carve the layer out. A connectivity rule added at one of those sites is in this row's scope by default. Carved out of that default (operator ruling 2026-08-15, second-read M1): the interface endpoint-pair cells and the closed discrete/variable Signal vocabulary are SR-162's observables — their resolution against the declared external frame is SN-037's need, stated there in the need's own words — while the generic required-field and closed-vocabulary checker those cells ride stays SR-157's; a rule landing at those two cells belongs to those rows, not this one.
```

After:

```text
Malformed or unresolvable IF rows are findings; undeclared endpoints, uncovered cross-component edges, invalid spec citations and an oversized top view warn plain and fail --strict; declared opt-outs and small or absent inventories are vacuous; declared seams render without changing the verdict. The rules and their opt-outs are read off their declaration sites, not restated here: the interface and component id shapes and the off-spine back-link to the spine sit on the always-on integrity floor and join --strict, their required-field entries and enums staying advisory by the recorded warn-first sequencing; the connectivity rules join every module of the generated architecture inventory against the declared interface endpoints (a module resolving to no endpoint is the "connectivity undeclared" warn), report a cross-component import no declared interface covers and a spec interface citation resolving to neither a declared seam nor the intra-module escape, and hold the top view to its declared bound (warn plain, error under --strict); two declared opt-outs and a per-module source/sink honesty valve carve the layer out. A connectivity rule added at one of those sites is in this row's scope by default. Carved out of that default (operator ruling 2026-08-15, second-read M1): the interface endpoint cells, the owner and the far side, are SR-162's observables — that every interface identifies its boundary endpoints is SN-037's need, stated there in the need's own words — while the generic required-field checker those cells ride stays SR-157's; a rule landing at those two cells belongs to those rows, not this one.
```

### LLR-187 `title` (`docs/requirements/low-level-requirements.toml`)

Before:

```text
Frame-reference resolver and interface-cell checker
```

After:

```text
Frame-reference resolution and the requirement-boundary join
```

### LLR-187 `detail` (`docs/requirements/low-level-requirements.toml`)

Before:

```text
In the trace pipe, frame_findings resolves a crossing's Entity and a relationship's From and To against declared entity ids. It returns finding strings, not the older spine rules' (at_fault_id, finding) pairs, because no caller uses the id. These are FAILURE findings. An empty entity set is vacuous only when nothing references it; otherwise a reference to a missing entity would falsely report full resolution. sr_boundary_findings joins the SR side and returns (findings, advisories): an SR Boundary-Refs value naming an undeclared crossing is HARD and joins --strict, while the uncovered-requirement count, crossings named by no requirement, and the realization gap - a declared crossing with no InterfaceFromExternal/InterfaceToExternal interface row - are one advisory each and never gate. Both rules are vacuous with no declared frame, and _frame_report_section renders their state or findings. At the IF entries in this module's required-field and closed-vocabulary tables, endpoint pairs and the closed discrete/variable signal vocabulary are declared as this row's observables; the generic checker executes them but remains owned by the schema row. NOT DISCHARGED: incompatible signal types on joined seams cannot be reported naming both rows because no join reads signal vocabulary; the carriage cell is the tier's only seam-to-seam edge and carries none. The cross-side requirement/interface amendment rule is also unimplemented.
```

After:

```text
The traceability check resolves the declared frame's references: each crossing's entity and each relationship's from and to parties against the declared entities, and each interface's to-external and from-external tie-back against the declared crossings. An unresolved reference is a finding naming the row, the cell and the reference, and it joins the strict failure set. A frame declaring crossings or relationships but no entity is itself a finding that joins the strict failure set, not a vacuous pass, because every reference in it would otherwise resolve to silence; a frame declaring nothing, and an absent frame registry, draw no finding, and no tie-back is judged while the frame declares no crossing. The requirement join reads each system requirement's boundary references: one naming an undeclared crossing is a finding naming the requirement and the crossing, and it joins the strict failure set; the count of requirements naming no crossing, the declared crossings no requirement names, and the declared crossings no interface tie-back realizes are one advisory line each, each list naming every such crossing, and none changes the exit code; with no frame registry the join reports nothing. The report carries one frame section, absent when the frame declares nothing and nothing is found: one line giving the entity, crossing and relationship counts and saying every reference resolves when the frame class holds no finding, and otherwise each finding of the class on its own line. An interface naming no owner, and one naming neither requestors nor consumers, are this row's observables, each one advisory naming the row that leaves the exit code alone; the interface tier's required-cell and far-side rules raise them and remain their own rows'.
```


The SR-159 cell changes in its last sentence only: the text before
"Carved out of that default" is byte-identical, and the new last sentence
equals the plan's section 3 option (b) block.

## 3. The cell-by-cell identity check

`D:/rt1105/build/cellcheck.py <rev>` parses a registry at `<rev>` and in
the working tree with `tomllib` and compares every cell of every row. On
the C1 tree against `5f6de1146` (run I1):

```text
docs/requirements/stakeholder-needs.toml: 1 cell(s) changed, 222 cell(s) identical
   changed: need.SN-037.acceptance
docs/requirements/system-requirements.toml: 4 cell(s) changed, 1786 cell(s) identical
   changed: requirement.SR-159.acceptance_criteria
   changed: requirement.SR-162.acceptance_criteria
   changed: requirement.SR-162.rationale
   changed: requirement.SR-162.requirement
docs/requirements/low-level-requirements.toml: 2 cell(s) changed, 2844 cell(s) identical
   changed: design.LLR-187.detail
   changed: design.LLR-187.title
docs/test/test-cases.toml: 0 cell(s) changed, 4460 cell(s) identical
docs/requirements/interfaces.toml: 0 cell(s) changed, 1904 cell(s) identical
docs/requirements/external.toml: 0 cell(s) changed, 80 cell(s) identical
```

On the C2 tree against `3084cde7e` (run I2): `docs/test/test-cases.toml: 2
cell(s) changed, 4458 cell(s) identical`, the two TC-182's `evidence` and
`method`; the other registries are not touched by C2.

Per row, over the whole build (`D:/rt1105/build/rowcells.py`):

| Row | Cells changed | Cells byte-identical |
|---|---|---|
| SN-037 | `acceptance` | `status`, `stakeholder_refs`, `priority`, `need`, `why` |
| SR-162 | `requirement`, `acceptance_criteria`, `rationale` | `title`, `sn_refs`, `boundary_refs`, `hat_refs`, `priority`, `verification_method`, `status`, `phase`, `coincident` |
| SR-159 | `acceptance_criteria` (its last sentence) | `title`, `sn_refs`, `boundary_refs`, `hat_refs`, `requirement`, `rationale`, `priority`, `verification_method`, `status`, `phase`, `coincident`, `aspect` |
| LLR-187 | `title`, `detail` | `sr_refs`, `rationale`, `test_refs`, `status`, `phase` |
| TC-182 | `method`, `evidence` | `verifies`, `level`, `tier`, `expected`, `automated`, `status`, `phase` |

`hat_refs` stays deliberately on SR-162, SR-159 and LLR-187 (no lens
moves). The commit hook's Hat-Refs reminder fired on all three (the plan
expected it on SR-162 and SR-159); it is a reminder, read and left.

## 4. C1: the strict trace against the base, and the need form

`trace.py --root . --strict` on the base `5f6de1146` (run B0) is
byte-identical to the planner's `D:/rt1105/trace-base.txt` (taken at
`ce0cf371c`). On the C1 tree (run S1) it exits 0, and its whole output
differs from the base's by exactly the three LLR-187 no-code advisories:

```text
$ diff D:/rt1105/trace-base.txt D:/rt1105/build/trace-c1.txt
153,155d152
< WARNING (advisory): LLR LLR-187 Detail names 'frame_findings', a name the scanned code defines, written as code (containing an underscore); a requirement or architecture row states its obligation in contract terms, naming no code (warn-only until the row is rewritten)
< WARNING (advisory): LLR LLR-187 Detail names 'sr_boundary_findings', a name the scanned code defines, written as code (containing an underscore); a requirement or architecture row states its obligation in contract terms, naming no code (warn-only until the row is rewritten)
< WARNING (advisory): LLR LLR-187 Detail names '_frame_report_section', a name the scanned code defines, written as code (containing an underscore); a requirement or architecture row states its obligation in contract terms, naming no code (warn-only until the row is rewritten)
```

No line was added: no form, citation-frame, paraphrase or no-code line.
The strict trace on the C2 and C3 trees (runs S2, S3) is byte-identical to
S1's. `check_need_form.py --root . --strict` on the C1 tree (run N1):
`check_need_form: clean (31 need cell(s); no internal path, implementation
identifier or process citation).`, exit 0.

## 5. C2: TC-182, its tests and the breakage proofs

### TC-182 `method` (`docs/test/test-cases.toml`)

Before:

```text
Five claims, one per severity the row declares, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one, and an interface tie-back naming an undeclared crossing are each reported and each join the --strict failure set; a clean frame is silent. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings and relationships but NO entity is a finding in its own right, because the alternative reading returns silence and the report then claims every reference resolves - the false pass the rule exists to prevent. VACUITY THAT IS REAL: a frame declaring nothing, and an absent frame registry, both report nothing at all, and the SR-side rule is vacuous for the same absence - a project that has drawn no boundary must not inherit a permanent warning. THE SR JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding and a declared one is clean, while the uncovered-requirement count is asserted to be exactly one summary line that exits zero under --strict, and the realization gap is asserted reported and never gated. THE CARVED-OUT INTERFACE CELLS: a signal value outside the closed discrete/variable vocabulary is reported naming the row and the vocabulary, and stays warn-first - the observable is this parent's while the checker that runs it is the schema row's, so the assertion is on the message and the exit code together.
```

After:

```text
Five claims, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one as its from party and as its to party, and an interface tie-back naming an undeclared crossing on its to-external side and on its from-external side are each reported naming the row, the cell and the reference, and each joins the strict failure set, a tie-back's read off the frame class's own finding line because the fixture's interface row draws findings of its own; a clean frame is silent, and the report's frame section reads out its counts. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings and relationships but NO entity is a finding in its own right that fails the strict run, listed in the report's frame section, which does not print the clean line over it. VACUITY THAT IS REAL: a frame declaring nothing draws no finding and passes the strict run; an absent frame registry draws no frame finding and the report carries no frame section; a tie-back is not judged while the frame declares no crossing; and the requirement-side rule reports nothing without a frame registry. THE REQUIREMENT JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding and a declared one is clean; over a frame of two crossings that no requirement names and no tie-back realizes, the uncovered-requirement count, the crossings named by no requirement and the realization gap are each exactly one advisory line, each list naming both crossings, and the strict run exits zero. THE INTERFACE'S ENDPOINTS: an interface row naming no owner, and one naming neither requestors nor consumers, are each one advisory naming the row and the strict run exits zero — the observable is this parent's while the checkers that raise it are the interface tier's own, so the assertion is on the message and the exit code together.
```


`expected` ("Satisfies the acceptance folded into LLR-187 (parent
SR-162)") is unchanged. `trace.py --root . --regen-evidence` (run E2)
printed `trace: evidence regenerated for TC-182` and rewrote the
`evidence` cell: the 12 parts in `tests/test_external_frame.py` it held
stay, in their order; `tests/test_trace_interfaces.py::test_channel_refuses_an_unknown_value_as_a_warn`
leaves; five parts join after them, sorted:

```text
tests/test_external_frame.py::test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS
tests/test_external_frame.py::test_a_tieback_is_vacuous_when_no_crossing_is_declared
tests/test_external_frame.py::test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each
tests/test_trace_interfaces.py::test_a_missing_owner_is_the_required_field_rule_not_a_second_one
tests/test_trace_interfaces.py::test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn
```

(13 parts before, 17 after.) The generator wrote the cell as a one-line
basic string where it was a triple-quoted one; the value is what the tags
generate.

**The test changes** (plan section 6, items 1 to 7):

1. New A, `test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each`,
   after the realization-gap test, `"""Implements: TC-182"""`: the clean
   frame plus a crossing `B-02` (entity `EXT-001`, direction `in`), and the
   one requirement naming no crossing; asserts exit 0 and exactly one line
   each holding `->boundary coverage` (with "1 of 1 requirement(s)"),
   `named by NO requirement` (with "B-01, B-02") and `realized by NO
   interface row` (with "B-01, B-02").
2. New B, `test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS`,
   after the tie-back test, tagged: the clean frame with `from = "EXT-009"`
   and the tie-back test's interface row with `interface_from_external =
   "B-98"`; asserts exit 1 and the lines `FINDING (frame): relationship
   REL-001 From references unknown EXT-009` and `FINDING (frame): IF IF-001
   InterfaceFromExternal references unknown crossing B-98`.
3. Tightened, `test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING`:
   asserts `FINDING (frame): IF IF-001 InterfaceToExternal references
   unknown crossing B-99` in place of the bare message, with a comment
   saying why (the row draws strict findings of its own).
4. Tightened, `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`:
   adds `assert "but NO entity" in report.replace("\n", " ")`.
5. Tagged, `test_a_tieback_is_vacuous_when_no_crossing_is_declared`: an
   `Implements: TC-182` line closes its docstring.
6. Tagged, `test_a_missing_owner_is_the_required_field_rule_not_a_second_one`
   and `test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn`
   (`tests/test_trace_interfaces.py`): a `"""Implements: TC-182"""`
   docstring as each one's first statement.
7. Untagged, `test_channel_refuses_an_unknown_value_as_a_warn`: its
   `"""Implements: TC-182"""` docstring removed (it stays under the
   module's `Implements: TC-244`, whose evidence is the whole module, so
   TC-244 does not move), and its comment's first sentence replaced:
   "`Channel` is a CLOSED vocabulary of what crosses (OI-67). It types the
   medium, not a signal: no cell says whether a signal is discrete or
   variable, and nothing stands in for that distinction." The sentence
   about `_write_ifs` stays. In `test_a_retired_cell_is_a_strict_finding`'s
   comment, "(derived or subsumed)" became "(derived, or retired with
   nothing in their place)", the comment rewrapped.

Both files `ruff format`ted and `ruff check` clean.

**The breakage proofs.** `D:/rt1105/build/breakage.py` writes one breakage
into `project-trajectory/scripts/trace.py`, runs the named test(s)
(`pytest -p no:cacheprovider -p no:xdist -q --tb=short --basetemp
D:/rt1105/pt/brk-<id>`), restores the file byte for byte and prints `git
diff --stat project-trajectory/`. Run B2, over the C2 test files and the
code as committed (before TC-182's text, its evidence and the views were
written; none of them is read by these tests):

- No breakage, the seven tests (A, B, the two tightened, the three
  tagged): `7 passed in 49.25s`.
- A. In the requirement join, `unnamed = sorted(bif_ids - named)` became
  `unnamed = []`. New A: `E   AssertionError: ('named by NO
  requirement', [])`, `E   assert 0 == 1`, `1 failed in 5.69s`.
- B, from side. In the frame resolver, `for col in ("From", "To"):` became
  `for col in ("To",):`. New B: `E   assert 'FINDING (frame): relationship
  REL-001 From references unknown EXT-009' in 'WARNING (advisory):
  SR->boundary coverage: ...'`, `1 failed in 5.77s`.
- B, tie-back. In the tie-back resolver (not the requirement join), `for
  col in ("InterfaceFromExternal", "InterfaceToExternal"):` became `for col
  in ("InterfaceToExternal",):`. New B: `E   assert 'FINDING (frame): IF
  IF-001 InterfaceFromExternal references unknown crossing B-98' in
  'WARNING (advisory): SR->boundary coverage: ...'`, `1 failed in 6.26s`.
- T, two lines. `tieback_findings(ifs, bifs)` moved from the frame class's
  sum into the interface advisories. Tightened tie-back test: `E   assert
  'FINDING (frame): IF IF-001 InterfaceToExternal references unknown
  crossing B-99' in 'WARNING (advisory): IF IF-001 InterfaceToExternal
  references unknown crossing B-99\nWARNING (advisory): SR->boundary
  ...'`, `1 failed in 6.76s`: the message still prints, as a warning.
- E. In the report section, `else ["- {}".format(f) for f in findings]`
  became `else []`. Tightened no-entity test: `E   AssertionError: assert
  'but NO entity' in '# Coverage & Traceability Report  _Generated by
  ...'`, `1 failed in 6.13s`.
- V. In the tie-back resolver, `if not bif_ids:` became `if False:`.
  Tagged vacuity test: `E   AssertionError: assert 'references
  ...own crossing' not in 'WARNING (ad...\report.md\n'` (`'references
  unknown crossing' is contained here: oExternal references unknown
  crossing B-99`), `1 failed in 5.80s`.
- O. `"Owner",` dropped from the IF tier's required fields. Tagged
  missing-owner test: `E   assert 'IF IF-001 has empty required field
  Owner' in "WARNING (advisory): ..."`, `1 failed in 6.09s`.
- F. `if has_req == has_con:` became `if has_req and has_con:`. Tagged
  far-side test: `E   assert 'IF IF-001 names neither Requestors and
  Consumers' in "WARNING (advisory): ..."`, `1 failed in 6.94s`.

After each, `git diff --stat project-trajectory/` printed nothing. The
full pytest output of each is `D:/rt1105/build/brk-<id>.txt`.

**The old assertions under T and E** (run B1, before the test files were
edited, on `3084cde7e`'s tree): the tie-back test and the no-entity test as
they stood both pass under breakages T and E (`1 passed in 7.02s`, `1
passed in 6.44s`), so each old assertion was overdetermined as the plan
found; each restore left `project-trajectory/` clean.

**The per-clause map** (LLR-187's detail, plan section 4's L1 to L17):
every test the table names carries `Implements: TC-182` after C2, and
TC-182's evidence names each (run E2's list plus the 12 parts it kept).
L3 and L5 are new B; L11 and the two-crossing half of L12 are new A; L4's
strict membership is the tightened tie-back test; L15's listing is the
tightened no-entity test; L8, L16 and L17 are the three tagged tests.

## 6. C3: the comments, the AST proof and the RESYNC entry

The four corrections in `project-trajectory/scripts/trace.py` (plan
section 5, rows 3 to 6; `ruff format` left the file unchanged, `ruff check`
clean):

- Row 3, above the IF tier's required fields: "`SignalNote`, `Component`
  and `Notes` are optional by design." became "`Notes` is optional by
  design (`SignalNote` and `Component`, optional when this was written,
  have since left the row)." (`Component` is among the retired cells the
  same file refuses.)
- Row 4, above the IF tier's closed vocabularies, the first sentence
  ("`Signal` is the operator's ruled discrete-vs-variable typing and is
  NEW: all 113 live rows were searched before the ruling and NOTHING in the
  registry typed a signal at all, in any column.") became "`Signal`, the
  discrete-vs-variable typing this tier first closed, LEFT the row at OI-67
  (ruled (a), 2026-08-29) and nothing took its place: `Channel` below types
  the medium that crosses, not that distinction, and the kit's needs no
  longer ask for it." The `Stability` sentences stay, rewrapped.
- Row 5, above the reason-cell tuple: "The IF tier's three REASON cells.
  `Notes` records why a crossing is shaped as it is; `SignalNote` the
  discrete/variable call; `Rationale` the argument." became "The IF tier's
  two REASON cells. `Notes` records why a crossing is shaped as it is;
  `Rationale` the argument."
- Row 6, the citation sweep's docstring: "an IF `Notes`/`SignalNote` cell"
  became "an IF `Notes`/`Rationale` cell".

**The AST proof** (run A3: `py -I D:/rt1105/build/ast_cmp.py <trace.py at
72516d754> <trace.py at 27ab43f0c>`, which parses both, removes each
module, class and function docstring, and compares `ast.dump` with
attributes off; comments never reach the AST):

```text
full AST (docstrings kept):     before 99b460ed47862c82 after 57af795ab0818016 DIFFERENT
AST with docstrings stripped:   before f1e63d7ed918e8a1 after f1e63d7ed918e8a1 equal
```

The one docstring that differs is `if_note_advisories`' (a per-definition
docstring comparison lists `['if_note_advisories']` alone). No executable
line moved.

**The RESYNC entry**, at the end of section 4 of
`project-trajectory/RESYNC_PACK.md`, heading `### The traceability
script's comments stop describing an interface signal type [since
ce0cf371c]`: the plan's section 5 text, `<base>` filled with the branch's
base `ce0cf371c` (the merge base with trunk, which `check_resync` reads),
paragraphs wrapped to the pack's width. One phrase differs from the plan's
text: its anchor note reads "*(Anchored at the branch's base: the change
lands in the commits after it.)*" where the plan's reads "Anchored at the
preceding commit". The anchor is the base, two commits before the entry's
own, and the pack's two latest entries anchored at a branch's base use this
wording. A paragraph-by-paragraph comparison against the plan's block finds
that note the only difference. `check_resync` (run R3): `check_resync: OK,
1 shipped path(s) changed; entry anchored at
ce0cf371cd0811167856eca07c45d1316a5c7f66`.

Dated history elsewhere stays as written (D6, D7): the OI-67 entry's
"subsumed by `channel`" is corrected in the new entry, not edited in place.
The retired-cell refusal in `trace.py` and the older-shape converter's
`IF_RETIRED` in `migrate_carrier.py` are kept (D6).

## 7. The dry run

In a throwaway clone `D:/rt1105/dry` (`git clone --no-checkout` of the
worktree's repository, checked out at `27ab43f0c`, tree `fc55f02a2`), each
command from the clone's root with the worktree's venv Python
(`D:/rt1105/build/dry-i.log`, `dry-ii.log`):

(i) The sitting's act (run D1):

```text
$ python project-trajectory/scripts/intake.py snapshot --reaccepts SR-162,SR-159,LLR-187,TC-182
intake: snapshot: 3 registry file(s) copied to docs/archive/last_accepted (RE-ACCEPTED: LLR-187, SR-159, SR-162, TC-182 — recorded in the snapshot's stamp)
exit=0
$ python project-trajectory/scripts/trace.py --root . --strict
exit=0
Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5. Report -> docs\test\report.md
```

The record copy against the live registries, row for row
(`D:/rt1105/build/copycheck.py`, the copy at `27ab43f0c` against the copy
after the act, then the copy against the live registry):

```text
docs/requirements/stakeholder-needs.toml: rows moved in the copy: []; copy rows differing from live: ['SN-037']
docs/requirements/system-requirements.toml: rows moved in the copy: ['SR-159', 'SR-162']; copy rows differing from live: []
docs/requirements/low-level-requirements.toml: rows moved in the copy: ['LLR-187']; copy rows differing from live: []
docs/test/test-cases.toml: rows moved in the copy: ['TC-182']; copy rows differing from live: []
```

SN-037 alone still differs, waiting for its signature. The act appended act
253 to `acts.toml` (`reaccepted = ["LLR-187", "SR-159", "SR-162",
"TC-182"]`).

(ii) The operator's signature (run D2):

```text
$ python project-trajectory/scripts/intake.py snapshot --reaccepts SN-037
intake: snapshot: 1 registry file(s) copied to docs/archive/last_accepted (RE-ACCEPTED: SN-037 — recorded in the snapshot's stamp)
exit=0
$ python project-trajectory/scripts/trace.py --root . --strict
exit=0
Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 verified-mechanized=137 verified-demonstrated=7 verified-vouched=0 budgets=4 budget-findings=0 components=4 component-findings=0 interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5. Report -> docs\test\report.md
```

```text
docs/requirements/stakeholder-needs.toml: rows moved in the copy: ['SN-037']; copy rows differing from live: []
docs/requirements/system-requirements.toml: rows moved in the copy: ['SR-159', 'SR-162']; copy rows differing from live: []
docs/requirements/low-level-requirements.toml: rows moved in the copy: ['LLR-187']; copy rows differing from live: []
docs/test/test-cases.toml: rows moved in the copy: ['TC-182']; copy rows differing from live: []
```

After (ii) each of the four record copies is byte-identical to its live
registry (`cmp`), and only the four registry copies, the stamp's
`README.md` and `acts.toml` changed in the clone. Both strict traces are
byte-identical to the worktree's at C3 (run S3), so the only lines naming
the five rows are the standing ones: the SR->boundary coverage line citing
SN-037, SR-159's and SR-162's no-Form advisories, and SR-159's fan-out
advisory. No finding, so nothing changed after the dry run.

## 8. The rows owed

One amendment-only sitting (plan section 9, D9): every row is `Accepted`
and amended, none `Drafted`.

| Row | Cells moved | Expected outcome |
|---|---|---|
| SN-037 | `acceptance` | MEANING; the need tier is held, so SN-037 stops at its MEANING verdict and waits for the operator's signature |
| SR-162 | `requirement`, `acceptance_criteria`, `rationale` | MEANING, blessable |
| SR-159 | `acceptance_criteria` (one sentence) | MEANING, blessable |
| LLR-187 | `title`, `detail` | MEANING, blessable |
| TC-182 | `method`, `evidence` | MEANING, blessable |

The preface quotes the operator's ruling of 2026-12-10. Until WI-1149
lands, each amended row's chain is appended as accepted context: SR-162 →
SN-037; SR-159 → SN-023, SN-002, SN-012; LLR-187 → SR-162 → SN-037;
TC-182 → SR-162, LLR-187; and SN-037's seven other system requirements
(SR-185, SR-187, SR-188, SR-194, SR-211, SR-212, SR-219).

## 9. The runs: commands, revisions and figures

`py` is `.venv/Scripts/python.exe` from the worktree root; `pytest` is `py
-m pytest`. Every run of mine passed `-p no:cacheprovider`, `-n 6` (or no
pool) and a `--basetemp` under `D:/rt1105/pt/`. The iterate checks pick
their own worker count (half the machine at most, by their worker rule)
and their own temporary root; they ran as the brief names them, `py
project-trajectory/scripts/run_menu.py iterate`. `PYTEST_DEBUG_TEMPROOT`
was unset. A run "on a commit's tree" ran on the working tree that commit
then recorded, nothing written between (the tree hash is `git write-tree`
of the staged run tree).

The module sets: C1's 66 (`D:/rt1105/build/c1-modules.txt`): the 60 test
files naming the unmapped `system-requirements.toml` (iterate's own
matcher, `D:/rt1105/build/naming.py`; they include
`tests/test_external_frame.py` and `tests/test_dogfood_sync.py`), with
`tests/test_trace_interfaces.py`, `tests/test_seam_resolution.py` and the
whole-tree tests `tests/test_import_layers.py`,
`tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py` and
`tests/test_resync_pack.py`. C2's 56 (`c2-modules.txt`): the 49 naming the
unmapped `test-cases.toml`, with the three focused modules and the five
whole-tree tests. C3's 41 (`c3-modules.txt`): the 34
`trace.py --root . --tests-for project-trajectory/scripts/trace.py` lists,
with `tests/test_external_frame.py`, `tests/test_seam_resolution.py`, the
whole-tree tests and `tests/test_check_resync.py`.

| Run | Command | Tree | Figures |
|---|---|---|---|
| B0 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-c0.txt`) | `5f6de1146` (tree `85a3d80f8`) | exit 0; byte-identical to `D:/rt1105/trace-base.txt` |
| P0 | `pytest tests/test_external_frame.py tests/test_trace_interfaces.py tests/test_seam_resolution.py -n 6 ... --basetemp D:/rt1105/pt/c0` | as B0 | `73 passed in 90.88s (0:01:30)` (20, 49 and 4 at the plan's measurement) |
| I1 | `py -I D:/rt1105/build/cellcheck.py HEAD <registries>` | C1's tree against `5f6de1146` | section 3 |
| S1 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-c1.txt`) | `3084cde7e` (tree `1aa5d833a`) | exit 0; the base's output less the three LLR-187 no-code advisories (section 4); `Traceability: SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... interfaces=250 interface-findings=0 ac-advisories=1 paraphrase-advisories=2 domain-advisories=5.` |
| N1 | `py project-trajectory/scripts/check_need_form.py --root . --strict` | as S1 | `check_need_form: clean (31 need cell(s); no internal path, implementation identifier or process citation).` |
| M1 | `pytest <C1's 66 modules> -n 6 -p no:cacheprovider --basetemp D:/rt1105/pt/c1 -q` (`pytest-c1.txt`) | as S1 | `2571 passed, 2 skipped in 2753.37s (0:45:53)`, exit 0 |
| R1 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c1.txt`) | as S1 | `iterate: 8 changed path(s) against 5f6de11460`; `UNMAPPED docs/requirements/system-requirements.toml (named by 60 test files: too broad to focus)`; `check_resync: OK, no shipped path changed (base ce0cf371cd0811167856eca07c45d1316a5c7f66)`; `check_docs: OK - 4014 doc(s), 3966 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ...`; `check_trajectory: clean (1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic).`; `tests \| 193 passed in 66.18s (0:01:06)`; `iterate: passed in 66.9s wall.` |
| K1 | the commit hook (`commit-c1.log`) | committing `3084cde7e` | `RESULT: PASS`, 31 steps `PASS` (`row-text-no-code`, `acceptance-immutable`, `text-then-act`, `registry-integrity` among them; `format`: `470 files already formatted`); warnings: the four rows' "amended while Status stays put", the Hat-Refs reminders on SR-159, SR-162 and LLR-187, the dupes census's standing `4 group(s) ... vs the stamped baseline 2 / 2 / 32`, and `WI-1016 and WI-1105 are both open and both answer SR-159` (the spec's `sr_refs` gained SR-159; it lasts while both are open, as in K2 and K3) |
| B1 | `py -I -X utf8 D:/rt1105/build/breakage.py T E` (`old-assertions-under-T-E.txt`) | `3084cde7e`'s tree, one breakage at a time, restored | `1 passed in 7.02s`, `1 passed in 6.44s`; `project-trajectory/` clean after each |
| B2 | `py -I -X utf8 D:/rt1105/build/breakage.py none A B-from B-tieback T E V O F` (`breakage-proofs.txt`, `brk-<id>.txt`) | `3084cde7e` with C2's two test files as committed, one breakage at a time, restored | section 5: `7 passed in 49.25s`, then `1 failed` for each of the eight; `project-trajectory/` clean after each |
| E2 | `py project-trajectory/scripts/trace.py --root . --regen-evidence` | after B2, TC-182's method written | `trace: evidence regenerated for TC-182` |
| I2 | `py -I D:/rt1105/build/cellcheck.py HEAD docs/test/test-cases.toml` | C2's tree against `3084cde7e` | `2 cell(s) changed, 4458 cell(s) identical` (TC-182's `evidence`, `method`) |
| P2 | `pytest tests/<module>.py -n 6 -p no:cacheprovider --basetemp D:/rt1105/pt/c2-<module> -q`, one module at a time | `72516d754` (tree `5cf24f081`) | `test_external_frame`: `22 passed in 26.09s`; `test_trace_interfaces`: `49 passed in 77.45s (0:01:17)`; `test_seam_resolution`: `4 passed in 2.37s` |
| M2 | `pytest <C2's 56 modules> -n 6 -p no:cacheprovider --basetemp D:/rt1105/pt/c2 -q` (`pytest-c2.txt`) | as P2 | `2546 passed, 1 skipped, 7 warnings in 2130.68s (0:35:30)`, exit 0 (the warnings are the evidence join's standing tier advisories, as in WI-1147's run) |
| R2 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c2.txt`) | as P2 | `iterate: 7 changed path(s) against 3084cde7e5`; `UNMAPPED docs/test/test-cases.toml (named by 49 test files: too broad to focus)`; the four lints `ok` (`check_trajectory: clean (1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic).`); `tests \| 87 passed in 82.48s (0:01:22)`; `iterate: passed in 83.2s wall.` |
| S2 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-c2.txt`); `py project-trajectory/scripts/check_trajectory.py --root . --strict` | as P2 | exit 0, byte-identical to S1's; `check_trajectory: clean (1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic).`, exit 0 |
| K2 | the commit hook (`commit-c2.log`) | committing `72516d754` | `RESULT: PASS`, 31 steps `PASS`; warnings: TC-182's "amended while Status stays put", the dupes census's standing one |
| A3 | `py -I D:/rt1105/build/ast_cmp.py <before> <after>` | `trace.py` at `72516d754` against C3's | section 6: stripped ASTs equal |
| R3 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c3.txt`) | `27ab43f0c` (tree `fc55f02a2`) | `iterate: 2 changed path(s) against 72516d7547`; `NARROWED project-trajectory/scripts/trace.py: 96 test files name it; kept 10 for the changed definition(s) if_note_advisories`; `check_resync: OK, 1 shipped path(s) changed; entry anchored at ce0cf371cd0811167856eca07c45d1316a5c7f66`; `check_docs: OK - 4014 doc(s), 3966 intra-repo link(s), 0 broken.`; `check_trajectory: clean (1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic).`; `tests \| 511 passed, 1 skipped in 141.44s (0:02:21)`; `iterate: passed in 142.1s wall.` |
| M3 | `pytest <C3's 41 modules> -n 6 -p no:cacheprovider --basetemp D:/rt1105/pt/c3 -q` (`pytest-c3.txt`, in the background) | as R3 | `1548 passed, 2 skipped, 7 warnings in 1361.22s (0:22:41)`, exit 0 |
| S3 | as S2 (`trace-c3.txt`) | as R3 | exit 0, byte-identical to S2's; `check_trajectory: clean (1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic).` |
| K3 | the commit hook (`commit-c3.log`) | committing `27ab43f0c` | `RESULT: PASS`, 31 steps `PASS`, `470 files already formatted`; warnings: the dupes census's standing one and the queued-WI trailer prompt |
| D1 | the dry run's step (i) (section 7) | `27ab43f0c` in `D:/rt1105/dry` | `RE-ACCEPTED: LLR-187, SR-159, SR-162, TC-182`; strict trace exit 0, `orphans=0 integrity=0 ... interface-findings=0`; SN-037 alone differs from its copy |
| D2 | the dry run's step (ii) (section 7) | after D1 | `RE-ACCEPTED: SN-037`; strict trace exit 0, the same line; no copy row differs from live |
| R4 | `py project-trajectory/scripts/run_menu.py iterate` (`iterate-c4.txt`) | the close-out's staged tree `bba126fd7`, before R4's figures were written into this record, the Deliverable and the fragment | `iterate: 7 changed path(s) against 27ab43f0c4`; `iterate: no test - the change is records or lint-held state`; `check_resync: OK, 1 shipped path(s) changed; entry anchored at ce0cf371cd0811167856eca07c45d1316a5c7f66`; `check_docs: OK - 4016 doc(s), 3971 intra-repo link(s), 0 broken.`; `trace.py --strict` `orphans=0 integrity=0 ...`; `check_trajectory: clean (1146 work item(s), 1027 done (90%), 37 cancelled, graph acyclic).`; `iterate: passed in 15.0s wall.` |
| S4 | `py project-trajectory/scripts/trace.py --root . --strict` (`trace-c4.txt`) | as R4 | exit 0, byte-identical to S3's |
| P4 | `pytest tests/test_external_frame.py tests/test_trace_interfaces.py tests/test_seam_resolution.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py tests/test_resync_pack.py -n 6 -p no:cacheprovider --basetemp D:/rt1105/pt/c4 -q` (`pytest-c4.txt`) | the close-out's staged tree `ea3d1b5d9`, R4's with its figures written in, before this row, P4's figures and two commas added to the Deliverable's Done-when 2 paragraph | `143 passed, 1 skipped in 88.47s (0:01:28)`, exit 0 |

Every figure the Deliverable and the fragment quote is one of these rows'.
