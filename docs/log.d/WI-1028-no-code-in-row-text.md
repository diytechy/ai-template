## 2026-12-05 — WI-1028: requirement and architecture rows name no code: a commit check on added tokens, and the existing rows rewritten

Variant F's eighth row (F-8), built in five slices on the maintenance branch
`maint/wi-1028` from the plan the Antigravity CLI planner wrote (Gemini Neon
at high effort; D1 to D12 answered by the coordinator), each slice merged in
turn and judged by an automated adjudication sitting. The record is the row's
Deliverable (`../archive/work/complete/WI-1028-no-code-in-row-text.md`) and
the five slice records under `../plans/WI-1028/`.

- **Slice 1, the mechanism:** the shipped-file inventory's `boundary` class
  and its one reader (78 of 224 entries; no class or an unknown one is not a
  boundary file); the commit check refusing a code file, a defined name
  written as code, or a boundary file outside a design row, added to an SN,
  SR, LLR, IF or CMP text cell (the hook's `row-text-no-code` step and the
  merge slot's rider, git reads failing closed); the warn-only standing list
  in the traceability check; contract voice stated once in the spine
  questions and the spine-authoring skill; the recipe's in-place rewrite;
  LLR-601, LLR-602, TC-716 to TC-718 minted; the first RESYNC entry. The
  twenty-third sitting (WI-1106).
- **Slices 2 to 5, the migration:** the eight SRs, four component rows and
  thirty-nine interface rows (WI-1107), then the design rows in three
  families (WI-1108, WI-1109, and slice 5's owed sitting), each rewritten in
  place to contract voice with every clause tied to a test its case names;
  where a clause was not what the code does, the row was held and the
  coordinator ruled it (slices 3 to 5; LLR-187 went to WI-1105, the rest to
  the code, each judged as a meaning change).
  The standing list went from 558 tokens over 169 rows to 15 over 4: LLR-050,
  LLR-157 and LLR-159 (WI-1104) and LLR-187 (WI-1105), the re-cut rows filed
  on trunk.
- **Slice 5's acts owed:** 46 design rows, 45 cases and SR-144's acceptance
  criteria, to automated adjudication (about 296K characters of evidence).
- **Named, not built:** the prompt catalogue's trunk-only enforcement
  (LLR-164's cut clause); LLR-188's census finding nothing in a conformant
  repository, a candidate for WI-1104.
- **WI-1018:** B9 closed (slice 3); B8 scrubbed; left for the coordinator to
  narrow it to: B2's stale meaning, B3, B4 and B6's label.
- **Tests at the close:** the rulings' case modules `868 passed, 2 skipped in
  915.59s (0:15:15)`; the plan's union `742 passed, 3 skipped in 332.68s
  (0:05:32)`; smoke `4398 passed, 3 skipped, 14 warnings in 87.58s (0:01:27)`
  (membership 4401 of `max-tests = 4405`), its CPU over `cpu-seconds`
  (warn-only).
- **Review round 1** (Sol in two halves, Neon low on the prose, over
  `ba9257961..f72345ee1`; four MINOR findings adopted, one dismissed): LLR-384
  and TC-444 restore "raises a value error", the error category the rewrite
  had dropped; the census-order, report-range and passed-checks-label tests
  now prove what their cases state, each red by a one-line breakage. The
  dismissed one: LLR-149's rationale already reads "safety-class". Fixed in
  `50b0bc2eb`; `183 passed, 1 skipped` over the touched modules; smoke
  `4398 passed, 3 skipped, 14 warnings in 92.30s (0:01:32)`. Round 2,
  narrow, both APPROVE. Plan by the Antigravity CLI planner (Gemini Neon
  high).
- Deferred open items: none; every choice is ruled in the plan's answers or
  a slice record's rulings, and the acts owed are listed in the Deliverable.
