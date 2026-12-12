# Adopting the kit in an existing repo (retrofit guide)

> `bootstrap.py` and the README quick-start assume a **new, empty** repo. This
> guide covers the harder, more common case: dropping the kit into a repo that
> already has code, history, CI — and possibly a non-Python stack. It is a
> reference doc (like `EXAMPLE.md`), not scaffolded into projects.

The short version: the **process layer ports everywhere as-is**; the **product
layer you rewire**; the two Python-reference generators (`gen_arch_map.py`,
`check_stubs.py`) you **port or explicitly drop — never leave passing
vacuously**. Requirements are **backfilled from the boundary outward**, not
retro-documented wholesale.

## 1. Scaffold into the existing repo

From the kit folder: `python scripts/bootstrap.py --dest /path/to/repo`.

**Where the machinery lives.** `bootstrap.py` never copies *itself* into the
scaffold (OI-59, ruled (a)+(c)): the kit folder is the **tool**, your scaffolded
repo is the **product**, and the tool stays where it is. Keep the kit checkout
around (conventionally as `project-trajectory/`, alongside or inside your
repo) — every later resync or config migration (`--migrate-config`, `--sync`)
runs `bootstrap.py` from *there*, never from a path inside your own repo, which
never receives a copy. Deleting the kit folder after init is a legitimate
choice, but it **forfeits resync and migration** by design, the same way
deleting any other build tool would; nothing in your scaffolded repo re-vendors
it for you. A second installer copy inside the scaffold was considered and
declined (OI-59 option (b)) — two installers drift, which is the class of bug
this invariant exists to prevent.

On a non-Python repo, declare it: `--stack node|go|rust|powershell` skips the
dead `pytest.ini` and appends the §2 rewiring checklist to `docs/status.md` as
Open-items bullets, so the remaining hand-edits are visible work items.
Bootstrap never overwrites an existing file (no `--force`), so collisions are
reported as `skipped (exists)` — resolve each by hand:

- **`.gitignore`** — skipped if present; merge `gitignore.template`'s entries in
  (the generated composites under `docs/test/` must be ignored, or they churn
  every diff — `report.md`/`report.html`, `perf-report.md`, `perf-metrics.json`,
  `stub-report.md`). If you'd rather *keep* a composite tracked, drop its ignore
  line and tell `check_docs.py` to skip it as a scanned doc with
  `--ignore docs/test/report.md` (repeatable) so it isn't flagged as an orphan.
- **`.gitattributes`** — skipped if present; merge in the one load-bearing rule
  `.githooks/pre-commit text eol=lf`. Without it a Windows clone with
  `core.autocrlf=true` rewrites the extensionless sh hook to CRLF and its
  `#!/bin/sh` shebang breaks (the pilot hit this). `gitattributes.template` also
  pins `*.sh`/`*.command` to LF and `*.ps1`/`*.cmd`/`*.bat` to CRLF.
- **`docs/kit-version`** — always (re)written, not skipped: it stamps the kit
  commit this scaffold/re-sync came from (see "Re-syncing" below). Commit it, so
  the next re-sync is a diff, not a guess.
- **`docs/kit-profile`** — always (re)written beside it: the structural choices
  (`stack=`, `omit=`) the process docs were *generated* with. `docs/process.md`
  and `docs/process-options.md` are not raw copies of the kit masters —
  bootstrap strips the masters' `kit-only` regions and keeps or stubs
  `profile:` regions per this record (an omitted section keeps its § heading
  plus a one-line stub; § labels never renumber). Commit it: a re-sync
  regenerates from it (see "Re-syncing" below).
- **`docs/kit-license`** — always (re)written beside those two: the kit's own
  **Apache-2.0** text, so your repo redistributes the copied kit files legally
  without anyone fetching it (§4(a)). Commit it. It covers **the kit files
  only** — your code, and every artifact this scaffold produces (your filled
  registries, requirements, architecture, log), are yours under whatever license
  you choose. Put that one in your repo's own `LICENSE`; the two don't compete.
  If you modify a kit file, §4(b) asks you to say so in that file — the delta
  from `docs/kit-version` is what makes that visible.
