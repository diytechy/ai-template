## 2026-12-10 — WI-1147: TC-071 plants example rows in its briefs' sources and declares a hat that applies to the work item

Built on `maint/wi-1147` (cut at `ecddb8e09`) from the spec alone
(`planmode = "none"`), answering the forty-fourth sitting's MEANING ruling
on TC-071's amendment (WI-1146, its D1 and D2). One builder. The spec's
Deliverable holds the per-item record and the act owed; the build record,
[docs/plans/WI-1147/record.md](../plans/WI-1147/record.md), holds each
changed cell's before and after text, the phrase-by-phrase check against
LLR-071, the fixture facts, the breakage runs, the dry run and every run's
command and tree.

- **What changed.** One test case's text and its test module; no code.
  TC-071's Method now holds, in both repositories, an example row in the
  requirement registry and one in the interface registry, each with a
  marker in a cell the allowlist carries for a real row, and states that
  the round's roster holds a hat applying to the work item; its Expected
  adds that neither marker appears in any planner, critic or arbiter
  brief, and that the applying hat's question appears in every planner
  brief of the round and in no critic or arbiter brief. Every other phrase
  is byte-exact (the verdict's re-entry clause).
- **Tests.** The round's fixture gains the two example rows; two new
  assertions (each example row's marker and id absent) run over every
  assembled brief, through the shipped and the override templates, and
  every brief of the round. Three one-line breakages of the example-row
  drop (the shared rule, then each surface's use of it) each turned them
  red, the file restored. For D2 the round test's present assertions (the
  question in each planner brief, in no critic or arbiter brief) hold the
  new sentence unchanged; three one-line breakages (the roster's hat made
  to apply to nothing; the critic's, then the arbiter's, brief given the
  planner's perspective slots) each turned the round test red.
- **Fixture facts.** As the spec read them: the assembly fixture already
  held SR-000 and IF-000 with their markers, only TC-171's surface test
  asserted their ids absent, and the round's fixture held no example row
  and a hat applying always.
- **Row.** Owed to one amendment sitting whose preface shows SR-155's
  chain: TC-071 (accepted, its amendment unblessed). No other row changed.
- **Dry run.** In a throwaway clone, `intake.py snapshot --reaccepts
  TC-071` then `trace.py --strict`: exit 0, no finding, no draft.
- **RESYNC:** none (no shipped path changed; `check_resync` passes).
- **Deviations from spec:** none.
- **Byte deltas on budgeted files:** none.
- **Tests:** commit 1, `run_menu.py iterate` `51 passed in 26.27s`, the
  two modules `78 passed in 2.75s` and the 53 modules (the unmapped
  test-case registry's and the whole-tree tests) `2471 passed, 1 skipped, 7 warnings in 1985.04s (0:33:05)`.
<!-- fig: derived="runs R1, P1 and M1 in the build record's run table (docs/plans/WI-1147/record.md, section 9) carry each figure's command and revision" -->
- **Review:** round 1, Sol (the whole diff) and Hydrogen high (the
  prose) each approved with no findings.
- Deferred open items: none — the spec's Context settled each point and
  no code fact it relied on was found false.
