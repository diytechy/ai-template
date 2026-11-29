+++
id = "WI-1088"
title = "IF-075, IF-271, IF-274 and IF-275 each gain a constraining design row; IF-272 and IF-273 move to WI-1090"
workstream = "requirements"
specref = "docs/archive/work/complete/WI-1024-constrains-coverage.md"
sr_refs = ["SR-157"]
needs = ["WI-1024"]
buildtier = "medium"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1024's Deliverable (the specref: "The six interfaces reached through a
naming test case alone", and its "Found, not fixed").

F-4 made every interface reach an executable test case under `--strict`,
through a design row or system requirement whose constrains cell names it,
or through a test case naming it. Six interfaces pass only through a naming
case, by the coordinator's rulings in slices 3 and 4 (option (b): each
waits for a row to state it). The spec's fourth Done-when asked each to
have a constraining row, so WI-1024 recorded them as a deviation:

| Interface | Channel | Reached through | Candidate row |
|---|---|---|---|
| IF-075 | call | TC-161 | none states it as worded: LLR-484 would exceed SR-178 (slice 4 §6 item 2); a new row under SR-146 or SR-140, beside LLR-271 for its assumption call |
| IF-271 | call | TC-317, TC-339 | LLR-300 (slice 3 §6 item 3) |
| IF-274 | cli | TC-316, TC-317, TC-339 | LLR-300, with IF-274's unstated parse-failure answer: input that does not parse is reported on standard error and answered with nothing |
| IF-275 | stdout | TC-316, TC-317, TC-339 | LLR-300 |
| IF-272 | call | TC-317 | LLR-270 (slice 3 §6 item 4) |
| IF-273 | call | TC-267, TC-317 | LLR-270 |

**Narrowed on 2026-11-29, by the coordinator's ruling on the plan's D1.**
Cluster 1 (IF-272, IF-273 and LLR-270) moved to WI-1090, because its
measured size (an 81-clause rewrite of LLR-270 and 36 new tests or
assertions) is an item of its own. The coordinator files WI-1090 on trunk
with this item as its need and the plan's section 1 as its starting
material. IF-272 and IF-273 stay reached through their naming cases until
then. This item keeps clusters 2 and 3: IF-271, IF-274 and IF-275 on
LLR-300 and its re-cut, and IF-075's row
(the plan, revision 2: `docs/plans/WI-1088/plan.md`).

A naming case is real reach, so nothing fails today; what is missing is the
design row a sitting reads beside the interface's contract.

**Choices left to the plan, with the coordinator's leaning.** For each
interface, the row that states its behaviour: an amendment to LLR-300 or
LLR-270 (each a re-cut of an accepted row, owed to a sitting) where that
row already carries the decision, or a new `Drafted` row where none does
(IF-075's re-accept model, whose parent SR the plan argues). LLR-300 is
one row of several obligations (WI-1071's D8, noted in the hand-off):
adding three interfaces to it may be the moment to re-cut it, and the plan
says whether.

**One row, three clusters, in this order** (critique, 2026-11-28): (1)
LLR-270 for IF-272 and IF-273; (2) LLR-300 for IF-271, IF-274 and IF-275,
with the plan's re-cut decision and IF-274's parse-failure answer; (3)
IF-075's row, new or amended, with its parent requirement argued in the
plan. They stay one row because together they close one recorded
deviation (WI-1024's fourth Done-when) and go to one sitting; each lands
as its own commit on the one branch.

Critiqued 2026-11-28 (GPT-6 Luna, standing in for Sol, and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1088.md`): `planmode` is
`single`.

## Done-when

- [ ] Each of IF-075, IF-271, IF-274 and IF-275 is named by the
      constrains cell of a design row whose text states the behaviour its
      contract carries, each clause driven by a test the row's test case
      names; IF-274's parse-failure answer is stated and tested.
- [ ] The coverage line reads 239 interfaces, 237 through a constraining
      design row and 2 through a naming test case (IF-272 and IF-273, until
      WI-1090); a naming case left on any of the four that now repeats every
      row it verifies is dropped (the repeat check is strict).
- [ ] Each amended accepted row keeps every clause the code still enforces;
      each new row is `Drafted`; the rows obey the three row rules; every
      act owed is listed for automated adjudication.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean.
