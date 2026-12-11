# WI-1152 to WI-1157 scope critique, round 1 (2026-12-11)

Two critics, each a fresh session that wrote none of the rows. Each read one
self-contained bundle holding:

- the brief, `review_brief.py critique --wi WI-NNNN --rubric
  docs/rubrics/scope-critique.md`, rendered at the filing commit `b30aa4420`
  (the six briefs differ only in the artifact line);
- the six specs and their spec of record, `docs/specs/modularity-port.md`;
- the component registry and the dependency ledger;
- the requirement rows the specs name (SR-112, SR-159, SR-182, SR-183, SR-216,
  SR-224, LLR-195);
- the heads of `check_dupes_census.py`, `check_complexity.py`,
  `tests/test_import_layers.py` and `gen_skills_index.py`, the
  `deep-module-design` skill, and the `antidote` link.

The interface registry, the derived architecture and the runtime flows were
not supplied, and both critics say so.

- **OpenAI Sol** (`gpt-6.1-sol`, low, via `codex exec`, read-only).
  CHANGES-REQUESTED on five rows (9 findings); APPROVE on WI-1156.
- **Gemini Hydrogen** (`gemini-4-hydrogen-high`, via `agy`, plan mode).
  CHANGES-REQUESTED on five rows (14 findings); APPROVE on WI-1156.

## Dispositions

Every finding was adopted. None asked for a mechanism past a row's intent
(S7). Where the critics overlap, one disposition answers both.

**WI-1152**

- **B4 (Sol MAJOR, Hydrogen MAJOR).** Adopted in S1 and the Done-when. The
  code lands unattended. LLR-195's re-cut shows as drift, and the Deliverable
  lists it as owed to a sitting that follows the close.
- **S5 (Hydrogen MAJOR).** Adopted in S5, the Done-when and the effort doc.
  The census keeps the stamp comparison: above, below and unstamped are
  reported as today. SR-182's words still hold, so it does not change; only
  LLR-195 is re-cut.
- **S3 (Hydrogen MINOR).** Adopted in S2, S3 and the effort doc:
  - a usage error exits 2 with no report;
  - a malformed file is reported and read as empty;
  - the files are TOML, with names and homes stated by the builder under the
    carrier conventions.

**WI-1153**

- **S6 (Sol MAJOR, Hydrogen MAJOR).** Adopted. The `pwsh` row (`system`,
  `shipped`, optional) lands in `docs/dependencies.md` with these
  dispositions, before the build. It cites the operator's agreement to port
  the readers.
- **S3 (Sol MAJOR, Hydrogen MINOR).** Adopted. The effort doc's table names
  every extension and its comparison family, and states that every mode
  applies to every family. The Done-when gains a bullet for it.

**WI-1154**

- **S2 (Sol MAJOR, Hydrogen MAJOR).** Adopted. A Trust section states the
  declaration's producer, its failed write, its consumers and the ruling:
  - absent, cycles only;
  - malformed or unknown, refused with exit 2;
  - a report exits 0;
  - `--strict` exits 1;
  - the kit wires no strict step.
- **S3 (Sol MAJOR).** Adopted. The effort doc states the closed TOML schema:
  every key, its shape and its default.
- **S3 (Hydrogen MINOR).** Adopted. An unreadable source file is skipped with a
  notice, and fails under `--strict`.
- **S5 (Hydrogen MINOR).** Adopted. The script is in CMP-007. The test's call
  crosses no component boundary, so no IF row is owed.

**WI-1155**

- **S3 (Sol MAJOR).** Adopted. A validated field in an unsupported form (a
  flow collection, an anchor, an alias or a tag) is refused, naming the field.
- **S2 (Sol MINOR).** Adopted. The Trust section states the failed-write shape
  and links PROCESS.md §3.
- **S5 (Hydrogen MAJOR).** Adopted in S5 and the Done-when:
  - S5 names LLR-025, LLR-281, IF-254 and SR-224;
  - new Drafted rows carry the limits;
  - any amended accepted row is listed in the Deliverable as owed to a sitting.
