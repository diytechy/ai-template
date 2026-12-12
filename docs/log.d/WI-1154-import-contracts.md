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
- **Review round 1 (Opus, cloud):** every finding adopted and fixed
  test-first. MAJOR: a UTF-8 byte-order mark hid a JS/TS file's first import
  and broke a BOM `tsconfig.json`; sources, configs and the declaration now
  decode as `utf-8-sig` (Python already parsed bytes; now pinned). MINOR: a
  `--contracts` path naming no file fell back to cycles only; it now exits 2
  naming the path, and the absent default still means cycles only. MINOR: `/`
  after a block's `}` was read as division, so a regex with a quote or
  backtick opened a string to end of file and dropped later imports; a block's
  `}` now lets a regex start, and a string, template or block comment still
  open at end of file makes the file a file not read. NITs: a literal
  `--contracts` help (the CLI reference's Help cell was empty), U+FFFF written
  as an escape, `Implements: LLR-724` dropped from `python_graph` and
  `strongly_connected`. LLR-719..721 and TC-856..859 amended (Drafted).
- **Owed:** a cross-family review before this merges to `refactor_again`.
