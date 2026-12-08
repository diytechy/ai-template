## 2026-12-07 — WI-1124: IF-329 to IF-332 are stated in CMP-007's files, and LLR-611's rationale names no open example

Built on `maint/wi-1124` (cut at `439e31199`) from the spec alone
(`planmode = "none"`), answering the eight findings the thirty-third
sitting's dry flips met (WI-1123). The spec's Deliverable holds each
contract's body with the code it was checked against, LLR-611's rationale
before and after, the dry run and the acts owed.

- **What changed.** The iterate step's module docstring declares IF-329 (the
  canary list) and states its contract; the landing module's states IF-330
  (the landing record), IF-331 (the escape log) and IF-332 (the call seam the
  merge slot uses). Each body is its interface row's `data` text line for
  line, checked clause by clause against the code; none needed cutting. Review
  round 1 then found IF-332 stating fewer answers than its calls give, so its
  cell and body were amended together (below). LLR-611's
  rationale drops its open example ("such as the toolchain profile every
  scaffolding test writes"), its claim kept. A comment-only RESYNC entry
  covers the two shipped docstrings. No behaviour changed: each module's
  syntax tree with its docstring set aside is unchanged.
- **The dry run.** In a throwaway clone of the branch tip, the eighteen
  waiting rows flipped to `Accepted` with the act's record copy written:
  `trace.py --root . --strict` exits 0 with no finding; at `439e31199` the
  same run reports the eight findings (seven orphan, one form). The clone was
  deleted; nothing was committed from it.
- **Rows.** LLR-611 owes a first acceptance at the next sitting (its text
  changed); LLR-612 to LLR-619, TC-727 and TC-728 to TC-735 keep their
  sittings' ACCEPTs and wait on it. All eighteen stay `Drafted`.
- **Breakage.** One word of the IF-329 body changed: `trace.py --strict`
  reports the stale cell and the commit hook's hand-over refuses the body as
  unlike its cell; restored.
- **Review round 1** (range `439e31199..6ef4cf776`). Sol (`gpt-6.1-sol`,
  low, via `codex exec`): one MINOR finding, IF-332's answer named the staged
  tree's identity and not the no-identity answer the merge slot handles when
  git cannot write the tree. Neon low (`gemini-4-neon-low`, via `agy`):
  APPROVE, no findings. The coordinator's ruling on the S4 stop: amend
  IF-332's `data` cell and body together, word for word the same (it is
  `Drafted` and off-spine, so no acceptance is voided), and re-read the other
  bodies for any other omitted answer. The fix commit adds that answer and a
  second the re-read found (no skipped-step lines when the output reports
  none); the three file bodies are unchanged, and the Deliverable's
  completeness claim and the RESYNC entry are corrected.
- **Deviations from spec:** none. The dry run wrote the act's record copy in
  the clone through the kit's copy step (the acceptance command was not run),
  since flips alone report one acceptance-record finding per row.
- **Byte deltas on budgeted files:** none.
- **Tests:** `run_menu.py iterate` on the contracts commit: `394 passed, 1
  skipped in 143.65s (0:02:23)`; on the rationale commit: `74 passed in
  42.11s`; the whole-tree and contract modules: `214 passed, 1 skipped in
  59.16s`, `240 passed in 79.64s (0:01:19)` and `126 passed, 1 skipped in
  41.59s`; `trace.py --strict` and `check_trajectory.py --strict` exit 0.
<!-- fig: derived="each figure's command and revision are stated in the spec's Deliverable (docs/archive/work/complete/WI-1124-if329-332-contract-homes.md), under its Tests run and Done-when 3" -->
- Deferred open items: none — LLR-611's first acceptance is the next
  sitting's, not an operator decision this session owes.
