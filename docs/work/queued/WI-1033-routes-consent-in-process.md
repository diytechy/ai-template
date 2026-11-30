+++
id = "WI-1033"
title = "Model routes and routing consent move into docs/process.toml, and coordinator tools read each role's model from them"
workstream = "process"
sr_refs = ["SR-040", "SR-154", "SR-148"]
needs = ["WI-1032"]
specref = "docs/plans/2026-10-11-review-churn/README.md#10-one-configuration-file-in-toml"
buildtier = "strong"
safety_class = "spine"
priority = 4
supersedes = "WI-1034"
+++

## Context

Filed on trunk on 2026-11-21 so the review-churn plan's phase 3 is not lost
(queue-drill hand-off §3.3 N2). This is item 10's step 5, ruled 2026-10-11.
Its rulings-section clarifications include revision 8's "no consent means
no managed loop" and `agents-enabled` as an ordered route array.

Today:

- `docs/agents.toml` (147 lines; template 86) holds one `[agent.<ID>]`
  table per model and route pair, plus `[account.<ID>]` tables, as
  IF-045's contract.
- `docs/agents-enabled` is an ordered pool of route ids, with optional
  per-phase weights and an `@ACCOUNT` suffix, validated by `agent_route.py`.
  An absent or empty pool silently falls back to the single-model
  `[agent-loop]` path.
- `[agent-loop]` (`model`, `model-map`) lands in `process.toml` with WI-1032.
- This repo's coordinator tools hard-code each role's model.
  `scripts/coordinator/codex_call.py` maps `REVIEW-A` and `CRITIQUE` to
  `OPENAI-SOL` and `AUTHOR` to `OPENAI-TERRA` in `ROLE_ROUTES`, and only a
  per-call `--route` overrides it. The ruling says these tools read their
  models from the routes. It meets the operator's expectation of 2026-11-21
  that the authoring model "would just be configurable".
- 11 scripts read `agents-enabled` and 11 read `agents.toml`.

Settled here:

- **Routes become `process.toml` tables** under the schema of WI-1031. Their
  triple-quoted notes strings stay, since the shape rule is gone.
- **Consent becomes a setting** that keeps its meaning exactly: an ordered
  TOML array of tables, each an `id` with optional per-phase weights and an
  account. It is validated as `agent_route.py` validates today.
- **No consent, no managed loop.** `[agent-loop]` retires into the routes,
  and with it the fallback. The loop refuses to launch with an empty or
  absent pool, naming the setting. A one-model setup is a pool of one
  route. The template ships the pool empty.
- **The coordinator's role defaults come from the routes:** a setting maps
  each coordinator role to a route id, and `codex_call.py` reads it. `--route`
  stays as the per-call override.
- **This repository declares the coordinator's actual reviewer routes**
  (operator, 2026-11-29, queue-drill HANDOFF §3.8): Gemini Neon at low
  effort for prose and documentation reviews and Gemini Neon at high effort
  for adjudication sittings, both through the Antigravity CLI (`agy`), and
  GPT-6 Luna through opencode-go (`opencode-go/gpt-6-luna --variant low`)
  as the stand-in when Sol's usage is spent; Sol stays the code reviewer.
  The role setting maps each coordinator role (code review, prose review,
  critique, adjudication, author) to one of them, so a sitting launches
  through the kit rather than by hand (HANDOFF §3.7). Both CLIs take the
  prompt as an argument rather than on stdin, and the drill runs them on a
  self-contained brief read by file reference from a scratch directory
  (`agy -p "Read the file ..." --mode plan`); where IF-045's `cmd_template`
  contract has no such delivery, the lane adds it rather than putting a
  large prompt on the command line. Registering the routes in the enabled
  pool is the operator's consent, given by this ruling for this repository
  only; the template's pool stays empty.
- **IF-045's contract body moves with the tables.** WI-1025 put the
  `Contract IF-045:` body in `agents.toml`'s header; deleting the file moves
  that body to the new carrier, so it still has one home.
- **The rows and documents naming `agents.toml` or `agents-enabled` change
  in this lane** (WI-1034 folded in; operator, 2026-11-29, HANDOFF §3.8),
  as WI-1032 does for `stack.ini`: counted at WI-1034's filing, 1 SR, 3
  LLRs and 3 IF rows name one of the two files (recount at the build); an
  LLR or TC row names the `process.toml` table, an SR or IF row names no
  file, an `Accepted` row changes text only and its act goes to an
  adjudication sitting, and live instruction documents are updated.
- Adopters migrate by this row's own RESYNC entry, applied by an LLM; no
  new migrator.

## Done-when

- [ ] `agents.toml`'s tables and `agents-enabled`'s pool live in
      `process.toml` and its template, under WI-1031's schema. Both old
      files are deleted and refused by name when present.
- [ ] Every reader of either file reads the new home. `agent_route.py`'s
      validation and IF-045's contract hold for the new carrier: the
      interface row moves to it, and the row stays `Drafted`.
- [ ] `[agent-loop]` is gone. The loop refuses an empty or absent pool by
      the setting's name, and a test shows it.
- [ ] `codex_call.py` takes each role's default route from the setting, and
      a test changes the setting and sees the route follow.
- [ ] This repository's routes include the `agy` Neon low and Neon high
      routes and the opencode-go Luna route, each launched on a brief by
      file reference; the role setting maps prose review to Neon low,
      adjudication to Neon high and code review to Sol, with Luna named as
      Sol's stand-in. A test launches each new route's command shape against
      a stub CLI and sees the brief delivered by file, not on the command
      line.
- [ ] Every spine row naming `agents.toml` or `agents-enabled`, recounted at
      the build, names the new home or no file; `trace.py --strict` stays
      clean; the Deliverable lists each amended row and the acts owed.
- [ ] `RESYNC_PACK.md` carries this row's entry.
