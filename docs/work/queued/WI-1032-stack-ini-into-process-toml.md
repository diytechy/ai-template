+++
id = "WI-1032"
title = "docs/stack.ini's settings move into docs/process.toml, and a repository still holding docs/stack.ini is refused by name"
workstream = "process"
sr_refs = ["SR-031", "SR-046", "SR-138"]
needs = ["WI-1031"]
specref = "docs/plans/2026-10-11-review-churn/README.md#10-one-configuration-file-in-toml"
buildtier = "strong"
safety_class = "spine"
priority = 4
supersedes = "WI-1034"
+++

## Context

Filed on trunk on 2026-11-21 so the review-churn plan's phase 3 is not lost
(queue-drill hand-off §3.3 N2). This is item 10's step 4, ruled 2026-10-11:
one configuration file, in TOML, in `docs/process.toml`.

Today `docs/stack.ini` is 1,395 lines, about 98 of them settings, in 20
sections: `[paths]` `[product]` `[tiers]` `[smoke-budget]` `[ci-tiers]`
`[coverage]`, the `[step:*]` gates, `[dupes-census]` `[readability]`
`[arch-map]` `[generated]` `[agent-loop]` `[run]` `[check-suites]`.
`[smoke-budget]` runs from line 82 to line 1036, almost all of it a history
log of past budget stamps. One reader parses the file (`kitlib/config.py`'s
`read_stack_ini`, from WI-915), and 38 scripts reach it through that reader.
67 test files and 12 shipped kit docs name the file. (Counts at filing.
Since WI-1113, 2026-12-07, `[smoke-budget]` is retired, its keys, budget
step and history gone from `docs/stack.ini`, kept in git at `c1c09f8e3`:
re-count at claim.)

Settled here, so the lane does not re-argue them:

- **The TOML shape follows the plan's fit notes.** `[step:smoke]` becomes
  `[step.smoke]`, `smoke` plus `smoke.desc` becomes `[run.smoke]` with
  `command` and `desc`, `[generated]` path keys are quoted, Windows paths
  use literal strings, and packed lists become arrays. INI key case-folding
  goes, so each reader's key case, which WI-915 kept, is fixed in the schema.
- **`[agent-loop]` moves unchanged.** It lands as `[agent-loop]` in
  `process.toml`, and WI-1033 retires it into the routes. That keeps this
  row landable on its own.
- **The history log is gone.** WI-1113 retired `[smoke-budget]` with its
  history (in git at `c1c09f8e3`), so nothing moves and no stamp is kept.
- **No dual read.** Readers use only the new home. A repository that still
  holds `docs/stack.ini` is refused by name, pointing at the RESYNC entry.
  An unmigrated file is never silently ignored.
- **Adopters migrate by the RESYNC entry, applied by an LLM;** no new
  migrator is built (the ruling). The existing `bootstrap.py --migrate-config`
  may stay. Gilbert, Finance-Auditor and NotHomeWrecker carry small
  `stack.ini` files: paths, product, tiers, coverage, `arch-map` and a few
  `[step:*]` gates.
- **The rows and documents naming `stack.ini` change in this lane**
  (WI-1034 folded in; operator, 2026-11-29, queue-drill HANDOFF §3.8), so no
  accepted row names a deleted file after the merge. Counted at WI-1034's
  filing (each row's text and cells, `-000` examples excluded): 3 SRs, 16
  LLRs, 6 TCs and 5 IF rows name `stack.ini`; recount at the build. An LLR
  or TC row names the new home, the `process.toml` table and key (item 5's
  ruling admits a shipped boundary file there). An SR or IF row names no
  file: its mention is reworded to the setting's meaning; where WI-1028
  (F-8) has already removed it, nothing is left to do. An `Accepted` row
  changes text only and drifts; its act goes to an adjudication sitting
  (HANDOFF §3.3 N4), and no status moves in this lane. Live documents
  outside `docs/archive/`, `docs/plans/` and dated hand-offs are updated
  where they give instructions; historical records are left as written.

## Done-when

- [ ] Every `stack.ini` setting has a home in `process.toml` and in its
      template, declared in WI-1031's schema. Adopter-declared `[step.*]`
      and `[run.*]` tables are open tables with a fixed per-entry shape.
- [ ] `kitlib/config.py`'s reader reads the new tables. No script reads
      `stack.ini`, and none imports `configparser`. A characterization test,
      committed first, pins every reader's outcome before and after.
- [ ] A repository holding `docs/stack.ini` is refused by name, with the
      RESYNC entry's pointer.
- [ ] `stack.ini.template` and `docs/stack.ini` are deleted. `bootstrap`
      scaffolds the new tables, and `test_dogfood_sync` checks them.
- [ ] `RESYNC_PACK.md` carries this row's own entry, saying what moves where.
      The shipped docs naming the file are updated (`ADOPTING.md`,
      `PROCESS.md`, `PROCESS_OPTIONS.md`, `GLOSSARY.md`, the READMEs,
      `KICKOFF_PROMPT.md`, `prompts/worker.template.md`, the
      `session-protocol` skill), and this repo's `CLAUDE.md` with its
      byte-budget delta reported.
- [ ] Every spine row naming `stack.ini`, recounted at the build, names the
      new home or no file, by the rule above; `trace.py --strict` stays
      clean; the generated references (`docs/cli-reference.md`,
      `docs/interface-reference.md`) regenerate; the Deliverable lists each
      amended row and the acts owed to the sitting.
