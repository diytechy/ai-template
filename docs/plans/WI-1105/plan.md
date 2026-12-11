# WI-1105 plan: SR-162 and SN-037 stop requiring an interface signal type, and LLR-187 names no code

Planner: a Claude Opus planner session (queue-drill hand-off §6), from
`D:/rt1105/plan-brief.md`. Worktree `D:/ai-template-wt-wi1105`, branch
`maint/wi-1105`, base `ce0cf371c` on `refactor_again`. Nothing here is built;
the builder builds from this plan after the coordinator answers section 11.
Scratch for every figure below is under `D:/rt1105/` (`trace-base.txt`,
`ct-base.txt`, `candidate.py`, `trace-cand.txt`, `final-texts.txt`,
`probe_frame.py`, `probe_new_tests.py`).

The operator's ruling (2026-12-10, option (a)) is settled and not reopened:
signal typing is retired as a need; the clause that each interface says
whether its signal is discrete or variable, and the clause that incompatible
signal types are mechanical findings, leave SN-037's acceptance and SR-162;
no carrier is restored; the rest of SN-037 stands; SN-037's amendment is a
MEANING change whose re-acceptance waits for the operator's signature.

## 0. The spec against today's code

Measured at `ce0cf371c`: `trace.py --root . --strict` exit 0, `Traceability:
SN=31 SR=144 LLR=409 TC=489 orphans=0 integrity=0 ... interfaces=250
interface-findings=0 ac-advisories=1 paraphrase-advisories=2
domain-advisories=5`; `check_trajectory.py --root . --strict` exit 0, "clean
(1146 work item(s), 1026 done (90%), 37 cancelled, graph acyclic)";
`tests/test_external_frame.py` 20 passed, `tests/test_trace_interfaces.py` 49
passed, `tests/test_seam_resolution.py` 4 passed. SN-037, SR-162, SR-159,
SR-185, SR-187, SR-188, SR-194, SR-211, SR-212, SR-219, LLR-187, LLR-041,
LLR-003, TC-182, TC-044, TC-189, TC-244 and TC-629 are each `Accepted` and
identical to their copies under `docs/archive/last_accepted/` (no drift).

**What holds.**

- The interface registry carries no `signal` or `signal_note` cell. Its
  header lists both among the retired cells (`docs/requirements/interfaces.toml`
  line 143), the traceability check refuses a registry carrying one as a
  strict finding, and `tests/test_seam_resolution.py` pins the live registry.
- SN-037 still states both signal-typing clauses; SR-162's requirement,
  acceptance criteria and rationale still require a signal type, a closed
  discrete/variable vocabulary and an incompatible-join report.
- F-8's slice 2 has landed: SR-162's rationale says "the interface registry",
  not the file name. WI-1028 is closed, so S6's `needs` is met.
- LLR-187 still names code: the strict trace prints three warn-only no-code
  advisories on its detail (`frame_findings`, `sr_boundary_findings`,
  `_frame_report_section`), and it still declares the signal vocabulary its
  observable with a NOT DISCHARGED clause on incompatible types.
- TC-182 still claims "a signal value outside the closed discrete/variable
  vocabulary is reported", and its evidence names
  `test_channel_refuses_an_unknown_value_as_a_warn`, whose comment says
  `Channel` "subsumed `Signal`'s discrete/variable pair". That is the text
  the ruling forbids: the channel cell carries no such typing.
- No code reads a signal cell as typing. The only readers refuse the cell
  (the retired-cell finding) or drop it (the older-shape converter).
- S5: no new state, boundary or id is needed (section 6).

**What is stale, and what this plan proposes instead.**

1. *"A signal cell that variant F removed."* The cell left the row at OI-67
   (ruled (a) 2026-08-29: WI-528 converted the kit's registry, WI-533 made a
   surviving one a strict finding), three months before variant F. F-8 only
   found the clause while scrubbing SR-162's rationale. The history is
   corrected here; the scope does not change.
2. *S1: LLR-187 "still describes the signal and endpoint-pair cells the
   interface registry no longer carries".* Only half of that is true. The
   signal cell is gone. The endpoint pair is still carried, under new names:
   the row's `owner` and its far side (`requestors` or `consumers`). So
   LLR-187's endpoint observable is rewritten, not cut (section 4).
3. *SR-162: "resolve ... every declared interface's endpoint pair ...
   against the declared external frame".* The code resolves no endpoint
   against the frame. Endpoints resolve against the component registry and
   the parties the interface registry's header declares (LLR-041, under
   SR-159). What the frame resolves on the interface side is the interface's
   tie-back (`interface_from_external` / `interface_to_external`), which is a
   strict frame-class finding and already tested under TC-182, but stated in
   neither SR-162 nor LLR-187. TC-182 therefore exceeds both rows today.
   Proposed: the clause is corrected to the code as a MEANING change (D2).
4. *SR-162: "staying vacuous for a project declaring no frame", over the
   whole row.* The endpoint advisories fire with or without a frame. Proposed:
   the vacuity is scoped to the frame's resolution and coverage (D2).
5. *S3: "if any code still reads a signal cell, that code is removed together
   with the clause".* The two readers refuse or drop the cell. Removing them
   would let a stale `signal` cell sit unreported in an adopter's registry, or
   stay unconverted, which is closer to a carrier than to its absence.
   Proposed: keep both, naming the obligations they serve (D6).
6. *Not in the spec: SR-159.* SR-159's acceptance criteria carve "the closed
   discrete/variable Signal vocabulary" out as SR-162's observable. That
   sentence goes false when SR-162 is amended. Proposed: amend the one
   sentence, adding SR-159 to the sitting (D3).
7. *Not in the spec: TC-182's rule-2 gaps.* No test asserts that a crossing
   named by no requirement is reported. No test drives a relationship's
   `from` party, or a `from`-side tie-back. The tie-back test's exit code is
   overdetermined: the fixture's interface row draws three interface-class
   strict findings of its own (`D:/rt1105/probe_frame.py`), so the tie-back
   could leave the strict set unnoticed. No test asserts that the report lists
   a frame finding. Proposed: two new tests and two tightened assertions,
   all tagged TC-182 (D5).
8. *Not in the spec: the RESYNC pack's OI-67 entry* says `signal` and
   `signal_note` were "subsumed by `channel`" (D7).

## 1. SN-037's new acceptance

Remove the two signal-typing clauses and keep every other word. Only the
`acceptance` cell changes; `need`, `why`, `priority`, `stakeholder_refs` and
`status` are byte-identical. SN-037 stays `Accepted` and drifts.

