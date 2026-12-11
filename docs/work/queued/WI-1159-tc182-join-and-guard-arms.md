+++
id = "WI-1159"
title = "TC-182 states what the requirement join's finding names and drives each arm of the frame's no-entity guard"
workstream = "requirements"
sr_refs = ["SR-162"]
needs = ["WI-1158"]
specref = "docs/reviews/wi-1158-adjudicate-47th-sitting/001-ADJUDICATE-9b95c87.md"
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-11 by the queue drill's coordinator at the close
of the forty-seventh sitting (WI-1158). That sitting ran on an independent
Claude Opus session, with the three rows under judgement shown whole and
SR-159's chain beside the brief. It blessed SR-159 and LLR-187
(re-accepted `7b94d78b0`) and left TC-182's amendment MEANING, not
blessed, naming two gaps. The specref's Dispositions are this row's
source. SR-159, SR-162 and LLR-187 need no change: they are blessed or
unchanged. The sitting found TC-182's unmoved cells (Evidence, Expected,
Verifies) in agreement with its new Method.

**D1. What the requirement join's finding names.** TC-182's Method
asserts the HARD finding for a requirement naming an undeclared crossing
only as strict. It never states that the finding names the requirement
and the crossing, which LLR-187 requires ("a finding naming the
requirement and the crossing") and SR-162's acceptance requires ("naming
the row"). Every other finding in the Method is asserted with what it
names, and TC-182 is SR-162's only test case. What the tests hold today
(the coordinator's reading, to be confirmed by the builder):
`test_an_SR_naming_an_undeclared_crossing_is_a_HARD_finding` already
asserts the line `SR SR-001 Boundary-Refs references unknown crossing
B-99`, and `test_a_frame_declaring_entities_and_no_crossing_judges_every_reference`
asserts the same line under the frame class's `FINDING (frame):` prefix.
Both name the requirement and the crossing, and both are in TC-182's
Evidence. So D1 is the Method's text: it states that the finding names
the requirement and the crossing. The entities-only frame's
requirement-boundary finding may share the assertion (the verdict's
words).

**D2. Each arm of the no-entity guard.** LLR-187 raises the guard for a
frame declaring crossings or relationships with no entity. The Method
drives only a frame declaring both, so a guard that fired only when both
were present would pass it. The code fires on either: the frame check in
`project-trajectory/scripts/trace.py` tests `if bifs or rels` when the
entity set is empty. The one test,
`test_crossings_with_NO_entity_declared_is_a_FINDING_not_a_vacuous_pass`,
drives a frame of one crossing and one relationship. The Method adds a
frame declaring crossings and no entity, and one declaring relationships
and no entity, beside the existing frame declaring both. Each is a strict
finding of its own, listed in the report's frame section, which does not
print the clean line over it. The tests drive both new frames, and the
Evidence lists them.

Each new or changed assertion drives behaviour the code has, and is proved
by a one-line breakage: `if bifs or rels` changed to `if bifs and rels`
fails both new arms, and to `if bifs` or `if rels` fails one each. Read the
code and the tests (`tests/test_external_frame.py`) and state any fact
here found false before building on it. Nothing else in TC-182 moves.
If the builder finds that LLR-187's "crossings or relationships" is the
wrong wording for the guard, that is an amendment to LLR-187 through its
own sitting, not a narrowing of this test case (the verdict's words); stop
and report it.

## Scope answers

- **S1.** One deliverable: TC-182's amendment closed (SR-162), presented
  to one amendment sitting with TC-182 shown whole and SR-162's chain
  beside it.
- **S2.** No authority moves.
- **S3.** One test case's text and its tests; no code. Bounded to
  supported workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`, S4's cheap-test case: the row restates one
  test case's text over behaviour the code already has (the requirement
  join's finding naming its row and crossing; the guard firing on either
  arm), and adds at most two fixture frames and their assertions. It adds
  no code path, and each changed assertion is specified whole by one test
  and its one-line breakage.
- **S5.** No new component, interface or row; no row but TC-182 changes.
- **S6.** Needs WI-1158 (the verdict).

Critiqued 2026-12-11 (Sol and Hydrogen high both APPROVE, no findings;
`docs/reviews/2026-12-11-scope-critiques/WI-1159.md`).

## Done-when

- [ ] D1: TC-182's Method states that the requirement join's HARD finding
      names the requirement and the crossing; the assertion that holds it
      is named, and proved by a one-line breakage, quoted.
- [ ] D2: TC-182's Method drives the guard over a frame declaring
      crossings and no entity, and over one declaring relationships and no
      entity, beside the frame declaring both. Each is a strict finding
      listed in the report's frame section without the clean line. The
      tests assert it, and each arm is proved by a one-line breakage,
      quoted.
- [ ] TC-182's Evidence lists the passing test that holds each new
      assertion. Under the three row rules, each phrase is SR-162's or
      LLR-187's own; the evidence regenerated; a dry run before the
      close-out (HANDOFF §9): TC-182 re-accepted with the act's copy in a
      throwaway clone, `trace.py --strict` clean, quoted; the Deliverable
      lists TC-182 owed to one amendment sitting; `trace.py --strict` and
      `check_trajectory.py --strict` pass.
