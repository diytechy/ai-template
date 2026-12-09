## 2026-12-08 — WI-1132: SR-253 and its rows answer the thirty-seventh sitting

Built on `maint/wi-1132` (cut at `256aa1d58`) from the spec alone
(`planmode = "none"`), answering every return line of the thirty-seventh
sitting's verdict (WI-1131). The spec's Deliverable holds the per-item
record and the acts owed; the build record,
[docs/plans/WI-1132/record.md](../plans/WI-1132/record.md), holds each
changed cell's before and after text, the clause-to-test tables, the
breakage runs, the check of the twelve accepted rows and the dry run.

- **What changed.** SR-253 states its guard as the refusal it delivers: the
  audit refuses a session that changed any of the requirement, architecture,
  open-items and test-case registries, or the authored runtime flows, filing
  nothing that session answered, and files through intake what a session it
  does not refuse found; the architecture part runs one independent session,
  the perspectives part one per batch of needs; no cell says the session or
  the audit writes nothing. LLR-631 defers its filing to the guard every
  judgement shares and states that the no-skill refusal names every copy
  tried. LLR-628 closes the import domain (only the imports the architecture
  map reads as in-tree; one resolving to no single module named with its
  importer as unresolved; any other neither an edge nor named) and states an
  unresolved import's place in the suggestion section and its leave-out
  condition. TC-748 drives the domain and every rendered element LLR-628
  lists; TC-753 drives every route refusal LLR-633 lists by a part run,
  asserting exit 2, the cause and no session. No kit script changed.
- **Rows.** First acceptances owed to one sitting: SR-253, LLR-628, LLR-631
  and TC-753 (returned) and TC-748 (accepted by WI-1129, amended), all
  `Drafted`. LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-750 and TC-752
  (WI-1129) and LLR-633, LLR-634, TC-749, TC-751 and TC-754 (WI-1131) wait on
  SR-253, unchanged. No `Accepted` row was amended.
- **Tests and breakages.** Four new tests and two existing tests asserting
  more, each passing on the code first; nineteen one-line breakages, each
  red, the file restored.
- **RESYNC.** None: no shipped path changed.
- **Deviations from spec:** none.
- **Byte deltas on budgeted files:** none.
- **Tests:** the new and strengthened tests `6 passed in 12.59s`;
  `run_menu.py iterate` `136 passed in 53.68s`; the 74 modules naming the
  unmapped registries with the commit set and the whole-tree modules `3109
  passed, 2 skipped, 7 warnings in 3406.39s (0:56:46)`.
<!-- fig: derived="the build record's section 9 (docs/plans/WI-1132/record.md) carries each figure's command and revision" -->
- **Review round 1** (over `256aa1d58..009109ba5`): OpenAI Sol (low) and
  Gemini Hydrogen (high). Hydrogen APPROVE; Sol one MINOR, adopted: TC-748's
  render test checked only CMP-001's component body and place, so a vacuous
  component's body omitted or rendered after the edges would pass. Fixed in
  the test alone (each vacuous body in the ordered marks, each mark rendered
  once); TC-748's text unchanged. Two one-line breakages (CMP-003's body
  omitted; the vacuous bodies placed after the edges) passed the old test and
  fail the new one (`1 failed in 0.47s`, `1 failed in 0.51s`);
  `tests/test_arch_checks.py` `31 passed in 2.91s`. Round 2, narrow, over
  the fix (`009109ba5..35da6d573`): Sol APPROVE.
<!-- fig: derived="the build record's section 11 (docs/plans/WI-1132/record.md) carries each figure's command and revision" -->
- Deferred open items: none — the spec's Context settled both open values,
  and the findings (an import through the source root's own name read as
  out-of-tree; one label for unplaced endpoints and unresolved imports; the
  refusal text's old wording) are candidates for later rows, not decisions
  owed.