Before (the moved part): "every referenced interface identifies its
boundary endpoints and whether its signal is discrete or variable; every
declared component-boundary crossing has an interface row; unresolved
references, uncovered crossings and incompatible signal types are mechanical
findings."

After, the whole cell:

```text
Every system-requirement input and output references a declared interface; every referenced interface identifies its boundary endpoints; every declared component-boundary crossing has an interface row; unresolved references and uncovered crossings are mechanical findings. A reviewed change that alters one side of the requirement/interface relationship must include or explicitly justify the corresponding change on the other side.
```

**Does the owner and the far side carry "identifies its boundary
endpoints"? Yes.** The evidence:

- *The registry's contract* (`docs/requirements/interfaces.toml` header):
  `owner` is REQUIRED and names one component id or one declared `external:`
  party. Exactly one of `requestors` / `consumers` is set, as a list. A row
  naming both or neither is a finding. Each entry is a component id or a
  declared party.
- *The checks.* (i) An empty owner is the IF tier's required-field advisory,
  "IF IF-001 has empty required field Owner" (LLR-003's generic checker, warn
  at every gate). (ii) A row naming neither far side is the advisory "IF
  IF-001 names neither Requestors and Consumers" (LLR-041). (iii) The shape of
  each endpoint is strict under LLR-041: one owner, a live component or a
  declared party, and never both sides `external:`. Under `--strict`, (i) and
  (ii) leave the exit code at 0, which `_toml_warn_run` asserts. A
  presence-only gap is a mechanical finding, as SN-037 asks; the need does not
  ask that it gate.
- *The live registry:* 250 interfaces, `interface-findings=0`, and no owner
  or far-side advisory in the strict trace (`D:/rt1105/trace-base.txt`).
  `test_no_live_row_carries_a_retired_cell` asserts that every live row has an
  owner and exactly one far side as a list, and
  `test_every_endpoint_is_a_live_component_or_a_declared_party` asserts that
  every endpoint resolves (4 passed).
- *The other reading also holds.* Read "referenced interface" as the crossing
  a requirement's boundary reference names: that crossing's far endpoint is
  its declared entity, resolved hard by the frame rules (section 4, L1).

So the endpoint clause stands as written. SR-162 states it as the code does
(D1, D2).

## 2. SR-162's new text

Only `requirement`, `acceptance_criteria` and `rationale` move. `title`,
`sn_refs`, `boundary_refs`, `hat_refs` (TEST-ENGINEER, left deliberately:
the lens is unchanged), `priority`, `verification_method`, `status`, `phase`
and `coincident` are byte-identical. Every change is MEANING (D2).

`requirement` (one `shall`, ubiquitous form):

```text
The delivered harness shall resolve every system-requirement boundary reference and every interface tie-back against the declared external frame's crossings, and every crossing's entity and every relationship's two parties against the frame's entities — an unresolvable reference failing the strict trace naming the row — reporting requirements naming no crossing, crossings named by no requirement, declared crossings with no realizing interface row, and an interface naming no owner or no far side, each as an advisory, the frame's resolution and coverage staying vacuous for a project declaring no frame.
```

`acceptance_criteria`:

```text
A Boundary-Refs value naming an undeclared crossing joins the strict failure set naming the row, and so does an interface tie-back naming an undeclared crossing; the uncovered-requirement count, the crossings named by no requirement, and the realization gap are each one advisory line; an interface row naming no owner, or neither requestors nor consumers, is reported naming the row without failing the strict trace; entity and relationship references in the frame registry resolve; a project declaring no frame draws no resolution or coverage report.
```

`rationale`:

```text
Realizes SN-037 — every promised behavior's entry and exit locatable at a declared boundary, unresolved references mechanical findings, in the need's own words. SN-037 had no citing SR even though the machinery is already delivered (the frame registry, the boundary-reference field, the resolution and coverage rules); this row is the obligation that machinery enforces. Severity split deliberately: resolution hard, coverage advisory — the ruled warn-first sequencing while the corpus converges. An interface meets the frame through its tie-back, the crossing it realizes, so the tie-back is the interface reference resolved here; the need's clause that every interface identifies its boundary endpoints is met by its owner and its far side, and a row missing either is reported warn-first, like the interface tier's other required cells. Signal typing is no longer a need. The operator ruled it out of SN-037 — the clause that each interface says whether its signal is discrete or variable, and the clause that incompatible signal types are mechanical findings — so this row claims neither, and no cell, form or channel reading stands in for the distinction: the interface registry stopped carrying a signal cell when its row became one owner, its far side and a typed statement, and no join ever compared two seams' signal types. NAMED RESIDUAL, stated rather than quietly dropped: the need's last clause — that a reviewed change altering one side of the requirement/interface relationship carries or justifies the corresponding change on the other — is a REVIEW obligation this row does not claim to mechanize; SR-185 carries it.
```

**Each change, and why.**

