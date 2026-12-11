+++
id = "WI-1156"
title = "deep-module-design gains the deletion test, the Rule of Three, proving equivalence, recording forks, independent repositories, and the finder's triage"
workstream = "process"
sr_refs = []
needs = ["~WI-1152"]
specref = "docs/specs/modularity-port.md#wi-1156-five-rules-in-deep-module-design"
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-11 at the operator's word. `deep-module-design`
holds the kit's design rules. Five rules the compared tooling used are
missing, and the effort doc's section for this row states each:

- the deletion test;
- the Rule of Three;
- proving equivalence before deleting a duplicate;
- recording an intentional fork and asking before merging it;
- repositories staying independent.

The skill also gains the finder's triage. The skill's own voice and length
discipline apply. Link to PROCESS.md §3 where a rule is already stated there;
never restate it.

## Scope answers

- **S1.** One deliverable: the skill text, source and fan-out copies.
- **S2.** No authority moves.
- **S3.** Prose only: no input space.
- **S4.** `planmode = "none"`: a text change a reader checks directly.
- **S5.** No architectural delta.
- **S6.** A soft edge on WI-1152: the fork rule and the triage name the finder's
  reviewed file. Landing first, they name it as the finder's, and WI-1152's
  close makes the name live.
- **S7.** Nothing beyond the five rules and the triage.

Critiqued 2026-12-11 (Sol low and Hydrogen high both APPROVE, no findings;
`docs/reviews/2026-12-11-scope-critiques/modularity-port.md`).

## Done-when

- [ ] The five rules and the triage are in the skill, each in a few
      sentences, linking PROCESS.md §3 where it already states the idea.
- [ ] The skills index and the fan-out copies are regenerated, and the skills
      check passes.
- [ ] The RESYNC entry names the new rules.
