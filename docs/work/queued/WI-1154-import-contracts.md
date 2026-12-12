+++
id = "WI-1154"
title = "A shipped import-contract checker (cycles, layers, light modules, forbidden imports, independent groups) that the kit's own topology ratchet reads"
workstream = "process"
sr_refs = ["SR-159", "SR-216", "SR-261"]
needs = []
specref = "docs/specs/modularity-port.md#wi-1154-module-level-import-contracts"
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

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

- [ ] Each contract kind finds its violation, and its ignore list silences
      exactly the named pair, external targets included. Each is proved by a
      test, and each test by a one-line breakage, quoted.
- [ ] Each declaration state in the Trust ruling, and each exit code, is
      proved by a test.
- [ ] Python resolution: inside a package, `import json` is the stdlib. An
      ancestor `__init__.py` that an import loads is an edge. A light module
      leaking through an ancestor `__init__.py` is found.
- [ ] JS/TS: an import inside a string is not an edge. Type-only lists are not
      edges. `tsconfig` `paths` resolve with and without `baseUrl`, and a key
      without `*` matches exactly.
- [ ] `tests/test_import_layers.py` reads its graph from the checker, with
      function-body imports counted as before, and its baseline is unchanged.
- [ ] The rows stating this are drafted, evidence regenerated, the RESYNC entry
      written, and `trace.py --strict` and `check_trajectory.py --strict`
      clean.
