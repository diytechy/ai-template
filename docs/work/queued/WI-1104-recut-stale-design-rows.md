+++
id = "WI-1104"
title = "Re-cut the three design rows the no-code rewrite cannot keep: LLR-050, LLR-157 and LLR-159 with their cases"
workstream = "requirements"
specref = "docs/plans/WI-1028/plan.md"
sr_refs = ["SR-049", "SR-139", "SR-148"]
needs = ["WI-1028"]
buildtier = "medium"
safety_class = "spine"
priority = 3
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-02 by the queue drill's coordinator at the merge
of WI-1028's slice 1 (F-8), as that row's Done-when 4 and the coordinator's
answer D6 require: a row that no longer fits the design is left as it is by
F-8's rewrite and filed as its own re-cut row (PROCESS.md §5's re-cut: retire
and mint, `retire.py`). F-8's plan (the specref, section 5) found three:

- **LLR-050** (under SR-049, verified by TC-050) says it holds retired
  content "recorded rather than deleted ... it asserts nothing live". It
  predates `retire.py`, names deleted gate functions, and its obligation is
  carried by LLR-185 and LLR-186.
- **LLR-157** (under SR-139, verified with LLR-155 by TC-151) states three
  retired mechanisms: numeric stages, the retired `Modified` status checked
  first, and a regular expression in a deleted gate file. It cannot be
  rewritten keeping every obligation.
- **LLR-159** (under SR-148, verified by TC-154) joins a live admission
  partition to an evidence-gap census that names the retired `Modified`
  status and calls itself structurally dead in a conformant repository.

## Scope answers

- **S1.** Three re-cuts, each able to land on its own (LLR-050 with TC-050
  under SR-049; LLR-157 with TC-151 under SR-139; LLR-159 with TC-154 under
  SR-148), kept in one row on purpose: one plan reads the retired stage
  and gate machinery once, and one sitting judges the three together. On
  the branch they land in that order, each in its own commit.
- **S2.** No new authority.
- **S3.** The plan settles, per row: retire LLR-050 and re-point or retire
  TC-050; retire LLR-157, folding any surviving obligation (rung ordering)
  into the row that holds it (LLR-184 or LLR-186), and amend TC-151; split
  LLR-159 so its live admission partition stays in an accepted row and its
  dead census is retired, with TC-154 following. Each choice is checked
  against the code.
- **S4.** `single`: three re-cuts whose obligations must be traced into
  their surviving homes.
- **S5.** No new state or boundary. New design or case ids only if a split
  needs one (the build's range is set at its launch); retirements through
  `retire.py`. Every retired, minted or amended row goes to a sitting.
- **S6.** `needs` WI-1028: folding LLR-157's surviving obligation reaches
  LLR-184 or LLR-186, which F-8's later slices rewrite (their code names),
  so this row builds after F-8 closes, on the rewritten text.

Critiqued 2026-12-02 (Sol one MINOR, S1; Neon low a MAJOR, S6, and the same
MINOR; all adopted above; `docs/reviews/2026-12-02-scope-critiques/WI-1104.md`).

## Done-when

- [ ] LLR-050 is retired with `retire.py`, naming the rows that carry its
      principle; TC-050 is retired or re-pointed to a row it verifies.
- [ ] LLR-157 is retired; any obligation it still carried that the code
      enforces is stated in the row that holds it, and TC-151 verifies only
      live rows, its text matching.
- [ ] LLR-159's live admission partition is stated in an accepted or
      `Drafted` row with its case, and its dead evidence-gap clause is
      retired; TC-154 follows.
- [ ] Every row touched passes the no-code check and the three row rules;
      `trace.py --strict` and `check_trajectory --strict` are clean; the
      Deliverable lists each retirement, mint and amendment for the sitting.