- **S3 (Hydrogen MINOR).** Adopted:
  - a missing opening `---` is refused;
  - a link's `#fragment` is stripped before the check;
  - `name` rejects a leading, trailing or doubled hyphen.

**WI-1157**

- **S2 (Sol MAJOR, Hydrogen MAJOR).** Adopted in the Trust section and the
  Done-when. "PowerShell not read" covers `pwsh` absent, `pwsh` failing, and
  a file failing to parse:
  - in reporting mode it is a notice;
  - in gating mode it is a finding;
  - re-stamp refuses and leaves the baseline unchanged.
- **S3 (Sol MAJOR, Hydrogen MINOR).** Adopted. A nested function is scored into
  its enclosing function with the nesting increment, as a nested Python `def`
  is, and gets no row of its own.
- **S5 (Hydrogen MAJOR).** Adopted:
  - S5 names LLR-206 and IF-188, each re-cut and owed to a sitting;
  - a PowerShell row carries SLOC;
  - top-level functions count as public symbols;
  - WI-1153's helper emits the metrics in its one pass.
- **S6 (Hydrogen MINOR).** Adopted. The `pwsh` ledger row covers this row's
  gating-mode use.

**WI-1156.** None owed: both approve.

## Confirming round (2026-12-11)

Both critics read one bundle: the round-1 record, the five revised specs, the
revised spec of record, and the whole change as a patch (the `pwsh` ledger row
included). Each read it in convergence stance.

- **Hydrogen high:** every disposition confirmed; APPROVE on all five rows.
- **Sol low:** every disposition confirmed; APPROVE on WI-1153, WI-1154,
  WI-1155 and WI-1157.
- **Sol, new finding on WI-1152, MAJOR S3:** the reviewed file is TOML, which
  has no null, yet a fork was recorded as a `null` digest. **Adopted.** A fork
  entry now carries `fork = true` and no digests, and every other entry carries
  a `digests` table. An entry with both, or neither, is malformed. This changed
  the effort doc, WI-1152's Done-when and WI-1156's fork rule.
  - Sol re-checked WI-1152 alone on the revised spec and its section:
    "Resolved", APPROVE findings=0.

All six rows stand approved.

## Sol's final message, as returned

### WI-1152

Judged without the interface registry, derived architecture, or runtime flows. The rubric independently covers the supplied scope intent.

- [MAJOR] B4 -> S5 sends SR-182’s amendment to a sitting, while Done-when requires the amendment before closure; normal unattended implementation therefore reaches an owner-dependent step without a stated disposition -> State the hold pending that sitting and what implementation/evidence may be completed before the owner acts -> @owner

VERDICT: CHANGES-REQUESTED findings=1

### WI-1153

Judged without the interface registry, derived architecture, or runtime flows. The rubric independently covers the supplied scope intent.

- [MAJOR] S6 -> S6 introduces `pwsh` as an optional system tool, but the supplied dependency ledger has no reviewed PowerShell row; executing the promised reader reaches this dependency in normal use -> Require a reviewed `pwsh` system-tool ledger row before build, recording its optional availability contract -> @owner
- [MAJOR] S3 -> S3 says the brace languages and shell “each have their extensions,” but neither artifact enumerates them; ordinary files such as `.tsx`, `.jsx`, `.h`, and `.bash` consequently have no settled inclusion rule -> Enumerate the supported extensions and their language families, retaining the stated not-read default for all others -> @owner

VERDICT: CHANGES-REQUESTED findings=2

### WI-1154

Judged without the interface registry, derived architecture, or runtime flows. The rubric independently covers the supplied scope intent.

