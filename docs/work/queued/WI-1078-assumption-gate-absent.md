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

## Done-when

- [ ] On a tree missing any of the registries the gate reads, each of its
      steps names each absent registry in its output, exits 0, and prints
      no failure label; a tree holding them prints as today.
- [ ] WI-1075's census pins the new phrase in the assumption gate's
      absent-input cases, red first against today's output.
- [ ] Any row stating the gate's output stays true (amended in text only
      under the row rules); a RESYNC entry if the shipped output changes in
      a way an adopter could parse.
