+++
id = "WI-1123"
title = "adjudicate: the thirty-third sitting, SR-252 and TC-727 as WI-1122 answered them, in one first-acceptance sitting"
workstream = "process"
specref = ""
sr_refs = ["SR-252"]
needs = ["WI-1122"]
buildtier = "medium"
safety_class = "adjudication"
brief = "first-acceptance"
adjudicates = ["SR-252", "TC-727"]
priority = 2
+++

## Deliverable

Run on trunk by the queue drill's coordinator on 2026-12-07. The
thirty-third adjudication sitting (a first-acceptance brief, single kind)
judged the 2 rows its `adjudicates` names, in two sessions.

- **First session** (Gemini Neon at high effort, about 4 minutes, a
  76K-character bundle composed at `ce0e718fb`): verdict
  `docs/reviews/wi-1123-adjudicate-33rd-sitting/001-ADJUDICATE-ce0e718.md`
  (`a6e3464a4`, recorded `ff0902350`). It accepted both rows, but wrote its
  row lines without the brief's brackets (`- ACCEPT SR-252`, where the brief
  states `- [ACCEPT|RETURN] <row-id> -> ...`). The act's row reader reads
  only the bracketed form, so its act authorized nothing; `verdict_refusal`
  passed it, since it checks the `OUTCOME:` line alone (a fail-open gap,
  filed as WI-1125). It stays as recorded.
- **Second session** (a fresh Gemini Neon at high effort, about 3 minutes,
  the same brief with one preface line naming the row form): verdict
  `docs/reviews/wi-1123-adjudicate-33rd-sitting/002-ADJUDICATE-ff09023.md`
  (`d5722cf52`, recorded `fd12a81c6`). ACCEPT: SR-252 and TC-727.

**The acts.**
- **SR-252 accepted** (`dd4f2e1b6`). The flip armed two requirement-form
  findings the `Drafted` status had exempted (eight `shall`s in one
  requirement; a `shall be reported` with no actor), so `trace.py --strict`
  went red on trunk; the act had been committed without gating on it. Fixed
  by `0e0cc9c2f`: the requirement restated under one `shall`, every
  obligation kept, the report given its actor. Text only: SR-252 stays
  `Accepted` and is owed to the next sitting as a clarity amendment.
- **TC-727** (accepted) waits on LLR-611.
- **The thirty-second sitting's seventeen waiting flips** (LLR-611 to
  LLR-619, TC-728 to TC-735, WI-1121's verdict) were derived once SR-252
  was accepted, flipped and snapshotted in the working tree, and **not
  committed**: `trace.py --strict` then reported LLR-611's rationale using
  "such as" (a form finding) and seven orphan findings, every accepted
  design row that constrains IF-329, IF-330, IF-331 or IF-332 (the
  interfaces WI-1111 minted, owned by CMP-007) failing because no file of
  the owning component states those contracts. The working tree was
  restored; nothing was taken. **Filed as WI-1124:** the four contract
  homes and LLR-611's rationale. Its LLR-611 change voids the thirty-second
  sitting's ACCEPT of LLR-611, which then goes to the next sitting; the
  other sixteen rows keep that ACCEPT while their text is unchanged.

No accepted spine row differs from its recorded copy but SR-252 (the
clarity amendment above). Eighteen spine rows are `Drafted`: LLR-611 to
LLR-619 and TC-727 to TC-735.

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator: an
automated adjudication sitting (queue-drill HANDOFF §3.7), on the
operator's standing ruling for these sittings (HANDOFF §3.6, its first
question: "Yes, run through antigravity cli (agy) model neon high").

**Scope:** the two rows the thirty-second sitting (WI-1121) returned, as
WI-1122 (the specref) answered them, both first acceptances: SR-252 (the
widening rule stated as LLR-611 states it, the skipped-step run among the
no-record conditions, "no starter canary set", the declared fan-out
token, and two clauses the audit matched to LLR-613 and LLR-614) and
TC-727 (parseable fixture code outside a named helper stated and driven).

**Not judged again:** LLR-611 to LLR-619 and TC-728 to TC-735, which the
thirty-second sitting accepted and which wait on SR-252. Their own text is
unchanged since that verdict, which is the rule for taking a flip (HANDOFF
§9: a flip only from the latest verdict that judged the row's current
text). WI-1122 audited SR-252's new text against each of them in both
directions, and its review confirmed the audit; the brief shows them as
SR-252's chain. (WI-1121 judged the thirty-first sitting's accepted rows
again because their parent had changed: a stricter reading than §9's,
which this sitting does not repeat; were it repeated at every return of
the parent, the chain could not close.)

No amendment is owed: no accepted spine row differs from its recorded
copy. The off-spine rows stay owed (IF-312, CMP-006 to CMP-009, and the
`Drafted` interface rows, IF-329 to IF-332 among them); the brief shows
none.

**The act.** If SR-252 is accepted: its flip, then the flips the
thirty-second sitting's verdict derives once its parent is accepted
(LLR-611 to LLR-619, TC-728 to TC-735), with TC-727's if accepted, parent
first, with `trace.py --strict` run after the flips. A returned row stays
`Drafted` and its follow-up is filed.

**How it runs** (HANDOFF §3.7; WI-1121's Deliverable for a single-kind
sitting). The kit's own pieces run on trunk, with the launch by hand: the
brief composed by `adjudicate_brief.compose` through
`scripts/coordinator/compose_lane.py`, the verdict path reserved and the
request bound as the entry point does, one Gemini Neon session at high
effort through the Antigravity CLI in plan mode with a single-kind
preface, its reply kept verbatim and recorded by `record_outcome`, and the
acts `adjudicate_act.compose_act` derives, each snapshot tested read-only
before it is taken. One session, never fanned out (PROCESS.md §6).

## Done-when

- [x] The verdict is recorded beside its binding under
      `docs/reviews/wi-1123-adjudicate-33rd-sitting/`, as the adjudicator returned it,
      and `record_outcome` reads it recorded.
- [ ] The acts `compose_act` derives are taken (this verdict's, then the
      thirty-second sitting's waiting flips once SR-252 is accepted); a row
      an act leaves owed is listed. A refusal of any other kind goes to the
      operator.
- [x] Each RETURN is listed in the Deliverable with its finding, and its
      follow-up is filed or named.
