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
  supported route (authoring a skill) and fanned out by the kit's sync. A
  failed write is a truncated or partly written file. Its frontmatter then
  lacks a closing (or opening) `---`, or a field is cut short, and the ruling
  below refuses or reports it. PROCESS.md §3, "When a guard is owed", governs
  the rest.
- **The consumers:** `project-trajectory/scripts/gen_skills_index.py` (the
  check and the index, IF-254) and its fan-out identity check. Both fail the
  skills step today on a short description or a drifted copy.
- **The ruling.** Each case below fails the step, naming the skill and the
  case:
  - a missing opening `---`, or an unclosed block;
  - a frontmatter breaking a stated limit;
  - a validated field written in a form the scalar reader does not support
    (a flow collection, an anchor, an alias or a tag);
  - a relative link naming no file from its copy's location. A link's
    `#fragment` is stripped before the check.

  Nothing else changes.

## Scope answers

- **S1.** One deliverable: the limits and the link check, with the `antidote`
  link fixed in the same change, so the check lands clean.
- **S2.** It extends an existing gate step's refusals. The Trust section states
  its file, consumers and ruling.
- **S3.** The limits are enumerated:
  - `name` is 1 to 64 characters of lowercase letters, digits and hyphens, with
    no leading, trailing or doubled hyphen, and equal to its folder;
  - the description ceiling;
  - the compatibility ceiling;
  - an opened and closed block;
  - relative links.

  The validated fields are `name`, `description` and `compatibility`. Each
  accepts the forms the effort doc lists; any other form is refused (Trust).
  Links that are absolute, `scheme://` or `mailto:`, and bare in-page
  `#anchor`s, are not checked. Fields other than the three are not validated.
- **S4.** `planmode = "single"`: the row has a Trust section.
- **S5.** No new state. The step's output now depends on links and three more
  frontmatter fields.
  - **New rows:** the added limits and the link check are stated in new Drafted
    LLR and TC rows.
  - **Amendments:** LLR-025 (the index generator), LLR-281 (the description
    floor's refusal), IF-254 (the check's contract) and SR-224 are amended
    only where their accepted text contradicts the new refusals. An amended
    accepted row is listed in the Deliverable as owed to a sitting.
- **S6.** No `needs`.
- **S7.** No validation of `metadata`, `allowed-tools` or `license`.

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both
CHANGES-REQUESTED. Every finding was adopted:
- unsupported field forms refused;
- the Trust section's failed-write shape and its PROCESS.md link;
- the rows named in S5, with the owner's sitting kept apart;
- the opening block, fragment and hyphen rules.

The record is `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [ ] Each limit and each Trust case is refused with a message naming the skill
      and the case. Each is proved by a test and a one-line breakage, quoted.
- [ ] The frontmatter reader handles every case the spec lists, each with a test.
- [ ] A link naming no file from its copy's location fails the step, and a
      link's `#fragment` is ignored. The `antidote` link resolves from every
      copy. This tree's skills pass.
- [ ] New Drafted LLR and TC rows state the limits and the link check, with
      evidence regenerated. Any amended accepted row is listed in the
      Deliverable as owed to a sitting. The RESYNC entry says an adopter skill
      breaking a limit now fails the step. `trace.py --strict` and
      `check_trajectory.py --strict` are clean.
