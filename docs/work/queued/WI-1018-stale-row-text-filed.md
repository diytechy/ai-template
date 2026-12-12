+++
id = "WI-1018"
title = "Row text a lane leaves behind its code is filed as work, and the first set of stale LLRs is brought up to the code"
workstream = "process"
sr_refs = ["SR-186"]
specref = "docs/archive/work/complete/WI-1017-llrs-yield-to-design.md"
buildtier = "medium"
safety_class = "ordinary"
needs = ["WI-1028"]
priority = 3
planmode = "single"
+++

## Context

Filed on trunk at WI-1017's landing (2026-11-21), from the evidence sample
in its Deliverable ("Causes outside the guidance", row 1; cases B1 to B9).

A lane that finds an LLR's text stale after its gate leaves it: the rule
that a MINOR after the gate never moves the gated tip (`coordinator-cycle`
recipes §3, wi-935 D-005), and the cost of re-sitting or re-accepting a row,
send the finding to `docs/status.md`'s unfiled follow-ups or to nowhere.
Of the nine cases sampled, only B5 has been fixed since (by WI-1010).

The first set, from the sample: LLR-273's `module` (B1), LLR-150 (B2),
LLR-123's rationale (B3), LLR-362 (B4), LLR-153's label (B6), LLR-312 (B7),
and LLR-172 with TC-166 (B9). Most are `Accepted`, so their amendments are
text only, and each one's re-acceptance is owed to an adjudication sitting,
not held for the operator: the row closes with those sittings owed, not
taken (queue-drill HANDOFF §3.3 N4).

WI-1015 clears the drift between LLR CodeSymbol cells and the code, and
variant F (the review-churn plan's pointer rules, ruled and unbuilt) retires
the `module` and `code_symbol` cells. Whichever lands first takes the cases
it covers (B1, B7 and B9's symbol) out of this row's set.

**Added at F-3's merge (2026-11-22).** F-3 (WI-1023) removed the cells, so
B1, B7 and B9's symbol leave the set. Its review found one more stale row it did
not amend: SR-221 (`Accepted`) said "for a module a design row names",
though design rows now name no module; the files realizing a row are read
from the code's back-links. It joined the first set and left it the same
day: the third adjudication sitting made SR-221's amendment a blocker for
LLR-263, so WI-1056 amends it, and SR-221 is not in this row's set.

**Narrowed at F-8's close (2026-12-05).** WI-1028 (F-8) rewrote every
requirement and design row to name no code and closed or touched most of
the first set (its Deliverable's Done-when 6,
`docs/archive/work/complete/WI-1028-no-code-in-row-text.md`): B1 and B7
closed by F-3, B5 by WI-1010, B9 by F-8's slice 3 (both LLR-172 and
TC-166), and B8 (LLR-208) scrubbed with its meaning kept. The set left:
- **B2** (LLR-150): its code names are gone, but its stale meaning stands
  ("specs moved out of active/<branch>/", from before one-item lanes).
- **B3** (LLR-123's rationale, "traincars") and **B4** (LLR-362's
  fold-maximum wording): untouched, no code token.
- **B6** (LLR-153): trigger (b) and its outcomes now match the code, but
  the row still letters the held-act trigger "(d)" where the code letters
  it "(f)"; the label only.
The first Done-when item (the filing rule for a stale-row finding a lane
does not fix) is untouched by F-8.

**Refreshed at its critique (2026-12-12).** The queue's consistency check
routed three more findings here (queue-drill HANDOFF §3.8, and §2's row):
finding 1 (LLR-038 says the untraced count "is printed on every run"),
finding 19 (IF-231's notes derive a boundary interface's reach "through its
owner's design rows") and finding 20 (LLR-338 names the first-acceptance
outcome APPROVE). Each case was checked at trunk `a8c6e378c`. B4 no longer
holds: WI-1025's slice 3 (`8fe905d70`, 2026-11-29) qualified LLR-362's fold
("the carrier contributing only its records and the marks they justify"),
and TC-401's expected cell with it, so B4 is a case another row fixed. The
other six still hold.

## Scope answers

- **S1.** Two deliverables, kept in one lane on purpose: the filing rule and
  the first set's amendments. The set is the evidence the rule came from, and
  its amendments are small text edits, so landing both closes the sample
  WI-1017 filed in one review.
- **S2.** No authority moves. The rule files queued rows; an amended
  `Accepted` row goes to the existing adjudication route (trigger (a) at the
  landing).
- **S3.** The rule reads three sources at a landing, names a closed route
  with a default, applies to both kinds of landing and is bounded to what the
  lane recorded (the first Done-when item). The set is a closed list (the
  second).
- **S4.** `planmode = "single"`: the rule promises that no recorded
  stale-row finding lapses, over every source a lane records one in.
- **S5.** No new state, domain value, input or boundary, and no row re-cut:
  existing text is brought up to the existing code.
- **S6.** Needs WI-1028 (complete). No package, tool or service.
- **S7.** No machine check: the rule is the coordinator's recipe.

Critiqued 2026-12-12 by one independent Claude Opus session (agy and Codex
were unavailable in the cloud session, so a cross-family pass is still
owed): CHANGES-REQUESTED, six findings. Every finding was adopted, as the
critic recommended. The findings are tagged `@owner`; the cloud session
applied the dispositions on `maint/wi-1018` at the operator's request to push
this row forward, pending the operator's confirmation:
- the set as an explicit list, with §3.8's findings 1, 19 and 20, each
  checked at the tip;
- the sources the filing rule reads, its default, both kinds of landing and
  its bound;
- the route as a closed choice made at the landing, defaulting to file;
- `planmode = "single"`;
- the two deliverables kept together on purpose (S1);
- Context's re-acceptance sentence matched to the Done-when.

The record is `docs/reviews/2026-12-12-scope-critiques/WI-1018.md`.

## Done-when

- [ ] At a landing, a stale-row finding the lane recorded and did not fix
      is filed, so it cannot lapse; the coordinator's recipe says so where
      the post-gate rule is stated. The rule:
      - reads three sources: (a) a gate or review verdict's finding; (b) a
        decisions-record entry in the landed range that names a row's text
        as stale and leaves it; (c) a Deliverable's "Found, not fixed" or
        "Left undone" line naming a row. Any other stale-row finding the
        lane recorded is filed too;
      - routes each finding by a closed choice made at the landing: into an
        existing queued or claimed row whose spec names that registry row,
        else into a queued row filed on trunk; the default is to file;
      - applies to a coordinator lane's landing and to a maintenance
        branch's landing alike;
      - is bounded to findings the lane recorded, not stale text nobody
        wrote down.
- [ ] The set (above, "Narrowed at F-8's close" and "Refreshed at its
      critique") is amended to the code. Each `Accepted` row's text only,
      its re-acceptance owed to an adjudication sitting (queue-drill
      HANDOFF §3.3 N4); a case another row has already fixed is named and
      skipped:
      - B2: LLR-150's tree signal;
      - B3: LLR-123's rationale;
      - B4: LLR-362's fold (fixed by WI-1025's slice 3: named and skipped);
      - B6: LLR-153's label for the held-act trigger;
      - §3.8 finding 1: LLR-038's untraced count;
      - §3.8 finding 19: IF-231's notes (`Drafted`, so no re-acceptance);
      - §3.8 finding 20: LLR-338's first-acceptance outcome.
