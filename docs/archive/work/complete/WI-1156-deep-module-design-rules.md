+++
id = "WI-1156"
title = "deep-module-design gains the deletion test, the Rule of Three, proving equivalence, recording forks, independent repositories, and the finder's triage"
workstream = "process"
sr_refs = []
needs = ["~WI-1152"]
specref = ""
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Deliverable

Built on `maint/wi-1156`, cut from `claude_online` at `dd8359270` (which
holds WI-1152's shipped finder), by one builder with the commit hooks on.
`planmode = "none"`: prose only, no plan file, no spine id minted, no status
moved, no snapshot taken, no decisions record needed.

- `0822aadef`: the skill text, its regenerated index row and fan-out copies,
  the RESYNC entry.
- The commit after it: this close-out. Its `specref` is cleared at close
  (R-F); the spec of record,
  `docs/specs/modularity-port.md#wi-1156-five-rules-in-deep-module-design`,
  stays live while WI-1153 and WI-1157 are open.

**Done-when 1: the five rules and the triage.**
`project-trajectory/skills/deep-module-design/SKILL.md` gains, each in two
or three sentences: the deletion test (procedure step 2); the Rule of Three
(step 6, which now carries the "never fuse them behind a mode flag to lower a
count" clause step 5, the shared step, held); and, after the procedure, the
triage of a finding of `scripts/check_duplicates.py` (consolidate, record as
reviewed through `--emit-suppressions` into `docs/duplicates-reviewed.toml`,
record as a fork, add a `[[rule]]` to `docs/duplicates-rules.toml`), proving
equivalence before deleting a duplicate, recording an intentional fork
(`fork = true` in the finder's reviewed file) and asking before merging it,
and repositories staying independent. The 0→A→B idea is not restated: step 5
links [`PROCESS.md` §3](../../../../project-trajectory/PROCESS.md) as
`../../../project-trajectory/PROCESS.md`, which resolves from the source and
from both fan-out copies. PROCESS.md states none of the other five rules, so
the skill states them. The description now also names triaging a duplicate
finding. The skill is 4,211 bytes (was 2,337).

**Done-when 2: index, copies, check.** `skills/INDEX.csv` regenerated
(`gen_skills_index.py --skills project-trajectory/skills`), the `.claude/` and
`.agents/` copies refreshed by `bootstrap.py --dest . --sync`.
`gen_skills_index.py --skills project-trajectory/skills --check`: `OK - 34
skill(s), index fresh.`; `--check-agents`: `OK - 24 per-agent skill copy(ies)
match source.` Breakages run and restored: one copy changed by a byte gives
`STALE - ... .claude/skills/deep-module-design/SKILL.md: bytes differ from
source`; the link written `../../PROCESS.md` in source and copies gives
`LINK - .claude/skills/deep-module-design/SKILL.md: link '../../PROCESS.md'
names no file from this copy` (exit 1), which is why the link is
root-relative.

**Done-when 3: RESYNC.** The entry `deep-module-design gains the deletion
test, the Rule of Three, proving equivalence, recording forks, independent
repositories and the duplicate finder's triage [since dd8359270]` names each
rule, the triage's four answers, the renumbered steps and the changed index
row.

**Checks.** `tests/test_skills_frontmatter.py tests/test_skills_index.py
tests/test_skill_materialization.py tests/test_dogfood_sync.py`: `201 passed,
1 skipped`; `tests/test_resync_pack.py`: `12 passed`. `trace.py --strict`
exit 0 (`orphans=0 integrity=0`); `check_trajectory.py --strict` clean.
`run_menu.py iterate`: trace, check_trajectory, check_docs and its tests
(`181 passed`) ok; its `check_resync.py` lint refused, because this box's
local `refactor_again` sits at `956e3f678`, behind the branch base, so the
check measures from there and reads WI-1152, WI-1154, WI-1155 and WI-1012's
landed entries as unanchored. In a scratch clone with `refactor_again` at
`dd8359270` and this change applied, it reads `OK, 1 shipped path(s)
changed; entry anchored at dd83592709b7...`.

**Owed to a sitting:** none. No accepted row was amended.

**Review.** The Opus review approved with three MINOR findings, all fixed in
the review-fixes commit: step 6 now makes a shared reason to change the
trigger and the third occurrence only the prompt to look for it (the
specref's words read "extract on the third occurrence, or on proof"; the
skill departs from them on purpose, since a third look-alike with its own
reason to change is still not one behaviour); the fork entry carries its
mark and reason in place of its digests, since the finder reports an entry
holding both; and the Done-when boxes are ticked. Its NIT, that step 7
restates PROCESS.md section 3's "a structural move is its own commit"
rather than linking it, predates this change and is left for a later item.

Reviewed by an independent Claude Opus session only (cloud: no agy/Codex); a
cross-family review is still owed before this merges to refactor_again.

## Context

Filed on trunk on 2026-12-11 at the operator's word. `deep-module-design`
holds the kit's design rules. Five rules the compared tooling used are
missing, and the effort doc's section for this row states each:

- the deletion test;
- the Rule of Three;
- proving equivalence before deleting a duplicate;
- recording an intentional fork and asking before merging it;
- repositories staying independent.

The skill also gains the finder's triage. The skill's own voice and length
discipline apply. Link to PROCESS.md §3 where a rule is already stated there;
never restate it.

## Scope answers

- **S1.** One deliverable: the skill text, source and fan-out copies.
- **S2.** No authority moves.
- **S3.** Prose only: no input space.
- **S4.** `planmode = "none"`: a text change a reader checks directly.
- **S5.** No architectural delta.
- **S6.** A soft edge on WI-1152: the fork rule and the triage name the finder's
  reviewed file. Landing first, they name it as the finder's, and WI-1152's
  close makes the name live.
- **S7.** Nothing beyond the five rules and the triage.

Critiqued 2026-12-11 (Sol low and Hydrogen high both APPROVE, no findings;
`docs/reviews/2026-12-11-scope-critiques/modularity-port.md`).

## Done-when

- [x] The five rules and the triage are in the skill, each in a few
      sentences, linking PROCESS.md §3 where it already states the idea.
- [x] The skills index and the fan-out copies are regenerated, and the skills
      check passes.
- [x] The RESYNC entry names the new rules.
