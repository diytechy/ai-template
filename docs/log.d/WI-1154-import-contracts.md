## 2026-12-12 — WI-1154: a shipped import-contract checker the topology ratchet reads

Deferred open items: none — the work item raised no open decision; the rows it
drafted are owed to a sitting, which is the ordinary path for drafted rows.

Built on the maintenance branch `maint/wi-1154` (base `a8c6e378c`),
planmode single, plan at `docs/plans/WI-1154/plan.md`.

- **Checker:** `project-trajectory/scripts/check_imports.py` (CMP-007), stdlib
  only. Python through `ast`, JS/TS through a token scan with `tsconfig` /
  `jsconfig` `paths`. Cycles always; layers, light modules, forbidden imports
  and independent groups when `docs/import-contracts.toml` is present and
  valid. Exit 2 on a malformed declaration or unknown kind or key, 0 on a
  report, 1 under `--strict` on any finding or file not read. No `--strict`
  step is wired into the kit.
- **Ratchet:** `tests/test_import_layers.py` reads its graph and cycle finder
  from the checker; its own walker and Tarjan are gone, with their two
  complexity-baseline rows. The checker counts the package `__init__.py` an
  import passes through, so the deferred count reads 48 (was 47), at the top
  of the unchanged 14..48 window.
- **Rows:** SR-261 (own SR), LLR-719..724, TC-856..861, all `Drafted` and owed
  to a sitting; IF-144's checker count 18 -> 19. RESYNC_PACK entry written.
- **Owed:** a cross-family review before this merges to `refactor_again`.
