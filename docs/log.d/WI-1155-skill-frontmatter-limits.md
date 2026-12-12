## 2026-12-12 — WI-1155: the skills check refuses frontmatter beyond the agentskills limits and links naming no file

Built on `maint/wi-1155` (cut from `claude_online` at `a8c6e378c`) from the
coordinator's brief; `planmode = "single"`, the
[plan](../plans/WI-1155/plan.md) committed first (`a1c9a75d3`), the build in
`7bde067c4`. One builder. The spec's Deliverable holds the per-item record.

- **Code.** `gen_skills_index.py` reads a skill's frontmatter with one reader
  (quoted, plain and `|`/`>` block scalars, ` #` comments, comment lines
  between keys); `parse_frontmatter` is its wrapper, so the index and the check
  read the same values, and the kit's 34 skills index identically. `--check`
  refuses, before the floor and the index, an unopened or unclosed block, a
  validated field in an unsupported form, each broken limit and each relative
  link naming no file from the source. `--check-agents` judges each
  per-agent copy's links from that copy once no copy has drifted. `main` gains
  two plain calls and keeps its stamped complexity (16); no new function is
  over 15.
- **The `antidote` link** reads `../../../project-trajectory/PROCESS.md`,
  resolving from the source and both fan-out copies (refreshed byte for byte).
- **Tests.** `tests/test_skills_frontmatter.py` (new, smoke; TC-821 to
  TC-823). Red first: 58 of 80 failed on the code before the change, and the
  two `antidote` tests failed until the link moved. One-line breakages of the
  module, each restored (the harness under
  `review-tmp/2026-12-12-wi1155/breakages.py`, outside the tree), each
  turning its test red:
  - no opening fence (`if not lines:`):
    `FAILED ...::test_a_skill_with_no_opening_fence_is_refused`;
  - unclosed block (`return lines[1:], None`):
    `FAILED ...::test_an_unclosed_frontmatter_is_refused`;
  - quoted scalar (`''` left undoubled):
    `FAILED ...::test_the_reader_reads_quoted_scalars`;
  - trailing comment (`m = None`):
    `FAILED ...::test_a_comment_after_a_plain_value_is_not_part_of_it`;
  - comment-only value (`return text, False`):
    `FAILED ...::test_a_comment_only_value_reads_as_empty`;
  - comment lines read as keys (`KEY_RE` admitting `#`):
    `FAILED ...::test_comment_lines_between_keys_are_skipped`;
  - clip chomping (`return text`):
    `FAILED ...::test_block_scalars_keep_a_hash_line_as_content[|-first\n# kept\n\nlast\n]`;
  - indentation digit ignored (`0`):
    `FAILED ...::test_block_scalars_keep_a_hash_line_as_content[|1-- first\n # kept\n\n last]`;
  - plain folding (`"\n" + part`):
    `FAILED ...::test_a_folded_plain_scalar_joins_its_lines`;
  - anchor form dropped:
    `FAILED ...::test_a_validated_field_in_an_unsupported_form_is_refused[&anchor one-an anchor-name]`;
  - unclosed quote read (`return first, None`):
    `FAILED ...::test_a_validated_field_in_an_unsupported_form_is_refused['one-an unclosed quoted scalar-name]`;
  - block collection read (`if False:`):
    `FAILED ...::test_a_validated_field_in_an_unsupported_form_is_refused[\n  key: value-a block collection-name]`;
  - every field validated (`if form:`):
    `FAILED ...::test_other_fields_are_not_validated`;
  - name limit 65: `FAILED ...::test_a_name_breaking_a_limit_is_refused[aaaa...-name is 65 characters, ...]`;
  - hyphen rule (`[a-z0-9-]+`):
    `FAILED ...::test_a_name_breaking_a_limit_is_refused[-one--one-name '-one' is not kebab-case]`;
  - folder rule off:
    `FAILED ...::test_a_name_breaking_a_limit_is_refused[one-two-name 'two' is not its folder 'one']`;
  - description ceiling 1025:
    `FAILED ...::test_the_description_ceiling_is_1024_characters`;
  - blank description passed: `FAILED ...::test_a_missing_description_is_refused`;
  - compatibility ceiling 501:
    `FAILED ...::test_the_compatibility_ceiling_is_500_characters`;
  - refusals skipped (`if False:`):
    `FAILED ...::test_every_refusal_is_printed_before_the_floor_and_the_index`;
  - link check off: `FAILED ...::test_a_link_naming_no_file_is_refused`;
  - fragment kept:
    `FAILED ...::test_links_that_resolve_or_are_not_checked_pass[[a](ref.md#section)\n]`;
  - code spans read:
    ``FAILED ...::test_links_that_resolve_or_are_not_checked_pass[`[a](missing.md)` in a code span\n]``;
  - schemes checked:
    `FAILED ...::test_links_that_resolve_or_are_not_checked_pass[[a](https://example.com/x.md)\n]`;
  - reference definitions unread:
    `FAILED ...::test_images_and_reference_definitions_are_checked[[ref]: missing.md\n]`;
  - copy links unjudged:
    `FAILED ...::test_a_copy_whose_link_names_no_file_fails_the_fanout_check`;
  - orphans judged: `FAILED ...::test_an_orphan_copy_is_not_link_checked`.