| Clause | Before | After | Reason |
|---|---|---|---|
| Signal type | each interface's signal type resolved; no or out-of-vocabulary type reported; incompatible joined seams reported | gone | The operator's ruling. No code ever reported an incompatible join (LLR-187's NOT DISCHARGED). |
| Interface reference to the frame | the endpoint pair resolved "against the declared external frame" | each interface tie-back resolved against the frame's crossings, strict | This is what the code does: the tie-back is a strict frame-class finding, tested under TC-182 today. SN-037: "unresolved references ... are mechanical findings". |
| Endpoints | "an interface declaring no endpoint pair", advisory | "an interface naming no owner or no far side", advisory | The same observable under today's cell names. SN-037's endpoint clause needs it. |
| Entity and relationship resolution | in the acceptance criteria only | in the requirement too | The requirement now states what its acceptance criteria already judge. |
| Vacuity | the whole row "vacuous for a project declaring no frame" | the frame's resolution and coverage only | The endpoint advisories are frame-independent. |
| Named residual | kept | kept, plus "SR-185 carries it" | Not wrong: SR-185's rationale says it carries SN-037's final clause. |

The rationale names the ruling but not its date. A bare date in a rationale
cell is a citation frame that the strict trace reports, warn-only: measured,
`provenance_tokens("the operator's ruling of 2026-12-10", reason=True)` gives
`[('date stamp', '2026-12-10')]`. SR-162's rationale carries no such frame
today. The date belongs in the spec's Context, the Deliverable and the log
fragment. The coordinator may prefer the date in the cell (D2).

All four new cells were written into a scratch export of the base
(`D:/rt1105/candidate.py`, with option (b) of D3). The strict trace there
exits 0. The only lines that changed are the three LLR-187 no-code
advisories, now gone (`D:/rt1105/trace-cand.txt`, diffed against the base;
the scratch tree's off-git watermark line aside). No form, citation-frame,
paraphrase or no-code line was added. `check_need_form.py --strict` gives
"clean (31 need cell(s) ...)".

## 3. SR-159's carve-out (not in the spec; D3)

SR-159 (`Accepted`, under SN-023, SN-002 and SN-012) ends its acceptance
criteria with this sentence: "Carved out of that default (operator ruling
2026-08-15, second-read M1): the interface endpoint-pair cells and the
closed discrete/variable Signal vocabulary are SR-162's observables — their
resolution against the declared external frame is SN-037's need, stated
there in the need's own words — while the generic required-field and
closed-vocabulary checker those cells ride stays SR-157's; a rule landing at
those two cells belongs to those rows, not this one."

Once SR-162 is amended, that sentence says SR-162 observes a vocabulary that
no longer exists, and that endpoints are resolved against the frame. Three
options:

- **(b), recommended:** correct the one sentence to agree with SR-162 as
  amended, keeping the partition rule verbatim:

  ```text
  Carved out of that default (operator ruling 2026-08-15, second-read M1): the interface endpoint cells, the owner and the far side, are SR-162's observables — that every interface identifies its boundary endpoints is SN-037's need, stated there in the need's own words — while the generic required-field checker those cells ride stays SR-157's; a rule landing at those two cells belongs to those rows, not this one.
  ```

  Every other word of the cell is unchanged. SR-159 joins the sitting, which
  is a MEANING change on its carve-out.
- **(a):** remove only "and the closed discrete/variable Signal vocabulary",
  with "closed-vocabulary" and "two" to agree. That leaves "their resolution
  against the declared external frame", which no longer matches SR-162.
- **(c):** leave SR-159 alone and file a follow-up row. The sitting does not
  see SR-159, but until that row lands, an accepted row names a retired
  vocabulary as SR-162's.

Either (a) or (b) leaves one pre-existing tension that the ruling does not
reach. LLR-041, SR-159's own design row, states the endpoint-shape rules and
the far-side rule, while the carve-out assigns rules at those cells to
SR-162 and SR-157. This plan does not change that (section 10).

## 4. LLR-187 rewritten

`title` and `detail` move; `rationale` is unchanged (it names no code and no
signal), and so are `sr_refs`, `test_refs` ("(see TC-182)"), `status` and
`phase`.

`title`: "Frame-reference resolver and interface-cell checker" becomes:

```text
Frame-reference resolution and the requirement-boundary join
```

`detail` (no `shall`, no code name):

```text
The traceability check resolves the declared frame's references: each crossing's entity and each relationship's from and to parties against the declared entities, and each interface's to-external and from-external tie-back against the declared crossings. An unresolved reference is a finding naming the row, the cell and the reference, and it joins the strict failure set. A frame declaring crossings or relationships but no entity is itself a finding that joins the strict failure set, not a vacuous pass, because every reference in it would otherwise resolve to silence; a frame declaring nothing, and an absent frame registry, draw no finding, and no tie-back is judged while the frame declares no crossing. The requirement join reads each system requirement's boundary references: one naming an undeclared crossing is a finding naming the requirement and the crossing, and it joins the strict failure set; the count of requirements naming no crossing, the declared crossings no requirement names, and the declared crossings no interface tie-back realizes are one advisory line each, each list naming every such crossing, and none changes the exit code; with no frame registry the join reports nothing. The report carries one frame section, absent when the frame declares nothing and nothing is found: one line giving the entity, crossing and relationship counts and saying every reference resolves when the frame class holds no finding, and otherwise each finding of the class on its own line. An interface naming no owner, and one naming neither requestors nor consumers, are this row's observables, each one advisory naming the row that leaves the exit code alone; the interface tier's required-cell and far-side rules raise them and remain their own rows'.
```

**Each clause and the test that drives it.** All tests are in
`tests/test_external_frame.py` unless marked "(ifs)", which means
`tests/test_trace_interfaces.py`. "New", "tightened" and "tag" refer to
section 6. Every test named here carries `Implements: TC-182` after the
build.

| # | Clause | Driving test | Status today |
|---|---|---|---|
| L1 | crossing's entity resolved; unresolved is a finding naming row, cell, reference; strict | `test_a_crossing_naming_an_undeclared_entity_is_a_FINDING` | driven |
| L2 | relationship's **to** party resolved, strict | `test_a_relationship_naming_an_undeclared_entity_is_a_FINDING` | driven |
| L3 | relationship's **from** party resolved, strict | new B | **not driven**: new test |
| L4 | **to-external** tie-back resolved, strict | `test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING` | message driven; strict membership **overdetermined**: tightened |
| L5 | **from-external** tie-back resolved, strict | new B | **not driven**: new test |
| L6 | no entity under crossings or relationships is a strict finding | `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass` | driven |
| L7 | a frame declaring nothing, and an absent registry, draw no finding | `test_a_frame_declaring_NOTHING_stays_vacuous`; `test_the_frame_rules_are_VACUOUS_without_the_registry` | driven |
| L8 | no tie-back judged while no crossing is declared | `test_a_tieback_is_vacuous_when_no_crossing_is_declared` | driven, **untagged**: tag |
| L9 | a requirement naming an undeclared crossing is a strict finding naming both; a declared one is clean | `test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding`; `test_an_SR_naming_a_DECLARED_crossing_is_clean` | driven |
| L10 | the count of requirements naming no crossing is one advisory line, exit unchanged | `test_SR_boundary_COVERAGE_is_a_summary_advisory_and_never_an_error`; new A | driven |
| L11 | crossings no requirement names: one advisory line listing every one, exit unchanged | new A | **not driven** (the only assertion is its absence): new test, two-crossing fixture |
| L12 | crossings no tie-back realizes: one advisory line listing every one, exit unchanged | `test_the_realization_gap_is_REPORTED_and_never_gated`; new A | one crossing only; the two-crossing fixture is in A |
| L13 | the join reports nothing with no frame registry | `test_the_SR_boundary_rule_is_vacuous_without_a_frame` | driven |
| L14 | the report's frame section: absent when nothing is declared; counts and the resolves line when clean | `test_the_frame_rules_are_VACUOUS_without_the_registry`; `test_a_clean_frame_produces_no_finding` | driven |
| L15 | the report lists each frame finding on its own line, without the clean line | `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass` | clean line's absence driven; the finding's listing **not**: tightened |
| L16 | no owner: one advisory naming the row, exit unchanged | `test_a_missing_owner_is_the_required_field_rule_not_a_second_one` (ifs) | driven, **untagged**: tag |
| L17 | neither requestors nor consumers: one advisory naming the row, exit unchanged | `test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn` (ifs) | driven, **untagged**: tag |

**Clauses cut, each argued:**

- "It returns finding strings, not the older spine rules' (at_fault_id,
  finding) pairs, because no caller uses the id." This is the code's shape,
  not a contract behaviour (rule 1), and no test can tell the two shapes
  apart through the interface (rule 2).
