<!--
Component: CMP-009

Contracts: IF-039 — the interface seam this directory declares (process.md §8;
row of record in the adopting repo's interfaces registry).

Contract IF-039: the blank registry templates a scaffold is built from: one
    TOML or comma-separated template per tier, each holding an example row,
    copied byte for byte to the project's registry paths

Where the copy lands and when it is skipped is LLR-010's and LLR-011's; the
loaders' example-row rule is LLR-166's.
-->

# `registries/` — the blank forms a scaffold receives

One template per registry tier: the spine (stakeholder needs, system
specifications, design expectations, test cases), the off-spine registries
(interfaces, external, assumptions, components, hats, open items, performance
budgets) and
the optional ones (procurement, assets, repos, work items). They are **forms,
not data** — an adopting repo fills its own copies, and this kit's own filled
instance lives in `docs/requirements/` and `docs/test/`. Every template carries a
`-000` example row that every loader skips, so a fresh scaffold is vacuously
clean; a `*.template.*` file must produce something sensible the moment it is
copied and filled.
