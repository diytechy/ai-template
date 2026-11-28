+++
id = "WI-1078"
title = "The assumption gate names each absent registry it would read, as IF-144's absent-input part asks"
workstream = "process"
specref = "docs/archive/work/complete/WI-1075-checker-protocol-census.md"
sr_refs = ["SR-006"]
needs = ["WI-1075"]
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from
WI-1075's Deliverable ("Found, not fixed", its D6; the specref). WI-1024's
slice 3 had listed it among IF-144's measurements; WI-1075's scope did not
carry it.

IF-144's fourth part: an absent optional input exits 0 and names the
absence. Measured at `2a1bff341` on an empty tree, the assumption gate's
step prints one line, `assumption-gate: 0 finding(s), the assumption gate
is off ([checks] assumption_gate), so none fails`, and exits 0. It names
its setting but not the requirement, need, frame or assumption registries
it found absent, so a reader cannot tell "nothing to check" from "nothing
wrong". WI-1075's census accepts the line because it names an absence (the
setting); LLR-516 asks that a run on a tree holding none of the checker's
optional inputs name what it found absent.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1078.md`): the naming is
added without changing what the gate fails (Accepted LLR-242 and IF-230
fail an enabled gate whose frame is declared and whose assumptions registry
is missing); the steps, their registries and the coverage bound are
stated; `planmode` is `single`.

## Done-when

- [ ] Each of the gate's four steps (IF-230: the assumption gate, crossing
      allocation, interface allocation and assumption evidence) names in its
      output each registry it reads that the tree lacks. Read from the code
      at `5fc138f56`: the assumption-gate step reads the requirements, the
      needs file (needs and stakeholders), the external frame (entities and
      crossings) and the assumptions registry (assumptions and surfaces);
      crossing allocation, the requirements, the assumptions registry and
      the frame's crossings; interface allocation, the requirements, the
      interface registry, the design rows and the test cases; assumption
      evidence, the assumptions registry, the frame's crossings, the needs,
      the test cases, the requirements and the observation records. The
      plan confirms this table by reading the code. A registry a step does
      not read is never named by it, and a tree holding every registry a
      step reads prints as today.
- [ ] On a tree holding none of a step's registries (LLR-516's absent-input
      case), the step exits 0 and prints no failure label. On a partly
      populated tree the gate's findings, their severity and its exit code
      are unchanged: only the naming is added, so an enabled gate that fails
      today on a missing registry (LLR-242, IF-230) still fails.
- [ ] Coverage bound: the shipped steps, on project trees the kit produces
      or supports (PROCESS.md §6, "Review threat model").
- [ ] WI-1075's census pins the new phrase in the assumption gate's
      absent-input cases, red first against today's output, and a partly
      populated enabled-gate case shows the failure kept.
- [ ] Any row stating the gate's output stays true (amended in text only
      under the row rules); a RESYNC entry if the shipped output changes in
      a way an adopter could parse.