- "At the IF entries ... the closed discrete/variable signal vocabulary are
  declared as this row's observables ..." This goes under the ruling. The
  endpoint half is restated as L16 and L17.
- "NOT DISCHARGED: incompatible signal types on joined seams ..." The parent
  no longer requires it (the ruling).
- "The cross-side requirement/interface amendment rule is also
  unimplemented." This is SR-162's named residual, and SR-185 carries it. A
  design row states what its code does, and SR-162's rationale keeps the
  residual, so nothing is dropped silently.

Unchanged meaning, new words: "These are FAILURE findings" becomes "joins the
strict failure set"; "renders their state or findings" becomes L14 and L15.

## 5. The code a signal cell still touches

The three choices: (a) removed with the clause; (b) kept, naming the live
obligation it serves; (c) comment corrected. "Shipped" means under
`project-trajectory/`, which the kit's delivery inventory ships.

| # | Where | What | Choice | Reason |
|---|---|---|---|---|
| 1 | `project-trajectory/scripts/trace.py` 1949-1960 | `_IF_RETIRED_CELLS` holds `("Signal", "signal")`, `("SignalNote", "signal_note")` | **(b)** | Reads the key only to refuse it: "a registry still carrying a retired cell" is a strict finding (LLR-041, SR-159). Removing it would let a stale `signal` cell sit unreported on an adopter's row. D6. |
| 2 | same, 1873-1876 (docstring) and 592-593 (comment) | name `Signal`/`SignalNote` among the retired cells | (b) | The same rule, described correctly. |
| 3 | same, 578-581 | "`SignalNote`, `Component` and `Notes` are optional by design." | **(c)** | Present tense, false: becomes "`Notes` is optional by design (`SignalNote` and `Component`, optional when this was written, have since left the row)." |
| 4 | same, 687-692, above `ENUM_FIELDS["IF"]` | "`Signal` is the operator's ruled discrete-vs-variable typing and is NEW" | **(c)** | The dict beside it has no `Signal`. The first sentence becomes: "`Signal`, the discrete-vs-variable typing this tier first closed, LEFT the row at OI-67 (ruled (a), 2026-08-29) and nothing took its place: `Channel` below types the medium that crosses, not that distinction, and the kit's needs no longer ask for it." The `Stability` sentences stay. |
| 5 | same, 2788-2789, above `IF_REASON_CELLS` | "The IF tier's three REASON cells ... `SignalNote` the discrete/variable call" | **(c)** | The tuple holds two: becomes "The IF tier's two REASON cells. `Notes` records why a crossing is shaped as it is; `Rationale` the argument." |
| 6 | same, 3001 (the citation-sweep docstring) | "an IF `Notes`/`SignalNote` cell" | **(c)** | It sweeps `Notes` and `Rationale`: becomes "an IF `Notes`/`Rationale` cell". |
| 7 | `project-trajectory/scripts/migrate_carrier.py` 985-994 | `IF_RETIRED = ("provider", "req_refs", "signal", "signal_note")` | **(b)** | The OI-67 shape converter drops the cells from an older adopter's registry (SR-036, LLR-531; TC-629's `test_the_if_shape_converter_folds_the_owner_and_drops_the_four_retired_cells`). |
| 8 | same, 257-261 | `Signal`/`SignalNote` left the CSV key map; a legacy CSV keys them as themselves | (b) | The legacy-carrier converter (SR-147, LLR-165; TC-159), described correctly. |
| 9 | same, 85-91 | WI-443's conversion "carrying its new columns (`Signal`, `SignalNote`, `Rationale`)" | (b), history | Dated (OI-14 part B, 2026-08-13), and the same file records the cells leaving at line 257. It claims no carrier. |
| 10 | `project-trajectory/scripts/kitlib/spine.py` 1826-1848 | "`signal` and `rationale` are NEW ..." then "`signal` and `signal_note` LEFT the row" | (b), history | Corrects itself within the block, and names the strict finding. |
| 11 | `project-trajectory/scripts/spine_carrier.py` 508-512 | the cells LEFT at OI-67; a legacy carrier keys them as themselves | (b) | The carrier's legacy read, described correctly. |
| 12 | `project-trajectory/scripts/plan_briefs.py` 139-141 | `Signal` deliberately not promoted to the planning surface | (b), history | True: the surface carries no such column. |
| 13 | `project-trajectory/PROCESS.md` 1428-1429, `INTERFACES.template.md` 61, `registries/interfaces.template.toml` 158; `docs/requirements/interfaces.toml` 143 | `Signal`/`signal` among the retired cells | (b) | Documents row 1's refusal to adopters and to the kit. |
| 14 | `project-trajectory/RESYNC_PACK.md` 1125-1126, 1830, 4454, 4560, 13071 | dated entries: `Signal` "NEW and required" (WI-443), the retired list, and at 4454 "`signal` and `signal_note` (subsumed by `channel`)" | (b), history; **4454 is D7** | Dated migration records adopters already replayed. |
| 15 | `tests/test_trace_interfaces.py` 431-437 | `test_channel_refuses_an_unknown_value_as_a_warn`: `Implements: TC-182`, and the comment "`Channel` since OI-67, which subsumed `Signal`'s discrete/variable pair" | **(a)** the TC-182 tag; **(c)** the comment; (b) the test | The channel vocabulary is not SR-162's observable. The test keeps pinning the IF channel's closed vocabulary (SR-157's generic closed-vocabulary rule), under the module's own tag (TC-244, whose evidence is the whole module, so its cell does not move). New comment: "`Channel` is a CLOSED vocabulary of what crosses (OI-67). It types the medium, not a signal: no cell says whether a signal is discrete or variable, and nothing stands in for that distinction." The sentence about `_write_ifs` stays. |
| 16 | same, 306-313 | "a `provider`/`req_refs`/`signal`/`signal_note` (derived or subsumed)" | **(c)** | "subsumed" implies a carrier: becomes "(derived, or retired with nothing in their place)". |
| 17 | `tests/test_seam_resolution.py` 10, 43-44 | `RETIRED` holds `signal`, `signal_note`; the docstring lists them | (b) | Holds the live registry to the retired-cell rule (LLR-041). |
| 18 | `tests/test_migrate_carrier.py` 134-137, 758-941 | comment; fixtures `signal = "discrete"` and others in the older shape | (b) | TC-629's converter fixtures (SR-036, LLR-531). |
| 19 | `tests/test_policy_one_home.py` 64 | fixture `signal = "a retired cell"` | (b) | TC-439's owner-fold fixture for the converter. |
| 20 | `tests/test_trace_rules.py` 288-293 | pins that the citation sweep no longer reads `SignalNote` | (b) | Pins the reason-cell set (`Notes`, `Rationale`). |
| 21 | `tests/test_trace_golden.py` 96, `tests/traj_fixtures.py` 86, `tests/test_plan_briefs.py` 224 | `signal` "left the row"; `Signal` a cell a brief must not carry | (b), history | True as written; no carrier claimed. |

Left out as unrelated: OS signals and the English word "signal", including
SR-185's rationale ("a changed signal or requirement": what crosses, not
its type) and SN-040's "internal signal trade-offs". Not changed, cited only:
the open items that introduced and then removed signal typing. OI-14 part B
holds the owner's direction of 2026-08-12, "Interfaces must be INTERFACES
only (discrete vs variable)", ruled (B1) on 2026-08-13 as a new `Signal`
column. OI-61's item 6 records 127 `variable` to 8 `discrete`. OI-67, ruled
(a) on 2026-08-29, says "`signal` is replaced by a `data` cell". Also
unchanged: `docs/log.md` (including 2026-08-13's "Ruled OUT as the frame's
typing axis: `signal`") and the other dated records (`docs/repo-lock.md`,
`docs/ratify/`, `docs/handbacks/`, `docs/ai-template-redesign-*`).

