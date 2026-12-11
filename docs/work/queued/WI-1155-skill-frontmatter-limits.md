+++
id = "WI-1155"
title = "The skills check refuses a name that is not its folder and a description over 1,024 characters, and finds links that name no file"
workstream = "process"
sr_refs = ["SR-224", "SR-112"]
needs = []
specref = "docs/specs/modularity-port.md#wi-1155-skill-frontmatter-and-link-checks"
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-11 at the operator's word. The skills check
enforces a description floor (SR-224) and fan-out identity (SR-112). It does
not enforce the agentskills.io limits a skill must meet to load in every
agent: `name` equal to its folder and kebab-case, and a description of at most
1,024 characters. A downstream run of the equivalent check on this tree found
one defect: the `antidote` skill's fan-out copies link to `../../PROCESS.md`,
which resolves only beside the source copy. The effort doc's section for this
row states the limits and the frontmatter cases the reader must handle.

## Trust

- **The file:** each `SKILL.md`. It is written by a person or a model through a
  supported route (authoring a skill) and fanned out by the kit's sync.
- **The consumers:** `project-trajectory/scripts/gen_skills_index.py` (the
  check and the index) and its fan-out identity check. Both fail the skills
  step today on a short description or a drifted copy.
- **The ruling:** a frontmatter breaking a stated limit fails the step, naming
  the skill and the limit. A link naming no file fails the step, naming the
  copy and the link. An unclosed frontmatter block fails the step. Nothing
  else changes.

## Scope answers

- **S1.** One deliverable: the limits and the link check, with the `antidote`
  link fixed in the same change, so the check lands clean.
- **S2.** It extends an existing gate step's refusals. The Trust section states
  its file, consumers and ruling.
- **S3.** The limits are enumerated: name, description ceiling, compatibility
  ceiling, closed block, relative links. Links that are absolute,
  `scheme://` or `mailto:`, and in-page `#anchor`s, are not checked. Fields
  other than those named are not validated: the reader is a scalar reader,
  not a YAML parser.
- **S4.** `planmode = "single"`: the row has a Trust section.
- **S5.** No new state. The step's output now depends on links and three more
  frontmatter fields.
- **S6.** No `needs`.
- **S7.** No validation of `metadata`, `allowed-tools` or `license`.

## Done-when

- [ ] Each limit is refused with a message naming the skill and the limit, and
      each is proved by a test and a one-line breakage, quoted.
- [ ] The frontmatter reader handles every case the spec lists, each with a test.
- [ ] A link naming no file from its copy's location fails the step. The
      `antidote` link resolves from every copy. This tree's skills pass.
- [ ] The rows stating this are amended or drafted (SR-224's limits), evidence
      regenerated. The RESYNC entry says an adopter skill breaking a limit now
      fails the step. `trace.py --strict` and `check_trajectory.py --strict`
      are clean.
