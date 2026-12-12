> **ARCHIVE** — design history as of 2026-12-12; not current guidance.

# Modularity port — effort doc (spec of record for WI-1152 to WI-1157)

> **ARCHIVED 2026-12-12 — effort complete.** This was the spec of record for
> work items **WI-1152, WI-1153, WI-1154, WI-1155, WI-1156 and WI-1157**, all
> complete, each with its Deliverable under `docs/archive/work/complete/`.
> Archived at WI-1157's close, the last of them, with the close date appended
> to the file name.

**WIs:** WI-1152, WI-1153, WI-1154, WI-1155, WI-1156, WI-1157 · **Status:** complete

Filed on trunk on 2026-12-11 at the operator's word, given in a session working
in a downstream repo. The operator asked for the kit's modularity and
maintainability tooling to be compared against a summary of another codebase's
tooling, and for the missing capabilities to be built. They were built and
reviewed downstream first; this effort ports the ones the kit should ship. Each
row's Done-when, in its own spec under `docs/work/`, is the one home of what
closes it. This document holds the evidence and the behaviour each row promises.

## Evidence

**The reference implementation.** The operator's private downstream
coordination repo holds a working implementation: a `modularity-audit` skill of
stdlib Python scripts with 43 tests, reviewed in six rounds by a different model
family (Gemini Hydrogen at extra-high effort), the last round approving. A builder
with the operator's checkouts may read it. This document states every behaviour
the rows promise, so no row depends on that checkout.

**What the kit already has** (and keeps):

- `check_complexity.py` (SR-183): per-function cognitive complexity against a
  stamped baseline, gated only where the repo enables it.
- `flag_axis.py`, `check_stubs.py`, the module-size ratchet, and SR-216's
  per-change readability report.
- `check_dupes_census.py` (SR-182, LLR-195): identical function bodies (body
  AST hashed, docstring stripped, bodies of 4 lines or more) in the kit's own
  scripts, as a burn-down number against a hand-kept stamp. It is warn-first
  forever by ruling: D-7 tore down a duplication gate whose findings were 93%
  accepted idioms, and OI-58 re-armed the measurement, not the gate.
- `tests/test_import_layers.py`: the kit's own import-topology ratchet over a
  graph that includes imports inside function bodies, with an empty cycle
  baseline.
- `gen_skills_index.py` (SR-224, SR-112): the skills index, a description floor
  of 100 characters, and fan-out identity between a skill's copies.
- The `deep-module-design` skill: pass-through merging, outward decomposition,
  flags to a state, 0→A→B consolidation, structural moves as their own commits.

**What it lacks**, against the summary:

| Capability | The kit today | Row |
|---|---|---|
| Identical functions with locals renamed, annotations dropped | census only: no renaming, a count, the kit's scripts only | WI-1152 |
| Near-identical functions (`similar`) | none | WI-1152 |
| Functions written differently that do one job (`behavior`) | none | WI-1152 |
| A concern's fingerprints found outside its registered owner (`rule`) | ownership only at component level, through the spine | WI-1152 |
| Suppressions pinned to each member's body digest, re-opened by an edit, with forks recorded | baselines and allow-lists, none tied to one finding | WI-1152 |
| Duplicate findings scoped to a change | per-change scoping for complexity and flag axis only | WI-1152 |
| Languages other than Python | none | WI-1153 |
| Module-level import contracts (layers, light modules, forbidden imports, independent groups) for adopters | the kit's own cycle ratchet; component-level seams | WI-1154 |
| Skill `name` equal to its folder; description at most 1,024 characters | not checked | WI-1155 |
| Deletion test, Rule of Three, prove equivalence, record forks, cross-repo independence | not in `deep-module-design` | WI-1156 |
| Cognitive complexity for PowerShell | Python only | WI-1157 |

**Considered and not filed:**

- **ruff's extra bug traps** (B007, B008, SIM102, SIM103, SIM114). ruff's
  default set already holds E9, F401, F811, F821 and F841. The remaining rules
  are mostly style, and B008 is noisy in CLI frameworks that use call
  defaults. An adopter can add them to its own stack profile.
