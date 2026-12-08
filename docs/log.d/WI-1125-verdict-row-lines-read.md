## 2026-12-07 — WI-1125: a sitting's verdict whose row lines the act cannot read is refused by the verdict check

Built on `maint/wi-1125` from trunk `439e31199`, with no plan
(`planmode = "none"`) and the commit hooks on. The spec's Deliverable holds
the per-item record and the acts owed; the build record,
[docs/plans/WI-1125/record.md](../plans/WI-1125/record.md), holds the
counters per kind, the red-first lines, the eight breakage proofs, the rows'
before and after text and the checks.

- **What changed.** The thirty-third sitting's first verdict wrote
  `- ACCEPT SR-252` for `- [ACCEPT] SR-252` and counted `rows=2`; the
  verdict check trusted the counter and recorded it, and the act, which
  reads the row lines, authorized none. The check
  (`adjudicate_brief.verdict_refusal`) now runs `kitlib/sitting.py`'s
  `rows_refusal` after the one parser: in each amendment or
  first-acceptance part, the distinct row ids the act's own row reader
  (`kitlib.verdict.row_rulings`) reads must equal the `rows=` counter, or
  the verdict is refused naming the part, both counts and, when none is
  read, the brief's tag form. The recorded-verdict reader is unchanged, so
  no verdict already recorded is re-read (wi-911's `010` counts 10 rows and
  rules 11). The Done-when line counts changes, not rows, and is not
  counted.
- **Rows.** LLR-310 (`detail`, `rationale`) and TC-327 (`method`,
  `expected`; `evidence` lists the new tests) amended, text only, both
  `Accepted`, owed to an amendment sitting. The clause is LLR-310's, not
  LLR-167's (the completion gate of every brief, untouched). IF-287's
  contract body states the new answer; its `data` cell is regenerated. No
  id minted.
- **Tests and breakages.** `tests/test_verdict_row_count.py`, the sitting's
  verdict copied byte for byte as its fixture. Red first: `5 failed, 3
  passed in 0.32s`. Eight one-line breakages, each turning its test red,
  the tree clean after each. Existing fixtures that wrote a counter over no
  tagged row line as a valid verdict now write a valid one; no assertion
  weakened.
- **RESYNC.** One entry anchored at `439e31199`: what the check now refuses
  (a counter above or below the rows the row lines rule on, or no number)
  and that a recorded verdict is not re-read.
- **Deviations from spec:** none. Beyond its text: IF-287's contract and
  data cell, and LLR-310's recorded-verdict reader now said to return a
  verdict "that parses against its binding" (it was "valid", which the
  count would have made untrue of verdicts recorded before it).
- **Byte deltas on budgeted files:** none (`RESYNC_PACK.md` is unbudgeted).
- **Tests:** iterate before the check's commit `1179 passed in 1150.04s
  (0:19:10)`; the further importers, spine-linked and whole-tree modules
  `1472 passed, 17 skipped in 554.71s (0:09:14)`; before the rows' commit,
  iterate `82 passed in 39.81s` and TC-327's modules with the whole-tree
  tests `460 passed, 1 skipped in 215.76s (0:03:35)`; `trace.py --strict`
  and `check_trajectory.py --strict` exit 0.
<!-- fig: derived="the build record (docs/plans/WI-1125/record.md) sections 4, 5 and 8 carry each figure's command and revision" -->
- Deferred open items: none — the spec settled every input state; the two
  out-of-scope states (a row the sitting did not adjudicate, an adjudicated
  row ruled nowhere) are named in the Deliverable for a later row, not an
  operator decision.
