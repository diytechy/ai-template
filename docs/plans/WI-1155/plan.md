# Plan: WI-1155 — the skills check refuses a name that is not its folder, a description over 1,024 characters, and links that name no file

- **Work item:** `WI-1155` (`docs/work/queued/WI-1155-skill-frontmatter-limits.md`;
  specref `docs/specs/modularity-port.md#wi-1155-skill-frontmatter-and-link-checks`;
  scope critique `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`, all
  findings adopted, both critics APPROVE)
- **Branch / base:** `maint/wi-1155`, cut from `claude_online` at `a8c6e378c`
- **Plan mode:** `single` (the row has a Trust section)
- **Ids:** LLR-701 to LLR-708 and TC-821 to TC-835 are this branch's; no SR, IF or WI id
  is minted.

## 0. Architectural delta

`DELTA: within CMP-009`. One module changes,
`project-trajectory/scripts/gen_skills_index.py` (IF-019's writer, IF-254's owner). No
new module, no new component, no new interface row. IF-254 is `Drafted`, so its data
cell is rewritten to name the new refusals without a sitting. `check.py` (CMP-007, the
consumer) is untouched: it already runs `--check` and `--check-agents` and reads only
their exit codes.

The module is 345 lines and stays well under the 1,000-line module-size threshold. The
complexity census compares cognitive scores: every new function stays at 15 or under,
and `main`, `collect_skills` and `check_agent_sync` keep their stamped scores (`main`
gains two plain calls and no branch).

## 1. Where each refusal runs (D1)

- **`--check`** (the index step) reads each source `SKILL.md` under `--skills` and
  refuses, before the description floor and before the index comparison:
  the frontmatter block's two structural cases, each validated field in an unsupported
  form, each stated limit, and each relative link that names no file from the source
  copy. Each refusal is one stderr line `gen_skills_index: REFUSED - <skill>: <case>`,
  `<skill>` being the folder name (the `name` may be the thing that is wrong). All are
  printed, then the run exits 1. A tree with no refusal goes on to the floor and the
  index exactly as before, so LLR-281's order holds: refusals, then the floor, then the
  comparison.
- **`--check-agents`** (the fan-out identity step) keeps its byte comparison first. When
  no copy has drifted it checks the relative links of every per-agent copy that has a
  source skill, each from that copy's own location, and refuses each that names no file
  on a stderr line `gen_skills_index: LINK - <agent dir>/<skill>/SKILL.md: <case>`, then
  exits 1. An orphan copy is not link-checked: it stays a warning, as LLR-043 states.
  Frontmatter limits are not re-read for a copy: a copy that passes the identity check
  holds the source's bytes, which `--check` already judged.