- [MAJOR] S2 -> S2 says an adopter arms a contract by declaring it, while also saying the checker only reports; a normal adopter declaration therefore has no settled gate or exit-code contract, and no Trust section describes its authority -> Add a Trust section naming the declaration’s producer, failed-write outcome, consumers by path, and shared rulings for absent, valid, malformed, and unknown-kind declarations, explicitly settling reporting versus gating -> @owner
- [MAJOR] S3 -> The spec promises declarations “in the shape import-linter uses” without supplying a closed declaration schema or supported subset; normal contract authoring leaves required fields, defaults, and accepted forms unsettled -> Define the supported declaration schema for all five kinds, including defaults and the refusal rule for unsupported forms -> @owner

VERDICT: CHANGES-REQUESTED findings=2

### WI-1155

Judged without the interface registry, derived architecture, or runtime flows. The rubric independently covers the supplied scope intent.

- [MAJOR] S3 -> The scalar reader supports several YAML forms but declares no default for unsupported forms in validated fields; a model-authored skill using another YAML form can therefore have its name or description interpreted inconsistently at the gate -> State that unsupported representations of validated fields fail with a named diagnostic, and include that default in Done-when -> @owner
- [MINOR] S2 -> Trust identifies authoring and fan-out producers but omits the failed-write outcome and the required PROCESS.md §3 link -> Complete Trust with the supported failed-write outcome and link to “When a guard is owed” -> @owner

VERDICT: CHANGES-REQUESTED findings=2

### WI-1156

Judged without the interface registry, derived architecture, or runtime flows. The rubric independently covers the supplied scope intent. The prose deliverable, planning choice, and explicitly explained soft dependency are proportionate.

VERDICT: APPROVE findings=0

### WI-1157

Judged without the interface registry, derived architecture, or runtime flows. The rubric independently covers the supplied scope intent.

- [MAJOR] S2 -> Trust rules on absent `pwsh`, but WI-1153 also produces “PowerShell not read” when `pwsh` fails; neither that supported failure nor an incomplete re-stamp is ruled on. A normal parser-process failure could leave gating or baseline replacement dependent on builder interpretation -> Extend Trust to cover failed PowerShell reads in reporting, gating, and re-stamp modes, explicitly preventing an incomplete census from replacing stamped PowerShell debt; require verification in Done-when -> @owner
- [MAJOR] S3 -> The finder supplies separately named nested functions, whereas the existing complexity census charges nested functions into their enclosing row; the PowerShell scope specifies only that script blocks nest, leaving ordinary nested functions open to double counting or inconsistent baseline rows -> Define which PowerShell functions receive census rows and how nested function bodies contribute, then add that rule to Done-when -> @owner

VERDICT: CHANGES-REQUESTED findings=2
## Hydrogen high's final message, as returned

**Unverified registries (not supplied):** `docs/requirements/interfaces.toml`, `docs/requirements/components.derived.toml`, and `docs/runtime-flows.md` were not supplied in the bundle, so cross-component interface seams (`IF-*`), derived architecture edges, and runtime flows could not be inspected directly; findings citing `IF-188` and `IF-254` rest on the contract headers embedded in the supplied script excerpts.

**Rubric check:** `docs/rubrics/scope-critique.md` (`S1`–`S7`, `B1`–`B4`) independently covers scope-critique adjudication rather than copying a permissive TC, and each row below is checked against both those anchors and its cited `SR-*` / `LLR-*` intent.

### WI-1152

