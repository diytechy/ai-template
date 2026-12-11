+++
id = "WI-1151"
title = "The frame checks judge every reference once a frame declares anything; SR-159's carve-out keeps LLR-041's rules"
workstream = "requirements"
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1150"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 7
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1151`, at `0d404e86a`, by one
builder from the coordinator's brief, with the commit hooks on
(`planmode = "none"`: no plan). No id was minted, no status moved, no
snapshot was taken in the worktree, and there is no decisions record. The
[build record](../../../plans/WI-1151/record.md) holds each changed cell's
before and after text, the cell-by-cell identity check, the red-first and
breakage proofs, the strict trace diff, the dry run and every run's command
and tree (its section 10). No fact the Context states was found false in
the code (record, section 2).

- `9cd13e291` (C1): the gate change, its tests, TC-182's regenerated
  evidence, the module-size re-stamp, the RESYNC entry, the views.
- `5ae9f25f5` (C2): LLR-187's detail, SR-159's acceptance criteria, TC-182's
  method, the views.
- The commit after it (C3): this close-out.

**Done-when 1: the gate and the four frame states.** The tie-back resolver
and the requirement join each judged only while the frame declared a
crossing. Both now read one condition, computed once by the traceability
check: whether the frame declares any entity, crossing or relationship
(record, section 3). The frame resolver's own guard and the report section
are untouched. So the section's clean line now prints only when every
reference was judged and none failed: read in the code, and shown by test
(a) for each reference alone. The four states (`tests/test_external_frame.py`,
each tagged `Implements: TC-182`):

- (a) entities and no crossing:
  `test_a_frame_declaring_entities_and_no_crossing_judges_every_reference`,
  new. A requirement naming `B-99` alone gives `FINDING (frame): SR SR-001
  Boundary-Refs references unknown crossing B-99` and exit 1; a tie-back
  naming it alone gives `FINDING (frame): IF IF-001 InterfaceToExternal
  references unknown crossing B-99`; the frame section prints without its
  clean line each time.
- (b) a registry declaring no row:
  `test_a_frame_registry_declaring_no_row_draws_nothing_from_the_frame`,
  new. One requirement naming `B-99` and one naming none: no frame finding,
  no requirement-join finding, no advisory line, no frame section, strict
  exit 0; then a tie-back naming `B-99`: no frame finding and no section.
- (c) an absent registry:
  `test_an_absent_frame_registry_draws_nothing_from_the_frame`, new, the
  same. The existing absent- and empty-registry tests each held part of it
  and stay; none ran a requirement naming no crossing or a tie-back.
- (d) a registry declaring crossings: today's tests, named in the record's
  section 5, unchanged.

The retired test, `test_a_tieback_is_vacuous_when_no_crossing_is_declared`,
asserted the exemption the parent does not grant; (a) runs its fixture and
asserts the opposite. Red first: on the code before the change, `1 failed,
2 passed in 16.35s`, the failure (a), each of its new assertions red one by
one in the probe; (b) and (c) passed there, being today's behaviour, so
they are proved by breakage alone. Green: `3 passed in 16.93s`. Six
one-line breakages of the new gate, each restored byte for byte: the call
site's condition back to the crossings, the tie-back's gate back to the
crossings, and the join's gate back to the crossings each turn (a) red
(`1 failed, 2 passed`); the call site always armed, the tie-back's gate
never standing down, and the join's gate never standing down each turn (b)
and (c) red (`2 failed, 1 passed`). Every assertion fails under at least one
of them, save the precondition that the section printed.
<!-- fig: derived="runs X0, X1 and K1 to K6 in the build record's run table (docs/plans/WI-1151/record.md, section 10): py -I -X utf8 D:/rt1151/build/breakage.py on C1's test file and trace.py" -->

**Done-when 2: the rows, each against the verdict's finding.** Every other
cell of every registry is identical (record, section 5); the three row
rules are checked in the record's section 9.

- LLR-187 `detail`. The verdict: its vacuity contradicted SR-162, keyed
  three ways where the parent states one condition. Its three vacuity
  clauses are gone ("a frame declaring nothing, and an absent frame
  registry, draw no finding, and no tie-back is judged while the frame
  declares no crossing"; "with no frame registry the join reports
  nothing"), and one sentence states SR-162's condition: "A project
  declaring no frame, meaning no frame registry or one declaring no entity,
  crossing or relationship, draws no finding and no advisory line from the frame's
  resolution, its tie-backs or the requirement join; once the frame declares
  any entity, crossing or relationship, every tie-back and every
  requirement boundary reference is judged." Every other clause keeps its
  words.
- **The coordinator's correction, after the build and before the
  review.** The builder's sentence said a project declaring no frame
  draws "no frame finding, no requirement-join finding, no advisory line
  and no frame section". The frame class also gathers other rows' rules
  (the stakeholder list, SR-189; the need sources, SR-190), so a project
  with no frame can still show a frame section when one of those fires.
  The sentence now claims only what these rules draw; the row's own report
  clause ("absent when the frame declares nothing and nothing is found")
  already states the section's condition. The tests are unchanged.
- SR-159 `acceptance_criteria`. The verdict: the re-pointed carve-out
  disowned the endpoint-form and far-side rules its own design row,
  LLR-041, carries. The carve-out sentence now reads: "Carved out of that
  default (operator ruling 2026-08-15, second-read M1), at the interface
  endpoint cells, the owner and the far side: that an interface names an
  owner and a far side is SR-162's observable — that every interface
  identifies its boundary endpoints is SN-037's need, stated there in the
  need's own words — and the owner's presence rides the generic
  required-field checker, which stays SR-157's, while the endpoint-form
  rule and the rule against naming both or neither far side are this row's
  interface-tier rules, held by LLR-041; a new connectivity rule landing at
  those two cells belongs to SR-162 or SR-157, not this one." The text
  before it is byte-identical. LLR-041, SR-157 and LLR-003 were read first
  and none contradicts it. "Each endpoint's form", the spec's phrase,
  became "the endpoint-form rule" (the brief's): the first wording raised
  one warn-only absolute-term advisory and moved the strict trace.
- TC-182 `method`. The verdict: it asserted the tie-back exemption and
  never ran the join over a registry declaring nothing. Its VACUITY THAT IS
  REAL claim now follows point 3: "only a project declaring no frame is
  vacuous", then states (a), (b) and (c) as above. The one claim the gate
  change made false, "a tie-back is not judged while the frame declares no
  crossing", leaves with it; every other claim keeps its words. `expected`
  is unchanged and carries no signal claim; the evidence is regenerated
  from the tags (`trace: evidence regenerated for TC-182`: the retired test
  leaves, the three new tests join, 17 parts to 19).

**Done-when 3: the RESYNC entry, the strict trace and the checks.** The
entry, at the end of `RESYNC_PACK.md` section 4, "The traceability check
judges every interface tie-back and requirement boundary reference once the
frame declares any row [since 0d404e86a]", states the adopter effect: a
frame declaring entities or relationships and no crossing now draws a
strict frame finding for each tie-back or boundary reference naming a
crossing, and the coverage advisories; what to do is nothing beyond
overwriting `scripts/trace.py`, unless the adopter's frame is in that
state, when each new finding is a dangling reference to fix or a crossing
to declare. This tree's frame declares crossings: `trace.py --root .
--strict` is byte-identical to the base's on C1, C2 and this close-out
(exit 0, `orphans=0 integrity=0 ... interface-findings=0`), and
`check_trajectory.py --root . --strict` is clean (`check_trajectory: clean
(1148 work item(s), 1028 done (90%), 37 cancelled, graph acyclic).` on C1
and C2).
<!-- fig: derived="runs B0, S1, S2, S3, R1 and R2 in the build record's run table (docs/plans/WI-1151/record.md, section 10)" -->

**Done-when 4: the dry run and the rows owed.** In a throwaway clone at C2
(`5ae9f25f5`): `intake.py snapshot --reaccepts SR-159,LLR-187,TC-182`
(`RE-ACCEPTED: LLR-187, SR-159, TC-182`), then `trace.py --root .
--strict`: exit 0, its output byte-identical to C2's. The record copy then
equals the live registries for those three rows, byte for byte in each of
their three registries, and only they moved in it; SN-037 alone still
differs, waiting for the operator's signature outside this item (record,
section 9). No finding, so nothing changed after it.
<!-- fig: derived="run D1 in the build record's run table (docs/plans/WI-1151/record.md, section 10)" -->

The rows owed, as amendments to one amendment-only sitting (each
`Accepted`, amended, its status unmoved):

| Row | Cells moved | Answers |
|---|---|---|
| SR-159 | `acceptance_criteria` (the carve-out sentence) | the verdict's SR-159 disposition |
| LLR-187 | `detail` | the verdict's LLR-187 disposition |
| TC-182 | `method`, `evidence` | the verdict's TC-182 disposition |

Appended as accepted context, not under judgement: SR-159's chain (its
needs SN-023, SN-002 and SN-012; LLR-041, the design row its sentence now
names, and SR-157, the row it names for the checker), so that SR-159 and
LLR-187 are read naming the far-side rule the same way; LLR-187 → SR-162 →
SN-037; TC-182 → SR-162, LLR-187; and SR-162 itself, unchanged since its
re-acceptance at `04f9b116f`.

**Review.** Round 1, over `0d404e86a..c8f53d868`: Sol (the whole diff)
found one MINOR, and Hydrogen high (the prose and registry text) found
two, all three on prose:
- **Both reviewers:** the RESYNC entry's no-frame sentence over-claimed,
  as LLR-187's had before the coordinator's correction.
- **Hydrogen high:** the log fragment's deviation clause stated an
  advisory's presence where the tests assert its absence.

All three were adopted, in `03e9d4e80` and `beab40cf1`. Round 2, narrow,
over `c8f53d868..beab40cf1`: Sol and Hydrogen high each approved with no
findings. Nothing changed after the review but this record.

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator at the close
of the forty-sixth sitting (WI-1150, an independent Claude Opus session).
It judged WI-1105's five rows:
- SN-037: MEANING+BLESS, held for the operator's signature.
- SR-162: MEANING+BLESS, re-accepted `04f9b116f`.
- SR-159, LLR-187 and TC-182: MEANING, not blessed.

The specref's Dispositions are this row's source. SR-162 does not change.

**1. One vacuity condition, and the code comes to the parent.** SR-162,
as blessed, states one condition: "the frame's resolution and coverage
staying vacuous for a project declaring no frame". The traceability
script at `04f9b116f` behaves differently:
- The tie-back resolver and the requirement join each stand down while
  the frame declares no crossing. The frame's own resolver judges
  whatever references the frame declares.
- The report's frame section prints its clean line ("every crossing
  Entity, relationship From/To and IF tie-back resolves") whenever the
  frame declares any row and the frame class raised no finding.

So a frame declaring entities and no crossing lets an interface tie-back,
or a requirement boundary reference, name an undeclared crossing
unjudged, while its section reports every tie-back resolved. That is a
false pass.

**The coordinator's choice: the code comes to SR-162.** The settled
behaviour:
- A project declaring no frame draws no frame finding, no requirement-join
  finding, no advisory line, and no frame section. "Declaring no frame"
  means no frame registry, or one declaring no entity, crossing or
  relationship. This is today's behaviour for both.
- Once the frame declares any row, every interface tie-back and every
  requirement boundary reference is judged against the declared crossings,
  and the three coverage advisories are reported.

The alternative was to amend SR-162 to state a wait-for-the-first-crossing
exemption and sit it again. It was considered and not taken: it keeps a
check that skips references while its section reports them resolved, and
it costs SR-162 a second sitting.

**The adopter effect.** A project whose frame declares entities or
relationships but no crossing now gets a strict finding for each tie-back
or boundary reference naming a crossing (each one a dangling reference),
plus the coverage advisories. The RESYNC entry says so. This repository's
frame declares crossings, so its strict trace is unchanged: the
Deliverable shows it.

**LLR-187's detail** states the one condition, replacing its three, and
nothing else in it moves.

**2. SR-159's carve-out keeps what its chain carries.** WI-1105's corrected
sentence assigns every rule at the owner and far-side cells to SR-162 or
SR-157. Yet SR-159's own design row, LLR-041, holds each endpoint's form
and the rule against naming both or neither far side. Reword the
carve-out, keeping the 2026-08-15 ruling's split between observable and
checker:
- that an interface names an owner and a far side is SR-162's observable;
- the owner's presence rides SR-157's generic required-field checker;
- each endpoint's form, and the rule against naming both or neither far
  side, are SR-159's interface-tier rules, held by LLR-041;
- a new connectivity rule landing at those cells belongs to SR-162 or
  SR-157.

Every other word of the cell is unchanged. SR-159 and LLR-187 then name
the far-side rule the same way, as LLR-041's (LLR-187 already calls it
"the interface tier's ... far-side rules ... their own rows'"). The builder
checks the new sentence against LLR-041's and SR-157's accepted text and
stops if either contradicts it.

**3. TC-182's method** aligns its vacuity claim with point 1:
- a frame declaring entities and no crossing, with an interface tie-back
  and a requirement boundary reference each naming an undeclared crossing:
  each is a strict finding, and the frame section does not print its clean
  line;
- a frame registry declaring nothing, with one requirement naming a
  crossing and one naming none: no frame finding, no requirement-join
  finding, no advisory line, no frame section;
- an absent frame registry: the same.

The coordinator checked TC-182's Expected ("Satisfies the acceptance
folded into LLR-187 (parent SR-162)") and its Evidence (test node ids):
neither carries a signal claim. The Evidence is regenerated from the tags.

Each new or changed assertion is proved by a one-line breakage, quoted.
Read the code and the tests (`tests/test_external_frame.py`) and state any
fact found false here before building on it.

## Scope answers

- **S1.** One deliverable: the frame checks' one vacuity condition (code
  and tests), with SR-159, LLR-187 and TC-182 answered and presented to one
  amendment sitting. SR-162 does not change.
- **S2.** No authority moves.
- **S3.** The frame states are a closed set: an absent registry; a
  registry declaring no row; a registry declaring entities or relationships
  and no crossing; a registry declaring crossings. The default: any
  declared row arms every frame rule. Bounded to supported workflows and
  kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`: each change is named above, and a cheap
  test over S3's four states fully specifies the gate. One script and its
  tests change.