- **`.github/workflows/check.yml`** — if you have CI already, add the
  `check.py` invocation to it instead of adopting the reference workflow
  wholesale. Keep one definition of "passing": CI runs the same command you run
  locally.
- **`pytest.ini`** — Python repos with an existing pytest config: merge the
  tier markers (`smoke`/`full`/`release`) rather than replacing the file.
- **`src/`, `tests/`** — bootstrap only adds `.gitkeep`s; your layout stays.
  Point the harness at the real roots (`[paths]` `src`/`tests` in
  `docs/stack.ini`).
- **`README.md`** — skipped if present (the common case). Retrofit the
  *evaluator's rungs* into your existing README instead: a "Run it" section
  pointing at the root `run.{cmd,sh,command}` launchers (declare your
  capabilities in `docs/stack.ini`'s `[run]` section — one `<name> = <command>`
  line each — and the launchers present them; see §6)
  and a getting-started pointer at the `scripts/onboard.* → dev-setup → setup
  → check` ladder. A pure library deletes the launchers and describes usage.
- **Pre-commit hook** — `setup.{sh,ps1}` set `git config core.hooksPath
  .githooks`, which **overrides** any existing `.git/hooks` or hook manager
  (husky, pre-commit-framework). If you already have hooks, keep
  `core.hooksPath` at `.githooks` and call your own chain from the kit's
  hooks. Skipping the wiring is open only to a repository that runs none of
  the kit's agent routes: each of them (the loop, the session service, the
  claim and bookkeeping commits, the refresh, the merge slot, the
  coordinator lease) refuses to start in a checkout whose commit hooks are
  not on. CI remains the enforcement of record.
- **`scripts/dev-setup.*` roles** — the workstation script declares one
  **role** per contributor kind over a shared baseline; the default provisions
  every role, `--profile <role>` narrows to one. Fill the `ROLES` list (sh) /
  `$Roles` table (ps1) and each role's detect/install slots for your stack.
  *Upgrading from an earlier kit* (`--profile code|domain`, a single
  `DOMAIN_VIEWER_*` slot): move that slot's commands into a role entry (e.g.
  `design`); the default now installs all roles rather than just `code`.
- Delete what genuinely doesn't apply (e.g. `docs/interfaces.md` for a
  standalone project) — but prefer leaving the inert optional registries in
  place; they cost nothing empty.

## 2. Wire the harness to your stack

Edit **`docs/stack.ini`** — the single declared home for the product toolchain.
`check.py` reads it; CI, the pre-commit hook, and `setup.*` delegate to it, so a
stack swap is one file, not six copies. (Delete it to fall back to `check.py`'s
built-in Python-reference defaults — identical values.)

- **`[product]`** (format / lint / test) — swap the `ruff`/`pytest` commands for
  your toolchain (`gradle check`, `npm test`, `cargo clippy`, …). `{py}` is the
  interpreter running `check.py`; `{src}`/`{tests}` are `[paths]`. A command
  that runs `{py} -m <mod>` auto-fails on a missing module; any other
  executable's absence on PATH is the same designed failure. Drop a step you
  don't have by leaving its command blank.
- **`[tiers]`** — map smoke/full/release/all onto your runner's selectors (the
  A3 gap: non-pytest stacks declare their tiers here, e.g. a path or
  `--project`, instead of inventing an out-of-band scheme). **`[coverage]`** —
  the threshold and the extra args appended at the covered tiers.
