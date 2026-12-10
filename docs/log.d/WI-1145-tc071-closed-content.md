## 2026-12-10 — WI-1145: TC-071's Expected states each brief's content as one closed set; its sitting shows SR-155's chain

Built on `maint/wi-1145` (cut at `da44ae645`) from the spec alone
(`planmode = "none"`), answering the forty-third sitting's MEANING ruling
on TC-071's amendment (WI-1144). One builder. The spec's Deliverable holds
the per-item record and the act owed; the build record,
[docs/plans/WI-1145/record.md](../plans/WI-1145/record.md), holds each
changed cell's before and after text, the phrase-by-phrase check against
LLR-071, the breakage runs, the hat-vocabulary account, the dry run and
every run's command and tree.

- **What changed.** One test case's text; no code, no test. TC-071's
  Expected now states each brief's content as one closed set in LLR-071's
  terms: each of the three briefs strictly fills its own template, and
  fills its slots only from the allowlisted cells and the round's own
  texts, the planner's brief alone also from the perspective block and the
  work item's component context; nothing else reaches a brief, so no
  sentinel appears. The round's condition is unchanged. Two literal
  failures closed: the component context outside the listed set (the
  sitting's), and the template's own words (found reading the whole
  Expected).
- **Tests.** None changed: the present tests already check each clause of
  the restated set (the round test, the no-sentinel assembly test, the
  surface tests, the per-hat template test). Six one-line breakages of the
  shipped code (the status surface, a requirement's and an interface's
  rationale reaching a brief, example rows kept, the critic's and the
  arbiter's briefs given the planner's block) each turned those tests red,
  the file restored.
- **Hat vocabulary.** Confirmed: no row TC-071 verifies states one and no
  registry row names the dual-plan override keys. The clause was the three
  override keys, named by LLR-071's first text and dropped from it by
  WI-229's rewrite while TC-071 kept the clause; the Expected's three named
  briefs, each strictly filling its own template, are its successor.
- **Row.** Owed to one amendment sitting whose preface shows SR-155's
  chain: TC-071 (accepted, its amendment unblessed). No other row changed.
- **Dry run.** In a throwaway clone, `intake.py snapshot --reaccepts
  TC-071` then `trace.py --strict`: exit 0, no finding, no draft.
- **RESYNC:** none (no shipped path changed; `check_resync` passes).
- **Deviations from spec:** one wording: the set binds what fills each
  brief's slots rather than what a brief carries, under the spec's own
  instruction to close any other literal failure.
- **Byte deltas on budgeted files:** none.
- **Tests:** commit 1, `run_menu.py iterate` `16 passed in 31.03s`, the
  two modules `78 passed in 2.56s` and the 53 modules (the unmapped
  test-case registry's and the whole-tree tests) `2471 passed, 1 skipped, 7 warnings in 2112.91s (0:35:12)`.
<!-- fig: derived="runs R1, P1 and M1 in the build record's run table (docs/plans/WI-1145/record.md, section 8) carry each figure's command and revision" -->
- **Review:** round 1, Sol (the whole diff) and Hydrogen high (the
  prose) each approved with no findings.
- Deferred open items: none — the spec's Context settled each point and
  no code fact it relied on was found false.
