+++
id = "WI-1114"
title = "SR-139's acceptance criteria state that the top dial holds the terminal rung, as the code deliberately does"
workstream = "requirements"
sr_refs = ["SR-139"]
needs = ["WI-1104"]
specref = "tests/test_acceptance_level.py"
buildtier = "quick"
safety_class = "spine"
priority = 3
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-06 by the queue drill's coordinator from WI-1104's
review (round 1, Sol: TC-151's "every dial holds exactly the rungs at or
below it" against its parent SR-139), and the build record's section 10.5 (`docs/plans/WI-1104/record.md`, on trunk once WI-1104 merges).

**The conflict.** SR-139's acceptance criteria say "Level N holds exactly
the tiers the shipped template documents (cumulative, strictly-less-than the
stage); the terminal stage rung is held by no level, the end-of-run hold
being its own dial". The code does otherwise, on purpose: a dial naming the
top rung (`DevStg-Release`) is legal, reads back as itself, and holds the
two top rungs. The shipped template's default is that dial
(`project-trajectory/process.toml.template`, documented as every tier
operator-held, the most conservative setting). The test that pins it
(`tests/test_acceptance_level.py`,
`test_the_top_two_rungs_are_held_by_the_TOP_OF_THE_RETIRED_DIAL_ALONE`)
records why: "the hole the strictly-less-than fix opened ... With the top
rung reading as not-held, the SHIPPED DEFAULT ... let the loop dispatch and
self-accept the final stage." Four further tests assert the same
(`test_every_legal_dial_reads_back_as_ITSELF`,
`test_each_dial_rung_holds_exactly_the_rungs_AT_OR_BELOW_it`,
`test_each_RETIRED_level_holds_exactly_what_DIAL_HOLDS_held` (its level 4 is
the top dial) and `test_the_shipped_default_holds_a_stage_advance`), five in
all, found by WI-1104's builder.

So SR-139's two clauses describe the comparison before that fix; the code
is the later, safer behaviour, and SR-139's own rule ("every unreadable or
out-of-range input resolving toward MORE operator involvement") points the
same way. WI-1104 left TC-151 silent on the top dial rather than state
either side (its record, section 10.5).

## Scope answers

- **S1.** One deliverable: SR-139's acceptance criteria amended to the
  code's comparison (each dial holds the rungs at or below it, the top dial
  holding the terminal rung), and TC-151 then states the top dial's clause,
  driven by the five tests above.
- **S2.** No authority moves: the code does not change. The amendment makes
  the requirement say what the shipped default already enforces.
- **S3.** SR-139's text and TC-151's text only; if the "end-of-run hold
  being its own dial" names a dial the kit no longer has, the clause is cut
  with its reason.
- **S4.** `planmode = "none"`: two cells, their tests already exist.
- **S5.** No architectural change; SR-139 (under SN-029) and TC-151 are
  amended and owed to a sitting. SN-029 is read to confirm the need does
  not require the strictly-less-than reading; if it does, stop and report
  for the operator.
- **S6.** Needs WI-1104 (TC-151's current text lands there).

## Done-when

- [ ] SR-139's acceptance criteria state the comparison the code makes, the
      top dial holding the terminal rung, with no code names; SN-029 read
      and quoted as not requiring otherwise.
- [ ] TC-151 states the top dial's clause, the five tests named in its
      evidence driving it; `trace.py --strict` and `check_trajectory.py
      --strict` pass.
- [ ] Both rows listed as owed to a sitting (amendments).