- **S5.** No new state, boundary or interface. The two functions whose
  gate moves are called only inside the traceability script, and no
  interface row names them. The traceability script's output now depends
  on whether the frame declares any row, where it depended on whether it
  declares a crossing. The design row re-cut is LLR-187; the case is
  TC-182.
- **S6.** Needs WI-1150 (the verdict).

Critiqued 2026-12-10 (Sol and Hydrogen high both APPROVE, no findings;
`docs/reviews/2026-12-10-scope-critiques/WI-1151.md`).

## Done-when

- [x] Each of S3's four frame states is driven by a test. A project
      declaring no frame draws no frame finding, join finding, advisory or
      section. A frame declaring any row has every interface tie-back and
      requirement boundary reference judged, and its section never prints
      the clean line over an unjudged or failing reference. Each is proved
      by a one-line breakage, quoted.
- [x] LLR-187 states the one condition. SR-159's carve-out is reworded as
      point 2 says, its other words byte-exact. TC-182's method follows
      point 3. All under the three row rules, with the evidence
      regenerated.
- [x] The RESYNC entry states the adopter effect. This tree's strict trace
      is unchanged, quoted. `trace.py --strict` and `check_trajectory.py
      --strict` pass.
- [x] A dry run before the close-out (HANDOFF §9): SR-159, LLR-187 and
      TC-182 re-accepted with the act's copy in a throwaway clone, then
      `trace.py --strict`, quoted. The Deliverable lists the three rows owed
      to one amendment sitting, with SR-159's chain and SR-162 appended.
