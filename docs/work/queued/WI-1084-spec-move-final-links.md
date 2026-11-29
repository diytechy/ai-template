+++
id = "WI-1084"
title = "The spec move leaves a link that resolves only from the destination as written, rather than rebasing it too deep"
workstream = "scripts"
specref = "docs/archive/work/complete/WI-1077-trace-gate-word-advisory.md"
sr_refs = ["SR-156"]
needs = []
buildtier = "quick"
safety_class = "ordinary"
priority = 4
planmode = "single"
+++

## Context

Filed on trunk on 2026-11-28 by the queue drill's coordinator, from the
close-outs of the eighth drill session: WI-1077's close-out commit
(`36fe13391`, "its plan link is corrected to the new depth"; its closed
spec, the specref, carries the corrected link) and the builders' reports
behind it.

A closing builder writes the Deliverable before the spec moves from
`docs/work/queued/` to `docs/archive/work/complete/`, one directory
deeper, and naturally writes its links for the final location. The move's
rebase half re-relativises every relative link in the moved file against
its new directory, resolving it from the old one first, without asking
whether it resolved there. A link written for the final location is
broken from the old directory, and the rebase moves it one directory
deeper still, broken from the new one too. Measured on trunk at
`38c34ddcb`: rebasing `../../../plans/WI-1077/plan.md` (right from
`complete/`, wrong from `queued/`) gives `../../../../plans/WI-1077/plan.md`;
rebasing `../../plans/WI-1077/plan.md` (right from `queued/`) gives
`../../../plans/WI-1077/plan.md`, as it should. The commit hook does not run
the link check, so the broken link lands unless the builder runs it by
hand; the drill's briefs now warn of it.

LLR-145 (`Accepted`, SR-156) states the move: "the moved file's own
relative targets are re-relativised against its new directory". Its text
names code (functions, modules and a keyword argument) throughout, so the
amendment this row owes scrubs every name under the row rules.

**Choice settled at filing.** The rebase leaves as written a relative
target that does not resolve from the old directory but does from the new
one; a target that resolves from the old directory is rebased as today,
and one that resolves from neither is rebased as today too (the link check
then reports it). The alternative, a close-out rule that Deliverable links
be written for the spec's current location, leaves the trap for every
closing session and is not taken.

**Coverage bound** (critique, 2026-11-28; PROCESS.md §6, "Review threat
model"): a target resolves from a directory when the path it names exists
on the filesystem the move runs on. The promise covers moves the kit's
routes and its command line make, over links a session writes in a spec.
A link that resolves only through a case-insensitive match or a symbolic
link, a link hand-edited between the check and the move, and a target
created or deleted while the move runs are outside it.

Critiqued 2026-11-28 (Sol and Hydrogen;
`docs/reviews/2026-11-28-scope-critiques/WI-1084.md`): `planmode` is
`single`.

## Done-when

- [ ] Moving a spec whose own relative link resolves only from the
      destination directory leaves that link as written; a link that
      resolves from the source directory is rebased as today, and one that
      resolves from neither is rebased as today. Red first against today's
      rebase of the final-location link; the inbound half is unchanged.
- [ ] Every reader that predicts or recognises the move's rewrites (the
      rebase oracle, and each caller comparing a move's bytes against it)
      agrees with the new rule, so a move's own rewrite is still recognised
      as such.
- [ ] LLR-145 states the rule, amended in text only under the row rules:
      every code name scrubbed and every clause it states kept unless the
      code no longer enforces it; TC-139 states the case and names its test.
      Every act owed is listed for automated adjudication. A RESYNC entry
      names the change.
- [ ] `trace.py --strict` and `check_trajectory --strict` are clean; every
      importer of a changed module runs green.
