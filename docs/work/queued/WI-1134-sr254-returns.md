+++
id = "WI-1134"
title = "SR-254's returned rows and LLR-071 answer the thirty-eighth sitting: the held count, the planner failures, the allowlist"
workstream = "requirements"
sr_refs = ["SR-254", "SR-155"]
needs = ["WI-1133"]
specref = "docs/reviews/wi-1133-adjudicate-38th-sitting/001-ADJUDICATE-3118848.md"
buildtier = "medium"
safety_class = "spine"
priority = 6
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-eighth sitting (WI-1133, an independent Claude Opus session),
which judged F-9's rows (WI-1029). It re-accepted LLR-313 and LLR-581,
accepted SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757 and TC-760
(flipped), accepted TC-758 (waiting on LLR-638), left LLR-071's amendment
owed (MEANING, not blessed) and returned five rows. This row carries every
return line and LLR-071's (the specref is the verdict; its two Dispositions
drafts list the same points).

- **LLR-071** (accepted, its amendment unblessed and owed): restore the
  allowlist: the planner, critic and arbiter briefs are built only from the
  allowlisted system-requirement and interface cells, and the planner brief
  alone also from the work item's component context, so any other source
  fails the row; the title and Detail describe the same allowlist.
- **TC-071** (accepted, LLR-071's verifier): its Method and Expected admit
  the component-context block in the planner brief and still hold the
  critic and arbiter briefs to system-requirement and interface content,
  keeping its sentinel case. An amendment for the next sitting.
- **LLR-635:** state which reach makes a component hold one of the work
  item's requirements (as the code counts it: read it, and say whether a
  requirement holds a component it reaches only through a design row below
  it), in words no sibling uses in another sense (LLR-636 says "reaches ...
  itself" for direct reach); state that a component's reached interfaces
  are listed in numeric order of their id numbers.
- **TC-755:** its Expected asserts each reached interface's channel, and its
  holding expectations follow LLR-635. **TC-758** (accepted, waiting on
  LLR-638): if its holding expectations must change to follow LLR-635,
  change them and name it for the sitting again; otherwise leave it.
- **LLR-638:** drop `PERFORMANCE` from `hat_refs` (SR-254 carries it for
  the same bound and reason).
- **LLR-639:** drop `SECURITY` from `hat_refs` (SR-254's, for the same
  inclusion rule; `INTEGRITY-RECOVERABILITY` stays, the sitting held it);
  replace "the dual-plan planner's round ... is not changed" with standing
  obligations: what the planner's brief does when design or component rows,
  the component headers or the contract bodies cannot be read (read the
  code: the planner's slot fill and the gatherer), and that the round
  refuses an unreadable requirement or interface registry before its brief
  is composed if that is what the code does (say which row owns that
  refusal); name in its `constrains` cell the interface rows each brief it
  states rides (the planner's as LLR-071 constrains IF-059, the
  single-plan brief's as LLR-313 constrains IF-288 and IF-289, the worker
  brief's as the row that states the worker brief constrains it), or, where
  no interface row carries a brief, say so in its Rationale naming the row
  that constrains it.
- **TC-759:** renders the planner's brief under each unreadable input
  LLR-639 now states, asserting that outcome; keeps its LLR-313
  single-plan arm and its LLR-071 planner arm.

## Scope answers

- **S1.** One deliverable: every returned row and LLR-071 answered so the
  next sitting can accept LLR-635, LLR-638, LLR-639, TC-755 and TC-759,
  re-accept LLR-071 and TC-071, and take TC-758's waiting flip. The accepted
  rows (SR-254, LLR-636, LLR-637, LLR-640, TC-756, TC-757, TC-760, LLR-313,
  LLR-581) are not touched unless an answer changes what they say; one that
  changes is named for the sitting.
- **S2.** No authority moves: the briefs, the allowlist and the planner's
  refusal are as the code has them; the rows describe them.
- **S3.** The rows above and the tests TC-755, TC-758, TC-759 and TC-071
  name. No code is expected: if the code does not do what a return line
  asks the row to state (the allowlist, the planner brief's failure), stop
  and report rather than change it.
- **S4.** `planmode = "none"`: each return names its change, and the open
  readings (the held count, the planner's failure behaviour, the brief
  interfaces) are read from the code and the registries, not designed.
- **S5.** No new component, interface or row.
- **S6.** Needs WI-1133 (the verdict).

## Done-when

- [ ] LLR-071, LLR-635, LLR-638 and LLR-639 rewritten to their return lines
      under the three row rules (no design row's detail says "shall"; no row
      repeats its parent's hat for the parent's reason).
- [ ] TC-071, TC-755 and TC-759 (and TC-758 if it must follow) state and
      drive the missing cases, each new test or assertion failing on a
      one-line breakage, quoted.
- [ ] A dry run before the close-out (HANDOFF §9): every `Drafted` row of
      SR-254's chain flipped with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted.
- [ ] The Deliverable lists the rows owed to one combined sitting (LLR-071
      and TC-071 as amendments; LLR-635, LLR-638, LLR-639, TC-755 and TC-759
      as first acceptances; TC-758 waiting, or named if its text changed);
      `trace.py --strict` and `check_trajectory.py --strict` pass.