- [MAJOR] B4 -> `## Scope answers` (S5) states that amending `SR-182` goes to a sitting, while `## Done-when` (bullet 6) requires `SR-182 amended` alongside the unattended finder code, tests, census replacement, and `LLR-195` re-cut with no stated hold, partial disposition, or S1 landing order -> Separate the `SR-182` sitting amendment from the unattended build (state the partial disposition/hold or split the sitting into its own item) and record under S1 which lands first -> @owner
- [MAJOR] S5 -> `## Scope answers` (S5), `## Done-when` (bullet 5), and `docs/specs/modularity-port.md#wi-1152-the-duplicate-finder` retire `check_dupes_census.py` and re-stamp `[dupes-census]` in `docs/stack.ini` under `SR-182`, yet neither spec states whether or how the new finder reads `[dupes-census]` and reports above/below/unstamped deltas (as `SR-182` requires) or replaces that baseline comparison with the `reviewed` file and a bare count -> State explicitly in the spec and effort doc whether the finder implements `[dupes-census]` baseline comparison against `docs/stack.ini` (and its unstamped/above/below behavior) or retires that comparison with the `SR-182` amendment -> @owner
- [MINOR] S3 -> `## Scope answers` (S2, S3) state both that "The finder exits 0 in every mode" and that an unresolvable `--changed-since` ref "exits with a message naming it" without specifying the exit code; S3 also omits what happens when an existing `rules` or `reviewed` file fails to parse as a whole (syntax error or wrong root shape), and leaves the `rules`, `reviewed`, and `exclude` file paths/formats unnamed -> State the exit code for an unresolvable `--changed-since` ref (reconciled with S2), state the handling for a top-level malformed `rules` or `reviewed` file, and name the `rules`/`reviewed`/`exclude` file shapes and paths (or explicitly assign carrier naming to the builder as WI-1154 S5 does) -> @owner

VERDICT: CHANGES-REQUESTED findings=3

### WI-1153

- [MAJOR] S6 -> `## Scope answers` (S6) introduces a `pwsh` subprocess dependency for a shipped kit script (`project-trajectory/scripts/`), and `docs/dependencies.md` enforces the same reviewed-row discipline for any `system` binary on PATH (even optional ones like `gh`), yet `docs/dependencies.md` has no `pwsh` row and WI-1153 does not require one before the build -> Add a reviewed `pwsh` (`Kind=system`) row to `docs/dependencies.md` before building WI-1153 (stating what it replaces, why hand-rolling a PowerShell parser in Python is worse, and the admitting ruling) and cite it in S6 -> @owner
- [MINOR] S3 -> `## Scope answers` (S3) and `docs/specs/modularity-port.md#wi-1153-the-finders-readers-for-other-languages` say "the brace languages and shell each have their extensions" without enumerating the extensions per language or which languages compare in one family (e.g., whether Java/Kotlin or C/C++ share a family or stay separate), and do not state whether `similar` and `behavior` modes run on non-Python units or only `identical` and `rule` do -> Enumerate the file extensions per language and comparison family in the spec/effort doc and state which finder modes apply to PowerShell, brace languages, and shell -> @owner

VERDICT: CHANGES-REQUESTED findings=2

### WI-1154

- [MAJOR] S2 -> `## Scope answers` (S2, S3) state both "No authority moves. The checker reports" and "an adopter arms a contract only by declaring it", without stating whether contract violations exit nonzero (gating) or 0 (report-only) and without a `## Trust` section governing the new declared contracts file when it arms a gate -> State the checker's exact exit codes for clean, violation, and malformed/unknown-kind runs; if declaring contracts can fail a gate, add a `## Trust` section naming the contracts file's producer, failed-write shape, consumers, and ruling across missing/malformed/valid states (or drop "arms a contract" if report-only) -> @owner
- [MINOR] S3 -> `## Scope answers` (S3) specifies AST and token reading for Python and JS/TS but omits what happens when a Python or JS/TS source file fails to parse or decode during a check or `tests/test_import_layers.py` run -> State in S3 whether unparseable or non-UTF-8 source files fail the run or are skipped with a notice -> @owner
- [MINOR] S5 -> `## Scope answers` (S5) states "One new script. No component changes" while `tests/test_import_layers.py` (`tests/`) is rewired to read its import graph from the new shipped checker in `project-trajectory/scripts/`, without naming the new script's `Component:` (`CMP-007` vs `CMP-009`) or whether `tests/test_import_layers.py`'s graph call introduces an `IF-*` interface seam (`docs/requirements/interfaces.toml` was not supplied to check existing seams) -> Name the new script's target component and note in S5 whether an `IF-*` interface row is owed for the graph call -> @owner

