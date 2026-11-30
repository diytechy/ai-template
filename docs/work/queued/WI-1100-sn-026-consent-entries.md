+++
id = "WI-1100"
title = "SN-026 says a consent surface holding at least one entry turns managed selection on, and LLR-044 stops contradicting itself"
workstream = "requirements"
specref = "docs/reviews/wi-1099-adjudicate-20th-sitting/001-ADJUDICATE-04f4a55.md"
sr_refs = ["SR-154"]
needs = ["WI-1099"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Context

Filed on trunk on 2026-11-30 by the queue drill's coordinator, from the
twentieth sitting (WI-1099, the specref). The sitting blessed 53 of WI-1025
slice 4's 56 amendments and left SR-154, LLR-044 and TC-046 MEANING,
unblessed: each now says that an enable list present but holding no entry
leaves managed selection off (the code's behaviour, driven by a test),
while their need SN-026's acceptance says the consent surface's "presence
turns managed selection on". Its dispositions offer (a) amending SN-026 and
bringing it with the three rows to a sitting, cleaning up LLR-044's own
"whose presence turns managed selection on" sentence, or (b) restoring the
three rows to the presence trigger.

**The operator's ruling (2026-11-30, given in the coordinator's session):
option (a).** SN-026 is amended, and it goes to the next sitting together
with SR-154, LLR-044 and TC-046 (the operator's choice: the sitting judges
the need's amendment, not an operator act on trunk). The coordinator's
reasons, which the operator took: the code already treats an empty list as
no consent; the ruled configuration design says an empty or absent pool
means no managed loop (WI-1033's settled point); and the template ships the
pool empty, so "presence alone turns it on" would make every fresh adopter's
empty file a consent it never gave.

## Scope answers

- **S1.** One deliverable: two cells, text only.
- **S2.** No new authority: requirement text.
- **S3.** The condition is SR-154's as already amended ("present and
  holding at least one entry"); SN-026 states it in the need's own voice
  without restating SR-154.
- **S4.** `planmode = "none"`: two cells, the choice ruled above.
- **S5.** No state, boundary or code change.
- **S6.** Needs WI-1099 (closed): the sitting whose verdict this answers.

Critiqued 2026-11-30 (Sol and Neon low, both APPROVE with no finding;
`docs/reviews/2026-11-30-scope-critiques/WI-1100.md`).

## Done-when

- [ ] SN-026's `acceptance` says the consent surface turns managed selection
      on when it is present and holds at least one entry (absent, or
      holding none, it stays off), in place of "whose presence turns
      managed selection on"; every other clause of the cell and every other
      cell of SN-026 unchanged. Text only: SN-026 stays `Accepted` and
      drifts.
- [ ] LLR-044's sentence "the consent surface whose presence turns managed
      selection on is the enable list" is reworded so the row no longer
      contradicts its own next sentence (an absent, empty or comment-only
      enable list holds no entry, so managed selection is off); no other
      clause of LLR-044 changes. Text only.
- [ ] SR-154, LLR-044 and TC-046 are checked against the amended SN-026
      (rule 3 both ways) and the result listed in the Deliverable; a row
      that still disagrees is described there, not changed in this row.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; no
      shipped file changes, so no RESYNC entry. The Deliverable lists the
      acts owed: SN-026 and LLR-044 (and SR-154 and TC-046, still owed from
      the twentieth sitting), for the next sitting together.