- **`[paths]`** — point `src`/`tests` at your real roots.
- **`[step:<name>]`** — add a gate your **domain** needs (duplicate-code,
  license-lint, capability/dataflow integrity, …) as its own section:
  `command =` (required), `from-stage =` (ONE rung of the eight-stage ladder,
  default `DevStg-Impl`; the step runs from that rung UP — the retired
  `gates =` membership list is refused, and `migrate_vocabulary.py` rewrites it),
  `layer =` (`process|product`, default product). `check.py` runs it alongside
  the built-in plan, so CI and the local harness pick it up with no code change
  — and, crucially, your custom gates live **here**, not hand-edited into
  `check.py`, so the script stays take-wholesale on a re-sync (§6). The name may
  not shadow a built-in step.

(`scripts/check.py`'s "EDIT FOR YOUR STACK" constants are the same values, used
only as the fallback when no `docs/stack.ini` exists — prefer the profile.)
- **Process steps** (traceability, design-flows, doc-navigability,
  perf-budgets) — keep as-is. They are stdlib Python and read only the
  registries and docs, so they work identically for a Java, Kotlin, or Rust
  repo. The kit needs a Python 3.11+ interpreter on the machine for these even
  when the product isn't Python; that is the only requirement.

## 3. Non-Python stacks: the two generators (don't fake the guarantee)

Two shipped scripts parse **Python source specifically**:

- **`gen_arch_map.py`** (the AST walk behind the DERIVED architecture —
  WI-455: the dashboard's How-SW tab, the connectivity/containment coverage
  and the `sym:` oracle all scan the source live; there is no committed
  `docs/architecture.md` anymore). On a repo with no `.py` under `SRC` the
  scan is empty, and those layers would **pass vacuously** while the
  docs still claim the guarantee. Pick one, explicitly:
  1. **Declare `[arch-map] mode = files`** in `docs/stack.ini` (a fresh
     `bootstrap.py --stack node|go|rust|powershell` seeds it): the honest
     "no Python source here" declaration — the derived-architecture layers go
     **dormant** instead of passing vacuously, and nothing else changes. This is
     the default posture until you port.
  2. **Port the walk** (recommended for a repo you'll live in): any tool that
     can enumerate modules/symbols in your language (ts-morph, `go doc`, a
     Gradle task over the AST) writing into a routed **marker block**
     (`<!-- BEGIN/END GENERATED MODULE MAP -->` in your agent guide or a doc
     you keep) — the marker block is the whole contract; `--check`-style
     freshness is a string comparison, wired as your own harness step.
     **PowerShell repos start from the shipped port:** copy
     `scripts/gen_arch_map.reference.ps1` to `scripts/gen_arch_map.ps1`, edit
     its `$ModuleGlob` / `$EntryScripts` / `-Flow` default, and drive it with
     `-Doc <your doc>` plus `-Check`. `-Doc` is required and has no default:
     the kit itself no longer keeps a committed architecture document, so a
     port that guessed one would write into a file the adopter never declared.
  3. **The stack-neutral fallback** (`gen_arch_map.py --mode files --doc
     <your doc>`): one row per source file (path + first comment line) into
     the same marker block. No new runtime, works for any language, and
     `--check` still trips on a file added/removed/renamed or a summary edit
     — a real freshness gate, just coarser.
  The same script's **`--cli-doc`** mode is a separate, opt-in question: it
  splices every scanned module's `argparse` surface (flags, help, and the
  module's declared `Contracts: IF-###` line) into a
  `<!-- BEGIN/END GENERATED CLI REFERENCE -->` pair, so an interface row can
  state the crossing and stop instead of hand-copying the flags into its
  `contract` cell. It is Python/`argparse`-specific and it is **not**
  scaffolded: create the doc with the marker pair, declare it in `[generated]`
  as kind `cli`, and the shipped `cli-reference` step gates it. Do nothing and
  the step is vacuous.
- **`check_stubs.py`** is Python-only and already optional/product-layer: swap
  it for your language's equivalent or ignore it.
- **`check_flows.py`** (the authored "Runtime flows" section, required from DevStg-Tests)
  reads only the doc and the registries, so it ports as-is — but the diagrams it
  checks are hand-written. Retrofit it the same three ways you handle any
  generated block you can't yet fill (mirror the `gen_arch_map` choice above):
  **author** the section (write the sequence diagrams for the key scenarios and
  cite their SR/LLR ids), **retitle-and-cite** an equivalent section you already
  have, or **drop** the flows step from `check.py` and record that in
  `docs/status.md` constraints. Don't leave the template's `-000` placeholder
  flow citing example ids — `--no-placeholders` (wired from DevStg-Tests) will flag it.

### Which command is "passing" on a non-Python repo

There is **one** definition of passing, and CI must run it too. On a PowerShell
repo that is **`scripts/check.ps1`** (the launcher that runs lint + tests +
`trace.py` + your own arch-map freshness step, if you wired one) — *not* `check.py`, which drives
the Python toolchain. Wire `.github/workflows/` to invoke the same `check.ps1`
so local and CI agree (the FileBackup pilot's canonical gate is `check.ps1`; its
`check.py` is a thin optional shim, not the source of truth). Whatever you pick,
state it in `AGENTS.md`/`CLAUDE.md` so an agent runs the real gate, not a
half-gate.

## 4. Backfill requirements from the boundary, not wholesale

Retro-documenting an entire existing codebase into SN→SR→LLR→TC rows is
make-work that produces paraphrase, not traceability. Instead:

Start with the [authoring skill's adopter revalidation](skills/spine-authoring/SKILL.md#at-adoption-or-a-material-project-change):
derive the relevant hats from this project's vision, then check missing needs
and affected SRs before backfilling its implementation.

- **Let `docs/stage` derive to `DevStg-Reqs` honestly**, whatever the code's
  maturity — the stage describes the *registry's* coverage of the product, and
  that coverage starts near zero. Accept up to DevStg-Tests/DevStg-Impl only when
  their criteria genuinely hold for the scope the registries actually cover.
- **Write SNs/SRs for the load-bearing behavior first**: what the project must
  keep doing (the things a regression would page you for), plus the
  failure-mode expectations — ordinary needs the hats roster's questions
  surface per decomposition (`hats.toml`, process.md §1). These are cheap rows
  with high protective value.
- **New work gets the full spine from day one**; existing code earns rows when
  you next touch it (the same change that edits the code adds its SR/LLR/TC).
  Coverage grows along the paths that actually change — which is where the
  risk is.
- Existing tests can be adopted as TCs: give each meaningful test a `TC-###`
  row and tag the test with `Implements: TC-###` (process.md §3) — no rewrite
  needed.
- **A converted row keeps its status only while it keeps its meaning.** When
  existing requirements come into the spine, whether through
  `migrate_carrier.py` or rewritten from your own documents, a row whose
  converted text says what the accepted one said stays `Accepted`. A row the
  conversion changed in meaning (merged, split, narrowed, widened or newly
  derived) is `Drafted` until it is accepted again. `migrate_carrier.py`
  converts the carrier only, so a need outside a draft heading arrives
  `Accepted`: set the ones whose meaning changed back to `Drafted` by hand.

## 5. First passing run

```
python scripts/derive_stage.py     # compute docs/stage (the effective stage) from the artifact states
python scripts/check.py            # runs every step at or above docs/stage (DevStg-Reqs to start)
python scripts/trace.py            # writes docs/test/report.md
```

The DevStg-Reqs selection is deliberately small (doc navigability). **The stage is
derived, not bumped** (process.md §7; process-options.md "Derived gate model"):
`docs/stage` is generated by `scripts/derive_stage.py` from the artifact states,
and it rises as you **accept artifacts in a reviewed commit** (`Status`
`Drafted`→`Accepted`, the same field at every tier including SN) and regenerate —
CI reads the cached record and selects the higher steps with you. A fresh scaffold
ships the comment-only `stage.template` placeholder; the first `derive_stage.py`
run above turns it into a real record (until then the `derived-stage --check` step
passes with a note, so you upgrade without a day of failing checks).

**Weigh the opt-in layers now** — they cost nothing until enabled, and adoption
is the cheapest moment to decide: the unattended coordinator, the reviewer dial,
and the **vendored guardrails / efficiency packages** (process-options.md
"Tier-conditional guardrails" names worked examples — a behavior package and a
token-efficiency package). Re-check the same list at every re-sync (§6).

## 6. Re-syncing an existing adoption (picking up kit updates)

A repo that adopted the kit months ago will drift behind it: new scripts, renamed
tiers, split docs, retired files. Re-syncing is *not* a fresh bootstrap — you
merge kit changes into files you have filled in, and that merge call is
deliberately a person's (or an LLM's): `SR-036` carries
`verification_method = "Inspection"` precisely because *did the adopter edit this, and
does their edit still mean something under the new kit?* is not a fact a tool
holds.

**The procedure and every rule live in [`RESYNC_PACK.md`](RESYNC_PACK.md)** — the
kit's LLM re-sync pack. It is ONE HOME on purpose: these recipes used to sit here
*and* in the `downstream-resync` skill, and the two drifted apart within weeks at
zero re-sync traffic (OI-27). This section frames the job and points; the pack
does it. Read the pack from the kit checkout you are syncing **to** — the same
one you are diffing against.

The pack's deviation review also routes material purpose or assurance changes
through [adopter revalidation](skills/spine-authoring/SKILL.md#at-adoption-or-a-material-project-change).
Preserving a customized roster is the starting point for judging its relevance.

| What you need | Where |
| --- | --- |
| full kit upgrade or scoped spine rebuild: choose the route and its completion conditions | pack §0 |
| the procedure: what to read, in what order, and the judgement SR-036 leaves to you | pack §1 |
| the file-by-file deviation review over the `MAPPING` inventory — overwrite / regenerate / re-apply-dials / preserve, and the sets that only move together | pack §2 |
| the per-change migration entries, each anchored `[since <kit sha>]` so your stamp-to-target range selects the ones that apply | pack §3 |
| the translation helper for concept renames (`drive.py` → `dispatch.py`, `UN-###` → `SN-###`, `retired` → `cancelled`, the `G*` tags → the stage ladder, …) | pack §4 |
| when the pack stops being prose: the named promotion trigger and what it promotes to | pack §5 |

**One standing rule in that table is overridden by the migrations.** The deviation
review classes a committed derived cache as *preserve* — its value is the repo's
own. Pack §3 inverts that twice, and in opposite directions:

- **`docs/gate` is now DELETE-at-re-sync, not preserve.** The whole three-value
  bar axis retired: nothing derives that file any more, no reader consults it, and
  no value in it is needed. `git rm docs/gate` along with `derive_gate.py`, the
  `derived-gate` step and `gate.template`.
- **`docs/stage` is the successor and the one that is kept** — but as a
  *generated* cache it is **regenerated**, never merged: run
  `python scripts/derive_stage.py` once and commit the result.

Take the pack entry's word over the class here; it is the more specific rule and
it says so in place.

**A filled registry the kit's schema now refuses.** Since the design rows lost
their `module`, `code_symbol` and `component` cells, every kit script refuses a
design-row registry still carrying one, so this migration runs before any
other check of the re-sync: `python scripts/migrate_carrier.py
--llr-trace-cells` removes the three cells in place and nothing else, and the
removal then owes one acceptance act over your accepted design rows (trace
cells removed, requirement text unchanged). The pack's entry gives the steps.

The anchor the whole procedure turns on is `docs/kit-version` — the kit short-SHA
+ date `bootstrap.py` stamps at scaffold time (§1), which is what makes a re-sync
a **diff** instead of a guess. Pack §1.1 says what to do with it, including the
tarball case where it reads `unknown (kit not a git checkout)` and there is no
range to diff.

### Repos whose `AGENTS.md` already means something else

The kit's model is **`AGENTS.md` = the agent guide** (with thin `CLAUDE.md`/
`GEMINI.md` stubs pointing at it). Some repos already use `AGENTS.md` as their
**project encyclopedia** — the single source for architecture, invariants, and
history — with `CLAUDE.md` as the thin agent guide. That's the **inverse** of the
kit layout (the FileBackup pilot is exactly this case), and it's fine: the kit
cares that *one* file is the durable source of truth and the others point at it,
not which filename plays which role. When re-syncing such a repo:

- **Don't let bootstrap overwrite your `AGENTS.md`** with the kit's guide
  template — it's skipped as an existing file, but never `--force` it here.
- Put the kit's **agent-guide content** (the working agreement, the "how we work"
  rules, the generated code-map routing) wherever your agent guide actually lives
  — for the inverse layout that's `CLAUDE.md`. Route `gen_arch_map`'s `--doc`
  there, not blindly into `AGENTS.md`.