VERDICT: CHANGES-REQUESTED findings=3

### WI-1155

- [MAJOR] S5 -> `project-trajectory/scripts/gen_skills_index.py` declares `Contract IF-254` and cites `LLR-281` and `LLR-025` for the skills check, yet `## Scope answers` (S5) names no re-cut LLRs or `IF-254` update (`docs/requirements/interfaces.toml` was not supplied to inspect `IF-254`), and `## Done-when` (bullet 4) says `amended or drafted (SR-224's limits)` without separating whether an `Accepted` SR amendment requires an owner sitting (B4) or new Drafted SR/LLR rows carry the added limits and link check -> Name `LLR-281`, `LLR-025`, and `IF-254` in S5 if re-cut/updated, and specify in Done-when that new Drafted SR/LLR rows record the added limits and link check (or separate any `SR-224` sitting amendment per B4) -> @owner
- [MINOR] S3 -> `## Trust` and `## Scope answers` (S3) cover an unclosed `---` frontmatter block and bare in-page `#anchor` links, but do not state (a) whether a `SKILL.md` lacking an opening `---` frontmatter block altogether fails under the same ruling, (b) whether a relative link with a fragment (`file.md#anchor`) strips `#anchor` before checking file existence, and (c) whether `name` "single hyphens" rejects leading/trailing or consecutive hyphens -> State those three rules explicitly in `## Trust` and S3 -> @owner

VERDICT: CHANGES-REQUESTED findings=2

### WI-1156

VERDICT: APPROVE findings=0

### WI-1157

- [MAJOR] S2 -> `## Trust` covers `pwsh` absent in gating mode, but omits (1) **re-stamp mode** on a tree with PowerShell files when `pwsh` is absent or fails (running re-stamp without `pwsh` would otherwise rewrite `docs/complexity-baseline` from the Python-only census and silently drop existing PowerShell rows) and (2) **`pwsh` runtime or parse failure when `pwsh` is present** across reporting, gating, and re-stamp modes -> Add explicit `## Trust` rulings requiring re-stamp mode to refuse without modifying `docs/complexity-baseline` when PowerShell files exist and `pwsh` is absent or fails, and defining reporting/gating/re-stamp behaviour when `pwsh` fails on a PowerShell file -> @owner
- [MAJOR] S5 -> `project-trajectory/scripts/check_complexity.py` implements `LLR-206` and declares `Contract IF-188` (consumed by `check_readability.py` / `LLR-256` and `flag_axis.py` / `LLR-261`), yet `## Scope answers` (S5) does not name `LLR-206` or `IF-188` (`docs/requirements/interfaces.toml` was not supplied to inspect `IF-188`), does not state whether PowerShell files emit SLOC and per-module public-symbol counts per `SR-183` and enter `IF-188`'s `census(root, includes)` callers, and does not state how WI-1153's `pwsh` helper script is extended or shared to supply complexity metrics -> Name `LLR-206` and `IF-188` in S5 (recording the re-cut / new PowerShell LLR and `IF-188` impact), state SLOC and public-symbol treatment for PowerShell, and state how WI-1153's `pwsh` helper provides the complexity data -> @owner
- [MINOR] S3 -> `## Scope answers` (S3) and `docs/specs/modularity-port.md#wi-1157-cognitive-complexity-for-powershell` state "script blocks nest" without stating how nested PowerShell functions are scored (`check_complexity.py` folds nested `def`/`lambda` into the enclosing function with no separate row, whereas WI-1153 emits `Outer.Inner` as its own unit) -> State whether nested PowerShell functions fold into their enclosing function (matching `check_complexity.py`) or receive separate `path::Outer.Inner` census rows -> @owner
- [MINOR] S6 -> `## Scope answers` (S6) relies on `pwsh` via WI-1153 (`needs = ["WI-1153"]`), where `pwsh` currently lacks a reviewed row in `docs/dependencies.md`, and WI-1157 makes `pwsh` presence affect a gated check (`--mode enforce`) when PowerShell files exist -> Note in S6 that the `docs/dependencies.md` `pwsh` row (landed before WI-1153 builds) also covers WI-1157's gating-mode dependency -> @owner

