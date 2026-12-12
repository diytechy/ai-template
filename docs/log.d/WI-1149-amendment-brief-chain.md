## 2026-12-11 — WI-1149: the amendment brief shows each judged row whole and what it is read against

Deferred open items: none — the two findings left (D11's unbriefed
unchained case or design row, D13's optional IF-075 contract row) are the
coordinator's to record in the queue-drill hand-off, per the plan's §13.

Built on the maintenance branch `maint/wi-1149` (base `cf468ca8e`), with the
commit hooks on, from the approved plan `docs/plans/WI-1149/plan.md`
(revision 1, D1 to D19 as recommended); the build record is
`docs/plans/WI-1149/record.md`.

- **Gap 1 (`84f4e9825`).** Every row the amendment brief shows for judgement
  that the live registry carries, at every tier, now lists its unmoved
  accepted cells and adjudicated links after its moved ones, the links
  marked, through one helper selecting as the judged-text identity selects.
  A removed row is shown as before; the identity is untouched. LLR-167
  (Detail, Rationale) and TC-161 (Method, Expected) amended; G1 to G11.
- **The renderer moved (`fd60df5db`).** The chain head, row renderer and
  first-acceptance predicate move into the amendment arm; fifteen briefs
  composed before and after are byte-identical.
- **Gap 2 (`054d9b036`).** A `{context}` section, labelled context outside
  every identity, says what each shown row is read against (its chain or the
  rows above it, each once, a judged row by id, each row with its state), names a
  chain a combined sitting's first-acceptance section renders, and compacts
  a chain over 60,000 characters. LLR-641 and TC-761 added `Drafted` under
  SR-146; C1 to C16.
- **Deviations from the plan.** Three row-text adjustments for the row
  rules (LLR-167 "a link marked as one"; LLR-641's compact form names a
  design row alone; TC-761 names the link arm of the amended-since state and
  the design-row arm of the kept ancestors); G8 and C13 tightened where the
  plan's breakage could not fail them; the combined template's catalogue
  digest does not move (the catalogue strips dispatcher notes).
- **Byte budgets:** no budgeted file touched.
- **Measure** (base `cf468ca8e` against tip `054d9b036`, nine sittings over
  their historical trees): briefs grow from +1% (the 40th, 291,083 to
  292,758) to +172% (the 47th, 36,889 to 100,249); every identity block and
  every first-acceptance section is byte-identical; the context adds at most
  0.8 s to a warm compose.
- **Tests:** at `054d9b036`'s run, `run_menu.py iterate` `1422 passed in
  515.46s`, and the 39 importing and whole-tree modules `2076 passed, 17
  skipped in 2297.96s` (`pytest -p no:cacheprovider -q -n 6`); `trace.py
  --strict` and `check_trajectory.py --strict` exit 0.
- **Dry run:** the sitting's combined brief composes at 174,250 characters;
  with LLR-641 and TC-761 flipped in a throwaway clone, the act copy
  re-accepting LLR-167 and TC-161 exits 0 (TC-182 left owed) and both strict
  lints stay clean.
- **Review:** round 1 (Sol, Hydrogen high) three MINORs, all adopted and
  fixed in `7a00a1c77`; round 2 (Opus, cloud, narrow over the fixes)
  APPROVE with one NIT on TC-761's wording, left for the sitting; a
  cross-family pass over the fixes is still owed (build record section 10).
- **Owed to a sitting:** one combined sitting, no stopgap appendix:
  amendments LLR-167 and TC-161, first acceptances LLR-641 and TC-761.
