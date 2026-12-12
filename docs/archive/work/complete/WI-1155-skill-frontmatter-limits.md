+++
id = "WI-1155"
title = "The skills check refuses a name that is not its folder and a description over 1,024 characters, and finds links that name no file"
workstream = "process"
sr_refs = ["SR-224", "SR-112"]
needs = []
specref = ""
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on `maint/wi-1155`, cut from `claude_online` at `a8c6e378c`, by one
builder with the commit hooks on. The [plan](../../../plans/WI-1155/plan.md)
settles where each refusal runs, the reader's forms, the link rules and the
`antidote` fix. No status moved, no snapshot was taken, no decisions record
was needed (every call is stated in the plan or a Drafted row).

- `a1c9a75d3`: the single-plan.
- `7bde067c4`: the reader, the limits, the link check (source and copies),
  the `antidote` link, the tests, the rows, the RESYNC entry, the views.
- The commit after it: this close-out. Its `specref` is cleared at close
  (R-F); the spec of record,
  `docs/specs/modularity-port.md#wi-1155-skill-frontmatter-and-link-checks`,
  stays live while WI-1152 to WI-1157's other rows are open.

**Done-when 1 and 2: the limits, the Trust cases and the reader.**
`gen_skills_index.py --check` prints one `REFUSED - <skill>: <case>` line per
case, naming the skill's folder and the case, and exits 1 before the
description floor and the index: an unopened or unclosed block; `name`,
`description` or `compatibility` written as a flow collection, an anchor, an
alias, a tag, an unclosed quote, a quote followed by text, or an indented
mapping or sequence; a `name` blank, over 64 characters, not kebab-case
(leading, trailing and doubled hyphens included) or not its folder; a
`description` blank or over 1,024 characters; a `compatibility` over 500. The
reader handles quoted scalars, a ` #` comment, a comment-only value (empty),
comment lines between keys, and `|`/`>` block scalars with chomping marks and
an indentation digit, a `#` line being content. Proved by
`tests/test_skills_frontmatter.py` (TC-821, TC-822) and 20 one-line
breakages of the module, each turning its test red (log fragment).

**Done-when 3: the links.** A relative link (inline, image or reference
definition) naming no file from its copy, `#fragment` stripped, fails
`--check` for the source and `--check-agents` for each per-agent copy
(`LINK - <copy>: <case>`, exit 1, after the drift check); absolute paths,
`scheme:` addresses, bare anchors and links in code are not checked; an orphan
copy stays a warning. The `antidote` link now reads
`../../../project-trajectory/PROCESS.md` and resolves from the source and both
fan-out copies. This tree's 34 skills and 24 copies pass both checks
(TC-823; seven breakages, log fragment).

**Done-when 4: rows, RESYNC, strict checks.** New, Drafted: LLR-701 (the
reader and its refusals), LLR-702 (the limits), LLR-703 (the link check),
TC-821 to TC-823, each with its evidence. IF-254's exit-code cell (Drafted)
and the module's contract mirror name the refusals. LLR-025 and SR-224 state
nothing the refusals contradict and are unchanged. The RESYNC entry, anchored
at `a8c6e378c`, says an adopter skill breaking a limit now fails the step.
`trace.py --strict` exit 0 (`orphans=0 integrity=0 ... drafts=6`) and
`check_trajectory.py --strict` clean.

**Owed to a sitting:** LLR-281 (Accepted), its detail amended: the floor
applies once no skill is refused, and a current index passes with exit 0
when no skill is refused. It rides as snapshot drift until re-accepted. The
six Drafted rows await their first acceptance, and until then the derived
live stage reads `DevStg-LLReqs`.

**Review round 1 (Opus, cloud): APPROVE**, with three minor findings and
four nits, each adopted and fixed test-first in the commit after the
close-out; the last item below is recorded as known limits, not fixed:

- *Minor: plain values a YAML loader refuses read as text.* A plain
  `name`, `description` or `compatibility` holding a colon before a space or
  its line's end, or opening with `- `, `? `, `,`, `]`, `}`, `%`, `@` or a
  backtick, is now refused naming the form. The `spine-authoring` skill's
  description held `: `; it is quoted in the source and, through the kit's
  sync, its `.claude/` and `.agents/` copies. LLR-701 (Drafted) names the
  forms; TC-821 gains cases (h), (j).
- *Minor: `bootstrap.py`'s `parse_skill_frontmatter` docstring claimed it was
  kept in sync with `gen_skills_index.parse_frontmatter`.* It now says the
  two agree only on what bootstrap reads (`scope` and the one-line list
  fields); its parser is unchanged.
- *Minor: the RESYNC entry implied the `antidote` link resolves everywhere.*
  It now says the link resolves, from the source and every copy, only where
  the kit sits at `<root>/project-trajectory/`, and names the
  `spine-authoring` copies among the kit-owned overwrites.
- *Nit: LLR-701's byte-order-mark clause and LLR-702's whitespace-stripped
  length had no test.* Each gained one (TC-821 (l), TC-822).
- *Nit: the log fragment's "58 of 80 failed" against an 81-test file.* Re-run
  over the committed 81-test file against the module at `a8c6e378c`:
  `59 failed, 22 passed`; the log fragment is corrected.
- *Nit: a block scalar dropped content indented less than its first line.* A
  line other than a blank or a comment after the content's end is refused as
  a form (LLR-701; TC-821 (h), (k)).
- *Nit: link check code spans and fences.* A code span now closes within its
  paragraph (a blank line or a fenced block ends it), and a fenced block
  closes only at a fence of its character at least as long as the opening,
  with no info string (LLR-703; TC-823).
- *Recorded, not fixed (known limits of the reader and the link check):*
  double-quoted escapes beyond `\n`, `\t`, `\r`, `\0` and an escaped
  character (`\uXXXX`, `\xXX`, `\U`, line-continuation `\`) are not decoded
  as YAML decodes them; a block header with a comment not preceded by a space
  (`|#c`) is accepted, where YAML refuses it; links inside HTML comments and
  indented code blocks are read as links; a target holding `(` is cut there,
  and a `?query` is not stripped before the file check.

Ten one-line breakages of the fixes, each turning its test red, are quoted in
the log fragment. The suites named there pass.

Reviewed by an independent Claude Opus session only (cloud: no agy/Codex); a
cross-family review is still owed before this merges to refactor_again.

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