VERDICT: CHANGES-REQUESTED findings=4

## Confirming round: Hydrogen high's final message, as returned

### WI-1152

Adopted round-1 dispositions:
- **B4 (Sol MAJOR, Hydrogen MAJOR) — Confirmed.** `## Scope answers` (S1, S5), `## Done-when`, and `docs/specs/modularity-port.md#wi-1152-the-duplicate-finder` keep `SR-182` unchanged, limit the accepted-row amendment to re-cutting `LLR-195` (showing as drift and listed in the Deliverable as owed to a sitting following the close), and allow the finder code, tests, and census switch to land unattended.
- **S5 (Hydrogen MAJOR) — Confirmed.** `## Scope answers` (S5), `## Done-when`, and `docs/specs/modularity-port.md#wi-1152-the-duplicate-finder` specify that `[step:dupes-census]` keeps its warn-only comparison against the `[dupes-census]` stamp (reporting above, below, and unstamped as today) using the identical mode's count, while `SR-182` stays unchanged and `LLR-195` is re-cut.
- **S3 (Hydrogen MINOR) — Confirmed.** `## Scope answers` (S2, S3), `## Done-when`, and `docs/specs/modularity-port.md#wi-1152-the-duplicate-finder` specify exit 2 with no report on usage errors (unresolvable `--changed-since` ref or nonexistent named path), define both `rules` and `reviewed` as optional TOML files with names and homes stated by the builder under the kit's carrier conventions, and require a file that fails to parse or has the wrong root shape to be reported as a problem and read as empty.

No new fail-open, data-loss, Done-when gap, or minor defect found.

VERDICT: APPROVE findings=0

### WI-1153

Adopted round-1 dispositions:
- **S6 (Sol MAJOR, Hydrogen MAJOR) — Confirmed.** The patch adds the reviewed `pwsh` row (`system`, `shipped`, `— (optional)`) to `docs/dependencies.md`, citing the operator's 2026-12-11 agreement and documenting its optional not-read contract; `## Scope answers` (S6) cites that row as landing with these dispositions before the build.
- **S3 (Sol MAJOR, Hydrogen MINOR) — Confirmed.** `docs/specs/modularity-port.md#wi-1153-the-finders-readers-for-other-languages` enumerates every supported extension and its comparison family (`Python`, `PowerShell`, `JS/TS`, `C#`, `Java`, `Kotlin`, `Go`, `Rust`, `C/C++`, `shell`, plus rule-scan-only `.psd1`/`.cmd`/`.bat`), states that every finder mode applies to every family and units compare only within one family, and leaves all other extensions not read. `## Scope answers` (S3) and `## Done-when` reflect this table and boundary.

No new fail-open, data-loss, Done-when gap, or minor defect found.

VERDICT: APPROVE findings=0

### WI-1154