**What ships, and the RESYNC entry.** Of the changes, only `trace.py` ships
(rows 3 to 6). The tests and the kit's own registries do not. One entry,
anchored at the branch's base, in the WI-1100 entry's form:

```text
### The traceability script's comments stop describing an interface signal type [since <base>]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only comments and one docstring. An interface row has carried no `signal` or `signal_note` cell since the row became one owner, its far side and a typed statement, and the kit's own needs no longer ask whether an interface's signal is discrete or variable. Four comments still described that typing as a live cell — a closed vocabulary, a reason cell, an optional cell — and now say the cells left. Nothing carries the discrete/variable distinction: the `channel` cell types the medium that crosses, which the interface-row shape entry's "subsumed by `channel`" overstated. A registry still carrying either cell is refused as before. No command's output, help text or exit code changed.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/trace.py`.

**Project-owned files — edit:** none.
```

## 6. The test cases

**TC-182 is the only case verifying SR-162 or LLR-187.** Only its `method`
and its generated `evidence` move. `verifies`, `level` (Integration), `tier`
(Full), `automated`, `status` and `phase` are unchanged. So is `expected`,
"Satisfies the acceptance folded into LLR-187 (parent SR-162)": the method
states every condition and the step that makes it observable. TC-182 stays
`Accepted` and drifts.

`method`:

```text
Five claims, driven over a scaffolded frame rather than over the live one so the negative cases can exist. RESOLUTION IS HARD: a crossing naming an undeclared entity, a relationship naming one as its from party and as its to party, and an interface tie-back naming an undeclared crossing on its to-external side and on its from-external side are each reported naming the row, the cell and the reference, and each joins the strict failure set, a tie-back's read off the frame class's own finding line because the fixture's interface row draws findings of its own; a clean frame is silent, and the report's frame section reads out its counts. THE VACUITY GUARD IS NOT A PASS: a frame declaring crossings and relationships but NO entity is a finding in its own right that fails the strict run, listed in the report's frame section, which does not print the clean line over it. VACUITY THAT IS REAL: a frame declaring nothing draws no finding and passes the strict run; an absent frame registry draws no frame finding and the report carries no frame section; a tie-back is not judged while the frame declares no crossing; and the requirement-side rule reports nothing without a frame registry. THE REQUIREMENT JOIN, BOTH SEVERITIES: a requirement naming an undeclared crossing is a HARD finding and a declared one is clean; over a frame of two crossings that no requirement names and no tie-back realizes, the uncovered-requirement count, the crossings named by no requirement and the realization gap are each exactly one advisory line, each list naming both crossings, and the strict run exits zero. THE INTERFACE'S ENDPOINTS: an interface row naming no owner, and one naming neither requestors nor consumers, are each one advisory naming the row and the strict run exits zero — the observable is this parent's while the checkers that raise it are the interface tier's own, so the assertion is on the message and the exit code together.
```

The old fifth claim, "THE CARVED-OUT INTERFACE CELLS: a signal value
outside the closed discrete/variable vocabulary ...", leaves under the
ruling. Its successor is the endpoint claim. The Deliverable states this,
since a case does not narrate its own changes.

**The tests.** Each change was run against today's code in a scratch
scaffold (`D:/rt1105/probe_frame.py`, `D:/rt1105/probe_new_tests.py`). The
quoted lines are their output. For each new test or tightened assertion, the
builder proves it passes, then fails on the breakage named, and restores the
code. The red is quoted in the record.

1. **New A**, in `tests/test_external_frame.py` after the realization-gap
   test: `test_crossings_no_requirement_names_and_none_realizes_are_one_advisory_line_each`,
   `"""Implements: TC-182"""`. The fixture is `CLEAN_FRAME` plus a second
   crossing `B-02` (entity `EXT-001`, direction `in`), and `_srs(scaffold)`
   with no boundary reference. It asserts the strict run exits 0, and that
   exactly one line each contains `->boundary coverage` (with "1 of 1
   requirement(s)"), `named by NO requirement` (with "B-01, B-02") and
   `realized by NO interface row` (with "B-01, B-02"). Probe: exit 0;
   "boundary crossing(s) named by NO requirement: B-01, B-02 — ..." and
   "boundary crossing(s) realized by NO interface row: B-01, B-02 — ...",
   one line each. Breakage: in the requirement join, `unnamed =
   sorted(bif_ids - named)` becomes `unnamed = []`.
2. **New B**, after the tie-back test:
   `test_a_relationship_FROM_and_a_from_external_tieback_naming_undeclared_rows_are_FINDINGS`,
   tagged. The fixture is `CLEAN_FRAME` with `from = "EXT-009"`, and the
   tie-back test's interface row with `interface_from_external = "B-98"` in
   place of its to-side. It asserts exit 1 and the class-prefixed lines
   `FINDING (frame): relationship REL-001 From references unknown EXT-009`
   and `FINDING (frame): IF IF-001 InterfaceFromExternal references unknown
   crossing B-98`, both printed by the probe. Breakages: in the frame
   resolver, `for col in ("From", "To"):` becomes `for col in ("To",):`. In
   the tie-back resolver (not the requirement join, which has the same
   tuple), `for col in ("InterfaceFromExternal", "InterfaceToExternal"):`
   becomes `for col in ("InterfaceToExternal",):`.
3. **Tightened**, `test_an_IF_tieback_naming_an_undeclared_crossing_is_a_FINDING`:
   assert `FINDING (frame): IF IF-001 InterfaceToExternal references unknown
   crossing B-99` in place of the bare message. Today the exit code 1 is also
   earned by "Owner='src/demo' is not a component id", the undeclared party
   and interface coverage. Breakage, two lines: move `tieback_findings(ifs,
   bifs)` from the frame class's sum into the interface advisories. The old
   assertion passes (the message prints as a WARNING); the new one fails.
4. **Tightened**, `test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`:
   add `assert "but NO entity" in report.replace("\n", " ")`. The probe's
   report section reads "- external.toml declares 1 crossing(s) and 1
   relationship(s) but NO entity — ...". Breakage: in the report section,
   `else ["- {}".format(f) for f in findings]` becomes `else []`.
5. **Tag** `test_a_tieback_is_vacuous_when_no_crossing_is_declared` (add the
   `Implements: TC-182` line to its docstring). Breakage: in the tie-back
   resolver, `if not bif_ids:` becomes `if False:`.
6. **Tag** (ifs) `test_a_missing_owner_is_the_required_field_rule_not_a_second_one`
   and `test_the_far_side_names_the_direction_and_both_or_neither_is_a_warn`,
   each with a `"""Implements: TC-182"""` docstring as its first statement.
   Breakages: drop `"Owner",` from the IF tier's required fields; `if has_req
   == has_con:` becomes `if has_req and has_con:`.
7. **Untag and correct** (ifs) `test_channel_refuses_an_unknown_value_as_a_warn`,
   and correct the comment at 306-313 (section 5, rows 15 and 16).

Then `trace.py --root . --regen-evidence` writes TC-182's `evidence` from the
tags. It drops the channel test and appends the five new parts, sorted. The
tag rule in `check_trajectory --strict` refuses a mismatch, so the tags and
the regenerated cell land in the same commit.

**No row is minted.** Every clause is driven inside TC-182, which already
verifies both rows. The ranges in the brief (LLR 641 to 645, TC 761 to 768)
stay unused, so no `--bump-ids` is needed. No SR, SN or IF id is needed.

## 7. Rule 3 both ways

| Check | Finding |
|---|---|
| SR-162 against the amended SN-037 | Each clause of the need has its place. "Every system-requirement input and output references a declared interface": the coverage count and hard resolution of each boundary reference. "Every referenced interface identifies its boundary endpoints": the advisory for an interface naming no owner or no far side, beside the hard tie-back resolution. "Every declared component-boundary crossing has an interface row": the realization gap (SR-162 reads the clause as the frame's crossings, as it did before; unchanged). "Unresolved references and uncovered crossings are mechanical findings": resolution hard, both uncovered-crossing lists advisory. The last clause is the named residual, carried by SR-162 and SR-185. What SR-162 adds, the frame's internal references (entity, relationship parties) and the no-frame vacuity, is the need's "unresolved references" applied to the frame's own rows, plus the opt-out the kit's other frame rules share: it neither exceeds nor contradicts. Nothing of signal typing remains on either side. |
| SN-037 against SR-185 | "When a reviewed change alters one side of a requirement/interface relationship ..." is the need's last clause, as a review obligation. Its rationale's "a changed signal" means what crosses, not its type. No signal typing; it still serves the need. Its "SR-162 already owns the mechanical frame and interface resolution" stays true. TC-210 (Inspection): none. |
| SN-037 against SR-187 | A crossing's system of interest (closed pair). No typing. LLR-211, LLR-212, TC-212: none. Serves "where each promised behavior enters or leaves". |
| SN-037 against SR-188 | A need met in operation reaches an operation crossing. No typing. LLR-214, TC-214: none. |
| SN-037 against SR-194 | Each requirement declares its form (interface, assumption, cross-cutting). No typing. LLR-224, LLR-225, TC-221, TC-222: none. |
| SN-037 against SR-211 | A boundary interface is bridged or coincident. No typing. LLR-225, LLR-250, TC-222, TC-244: none. TC-244's evidence (the whole interfaces test module) does not move (section 5, row 15). |
| SN-037 against SR-212 | The assumption gate at the boundary and architecture rungs. No typing. LLR-244, TC-239, TC-466, TC-564: none. |
| SN-037 against SR-219 | A requirement's system of interest is derived from its crossings. No typing. LLR-213, TC-213: none. |
| LLR-187 against SR-162 | L1 to L5 and L9 are the requirement's "resolve ... an unresolvable reference failing the strict trace naming the row". L6 is the design of entity resolution: a frame with crossings and no entity must not read as resolved. L7, L8 and L13 are the vacuity. L10 to L12 are the three advisories. L14 and L15 are how findings and advisories are reported. L16 and L17 are the endpoint advisory, as observables raised by other rows' checkers (the pattern of the cell it replaces). Nothing exceeds or contradicts the parent. |
| TC-182 against SR-162 and LLR-187 | The five claims cover L1 to L17 and every clause of SR-162's requirement and acceptance criteria. They claim nothing beyond them. TC-182's tie-back claim, today beyond both rows, is now stated by both. |
| SR-159 (D3 (a) or (b)) against SN-023, SN-002, SN-012 and SR-162 | Only the carve-out's partition changes, and it now agrees with SR-162's endpoint observable. None of its needs asks for signal typing; its design rows and cases carry none. |

The measurement behind "none" in the table: a scan of every SR citing
SN-037 (the eight are the whole set), their design rows and their cases
finds "signal" or "discrete" only in SR-162, LLR-187 and TC-182 (and in
SR-159's acceptance criteria, section 3).

## 8. Branch, commits, checks, close-out, dry run and landing

One branch, `maint/wi-1105`, at `ce0cf371c`, built under queue-drill
hand-off §5. Each commit is made with hooks on and must pass the iterate
checks (`.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py
iterate`) plus the whole-tree tests (`tests/test_import_layers.py`,
`tests/test_module_size_ratchet.py`, `tests/test_dogfood_sync.py`), with
`-p no:cacheprovider` and a `--basetemp` under `D:/rt1105/`. Every registry,
spec, plan and record file is written LF and checked `w/lf`. Run
`trunk_step.py --root . --regen` before each commit that changes what a view
reads.

- **C0 (the coordinator's):** this plan with its answers.
- **C1, the requirement rows:** SN-037's `acceptance` (section 1); SR-162's
  three cells (section 2); SR-159's sentence (section 3, per D3); LLR-187's
  `title` and `detail` (section 4); the regenerated views. This is a records
  change, so iterate runs the lints alone. Expect the hook's drift warnings
  on the four rows and the Hat-Refs reminders on SR-162 and SR-159: read
  them, and leave Hat-Refs deliberately, since no lens moves. `trace.py
  --strict` should equal the base's output less the three LLR-187 no-code
  advisories, as the scratch run did.
- **C2, TC-182 and its tests:** section 6, items 1 to 7; TC-182's `method`;
  `trace.py --root . --regen-evidence`; the views. Iterate focuses
  `tests/test_external_frame.py` and `tests/test_trace_interfaces.py`.
  Expect 22 and 49 passed, against 20 and 49 at the base.
- **C3, the comments and the RESYNC entry:** `trace.py` rows 3 to 6 (comments
  and one docstring, no executable line) and the entry. Run iterate, which
  narrows the hub module to the definitions touched, plus the 34 modules
  `trace.py --root . --tests-for project-trajectory/scripts/trace.py` lists,
  in the background at `-n 6`, and `tests/test_resync_pack.py`,
  `tests/test_check_resync.py` and `tests/test_complexity_ratchet.py`.
  `scripts/check_resync.py` should read "OK, 1 shipped path(s) changed;
  entry anchored at <base>". The other modules grep finds naming
  `trace.py`, 86 in all, are left to the landing run, since a comment cannot
  change behaviour (D8).
- **The dry run, before the close-out** (hand-off §9). In a throwaway clone
  `D:/rt1105/dry` (`git clone --no-checkout` of the worktree's repository,
  checked out at C3), with the worktree's venv Python:
  (i) the sitting's act: `intake.py snapshot --reaccepts
  SR-162,SR-159,LLR-187,TC-182`, then `trace.py --root . --strict`, which must
  exit 0;
  (ii) then the operator's signature: `intake.py snapshot --reaccepts
  SN-037` and the strict trace again.
  Check that the record copy equals the live registries row for row, with
  only those rows moved. WI-1101's act re-accepted SR-154, LLR-044 and TC-046
  while SN-026 waited for its signature, so (i) has precedent. Fix any
  finding before the close-out.
- **C4, the close-out,** as WI-1147's was. The spec's `## Deliverable`, item
  by item against Done-when, includes: the operator's ruling with its date;
  section 7's table; section 5's dispositions; the dropped TC-182 claim and
  the cut LLR-187 clauses, each with its successor or reason; and the acts
  owed (section 9). The build record goes at `docs/plans/WI-1105/record.md`
  (every figure quoted, with its command and tree). Move the spec to
  `docs/archive/work/complete/`; add the log fragment
  `docs/log.d/WI-1105-*.md`; regenerate the views. Then the coordinator's
  review (Sol on the code and tests; the prose route on the row text).