- **Regeneration** (no flag) keeps its behaviour: it still raises on a missing or
  mismatched `name` or a missing description, as today, and applies no new refusal, so
  the generator stays total for every skill the check accepts (LLR-281's rationale).

## 2. The frontmatter reader (D2)

One reader, `read_frontmatter(text) -> (fields, problems)`, replaces the regex parse;
`parse_frontmatter(text)` stays as its thin wrapper returning the fields alone, so the
index, `collect_skills` and the existing tests read the same values the check judges.

- **The block.** The first line (a leading byte-order mark aside) must be `---`, else
  `frontmatter not opened`. A later `---` line closes it, else `frontmatter not closed`.
  Trailing whitespace on either fence is allowed, as the old regex allowed it. Either
  case returns no fields.
- **Entries.** A key line is a column-0 `key:` followed by a space or the line's end.
  The indented and blank lines below it belong to that key. A column-0 `#` line is a
  comment between keys and ends the entry. A column-0 line that is no key is skipped,
  as today.
- **Scalars**, for every key:
  - single- and double-quoted, the closing quote found by the quoting rules (`''` in a
    single-quoted scalar, backslash escapes in a double-quoted one), with only blank text
    or a ` #` comment after the closing quote;
  - plain, cut at the first ` #`; a value that is only a comment reads as empty;
    indented continuation lines fold into the value with one space, as YAML folds a
    multi-line plain scalar, a comment line ending it;
  - `|` and `>` block scalars with an optional chomping mark (`-`, `+`) and an optional
    indentation digit, the content being the lines indented under the key, a `#` line
    among them being content; `|` keeps line breaks, `>` folds them as YAML does;
    clip, strip and keep chomping as YAML defines them.
- **Unsupported forms.** For `name`, `description` and `compatibility` (the validated
  fields) a value that opens a flow collection (`[` or `{`), an anchor (`&`), an alias
  (`*`) or a tag (`!`) is refused naming the field and the form. Two more shapes the
  reader cannot read are refused the same way, under the spec's "any other form": a
  quoted scalar with no closing quote (the cut-short field of the Trust section) or with
  text after its closing quote, and an empty value followed by an indented mapping or
  sequence (a block collection). Other fields are not validated (S3, S7): they read as
  before, a one-line `[a, b]` as a list and any other unsupported form as its raw text.
- **Lengths** are counted in characters on the read value with surrounding whitespace
  removed, so a block scalar's clipped line break does not count.

## 3. The limits (D3)

As the spec states them, each refused with its own case line:

- `name` present and not blank; at most 64 characters; matching
  `[a-z0-9]+(-[a-z0-9]+)*` (lowercase letters, digits and single hyphens, none leading
  or trailing); equal to its folder;
- `description` present and not blank; at most 1,024 characters (the 100-character
  floor stays where it is, LLR-281);
- `compatibility`, when present, at most 500 characters.

A validated field already refused for its form is not refused again as missing.

## 4. The link check (D4)

- **What is a link:** an inline link or image target (`[text](target)`,
  `![alt](target)`, an optional title after it, an optional `<...>` around it) and a
  reference definition (`[label]: target`; a footnote `[^n]:` is not one). Text inside a
  fenced code block or an inline code span is not Markdown link syntax and is not read.
- **What is checked:** a relative target. Not checked: an absolute path (`/...`), any
  target opening with a URI scheme (`scheme:`, which covers `scheme://` and `mailto:`
  and also `tel:` and the like, none of which names a file), and a bare `#anchor`.
- **The check:** the `#fragment` is stripped, percent-escapes are decoded, and the
  remainder must name an existing path relative to the `SKILL.md` being read. A
  directory counts: a folder link resolves on every renderer, and refusing it would be a
  rule the spec does not state.

## 5. The `antidote` link (D5)

The link reads `../../PROCESS.md`, which resolves only from
`project-trajectory/skills/antidote/`. Every copy of a skill sits three folders below the
repository root (`project-trajectory/skills/<n>/`, `.claude/skills/<n>/`,
`.agents/skills/<n>/`, `.gemini/skills/<n>/`), so `../../../project-trajectory/PROCESS.md`
resolves from each of them in this tree, and from an adopter's materialized copy where
the kit checkout is kept at its conventional `project-trajectory/` inside the repository
(`ADOPTING.md`). The source changes and the two fan-out copies are refreshed byte for
byte.

## 6. Spine rows (D6)

- **New, Drafted:** LLR-701 (the frontmatter reader and its refusals), LLR-702 (the
  limits), LLR-703 (the link check, source and copies); TC-821, TC-822 and TC-823, one
  per row, each carrying its evidence nodes.
- **Amended where the accepted text contradicts the refusals:**
  - LLR-281 says a current index "passes with exit 0"; with the new refusals a current
    index passes only when no skill is refused. Its text gains that condition and the
    order (refusals before the floor). Accepted: owed to a sitting.
  - IF-254's exit-code cell names only the floor and staleness; it gains the refusals.
    Drafted: no sitting owed.
  - LLR-025 (regenerates the index; a drifted index detectable) and SR-224 (the check
    fails on a description under the floor) state nothing the new refusals contradict,
    so they are left as they are.

## 7. Tests (test-first)

`tests/test_skills_frontmatter.py` (new, smoke) covers D2 to D4 through `--check` and
`--check-agents`, one test per limit, per Trust case and per reader form; the shipped
tree passes both checks; the `antidote` link resolves from every copy. Each test's
breakage is a one-line edit to the module, run and quoted in the log fragment.

## 8. RESYNC

An entry anchored at the base says what an adopter running the kit's skills check now
sees: a skill breaking a limit, a malformed frontmatter, an unsupported field form or a
link naming no file from its copy now fails the step, and how to fix each.
