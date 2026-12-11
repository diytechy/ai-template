+++
id = "WI-1151"
title = "The frame checks judge every reference once a frame declares anything; SR-159's carve-out keeps LLR-041's rules"
workstream = "requirements"
sr_refs = ["SR-162", "SR-159"]
needs = ["WI-1150"]
specref = "docs/reviews/wi-1150-adjudicate-46th-sitting/001-ADJUDICATE-0268e06.md"
buildtier = "medium"
safety_class = "spine"
priority = 7
planmode = "none"
+++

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

- [ ] Each of S3's four frame states is driven by a test. A project
      declaring no frame draws no frame finding, join finding, advisory or
      section. A frame declaring any row has every interface tie-back and
      requirement boundary reference judged, and its section never prints
      the clean line over an unjudged or failing reference. Each is proved
      by a one-line breakage, quoted.
- [ ] LLR-187 states the one condition. SR-159's carve-out is reworded as
      point 2 says, its other words byte-exact. TC-182's method follows
      point 3. All under the three row rules, with the evidence
      regenerated.
- [ ] The RESYNC entry states the adopter effect. This tree's strict trace
      is unchanged, quoted. `trace.py --strict` and `check_trajectory.py
      --strict` pass.
- [ ] A dry run before the close-out (HANDOFF §9): SR-159, LLR-187 and
      TC-182 re-accepted with the act's copy in a throwaway clone, then
      `trace.py --strict`, quoted. The Deliverable lists the three rows owed
      to one amendment sitting, with SR-159's chain and SR-162 appended.