- Keep the pointer discipline: whichever file is the encyclopedia, the others say
  "defer to it, don't duplicate." State the mapping once at the top of each file
  so an agent isn't guessing which `AGENTS.md` convention this repo follows.

## 7. Standards crosswalk (for people and tools from standards-world)

Most of the kit's vocabulary is a **right-sized application of established
systems-engineering ideas**, not a new invention. This table maps kit terms to
their standard equivalents so an adopter (or an LLM) fluent in those standards can
onboard instantly and settle definition disputes by citation. It is for
**communication and citation only** — the kit deliberately borrows the *ideas*,
not any standard's full mandated process (that ceremony is exactly the weight the
Proportionality doctrine warns against; see `process-options.md`). Where the kit
honestly deviates, the row says so.

| Kit concept | Standard equivalent | Notes / honest deviation |
| --- | --- | --- |
| `SN`→`SR`→`LLR`→`TC` spine | ISO/IEC/IEEE 29148 StRS → SyRS/SRS requirement levels; DO-178C HLR/LLR + trace-to-test | `SN`≈StRS (stakeholder), `SR`≈SyRS/SRS (system/software), `LLR`≈DO-178C low-level requirement/design. The kit collapses the ceremony into four registry tiers. |
| `trace.py` output (`report.md` / graph) | Requirements Traceability Matrix (RTM) | Same job — every requirement linked to its verification — generated from the registries, never hand-maintained. |
| Gates `DevStg-Reqs`–`DevStg-Impl` | Technical review gates SRR / PDR / CDR / TRR (IEEE 15288.2) | Rough altitude match, not a 1:1 mapping: `DevStg-Reqs`≈requirements agreed (SRR), `DevStg-Tests`≈design/impl reviewed (PDR/CDR), `DevStg-Impl`≈verified (TRR). The kit's gates are lightweight self-reviews, not staffed milestone reviews. |
| `DevStg-Release` | Functional / Physical Configuration Audit (FCA / PCA, IEEE 15288.2) | Confirms the built product matches its requirements and its declared configuration before release. |
| `IF-###` interface catalog | Interface Control Document (ICD) | One row per interface of record; the kit's is a registry catalog, not a standalone controlled document. |
| `PB-###` performance budgets (§9) | Technical Performance Measures (TPMs) / resource budgets | Same intent — track measurable performance/resource targets against thresholds. |
| `ASSET-###` + manifest/hash | Configuration items + baselines (IEEE 828 / ISO 10007) | A configuration item with a recorded, hashable baseline; the kit tracks provenance/license/hash in text where the asset itself can't be diffed. |
| `status.md` risks & assumptions | Risk register (ISO 31000 family) | Same purpose — a living record of identified risks and assumptions; the kit keeps it lightweight and inline, not a separate managed register. |
| `VerificationMethod` column | TDIA methods — Test, Demonstration, Inspection, Analysis (MIL-STD-961E / ISO/IEC/IEEE 29148 / INCOSE SE Handbook) | Direct adoption. Plus the kit's `Manual` and `Vouch`; `Vouch`'s nearest analog is a witnessed test / QA sign-off, with the vouched-vs-mechanized reporting deliberately beyond the standards (process.md §4). |
| Overall needs → requirements → outputs → verification shape | FDA design controls (21 CFR 820.30) / ISO 13485 Design History File (DHF) | A structural cousin, not a claim of compliance: the same design-input → design-output → verification loop, right-sized for software. |