- **Rows.** New, Drafted: LLR-701, LLR-702, LLR-703, TC-821, TC-822,
  TC-823 (`trace.py --bump-ids`: LLR 640 -> 703, TC 760 -> 823). IF-254's
  exit-code cell (Drafted) names the refusals. Owed to a sitting: LLR-281
  (Accepted), its detail amended (the floor applies once no skill is refused;
  a current index passes when no skill is refused). LLR-025 and SR-224 are
  unchanged: nothing in them contradicts the refusals.
- **RESYNC:** one entry, anchored at `a8c6e378c`: an adopter skill breaking
  a limit, a malformed frontmatter, an unsupported field form or a link
  naming no file from its copy now fails the step.
- **Deviations from spec:** two shapes beyond the spec's four named forms are
  refused as "any other form": a quoted scalar with no closing quote or with
  text after it (the Trust section's cut-short field) and an empty value over
  an indented mapping or sequence. A link to a folder passes, and any `scheme:`
  target (not only `scheme://` and `mailto:`) is not checked; both are stated
  in the plan. `tests/test_generated_freshness_wiring.py`'s partial kit copy
  now also copies the files the kit's skills link to (the `antidote` link
  reaches `PROCESS.md`, the `coordinator-cycle` link the root `scripts/`), so
  the copy stays the faithful stand-in its docstring promises.
- **Byte deltas on budgeted files:** none.
- **Tests:** the focused set (`test_skills_frontmatter`, `test_skills_index`,
  `test_skills_sync`, `test_generated_freshness_wiring`, `test_audit`,
  `test_skill_materialization`, `test_dogfood_sync`, `test_pre_commit_hook`,
  `test_bootstrap`, `test_import_layers`, `test_module_size_ratchet`)
  `318 passed, 4 skipped in 386.45s (0:06:26)`; `run_menu.py iterate`
  `2 failed, 560 passed, 1 skipped in 242.53s (0:04:02)`, both failures this
  cloud box's (`test_minimal_project_passes`: ruff and pytest_cov absent;
  `test_every_anchor_names_a_commit_that_really_exists`: a shallow clone
  missing old anchors), and its `check_resync` step refused only because no
  local `refactor_again` branch exists here (`check_resync.run` against
  `claude_online`, which equals it: no refusal). The close-out's iterate
  (the RESYNC entry's adopter wording sharpened, the spec closed)
  `2 failed, 164 passed, 1 skipped in 73.60s (0:01:13)`, the same two.
<!-- fig: derived="pytest summary lines of the runs named, the focused set and the first iterate over the staged tree committed as 7bde067c4, the close-out iterate over the staged close-out tree" -->
- Deferred open items: none — the spec settled every call the build needed,
  and the one rows-owed item (LLR-281) is a sitting's re-acceptance, not an
  operator decision.
