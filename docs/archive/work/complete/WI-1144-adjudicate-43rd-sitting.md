+++
id = "WI-1144"
title = "adjudicate: the forty-third sitting: TC-758; TC-071 amended"
workstream = "process"
specref = ""
sr_refs = ["SR-254", "SR-155"]
needs = ["WI-1143"]
buildtier = "medium"
safety_class = "adjudication"
brief = "combined"
adjudicates = ["amendment:TC-071", "first-acceptance:TC-758"]
priority = 6
+++

## Deliverable

Run on trunk by the queue drill's coordinator on 2026-12-10. The
forty-third adjudication sitting (a combined brief, amendment and first
acceptance) judged WI-1143's rows on an independent Claude Opus session
(one fresh session of about 3.5 minutes, its only tool calls three reads of
the bundle; a 60K-character bundle composed at `988f18160`). Before filing,
TC-758 was flipped with the act's copy and TC-071 re-accepted in a
throwaway clone of trunk at `fbee12853` (after WI-1143's landing):
`trace.py --strict` exit 0, no finding, no row left `Drafted`; the brief
was dry-composed there too; discarded. Its verdict
(`docs/reviews/wi-1144-adjudicate-43rd-sitting/001-ADJUDICATE-988f181.md`,
`4e9f29520`) passed the verdict check and was recorded (`2a260b4ef`).

**Amendment (VERDICT: MEANING rows=1).** TC-071 MEANING, not blessed, so
not re-anchored, for three reasons. (1) Its Expected opens "no brief
carries anything outside its allowlist ... each holding only allowlisted
cells", lists that allowlist as the requirement surface, the interface
surface and the round's own texts, then requires the round's planner
briefs to carry the perspective block and the component context, which
that list does not hold: read literally, a correct implementation fails
it. (2) The accepted "hat vocabulary holds" clause is dropped and nothing
says what replaces it or which test case checks it. (3) The brief showed
none of SR-155's chain beyond TC-071's moved cells, so the rows TC-071
verifies could not be read. The amendment act owed nothing; TC-071 stays
owed, its record copy untouched by the first-acceptance act's copy (the
snapshot's LEFT OWED; its anchored cells compared before and after).

**First acceptance (OUTCOME: ACCEPT rows=1).** TC-758 accepted and flipped
`0b1313494` (gated on `trace.py --strict`, exit 0). SR-254's chain is
accepted whole. No spine row is `Drafted`; one accepted row drifts
(TC-071).

**Follow-up:** WI-1145 answers TC-071's unblessed amendment, filed in this
commit: its Expected states each brief's content as one closed set in
LLR-071's terms, the dropped clause is accounted for, and its sitting shows
SR-155's chain in full.

## Context

Filed on trunk on 2026-12-10 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7) on an independent
Claude Opus session, by the operator's ruling of 2026-12-08 ("adjudication
should run on an independent opus session"): a fresh session that wrote
none of these rows, handed only the composed brief behind the combined
preface.

**Scope:** every spine row WI-1143 (the specref) owes.
- **Amendment (1):** TC-071 (the dual-plan briefs' allowlist test: each of
  the three briefs strictly filling its own template, an operator's
  override or the shipped one; the planner-brief condition closed in the
  round, the planner's briefs composed through the shipped template with a
  hats roster declared and the work item's requirement reaching a
  component carrying the perspective block and the component context, the
  critic's and the arbiter's neither; each assembly's override and roster
  stated in the Method), answering the forty-second sitting's unblessed
  amendment.
- **First acceptance (1):** TC-758 (the component-context block: its
  ordering fixture numbered so each ordering key decides against the keys
  after it, and an unplaced list of twenty-three rendered ten to a line),
  answering the forty-second sitting's return; the last `Drafted` row of
  SR-254's chain.

The off-spine rows stay owed; the brief shows none. **Dry run before
filing** (HANDOFF §9): the builder's, and the coordinator's in a throwaway
clone of trunk after the landing (TC-758 flipped with the act's copy,
TC-071 re-accepted): recorded in the Deliverable.

**The act.** The re-acceptance first, then the first acceptance's flip,
each gated on `trace.py --strict`.

**How it runs** (HANDOFF §3.7; WI-1138's Deliverable): the kit's own
pieces on trunk with the launch by hand, one independent Claude Opus session
with the combined preface, its reply taken verbatim from the session's
transcript, checked (its rows counted as the act reads them) and recorded,
and the acts `compose_act` derives. One session, never fanned out
(PROCESS.md §6).

## Done-when

- [x] The verdict is recorded beside its binding under
      `docs/reviews/wi-1144-adjudicate-43rd-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [x] The acts `compose_act` derives are taken, each gated on
      `trace.py --strict`; a row an act leaves owed is listed. A refusal of
      any other kind goes to the operator.
- [x] Each MEANING amendment left unblessed, and each RETURN, is listed in
      the Deliverable with its finding, and its follow-up is filed or named.
