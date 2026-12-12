+++
id = "WI-1154"
title = "A shipped import-contract checker (cycles, layers, light modules, forbidden imports, independent groups) that the kit's own topology ratchet reads"
workstream = "process"
sr_refs = ["SR-159", "SR-216", "SR-261"]
needs = []
specref = ""
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1154` (base `a8c6e378c`), planmode
single; plan at `docs/plans/WI-1154/plan.md`.

**What shipped**

- `project-trajectory/scripts/check_imports.py` (CMP-007, beside
  `check_complexity.py`; stdlib only). Python graph through `ast`, function
  bodies counted only when `function_body_imports = true`; JS/TS graph through
  a token scan (strings, comments, templates and regex literals skipped,
  type-only imports and dynamic `import()` not edges, `tsconfig`/`jsconfig`
  `paths` resolved with and without `baseUrl`, a key without `*` matched
  exactly). Cycles are always reported; layers, light modules, forbidden
  imports and independent groups are reported when
  `docs/import-contracts.toml` is present and valid. A malformed declaration,
  or an unknown kind or key, exits 2 naming the error; a report exits 0;
  `--strict` exits 1 on any finding or file not read. The kit wires no
  `--strict` step.
- `tests/test_import_layers.py` reads its graph and its cycle finder from the
  checker; its own walker and Tarjan are deleted (their two rows leave
  `docs/complexity-baseline`). Its baseline is unchanged: no cycle, no
  intra-cycle edge, deferred window 14..48. The checker also counts the
  package `__init__.py` an import passes through (28 new edges to
  `kitlib/__init__.py`, one of them in a function body), so the deferred count
  reads 48 (was 47), at the top of the window; no stamp moved.
- Shipped through the bootstrap manifest (SR-261), listed in the kit README;
  RESYNC_PACK §4 entry anchored `[since a8c6e378c]`; the checker census
  covers it and IF-144's checker count reads 19.
- Rows: own SR-261 rather than extending SR-159 or SR-216 (the checker is a new
  shipped tool with its own contract; SR-159 and SR-216 stay as the kit's
  own ratchets); LLR-719..724; TC-856..861; no IF row (the checker is called
  only from the command line and from one test). Evidence regenerated, ids
  bumped. The WI now also cites SR-261.
- SpecRef cleared at close. Its section of the shared effort doc
  `docs/specs/modularity-port.md` stays live, because WI-1152, WI-1153 and
  WI-1155 to WI-1157 still cite that doc; it archives when the last of them
  closes.

**Commits**

- `fb13f64a0` plan: WI-1154 module-level import contracts (planmode single)
- `4c2c37c4e` feat: WI-1154 shipped import-contract checker; the topology
  ratchet reads its graph
- the close-out commit that carries this section

**Tests** (`python3 -m pytest`, no `-n`)

- `tests/test_check_imports.py` + `tests/test_import_layers.py`:
  `47 passed`.
- Importers and whole-tree tests (check_imports, import_layers,
  kitlib_station, changed_selection, loop_order, module_size_ratchet,
  dogfood_sync, complexity_ratchet, checker_census, checker_census_driven,
  bootstrap, mapping_purpose, component_headers, components_registry,
  registry_checks, resync_pack): `1 failed, 418 passed, 3 skipped`. The one
  failure is `test_every_anchor_names_a_commit_that_really_exists`, which
  fails because this clone is shallow (older anchors such as `3ea00aa5` are
  not in it); this entry's anchor resolves.
- `run_menu.py iterate`: `48 failed, 2284 passed, 75 skipped`. One failure
  was this change's (`test_kitlib_station` imported `_internal_modules`,
  restored). The other 47 also fail on a clone of the base commit (ruff
  absent, `run.command`/`check.sh` under `sh`, git worktree fixtures, the
  shallow clone, no local `refactor_again` for `check_resync`).
- `check_complexity.py --mode enforce`: `OK - 163 row(s) over 15, unchanged
  from baseline.`; `trace.py --strict` exit 0; `check_trajectory.py --strict`
  clean.

**One-line breakages** (each run, each restored byte for byte; 47 tests)

- layers: `if high is not None and high < low:` -> `8 failed, 39 passed`
- ignore pairs: matching the ignore target against `src` -> `7 failed`
- light (transitive): walking no successors -> `8 failed`
- forbidden external: reading `to` for external targets -> `7 failed`
- independence: `not in (None, mine)` flipped to `in` -> `8 failed`
- cycles: `strongly_connected({})` -> `9 failed`
- unknown key accepted (`continue`) -> `1 failed`
  (`...unknown key 'modlues'`)
- `--strict` ignoring unread files -> `4 failed`
- an unparsable declaration read as absent -> `1 failed`
- absent declaration counting function bodies -> `1 failed`
  (`test_function_body_imports_count_only_when_declared`)
- own folder inside a package -> `2 failed`
  (`test_inside_a_package_import_json_is_the_stdlib`)
- ancestor `__init__` dropped -> `9 failed`
  (`test_a_light_module_leaking_through_an_ancestor_init_is_found` among them)
- strings not skipped -> `6 failed`
  (`test_an_import_inside_a_string_comment_template_or_regex_is_no_edge`)
- type-only clause, type-only brace list, dynamic `import(` -> `1 failed` each
  (`test_type_only_lists_and_dynamic_import_are_not_edges`)
- `paths` base forced to `.` -> `1 failed`
  (`test_tsconfig_paths_resolve_with_baseurl`)
- a key without `*` matched as a prefix, unset `baseUrl` read as `.` ->
  `1 failed` each
  (`test_tsconfig_paths_resolve_without_baseurl_and_an_exact_key_matches_exactly`)
- function bodies not walked -> `3 failed`
  (`test_the_graph_sees_imports_inside_function_bodies` among them)

**Rows owed to a sitting** (all new, `Drafted`): SR-261, LLR-719, LLR-720,
LLR-721, LLR-722, LLR-723, LLR-724, TC-856, TC-857, TC-858, TC-859, TC-860,
TC-861. No `Accepted` row was amended (IF-144, whose count moved, is
`Drafted`).

**Review round 1 (Opus, cloud)** — an independent Claude Opus review; the
coordinator adopted every finding. Each fix went in test-first, and each test
was proved by a one-line breakage (quoted).

- **MAJOR — a UTF-8 byte-order mark.** A JS/TS file opening with a BOM lost
  its first import, and a BOM in `tsconfig.json` broke `json.loads`. Fix:
  sources, path-alias configs and the declaration decode as `utf-8-sig`;
  Python already parses from bytes, which drops a BOM, now pinned by a test.
  Tests: `test_a_byte_order_mark_hides_no_import_and_breaks_no_tsconfig`
  (source decoded `utf-8` -> `assert {'app/x.ts': 'module'} == ...`; config
  decoded `utf-8` -> `assert {'b.ts': 'module'} == ...`),
  `test_a_declaration_with_a_byte_order_mark_is_read` (`assert 2 == 0`),
  `test_a_python_file_opening_with_a_byte_order_mark_keeps_its_first_import`
  (parsing the decoded text -> `assert {} == {'b.py': 'module'}`).
- **MINOR — a named `--contracts` file that is missing.** It fell back to
  cycles only, so a mistyped gate path disarmed the gate. Fix: a `--contracts`
  path naming no file exits 2 naming it; the absent default path still means
  cycles only. Test: `test_contracts_naming_a_missing_file_is_refused_with_exit_2`
  (both cases; check removed -> `assert 0 == 2`, `2 failed`).
- **MINOR — `/` after `}`.** It was always read as division, so a regular
  expression holding a quote or backtick after a block opened a string or
  template to end of file, silently dropping later imports. Fix: a `}` that
  closes a block (its `{` follows `)`, `{`, `}`, `;`, `=>`, a name other than
  an operator keyword, or nothing) lets a regular expression start; one that
  closes an object literal divides. And a string, template or block comment
  still open at end of file now makes the file a file not read, naming what is
  open and its line, so `--strict` catches any case the heuristic misses.
  Tests: `test_a_regex_after_a_block_is_a_regex_and_a_slash_after_an_object_divides`
  (`}` always divides -> `assert {} == ...`; `}` never divides ->
  `assert {'c.js': 'module'} == ...`); three new cases of
  `test_a_file_not_read_is_a_notice_and_fails_strict` (open template and
  string not raised -> `2 failed`; open block comment -> `1 failed`).
- **NIT — empty Help cell.** The `--contracts` help was built with
  `.format()`, which the CLI-reference generator reads as empty. Fix: a
  literal help string; `docs/cli-reference.md` regenerated.
- **NIT — a literal U+FFFF in the source bytes** of the identifier pattern.
  Fix: written as the escape `\uffff`.
- **NIT — `Implements: LLR-724`** on `python_graph` and `strongly_connected`
  (LLR-724 is the ratchet's row, implemented by its test). Fix: dropped.
- Also: `check_imports.py` and its test brought to `ruff format` (the
  `[product] format` check; ruff is installed here now). Rows amended, all
  `Drafted`: LLR-719, LLR-720, LLR-721, TC-856, TC-857, TC-858, TC-859. The
  RESYNC entry and the kit README name the missing-path refusal.

Reviewed by an independent Claude Opus session only (cloud: no agy/Codex); a cross-family review is still owed before this merges to refactor_again.

## Context

Filed on trunk on 2026-12-11 at the operator's word. The kit checks its own
import topology (`tests/test_import_layers.py`, an empty cycle baseline) and
component-level connectivity through the spine (SR-159). An adopter has no
module-level contract checker. Such a checker reads declared layers, light
modules, forbidden imports and independent groups, the contract kinds
import-linter defines, for Python and JS/TS. The effort doc's section for
this row states the declaration schema, the resolution rules and the
findings. The kit's own ratchet reads its graph from the new checker, so the
kit keeps one import graph.

## Trust

- **The file:** the contracts declaration, a TOML file a person writes by a
  supported route (editing the declaration). The kit writes none. A failed
  write is a file that does not parse, and the checker refuses it (below).
  PROCESS.md §3, "When a guard is owed", governs the rest.
- **The consumers:** the new checker, and `tests/test_import_layers.py`
  through it.
- **The ruling, shared by both:**
  - **Absent:** cycles only.
  - **Valid:** every declared contract is checked.
  - **Malformed, or naming an unknown kind or key:** refused, exit 2, naming
    the error. Never read as empty, so a typo cannot disarm a contract.
  - **Exit codes:** a report exits 0 whatever it finds. `--strict` exits 1 on
    any finding, or on any source file it could not read.
- **Who arms the gate:** the kit wires no `--strict` step. An adopter that
  wants a gate adds one to its own stack profile.

## Scope answers

- **S1.** One deliverable: the checker, with the kit's ratchet reading it.
- **S2.** The checker reports. `--strict` can fail a step only where a project
  wires it, and the Trust section states its file, consumers and ruling. The
  kit's own ratchet keeps its present assertion.
- **S3.** The declaration schema is closed: five contract kinds, each with its
  keys and defaults, in the effort doc. An unknown kind or key is refused.
  - Python imports are read by `ast`.
  - JS/TS imports are read by tokens: `import`, `export ... from`, `require`.
    Dynamic `import()` and type-only lists are not edges.
  - Anything that resolves outside the tree is external.
  - A source file that fails to parse or decode is skipped with a notice, and
    fails the run under `--strict` (Trust).
- **S4.** `planmode = "single"`: a new script plus a change to how an existing
  test gets its graph, and a Trust section.
- **S5.** One new script, in CMP-007 (the gatekeeper, beside
  `check_complexity.py`), and one new declared file. Its name and home follow
  the kit's carrier conventions; the builder states them.
  `tests/test_import_layers.py` is a test, not a component, so its call
  crosses no component boundary and owes no IF row. Whether module-level
  contracts need their own SR, or extend SR-159 and SR-216, is the builder's
  call, stated in the Drafted rows.
- **S6.** No `needs`. No new package.
- **S7.** No component-level derivation of contracts from `components.toml`;
  that would be a separate row.

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both
CHANGES-REQUESTED. Every finding was adopted:
- the Trust section and exit codes;
- the closed declaration schema, in the effort doc;
- unreadable source files;
- the component and the IF answer, in S5.

The record is `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [x] Each contract kind finds its violation, and its ignore list silences
      exactly the named pair, external targets included. Each is proved by a
      test, and each test by a one-line breakage, quoted.
- [x] Each declaration state in the Trust ruling, and each exit code, is
      proved by a test.
- [x] Python resolution: inside a package, `import json` is the stdlib. An
      ancestor `__init__.py` that an import loads is an edge. A light module
      leaking through an ancestor `__init__.py` is found.
- [x] JS/TS: an import inside a string is not an edge. Type-only lists are not
      edges. `tsconfig` `paths` resolve with and without `baseUrl`, and a key
      without `*` matches exactly.
- [x] `tests/test_import_layers.py` reads its graph from the checker, with
      function-body imports counted as before, and its baseline is unchanged.
- [x] The rows stating this are drafted, evidence regenerated, the RESYNC entry
      written, and `trace.py --strict` and `check_trajectory.py --strict`
      clean.
