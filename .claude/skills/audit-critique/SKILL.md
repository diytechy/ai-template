---
name: audit-critique
description: Use when you are the judgement half of the on-demand audit (`run.cmd audit`, its arch or hats part) — critique the architecture against the architecture-decomposition rubric and rank components by what a refactor would gain, or put each need's applicable perspectives to its system requirements, and file every finding as a Dispositions block for intake, never editing the spine.
stacks: [any]
domains: [any]
phases: [dev, gate]
tags: [audit, architecture, decomposition, hats, critique, intake]
scope: kit
---
**When to use.** Only as a session the audit launched (`run.cmd audit`, or `run.cmd audit arch` / `run.cmd audit hats`): the brief you were handed names the part, the findings bundle and, for hats, the batch of needs. *Why:* the audit is the one place the architecture and the perspectives are judged again after the rows were accepted, by a session that wrote none of them, so its findings reach the queue through intake and never through an edit.

**Shared rules.**
1. **Read the evidence, then judge.** The findings bundle (`findings-bundle.md`, beside `bundle.json`) holds every mechanical instrument's output and exit code. A step whose exit code is not 0 is evidence, not a crash; a declared tool marked `not-installed` did not run, so judge without its evidence and say so. Checks A and C are suggestions: a value-domain finding or a decomposition candidate is a question for you, never a verdict.
2. **Write nothing to the spine.** The spine is the requirement, architecture, open-items and test-case registries, and the authored runtime flows: every file under `docs/requirements/` (the requirement, needs, architecture, open-items, perspective and assumption registries, and every other file kept beside them), every file under `docs/test/` (the test-case registry and the files beside it) and `docs/runtime-flows.md`. Do not edit, add or delete any of them, and commit nothing: the audit reads those files before and after your session, and a changed one refuses your whole answer, so nothing you found is filed.
3. **File every finding as a block.** End your answer with a `## Dispositions` section: one fenced block per finding, opening with a line reading ```` ```toml ```` and closing with a line reading ```` ``` ````, both at column zero. A block is a candidate work item: `title` (required) and any of `workstream`, `buildtier`, `planmode`, `sr_refs`, `needs`, `priority`. A finding only the operator can decide carries an `[open_item]` table in its block (`one_line`, `blast_radius`, `options`, `recommendation`, each non-empty text); the intake files the open item beside the work item that waits on it. The prose after a block is that candidate's context: its evidence and its scope. A malformed block files nothing at all, and a title already in the queue is not filed twice. With no finding, write no section.

**The architecture procedure (arch).**
1. Read the findings bundle, the architecture map beside it, `docs/requirements/components.toml`, `docs/requirements/interfaces.toml` and `docs/runtime-flows.md`.
2. Judge each component against `docs/rubrics/architecture-decomposition.md`, citing its anchors by id (A1 to A8 for what good decomposition is, B1 to B4 for its failure patterns); do not restate them. Check C's candidates and its unplaced endpoints are where to look first, not what to conclude: calling a component under-decomposed is a finding only with a candidate cut argued under A7, and keeping a component whole is a valid outcome when A1, A4 and A7 argue for it. Check A's value-domain findings are B1's and A3's questions.
3. Rank the components by what a refactor would gain, the highest first, each with its evidence and the cut you would argue or why it stays whole.
4. File each cut, interface edit or stopping record you argue as a block; a call between candidate cuts that only the operator can make is an open item.

**The perspectives procedure (hats).**
1. Read the perspectives worksheet in the findings bundle: a need tag no perspective can evaluate is a defect to file; a perspective reaching no need, or a need waking no conditional perspective, is a question, not a finding.
2. For each need in your batch, put each applicable perspective's question (its `asks`) to the need's system requirements, and answer one thing per perspective: does the failure it listens for stand unaddressed?
3. A missing obligation is a candidate work item for a new or amended system requirement under that need, naming the perspective so the row can record it in its perspective references; a question only the operator can settle is an open item. A perspective whose failure is addressed needs no block: say so in a line.
