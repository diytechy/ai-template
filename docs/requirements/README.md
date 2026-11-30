<!--
Component: CMP-006

Contracts: IF-021, IF-033, IF-034, IF-051, IF-059 — the interface seams this
directory declares (process.md §8; rows of record in interfaces.toml).

Contract IF-021: the requirement spine: one id-keyed TOML file per tier, one
    table per row inside the tier's table, the row's id its table key; a
    reference cell a typed array; an unset cell an absent key
Contract IF-033: the spine registries read as the source of a typed-concept
    export
Contract IF-034: the registries read as the release checklist's source
Contract IF-051: the requirement registries read as maturity evidence: each
    system-requirement, design-row and test-case row's status, and each need's
    status, or under the markdown carrier the section holding it

Which rung the statuses decide, and what an absent registry answers, is
LLR-393's.

Contract IF-059: the two registries a planning brief embeds: each system
    requirement's id, title and requirement text; each interface row's id,
    owner, far side (its requestors and consumers), channel and data

What the briefs embed, and what they never reach, is LLR-071's. Each cell is
written as a link list, never as narrative, because a planner takes it as
authority.
-->

# `docs/requirements/` — the requirement spine and its off-spine registries

One id-keyed TOML file per tier, hand-authored and machine-read. The spine is
[`stakeholder-needs.toml`](stakeholder-needs.toml) →
[`system-requirements.toml`](system-requirements.toml) →
[`low-level-requirements.toml`](low-level-requirements.toml), verified by the
test cases in [`../test/`](../test/). Beside it sit the off-spine registries:
the system frame ([`external.toml`](external.toml)), the domain assumptions
and the test surrogates ([`assumptions.toml`](assumptions.toml)), the seams
([`interfaces.toml`](interfaces.toml)), the components
([`components.toml`](components.toml) and its derived counterpart), the
perspectives ([`hats.toml`](hats.toml)), the operator decisions
([`open-items.toml`](open-items.toml)) and the performance budgets
([`performance-budgets.csv`](performance-budgets.csv)). Every row's id is the
table key, so a duplicate id cannot be written; a `-000` row is a permanent
inert example. What each field means and which check enforces it is in
[the registry machinery reference](../registry-machinery-reference.md).