- **Landing** (hand-off §7). On a clean trunk: `git merge --no-ff --no-commit
  maint/wi-1105`. Read the merge's own output before chaining anything. Keep
  both sides of a RESYNC conflict (WI-1149 may land first), and take trunk's
  copy of any generated view. Then `trunk_step.py --root . --regen`, `git add
  -A`, and scan the staged blobs for conflict markers and the
  expected-failure marker. Run the hook's own steps on the staged merge
  (`check.py --run-steps <the hook's list>`). Then
  `landing_checks.py --work-item WI-1105 --tip maint/wi-1105` in the
  background (the unfiltered suite, 26 to 35 minutes, under `env -u
  PYTEST_DEBUG_TEMPROOT`), then `--verify`, and commit `Merge maint/wi-1105:
  <what it delivers> (WI-1105)` with the `Landing-Checks:` line. Then
  `regen: the generated views over the WI-1105 merge`. `check_resync` is
  judged on the branch, not at the merge. No interface cell or contract body
  moves, so the contract hand-over does not apply.

## 9. The sitting

One **amendment-only** sitting: every row is `Accepted` and amended, none
is `Drafted`. It uses the single-kind amendment brief: row lines and one
`OUTCOME:` line, no `SITTING:` line, and bracketed tags (`[ACCEPT]` form, as
the preface says). It judges five rows:

| Row | Cells moved | Expected outcome |
|---|---|---|
| SN-037 | `acceptance` | MEANING. The need tier is held, so the verdict stops there and **SN-037 waits for the operator's signature** (the SN-026 precedent: twenty-first sitting, WI-1101; signed and re-accepted `55fd66247`). |
| SR-162 | `requirement`, `acceptance_criteria`, `rationale` | MEANING, blessable |
| SR-159 (per D3) | `acceptance_criteria` (one sentence) | MEANING, blessable |
| LLR-187 | `title`, `detail` | MEANING, blessable |
| TC-182 | `method`, `evidence` | MEANING, blessable |

The preface states the operator's ruling of 2026-12-10, quoted from the
spec's Context. Until WI-1149 lands, append each amended row's chain after
the brief as accepted context, not under judgement (the forty-fourth
sitting's practice, scratch `sit/mkchain.py`):

- SR-162 → SN-037;
- SR-159 → SN-023, SN-002, SN-012;
- LLR-187 → SR-162 → SN-037;
- TC-182 → SR-162, LLR-187;
- and for SN-037, its seven other system requirements (SR-185, SR-187,
  SR-188, SR-194, SR-211, SR-212, SR-219), so that rule 3 can be judged
  downward from the need (D9).

**Size.** Five tokens. The moved cells come to about 19,000 characters
before and after. The six-token amendment sitting WI-1098 ran 39,021
characters without a chain; the three-token WI-1093 ran 74,918. With the
chain appendix (nine SRs and four needs, measured at about 19,600
characters of cells), expect **about 50,000 to 75,000 characters**. Dry-compose under a closed
sitting's id first (hand-off §9), and gate the act on `trace.py --strict`.
The dry run in section 8 has already flipped these rows once.

## 10. Observations left alone (not this row's)

- SR-162 declares no `form` (SR-194's advisory, in the strict trace today).
  Declaring one reopens acceptance and is outside the ruling.
- LLR-041 (under SR-159) states the endpoint-shape and far-side rules, while
  SR-159's carve-out assigns rules at the endpoint cells to SR-162 and SR-157.
  This tension predates the ruling and remains under D3 (a) and (b).
- No test puts a `signal` cell in front of the retired-cell finding. Its test
  plants `contract` and `req_refs`; `signal` is pinned only on the live
  registry. That belongs to LLR-041 and TC-044.
- LLR-041's far-side advisory clause has no case naming its test. After C2,
  TC-182 names it as SR-162's observable; TC-044 still does not.

## 11. Decisions for the coordinator to confirm

- **D1 (SN-037).** Confirm the new acceptance (section 1): the two
  signal-typing clauses removed and every other word kept. The endpoint clause
  stands, since the owner and the far side carry it as `trace.py --strict`
  checks them (evidence in section 1). No rewrite of it, and no decision owed
  on it.
- **D2 (SR-162).** Confirm the three cells (section 2) as MEANING changes:
  - the signal clauses leave;
  - "endpoint pair resolved against the frame" becomes the interface tie-back
    resolved against the frame's crossings (strict), plus "an interface naming
    no owner or no far side" (advisory);
  - entity and relationship resolution is stated in the requirement too;
  - the vacuity is scoped to the frame's resolution and coverage;
  - the named residual is kept, with "SR-185 carries it".

  Confirm the rationale names the ruling **without its date** (recommended:
  a dated citation draws a warn-only citation-frame advisory, measured), or
  rule that the date goes in the cell.
- **D3 (SR-159, outside the spec's scope).** Choose:
  - **(b), recommended:** correct the carve-out sentence (section 3), so SR-159
    joins the sitting;
  - (a): remove only the signal vocabulary;
  - (c): leave SR-159 and file a follow-up row.
- **D4 (LLR-187).** Confirm the title and detail (section 4); the four cuts,
  each argued; the rationale unchanged; and the endpoint presence kept as
  this row's observable, raised by other rows' checkers, rather than dropped
  from the design tier.
- **D5 (TC-182 and its tests).** Confirm:
  - the method (section 6), with `expected` unchanged;
  - two new tests (A, B), two tightened assertions, three tags added, and the
    channel test untagged but not re-tagged to another case (re-tagging would
    amend that case too);
  - the evidence regenerated by the generator;
  - no row minted, the ranges unused.
- **D6 (code that reads a signal cell).** Confirm keeping the retired-cell
  refusal's `signal`/`signal_note` entries in `trace.py`, and the older-shape
  converter's `IF_RETIRED` in `migrate_carrier.py` (section 5, rows 1 and 7),
  against S3's literal "removed together with the clause". They refuse or
  convert the cell, they carry nothing, and removing them would weaken
  LLR-041 and LLR-531. Confirm the four `trace.py` comment corrections, the
  two test-comment corrections, dated history left as written, and the one
  RESYNC entry (`scripts/trace.py`, comments only).
- **D7 (the OI-67 RESYNC entry's "subsumed by `channel`").** Recommended:
  leave the dated entry as adopters replayed it, and correct it in the new
  entry (section 5's text). Alternative: edit line 4454 in place.
- **D8 (commits and test scope).** Confirm C1 to C4 in that order. For C3's
  comment-only `trace.py` change, confirm the narrowed iterate selection plus
  the 34 `--tests-for` modules, leaving the other grep-found importers to
  the landing's unfiltered run.
- **D9 (the sitting).** Confirm one amendment-only sitting over SN-037,
  SR-162, SR-159 (per D3), LLR-187 and TC-182. Confirm the appended chains,
  plus SN-037's seven other SRs as accepted context, about 50,000 to 75,000
  characters. SN-037's MEANING stops at the verdict for the operator's
  signature.
- **D10 (section 10).** Confirm that this row files no follow-up for the four
  observations, or name the ones to file.

## The coordinator's answers (2026-12-10, the twentieth session)

Read against the code at `ce0cf371c`. The plan is approved with every
decision as recommended. The builder builds sections 1 to 9 as written.

- **D1. Confirmed.** SN-037's new acceptance, section 1, with the endpoint
  clause unchanged. The operator's ruling covers signal typing only, and
  the owner and far side carry the endpoint clause (section 1's evidence).
- **D2. Confirmed,** the three cells as section 2 writes them, each a
  MEANING change. The rationale names the ruling without its date. The
  date goes in the spec's Context (already there), the Deliverable and the
  log fragment.
- **D3. (b).** Correct SR-159's carve-out sentence as section 3 writes it,
  and SR-159 joins the sitting. Once SR-162 is amended, an accepted row
  naming the retired vocabulary as SR-162's observable contradicts it, so
  the correction follows from the ruling and adds no scope. The spec's
  `sr_refs` gains SR-159 in C1, and the Deliverable says why.
- **D4. Confirmed.** LLR-187's title and detail, the four cuts as argued,
  and the endpoint presence kept as this row's observable.
- **D5. Confirmed.** TC-182's method, `expected` unchanged, new tests A and
  B, two tightened assertions, three tags, and the channel test untagged.
  The evidence is regenerated by the generator. No id is minted, so the
  ranges go unused.
- **D6. Confirmed: keep the retired-cell refusal and the older-shape
  converter.** S3's "removed together with the clause" is the
  coordinator's wording of the ruling. It meant code that reads the cell as
  typing, and the plan shows none does. A refusal of a stray `signal` cell,
  and a converter dropping it from an older registry, carry nothing: they
  are what "no carrier" looks like. The Deliverable records this reading.
  The four `trace.py` comment corrections, the two test-comment corrections
  and the one RESYNC entry are confirmed, and dated history stays as
  written.
- **D7. Confirmed.** Leave the dated OI-67 entry as adopters replayed it,
  and correct "subsumed by `channel`" in the new entry.
- **D8. Confirmed,** C1 to C4 in order, with C3's narrowed test scope. The
  landing's unfiltered run covers the remaining importers.
- **D9. Confirmed.** One amendment-only sitting over SN-037, SR-162,
  SR-159, LLR-187 and TC-182. The preface quotes the ruling. WI-1149 will
  not have landed, so the chains are appended, with SN-037's seven other
  SRs, as section 9 lists. SN-037 stops at its MEANING verdict for the
  operator's signature, and the act re-accepts the blessed rows, as at
  WI-1101.
- **D10. Confirmed.** No follow-up is filed. The Deliverable lists section
  10's four observations under "noted, not fixed".
