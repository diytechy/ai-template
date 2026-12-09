+++
id = "WI-1137"
title = "An audit critique session that does not complete is refused, an empty answer included, and the shared guard states it"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1135"]
specref = "docs/reviews/wi-1135-adjudicate-39th-sitting/001-ADJUDICATE-9e2744b.md"
buildtier = "medium"
safety_class = "spine"
priority = 7
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-ninth sitting (WI-1135, an independent Claude Opus session),
which accepted SR-253, LLR-628, TC-748 and TC-753 and returned LLR-631: it
launches one critique session, but neither it nor the guard it cites
(LLR-633) states what happens when that session does not complete, so an
empty judgement reads as a clean one; and with the kit's copy of the skill
absent and several agents' copies present, it does not say which is read.
TC-751 (accepted by WI-1131) waits on LLR-631. The rest of SR-253's chain
is accepted.

**Read from the code at filing** (`audit_session.critique`, `audit._judge`,
`session_service.call_succeeded`, `audit_session.skill_text`):
- A session that exits nonzero, times out, or reports an error result is
  already refused: the critique returns a refusal naming the exit (and
  "timed out"), the audit writes the session's text into the bundle beside
  its brief, files nothing, and the part exits 1. No row states it.
- A session that exits 0 with an empty answer (no text but whitespace) is
  not refused: nothing is filed, the audit prints that the part filed
  nothing, and the part exits 0, the same as a clean session that found
  nothing. That is the gap the sitting named.
- An answer with text and no dispositions section is a clean judgement
  that found nothing (the shipped skill: "With no finding, write no
  section"); it stays so.
- The skill copies are read in a fixed order: the kit's copy beside the
  scripts, then the agent copies under the Claude, the generic agents and
  the Gemini skill folders, in that order; the first readable copy is
  carried.

**The answer, settled at filing:**
1. **Code (red first):** an empty answer is refused as a session that did
   not complete, in the same refusal as a failed session ("the session
   returned no answer"), so the part exits 1 and files nothing; the
   session's (empty) text is still written beside its brief. A test per
   outcome (nonzero exit, timeout, reported error, empty answer) asserting
   exit 1, the refusal on standard error, nothing filed and the critique
   file written; an answer with text and no section still exits 0 and
   files nothing (unchanged).
2. **LLR-633** (accepted; the shared guard every judgement half passes
   through): gains the clause, once, for both halves: a session that does
   not complete (it exits nonzero, times out, reports an error or returns
   no answer) is refused with exit 1 and nothing it answered is filed, its
   output kept in the bundle. An amendment (MEANING) for the next sitting.
3. **LLR-631**: cites the shared guard for a session that does not
   complete (no clause of its own), and states the copy order: the kit's
   copy, else the first readable agent copy in the fixed order of the
   Claude, generic agents and Gemini skill folders (in contract terms; no
   paths in the row).
4. **TC-753** (accepted, LLR-633's case): gains the four outcomes, the
   empty answer driven both as an empty string and as whitespace alone,
   each exiting 1, the refusal naming that the session returned no answer
   on standard error, the output written beside the brief, nothing filed.
   An amendment for the next sitting. **TC-751** (accepted, waiting):
   gains, unconditionally (the critique), the copy order with the kit's
   copy absent and several agent copies present (the first in the fixed
   order is carried) and the fallback when an earlier agent copy is
   absent or unreadable; its text changes, so it is named for the sitting
   again as a first acceptance.
5. LLR-632 (accepted, the hats half) is covered by the shared guard and
   not touched.

## Scope answers

- **S1.** One deliverable: a critique session that does not complete is
  refused in both halves, stated once, so the next sitting can accept
  LLR-631 and TC-751 and re-accept LLR-633 and TC-753.
- **S2.** No authority moves: the guard gains one refusal case.
- **S3.** The four outcomes of a session that does not complete, at the
  audit's judgement halves; the edit surface: the critique's success test
  (or the audit's), LLR-631, LLR-633, TC-753 (and TC-751 if it must), their
  tests, and a RESYNC entry for the shipped script. Bounded to supported
  workflows and kit routes (PROCESS.md §6).
- **S4.** `planmode = "none"`: the code facts and the one code change are
  settled above; one cheap test per outcome specifies it.
- **S5.** No new component, interface or row; the critique's outcome gains
  one refusal (an empty answer).
- **S6.** Needs WI-1135 (the verdict).

## Done-when

- [ ] A session that exits nonzero, times out, reports an error or returns
      no answer exits the part 1, files nothing and keeps its output in the
      bundle; the empty answer red first, each case proved by a one-line
      breakage, quoted; an answer with text and no section unchanged.
- [ ] LLR-633 states the refusal once; LLR-631 cites it and states the copy
      order; TC-753 drives the four outcomes and TC-751 the copy order and
      its fallback; under the three row rules, accepted rows text only.
- [ ] The RESYNC entry for the shipped script's change (an empty answer is
      refused) is written and `check_resync` passes.
- [ ] A dry run before the close-out (HANDOFF §9): LLR-631 and TC-751
      flipped with the act's copy, LLR-633 and TC-753 re-accepted, in a
      throwaway clone; `trace.py --strict` clean, quoted.
- [ ] The Deliverable lists the rows owed to one combined sitting (LLR-633
      and TC-753 as amendments; LLR-631 and TC-751 as first acceptances);
      `trace.py --strict` and `check_trajectory.py --strict` pass.
