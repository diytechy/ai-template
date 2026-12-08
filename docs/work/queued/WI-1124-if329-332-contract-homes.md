+++
id = "WI-1124"
title = "IF-329 to IF-332 get their contract homes in their owner's files, and LLR-611's rationale names its examples closed"
workstream = "requirements"
sr_refs = ["SR-252"]
needs = ["WI-1123", "WI-1120"]
specref = "docs/archive/work/complete/WI-1123-adjudicate-33rd-sitting.md"
buildtier = "medium"
safety_class = "spine"
priority = 9
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator at the close
of the thirty-third sitting (WI-1123; its Deliverable is the specref). That
sitting accepted SR-252, flipped `dd4f2e1b6`. The thirty-second sitting
(WI-1121) had accepted LLR-611 to LLR-619 and TC-728 to TC-735, waiting on
SR-252. Their flips were derived, taken in the working tree and **not
committed**: `trace.py --strict` then reported eight findings that the
`Drafted` status had exempted.

- **Seven orphan findings.** LLR-613, LLR-615, LLR-616, LLR-617, LLR-618 and
  LLR-619 constrain IF-329, IF-330, IF-331 or IF-332, the interfaces WI-1111
  minted, owned by CMP-007. No file of CMP-007 states those contracts: the
  kit's other interfaces carry a `Contracts:` line and a `Contract IF-NNN:`
  block in the module docstring of a file in the owning component (for
  example IF-303 and IF-304 in the adoption-record script). The check that
  reports it is the contract hand-over (F-5, WI-1025), which judges only
  accepted design rows.
- **One form finding.** LLR-611's `rationale` uses "such as", which leaves
  its scope open.

## Scope answers

- **S1.** Two deliverables, kept together by decision (both are needed
  before the waiting flips can be taken with `trace.py --strict` green, and
  one sitting follows them): (1) the four contract homes, (2) LLR-611's
  rationale. Commit order: the contracts first, then the rationale, then the
  close-out.
- **S2.** No behaviour change: contract blocks are docstring text, and
  LLR-611's rationale is row text. A comment-only RESYNC entry covers the
  shipped files' docstrings.
- **S3.** The four contracts, each stated once, in the CMP-007 file that
  reads and writes it (read off the code at filing, 2026-12-07):
  **IF-329** (the canary list file) in the shipped iterate step,
  `project-trajectory/scripts/iterate_checks.py`, which reads and checks
  it; **IF-330** (the landing record file), **IF-331** (the escape log file)
  and **IF-332** (the landing module's call seam the merge slot uses) in
  `project-trajectory/scripts/kitlib/landing.py`, which writes and reads
  the record and the log and answers that call. Each body is the interface
  row's own `data` text, checked clause by clause against the code (a
  clause the code does not do is reported, not written); the cell writer
  (`trace.py --regen-forms`) is run if the hand-over asks for it. LLR-611's
  rationale: the examples enumerated or cut, its meaning kept.
- **S4.** `planmode = "none"`: each finding's file and fix is named in S3,
  and the contract bodies are the interface rows' own text; the review
  checks each body against the code. If a body cannot be stated true to
  the code without changing an interface row, stop and report.
- **S5.** No new component, interface or spine row. LLR-611's text changes,
  which voids the thirty-second sitting's ACCEPT of it: LLR-611 goes to the
  next sitting as a first acceptance. LLR-612 to LLR-619 and TC-728 to
  TC-735 keep that ACCEPT (their text unchanged); no other row's text may
  change. If a contract cannot be homed without changing a design row's
  text, stop and report.
- **S6.** Needs WI-1123 (SR-252 accepted) and WI-1120 (it changes the
  landing module where three of the contracts go; build on top of it).

## Done-when

- [ ] IF-329, IF-330, IF-331 and IF-332 each have a contract block in one
      file of CMP-007, its body true to the code; the module's `Contracts:`
      line names it.
- [ ] LLR-611's rationale names no open "such as"; its meaning is unchanged.
- [ ] With LLR-611 to LLR-619 and TC-728 to TC-735 flipped in a scratch
      copy of the branch's registries (never committed), `trace.py --strict`
      reports no finding; the flipped copy is discarded and the command and
      result quoted.
- [ ] A comment-only RESYNC entry for the shipped docstrings;
      `trace.py --strict` and `check_trajectory.py --strict` pass; the
      Deliverable lists LLR-611 as owed to the next sitting.
