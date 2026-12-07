+++
id = "WI-1120"
title = "The landing step refuses a working tree that differs from the staged tree it records, line endings included"
workstream = "process"
sr_refs = ["SR-252"]
needs = ["WI-1119"]
specref = "project-trajectory/scripts/landing_checks.py"
buildtier = "medium"
safety_class = "gate"
priority = 7
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-07 by the queue drill's coordinator, moved out of
WI-1119 at its scope critique (both critics: a code question does not
belong in a row that only answers a sitting's returns). Found at WI-1111's
landing on 2026-12-07.

**The gap.** The landing step binds its record to the staged tree's
identity but runs the landing suite on the working tree. LLR-615 refuses a
worktree holding unstaged tracked changes before the run, and the step reads
those changes with git's own comparison of working tree and index. That
comparison applies the repository's line-ending normalization first
(`.gitattributes`: `* text=auto eol=lf`), so a working copy that differs
from its staged blob only by line endings reads as unchanged. The suite then
runs on bytes that are not the staged tree's, and the record claims the
staged tree. WI-1111's first landing met it the other way round: a
coordinator edit had written WI-1113's spec with CRLF line endings, the
staged blob was LF, and a test reading the working copy failed
(`test_wi_convert.py`), so the landing was refused for a difference the
record would never show. Had the CRLF copy made a test pass that the LF
blob fails, the record would have claimed a green run for a tree no suite
ran on.

**Also here, from the same landing:** the readability step reported eight
new boolean-literal call sites in the landing module (`kitlib/landing.py`)
that WI-1111 added. They are in the module this row changes.

## Trust

PROCESS.md §3, "When a guard is owed". The landing record is authority over
a landing (SR-252, LLR-615, LLR-616); what the suite ran on decides whether
that authority is honest.

- **Producer.** The landing step alone writes the landing record, after its
  run, naming the staged tree's identity (LLR-615). This row changes what
  the step checks before it runs, not what it writes.
- **Every input state (fail closed).**
  - A tracked file whose working copy's bytes differ from the bytes its
    staged blob checks out to, by content or by line endings alone:
    refused before the run, naming the file, as an unstaged tracked change
    is today. The plan states how the step tells "differs" (for example,
    comparing each tracked path's working bytes, read without filters,
    against what the index's blob checks out to under the repository's
    attributes; or running the suite on an export of the staged tree) and
    argues its cost against a landing run of about 33 minutes.
  - A file git cannot read or compare: refused, naming it (never read as
    unchanged).
  - A file the attributes mark binary or with no line-ending conversion:
    compared byte for byte.
  - An untracked file: unchanged from today (the plan says whether it
    should be, and why).
- **Consumers.** The landing step's pre-run check; the merge slot's landing
  runs the same step (LLR-616), so it inherits the check with no change of
  its own.

## Scope answers

- **S1.** One deliverable: the landing step's suite runs on the bytes the
  record names, or the step refuses. The eight boolean-literal call sites
  are a readability fix in the same module, made in the same review; the
  plan may move them out if they grow.
- **S2.** The landing step's refusal widens (more working trees refused);
  nothing that was refused passes. No new authority.
- **S3.** Coverage is the input states of `## Trust`. A line-ending-only
  difference, a content difference, a binary file, an unreadable file, and
  a clean tree each get a test that fails on a one-line breakage.
- **S4.** `planmode = "single"`: the method of comparison is a design
  choice with a cost, and the adopter's view (a Windows checkout with
  `core.autocrlf = true`) needs stating.
- **S5.** No new component or interface. LLR-615 is amended (its
  unstaged-change refusal states what "differs" means) with TC-731; a new
  row, if the plan argues one, from LLR 624 to 626 and TC 744 to 746. A
  RESYNC entry if the shipped step's refusal changes what an adopter sees.
- **S6.** Needs WI-1119: LLR-615 waits on SR-252, which WI-1119 answers,
  and amending LLR-615 before its first acceptance would void the
  thirty-first sitting's ACCEPT of it.

## Done-when

- [ ] The landing step refuses, before its run and naming the file, a
      tracked file whose working bytes differ from its staged blob's
      checked-out form, line endings included; a clean tree runs as before.
- [ ] Every input state of `## Trust` has a test that fails on a one-line
      breakage, quoted.
- [ ] The eight boolean-literal call sites in the landing module are
      keyword arguments or named constants, and the readability step reports
      none new.
- [ ] LLR-615 and TC-731 amended (text only, under the three row rules)
      and listed in the Deliverable as owed to a sitting; a RESYNC entry if
      the shipped refusal changed.
- [ ] `trace.py --strict` and `check_trajectory.py --strict` pass.