## 8. The light spine: stakeholder needs and open items alone

Some repositories need only the top of the spine: their **stakeholder needs**,
and **open items** to track the decisions taken about them. They carry no work
items, no requirements below the needs and no test cases traced to them. That
is the **light spine**. It is a documented subset of the scaffold, not a
bootstrap profile.

**The way in.**

1. Scaffold as in §1, from the kit folder:
   `python scripts/bootstrap.py --dest /path/to/repo`.
2. Declare the work-item layer off, one line in `docs/process.toml`:
   `[checks] trajectory_check = false`. This dial is the variant's whole
   opt-in. Without it, a pending open item that no queued or claimed work item
   cites is an error (process.md §5, "Open items"), and a light-spine
   repository has none to cite it. With it, the work-item checks stand down
   (process-options.md, "Trajectory / work-items layer"), and the generated
   `docs/open-items.html` shows **every** pending item as a decision card
   rather than only the cited ones.
3. Fill `docs/requirements/stakeholder-needs.toml` and
   `docs/requirements/open-items.toml` (the open-items template's header says
   how to write a brief). After adding rows, run `python scripts/trace.py
   --bump-ids`, `python scripts/derive_stage.py`, `python scripts/gen_okf.py`
   and `python scripts/gen_open_items.py`, and commit what they write.