Adopted round-1 dispositions:
- **S2 (Sol MAJOR, Hydrogen MAJOR) — Confirmed.** `## Trust`, `## Scope answers` (S2), `## Done-when`, and `docs/specs/modularity-port.md#wi-1154-module-level-import-contracts` name the declaration's producer and failed write, its consumers (the new checker and `tests/test_import_layers.py` through it), the shared ruling (absent = cycles only; valid = all declared contracts checked; malformed or unknown kind/key = refused with exit 2), exit codes (report exits 0; `--strict` exits 1 on findings or unreadable source files), and that the kit wires no `--strict` step.
- **S3 (Sol MAJOR) — Confirmed.** `docs/specs/modularity-port.md#wi-1154-module-level-import-contracts` states the closed TOML schema (`python` and `js` tables, `exclude`, `roots`, `function_body_imports`, `layers`, `light`, `forbidden`, `independence`, and `ignore`, with shapes and defaults), and `## Trust` / `## Scope answers` (S3) refuse any unknown table, kind, key, or wrong type with exit 2.
- **S3 (Hydrogen MINOR) — Confirmed.** `## Scope answers` (S3), `## Trust`, and `docs/specs/modularity-port.md#wi-1154-module-level-import-contracts` specify that a source file failing to parse or decode is skipped with a notice, and fails the run (exit 1) under `--strict`.
- **S5 (Hydrogen MINOR) — Confirmed.** `## Scope answers` (S5) places the new script in `CMP-007` (beside `check_complexity.py`) and states that `tests/test_import_layers.py` is a test, not a component, so its call crosses no component boundary and owes no `IF` row.

No new fail-open, data-loss, Done-when gap, or minor defect found.

VERDICT: APPROVE findings=0

### WI-1155

Adopted round-1 dispositions:
- **S3 (Sol MAJOR) — Confirmed.** `## Trust`, `## Scope answers` (S3), `## Done-when`, and `docs/specs/modularity-port.md#wi-1155-skill-frontmatter-and-link-checks` state that any validated field (`name`, `description`, `compatibility`) in an unsupported form (flow collection `[...]` / `{...}`, anchor `&`, alias `*`, or tag `!`) fails the check, naming the skill/field and case/form.
- **S2 (Sol MINOR) — Confirmed.** `## Trust` defines a failed write as a truncated or partly written `SKILL.md` (lacking a closing or opening `---`, or with a cut-short field) and links `PROCESS.md §3, "When a guard is owed"`.
- **S5 (Hydrogen MAJOR) — Confirmed.** `## Scope answers` (S5) names `LLR-025`, `LLR-281`, `IF-254`, and `SR-224` (amended only where accepted text contradicts the new refusals), assigns the added limits and link check to new Drafted `LLR` and `TC` rows, and both S5 and `## Done-when` require any amended accepted row to be listed in the Deliverable as owed to a sitting.
- **S3 (Hydrogen MINOR) — Confirmed.** `## Trust`, `## Scope answers` (S3), `## Done-when`, and `docs/specs/modularity-port.md#wi-1155-skill-frontmatter-and-link-checks` specify that a missing opening `---` fails the step, `#fragment` is stripped from relative links before checking file existence, and `name` rejects leading, trailing, or doubled hyphens.

No new fail-open, data-loss, Done-when gap, or minor defect found.

VERDICT: APPROVE findings=0

### WI-1157

Adopted round-1 dispositions:
- **S2 (Sol MAJOR, Hydrogen MAJOR) — Confirmed.** `## Trust`, `## Done-when`, and `docs/specs/modularity-port.md#wi-1157-cognitive-complexity-for-powershell` define "PowerShell not read" to cover `pwsh` absent, `pwsh` failing, and a PowerShell file failing to parse, and rule per mode: reporting gives a notice, gating gives a finding (never a silent pass), and re-stamp refuses and leaves `docs/complexity-baseline` unchanged, with tests for each case in `## Done-when`.
- **S3 (Sol MAJOR, Hydrogen MINOR) — Confirmed.** `## Scope answers` (S3), `## Done-when`, and `docs/specs/modularity-port.md#wi-1157-cognitive-complexity-for-powershell` state that nested PowerShell functions receive no census row of their own and are scored into their enclosing function with the nesting increment, matching nested Python `def`s.
- **S5 (Hydrogen MAJOR) — Confirmed.** `## Scope answers` (S5), `## Done-when`, and `docs/specs/modularity-port.md#wi-1157-cognitive-complexity-for-powershell` name `LLR-206` and `IF-188` as re-cut and listed in the Deliverable as owed to a sitting, specify SLOC and top-level-function public-symbol counts on PowerShell rows, and specify extending WI-1153's `pwsh` helper to emit these metrics in the same pass.
- **S6 (Hydrogen MINOR) — Confirmed.** `## Scope answers` (S6) notes that the `docs/dependencies.md` `pwsh` row landing before WI-1153's build covers this row's gating-mode use, and the `docs/dependencies.md` diff explicitly cites `WI-1157` alongside `WI-1153`.

