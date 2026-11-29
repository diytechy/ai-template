+++
id = "WI-1081"
title = "TC-639 names the assumption gate's four steps and verifies the rows whose obligations its tests drive"
workstream = "verification"
specref = "docs/reviews/wi-1079-adjudicate-eleventh-sitting/001-ADJUDICATE-0f90de0.md"
sr_refs = ["SR-006", "SR-205", "SR-206", "SR-212"]
needs = ["WI-1079"]
buildtier = "quick"
safety_class = "ordinary"
priority = 3
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from the
eleventh sitting's RETURN of TC-639 (WI-1079; its verdict, the specref,
and its `## Dispositions` draft, which this row carries; the sitting ran
on trunk, so the coordinator files its follow-up rather than leaving a
draft block for intake).

TC-639 (`Drafted`, WI-1078) holds the tests of the assumption gate's
absent-registry line: on a tree lacking a registry a step reads, each of
the gate's four steps names it, exits 0 and prints no failure label, and a
partly populated enabled gate still fails. It verifies LLR-242 alone. The
sitting returned it: LLR-242 is the boundary half only and states no
absent-registry line (it says that half "reports nothing when the project
declares no frame"), while TC-639 speaks of "the assumption gate's four
steps" without naming them and leaves out the rows whose obligations it
drives: the other steps' design rows and the absent-input protocol
(LLR-516, accepted at the same sitting). WI-1078's review had dropped
IF-230 from its `verifies` as a repeat of LLR-242's link, which left the
row with that one target.

The gate's steps and their rows, inferred at filing from the rows' titles
and the gate's implements line (SR-205, SR-206, SR-212; LLR-242 to
LLR-244): the assumption-gate step is the boundary half (LLR-242, SR-205);
the crossing-allocation and interface-allocation steps are the boundary and
architecture arms (LLR-244, SR-212); the assumption-evidence step is the
release half (LLR-243, SR-206). The build confirms or corrects this from
the code before it changes TC-639.

## Done-when

- [ ] TC-639 names each of the four steps in its text, and its `verifies`
      names every row whose obligation its tests drive: LLR-516 (the
      absent-input protocol: the naming, exit 0, no failure label) and the
      design row of each step it drives (LLR-242, LLR-243, LLR-244, as the
      code confirms), and no row whose obligation it does not drive.
- [ ] TC-639 states nothing the rows it verifies do not: the
      absent-registry line is LLR-516's obligation, and the kept failure
      on a partly populated tree is LLR-242's; no accepted row is amended
      to make room for it unless the build shows one must be, in which case
      it stops and asks.
- [ ] `trace.py --strict` passes with no repeat advisory for TC-639, the
      three row rules hold for TC-639's text, and the tests it names still
      pass.