**What it takes.** The needs and stakeholders registry; the open-items
registry; `docs/open-items.html`, the decision page, regenerated from that
registry. Optionally, `docs/status.md`'s generated status block, which lists
the same pending items.

**What it leaves out.** The work-item registry and its specs: leave
`docs/work/` and `docs/specs/` as the scaffold wrote them, holding only their
`-000` examples. No reader counts an example, so the repository carries no
work item. Deleting the two folders is allowed, but two scaffolded documents
link into them (`docs/specs/README.md` and `docs/process-options.md`), so
`check.py`'s documentation step then reports those links until you remove
them too. The requirement, design and test-case registries stay at their
`-000` examples. `PROJECT_STATE.html`, the work-item dashboard, is not
rendered while the dial is off.

**The checks it runs.** The pre-commit hook and `check.py` as scaffolded,
unchanged. Under the dial, the work-item steps (`trajectory`,
`trajectory-map`) pass with nothing to check. The steps that read open items
(`open-items`, `ruling-sync`) and the id, stage and documentation steps run as
in any repository. Optionally, `python scripts/gen_open_items.py
--ruled-cover` (warn-only) lists the ruled items whose work is outstanding.
Add it to `docs/stack.ini`'s `[run]` section if you want it on the menu.

**An item's life: `pending` -> `ruled` -> `implemented`.** A full-spine
repository records that a ruling was carried out on the work item that did the
work. A light-spine repository has no work item, so the item records it
itself:

- `pending` while it waits for the decision. It shows on the decision page.
- `ruled` once the decision lands in `docs/log.md`'s Decisions log, with
  `ruled_date` and `ruling_ref` set. It leaves the decision page.
- `implemented` once what the ruling asked for is done.

**What carries a ruled item** (this is the rule's home for the light spine;
the open-items template points here). The ruled-cover report judges only
`ruled` items, so an `implemented` one is settled. A `ruled` item is carried
when its `follow_up` cell says what carried it out (or `none — <why>`, for a
ruling that asked for no change), or when a later open item (one with a higher
number) names it and that item is `pending` or `implemented`, or is `ruled` and
itself carried. A decision handed on to a later item is therefore still
carried once that later item's work is done and it reads `implemented`. The
report names each other ruled item. That list is the light spine's to-do list:
decisions taken whose work has not been done.

Moving to the full spine later is additive: file work items, cite each pending
item from a queued row, and set the dial back to `true`.