- **An offline hash check for vendored code.** The kit reaches adopters through
  the resync pack, which has its own drift checks. The downstream manifest
  pattern (a pinned commit, each file's sha256) stays a downstream practice.
- **A runner over many repositories.** It is the downstream repo's own concern.
- **A block-level copy mode** (token windows, as PMD-CPD and jscpd do it). It is
  deferred downstream too. Prove it there first.

## WI-1152: the duplicate finder

A shipped script, warn-first: it reports and always exits 0. Under D-7 and
OI-58 no mode gains a gate without the operator's ruling. It supersedes
`check_dupes_census.py`, so the duplication measure has one home (0→A→B).

**Units.** Every function, method and nested function in the declared Python
tree, named by qualified name (`Outer.inner`). A unit is compared only if its
body has at least 3 code lines. Below that, every one-line getter would pair
with every other.

**Modes.**

1. **identical.** Units whose normalized AST hashes match. Normalization
   renames locals in order of first use: parameters, assigned names, loop and
   comprehension targets, `except` and `match` captures (including a mapping
   pattern's `**rest`), and `import ... as` aliases. It drops docstrings,
   comments and annotations.
2. **similar.** Each unit becomes a token stream, with locals, strings and
   numbers abstracted. The stream is cut into 5-token shingles counted as a
   multiset, so a repeated shingle counts each time. Pairs with Jaccard
   similarity of at least 0.85 are reported. They are found by All-Pairs
   prefix filtering (as in SourcererCC), which is exact: no sampling, and a
   small epsilon guards float rounding. Units with fewer than 30 tokens are
   skipped.
3. **behavior.** Each unit's features are counted: the names it calls, the
   keyword and parameter names it passes, its constants and the attributes it
   reads. Each feature is weighted by rarity, `log((n + 1) / df)`. A pair is
   reported when its weighted Jaccard is at least 0.6 and it shares at least
   two features. Both units need at least 4 features. Exact weighted prefix
   filtering finds every such pair.
4. **rule.** See "Rules and suppressions" below.

**Filters.** A looser mode does not repeat a pair a stricter mode reported.
Two pair kinds are skipped:

- a nested pair: one unit is inside the other;
- a wrapper pair: one unit calls the other directly (`f()`, `self.f()`,
  `cls.f()`). A call through a library, such as `json.load`, never counts as
  calling a local `load`.

**Rules and suppressions** live in two declared files.

- **The rules file.** Each rule has:
  - an id and a concern;
  - owner globs;
  - allowed globs, each with its reason;
  - optional file-scope globs;
  - regex fingerprints;
  - a reason;
  - plus the file's own `exclude` globs.

  The rule mode reports a fingerprint found in a file that is neither the
  owner nor allowed. Comments and docstrings are blanked first. A full-tree
  run also reports an owner glob that matches no file. A rule with an empty
  fingerprint list records an owner for the code map only.
- **The reviewed file.** Each entry has:
  - an id and a mode;
  - its members;
  - either a `digests` table mapping each member to its body digest, or
    `fork = true` and no digests for a confirmed fork (TOML has no null). An
    entry with both, or with neither, is malformed;
  - a reason.

  An entry suppresses the finding whose members it names. An edit to any
  member's body changes its digest and re-opens the finding. A fork entry
  never re-opens on an edit. A group that
  gains a member names the entry it grew past. A full-tree run lists entries
  that match nothing. Malformed entries are reported, not raised.
  `--emit-suppressions` prints a ready entry for each finding.

**Scope and output.**

- `--changed-since REF` limits the report to findings touching a file changed
  since the merge base with REF. Committed, staged and unstaged changes all
  count, and so do untracked files. Paths are read NUL-separated, so non-ASCII
  names survive, and they are relative to the given root.
- A finding whose members are all tests is tagged and listed last.
  `--skip-tests` drops those findings after suppression, so a reviewed test
  entry is never reported stale.
- Reports are text, JSON and Markdown. `--code-map` renders the ownership table
  from the rules file, with each concern's open overlaps.

**The files** are TOML. Their names and homes follow the kit's carrier
conventions, and the builder states them. A file that fails to parse, or has
the wrong root shape, is reported as a problem and read as empty.

**Exit codes.** Every report exits 0. A usage error exits 2 with no report: an
unresolvable `--changed-since` ref, or a named path that does not exist.

**The census.** `[step:dupes-census]` keeps its name and its warn-first
contract. Its command becomes the finder's census over
`project-trajectory/scripts`: the identical mode's duplicate classes, counted
and compared against the `[dupes-census]` stamp.

- Above, below and unstamped are reported exactly as today.
- The stamp is re-stamped once, in a reviewed commit that gives the reason.
- `check_dupes_census.py` and its tests retire.
- SR-182's words ("the kit's own duplicated-function-body count against a
  stamped baseline at a warn-only severity") still hold, so it does not change.
- LLR-195, which names the present body measure, is re-cut and owed to a
  sitting.

## WI-1153: the finder's readers for other languages

**PowerShell** is read through one `pwsh` pass per run, over every file. A
helper script walks the PowerShell parser's AST. Results are cached per
repository, keyed on each file's modification time and size, under the
system temp folder.

- Locals are renamed, including variables inside expandable strings.
- A `$(...)` subexpression inside a string keeps its own tokens.
- The token span runs from the function keyword, so header parameters count.
- Nested functions are named `Outer.Inner`.
- `pwsh` absent or failing is reported as a notice ("PowerShell not read"),
  never a silent pass.

**Extensions and comparison families.** Units compare only within one family.
Every finder mode (identical, similar, behavior, rule) applies to every
family. Any extension not listed below is not read.

| Family | Extensions |
|---|---|
| Python (WI-1152) | `.py`, `.pyw` |
| PowerShell | `.ps1`, `.psm1` |
| JS/TS | `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.tsx`, `.mts`, `.cts` |
| C# | `.cs` |
| Java | `.java` |
| Kotlin | `.kt`, `.kts` |
| Go | `.go` |
| Rust | `.rs` |
| C/C++ | `.c`, `.h`, `.cc`, `.cpp`, `.cxx`, `.hpp` |
| shell | `.sh`, `.bash` |
| rule scan only, no units | `.psd1`, `.cmd`, `.bat` |

**Brace languages** (JS/TS, C#, Go, Rust, Java, Kotlin, C/C++) and **shell** are
read with a lexer plus brace matching.

- Identical: comments and layout are ignored. Lowercase names that are neither
  called nor reached through a member are renamed in order of first use
  (NiCad's blind renaming, limited to likely locals).
- Units are compared only within one family; JS and TS are one family.
- The lexer handles regex literals, template literals with `${...}` nesting,
  Rust raw strings, shell heredocs (their bodies are another program's text),
  and `void` C functions. JSX element text is text in `.js`, `.mjs`, `.cjs`,
  `.jsx` and `.tsx` files (not `.ts`, where `<T>x` is a type assertion).
- It handles JS/TS object-literal members, typed and defaulted arrow
  functions, generic methods and constraints, C++ `Foo::Bar` and initializer
  lists, and statements written without semicolons.
- **Known limits** of a lexer-based reader, recorded rather than chased:
  - a function inside a template's `${...}` is not a unit;
  - in JS/TS without semicolons, a binding named after a keyword, or starting
    with `#` or `[`, can take an earlier name;
  - a `>` comparison ending a line reads as the end of type arguments;
  - in JS/TS, a regex literal straight after a closing parenthesis
    (`if (s) /}'/.test(s)`) reads as a division, and a quote or brace in it
    can fail the file's read;
  - in C/C++, alternative function headers under `#ifdef` / `#else` (the
    preprocessor lines are left out, so both headers' braces count) fail
    bracket matching.

  A file whose read fails on one of these is skipped with a notice, never
  misread silently.

**Redefinition.** A function defined twice in one PowerShell or shell file is
reported with both lines: only the later definition runs. Only two
definitions in one block count: definitions in two branches of one
conditional, or in a child scope, are alternatives (the platform-shim idiom),
not a redefinition.

**Rule scanning** blanks comments with each language's own scanner. `.psd1`
data files use the PowerShell scanner. Launcher files (`.cmd`, `.bat`) and
`.psd1` files are scanned for fingerprints but hold no units.

## WI-1154: module-level import contracts

A shipped checker that reads a project's declared import contracts, in the
shape import-linter uses.

- **Python** is read with `ast`. Package resolution counts each ancestor
  package's `__init__.py` that an import loads, and a module's own folder only
  outside a package, so `import json` inside a package still means the stdlib.
  Each contract declares whether function-body imports count. The kit's own
  ratchet counts them.
- **JS/TS** is read by tokens. A string or comment never imports anything.
  Type-only lists and dynamic `import()` are skipped.
  - `tsconfig.json` and `jsconfig.json` are read, comments and trailing commas
    tolerated. `paths` resolve with or without `baseUrl`.
  - A `paths` key without `*` matches exactly.
  - An unset `baseUrl` never makes a bare package name resolve to a root file.
- **Findings:**
  - import cycles, found by Tarjan's algorithm, each with one cycle path;
  - layer breaks: a lower layer importing a higher one;
  - light-module leaks: a declared light module reaching a heavy library,
    directly or through the modules it imports;
  - forbidden imports, from globs to globs or to external packages;
  - independence breaks between declared groups.

  Every contract kind takes an ignore list of `[from, to]` pairs, external
  targets included.
- `tests/test_import_layers.py` keeps its ratchet and reads its graph from the
  checker, so the kit has one import graph. Its empty cycle baseline is
  unchanged.

**The declaration** is one TOML file, with one table per language (`python`,
`js`). Each table accepts the keys below, all optional, and nothing else. An
unknown table, kind or key, a wrong type, or a parse failure is refused with
exit 2.

| Key | Shape | Default |
|---|---|---|
| `exclude` (top level) | list of globs | none |
| `roots` (Python only) | list of folders searched as import roots | none |
| `function_body_imports` | boolean: imports inside function bodies are edges | `false` |
| `layers` | ordered list, lowest first, of `{name, modules = [globs]}` | none |
| `light` | list of `{modules = [globs], forbid = [library names]}` | none |
| `forbidden` | list of `{name, from = [globs], to = [globs], to_external = [names]}`; `to` or `to_external` required | none |
| `independence` | list of `{name, groups = [[globs], [globs], ...]}`, two groups or more | none |
| `ignore` | list of `[from glob, to glob or library]` pairs, applied to every kind | none |

With no file, only cycles are checked. A report exits 0 whatever it finds.
`--strict` exits 1 on any finding, or on any source file it could not read. A
source file that fails to parse or decode is skipped with a notice. The kit
wires no `--strict` step.

## WI-1155: skill frontmatter and link checks

The skills check adds the agentskills.io limits:

- `name` is 1 to 64 characters of lowercase letters, digits and hyphens, with no
  leading, trailing or doubled hyphen, and equals its folder;
- `description` is present, not blank, and at most 1,024 characters (the
  existing floor of 100 stays);
- `compatibility`, when present, is at most 500 characters;
- the frontmatter is a `---` block, opened on the first line and closed.

The frontmatter reader must handle the following:

- quoted scalars;
- a ` #` comment after a value;
- a comment-only value, which reads as empty;
- comment lines between keys;
- `>` and `|` block scalars with chomping marks, where a `#` line is content.

A validated field (`name`, `description`, `compatibility`) written in any other
form fails the check, naming the field and the form. The other forms are a flow
collection (`[...]`, `{...}`), an anchor (`&`), an alias (`*`) and a tag (`!`).

A relative Markdown link in a `SKILL.md` must name a file from that copy's own
location; a link's `#fragment` is stripped before the check. Today the `antidote` skill's fan-out copies link to
`../../PROCESS.md`, which resolves only beside the source copy. This row fixes
that link.

## WI-1156: five rules in deep-module-design

Add to the skill, in its own voice:

1. **The deletion test.** Before adding a layer, imagine deleting it. If its
   complexity would collapse into one place, it is a pass-through: delete it.
   If the complexity would scatter across callers, it earns its keep.
2. **The Rule of Three.** Two look-alikes that change for different reasons
   are not one behaviour. Wait for the third occurrence, or for proof that
   they share a reason to change. Never fuse them behind a mode flag to lower
   a count.
3. **Prove equivalence before deleting a duplicate.** Run the old and new on
   identical real inputs or edge-case tests, then remove the copy, then rerun
   the tests and the finder.
4. **Record an intentional fork, and ask before merging it.** A copy kept on
   purpose (for example, a script that runs where the shared module is absent)
   is recorded in the finder's reviewed file as a fork (`fork = true`). It is merged
   only with the operator's agreement.
5. **Repositories stay independent.** Shared code crosses repositories as a
   pinned vendored copy with a hash manifest, or as a mirrored skill with a
   drift check, never as a relative import across checkouts.

The skill also gains the finder's triage: for each finding, consolidate,
record as reviewed, record as a fork, or add a rule.

## WI-1157: cognitive complexity for PowerShell

`check_complexity.py` measures PowerShell functions with SonarSource's rules,
through WI-1153's `pwsh` reader.

- **Increments:**
  - +1 for each `elseif` and `else`;
  - +1 plus the nesting level for `if`, loops, `catch`, `trap`, the ternary
    and `switch` (a whole `switch` once, never per case, so a data table stays
    cheap; it takes the nesting increment as Sonar's rules and the Python
    census's `match` do, `docs/decisions/maint-wi-1157.toml#D-001`);
  - +1 for each sequence of like logical operators (`-and`, `-or`, `-xor`).
- **Nesting:** script blocks nest. A nested function gets no row of its own; it
  is scored into its enclosing function with the nesting increment, as a
  nested Python `def` is.
- **Census and baseline:** each top-level PowerShell function joins the same
  census and baseline as Python ones, keyed `path::name`, under the same
  threshold and the same reporting and gating modes (SR-183).
  - Its row carries its SLOC (the body's code lines).
  - A file's top-level functions count as its public symbols, reported and
    never graded.
  - WI-1153's `pwsh` helper emits these metrics in the same pass.
- **PowerShell not read:** this covers `pwsh` absent, `pwsh` failing, or a file
  failing to parse. By the operator's ruling of 2026-12-12 (recorded in the
  row's Trust section) it is not applicable, never a failure:
  - every mode prints a notice naming each file not read;
  - gating compares only the rows it measured, leaving the unread files'
    stamped rows out of the comparison, and does not fail on them;
  - re-stamp carries the unread files' stamped rows over unchanged, so an
    incomplete census never drops stamped PowerShell rows;
  - a repo with no PowerShell sees no change and no notice.