No new fail-open, data-loss, Done-when gap, or minor defect found.

VERDICT: APPROVE findings=0

## Confirming round: Sol's final message, as returned

### WI-1152

The rubric independently covers the supplied scope intent. Confirmation is limited to the supplied bundle; the registries are not reproduced in full.

- **B4 confirmed:** S1 separates unattended landing from the later sitting, and Done-when records LLR-195 as owed.
- **S5 confirmed:** the spec and effort doc preserve above/below/unstamped comparison, retain SR-182, and name LLR-195’s re-cut.
- **S3 confirmed:** usage errors, malformed files, TOML format and builder-assigned carrier names are explicit.

- [MAJOR] S3 -> The revised spec requires TOML reviewed files while Done-when requires a `null` fork that never re-opens; TOML has no null value, so normal authoring of a confirmed fork cannot satisfy the stated file format and suppression contract together -> Specify a TOML-compatible representation for a fork digest, define its never-reopen meaning, and use it consistently in the effort doc, emitted suppressions and Done-when -> @owner

VERDICT: CHANGES-REQUESTED findings=1

### WI-1153

- **S6 confirmed:** the supplied patch adds the optional `pwsh` system-tool ledger row, its rationale and admitting authority; S6 requires it before build.
- **S3 confirmed:** the extension table enumerates comparison families, applies every mode, and declares the not-read default; Done-when verifies extension coverage.

VERDICT: APPROVE findings=0

### WI-1154

- **S2 confirmed:** Trust names the producer, failed write, consumers, declaration states, exit codes and adopter-controlled gating.
- **S3 schema confirmed:** the effort doc supplies keys, shapes, defaults and refusal of unknown or wrongly typed declarations.
- **S3 unreadable-source disposition confirmed:** parse/decode failures produce notices and fail strict runs.
- **S5 confirmed within the supplied evidence:** S5 assigns CMP-007 and explicitly settles the test call’s interface treatment. The registries themselves are unavailable for independent cross-checking.

VERDICT: APPROVE findings=0

### WI-1155

- **S3 unsupported-form disposition confirmed:** unsupported validated-field forms are refused, with verification required by Done-when.
- **S2 confirmed in substance:** Trust describes failed writes and explicitly references PROCESS.md §3.
- **S5 confirmed:** the affected LLRs, IF-254 and SR-224 are named; new Drafted rows carry the additions, and accepted-row amendments are recorded as owed to a sitting.
- **S3 boundary cases confirmed:** missing opening delimiters, fragment stripping and leading/trailing/doubled hyphens are explicitly covered.

VERDICT: APPROVE findings=0

### WI-1157

- **S2 confirmed:** absent/failing `pwsh` and parse failures receive explicit reporting, gating and re-stamp rulings; Done-when requires verification and preserves the baseline.
- **S3 confirmed:** nested functions contribute to their enclosing function and receive no separate census row.
- **S5 confirmed:** LLR-206 and IF-188 are named, sitting work is recorded, and SLOC, public-symbol counts and same-pass helper metrics are specified.
- **S6 confirmed:** S6 and the supplied ledger patch cover the gating-mode dependency.

VERDICT: APPROVE findings=0

## Sol's re-check of WI-1152, as returned

Resolved: `fork = true` with no digests is TOML-compatible and explicitly never re-opens. The spec-of-record and Done-when consistently reject entries with both representations or neither. Emitted suppressions must be ready entries under that schema.

No new fail-open, data-loss, or Done-when gap identified.

VERDICT: APPROVE findings=0
