## 2026-12-08 — WI-1137: an audit critique session that does not complete is refused, an empty answer included, and the shared guard states it

Built on `maint/wi-1137` (cut at `af7bd4c8a`) from the spec alone
(`planmode = "none"`), answering the thirty-ninth sitting's return of
LLR-631 (WI-1135). The spec's Deliverable holds the per-item record and the
acts owed; the build record,
[docs/plans/WI-1137/record.md](../plans/WI-1137/record.md), holds the red
first, the breakage runs, each changed cell's before and after text, the
check of the accepted rows not named and the dry run.

- **What changed.** The audit's critique session refuses an answer that is
  empty or whitespace alone in its existing refusal ("the session returned
  no answer"), so a judgement half that got no answer exits 1, files nothing
  and keeps the session's output beside its brief, as it already did for a
  session that exited nonzero, timed out or reported an error; an answer
  with text and no dispositions section still exits 0 and files nothing.
  LLR-633, the guard both judgement halves share, states the refusal once;
  LLR-631 cites it and states the order the skill's copies are read in (the
  kit's, then the Claude, generic agents' and Gemini skill folders'). TC-753
  drives the four outcomes, the empty answer as an empty string and as
  whitespace alone; TC-751 drives the copy order and its fallback.
- **Rows.** Owed to one combined sitting: LLR-633 and TC-753 (accepted,
  amended in text) as re-acceptances; LLR-631 (returned) and TC-751 (waiting
  on it) as first acceptances, both `Drafted`. No other row changed; LLR-632
  is covered by LLR-633's new clause.
- **Tests and breakages.** Red first: the empty-answer test failed on the
  code before the fix (`assert 0 == 1`, the part printing that it filed
  nothing). Six new tests, each passing after the fix; eleven one-line
  breakages, each red, the file restored.
- **RESYNC.** "An audit critique session that returns no answer is refused
  like a failed session [since af7bd4c8a]", kit-owned file
  `scripts/audit_session.py`; `check_resync` passes.
- **Dry run.** In a throwaway clone, LLR-631 and TC-751 flipped and the
  act's copy taken with `intake.py snapshot --reaccepts LLR-633,TC-753`:
  `trace.py --strict` exit 0, no finding.
- **Deviations from spec:** none. One Done-when item stays unticked:
  `check_trajectory.py --strict` fails on WI-1136's empty specref, an error
  the base carries alike and this row does not touch.
- **Byte deltas on budgeted files:** none.
- **Tests:** the new tests `6 passed in 49.67s`; `run_menu.py iterate`
  `262 passed in 96.70s (0:01:36)`; the 53 modules naming the unmapped
  test-case registry with the audit's importers and the whole-tree modules
  `2478 passed, 1 skipped, 7 warnings in 3635.09s (1:00:35)`.
<!-- fig: derived="the build record's section 9 (docs/plans/WI-1137/record.md) carries each figure's command and revision" -->
- **Review:** round 1, Sol one NIT and Hydrogen high one MINOR, the same
  record miscount (five new tests for six), corrected.
- Deferred open items: none — the spec's Context settled the code change
  and every row; the findings (the reported-error refusal naming exit 0,
  IF-334's contract wording, LLR-633's perspective record, WI-1136's empty
  specref) are candidates or the coordinator's, not decisions owed.
