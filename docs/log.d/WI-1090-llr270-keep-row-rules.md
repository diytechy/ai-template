## 2026-11-29 — WI-1090: LLR-270, the keep operation's design row, is rewritten under the row rules and constrains IF-272 and IF-273

Built on `maint/wi-1090` (cut from `refactor_again` at `87131a323`) under
the plan `docs/plans/WI-1090/plan.md`, revision 2. Revision 1 was the plan
alone (`efbb4037a`). The coordinator approved it as proposed (D1 to D13),
and revision 2 records that. The spec's Deliverable holds the per-item
record, the red-first lines and the acts owed.

- **LLR-270 stays one row, amended in place** (D1), opening with its one
  obligation. It now constrains IF-272 and IF-273, and its text states
  each contract: the output directory's fallback to the root, and the
  directory lock's creation, exclusive file, two-minute take-over,
  access-denied retry, busy refusal naming the lock file, and deletion.
- **Rule 1:** every code name scrubbed; the runner executables, family
  values, work-registry cells, `.git`, the reset-reason values and
  SR-239's audit columns are kept as vocabulary.
- **Rules 2 and 3:** all 81 clauses kept, none cut, seven narrowed to the
  code (C10, C19, C33, C37, C59, C64, C70, MEANING), and the gains listed
  in the Deliverable, among them C82 to C85 and five half-closed
  conditions given their other side. WI-1088's gain naming the
  coordinator's lease among the lock's users was dropped (D4).
- **The fourteenth sitting's rule** (a row is judged by its test cases'
  text): TC-266, TC-267, TC-268, TC-329 and TC-351 are amended in text
  (D5), each rewritten under the three rules, so every LLR-270 clause is
  stated by a case and asserted by a test it names. TC-322, TC-341 and
  TC-364 are unchanged.
- **Tests:** 40 new tests or assertions (N1 to N40), each red first
  against a one-line breakage; about 45 existing tests re-tagged.
- **Coverage:** `interface coverage: 239 interface(s): 239 through a constraining design row, 0 through a constraining requirement, 0 through a naming test case, 0 by observation alone, 0 unreached`.
  No naming case was dropped: neither TC-267 nor TC-317 repeats.

  <!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="30009f464" -->
- **Acts owed** (one sitting): re-acceptance of LLR-270 (MEANING, with
  its `constrains` link) and of TC-266, TC-267, TC-268, TC-329 and TC-351
  (MEANING). No status moved, no snapshot, no id minted, no RESYNC entry.
- **IF-247 and IF-248 stay unlinked** (D7): IF-248's contract body is
  stale on the keep-warm lease (for F-5's migration); IF-247 could be
  linked in a later row.
- **Byte deltas on budgeted files:** none.
