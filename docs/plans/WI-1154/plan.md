# WI-1154 plan: module-level import contracts

Planned on lane `maint/wi-1154`, base `a8c6e378c`. Read: the spec
`docs/work/queued/WI-1154-import-contracts.md`, its specref
(`docs/specs/modularity-port.md`, "WI-1154: module-level import contracts"),
the scope-critique record for WI-1154, SR-159, SR-183, SR-216, LLR-206,
`tests/test_import_layers.py`, `check_complexity.py`, the module-size ratchet,
`docs/complexity-baseline` and `kitlib/bootstrap_manifest.py`.

## What ships

| Part | Where | Note |
|---|---|---|
| The checker | `project-trajectory/scripts/check_imports.py` | CMP-007, beside `check_complexity.py`; stdlib only (`ast`, `tomllib`, `json`, `re`) |
| The declaration carrier | `docs/import-contracts.toml` by default, `--contracts PATH` to override | Named by the checker, written by a person; the kit writes none and scaffolds none (Trust) |
| The ratchet's graph | `tests/test_import_layers.py` | `import_graph()` and `strongly_connected()` read the checker; the baselines are untouched |
| Shipping | `bootstrap_manifest.MAPPING`, `bootstrap.py`'s docstring list, `tests/test_bootstrap.py`, `project-trajectory/README.md` | The kit wires no step that runs it, and no `--strict` step |

The carrier follows the house TOML carriers under `docs/` (`docs/process.toml`,
`docs/agents.toml`). The script name follows the `check_*` family.

## Decisions the spec leaves to the builder

1. **The requirement.** Module-level contracts get their own row, **SR-261**
   (Drafted). SR-159 is component-level connectivity read off the spine's
   inventories, and SR-216 is a per-change worsening against stamped
   baselines. A declared contract over modules is neither. Extending either
   would widen an accepted row's scope, which is a sitting's call. SR-261
   cites SN-041 (a part changed without reworking unrelated parts) and SN-012
   (report-only, opt-in). The spec's `sr_refs` stay as written: they are the
   neighbours the row was filed beside.
2. **The rows.** LLR-719 (the declaration and its ruling), LLR-720 (Python
   reading and resolution), LLR-721 (JS/TS reading and resolution), LLR-722
   (the five finding kinds and the ignore list), LLR-723 (the exit codes and
   unreadable files), LLR-724 (the graph the kit's own ratchet reads). One TC
   per LLR, TC-856 to TC-861, each `Implements:`-tagged in the tests and its
   evidence cell regenerated.
3. **No IF row** for the ratchet's call: the spec's S5 rules it (a test is not
   a component). The checker's own exit-code contract gets one only if the
   connectivity check reports the new module as undeclared; measured at the
   build, recorded in the Deliverable.
4. **Python resolution.** A module is named by its path relative to `--root`.
   An absolute import is searched, in order, in: the module's own folder when
   that folder holds no `__init__.py`; else the folder that holds the module's
   outermost package; then each declared `roots` folder. The first root holding
   the import's first name wins, and the import resolves to the deepest module
   file under it. Each package `__init__.py` passed on the way is an edge too,
   except a package that encloses the importer: that one already ran before
   the importer could. A relative import resolves from the importer's folder by
   its level. An absolute import found in no root is external, named by its
   first name; an unresolvable relative import is no edge. `from X import a`
   names `X` and `X.a`, as today. An import inside a `def` or `async def` body
   is a `function` edge, any other a `module` edge; a module edge outranks a
   function edge between the same pair.
5. **JS/TS reading.** `.js .jsx .mjs .cjs .ts .tsx .mts .cts` files are read;
   `.d.ts` files carry types only and are not read. A tokenizer skips comments,
   strings, template literals and regular-expression literals, so nothing
   inside them is an edge. Edges: `import ... from "x"`, `import "x"`,
   `export ... from "x"`, `require("x")` not preceded by `.`. Not edges:
   `import(...)`, `import.meta`, `import type`, `export type`, and a brace list
   whose every name is marked `type` with no default binding beside it.
6. **JS/TS resolution.** A specifier starting `./` or `../` resolves from the
   importer's folder: the exact file, then each extension, then `index` plus
   each extension, and a `.js`-family suffix also tries its TypeScript twin.
   A bare specifier tries `paths` first (an exact key before wildcard keys,
   longest prefix first; targets resolve against `baseUrl`, or the config's
   own folder with no `baseUrl`), then `baseUrl` when set, and is otherwise
   external, named by its package (`lodash` for `lodash/fp`, `@scope/pkg` for
   `@scope/pkg/x`). With no `baseUrl` a bare name never resolves to a root
   file. The config is the root's `tsconfig.json`, else its `jsconfig.json`;
   comments and trailing commas are stripped before `json` reads it. A config
   that fails to read is an unreadable file (decision 9). Nested configs and
   `extends` are not read.
7. **Globs** match a module's root-relative POSIX path, or an external's name:
   `**` crosses folders, `*` and `?` do not. Every path whose folder starts
   with `.`, `__pycache__` or `node_modules` is never read; `exclude` drops
   more.
8. **The findings.** Cycles: Tarjan over the internal edges, one line per
   component of two or more modules, with one cycle path through its smallest
   member. Layers, forbidden and independence judge each direct edge; light
   modules judge what they reach, transitively through internal edges, and
   report the shortest chain to each forbidden library. Edges inside one layer
   or group are allowed. `function_body_imports = false` (the default) drops
   function edges before every kind, cycles included. The `ignore` pairs are
   applied to edges, before every kind: an ignored edge is gone from every
   contract, which is what silencing exactly that pair means. Forbidden is
   direct only: the closed schema has no key for chains, and light modules are
   the transitive kind the spec names.
9. **Exit codes.** A report exits 0 whatever it finds. `--strict` exits 1 on
   any finding or any file not read. Exit 2 refuses a declaration that fails
   to parse, names an unknown table, kind or key, has a wrong type, or lacks a
   required key (each entry's `name`, `modules`, `forbid`, `from`, `groups`;
   `to` or `to_external`; two groups or more; a pair of two strings), naming
   the place and the error. A missing `--root` is exit 2 too. A source file
   that fails to decode or parse prints `NOTICE: not read: <path>: <why>`.
10. **The ratchet keeps its numbers.** The test's graph is the checker's Python
    graph over `scripts/` with function edges, renamed to dotted names as
    today. Measured on this base before the change: 149 modules, 47 deferred
    edges, no cycle. The checker adds one deferred edge, `migrate_vocabulary ->
    kitlib.__init__`: its deferred `kitlib.config` import loads
    `kitlib/__init__.py`, which the old walker never counted. 48 sits inside
    the stamped window 14..48, so no stamp moves; the log records the new
    measurement. The `strongly_connected` copy in the test moves into the
    checker (one cycle finder), rewritten under the complexity threshold, so
    the two `tests/test_import_layers.py` rows of `docs/complexity-baseline`
    are deleted (a downward re-stamp).
11. **Size.** The checker stays under the module-size ratchet's 1,000 SLOC and
    every function under the complexity threshold of 15.

## Order

- C1: this plan.
- C2: the tests (red first), the checker, the ratchet's rewire, the baseline
  re-stamp, shipping, rows, evidence, RESYNC entry, generated views.
- C3: the close-out: Deliverable, spec move, log fragment.
