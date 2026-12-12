# The LLM re-sync pack (bringing an adopted repo forward to a newer kit)

**Who reads this:** an LLM agent (or a human) carrying a repo that adopted this
kit at some earlier commit forward to a newer one, or rebuilding its stale
requirements spine with selected current tooling. It is the single home for the
re-sync *rules* — the file classes, the per-change migration entries, the
concept renames. `ADOPTING.md` §6 frames the job and points here; the
`downstream-resync` skill sequences it and points here. **If a rule is wrong,
fix it here** — there is no second copy to keep in step.

<!-- check_vocab: allow-file — this pack is the DECLARED home of every concept
rename the kit has shipped, so it necessarily spells out retired vocabulary on
both sides of each arrow (§4 is literally the translation table). Exempting the
whole file is correct here and correct nowhere else: an entry that could not name
what it replaces would be useless to the reader it exists for. -->


**Where this lives, and which copy to read.** This is a kit reference doc
(`project-trajectory/RESYNC_PACK.md`), like `ADOPTING.md` and `EXAMPLE.md` — it
is **not** scaffolded into an adopting repo, deliberately. A copy frozen in your
repo at adoption time would be missing exactly the entries you need (the ones
added since), and a re-sync doc that is stale on the day it matters is worse than
no doc. So read the pack **from the kit checkout you are syncing TO** — the same
checkout you are diffing against, which this procedure already requires you to
have.

**The one anchor you have** is `docs/kit-version` in the adopting repo: the kit's
short SHA + date that bootstrap stamped there. Every entry in §3 and §4 below
carries `[since <sha>]` — the kit commit at which the change landed. That is what
makes range selection mechanical rather than a 40-entry read: your stamp's SHA to
your target SHA is a range, and an entry applies when its `since` SHA is **in**
that range. See §5 for what happens when the entries stop being prose.

---

## 0. Choose the scope

A **kit upgrade** changes the process/tooling version; a **spine rebuild**
rechecks what the product owes its users. Choose from the user's request:

| Request | Route |
| --- | --- |
| Update the adopted kit, preserving sound project requirements | Full upgrade: §1–§4, selecting migrations by commit range. |
| Reassess stale requirements and reconnect them to an existing or replacement implementation | Spine rebuild: §0.1. Take only the supporting kit changes it needs. |
| Do both | Track the two outcomes separately; use §1 for the full upgrade and §0.1 for the semantic work. |

Routine tooling updates do not require whole-spine rederivation. A spine rebuild
need not adopt the coordinator, work-item lanes, dashboard or every optional
check. Existing project obligations and approval authority still apply.

### 0.1 Spine rebuild: the short route

Keep one scoped rebuild record with the selected kit commit, current step,
operator decisions, remaining gaps and next action. Link the live registries and
review evidence; avoid copying their prose into parallel summaries. Use the
[spine-authoring skill](skills/spine-authoring/SKILL.md) for tier questions and
acceptance rules rather than inventing another method.

1. **Establish the baseline.** Work on an isolated branch/worktree when the
   existing checkout is active. Read the product vision, user workflows, existing
   requirements and a bounded sample of implementation/tests. Record what is
   implemented, intended, obsolete or unknown; current behavior is evidence, not
   automatically a requirement. Keep the previous definitions recoverable in git
   or an archive. If an independent fresh derivation is useful, give that reviewer
   the agreed inputs without legacy requirements/code; call other reviews informed
   reviews, not blind derivations.
2. **Refresh the minimum coherent tooling.** Select a committed kit revision and
   compare its spine templates and checkers with the adopter's. Preserve filled
   registries, project policies and stack-specific harnesses. Follow §2's ownership
   and set-together rules and only the §3 migrations needed by the selected files.
   An isolated vendored checker copy must include its imports/resources, provenance
   and license; exercise it against this project's carriers before switching over.
   Record the selected files, revision and deferred integration in the rebuild
   record. **Do not advance the whole-kit stamp for this partial resync**, and do
   not run whole-repo bootstrap merely to copy spine tools: it can re-stamp the
   repo. With the operator's authorization, new optional hooks may stay disabled while
   relevant spine checks run manually and are enabled as integration becomes ready.
   Preserve existing enforced checks unless the operator explicitly changes them.
3. **Review stakeholder needs, then the frame and assumptions.** Recheck users,
   outcomes and applicable review perspectives against the product's purpose.
   Draft needs in user terms, including realistic limits on guarantees. Review
   system boundaries, external actors and assumptions before deriving SRs. An
   assumption that needs detection or a response must have an explicit requirement
   disposition. Present each affected acceptance scope when ready; obtain its required
   acceptance before treating it as the baseline for the next tier. Do not reopen
   accepted material merely because another review round starts.
4. **Derive and reconcile SRs.** Derive measurable system obligations from those
   accepted inputs, then compare with legacy requirements and their rationales.
   Keep IDs when meaning survives; record splits, replacements and retirements.
   Distinguish a missing requirement from an unmet requirement that needs code.
   Seek cross-review where useful and available: prioritize material omissions,
   contradictions, unsafe promises and infeasible budgets. Disposition suggestions
   against actual users and failure impact; a hypothetical edge case alone does
   not justify another mechanism. Reviews advise; the declared authority accepts.
5. **Break down the accepted SRs into a buildable design.** Allocate modules,
   interfaces, LLRs and verification cases with trace links. Document contracts at
   real seams and reuse common behavior. Reconcile existing code and tests against
   this design: retain, adapt, replace or remove. With authorized cleanup, remove
   obsolete live definitions and stale links; git/archive preserves their history.
   Planned tests and passing legacy tests do not establish verification of a newly
   changed obligation. Record actual evidence only when it exists.
6. **Validate and hand off to implementation.** Run the selected target-version
   integrity/schema/trace and documentation checks against the adopter, plus its
   applicable product checks. Resolve affected broken links and contradictions;
   list remaining findings and their effect on readiness without suppressing them
   to obtain a passing result. Hand off the accepted inputs, reviewed design and
   interfaces, implementation/test bindings, and a short ordered work plan. State
   which acceptances or evidence remain outstanding. Implementation readiness is
   not full verification, release qualification or a completed whole-kit upgrade.

Resume from the recorded step and accepted decisions. Expand into the detailed
migration entries only when the selected tooling actually needs them.

---

## 1. The procedure

For a full kit upgrade, this is what to read, in what order, and where the
judgement sits. Do not improvise a wider sweep — the deviation review in §2 is
the sweep.

### 1.1 Establish the range

1. Read `docs/kit-version` — the kit short-SHA + date this repo was last
   scaffolded or re-synced from — and `docs/kit-profile`, the structural choices
   (stack + omitted sections) its process docs were *generated* with.
2. **If the stamp reads `unknown (kit not a git checkout)`**, the repo was
   scaffolded from a tarball and has **no anchor**. Do not guess a range.
   Reconstruct one from artifacts: which scripts and docs the repo actually has,
   which registry carriers are live, which columns its registries carry. Each §3
   entry names the artifacts its change creates or moves, so the entries
   themselves are the probe list. Treat the whole of §3 as potentially applicable
   and re-stamp honestly at the end.
3. Choose the target kit commit. **Sync only from a committed kit state**, never
   a dirty kit tree: bootstrap stamps `<sha>-dirty` and warns, and a dirty stamp
   is unreproducible and cannot be diffed later.
4. Diff the recorded SHA against the target *before touching anything*, so the
   moves below are driven by what actually changed rather than by this document's
   full length.
5. While the diff is open, recheck the **new capability surface** across the
   range — new or updated skills (`skills/INDEX.csv`), opt-in layers added to
   `process-options.md`, new vendorable packs (guardrails / efficiency /
   knowledge). An upgrade that only takes script fixes leaves accelerators on the
   table (`ADOPTING.md` §6).

### 1.2 The judgement this pack does NOT make for you

`SR-036` declares the overwrite-vs-preserve call **`verification = "Inspection"`**
— one of a handful of non-Test requirements in the kit's own spine — because it
rests on a fact no tool holds: *did the adopter edit this file, and does their
edit still mean something under the new kit?* This pack bounds what you look at
and states the default class for every kit-owned path. **It does not decide a
file you have edited.** Where §2's class and your local edit disagree, that is a
decision for the operator, recorded in the re-sync commit — not something to
resolve by taking the kit's copy because it is newer.

For changes affecting the project's purpose, stakeholders, domain or assurance
method, use the [authoring skill's adopter revalidation](skills/spine-authoring/SKILL.md#at-adoption-or-a-material-project-change)
to assess its hats, possible missing needs and affected SRs. Record a scoped
no-semantic-impact conclusion when that is the upgrade's actual result.

### 1.3 The order of moves

1. **Legacy one-word policy files first.** If the repo still carries them under
   `docs/`, fold them into `docs/process.toml` **before running anything else** —
   running with both homes live is *refused*, not resolved by precedence. §3
   entry *One policy home* has the command.
2. **Then a plain `bootstrap.py --dest .` re-run.** This is **ADD-ONLY**: it
   creates the files the repo lacks, updates **nothing** it already has, and
   never deletes a script the kit has since retired. It is the safe first move,
   not the whole move.
3. **Then the deviation review** (§2) over the changed files: overwrite,
   regenerate, re-apply dials, or preserve — per file, per its class.
   After taking the prompt templates and their generator, run
   `python scripts/gen_prompt_catalog.py` to refresh `prompts/CATALOG.md`.
   Bootstrap initializes it for fresh scaffolds; its fresh-only initialization
   does not regenerate an existing adopter's catalog.
4. **Then the applicable §3 entries**, oldest first. They cover what a file copy
   cannot: registry conversions, renamed or deleted scripts you must remove by
   hand, config folds, and state you must reconcile before a derived value is
   trustworthy. Where two entries touch the same artifact, the later one may
   *supersede* the earlier — each such pair says so in its text.
5. **Then the translation helper** (§4) for any concept your own prose, scripts,
   CI or registry cells still spell the old way.
6. **Re-stamp last.** Re-run bootstrap to refresh generated pieces (it re-stamps
   `docs/kit-version` + `docs/kit-profile`), refresh materialized per-agent
   skills with `bootstrap.py --dest . --sync` (scope guarantee: `--sync`
   force-overwrites ONLY the `<agent>/skills/…` subtrees, nothing else — the
   `skills-sync` gate flags a drifted copy), and commit the stamps as the
   **last** step so the record reflects the state you actually landed on.

### 1.4 Verify — and why a pass can lie

Run the harness (`scripts/check.py` / `check.{sh,ps1}`) and `scripts/check_docs.py`.
A re-sync that leaves the harness failing is not done.

**A pass is only as new as your checkers.** If step 3 left any kit-owned script
un-updated, the repo is being judged by the OLD one — which cannot see what the
new kit refuses. This is measured, not hypothetical: on a three-week range, an
add-only re-sync leaves the spine registries under **both** carriers, a state the
current kit hard-refuses, and the surviving old `trace.py` passes it
(`tests/test_old_kit_resync.py` pins exactly this). Before believing the pass,
run the **target** kit's checkers against your tree —
`python <kit>/scripts/trace.py --strict` from your repo root — and treat any
disagreement between the two as the list of moves step 3 still owes.

---

## 2. The file-by-file deviation review

### 2.1 The inventory

`bootstrap.py`'s `MAPPING` list is the authoritative inventory of every file the
kit places in an adopting repo: each row is `(source in the kit, destination in
your repo)`. Read it from the **target** kit — it is the file list for this
review, and it is generated-by-being-executable rather than a hand-kept table
that can rot. The kit checkout you are diffing against carries the reference copy
of every source in it, so "what should this file look like?" is always answerable
by reading, never by inference.

Walk the destinations, not your whole tree: a path that is not a MAPPING
destination is yours, and no re-sync rule applies to it.

### 2.2 The four classes

- **Overwrite freely (kit-owned; you don't hand-edit these).** The process
  scripts under `scripts/` (`trace.py`, `spine_rules.py`, `derive_stage.py`,
  `check_docs.py`,
  `check_flows.py`, `check_perf.py`, `check_privacy.py`, `gen_arch_map.py`,
  `gen_*`, `agent_loop.py`), the git hooks (`.githooks/pre-commit`,
  `.githooks/commit-msg`, `.githooks/pre-push`), `pytest.ini` markers, and
  **`scripts/check.py`**. `check.py` is safe to take wholesale because your whole
  toolchain lives in `docs/stack.ini` — the format/lint/test commands **and any
  project-specific gates, as `[step:<name>]` sections** — not in `check.py`. (If
  you still have a hand-added step inside a pre-`[step:]` `check.py`, move it into
  a `[step:<name>]` section once and it survives every re-sync after.) Diff before
  committing anyway, so a kit change you disagree with doesn't land unread.
- **Regenerate, never raw-copy (kit-owned but generated).** `docs/process.md` +
  `docs/process-options.md` are *generated* from the kit masters per the recorded
  `docs/kit-profile`. Raw-copying `PROCESS.md`/`PROCESS_OPTIONS.md` over them
  would ship the masters' `kit-only`/`profile` marker comments, the copy-me
  meta-prose, and any sections your repo opted out of. To take the new versions:
  **delete the two files, then re-run `bootstrap.py --dest .`** — it re-reads
  `docs/kit-profile` (explicit `--stack`/`--omit` flags override it), regenerates
  them with the same structural choices, and re-stamps `kit-version` +
  `kit-profile`.
- **Overwrite, then re-apply your dials (kit-owned, but hand-edited).**
  `docs/process.toml` — the one home for every process dial (gate authority, the
  operator-acceptance level, push authority, the reviewer count, the privacy and
  secrets gates, guardrails, the blackout window). Unlike `docs/stack.ini` it is
  **kit-owned**: its explanatory header and its key set come from
  `process.toml.template`, so take the kit's version on re-sync and re-apply your
  non-default values in the same commit — by hand, or by re-running the scaffold
  pass with `--gate-policy` / `--push-policy` / `--privacy-check`, which rewrite
  one key in place instead of replacing the file. `--force` **rewrites the whole
  file and resets every dial to the kit defaults**; never aim it at a live repo
  without a diff pass.
- **Preserve always (yours; the kit only seeds them).** `docs/stack.ini` (your
  declared toolchain — the kit seeds the Python reference once and never
  re-touches it; its `[generated]` section, the integrator's auto-resolution
  allowlist, is likewise project-owned), every registry — the four spine TOMLs
  (`docs/requirements/stakeholder-needs.toml`, `system-requirements.toml`,
  `low-level-requirements.toml`, `docs/test/test-cases.toml`) plus the off-spine
  registries that did not move carrier, and their legacy `.md`/`.csv` forms in a
  repo that has not run `migrate_carrier` yet — the `docs/work/` WI spec folder,
  `docs/status.md`, `docs/log.md`, `docs/plan.md` (your work plan — the kit seeds
  the block-list skeleton once), `docs/iteration/` + `docs/iteration_index.md`
  (session history), `docs/runtime-flows.md`'s authored flows (the architecture
  itself derives — there is no committed copy to preserve, see the
  `docs/architecture.md` RETIRES entry), `AGENTS.md` project content, the root launchers' EDIT
  slots, and `.gitignore`/`.gitattributes` (merge new kit lines in by
  hand). (`docs/gate` was in this set until it RETIRED — see below.) `bootstrap.py` **skips existing files**, so a plain re-run won't clobber
  these — but don't run it with `--force` against a live repo without a diff pass.

Two classes have **exceptions that an entry states**, and the entry wins: a §3
entry may invert a standing rule for one file, and `docs/gate` is the case that
demonstrates both directions — an early migration required it to be
**regenerated** rather than preserved, and the final one **DELETES** it outright
(nothing derives or reads it any more; its successor is `docs/stage`, which is
generated and so is regenerated, never merged). Read the applicable entries
before applying the classes, not after.

### 2.3 Set-together files

Some kit-owned files only work as a **set** — take a newer hook with an older
`check.py` and every commit fails on a step that doesn't exist
(`check: no step named '<x>'`). Never re-sync one half of a set:

- `.githooks/pre-commit` + `scripts/check.py` — every entry that adds a harness
  step (`skills-sync`, `okf`, `trajectory-map`, `derived-gate`) names this.
- `scripts/trace.py` + `scripts/trace_text.py` — an `ImportError` on first check
  otherwise, not a quiet degradation.
- `scripts/spine_carrier.py` with `trace.py`, `check_trajectory.py`,
  `check_docs.py`, `trunk_step.py` and `agent_route.py`.
- `scripts/gen_trajectory.py` + the six `traj_*` renderers.
- The work-item vocabulary set: `check_trajectory.py`, `schedule.py`,
  `agent_common.py`, `wi_convert.py`, `gen_trajectory.py` + `traj_*`,
  `bootstrap.py` — the loaders, scheduler, converter and dashboard must share one
  status vocabulary.

`bootstrap.py` copies each set together; a hand-managed re-sync must too.

### 2.4 The per-file walk

For each MAPPING destination that the range changed:

1. Does the file exist in your repo? If not, the add-only re-run already created
   it — read it and move on.
2. Which class (§2.2) is it in, and does an applicable §3 entry override that
   class for this file?
3. Does your copy differ from the kit's copy at your **recorded** SHA? If it does
   **not**, you never edited it — take the kit's new version outright.
4. If it does differ, that difference is your edit. Re-apply it on top of the new
   version, or record why you are dropping it. This is the SR-036 judgement
   (§1.2); it is the only step of this review that is not mechanical.
5. Is it in a set (§2.3)? Then move the whole set in the same commit.

---

## 3. What changed over time

Every entry is anchored: `[since <sha>]` is the kit commit at which the change
landed, so an entry applies when that SHA falls inside your stamp-to-target
range. Entries are ordered **oldest first** — apply them in that order.

*(Writing an entry for a change that has not committed yet? You cannot know your
own commit's SHA, so anchor at the **preceding** commit and say so in a
parenthetical — the convention several entries below already use. Never leave an
entry unanchored: an entry with no SHA falls in no range and every re-sync skips
it silently.)*

### The TC `Tier` column [since af852db7]

Adoptions created `docs/test/test-cases.csv` before the `Tier` column existed.
`trace.py --strict-schema` requires `Tier` as a non-empty field (it validates the
full TC schema at DevStg-Impl). Migration is mechanical: add a `Tier` column and set a
default of `Full`; mark hardware/network/interactive cases `Release` so they
don't run on unattended CI. Once the column is present, `--strict-schema` also
validates that values are in `{Smoke, Full, Release}`, so tighten any free-text
entries at the same time.

### UN → SN id-tier rename (User Need → Stakeholder Need) [since 3ea00aa5]

The top tier was renamed. **Keep the id *numbers* — only the prefix changes**
(`UN-014` → `SN-014`); renumbering would break every back-link. Recipe: rename
the file reference and the prefix in the stakeholder-needs registry and every
`SN-Refs`/`UN-Refs` cell across the SR registry, then rerun `trace.py --strict`
(it validates the SN↔SR join and will flag any missed `UN-###`). **Do *not*
rewrite audit-log / status.md evidence quotes** that say "UN-014" — those are a
historical record of what was decided at the time; rewriting history to match a
later rename is dishonest. Leave them, optionally with a one-line
"(UN-### = today's SN-### after the rename)" note where confusion is likely.

- *Tooling latitude:* `trace.py` intentionally does **not** accept legacy
  `UN-Refs` — a lingering `UN-` after you claim the rename is done is a real
  orphan you want surfaced, not silently bridged, and the migration is a one-time
  find-replace, not an ongoing compatibility burden. If your repo is mid-rename
  and wants a transitional deprecation warning, that's a *local* patch to your
  copy of `trace.py`, not something the kit ships.
- *Downstream test import:* overwriting `scripts/gen_release_checklist.py` from
  the kit renames its public function `read_user_needs` →
  `read_stakeholder_needs`. Any downstream test or script that imports
  `gen_release_checklist.read_user_needs` by the old name will break (a real
  adopter was bitten by this). Grep for `read_user_needs` in your tests and
  scripts as part of this recipe.

### `process.md` splits into `process.md` + `process-options.md` [since cdb64dc2]

The opt-in layers (phased delivery, lifecycle tags, the §8/§9 boundary notes, the
multi-repo rung) moved out of `process.md` into a companion
`process-options.md`, keeping `§`-numbering stable. To migrate: drop in **both**
new files; anything your repo added *inside* the old monolith (rare — it's
kit-owned) moves to whichever file now owns that section. Fix references: a link
to `process.md#section-9` may now point into `process-options.md`. Run
`check_docs.py` — it fails on exactly these broken intra-repo links.

### `Attest` verification kind + the binary-asset registry [since 31f43343]

The **`Attest`** `Verification` method (a named human's recorded judgment —
playtest, creative review, physical action — for what can't be mechanized) and an
optional **`assets`** registry (`ASSET-###`) for unavoidably-binary deliverables.
To adopt: overwrite `scripts/trace.py` (it now accepts `Attest` in the vocabulary
and reports the "attested vs mechanized" split) and drop in the assets registry
template. Retag any SR you were faking as `Test`/`Manual` but that really rests on
human judgment to `Verification=Attest`, and record **who/when** in its TC cell.
For binary deliverables (art, music, voice, video): manage them as **git-LFS or
out-of-repo pointers** and record provenance (human/AI — for Steam-style
AI-content disclosure), license, attribution, and the contract/release link as
`ASSET-###` rows — track *about* the asset in text even though the asset itself
can't be diffed. Both are opt-in; a scope with no subjective or binary work
ignores them (process-options.md "Proportionality doctrine" + "Binary assets").

### The skills layer [since 1bafeb11]

Newer kits ship `skills/`. To bring an agent's skills into an already-adopted
repo, re-run `bootstrap.py --agents claude|gemini|codex|both` against it: it
materializes the matched `kit`-scope skills into the agent dir
(`.claude/skills/…` / `.gemini/skills/…` / `.agents/skills/…` for Codex) and
copies the inert hook example, **skipping any skill file that already exists**
(your edits are safe; use `--force` only after a diff pass). The `SKILL.md`
sources are kit-owned — overwrite freely on re-sync; a skill you customized
locally, treat like `check.py` (take the new version, re-apply your delta). To
refresh the per-agent copies from source after a kit skill changes, run
`bootstrap.py --dest . --sync`. Skills are opt-in accelerators, never a gate
(process-options.md "Skills layer").

### The unattended coordinator (`scripts/agent_loop.py` + root `agent-resume.*`) [since 0386838a]

A walk-away entry point (process-options.md "Unattended operation"): a plain
launch drives the claim→build→integrate loop, and the launchers ship **inert**
until their `AGENT_CMD` slot is wired. To adopt: copy the engine (kit-owned,
overwrite freely on later re-syncs) + the three launchers (yours after seeding —
like `run.*`), and merge the `out/run-logs/` line into `.gitignore`. The tracked
`docs/iteration/` logs + `iteration_index.md` appear on first run; preserve them
like `docs/log.md` — they are history. A repo without agent-driven work skips all
of it.

### Conditional scaffold generation (`docs/kit-profile`) [since c0bd5207]

Newer kits *generate* `docs/process.md` + `docs/process-options.md` from
marker-carrying masters per a recorded profile (`docs/kit-profile`: `stack=` +
`omit=nfr,multi-module` axes; omitted sections keep their § heading plus a
one-line stub, so labels never renumber and links never dangle). An older
adoption has no profile record; its first re-sync is a **one-time regeneration**:
delete the two process docs, re-run `bootstrap.py --dest . [--stack …] [--omit …]`,
and commit the two regenerated docs plus the new `docs/kit-profile`. With no
`--omit` the regenerated docs match the old full copies (minus the copy-me
meta-prose the markers now strip); declaring omissions is opt-in and can happen
at any later re-sync.

### Push policy + the agent iteration branch [since 5aae786e]

Newer kits declare who may publish (process-options.md "Agent iteration branch &
sync"): one word — `human` (default: an agent never pushes, even if asked
mid-session; it prepares the branch and requests), `agent-iteration` (only the
scrubbed `llm/<branch>` iteration branch), or `agent`. To adopt: set the push
dial in a reviewed commit (it lives in `docs/process.toml` since the one-policy-home
entry below; it was its own one-word file before). The full iteration-branch
discipline (agent work on `llm/<branch>`, history scrubbed and collated into
categorical commits before landing on the dev branch) is an **opt-in layer** for
agent-driven repos — a repo without agent-driven work keeps the default and pays
nothing. If you adopt the layer, add `"llm/**"` to your CI push triggers (the
newer shipped `check.yml` already carries it) so the floor runs on agent legs too.

### The `Area` column on the SR registry (owner-hat coverage) [since 5e743dda]

Newer kit templates end the SR schema with an optional `Area` field (owner-hat /
domain tag, process.md §1); `trace.py` reports per-Area SR counts when it carries
values. Adding it to an existing registry is **optional, not a migration** — the
field is outside the required schema, so a legacy registry without it stays green
even under `--strict-schema`.

### status/log split (`docs/status.md` → `status.md` + `docs/log.md`) [since 6a74684c]

The blackboard splits: `status.md` is the **working surface** — only what the
agent or human must perform next — and `docs/log.md` is the **append-only
history** it points at (the Sittings table, verdict blocks, approved
decisions, session notes; process.md §5). Migration is **optional and
proportionate — never forced**: an adopted repo may keep its merged file. To
adopt: copy `LOG.template.md` → `docs/log.md`, cut the accreted history sections
over **with their headings preserved verbatim** (downstream greps and the §5
wording rely on them), and leave the `History: docs/log.md` pointer in
status.md's header. Don't rewrite the moved entries — they are the historical
record.

### The secrets floor runs in every repo [since 24a8bab1]

The deterministic secrets floor (private-key headers + GitHub/Slack/AWS/`sk-…`
shapes) runs in **all** repos, not just privacy-checked ones (process-options.md
"Secrets floor (every repo)"). Overwriting the hooks + `check_privacy.py` on
re-sync therefore starts scanning a privacy-off repo that previously had none:
the pre-commit hook blocks a staged commit carrying a credential shape,
`check.py` flags a tracked one at every gate, and the pre-push hook scans the
outgoing range. **That is the point** — but if the repo legitimately holds
secret-shaped content (test fixtures, sample keys), mark those lines with the
inline `privacy-ok` marker, and only as a last resort disable the floor repo-wide
(`secrets_scan = false` in `docs/process.toml` today; a reviewed, recorded
decision). No new scaffolded file is required; the default is on, and a repo
migrating from the one-word file's *absent = on* convention lands on the same
value.

### Privacy-check toggle — replaces the old `docs/commit-identity` glob [since 914f9b10]

Newer kits split *identity* from *privacy* (process-options.md "Commit identity &
privacy"): which account authors is the user's own git config (no longer pinned
by a repo file), and a boolean dial runs the privacy gate — the commit author
email and committed content/messages are scanned for PII, with the exempt-email
allowlist (`EXEMPT_EMAILS`, default `*noreply*`) in `check_privacy.py`. To adopt:
overwrite the hooks (`pre-commit`, the new `commit-msg`, `pre-push`) +
`check_privacy.py` + `setup.*` from the kit, delete `docs/commit-identity`, and
set the privacy dial (`true` if you had a non-`inherit` glob, else `false`; the
dial lives in `docs/process.toml` since the one-policy-home entry below). Note
that the pre-commit author check is now a Python `--author` step, so a
Python-less machine no longer enforces identity — deliberate, that pin moved to
git config. The guard covers **future commits in clones that ran setup** only —
history already committed with a private identity needs a git history rewrite,
out of the kit's scope; decide that deliberately before publishing.

### The TC `Evidence` column [since 328f141e]

The test-case registry gains an **`Evidence`** field (between `Automated` and
`Status`) naming the concrete test — a pytest node, a script path, or a
procedure-doc link (inspection-only text, never mechanically resolved). Optional
in general, but from DevStg-Impl `--strict-schema` **requires it non-empty on
`Automated=Yes` rows** — a claimed-automated test with no cited location is a soft
false-green; a legacy registry without the column reads as empty and is flagged
the same way. Migration: add the field, then move any test pointers you had
squeezed into `Parameters` (the old `node=…` workaround) into `Evidence`,
restoring `Parameters` to dimensional inputs only. Below DevStg-Impl a legacy file keeps
passing untouched.

### The component / workstream schema bundle [since 73313e69]

Four coupled, **never breaking** registry changes land together (the bundle spans
`73313e69`…`7f8cdc56`):

**(a)** the work-items `Track` column is renamed **`Workstream`** (a mutable
grouping category — "track" now means only the parallel-execution lane); the
legacy header is still read, so migration is renaming one header cell whenever
convenient. **(b)** `Predecessors` gains an edge kind: a bare id is a **hard**
(blocking) edge, a `~`-prefixed id (`~WI-013`) a **soft** advisory-ordering edge —
audit your DAG and demote narrative "reads-well-after" edges to `~`. **(c)** A new
optional **`components`** registry (`CMP-###`, process-options.md "Component
layer") is scaffolded, and the LLR/IF/ASSET/PART templates gain an optional
`Component` tag column; existing files without it stay valid (header-driven) —
adopt by adding it where you name components. **(d)** The multi-repo registry is
renamed **`repos.csv` / `REPO-###`** (formerly `modules.csv`/`MOD-###`); the
legacy file + ids are still read, and both may coexist mid-migration.

### The OKF knowledge bundle [since 27ebc29d]

Newer kits export the spine registries as a generated `docs/okf/` bundle, **on by
default** with a pre-commit + DevStg-Impl freshness gate. After a re-sync, either run
`python scripts/gen_okf.py` once and commit the bundle (it stays fresh via the
hook from then on), or opt out with `okf_export = false` under `[checks]` in
`docs/process.toml` — a repo with placeholder-only registries needs neither
(vacuous). **Re-sync `check.py` together with the hook:** the hook's step 1b runs
`check.py --run-step okf`, so an older `check.py` with no `okf` step fails every
commit with `check: no step named 'okf'`. The okf step runs **before** the
dashboard step on purpose: the dashboard consumes the bundle (its Knowledge tab),
so the regen order is arch-map → okf → trajectory.

### `docs/trajectory.html` → root `PROJECT_STATE.html` [since 3e56f7ce]

The trajectory dashboard evolved into the unified project-state artifact at the
repo **root** (adds the How-SW module-map view, the optional CMP table, and a
git-derived as-of stamp that `--check` ignores). Migration: after the re-sync,
delete your committed `docs/trajectory.html`, run
`python scripts/gen_trajectory.py`, and commit the new root file — the
`trajectory-map` gate/hook step name is unchanged and now checks the new path
automatically.

### Architecture-connectivity coverage (the `IF-###` tier) [since 05b1b73b]

`trace.py` now reads the `IF-###` interface tier (id/SR-Refs integrity, closing
the SR-002-era gap), the interfaces template gains a `Notes` column (legacy rows
read it empty), and `check_trajectory.py` runs a warn-first **connectivity
coverage** over the arch-map inventory. It is **opt-out, default-on**, so after a
re-sync a **multi-module** repo with no declared seams starts warning
"connectivity undeclared" at the hook and DevStg-Impl. That never fails a gate — the warns
only nudge. To act on them, declare `IF-###` rows (process.md §8; use a
`source`/`sink` first-word `Notes` marker for a deliberate pure source/sink) and
regenerate the arch-map + `PROJECT_STATE.html`; to silence the whole layer, set
`interfaces_check = false` under `[checks]` in `docs/process.toml`. A
single-module repo is vacuous and needs nothing.

### Cross-agent skill sync (the `skills-sync` harness step) [since 2b0c013f]

The hook gains a `check.py --run-step skills-sync` step, so **re-sync `check.py`
together with the hook** — an older `check.py` with no `skills-sync` step fails
every commit with `check: no step named 'skills-sync'`. The step is vacuous
unless the repo hosts the neutral `skills/` source and per-agent skill dirs; if
you keep per-agent copies (`.claude`/`.gemini`/`.agents` `skills/`), refresh them
from source with `bootstrap.py --dest . --sync` and commit — a drifted copy is a
gate finding.

### Run launchers become a capability menu (`scripts/run_menu.py` + `[run]`) [since 3ca5e42b]

Newer kits retire the hard-wired, duplicated `RUN_CMD` in `run.cmd`/`run.sh`: the
launchers are thin delegates to `scripts/run_menu.py`, which reads a **`[run]`
section** in `docs/stack.ini` (one `<name> = <command>` line per capability +
optional `<name>.desc`) and presents a menu / launches by name / `--list`s for an
agent. **Never forced — your edited launchers keep working:** a re-sync never
clobbers a `run.cmd`/`run.sh` you filled with a `RUN_CMD` (bootstrap skips
existing files; only *new* scaffolds get the delegates). To adopt: copy
`scripts/run_menu.py` from the kit, overwrite the three `run.*` launchers with
the delegate versions, and move your old `RUN_CMD` value into a `[run]` line
(e.g. `serve = <your old command>`). A pure library still just deletes them.

### The derived gate (`docs/gate` becomes generated) [since 03b27c44]

The re-sync ships the deriver and a `check.py --run-step derived-gate` step
(so re-sync `check.py` + the hook together). `docs/gate` is now **generated** from
the artifact states — it had to be regenerated once to migrate a legacy hand-set
value to the derived form (SUPERSEDED — see “`docs/gate` RETIRES” below: the file is DELETED at re-sync, not regenerated) (until you did, the
`derived-gate --check` step accepts the old one-line value **value-only**, so an
un-migrated repo is never broken). After migrating you stop bumping the line — you
approve artifacts (`Status` `Draft`→`Planned`, or an SN section move) in a reviewed
commit and regenerate (process-options.md "Derived gate model").

**Reconcile states against your approval history before trusting the migrated
value.** The derived gate believes your recorded `Status` values and SN sections —
but a legacy repo's registries usually contain artifacts added *after* the commit
that last set `docs/gate`, states no reviewer ever approved. Find that commit
(`git log --oneline -- docs/gate`), diff the requirement surfaces since
(`git diff <sha>..HEAD -- docs/requirements docs/test`), and stage everything
added or materially changed since per the new model — new stakeholder needs into a
`## Draft needs (unapproved)` section, not-yet-re-reviewed SRs to `Status=Draft` —
so `spine_rules.py` reproduces the gate your history actually attests instead of
laundering post-attestation additions into it. If the derived value still
disagrees with your old hand-set line after that, **the disagreement is the
finding**: approve (or demote) deliberately before relying on the derived gate.

### The phase model, and the retired grouping column [since 6daee92f]

The delivery `Phase` is now a field on the LLR and TC registries too (it was
SR-only), and the work-item registry **drops** its old per-WI grouping column (the
one the dashboard used to bin the roadmap by — it now tiers
`phase ⊃ workstream ⊃ work-item`). Both changes are **vacuous-until-armed**, so a
re-sync is diffable and never breaks: a registry with no phased row keeps
`trace.py`'s approved-Phase schema rule dormant (blank = in scope for every
phase), and any leftover grouping column is simply ignored (read by name, no
vocabulary rule).

### `--require-verified` widened to method-blind [since a686bcc8]

The DevStg-Impl traceability floor `trace.py --require-verified` now demands
`Status=Verified` for **every** approved, in-phase SR regardless of its
`Verification` method (was `Verification=Test` only), matching
`spine_rules.sr_gate` — which already blocked DevStg-Impl for any unverified decomposed SR.
**Downstream impact:** a repo passing `--require-verified` today with a non-Test SR
(Demonstration / Manual / Analysis / Inspection / Attest / Critique) still below
`Verified` will now fail — it was never actually at the derived gate, only
reporting so. To re-sync: set those SRs to `Verified` once acceptance is met
(attach the TC evidence / recorded attestation), or mark them `Draft` if not yet
approved. The verification-basis report is now three-way (mechanized /
demonstrated-observed / attested); no registry schema change.

### Integrator verdict-gate unanimity + reviewer-dial redefinition [since 15015bd9]

The integrator no longer clears on a *count* of approving phases: **every
scheduled verdict phase's latest verdict at the reviewed head must be APPROVE**
(REVIEW-A, REVIEW-B, and CRITIQUE on a render-surface train). The reviewer dial
(`review_rounds`) now counts **reviewer** phases scheduled (0/1/2); CRITIQUE is
orthogonal — required on every render-surface train regardless of dial. A
same-head CHANGES-REQUESTED→APPROVE flip escalates NEEDS-HUMAN rather than
silently winning; a never-filed required phase pages instead of stalling.
**Downstream impact** *(historical — the v4 dispatcher retired at the Phase 5
restructure below; `integrate.py`'s serial verdict gate keeps the same
every-scheduled-phase-APPROVE rule)*: a train that previously integrated on an
extra approval covering a missing phase will now block — ensure each scheduled
phase actually files its verdict. No registry schema change.

### Status-map freshness gate made machine-pure [since 1282f52c]

*(Superseded by the open-items registry entry below, which retires
`docs/open-items.md` entirely — if you are syncing past that commit, do that
migration instead of this one.)* The `docs/open-items.md` PENDING block is split
into a committed-tree-pure gated region (blocked WI rows + the run-state ask) and
a **machine-local advisory** region (the `refs/llm/*`-derived source conflicts,
reservations, quarantines and stranded-train notes that don't transport with
clone/push), separated by a labeled boundary; only the pure region is
byte-compared by `--status --check`. **Downstream impact:** an adopter who seeded
`docs/open-items.md` from the old template gets one STALE nudge on the next
`status-map` gate — run `gen_trajectory.py --status` to regenerate the labeled
block (your hand-authored `## OI-N` briefs above the markers stay byte-untouched).
Overwrite the kit-owned open-items template on re-sync.

### The terminal `retired` work-item status [since baed9159]

*(Superseded by the six-state entry below, which respells this `cancelled` and
gives it its own directory; an adopter re-syncing past both applies them in
order.)* The work-item lifecycle gains a sixth `Status`, **`retired`** — a
terminal WON'T-BUILD row that stays in the registry forever with its reason in the
`Deliverable` column (never a `done` overload). Never breaking, vacuous until
used: no schema/header change, and a registry with no retired rows behaves exactly
as before. After re-sync, `check_trajectory.py` accepts `retired` (the
unknown-status lint no longer fires) and validates it as terminal — **R-A**
requires a non-empty `Deliverable` (the reason) and **R-F** requires an **empty**
`SpecRef`; the scheduler never schedules it or counts it as open;
`gen_trajectory.py` renders it in its own dashboard bucket (a separate count,
never folded into `done`). One behavior to know: **a retired predecessor does NOT
satisfy a successor's hard dependency** the way `done` does — a live WI hard-blocked
on a retired one stays `waiting` and is surfaced (a `dead-dep` finding; warn plain,
ERROR under `--strict`), so re-home that edge or retire the successor too.

### Python floor 3.8 → 3.11 [since 8cd569ae]

The kit's stdlib-only scripts declare a **Python 3.11+** floor (was 3.8). Why 3.11
and not 3.9/3.10: those are EOL or nearly so (3.10's security EOL is Oct 2026),
while 3.11 is supported to Oct 2027 and enables the queued `trace.py` refactor —
`dataclass` `slots=True`, finer "did-you-mean" tracebacks, and the interpreter
speedup. The `pytest-cov` Python-gated split dissolves with it: the old
`5.x`-on-3.8 / `7.x`-on-3.9+ marker in `requirements-dev.txt` collapses to a single
`pytest-cov~=7.0`, and `conftest.py` keeps only the 7.x coverage-wiring path.
**Downstream impact:** on a re-sync onto a repo whose contributors or CI still run
3.8–3.10, provision 3.11+ first, then overwrite `requirements-dev.txt`, bump the
`check.yml` / `test.yml` matrix cells from 3.8 to 3.11 (the macOS-arm64 3.8
exclusion was a runner-availability workaround — 3.11 has arm64 builds, so drop it
or keep it as a deliberate coverage call), and update the `dev-setup.*` "install
Python 3.x+" hints. The scripts stay de-facto runnable on 3.9 for now, so the bump
is a promise you enforce in CI immediately, not a same-day code break.

### The owner decision surface becomes a registry + a generated view [since 41b228a5]

`docs/open-items.md` is **retired**. Decision briefs are now ROWS in
`docs/requirements/open-items.toml`, and `scripts/gen_open_items.py` renders them —
together with every `Draft`/`Modified` spine row's per-cell before/after — into
`docs/open-items.html`, the surface the owner reads. The driver was a real sitting:
the old pending block was a POINTER ("run `trace.py --approve modified`"), and the
depth that makes a re-attest readable is a word-level diff, which markdown cannot
mark.

**Downstream impact — a one-time migration, and it is manual by design because
only you can classify your briefs:**

1. copy the open-items registry template to `docs/requirements/open-items.toml`;
2. move each **pending** `## OI-N` section of your `docs/open-items.md` into a row
   (the section's fields map 1:1 onto the columns: one-line, decision, blast
   radius, options, recommendation). **Do not backfill ruled items** — their
   record is the log's Decisions, and OI ids have historically been reused after a
   section was deleted, so a backfill can collide;
3. delete `docs/open-items.md`;
4. run `python scripts/gen_open_items.py` and commit `docs/open-items.html`.

The `open-items` harness step gates its freshness (machine-local advisory region
masked, like the block it replaces). If you skip the migration entirely, the step
is **vacuous** — no registry and no view means nothing to render — so an adopter
who never used the surface pays nothing.

### The `Modified` re-attest marker + the basis-line format [since 4cc61fa3]

Spine `Status` gains a third recognized value, **`Modified`** — a
post-attestation amendment owing a re-attest (canonical semantics: process.md
§7): the derived gate reads DevStg-Tests for its phase until the sitting flips it back
(`Modified`→`Verified`, or →`Planned` when the amendment invalidated the
evidence), the pending-owner-actions projection carries one line per
Draft/Modified SR, a warn-first `--staged` check flags an amendment without the
flip, and `trace.py --approve modified` emits a per-cell before/after brief against
the git-derived attested baseline. Never breaking for a registry that never writes
the value — with one **flagged migration**: the `docs/gate` `# basis:` line now
carries `modified=N` beside `drafts=N`, so the first `check.py`/pre-commit run
after re-sync reds the `derived-gate` freshness step once. The fix was to
regenerate and commit `docs/gate` (SUPERSEDED — see “`docs/gate` RETIRES” below: the file is DELETED at re-sync, not regenerated).

### The LLR `Rationale` column [since c1bcc389]

The LLR registry gains an optional **`Rationale`** field after `Detail`.
Non-breaking and header-driven: a registry without it reads as blank and stays
valid, so migration is adding one field whenever convenient. *Why it exists:*
`Detail` was the LLR's only prose cell, so the *what*, the *why*, the ruled-out
alternatives and the authoring history were structurally forced into one field —
and a cell asked to hold four things holds none of them legibly. `Rationale` is a
requirement attribute at **every** level (ISO/IEC/IEEE 29148); the SR had one and
the LLR did not, and that asymmetry was the bug. It stays **optional** on purpose:
a short mechanical decomposition row's why *is* its parent SR's, and requiring one
everywhere would manufacture exactly the restatement the process forbids. Fill it
where the decomposition was itself a decision. It is normative text, so the
stand-alone rule applies — no work-item ids, no process-doc citations (`trace.py`
gates it under `--strict`).

### `trace.py` splits into two files [since f18672e5]

`scripts/trace_text.py` joins `scripts/trace.py`, and **a re-sync must copy both**
— `trace.py` imports its spine-row text layer from the sibling, so a repo that
picks up one and not the other gets an `ImportError` on its first check rather
than a quiet degradation. `bootstrap.py` copies them together; a hand-managed
re-sync must too. No behaviour changes: the split is pure decomposition, and the
kit's three golden report files stay byte-identical across it. *Why:* the four
text predicates (`provenance_findings`, `form_findings`, `paraphrase_advisories`,
`ac_advisories`) and the row primitives they share are one concern — *is this row
readable and decidable on its own?* — and pure (rows in, findings out), so they
separate cleanly from the join that owns I/O and reporting.

### Parallel dispatch (v4) is deleted; the integration seam replaces it [since 31ad569d]

The v4 dispatcher/integrator — durable Git reservations, `--jobs`/`AGENT_JOBS`,
worktree pools, `docs/run-state`, train branches — is **deleted**: its lifetime
record (19 reservations → 8 integrations → 0 gate-verified, 11 hand-rescues) did
not justify its 4,042 lines. What replaces it is composition (process-options.md
"Unattended operation" / "Parallel work — the integration seam"): claims are
`integrate.py claim` (queued spec → `docs/work/active/<branch>/`, branch cut from
the claim commit), merging is `integrate.py integrate` (the serial fail-closed
queue — full bar on the composed tree, verdict gate), and a plain `agent-resume`
launch **drives** the loop: frontier → claim → worker session → merge, the
frontier re-derived every cycle so mid-run-filed WIs are picked up in the same
run.

**The upgrade recipe:** re-sync the kit, convert the WI registry CSV to the spec
folder (`wi_convert.py --verify` → `--to-specs` → delete the CSV — and DELETE
it, not keep it beside the folder: the dual-read grace window is over, the
folder wins when it holds real specs, and a repo carrying BOTH homes is an
integrity ERROR on the current kit, not a fallback), drain or
hand-finish any live train worktrees/branches from the old scheme, seed
`docs/stack.ini [generated]`, then delete local reliance on the retired surfaces —
`AGENT_JOBS`, `docs/run-state`, `docs/rework-wi`, `--track`/`docs/tracks/*`,
`docs/next-wi`/`docs/run-phase`, `refs/llm/*`, `docs/parallel-ready`. The WI DAG +
`Priority` are the whole ordering contract; no former content translates to
scheduling state.

### An LLR grounding on a superseded SR is an integrity ERROR [since 871625ec]

*(Superseded by the SR-tier `SupersededBy` retirement below — the validator this
entry describes no longer ships.)*

If your SR registry uses the optional `SupersededBy` field, an LLR whose `SR-Refs`
cites a superseded SR reds `trace.py` at every gate after this re-sync (`--strict`
and `--strict-integrity`) — re-ground each such LLR on the successor SR, or delete
it, before re-syncing `trace.py`. TC citations of superseded SRs stay legal (they
are the retained evidence record). A registry without the field is unaffected.

### The six-state work-item model; `docs/work/archive/` splits and `disposition` is deleted [since 88db58af]

*A flagged migration — the one kit change so far that MOVES files in your
registry.* The status vocabulary becomes
`draft | queued | active | deferred | cancelled | complete`, and status stays what
it always was, the directory — only now the directory is the **whole** statement.
`archive/` held both terminal states, so it needed a `disposition = "retired"`
frontmatter key plus a validator to keep folder and attribute honest; splitting it
into `complete/` and `cancelled/` deletes the key, the validator and both of its
raise paths, because the inconsistent state it checked for is no longer
representable. Two words change with it: `retired` becomes `cancelled` (it could
be read as *finished and put out to pasture*; `cancelled` cannot), and `draft/` is
new — thinking-in-progress, which previously had to sit in `deferred/` and so read
as *a decision* rather than *the absence of one*.

Migrate in one commit:

1. `git mv` each `docs/work/archive/WI-*.md` carrying `disposition = "retired"` to
   `docs/work/cancelled/`, and every other `docs/work/archive/WI-*.md` to
   `docs/work/complete/`;
2. delete the `disposition = "retired"` line from the moved cancelled specs — the
   folder is now the whole statement;
3. `mkdir docs/work/draft` (add a `.gitkeep`; a fresh scaffold ships it), and
   remove the emptied `docs/work/archive/`;
4. rerun `check_trajectory.py --strict`: the loaders REFUSE an undeclared status
   directory, so a spec left behind in `archive/` is a loud, named error, never a
   silent skip.

Use `git mv` rather than delete+add: the backlog-staleness clock reads
`git log --follow --diff-filter=AM`, and it needs BOTH flags — driven on this
kit's own migration, `--follow` alone and `--diff-filter=AM` alone each answer the
rename commit (today), while the pair answers the row's true pre-migration date. A
rewritten history re-dates every row.

*Why `draft/` had to be a DECLARED directory rather than a scratch folder:*
because there is nowhere else safe to put a draft, and the two wrong places fail
differently. Both were driven on a fresh scaffold with the same spec. **An
undeclared directory UNDER `docs/work/`** (say `docs/work/thinking/`): the readers
walk `<status>/WI-*.md` and skip anything under a directory they do not know, so
the spec never enters the registry at all — the duplicate-id guard and the
dashboard go blind, `schedule ready` prints nothing and `gen_trajectory` renders
no document. The id mint alone survives, because it reads FILENAMES through an
unfiltered walk, so the id is held by accident rather than by design; and
`check_trajectory --strict` exits 1 naming the directory, so at least the state is
LOUD. **A folder outside `docs/work/`** (say `docs/drafts/`) is worse in the way
that matters: the mint does not see it either — so the next mint really would
reissue the held id — and **nothing reds**; `check_trajectory --strict` reads
`clean (no work items …)` and exits 0.

### The dispatcher split: `drive.py` → `dispatch.py` + `lane.py` [since 81cac0e1]

*(Superseded in part by "One work item per lane: the spine batch retires"
below: spine rows no longer admit together as one batch.)*
`scripts/drive.py` is renamed `scripts/dispatch.py` with `scripts/lane.py`
extracted (one lane's mechanics: worktree, worker subprocess, the refresh). On
re-sync, copy both new scripts and **delete your old `scripts/drive.py`** — a
stale copy would shadow nothing (`agent_loop` imports `dispatch`) but would drift
silently. The dispatcher now admits by the session-hold table: spine-class WIs
wait for the lanes to drain and then admit **together as one batch**, and a
pending approval drains the lanes and exits 0 naming the cards in
`open-items.html` instead of refusing nonzero. The worker-lane count is a new
declared dial — `lanes` in `docs/stack.ini [agent-loop]` (CLI `--lanes` >
`AGENT_LANES` > stack.ini > default). **An absent key means 1**: your repo stays
exactly as serial as it was until you add the line (fresh scaffolds seed
`lanes = 2`); no re-sync ever changes your lane count, because `docs/stack.ini` is
yours.

### `Phase` is numeric-only once armed [since e0623526]

Once any row is phased, a *approved* SR/LLR/TC `Phase` must be a **full-cell bare
integer** (`1`, `2`, …) — a prefixed label (`v2`, `P1`) is now a `--strict-schema`
finding, because the `--phase`/`--approve` filters and the phase-drop detector match
the cell literally and a prefixed cell disarms them silently. A `vN` label still
digit-parses in those filters and the derived current phase (grandfathering), so a
`vN` registry **arms the rule and now fails it**: strip prefixes (`v2` → `2`)
across approved rows when you take this kit version — a mechanical, diffable edit
(`Phase` is a *traced* cell, so no re-attest window opens). Once you phase any row,
phase every *approved* SR/LLR/TC — blank stays legal on `Draft` rows only — and the
foundation (minimum) phase stays in scope under `--phase`.
`derive_stage.py --next-phase` prints the number a newly confirmed phase takes.

### One policy home (`docs/process.toml`) [since c560f928]

The ~10 one-word policy files under `docs/` — the gate-authority word, the push
policy, the reviewer count, the privacy toggle, the secrets floor, the
privacy-review posture, guardrails, the blackout window — collapse into a single
hand-edited, machine-read TOML. The old idiom was never a ruling: it accreted
around the git hooks' pure-sh parse (a Python-less box must still fail closed on a
declared privacy policy), and a `head -n 1` read is the only thing that format
buys. The hooks now do a **keyed** match instead, so the file's shape is
load-bearing: one `key = value` per line under a bare `[section]` header, no dotted
keys, no inline tables, no multi-line strings — checked, not merely conventional.

To adopt: re-sync the three hooks + the scripts, take `process.toml.template` →
`docs/process.toml`, then, **from your kept kit checkout** (not your own repo —
`bootstrap.py` is kit-side and is never scaffolded into an adopting repo, unlike
every other `scripts/…` command in this pack), run
**`python project-trajectory/scripts/bootstrap.py --migrate-config --dest .`**.
It folds every legacy
file it finds into the matching key, **deletes that file**, and is idempotent — and
a full `bootstrap.py --dest .` scaffold pass (also run from the kit checkout)
runs it for you. Two dials change
*type*, not meaning: the reviewer count becomes an integer (`review_rounds = 1`)
and the toggles become booleans (`privacy_check = false`, `secrets_scan = true` —
the legacy `off` word reads as `false`). **Running with both homes live is REFUSED,
not resolved by precedence**, so land the conversion in one commit rather than
half-way.

What deliberately stays a file, each for its own reason: `docs/stack.ini`
(adopter-owned product toolchain, never under a kit-owned template), the
presence-as-semantics markers `docs/work/pause` and `docs/agents-enabled` (a key
cannot express deletion-as-an-act), and the generated cache `docs/gate`.

### `docs/id-watermark` becomes REQUIRED [since e36f5661]

A new one-line-per-space file records the highest id ever allocated in each space,
so that a deleted row's number is never handed out again — the live tree cannot
answer that, because `max(live) + 1` re-issues whatever was removed. `trace.py`'s
always-on integrity pass now refuses an **absent** mark rather than reading it as
"no id is taken", so a re-sync that copies the file but not your history goes red
on the first commit, naming every live id above the scaffold's marks.

**Do this once, immediately after the re-sync:**

```
python scripts/trace.py --bump-ids     # records your existing ids
git add docs/id-watermark && git commit -m "record the id watermark"
```

That is the whole migration: the marks rise to your live maxima and the check goes
quiet. Two cautions. **Never `--force` this file** — `bootstrap.py` exempts it
deliberately, because every other scaffold target is a template to fill or is
regenerable from the tree, while this one is the only record of ids that have been
*deleted*, and overwriting it frees them for silent re-use. And **commit it before
the second commit**: until the file is in git the "a mark only ever rises" rule has
no baseline and reports itself as skipped (it says so out loud rather than passing
quietly). Thereafter a new hand-authored id — the spine tiers have no minter — is a
finding until you re-run `--bump-ids`, which is the intended rhythm: allocate, then
record.

### The spine gains a sibling: `scripts/spine_carrier.py` [since 82d5b818]

The same rule as `trace_text.py` above, and a re-sync must copy it: `trace.py`,
`check_trajectory.py`, `check_docs.py`, `trunk_step.py` and (since the batch-2
entry below) `agent_route.py` import it, so a repo that picks up one and not the
other gets an `ImportError` on its first check. `scripts/migrate_carrier.py` ships
beside it. `bootstrap.py` copies all of them together; a hand-managed re-sync must
too.

*Why a shared module at all,* given the kit's own rule that each script stays an
independently-copyable drop-in: this one holds a **vocabulary** (the carrier key →
column-name map), not plumbing, and a divergence between copies of a vocabulary
does not fail loudly — the copy that has not learned a column returns a row with
that cell **missing**, which every consumer reads as "the cell is empty". Owner
ruling: "independently copyable" means **copyable with its declared siblings**,
which is what the kit already practised (`trace.py` + `trace_text.py`,
`gen_trajectory.py` + six `traj_*` modules) and had not written down.

### The spine's four registries become ONE TOML CARRIER [since bb69a622]

The biggest change the kit has shipped to an existing adoption, and it has a
converter (`scripts/migrate_carrier.py`, which arrived at `a9b6ced3`):
`stakeholder-needs.md` (prose tables) and the SR/LLR/TC CSVs become
`stakeholder-needs.toml` · `system-requirements.toml` ·
`low-level-requirements.toml` · `test-cases.toml`, id-keyed with the prefix
retained and the key bare — `[requirement.SR-137]` under the tier tables `need` ·
`requirement` · `design` · `test`.

**Run it, check it, then stage BOTH sides in the SAME commit:**

```
python scripts/migrate_carrier.py --root . --check   # converts in memory, writes nothing
python scripts/migrate_carrier.py --root .           # writes each .toml beside its source

# STAGE THE NEW FILES FIRST. They are untracked until you do, and the `git rm`
# below stages four deletions: commit without this line and you have deleted
# your registries. (If your scaffold left the shipped `-000` templates staged
# at these paths, this is also what replaces them with your converted rows.)
git add docs/requirements/stakeholder-needs.toml \
        docs/requirements/system-requirements.toml \
        docs/requirements/low-level-requirements.toml \
        docs/test/test-cases.toml

git rm docs/requirements/stakeholder-needs.md \
       docs/requirements/system-requirements.csv \
       docs/requirements/low-level-requirements.csv \
       docs/test/test-cases.csv

git status --short          # expect four A/M and four D — nothing else
```

`--check` converts and re-reads what it emitted, cell for cell, and exits 1 naming
the registry, row id and field for anything that did not survive; the write path
refuses a lossy conversion too. **Both homes at once is REFUSED, not resolved by
precedence** — the readers raise rather than pick — so the delete belongs in the
conversion commit, not a follow-up.

*What you gain, and it is not tidiness.* Three integrity rules stop being code and
become properties of the parse: a **duplicate id** is a decode error (the id is the
table key, and TOML forbids declaring one twice); a **ref list** is a typed array,
retiring the split-on-whitespace rule that read `SN-001 and SN-002` as citing an
orphan called `and`; an **empty cell** is an *absent key*, so "unset" and "set to
empty" stop being the same value. On the need tier, draft-ness becomes a field
(`kind = "draft"`) instead of "appears under a heading containing the word draft" —
a rule a passing prose mention of an id could trip, silently un-approving a need.

*Three things to know before you run it.*

1. **The template's `-000` row is now your schema.** TOML has no header line, so
   the shipped example row is the only place the column vocabulary is written
   down. Keep it until you have real rows to read the key names off.
2. **Prose around the tables is not a row, and the converter does not carry it.**
   If your `stakeholder-needs.md` holds guidance, a vision link, or a non-goals
   section, move it into `#` comments yourself — comments survive every tool that
   edits these files, because the one writer that does (`intake`'s `Modified` →
   `Verified` flip) rewrites a single line rather than re-serializing.
3. **Your own scripts may read these paths.** Anything of yours that opens
   `system-requirements.csv` by name gets a `FileNotFoundError` (loud, fine) — but
   anything that CSV-parses the new file gets zero rows, silently. Read through
   `spine_carrier.load(path, id_col)`, which resolves whichever carrier is live and
   hands rows back under today's column names.

The legacy carriers stay readable for now: every kit reader resolves TOML first and
falls back, so a repo that has not migrated keeps working. That fallback is
**deliberate dead weight with an expiry** and will be dropped once no supported
baseline predates the migration — `migrate_carrier.py` does NOT share that
expiry: it is the standing conversion path a repo re-syncing onto a newer kit
still needs, so it stays live after the fallback goes.

### Carrier batch 2: `open-items` and `agents` move too [since 955cddec]

`migrate_carrier.py` converts `docs/requirements/open-items.csv` and
`docs/agents.csv` alongside the spine, so there is nothing extra to run — but there
are two things to delete and one to check:

```
git rm docs/requirements/open-items.csv docs/agents.csv
python scripts/agent_route.py --list      # the pool must still resolve
python scripts/gen_open_items.py          # regenerate the owner surface
```

- **Comments survive, and one of them is executable.** TOML's comment is the same
  `#` line the CSV convention used, so the converter carries every one across
  byte-for-byte and *in place*. That matters most for the
  `# tag-rank: ga>preview>beta>exp` line in `agents.csv`, which
  `agent_route.load_tag_rank` **parses** — dropped, it would silently reset the
  maturity vocabulary that resolves a version-less enable-list token.
- **A model id containing a `.` must be QUOTED** — `[agent."OPENAI-GPT-5.2"]`.
  Written bare it is still valid TOML, declaring a table called `5` under a row
  called `OPENAI-GPT-`, so the file parses and the model row is simply gone. The
  converter quotes what needs it; a HAND edit is where this bites, and
  `spine_carrier` refuses such a row at load rather than reading it.
- **Your `docs/open-items.html` must be regenerated**, and any prose linking the
  old paths retargeted — `check_docs` reports those as broken links.

`interfaces.csv` and `components.csv` are deliberately NOT in this batch: they move
with the schema rulings that change what their rows *are*, so converting them first
would mean converting them twice.

### The six check-enablement toggles fold into `[checks]` [since 6562239f]

`docs/trajectory-check`, `docs/interfaces-check`, `docs/components-check`,
`docs/subagent-gate`, `docs/live-status` and `docs/okf-export` become the
`[checks]` section of `docs/process.toml`. `bootstrap.py --migrate-config` converts
and deletes each one, and every checker keeps reading its old file for the same
migration window — so an un-converted adoption is not broken, only un-migrated. The
independently copyable checkers each pay for it with their own small local TOML
reader, which is the cost the ruling weighed and accepted.

### `scripts/check_dupes.py` is REMOVED from the kit [since 704ffd0d]

The duplicate-code lint and the fingerprinted census file it read
(`docs/dupes-allow`) were torn down by owner ruling: over its life it caught
duplication once, at the one-time triage, and never again; it is structurally blind
to a *diverged* copy, which is the case that actually hurts (an edited copy is no
longer an identical token block, so the tool goes quiet exactly when the
duplication becomes dangerous); and 93% of its census lines were registering
deliberate, accepted idioms rather than restraining anything.

**A re-sync will delete the script**, because the re-sync overwrites kit-owned
files and `check_dupes.py` is no longer among them. **Your census file is YOURS** —
it lives under `docs/`, was never kit-owned, and the re-sync will not touch it.
Keeping the check is a legitimate choice: nothing about the ruling says the tool
cannot pay for itself in a repo with different duplication pressure. If you keep
it, pin the last shipped copy in your own tree
(`git show <recorded-kit-commit>:project-trajectory/scripts/check_dupes.py`) and
keep your `[step:dupes]` section pointing at it. If you drop it, delete three
things together or the harness reds: the `[step:dupes]` section in
`docs/stack.ini`, its `docs/dupes-allow = dupes` row in that file's `[generated]`
section, and any spine chain you traced the check with — under the kit's
supersession rule those rows are **deleted**, not marked, with the act recorded in
your log (the ids stay spent).

**What the kit offers instead**, and it is deliberately narrower: duplicated
*policy* — two modules each deciding what "Draft" means, or which methods are
exempt — needs a behavioural test that imports both and asserts they agree by
VALUE. Duplicated *plumbing* is accepted without a bound.

### Carrier batch 3 — `interfaces.csv` + `components.csv` to TOML; the IF tier changes SHAPE [since 2eb1c0c8]

The last two registries join the TOML carrier (`[interface.IF-###]` and
`[component.CMP-###]` tables), held back deliberately until the rulings that
change what their rows *are* landed, so each converts once. Same command
family as the earlier batches (`python scripts/migrate_carrier.py --check`,
then without `--check`, then `git rm` the CSV — a repo carrying BOTH carriers
is a hard refusal). **The IF tier also changes shape — read before running:**

- **`Status` RETIRES.** It was never one of the fields process.md §8 declared,
  nothing validated it, and it overlapped `Stability` — `Stable` appeared in
  both columns of one row meaning different things. `Stability`
  (`Experimental` · `Stable` · `Deprecated`) is now the row's one maturity
  field. Map your values onto it before converting; a surviving
  `status = ...` key is a column nothing reads.
- **`Signal` is NEW and required**: `discrete` (a finite enumerable alphabet)
  or `variable` (unbounded content). If both cross, the row is `variable`.
- **`Rationale` is NEW and optional** — the home for the *why* that used to
  have nowhere in the row to go except `Contract`.
- **A warn-first schema tier arrives with them** (`trace.py`): required
  fields, those closed vocabularies, `CMP.State`, four negative rules on
  `Contract` (no work-item id, no decision citation, no rationale connective,
  a 500-character ceiling), and an advisory classifying every endpoint that
  is not an arch-map module. All ADVISORY — none of it changes an exit code
  at any gate — so an unmigrated repo goes noisy, never red.

### The `G*` gate tags retire for the eight-rung stage ladder [since 08c985cb]

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: no reader translates a
retired tag now, so "Nothing breaks on day one" and steps 3 and 4 no longer
hold. `check.py` refuses a tag as a stage value, a `docs/stack.ini` `gates =`
list is refused until the migrator rewrites it, and a work item's tag is refused
by name.)*

**The biggest vocabulary change the kit has shipped, and it reaches your own
files.** `G0`/`G1`/`G2`/`G3`/`G-Release`/`G-Final` are gone as tags. In their
place:

- **Eight stage rungs** — `DevStg-Needs` · `Boundary` · `Reqs` · `Arch` ·
  `LLReqs` · `Tests` · `Impl` · `Release`. A repo is **IN** a stage. The label is
  the identifier; the position is DERIVED (`stage-ord=`/`stage-of=` on the basis
  line), so an inserted rung re-numbers everything and moves no citation.
- **Three bars** — `DevStg-Reqs` · `DevStg-Tests` · `DevStg-Impl`, each named
  for the top rung it certifies (Needs…Reqs, Arch…Tests, Impl…Release). You
  **CLEAR** a bar. `DevStg-Below` is an internal sentinel, not a bar.

**The word "gate" survives** wherever it means a check that can fail — the
`docs/gate` path, `spine_rules.py`, `check.py --gate`, "the freshness gate". Only
the TAGS retired. Do **not** run a blanket find-replace on the word; the
conversion is tag-scoped, and `scripts/check_vocab.py` (new, shipped) tells you
which of your own lines still carry a tag.

**Nothing breaks on day one.** Every reader that could receive a retired tag
translates it: `check.py --gate G2` runs `DevStg-Tests` and warns once;
`docs/stack.ini` `gates = G2 G3` translates silently; a WI's `bar: G3`
translates silently. So your pipeline stays green through the re-sync and you
convert at your own pace.

**The recipe — six moves, in this order:**

1. **REGENERATE `docs/gate`. This OVERRIDES §1's preserve-classes rule and
   ADOPTING §6's "preserve always" classification for that one file.** The cache
   is *field*-compatible but not *value*-compatible: your committed file carries
   `G1` on its value line and `computed=G0 … stage=4` in its basis, and `stage=4`
   means something DIFFERENT under the eight-rung ladder than it did under the
   six-integer one. That cache had to be regenerated once (SUPERSEDED — see “`docs/gate` RETIRES” below: the file is DELETED at re-sync, not regenerated). There is **no compat shim** — `--check` reported the old cache STALE on
   the first recompute, deliberately, because a reader that accepted both
   vocabularies is how the retired tags grow back. The failure direction is safe:
   a stale cache makes the stage unreadable, and an unreadable stage is treated
   as **human-held**, so the one state it can produce is *more* human
   involvement.
2. **Re-apply your `docs/process.toml` dials.** `human_approval_through`
   keeps its 0–4 meaning — it was **mapped** onto the ladder, not re-keyed — so
   your declared value still means what it meant. Confirm it survived the
   re-sync; every pre-existing answer for the four spine tiers is unchanged.
3. **Hand-check anything of yours that passes `--gate` LITERALLY** — your own
   git hooks, CI workflow steps, Makefile targets, editor tasks. They keep
   working via the alias, but each will print a deprecation line every run until
   you update it. This is the one class the re-sync cannot fix for you.
4. **Convert your own WI rows' `Bar` values** and your `docs/stack.ini`
   `[step:*] gates =` keys to the new spelling. Both translate on read, so this
   is cleanup, not a break — but `check_vocab.py` will name each line.
5. **Your own log sign-offs stay VERBATIM.** The attestation carve-out applies to
   adopters too: a row recording a named human certifying `G1` recorded exactly
   that, and re-wording it makes the record claim something was signed that was
   not. Add a one-line header note naming the retired vocabulary instead —
   `check_vocab.py` already exempts `docs/log.md`, `docs/ratify/`,
   `docs/archive/` and the closed-WI specs. **Do rename the heading**
   `## Gate Sign-offs` → `## Sittings` (it is code-pinned in
   `trunk_step.RESERVED_HEADINGS`); the rows underneath do not change, and each
   new row names the **rung range** it certifies.
6. **`--sync` any materialized per-agent skills** — `gate-advance` is a full
   rewrite onto the ladder, and `registry-hygiene` / `session-protocol` took
   passes. From your kept kit checkout:
   `python project-trajectory/scripts/bootstrap.py --dest . --sync`.

**Then run `python scripts/check_vocab.py --root .`** and work the list. It is
**warn-first** at the requirements bar and promotes to ERROR from `DevStg-Tests`
on, so a repo mid-conversion sees every site without being blocked.

**Also converted, for reference:** the `[phase]-[g1|g2]` WI-title archetype
becomes `[phase]-[reqs|tests]` for NEW titles — your committed anchors keep their
spelling and still parse forever (a title is a citation).

### The hats layer — a declared-perspectives roster the planner briefs read [since e0112f8f]

A new shipped registry plus its reader: `registries/hats.template.toml`
scaffolds to `docs/requirements/hats.toml` — one `[hat.NAME]` per expert
perspective, three required keys (`applies_when`, a closed evaluable
condition; `asks`, the question that lands in the brief; `listens_for`, the
failure class it catches), and it ships with **content**, because an empty
roster is a form with nothing behind it. `scripts/hats.py` reads and audits
it; `scripts/plan_briefs.py` injects each applicable hat's question into the
dual-plan **planner** brief, which is what replaced the standing edge-case
checklist tier (the SN-template entry further down). To adopt: copy
`hats.template.toml` in, take `scripts/hats.py` + the current
`plan_briefs.py` as one set, then **edit the roster** — cut the hats that do
not earn their place and rewrite every `applies_when` against your
vocabulary; a roster inherited unread is ceremony. The file is seeded once
and then **preserved** (owner text, the §2.2 "Preserve always" class), so
your edits survive later re-syncs. Opt-out: delete the file — composers
proceed without hats; a file that exists and does not parse refuses loudly.
The SN registry later gains an optional **`tags`** key feeding the same
`applies_when` grammar (`tags contains "…"`): `hats.context_from_need` reads
it, so a hat whose charter subject is a need's own subject can see that
need. Untagged needs stay normal, and nothing gates on a hat.

### The depth-0 FRAME registry; IF `Stability` → `Approval`; rung 1 re-keys [since 0ff33a95]

Four migrations in one commit, and the third one **changes what your reported
stage means** — read that item before re-syncing scripts.

- **NEW: `docs/requirements/external.toml`**, scaffolded by `bootstrap.py` from
  `registries/external.template.toml`. It holds your **depth-0 frame** in three
  tiers on one path: `[entity.EXT-###]` (who is outside), `[boundary.B-##]`
  (what crosses your system boundary), `[relationship.REL-###]` (external-to-
  external flows you are not a party to). This is the tier your **system
  requirements form around**. An `IF-###` row is a concrete interface
  definition and ties BACK to a crossing only when it realizes one.
- **RUNG 1's APPLIES-WHEN MOVED, and your stage may RISE silently.**
  `spine_rules.boundary_incomplete` used to read `interfaces.toml` and cap you
  at `DevStg-Boundary` while any IF row read `Stability = Experimental`. It now
  reads `external.toml`'s crossing `Approval`. **A repo that carries
  `interfaces.toml` and no `external.toml` therefore SKIPS rung 1 entirely**
  where it was previously held. That is the correction — internal seam
  definitions never typed a boundary — but it is not a no-op: if you want the
  rung, scaffold `external.toml` and declare your crossings. If you never
  declared a boundary, the rung is now correctly free.
- **IF `Stability` RETIRES for `Approval`** (`draft` · `approved`), the tier's
  one maturity field, shared with the new boundary tier. Map your values before
  or during the re-sync — `Experimental` → `draft` is the direct reading;
  `Stable`/`Deprecated` → `approved` **only if you mean it**, because `Stable`
  was a MATURITY claim (the contract has settled) and `approved` is an
  APPROVAL one. The kit's own registry mapped all 113 rows to `draft`
  rather than manufacture approvals nobody signed. A surviving `stability = ...`
  key is a column nothing reads.
- **NEW optional IF keys:** `interface_from_external` / `interface_to_external`,
  the directional tie-back naming a `B-##` crossing. Present ONLY on a row that
  realizes one; a row with neither is an internal seam.
- **NEW optional SR key: `boundary_refs`** (`Boundary-Refs`), the crossing(s) a
  requirement states an observable AT. An id that does not resolve is a HARD
  finding under `--strict`; leaving the cell blank is a warn-first coverage
  count, so an unmigrated spine goes noisy, never red.
- **Two checks changed arming, both warn-first, neither newly red.** The
  seam-TC citation rule now arms on every IF row instead of on a maturity
  value, so your uncited-seam count may RISE. WI-191's "a cited `Experimental`
  seam needs a rationale" arm is GONE — its input no longer exists, and
  re-keying it onto `draft` would have armed it on every row.

### The SR tier's `SupersededBy` column RETIRES; supersession is deletion [since fd26a966]

The optional SR `superseded_by` key, its ~110-line `trace.py` validator
(semicolon-list shape, unknown target, self-link, cycle, the LLR re-grounding
error above) and its approved-cell classification are all GONE, on the ruling
that a supersession row is history wearing a row id: **a registry states what
IS; git and the log are the history.** A retired row is *deleted*, its id spent
forever (the id watermark's committed mark keeps the headroom), and one log
entry is the forwarding home naming the replacement rows.

- **If your SR registry carries `superseded_by` keys:** the carrier now REFUSES
  the key on an SR row (it is no longer in the tier's declared key set). Before
  re-syncing scripts, delete each tombstone row, re-point any citing IF rows at
  the replacement rows, re-check `sn_refs` coverage against the replacements,
  and record one forwarding log entry for the batch.
- **TC rows whose `verifies` cite only superseded SRs** must retire with them —
  a test case verifying nothing is not evidence.
- The **CMP registry's own `PartOf`/`SupersededBy`** is a different rule and is
  unchanged.

### `SR.Area` retires for a closed `Aspect` vocabulary [since 9861e957]

The free-text `Area` column is GONE from the SR tier, replaced by `Aspect` —
a **closed** six-value vocabulary: `process`, `trajectory`, `unattended-loop`,
`connectivity`, `perf`, `portability`.

**Why it is not a rename, and what that costs you.** The measurement behind
the ruling: of the kit's own 31 `Area` values, **25 were a component by
another name** — derivable from your decomposition and therefore redundant —
while only **6 spanned components**, which is what an aspect IS: a
cross-cutting concern no partition can express. So the conversion **DROPS**
the derivable values rather than remapping them. In the kit's own registry
that took 63 tagged rows down to 21; the other 42 now carry no aspect at all,
and that is the intended end state, not data loss.

- **Migrating:** for each SR, keep the value only if it names a cross-cutting
  concern that maps to one of the six; otherwise delete the cell. Do not
  invent a seventh value to preserve a tag — if your value names a component,
  your component registry already says it.
- **A blank cell is NORMAL and never a finding.** A requirement that is not
  cross-cutting carries no aspect. (In the kit's own spine, `portability`'s
  three rows have no owning module at all, and that was ruled *not* a defect.)
- **A non-empty out-of-vocabulary value IS a `--strict-schema` finding**
  naming the row and the allowed set — reported at the schema tier, gating
  under `--strict`, exactly like the `Verification`/`Tier` vocabularies.
- **A surviving `area = ...` key is a column nothing reads.** The carrier's
  SR-tier key set declares `aspect`; `Area` is absent from the traced-cell
  table, the OKF fact row, and `trace.py`'s per-tag count (now "SRs by
  aspect").
- Nothing else moves: `Aspect` stays REPORT-ONLY for counts, and no gate reads
  the distribution.

### `docs/architecture.md` RETIRES — the architecture derives into the dashboard [since c7adf7dc]

The markdown way-station between the registries and the dashboard is gone:
the module map, import graph and seams are now read STRAIGHT from your source
tree and registries, and `PROJECT_STATE.html`'s "How (SW architecture)" tab is
the one rendered home. The authored narrative — the **Runtime flows** the
DevStg-Tests bar requires — moves to its own doc and the dashboard embeds it.

- **NEW: `docs/runtime-flows.md`** (scaffolded from `RUNTIME_FLOWS.template.md`).
  **MOVE your authored "Runtime flows" section there** (heading included) —
  `check_flows.py`'s default `--doc` now points at it, and the obligation is
  unchanged: required from DevStg-Tests, every diagram citing real SR/LLR ids.
  A repo that skips this move fails the `design-flows` step with "doc missing".
- **`ARCHITECTURE.template.md` RETIRES; `docs/architecture.md` leaves `bootstrap.py`'s
  MAPPING** — a fresh scaffold no longer receives it. Your existing copy is
  YOURS: after moving the flows out, keep whatever hand-written overview you
  value (it is no longer checked) or delete the file.
- **The `arch-map` harness step RETIRES** (`check.py`, the pre-commit hook's
  batched floor, `trunk_step.py --regen`): there is no committed block left to
  drift. Remove the `docs/architecture.md = archmap | ...` row from your
  `docs/stack.ini` `[generated]` section. `[arch-map] mode` KEEPS its meaning
  — `files` now tells the AST-inventory readers (check_trajectory's coverage
  rules, the dashboard, `check_doc_refs`'s `sym:` tier) there is no Python
  source, keeping those layers dormant rather than vacuously green.
- **`check_doc_refs.py --arch` RETIRES**: the `sym:` oracle scans the source
  AST under `[paths] src` directly. If you passed `--arch`, drop the flag.
- **`gen_arch_map.py` stays shipped** as the AST walk the readers import
  (`scan_inventory`) and as the opt-in CLI for splicing the map into
  `AGENTS.md`/`CLAUDE.md` marker blocks (`--doc`); a files-mode committed map,
  if you relied on one, is yours to keep wiring manually.
- **Behavior sharpened by the live inventory:** the knowledge⇒component
  containment finding now fires on a module the moment it exists on disk
  (the old committed-map staleness window is gone) and names the uncontained
  modules; `gen_okf`'s process-guide for `docs/architecture.md` is replaced by
  a `runtime-flows` guide, so your `docs/okf/` bundle regenerates once.

### `docs/handbacks/*` in `orphans-allow` [since bd0e739a]

**Applies to every adoption that scaffolded `docs/orphans-allow` before this
commit — which is all of them.** The partial-close contract shipped without its
navigability entry, and the defect is invisible until the first lane closes
early: `handback.close_partial` writes an immutable per-close report under
`docs/handbacks/`, nothing links to it *by design* (its path is the close
event's identity, and the disposition row intake mints is what makes it
reachable as work), so `check_docs` reports `orphan doc (no path from an entry
root)` and the full suite goes red on a repo that did nothing wrong.

Found by dogfooding: the kit's own first partial close, 2026-08-15.

Migration is one line appended to `docs/orphans-allow`:

```
docs/handbacks/*
```

Do it **before** your first early close, not after — the failure arrives
attached to an unrelated merge, which is the worst moment to diagnose it. If
your `orphans-allow` is unmodified from the template you can simply overwrite it
with the kit's copy.

### The interface tier gains an owner, and `sr_refs` becomes `req_refs` [since a61de32d]

**One entry for the whole 2026-08-15 interface rework**, because the pieces only
make sense together: the tier now says who is answerable for a seam, and stops
making `Direction` pretend to. Owner rulings of 2026-08-15 (Q1–Q3). The anchor is
the commit the LAST schema piece landed in; the change spans `f4343653..a61de32d`,
and taking only part of that range leaves the registry and the checkers disagreeing. Applies to
every adoption carrying a populated `docs/requirements/interfaces.toml`; a repo
whose registry is still the `-000` placeholder can skip to step 4 and just
overwrite the template.

Everything below is **warn-first at every gate** — no exit code changes, so you
can land it in pieces. Nothing was deleted here: `direction`, `this_project` and
`counterpart` all stay, and so do your `Consumes` rows. **All three DID go
later** — see *The interface tier sheds `direction` and renames its endpoints*
below; if your range covers both, read them in order, because this entry is what
makes that one's derivation possible.

1. **Rename `sr_refs` → `req_refs`** in every interface row (`Req-Refs` if you
   are still on the CSV carrier). Mechanical, one find-replace *scoped to the
   interfaces registry* — the design tier's `sr_refs` is a different column and
   must not move. The two meant different things under one name: an LLR's names
   its **parent** requirement, an interface's names the requirements that
   **realize or rely on** the seam.

2. **Add `owner` to every row**, one `SR-###` **or** one design-tier `LLR-###`
   (both are legitimate; exactly one). Seed it mechanically: where `req_refs`
   holds a single id, that id is the owner. Where it holds several, someone has
   to choose the row whose obligation answers for the seam's **contract** — that
   is a judgement, so make the picks in one pass and write down why, or the
   cells are unauditable. The kit's own 115 rows went 94 mechanical, 21 by
   judgement.

3. **Mark external endpoints.** `this_project` / `counterpart` are now validated
   against your tree, and one that resolves to no module, file or directory is
   named individually. Prefix the ones that are deliberately outside it:
   `counterpart = "external:downstream adopter"`. Run
   `python scripts/trace.py` and fix what it names — expect some of them to be
   genuine rot (spine files that migrated carrier and left the seam row behind
   was the kit's own case, 8 rows). A path already listed in
   `docs/declared-absences` counts as resolved and needs no marker.

4. **Overwrite `registries/interfaces.template.toml` and
   `docs/interfaces.md`** from the kit, and take the new `trace.py`,
   `spine_carrier.py`, `migrate_carrier.py`, `plan_briefs.py` and
   `gen_release_checklist.py` as one set — `spine_carrier` and `migrate_carrier`
   are pinned as inverses by a test, so a partial take fails loudly rather than
   silently dropping a cell.

**Optional, and only if you want it:** `carried_by = "IF-###"` lets a
constituent seam name the bundle that carries it, so one contract can be
declared at both grains. Leave the cell absent and nothing changes. If you use
it, the graph must resolve and be acyclic, and depth past 2 warns.

**One reading change to expect:** `Direction` no longer claims ownership. The
shipped rule was *"only the `Provides` side may close the owner's final read"*;
it is now the `Owner` cell's side. `Provides`/`Consumes` still mean what your
`Consumes` rows have always been doing — declaring that a cross-component edge
is intended and that this row discharges it — and the cross-component seam check
still reads them, unchanged.

### The `Status` vocabulary closes, and the attestation baseline moves out of git and onto disk [since 1d45730e]

*(Anchored at the first commit of the D-9 mechanical prefix; the mechanism lands across the three commits that follow it. Take them as one set.)*

**`Status` is now a CLOSED vocabulary on the spine — `{Draft, Planned, Modified, Verified}` for SR, LLR and TC — and an out-of-vocabulary value is an INTEGRITY finding**, which means it reds `trace.py --strict-integrity` and the pre-commit hook at every gate, not just at DevStg-Impl. This is the one entry here that can break a repo on the re-sync itself. If your LLR or TC rows carry maturity words of your own (`Implemented`, `In-Review`, …) — which the kit's own prose invited until now — map them onto the four before you take this. `Planned` is the closest fit for "approved, not yet Verified"; the derived gate reads LLR/TC status only for `Draft`, so the mapping does not move your bar. Why the closure: the `Status` ladder D-9 is heading for renames these values, and a retired word that no predicate recognizes vanishes SILENTLY from the re-attest brief — an open vocabulary has no way to say "this row was left behind".

**What an approval records changed, and one CLI surface was deleted.** Until
now, "has this attested row changed since a human blessed it?" was answered by
walking git for the newest commit at which the row read `Verified`. That walk is
correct only while every amendment flips its row's `Status` in the same commit —
and the `Status` ladder D-9 is heading for deletes the flip, at which point the
newest-approved revision is HEAD and the diff is empty **by construction**: the
brief returns a clean bill forever, at exit 0, on exactly the rows a sitting
exists to judge.

So the baseline is now a **copy on disk**. What you receive:

- **`scripts/baseline_snapshot.py`** (new, and a sibling import of both
  `intake.py` and `trace.py` — take it with them or neither runs). It mirrors
  the four spine registries plus `interfaces.toml`, `external.toml` and
  `components.toml` into `docs/archive/last_approved/`, byte for byte, with
  repo-relative paths preserved.
- **`intake.py snapshot [--seed]`** — the human path. At an approval sitting:
  edit the `Status` cells, run it, commit both together. The mechanical
  adjudication flip copies in the same act.
- **`docs/archive/last_approved/README.md`** in the scaffold (`bootstrap.py`
  MAPPING). That is the ONLY thing a fresh scaffold receives: an empty snapshot
  is the honest state for a repo that has approved nothing yet.
- **A new warn** — `check_trajectory`'s staged pass reports any commit that
  leaves a snapshot file differing from its live counterpart.

**Nothing happens to your repo until you seed it.** Every reader is vacuous
while `docs/archive/last_approved/` does not exist, so a re-sync alone changes no
output and fails no gate. When you are ready, run `intake.py snapshot --seed`
**in the reviewed commit that blesses your spine, after every pending row has
been ruled** — seeding earlier records a blessing of text nobody read. That is
the only moment the directory is created; the flag is unreachable from every
loop module, hook and `check.py`, and a test pins it so.

**DELETED, and you must stop passing it:** `trace.py --approve modified --since
<rev>` and `gen_open_items.py --since <rev>`, plus the
`<!-- attestation-baseline: … -->` stamp the generated view carried. They
existed to override or reproduce a git-derived baseline that a regeneration
could move. A snapshot cannot sit after the amendment it precedes and is
identical on every machine and in CI, so there is nothing to override and
nothing to reproduce. A script or CI job passing `--since` now fails on an
unrecognized argument — which is the loud direction.

**One behaviour change worth expecting.** `trace.py --approve <scope>` now
REFUSES a scope that matches no SR instead of emitting an empty brief at exit 0.
If you have a job that approves a phase tag which no longer exists, it will
start failing; that is the point, because the empty brief it used to produce
read as *"there is nothing to approve"* to the human about to sign it.

### The `Status` ladder RENAME: `Draft`→`Drafted`, `Planned`/`Verified`→`Approved` [since 3771c003]

The successor to the entry above, and the one that moves **cells**, not just
machinery. The enum narrows from four values to three — `{Drafted, Approved,
Modified}` — and it is enforced on the always-on `--strict-integrity` floor, so
an unmigrated cell is a hard finding on your very next commit, not a silent
inertness. **Order matters; each step below is a separate failure if skipped.**

1. **The value map, applied to every SR/LLR/TC `status` cell.** `Draft` →
   `Drafted`; `Verified` → `Approved`; **`Planned` → `Approved`**. The third is
   a FOLD, not a rename: `Planned` (text approved, evidence pending) and
   `Verified` (text approved, evidence established) named one rung once the
   vocabulary stopped making a pass claim, so they collapse. Matching stays
   case-insensitive, so casing in your cells is not the issue — spelling is.
2. **The off-spine approval cells:** `approval = "draft"` → `"drafted"` in
   `docs/requirements/interfaces.toml` and `external.toml` (the `approved`
   spelling is unchanged). One word, one meaning, across every registry.
3. **The predicate renames, if you patched or imported them:** `is_draft` →
   `is_drafted` (in `trace_text.py`, re-exported by `trace.py`), `is_verified` →
   `is_approved` (in `trace.py` AND `spine_rules.py` — they are F5 duplicates
   and both move). **`is_planned` is DELETED, not re-keyed**; every site that
   read it now reads one of the three live predicates.
4. **The templates.** Overwrite `registries/*.template.toml`: the SR and TC
   examples now ship `status = "Drafted"` and the LLR example `status =
   "Approved"`. A scaffold created before this change still ships the retired
   words in its `-000` rows; those rows are placeholder-exempt from the
   integrity rule, so nothing fails — but leaving them means your template
   teaches a vocabulary the checker refuses.
5. **THE ONE THAT BITES SILENTLY — the `# basis:` line format.**
   `spine_rules.py` now emits `drafted=N` where it emitted `drafts=N`, and it no
   longer emits `planned=N` at all. Any consumer that parses that line by regex
   must move in the same commit or it goes BLIND rather than red — the kit's own
   `check._BASIS_RE` did exactly this once and twelve gate steps stopped running
   for twelve commits before anyone noticed. If you have local tooling reading
   `docs/gate`'s basis line, grep it for `drafts=` and `planned=` first.
   Regenerating `docs/gate` was required regardless, because `--check`
   compared the line whole (SUPERSEDED — see “`docs/gate` RETIRES” below: the file is DELETED at re-sync, not regenerated).

**If you carry a WIDER LLR/TC vocabulary** (`Implemented`, `In-Review`, …), this
is the change that ends it. The kit used to document `Status` as open with three
magic values and everything else "legal, unvalidated, and mechanically inert";
that promise is retired, and prose in `process.md` §4,
`process-options.md` and `docs/registry-machinery-reference.md` now says so. Map
your extra values onto the three before re-syncing — anything below approval is
`Drafted`, anything blessed is `Approved` — or every such row becomes an
integrity finding.

**A behaviour change to expect on the derived gate.** `sr_bar` now ceilings at
`DevStg-Tests`: `DevStg-Impl` is unreachable from a Status cell, and the
rendered bar says so — `DevStg-Tests (Release: pending harness driver)`. This is
deliberate and it is what keeps the `Planned`→`Approved` fold from RAISING your
derived gate for rows that never passed anything. `check.py --gate
DevStg-Impl` stays explicitly invocable at any time.

### SN template: the `edge` row kind retires; `tags` documented [since 166b406d]

*(Anchored at the shipped-docs audit commit; the change lands in the
commit(s) that follow it.)* The SN template's `kind` vocabulary narrows to
`core` | `draft`: the `edge` row kind — its `lifecycle`/`scenario`/`expected`
fields and the standing edge-case checklist — leaves the template,
`EXAMPLE.md` and `ADOPTING.md`. Edge-case coverage is the hats mechanism's
job now (the entry above): write a failure-mode expectation as an ordinary
need, and each applicable hat's question is put to every decomposition —
regenerated per need rather than maintained as a checklist tier. Nothing
breaks on the re-sync itself: no reader enforces a closed `kind` vocabulary,
so existing `edge` rows keep parsing — fold them into ordinary needs at your
own pace. The template's example row also now documents the optional `tags`
key (the hats entry above).

### The frame tiers join the id watermark: `B`/`EXT`/`REL` [since d28e1ccb]

*(Anchored at the preceding desk commit; the change lands in the commit(s)
that follow it.)* The three id spaces of `docs/requirements/external.toml` —
`[boundary.B-##]`, `[entity.EXT-###]`, `[relationship.REL-###]` — become
watermark spaces: `trace.py` now sweeps the frame for live ids and requires a
mark per space, so a deleted crossing's number can no longer be silently
re-minted (the frame is the one tier that had no guard, and this kit's own
history spent three ids that way). **What you will see on re-sync:** your
committed `docs/id-watermark` predates the three spaces, so the always-on
integrity pass goes red with `id watermark declares no mark for B` (and
`EXT`, `REL`). **The fix is one command** — the same one the file's header
names:

```
python scripts/trace.py --bump-ids    # adds the missing spaces; existing marks are kept, never lowered
```

One caution, and it is the mechanism's whole point: `--bump-ids` derives from
**live** rows, so if your repo ever deleted a `B`/`EXT`/`REL` row *before*
this change guarded those spaces, raise the fresh mark by hand to the highest
id you ever allocated before committing — a space's **first** committed mark
is a seed and may legally stand above `max(live)`; from the next commit on it
is held monotone like every other mark. (This kit seeded `B = 7` over a live
max of 5 for exactly that reason: `B-06`/`B-07` were cut before the guard
existed.)

---

### The SN row: one `status` field replaces `kind` + `attestation` + `amended` [since 810f1c01]

*(Anchored at the ruling commit that dispatched the migration; the change lands
in the commits that follow it.)* The need tier now encodes maturity in **one**
field, spelled and valued exactly as the other three spine tiers already spell
it — `status ∈ Drafted | Approved | Modified`. It encoded the same thing in
three fields before, one of which carried history.

1. **`kind` is DELETED, not renamed.** It conflated two unrelated questions:
   `core`/`draft` was maturity, `edge` was a row TYPE. The `edge` half retired
   separately (the entry above); the maturity half becomes `status`. Map
   `kind = "core"` → `status = "Approved"` and `kind = "draft"` →
   `status = "Drafted"` on every row, then drop the key.
2. **`attestation` and `amended` are DELETED with no successor field.**
   `attestation = "pending"` meant amended-and-unsigned, which is what the
   spine's `Modified` already says — so those rows become
   `status = "Modified"`. `amended = "<date>"` was PROVENANCE in a registry
   whose job is living truth: git and `docs/archive/` already hold when a row
   changed, hold it for *every* row rather than the ones somebody remembered to
   mark, and cannot drift from it. If you added either field by copying the
   kit's own registry, delete both. **Nothing ever read them**, so nothing
   breaks when they go.
3. **The selector, if you patched or imported it.** Drafted-ness is
   `spine_carrier.is_draft_need` now — one home, reading `status` — where
   `draft_need_ids` and `check_docs`' Must/Should floor each tested
   `kind == "draft"` separately. A LEGACY markdown needs registry keeps working:
   the reader translates section-as-state into `status` at the parse boundary,
   so a draft-heading row still reads as drafted. **If you have local tooling
   selecting on `kind`, it goes silently wrong rather than red** — it will find
   no drafts, and the derived gate RISES. Grep for `kind` before you re-sync.
4. **The schema census is now enforced on this tier.** `SPINE_TIER_KEYS` gained
   an `SN-ID` entry (`status · tags · need · why · priority · acceptance`) and
   `test_dogfood_sync` compares template ↔ live ↔ schema for it. `tags` is
   OPTIONAL but DECLARED. If your needs template omits a key your live rows use,
   that now fails — which is the point: the kit's own template shipped without
   `tags` for exactly as long as nothing was comparing them.
5. **Overwrite `registries/stakeholder-needs.template.toml`.** Its maturity
   header block is rewritten around the one enum, and it now says outright not
   to add a second field for this axis.

### Off-spine registries: `approval`/`state` → `status`, and the components SPLIT [since 810f1c01]

*(Same anchor as the entry above; the two land in sequence.)* The three
off-spine registries stop spelling one axis three ways. **Field name and value
casing both move, so an unmigrated cell is a required-field finding AND an
out-of-vocabulary one.**

1. **`interfaces.toml`, `external.toml`: `approval` → `status`**, and the values
   go Title-case — `drafted` → `Drafted`, `approved` → `Approved`. Same words as
   the spine, same field name, so "what is un-approved right now?" stops needing
   a per-registry special case. `Founded` is **not applicable** to these tiers
   and never will be: it means settled AND demonstrated, and an approval says
   the crossing is agreed, not that it was demonstrated.
2. **`components.toml`: `state` → `status` PLUS a new optional `standing`.**
   This one is a split, not a rename, because `state` carried two axes:

   | `state` was | `status` | `standing` |
   |---|---|---|
   | `planned` | `Drafted` | *(omit)* |
   | `built` | `Approved` | *(omit)* |
   | `verified` | `Founded` | *(omit)* |
   | `has-gap` | `Drafted` | `has-gap` |
   | `deprecated` | `Approved` | `deprecated` |

   `standing ∈ active | has-gap | deprecated`, and **omitting it means
   `active`** — so a registry with no lifecycle facts writes no `standing` cells
   at all. `planned` and `verified` LEAVE the vocabulary rather than being
   renamed: they were the retired spine words `Planned`/`Verified` regenerated
   in lowercase, in another field, in another registry, meaning something else.
   CMP is the one off-spine tier that reaches `Founded`, because a demonstrated
   partition is a claim something actually computes (`arch_incomplete`, rung 3).
3. **The predicate and table renames, if you patched or imported them.**
   `spine_rules.CMP_MATURITY` is now the identity over the one enum
   (`drafted`/`approved`/`founded`, lower-cased keys — `_maturity` lower-cases
   before the lookup, so your Title-case cells resolve). `has-gap` and
   `deprecated` are **gone from it**: they are `standing` values now, and
   `standing` maps to no maturity because it is not one.
4. **THE ONE THAT BITES SILENTLY — a guard keyed on the old spelling.** If you
   copied the kit's `test_no_shipped_loop_module_WRITES_an_approval_cell`, its
   regex hunts `approval = "approved"`. After this rename that pattern matches
   nothing any registry writes, so the guard passes VACUOUSLY forever while the
   thing it forbids becomes possible. Re-key it to the live spelling **and** the
   retired ones in the same commit. The same applies to any local check keyed on
   `Approval` or `State` as a column name.
5. **Overwrite the three templates** (`interfaces`, `external`, `components`):
   each declares the new field, the Title-case vocabulary, and — for the two
   that cannot reach it — that `Founded` does not apply.

**What does NOT change: any row's meaning.** Every off-spine row in the kit sat
in its vocabulary's first state when this ran, so the migration re-spelled cells
without moving any of them. The kit verified that by asserting its `spine_rules`
basis line was **byte-identical** before and after. If your registries carry
approved or verified rows, you do not get that check for free — apply the value
map above deliberately, and re-run `spine_rules.py` to compare.

### `docs/work/README.md` — the registry's own location→status contract [since 712ff788]

**A new scaffolded file, and one corrected table.** `bootstrap.py` now maps
`work/README.template.md` → `docs/work/README.md`: the seven status directories
with their status words, and the rule an adopter otherwise has to reconstruct
from the loaders — **a terminal row STAYS in the registry**. `complete/`,
`cancelled/` and `partial/` rows are never moved out and never deleted, because
every reader rglobs the whole of `docs/work/` and a closed row is still a `needs`
predecessor, a `sr_refs` trace link and a dashboard count. So
**`docs/work/archive/` must never exist** — the folder retired at the six-state
flip (see "The six-state work-item model" above) and the README now says so where
the question gets asked. The archiving lifecycle belongs to the *other* artifact:
the spec-of-record under `docs/specs/`, which moves to `docs/archive/specs/` at
close under rule R-F.

**The corrected table.** `work/WI-000.template.md` shipped a six-row status table
that omitted `partial/` — the third terminal that arrived with SR-144's
partial-close contract and has been in `SPEC_STATUS_DIRS` and
`TERMINAL_STATUSES` since. An adopter reading only the shipped docs could not
learn the state exists. The row is added in both the template and its scaffolded
copy.

**Migration, for a repo that already scaffolded:** copy
`work/README.template.md` in as `docs/work/README.md`, and re-copy
`work/WI-000.template.md` over `docs/work/queued/WI-000-example.md` if yours is
unmodified. Both are pure documentation — no reader parses either — so there is
nothing to do beyond the copy, and skipping it costs you only the answer to a
question you will otherwise ask twice. Also confirm `docs/work/partial/` exists
(`.gitkeep`, like its sibling terminals); a repo scaffolded before the folder
joined `GITKEEP_DIRS` may be missing it, and `handback.close_partial` needs it.
`docs/work/*` is already an expected-live-orphan glob in `docs/orphans-allow`, so
the README needs no navigation link.

### The artifact-voice rule reaches the NEED tier — and you owe your own rows a sweep [since 3dd665fc]

**The rule changed shape, not just scope.** `docs/process.md` §3 used to say a
*requirement* cell names no concrete artifact without a recorded reason; it now
says a **need or requirement** cell does. At SN that lands squarely on the
`acceptance` cell: a need states the observable **condition**, never the
instrument that observes it. "`trace.py --strict` reports zero orphans" is a
stakeholder outcome welded to one script — it cannot survive the script being
re-carried, and the stakeholder the tier exists for cannot validate a claim about
a file they have never opened. "The strict traceability check reports zero
orphans" says the same thing and outlives every carrier.

**The detector now warns on both tiers.** `trace.py`'s "Artifact-naming
advisories" section is joined by "**Need artifact-naming advisories**", fed by
`trace_text.sn_artifact_advisories`. Both are **warn-only and stay warn-only** —
neither joins the exit code under any flag, so nothing you have gates today
starts failing. Three differences from the SR arm, all deliberate:

- It reads a **wider artifact vocabulary** (`.py .toml .ini .csv .html .yml
  .yaml .sh .cmd .ps1 .bat .json`), because a need's instruments are mostly not
  scripts — they are config files and generated pages. `.md` is **excluded**: a
  markdown name in a spine cell is rarely the instrument that observes the
  condition — it is a document under specification or a pointer to a home — so
  charging a waiver for it would train authors to ignore the warning. (A
  markdown name that IS a citation has a different problem: the next entry
  forbids it outright, waiver or none.)
- It reads **`acceptance` only**. Your `need` cells belong to
  `check_need_form.py`, which already reports internal paths and
  implementation-only identifiers there — one token, one reporting check.
- There is **no shared-artifact census** at SN. Two needs may honestly describe
  outcomes one file happens to serve without either of them deciding anything
  about it; only the SR tier's "one home per method" makes that a defect.

**What YOU do — run the same conformance sweep over your own rows.** Nothing
migrates this for you, and a repo that adopted the kit before this change almost
certainly has needs written in instrument voice (the kit's own registry had 13 of
27 acceptance cells naming a carrier when the rule landed). Take it row by row:

1. Run `python scripts/trace.py` and read the two artifact-naming sections as a
   worklist — the SN one and the SR one, since the SR arm has been warning since
   the re-tier campaign and older repos never cleared it. It is a worklist and
   **not a definition of done**: the detector reads a fixed extension list, so a
   cell that names its instrument in words that list cannot see reads clean —
   read your cells, and stop when *they* are right, not when the section goes
   quiet.
2. For each flagged cell ask the one question: **is the artifact the SUBJECT of
   this row, or the INSTRUMENT that happens to carry it?** An instrument gets
   rewritten to the condition it produces ("the documentation check fails on a
   broken link", not "`check_docs.py` fails on a broken link"). A subject stays.
3. **Where the name stays, record the reason as a waiver** — the same
   `recorded waiver: <reason>` marker the one-`shall` and SR artifact valves
   already use, written in the
   tier's **reason cell**: `Rationale` at SR, and **`why` at SN**, because the
   need schema carries no `Rationale` and `why` is the field that already answers
   "why is this row the way it is". The reason must be one a later reader can
   argue with; "accepted" is not a reason.
4. One thing needs **no** waiver and should not get one, or the token stops
   meaning anything: a **declared vocabulary** token (a dial name, a status
   word, a `--flag`), which is not a carrier. A **provenance** citation is not a
   carrier either, but do not waive it — **delete it**: the next entry
   ([since 4e9a5c8a]) bans a citation frame from every living spine cell,
   including the reason cell you would have written the waiver in.

**This is a wording sweep, not a re-decomposition.** Do not change what a row
means, do not touch `status`, and expect your amendment detectors to fire on
every cell you rewrite — that is correct, and those rows are what your next
review sitting reads. If your process holds the need tier for human
approval, the sweep is a provisional act your sitting countersigns.

### NO provenance citation in a living registry cell — all four spine tiers, reason cells included [since 4e9a5c8a]

**What changed.** `process.md` §3's stand-alone rule used to say a spine row must
not carry a work-item id or a citation of the process doc, in the normative text
of `SR`/`LLR`/`TC`. It now covers **all four spine tiers** (`SN` joins) and, on
every one of them, the **reason cell** as loudly as the normative ones —
`Rationale`, and `why` at `SN`. The forbidden vocabulary is the whole citation
frame: work-item id, process-doc citation, ruling, sitting, review-round or
open-item reference, decision id, edit-history verb, date stamp.

**One permission is REPEALED, and it is the load-bearing half.** The rationale
bullet used to say a review, ruling or design-thread reference was *optional
context on top of a sentence that already stands alone*. It is not optional
context any more; it does not belong in the cell. The substance of the reasoning
stays — what breaks without the row, which alternative lost — and only the
citation frame goes. The detailed history belongs in `docs/log.md` and the
archive, which can hold it in full and cannot rot into the specification.

**Why, measured.** The permission read as a licence. On the kit's own registries
it produced `Rationale` cells that are mostly changelog — `REWORDED <date>
(<round code>, <hat>; <sitting> item 8 ruling): …` — ~300 tokens across ~150 live
rows, with the durable half buried in the middle of a frame no outside reader can
resolve. Every one of those cells is read by an adopter, an agent and a reviewer
with none of the history that would make the frame mean anything.

**Two new checks, both WARN-FIRST and never gating.** `trace.py` grows a
**Provenance-citation advisories** section (`provenance_advisories` over
`SN`/`SR`/`LLR`/`TC`, plus `if_note_advisories` over the IF tier's
`Notes`/`SignalNote`). The pre-existing gating rule — a work-item id or a
process-doc citation in an `SR`/`LLR`/`TC` normative cell under `--strict` —
**keeps its severity exactly**. Nothing that passed before fails now.

**What YOU do — read the findings as a worklist and rewrite each row.**

1. Run `python scripts/trace.py` and read the **Provenance-citation advisories**
   section. Every line names the tier, the row, the cell and the tokens. It is a
   worklist and **not a definition of done**: the detector matches a fixed token
   vocabulary, so a citation frame worded outside it reads clean — read your
   cells, and stop when *they* are right, not when the section goes quiet. (The
   kit's own sweep stopped at the quiet detector and left 33 framed cells behind;
   the next review round found them.)
2. For each one: **drop the citation frame, KEEP the reason.** Where the frame
   wrapped a real argument, restate the durable half as standing prose ("this
   states a structural property, not a throughput claim: no instrument here
   measures speedup"). Where the block has no forward-looking half at all, it was
   a changelog — delete it; git and the log already hold it.
3. **The failure to watch for is deleting the frame and the argument together**,
   leaving a bare assertion. That is the exact failure the rationale rule exists
   to prevent, and it gets likelier now that the frame is forbidden.
4. Move the account to `docs/log.md`. A row that names a *dead* id is worse than
   one that names none: it reads as authority and resolves to nothing.

**The open-question carve-out, and the allow file.** One class of cell must NOT
be swept: the frame that is the **only record of an unresolved tension** — a
contradiction between two rows, an obligation whose carrier is gone, a
provisional label nothing mechanical signs. Stripping those deletes the repo's
only note that the question is open. Declare each one in **`docs/provenance-allow`**,
in the same idiom `docs/need-form-allow` established: one entry per line,
`<ROW-ID> — <reason>` or `<ROW-ID> <Cell> — <reason>`; `#` comments and blank
lines ignored; a line with no ` — ` separator declares nothing (fail-soft in the
loud direction — a malformed entry can only fail to silence a finding). The file
is **not scaffolded** and an absent file declares nothing, so a clean repo carries
none. Each entry should say the row **owes an open-item row at your next review
sitting**; when the ruling lands, the marker and the entry go together. The
allow list is not a second home for provenance — an entry that is only "we like
this citation" is the rule being routed around.

**A licence attribution is not provenance** and stays regardless of any of this.

**This is a wording sweep, not a re-decomposition.** Do not change what a row
means and do not touch `status`. Expect your amendment detectors to fire on every
cell you rewrite — that is correct, and those rows are what your next sitting
reads.

### The flows gate stops matching your document TITLE [since 4e9a5c8a]

*(Anchored at the preceding commit of the same review round; the change lands in
the commit that follows it.)* `check_flows.py` used to select the first heading
whose title *started with* "Runtime flows", at any level. In a doc **named** for
the section — which is how `RUNTIME_FLOWS.template.md` shipped, and what the
architecture-retirement entry above told you to build — the H1 title shadowed the
real section and ran to end-of-file. The gate could not fail: delete your entire
Runtime-flows section and the step stayed green so long as one id-citing mermaid
block survived anywhere in the doc.

**The document title no longer counts as the section.** The first heading in
`docs/runtime-flows.md` is skipped; the section is a matching heading *inside*
the doc (an exact "Runtime flows" wins over a longer "Runtime flows …").

- **Check your `docs/runtime-flows.md` shape.** If its only "Runtime flows"
  heading is line 1, the step now fails with `no "Runtime flows" section
  heading`. Fix: keep line 1 as the document title (name your project in it) and
  add a `## Runtime flows` heading above your first diagram — the shape
  `RUNTIME_FLOWS.template.md` now ships. No diagram content changes.
- **Content outside the section is no longer scanned.** Ids cited in an intro or
  a neighboring section are neither counted nor validated now (they never should
  have been). If a diagram relied on the doc-wide sweep to look green, move it
  under the section, where it belongs.
- This is a **hard fail at the DevStg-Tests bar** — unchanged severity, only the
  selection rule moved. A repo below that bar pays nothing.

### Your pre-commit hook gains a `staged-divergence` step [since 4b8f9ab4]

*(Anchored at the preceding commit; the change lands in the commit that follows
it.)* Every freshness step your hook runs — `okf`, `trajectory-map`,
`status-map`, `open-items`, `derived-gate`, `approval-fresh`, `skills-sync`,
`skills-index`, `prompt-catalog` — regenerates in memory and byte-compares
against the **working tree**. None of them has any concept of the index. So an
author who regenerates a stale artifact and forgets to `git add` it gets an
honest green over a commit that still carries the stale bytes. That is not
hypothetical: it happened in the kit's own history and was found only by an
adversarial re-measurement.

**The floor batch is one step longer.** `check.py --run-steps …` now ends in
`,staged-divergence`, and the step reports every declared `[generated]` artifact
that is modified in the worktree but absent from the index.

- **Take the new hook line.** `project-trajectory/hooks/pre-commit` is a
  take-wholesale kit file; if you hand-edited your copy's `--run-steps` list,
  append `staged-divergence` to it. A named-but-unknown step fails every commit,
  so take `check.py` in the same re-sync — the step is built-in there, never a
  `docs/stack.ini` `[step:]` section.
- **It reads YOUR census, so there is nothing to configure.** The artifact list
  comes from your `docs/stack.ini` `[generated]` section (a prefix row ends in
  `/`; a marker-pair row matches the file). A repo that declares no `[generated]`
  artifacts gets a clean SKIP.
- **It cannot block a commit.** Warn-first by ruling — findings print, the exit
  code stays 0. `check.py --staged-divergence --strict` is the promotion path if
  you want the error today; the shipped step does not pass it.
- **It skips cleanly off git** — no git binary, not a checkout, or a root that
  is not the checkout's top level each SKIP with the reason named.
- **What it does NOT catch:** an artifact that was **staged while stale**. The
  freshness gates read the worktree, so a stale blob added to the index passes
  them and passes this. Closing that needs the gates themselves to read the
  staged tree, which is deliberately not this change.
- **The remediation prose changed with it**: the hook's own "then re-commit"
  advice now says to **stage** the regenerated files first. If you carry a local
  variant of that comment, take the correction — it is the half of this gap that
  no mechanism closes.

### The ladder's END STATE: `Modified` RETIRES, `Founded` ARMS [since 2d51f140]

*(Anchored at the signing commit that seeded `docs/archive/last_approved/`; the
change lands in the commit(s) that follow it.)* The spine enum reaches the shape
repo-lock D-9 ruled — **`{Drafted, Approved, Founded}`** — and both halves move in
ONE commit, because the enum must equal the set of values at least one live
predicate recognizes at every commit. It is enforced on the always-on
`--strict-integrity` floor, so an unmigrated `Modified` cell is a hard finding on
your very next commit.

1. **`Modified` is DELETED, and there is no successor VALUE.** It marked
   "approved text that has since been amended". Under the snapshot mechanism an
   amended row STAYS `Approved` and the amendment is caught by DIFFING it against
   its copy in `docs/archive/last_approved/` — for every row, rather than the
   ones somebody remembered to mark. **Migrate your cells before re-syncing:** a
   `Modified` row is one that owes a human read, so rule each one and write
   `Approved` (with `intake.py snapshot` in the same commit), or write `Drafted`
   if you are re-opening it. Do NOT bulk-rewrite them to `Approved` unread —
   that laundering is the exact thing the marker existed to prevent.
2. **`Founded` is LEGAL and COMPUTED.** It means settled AND demonstrated: the
   artifacts the row calls for exist (SRs under an SN, LLR+TC under an SR,
   resolving code under an LLR, a written test under a TC). The four discharge
   computations already shipped; what this step adds is that the word is
   recognized — `is_founded` in `trace.py` and `spine_rules.py` (F5 duplicates,
   both move), a `SPINE_MATURITY` row mapping it ABOVE `Approved`, and every
   blessed-text reader accepting it (`--require-verified`, `spine_stage`'s
   Impl→Release discriminator, the LLR-status advisory's exemption). **No cell
   moves to it in this step**, exactly as it armed for `components.toml`. Nothing
   WRITES it: whether a tool ever should, and whether a hand-authored `Founded`
   is itself an error, is still open (D-9 consequence 2).
3. **THE ONE THAT BITES SILENTLY — the `# basis:` line loses `modified=N`.**
   `spine_rules.py` no longer emits the field. The kit's own `check._BASIS_RE`
   was made to treat it as OPTIONAL in the same commit, so a gate file that still
   carries one keeps the window detector's conclusive arm; **local tooling that
   REQUIRES the field goes blind rather than red.** Grep any consumer of
   `docs/gate`'s basis line for `modified=` first. Regenerating `docs/gate`
   was required regardless, because `--check` compared the line whole (SUPERSEDED — see “`docs/gate` RETIRES” below: the file is DELETED at re-sync, not regenerated).
4. **Two snapshot rules ARM as integrity ERRORS**, on the always-on
   `--strict-integrity` floor plus the pre-commit hook. **UNANCHORED:** a row
   whose live `Status` claims approval-or-above with no copy in the snapshot, or
   a copy that reads below it. **THE MIRROR INVARIANT:** a snapshot file that is
   not byte-identical to its live counterpart in the same commit. Both were
   warn-only before. They stay **vacuous by absence** — a repo that has approved
   nothing pays nothing — so this only bites once you have seeded a snapshot, and
   the fix for both is the same: write text into the live registry and copy it
   with `intake.py snapshot`, never edit the snapshot.
5. **Predicates and sets, if you patched or imported them.** `is_modified` is
   DELETED, not re-keyed, in BOTH `trace.py` and `spine_rules.py`.
   `SPINE_MATURITY` loses its `modified` row and gains `founded`.
   `dispatch._TC_NOT_RED` swaps `modified` for `founded`. `intake._apply_flips`
   REFUSES a located row it cannot move instead of skipping it silently — under
   this ladder its one source state is gone, so the mechanical adjudication flip
   writes nothing pending a ruling on what should replace it.
6. **Overwrite `registries/stakeholder-needs.template.toml`** (its maturity
   header block drops the third value) and re-read `process.md` §4, whose closed
   vocabulary sentence is the one home for this enum.

### Launchers select an interpreter: prefer `.venv`, require 3.11+ [since 27a65c19]

*(Anchored at the preceding commit; the change lands in the commit that follows
it.)* Your `agent-resume.{cmd,sh}` and `scripts/check.{sh,ps1}` used to accept
**any runnable** `python` — the launchers asked "does it run?" and never "is it
the version this harness needs?", and `agent-resume.*` did not look at `.venv`
at all. On a multi-Python workstation that is a broken front door: the kit's
scripts import `tomllib` (3.11+), so an ambient 3.8 first on PATH dies at import
with a valid `./.venv` sitting unused two directories away. Found in the kit's
own repo, where the text-inspecting launcher tests all passed while it happened.

**The policy, identical in all four files.** Candidates in order — `.venv`
(both layouts: `bin/python`, `Scripts/python.exe`), then `python`/`python3`,
then `py -3` on Windows — each probed by RUNNING it twice: `-c "pass"` (does it
run at all? the Microsoft-Store alias stub does not) and then
`sys.version_info >= (3, 11)`. First one that answers both wins; if none does,
the launcher refuses and prints **every rejected candidate with its reason**
rather than a bare "not found" about a python that is plainly there.

- **Take the two `check` launchers wholesale** — `scripts/check.sh` and
  `scripts/check.ps1` are kit-owned thin launchers with nothing of yours in them.
- **The root `agent-resume.*` launchers are the "preserve always" class** (§2.2):
  their EDIT slots are yours. So do NOT overwrite them — port the block instead.
  It is self-contained and sits between the `AGENT_CMD` guard and the engine
  line: copy it from `scripts/agent-resume.template.{cmd,sh}`, keeping your own
  slot values above it untouched. `agent-resume.command` needs no change at all;
  it `exec`s the `.sh` twin and inherits the selection (the template's comment
  now says so).
- **Windows: the `call` in front of the probe and the engine line is load-bearing,
  not style.** Without it `cmd.exe` hands control to a `.cmd`/`.bat` shim python
  (pyenv-win ships exactly that shape) and never returns — the launcher then exits
  silently having done nothing. If you hand-port only part of this entry, port
  that.
- **PowerShell: the probe is `-c "pass"`, never `-c ""`.** PowerShell drops an
  empty string when it builds a native command line, so the empty form arrives as
  a bare `-c` and *every* candidate reads as broken.
- **If your project deliberately targets an older Python**, this floor is the same
  `(3, 11)` your `scripts/setup.{sh,ps1}` and the kit's `agent_common.MIN_PYTHON`
  already assert — lower it in all of them together or not at all.
- **A stale `.venv` no longer wins by merely existing**, which is the half of
  "prefer the venv" that is easy to get wrong: a venv built on an old interpreter
  is rejected with its reason and the launcher falls through to a good PATH
  python, instead of pinning you to the broken one.

### `docs/provenance-allow` entries must NAME an `OI-###` [since 45c65263]

*(Anchored at the preceding commit; the change lands in the commit that follows
it.)* If you carry a `docs/provenance-allow` — the reviewed exception list for
`trace.py`'s citation-frame advisory — its entry grammar gains a **required
field**. An entry now reads `<ROW-ID> <Cell> <token> — OI-###: <reason>`, and the
id is the **first token of the reason** (a position, not a mention: an id further
into the sentence is prose).

- **It is HARD from the first commit**, not warn-first, and it is
  **integrity-class**: an entry with no id, or one naming a row your
  `docs/requirements/open-items.toml` does not have, fails
  `trace.py --strict-integrity` — the always-on floor your pre-commit hook runs.
  A missing field has no false positives, which is the only reason a new rule
  ships hard here.
- **Why:** an allow entry is a DEFERRED DECISION — it says a rule you mechanize
  is knowingly not satisfied. In the kit's own file, 19 entries promised an
  open-item row **in prose** ("owes an open-item row at the sitting") and not one
  of them had one, because the announcement and the queue were two unconnected
  artifacts. The field makes the unrecorded deferral unrepresentable.
- **Migrate in one pass:** for each entry, add the id of the row that carries its
  question, right after the ` — `. If the question has no row yet, file one
  (`Status = "pending"`) — that IS the change.
- **Vacuous if you have no open-items registry**, and it stays that way until you
  scaffold one; the always-on entry below is what tells you to.

### The open-items layer is ALWAYS ON [since 45c65263]

*(Same commit as the entry above.)* The owner decision surface moved out of
`process-options.md` and into always-shipped process (`process.md` §5). Nothing
about the artifacts changed — what changed is that they are no longer optional.

- **Scaffold the registry if you do not carry one:** copy
  `registries/open-items.template.toml` to `docs/requirements/open-items.toml`
  and run `python scripts/gen_open_items.py` once, which writes
  `docs/open-items.html`. A missing view reads as STALE to its own freshness
  gate, so generate it in the same commit.
- **`check_docs.py` S-3 is no longer vacuous without the registry.** Its escape
  used to read "the surface is optional; omit it to opt out"; an absent registry
  is now the finding itself. **Warn-only** — it is never `check_docs`'s exit
  code — so this cannot block you mid-migration.
- **Your session log fragments gain an optional declaration.** A
  `docs/log.d/` fragment may state `Deferred open items: OI-45, OI-46` (or
  `… none — <why>`); `gen_open_items.py --check` verifies each declared id names
  a **pending** row, and reports a **VACUITY** finding when your queue holds zero
  pending rows while allow entries still defer, naming the entries. Both are
  warn-only: the step's exit code stays the freshness verdict.
- **Take `process.md` §5 and the `process-options.md` trajectory section**
  together — the layer's *depth* (why registry-plus-view, the lifecycle, the
  S-1..S-3 lint) stays in the options doc; only the *always-shipped* statement
  moved.
- **What it does NOT buy, stated so the change does not overclaim:** always-on is
  the substrate, never the mechanism. A fresh registry renders "the owner queue
  is empty" perfectly truthfully — which is the failure the three arms above
  exist to catch.
### The `Implements:` harvester tightens — expect the map's third column to EMPTY [since 1bf4e9ef]

*(Anchored at the preceding commit; the change lands in the commit that follows
it.)* `gen_arch_map.py` used to harvest ANY `SN|SR|LLR|TC-###` token out of a
public symbol's docstring or the four comment lines above its `def`. It now
requires the literal `Implements:` token on the same line
(`gen_arch_map.backlink_ids`). **This will look like a regression and is not.**

- **What you will see:** the `Implements` column of your generated MODULE MAP
  goes mostly or entirely blank on the next regeneration. In the kit's own repo
  it dropped from 50 populated symbols to 2 — because 60 of the 62 links it had
  been reporting were never declared by anyone, and 13 named no live registry
  row. A sorting example in a docstring ("SR-9 orders before SR-10") was being
  reported as two requirements that function implements.
- **What to do:** regenerate, look at what is left, and treat the empty column
  as your real starting point. If a symbol genuinely implements a row, write the
  declaration — a line carrying `Implements:` followed by the ids, in the
  docstring or in the four lines above the `def`.
- **The grammar is MARKER-LINE ONLY and does NOT refuse a wrapped list**,
  unlike the `Contracts:` grammar it sits beside. An id pushed onto its own
  continuation line is simply not declared; nothing raises. That asymmetry is
  deliberate (the module docstring states it) — a hard failure over a reflowed
  docstring would break map generation for everyone.
- **If your map is spliced into `AGENTS.md`/`CLAUDE.md`**, this changes a file
  agents read on every session. Regenerate in the same commit so the doc and the
  code agree.

### Reverse back-link coverage: a new `[checks]` dial and a new harness step [since 1bf4e9ef]

*(Same commit as the entry above.)* The other half of the same ruling. The
kit now MEASURES the convention instead of only asserting it, and the shipped
guide states it as a dial rather than an unconditional rule.

- **Add the dial.** `docs/process.toml` gains a seventh `[checks]` key —
  `backlink_coverage_min = 0`. It is the minimum PERCENTAGE of your live LLR
  rows that a literal `Implements:` declaration must name, and `0` is its off
  position. Copy the key and its header comment from
  `process.toml.template`; born there, it has no legacy one-word file, so
  nothing needs migrating and it cannot be double-declared.
- **A new harness step runs it.** `check.py` gains `backlink-coverage`
  (`gen_arch_map.py --backlink-coverage`) at `DevStg-Tests` and `DevStg-Impl`.
  It reports the percentage on every run; below the dial it WARNS, and
  `--strict-backlinks` (which the step passes from `DevStg-Tests` on) turns that
  into a failure. **At `0` it can never fail** — so a straight re-sync changes
  no exit code anywhere.
- **Scope, so the number means what you think:** the surface is
  `docs/stack.ini` `[paths] src` and deliberately NOT `[paths] tests` (an LLR
  that is verified but never built must not score as implemented). The file
  types are `gen_arch_map.BACKLINK_EXTS`, overridable with `--backlink-ext`.
  Widen that list only with care: the denominator is your LLR count, so a wider
  list can only RAISE the score — over-inclusion produces false PASSES.
- **It measures PRESENCE, never correctness.** A back-link naming the wrong
  requirement counts clean. Do not read the percentage as a verification result.
- **Raising the dial is a decision, and only one direction is legitimate:**
  write the declarations, then raise the number to a bar your tree already
  clears. The kit records 50% as the target; it ships at 0 because a bar its own
  author misses by 80x trains readers to silence warnings.
- **Vacuous with no LLR registry**, so a repo that has not scaffolded the design
  tier pays nothing.


### The shared helper package `scripts/kitlib/` [since b94bf58c]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**A new DIRECTORY under `scripts/`, and the first one the kit has ever
shipped.** Owner ruling D-8 ended the rule that every kit script duplicates its
small helpers to stay independently copy-able; the shared behaviours now live
once in `scripts/kitlib/` (`config.py`, `git.py`, `registry.py`, plus
`__init__.py`), and eleven shipped scripts — `bootstrap.py` among them — import
from it.

**What you must do: copy the whole directory.** `kitlib/` is kit-owned, like
every other `scripts/*.py`, so the overwrite rule for kit files applies to it
unchanged. The one thing that differs from every previous script addition is
that a PARTIAL copy is silently broken: the scripts import `kitlib.config` /
`kitlib.git` / `kitlib.registry` by name, so a directory missing one module
ImportErrors on your first check rather than degrading. Copy it whole, then run
`scripts/check.py` — the import resolves through `sys.path[0]`, which is the
script's own directory, so no `PYTHONPATH` or install step is involved.

**If you had edited a kit script's copy of one of these helpers** — a locally
patched `_first_declared_line`, `_utf8_console`, `_git_out`, or the
`docs/work/` spec-folder reader — that edit is on a kit-owned file and the
deviation review in §2 is where it surfaces. Re-apply it to
`scripts/kitlib/<module>.py` rather than to the consumer: the consumer now
holds a one-line re-export, so a patch re-applied there is silently overwritten
at the next re-sync.

**Nothing in your `docs/` changes**, and no registry cell moves. This is a
scripts-only change.


### `kitlib/station.py` — the terminal-outcome vocabulary leaves `integrate.py` [since b9538b26]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**A fifth module in `scripts/kitlib/`, and the same copy-it-whole rule.** The
three terminal lane outcomes (`OUTCOME_DIRS`), the `Bar-Green:` attestation
label, and the "exactly one declared status directory, or none" decision
(`outcome_of`) now live in `scripts/kitlib/station.py`. They used to be defined
in `scripts/integrate.py`, which meant any reader of the vocabulary imported the
merge coordinator to reach it — including the dashboard, a render leaf that
writes nothing.

**If you only overwrite kit files, you need do nothing but include the new
module in the copy.** `integrate.OUTCOME_DIRS` and `integrate.BAR_GREEN` are
still there and still resolve to the same values; they are re-exports now. No
call signature changed and no output changed.

**If you import those names yourself**, prefer `from kitlib.station import
OUTCOME_DIRS` going forward. The re-exports are kept, not deprecated — but a
tool of yours that reaches for the vocabulary should not have to load a merge
coordinator to get it.

**One value-shape note, and it is deliberately compatible.** The outcomes are
now members of a `str` enum (`kitlib.station.Outcome`) rather than bare strings.
Every `==` against `"merged"` / `"cancelled"` / `"partial"`, every f-string,
every `json.dumps` and every sort behaves exactly as before, because the enum
subclasses `str`. Only an identity check (`is "merged"`) or a `type(x) is str`
test would notice, and neither was ever a supported read.

**Nothing in your `docs/` changes**, and no registry cell moves.

### `kitlib/ladder.py` — the eight-rung stage vocabulary gets one home [since f23e6002]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**A sixth module in `scripts/kitlib/`, and the same copy-it-whole rule.** The
`DevStg-*` rung labels, their ladder order, the derived rung count, the
per-rung descriptions and `stage_ord` (the only legal way to compare two
stages) now live in `scripts/kitlib/ladder.py`. They used to be defined in
`scripts/spine_rules.py` and RESTATED as literals in `scripts/agent_common.py`
(pinned equal by a test) and `scripts/traj_status.py` (pinned by nothing at
all), which is three places a reworded or inserted rung had to be edited in
step.

**If you only overwrite kit files, you need do nothing but include the new
module in the copy.** `spine_rules.STAGE_ORDER`, `spine_rules.STAGE_DESC`,
`spine_rules.STAGE_NEEDS` … `spine_rules.STAGE_RELEASE`, `spine_rules.STAGE_OF`
and `spine_rules.stage_ord` are all still there and still resolve to the same
values; they are re-exports now. No call signature changed, no derived value
changed, and `docs/gate`'s `# basis:` line is byte-identical for an unchanged
spine.

**If you import those names yourself**, prefer `from kitlib.ladder import
STAGE_ORDER` going forward. The re-exports are kept, not deprecated — but a
tool of yours that needs the rung vocabulary should not have to load the gate
derivation engine to get it.

**If you have your OWN copy of the rung strings** — a script, a renderer, a
template filter that spells out the eight labels or their descriptions — this
is the moment to delete it and import instead. That is exactly the drift this
change removes inside the kit, and the copy the kit had gone unpinned in a
renderer, where a stale sentence shows up as wrong output rather than as a
failing test.

**One error-message note.** `stage_ord` on an unknown label still raises
`ValueError`; the message now reads `kitlib.ladder: …` where it read
`spine_rules: …`. Only a test asserting on that prefix would notice.

**Nothing in your `docs/` changes**, and no registry cell moves. The bar
vocabulary (`BAR_*`, `docs/gate`'s value itself) is untouched by this entry.

### `docs/stage` + `derive_stage.py` — the effective stage gets its own derived file [since 87bd45dd]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**A new generated artifact, a new script, a new `kitlib` module, and a new
`check.py` step. `docs/gate` is UNCHANGED and still authoritative for everything
that reads it** — the two files run side by side deliberately while the readers
are cut over in a later change. Nothing you have breaks on this entry.

**Copy in, then run once.** Take `scripts/derive_stage.py`,
`scripts/kitlib/stage.py`, the updated `scripts/check.py`, `scripts/trunk_step.py`
and `hooks/pre-commit`, and — if you scaffolded before this entry and have no
`docs/stage` — `stage.template` copied to `docs/stage`. Then:

```
python scripts/derive_stage.py
git add docs/stage
```

**This overrides §1's preserve-classes rule for one path**: `docs/stage` is a
generated cache, so it is REGENERATED, never merged — the same directive
`docs/gate` already carries.

**If you skip the run:** the new `derived-stage` step passes with a note while
`docs/stage` is still the comment-only placeholder (there is nothing for it to be
stale against yet), and FAILS if the file is absent entirely. So a fresh scaffold
is green; a repo that deleted the file is loudly told which command to run. It is
never silently green over a stale record.

**What the file says, and why it is not just `docs/gate` again.** The headline
`stage =` is the EFFECTIVE stage — the rung your SETTLED spine has earned, folded
per phase and floored — where `docs/gate`'s `# basis:` line carried only the raw
live reading. The practical difference: one newly Drafted requirement no longer
drops the reported stage to what a fresh scaffold reads. The honest live value is
still there beside it (`live-stage =`), with the per-phase breakdown and the draft
count, so nothing is hidden — the derived reading is shown BESIDE the honest one,
which is the rule process.md §4 has always stated.

**`fingerprint =` is the part worth knowing about.** It is a SHA-256 over the
LF-normalized content of the declared derivation inputs — your spine registries
and `docs/process.toml`, a list stated once in `kitlib/stage.py`. Any reader
recomputes it and trusts the recorded record only on a match, deriving fresh in
memory otherwise. Consequences for you: the value is correct on a work branch even
though the freshness step stands down there, and it is correct mid-session after
you approve something and before anyone regenerates. Readers never WRITE the file —
regeneration stays `trunk_step.py --regen` and your own explicit run.

**If your registries live in CSV rather than TOML**, nothing changes: the input
list resolves by carrier exactly as the derivation does, and which carrier
answered is part of the fingerprint.

### `check.py` selects AT OR ABOVE the derived stage — the bar axis leaves selection [since 1a7984ea]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: a `gates =` list is no longer
translated on read but refused until the migrator rewrites it, `--stage-cleared`
is refused, and the retired value aliases no longer translate.)*

**THIS ONE CHANGES WHICH CHECKS RUN IN YOUR CI. Read it before you take the
files.** Everything else in this range was additive; this is not.

**The rule.** A step used to run because its `gates=` tag CONTAINED the derived
bar — set membership. It now runs because your repo's stage is **at or above**
the single rung the step declares. `check.py` reads `docs/stage`, not
`docs/gate`, and the three readers it had of the latter (`resolve_gate`,
`window_open`, `product_floor`) are gone.

**What you must expect to start running.** Under the old axis the derived bar
was a MIN over every in-scope row and was CEILINGED at `DevStg-Tests`, so the
steps tagged `{DevStg-Impl}` — **`format`, `lint`, `tests+coverage`, and any
`[step:*]` of your own that took the default** — could not be selected by a
derived value **at all**, on any repo. If your spine is fully decomposed and
settled, they select now. That is the defect this change exists to fix, and the
honest consequence is that a repo whose product checks have been quietly
skipped in CI will go red on the first run. **Run `check.py --list` before you
push** to see the plan you are about to get.

**What can no longer stop running.** Drafting a requirement used to drop the
derived bar to what a fresh scaffold reads, which removed steps; a
compensating "product floor" and a warn-only "advisory tier" existed for that.
The effective stage is derived over your SETTLED spine, so drafting cannot lower
selection at all — for any step, not just the product ones. Both compensating
mechanisms are therefore deleted, and their disappearance costs you nothing: what
they ran warn-only now gates.

**One step changes when it runs rather than whether:** `registry-integrity` was
tagged `{DevStg-Reqs}` alone and now runs at every rung. It is a cheap read-only
pass, and a structurally broken registry is unreadable at every rung.

**Your `[step:*]` sections: `gates =` becomes `from-stage =`.** The new key takes
ONE rung of the eight-stage ladder and means "from here up". Your existing
`gates =` lists keep working and are translated on read, with one notice per run
naming the section — but the translation is not the span floor you might expect:
`gates = DevStg-Tests` becomes `from-stage = DevStg-Impl`, because the
`DevStg-Tests` BAR was only ever reached by a fully decomposed spine, which is
the `DevStg-Impl` RUNG. Migrating by hand means opening that judgement, so prefer
the translation unless you know the step's real prerequisite.

**The flag.** `--stage` is the canonical spelling. `--gate` keeps working
**silently and indefinitely** — it is a flag name your hooks and CI pass
literally. `--stage-cleared` also keeps working but now prints one deprecation
line per run: unlike `--gate` it makes a claim about the axis ("a bar being
cleared") that this change retires. The VALUE spellings are unchanged and the
retired `G1`/`G2`/`G3` and `DevBar-*` aliases still translate with their warning;
what changed is the reading — `DevStg-Tests` now says "the repo is at that rung",
not "that bar must next be cleared".

**Take:** the updated `scripts/check.py`, `scripts/spine_rules.py`,
`scripts/integrate.py`, `ci/check.yml`, `stack.ini.template`, and the `setup.*` /
`check.*` launcher scripts. **`docs/gate` is still generated and still
freshness-gated** — the phase-drop and tier-signal detectors read its committed
history, and it retires in a later entry, not this one.

### Terminal WI history moves to `docs/archive/work/` (WI-504, OI-55 ruled (a)) [since d6818b0b]

`docs/work/{complete,cancelled,partial}/` relocate WHOLE to
`docs/archive/work/{complete,cancelled,partial}/`, one directory deeper — so
`docs/work/` holds only rows still in flight (`draft/`, `queued/`, `active/`,
`deferred/`) and an agent listing the registry meets the frontier, not hundreds
of closed rows. Status stays directory-encoded; nothing about a closed row's
STANDING changed, only its parent directory. `docs/handbacks/` (the per-close
report home) did **not** move — it was never nested under `docs/work/` to begin
with (SR-144's own reasoning: a report living there would be walked by
`spec_files`, raise on its undeclared directory, and be silently skipped by
every reader while its id counted as taken by the mint).

**Readers are taught first, so both roots are honest.**
`kitlib.registry.read_spec_rows` (and, through it, every consumer —
`schedule.py`'s done-set, `check_trajectory.py`'s registry, `agent_common.py`,
`intake.py`'s dedup) unions `docs/work/` and its `spec_roots` archive sibling
into ONE registry; a repo that has not yet moved its own terminal population
still reads correctly, because the union degrades to "whichever root actually
holds the file." Take the updated `scripts/kitlib/registry.py`,
`scripts/check_trajectory.py` (`_head_spec_status_map` now scans both prefixes
so a close INTO the archive is still visible to the staged-registry ratchets),
`scripts/integrate.py` (`branch_outcomes` reads both prefixes, and
`docs/archive/work/` joins `_ADJUDICATION_SURFACES`), and `scripts/intake.py`
(`_terminal_hits` — the by-hand recovery sweep, the disposition-mint arm, the
spot-check arm, and the id-mint's filename sweep all read both roots now).

**Migration recipe, one commit:**

```
mkdir -p docs/archive/work
git mv docs/work/complete   docs/archive/work/complete
git mv docs/work/cancelled  docs/archive/work/cancelled
git mv docs/work/partial    docs/archive/work/partial
```

Then, in the same commit: (1) run the link sweep — every committed doc that
links INTO a moved spec (a log fragment, a review, a README) needs its target
re-pointed one directory deeper; `scripts/spec_move.py`'s
`_rebase_moved_spec_links` / `_relink_inbound_links` primitives do this given
the `(old, new)` path pairs the `git mv`s above produce — and re-run
`check_docs.py --stale` until it is clean; (2) drop a short tombstone
`README.md` into each now-empty `docs/work/{complete,cancelled,partial}/`
pointing at the new home, so a link written against the old path resolves to an
explanation instead of a 404; (3) re-point `docs/orphans-allow`'s
`docs/work/*`-adjacent entry to also cover `docs/archive/work/*` (both stay
declared — the old glob still covers the four open-state directories); (4) if
your repo carries `check_vocab.py`'s `EXEMPT_GLOBS`, the generic
`docs/archive/*` row already covers the new home, so any repo-local
`docs/work/{complete,cancelled,partial}/*` rows are now dead and should be
deleted rather than left pointing at directories that hold only a tombstone.
**Do not rewrite old paths inside `docs/log.md` / `docs/log.d/*` / review
records** — those are historical citations of where a thing lived when the
record was written, not a live index.

**Take:** the updated `scripts/kitlib/registry.py`, `scripts/check_trajectory.py`,
`scripts/integrate.py`, `scripts/intake.py`, `scripts/check.py` (the
doc-navigability `--ignore` list gains `docs/archive/work/*`, mirroring the
existing `docs/work/*` row — a closed spec's body is DATA, not navigable
prose, wherever it lives), `scripts/bootstrap.py` (a **fresh** scaffold ships
the new shape directly — `docs/work/{draft,active,deferred}/` plus
`docs/archive/work/{partial,cancelled,complete}/`, no migration needed), and
`orphans-allow.template` / `work/README.template.md` / `work/WI-000.template.md`.

### The worker brief gains a standing-state clause [since 7507c569]

`prompts/worker.template.md` (kit-owned, no override) gains one Rules bullet:
before spending effort on heavy verification, the worker session starts its
`docs/log.d/<WI-id>-<slug>.md` fragment and lands the spec's own
`## Context`/`## Deliverable` edits in a commit, and keeps both current as the
session continues rather than writing them once at the end. This is prose
only — no new slot, no loop-side change — because the relaunch half already
works off committed branch state: `worker_prompt`'s `diff_block` recomputes
the branch's own accepted-not-yet-reviewed commits fresh at every launch, so a
session killed mid-verification already hands the next one its own diff; the
only gap was that nothing told the worker to make that diff resumable *before*
the long stretch of verification that might kill it. **Take:** the updated
`prompts/worker.template.md` (your repo's copy is kit-owned and gets
overwritten on re-sync the same way the reviewer/critique briefs are — a
locally forked worker brief must reapply this clause by hand) and the
regenerated `prompts/CATALOG.md` (`gen_prompt_catalog.py`, `--check` fails
until you do).

### `check_docs.py` blanks HTML comments before the inline-code strip [since 59f52549]

A lone backtick inside an HTML comment used to open an inline-code span that
swallowed headings for thousands of lines — 226 of one compiled log's 555
headings vanished from the anchor set, and every `#anchor` link into the range
read as broken. Comments are now blanked to a single space before the
inline-code strip (a comment QUOTED inside inline code keeps its backticks).
**Take:** the updated `scripts/check_docs.py` on re-sync; nothing else moves.
The change only widens what resolves — a repo that was green stays green.

### An opencode registry row needs `--dir .` [since 59ab2951]

An ADOPTER-SIDE check, not a file to take: the kit's own
`agents.template.toml` ships no opencode row, but if your `docs/agents.toml`
carries one, `opencode run` resolves its project root by walking UP from the
cwd — from a lane worktree it lands on the MAIN repo and the session reads
the wrong tree (a reviewer drawn on a lane reviewed trunk, live, 2026-08-30).
Add `--dir .` to the row's `cmd_template` (`opencode run --dir . -m {model}
--auto`); the session engine runs every child with `cwd=<worktree>`, so `.`
is always the lane.

### The stall-guard change set: exit 9, the idle deadline, the probe, the relaxed rung, the close rituals, the brief slots [since 959c5996]

A reviewer outage no longer closes finished work `partial` (the 2026-08-30
incident class). Six contract-visible pieces ship together; the scripts and
prompts are kit-owned copies, so a plain re-sync takes them — what needs YOUR
attention:

1. **Exit code 9 (`EXIT_REVIEW_OWED`)** joins the loop's alphabet (appended at
   the end; 10 stays retired). A wrapper of yours that switches on worker exit
   codes must treat 9 as *parked, resumable* — like a crash, never a decided
   outcome.
2. **The launchers gain `AGENT_SESSION_IDLE_TIMEOUT`** (default 900 s; blank =
   engine default, 0 disables) beside `AGENT_SESSION_TIMEOUT`, passed as
   `--session-idle-timeout`. The launchers are near-verbatim copies — re-take
   them, or add the slot + flag to your edited copy by hand (structural parity
   is what `test_dogfood_sync` pins in the kit repo). An unedited launcher
   still gets the engine default: silent hangs are killed ~15 min after their
   last output line instead of at the wall.
3. **The reviewer brief carries three slots now** — `{verdict}`, `{trunk}`,
   `{process_doc}` — rendered by the loop. A `--prompt-map` override file of
   yours keeps working (missing slots render unchanged), but consider adopting
   the new reading-scope text: three-dot diff against the current trunk with
   telemetry/generated exclusions, summary-only harness reads.
4. **The worker and adjudicate-disposition briefs state the close ritual**
   (Deliverable before Context, specref cleared, `spec_move.py`, the `WI:`
   trailer; the adjudicator closes its OWN row). Without it, a mechanized lane
   parks its finished spec in `active/` forever.
5. **`integrate` unload sheds the loop's own `out/run-logs/` streams and the
   `out/review-owed` marker** as declared residue (their clipped copies are
   tracked under `docs/iteration/`). If you relied on the unload refusing over
   a session stream, that refusal is gone — anything else in the worktree
   still refuses by name.
6. The same-family review fallback is legal AND recorded (`-relaxed` verdict
   filename, `heterogeneity: relaxed` telemetry); a single-family roster was
   always same-family — now it says so. The 30 s liveness probe runs only on
   routes that already failed this run.

### The `blockref` vocabulary retires; the hold-by-rename ban is mechanized [since a024e766]

(Anchored at the preceding kit commit — the WI-553 change lands just after it,
so there is no merge SHA to name yet.)

Two kit-owned changes, both taken by a plain re-sync of the scripts; what needs
YOUR attention is one schema column and one new check.

1. **The `BlockRef` column leaves the WI registry schema.** It fed
   `pending.blocked_pending` — a "blocked" owner-surface line derived from a
   `queued/` spec carrying a `blockref` — but nothing has PRODUCED one since a
   stopped lane began closing to the terminal `partial/` (LLR-161), so OI-70
   retired the field, the canonical column (`kitlib.registry.WI_COLUMNS`), and
   the derivations that read it. The loaders are TOLERANT: a registry still
   carrying a `BlockRef` column reads clean (the column is ignored), so this
   migration is optional — drop the column from
   `docs/requirements/work-items.csv` (and any folder-spec `blockref`
   frontmatter key) at your convenience. The `blocked` STATUS word survives in
   the lifecycle vocabulary; nothing mints it now. Distinct and UNCHANGED: the
   `Blocked-WI:` / `BlockRef:` git COMMIT TRAILERS a worker uses to signal a
   block are a different instrument and stay live.

2. **A new harness check reports a ref-less active claim.** `check_trajectory`
   now names any `docs/work/active/<branch>/` claim directory with no matching
   `refs/heads/<branch>` — the signature of a hold-by-rename, which OI-70 BANS
   (a lane must close PARTIAL, never park by renaming its ref). WARN at the
   commit bar, ERROR under `--strict` (the DevStg-Impl gate); silent off-git. If
   your repo carries a stranded active claim, close it partial or delete the
   directory.

### Resumed-worker evidence, coordinator restart and invocation accounting [since 22b21b06]

Stop running coordinators before updating the kit-owned scripts. Take
`agent_common.py`, `agent_loop.py`, `agent_session.py`, `dispatch.py`,
`integrate.py` and `plan_runner.py` together from the target kit revision;
the shared claim and session boundaries changed together.

- **Restart behavior:** a running worker detects that its Python sources moved
  and exits 11 before another session. The dispatcher stops admission, drains
  running children and preserves their branches for an operator restart.
  Invoke the launcher again to load the updated code. Custom wrappers must
  preserve exit 11 as a restart request rather than treating it as a work-item
  completion or partial close. No automatic relaunch was added.
- **Resume evidence:** keep the existing Git claim commits and their
  queued-to-active moves. The worker now resolves that durable boundary from
  first-parent history, including when the primary checkout is the lane itself.
  Unreadable claim history refuses to proceed; genuinely unclaimed/manual
  assignments retain their previous fallback. Do not squash away an active
  lane's claim history during the upgrade.
- **Session records:** worker, planner, recovery-probe and interactive launches
  use the existing `docs/iteration` carrier. Standalone records use `call_`
  filenames and do not advance worker numbering or route rotation. Custom
  readers should consume the metadata header through `# ---`, preserve unknown
  usage as unknown, and treat escaped CR/LF in header values as display text.
  Provider session IDs may repeat across distinct invocation IDs; raw counters
  with unknown scope must not be summed. Interactive stdio remains attached,
  so its records contain timing/exit metadata with unavailable usage.

Preserve historical logs and project-owned configuration. The meta-repo's
additive smoke station is a local `docs/stack.ini` setting, not a new shipped
template step. This update requires no new dependency or registry conversion.

### Parent-need hats, parsed dependency edits and prompt-catalog delivery [since 77612fb2]

Use the target kit's bootstrap for the add-only step, then take the changed
kit-owned scripts together: `plan_briefs.py`, `plan_runner.py`, `intake.py`,
`agent_loop.py`, `gen_trajectory.py` and the newly shipped
`gen_prompt_catalog.py`. Stop/restart running coordinators as described in the
preceding entry; preserve current claims and Git history.

- Parent-need hat selection now follows explicit SR references and canonical
  stakeholder-need SpecRef anchors through the existing carrier readers. Keep
  project-owned hats and tags, and repair invalid declared references through
  ordinary authoring. Absence of a roster retains the opt-out behavior.
- Dependency replacement reads the parsed TOML array and preserves surrounding
  source and CRLF. A source edit it cannot locate refuses before mint effects;
  CR-only source is explicitly unsupported by this edit path. No queue rewrite
  or destructive cleanup is an upgrade step.
- Take the changed worker/reviewer prompt templates and regenerate the existing
  catalog with `python scripts/gen_prompt_catalog.py`. Fresh scaffolds now
  receive both the generator and initial catalog; an existing catalog requires
  the explicit regeneration in §1.3.
- Regenerate process docs and materialize skills through the existing procedure.
  The ordinary change-intake route now distinguishes an unsuitable LLR design
  from a violated sound design or a changed stakeholder obligation. Changed
  child content still owes its applicable re-attestation.

Review the expanded seed-hat questions against the adopter's own vision using
[the canonical revalidation method](skills/spine-authoring/SKILL.md#at-adoption-or-a-material-project-change).
Preserve custom hats and needs; do not copy this meta-repo's O1–O6 or its new
SR/TC rows into the adopter. A missing outcome may warrant an SN proposal; a
sound need may need an affected SR rederivation. No-semantic-impact upgrades
record that conclusion with its reason. Text status retains its existing CLI
while avoiding renderer imports; full HTML and test cadence remain in force.
No new dependency, runtime cutover, capability removal or approval is implied.

### Launchers relaunch on restart, the worker base rule, and registry-row SpecRefs [since f16e39ff]

Take `agent_common.py`, `agent_session.py`, `check_trajectory.py`,
`kitlib/spine.py` and both launcher templates together; stop running
coordinators first, as the two preceding entries describe.

- **Restart behavior, revised:** the shipped launchers now relaunch the
  coordinator when it exits 11, bounded at 50 relaunches, so a walk-away run
  survives an integration that touched the kit's own scripts. The coordinator
  still stops admission, drains and preserves branches exactly as before; the
  relaunch lives one level up. Re-take `agent-resume.sh` / `agent-resume.cmd`
  from the templates (or copy the `engine()` loop / `:again` block into a
  custom wrapper, keeping exit 11 as a restart request). The preceding entry's
  "no automatic relaunch" sentence is superseded.
- **Worker base rule:** a lane in a linked worktree keeps `merge-base(trunk,
  HEAD)` as its evidence base; the durable claim commit is used only when the
  primary checkout itself sits on the lane branch. If you scripted around the
  claim-first rule of the preceding entry (e.g. `--base` overrides after a
  trunk merge into a lane), drop the workaround.
- **Code-drift scan:** non-regular `*.py` entries (an editor's dangling lock
  symlink, a directory named `x.py`) no longer crash kit entry points at
  import; a failed launch capture prints one warning and disables the restart
  check for that process instead of restarting on every poll.
- **R-E SpecRefs on TOML registries:** a `#fragment` on a registry carrier
  (`docs/requirements/*.toml`, `docs/test/test-cases.toml`) must be a bare row
  id (`#SN-12`); the table-path spelling (`#need.SN-12`) is now a finding that
  names the accepted form, and an unknown id is a finding. WARN at the commit
  bar, ERROR under `--strict`. Fix any such SpecRef in `docs/work/` before the
  next strict gate; the dual-plan composer already refused them at draw time.
- **Session records:** a `KeyboardInterrupt` in an attached interactive
  sitting persists its `call_` log with `outcome: INTERRUPTED`, filled
  `wall-secs`/`ended-at` and `usage-status: unavailable`, then re-raises.

No registry conversion, dependency, policy dial or approval is part of this
entry.

### Renderer package, canonical need references and review-record guidance [since cde260dd]

**What changed.** The dashboard emitters now live in `scripts/rendering/`.
`gen_trajectory.py` remains the command and supported import facade, including
its existing re-exports. Direct `--status` execution reads `traj_status` and the
shared in-memory `traj_display` snapshot without importing HTML. The snapshot
is not another file or authored registry. Text and HTML output contracts remain
unchanged; core parser/status/pending tests can run with the renderer package
physically absent.

The follow-up to the preceding repair also refuses coordinator startup with
preflight exit 2 when its launch source fingerprint cannot be captured. Generic
script imports still survive the warning; an unattended run cannot silently
lose code-drift detection. This is not exit 11 and does not trigger the
launchers' bounded restart loop.

H1 and R-E now share canonical need-carrier spelling through `spine_carrier`,
using native path semantics for whitespace and lexical components. An empty
needs registry has zero valid row IDs; malformed needs refuse. The preceding
entry's inferred row-ID check for arbitrary nested TOML is withdrawn: exact
row-ID validation applies to the canonical stakeholder-needs carrier, while
every other TOML SpecRef target retains its earlier path-only behavior, without
fragment or row-ID validation.
Nested configuration tables are not inferred to be registry rows. There is no
carrier conversion or new schema to apply.

**What to do.** Apply every entry in your recorded upgrade range; this entry
describes only its own commit. Run the target kit's `bootstrap.py --dest <repo>`
add-only to create newly mapped files, then refresh existing kit-owned files
through the deviation review. `bootstrap.py` itself is target-kit tooling,
not a file copied into the adopter. Refresh the `scripts/` set coherently:
`agent_common.py`, `agent_loop.py`, `check_trajectory.py`, `plan_briefs.py`,
`spine_carrier.py`, `kitlib/spine.py`, `gen_trajectory.py`, `traj_status.py`,
`traj_display.py`, `traj_parse.py`, and `rendering/__init__.py` plus all five
`rendering/traj_{context,graph,panels,render,views}.py` emitters. Exclude caches.
The bootstrap manifest ships these paths to fresh scaffolds; ordinary add-only
resync neither overwrites existing files nor removes old ones. If the upgrade
range crosses the preceding launcher-restart entry, update `agent-resume.sh`
and `agent-resume.cmd` from their target templates alongside the runner too.

1. Preserve project-owned edits and history through §2's deviation review.
   Compare any customized emitters before moving their edits into the package.
2. Review and merge project-owned LLR Module pointers, interface requestor
   paths and private imports that named the moved emitters. Preserve the filled
   registries, hats and README vision rather than replacing them with this
   meta-repo's copies. Review equivalents of IF-052/083/093/094 for the moved
   requestors and IF-011 for the facade's existing `--status --check` stale exit 1.
   Keep unchanged behavioral obligations and their approvals; a meaningful design amendment still owes its own review.
   Attribute the package initializer and shared display reader to the existing
   dashboard component where that is the adopter's design.
3. With both the package and facade copied, run normal HTML generation and
   `gen_trajectory.py --status --check`, generating status first if stale. After
   references have been reconciled and these commands pass, remove the
   five obsolete kit-owned root modules: `traj_context.py`, `traj_graph.py`,
   `traj_panels.py`, `traj_render.py`, and `traj_views.py`. Keep root
   `traj_parse.py`, `traj_status.py`, `traj_display.py` and the facade. Retain
   facade re-exports until a separately decided compatibility window closes.
4. Regenerate the declared dashboard, status, component and reference surfaces;
   rerun normal HTML generation, `gen_trajectory.py --status --check`, trace and
   the adopter's declared full enabled-capability bar. Review the result before
   restarting an old coordinator with the new code. No live state conversion,
   policy change or automatic unpause is part of this upgrade.

Refresh `docs/process-options.md` from the kit's `PROCESS_OPTIONS.md`, the
critique/reviewer/dual-plan-planner prompts and the canonical `spine-authoring`
skill, then regenerate the existing prompt catalogue and skill fan-out.
The guidance records fresh non-author Critique identity, intent-derived rubric
anchors, a requirement/interface counterpart decision and the proportionality
stopping reason in existing records. Attended calls can return the record
through their invoking route; unattended calls retain their assigned verdict
and commit contract. Follow the skill's adopter revalidation method to reassess
hats against the project's vision and consider missing needs or affected SR
rederivation. Do not copy this meta-repo's OI-85 approval snapshot, need wording
or project-specific roster into an adopter.

The meta-repo's `scripts/check_changed.py` is local test-selection assistance,
not shipped kit machinery. It keeps CI and phase-close Full unchanged, and
never labels a selected run as Full. No Worktrunk dependency or replacement
runner is introduced by this slice.

## 4. Translation helper — concept renames

A rename reads to a diff as an unrelated deletion plus an unrelated addition, which
is exactly the class that bit a real adopter (a silently renamed public function
broke their imports). These are the renames the kit has shipped, each anchored the
same way. Grep your **own** prose, scripts, CI, hooks and registry cells for the
left-hand spelling.

### `UN-###` → `SN-###`; `read_user_needs` → `read_stakeholder_needs` [since 3ea00aa5]

User Need → Stakeholder Need, prefix only (numbers preserved). The function rename
is the import-breaking half — see the UN → SN entry in §3.

### `Track` → `Workstream` (work-item grouping) [since 73313e69]

"Track" now means only the parallel-execution lane. The legacy header is still
read, so this is a rename-when-convenient, not a break.

### `modules.csv` / `MOD-###` → `repos.csv` / `REPO-###` [since 7f8cdc56]

The multi-repo delegation registry names repos, not components. Legacy file + ids
still read; both may coexist mid-migration.

### `Campaign` (the per-WI grouping column) → deleted [since 1cc8d636]

The roadmap is binned `phase ⊃ workstream ⊃ work-item`. A leftover column is
ignored (read by name, no vocabulary rule), so nothing breaks — but your prose and
dashboards should stop saying it.

### `docs/trajectory.html` → `PROJECT_STATE.html` (repo root) [since 3e56f7ce]

Step name (`trajectory-map`) unchanged; the path it checks moved.

### `docs/open-items.md` → `docs/requirements/open-items.toml` + `docs/open-items.html` [since 41b228a5]

Source and view split: one is the registry you edit, the other is generated.

### `agent_dispatch.py` → `integrate.py` (+ the drive loop) [since 31ad569d]

The v4 dispatcher's job splits into claim/integrate on one side and the drive loop
on the other; the module name does not survive.

### `retired` → `cancelled`; `disposition = "retired"` → the directory [since 88db58af]

The work-item terminal state is respelled and moves into its own directory; the
frontmatter key is deleted, not renamed.

### `scripts/drive.py` → `scripts/dispatch.py` (+ `scripts/lane.py`) [since 81cac0e1]

Delete your old `drive.py`: `agent_loop` imports `dispatch`, so the stale file
shadows nothing and drifts silently.

### `G0|G1|G2|G3|G-Release|G-Final` → the stage ladder [since 08c985cb]

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: no reader accepts the
left-hand column as an alias now; that entry gives the stage each tag means as a
`check.py` value.)*

The tags retire; the traceability survives. Grep your own prose, scripts, CI,
hooks and registry cells for the left-hand spelling — **as a whole-word TAG, not
as the word "gate"**, which survives wherever it means a check that can fail
(`docs/gate`, `spine_rules.py`, `--gate`, "the freshness gate" all stay).

| retired tag | now | what it names |
|---|---|---|
| `G1` | `DevStg-Reqs` | the bar certifying `DevStg-Needs` … `DevStg-Reqs` |
| `G2` | `DevStg-Tests` | the bar certifying `DevStg-Arch` … `DevStg-Tests` |
| `G3` | `DevStg-Impl` | the bar certifying `DevStg-Impl` |
| `G0` | `DevStg-Below` | the internal below-the-floor sentinel — never a bar |
| `G-Release` | `DevStg-Release` | the release-readiness **rung** (never a mechanized bar) |
| `G-Final` | the owner's final read | the `final_review` dial, which is its own axis |
| `[phase]-[g1]` / `-[g2]` | `[phase]-[reqs]` / `-[tests]` | the phase-anchor archetype for NEW titles only |
| `## Gate Sign-offs` | `## Sittings` | code-pinned; each row now names a rung RANGE |

Every reader accepts the left-hand column as an alias, so this is a
convert-at-your-pace rename — with two exceptions that are **not** aliased:
`docs/gate`'s own contents (regenerate it) and a stage value in a basis line
(same regenerate). Full recipe: the §3 entry above.

### Requirement quality: the eight characteristics + the EARS pattern [since ed1d4863]

`docs/process.md` §3 now states the quality bar it previously only gated: the
eight characteristics (necessary, singular, unambiguous, complete, verifiable,
feasible, conforming, traceable) and the five **EARS** statement patterns, with
the condition fronted (`When` / `While` / `If … then` / `Where`, or a bare
subject for the ubiquitous case).

**Nothing in your registry breaks.** The new `trace.py` rule
(`ears_advisories`) is **warn-only under every flag** and reads only the OPENING
of an SR `requirement` cell, reporting a condition dressed in some other keyword
("Before …", "During …", "For …"). Take the file, run `trace.py`, and treat the
new report section as a worklist rather than a gate. The gating form rules are
unchanged.

If you keep a customized `registries/system-requirements.template.toml`, its
`-000` example row's `requirement` value is now the EARS grammar itself — a
kit-owned teaching cell worth taking, but a no-op if you deleted the example row
on your first real entry, as intended.

### The `DevBar-*` prefix retires — ONE vocabulary, the verb carries the axis [since 7ccbd3a6]

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: "Nothing breaks at the
re-sync" no longer holds. No reader accepts a retired spelling as an alias, and
the flag `--stage-cleared` is refused; `--gate` stays.)*

**The `DevBar-` prefix is gone.** A repo is **IN** a stage and **CLEARS** a
stage, and the same `DevStg-` token names both readings — what tells them apart
is the sentence around the token, never a second spelling. The three clearable
rungs are a strict subset of the eight.

**The mapping is NOT a prefix swap. Read the third row twice:**

| retired | now | why |
|---|---|---|
| `DevBar-Reqs` | `DevStg-Reqs` | 1:1 |
| `DevBar-Tests` | `DevStg-Tests` | 1:1 |
| `DevBar-Release` | **`DevStg-Impl`** | **not 1:1.** That bar always certified the **Impl** rung — `DevStg-Release` sits outside the derived range entirely (no value runs it). The old pair sat three letters apart meaning a strictness level and a per-release milestone; that trap is what the rename removes. |
| `DevBar-Below` | `DevStg-Below` | 1:1 (still the internal sentinel, still not a stage anyone is in) |

**Nothing breaks at the re-sync.** All four retired spellings are accepted as
read-side aliases wherever a value arrives — `check.py`'s flag, `docs/stack.ini`
`gates=`, a WI's `bar:` frontmatter — exactly as the `G1`/`G2`/`G3` tags have
been. `DevBar-Release` resolves to `DevStg-Impl` through that table, so an
un-migrated hook keeps selecting the same steps it always did.

**The flag renamed too: `--gate` → `--stage-cleared`.** The value is now a stage
token, so the flag has to say which reading it means — the stage being *cleared*,
not the stage in work. **`--gate` is still accepted, silently and indefinitely**:
it is a string your hooks, CI and launchers pass literally, and the word "gate"
was never retired where it means a check that can fail. `docs/gate` and
`spine_rules.py` **keep their names** for the same reason.

**What to do:** take the kit-owned scripts wholesale, then `grep -rn 'DevBar-'`
your own prose, `docs/stack.ini` and CI. Convert at your pace — and if you keep
a hand-written `docs/gate`, note that it regenerates: `python
scripts/spine_rules.py`. `scripts/check_vocab.py` now refuses the prefix in
authored files (warn-first, `--strict` gates), with your history, archives and
attestation quotes carved out as always — a record of what happened is not
rewritten.

### The `13v` waiver token → `recorded waiver: <reason>` [since 4e9a5c8a]

**If any of your rows carry `13v`, rewrite them.** The waiver marker that
clears the one-`shall` valve and the artifact-naming valve used to be the bare
token `13v`. That token was a **decision id** — it named this kit's own log
decision `2026-08-13v` — so the marker mandated into your reason cell was
exactly the kind of citation the provenance rule bans from that cell, and it
pointed at a ruling no adopter can read.

| retired | now |
|---|---|
| `13v` | `recorded waiver: <reason>` |

**This is a breaking change for your rows, not just for the kit's prose.** The
artifact-naming advisory recognizes only the new marker, so a row still
carrying `13v` loses its waiver and the advisory returns. Rewrite each one as
`recorded waiver: <reason>` in the tier's reason cell — `Rationale` at SR,
`why` at SN — keeping the reason itself, which is the part that was always
load-bearing. The colon is part of the marker: it is what separates a declared
valve from prose *about* a waiver, and in this repo two of the only two live
`13v` hits turned out to be prose saying the waiver was already spent.

---

### The shipped docs catch up to the enforced maturity field [since c5e19720]

**No row of yours changes; the DOCS that taught you how to author them do.**
The IF and frame tiers' one maturity field has been `Status`, valued
`Drafted` | `Approved`, since the 2026-08-17 registry status unification — but
`INTERFACES.template.md`, `PROCESS.md` §8, `MULTI_REPO.md`, `EXAMPLE.md`,
`KICKOFF_PROMPT.md` and the release checklist still documented the transitional
`Approval` column with lower-case `draft`/`approved`, and `INTERFACES.template.md`
documented a column its own worked example did not use.

| retired in the prose | now |
|---|---|
| `Approval` column | `Status` |
| `draft` · `approved` | `Drafted` · `Approved` |
| `Stable` interface (release checklist) | `Approved` interface |

**What to do.** If you copied `INTERFACES.template.md` or `EXAMPLE.md` into your
own docs and edited them, re-read the `Status` row against your registry: the
checker has always enforced `Drafted`/`Approved` here, so a row you authored
from the old prose is already failing `--strict-integrity` and the doc was the
only thing telling you otherwise. `Founded` is **not applicable** to these
tiers and never will be — it means settled *and demonstrated*, while an
approval says only that the seam is agreed.

**The kit now pins this rather than re-sweeping it.** `tests/` carries one
cross-document contract test that reads `trace.ENUM_FIELDS` — the same dict the
integrity floor reads — and fails when an instructing surface teaches a value
the enum no longer carries. Ten hand-maintained copies of one vocabulary is what
produced this entry; a rename now breaks a test instead of rotting a doc.

### The spec-of-record's new-seam row and its retired checker arm [since c5e19720]

**If your specs cite `Status=Proposed` seams, the value was never legal.**
`specs/README.template.md` and `specs/WI-000.template.md` instructed you to file
a new seam as a `Status=Proposed` row; no version of the IF schema has carried
`Proposed`. File it `Status=Drafted`. The `IF-045 (Proposed)` notation *on the
citation line* is unaffected — that is the spec's own shorthand for "this row is
being minted by this filing", not a registry value, and `plan_coverage.py` still
reads it.

**And the rationale check is gone, which those templates still promised.**
`check_trajectory.spec_interface_findings` verifies that your `## Interfaces`
citations **resolve** — nothing more. The forced nearest-existing-IF rationale
arm retired with its arming input (`Stability = Experimental`) at WI-442 and was
deliberately not re-keyed: on this repo's registry the obvious re-key would have
armed 113 rows instead of 5, at ERROR severity under `--strict`. Rationale
presence is now reviewer-tier alongside rationale honesty
(`docs/rubrics/spec-interface-hygiene.md`). If you relied on that check, the
rubric is where the obligation lives.

### Skill-copy wording: commit subjects and the standing rules [since c5e19720]

**Kit-owned files — overwrite them and move on.** The `session-protocol` skill
now states both live commit-subject forms (`WI-<n>:` for a session executing one
work item, `<category>:` for sittings, sweeps, merges and reviews) instead of
only the first, and carries a **Standing rules** subsection relocated out of the
forward-only `status.md`. The `registry-hygiene` skill's DevStg-Impl line names
the `--require-verified` flag instead of a bare "+ Verified", which folded into
`Approved` at the status unification. Nothing enforces the commit form; it is
stated once so a log carrying both stops reading as two conventions.

### The `last_approved` snapshot gains an AUTHORITY GATE (`--approves`) [since 46616726]

**Kit-owned files — overwrite them and move on:** `scripts/baseline_snapshot.py`,
`scripts/intake.py`. **What changes for you:** `intake.py snapshot` used to copy
whatever was in the tree, every time. It now REFUSES a refresh that would absorb
APPROVED text into `docs/archive/last_approved/` unless one of three things is
true — the copy absorbs nothing approved (a `Module`/`CodeSymbol`/`TestRefs` or
ref-pointer refresh, the common case, unchanged and free); a `Status` cell moved
in the same registry (amend-plus-flip IS approval); or you pass
`--approves <ref>` naming the sitting, log fragment or commit that ruled the
cells, which is recorded into the snapshot's prose stamp
(`docs/archive/last_approved/README.md`, created if you have none).

**Why:** an adversarial round executed the hole end to end. Creating the record
was guarded (`--seed`) and REWRITING it was not, so a two-commit path — amend an
Approved requirement, then refresh — re-blessed the amendment with every check
green and the drift absorbed into the baseline. **What you must do:** nothing,
unless your sitting ritual amends approved text without moving its `Status`. If
it does, add `--approves` to that one command; the refusal names the rows and
the cells, so you will not have to guess which case you are in.

### The mirror invariant reaches COMMITTED state [since 46616726]

**Kit-owned files — overwrite them and move on:** `scripts/check_trajectory.py`,
`scripts/trace.py`. **What changes for you:** `trace.py --strict-integrity` — the
always-on floor your pre-commit hook runs — now also compares every file under
`docs/archive/last_approved/` against its live counterpart **at the commit that
last wrote it**, not just at the staged commit. A forged or stale snapshot that
LANDED (hooks bypassed, or a commit made outside them) now reds every subsequent
run instead of being invisible after the fact.

**It cannot fire on a pending amendment**, and that is deliberate: the comparison
is pinned to the snapshot's own writing commit, so live moving ahead — the lag
that IS the signal — stays silent. Two `git` invocations per run; silent off git
and for an untracked snapshot. **What you must do:** run
`trace.py --strict-integrity` once after syncing. If it reds with a LANDED
divergence, your record and your registries disagreed at some past commit — the
finding names the file and the commit; re-copy in a reviewed commit
(`intake.py snapshot --approves <ref>`) or restore the copy that was blessed.

### `backlink_coverage_min`: where the step actually runs [since 46616726]

**Kit-owned file — overwrite it and move on:** `process.toml.template`. **What
changes for you:** prose only, and it corrects a false statement. The `[checks]
backlink_coverage_min` header claimed the check "WARNS at a plain run and FAILS
from DevStg-Tests on". The first half was never true: `check.py`'s
`backlink-coverage` step exists from DevStg-Tests on and **not below**, so a
plain run does not warn — it does not run the step. The same block now also
carries the measurement's one caveat (the scan applies no position restriction,
so a spine id in a string literal counts as a carrier — an error that can only
RAISE your score, never lower it). Your `docs/process.toml` VALUE is yours; only
the kit's commentary moved.

### Product checks no longer fall when you draft a requirement [since aa46953e]

*(Anchored at the PRECEDING commit — this entry ships with the change itself.)*

**Kit-owned file — overwrite it and move on:** `scripts/check.py`. **What
changes for you:** a repo whose spine is mature can no longer lose its
**product-layer** checks by adding one `Drafted` row.

The derived bar is a MIN over every in-scope spine row, so one ordinary draft
requirement drops it to what a fresh scaffold shows — and `ci/check.yml` runs
`check.py` at exactly that value on every push and pull request. Product checks
were riding that same number, so *planning work suspended regression detection
for already-built code*. Now `check.py` selects product-layer steps at
`max(derived bar, ex-draft)`, where `ex-draft` is the same arithmetic with the
pending rows removed — already on your `docs/gate` `# basis:` line. Maturity
checks are untouched: they still fall with the bar, because that fall is the
new-phase signal.

**Which steps this covers:** everything at `layer = product` — `[product]`
format/lint/test plus each `[step:*]` you declared as product. Process-layer
steps are unaffected.

**In practice today that is your declared steps only, and the honest form of
the sentence above says so** (corrected 2026-08-21). The floor engages at one
bar, `DevStg-Tests` — `ex-draft` can never exceed it while `spine_rules`'s
release ceiling stands — and it selects by MEMBERSHIP, while `[product]`
format/lint/test are tagged `{DevStg-Impl}` only. So the floor cannot reach
those three, and it holds nothing at all unless you have written both
`gates = DevStg-Tests` and `layer = product` into a `[step:*]`. Whether the
three built-ins should be reachable is a live owner question (`OI-51` in the
kit's own registry); until it is ruled, do not read this entry as covering
them, and do not expect the red the next paragraph describes unless you have
declared such a step.

**What you may notice:** if you have a `[step:*] layer = product` declared at or
below the bar your approved rows have earned, it now **gates** during a draft
window where it previously ran advisory (warn-only) or not at all. If that step
has been failing quietly, your first push after this re-sync reds. That is the
change working: the failure was already there, and the exit code was not
reporting it. There is deliberately no dial to switch the floor off.

**Nothing in your `docs/` changes.** No registry cell moves and no regeneration
is needed; a `docs/gate` written before the `ex-draft=` field existed simply got
no floor (the floor abstained rather than guessing) until the next regeneration
(SUPERSEDED — see “`docs/gate` RETIRES” below: the file is DELETED at re-sync, not regenerated).

### The derived-requirement LABEL becomes a cell: `Hat-Refs` on SR and LLR [since 046843eb]

*(Anchored at the PRECEDING commit — this entry ships with the change itself.)*

**Kit-owned files — overwrite them and move on:** `scripts/spine_carrier.py`,
`scripts/migrate_carrier.py`, `scripts/trace.py`, `scripts/check_trajectory.py`,
`PROCESS.md`, `skills/spine-authoring/SKILL.md`, and the two `-000` example rows
in `registries/system-requirements.template.toml` +
`registries/low-level-requirements.template.toml`.

**What changes for you:** the SR and LLR tiers gain one **optional** key,
`hat_refs` (column `Hat-Refs`) — a typed array of **hat roster NAMES**
(`["SECURITY", "MAINTAINER"]`) naming the declared perspectives in
`docs/requirements/hats.toml` that a row's content is attributable to. `PROCESS.md`
and the `spine-authoring` skill used to tell you to record a derived
requirement's deriving hat as a **prose label in `Rationale`**. That instruction
is retired: a prose label resolves against nothing, so no check could tell a live
hat from one you deleted last month. The cell replaces it.

**Nothing you have already written breaks.** The key is optional at every tier
that declares it, and an **absent cell means NOT RECORDED — never "no
perspective applied"**, so nothing reads a blank as a claim. Concretely:

- **A `Hat-Refs` naming a hat your roster does not declare is a hard finding**
  under `trace.py --strict` (class `hat`), in the same class as an SR citing a
  deleted SN. This is the arm that stops the cell rotting when you retire a hat.
- **Coverage is warn-only, permanently.** `trace.py` reports ONE advisory line
  counting the rows with no `Hat-Refs`, plus one naming hats no row is
  attributable to. Neither ever gates. A repo that adopts the key and fills
  nothing stays green.
- **Deleted your `docs/requirements/hats.toml`?** The whole check is vacuous —
  absence is opt-out for the hats layer, so there is no name a row could fail to
  cite. Nothing to do.

**The one rule worth reading before you fill any LLR cell:** an LLR's `hat_refs`
carries **only what its own design decomposition raised — never a copy of its
parent SR's**. A row's EFFECTIVE set is DERIVED (`trace.effective_hats`: own refs
unioned with its `SR-Refs` parents'). Copy the parent's hats down instead and
re-ruling one requirement becomes a sweep over every child it has; derive them
and the same re-ruling propagates on the next read, correcting no LLR cell at all.

**Backfilling is optional and is its own piece of work — do not let a tool do
it.** If your rationale cells carry prose hat attributions today, they can be
lifted mechanically ONLY where the row states its own derivation in a fixed
label form. In this kit's own repo a regex over `hat.` matched 19 rows and TWO of
them were wrong: one names a hat in order to REFUSE it as a basis, and one
carries a struck attribution. Read every row you migrate.

**Cell classification, if you run the approval ladder:** `Hat-Refs` is
declared **traced**, not approved (`check_trajectory.SPINE_TRACED_CELLS`), so
adding it to an already-approved row does not arm a re-attest window or trip the
`last_approved` drift comparison — the drift basis reads the approved half only.
It is deliberately NOT in `intake.ROUTED_TRACED_CELLS`: a hat re-point restates
which lens a row is attributable to and moves no obligation.

### Seam-TC coverage promotes at DevStg-Tests+ (OI-43 ruled (a)) [since d9a0a61f]

*(Anchored at the PRECEDING commit — this entry ships with the change itself.)*

**Kit-owned file — overwrite it and move on:** `scripts/check_trajectory.py`.
**What changes for you:** an IF seam cited by no TC — until now warn-only at
every gate — becomes an **ERROR under `--strict`**, wired the same way
`component_findings`/`spec_interface_findings` already are (`check.py` passes
`--strict` to this step from `DevStg-Tests` on; a plain commit and a
`DevStg-Reqs` gate stay warn-only). `interface_findings`' own total-uncited
line is unchanged and still never gates — a new function,
`if_tc_coverage_findings`, carries the promotable half.

**What you may notice:** if your spine has crossed `DevStg-Tests` and any
declared seam has no TC citing it, your first run after this re-sync reds —
same shape as the WI-473 product-floor entry above, and for the same reason:
the gap was already there, and the exit code is what changed. There is
deliberately no dial to switch the promotion off; it shares
`[checks] interfaces_check`, the same opt-out `interface_findings` already
uses.

**The migration allowlist is YOURS to seed, not the kit's to ship.** Create
`docs/if-tc-coverage-allow` (absent = empty = every uncited seam errors) with
one `IF-###` id per line, seeded from your own measurement:
`python scripts/check_trajectory.py --root .` and read its "IF seam(s) are
cited by no TC" line. State the basis (command, count, revision) in the file's
own header — `docs/if-tc-coverage-allow` in this repo, if you want a worked
example — and treat the list as a burn-down, not a permanent exemption: the
standing never-green-by-list-edit rule applies to every entry. A stale entry
(its seam gained a TC, or its id no longer resolves) is reported by
`if_tc_allow_hygiene_findings` — never blocking, so pruning it is
housekeeping, not a fix owed under pressure.

### `subagent_gate.py`'s parse-failure arm turns fail-closed (OI-46 ruled (1a)+(2a)) [since f3cb9801]

*(Anchored at the PRECEDING commit — this entry ships with the change itself.)*

**Kit-owned files — overwrite and move on:** `scripts/subagent_gate.py`,
`scripts/agent_loop.py`.

**What changes for you:** if your `docs/process.toml` is **present but does
not parse** (a syntax error, a bad encoding, an unreadable file) while
`[checks] subagent_gate` is opted in, an unattended run's subagent-spawn
`PreToolUse` hook used to read that as *undeclared* and fall through to the
legacy `docs/subagent-gate` file or, absent that too, a quiet `allow` —
diverging from `check_trajectory.py`/`gen_okf.py`, which have always read the
same state as ON. It now reads `ask` instead, and the legacy file stops being
the POLICY on that arm: a broken `docs/process.toml` is a place this gate
cannot proceed, not a place to keep moving. A genuinely **absent**
`docs/process.toml` is unaffected — that still allows (the opt-in posture).

**Said precisely, and corrected 2026-08-21:** the arm resolves to the **more
restrictive of `ask` and whatever the legacy `docs/subagent-gate` declares**.
The first cut of this change short-circuited to `ask` outright, which for a
repo carrying **both** surfaces mid-migration (the state `--migrate-config`
exists to serve) turned an explicit legacy `deny` — exit 2, the run halts —
into `ask` at exit 0. "Fail-closed" means never loosening a decision the human
already wrote down, so a legacy `deny` survives a broken `process.toml`; a
legacy `off` does not re-open the gate.

**What you may notice:** if you run with `subagent_gate` enabled AND your
`docs/process.toml` is currently malformed, your next unattended run defers
every subagent spawn to approval instead of silently allowing them — or keeps
refusing them outright if your legacy `docs/subagent-gate` says `deny`. There
is no dial to keep the old (fail-open) reading — fix the TOML, which you would
want to do anyway.

**The fail-open log is now surfaced, not just written.** Every gate decision
(including every fail-open-on-error allow) has always appended to
`out/subagent-gate.log`, and nothing read it. `agent_loop.py`'s launch banner
now prints its line count when the file is non-empty (silent otherwise), via
a new `_subagent_gate_log_count()` helper — no config, nothing to migrate.

---

### The id-watermark gains a RULED-correction arm (OI-47 ruled (e)) [since da4d3bcd]

*(Anchored at the PRECEDING commit — this entry ships with the change itself.)*

**Kit-owned files — overwrite and move on:** `scripts/trace.py`.

**What changes for you:** `docs/id-watermark` could previously only rise by
ALLOCATION (`--bump-ids`, raising every mark to the live maximum) — the one
other way a mark could ever move was a hand-edit, which `trace.py`'s
integrity floor has always refused outright ("a mark rises by allocating an
id, never by hand"). If your own `docs/id-watermark` was ever mis-seeded
below a space's true history (an id allocated, cited in ruled documents, then
cut — before that space had a mark to protect it, or from a bug in the
seeding computation itself), you had no sanctioned way to correct it short of
re-allocating a live row you may not want.

`trace.py` now ships a second, narrower path: `--correct-mark SPACE NEW
RULING` raises exactly one named space to a named value, citing the id of
the decision that authorized it. The ruling id is recorded as a `#
correction: SPACE old -> new (RULING)` comment line in the watermark's own
header — invisible to `read_watermark` (comments are skipped there) and
readable by `read_corrections`, the new function `_mark_history_findings`
consults so a correction's exact `(was, now)` transition — and only that
transition — clears the "nothing justifies this raise" finding an
unrecorded hand-raise still trips. **One-shot, deliberately:** a space that
already carries a recorded correction refuses a second one, even citing the
same ruling — the verb corrects a mis-seed once, it does not hand a ruling a
standing licence to keep raising the mark.

**The record is bound to your open-items registry (hardened 2026-08-21).** The
first cut kept the record's whole authority INSIDE the file it guards, so two
hand-typed lines forged a raise that passed `--strict-integrity` clean. Now
every recorded correction is checked whether or not a mark moved: the cited id
must resolve to a row of `docs/requirements/open-items.toml` whose status is
`ruled`, that row's text must name the space **at the corrected value** (`B =
8`, `B=8` or `B-008`), a space may carry only ONE record, and a record already
in git may not be edited or deleted. **What this means for you:** if you use
`--correct-mark`, write the ruling first and let it state the number it
authorizes — a ruling that only mentions the space in passing is refused, by
the verb at write time and by the integrity floor thereafter. If your repo has
no open-items registry, the verb refuses rather than proceeding on an
unverifiable citation.

**What you may notice:** nothing, unless you actually run `--correct-mark` —
`--bump-ids` and every existing watermark rule are unchanged, and a
regeneration now carries forward any correction record your file already
has (it only ever ADDS a record, via the new verb; an ordinary bump never
drops one). This repo used the verb on itself the same commit it shipped:
`B` 7 -> 8 and `REL` 3 -> 4, both citing `OI-47` — the two prior-cut,
mis-seeded ids `docs/requirements/external.toml`'s "SPENT IDS" prose used to
warn about by hand. That block is now a pointer at the ruling; the mark
carries the protection.

---

### Four checker corrections from the 2026-08-21 close review [since bd8fce68]

*(Anchored at the PRECEDING commit — this entry ships with the changes.)*

**Kit-owned files — overwrite and move on:** `scripts/gen_arch_map.py`,
`scripts/check_trajectory.py`, `scripts/spec_move.py`.

**1. A back-link declaration must now OPEN its line.** `Implements:` is read as
a declaration only when nothing precedes it on the line but whitespace, a
comment marker (`#`, `//`, `--`, `*`, `;`, `%`, `<!--`) or a quote. Two
docstring lines in the kit explaining that an id was *deliberately unclaimed*
were being harvested as declarations OF that id — a false link in a derived
artifact, sourced from the sentence denying it. **What you may notice:** a
declaration written after a summary sentence on the same line
(`"""Do the thing. Implements: LLR-001"""`) no longer counts, so
`--backlink-coverage` can report a lower percentage than before. The fix is to
put the token at the start of its own line; nothing else changes. Re-run
`python scripts/gen_arch_map.py --backlink-coverage --src <your src>` after the
re-sync and compare — this repo's own figure was unchanged (83/165).

**2. `docs/if-tc-coverage-allow` grows only with a reason.** The file gains one
machine-readable header key, `# seed-count: <int>`, naming how many entries are
the seeded baseline; every entry past that count must carry ` — <reason>` or it
declares nothing (the seam still errors), and allowlist hygiene reports the
growth either way. **What you may notice:** nothing until you add an entry — a
file with no `seed-count:` line has no baseline to grow past and behaves exactly
as before. When you seed yours, put the key in the header so future additions
cost a sentence, which is the whole burn-down discipline.

**3. A `;`-joined endpoint cell now declares every pair it names.**
`check_trajectory` read `scripts/a; scripts/b` as one module name where
`trace.py` split it, so a real cross-component seam could be reported as
undeclared while the row plainly named both modules. Strictly fewer false
findings; no action.

**4. `spec_move.py` recognizes directory intent.** A destination ending in `/`,
or naming an existing directory, now takes the source's filename rather than
writing a FILE named like the lane (which made the moved spec invisible to
registry discovery). A rooted or empty destination is refused loudly instead of
being guessed at. No action; if you scripted around the old behaviour by always
passing a full filename, that keeps working unchanged.

### A settled spine now reads `DevStg-Impl`; `DevStg-Release` is evidence-gated [since d4a8d27a]

*(Anchored at the PRECEDING commit — this entry ships with the changes.)*

**Kit-owned files — overwrite and move on:** `scripts/spine_rules.py`,
`scripts/derive_stage.py`.

**YOUR DERIVED STAGE CAN CHANGE VALUE AT THIS RE-SYNC, with no edit to your
registries.** A repo whose requirements are all `Approved` or `Founded` through
the test tier used to derive `DevStg-Release` — rendered as *"nothing in work;
release checklist available"*. It now derives **`DevStg-Impl`**, *"implementation
in work"*. Nothing about your project changed; the ladder's top was
discriminating on the wrong side. The old reading said "finished" for the entire
stretch during which a team is actually building the thing.

Read the new rungs this way:

- **`DevStg-Impl`** — the requirements are broken down and the test cases are
  LAID. Making them pass is the work in progress. This is where a healthy
  project sits for most of its life.
- **`DevStg-Release`** — every declared test case PASSES. **Nothing derives this
  rung today.** It needs a machine reading of test outcomes, and the kit has
  none: a `Status` cell may never claim the evidence passed (that rule is
  unchanged and long-standing), and no results artifact is joined back to test
  ids yet. The rung is deliberately unreachable rather than quietly approximated.
  When the evidence carrier lands, it becomes reachable honestly.

**What you may notice.** Under at-or-above selection, `DevStg-Impl` is the
threshold for the product steps (`format`, `lint`, `tests+coverage`,
`perf-budgets`, `backlink-coverage`, the generated-view family), so a settled
spine still selects all of them — the value moved, the selection did not. Your
dashboard and `docs/status.md` will render the new sentence after the next
regeneration. If you had a repo genuinely reading `DevStg-Release`, it will now
read one rung lower and no check will stop running.

**New, and warn-first: the phase rule.**
`python scripts/derive_stage.py --phase-rule` checks one authoring-time rule
against `HEAD` — *a spine edit that LOWERS the effective stage must surface as a
phase change.* Every row the edit added or re-statused has to carry a `Phase`
tag that is not the phase the settled work was standing in: a new (higher)
phase, or an already-open lower one. Exactly one decrease is exempt —
`DevStg-LLReqs → DevStg-Arch`, the permitted decomposition cycle, since
architecture rework surfaced by breaking a requirement down is within-phase
churn. It **warns and exits 0**; `--strict` exits 1. It is not wired into
`check.py` and cannot block a commit, so **no action is required at re-sync** —
run it if you want the signal. Without git it degrades silently.

### A dead adjudication signal comes back to life; the phase-drop detector re-keys [since ae4f6bce]

*(Anchored at the PRECEDING commit — this entry ships with the changes.)*

**Kit-owned files — overwrite and move on:** `scripts/intake.py`,
`scripts/check_trajectory.py`, `scripts/kitlib/stage.py`,
`scripts/kitlib/config.py`, `scripts/agent_common.py`, `scripts/check.py`.

**A MECHANISM THAT HAS BEEN SILENTLY DEAD IN YOUR REPO STARTS FIRING.**
`intake.py` mints an adjudication row when a merged commit amends an approved
spine cell, and it grades that row `strong` (deeper review) when the amendment
moved the repo's derived stage. The stage half of that test has been broken
since the gate became a generated file: it compared the FIRST LINE of
`docs/gate`, which is the static "do not hand-edit" header and is identical at
every revision. So the answer was always "no move", and `strong` was reachable
only by touching more than three rows at once. It now reads the `stage` field of
`docs/stage` at the two commits.

**What you will see:** occasionally an adjudication row that used to arrive
`buildtier = "medium"` now arrives `strong`. That is the tier the amendment
always warranted. Nothing about the mint's trigger changed, so no NEW rows
appear — only some existing ones are graded higher. If you route `strong` rows
to a heavier review lane, expect a little more traffic there.

**The phase-drop detector now reads the stage axis.** `check_trajectory.py`'s
warn-first check — *a phase dropped below the level its own closed anchor
recorded* — used to read `docs/gate`'s `# basis: per-phase=` line and now reads
`docs/stage`'s `per-phase-live` through the common reader. Three consequences:

- **Your closed phase anchors keep working, untouched.** A phase anchor is a WI
  title (`[v2]-[g1]`, `[v2]-[reqs]`, …) and those are committed history. They
  are TRANSLATED on read, by meaning rather than by spelling: `[p]-[reqs]`/`[g1]`
  records that the phase reached **`DevStg-LLReqs`**, `[p]-[tests]`/`[g2]` that
  it reached **`DevStg-Impl`**. Note both are two rungs off the word — `reqs` is
  the rung the phase LEFT, not the one it landed on.
- **New anchors take the rung itself:** `[<phase>]-[DevStg-LLReqs]`,
  `[<phase>]-[DevStg-Impl]`, or any other rung. One vocabulary, and a title that
  says which rung it means. The old spellings are accepted forever.
- **It now ABSTAINS instead of blaming a phase for a repo-wide fact.** Three
  rungs — `DevStg-Needs`, `DevStg-Boundary`, `DevStg-Arch` — are decided by your
  need, external and component registries, which are read whole for every phase.
  While one of those holds, every phase reads that rung at once and no drop can
  be attributed to any one of them. You get ONE warn saying the detector stood
  down, naming the rung and the phases, instead of a false drop warn per phase.
  If your component registry has drafted rows, this is the state you are in, and
  the detector resumes when the frame settles.

**`docs/gate` is still generated and still freshness-gated.** Four readers
remain — three display surfaces and `agent_common.spine_stage_of`, which feeds
approval authority — and it retires with them in a later entry.

**One documentation correction with no behaviour attached:**
`kitlib.config.read_declared` was described in two places as the reader for
`docs/gate`. No call site has ever put it to that file. The function is
unchanged; only the false claim is gone.

### `docs/gate` RETIRES; the stage becomes the one axis; the dial re-keys [since 2a0a85a4]

*(Anchored at the PRECEDING commit — this entry ships with the changes. It is
the LAST entry of the WI-498 stage-unification program and is written so the
whole re-sync can be executed from this entry alone; the six entries above it
land the machinery in stages, this one lands the migration.)*

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: a `gates =` list is refused
until the migrator rewrites it, `--stage-cleared` is refused, and a dial still
holding the 0-4 number no longer "keeps working": it reads as the most-held rung
until the migrator rewrites it.)*

**Kit-owned files — overwrite and move on:** every `scripts/*.py`,
`project-trajectory/PROCESS.md`, `PROCESS_OPTIONS.md`, `ADOPTING.md`,
`README.md`, `skills/gate-advance/SKILL.md`, `process.toml.template`,
`gate-policy.template`, `stack.ini.template`, `ci/check.yml`, `hooks/pre-commit`.

**Two files change NAME, and a rename reads to a diff as an unrelated deletion
plus an unrelated addition (§4's warning, in force here):**

| was | is | note |
|---|---|---|
| `scripts/derive_gate.py` | `scripts/spine_rules.py` | it derives no gate and writes no file; what survives is the row predicates and the rung fall-through. **No `main()`** — anything that ran it as a command must move (see below) |
| `docs/gate` | `docs/stage` | already shipped by an earlier entry; this one DELETES the predecessor |

#### Do this, in order

1. **Delete `docs/gate`.** Nothing reads it. It is the one file in the kit whose
   re-sync rule INVERTS: `ADOPTING.md` used to class it *preserve always*
   (it was a derived file with your values in it), and it is now *delete*.
   `git rm docs/gate` — it is not migrated, and no value in it is needed.
2. **Delete `gate.template`** from your kit copy if you vendored the templates.
3. **Re-key the approval dial.** From your **KIT CHECKOUT** (not your own
   repo — `bootstrap.py` is kit-side and is never scaffolded into an adopting
   repo, unlike every other `scripts/…` command in this list), run
   `python project-trajectory/scripts/bootstrap.py --migrate-config --dest <your repo>`.
   It rewrites `[attestation] human_approval_through` from the retired 0–4
   ordinal to a `DevStg-*` rung in place and prints what it did
   (`… migrated the retired ordinal 2 -> `DevStg-Arch` … The rungs held are
   unchanged.`). An out-of-range value is left alone with a note. See "the dial"
   below for what happens if you skip this entirely (a warning per run, not a
   failure).
4. **Regenerate `docs/stage`:** `python scripts/derive_stage.py`. Commit it.
   **The order against step 3 does not matter**, and the reason is the part
   worth carrying away: `docs/process.toml` is **NOT** a declared derivation
   input (`kitlib/stage.py DECLARED_INPUTS`, owner ruling 2026-08-21). Dials
   govern **who may approve**, not **what stage is derived**, so re-keying the
   dial cannot move the fingerprint and cannot stale this file. The declared
   inputs are the six spine and frame registries, and nothing else. If you ever
   extend that list in your own repo, add the file in the same change that
   teaches the derivation to READ it — an input that is read but undeclared is
   the expensive direction: the fingerprint stops covering it, every consumer
   returns the recorded stage permanently, and `--check` stays green while it
   happens.
5. **Grep your own surfaces** for `derive_gate`, `docs/gate` and `--gate-policy`
   prose. Your history — logs, archives, closed work items, attestation records
   — is NOT swept: it is a record of what happened and rewriting it makes it a
   record of something else. Sweep only what is normative or teaching.
6. **Run the checks:** `python scripts/check.py --jobs 0`, then
   `python scripts/check_vocab.py --root . --strict`.

#### What changed, and why each thing moved

**THERE IS NOW ONE AXIS.** The kit derived two values over the same registry
rows: an eight-rung STAGE ladder (where the decomposition has got to) and a
three-value BAR (how strict the harness runs). The bar is deleted. It was a
`min` over every in-scope row, so a single drafted requirement collapsed it to
what a fresh scaffold reads and product checks silently stopped running — the
defect OI-51 names. The stage is derived over the SETTLED spine, so drafting
cannot lower what selects your checks, and the honest unfloored reading rides
beside it in the same file (`live-stage =`, `per-phase-live =`).

**Selection: at-or-above.** A step runs when your stage is AT OR ABOVE its
threshold. In `docs/stack.ini`, a `[step:*]` section's `gates = <list of bars>`
becomes `from-stage = <one rung>`. The legacy list is still read and translated,
with one notice per run naming the section; declaring both keys fails loudly.

**Flags:** `--stage` is canonical. `--gate` is accepted **silently and
indefinitely** — it is a flag name your hooks and CI pass literally, and the
word was never retired where it means a check that can fail. `--stage-cleared`
is accepted and WARNS: unlike `--gate` it makes a claim about the axis, and that
claim is the trap being retired. **Your VALUES do not change**: the three bar
spellings were always ladder rungs, so `--gate DevStg-Tests` still resolves.
What changed is the READING, which is why this is a note and not a translation
table.

**The `derived-gate` check step is gone**, with the file it guarded.
`derived-stage` (`derive_stage.py --check`) is its successor and was already
shipped. If your CI names steps explicitly, drop `derived-gate`.

**`--next-phase` moved house.** It was `derive_gate.py --next-phase`; it is now
`derive_stage.py --next-phase`, because that module already derives `phase` from
the same rows by the same rule. Same output — the next delivery phase number,
printed bare so a script can `int()` it.

**THE DIAL: `human_approval_through` is a rung, not a number.** It names the
HIGHEST rung a human still approves, and every rung AT OR BELOW it is
human-held — the mirror of the selection rule above. The shipped default is
`"DevStg-Release"` (everything human-held). `"DevStg-Below"` means nothing is.

| retired | now | holds |
|---|---|---|
| `0` | `"DevStg-Below"` | nothing |
| `1` | `"DevStg-Boundary"` | Needs, Boundary |
| `2` | `"DevStg-Arch"` | ...and Reqs, Arch |
| `3` | `"DevStg-LLReqs"` | ...and LLReqs |
| `4` | `"DevStg-Release"` | everything |

Each row holds **exactly** the rungs its number held — the equivalence was driven
before the old mapping table was deleted, so this is a re-spelling and not a
policy change. **A repo still carrying the number keeps working**: it is read,
translated, and warned about once per run, and step 4 above ends the warning. An
out-of-range number (`-1`, `9`) is refused as it always was, and reads as the
most conservative setting until you fix it. The re-key also makes three settings
reachable that the ordinal could not spell — `DevStg-Needs`, `DevStg-Reqs`,
`DevStg-Tests` and `DevStg-Impl` are now legal dial values.

**A settled spine reads `DevStg-Impl`, and `DevStg-Release` is derived by
nothing** (shipped by an earlier entry, restated here because it is the value
change an adopter notices): leaving Impl means the declared tests PASS, which no
`Status` cell may claim.

**PHASE ANCHORS: the canonical title is `[<phase>]-[DevStg-<Rung>]`.** The
retired `[<phase>]-[g1]`/`[reqs]` and `[<phase>]-[g2]`/`[tests]` spellings are
TRANSLATED on read and never rewritten — a WI title is a citation. **They
translate BY MEANING, not by spelling**, and this is the one trap in the change:
a closed `[reqs]`/`[g1]` anchor records **`DevStg-LLReqs`** (its SRs are
authored AND approved, so the phase has LEFT the Reqs rung) and a closed
`[tests]`/`[g2]` anchor records **`DevStg-Impl`**. Both are two rungs above the
word they share with the ladder. Taking the spelling would under-report every
phase's reach. `check_vocab.py` refuses the retired tokens in newly authored
text; mark a line that must quote one with `check_vocab: allow`.

**`check_vocab.py` scope correction:** `docs/stage` is now in scope as a
generated surface (its predecessor was named in the exemption list but not in
the text-file list, so that exemption never actually fired), and `docs/log.d/`,
`docs/work/partial/` and `docs/rubrics/` join the history/citation carve-outs.

**Where the depth went.** `PROCESS.md` §4 now teaches one vocabulary in fewer
words; the phase-anchor grammar and the batch cadence are taught in
`PROCESS_OPTIONS.md` under "Trajectory / work-items layer".

### A regenerated-but-unstaged artifact now REFUSES the commit [since 3c030ef7]

**What changes for you: a commit that used to warn now fails.** The
`staged-divergence` step — which asks which declared `[generated]` artifact is
modified in your working tree but absent from the INDEX, i.e. which one you
regenerated and did not `git add` — shipped warn-first under OI-31's ruling,
with the promotion named as its own later act "once it has run clean for a
program". This is that promotion. The step's plan entry now runs `--strict`, so
the pre-commit floor and CI both exit non-zero on a finding.

**Why it was promoted.** Because warn-first was still admitting the exact
false green it was built to report. Every freshness step (`derived-stage`,
`trajectory-map`, `status-map`, `open-items`, `okf`, `approval-fresh`, …)
resolves its artifact from the FILESYSTEM, so their honest claim is "the
artifact on disk matches its regeneration" — not "the artifact you are about to
commit does". Stage a registry edit, run `derive_stage.py`, forget the
`git add`, and the whole floor is green over a commit that carries the OLD
derived stage. What your bar vouches for is now the tree being COMMITTED.

**What you must do:** nothing, if you already stage what you regenerate. The
one workflow that changes is the DELIBERATELY partial commit: while any
declared generated artifact is dirty-and-unstaged, no commit will pass. Stage it
or revert it. `python scripts/check.py --staged-divergence` (without `--strict`)
is still the read-only detector to run mid-work.

**What this still does NOT catch**, stated so the promotion is not read as a
guarantee: an artifact that was STAGED WHILE STALE. The freshness gates read the
working tree, so a stale blob added to the index passes them and passes this.
That case needs the gates themselves to read the staged tree — OI-31 option (a),
recorded as the destination and still not taken.

### Placeholder-only frame registries read as NOT ADOPTED [since 3c030ef7]

**Read this one if your repo has never filled `external.toml` or
`components.toml`: your derived stage is about to go UP, correctly.**

`bootstrap.py` installs both frame registries carrying only the templates'
`-000` example rows. Both templates promise those rows are inert ("`trace.py`
ignores any id ending `-000`, so they are inert until deleted"; "this `-000` row
is inert and never blocks a gate"). They were not inert. The example rows filter
out, the row list comes back empty, and an empty-but-present registry CAPS its
rung — and because `DevStg-Boundary` and `DevStg-Arch` are repo-global and sit
below every spine rung, the untouched scaffold pinned every adopting repo at
`DevStg-Boundary` permanently. Measured on a real bootstrap: a spine with every
SN/SR/LLR/TC row `Founded` still derived `settled-stage = DevStg-Boundary`, so
`format`, `lint` and `tests+coverage` could never be selected from the derived
value.

**The rule now**, and the middle case is the whole change:

| your `external.toml` / `components.toml` | reading |
|---|---|
| absent | not adopted — rung skipped (unchanged) |
| present, **only `-000` example rows** | **not adopted — rung skipped (NEW)** |
| present with real rows, or emptied by hand | adopted — the rung applies (unchanged) |

Deleting the `-000` rows is an adopter ACT and keeps the tier, which is why an
emptied file still caps: the discriminator is "did anything but placeholders
ever get written here", not "is the row list empty".

**What you must do:** re-run `python scripts/derive_stage.py` and commit the
result. If your repo genuinely intends to declare a frame it has not typed yet,
nothing above disarms the rung — write one real row and the rung caps again.
**A repo that already filled either registry is unaffected**, and the kit's own
repo derived the identical rung before and after.

### `DevStg-Release` becomes REACHABLE — the test-evidence carrier [since c3c9b36a]

*(Anchored at the preceding commit: an entry cannot know its own SHA.)*

**Read this one if you want the top rung. Nothing here changes any repo that
does not: with no evidence record present, the derivation, the fingerprint and
the cost are all exactly what they were.**

The previous entry above left `DevStg-Release` **returned by nothing**,
deliberately — leaving `DevStg-Impl` means "every declared test case PASSES",
and no Status cell may ever claim that. The producer has now landed, so the rung
has exactly one input and it is a harness verdict.

**Two new kit files**, both copied by `bootstrap.py` and both needed as a set:

| file | what it is |
|---|---|
| `scripts/kitlib/evidence.py` | the `docs/test/evidence` record's format and the declared source surface its claim binds to |
| `scripts/record_test_evidence.py` | the **only** sanctioned producer of that record |

**How you earn the rung:**

```
python scripts/record_test_evidence.py --tier full   # runs check.py; writes only on exit 0
python scripts/derive_stage.py                       # the rung follows
git add docs/test/evidence docs/stage && git commit  # a reviewable approving act
```

**The record is bound BY VALUE to the tree it was measured on.** Its `binding`
field is a SHA-256 over your spine registries plus the declared `[paths] src`
and `tests` trees (and `docs/stack.ini` itself, which declares the bar). Move a
byte on either side and the record stops holding, the rung drops back to
`DevStg-Impl`, and `derive_stage --check` reds until you re-run the suite or
delete the record. **Never edit `binding` to clear a red** — that is the one
thing this mechanism exists to make visible. A `smoke` tier is refused by the
writer and by the reader: a declared subset cannot carry a whole-suite claim.

**What you must do if you do NOT want the rung:** nothing. The evidence file is a
declared stage input, so `docs/stage`'s `fingerprint` changes shape once — re-run
`python scripts/derive_stage.py` and commit the result at your next re-sync, as
usual. Your derived rung will not move.

**Two things this does not do**, stated so you do not expect them: it is not a
signature (a determined author can compute a valid binding by hand — it defeats a
green that outlived its tree, not forgery), and hosted CI does **not** write the
record. A runner committing back would need write credentials and a bot identity;
your CI needs no new step, because a stale record already reds the freshness
check wherever `derive_stage --check` runs.

---

### `docs/ratify/` splits: a regenerated `CURRENT.md` plus immutable dated briefs [since d08b5bd2]

*(Anchored at the preceding commit: an entry cannot know its own SHA.)*

**The defect this fixes.** `trace.py --approve modified --check` used to gate
whichever `docs/ratify/*.md` file was **newest by filename** — so a
regeneration rewrote a DATED file (named and read as the record of one
sitting) in place, sometimes many times, none of the rewrites about the WI the
file was named for (measured: one file, ten rewrites).

**What changed.**

- The live surface is now the fixed name **`docs/ratify/CURRENT.md`**.
  `trace.py --approve modified --out docs/ratify/CURRENT.md` is the one command
  that ever writes it; `--approve modified --check` (no `--out`) now compares
  against `CURRENT.md`, not "whatever is newest".
- A dated brief — `docs/ratify/<date>-<slug>.md` — is now **minted**, never
  hand-written with `--out`: `trace.py --mint-approval-brief SLUG` copies
  `CURRENT.md` to a dated name and refuses to overwrite one that already
  exists (`--mint-date` overrides the calendar date for backfill/testing).
- A new harness step, **`approval-immutable`** (`check.py --approval-immutable`,
  wired into `steps()`, `BUILTIN_STEP_NAMES`, and the shipped
  `hooks/pre-commit`'s batched floor), refuses any STAGED commit that modifies
  or deletes an already-committed `docs/ratify/<date>-*.md` — a plain ADD of a
  brand-new name (what the mint produces) is the only change it permits.
  Fail-closed, no warn mode, no `--strict` switch: unlike its sibling
  `staged-divergence`, there is no honest partial-compliance state for "a
  historical sign-off record just got rewritten".
- `docs/stack.ini`'s `[generated]` row (`docs/ratify/ = approve`) is unchanged —
  it was already a directory PREFIX, so it already covers both the one
  regenerated file and the N immutable ones without edit; its comment block
  now states the split explicitly.

**What you must do.** If you (or a job) ever passed `--out
docs/ratify/<date>-something.md` directly to `--approve modified`, stop:
write to `docs/ratify/CURRENT.md` and mint the dated copy as a second step.
Any EXISTING dated brief in your repo is untouched and stays exactly as
committed — the split changes nothing about history, only how the next one is
produced. `newest_approval_brief` (the "pick the newest filename" helper) is
RENAMED to `current_approval_brief` and now reads the fixed `CURRENT.md` path;
a script that imported the old name in-process needs the new one.

---

### The consolidation doctrine lands, plus a standing duplication census [since 1806f5c8]

*(Anchored at the preceding commit: an entry cannot know its own SHA.)*

**What changed.** `CLAUDE.md`, `AGENTS.template.md` and `PROCESS.md` gain a
consolidation clause beside (not replacing) edit-conservatively: conservative
WITHIN a task, consolidating ACROSS the codebase when the task itself is
consolidation — prefer the change that minimizes TOTAL behavior, extract the
shared stage a duplicated fix wants (the 0→A→B rule), restructure where
outputs overlap. The full text lives once, in `PROCESS.md` §3
("Consolidate, don't duplicate — the 0→A→B rule"); `CLAUDE.md` and
`AGENTS.template.md` each carry a one-line pointer, not a restatement.

A new standing check, `scripts/check_dupes_census.py`
(`[step:dupes-census]` in `docs/stack.ini`, `layer = product`,
`from-stage = DevStg-Impl`), measures duplicated function bodies across
your own `scripts/` tree — the WI-448 function-body-hash census, now a named
function instead of a `python -c` one-liner. It is **WARN-ONLY FOREVER**:
it never fails a gate, not even under `--strict`. The baseline lives in
`docs/stack.ini` `[dupes-census]` (`groups`/`copies`/`lines`), hand
re-stamped downward-only with a reason, the same convention the module-size
and smoke-budget ratchets already use.

**What you must do.** Merge the three doctrine edits (small, additive) and
either adopt `[step:dupes-census]` + `check_dupes_census.py` verbatim, or skip
it if your repo already ran and retired an equivalent (this kit's own history
did exactly that — see `docs/stack.ini`'s retired `[step:dupes]` note — before
OI-58 re-armed a deliberately narrower, never-gating version). If you adopt
it, stamp your own baseline: run `check_dupes_census.py --root .` once with no
baseline present, and write the printed reading into `[dupes-census]`.

### `antidote` joins the shipped skill set, vendored [since 1806f5c8]

*(Anchored at the preceding commit: an entry cannot know its own SHA.)*

**What changed.** `project-trajectory/skills/antidote/SKILL.md` is a new
**vendored** (not authored) `kit`-scope, `domains: [any]` skill — a
root-cause-vs-patch review discipline, the per-fix companion to the
consolidation doctrine above. Source: MIT-licensed
[Avtr99/antidote](https://github.com/Avtr99/antidote), commit
`8e0350e3d86df36852d56ad0a502376e24de870c`; the ledger row is in
`docs/dependencies.md` (a new `kit` tier there, for vendored content rather
than a Python import). `skills/INDEX.csv` is regenerated to include it.

**What you must do.** Re-run the skill fan-out for your chosen agent(s) —
`bootstrap.py --sync` (or your repo's equivalent materialization step) picks
up the new `scope: kit`, `domains: [any]` skill automatically, the same as any
other shipped skill; no repo-specific action beyond the normal sync. If your
repo hand-curates which kit skills it dogfoods into `.claude/skills/` (or
`.gemini`/`.agents`) rather than materializing the full set, decide whether to
add `antidote` explicitly — it is not force-selected by scope alone once a
repo has departed from full auto-selection.

### "Ratification" retires for "approval" across the live kit [since 7e898d15]

*(Anchored at the PRECEDING commit — this entry ships with the changes,
the same convention the `docs/gate` RETIRES entry above uses.)*

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: skipping step 1 is no longer
harmless. No reader reads the old key, so the dial reads as the most-held rung
until `migrate_vocabulary.py` renames it; `--migrate-config` no longer does.)*

**What changed.** Owner ruling 2026-08-21 ("ratification holds a weight to it
that the semantics here don't need"): the kit's vocabulary unifies on
**approval** everywhere it is live prose, a code identifier, or a CLI flag.
`docs/process.toml [attestation] human_ratification_through` renames to
`human_approval_through`; `trace.py --ratify` and its `ratify-fresh` harness
step rename to `--approve` and `approval-fresh`; WI-503's `--mint-ratify-brief`
/ `--ratify-immutable` / `ratify-immutable` step rename to
`--mint-approval-brief` / `--approval-immutable` / `approval-immutable`;
`check_vocab.py`'s retired-tag enforcer gained the whole `ratif*` word family
(same mechanism as the `G*` tags). **The `docs/ratify/` DIRECTORY KEEPS ITS
NAME** — it is a record home for the immutable dated re-attestation briefs
that already lived there, and renaming a directory a record already cites
would misdate the record — so `docs/ratify/CURRENT.md` and the dated briefs
under it do not move, even though every script and doc that talks ABOUT that
directory now says "approval".

**What you must do.**

1. **Re-key the dial** from your **KIT CHECKOUT**:
   `python project-trajectory/scripts/bootstrap.py --migrate-config --dest <your repo>`.
   It rewrites `[attestation] human_ratification_through` to
   `human_approval_through` in place (the VALUE is untouched by this step —
   if it is still the retired 0-4 ordinal, the same command's existing
   ordinal migration fixes that too, in the same pass). Skipping this is not
   fatal: `agent_common.approval_through` reads the old key as a loud,
   per-call fallback and names the fix, the same shape WI-493 used for the
   ordinal.
2. **Kit-owned files — overwrite and move on:** every `scripts/*.py`,
   `PROCESS.md`, `PROCESS_OPTIONS.md`, `ADOPTING.md`, `README.md`,
   `AGENTS.template.md`, every shipped `skills/*/SKILL.md`,
   `process.toml.template`, `gate-policy.template`, `hooks/pre-commit`,
   `ci/check.yml`, `registries/*.template.*`.
3. **One test file renamed:** `tests/test_ratification_level.py` →
   `tests/test_approval_level.py` — a plain `git mv` if you vendored the
   kit's own tests rather than writing your own.
4. **Grep your own live surfaces** for `ratif` (case-insensitive) — your
   requirements/test-case registries, your own process docs, anything you
   authored rather than received from the kit. Leave `docs/ratify/` path
   references and anything inside your own history (logs, archives, closed
   work items, attestation records) alone; a record is not rewritten to
   agree with a later word choice (D-4).
5. **Run the checks:** `python scripts/check.py --jobs 0`, then
   `python scripts/check_vocab.py --root . --strict` — it now refuses a
   fresh `ratif*` site the same way it refuses a `G1`.

---

### Staleness headers land on generated and archive artifacts (OI-56 ruled (a)) [since a8b40abd]

**What changed.** WI-505 stamps every generated-but-live surface
(`docs/stage`, the `docs/status.md` generated block, `docs/open-items.html`,
`PROJECT_STATE.html`, `docs/ratify/CURRENT.md` + `trace.py --approve`,
`skills/INDEX.csv`, `prompts/CATALOG.md`) with a header its own generator
writes — "GENERATED by \<script\> — do not hand-edit; cite \<source\>, not
this rendering" for a live surface, the fuller "may be stale relative to the
tree — regenerate before trusting" form for a report/dashboard — so the
convention can never rot out of sync with the artifact. `docs/archive/**`
gets a one-time banner sweep ("ARCHIVE — design history as of \<date\>; not
current guidance.", no live-surface pointer — the owner declined that link as
backlink-rot risk) except the registry-parsed specs under `archive/work/**`
and the byte-compared snapshot under `archive/last_approved/**`, both of
which a banner line would break mechanically; the convention is recorded as
one line in `docs/archive/README.md` and enforced no further, by ruling.

**What you must do.**

1. **Kit-owned generators — overwrite and re-run:** `scripts/gen_trajectory.py`
   (+ its sibling `scripts/traj_status.py`), `scripts/trace.py`,
   `scripts/gen_skills_index.py` carry the new header text; regenerate your
   own tree's copies (`PROJECT_STATE.html`, `docs/status.md`,
   `docs/ratify/CURRENT.md`, `skills/INDEX.csv` if you maintain a kit-scope
   skills source) after overwriting the scripts.
2. **Archive sweep is one-time and yours to run, not the kit's:** the banner
   is additive prose, not a mechanized check, so there is nothing to pull —
   if you want the same convention over your own `docs/archive/**`, prepend
   `> **ARCHIVE** — design history as of <date>; not current guidance.` to
   each file (skip anything a script parses: your own archived spec/registry
   forms, any byte-compared snapshot, non-text formats like `.patch`/`.rtf`).
3. **No new check to wire.** OI-56 declined the enforcement half — nothing in
   `check.py`/`check_docs.py` gates the banner's presence, so there is no gate
   to add to your CI.

---

### The kit-path invariant: every `bootstrap.py` invocation in a shipped surface must be kit-relative (OI-59 ruled (a)+(c)) [since a296b4ff]

*(Anchored at the preceding commit; the change lands in the commit that
follows it.)* **What changed.** `bootstrap.py` stays out of its own `MAPPING` (unchanged —
the bundle IS the kit folder), but every place the kit tells a reader to *run*
it now spells the kit-relative path, `project-trajectory/scripts/bootstrap.py`,
rather than a bare `scripts/bootstrap.py` that resolves, from inside an
adopter's own repo, to a file that repo was never given. `tests/test_kit_path_invariant.py`
(kit-side, not scaffolded) pins this by sweeping every `bootstrap.py` `MAPPING`
source plus `RESYNC_PACK.md` for a bare invocation.

**What you must do.** Overwrite the corrected sources on re-sync as usual (the
three hooks, `scripts/agent_common.py`, `process.toml.template`) — no action
beyond the normal file-class rules in §2. If you kept a local edit to one of
their remediation messages, re-apply it over the corrected wording rather than
the bare form: your own copy of `docs/process.toml` (regenerated from
`process.toml.template`, a hand-edited-but-kit-owned file per §2.2) carries the
same bare-path text if it predates this re-sync and is worth fixing the same
way in the same commit.

### `kitlib/spine.py` — the spine ROW vocabulary gets one home [since d00a8506]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**An eighth module in `scripts/kitlib/`, and the same copy-it-whole rule.** The
row predicates `trace.py` and `spine_rules.py` each carried their own copy of —
`is_drafted`, `is_approved`, `is_founded`, `llr_exempt` with its `LLR_EXEMPT`
set, `phase_num`, `sn_all_ids`, `sn_cited_ids`, `refs`, `is_example` and the
registry CSV loader `load_csv` — now live in `scripts/kitlib/spine.py`. Nine
duplicated function bodies, held equal by nine `tests/test_rule_sync.py` pins,
because the retired F5 rule licensed the duplication and a test could only
CONTAIN the drift rather than remove it. Those pins are deleted with the copies.

**If you only overwrite kit files, you need do nothing but include the new
module in the copy.** `trace.is_approved`, `spine_rules.is_drafted`,
`trace_text.refs`, `spine_rules.LLR_EXEMPT` and every one of their siblings are
still there under the same names and still answer identically; they are
re-exports now. No call signature changed and no derived value changed.

**One type note, and it is the only observable difference.**
`trace.LLR_EXEMPT` was a `tuple` and `spine_rules.LLR_EXEMPT` a `set`; both are
now the same `frozenset`. `in` is unaffected — only code that indexed the tuple
(`LLR_EXEMPT[0]`) or mutated the set would notice, and neither existed in the
kit.

**`sn_draft_ids` is the one name that did NOT move here**, deliberately: it was
a one-line delegation to `spine_carrier.draft_ids_from_text`, and `kitlib` may
import no sibling of `scripts/`. Both modules now bind that function directly,
so `trace.sn_draft_ids` and `spine_rules.sn_draft_ids` still resolve and still
behave identically — they are simply the carrier's function under a local name.

**If you have your OWN copy of any of these predicates** — a report script that
spells out `Status.strip().lower() == "approved"`, a dashboard filter with its
own `-000` test — this is the moment to delete it and import instead. A second
opinion about what `Approved` means is a false green or a false red at a gate,
which is the whole reason this consolidation happened.

**Nothing in your `docs/` changes**, and no registry cell moves.

---

### The component view is GENERATED and `DetailDoc` retires (OI-32 ruled (d)) [since f1cc0b44]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**What changed.** A new shipped generator, `scripts/gen_components.py`, derives
`docs/requirements/components.derived.toml` from four registries you already
keep: `components.toml` declares WHICH components exist, the LLR tier's
`Component` cell carries membership, the SR tier is reached through it, and
`interfaces.toml` supplies the seams. Per component the view lists the design
rows that belong to it, the requirements those rows decompose (marking the ones
shared with another component), the perspectives that bear on it, its modules,
and its seams split internal from boundary; a repo-wide `[unplaced]` table names
every requirement and seam that reaches no component, so nothing is silently
dropped. It carries **no** approval or maturity cell, ever — the hand-authored
row still declares the component, and a generated file that flipped an approval
would route around your `human_approval_through` dial.

With it, the CMP **`DetailDoc` column retires**: it named a prose home the kit
never created and no script ever read, and the derived view is the home it was
pointing at. The column is gone from `registries/components.template.toml`, from
`spine_carrier.OFFSPINE_KEYS`/`OFFSPINE_COLUMN` and from `migrate_carrier.KEY`.

**What you must do.**

1. **Copy the new generator in** (`scripts/gen_components.py`) alongside the
   overwritten `scripts/check.py`, `scripts/trunk_step.py`,
   `scripts/spine_carrier.py`, `scripts/migrate_carrier.py`, `scripts/bootstrap.py`
   and `registries/components.template.toml`, and the shipped
   `hooks/pre-commit`.
2. **Declare the artifact**, in your own `docs/stack.ini` `[generated]` section
   — it is YOUR file, so the kit cannot write this row for you:
   `docs/requirements/components.derived.toml = components`. The `component-view`
   check.py step and the hook floor already name it once the scripts are
   overwritten; leaving the row out means the step still runs but
   `staged-divergence` and the trunk's regen ownership rule will not know the
   artifact is generated.
3. **Generate it once and commit it:** `python scripts/gen_components.py`.
   Vacuous — exit 0, nothing written — if your `components.toml` holds only the
   inert `CMP-000` row, so a repo that never adopted the component layer pays
   nothing and needs neither step 2 nor this one.
4. **If any CMP row of yours carries `detail_doc`,** the key now fails your
   schema check rather than being silently absorbed (the same retirement shape
   the IF tier's `Status` took). Move whatever that document held into the rows
   the view derives from — the design rows' `Detail`, the seam's `Contract`, a
   `docs/knowledge/` pack for durable findings — and delete the cell. If the
   document is genuinely mechanism prose that no row can hold, keep the file and
   link it from the component's `Notes`; the view deliberately shows no
   internals.

### The dashboard grows a System-context view, and a new `traj_*` sibling ships with it [since d6818b0b]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**What changed.** `PROJECT_STATE.html`'s architecture tab now opens on a
**System context** block derived from `docs/requirements/external.toml` — the
declared external parties, the boundary crossings, and the external-to-external
relationships the system is not a party to — with the realizing `IF-###` rows
joined from `interfaces.toml`, an unrealized crossing drawn dashed, and any
`external:`-endpoint interface row that ties back to no crossing listed with the
reason its own row records. It splices ABOVE the derived module map: the frame is
the architecture's context, and it is generated rather than hand-drawn (the
ruling that let `docs/architecture.md` be retired).

The renderer lives in a **new shipped module, `scripts/traj_context.py`**, which
joins the `gen_trajectory.py` sibling set that copies together.

**What you must do.**

1. **Copy the new module in** (`scripts/traj_context.py`) alongside the
   overwritten `scripts/gen_trajectory.py`, `scripts/traj_parse.py`,
   `scripts/traj_views.py` and `scripts/bootstrap.py`. A scaffold that takes the
   new `gen_trajectory.py` without it `ImportError`s on the first render — the
   standing rule for that set.
2. **Regenerate and commit the dashboard** (`python scripts/gen_trajectory.py`);
   otherwise the `trajectory-map` freshness step reds on the new block.
3. **Nothing else.** No registry column changed and no dial moved. A repo that
   declares no boundary — no `external.toml`, or one holding only the blank
   form's `-000` rows — renders **byte-identically** to before, so the view costs
   a non-adopter nothing.

---

### The residual shared helpers reach their themed homes; `kitlib` gains no module [since 77d67c38]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**No new file, and that is the whole shape of this one.** The last six duplicate
groups the kit's own census reported all joined a `scripts/kitlib/` module that
already existed, so the package is still the same nine files you already copy
whole. What moved:

- `kitlib.config.process_check(root, key)` is NEW — the `docs/process.toml`
  `[checks]` toggle reader that `check_trajectory.py` and `gen_okf.py` each
  carried privately. Both still expose `_process_check` under that name.
- `kitlib.spine` gains `norm_module(path)` and `MODULE_EXTS` — the
  naming-neutral key an LLR `Module` cell, an IF `Endpoint` and an arch-map node
  all reduce to. `check_trajectory._norm_module`, `gen_arch_map._norm_module`
  and `trace_text.norm_module` are re-exports now, as are
  `trace_text.MODULE_EXTS` and the two `_MODULE_EXTS` spellings.
- `kitlib.spine.refs` absorbs the multi-ref cell split from five more modules
  (`check_trajectory._split_refs`, `gen_okf.split_refs`,
  `plan_coverage.split_refs`, `plan_artifacts._split_tokens`,
  `schedule._split_refs`), and `kitlib.spine.is_example` absorbs
  `gen_release_checklist.is_example`.
- `kitlib.evidence.render_fields(record, fields, fmt)` is NEW — the `k = v`
  block renderer `kitlib.stage` shares with it.
- `wi_convert.work_dir_for` / `.spec_paths` now re-export
  `kitlib.registry.spec_work_dir` / `.spec_files`.
- `spine_carrier.needs_for_root(root)` is NEW — the root-relative need-row read
  `traj_parse._sn_rows` and `gen_okf.sn_rows` each wrapped. It lives on the
  carrier rather than in `kitlib` because `kitlib` may import no sibling of
  `scripts/`.

**If you only overwrite kit files, you need do nothing.** Every former name
still resolves, under the same spelling, and answers identically — these are
re-exports, not renames. No call signature, derived value, registry cell or dial
changed.

**If you have your OWN copy of any of these** — a report script with its own
`;`-or-whitespace ref split, a tool that strips `.py` off a `Module` cell by
hand, a checker that re-reads `[checks]` — this is the moment to import instead.
The ref splitter is the one this kit watched drift in the wild: a copy that
split on `[;,]` alone read a whitespace-separated pair as one garbage token and
matched nothing, silently.

**Two things worth knowing about the census that found these**
(`scripts/check_dupes_census.py`, warn-only, baseline in `docs/stack.ini`
`[dupes-census]`): it is stamped at `0 / 0 / 0` here, which is a READING and not
a floor — a new duplicate re-appears as a WARN — and it is blind to a copy that
renames the constant it reads, which is how one of the four `norm_module` homes
above stayed invisible until the others consolidated.

### The registry schema of record and the TOML emitter move into `kitlib.spine` [since 23890e5d]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**No new file again** — the package is the same nine modules, and the last two
things `bootstrap.py` restated instead of importing now live in one of them.
What moved, all as re-exports under their existing spellings:

- `spine_carrier.SPINE_TIER_KEYS` / `.OFFSPINE_KEYS` / `.REGISTRY_KEYS` — the
  per-tier **schema of record** — are now `kitlib.spine`'s, bound on the carrier.
  If you add a column to a registry tier, the reviewed edit is in
  `scripts/kitlib/spine.py` from here on; the carrier still answers with the
  same table object.
- `wi_convert.toml_string` / `.toml_value` / `.render_frontmatter` are now
  `kitlib.spine.toml_string` / `.toml_value` / `.toml_fields`, re-exported. The
  TOML emitter had three homes in the kit and one of them (`bootstrap`'s) escaped
  only the backslash and the quote, so a cell carrying a tab produced a file
  `tomllib` refuses to read back. Two of the three are now one; the third
  (`migrate_carrier.toml_scalar`, which promotes a long cell to a multi-line
  string) is a different rule with one caller and stays.

**If you only overwrite kit files, you need do nothing.** Every former name
resolves and answers identically. The one behaviour that changes is the
scaffolder's: it emits its non-Python `OI-3` brief in the schema's key order
(byte-identical to before for every shipped stack) and **raises** on a key the
open-items tier does not declare, rather than writing a brief that renders empty.

**If you have your OWN copy** of a TOML writer for these files, this is the
moment to import `kitlib.spine`'s instead.

### `Hat-Refs` gains its WRITE instruction, at the tier that mints the row [since 0069b6a6]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**Kit-owned file — overwrite it and move on:** `skills/spine-authoring/SKILL.md`
(then `python project-trajectory/scripts/bootstrap.py --dest . --sync` to
re-materialize your per-agent copies; `gen_skills_index.py --check-agents` is
the drift gate).

**What changes for you:** nothing mechanical — **no schema, checker, gate or
brief moves**. The `Hat-Refs` entry above shipped the cell and its detectors but
left the writing to judgement, and judgement with no stated rule fills the cell
by pattern. The skill now carries the rule, at SR (`§2(c2)`) and LLR (`§3`):

- **Attribute a hat only where THAT hat's own `listens_for` names a failure the
  row prevents** — not "which lens could be held up to this row". The second
  reading is the one that ruins the column: if your roster's hats are mostly
  `applies_when = "always"`, it puts every name in every cell.
- **An empty cell is an answer** (it reads *not recorded*, never *no perspective
  applied*), and two shapes earn it: a row naming a hat in order to **refuse**
  it as a basis, and a row whose attribution's subject is gone.
- **An LLR records only what its own decomposition raised** — a restatement of
  the derivation rule the previous entry already carries, now sited where the
  child row is written.

**Why the skill and not the planner brief.** The obvious other home was
`prompts/dual-plan-planner.template.md`, the one consumer of the
`{{HAT_QUESTIONS}}` block — but its output contract is a **plan table of
proposed work items**, and it mints no spine row at all, so a write instruction
there would be unfollowable by construction. If you have re-carried that brief
with an output contract that DOES mint SR/LLR rows, this is the entry to read
twice: the instruction belongs wherever your minting session actually reads.

### The hats roster gains an OPTIONAL-key concept: `knowledge` [since 46dcac8a]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**What changed.** `scripts/hats.py` refused any row key beyond the three
required ones (`applies_when`, `asks`, `listens_for`) with no notion of an
optional one — so a new field like `knowledge` (knowledge packs derived from a
hat's concern, WI-484 phase 4 / OI-32 (d)) could only be added by making it
MANDATORY on every row. It now declares `OPTIONAL_KEYS = ("knowledge",)`: a key
in that set is no longer an "unknown key" refusal, its presence is validated
(a non-empty list of non-empty strings; a bare string, an empty list, or a
non-string entry is refused BY NAME), and its ABSENCE stays fine on every row —
the strict posture is unchanged for every key not in either set. `hats.py
list`/`applicable` print the field where a row carries it and say nothing where
it does not.

**Take:** the overwritten `scripts/hats.py` and `registries/hats.template.toml`
(the template gained a commented explanation of the key, no row filling it in —
your `docs/requirements/hats.toml` is owner text and this pack does not touch
its values). Nothing else moves: no schema-breaking change, no new required
field, no checker or gate reads `knowledge` yet.

**What you must do.** Nothing mechanical unless you want the field: your live
roster keeps parsing exactly as before. If you want to cite knowledge packs
from a hat, add `knowledge = ["docs/knowledge/…"]` to that hat's row yourself —
this pack does not fill values into owner text.

### The interface tier sheds `direction` and renames its endpoints to `provider` / `consumers` [since 55d1cb77]

The last piece of the 2026-08-15 rework's ruled end state (owner ruling on
`OI-60`, option (a), 2026-08-23), and it is a **schema change to every IF row**.
Applies to any adoption carrying a populated `docs/requirements/interfaces.toml`;
a repo still on the `-000` placeholder just overwrites the template.

**What the row looks like now.** Three cells become two, and flow stops being a
column:

| was | now |
|---|---|
| `direction = "Provides"` / `"Consumes"` | *deleted* — flow is the SHAPE of the row, `provider` → `consumers` |
| `this_project` (this side) | `provider` on a Provides row; folded into `consumers` on a Consumes row |
| `counterpart` (the far side) | `consumers` (a LIST) on a Provides row; `provider` on a Consumes row whose far side is the provider or the medium |

**Then `provider` is dropped wherever it is DERIVABLE**: an `owner` that is a
design row naming exactly one `module` IS the provider. The cell survives only
where the derivation cannot run — a requirement owner (which names no module),
an owner naming several modules (a set, not the fact), or a provider that is a
file medium or an `external:` party. `trace.py` gains a warn-only advisory naming
any row that states a provider its owner already derives.

**The migration, in order — and measure before you edit.**

1. **Classify every `Consumes` row before you touch it.** The far side is one of
   three things and only you know which: the **provider** module, the **medium**
   consumed (a file or directory — that becomes `provider`, which is honest: it
   is the side the contract is served from), or a **consumer class / reader set**
   (`external:downstream adopter`, or the other measured readers of one file). On
   that third class both cells are consumers: they merge into `consumers`, and
   the row states NO provider, because none was ever recorded. The kit's own 135
   rows split 51 + 5 carrier, 12 medium, 16 consumer-class, 5 reader-set, 46
   `Provides`. Guessing here silently reverses seams; a row you cannot classify
   is a row to stop on.
2. **Rewrite the cells** per the table above, `consumers` always a LIST.
3. **Drop `provider`** on every row whose owner derives it. Run
   `python scripts/trace.py` and read the *Provider derivability advisories*
   section of `docs/test/report.md` — it names what is left to drop.
4. **Take the readers as one set**: `kitlib/spine.py` (the schema plus the new
   `seam_provider`/`seam_consumers`/`seam_endpoints` resolvers), `spine_carrier.py`
   (the column map plus `llr_modules`), `trace.py`, `trace_text.py`,
   `check_trajectory.py` (`load_ifs` now RESOLVES each row and `load_seams` is the
   one live-registry call), `traj_views.py`, `gen_arch_map.py`,
   `gen_components.py`, `traj_parse.py`, `intake.py`, `plan_briefs.py`. A partial
   take leaves a reader looking for a column that no longer exists.
5. **Overwrite `registries/interfaces.template.toml`, `INTERFACES.template.md`
   and `prompts/dual-plan-planner.template.md`**, and re-read `PROCESS.md` §8.

**Two behaviour changes worth expecting.** The `source`/`sink` honesty valve now
marks a ROLE rather than a cell — `source` the row's provider, `sink` its
consumers — which is what both words meant when both were read off
`this_project`. And the How-SW seam graph draws nothing for a row that states no
provider: those rows record readers of a medium the row names only in `contract`,
and the old arrow pointed the wrong way (from the adopter INTO the module).
Recording those media as providers is authoring, per row, and the kit has not
done it.

### An interface `contract` stops restating its owner; `VerifiedBy` and two new checks arrive [since 3cf43e2e]

Four coupled changes to the interface tier (owner ruling on `OI-61`, 2026-08-23).
**None of them breaks a legacy registry**: the new cell is optional, both new
checks are warn-first and never join a failure set, and the generated reference
is opt-in. Take them in this order.

**(a) Thin the contracts that only restate their owner.** Where a row's
`contract` paraphrases what the `owner` row and the module already say — the
whole `<module>.py CLI: --flag does X` family is the worked case — rewrite it as
the crossing and stop:

```
contract = """SR-006's obligation delivered as a CLI at check.py; crosses B-05."""
```

What crosses, who answers for it, which boundary. **Review it per row, never by
regex**: keep (or re-home) any clause carrying a typed fact the owner row does
*not* state — a written artifact, a fail-loud guarantee, an exclusion in a
comparison. The kit's own pass took 27 rows from 7,385 characters to 2,605 and
cleared all four of its over-ceiling breaches; expect roughly two thirds off a
comparable family, and expect a handful of rows to keep a clause.

**(b) Adopt the generated CLI reference, or don't.** `gen_arch_map.py` gains
`--cli-doc FILE` (repeatable, honours `--check`): it reads every scanned module's
`argparse` tree — by AST, never importing it — and splices a flag/help table plus
each module's declared `Contracts: IF-###` line into a
`<!-- BEGIN GENERATED CLI REFERENCE -->` marker pair. It is its own mode and
needs no `--doc`, so adopting it does **not** re-commit the module map that
retired at `WI-455`. To adopt: create the doc with the marker pair, add a
`[generated]` row of kind `cli` naming it (with its markers), and the shipped
`cli-reference` check step + `trunk_step.py --regen` pick it up. Skip all of it
and the step is vacuous — a missing target prints a notice and exits 0.

**(c) Expect new warn-first findings on your `contract` cells.** `trace.py` now
resolves the names a contract *claims*: a `SCHED_*` / `Foo.bar` / `CONSTANT_NAME`
token must exist in the declared source surface (`[paths] src`, symbol mode), and
a path whose first segment is a real directory must exist. A path your
`docs/declared-absences` already declares is resolved, not dangling. The rule is
vacuous — silent — where there is no surface to read (`[arch-map] mode = files`,
a missing source dir), because an empty surface would report every name as dead.
Read the findings; they are the class no form rule could ever see.

**(d) `VerifiedBy` is available and optional.** A new optional IF cell taking a
`TC-###` or an `LLR-###`. **Empty means "verified in its own right"** and is the
ordinary case, so there is nothing to backfill. Fill it only on a *low-level*
seam whose honest answer is that the parent functionality's tests are what cover
it — the position `Verification` cannot state, since its one exemption is
LLR-exemption on an SR and an IF row carries no `Verification` cell at all. Only
resolution is checked, warn-first. Take
`kitlib/spine.py` (the tier schema), `spine_carrier.py` (the column map),
`trace.py`, and overwrite `registries/interfaces.template.toml` +
`INTERFACES.template.md`; re-read `PROCESS.md` §8.

### `kitlib/secret_classes.py` — the credential class vocabulary gets one home [since 2f054aab]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**A new module in `scripts/kitlib/`, and the same copy-it-whole rule.** The
credential PATTERN table — which classes (PEM private key, GitHub token,
GitHub fine-grained token, Slack token, AWS access key id, API secret key,
generic bearer token) each of the commit-hook secrets floor
(`check_privacy.py`'s `KEY_RE`/`TOKEN_RES`) and the session-transcript
redactor (`agent_common.py`'s `redact_secrets`/`_SECRET_RES`) compile — used
to be two independent literals in those two modules. A WI-508 alignment pass
measured them disagreeing on four of five driven samples, **in both
directions**: the worst case, a PEM private-key block was refused at the
commit hook but passed unredacted into a committed transcript, so the durable
artifact was less protected than the ephemeral one. `kitlib.secret_classes`
is the one table both now read.

**If you only overwrite kit files, you need do nothing but include the new
module in the copy.** `check_privacy.KEY_RE` / `check_privacy.TOKEN_RES` and
`agent_common._SECRET_RES` are all still there and still resolve to the same
names; they are now derived from the shared table rather than hand-copied.
**One behavior change, and it is the fix this entry exists to describe:**
`agent_common.redact_secrets` now also redacts a PEM private-key header,
which it did not before. Every other class's matching behavior — on both
sides — is unchanged; the two modules' driving test
(`tests/test_kitlib_secret_classes.py`) pins that directly against the
pre-change literals.

**If you had a local patch to either module's pattern list** — an added
credential shape, a tightened or loosened threshold — that edit is on a
kit-owned file and the deviation review in §2 is where it surfaces. Re-apply
it to `scripts/kitlib/secret_classes.py`'s `SECRET_CLASSES` table (a
`SecretClass(name, scan_pattern, redact_pattern)` tuple; either pattern may be
`None`, a deliberate per-class decision), not to `check_privacy.py` or
`agent_common.py` directly — both now derive their working pattern lists from
that table by comprehension, so a hand-edit on either consumer is silently
shadowed at the next re-sync.

**Nothing in your `docs/` changes**, and no registry cell moves — `SR-017` /
`SR-018` / `SR-176` and their LLR rows are unchanged; this is an
implementation consolidation under the same obligations, not a new one.

### The allow-file parse-honesty arm reaches three more declared exception readers [since e1c01f2b]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**Kit-owned files — overwrite and move on:** `scripts/check_trajectory.py`,
`scripts/check_doc_refs.py`, `scripts/check_need_form.py`.

**Three more declared-exception readers now REPORT a declaring line their
grammar cannot read, instead of silently dropping it.** `docs/provenance-allow`
and `docs/kernel-modules-allow` already did this (a malformed line grants no
exemption either way — fail-safe, unchanged — but a drop that also removes the
entry from every COUNT was itself worth reporting, `trace.read_provenance_allow`'s
own docstring argues why). The same arm now reaches `docs/if-tc-coverage-allow`
(`check_trajectory.if_tc_allow_parse_findings`), `docs/declared-absences`
(`check_doc_refs.declared_absences_parse_findings`) and `docs/need-form-allow`
(`check_need_form.need_form_allow_parse_findings`). Nothing is merged: each of
the five files keeps its own grammar, its own required fields and its own
fail-safe direction — only the "a malformed line is worth naming" behavior is
now uniform.

**What you may notice:** nothing, unless one of your three files already
carries a line the grammar cannot read (no separator; for
`docs/if-tc-coverage-allow`, a first token that does not parse as `IF-###`) —
in which case the next run reports it where it did not before:

- `check_trajectory` — a malformed `docs/if-tc-coverage-allow` line rides
  `if_tc_coverage_findings`' own `[checks] interfaces_check` opt-out and its
  WARN-plain / ERROR-under-`--strict` severity (unlike that function, it does
  NOT share the ≤1-module arch-map vacuity — a malformed line is a fact about
  the file, not about whether the coverage rule currently has anything to say).
- `check_doc_refs` — a malformed `docs/declared-absences` line joins the same
  `findings` list a dangling reference does: WARN plain, `--strict` gates.
- `check_need_form` — a malformed `docs/need-form-allow` line shares that
  checker's own WARN-always / ERROR-only-under-its-own-`--strict` severity
  (still not wired into `check.py` at any bar).

Every well-formed file behaves exactly as before — this repo's own five allow
files were re-verified to parse to what they parsed to before this change; no
existing entry needs an edit.

**If you had a local patch to any of the five parsers** — `check_doc_refs.
load_declared_absences` and `check_need_form.load_allow` keep their exact
prior signatures and return shapes (a new sibling accessor,
`read_declared_absences`/`read_need_form_allow`, carries the malformed-line
half instead), and `check_trajectory.parse_if_tc_allow` keeps its pinned
2-tuple return for the same reason. Re-apply your patch to whichever function
you touched; nothing downstream of it needed to change shape.

### `scripts/acceptance_record.py` — the acceptance record leaves the checker [since c3bc6e07]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**Kit-owned files — overwrite and move on:** `scripts/check_trajectory.py`,
`scripts/acceptance_record.py` (NEW), `scripts/intake.py`,
`scripts/kitlib/git.py`, `scripts/bootstrap.py`.

**A NEW SHIPPED SCRIPT, and a scaffold without it cannot run the checker.**
`check_trajectory.py` imports `acceptance_record` UNGUARDED and joins its
findings to the failure set, so copy the new file across with the rest — it is a
`bootstrap.MAPPING` row, so a re-bootstrap or a `--repair` places it for you.

**What moved, and nothing else did.** 677 lines came out of
`check_trajectory.py` VERBATIM: the §A5.1 approved/traced cell split
(`SPINE_TRACED_CELLS`, `SPINE_APPROVED_CELLS`, `spine_cell_class`,
`traced_cells`), the two-tree comparison (`SPINE_CSVS`, `_spine_rows_at`,
`_spine_revs`, `split_changed_cells`, `staged_spine_amendments`), the two staged
warns (`staged_spine_findings`, `staged_hat_refs_findings`) and the mirror
invariant in both forms (`staged_snapshot_findings`,
`committed_snapshot_findings`). The boundary: **what compares two git trees is
in the new module; what reads the working tree stayed.**

**What you may notice: nothing.** `check_trajectory.py` re-exports every one of
those names under its former spelling, so `check_trajectory.staged_spine_
amendments(...)` and the rest still resolve. CLI console output and exit codes
are unchanged — measured, not asserted: nine driven CLI paths and 56 API probes
capture-diffed empty against the pre-change tree.

**If you call these from your own code**, prefer the new home
(`import acceptance_record`) — that is what this kit's own `intake.py` now does,
which removed its import of a ~5,000-line validator entirely. The re-exports are
not deprecated and nothing warns; they are how the move cost no caller anything.

**One shared helper widened:** `kitlib.git.git_out(root, args)` gained an
optional third parameter, `stdin=None`, and absorbed `check_trajectory._git` —
a fourth copy of the "git, or None" pattern that the D-8/`OI-16` consolidation
missed because the extra argument made it look like a different function.
Existing two-argument calls are byte-for-byte unaffected. **If you had a local
copy of that pattern**, this is the moment to alias it (`_git = kitgit.git_out`)
rather than carry a fifth.

**Registry side, if you traced these rows:** three LLR `Module` cells re-point
to the new module. `Module` is a TRACED cell, so this amends no attested prose
and arms no re-attest window; re-point yours the same way if your registry names
the old home for the amendment or mirror rules.

---

### The contract may live beside the code, and the `Contracts:` marker tightens [since 8cf9e23d]

*(Anchored at the preceding commit — an entry cannot know its own SHA.)*

**Kit-owned files — overwrite and move on:** `scripts/gen_arch_map.py`,
`scripts/check.py`, `scripts/trunk_step.py`, `registries/interfaces.template.toml`.

**(a) READ THIS ONE EVEN IF YOU ADOPT NOTHING BELOW — the `Contracts:` marker
now has to OPEN its line.** It used to be "the line contains the word
`Contracts`", which harvested ids out of prose that DENIED a declaration: the
kit's own `handback.py` says *"No `Contracts:` line, deliberately: the integrator
seam this extends is IF-080"* and the old rule read that as declaring `IF-080`.
The new rule strips a leading `#` and requires the line to PARSE:
`Contracts:` followed by a comma-separated `IF-###` list, optionally then prose
after an em dash, hyphen, colon or parenthesis. Line-start alone was not enough —
`Contracts: not IF-080; an example, not a declaration` opens correctly and would
still have leaked IF-080 under a "harvest every IF token on the line" rule.

*What this costs you:* a module whose marker sits MID-LINE — e.g.
`"""Module A. Contracts: IF-003, IF-004"""` — no longer declares anything.
All 57 anchors in the kit's own tree already open their line, so the kit saw no
loss; your repo may differ. **Find yours before upgrading:**

```
grep -rn "Contracts:" --include="*.py" . | grep -v ":Contracts:" | grep "IF-"
```

Anything that prints and is a real declaration must move the marker to the start
of its own line. A hit that is prose (a denial, a cross-reference) is now
correctly ignored — that is the fix, not a regression.

**You are not left to find them by grep alone.** `gen_arch_map` reports both
lossy forms by name — a marker-shaped line whose id list will not parse, and a
`Contracts:` carrying ids mid-line — so an upgrade tells you what stopped
declaring instead of dropping it in silence. Do not bump each IF row's
`version`: the marker syntax changed, the interface semantics did not.

**(b) Adopt the generated interface reference, or don't.** `gen_arch_map.py`
gains `--contracts-doc FILE` (repeatable, honours `--check`), the exact shape of
`--cli-doc`. After its marker line a module may state each contract as a block
opening `Contract IF-###:`, running to the next such line, a blank line, or the
end of the docstring; wrapped lines join into one paragraph. The opener is
`Contract IF-###:` and not a bare `IF-###:` on purpose — a bare id-colon is
ordinary docstring prose (`IF-001: legacy identifier retained`, a mapping table,
an example), and only a form nobody writes by accident is safe to hard-fail on.
Four things raise `ContractsGrammarError`: a body before the marker line, a body
for an id NOT on it, a second body for one id, and a body carrying an HTML
comment (the text is spliced into generated Markdown and must not be able to
close its own end marker). To adopt: create the doc with a
`<!-- BEGIN GENERATED INTERFACE REFERENCE -->` / `<!-- END ... -->` pair, add a
`[generated]` row of kind `interface-reference` naming it with its markers, and
the shipped `interface-reference` check step plus `trunk_step.py --regen` pick it
up. Skip all of it and the step is vacuous — a missing target prints a notice and
exits 0.

*What it buys:* the contract sits beside the code that must honour it, so a
rename moves the two together and the registry cell can state what crosses and
point rather than restate. *What it costs:* a declared seam with no body is
listed in the reference as unstated rather than dropped, so adopting the doc
before writing any bodies produces a document that is mostly gaps — which is the
honest picture, and the reason it is opt-in.

### The interface row becomes one owner, its far side and a typed statement [since 088a6cca]

**Kit-owned files — overwrite and move on:** `scripts/kitlib/spine.py`,
`scripts/spine_carrier.py`, `scripts/migrate_carrier.py`, `scripts/trace.py`,
`scripts/trace_text.py`, `scripts/check_trajectory.py`, `scripts/gen_arch_map.py`,
`scripts/gen_components.py`, `scripts/gen_okf.py`, `scripts/gen_release_checklist.py`,
`scripts/intake.py`, `scripts/plan_briefs.py`, `scripts/traj_parse.py`,
`scripts/traj_views.py`, `registries/interfaces.template.toml`,
`INTERFACES.template.md`, `PROCESS.md`, `PROCESS_OPTIONS.md`.

**Your registry changes SHAPE, and the converter does the mechanical half.**
An `IF-###` row is now `owner` (the providing THING — a module path, a file or
directory path, or `external:<party>`; **never** an `SR-###`/`LLR-###`),
exactly one of `requestors` / `consumers` (the key IS the direction: requestors
put information into the owner's surface, consumers take what it emits),
`channel` (closed: `cli` `exit-code` `stdout` `file` `call` `env` `git`
`bytes`), an optional `data` (≤160 characters, the alphabet or schema pointer)
and the unchanged `version` / `status` / `rationale` / `verified_by` /
`carried_by` / tie-backs / `component` / `notes`. **Four cells leave:**
`provider` (folded into `owner`), `req_refs` (the requirement is reached
through the owner — the design rows whose `module` names it, or the module's
`Implements:` line), `signal` and `signal_note` (subsumed by `channel`).
`contract` stays as a LEGACY cell, read and counted by one warning, until its
content has moved into the owner's `Contract IF-###:` body; the arming slice
retires it. Run, from your repo root, with the kit checkout you are syncing to:

```
python <kit>/scripts/migrate_carrier.py --if-shape --check   # report only
python <kit>/scripts/migrate_carrier.py --if-shape           # rewrite in place
```

It rewrites each old-shape row in place (comments and order kept): `owner` from
the stated `provider`, else from the owner design row's single `module`;
`channel` SEEDED from the owner's kind (`call` for a module, `file` for a file
or directory, `bytes` for an `external:` party) — a seed, and the report says
so per row; `consumers` kept as `consumers`; the four retired cells dropped.
**Nothing leaves unseen:** every dropped `req_refs` value is printed in the
report beside its row, and every row whose owner could not be derived (an
`SR-###` owner with no `provider` — a published medium no cell ever named) is
listed for you to name by hand; until you do, `trace.py --strict` names it.
Then read each row once: move `consumers` to `requestors` where the far side
puts information INTO the owner (callers, invokers, writers), and confirm the
seeded `channel`. **Find the rows the converter could not finish:**

```
grep -n "^owner = \"\(SR\|LLR\)-" docs/requirements/interfaces.toml
```

*What replaces the `req_refs` grep* ("which seams does SR-012 touch?"): join
the other way — the SR's design rows name modules, and those modules own
rows — or read the module's `Contracts:` marker. The planning briefs now hand
a planner `Owner`, the far side, `Channel` and `Data` instead of the prose
`Contract`. Do not bump each row's `version`: the row's shape changed, the
interface semantics did not.

**Mint header-first from now on** (PROCESS.md §8): a work item that creates a
module mints its seam rows and the module's stub header before any code, so
parallel workers read the same home the finished module will have.

### The definition gate is armed [since 816090cd]

**Kit-owned files — overwrite and move on:** `scripts/kitlib/spine.py`,
`scripts/trace.py`, `scripts/check_trajectory.py`, `scripts/migrate_carrier.py`,
`scripts/gen_okf.py`, every CSV-reading script, `registries/interfaces.template.toml`,
`INTERFACES.template.md`, `PROCESS.md`.

**What reds now, and where.** `check_trajectory --strict` fails an interface
row with no stated definition: its owner declares it on a `Contracts:` line but
states no `Contract IF-###:` body ("declared, not stated"), or its header is
refused by the contract grammar, or a source declares a row the registry owns
to another in-tree source; an owner that declares nothing only warns (the
migration list). `trace.py --strict` fails a registry still carrying any of the
five retired cells, by KEY PRESENCE — a TOML row that sets one, even empty, or
a legacy CSV header that still declares the column (delete it) — `contract`
included, which the previous entry left as a counted warning. Both share the `[checks] interfaces_check` opt-out. **Find
the rows that will red before you upgrade:**

```
python <kit>/scripts/migrate_carrier.py --if-shape --check   # every row still carrying `contract`
python <kit>/scripts/gen_arch_map.py --src <src> --contracts-doc docs/interface-reference.md   # the "Declared, not stated" list
```

Each `contract` cell's text moves into the owner's header as its `Contract
IF-###:` body, then the cell is deleted; the converter reports the rows and
never drops the cell, because its content has no mechanical home.

**Where an `external:`-owned row is stated:** by the kit module on its far
side — the consumer that reads the external surface, or the requestor that
drives it — since the external party's header is not yours to write. Add the
row's id to that module's `Contracts:` marker and write the body there as
"our reading of" the surface: what is read or sent, what is assumed, what a
failure does. A module that is not the far side may not state it.

**A CSV registry may now carry the `#` header** (a `Contracts:` marker and
bodies at the top of `performance-budgets.csv`, say): every kit reader strips
a leading comment block before the header row, through the one shared reader
`kitlib.spine.csv_body`. A CSV your OWN tooling reads must skip it the same
way, or add no header to that file.

### The armed gate's blind spots close: a refused header, a retired column, a row with no in-tree endpoint [since 7fc42a5a]

*(Two commits: a cross-family adversarial round over the arming slice, then the
follow-on that minted the arms it surfaced — the kit's own registry grew to 163
rows there, which is the kit's spine and changes nothing in yours.)*

**Kit-owned files — overwrite and move on:** `scripts/trace.py`,
`scripts/check_trajectory.py`, `scripts/gen_arch_map.py`,
`scripts/kitlib/spine.py`, `scripts/spine_carrier.py`, `scripts/agent_route.py`,
`scripts/intake.py`, `scripts/check_flows.py`, `scripts/gen_okf.py`,
`scripts/schedule.py`, `scripts/derive_stage.py`, `scripts/check_perf.py`,
`scripts/integrate.py`, `scripts/subagent_gate.py`,
`registries/interfaces.template.toml`, `INTERFACES.template.md`, `EXAMPLE.md`,
`PROCESS.md`, `gitignore.template`.

**(a) One refused header used to disarm the WHOLE gate.** A source whose
`Contracts:` header the contract grammar refuses — an empty `Contract IF-###:`
opener, a body before its marker, a duplicate body, an HTML comment in a body —
was caught for the whole scan and answered "no surface", so one malformed
docstring anywhere in your tree made `check_trajectory --strict` exit 0 with
output byte-identical to a clean tree. A refusal is now the gate's FOURTH
finding shape, naming the source, and the scan continues past it;
`gen_arch_map --contracts-doc` still raises on the same header. **And,
correcting the previous entry, which overclaimed it: an owner that declares
nothing only WARNS** — the migration list, visible in the reference's summary
line, not a finding.

**(b) The five retired cells are found by KEY PRESENCE, per registry.**
`contract`, `provider`, `req_refs`, `signal`, `signal_note`: a TOML row that
sets one — even to `""` — or a legacy `interfaces.csv` whose HEADER still
declares the column is one `trace.py --strict` finding per retired key, naming
the rows, or the header column once. The old rule read VALUES, so an empty
retired column in a CSV header passed forever. The remedy is a one-line edit
either way: delete the key, delete the column.

**(c) A row with no in-tree endpoint is refused**, as the template header now
states it: "A row whose owner AND far side are all `external:` parties has no
in-tree endpoint — no module whose header can hold our reading of the surface —
so it is not a seam of this repo, and `trace.py --strict` refuses it." Such a
row owed its definition nowhere. State a repo-to-repo seam in the OWNING repo
and link it from the consuming repo as an `external:`-owned row with an in-tree
far side; a true crossing of your system boundary is a row in `external.toml`.

**Find the rows that will red before you upgrade:**

```
python project-trajectory/scripts/trace.py --root . --strict            # the retired-key and no-in-tree-endpoint lines
python project-trajectory/scripts/check_trajectory.py --root . --strict # "refused by the contract grammar"
grep -rn '^Contract IF-[0-9]*:\s*$' --include="*.py" .                  # an opener whose body is empty
```

**Four smaller changes in the same range.** `kitlib.spine.csv_body` treats
BLANK lines before the header as preamble — a blank between a `#` header block
and the header row used to become the header itself, hiding every column — and
it finally reaches every kit reader, which the previous entry claimed before it
was true: `agent_route` (the agents CSV carrier), `intake`'s legacy carrier read
and `spine_carrier.columns` were still raw, so a `#`-headed CSV now reads
identically everywhere. **`gen_arch_map.py` changes behaviour for any script of
yours that combines its flags:** one invocation naming several of
`--backlink-coverage`, `--cli-doc`, `--contracts-doc` runs EVERY named mode, in
that order, and exits with the worst code — before, only the first ran, so
`--check` could report a green over a stale target. `schedule.py` refuses
`simulate --jobs` below 1 with exit 2 through argparse instead of a `ValueError`
traceback, and its Usage puts `--root` before the subcommand, where argparse
always required it. `gen_okf` reads the text after a comment's `-->` on the same
line when it derives a Process Guide summary from a doc; it used to drop it.

**One line to copy by hand:** `gitignore.template` gains `out/subagent-gate.log`,
the PreToolUse spawn gate's best-effort decision log, an untracked cache — and
`.gitignore` is merged by hand (ADOPTING.md).

**Shipped texts re-stated, worth re-reading if you teach from them.**
`EXAMPLE.md` §9 and §10 show the one-owner row shape: the header body beside the
code, and the coordinator rows as `external:`-owned rows with an in-tree far
side. `INTERFACES.template.md`, `registries/interfaces.template.toml` and
`PROCESS.md` §8 say the undeclared owner warns and name the refused-header
shape; the two template headers state the no-in-tree-endpoint rule.

### The work-item schema gains `Adjudicates` — the scope of an adjudication's act [since d54bae41]

**What changed.** The work-item row schema (`wi_convert.COLUMNS` and its read-side
twin `kitlib.registry.WI_COLUMNS`) gains a 19th column, `Adjudicates`: the
`;`-joined registry row ids an adjudication was minted OVER. `intake`'s
first-approval mint writes it, and `adjudicate_brief` intersects the brief's LIVE
re-derivation with it, so the approval act cannot reach a row no merge handed it.
Empty on every row that is not an adjudication.

**Migration: none, if you carry the FOLDER home** — which is the live home since
Phase 2c. The column is a frontmatter key (`adjudicates`), and a key a spec file
does not carry reads as an empty cell, which is what every pre-existing row means.
Nothing to add, nothing to re-scaffold.

**If you still carry the legacy `docs/requirements/work-items.csv`:** add
`Adjudicates` as the last header cell and a trailing comma on every row.
`wi_convert.load_csv` REFUSES a header that is not the declared schema, by design
— a converter that guessed at an unknown shape is how a column gets dropped — so
the refusal names the mismatch rather than silently losing a cell. This is the
same one-cell migration the `Supersedes` and `Brief` columns needed and, unlike
those two, it is written down: **that omission is the reason this entry exists**,
so if your header predates either of them, add all three at once.

### `supersedes` accepts a LIST of ids — and now refuses two shapes it used to mint [since 36395b54]

**What changed.** A successor's `supersedes` may name SEVERAL predecessors, as a
TOML list, because a consolidation absorbs several rows into one row that carries
all of them. A bare id string is unchanged in every respect — same cell, same
bytes in the spec file — and `intake.supersedes_ids` is the one reader of both
spellings, so the registry cell stays `;`-joined and every dependent of every
absorbed row is re-pointed in ONE pass.

**Migration: none for the value; TWO NEW REFUSALS to know about.** This entry
exists for the half that is not additive — the mint is all-or-nothing, so either
refusal stops the whole intake at a merge rather than minting a bad row:

1. `intake._draft_refusal` now checks the SHAPE of a hand-authored
   `## Dispositions` block's `supersedes`: every entry must match `WI-<digits>`.
   A block that carried prose there ("the row above", a title, a bare number)
   used to mint and simply re-point nothing; it now refuses by name.
2. `intake._mint_shape_refusal` gained a LIVENESS arm: a `supersedes` naming an
   id that is no row in the pre-mint registry refuses. A typo'd id used to leave
   the row it meant to absorb queued beside its own successor, silently.

If your loop stops at a merge with `every entry must be a WI-### id` or `no live
registry row`, the disposition block is the thing to fix — the refusal names the
offending token and nothing was minted.

**AMENDED by the round-2 review, same migration (none), two more refusals.**
(3) A hand-authored `supersedes` STRING must now be exactly one `WI-###` id;
several ids are a TOML list. The `;`-joined spelling is the WRITER's (it is how
the registry cell round-trips) and was never a documented authoring form —
`supersedes = "WI-1;WI-2"` in a `## Dispositions` block now refuses with `a
string names exactly ONE WI-### id`. (4) A draft may not supersede a row that is
already `restructured`: lineage does not chain, so name the row that absorbed it
instead (`naming a row that is ALREADY restructured`). Both refuse before
anything is written.

### A fourth terminal work-item status, `restructured` [since 891a5b24]

**What changed.** The work-item status vocabulary gains a fourth terminal word,
`restructured`, with the directory `docs/archive/work/restructured/`. A row lands
there when a **consolidation** absorbs it into a successor: several overlapping
queued rows are replaced by one row that carries all of them. Its scope text
stays byte-identical and its `## Deliverable` is exactly one line,
`Restructured into WI-<successor>.`

It exists because neither sibling can carry that meaning. `cancelled` says the
scope was REFUTED, and says it loudly — `intake.context_block` briefs every later
row on the same SRs with the cancelled precedent "do not re-propose the refuted",
so an absorbed row filed as cancelled would tell its own successor not to build
it. `partial` says a lane stopped early, and owes a per-close report under
`docs/handbacks/` plus a minted disposition, neither of which a consolidation
produces.

Its `## Deliverable` is PARSED, not merely required to be non-empty: R-A refuses
anything but the exact line above (several successors comma-separated, and
surrounding whitespace ignored), and every successor it names must be a DISTINCT
FORWARD CARRIER — a registry row, not this row itself, named once, not itself
`restructured`, and naming this row back in its own `Supersedes` cell. The last
two make a chain (A → B → C) and a cycle (A ↔ B) unrepresentable rather than
merely unlikely: a reader following the record lands on the absorbing row, never
on another redirect (that row may since have closed `done`, `cancelled` or
`partial` — liveness is "is a registry row", not "is still open"). A hard error, like the rest of R-A. Its `SpecRef`, on the other hand, is a
MAY: R-F carves out both terminals whose work CONTINUES in a successor
(`partial` and `restructured`), so the cell may stay or be cleared. If you carry
restructured rows written before this, check the two cells; nothing else changes.

Terminal means terminal: nothing re-claims a restructured row, and no LANE may
close into one — `kitlib.station.CLAIMED_OUTCOMES` and `integrate.Outcome` are
deliberately unchanged, so only a consolidation close or a hand trunk commit
files a row there. Its inbound hard edges are re-pointed to the successor at the
close; an edge still naming it is reported as a dead one by both the scheduler
(`waiting:hard-pred-restructured:`) and `check_trajectory.dead_dependency_findings`,
never silently satisfied.

**Migration: additive — you gain a folder, nothing you hold changes.** No
existing row, cell or file means anything different. Two optional steps:

1. `mkdir -p docs/archive/work/restructured` and put a `.gitkeep` (or a README)
   in it, so the folder is tracked — this is what `bootstrap.py` now scaffolds
   for a new repo. You can also skip it: the folder is created on demand the
   first time a spec moves there (`spec_move.py` makes the destination's
   parent).
2. If your `docs/work/README.md` predates this, its location→status table and
   its "three terminal states" prose are now one row and one word short. The kit
   copy (`project-trajectory/work/README.template.md`) carries the updated text;
   the file is yours to own, so re-copy or hand-edit as you prefer.

Nothing detects a missing folder, because nothing needs to: an absent status
directory reads as zero rows in that state, which is what it means.

### The merge gate reads the ROUND FILES, not a hand-authored rollup [since 6e19da1e]

**What changed.** `integrate._verdict_gate` no longer requires
`docs/reviews/WI-<n>-REVIEW-A.md`. It computes its predicate over the round
files your loop already writes — `docs/reviews/<train>/<NNN>-REVIEW-<X>-<sha7>.md`
— restricted to rounds a **logged reviewer session** produced (the coordinator's
own committed session log `docs/iteration/<train>-<NNN>-*.log`, whose `# phase:`
header names a REVIEW phase). An implementer-authored file in the review path is
therefore not a round, which it used to be able to become.

And the governing rule changed from an ORDERING to an IDENTITY. A verdict counts
only if it names the branch's current **non-record tree** — the tree with
`docs/reviews/`, `docs/log.d/` and `docs/iteration/` removed. There is no
timestamp comparison left: a commit that changed the work changed the tree, so
the verdict simply no longer names it, and a commit that only recorded the
process cannot invalidate anything. (`docs/work/` is IN the identity, exactly as
it was in the retired comparison.) The identity is read at the branch's WORK TIP,
so a station refresh still does not stale an honest APPROVE.

Two additions ride with it, both optional for you:

- **`Review-Verdict: APPROVE|CHANGES-REQUESTED rounds=<N> tree=<64 hex>`**, a
  commit trailer the coordinator writes on the commit that records a round — the
  `Bar-Green:` pattern applied to a verdict. It is ADDITIVE and costs you nothing
  until your loop writes one; the gate reads it as a cross-check (a trailer that
  names the tree under judgement and contradicts the rounds refuses) and never as
  an accept path. `N` is the number of completed review cycles represented at
  that governing tree (a dual REVIEW-A/REVIEW-B cycle still counts once); rework
  changes the tree and starts that count over.
- **`gen_verdict_rollup.py`**, which regenerates a human-readable per-review-scope
  rollup into `docs/reviews/rollup/<train>.md`. It is declared in
  `docs/stack.ini [generated]`, gated by `--check`, run by `trunk_step.py --regen`,
  and **never read by the gate**.

**Migration: a window, and you are inside it if you run `review-policy = 1`.**
For the length of the window the gate accepts EITHER the round-file evidence or
a legacy hand-authored `docs/reviews/WI-<n>-REVIEW-A.md`, and **warns on stderr**
whenever the legacy path is what cleared it. The legacy rollup is judged by the
same identity rule (it names this tree or it does not count), so a rollup that
used to clear the gate still does.

**At `review-policy = 2` there is no window**, deliberately: that dial declares
two INDEPENDENT reviewer phases, and one hand-authored document is one author's
word — honouring it would clear both phases on a single reviewer. If you run
policy 2 on legacy rollups today, your first merge after taking this kit refuses
with *"the governing round(s) at this tree are not an APPROVE (REVIEW-A,
REVIEW-B)"*: draw the rounds, or sit at policy 1 for the length of the window.

Three steps, in the order that costs least:

1. Do nothing and keep merging. Read your integrator's stderr: every WARN naming
   `LEGACY hand-authored rollup` is a lane that would stop once the window
   closes.
2. Add the two `[generated]` and `REGEN_STEPS` rows if you carry your own copies
   of `docs/stack.ini` and `trunk_step.py` — the kit ships both, and an adopter
   who takes `trunk_step.py` without the `docs/reviews/rollup/` declaration will
   have a lane commit a generated artifact.
3. Add `[attestation] adjudication_review` to `docs/process.toml` (see the entry
   below) if you run adjudication lanes.

The window closes when the kit says so, not on a date; nothing here is removed in
this change.

### `[attestation] adjudication_review` — whether a judgement gets its own round [since 6e19da1e]

**What changed.** A new dial over the closed alphabet
`"never" | "when-minting" | "always"`, shipped at `"when-minting"`. It decides
BOTH whether the loop schedules a review round after a committing `ADJUDICATE`
session and whether the merge gate demands that lane's verdict — one reader,
`agent_common.adjudication_review_owed`, so the two cannot come apart.

Before it, `ADJUDICATE` was in `agent_loop.NON_BUILD_PHASES` (no round was ever
scheduled) while the gate demanded a verdict from every merged WI. If you run
adjudication lanes on an older kit, every one of their merges is a stop that only
a human can clear. That is the defect this closes.

`when-minting` demands a round when the verdict drafts ANY successor at `spine`
or `high-risk`, or when its brief is `consolidate` — the cases where the
judgement creates exclusive work or moves scope. An amendment that only
recommends a flip, a red-tc drafting ordinary fix rows, and a clean-close spot
check get none.

**Migration: additive, with a default that changes behaviour.** An undeclared key
reads as `"when-minting"`, so taking this kit CHANGES what your adjudication
lanes are asked for: most stop owing a verdict they could not produce, and a
minting one starts having a round drawn for it. Declare `"always"` in
`docs/process.toml [attestation]` if you want the old intent (now actually
implemented rather than merely demanded). The value is refused at preflight if it
is not one of the three words — a typo is loud, not a silent fallback.

### A committing DESIGN-CHECK arms the review round itself [since 87421a12]

**What changed.** After a `CHANGES-REQUESTED` round under a loop-held tier the
escalation ladder re-arms a `DESIGN-CHECK` session, which runs the worker brief
with the findings attached — so its commit IS the rework. Until now only a
`BUILD`-phase commit armed the next review round, so every cycle ran a second
`BUILD` session whose only job was to produce a commit: it re-verified the
design-check's work and re-ran the full suite inside its turn. Measured on one
lane (WI-579, 2026-09-03, eleven rounds): 13 such sessions, 5.1 h, against 4.4 h
of actual rework and 1.2 h of review. `agent_loop.build_bookkeeping`'s
`DESIGN-CHECK` arm now records the session as the committing build (its family
is the one the reviewer must differ from) and schedules the round, exactly as
the `BUILD` arm does. A non-committing design-check still arms nothing and the
next phase still resets to `BUILD`.

**Migration: behavioural, no file changes.** A loop-held run whose lane took a
`CHANGES-REQUESTED` verdict now goes design-check → review instead of
design-check → build → review. If you relied on the extra build session as a
same-family second look at the design-check's rework, the reviewer round is
that look. Nothing to edit; re-sync the script.

### Four batch-lane defects: the walk, the two closes, and the mechanical-close peel [since f4ca1bd5]

*(Superseded in part by "One work item per lane: the spine batch retires"
below: a lane no longer carries a multi-row assignment, so none of these
batch shapes can arise; the closes and the peel now refuse them.)*
**What changed.** Four independent fixes, all specific to a lane carrying a
MULTI-ROW `--wi 'A;B;C;D'` assignment (the §A4 spine batch). A one-row lane hits
none of them and observes none of the fixes. Measured 2026-09-03 on one
four-row lane plus the WI-586 adjudication merge.

1. **The walk asks the tree as well as the trailer.**
   `agent_loop.current_assignment_wi` counted a row done with once its `WI:`
   trailer was committed, while `integrate.finished_branches` asks whether the
   spec has left `active/<branch>/`. A row whose session committed the trailer
   and ran out before its close ritual satisfied one reader and not the other:
   the walk stepped past it for the rest of the lane and the branch never
   counted as finished. A row is now BUILT only when both halves hold, and the
   tree read is `integrate.claimed_ids_on_branch`, beside `finished_branches`.
2. **Neither close treats a row the lane already closed as its own.** Both
   `handback.close_partial` and `handback.close_adjudication` read the claimed
   set off the TRUNK, which lists every row of a batch. `close_adjudication`
   read an already-moved spec as "cannot read the claimed spec" — which
   `dispatch._close_done_adjudication` turns into `EXIT_PREFLIGHT`, ending the
   whole run over a lane that owed nothing — and `close_partial` would have
   moved such a row a second time, overwriting the outcome the lane itself
   declared. `handback.open_claimed_specs` is the one filter both now apply; an
   empty result is the documented NO-OP, never a refusal. The report-immutability
   rung moved ABOVE that filter, so a second close of a row already in
   `partial/` still refuses.
3. **A row this branch closed is not a stale assignment.** The worker preflight
   refused any assigned WI whose registry `Status` is terminal. On a
   partly-finished batch that is every row the lane closed itself, so a resumed
   worker refused its own work. `agent_common.stale_terminal_assignment` now
   asks whether the row is terminal for a reason OTHER than this branch's own
   `WI:` trailer over `merge-base(trunk, HEAD)..HEAD`. `trunk_name` and
   `default_base` moved from `agent_loop` to `agent_common` for it (re-exported
   there) rather than growing a second merge-base rule.
4. **`EXIT_PREFLIGHT` is no longer a lane outcome.** It left
   `dispatch._WORKER_OUTCOMES`. A preflight refusal is the worker saying it
   could not START, so it is evidence about the launch and never about the work;
   handing back on it committed the lane's uncommitted residue as-is and moved
   rows to the terminal `partial/` over a failure the lane could not have caused.
   Such a lane now parks exactly like a crashed one — the claim stays in
   `active/`, the next cycle resumes it, and the stall guard bounds it.
5. **The mechanical adjudication close is a DISPOSABLE commit.** An adjudication
   lane cannot obey "close before the final verdict round": the round is drawn
   while the row is still in `active/`, and `close_adjudication` moves the spec
   afterwards, at the worker's DONE. Since `docs/work/` is IN the non-record
   tree identity, that machine-authored move staled the APPROVE that had just
   judged the row and the merge slot refused. `kitlib.verdict.governing_rev` now
   peels it, on exactly the refresh commit's argument and with the same
   verify-against-git discipline: the subject must be the one
   `kitlib.station.mechanical_close_subject` composes, the commit must have
   exactly one parent, and every path it changed must be under `docs/work/`.
   Each check fails toward MORE review.

**Migration: behavioural, no file changes — but read (4) before you re-sync.**
Nothing in your tree needs editing; take the scripts. Two behaviours change for
an unattended run. A worker exiting `EXIT_PREFLIGHT` no longer produces a
`partial/` close and its `docs/handbacks/` report: if your wrappers or a
dashboard counted those to notice a broken launch, the signal is now the
dispatcher's `REFUSED ITS PREFLIGHT` line on stderr and, if it persists, the
stall guard's exit 4. And an adjudication lane that used to stop at the merge
gate for a hand-compiled legacy rollup after its mechanical close now merges on
the round it actually drew — if you hold such rollups, they stay valid through
the policy-1 migration window and nothing new needs writing.

### The trunk step regenerates the live approval brief [since dc395734]

**What changed.** `trunk_step.REGEN_STEPS` gains a leaf step,
`approval-brief` — `trace.py --approve modified --out docs/ratify/CURRENT.md`,
armed when the brief exists. Measured 2026-09-04 on an adjudication lane
whose approval act moved the `docs/archive/last_approved` snapshot: its tip
carried a stale brief, the station's refresh regenerated every other declared
artifact, and `check.py`'s `approval-fresh` step reddened the refresh bar on a
file nothing in the table named. Regenerating it on the lane AFTER the
round would have changed the tree identity the round named; the refresh
commit is the one commit the verdict gate peels, so the station is where it
has to happen.

**What to do.** Re-sync `scripts/trunk_step.py`. Nothing to edit: a repo
without `docs/ratify/CURRENT.md` skips the step, and one with it gets the
brief refreshed on every trunk step from now on. If your merge slot has ever
refused a lane on `approval-fresh` alone, that class is closed.

### The verdict rollup is written by the trunk step only [since 7ea3cce7]

**What changed.** `gen_verdict_rollup.py` refuses a direct write (exit 2,
reason on stderr) when the checkout is on any branch other than the trunk —
the primary checkout's branch per `agent_common.trunk_name`. `--check` never
writes and is never refused. `trunk_step.py` passes the new `--trunk-step`
flag, the one writer allowed off the trunk, because the station's refresh
runs the trunk step inside the lane worktree. This is LLR-208's
exclusive-writer clause ("a work branch never writes the rollup") enforced
rather than stated: measured 2026-09-04, the generator wrote
`docs/reviews/rollup/` in a claimed lane and returned 0, and the work-branch
freshness stand-down hid the write. A single-checkout repo is its own trunk,
so an attended run and every fixture keep writing as before.

**What to do.** Re-sync `scripts/gen_verdict_rollup.py` and
`scripts/trunk_step.py` together — the flag and its one caller ship as a
pair. Anything else that invoked the generator directly from a work branch
(a lane hook, a make target) now gets the refusal and should stop; the merge
regenerates the rollup.

### The CONSOLIDATION adjudicator — a fifth brief, a new column, and one retired template [since 1c258508]

**What changed.** The queue can now be judged for overlap, and the judgement can
absorb several rows into one. Five pieces, and the fifth is a deletion:

- **`prompts/adjudicate-conflict.template.md` is RETIRED**, with its
  `ADJUDICATE-CONFLICT` prompt key and its catalogue row. It shipped a template
  and a verdict grammar and never had any of the three things that make a brief
  real: nothing minted a queue-conflict row, no assembler filled its slots, and
  nothing read the `needs=` its own grammar demanded.
- **`prompts/adjudicate-consolidate.template.md` replaces it**, carrying its
  three questions (contradiction with the spine, scope overlap, already
  answered) plus a fourth outcome it lacked. `adjudicate_brief.VERDICT_GRAMMAR`
  gains `consolidate`: `OUTCOME: QUEUE|QUEUE-WITH-EDGE|RETURN-TO-DRAFT|
  CONSOLIDATE needs=<id or -> absorbs=<id;id;… or ->`, both counters required on
  every alternative.
- **`scripts/consolidate.py` is a new module** — the census that decides which
  queued rows are one work item wearing several ids, and the three guards that
  stop the question being asked twice. `intake.py` imports it UNGUARDED, so a
  scaffold missing it ImportErrors on the first mint.
- **A new registry column, `Digests`** (`<queue sha>|<spine sha>`), in
  `wi_convert.COLUMNS` + `SCALAR_FIELDS`, `kitlib.registry.WI_COLUMNS` +
  `SPEC_SCALARS`, `plan_artifacts.WI_HEADER` and
  `registries/work-items.template.csv`. Empty on every row that is not a
  consolidation.
- **`handback.close_adjudication` gains a consolidation arm**, reading a typed
  `## Consolidation` TOML block in the judging row's own spec:
  `queue-with-edge` writes the hard `needs` edge (the reader the conflict brief
  promised and never got), `return-to-draft` moves `queued/ -> draft/` with the
  verdict's finding quoted into Context, `consolidate` hands the absorbed set to
  the mint. `intake._mint` then moves every absorbed row into
  `docs/archive/work/restructured/` with `Restructured into WI-<successor>.` as
  its whole Deliverable — at the MINT and not at the close, because that line
  names an id `_mint` allocates and because `_supersedes_refusal` refuses a
  draft continuing an already-`restructured` row.

`check_trajectory.queue_conflict_findings` keeps its signature and its output;
it is now the rendering of a new pair-level producer, `queue_conflict_pairs`,
which the census reads for EDGES rather than parsing the warn sentences.

**What to do.**

1. **Re-sync the kit-owned files as a set** — `scripts/consolidate.py` (new),
   `scripts/intake.py`, `scripts/handback.py`, `scripts/adjudicate_brief.py`,
   `scripts/check_trajectory.py`, `scripts/wi_convert.py`,
   `scripts/kitlib/registry.py`, `scripts/plan_artifacts.py`,
   `scripts/prompts.py`, `scripts/bootstrap.py`, and the two prompt templates
   (add `adjudicate-consolidate.template.md`, delete
   `adjudicate-conflict.template.md`). They are one change: `intake` imports
   `consolidate` at module scope, and the column has to land in all four schema
   homes or the mint writes a cell every reader drops.
2. **Add the `Digests` column to your own work-item registry header**, if you
   carry the legacy CSV form. The spec-folder form needs no migration: an
   absent frontmatter key reads as an empty cell, and every existing row is
   correct with one.
3. **Delete any local reference to the `conflict` brief.** A row whose `Brief`
   cell says `conflict` now refuses at composition as an unknown brief and is
   HELD for a human — which is the intended failure, but re-point the cell to
   `consolidate` (or clear it) rather than leaving a row that pages someone.
4. **Nothing calls the census at this commit.** The mint arm is
   `intake.mint_consolidation(root, busy)` and no shipped module invokes it, so
   the machinery is inert until wired — see the entry below, which is where the
   wiring landed. A range that stops here gets the brief, the column, the census
   and the close, and mints nothing.
5. **Expect nothing on an empty queue.** The census refuses on an idle station
   with no overlap, on a station holding any adjudication row, and on any queue
   state a `consolidate` row has already judged — including one whose row has
   since gone terminal.
### `intake.py sweep --before/--after` is a RANGE sweep, not a repo scan [since 5bf9f28c]

**What changed.** `sweep` used to run the terminal-folder walk on top of
whatever range it was handed: it built its outcomes map by globbing
`docs/work/{partial,cancelled,complete}/` **and** their `docs/archive/work/`
siblings, then passed that map to `intake_after_merge` alongside `--before`
/`--after`. On a repo with any history that means every close ever archived is
reconsidered beside a two-commit range, so the subcommand was unusable for its
one stated job — re-running the intake for a landed merge — and a supervising
session had to call `intake.intake_after_merge(root, before, after,
outcomes=None, branch=...)` from a Python snippet instead (measured on this
kit's own trunk, 2026-09-04, for an out-of-band range that owed two rows).

Given `--before` or `--after`, the sweep now runs triggers (a)/(a2) over
exactly that range and nothing else — the same call `integrate.integrate_one`
makes inside the held merge slot, minus the outcomes map no out-of-band range
has. Two new flags: `--with-terminal` asks the terminal scan back on a range
sweep, and `--branch <label>` names the mint subject (a range sweep with no
`--branch` labels itself `sweep <before>..<after>`). A **bare** `sweep` with no
range is unchanged — `HEAD..HEAD` plus the terminal scan. The ending is a
count (`_mint` already announces each row it writes) or `nothing to mint.`
with exit 0; a refusal still prints and exits 1. Idempotence is unchanged and
unchanged in kind: the mint's exact-title dedup answers a re-run of either
shape, so a range sweep repeated mints nothing the second time.

**Migration: no file changes.** The kit script is the whole change; re-sync
`intake.py` and regenerate your CLI reference if you keep one
(`gen_arch_map.py --src <scripts> --cli-doc <doc>`). Behaviourally, a runbook
or operating note that reaches for `sweep --before X --after Y` now gets the
range alone — if you were **relying** on the incidental terminal scan riding
along with a range (an unlikely dependency, and one that scaled with your
archive rather than with the range), add `--with-terminal` to that invocation.
A bare `sweep` needs no edit.
### The station settles a `[generated]` refresh conflict, and an ignored `.venv/` no longer blocks the unload [since d11250de]

**What changed.** Two independent fixes in `integrate.py`, each measured
three times on 2026-09-04's queue drain.

*The refresh.* When merging the trunk into a lane CONFLICTS, `refresh` now
lists the conflicted paths and takes the TRUNK side of every one DECLARED in
`docs/stack.ini` `[generated]`, then continues into the trunk step exactly as
a clean merge does — that step regenerates those files from source seconds
later, so the conflict has no content question in it. Three refreshes that day
refused with `PROJECT_STATE.html` / `docs/ratify/CURRENT.md` as the only
conflicted paths, and a supervisor resolved each one by hand, identically. One
declared kind is held back BY NAME: `linecounts`
(`tests/test_module_size_ratchet.py`), whose rows are measured data
re-stamped by hand with a reason, so both sides of a conflict there carry a
reviewed reason and no command re-derives them. A conflict with anything else
in it — product code, a delete/modify git cannot take `--theirs` on — still
refuses with the message it always carried, plus the list of generated paths
settled first. The `[generated]` declaration is read, not restated:
`_generated_table` parses it into `{path: kind}` and the RULING-6 audit's
`_generated_paths` is two lines over it.

*The unload.* §5.6 stops counting ignored BUILD RESIDUE as dirt: `.venv/`,
`__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.coverage*`. Three merged
lanes that day ended `UNLOAD INCOMPLETE … DIRTY (1 uncommitted or ignored
path(s))` over the lane's own `.venv/`, exiting 1 after every merge. A real
virtualenv is NOT shed file by file — `git worktree remove` takes it with the
lane — but a `.venv` that is a SYMLINK is unlinked under `os.path.islink` and
never followed, because the shared virtualenv it points at lives outside the
lane. Everything outside the allowlist keeps the existing caveat verbatim,
an ignored `out/run-logs/` stream included.

**What to do.** Re-sync `scripts/integrate.py`. Nothing to edit and nothing
to declare: the auto-resolve reads the `[generated]` section your repo already
has (a repo that declares none resolves nothing and refuses exactly as
before), and the residue allowlist is enumerated in the script. If your
`[generated]` table declares an artifact whose rows are hand-stamped rather
than regenerated, give it the `linecounts` kind — that kind, not the path, is
what holds it back.
### A MINOR-only refusal routes as an APPROVE [since 68bd9ebd]

**What changed.** `kitlib/verdict.py` gains `effective_verdict(word,
findings)`: a `CHANGES-REQUESTED` carrying at least one finding, all of them
`[MINOR]`, is READ as an `APPROVE`. The reviewer's round file is never
rewritten — its own `VERDICT:` line and its findings stand as written; what
changes is what the two readers do with them, and both apply the rule or it
buys nothing. The loop reads it through the new
`score_reviews.merged_routing_verdict` (which prints `review round:
CHANGES-REQUESTED with MINOR-only findings routed as APPROVE (N findings
carried)` when the reading changes the outcome) and the merge slot through
`kitlib.verdict.round_entries`, so a lane routed as approved is not then
refused at the slot. A `CHANGES-REQUESTED` naming NO finding stays a refusal:
a reviewer who blocks without naming anything is a different defect.
Measured 2026-09-03/04: four rounds refused a lane over a single `[MINOR]`
each (WI-586 rounds 006 and 010, WI-590 round 013), every refusal costing a
rework session AND another round.

**What to do.** Re-sync `scripts/kitlib/verdict.py`, `scripts/score_reviews.py`
and `scripts/agent_loop.py` together — the rule and its two readers ship as a
set. Nothing to edit and no dial: if you WANT a MINOR to block, raise it as a
MAJOR, which is what the severity scale already meant. Your existing
`prompts/reviewer.template.md` needs no change; the kit's own is unchanged
because nothing in it said a finding of any severity forces a refusal.

### No review round is drawn on a tree a verdict already named [since 68bd9ebd]

**What changed.** `kitlib/verdict.py` gains `tree_already_judged(root, branch,
base, parse)` — the merge slot's own question (does a logged round already name
this governing tree?) — and `agent_loop.schedule_review_round` asks it BEFORE
queueing a round. When the answer is yes it prints `dispatch: no review round
scheduled — rework changed no non-record path; a round on the same tree would
be refused as a reroll` and escalates through the existing page ladder instead
of drawing the round. Measured 2026-09-03: a rework that DECLINED a finding
committed only its answer under `docs/reviews/`, a record path the identity
ignores, so the redrawn round approved the very tree the first had refused and
`integrate._round_refusal` refused the pair as a reroll-until-green — two
reviewer sessions and a merge attempt for nothing, with no line saying why.
Unreadable git answers "not shown to be unchanged" and the round is still
drawn, so a repo the readers cannot see into never wedges its first build.

**What to do.** Re-sync `scripts/kitlib/verdict.py` and `scripts/agent_loop.py`.
Nothing to edit. `schedule_review_round`, `schedule_adjudication_round` and
`build_bookkeeping` now return an exit code (or `None`) so the page can end the
run — if you have forked any of the three, thread the return value through.
Your loop-held runs degrade to a DESIGN-CHECK exactly as a review escalation
does; human-held runs stop with a banner naming the cause.
### The coordinator resumes a finished lane that owes a round, and a pause stops only the claim [since 678801c1]

**What changed.** Two arms of `dispatch.py`, both about a lane the run had
decided was beyond a worker's help.

`_round_owed` + `_parked_branches`: before the merge slot sees a finished
branch, the coordinator asks whether that branch still owes a review ROUND at
its current tree, and resumes it as a worker if it does (the existing
parked-resume path — `dispatch: cycle N - resuming parked branch …` — whose
worker schedules the owed phases through `agent_loop.resume_owed_round`). Only
a branch that owes nothing goes to the slot. Measured 2026-09-04 on a lane that
was DONE and then had its tree moved by a rework of the spec's
`## Dispositions`: the merge slot refused "no logged review round names its
current tree" and the run exited with no worker ever resuming to draw it. The
predicate composes the two readers that already own the question —
`integrate._verdict_gate` (would the slot refuse at all: the reviewer dial, the
adjudication waiver, the legacy-rollup migration window) narrowed by
`kitlib.verdict.phases_owed` at the governing identity (was the phase ever
DRAWN here) — so a dissent, a reroll-until-green or a contradicted attestation
still stops the run for a human instead of earning another draw, and a lane
carrying a legacy rollup still merges on it.

The pause arm: `docs/work/pause` now stops the CLAIM and nothing else, which is
what §5.6 always said ("pause = stop claiming; everything in flight finishes,
integrates and archives"). A fresh launch under a pause resumes every parked
lane and integrates every finished branch exactly as an unpaused run does;
`EXIT_PAUSED` (8) comes when nothing is left in flight. Before this a fresh
`agent_loop.py --root .` under a tracked pause exited 8 immediately and
stranded the very lane the pause promises to finish and merge.

**What to do.** Re-sync `scripts/dispatch.py`. Nothing to edit and no
migration: both changes are read off state your repo already keeps (the claim
directories, the branch refs, the round files, the pause). Two behaviours to
expect. (1) If your repo runs at `review_rounds >= 1`, a finished-but-unmerged
branch whose tree no round names is now RESUMED rather than refused — budget
one more worker session for it, and note that a lane which draws no round at
all is bounded by the iteration budget and the trunk-unmoved stall guard, not
by a round cap. (2) If your operating notes carry the "delete the pause, launch,
re-create it" recipe for resuming a lane under a pause, drop it — the launch
does that itself now. One deliberate ordering change: a pause over a DIRTY
trunk with nothing in flight reports the dirty-trunk refusal (exit 2) rather
than the pause banner, because the drain a pause now performs needs a clean
trunk like every other merge.

### The consolidation close becomes a transaction, and the census is wired [since 7febfcfe]

**What changed.** Two independent hostile rounds over the entry above found the
close enacting a verdict it had not finished validating, and the census
unreachable from a run. Both are closed here, and the second is why this entry
exists separately: the wiring is the half an adopter must know about, and it
landed 26 commits after the entry above was anchored.

- **`dispatch._admit` now calls `intake.mint_consolidation(root, busy)`** at the
  top of a tick — after the parked-branch arm, before the frontier is loaded, so
  a row it mints is on the frontier that same tick. A refusal prints to stderr
  and ends the cycle `(False, 1)`, the contract the gap census's mint arm
  already held. If your dispatcher has diverged from the kit's, the call site
  is:

      minted, refusal = intake.mint_consolidation(root, busy)
      if refusal:
          _say(refusal, err=True)
          return False, 1

- **The minted row's SpecRef is an ordered existence PROBE**
  (`consolidate.SPECREF_PROBES`: `docs/work/README.md`, then your SR registry),
  not a literal. Wiring the census is what exposed why: `integrate.claim`
  refuses a SpecRef that does not resolve (R-E, WI-370), so on a repo shipping
  none of them the census minted a judgement that could never be claimed,
  `_judgement_first` put it at the head of the frontier, and the run exited 1 on
  every tick afterwards. A repo with no probe hit now gets NO row.
- **The close is preflighted end to end.** Every row a verdict would move — the
  absorbed set, the `queue-with-edge` waiters, the `return-to-draft` targets —
  is resolved to a readable, rewritable queued spec BEFORE the first write, the
  verdict is bounded to the row's `Adjudicates` cluster, the recorded `Digests`
  pair is re-compared against the live tree, and the mint refuses whole (trunk
  restored) if any absorbed row is no longer archivable.
- **The successor's Context now carries each absorbed row's Done-when block
  verbatim** (the shipped brief promised it and nothing implemented it), read
  through `kitlib.registry.done_when_section` — the one tolerant reader
  `check_trajectory` also uses, since the heading is spelled four ways across
  live specs.

**What to do.** Re-sync `scripts/dispatch.py`, `scripts/consolidate.py`,
`scripts/handback.py`, `scripts/intake.py`, `scripts/check_trajectory.py`,
`scripts/kitlib/registry.py`, `scripts/adjudicate_brief.py` and
`prompts/adjudicate-consolidate.template.md` together — they are one change.

1. **If you took the entry above and left the census unwired, it is wired now.**
   Expect a `consolidate` row on the first idle tick over an overlapping queue,
   and expect it to keep finding overlap: two rows sharing a spec of record is
   one of the three mechanical signals, so a queue that legitimately cut several
   rows from one plan gets a judgement asked about them ONCE per queue state.
   That is the design; the `Digests` cell is what keeps "once" true. Remove the
   call to opt out — nothing else mints a `consolidate` row.
2. **The verdict's machine line is now CHECKED, so re-read the brief.**
   `absorbs=` must name exactly the ids the `## Dispositions` draft supersedes
   and `needs=` exactly the waiters the `## Consolidation` `edges` declare, both
   `;`-joined; the close refuses on divergence. If you have a local copy of the
   template, take the new one — the old text told a session the counters could
   not disagree, which is no longer the shape.
3. **Nothing to migrate in your registries.** The `Digests` column and the
   `restructured` folder are unchanged from the entry above.

### A boundary crossing names its system of interest [since cbb6649f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A boundary crossing in `docs/requirements/external.toml` gains
an optional `system` cell from the closed pair `operation` | `delivery`: the
system in use, or the system that builds and delivers it (SR-187). The checker
reads it through a new pure module, `scripts/frame_rules.py`, which `trace.py`
imports unguarded. A value outside the pair joins the frame findings and fails
`--strict`; a crossing with no value is one advisory naming it and never moves
the exit code. A requirement's system is derived from the crossings its
`Boundary-Refs` name, and one naming crossings of both systems is an advisory
(SR-219). Nothing is written back to a requirement.

**What to do.** Re-sync `scripts/frame_rules.py` (new), `scripts/trace.py`,
`scripts/kitlib/spine.py`, `scripts/spine_carrier.py`,
`scripts/migrate_carrier.py` and `registries/external.template.toml` together:
`trace.py` fails to import without the new module. Your frame keeps working
unchanged. Each of its crossings now prints one advisory until you add
`system = "operation"` or `system = "delivery"` to it. That is a judgement about
your own frame, so make it in a reviewed commit rather than in bulk. A project
with no `external.toml` hears nothing.

### Each change is measured by the declared readability measures [since 76a235bb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new step script, `scripts/check_readability.py`, reads the
change under review (the index against HEAD, or on a claimed work branch the
merge base to the tip) and runs each measure `docs/stack.ini` declares in a new
`[readability]` section over the parts that change touches (SR-216). Every
worsening prints on one line naming the measure, the part and the size of the
change. `measures` lists what runs; `gating` lists the declared measures whose
worsening refuses the change (exit 1), and it ships empty, so the report never
refuses until you say so. Nothing else refuses: a measure name no adapter
knows, or a gating name `measures` does not declare, prints a WARN line naming
it, and a change that cannot be read (no repository, an unreadable claim
history) prints a SKIP line per measure; both exit 0. A profile declaring no
measure is told so in one line. The one measure shipped is `complexity`: cognitive complexity per touched
function under your `[paths]` `src` and `tests` roots (the kit's own `scripts/`
are not measured), through `scripts/check_complexity.py`'s own census and
comparison, against `docs/complexity-baseline`. That census now ships too (it was kit-only),
because the report imports it. The template gains `[readability]` with
`measures = complexity` and its first active step, `[step:readability]`, from
`DevStg-Impl`.

**What to do.** Re-sync `scripts/check_readability.py` and
`scripts/check_complexity.py` (both new to you) together: the report does not
import without the census. Your `docs/stack.ini` is yours and a re-sync leaves
it alone, so nothing runs until you add the two sections from the template:
`[readability]` with the measures you want (`measures =` empty is a declared
choice that prints one line per run; a non-Python stack should leave it empty,
since `complexity` reads Python only) and `[step:readability]` with the command
path your checkout uses. With no `docs/complexity-baseline`, every touched
function over the threshold reports as new debt; stamp one first if you would
rather see only what a change makes worse:
`python scripts/check_complexity.py --root . --include "src/**/*.py" --include "tests/**/*.py" --restamp`.

### Trunk bookkeeping commits stage and restore only what they wrote [since 76a235bb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The claim (`integrate.py claim`) and the intake mint used to
treat the whole primary checkout as theirs: `git add -A` swept any uncommitted
file into the claim or mint commit, and a refusal ran `git reset --hard HEAD`
(the mint also `git clean -fd -- docs/work`), discarding it. Both now commit
through one new module, `scripts/bookkeeping.py`. It takes the step's planned
write set (the moved specs and every file the link-aware move rewrites, or the
mint's `docs/work/` tree, the watermark and what it archives) plus every path
`trunk_step.py --regen` writes (each `REGEN_STEPS` row now names its writes;
`regen_writes()` lists them), refuses BY NAME any uncommitted edit inside that
set before writing anything, commits exactly the paths the step changed from a
temporary index, and advances trunk with `update-ref`. A refusal restores those
paths and nothing else. So the claim no longer refuses a dirty trunk as such: it
refuses a dirty path it must write, and leaves every other edit where it was (a
staged one stays staged). Inside the write set the guard is that pre-check
alone: an edit landing on one of its paths WHILE a claim or mint runs can be
committed with it, regenerated over, or restored over on a refusal - except
that an edit made after the step has written is left in place and named when
the step then refuses. `spec_move.py` gains `planned_writes` and `consolidate.py`
`archive_scope`, the plans the two callers hand over. Separately, the
dispatcher's tick-top clean-trunk check and the merge slot's (`integrate.py
integrate`) now read past `OWNER_SCRATCHPAD.md`, as resume and done detection
already did, so a dirty scratchpad no longer stops the loop.

**What to do.** Re-sync `scripts/bookkeeping.py` (new), `scripts/integrate.py`,
`scripts/intake.py`, `scripts/trunk_step.py`, `scripts/spec_move.py`,
`scripts/consolidate.py`, `scripts/dispatch.py` and `scripts/bootstrap.py`
together: `integrate.py` and `intake.py` fail to import without the new module. Nothing in your registries
changes. If a script or runbook of yours relied on a claim refusing ANY dirt,
note that it now refuses only dirt the claim would write or commit; the
dispatcher still refuses any other dirt at the top of a tick. A hand edit to
a path the regeneration writes (the prose of `docs/status.md`, say) is now
named while it is dirty rather than overwritten or committed by a claim or
mint: commit it first.

### The snapshot refresh refuses row by row, and `--reattests` names re-attested rows [since 76a235bb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `intake.py snapshot` used to decide authority per registry:
one `Status` flip anywhere in a registry, or an `--approves <registry>=<ref>`
naming it, let the refresh copy every approved amendment in that registry, so
approving one row silently blessed another row's unreviewed edit. It now decides
per row. The refresh is refused while any row of a registry it would copy has
approved text that differs from its recorded copy and is neither flipped into
approval by the act nor named in the new `--reattests <ROW-ID>[,<ROW-ID>...]`
flag. A recorded approved row deleted from the live registry counts too: the
refusal names it as removed, and naming it in `--reattests` is how an act
blesses the removal. `--approves` still copies the registry it names and records
its ref, but it clears no row. The refusal lists every such row and cell, with
no five-row cap. Re-attested ids are written into the snapshot's README stamp
beside the refs. An id that names no live or recorded row is refused, and so is
`--reattests` on a first signing (`--seed`, or the repair of a record that does
not parse), which copies the whole tree and writes no stamp. The rule covers
every tier compared with its recorded copy, including the three tiers that share
`external.toml`. Needs are still not compared.

**What to do.** Re-sync `scripts/baseline_snapshot.py`, `scripts/intake.py`,
`prompts/adjudicate-amendment.template.md`,
`prompts/adjudicate-first-approval.template.md`, `prompts/CATALOG.md` and
`skills/gate-advance/SKILL.md` together. `intake.py` calls
`baseline_snapshot.parse_reattests` and `act_summary` and fails without them. No
registry changes. If you have a script or habit that re-anchors an amended
approved row with `intake.py snapshot --approves <registry>=<ref>`, it is now
refused naming the row: add `--reattests <that row>`, having read its changed
cells, and keep `--approves` only if you want the ref in the stamp. If a refresh
you expected to pass is now refused naming a row you did not rule on, that
row's amendment is still unreviewed. Rule on it, or revert it, before the
refresh. Do not add it to `--reattests` just to get past the refusal.

### The needs file gains a stakeholder list, and each need its stakeholders and source [since 76a235bb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `docs/requirements/stakeholder-needs.toml` may carry a second
tier beside its needs, `[stakeholder.STK-##]` rows with a `name`, a
`description`, an optional `party` (an entity declared in `external.toml`) and a
`status` from the spine's `Drafted | Approved | Founded` (SR-189). Each need
gains two optional pointer cells: `stakeholder_refs`, the stakeholders whose
outcome it is, and `source`, a list of `path#anchor` targets naming the document
it was drawn from (SR-190). `trace.py` checks both through
`scripts/frame_rules.py`. A stakeholder missing its name, description or status,
one with a status outside the vocabulary or a party naming no declared entity, a
need citing an undeclared stakeholder, and a `source` entry whose file or anchor
does not exist each join the frame findings and fail `--strict`; a stakeholder
status outside the vocabulary also fails the `--strict-integrity` floor. Once the
list has a row, a need naming no stakeholder is one advisory. The id watermark
gains an `STK` space. The need-id universe is now read from the `[need.*]`
tables alone, so an SN id quoted in a stakeholder's description is not a need,
and neither is one named only in a TOML comment. `source` joins the provenance
rule's pointer columns (PROCESS.md §3).

**What to do.** Re-sync `scripts/frame_rules.py`, `scripts/trace.py`,
`scripts/trace_text.py`, `scripts/kitlib/spine.py`, `scripts/spine_carrier.py`
and `scripts/migrate_carrier.py` together, and read
`registries/stakeholder-needs.template.toml` for the two new cells and the
example stakeholder row; your own needs file is yours and gains nothing. Then run
`python scripts/trace.py --bump-ids` once and commit `docs/id-watermark`: the
integrity floor, which the pre-commit hook runs, refuses a watermark with no
`STK` line until you do. Nothing else moves until you write a stakeholder row. A
project with no list hears nothing, and its needs keep passing without
`stakeholder_refs`. Who owns which outcome is a judgement about your own project,
so write the list in a reviewed commit and approve its rows the way you approve
needs. A needs registry still on the markdown carrier is untouched until you
convert it.

### The amendment brief shows only its own rows, and names each registry's copy [since 1e20f9fb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The amendment adjudication row `intake` mints at a merge now
carries an `Adjudicates` cell listing the rows it routes, as the first-approval
row already did. Its brief (`adjudicate_brief.amendment_values`) renders only
those rows' changed approved cells, each row once, where it used to render every
drifted approved row in the tree. It refuses a row that declares no scope, and a
scope none of whose rows still differs from its recorded copy, naming the rows.
The brief's anchor line names, for each registry it shows, the commit that last
wrote that registry's copy in `docs/archive/last_approved/`. It used to name the
newest write anywhere in that directory, which is often the copy of another
registry. `baseline_snapshot.stamp(root, registry)` takes the registry as an
optional second argument, and `stamp(root)` answers as before. The `{rows}` and
`{baseline}` notes in `prompts/adjudicate-amendment.template.md` say so; they are
stripped before sending, so the catalogue digest does not move.

**What to do.** Re-sync `scripts/adjudicate_brief.py`,
`scripts/baseline_snapshot.py`, `scripts/intake.py` and
`prompts/adjudicate-amendment.template.md` together: the brief calls `stamp`
with two arguments. No registry changes. An amendment adjudication row minted
before the upgrade has no `Adjudicates` cell, so its brief now refuses and the
loop holds the row for a human. Add `adjudicates = ["<id>", ...]` to that spec's
frontmatter, listing the row ids its title names, or rule on it by hand.

### The assumptions registry, and each requirement's assumption citations and form [since 26c086dd]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new registry, `docs/requirements/assumptions.toml`, holds
two tiers beside the frame (SR-191, SR-192): `[assumption.DA-###]` rows, the
claims about the world a requirement's argument relies on (`effect_at`
crossings, `assumption`, `holds_when`, `obstacle`, `falsifier`,
`accepted_risk`, `realized_by`, `obstacle_hats`, `status`, and `standing`:
`active` | `falsified`), and `[surrogate.SUR-###]` rows, the stand-ins that
answer for outside parties in tests (`name`, `emulates` entity ids,
`description`, `status`). The requirement tier gains three optional cells:
`da_refs`, the assumptions it relies on; `coincident`, why its own
specification alone delivers its needs; and `form`, one of `interface` |
`assumption` | `cross-cutting` (SR-193, SR-194). `trace.py` checks them through
a new pure module, `scripts/assumption_rules.py`, which it imports unguarded,
and only where `external.toml` declares a crossing. An assumption missing a
required cell, with a status or standing outside its vocabulary, or landing on
an undeclared crossing, and a requirement citing an undeclared assumption,
join the frame findings and fail `--strict`. A surrogate missing a cell,
emulating anything but a declared entity, or with a status outside the
vocabulary, a fidelity assumption naming an undeclared surrogate, two
surrogates, or none of its surrogate's parties, and a `form` outside the three
fail the `--strict-integrity` floor. Once the registry holds a real assumption
row, a requirement citing nothing and recording no waiver, one doing both, one
with no form, an uncited assumption, one with no falsifier and a surrogate no
assumption names are each one advisory. The id watermark gains `DA` and `SUR`
spaces. The registry joins the approval record (`intake.py snapshot` copies it,
and `--reattests` takes `DA-`/`SUR-` ids) and the approval act, so a lane's
merge approving an assumption or a surrogate is refused. The amendment
classifier names the new cells: a requirement's `DA-Refs`, a test case's
`Assumption-Refs`, a need's `Stakeholder-Refs` and `Source`, an interface's
`BridgedBy` and an assumption's `ObstacleHats` are traced, and moving one
re-opens no approval; a requirement's `Coincident` and `Form` and a test case's
`Inputs`, `MaxAge`, `Sampling`, `SampleSize` and `AcceptanceRule` are approved
content. A signed record may lack the assumptions registry: its absence is
reported only once a live row of it claims approval, since the act approving
its first row writes its first copy. Every other registry missing from the
record is still reported.

**What to do.** Re-sync `scripts/assumption_rules.py` (new), `scripts/trace.py`,
`scripts/kitlib/spine.py`, `scripts/spine_carrier.py`,
`scripts/migrate_carrier.py`, `scripts/acceptance_record.py`,
`scripts/baseline_snapshot.py` and `scripts/bootstrap.py` together: `trace.py`
fails to import without the new module. Read
`registries/system-requirements.template.toml` for the three new requirement
cells; your own registry gains nothing. Then run
`python scripts/trace.py --bump-ids` once and commit `docs/id-watermark`: the
integrity floor, which the pre-commit hook runs, refuses a watermark with no
`DA` or `SUR` line until you do. Copy `registries/assumptions.template.toml` to
`docs/requirements/assumptions.toml` when you adopt the tier; a project without
the file, or with only its `-000` rows, hears nothing. From your first real
assumption row on, each requirement is asked to cite its assumptions or record
a waiver, and to declare its form: a judgement about your own requirements, so
make it in reviewed commits rather than in bulk. Approve assumption and
surrogate rows the way you approve requirements, and never copy the registry
into `docs/archive/last_approved/` by hand: the act approving its first row
writes the first copy.

### An entity may name the party it mediates for, and assumption reach and needs met in operation are reported [since b0e693ac]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** An entity in `docs/requirements/external.toml` gains an
optional `mediates` cell: the one entity it acts for, carrying that party's
writes into the system and showing it the system's verdicts, as a development
session does for its operator (SR-195). One naming an undeclared entity or the
row itself joins the frame findings and fails `--strict`. The cell grants no
authority; its one reader is a new reach check. Where `external.toml` declares
a crossing, each assumption a requirement cites is held to the needs it serves,
which are derived through the citing requirements' `SN-Refs`, never recorded on
the assumption. A crossing reaches a need when its entity is the party of one of
the need's approved stakeholders, or mediates for that party. A served need no
landing crossing reaches, a landing crossing that reaches none of the served
needs, and a served need none of whose approved stakeholders declares a party
are each one advisory. A fidelity assumption (`realized_by`) is judged against
its surrogate's emulated parties instead. Separately, a need whose approved
stakeholder's own party has an `operation` crossing is one advisory when none of
its requirements names an operation crossing and none of the assumptions they
cite lands on one (SR-188). Neither report moves the exit code.

**What to do.** Re-sync `scripts/frame_rules.py`, `scripts/assumption_rules.py`,
`scripts/trace.py`, `scripts/kitlib/spine.py`, `scripts/spine_carrier.py` and
`scripts/migrate_carrier.py` together: `trace.py` imports the new functions
unguarded. Read `registries/external.template.toml` for the new cell on the
example entity; your own frame gains nothing and keeps passing. Nothing is
reported until you have approved stakeholders with a `party` and crossings
declaring `system = "operation"`, or assumptions a requirement cites. Which
party mediates for which is a judgement about your own frame, so add `mediates`
in a reviewed commit. A gap advisory is answered by a requirement on an
operation crossing, or by an assumption landing on one, not by moving the
stakeholder.

### Test cases evidence assumptions, and observation test cases declare what they read, how long they hold and how they sample [since 06ba0b1b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The test-case tier gains six optional cells. `assumption_refs`
names the domain assumptions a case evidences, in place of or beside what its
`verifies` names (SR-197). `verifies` is no longer required when
`assumption_refs` names something: a case naming only assumptions is valid and
is not an orphan, a case naming neither is still reported as verifying nothing,
and an `assumption_refs` id that no `[assumption.DA-###]` row declares is an
orphan finding naming the case. An assumption-only case sits in the phase of
every requirement citing one of its assumptions, and a change to its
`assumption_refs` is attributed like a change to `verifies`. The report's metric
table gains a requirement-evidence and an assumption-evidence count once any
case cites an assumption, and the traceability outline lists an assumption-only
case under an `(assumption evidence)` group; the orphan rules, the matrix and
the triangle rule still read `verifies` alone. A case recorded as
`automated = "No"` is an observation test case (SR-198): it declares `inputs`
(the repository paths and row ids its judgment reads), `max_age` (whole days its
result holds, at least 7) and, where it cites assumptions, `sampling` (`sampled`
| `monitored`); a sampled one may add a sampling model as `sample_size` (a whole
number, at least 1) with `acceptance_rule`. An omitted `inputs`, `max_age` or
`sampling` is one advisory naming the case; a lifetime under 7 days or not a
whole number, a policy outside the pair, a sample size under 1 or not a whole
number, a blank acceptance rule, or one model cell without the other fails the
`--strict-integrity` floor naming the case. An automated case carrying any of
the five declaration cells is an advisory. The rules are in
`scripts/assumption_rules.py`, which `scripts/derive_stage.py` and
`scripts/census.py` now also import. The five declaration cells are approved
content, and `assumption_refs` is a traced pointer.

**What to do.** Re-sync `scripts/assumption_rules.py`, `scripts/trace.py`,
`scripts/coherence.py`, `scripts/census.py`, `scripts/derive_stage.py`,
`scripts/kitlib/spine.py`, `scripts/spine_carrier.py` and
`scripts/migrate_carrier.py` together, and read
`registries/test-cases.template.toml` for the six new cells; your own registry
gains nothing, since each cell is optional. After re-syncing, every existing
case recorded as `automated = "No"` reports its missing `inputs` and `max_age`,
two advisories per case and never a failure: add them as a reviewed change to
each case, because the lifetime and the list of inputs are judgments about how
fast what the case reads can change, and declaring them re-opens the case's
approval. A case whose `verifies` was empty now fails only when it also names no
assumption.

### Boundary interfaces name their bridging assumptions, a perspective the stakeholder it voices, an assumption its obstacle's perspectives [since 8d25242f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The interface tier gains two optional cells, read only on a
row with a tie-back (`interface_from_external` / `interface_to_external`):
`bridged_by`, the assumptions (`DA-###`) carrying the seam's reading to a
stakeholder's outcome, and `coincident`, why its reading is the outcome itself
(SR-211). `trace.py` checks them through two new rules in
`scripts/assumption_rules.py`: a `bridged_by` entry naming an assumption the
registry does not declare fails `--strict` as an interface finding, and a
boundary row with neither cell is one advisory naming it, whether or not you
have adopted the assumption tier. Moving `bridged_by` re-opens no approval;
declaring or changing `coincident` re-opens the row's. The hats roster gains
an optional `speaks_for`, one stakeholder id (`STK-##`) whose voice the
perspective is (SR-213): `hats.py` refuses anything but one well-formed id, and
`trace.py --strict` fails one naming a stakeholder your needs file's list does
not declare (with no list, nothing is checked). An assumption's `obstacle_hats`
now resolves against the roster (SR-214): a name the roster does not declare,
and every name when you have no roster, fails `--strict` as a hat finding; an
empty cell is fine. `trace.load_hat_names` now returns a pair, the names and
the `speaks_for` map, and `trace.hat_findings` takes `speaks_for` and
`stakeholders` keyword arguments.

**What to do.** Re-sync `scripts/assumption_rules.py`, `scripts/trace.py`,
`scripts/hats.py`, `scripts/kitlib/spine.py`, `scripts/spine_carrier.py` and
`scripts/migrate_carrier.py` together: `trace.py` imports the two new rules.
Read `registries/interfaces.template.toml` for the two interface cells and
`registries/hats.template.toml` for `speaks_for`; your own registries and roster
gain nothing. If code of yours calls `trace.load_hat_names`, unpack the pair.
Then expect one advisory per interface row carrying a tie-back: it is the
worklist of seams whose reading nobody has yet tied to an outcome. Clearing it
is a judgement about your own seams, so do it in reviewed commits: name the
assumptions in `bridged_by` once they are rows of your assumptions registry, or
state in `coincident` why the seam's reading is the outcome. Give a perspective
a `speaks_for` only once your stakeholder list declares that stakeholder.

### Observation results are recorded apart from their test case, and an assumption's evidence level, falsification worklist and accepted risk are read from them [since 1be5ca08]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A result of a test the harness cannot rerun (a case with
`automated = "No"`) is now recorded by `scripts/record_observation.py --tc TC-###
--outcome pass|fail --by "<who or what observed>" [--expires <UTC>]`, as one
TOML file under `docs/test/observations/` named by the case and its UTC instant
(SR-199). The record carries the case, the outcome, when it was observed, who
or what observed it, when it expires (by default one `max_age` after the
observation, and never later) and a digest of the inputs the case declares it
reads; the test case itself is never written. The writer refuses, writing
nothing, an undeclared or automated case, an outcome outside `pass | fail`, a
missing provenance, a case declaring no usable `max_age` and an expiry past it.
`trace.py` reads every record file on each run: one that is not a whole record,
names an undeclared or automated case, or expires later than its case's
lifetime allows fails the `--strict-integrity` floor naming the file. Where the
frame declares a crossing, each assumption's evidence level (`assumed`,
`specified`, `monitored`, `sampled`) is derived from current results alone — an
automated case's result being your `docs/test/evidence` record, counted only
when it holds for this tree and its tier runs the case's tier (a `full` record
proves Smoke and Full cases; `release` or `all` proves every case) — and an
approved, active assumption reading `assumed` or `specified` is an advisory
(SR-200). A falsified assumption, or one whose evidencing case's latest record
failed, is an advisory listing every requirement, need and case relying on it
(SR-201). An assumption with a recorded `accepted_risk` reads covered until the
assumption's text or the need or acceptance text of a need it served changes
after the approval act that accepted the risk, or a failing record is added
after that act; it then reads unproven, an advisory naming the trigger, until
the risk is accepted again (re-attest the row with `intake.py snapshot
--reattests DA-###` in a reviewed act) or a current passing result arrives
(SR-202). That act is read from the history of `docs/archive/last_approved/`
(since the entry below, from its typed act ledger). The records' directory is
not a stage input and is left out of the release evidence's source surface, so
recording a sample moves neither the stage nor a release claim.

**What to do.** Re-sync `scripts/record_observation.py` and
`scripts/kitlib/observation.py` (both new), with `scripts/kitlib/evidence.py`,
`scripts/assumption_rules.py`, `scripts/baseline_snapshot.py` and
`scripts/trace.py` together: `trace.py` imports the writer's digest and the
record module unguarded, so a partial copy cannot run the checker. Nothing in
your registries changes and no existing check fails. Record observation results
only through the command, and commit the files it writes like any other
evidence; never edit one, since a new sample is a new file. A case that should
produce records needs `max_age` (and, to be judged stale when what it reads
changes, `inputs`), which you may already have been advised to add. Keep full
history where you rely on an accepted risk: in a shallow clone whose window
does not reach the act that accepted it, the risk reads unproven with that
reason stated.

### Each snapshot act writes a typed act ledger, and an observation record must carry its own name [since 1be5ca08]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Every `intake.py snapshot` act that copies a registry, the
`--seed` included, now appends one entry to a new file beside the copies,
`docs/archive/last_approved/acts.toml`: its number, its day, the rows it carried
into approval and the rows its `--reattests` named. An accepted risk is
anchored to the latest act whose entry names its assumption, read from that
file's history; the snapshot's `README.md` is prose again and nothing parses
it, so a hand-written stamp line anchors nothing, and two acts naming the same
rows on the same day are two acts. The ledger is refused whole when it is
malformed (a field missing or mistyped, an id that is not an id, entry numbers
that repeat or fall): `trace.py` fails the `--strict-integrity` floor naming
it, the next snapshot act refuses before it touches the record, and no accepted
risk is anchored through it. The mirror rules skip `acts.toml` by name,
as they skip the README. An observation record whose file name is not
`<TC id>.<observed-at, colon-free>.toml` for the case and instant it carries is
no longer a result: `trace.py` fails the `--strict-integrity` floor naming the
file. And a declared input naming a row of any registry tier (open items,
performance budgets, parts, assets, repos, work items and the rest, not only
the spine and frame tiers) is digested from that row's cells, so an edit to the
row makes the result stale.

**What to do.** Re-sync `scripts/baseline_snapshot.py`,
`scripts/acceptance_record.py`, `scripts/record_observation.py`,
`scripts/kitlib/observation.py` and `scripts/assumption_rules.py` together, and
the `registries/last-approved-README.template.md` text if you keep the shipped
wording. Commit `acts.toml` with the copies in the act that writes it; it
appears at your next act and needs no seeding; do not edit it by hand. If you rely on an accepted risk
re-accepted before this change, re-attest its assumption once
(`intake.py snapshot --reattests DA-###`) so an act names it in the ledger;
until then its anchor falls back to the commit at which its `accepted_risk`
took its current value. Rename any observation record whose name does not match
its content (the finding names the name it must carry), and expect a record
judging a registry row outside the spine and frame tiers to read stale once:
record a fresh sample.

### A requirement implemented before its test cases were approved is reported [since ae3d625e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/check_test_first.py` reads, from trunk's
first-parent history, when each requirement's implementation first landed (the
earliest commit adding a back-link line under `[paths] src` that names the
requirement or one of its design rows) and when each of its test cases was first
approved, and reports each requirement with a test case approved after the
landing, naming the requirement, the implementation commit and each late
approval commit (SR-217). `check.py` gains a built-in `test-first` step that runs
it at every rung, warn-only: a finding never fails the harness, and `--strict`
on the script is the promotion for a project that wants one. A shallow clone, a
declared start that names no commit, never stood on trunk's first-parent line
or precedes the TOML registries, and registries still under an older carrier
are reported as unreadable, never as a pass. Judged requirements are those
approved after `[checks] test_first_since` in `docs/process.toml`, a new key the
template ships as `""`, which judges the whole history; the start scopes only
the requirements, and test-case approvals are read over the whole history. An
approval the TOML history cannot date exactly (a row already approved when its
registry moved to TOML, or moved into `Approved` from a retired status word)
still settles the order when it falls at or before the landing (a requirement's
own, at or before the start); otherwise it is reported as an order that cannot
be read, never passed. `acceptance_record.py` gains `rows_at` and
`approval_acts_between`, and `kitlib/config.py` gains `process_check_text`, the
string reader the key is read with.

**What to do.** Re-sync `scripts/check_test_first.py`, `scripts/check.py`,
`scripts/acceptance_record.py`, `scripts/kitlib/config.py` and
`scripts/gen_arch_map.py` together: the new step is built into `check.py`, so a
`check.py` without the script beside it fails that step. Re-sync
`scripts/agent_common.py` with them: its config check now refuses a
`test_first_since` that is not a string. Add `test_first_since = ""` to the
`[checks]` section of your own `docs/process.toml`; the template's comment on
the key explains it. Then decide
where the rule starts for you. If your requirements were written after their
code, or your history reaches back before your registries moved to TOML, the
whole-history reading will report that history, or orders it cannot read, on
every run. Set the key to the parent of the commit that approves your first
requirements under the rule, in a reviewed commit, so that everything approved
from there on is judged and nothing before it is. A project whose CI clones
shallowly sees an unreadable line from this step until it fetches full history.

### Loop commits carry a `Loop-Session` trailer, and the loop may not move a held off-spine status [since c907d31b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

*(Superseded in part by "The kit's vocabulary is one word for one thing, and a
migrator rewrites what a repository stores" below: the retired spellings are no
longer translated, silently or otherwise; each reads as the most-held rung.)*

**What changed.** The unattended loop marks its own process once per run with
the `KIT_LOOP_SESSION` environment variable (set by `dispatch.run` and by
`agent_loop.py` outside interactive mode, never by a launcher), so every worker,
refresh and session it starts inherits it. Every commit the loop's own code
makes (the claim, the refresh, the merge, the mint's bookkeeping commit, the
handback closes and the telemetry commit) ends with a `Loop-Session: <session>`
trailer, and each session's prompt now tells it to end every commit it makes
with the same line, inside the trailer block beside `WI:` (SR-209). A lane is
the loop's when its claim commit, or any commit one of the loop's own writers
made in it (a refresh, a handback close, a telemetry commit), carries that
trailer. The merge slot then refuses the lane, whoever runs the slot, if any of
its commits lacks a present, well-formed trailer, naming the commit's subject -
a person's commit inside a loop lane included; only the commits before the
first marked loop-writer commit of a lane a person claimed are exempt. The
shipped `commit-msg` hook refuses the same commit as it is made, only under the
marker, through `check.py --loop-trailer`. Second, where
`human_approval_through` holds a registry's rung for a human, the loop may not
change that registry's status cells, a row added or removed with a status
included (SR-208): the stakeholder list in `stakeholder-needs.toml` sits at
`DevStg-Needs` with the needs, the frame (`external.toml`) and the new
assumptions registry at `DevStg-Boundary`, the interface and component
registries at `DevStg-Arch`, and a registry the map does not name is held. The
merge slot refuses such a change in a loop lane over its whole range, whoever
runs the slot; the loop's own writers refuse the same tree before they commit
under the marker; and the pre-commit hook gains a `held-status` step for a
session's own commit, which during a merge judges only a status neither side
carried. Every one of these reads the dial COMMITTED in the tree it judges
(trunk's, or HEAD's at the hook), never an uncommitted edit to
`docs/process.toml`, with the retired spellings (the 0-4 ordinal, the old key
name, the `gate-policy` enum) translated silently, as the coordinator reads
them. A lane a person claimed and built is judged by neither rung. Third,
`check_trajectory.py` reports, advisory only, each commit in history carrying
the trailer that changed a status its own tree's dial held (SR-210). The rung
tables now live in the new `scripts/kitlib/authority.py`, with the dial
comparison and the dial readers (`dial_at` reads a named tree's dial), and
`agent_common.py` re-exports them; the trailer grammar lives in
the new `scripts/kitlib/provenance.py`. `agent_common.commit_telemetry` now
returns a refused commit's reason instead of None.

**What to do.** Re-sync `scripts/kitlib/provenance.py` and
`scripts/kitlib/authority.py` (new) together with `scripts/agent_common.py`,
`scripts/acceptance_record.py`, `scripts/spine_carrier.py`,
`scripts/bookkeeping.py`, `scripts/integrate.py`, `scripts/intake.py`,
`scripts/handback.py`, `scripts/dispatch.py`, `scripts/agent_loop.py`,
`scripts/check.py`, `scripts/check_trajectory.py` and `scripts/bootstrap.py`; a
copy missing either new module ImportErrors on its first claim or check. If your
checkout enables the hooks, copy `hooks/pre-commit` and `hooks/commit-msg` to
`.githooks/`. Lanes claimed before the upgrade carry no claim trailer, so
neither rung judges them unless the loop's writers commit into them after the
upgrade: then the held-status rung judges the whole lane and the trailer rung
the commits from that point on. A dial change now governs the loop only once
committed. A session command or prompt
template of your own must let a session write the trailer line the composed
prompt hands it; a session that drops it stops its lane at the loop's merge,
loudly. Both merge-slot rungs judge a loop lane whoever runs the slot, so
merging one yourself does not exempt it: a commit of your own on a loop lane
must carry a well-formed `Loop-Session` trailer, or move to a lane of your own.
If your dial holds
`DevStg-Needs`, `DevStg-Boundary` or `DevStg-Arch`, a stakeholder, frame,
assumption, interface or component status now changes only in your own
reviewed commit, not in a loop lane.
Nothing needs migrating in your registries, and a repository whose history
holds no loop commit hears nothing from the history check.

### Trunk bookkeeping commits are built in a scratch worktree and installed under a drift check [since ac96741e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The claim and the intake mint no longer write in your
checkout while they run. Their shared helper, `scripts/bookkeeping.py`, now
cuts a detached worktree from HEAD in the system's temporary directory, plans
the step's write set there (the claim's relink plan reads HEAD's markdown, not
your checkout's), refuses by name a dirty path in that set, runs the step's
writes and `trunk_step.py --regen` there, builds the commit and removes the
worktree. The regeneration runs the kit's scripts as HEAD commits them, so an
uncommitted edit to a generator script no longer shapes what a claim or mint
commits (a kit your repository does not carry still runs as loaded). After the
caller's own pre-advance step (the claim's branch cut) and immediately before
installing, it checks that HEAD has not moved and that every path in the write
set still equals HEAD in your checkout; any difference refuses BY NAME and
nothing is installed. Only then are the commit's paths written into your
checkout and trunk advanced, as before. So an edit you make to an in-scope
path while a claim or mint runs (the prose of `docs/status.md`, say) is no
longer committed with it or overwritten: the step refuses naming it. A claim
refused that way leaves the branch it cut, which the refusal names and the
next claim of the same work item re-cuts. An uncommitted note of yours that
adds a link to a claimed spec is no longer refused and is left alone; one that
hides a committed link is refused by name. And an uncommitted edit to a file a
generator reads (another spec's title, a registry row) no longer shapes the
dashboard or status block a claim or mint commits. The window that remains is
the install's own few git calls. The helper's `write` callback now receives
the scratch worktree's root and must write under it; a write outside the
declared scope is discarded with the scratch. Its `scope` may now be a
callable handed that root, returning `(paths, refusal)`.

**What to do.** Re-sync `scripts/bookkeeping.py`, `scripts/integrate.py` and
`scripts/intake.py` together: the callback's signature changed, so a
mismatched copy fails with a `TypeError` on its first claim or mint. If you
wrote a caller of `bookkeeping.commit` yourself, give its `write` one
argument, the root to write under, and write there rather than in your
checkout; if its scope depends on what files say, pass it as a callable so it
is planned over HEAD. A claim or mint killed outright can leave a detached
`bookkeeping-*` worktree registered from your temporary directory; `git
worktree list` shows it and `git worktree remove --force <path>` clears it.
Nothing in your registries changes.

### A stakeholder status outside the vocabulary is reported once, on the integrity floor [since 8918e56b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A stakeholder row whose `status` is outside the spine's
`Drafted | Approved | Founded` was reported twice under `trace.py --strict`:
once by the always-on integrity floor, as every tier's status is, and again in
the frame class by `scripts/frame_rules.py`'s stakeholder rules. The frame-class
copy is gone. The integrity finding is unchanged, so the row still fails both
`--strict-integrity` and `--strict`, now with one finding instead of two. A
missing status is still a frame-class failure, beside a missing name or
description.

**What to do.** Re-sync `scripts/frame_rules.py`. Nothing in your registries
changes. If a script or test of yours counts `FINDING (frame)` lines naming a
stakeholder's status, count the one `FINDING (integrity)` line instead.

### The interface-bridging rule waits until your assumptions registry holds a real row [since fc1daed3]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The whole interface-bridging rule (SR-211) now waits until
your assumptions registry holds a real assumption row, one whose id does not
end `-000`: the same adoption rule the requirement-side reports already follow
(SR-193, SR-194). Until then no boundary interface (a row with a tie-back) is
judged: one naming neither `bridged_by` nor `coincident` is not reported, and a
`bridged_by` entry naming an undeclared assumption does not fail `--strict`.
Before, both applied whether or not you had adopted the assumption tier.

**What to do.** Re-sync `scripts/assumption_rules.py`. Nothing in your
registries changes. If you have not written an assumption row, the advisories
the previous entry told you to expect disappear. They return with your first
real assumption row, one per boundary row still naming neither, together with
the `--strict` failure for any `bridged_by` entry naming an assumption you have
not declared.

### `process.md` §4 states who takes a held rung's approval [since d4e93937]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `process.md` §4 now says, once, what the approval dial's
"the human" means on a held rung: the approval is the owner's act, taken by the
owner or by an attended session acting on the owner's explicit delegation,
recorded with its scope in the approving commit or its log entry; a
mechanically triggered session (the unattended loop, a launcher-spawned worker)
never approves on a held rung. It also says which half is mechanical (the
loop's trailer and the held-status refusals) and which is review-enforced (the
delegation record, which nothing authenticates). The dial's comment in
`process.toml.template`, the ladder line in `AGENTS.template.md` and the
gate-advance skill now point at that paragraph instead of leaving "the human"
undefined. No behaviour changed: the refusals and the dial's values are as
they were.

**What to do.** Re-sync `docs/process.md` and the gate-advance skill, which are
the kit's. Your own `docs/process.toml` and `AGENTS.md` are preserved on
re-sync, so the pointers do not reach them by themselves: optionally copy the
four-line `WHO "THE HUMAN" ABOVE MAY BE` comment from the template's
`[attestation]` section into yours, and the ladder line's "and process.md §4"
into your `AGENTS.md`. If you have been approving held rungs through a
delegated session, record the delegation and its scope in the approving commit
or its log entry from now on.

### The approval brief sets apart the chains your dial releases [since 99d645ba]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `trace.py --approve modified`, and the
`docs/ratify/CURRENT.md` it writes, still render every chain owing an act, but
a chain whose every owing row sits on a rung your `[attestation]
human_approval_through` dial releases now renders after the others, in full,
inside a `<details>` block labelled "Waiting for automated adjudication" and
collapsed by default. An adjudication session approves those rows, not you. A
chain with any row on a held rung renders where it always did. The shipped
dial, `DevStg-Release`, holds every rung, so at that dial the brief is
unchanged.

**What to do.** Re-sync `scripts/trace.py` and `scripts/agent_common.py`. If
your dial releases a spine rung and you keep a `docs/ratify/CURRENT.md`, its
freshness check reports it stale until you regenerate it with
`trace.py --approve modified --out docs/ratify/CURRENT.md`. Nothing in your
registries changes.

### The kit's re-copy instructions name `--reattests` for a drifted row [since bdb0cc65]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Since the snapshot refresh refuses row by row, a bare
`intake.py snapshot` refuses a drifted approved row that the act neither flips
nor names with `--reattests <ROW-ID>`. The messages that tell you to re-copy
such a row now name `--reattests`, with the row id wherever the message knows
it: the pending-owner-actions drift line and the staged amend-without-flip
warn print the row; the re-attestation brief's header and the open-items
footer print `<ROW-ID>`. `intake.py adjudicate`'s refusal now gives the remedy
for the status the refused row reads: a `Drafted` row owes a first approval (a
reviewed `Status` move to `Approved` plus `intake.py snapshot` in the same
commit, with `--approves "<registry>=<REF>"` when the act rides a ref), a
`Founded` row whose text was amended owes `intake.py snapshot --reattests
<its id>`, and an out-of-vocabulary status owes a corrected cell. The two
snapshot-mirror findings (a snapshot file not byte-identical to its live
registry, staged or landed) no longer send you to a bare `intake.py snapshot`,
which copies nothing there or refuses the drift: each now prescribes restoring
the copy that was blessed, or a fresh reviewed act `intake.py snapshot
--approves "<registry>=<REF>" --reattests <ROW-ID>[,...]` for the registry
concerned. Every prescribed `--approves` names the registry by its stem (for
example `system-requirements`), which the snapshot CLI resolves under either
carrier; a CSV carrier's live path would be refused. The off-spine census note
in the re-attestation brief and the open-items view now states the three
things that copy an off-spine registry: a row in it moving into approval or
arriving approved (a de-approval copies nothing), `--approves` naming it, or
`--reattests` naming one of its rows. The shipped
`registries/last-approved-README.template.md` no longer describes a mechanical
flip inside `intake.py adjudicate` as a second writer of the record (that path
retired); its "How it is written" section now gives `intake.py snapshot` as the
one writer, with a first approval and a re-attestation as its two acts. No
behaviour changed.

**What to do.** Re-sync `scripts/pending.py`, `scripts/acceptance_record.py`,
`scripts/trace.py`, `scripts/gen_open_items.py` and `scripts/intake.py`, then
regenerate the re-attestation brief and the open-items view if you commit them.
Your `docs/archive/last_approved/README.md` is your own file, since approval
acts append lines to it: replace its "How it is written" section with the
template's by hand if you want the corrected text, and keep your recorded
lines.

### The test-first check dates a test case from when it became the requirement's, and names unapproved ones [since b37dbbb1]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/check_test_first.py` no longer dates a test case
from its own first approval. A test case counts as approved for a requirement
from the earliest commit at which it reads approved AND its `Verifies` names
the requirement or one of its design rows (a design row's `SR-Refs` read as
they stood at that commit), so an approved test case re-pointed at a
requirement after its code landed, directly or through a re-pointed design row,
is reported as late, dated at the re-pointing (SR-217). A requirement whose
implementation has landed is now also reported when one of its test cases does
not read approved, naming it, and the report line warns that the named test
cases' results may not reflect the intended behaviour. The step stays
warn-only; the exit codes are unchanged. It now also reads the design
registry's history, so it takes longer on a long history, and a design registry
still under an older carrier, or a declared start before it moved to TOML, is
reported unreadable, as the requirement and test-case registries already were.

**What to do.** Re-sync `scripts/check_test_first.py`. Expect the step to name
requirements it passed before: a landed requirement with a `Drafted` test
case, and one whose test case was re-pointed at it after its code landed. Each
is a finding to weigh, not a failure: approving a drafted test case clears
its line, and a late one stays reported, because the order is history.

### The assumption tier reaches the approval brief, the stage and the dashboard [since e8ca47f7]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Three readers of `docs/requirements/assumptions.toml` and the
stakeholder list. The approval brief (`trace.py --approve modified` and the
`docs/ratify/CURRENT.md` it writes) gains a section for each assumption or
surrogate owing an approval (`Drafted`, or approved and drifted from its
snapshot copy), leading with the requirements citing it and the needs they
reach, then its landing crossings, cells, evidence level and falsifier; an
assumption owing approval keeps the freshness check's window open.
`--approve assumptions`, or a list of `DA-`/`SUR-` ids, renders that section
alone. The derived stage reads the assumption, surrogate and stakeholder
tiers from each tier's first approved row: once a tier has one, a `Drafted`
row of it holds `DevStg-Boundary` (assumptions, surrogates) or
`DevStg-Needs` (stakeholders) in the live reading; the settled reading and
the headline stage never move for them. The assumptions registry is now a
declared stage input, so its fingerprint covers the file. The dashboard's
spine view lists, in each need's detail panel, the assumptions its
requirements rely on with their validity and evidence level. With no real
assumption row and no approved stakeholder, every output is unchanged.

**What to do.** Re-sync `scripts/trace.py`, `scripts/assumption_rules.py`,
`scripts/spine_rules.py`, `scripts/derive_stage.py`, `scripts/kitlib/stage.py`,
`scripts/traj_parse.py`, `scripts/rendering/traj_views.py` and
`scripts/gen_trajectory.py`. Then regenerate `docs/stage` with
`derive_stage.py`, since the new declared input moves its fingerprint even
when you keep no assumptions registry, and regenerate
`docs/ratify/CURRENT.md` and `PROJECT_STATE.html` if you commit them. Nothing
in your registries changes.

### The shipped `[generated]` list equals what the regeneration writes [since bc6a245f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `stack.ini.template`'s `[generated]` section declared three
artifacts while `trunk_step.py --regen` writes ten, and the integrator's
lane-close readers (the abandoned-claim check and `integrate.py audit`) treat
only the declared rows as generated. A claim commit, which folds the
regeneration in, therefore touched undeclared paths (`docs/stage`,
`docs/open-items.html` and the rest) that the audit then flagged. The template
now declares exactly the regeneration's writes: `docs/stage`,
`docs/open-items.html`, `docs/requirements/components.derived.toml`,
`docs/cli-reference.md` and `docs/interface-reference.md` (each with its marker
pair), `docs/reviews/rollup/` and `docs/ratify/CURRENT.md` join the three it
had, and the kit's tests hold the list equal to `trunk_step.REGEN_STEPS`.

**What to do.** Add the seven rows above to your own `docs/stack.ini`
`[generated]` section, keeping any rows of your own (a path whose file you do
not carry costs nothing). If you already declare `docs/ratify/` as a prefix,
it covers `docs/ratify/CURRENT.md`. Your hand-kept list is your ownership
declaration beyond the regeneration; the regeneration's share of it is now
the template's.

### Three checker readings stop reporting traced things as untraced [since bc6a245f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `trace.py` reads a design row's `;`-joined `module` cell as
one module per entry, and reads a module's `Implements:` header under the
declared source root without doubling its last segment, so an interface owner
reached either way no longer gets the "traces to no requirement" advisory (the
endpoint-coverage advisory, which reads the same modules, counts fewer
vacuous rows too). `check_doc_refs.py` adds an untraced-class count: each
module a design row lists in which none of the row's code symbols binds
(`main`, and any name every CLI module defines, does not count as binding),
listed by `--show-untraced` and totalled on the summary line, never the exit
code. `check_trajectory.py`'s shared-spec warning pairs two open items only
when their spec files match and their anchors are equal or one has none, so
items filed from different sections of one plan no longer pair.

**What to do.** Re-sync `scripts/trace.py`, `scripts/coherence.py`,
`scripts/check_doc_refs.py`, `scripts/check_trajectory.py` and
`scripts/kitlib/registry.py`, together: `check_trajectory.py` now calls
`kitlib.registry.shared_spec`, so the older `registry.py` fails it. Nothing in your
registries changes; expect fewer advisories, and read the new unbound-module
count as a list of design rows whose `module` cell names a file that holds
none of their code.

### `trace.py --tests-for`, the evidence join, and the worker brief's inner loop [since 39c95c77]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `trace.py --tests-for MODULE` prints, one per line, the test
files your spine links to a module: the design rows whose `Module` cell names
it, the test cases whose `Verifies` names one of them, and the paths under
`[paths] tests` in those cases' `Evidence`, reading the registries and
`stack.ini` from the directory `--docs` names (else `docs/`). It runs no checks
and writes nothing; it exits 1 when no design row names the module and 2 when
the name matches several. The join lives in `scripts/kitlib/spine.py`
(`evidence_items`, `resolve_modules`, `module_tests`) beside a pure rule,
`tier_findings(tcs, tier_of)`, that reports an approved `Smoke` test case none
of whose evidence runs in your smoke tier, and, as an advisory, a `Full` case
none of whose evidence is slow. The kit cannot know how your harness tiers
tests, so nothing ships that calls the rule: you bind `tier_of` to your
harness, in a test your per-commit tier runs, if you want the check. The worker
brief (`prompts/worker.template.md`) now tells a builder to run the listed tests
while iterating and the commit bar before every commit, and
`prompts/CATALOG.md` carries its new digest.

**What to do.** Re-sync `scripts/trace.py`, `scripts/kitlib/spine.py`,
`prompts/worker.template.md`, `prompts/CATALOG.md` and
`skills/spine-authoring/SKILL.md`. If you keep a
customised worker brief, add the inner-loop sentence yourself and regenerate
the catalogue with `gen_prompt_catalog.py`. Nothing in your registries
changes.

### A disposition's open item is a typed brief, and three lane-close paths spare what is not theirs [since b58b7ccd]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A `## Dispositions` draft now carries a human-owed open item
as an `[open_item]` table closing its block, with `one_line`, `blast_radius`,
`options` and `recommendation`, each required and non-empty. The intake mint
refuses, by name, the retired scalar `open_item = "<question>"`, a table
missing or emptying any of the four cells, and a cell outside them, and writes
the four cells verbatim into the minted open item (its `decision` derived from
`one_line`). `prompts/adjudicate-disposition.template.md` documents the table.
Three lane-close fixes change nothing you author: the quarantine's revert now
keeps `docs/id-watermark` and `docs/reviews/` as the lane left them; the
unload sheds `out/integrate.lock` beside `out/agent-loop.lock`; and a claim's
link-aware move never rewrites `OWNER_SCRATCHPAD.md`, so a dirty scratchpad
linking the claimed spec no longer refuses the claim.

**What to do.** Re-sync `scripts/intake.py`, `scripts/handback.py`,
`scripts/integrate.py`, `scripts/spec_move.py`,
`prompts/adjudicate-disposition.template.md` and `prompts/CATALOG.md`. If an
unmerged adjudication spec drafts a scalar `open_item`, rewrite it as the table
before its merge, or its mint refuses. Rows already minted are untouched.

### Observation tests are re-judged at each merge and at release [since 6957fb38]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A test case recorded as not automated (an observation test
case) is now checked at two checkpoints. At each work-item merge, the intake
mint hashes every observation case's declared `inputs` at the merged commit
and files one queued `rejudge` adjudication row for each case whose inputs no
longer match its latest result's judged digest, whose latest result has
expired, or which has no result; a case declaring no inputs is judged by
expiry and absence alone. No second row is filed while a case's row is open.
The new `scripts/intake.py rejudge --checkpoint release [--rev <commit>]` runs
the same check for release preparation, and the release checklist now carries
a required item naming that command and how many cases are due. The check runs
no model: a filed row is briefed by the new
`prompts/adjudicate-rejudge.template.md`, whose session records the result
with `scripts/record_observation.py` or says the judgment is a person's. New
kit script: `scripts/rejudge.py`. A declared `inputs` entry naming a path
outside the repository (absolute, drive-qualified, or still climbing out with
`..` once normalized, in either separator style; `docs/../src/a.txt` is inside
and reads `src/a.txt`) now fails the traceability check naming the case, the
observation writer refuses to record that case, and the inputs digest never
reads such a path, so a result's digest is only ever of committed bytes. A
committed symbolic link is not content: the digest excludes it in the
checkout and at a checkpoint alike, a declared link reading as absent and a
link inside a declared directory contributing nothing, so its target is never
read and a change to the target moves no result.

**What to do.** Copy `scripts/rejudge.py` and
`prompts/adjudicate-rejudge.template.md`, and re-sync `scripts/intake.py`,
`scripts/adjudicate_brief.py`, `scripts/prompts.py`,
`scripts/gen_release_checklist.py`, `scripts/assumption_rules.py`,
`scripts/record_observation.py` and `prompts/CATALOG.md`. Rewrite any
observation case's `inputs` entry that points outside the repository as a
repository-relative path. From the next
merge, every observation test case with no recorded result gets a re-judge row,
so expect one row per such case on the first merge after the upgrade; record a
result for each (`record_observation.py --tc <id> --outcome pass|fail --by
<who>`) or let the rows run. A case with no `max_age` cannot be recorded: give
it one before its row is picked up.

### The assumption gate: four check steps, off until you turn it on [since 6957fb38]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new `[checks] assumption_gate` key in `docs/process.toml`
(shipped `false`; absent or unreadable reads off) and four new built-in
`check.py` steps run by the new `scripts/check_assumption_gate.py`:
`assumption-gate` and `crossing-allocation` from DevStg-Boundary,
`interface-allocation` from DevStg-Arch and `assumption-evidence` at
DevStg-Release. They ask each requirement for the argument that carries it to
its needs: approved, active assumptions reaching its stakeholders or a
`coincident` waiver; for an interface-form requirement, each crossing it names
coincident or bridged by a cited assumption landing on it, and each boundary
interface reaching it coincident or bridged by a cited assumption; and at
release, current evidence or an unreopened accepted risk for every assumption
relied on. With the setting off every finding prints as an advisory and the
step passes; with it on, each finding fails the step. The derived stage reads
none of it. With the gate on, `trace.py` also leaves a falsified assumption out
of the falsification worklist, since the gate's boundary step fails it.

**What to do.** Copy `scripts/check_assumption_gate.py`, and re-sync
`scripts/check.py`, `scripts/assumption_rules.py`, `scripts/kitlib/config.py`
and `scripts/trace.py`. Add `assumption_gate = false` under `[checks]` in your
`docs/process.toml` (the template's comment on it is the documentation): the
four steps now run in your plan and print advisories, which is what turning
the gate on would fail. A `[step:<name>]` of your own named
`assumption-gate`, `crossing-allocation`, `interface-allocation` or
`assumption-evidence` now collides with a built-in step and must be renamed.

### The readability report gains a report-only flag-axis measure [since f7885a49]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new kit script, `scripts/flag_axis.py`, counts per
module the functions taking two or more boolean parameters and the call
sites passing a boolean literal positionally: the candidates for packing
booleans into one enum state. `scripts/check_readability.py` imports it
unguarded as its `flag-axis` measure, which reports a rise above a module's
stamped row in `docs/flag-axis-baseline` as a WARN and never refuses a
change, even when `[readability] gating` names it (one WARN line says it
gates nothing). `scripts/check_complexity.py`'s file walk is now public as
`source_paths`. The template's `[readability]` still declares
`measures = complexity`; the new measure is opt-in.

**What to do.** Re-sync `scripts/flag_axis.py` (new; the report will not
import without it), `scripts/check_readability.py` and
`scripts/check_complexity.py`. To adopt the measure, stamp your own baseline
over your own roots, never the kit's numbers:
`python scripts/flag_axis.py --root . --include "src/**/*.py" --include "tests/**/*.py" --restamp`,
then add `flag-axis` to `[readability] measures`. Skipping it changes
nothing.

### The complexity ratchet's opt-in layer, the structural-move rule and a deep-module-design skill [since f7885a49]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `PROCESS_OPTIONS.md` gains the "Complexity ratchet" layer
and its Applies-when index row: how to arm the complexity measure the kit
already ships report-only (the `complexity` measure of `[readability]`, run
by `[step:readability]`, and `scripts/check_complexity.py`), by stamping
your own baseline and then gating the measure or adding a whole-tree
`--mode enforce` step of your own. `PROCESS.md` §3 gains "A structural move
is its own commit", between the 0→A→B rule and Thin orchestrators. A new
`scope: kit`, `domains: [any]` skill, `skills/deep-module-design/`, states
the design moves a complexity finding names; `skills/INDEX.csv` has its row.

**What to do.** Take `docs/process.md` and `docs/process-options.md`
wholesale as usual. Copy `skills/deep-module-design/` and regenerate your
`skills/INDEX.csv`. `bootstrap.py --sync` refreshes only the skills a
per-agent directory already carries, so if your repo hand-curates
`.claude/skills/` (or another agent's), add the skill there yourself or
skip it with a stated reason. Arming the ratchet is your call; nothing
changes until you do.

### A review session may change only its verdict, rounds are read as committed, and a lane's Done-when is fixed at claim [since f61e22ff]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The checks key on the coordinator's session log (`# phase:`,
`# commits: before..after`). Right after a REVIEW session, a range that
changed anything but that session's own verdict file stops the loop needing a
human, naming the paths; the merge slot refuses the same range from the
committed logs with a new rung before the verdict gate. After a REVIEW or
CRITIQUE session, uncommitted changes that were not there before it fail the
draw (cooled, the same phase re-drawn) and are moved into one named
`git stash` entry, so the re-drawn review starts clean (a stash that fails
stops the loop needing a human instead); both arms route only
on a verdict as committed, never on the file on disk. The gate reads each
round at the end of its session's recorded range and only when that range
changed the round file, so a later commit rewriting a round changes nothing,
and a verdict its session never committed is no round. A session log is
append-only evidence: every reader takes it as the commit that added it
recorded it, and the merge slot refuses, by name, a lane commit that modified
or deleted one. A claim of a row with
no `## Done-when` item warns by name and still claims. A reviewer's brief
gains a `DONE-WHEN CHANGED SINCE CLAIM` block when the lane's own diff changed
a Done-when item (a tick, or evidence appended in the closed-spec form - a
dash, arrow or bracket followed by a completion word such as `LANDED` or
`DONE`, a path or test id, a backticked name or a commit sha - is not a
change; other appended prose is), and the merge mints one
brief-less adjudication row per such row. New module `scripts/kitlib/done_when.py`.

**What to do.** Re-sync `scripts/kitlib/verdict.py`,
`scripts/kitlib/done_when.py` (new: the package must be copied whole),
`scripts/agent_loop.py`, `scripts/integrate.py`, `scripts/intake.py` and
`scripts/bootstrap.py`. If your own loop writes session logs, they must carry
the `# commits:` range, and must never edit a log once committed: a round
whose log records none no longer counts at the gate, and a lane commit
touching an existing log refuses the merge. A reviewer that commits anything beside its verdict file now blocks the
lane's merge; a hook that auto-stages files into a reviewer's commit would do
that. Expect claim warnings for rows without a Done-when, including rows the
intake mint files; nothing refuses yet.

### The consolidation census runs beside unrelated judgements, a hand consolidation reads as unjudged, and two intake commands [since 464dc7ac]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The consolidation census no longer refuses while ANY
adjudication row is queued. It refuses while a judgement is in progress,
while another `consolidate` row is queued, while a queued judgement's
`Adjudicates` names a row of its candidate set, or while a queued judgement
would run before it in the scheduler's own order (an operator `Priority` at or
above 9); an unrelated, lower-priority queued judgement holds nothing back, so
a loop that always has one open can still consolidate.
Judgement rows and the `-000` example row are never candidates, and judgement
rows no longer enter the queue digest (every digest recorded before this was
taken with no judgement queued, so none moves). A consolidation's successor,
which guard 3 keeps from seeding a cluster and from being re-absorbed, is now
read from the judgement that ENACTED it: a closed `consolidate` row whose own
spec records a `## Consolidation` outcome of `consolidate` and whose
`## Dispositions` draft supersedes the absorbed row. A judgement that queued or
returned its rows, a cancelled one, or a hand consolidation (a trunk commit
moving rows to `restructured/`) makes no successor, so that host is an ordinary
candidate. The consolidate brief's `{prior}` lines are read from the
successors' `Supersedes` (they were read from the absorbed rows' own cell,
which a real close never writes) and mark each absorbed row `(judged by
WI-###)` or `(by hand)`.
Two commands: `intake.py consolidate [--dry-run]` runs the census, printing
its candidate set or its reason, and mints the one row; `intake.py sweep
--before <sha> --after <sha> --branch <lane> --merged WI-###[;WI-###]` re-runs
the merge-slot intake for a merge made outside the slot, judging the closes of
exactly the named rows (each outcome read from its terminal folder) beside the
range's diff triggers and the merge checkpoint's re-judge drafts; it refuses
without a two-commit range or the branch, and names on stderr each row whose
Done-when check could not run because that branch holds no claim of it. The `adjudicate-consolidate` prompt and
`PROCESS_OPTIONS.md`'s `restructured` definition say the same.

**What to do.** Re-sync `scripts/consolidate.py`, `scripts/intake.py`,
`scripts/adjudicate_brief.py`, `prompts/adjudicate-consolidate.template.md`
and `prompts/CATALOG.md`. If you consolidated by hand in the past, those hosts
now seed the census like any row, so the next census may propose absorbing
one; that is the judgement the hand commit skipped. If you merge lanes by hand
rather than through `integrate.py integrate`, run `intake.py sweep --before
<trunk before the merge> --after <trunk after closing its specs> --branch
<the lane's branch> --merged <the rows it closed>` after each one, or the rows
the merge owed are never minted. A direct caller of `consolidate.
consolidation_successors` or `reabsorption_refusal` now passes the spec bodies
(`consolidate.spec_bodies(root)`).

### An absolute-term advisory over needs, requirements and design rows, and no method-coherence advisory on an inspected Critique record [since 0ded5c77]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `trace.py` reports a new warn-only class, "Absolute-term
advisories", from the new sibling `scripts/absolute_terms.py`: an absolute
("never", "always", "every", "each", "all", "any", or a clause-opening "no",
"none", "nothing") in a need's `need` or `acceptance`, a requirement's
`requirement` or `acceptance_criteria`, or a design row's `detail`, whose domain
names nothing from a closed list (a registry and its row nouns, an id, a
declared set). Test cases are not scanned. The report lists one line per row
and cell; the console prints a single count line; the exit code never changes.
`recorded waiver: <reason>` in the tier's reason cell (`why`, `rationale`)
silences the row, the same marker the artifact-naming advisories read. The
tokenization and word lists are documented in the module. Separately, the
verification-coherence advisory no longer fires on an `Inspection` requirement
whose `requirement` subject, the text before its `shall`, names a Critique
record (both "Critique" and "record"), since a rubric or verdict named there is
what is inspected; any other Inspection row still warns. The spine-authoring skill gains question §2(d2), whether an
absolute's domain is really closed.

**What to do.** Re-sync `scripts/absolute_terms.py` (new; `trace.py` imports it,
so copy both or the checker ImportErrors), `scripts/trace.py`,
`scripts/trace_text.py`, `scripts/bootstrap.py` and
`skills/spine-authoring/SKILL.md`. Nothing gates, so no row must change, but the
first run on a registry written before the rule lists many rows: read the list
as a worklist, and for each absolute name its domain, bound it, carry it as an
assumption row, or record a waiver. A golden test over `trace.py`'s report
gains the new section.

### Needs compared with their recorded copy, a row missing its status or phase is an integrity finding, each registry's own copy stamp, and a re-attestation held to its amendment's scope [since e520b6e6]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The approval record now compares the needs file's needs and
stakeholders with their recorded copy: a need or stakeholder whose approved
text moved, status left `Approved`, is shown in `trace.py --approve modified`'s
new "Stakeholder needs and stakeholders owing an act" section with its moved
cells before and after, as is a `Drafted` one or one with no `status`. An act
approving a need or a stakeholder now names it in the act ledger's `approved`
list. Both tiers join the snapshot refresh's row-level refusal: an act that
copies the needs registry is refused while an approved need or stakeholder's
text moved unread, until `intake.py snapshot --reattests SN-###` (or `STK-##`)
names it; and an approved need or stakeholder absent from its recorded copy,
or recorded below approval, is an unanchored integrity finding. A needs file
still on the legacy markdown carrier is compared the same way.
A spine row (SN, SR, LLR, TC) with no `status` cell, or an SR, LLR or TC row
with no `phase` cell once any row is phased, is now an INTEGRITY finding, so
`trace.py --strict-integrity` fails on it at every stage, and the approval
brief lists such a row as owing its first approval. The brief's `_Baseline:`
lines, the open-items view and the first-approval brief name each registry's
copy with the commit that last wrote that copy, not the snapshot directory's
newest write. At merge, an adjudication lane whose act re-attests (`intake.py
snapshot --reattests`) a row outside the `Adjudicates` scope of the amendment
row it claims is refused by name; a lane claiming no amendment row may
re-attest nothing. `spine_carrier.needs_from_text(text, carrier)` now takes
the carrier (`.toml` or `.md`) and raises on a TOML text that does not parse;
`needs_or_refuse(path, text)` refuses naming the file, and the README
Must/Should floor refuses an unparseable needs file instead of reading it as
markdown.

**What to do.** Re-sync `scripts/spine_carrier.py`,
`scripts/baseline_snapshot.py`, `scripts/trace.py`, `scripts/kitlib/spine.py`,
`scripts/acceptance_record.py`, `scripts/adjudicate_brief.py`,
`scripts/gen_open_items.py` and `scripts/check_docs.py`. Run `trace.py
--strict-integrity`: for each "has no Status cell" finding give the row
`status = "Drafted"` (or its real maturity), and for each "has no Phase cell"
finding give it the phase it is delivered in. Before your next approval act,
run `trace.py --approve modified`: every need or stakeholder its need section
lists as drifted must be re-attested (`--reattests`) once its meaning is ruled,
or the act that copies the needs registry is refused. Regenerate the approval brief and
the open-items view; both change shape. A direct caller of
`spine_carrier.needs_from_text` passes the carrier of the file it read. An
amendment session that re-anchors rows names only the rows its row's
`Adjudicates` cell lists.

### The reviewer and worker briefs: the spec of record, and adopter-true text [since 47f8b573]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The reviewer brief names each work item's own spec file
under `docs/work/` (plus its `specref` target, where that points elsewhere) as
the spec of record; it no longer sends the reviewer to `docs/specs/`, which in
a scaffold holds only its README and inert example. `docs/process.md` §3 gains
"When a guard is owed" (a guard only at a trust boundary, or for an
irreversible or attack-exposed operation), and both briefs link to it rather
than restating it. §6 states the fan-out rules once: both delegation kinds
(down a tier, sideways to a peer tier) are kept, prose names tiers rather than
models, and review, critique, design-check and adjudication sessions never fan
out (prose, not enforcement). The spine-authoring skill states when a
parent's coverage by its children is honest: an LLR may rest on its parent's
coverage; an SR on its children only when they span its full dimensional space
and are not interdependent, and otherwise it is a recorded orphan or carries a
direct TC. The worker brief's sent body cites no record of the kit's own
repository (the evidence behind its rules moved to its dispatcher notes), and
its close-bar bullet points at `check.py`'s step table and `docs/stack.ini`
`[tiers]` instead of naming a wall-time budget a scaffold does not declare.

**What to do.** Re-sync `docs/process.md`, `prompts/reviewer.template.md`,
`prompts/worker.template.md` and `prompts/CATALOG.md`.
An operator override file passed with `--prompt-map` is yours: if it copied the
old sentence, change it the same way.

### A per-model guardrail payload, whole-directory skills, a `subagent-brief` skill, and the knowledge-pack review's doctrine edits [since 47f8b573]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/agent_loop.py` reads an optional
`docs/guardrails/core.<substring>.md` beside the vendored `core.md`: a session
whose model contains that substring gets that payload instead (the policy's own
matcher; the longest substring wins). The `[policies] guardrails` value still
decides whether anything is injected. `scripts/bootstrap.py` materializes a
selected skill's whole directory, not only its `SKILL.md`, so a skill citing a
file beside it arrives complete. A new kit skill, `subagent-brief`, states the
seven-part brief and six-section return for a delegated task. `AGENTS.md` gains
the partial-search bullet ("not found where you looked is not absent"), paid
for by removing three restatements (the comment "why" line, the contract
staleness line, the data-I/O split) and a shorter versioned-release line.
`docs/process.md` §3 names the receipt
mechanism behind the stand-alone rule, §6 states when to dispatch rather than
work inline, and `docs/process-options.md` states the build-tier
discriminator (how much the spec leaves open).

**What to do.** Re-sync `scripts/agent_loop.py`, `scripts/bootstrap.py`,
`docs/process.md`, `docs/process-options.md` and the new
`skills/subagent-brief/` (materialize it with `bootstrap.py --agents <yours>`
if you use skills). Merge the `AGENTS.md` bullet into your own copy by hand: it
is the file you customize. Nothing changes for a repo that vendors no
guardrails or no per-model payload.

### "system requirement" → *system specification*; "low-level requirement" → *design expectation* (prose only) [since 47f8b573]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The kit's prose, prompts and dashboard labels call `SR-###`
rows *system specifications* and `LLR-###` rows *design expectations*;
`docs/process.md` §2 carries the two glossary lines. The rename is prose only:
the `SR-`/`LLR-` prefixes, the registry file names
(`system-requirements.toml`, `low-level-requirements.toml`), the TOML table
names, the `DevStg-LLReqs` rung and the OKF export's concept types are
unchanged, so no reader, id or path breaks. Two generated labels move with it:
`trace.py`'s report counts table ("System specifications (SR)", "Design
expectations (LLR)") and the dashboard's definition card ("… system
specifications approved"). "Expectation" inside a need row stays ordinary
English.

**What to do.** Re-sync the kit files; regenerate `docs/test/report.md` and
`PROJECT_STATE.html`, and update any golden test of your own that pins the old
report or card labels. Separately, `docs/process.md` §4 now states the
absolutes rule over the matrix `absolute_terms.py` scans (needs, system
specifications, design expectations; never test cases), with its one waiver
grammar. In your own prose, rename at your pace: grep for
"system requirement" and "low-level requirement" and leave quotations, standards
names and old logs as they are. `check_vocab.py` does not refuse the old words,
because they remain correct inside quotations and file names.

### The dashboard de-emphasises a node by draining its hue, and marks a card cut at its bottom edge [since 1d84d77c]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A node outside the current selection or hover (the drill's
unselected blocks, which the default render shows because it selects one, and
the hover dim of the icicle, the flat roadmap and the knowledge graph) was
faded with opacity, which blended its label into its fill; it is now
desaturated through one declared page token, `--mute`, so its label and descend
arrow keep body-text contrast in both themes. The `--o-ghost` opacity token,
which only that fade used, is gone. A diagram card taller than its height cap
now fades its bottom edge while content is cut there, as it already did its
right edge, and a scroll region's focus ring is drawn inside the card so the
edge fade cannot hide it.

**What to do.** Regenerate the dashboard. A stylesheet or template of your own
that referenced `--o-ghost` should use `--mute` for a node, or `--o-dim` for an
edge.

### The delegated-decisions record and the `decision_recording` dial [since 4b7f6dae]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new `[attestation] decision_recording` dial in
`docs/process.toml` (`"off"` | `"record"` | `"escalate-first"`), shipped
`"off"`; an undeclared key reads `"off"`, and a value outside the three is
refused where the policy file is checked. Under `"record"` or
`"escalate-first"` each delegated run owes a record of the calls it made on the
owner's behalf, one TOML file per run at `docs/decisions/<run>.toml` (a lane's
run is named by its branch), in the format of the new
`decisions.template.toml`, scaffolded to
`docs/decisions/run-000-example.toml`: a top-level `high_risk` list, then one
`[decision.D-<n>]` table per call with `decided`, `alternative`,
`reversal_cost`, `why_not_escalated` and a `review` cell the owner fills in
place. The merge slot refuses a lane that closed without its record, a
partial close included, and reports a malformed entry without refusing; a dial
value outside its three is refused as configuration first. The loop hands each
build and adjudication session the path. New module
`scripts/kitlib/decisions.py`. The doctrine is the new process-options layer
"Delegated decisions record". A named-mode dial (`decision_recording`,
`adjudication_review`) is now validated trimmed and case-folded, the way its
reader reads it, and an unrecognized value is refused with the dial's own
vocabulary rather than the approval rungs' message.

**What to do.** Re-sync the kit files, `scripts/kitlib/` as a whole. Add
`decision_recording = "off"` under `[attestation]` in your `docs/process.toml`
(the kit-owned template carries it; an absent key already reads `"off"`, so
nothing changes until you set it). Copy `docs/decisions/run-000-example.toml`
from the template if you want the example beside your records. Before setting
`"record"`, merge the lanes in flight: a lane claimed before the dial was set
was never told to write its record, and its merge would be refused until
someone writes it.

### Retired spine rows leave a record in `docs/log.d/retired/` [since 32687d47]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A superseded spine row is still deleted, and now leaves one
record: `docs/log.d/retired/<ID>.md`, a `+++` TOML front matter holding `id`,
`date`, `successor` (empty when none) and `reason`. The new
`scripts/retire.py <ID> --reason "<why>" [--successor <ID>] [--date
YYYY-MM-DD]` deletes the row from its registry and writes the record, both as
working-tree changes for one commit; it refuses, writing nothing, a row that is
not live, a successor that is not live, a blank reason and an id that already
has a record. `retire.py --seed [--exclude ID[,ID...]]` writes
`docs/log.d/retired/before-the-record.toml` once, declaring the ids spent
before the record began and never an excluded one; `--replace` regenerates
a census that has not yet landed. `trace.py` prints two new
advisories, never in an exit code: a spent SN/SR/LLR/TC id with neither a record
nor a place in that census, and a file under `docs/log.d/retired/` whose text
has changed since it landed or that was removed (in a shallow clone that
cannot see a file's landing, its append-only status is reported as
unverifiable). The dashboard gains a Retired
tab once a record exists, showing each record's deleting commit read from git
(*unknown* in a shallow or squashed clone); `gen_trajectory.py --check` holds the
page to that commit wherever the checkout can resolve it, and ignores it only
where it cannot. `trunk_step.py --compile-log` is
unchanged: its fold reads only the top level of `docs/log.d/`, so the records
stay. The shipped `orphans-allow.template` gains a `docs/log.d/retired/*` line
stating why. PROCESS.md §5 states the records are for lookup, not browsing.

**What to do.** Re-sync the kit files, `scripts/retire.py` included. Run
`python scripts/retire.py --seed` once, in the commit that takes the re-sync
(`--exclude` naming any id a branch still in flight has reserved, since that
id is not retired): without the census every id your repository has already
spent is reported as missing a record. Add the `docs/log.d/retired/*` line and its reason to your
`docs/orphans-allow` (the existing `docs/log.d/*` glob already matches the
records; the line states why they are kept). From then on, retire a row with
`retire.py` rather than by hand.

### One adapter per provider runner: codex and opencode usage captured, occupancy from the latest request [since 46970249]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new kit script, `scripts/session_adapters.py`, holds one
adapter per provider runner, chosen by the launched executable's name. The
codex route now runs `exec --json` beside the `--output-last-message` file it
already carried, and the opencode route runs `run --format json`; the adapter
adds both flags at launch, so your `docs/agents.toml` command templates are
unchanged. A successful codex call's final text still comes from the
last-message file, and opencode's is read out of its event stream. Each call's
usage events are kept verbatim in the session log's `# raw-usage:` header, so
codex and opencode sessions record their usage for the first time;
`run_session` now returns the whole captured stream and no longer reads any
file back itself. The session log's `context-used`, `context-window` and
`context-pct` columns now hold the occupancy of the session's latest request
(claude: the last assistant event's prompt; opencode: the last step's prompt,
no window reported; codex: its rollout's last request, read only under a
declared `CODEX_HOME`), where they had held the cumulative usage over the
window, which read far above 100%. Logs written before this keep the old
meaning.

**What to do.** Re-sync the kit files, including the new
`scripts/session_adapters.py`. A registry row whose template already carries
`--json` or `--format json` is not given a second one. If you wrap one of the
three runners in a script whose name starts `claude`, `codex` or `opencode`,
it now receives that runner's flags; rename the wrapper if it cannot take
them. Read any `Ctx %` figure from before the re-sync as the old cumulative
reading.

### One session service for every model call, and the OpenTelemetry usage record in the session log [since 46970249]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new kit script, `scripts/session_service.py`, is the one
path every model call takes: the worker loop's sessions, the hands-on sitting,
the route probe and the dual-plan hats all hand it a `Call` and it launches,
accounts and records them. `agent_common.invoke_and_persist` and
`agent_session.invoke_session` are gone, and `run_session` is called only by
the service. The session log's header (`docs/iteration/*.log`) now carries the
usage record, the same columns for every runner: `cli`, `semconv` (the pinned
revision of the OpenTelemetry GenAI conventions,
`open-telemetry/semantic-conventions-genai@e57c543b…`),
`gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.response.model`,
`gen_ai.conversation.id`, `gen_ai.usage.input_tokens` (inclusive of cached
input), `gen_ai.usage.cache_read.input_tokens`,
`gen_ai.usage.cache_write.input_tokens`, `gen_ai.usage.output_tokens`,
`gen_ai.usage.reasoning.output_tokens`, `fresh-input-tokens` (input less both
cache counts), `raw-usage` (verbatim), `usage-scope`, `usage-source` and
`usage-status`. A count a runner does not report is empty, not 0. The columns
`requested-model`, `reported-model`, `input-tokens`, `output-tokens` and
`reasoning-tokens` are retired. Claude's reasoning count is now read from
`output_tokens_details.thinking_tokens`, and its reported model no longer goes
blank when a background model's usage sits beside it. A session log's
transcript is now the whole captured stream (a successful codex session's
included), bounded and redacted as before. `agent_common.read_log_meta` reads
dotted header keys, and header values now pass the same credential redaction
as the transcript (a verbatim `raw-usage` line can carry a runner's result
text).

**What to do.** Re-sync the kit files, including the new
`scripts/session_service.py`. If your own tooling reads the session-log
headers, move it from the five retired columns to the `gen_ai.*` ones, and
note that `gen_ai.usage.input_tokens` counts cached input where the old
claude `input-tokens` did not (`fresh-input-tokens` is the old meaning). If
you called `invoke_and_persist` or `invoke_session` from your own scripts,
hand `session_service.call` a `session_service.Call` instead. Logs written
before the re-sync keep their old columns; nothing rewrites them.

### Adjudicator session retention as the session service's keep operation, a new `[adjudicator]` table shipped OFF [since 46970249]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `process.toml.template` gains an `[adjudicator]` table
(`context_reset_pct`, `retain_for`, `keepwarm_minutes`,
`reset_on_same_artifact`), shipped at `context_reset_pct = 0`, where the whole
layer is inert: no session id minted, no resume flag, no store written, and
every adjudication a fresh session exactly as before. With the dial on, an
adjudication of a retained class resumes a session an earlier one minted
(claude `--resume`, codex `exec resume`, opencode `--session`) through the
session service, under a dedicated CLI home (`CLAUDE_CONFIG_DIR` or
`CODEX_HOME` under `out/adjudicator/home/`). The retained session's record is
written to `out/adjudicator/` under the primary checkout, under a store lock,
with a lease so no two calls use one session at once. It drains at the dial,
or when the agent guides, the policy file, a loaded skill, the adjudication
template or the runner's version changes; it retires at the first launch where
no queued adjudication or active lane belongs to a chain it judged, and at
once when a call errors, times out or fails to launch. The dispatcher pings a
due retained ANTHROPIC session with a one-turn call (`--max-turns 1`) on its
own thread while lanes are out (`keepwarm_minutes`, 0 = off), and commits its
session log between polls over a clean trunk. The session log gains two columns,
`session-gen` and `reset-reason`, empty on every call the layer did not
retain.

**What to do.** Re-sync the kit files, including the new `scripts/session_keep.py` (the keep operation's rules and store). Add the `[adjudicator]` table to your
`docs/process.toml` with `context_reset_pct = 0` (an absent table already
reads as off, so nothing changes until you add it). `out/` is already ignored,
so the store needs no `.gitignore` edit unless you narrowed that ignore.
Turning the dial on is a decision to take only after checking the layer on the
machine it runs on, and it needs credentials provisioned into the dedicated
homes first (for example `CODEX_HOME=out/adjudicator/home/openai codex login`,
and `CLAUDE_CONFIG_DIR=out/adjudicator/home/anthropic claude` once
interactively); a retained launch without them fails and retires its session.

### Requirement joint-delivery classification [since 28d35286]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The optional system-requirement key `delivered_with` carries
the ids of sibling requirements that jointly deliver a shared need. The
assumption-tier report classifies such a row `joint`, fails an undeclared
sibling, warns when siblings share no need or a joint row also claims its own
specification delivers the need alone, and does not inherit assumptions between
siblings. Changing the cell is approved-content drift and re-opens the row's
attestation. The per-need state view names joint rows and their siblings.

**What to do.** Take the updated requirement schema, carrier maps, template,
assumption rules and state-view modules together. For a requirement that only
delivers its need with sibling requirements, add `delivered_with = ["SR-..."]`
using declared siblings that share a need, then re-attest that requirement. Do
not copy a sibling's assumption citations: each row continues to cite only the
premises its own argument relies on. Repositories not using joint delivery need
no registry edit, and the assumption tier remains warn-only until its declared
gate is armed.

### Owner-registry gates for queued work [since 2a902b50]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Readiness loads the IF-073 owner gates through the scheduler;
its records carry the gating ids and titles. Frontier/status projections list
blocked work apart, worker briefs hold it, and the trajectory checker reports
dangling `wi_refs`. Intake keeps the successor in `wi_refs` and writes no OI
edge into `needs`. The work-item row format and directory status are unchanged.

**What to do.** Take schedule.py, traj_status.py, agent_brief.py, intake.py and
check_trajectory.py and spine_carrier.py together with the work/open-item
template guidance and `prompts/adjudicate-disposition.template.md` (refresh
`prompts/CATALOG.md` with `gen_prompt_catalog.py`). Review
pending `wi_refs` against IF-073 in the owner registry header: move context-only
references into prose, retain ruled history, and record hand-held gates there.
The approved legacy OI-edge contract requires separate amendment before its
reader compatibility can be retired; do not introduce new OI `needs` edges.

### Codex cache writes and retained compaction observations [since 83db9d75]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Codex usage reads `cache_write_input_tokens` when present,
including zero. Cache writes are taken as included in input, as the usage
shape implies but not yet verified live; fresh input subtracts both cache
counts and is clamped at zero. Retained codex session records and logs carry `compacted`
and its source (`compaction_source` in the store, `compaction-source` in logs):
`reported` for a rollout `compacted` entry, otherwise `inferred` for a drop in
any consecutive new rollout request prompt, starting from the stored prompt.
A rollout request cursor excludes old requests. Exec turn totals never drive
inference; without a readable rollout no new inference is recorded. A kit
reset clears the comparison. Existing records without a rollout cursor learn
the latest prompt and cursor before inferring. Other runners carry no compaction observation.

**What to do.** Copy the updated `session_adapters.py`, `session_keep.py`,
`session_service.py` and `agent_common.py`. Existing retained records need no
migration. Treat `inferred` as a prompt-drop observation, not a provider event.

### Sensor steps: optional path triggers [since 83db9d75]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A `[step:<name>]` may declare `paths`: comma/whitespace-separated,
repo-relative case-sensitive fnmatch patterns (`*` spans `/`). The gate selects
at or above `from-stage` OR when a changed path matches. Staged changes take
precedence, else a claimed lane uses its integration base to HEAD. Empty or
unreadable changes run path-declaring steps. Deletions and both rename paths
count. The hook invokes `check.py --path-triggered` for the same selection over
only opted-in steps except `smoke`: its per-commit bar is already run by hand,
so the hook does not repeat it. Smoke remains rung- or path-selected at gates.
Blank or absent paths keeps the existing rung-only rule.

**What to do.** Take `scripts/check.py`, `scripts/kitlib/config.py` and
`hooks/pre-commit` wholesale. Retain your stack's step commands and rungs; add
paths only where the sensor should run below its rung, including its source,
tests, baseline, script and config. The template's readability section shows
the optional key; complexity, census and smoke examples remain inactive so
this change arms no new downstream gate. The PROCESS docs explain selection.

### Observation rubric and judgement cadence [since 122816da]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Observation TC rows now carry `rubric`, `trigger` and optional
`min_work_items`; both carriers preserve them and `gen_cases` derives its legacy
CSV header from the same schema/column map. `rejudge` delegates closed-work
cadence to the new shipped `observation_cadence.py`, reads the default
`[checks] observation_min_work_items` at the checkpoint commit, and respects
file, component, release and explicit stage-gate triggers. `check_trajectory`
warns on missing rubric references. The rule lives in
[PROCESS.md observation judgement](PROCESS.md#observation-judgement).

**What to do.** Take the kit-owned scripts/templates wholesale, including
`observation_cadence.py`; add `observation_min_work_items = 10` under `[checks]`
in the preserved project process config. Add rubric references and numbered
anchors before new observations are first judged. Existing cases may keep
undeclared triggers: input changes remain their trigger under the floor.
Declare triggers deliberately and raise a case floor with `min_work_items`
where needed. Closed work must be archived in the standard terminal folders;
a history without archived closes does not satisfy the floor. Record expiry
still forces re-judgement. Gate preparation runs
`python scripts/intake.py rejudge --checkpoint stage-gate` (`--rev <commit>`
names the checkpoint revision); the release CLI/checklist use the release
checkpoint. No carrier
migration is required for existing rows with omitted cells.

### Assumption observation briefs and release confirmations [since 30ee386b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** First-approval and re-judge briefs show assumption-only
observation cases under the existing assumption approval chain. The release
checklist has a separate assumptions section: active Approved assumptions and
any assumption with no falsifier appear once with an `ASSUMPTION DA-###` marker,
the falsifier or missing notice, and linked observation case ids. A checked box
asserts only not falsified; generation does not set standing.

**What to do.** Re-sync `scripts/adjudicate_brief.py`,
`prompts/adjudicate-rejudge.template.md` and `scripts/gen_release_checklist.py`,
then regenerate `prompts/CATALOG.md` (`python scripts/gen_prompt_catalog.py`):
the template's hash moves.
These readers use the existing assumption registry and TC `assumption_refs`
schema; migrate older spine carriers before adopting that schema. Regenerate
the release checklist for the next sign-off and have a person recall the
falsifiers and set standing when warranted. Repositories without an assumptions
registry need no new registry or section.

### Required stage-gate observation re-judges [since 00467fc7]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The shipped gate-advance skill requires filing due stage-gate
observation re-judges before signing a rung, and recording the command output
beside the check output in the audit log.

**What to do.** Re-sync `skills/gate-advance/SKILL.md` and refresh its agent
mirrors. Before signing a rung, run
`python scripts/intake.py rejudge --checkpoint stage-gate` at the commit being
signed and paste its output into `docs/log.md` beside the check output.

### Observation methods in the assumptions release checklist [since f2bc66c1]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The release checklist's assumptions section now lists only
observation cases (`Automated = No`) as an assumption's method. Automated test
cases carrying `Assumption-Refs` drop from that method list.

**What to do.** Re-sync `scripts/gen_release_checklist.py` and regenerate the
release checklist for the next sign-off. Adopters whose automated test cases
carry `Assumption-Refs` will see those cases drop from the assumptions method
list; their registry references remain intact.

### No assumption evidence ladder: standing and falsification only [since 1273a994]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** An assumption carries `status`, `standing` and its
`falsifier`, and no evidence level: the `assumed | specified | monitored |
sampled` ladder is gone, along with the advisory for an approved, active
assumption with no current passing result. A passed observation proves nothing
beyond its sample; the one evidence-shaped signal is a failing observation, and
a person or an adjudication records it by setting `standing = "falsified"`. The
approval brief and the dashboard's per-need view show an assumption's cells,
standing and falsifier with its cases under **Can be falsified by**, never
`Evidenced by` or a level. With `[checks] assumption_gate` on, the
`assumption-evidence` release step (name kept) asks for no result: it fails a
relied-on assumption only when it is `falsified` and no accepted risk that
still stands covers it. A passing result no longer makes an accepted risk moot;
its reopen triggers are unchanged, and `standing` is among the cells it is
bound to, so a risk accepted while an assumption was active reopens once it is
recorded falsified.

**What to do.** Re-sync `scripts/assumption_rules.py`,
`scripts/check_assumption_gate.py`, `scripts/record_observation.py`,
`scripts/trace.py`, `scripts/traj_parse.py`, `scripts/rendering/traj_views.py`
and `scripts/kitlib/spine.py`; regenerate the approval brief (`trace.py --approve
modified --out docs/ratify/CURRENT.md`) and `PROJECT_STATE.html`. No registry
cell changes: `assumption_refs`, `sampling`, `sample_size` and
`acceptance_rule` stay. Amend your own requirement and test-case rows that
promise an evidence level or a current-evidence release gate. With the gate
on, review each relied-on assumption whose `standing` reads `falsified`: amend
it, or accept the risk again in a reviewed act while it stands falsified.

### The work README's owner-gate line, and the cadence cells' class [since 26ab18d4]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The work-directory README names the IF-073 owner gates as
`requirements/open-items.toml` in a code span instead of a relative link, so a
repo without the open-items registry no longer gets a broken-link failure from
`check_docs` on top of the absent-registry warning. The test-case cells
`Trigger`, `Rubric` and `MinWorkItems` are now named in the approved half of
the cell split rather than reaching it through the residual; amending one on an
approved case still owes a re-attest, as before.

**What to do.** Re-copy `work/README.template.md` over `docs/work/README.md`
(keeping any contract header you added above it) and re-sync
`scripts/acceptance_record.py`. No registry cell changes.

### The per-decomposition perspective record [since 9233772b]

*(Superseded by the entry below that retires the perspective record, "A
decomposition round's sitting brief carries the applicable hats' questions" —
if you are syncing past that commit, skip this entry: the `record` command it
adds is gone there.)*

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/hats.py` gains a `record` subcommand. It writes a
`<stem>.perspectives.toml` beside a decomposition's own record. The file lists
which declared hats applied (each hat's `applies_when` over the parent needs),
the scoped rows each produced (their own `Hat-Refs`), and an authored one-line
`no_finding` for each applicable hat that produced nothing. `record <file>
--check` reports MISSING (an applicable hat with neither), STALE and CONFLICT.
It is warn-first: `--strict` exits 1, and no gate looks for these files. The
`spine-authoring` skill (c3) and PROCESS.md §1 tell the decomposing session to
write the record and the adjudicator to review from it. The shipped
`hats.template.toml` header no longer says the record is unbuilt.

**What to do.** Re-sync `scripts/hats.py`, `skills/spine-authoring/` and
`PROCESS.md`. No migration: records are opt-in per decomposition, no existing
file changes shape, and nothing gates on one. Your preserved
`docs/requirements/hats.toml` keeps its old "not built yet" header comment.
That comment is now stale, so edit it when you next touch the roster.

### Codex occupancy read from codex's default home [since e78204b4]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The codex adapter in `scripts/session_adapters.py` used to read
a session's rollout only under a `CODEX_HOME` set in the launch environment, so
a codex route that set none recorded blank `context-used`, `context-window` and
`context-pct` columns, and a retained codex session's reset had no occupancy to
act on. With no `CODEX_HOME` set it now reads the rollout under codex's own
default home (`~/.codex`), the same place codex writes it. The lookup is still
by the exact thread id, so no other session's file is read. A `CODEX_HOME` set
in the launch environment, including a retained session's dedicated home,
still wins.

**What to do.** Re-sync `scripts/session_adapters.py`. There is nothing to
configure: your codex sessions start recording occupancy, and compaction
observations, on the next call. Session logs written before the re-sync keep
their blank columns.

### Amended needs reach the meaning-or-clarity adjudication; CLARITY re-attests on a held rung [since 2aad71a3]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The amendment walk (`acceptance_record.AMENDMENT_CSVS`, read
by `staged_spine_amendments`) now covers the need tier and the assumption
registry's assumptions and surrogates beside SR/LLR/TC. An approved row of
those tiers whose approved text moves on merged trunk mints one `amendment`
adjudication row, and the pre-commit amend-without-flip warn names it, where
before it surfaced only on the owner's approval brief with no meaning
judgement. The amendment brief renders those rows. Ruled decision 2's held arm
gains one case (`intake.adjudication_action`, PROCESS.md §4): on a held rung an
adjudicator session re-attests a row it rules CLARITY, naming its verdict
(`intake.py snapshot --reattests <ROW-ID> --verdict <file>`). The act ledger
entry carries an optional `verdict` field, the merge slot refuses a held-rung
re-attestation whose verdict does not rule the row CLARITY, and
`open-items.html` lists every verdict-carrying act for audit. A MEANING row
and a first draft on a held rung stay the owner's. The brief now tells a
CLARITY verdict to name its rows in `--reattests`, which coordinators already
did.

**What to do.** Re-sync `scripts/acceptance_record.py`,
`scripts/baseline_snapshot.py`, `scripts/intake.py`,
`scripts/adjudicate_brief.py`, `scripts/gen_open_items.py`,
`prompts/adjudicate-amendment.template.md` and `PROCESS.md`, then regenerate
`docs/open-items.html`. No migration: existing ledger entries keep their shape
and still parse. If your dial holds the needs rung, expect your next merged
need amendment to mint an adjudication row rather than wait silently on your
brief.

### Work items cite the open items they wait on; decisions to review [since 25b9f57e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The edge between a work item and an owner decision reverses.
A work item that waits on a decision cites it in its own `needs`
(`needs = ["OI-7"]`) and reads `blocked`, the item named, until the item leaves
`pending`; an open item carries no work-item pointer, and nothing reads a
`wi_refs` cell any more (`kitlib.spine.HISTORICAL_KEYS` declares it historical:
preserved on the rows that have it, authored by no new row). One queue
projection (`kitlib.spine.open_item_queue`, read through
`pending.open_item_queue`) now decides what the owner sees:

- `open-items.html` shows a pending item as a card only when a queued work item
  cites it, beside the rows it holds; a pending item no queued row cites is
  named in an integrity notice instead, and `check_trajectory` reports it as an
  ERROR at every gate, even in a repo with no work items.
- The status snapshot's open-items bullets and its Blocked list read the same
  projection, and the Next-work card names the item that holds a row.
- `check_trajectory` fails an open row whose cited items are all ruled while
  its `specref` still names the open-items registry, and backlog staleness
  clocks such a `specref` per cited item.
- A new pre-commit step, `ruling-sync` (`check.py --ruling-sync`), and a new
  merge-slot rung refuse a commit that takes an open item out of `pending`
  unless the same commit updates the Done-when of every row open in its parent
  that cites the item, or closes or removes that row. Each lane commit is
  judged against its first parent, so a `--no-verify` commit is still refused
  before it lands.
- `intake` writes a minted open item's id into its successor's `needs` and,
  when the successor has no `specref`, points it at
  `docs/requirements/open-items.toml#OI-NNN`. A non-Python bootstrap files its
  OI-3 together with a queued placeholder `WI-001`.
- The shipped open-items template drops its live example rows `OI-1` and
  `OI-2` (the status template's examples now point at the inert `OI-000`) and
  the `wi_refs` cell of its example row.
- Delegated-decisions records gain a `reviewed` key (`kitlib.decisions`): the
  owner marks an entry reviewed by setting it, and `open-items.html` ends with
  "Decisions to review", listing every entry not marked reviewed, high-risk
  first; the status snapshot counts them. A note in `review` alone no longer
  marks an entry reviewed, and an unrecognized `reviewed` value is reported as
  a format finding.

**What to do.**

1. Re-sync `scripts/schedule.py`, `scripts/check_trajectory.py`,
   `scripts/acceptance_record.py`, `scripts/check.py`, `scripts/integrate.py`,
   `scripts/intake.py`, `scripts/bootstrap.py`, `scripts/pending.py`,
   `scripts/traj_status.py`, `scripts/gen_open_items.py`,
   `scripts/agent_brief.py`, `scripts/check_docs.py`,
   `scripts/migrate_carrier.py`, `scripts/rendering/traj_panels.py`,
   `scripts/kitlib/spine.py`, `scripts/kitlib/decisions.py`,
   `hooks/pre-commit` (its `--run-steps` list gains `ruling-sync`),
   `prompts/adjudicate-disposition.template.md`, `decisions.template.toml`,
   `PROCESS.md`, `STATUS.template.md` and both `work/` templates. If your repo
   keeps its own pre-commit hook, add `ruling-sync` to its `--run-steps` list.
2. **Migrate every pending open item** in `docs/requirements/open-items.toml`,
   including those with no `wi_refs`. For each one, write its id into the
   `needs` of each queued work item it holds. Then delete the pending row's
   `wi_refs` cell. If no queued row should cite it, file a queued placeholder
   (a `title`, a `safety_class`, `needs = ["OI-N"]` and
   `specref = "docs/requirements/open-items.toml#OI-N"`). Leave ruled rows'
   `wi_refs` as they are: they are history. No transition reader is kept, so a
   pending item left uncited fails `check_trajectory` until it is cited.
3. Edit your registry's header comment to say what the shipped template's
   header now says: work items point to open items, older rows may carry
   `wi_refs` as history, and ruling an item updates its citing rows in the
   same commit.
4. If your copy still has the template's example rows `OI-1` and `OI-2`, and
   they are not decisions you mean to make, delete them, and point your
   status.md's example bullets at `OI-000`.
5. Regenerate `docs/open-items.html` and the status snapshot. Existing
   decisions-record entries read as not reviewed until you set `reviewed`; no
   record has to change shape.

### The kit glossary [since 75c73444]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The kit ships a glossary, `GLOSSARY.md`, scaffolded to
`docs/glossary.md`: the working terms for lanes, sessions and adjudication,
each defined once, with where a session's strength (tier and effort) is set
today. One term names one concept: the adjudicator is one role, whether its
session is retained or fresh and whether the loop or a person launched it. An
entry marked *Planned* names designed machinery that is not built yet and says
what runs in its place. `docs/process.md` gains one sentence linking to it,
including the lane lifecycle (states, substates, conditions) under its "lane
state" entry. No script behaviour changes.

**What to do.**

1. Copy `GLOSSARY.md` to `docs/glossary.md` (kit-owned: overwrite freely on
   later re-syncs). Re-running `bootstrap.py --dest .` creates it, since the
   file is new and bootstrap skips only existing files.
2. Regenerate `docs/process.md` as §2.2 describes, so the new link lands.
3. Take `scripts/bootstrap.py` and `scripts/kitlib/bootstrap_manifest.py`,
   whose inventory now lists the glossary.

### The plan gate: `D#`/`F#` clauses, `Excludes:`, the SR/TC diff, the `Tier` column [since 883b3edf]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `plan_coverage.py` gains a SINGLE run beside the dual-plan
one. `--item SPEC.md` reads one claimed item: its Done-when items are the
clauses `D1…Dn`, in order (`kitlib.done_when.items`), and `--findings FILE`
adds open review findings declared as `F1: <text>` lines on a replan. In
both runs coverage is now the gate: every clause (`C#` in a dual run, `D#` and
`F#` in a single run) is covered by a plan row's `Covers` cell or named on an
`Excludes: <ref>[; <ref>] — <reason>` line, and an unexplained gap exits 1
naming the clause and its plan. A single run also diffs the item's `sr_refs`
and every TC verifying them: each SR must be cited by a row (an item SR cannot
be excluded), and each such TC named in a row's `Covers` cell (to run or
amend), or excluded with a reason. The planner grammar every run reads gains two things: the
`Excludes:` line (an em dash, an en dash or a spaced hyphen before the reason;
a line with no reason, or naming an undeclared clause, is a finding in both
runs) and an optional `Tier` column in the `Plan-WI` table, carried for the
consumer that applies it and not validated here. The report shows
`- excluded: <ref> - <reason>` lines and, in a SINGLE run, a
`## SR/TC diff: <plan>` section.

**This is a behaviour change for a dual run.** A dual plan that leaves a goal
`C#` uncovered with no `Excludes:` line now exits 1, where it exited 0 before.
The `--out` report bytes are unchanged for a plan with no `Excludes:` line;
stdout gains one `plan_coverage: FAIL - <plan>: C# is neither covered by a row
nor excluded with a reason: ...` line per gap. In a dual-plan round this sends
the implicated plan to its one repair, then PAGEs the round if the gap
persists. A free-form "excluded" note in a plan's prose no longer counts.

**What to do.** Re-sync `scripts/plan_coverage.py`,
`scripts/plan_coverage_step.py` (docstring only) and
`prompts/dual-plan-planner.template.md`, whose Notes instruction now asks for
one `Excludes: C# — <why>` line per uncovered clause. If you pass a planner
override with `--prompt-map`, teach it the same `Excludes:` line, or its plans
will fail the gate on every deliberate gap. Plans already on disk that declare
their exclusions in prose need an `Excludes:` line each before they are
re-checked. If you wrap `plan_coverage.py` yourself, note that exactly one of
`--goal` or `--item` is now required, and `--findings` is only valid with
`--item`.
### The coordinator context guard, shipped off [since eae1f486]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `process.toml` gains a `[coordinator]` section with two
dials: `context_guard_pct` (shipped `0`, meaning off) and
`context_window_tokens` (shipped `200000`). A new script,
`scripts/coordinator_guard.py`, is the guard: with the threshold on, one
Claude Code coordinator session holds a lease under `out/coordinator/`, its
transcript is measured, and at the threshold drain mode latches and the
work-item claim refuses. `scripts/integrate.py` imports it, and `claim` calls
it on every route except the live dispatcher's. At `0` it reads nothing and
refuses nothing, so claims behave exactly as before. `scripts/session_keep.py`
gains two extracted helpers (`primary_out_dir`, `dir_lock`), with
behaviour unchanged.

**What to do.** Re-sync `scripts/coordinator_guard.py`, `scripts/integrate.py`
and `scripts/session_keep.py`, and add the `[coordinator]` section to your
`docs/process.toml` with `context_guard_pct = 0` and
`context_window_tokens = 200000`, copied from the template, so your file
declares the template's sections. Nothing else is needed: the hook
registration and the relaunch launchers stay in the kit's own repository.
Turning the guard on needs them, so leave the dial at `0`.

### Spine text before the approval act, in two commits [since 7db81c98]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A commit that writes under `docs/archive/last_approved/` may
change no spine cell except `Status`, and may add or remove no row (the SN, SR,
LLR and TC tiers and the assumptions registry's two). Spine text is committed
first, on its own; the act (the `Status` flips, `intake.py snapshot`, its act
ledger and the regenerated views) is a second commit. The flips and their copy
still ride one commit. **Amend-plus-flip is no longer approval**: amending a
row and approving it in the same commit is refused, and so is
`intake.py snapshot --reattests` in the commit that carries the amendment.

- A new pre-commit step, `text-then-act` (`check.py --text-then-act`), refuses
  a mixed commit, a direct trunk commit included. A merge is judged by what
  neither parent carried. A `git merge --squash` landing is let through only
  when the tip named in `SQUASH_MSG` contains HEAD, its spine and record are
  staged as that tip's own, and every commit it squashes passes; otherwise the
  squash is judged plainly, so rebase an act-taking lane onto trunk first.
- A new merge-slot rung judges each lane commit against its parents, so a
  `--no-verify` commit is still refused before it lands. The lane's own
  landing commit is not held to the rule.
- The snapshot refresh's refusal no longer offers "flip the row in the same
  tree", and the amend-without-flip warn now says to re-attest in the next
  commit.

**What to do.**

1. Re-sync `scripts/acceptance_record.py`, `scripts/baseline_snapshot.py`,
   `scripts/check.py`, `scripts/integrate.py`, `hooks/pre-commit` (its
   `--run-steps` list gains `text-then-act`) and `PROCESS.md`. If your repo
   keeps its own pre-commit hook, add `text-then-act` to its `--run-steps`
   list.
2. **Your held-rung approvals become two commits.** Where you used to amend a
   row and flip it, or amend it and run `intake.py snapshot --reattests`, in
   one signing commit, commit the amended text first (leave it `Drafted`, or
   `Approved` for a re-attestation), then make the act its own commit. A lane
   that already holds a mixed commit is refused at the merge slot: rewrite it
   as two commits before it lands.

### Shared stages in `kitlib`, and the fragment link rebase through `spec_move` [since b27ef5d1]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Copies of one stage across the kit scripts now call one home
(the 0→A→B rule). Behaviour, including every finding's wording, is unchanged.
New shared names: `kitlib.config.read_toml_text`
(TOML text, or None; `agent_common.read_toml_text` is now this function),
`kitlib.spine.open_items_at` (the real open items at one status, as
`(id, row)` pairs in row order, a duplicated id once per row),
`kitlib.spine.clip_line` (one line clipped to a width),
`kitlib.registry.plan_table_rows` (the rows of a plan's `Plan-WI` table, which
`plan_coverage.parse_plan` and `plan_artifacts.parse_plan_wis` both read), and
`spec_move.expected_rebase` (what a moved text's relative links become).
`trace_text.cite_advisories` takes an optional third argument, the finding's
sentence as a template (default `trace_text.CITE_MESSAGE`); `trace.py` passes
its IF sentence through it.
`trunk_step.rebase_links` lands a `docs/log.d/` fragment through
`spec_move.expected_rebase`, imported lazily, so `trunk_step.py` now needs
`spec_move.py` beside it. Removed: `trunk_step.rebased_link_target`,
`trunk_step.MD_LINK_TARGET_RE` and `trunk_step.URL_SCHEME_RE`.

**What to do.**

1. Overwrite the kit-owned scripts together (they import each other):
   `scripts/kitlib/config.py`, `scripts/kitlib/spine.py`,
   `scripts/kitlib/station.py`, `scripts/kitlib/registry.py`,
   `scripts/agent_policy.py`, `scripts/check_stubs.py`,
   `scripts/check_trajectory.py`, `scripts/frame_rules.py`, `scripts/hats.py`,
   `scripts/intake.py`, `scripts/plan_artifacts.py`,
   `scripts/plan_coverage.py`, `scripts/spec_move.py`, `scripts/trace.py`,
   `scripts/trace_text.py`, `scripts/trunk_step.py` and
   `scripts/consolidate.py`.
2. If a script of your own imported one of the removed `trunk_step` names, call
   `trunk_step.rebase_links(text)` for a fragment, or
   `spec_move.expected_rebase(text, old_dir, new_dir)` for any other move.
### The owner confirms or overrules a delegated decision; an overrule is acted on in its commit [since c0caea09]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**A FORCED MIGRATION.** Run `scripts/migrate_decisions.py` in the commit that
takes this re-sync. No reader of the old key is kept.

**What changed.** A delegated-decisions entry's `reviewed` key retires. The
owner's verdict is a new key, `owner`, with two values: `"confirmed"` or
`"overruled"`. An absent key means not yet seen, and the entry is listed under
"Decisions to review" in `open-items.html`, high-risk first, as before. Any
other `owner` value is a format finding and reads as not yet seen. So is a
`reviewed` key wherever it remains: an entry still carrying it reads as not
yet seen, whatever its `owner` says.

An overruled entry must state the direction instead in its `review` note; a
blank note is a format finding. Overruled entries leave the review queue for
their own heading in the same section, each shown with the work items that
cite it.

The commit that sets an entry `"overruled"` must, in the same diff, file or
amend a queued or active work item whose spec cites the entry as
`docs/decisions/<run>.toml#D-NNN`, the record's path written exactly as it
is named (a run named from a branch such as `owner+cleanup` keeps its `+`;
a branch's `/` becomes `-` in the record's name, and nothing else is
rewritten). No record name carries `#`, so a citation splits only one way: a
branch whose name carries `#` has no record, and under a recording dial its
close is refused at the merge, as a close without its record is, until the
branch is renamed. A record of yours already named with `#` cannot be cited
until you rename it.
Otherwise it is refused, by the existing
`ruling-sync` pre-commit step and again by the merge slot on each lane commit
against its first parent. There is no new step or rung, so your hook's
`--run-steps` list does not change. Amending the queued row the decision was
scoped to is enough; nothing has to be minted. The check fails closed: a
commit whose tree carries a decisions record that does not parse as TOML is
refused at the same two points, naming the record and the parse error. The
check reads git's path lists NUL-delimited and without loss, so a record or
a work item whose path has a non-ASCII character is judged under
`core.quotePath` too, and one whose path is not UTF-8 is refused by name when
the check would read it (a path it never reads is left alone); the open-item
ruling sync gains the same fix for its citing rows.

The template entry drops `reviewed = false`, and the note handed to a
delegated session now says to leave `owner` unset.

**What to do.**

1. Re-sync `scripts/kitlib/decisions.py` (which now holds the overrule
   sync), `scripts/kitlib/git.py` (its two-tree path and blob reads),
   `scripts/acceptance_record.py`, `scripts/pending.py`,
   `scripts/gen_open_items.py`, `scripts/check.py` (docstring only) and
   `scripts/integrate.py` (its decisions-record rung), the new
   `scripts/migrate_decisions.py` with `scripts/kitlib/bootstrap_manifest.py`
   (which ships it), `decisions.template.toml`,
   `PROCESS_OPTIONS.md` and the `session-protocol` skill.
2. Run `python scripts/migrate_decisions.py` (add `--check` first if you want
   a dry run). It rewrites each `reviewed = true` to `owner = "confirmed"` in
   place, keeping the `review` note and any trailing comment, and drops each
   `reviewed = false` (a trailing comment stays on its own line). A
   value outside the old vocabulary (`true yes y 1 reviewed done` /
   `false no n 0 ""`) is left where it is and named: set that entry's `owner`
   yourself, then delete the line. It rewrites whole top-level assignments,
   never text inside a string, and re-parses the result: a record it cannot
   rewrite in place (the key inside an inline table, say) is left untouched
   and named, for you to edit by hand.
3. Regenerate `docs/open-items.html`.
4. From now on, overrule an entry in the same commit that files or amends the
   work item citing it.

### The coordinator's adjudication entry point, and a retained launch refused without its sign-in [since 681e3280]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new `scripts/coordinator_adjudicate.py` runs a
coordinator's adjudication from an interactive session through the session
service's keep operation and the same `out/adjudicator/` record as the loop's
adjudications: `adjudicate --brief-file <brief> --brief <class> --wi <WI>
--verdict <path> [--route <id>]` (the route defaults to
`ANTHROPIC-OPUS-STRONG` and must be on `docs/agents-enabled`), writing the
call's session log and printing the verdict. It runs only from a lane: its
root must be a linked worktree on a branch holding a claim under
`docs/work/active/<branch>/` (a primary-checkout run would commit its session
log onto trunk), and the verdict path must not exist: the entry point
creates its missing parent directories (a work item's first verdict names a
review directory not yet made), then creates it empty and exclusively before
launch, so two calls naming one
path cannot share a verdict; a call that exits non-zero or times out, or
leaves its reservation empty, fails whatever the verdict file holds. Both
routes compose the adjudication request through one step,
`session_service.AdjudicationRequest`
with `adjudication_keep`, which now derives the governing template identity
itself over every class the dial's `retain_for` names (each by its
operator override text when one is loaded, else its shipped template;
`adjudicate_brief.governing_templates`). Switching between retained brief
classes therefore no longer drains a retained session; editing any retained
class's template, or an override, still does. A session minted under the
old per-class identity reads its governing inputs as changed once, and
drains to its next clear point. A sign-in probe,
`session_service.signin_status` (and `coordinator_adjudicate.py signin
--family <F>`), reads a family's dedicated CLI home as `signed-in`, `missing`
or `unknown` without creating it and without a model call (`claude auth
status` under `CLAUDE_CONFIG_DIR`, `codex login status` under `CODEX_HOME`).
On either route, a retained launch whose dedicated home does not read
`signed-in` is refused before launch, naming dev-setup: the loop stops
needing a human, and the entry point exits 7. Nothing signs in
automatically and nothing falls back to a fresh session.

Both are visible only once retention is enabled (`[adjudicator]
context_reset_pct` above 0). At the shipped 0, no call is probed and every
adjudication is a fresh session exactly as before. The entry point is
temporary: the `ask` entry point replaces it.

**What to do.** Re-sync `scripts/session_service.py`, `scripts/session_keep.py`,
`scripts/adjudicate_brief.py`, `scripts/agent_loop.py`,
`scripts/kitlib/bootstrap_manifest.py` and the new
`scripts/coordinator_adjudicate.py`. If your dial is on, sign each family you
retain into its dedicated home first (the earlier retention entry gives the
commands) and check it with `python scripts/coordinator_adjudicate.py signin
--family ANTHROPIC` (and `--family OPENAI`): a family that reads `missing` or
`unknown` now has its retained adjudications refused, where before they ran
in an empty home and failed.

### A lane carries its module-size re-stamp: the docs now say so [since d69e04f3]

*(Anchored at the preceding commit, per this section's convention.)*

**Kit-owned file — overwrite it and move on:** `PROCESS_OPTIONS.md` (it
regenerates your `docs/process-options.md`). **What changes for you:** prose
only, and it corrects a false statement. The shared-surface rules said stamps
and ratchets are "never hand-carried on work branches". The module-size
ratchet (generated kind `linecounts`) never worked that way: no command
re-derives it, so the lane that changes a stamped module re-stamps it, with the
reason, in that commit, and a refresh conflict there is never settled by taking
trunk's side. Every other declared generated artifact stays trunk-only. If a
reviewer or a local rule of yours refused a lane's ratchet re-stamp on the old
wording, drop that rule; nothing in the integrator changed.

### A closing coordinator hands its lease back [since dc1d2851]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/coordinator_guard.py` gains `handback --handoff
<path> [--session S]`: the current lease holder, at its close-out, frees the
lease (a latched drain ends with it) and records a `handback` event naming
its handoff, so the next coordinator session's `take` succeeds without the
owner's `release`. Only the holder may run it; another caller is refused and
told the owner releases. A handoff with no session prompt, or a pending
relaunch request, is refused. The session-protocol skill's coordinator
close-out now ends with the hand-back after writing the handoff, whenever it
requests no relaunch. At `context_guard_pct = 0` the command reads and writes
nothing.

**What to do.** Re-sync `scripts/coordinator_guard.py` and the
session-protocol skill (and its per-agent copies). With the dial at the
shipped `0`, nothing else changes.

### A route's first retained mint takes the lease [since 8c941ab2]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/session_keep.py` took a route's lease only when the
route already had a record, so two first adjudications starting together on
one route both minted, and the second's bookkeeping replaced the first's
record. A covered call on a route with no record now writes a lease-only
record (`family`, `route_id` and `lease`, with no session yet) under the store
lock before it launches. A second call meeting that lease waits and then runs
unretained, as it does for a held session. The first call's bookkeeping
completes the record. A launch that raises removes the lease-only record. A
crashed first call's lease expires and is retired like any unreleased lease.
A mint's bookkeeping lands only while the record still carries its own lease.
A mint that finishes after another call took its expired lease over now lands
on nothing ("store moved on"), whether that call is still running or has
finished, instead of replacing that call's record.

Nothing changes at the shipped `[adjudicator] context_reset_pct = 0`: no
record is written.

**What to do.** Re-sync `scripts/session_keep.py`. A tool of your own that
reads `out/adjudicator/*.json` must accept a record with no `session_id` or
`state` (a first call in flight). The store needs no migration.

### A lane's own Done-when change is blessed in the lane, and one combined sitting per checkpoint [since 0ce475f7]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A lane may still edit its own Done-when (that commit is
never refused, and nothing gates the test suite), but while the lane's
Done-when differs from the claimed one (ticks and trailing evidence aside) and
no verdict or owner ruling binds that exact text, the lane is HELD at three
points that consume it: the loop's next build dispatch, asked once routing
has selected a build or rework session (the worker exits 7, `HELD`), the merge slot (a new rung after the close records), and a hand
close (a new pre-commit step, `done-when-blessed`, running `python
scripts/integrate.py done-when-hold` on a commit that moves a spec out of
`docs/work/active/<branch>/` into a closed folder under `docs/archive/work/`
or `docs/work/`). One predicate,
`scripts/kitlib/done_when.py` (`blessing_owed`, `lane_hold`), answers all
three. A blessing is either a verdict line `DONE-WHEN: CLARITY|BLESSED|SUCCESSOR
changes=N digest=<d>` under `docs/reviews/`, or a `docs/decisions/*.toml`
entry the owner has set `confirmed` or `overruled` that carries `done_when =
"<d>"`; the digest binds the exact text, so a text changed afterwards is held
again (the hold message prints the digest to cite). Two new adjudication
brief classes ship with their templates: `done-when` (the amendment question
applied to the Done-when lines, shown beside the spec's own `## Context`; a
spec without one refuses) and `combined` (one sitting composing the pending
amendment, first-approval and done-when judgements of one lane checkpoint, its
`Adjudicates` cell holding `<kind>:<id>` tokens, its verdict one `## <kind>`
section per kind plus `SITTING: JUDGED kinds=...`, judged against exactly the
kinds the sitting requested). The merge's act scopes read a combined row's
tokens per kind, so each section's approval or re-attestation act is scoped as
a single-kind row's would be; a registry copy the act's re-attestation writes is
no longer refused as WIDENED beside approval flips in another registry
(on any supported carrier: a legacy CSV registry's or a markdown needs
file's copy is authorized as that file; every approval-act tier is read through
`spine_carrier`'s tier readers, so a `stakeholder-needs.csv`, never a supported
needs carrier, is no longer read as one). Snapshot copies are authorized by
registry identity, so an act across a carrier conversion (the obsolete carrier's
copy deleted beside the new one written) merges, while a registry the act did
not move is still refused on any of its carrier paths. The lane's current spec
is read like its claim: an unreadable revision, or a claimed row with no copy of
its spec left in the lane, holds the lane naming why. A Done-when line blesses only
from a valid verdict: a combined sitting with any invalid or unrequested section
blesses nothing. A verdict is parsed one physical line at a time (exactly one complete
machine line per kind; a bare keyword, or a label carried onto the next line,
makes it invalid)
against the requested kinds the coordinator's entry point binds beside it at
reservation, in `<verdict>.requested`; a combined verdict with no such binding
blesses nothing. The binding also RECORDS the call's outcome
(`pending`, then `accepted` or `failed`), written only by the route that ran the
call (the coordinator's entry point, and the loop after validating its
session's verdict); every reader - the Done-when holds, the merge-time mint and
the merge's held-rung re-attestation rung - uses only an accepted, bound, valid
verdict. An in-flight act naming a pre-upgrade verdict with no binding is
refused at merge: re-sit that adjudication through the loop or the entry
point. Both routes record a verdict accepted only when the call itself
succeeded (exit 0, no timeout, no error result the CLI reported:
`session_service.call_succeeded`) and the verdict validates; a failed call is
recorded failed without its verdict being read, and every act a merge
adds that names a verdict - held or released, a first approval in the same act
included - must name an accepted one. An act's authority is the judgement of its own rows,
named or not: every row an adjudication lane's act flips must be ruled APPROVE,
and every row it re-attests ruled MEANING or CLARITY, by an accepted verdict
among the bindings that lane committed (a named `--verdict` must itself judge
the rows it re-attests), so an adjudication lane with no binding (an
in-flight lane from before the upgrade) is refused at merge and re-sat. A claim
copy that cannot be read (as opposed to a row with no claim under the lane's
`active/<branch>/`, which stays released) holds the lane at each point, naming
why, and refuses the merge-time mint. At merge,
intake mints the goalposts row only for an uncovered close, and it now
declares the `done-when` brief; a covering `SUCCESSOR` verdict's own `##
Dispositions` drafts (in a combined verdict, its `## done-when` section's) are
minted instead, and an ambiguous one refuses the mint.

The Done-when holds stay inert until a lane edits its Done-when: an unchanged
or only-ticked Done-when holds nothing. The verdict acceptance rules below are
NOT inert: from the upgrade, every approval act an adjudication lane adds must
be tied to an accepted verdict of its kind that the lane's route recorded, so an
adjudication lane in flight across the upgrade (its verdicts carry no binding)
is refused at merge, whatever its Done-when, and must be re-sat through the
loop or the entry point.

**What to do.** Re-sync EVERY shipped file this change touched (complete
against the kit diff of this entry's range): the scripts
`scripts/acceptance_record.py`, `scripts/adjudicate_brief.py`,
`scripts/agent_loop.py`, `scripts/check.py`, `scripts/coordinator_adjudicate.py`,
`scripts/intake.py`, `scripts/integrate.py`, `scripts/prompts.py`,
`scripts/session_service.py` (its `call_succeeded` is what the coordinator's
entry point and the loop now call; an un-synced copy fails with
AttributeError) and `scripts/spine_carrier.py`; the `scripts/kitlib/` modules
`bootstrap_manifest.py`, `done_when.py`, `verdict.py` and the new `sitting.py`
(the package is copied whole); the prompt templates' `prompts/README.md`
and the two new templates `prompts/adjudicate-done-when.template.md` and
`prompts/adjudicate-combined.template.md`; and `docs/process.md`
(regenerate it from the kit's `PROCESS.md`, which gains one sentence). If your dial retains
adjudications and you want these classes retained too, add `"done-when"` and
`"combined"` to `[adjudicator] retain_for` (the shipped default is unchanged).
A lane that edits its Done-when now needs that edit blessed before its next
build or its close: sit the `done-when` brief (or `combined`), or record the
owner's ruling with the printed digest.

### §4's gate-authority sentence describes the dial as a rung [since 14ad9077]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**Kit-owned file — regenerate and move on:** `docs/process.md`, from the kit's
`PROCESS.md`. **What changes for you:** prose only, and it corrects a false
statement. §4's opening still described `human_approval_through` as an ordinal
`0`–`4` counting held tiers from the top, a shape retired when the dial became
a `DevStg-*` rung (the later paragraph "The approval dial is a rung" already
said so). The sentence now states the rung form and the shipped default,
`DevStg-Release`. Nothing reads the sentence, and no setting changes.

### The approval act may be taken in the authoring lane, by an independent adjudicator [since 1412d967]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**Kit-owned files — overwrite:** `scripts/acceptance_record.py`,
`scripts/integrate.py`, `scripts/handback.py`, `scripts/kitlib/sitting.py`,
`scripts/kitlib/registry.py`, `scripts/adjudicate_brief.py`, `scripts/intake.py`, `scripts/consolidate.py`,
`docs/process.md` §4's
"Fixed points" sentence, `docs/process-options.md` "Who performs the approval
act" (its division-of-labour table and the independence bound), the
`spine-authoring` and `gate-advance` skills (re-sync their materialized copies),
`prompts/worker.template.md`'s approval-act paragraph, the
`adjudicate-first-approval` and `adjudicate-amendment` prompt templates, and the
regenerated `prompts/CATALOG.md`.

**What changes for you.** The merge slot's approval-act rung used to admit a
lane's acts only when every claimed spec was of the `adjudication` kind, and
refused any `Status` flip, born-approved row or snapshot write from any other
lane. It now admits a lane's acts when EVERY act — each row it flips, mints
approved or re-attests — is backed by an accepted verdict among the branch's
bindings (`docs/reviews/**/*.requested` recording `outcome = accepted`) that
judged that act's own rows. An act without one is refused, naming the act and
the reason; a snapshot write with no act behind it is still refused outright.
The verdict's independence is established by its route, which alone writes
`accepted` after running the adjudication as its own session; a hand-written
binding clears the rung, and the docs say so (binding a verdict to its judging
session is a later kit change). Any claimed row that records a scope — an
`adjudication`-kind row, or one scoping a first approval or an amendment —
still bounds the lane's acts by that scope, whatever else the lane claims. A
claimed spec whose frontmatter cannot be read is refused by name, at the merge
slot and at the partial close, instead of being read as "nothing claimed".

**What is newly refused.** Merged lanes are never re-judged: the rung reads
only a branch's own delta, at its own merge. A claimed row's brief and scope
are now read as the adjudication route reads them (the brief stripped and
lower-cased; the scope from a TOML list of strings, one token each,
stripped, through the one parser the route's row loader uses), and the scope,
the backing and the copy checks judge one acted set: every row the delta
flips or mints approved, and every row the act-ledger entries the branch added
name `approved` or `reattested`. Among lanes still pending:

- **Ordinary lanes** (no claimed row records a scope) meet every refusal they
  met before, except that a backed act is now admitted. The full list:
  unreadable claimed frontmatter; an unreadable merge base; an unreadable
  snapshot delta; a snapshot write with no flip, born-approved row,
  ledger-recorded approval or re-attestation behind it; an act ledger that does not parse at the merge base
  or the head; a re-attestation on a rung the dial holds without the CLARITY
  verdict its act names; a ledger entry naming a verdict that is not accepted
  or does not judge the rows it re-attests; an act no accepted verdict among the
  branch's bindings judged; a copy of a registry no act moved (WIDENED); a flip
  whose registry has no copy (WITHOUT ITS ANCHOR). The last two no longer name
  an `Adjudicates` row on such a lane.
- **Adjudication lanes**, and any lane a claimed row bounds:
  - a delta that flips a row into `Approved`/`Founded`, or mints one already
    approved, inside its `Adjudicates` scope and with its anchoring snapshot,
    when no act-ledger entry the branch added names that row under `approved`
    AND no route-accepted verdict among the branch's bindings rules it APPROVE
    — a snapshot copied by hand, a flip committed without `intake.py snapshot`,
    or a ledger that does not parse at the merge base or the head. A real
    `intake.py snapshot` act lists every row it flipped, and those were already
    required to be covered. Re-sit such a lane through the loop or the
    coordinator's entry point, which records the binding;
  - a registry copy with no act behind it on a lane whose claimed rows record
    no first-approval scope (an amendment-only lane copying a registry it
    re-attested nothing in): WIDENED, where it used to merge unjudged;
  - a claimed combined row whose scope holds a token that is not
    `<kind>:<id>` with a composable kind, refused by name whether or not the
    lane acts, as the route refuses to compose it;
  - an approval the act ledger records for a row outside the first-approval
    scope with no live flip behind it (a row live-approved at the merge base
    whose recorded copy still read below approval): OUTSIDE scope, where it
    used to merge because only live flips were judged.
- **Any lane whose claimed spec has unreadable frontmatter:** refused at the
  approval rung, acts or none, and its partial close is refused rather than
  closing a row whose kind nobody can read. Repair the claimed spec on trunk.
  A scope cell (`adjudicates`) in any shape but a TOML list of strings, one
  non-empty token each with no `;` — a bare string, a table, a non-string
  element — is now unreadable frontmatter: refused by name at the claim, the
  approval rung and the close, and reported and skipped by the registry loader
  like any malformed spec. The kit's writers only ever write the list; grep
  your `docs/work/` for `adjudicates = ` not followed by `[` before you sync.
- **Message order only:** an adjudication flip that is both outside its scope
  and unbacked now reports the missing verdict first, where it reported OUTSIDE
  scope.

**Newly admitted:** a lane that claims an ordinary row beside an adjudication
row, for acts that are backed and inside the adjudication row's scope (the old
rung refused all its acts); a lane with no act whose claimed row declares an
empty first-approval scope (the old rung refused it EMPTY); acts under a
brief spelled with other case or spacing (the old rung read it as no scope);
and a backed approval the act ledger records with no live flip (taking a
live-approved row's anchoring copy), which the old rung refused as a copy with
no act. No setting changes.

### The retained Claude home authenticates with a long-lived token [since fa8517a7]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** With `[adjudicator] context_reset_pct` above 0, a retained
Claude adjudication (on the loop's route, the coordinator's, or a keep-warm
ping) no longer relies on an interactive sign-in of its dedicated home, whose
OAuth refresh failed headless. It reads the long-lived token `claude
setup-token` mints, at each launch, from the file the new
`AGENT_CLAUDE_TOKEN_FILE` environment variable names, and passes it to the CLI
as `CLAUDE_CODE_OAUTH_TOKEN`. Nothing about the path is tracked, and the token
is never written to a log, record or commit. The sign-in probe reads the Claude
home as `signed-in` only when that file is present, readable and not empty;
it no longer runs `claude auth status`. An unset variable, or a missing,
unreadable or empty file, refuses the launch before any lease or home exists,
naming dev-setup; nothing falls back to OAuth. A call the CLI fails with
`authentication_failed` is recorded failed but no longer retires the retained
session: only its lease is released, under the store lock. Store-lock
contention is not handled by this change (WI-858). Every other failure still
retires it. The token is the launch's one environment credential: an ambient
`ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN` or `CLAUDE_CODE_USE_BEDROCK`,
`_VERTEX` or `_FOUNDRY` is left out of a retained Claude launch, and a route
that declares one, or a `--bare` template, is refused before launch. The
token's exact value is redacted from the call's live lines and captured
stream before any log, record or result sees it (verbatim occurrences; a
re-encoded one only the launched process itself could write). Every retained
launch, keep-warm pings included, is prepared by one step from the registry
row its caller selected, and that one row is what is probed for its version,
launched and accounted (family, template, model and declared variables
together); the version probe runs the one executable the launch runs,
resolved once on that row's own `PATH`, and never receives the token (a
runner not found on that `PATH` is refused before launch, naming it);
keep-warm never warms a session of another family than its row; on Windows a competing name is
matched in any letter case, and a declared one is refused whatever its
value. Settings-file credentials (`apiKeyHelper`, a settings `env` block, a
managed gateway) are not covered.
dev-setup reports the token and offers the one-time `claude setup-token`
step. Nothing changes at the shipped `context_reset_pct = 0`.

**What to do.** Re-sync `scripts/session_service.py`, `scripts/session_keep.py`,
`scripts/session_adapters.py` and `scripts/coordinator_adjudicate.py`. Merge
the token report and the consented `claude setup-token` offer from
`scripts/dev-setup.template.{sh,ps1}` into your own `scripts/dev-setup.*`.
If your adjudicator retention is on, run `claude setup-token` once, keep the
token in a file outside the repository, and set `AGENT_CLAUDE_TOKEN_FILE` to
that file's path in the environment the loop and the coordinator run in;
until then a retained Claude adjudication is refused (exit 7, NEEDS-HUMAN).
A retained route whose `env` sets one of those competing variables, or whose
template carries `--bare`, is now refused: remove it from the route row. So
is a retained route whose runner is not on its launch `PATH` (the route's
declared `PATH`, else the ambient one): install it there or declare a `PATH`
that holds it. A
caller of your own that builds `session_service.AdjudicationRequest` now
passes the selected registry row as `route=` in place of `family`,
`route_id`, `template` and `env`, and one that calls
`session_service.cli_version` passes the prepared launch
(`prepare_launch`) in place of a template and an environment.
The store needs no migration.

### A review's scope excludes defects that need a compromised host [since e926ab04]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**Kit-owned files — overwrite:** `docs/process.md`, from the kit's
`PROCESS.md` (§6 gains the "Review threat model" paragraph),
`prompts/reviewer.template.md` (one sentence pointing the reviewer at that
paragraph), and the regenerated `prompts/CATALOG.md`. **What changes for
you:** prose only. A review now has a stated scope bound: a finding whose
reproduction needs the host itself compromised or contrived is dismissed in
one recorded line and never answered with code. Whoever rules the finding
records that line in the response to the review verdict, and in the
delegated-decisions record too when the run keeps one. If you override the reviewer
brief with your own file, add the same pointer to it. No setting changes.

### A consolidation close keeps every edge and every redirected link [since c5e82208]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/handback.py`'s mechanical consolidation close
computed each planned write from the target's text on disk before any write,
so a `queue-with-edge` verdict naming several edges on one waiter wrote only
the last blocker into its `needs`. The plan now holds one entry per file,
composing every rewrite owed to it, and still writes nothing when any target
refuses. The writes are re-composed over each file as it stands when written,
so a link that an earlier return-to-draft move redirected inside a later
target (a second returned row, or the adjudication spec itself) is no longer
put back to its stale path.

**What to do.** Re-sync `scripts/handback.py`. A queued row of yours that a
past consolidation close edged more than once may be missing all but one of
its blockers: compare its `needs` with the verdict's `edges` and add any that
are missing. Nothing needs migrating.

### The adjudicator rules a contested or repeated review finding [since 7d7dd6f1]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new brief class, `dispute`, joins the adjudication briefs:
`prompts/adjudicate-dispute.template.md`, composed by
`scripts/adjudicate_brief.py` over a findings file and accepted by
`scripts/coordinator_adjudicate.py adjudicate --brief dispute`. The findings
file's shape and the verdict grammar live in the new
`scripts/kitlib/dispute.py`: each finding as the reviewer wrote it, the
builder's or coordinator's position on it, and the lane range it concerns; the
verdict rules each finding `FIX`, `DISMISS` with a reason class
(`out-of-scope`, `refuted` or `not-worth-cost`) and a reason, or `ESCALATE` to
the owner, one `RULING:` line per finding. A missing, duplicated or malformed
ruling refuses the verdict. The brief links the review scope bound (process.md
§6 "Review threat model") rather than restating it. The session-protocol skill
states when the coordinator sends a finding there: when the builder or the
coordinator contests it, or a finding class reaches its third review round.

**What to do.** Re-sync `prompts/adjudicate-dispute.template.md`,
`prompts/README.md`, `prompts/CATALOG.md`, `scripts/kitlib/dispute.py`,
`scripts/kitlib/bootstrap_manifest.py`, `scripts/adjudicate_brief.py`,
`scripts/coordinator_adjudicate.py` and `scripts/prompts.py`. Nothing needs
migrating. If your `[adjudicator]` retention is on and you want dispute
sittings to resume the retained session, add `"dispute"` to `retain_for` in
`docs/process.toml`; the retained session drains once when that list changes,
because its governing inputs include every retained class's template.

### An attended launcher renders its review and critique briefs from the kit templates [since 15d3673b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new `scripts/review_brief.py` renders, and never launches.
`review` fills `prompts/reviewer.template.md` through `prompts.py`'s strict
fill with one round's facts: the work item and its spec, the range, NARROW
(the commits since the last reviewed one, naming the round file whose findings
it answers) or FULL-LANE (claim base to tip), the tests the reviewer runs in
its scratch area, and an optional repository review rubric. `critique` fills
`prompts/critique.template.md` over a work item's spec with a rubric you name.
`file` validates a reviewer's verdict (first line `Reviewed: <sha>`, exactly
one line whose keyword in any case is `VERDICT`, in exactly the form
`VERDICT: <APPROVE|CHANGES-REQUESTED> findings=<digits>` with a count that
matches its finding lines, a CHANGES-REQUESTED that names a finding) and
writes it as the lane's next round file
`docs/reviews/<lane>/NNN-REVIEW-X-<sha7>[-narrow].md`, which
`gen_verdict_rollup.py` reads. An unfilled slot, a malformed verdict, or a lane
the round reader cannot read as a review scope or that names the rollup's own
directory in any letter case (`Rollup` is that directory on a case-folding
filesystem) is refused and nothing is written. The rollup directory's one
declaration moves into `scripts/kitlib/verdict.py` (`ROLLUP_DIR`).

`prompts/reviewer.template.md` gains two slots and two clauses:
- `{round_facts}`, at its end;
- `{head}`, the end of the reading scope `git diff {trunk}...{head}`;
- the reviewer may be launched by an attended launcher;
- where the round facts say the launcher records the verdict, the reviewer
  writes it and commits nothing.

`scripts/agent_brief.py` fills `{round_facts}` empty and `{head}` with `HEAD`,
so the loop's brief reads the same range and ends where it did. An attended
render fills `{head}` with the reviewed commit, the same value its verdict is
bound to. `prompts/CATALOG.md` is regenerated.

**Kit-owned files — overwrite:** `scripts/review_brief.py` (new),
`scripts/agent_brief.py`, `scripts/bootstrap.py`,
`scripts/kitlib/bootstrap_manifest.py`, `scripts/kitlib/verdict.py`,
`scripts/gen_verdict_rollup.py`, `prompts/reviewer.template.md`,
`prompts/README.md` and the regenerated `prompts/CATALOG.md`.

**What to do.** If you override the reviewer brief with your own file through
`--prompt-map`, nothing changes for the loop: a file without `{round_facts}`
or `{head}` renders as before. `review_brief.py` renders the shipped template only. No
setting changes, and nothing needs migrating.

### The merge gate reads a review round's VERDICT line as strictly as filing does [since f9c7a91b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A review round's `VERDICT:` line now has one reader,
`review_line` in `scripts/kitlib/sitting.py`. Both the attended filing boundary
(`scripts/review_brief.py file`) and the merge gate's round reader
(`scripts/score_reviews.py`'s `parse_verdict`, which the gate, the loop's
routing and `gen_verdict_rollup.py` all call) go through it. A round is
unreadable, and the gate reads it as no verdict (fail closed, never APPROVE),
when:
- it carries no line whose keyword, compared in any case, is `VERDICT`, or
  more than one;
- the label is not `APPROVE` or `CHANGES-REQUESTED`;
- `findings=` is missing, repeated, or not a whole number;
- anything else is on the line, so it is not exactly
  `VERDICT: <APPROVE|CHANGES-REQUESTED> findings=<digits>`.

Before, the gate matched a line prefix in any case and let the last line win,
so `VERDICT: APPROVED findings=0` and a CHANGES-REQUESTED line followed by an
APPROVE line both read as APPROVE.

The shared per-line reader of the adjudication verdicts (`VERDICT:`,
`OUTCOME:`, `DONE-WHEN:` and `SITTING:` machine lines) now also refuses a
declared field named twice on one line, such as `successors=7 successors=0`,
rather than keeping the last copy.

**Kit-owned files — overwrite:** `scripts/kitlib/sitting.py`,
`scripts/score_reviews.py` and `scripts/review_brief.py`.

**What to do.** Nothing needs migrating for lanes still open, as long as their
reviewers wrote the reviewer brief's one machine line. Two kinds of committed
round file read as unparseable from now on:
- a round in the `process.md` review block format, whose `Verdict: APPROVE`
  header line stands beside the `VERDICT:` machine line;
- a round whose machine line carries trailing words.

The gate reads only an open lane's rounds, so a closed lane's history is
unaffected. Its regenerated verdict rollup does show such a round as
`(unparseable)`. Do not rewrite a committed review record to restore the old
reading. Make sure a reviewer you brief by hand writes exactly the one machine
line. `PROCESS.md`'s review block now carries that machine line in place of the
`Verdict:` header, so a reviewer following it writes one verdict line; if your
own docs or prompts copied the old header, change them the same way.

### A review's findings are clauses the rework plan must cover before the fix [since 0b550da9]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/plan_coverage.py --findings` now also reads a review
verdict: its finding lines (`- [SEVERITY] <anchor> -> ...`) become the clauses
F1..Fn in the order written, through one step, `finding_clauses`, that the
attended rework round uses (the loop's replan is to call it once WI-805 wires
it; nothing in the loop calls it yet). A findings file declaring
`F1: <text>` lines reads as before; one mixing both shapes is malformed (exit
2). An `F#` exclusion whose reason cites a dispute verdict
(`.../NNN-ADJUDICATE-<sha7>.md`, optionally `#<the sitting's finding id>`) must
cite an accepted dispute verdict ruling that finding `DISMISS`, and the ruled
finding must be that `F#` finding: every dispute findings file beside the
verdict whose ids are the ones its call requested must record the ruled
finding as the review wrote it (list marker, `[SEVERITY]` tag, whitespace and
typographic quotes, dashes and arrows aside). A `FIX` or `ESCALATE` ruling, an
unaccepted call, a ruling of another finding (by id, or by text: another
finding or another round's finding under the same id), no findings file beside
the verdict, or a missing file is a finding (exit 1). Keep each dispute's
findings file in the lane's review directory beside its verdict. The session-protocol skill states the attended
round: the builder's plan covers or excludes every `F#`, and the fix is
dispatched only when `plan_coverage.py --item <spec> --findings <round file>
<plan>` exits 0.

**Kit-owned files — overwrite:** `scripts/plan_coverage.py` and
`skills/session-protocol/SKILL.md`.

**What to do.** Nothing needs migrating: an existing `F#` findings file and
every plan that passed before still pass, unless an `F#` exclusion's reason
names an `ADJUDICATE` verdict path that does not dismiss that
very finding.

### spine-authoring states the three ways a spine grows [since 61fc3665]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**Kit-owned files — overwrite:** `skills/spine-authoring/SKILL.md`, the new
`skills/spine-authoring/references/in-lane.md`, every per-agent copy of that
skill (`bootstrap.py --sync` refreshes them), and
`prompts/adjudicate-dispute.template.md` (its dispatcher note only, which is
stripped before the prompt is sent). **What changes for you:** prose only.
The skill gains "Three ways a spine grows": from the vision, tier by tier; in
a lane on released rungs, one closed change set authored whole and judged in
one sitting; in a lane touching a held rung, the set split at the
`human_approval_through` dial. In every mode a child is approved only after
its parent. `references/in-lane.md` carries the lane modes: name the anchor,
author the subtree in one pass, map each LLR's arms to the TC clauses that
verify them, keep only trace fields current while code changes, close the
edges before the sitting, and judge the set top-down. Its description gains
a lane clause, so an agent loads it for a lane's spine change too; §1 to §6
are unchanged. Re-sync `scripts/bootstrap.py` too: its delivery census
(`delivery_inventory`) now excludes every file of a `scope: this-repo`
skill, not only its `SKILL.md`, so a reference file beside such a skill is
no longer reported missing from MAPPING. No setting or registry changes;
nothing needs migrating.

### Blackout pauses lanes on both routes; a bare run checks the workstation first; dev-setup offers the coordinator's hooks [since d2d8b8f4]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**Kit-owned files — overwrite:** `scripts/agent_policy.py`,
`scripts/agent_common.py`, `scripts/agent_loop.py`, `scripts/plan_runner.py`,
`scripts/session_service.py`, `scripts/session_keep.py`,
`scripts/coordinator_guard.py`, `scripts/kitlib/shell_line.py` (new),
`scripts/kitlib/guard_hooks.py` (new),
`scripts/coordinator_adjudicate.py`,
`scripts/integrate.py`, `scripts/dispatch.py` and
`agent-hooks/claude.settings.json` (re-copy it as
`.claude/settings.json.example`). **Merge by hand** (you
may have filled them): `run.cmd`, `run.sh`, `run.command`,
`scripts/dev-setup.sh` and `scripts/dev-setup.ps1`, from their
`*.template.*` sources, and `.gitignore` (add `.claude/settings.local.json`,
from `gitignore.template`).

**What changes for you.** Three things.

1. **The blackout window** (`[policies] blackout`) changes behaviour only once
   you arm it (you ship `"12:00-12:00"`, disabled). Armed, one window function
   reads it: a window wrapping past midnight belongs to its start weekday
   (Friday's runs into Saturday; none starts on Sunday). Inside it no work
   item is claimed on any route, the live dispatcher's included (it waits the
   window out); the session service starts no new session except a wrap-up
   adjudication of a work item whose claim is active, and the loop waits a
   refused launch out. A Claude Code coordinator with the guard's hooks is
   denied new subagents and model-CLI launches, told to close down, and
   requests no relaunch, at any `context_guard_pct` (a context latch tripped
   inside the window is still recorded, but the session is told only the
   close-down, never to request a relaunch). The guard commands a session is
   told to run name the hook's own interpreter and the guard's own file, and
   run as typed in Bash and PowerShell (a path holding a space gets the two
   forms side by side). The hook reads a shell
   command line with that shell's quoting (Bash or PowerShell), so a quoted
   `;` is not a boundary while a substitution in a body the shell expands (an
   unquoted here-document, a `@"..."@` here-string) is read as a command; a
   line it cannot read (an unclosed quote) is
   refused inside the window, naming why. A PowerShell assignment, recognised
   by its operator whatever its target (`$r`, `$o.Prop`, `$a[0]`,
   `[string[]]$r`, `$script:x`, a comma list, a chain), and wherever that
   operator stands in a word (`$h['answer']=claude`), runs its right-hand
   command and is denied, as is PowerShell's dot invocation (`. claude -p x`,
   `$r = . claude -p x`), like `&` (a dot-sourced script, `. ./setup.ps1`, is
   not read into; wrappers that take a command as an argument, such as
   `Start-Process`, `iex`, `cmd /c` or `sh -c`, stay outside the coverage); a quoted or variable right-hand side
   (`$r = 'claude -p x'`) is a value and is allowed. A Bash grammar word is
   read past with its own options, so `time -p claude -p x`, `time -- claude`
   and `coproc claude` (or `coproc NAME { claude; }`, or a named coprocess
   whose `while`/`if` condition runs a model) are denied like `time claude`,
   while a coprocess merely named after a model CLI is allowed; a function
   definition runs nothing and is allowed. No keep-warm ping fires
   inside the window, and a retained adjudicator session last used before its
   end retires (reset reason `blackout`) at the first keep call after it; a
   keep-warm tick leaves a session another call's live lease holds to that
   call, whose own last use then decides.
2. **A bare `run`** (no arguments) now runs dev-setup's check first,
   `scripts/dev-setup.sh --for-run` / `dev-setup.ps1 -ForRun`: the report,
   then consent-first offers at an interactive terminal only; a runtime
   still missing ends the run with the step to take. A workstation without
   Git is reported as such (`[missing] git`, the pre-commit floor missing
   because it needs git) and no longer aborts the PowerShell check before
   its runtime result, so a bare `run.cmd` still reaches its menu and the
   standalone `-Check` exits 0 again. `run <name>` and
   `run --list` no longer pause on Windows. Every form of `run` now resolves
   one interpreter by running each candidate (`.venv`, then the same list
   dev-setup's own runtime search uses, now one variable there:
   `$PyCandidates` = `py`, `python`, `python3` in `dev-setup.ps1`,
   `PY_CANDIDATES` = `python3 python` in `dev-setup.sh`) and taking the first
   that is Python 3.11+, by its own path; the bare form hands it to the check
   (`--python <path>` / `-Python <path>`), which reports on that interpreter
   only, and the menu runs on it. An older Python first on PATH is no longer
   picked: with no 3.11+ found, a direct or list call exits 1 with the step
   (it names what was checked) instead of starting the menu on whatever
   exists, and a runtime installed during a bare run counts from the next
   run. If you merged the readiness operation into your own dev-setup, take
   the `--python` / `-Python` handling and the candidate variable with it,
   and if you widened your dev-setup's search, widen `run.cmd` / `run.sh`'s
   list to the same set.
3. **dev-setup offers to switch on the coordinator's hooks**: the inert
   `.claude/settings.json.example` now registers `scripts/coordinator_guard.py
   hook`, and only those entries are merged, with consent, into the
   machine-local `.claude/settings.local.json`, never the committed
   `.claude/settings.json`; only the guard's own commands (exactly the shape
   the opt-in writes: an interpreter, the guard's script, its `hook`
   subcommand) are replaced there, and every other command, group and matcher
   you have is kept, including your own commands that merely name the guard's
   file. Each installed
   command names the absolute path of
   the Python 3.11+ interpreter dev-setup resolved, so an older `python` first
   on PATH cannot run the hook into a crash (a crashed PreToolUse hook blocks
   nothing). That path is this machine's, which is why the file is git-ignored
   (the `.gitignore` line above). dev-setup also reports the retained
   adjudicator's sign-in (signed in, missing or unknown) only while
   `[adjudicator]` retention is on.

**Migrate (only if it applies):** if you copied the guard's hook groups from
the example into your committed `.claude/settings.json` yourself, remove them
there and switch them on through dev-setup's offer instead, once per machine;
a bare `python` in a committed hook command runs whatever interpreter each
machine puts first. No setting or registry changes otherwise.

### The adjudication briefs compose the tier questions from one home [since ed2533cb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The questions an adjudicator puts to a spine row, per tier,
have one home the kit ships: the new `prompts/spine-questions.md`. Its §1 to
§3 are the `spine-authoring` skill's former §1 to §3, moved whole, and its §0
is the chain-reading method the first-approval brief used to carry (read
upward, sideways and downward; the wording as a closed obligation). The skill
now points at the file and holds no copy. `scripts/adjudicate_brief.py`
composes the sections for the tiers of the rows each first-approval and
amendment brief judges into a new `{questions}` slot at render time, and each
combined section composing those briefs carries them too. The first-approval
brief's own short method is gone; the amendment brief keeps its
meaning-or-clarity method and uses the questions to judge whether a MEANING
row's new text is one to bless. An absent or unreadable home, a section with
no tiers line, or a judged tier no section serves refuses the brief: there is
no fallback text. The home is also a governing input of a retained
adjudicator session for those brief classes, so a retained session drains
once after the upgrade.

**What to do.** Re-sync `prompts/spine-questions.md` (new),
`prompts/adjudicate-first-approval.template.md`,
`prompts/adjudicate-amendment.template.md`, `prompts/README.md`,
`prompts/CATALOG.md`, `scripts/adjudicate_brief.py`,
`scripts/kitlib/bootstrap_manifest.py` and `skills/spine-authoring/SKILL.md`,
then refresh the per-agent skill copies (`bootstrap.py --sync`). If you wired
an operator override of `ADJUDICATE-FIRST-APPROVAL` or `ADJUDICATE-AMENDMENT`
through `--prompt-map`, add the `{questions}` slot to it: the strict fill
refuses an override that lacks it. If you edited the skill's §1 to §3, move
those edits into `prompts/spine-questions.md`, keeping each section's tiers
line. No registry or setting changes.

### The loop can render a narrow review round's brief [since 691ab6be]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/agent_brief.py` gains `narrow_reviewer_prompt`, the
loop's brief for a review round that answers an earlier round's findings. It
fills the reviewer template strictly through `prompts.fill` (the render
`review_brief.py review --scope narrow` uses), with the round's delta as the
reading scope and the narrow range sentence as its round facts. That sentence
now has one home, `agent_brief.narrow_scope_line`, which `review_brief.py`
states from too; its wording is unchanged. Nothing in the loop schedules a
narrow round yet, so no brief a run sends changes.

**What to do.** Re-sync `scripts/agent_brief.py` and `scripts/review_brief.py`.
If you wired an operator override of `REVIEW-A` or `REVIEW-B` through
`--prompt-map`, note that a narrow round fills it strictly: an override that
lacks any of the reviewer template's slots will refuse a narrow round once one
is scheduled. No registry or setting changes.

### The runtime store's primary checkout is looked up once per root [since 691ab6be]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/session_keep.py`'s `primary_out_dir`, which places
the retained-session store and the coordinator lease under the primary
checkout's `out/`, ran `git rev-parse --git-common-dir` on every store access,
about five times for one keep. It now runs it once per root and remembers the
answer for the life of the process. The store's location is unchanged, and a
lane's worktree still shares the primary checkout's store.

**Kit-owned files — overwrite:** `scripts/session_keep.py`.

**What to do.** Nothing needs migrating, and no setting or registry changes.
One process now answers each root as it first found it: if your own tooling
turns a plain directory into a repository (or moves a worktree) and then reads
the store from the same process, start a new process after the change.

### The git hooks and the run menu's lines run on the floor-resolved interpreter [since 8d75bc6c]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**Kit-owned files — overwrite:** `hooks/pre-commit`, `hooks/commit-msg` and
`hooks/pre-push` (re-copy each into `.githooks/`), `hooks/kit-python.sh`
(new: copy it to `.githooks/kit-python.sh`; the three hooks source it and
refuse without it), `scripts/kitlib/bootstrap_manifest.py` and
`scripts/run_menu.py`. **Merge by hand** (you may have filled them):
`scripts/dev-setup.sh`, from `dev-setup.template.sh` (a comment only), and
`docs/stack.ini`, from `stack.ini.template` (a comment in the `[run]` block
only).

**What changes for you.** Two things.

1. **Every git hook resolves one Python 3.11+ interpreter, or refuses.**
   `pre-commit`, `commit-msg` and `pre-push` all source one probe,
   `.githooks/kit-python.sh`, which runs `.venv/bin/python`,
   `.venv/Scripts/python.exe`, then the same list as dev-setup's own runtime
   search (`PY_CANDIDATES` = `python3 python`) and takes the first that is
   3.11+, by its own path; every step runs on it. An older Python first on
   PATH is no longer picked (the steps used to die on `import tomllib`).
   **Migration, flagged:** with no 3.11+ found, each hook now FAILS (the
   commit, or the push) and names dev-setup's install (`sh
   scripts/dev-setup.sh --baseline`, Windows `scripts\dev-setup.cmd
   -Baseline`) as the fix. They used to skip and pass (exit 0) when no Python
   ran at all, privacy off: the pre-commit process checks, the commit-msg
   message scan and the pre-push secrets floor. A machine without Python
   3.11+ can no longer commit or push through the hooks until it installs
   one. If your layout installs differently, export `KIT_DEV_SETUP_INSTALL`
   (the step text) from a wrapper hook, as `KIT_SCRIPTS_DIR` is. If you
   widened your dev-setup's search, widen the `for cand in` list in
   `kit-python.sh` to the same set. A wrapper hook that `exec`s the shipped
   hook from another directory needs `kit-python.sh` beside the shipped hook,
   since each hook sources it from its own directory.
2. **A `[run]` line's `python` is exactly the menu's own interpreter.**
   `run_menu.py` runs each declared line with a directory first on PATH whose
   `python` is the interpreter the `run.*` launcher resolved against the
   floor (your `.venv` when it has one), not an older one first on PATH. On
   Windows that directory is the interpreter's own; on POSIX it is a
   per-launch temporary directory holding `python` and `python3` shims that
   exec the interpreter by its exact path (a system `/usr/bin/python3` may
   sit beside a different `/usr/bin/python`). A Windows interpreter's
   directory holds no `python3`, so on Windows only a bare `python` is
   exact: a line meant to run there declares `python`. On Windows the
   command processor also looks in a line's working directory before PATH,
   so a `python.exe` in the repository root, or in a directory the line
   changes into, runs instead of the menu's interpreter; keep interpreters
   out of those directories. A line that relied on a different `python` or
   `python3` from PATH should name that interpreter's path instead.

**Migrate (applies if you relied on committed coordinator hooks):** the kit's
own repository no longer commits the coordinator guard's hook groups in its
`.claude/settings.json` (owner ruling 2026-10-10); they come only from the
machine-local opt-in. If you copied the guard's groups into your committed
`.claude/settings.json`, remove them there and run the opt-in once per
machine: dev-setup's offer, or `python scripts/coordinator_guard.py --root .
hooks --example .claude/settings.json.example --enable` run on a Python 3.11+
interpreter (the hooks are bound to the interpreter that runs it). A machine
that has not opted in runs no guard hooks. No registry or setting changes.

### A review's finding line names a declared severity [since caafdb0e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/score_reviews.py` declares the finding severities
once, as `SEVERITIES` (`BLOCKER`, `MAJOR`, `MINOR`), and its `parse_verdict`
counts a line as a finding only when its bracket names one of them, in any
case. Before, any bracketed word at a bullet's start counted, so a reviewer's
coverage bullet such as `- [run] lines: ...` read as a finding of severity
`RUN`. That made `review_brief.py file` refuse a `findings=3` review as
carrying 4, and made `plan_coverage.py --findings` number every later finding
one off. Any other bracketed word is now prose, in every reader that goes
through `parse_verdict`: the filing check, the coverage gate's F1..Fn, the
loop's routing and scoring, the merge gate and the verdict rollup. A critique's
`- [TC-HARDEN] ...` proposal was never a finding and still is not.

**Kit-owned files — overwrite:** `scripts/score_reviews.py`.

**What to do.** Nothing needs migrating, and no setting or registry changes.
If your own reviewer or critique prompts (an operator `--prompt-map` override)
state a finding grammar, it should name the same three severities: a line
bracketed with any other word is no longer counted. A committed round whose
`findings=N` was written to match a bracketed non-severity line now reads one
finding short; do not rewrite the record.

### The prompt catalogue lists the composed question home by digest [since 1916363a]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `prompts/CATALOG.md` gains a second table, "Composed
fragments": each shipped file a brief composes into a slot at render time,
with the digest of its normalized text and the slot it fills. Today that is
`prompts/spine-questions.md`, which fills `{questions}` in the first-approval
and amendment briefs. Its filename is now declared once, in
`scripts/prompts.py`'s `KIT_FRAGMENTS`, and `scripts/adjudicate_brief.py`
reads it from there. An edit to the home now stales the catalogue, so
`gen_prompt_catalog.py --check` (the `prompt-catalog` step) goes red until it
is regenerated. An absent, unreadable or empty home fails generation and the
check, naming the file; it is never listed as skipped. The template table and
`catalog_rows()` are unchanged.

**Kit-owned files — overwrite:** `scripts/prompts.py`,
`scripts/gen_prompt_catalog.py`, `scripts/adjudicate_brief.py`,
`prompts/CATALOG.md`, `prompts/README.md`.

**What to do.** If you edited `prompts/spine-questions.md`, run
`python scripts/gen_prompt_catalog.py` after the overwrite and commit the
catalogue. No registry or setting changes.

### A Windows session's deadline kill ends its tree through a job object, not taskkill [since 178aa4e8]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** On Windows, `scripts/agent_session.py` killed a timed-out
or interrupted session's process tree with `taskkill /F /T` and then killed
the direct child. On a Windows build from October 2026, `taskkill` waited
about 60 s and then failed with a timeout without killing anything, so every
deadline kill held the coordinator for a minute and left the session's
grandchildren running (a `.cmd` shim's `node`, still editing the worktree).
The session child is now created suspended, placed in a job object of its
own, and resumed, so every process it spawns starts inside that job. A
deadline kill terminates the job in one call that returns at once. It also
reaches a grandchild whose parent has already exited, which `taskkill /T`
never did. On POSIX the child still leads its own process group, and the kill
signals the group. On both platforms the kill now returns only once the tree
has ended: the direct child is reaped, and the group (POSIX) or job (Windows)
is polled until it is empty. On Windows the kill first closes the job to new
processes, then takes a handle on every process in it, then terminates it, and
waits until each of those processes has ended; a process the session tries to
start during the kill is refused. A coordinator interruption (Ctrl+C) that
lands while a session is still launching, or while its output threads start,
now ends the session's tree before the interruption propagates; before, a child
interrupted there was left running. If the tree has not ended within 10 s of the
kill, or the kill cannot end it or show that it ended, the kill raises
`agent_session.TreeNotEnded` naming what survived, and the coordinator
stops instead of continuing. The kill does not reach a POSIX descendant that
leaves the session's process group (`setsid`, `setpgid`), or a process that
another service starts on the session's behalf outside the job.

**Kit-owned files — overwrite:** `scripts/agent_session.py`.

**What to do.** Nothing needs migrating, and no setting or registry changes.
Check the items that apply to you:

- **Windows 8 or later.** A session is now nested in a job object, and the
  coordinator may already run inside one (a terminal, a CI agent, a test
  runner's CPU cap). Nested jobs need Windows 8 or later. Where a session
  cannot be contained, it ends as a session error before it runs; the
  session does not run uncontained.
- **No breakaway.** The job does not allow breakaway, so an agent CLI that
  starts a process with `CREATE_BREAKAWAY_FROM_JOB` now fails to start that
  process. If a CLI you configure fails this way, report it to the kit.
- **A descendant that locks down its own process (Windows).** The kill must
  be able to open every process in the session's job to wait on it. A
  descendant that denies that access, as a sandboxed browser process may,
  makes every deadline or interrupt kill raise after the job is terminated,
  naming its pid, and the coordinator stops. If a CLI you configure hits
  this, report it to the kit.
- **A container whose PID 1 does not reap (POSIX).** The kill waits until
  the session's process group is empty, and an unreaped zombie still
  belongs to the group. If init never reaps the session's killed
  grandchildren, every deadline kill raises after 10 s. Run the coordinator
  with an init that reaps, such as `docker run --init`.
- **Tooling that wraps sessions in `except Exception`.** `TreeNotEnded`
  derives from `BaseException`, like `KeyboardInterrupt`, so an
  `except OSError` or `except Exception` around a session no longer catches
  a failure to end its tree. Before, that failure was an `OSError`, and on
  the launch path it came back as an ordinary session-error result. Let it
  stop the run. A handler that must clean up should catch `BaseException`
  and re-raise.
- **Your own tooling.** If your tooling called the private
  `agent_session._kill_tree` on a process it started itself, start that
  process through `run_session` instead. `_kill_tree` now needs the job that
  `run_session` creates.

### The merge gate binds a fresh full-lane review from the claim base; the loop draws narrow rounds between [since 1f87388b]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A lane's merge is now judged on one kind of review round
only: a FULL-LANE round, from a session minted for it, over the lane's whole
range from its recorded claim base (the `claim: <ids> -> active/<branch>
(bookkeeping)` commit `integrate.py claim` writes) to the reviewed commit.
`scripts/agent_loop.py` records each review session's scope in its session
log as `# review-scope: full|narrow <base>..<sha>`, and `kitlib/verdict.py`
counts a round for the gate only when that header says `full`, the range
starts at the claim base, and `# session-gen:` is empty (a fresh session).
`integrate.py`'s verdict gate reads the claim base through
`agent_common.claim_base`, never a merge-base, so a trunk refresh no longer
moves it. Between full rounds the loop now draws NARROW rounds: after a
CHANGES-REQUESTED round, the next round reviews only the rework since the
reviewed commit and answers that round's findings
(`agent_brief.narrow_reviewer_prompt`); a narrow APPROVE schedules the fresh
full-lane round at once. A narrow verdict steers iteration and never clears
the gate, and it never raises the unchanged-rework page. Every reviewer is
still a fresh session.

A committed round file the filing check refuses (its first physical line is
not exactly `Reviewed: <full sha>` — a leading blank line or whitespace
around the opener is refused, a CRLF ending is not — or its one `VERDICT:`
line is missing, malformed or
miscounts its findings, or it requests changes naming none), or one that
cannot be read, is invalid evidence: no verdict of either kind. As a phase's
latest round it holds the merge (no older APPROVE stands in for it), and the
loop and the dispatcher read that phase as still owed. The filing check has
one home, `kitlib.verdict.filing_refusal`, which `review_brief.py file` uses
too. The loop's full-lane brief now asks for that `Reviewed:` opener.

**The legacy hand-authored rollup window is closed.** A
`docs/reviews/WI-<n>-REVIEW-A.md` no longer clears the gate at
`review_rounds = 1`, with or without a warning. A lane with no readable claim
commit (a manual or pre-claim lane) holds at the gate, named.

**Kit-owned files — overwrite:** `scripts/kitlib/verdict.py`,
`scripts/integrate.py`, `scripts/agent_loop.py`, `scripts/agent_brief.py`,
`scripts/agent_common.py`, `scripts/dispatch.py`, `scripts/review_brief.py`,
`scripts/score_reviews.py`.

**What to do.** This forces a migration on a repo whose review dial is on.
(1) A lane in flight whose rounds were drawn before this change has no
`# review-scope:` header in its session logs, so none of its rounds clears
the gate: draw one fresh full-lane round on it after the overwrite (a resumed
worker does this; the dispatcher resumes a finished lane that owes it). (2) If
you were landing lanes on a hand-compiled `WI-<n>-REVIEW-A.md`, that path is
gone: draw a logged round instead. (3) A lane cut by hand, without
`integrate.py claim`, cannot pass the gate; re-claim it through the claim
step. (4) An operator `--prompt-map` override for `REVIEW-A`/`REVIEW-B` must
now declare exactly the shipped reviewer template's slots (`{verdict}`,
`{trunk}`, `{head}`, `{process_doc}`, `{scripts}`, `{wis}`,
`{round_facts}`); one that does not fails the loop's preflight by name. No
registry or setting changes.

### Text then act moves to its own module, with the one lane-commit walk [since fe6c74a2]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The text-then-act rule moves, unchanged, out of
`scripts/acceptance_record.py` into a new `scripts/text_then_act.py`:
`TEXT_THEN_ACT_REMEDY`, `SQUASH_REBASE_HINT`, `text_then_act_lines`,
`commit_text_then_act_lines` and `staged_text_then_act_lines` now live there,
and `acceptance_record` no longer defines them. The new module also holds
`lane_commit_walk` and its rider tuple `LANE_COMMIT_RIDERS`, the one walk the
pre-commit hook's squash path and the merge slot's per-lane-commit rungs (the
ruling sync, then text then act) now share. Every refusal, its wording and
its order are unchanged. `acceptance_record._commit_parents` stays where it
was and is shared. `scripts/integrate.py` imports the new module, so a
scaffold without it cannot run the merge slot.

**Kit-owned files — overwrite:** `scripts/text_then_act.py` (new),
`scripts/acceptance_record.py`, `scripts/check.py`, `scripts/integrate.py`,
`scripts/baseline_snapshot.py`, `scripts/kitlib/bootstrap_manifest.py`,
`README.md`.

**What to do.** Copy the new file in with the overwrite. If your own code
imports any of the five moved names from `acceptance_record`, import them
from `text_then_act` instead. No registry or setting changes.

### A keep-warm ping whose session tree cannot be ended stops the run [since 54f74c27a]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A keep-warm ping (`scripts/session_service.py`,
`KeepWarmer`) runs its launch on a background thread and recorded any failure
as an ERROR call. A ping whose session tree could not be ended
(`agent_session.TreeNotEnded`) was therefore recorded and dropped, and the
dispatcher continued beside a writer that may still be live. The ping now
hands that exception, with the finished call, to the dispatcher's thread,
and the next keep-warm tick (or the run-end `finish`) raises it, so the run
stops. Over a clean trunk the call is recorded first; a failure to record it
rides as the exception's context and never replaces it. Over a dirty trunk
the session log is not written and the exception is raised anyway: the
dirty-trunk hold never defers the stop. Every other ping failure is still
recorded as ERROR and the run continues.

**Kit-owned files — overwrite:** `scripts/session_service.py`.

**What to do.** Overwrite the file. If your own code ticks a `KeepWarmer` or
calls its `finish` and catches broad exceptions around it, let
`TreeNotEnded` (a `BaseException`) propagate. No registry or setting changes.

### The loop's reviewer can resume within a lane, and the final reviewer is fresh or persisted [since b3ef42844]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new, opt-in `[reviewer]` table in `docs/process.toml`
holds two dials, read in one place (`kitlib.config.reviewer_dials`):
`context_reset_pct` (0, the shipped value, is off) and `final_reviewer`
(`"fresh"`, the shipped value, or `"persisted"`). A value of the wrong type,
out of range, or a final value present but neither `"fresh"` nor
`"persisted"` (even with a valid percent), reads as off and fresh,
and `"persisted"` reads as fresh while `context_reset_pct` is 0: a persisted
final reviewer needs retention on. With the dial on, the loop's narrow review rounds within one lane resume one
retained reviewer session through the same keep operation, store, lease and
dedicated CLI homes as adjudicator retention (`scripts/session_keep.py`). A
narrow round prefers that session's route. Drawing the lane's full-lane
(gating) round retires it. Each retained review session is keyed by a scope,
`<train>@<claim base>:<phase>:<iteration|final>`, kept verbatim in its record
and hashed into its file name with the route id. The store's one reader
admits a record only as one of the shapes its writers produce: lease-only,
retired before any session, or a full session record with every field its
consumers read present and of its type, and each optional field it carries
(occupancy, use stamps, compaction cursor and baselines) of the type its
writer produces. Nested values are typed too: a lease, on any shape that
carries one, needs a non-empty string holder and a numeric deadline, and
each judged item is a work-item id string. A record of another family, route
or scope, one of any other shape (a missing or mistyped field, an unknown
state) and one filed under another record's name all read as no record, to
every load and scan of the store, so the call mints fresh and nothing pins
or pings it. A retained reviewer's governing identity is the text of its own
reviewer template (the phase's `--prompt-map` override, else the shipped
reviewer template), resolved once per round for its brief and its identity
alike and never cached for the process, so editing either drains that
reviewer and the next round's brief carries the edit. A scoped record
is never pinged to keep warm. The empty scope keeps the adjudicator's file
name, so existing adjudicator records still load. In persisted mode the
gating round runs on one final reviewer per lane and phase, under its own
scope, which an iteration round never uses, and its draw prefers that
reviewer's live route (a cooling route falls back and mints). The session
log's `review-scope` record then names a new kind, `final <claim
base>..<tip>`, written by the coordinator for a full-lane round drawn under
the final reviewer's scope. The merge gate (`kitlib.verdict.gating_span`
through `review_logs`, so the integrator, the loop, the dispatcher and the
scorer alike) accepts a `final` round only in persisted mode with retention
on; a `full` round still clears it only from a fresh session, in either
mode, and a narrow round never does. Every session log gains two audit columns, `session-mode`
(`fresh` or `resumed`) and `keep-scope`. No gate or scheduler reads them.

**Kit-owned files — overwrite:** `scripts/session_keep.py`,
`scripts/session_service.py`, `scripts/agent_loop.py`,
`scripts/agent_brief.py`, `scripts/agent_common.py`,
`scripts/adjudicate_brief.py`, `scripts/kitlib/config.py`,
`scripts/kitlib/verdict.py`, `process.toml.template`.

**What to do.** Nothing is forced: with no `[reviewer]` table every review
round stays a fresh session and the gate is unchanged. To opt in, copy the
template's `[reviewer]` table into your `docs/process.toml`. Provision the
dedicated CLI homes as for `[adjudicator]` retention (a reviewer route on a
family whose home is not signed in stops the loop needing a human). Then set
`context_reset_pct`, and optionally `final_reviewer = "persisted"`. A
session log written before this change has no `session-mode` or
`keep-scope` column; nothing reads either.

### A disposition brief composes for a close whose commit range is empty [since 5c6e61350]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The disposition and dispute briefs
(`scripts/adjudicate_brief.py`) derive their commit facts from the range a
per-close report or findings file declares. A range that resolves but holds
no commits (`X..X`, a lane that stopped before its first commit) used to
refuse as if git could not resolve it, so every such close's disposition
was held for a human. It now composes, and its commit facts say the range
holds no commits. A range git cannot resolve still refuses, and the reason
now carries git's own failure text. A non-empty range is unchanged.

**Kit-owned files — overwrite:** `scripts/adjudicate_brief.py`.

**What to do.** Overwrite the file. A disposition or dispute row held
earlier with "does not resolve" or "cannot resolve ... to any commit" for
an empty range composes on its next claim. No registry or setting changes.

### Retained-session bookkeeping and lease releases survive store-lock contention [since 30d32823a]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The retained-session store (`scripts/session_keep.py`,
`out/adjudicator/`) gains one lockless carrier, the store marker: a JSON
file beside a record, `<record stem>.<hash of the publisher id>.mark`,
written whole without the lock. Every call's bookkeeping, every lease
release (an authentication failure, a blackout refusal), every abandoned
launch's retirement and every scope retirement publishes its marker first,
then applies it under the store lock if the lock is had within a second.
Under contention the marker stands: the next locked read (the clock first,
then the markers in publication order, then the expired-lease rule) applies
it and deletes it by name, and the lockless reads (keep-warm's due list, a
review round's pin) fold it in without deleting it. So a healthy session
whose bookkeeping met a held lock is resumed, not retired "lease expired
unreleased". A call's marker takes effect only while the record still
carries that call's lease, and taking effect drops it in the same write (a
scope retirement's, only on the live session and generation it names), so
a marker left behind by a failed delete is inert when read again, and a
call that overran its lease never touches the record its successor now
holds. Bookkeeping no longer raises `StoreBusy`; a deferred one
logs `reset-reason` `pending` with the call's own `session-gen`. A failed
publication raises `OSError`. The old `<record>.retire` tombstone is
replaced by the marker's `retire` kind and is no longer read.

**Kit-owned files — overwrite:** `scripts/session_keep.py`,
`scripts/session_service.py`, `skills/coordinator-cycle/` (a `scope:
this-repo` skill; only if you vendored it).

**What to do.** Overwrite the files. Nothing is forced: no registry,
setting or record format changes, and existing records load as before. A
leftover `out/adjudicator/*.retire` file from before the change is inert:
the lease it was written to release expires, and the expired-lease rule
retires that session then, as it would have; delete such files at will. If
your own code catches `StoreBusy` around a retained call's bookkeeping or
release, that catch is now dead. A telemetry reader of `reset-reason`
should read `pending` as not yet known.

### The hooks' interpreter probe parses on macOS /bin/sh [since d3d3cc9d]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `hooks/kit-python.sh`, which the pre-commit, commit-msg
and pre-push hooks source, did not parse under macOS's `/bin/sh` (bash 3.2).
An apostrophe inside a quoted `${KIT_DEV_SETUP_INSTALL:-…}` default read as
an opening quote, so on a stock Mac every hook refused with "unexpected EOF
while looking for matching `''". Linux (dash) and Git Bash were unaffected.
The default now sits in its own assignment, and the refusal text is
byte-identical.

**Kit-owned files — overwrite:** `hooks/kit-python.sh` (re-copy it to
`.githooks/kit-python.sh`).

**What to do.** Re-copy the file. If your hooks refused on a Mac since
adopting the probe, they run again. No registry, setting or record changes.

### A `single` row builds only after its in-lane plan passes [since 2025f8419]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `planmode = "single"` now means something. A claimed row
whose claim copy (its spec under `docs/work/active/<branch>/` at the lane's
claim base) declares it plans in its lane before it builds: a plan at
`docs/plans/<id>/plan.md` with one `Plan-WI` table and one
`DELTA: none|within|beyond` line, the coverage gate, one independent
critique filed beside it, at most one revision judged by a second critique,
and at the cap a dispute sitting. A new pre-commit step, `plan-gate`
(`scripts/plan_gate.py`, in the shipped hook's `--run-steps` floor),
refuses a commit in that row's lane that changes a path outside the plan's
record homes until a pass record
(`docs/plans/<id>/pass.toml`) binds the row's plan bytes and Done-when, and
checks a commit that writes a pass record against its parent. The merge
slot asks the same of every lane commit, and a `git merge --squash` landing
on trunk is judged by the lane commits it carries. Trunk commits, and a lane
with no `single` row, are never judged. `scripts/review_brief.py` gains
`plan` (the planner's brief, from the new `prompts/plan-single.template.md`),
`critique --plan` (the plan critique's brief) and `plan-file` (files each
critique, at the cap writes the dispute findings file with
`--dispute-findings`, and with `--pass` writes the pass record). The record's grammar,
digests and reader live in the new `scripts/kitlib/plan_pass.py`.
`plan_coverage.ruling_problem` can read a dispute verdict at a commit, and
`check.py` reads `SQUASH_MSG` through the new `kitlib.git.squash_commits`.

**Kit-owned files — overwrite:** `scripts/plan_gate.py` (new),
`scripts/kitlib/plan_pass.py` (new), `prompts/plan-single.template.md`
(new), `scripts/review_brief.py`, `scripts/check.py`, `scripts/integrate.py`,
`scripts/plan_coverage.py`, `scripts/prompts.py`, `scripts/kitlib/git.py`,
`scripts/kitlib/bootstrap_manifest.py`, `prompts/README.md`,
`prompts/CATALOG.md`, `docs/glossary.md`, `docs/work/queued/WI-000-example.md`
(from the kit's `work/WI-000.template.md`), `hooks/pre-commit` (re-copy it
to `.githooks/pre-commit`).

**What to do.** Overwrite the files. Add the new glob to your
`docs/orphans-allow` if it lacks one covering `docs/plans/`:
`docs/plans/*`, with its reason (the template states it). No migration is
forced on a repo with no `single` row: nothing changes for absent, empty,
`none` or `dual`. **A claimed row whose `planmode` is outside that set
(`none`, `single`, `dual`) is now held**: its lane's commits are refused
naming the value (a non-string value such as `false` too), so correct any
such claim copy before you sync. A row you mark `single` and claim after the
sync builds only after its pass record. **A row already claimed `single`
whose lane holds build commits** fails the landing walk at each of them once
the gate is in: rebase those commits onto the plan, critique and pass-record
commits, or re-cut the lane and plan first.

### The hook runs `done-when-blessed`, and a trunk commit's unblessed Done-when change is held [since 9ddc5ee2a]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The shipped pre-commit hook now runs `done-when-blessed`
in its batched `--run-steps` floor. The step was registered in `check.py`
but no hook ran it, so a hand close never met the Done-when hold. Now:

- a hand close whose changed Done-when no accepted verdict or owner ruling
  `done_when = "<digest>"` in the index binds is refused at commit, as the
  merge slot already refuses it;
- so is a commit on trunk that changes a claimed row's Done-when (the spec
  under `docs/work/active/<branch>/`) unblessed, whether it is a landing's
  first commit, which carries a lane's edit into trunk's claim copy, or a
  trunk amendment. It is judged against HEAD, its parent for an ordinary
  commit; an amend is judged against the commit it replaces, and a
  cherry-pick, revert, rebase, a merge commit from a non-conflicting
  `git merge` (git runs no pre-commit hook for it) or a hand fast-forward
  onto trunk is not judged at all, so the landing sweep's mint is what flags an uncovered Done-when
  change those carry. A lane's own commit that edits its Done-when is still
  never refused;
- an index delta, or a current branch, that git cannot read holds, naming
  why. Off a git work tree nothing is judged;
- a claimed spec whose path git quotes (a non-ASCII name) is judged like
  any other: the step and every hold point that reads a claim copy now read
  paths NUL-delimited and unquoted, where before such a copy read as never
  claimed and passed.

`kitlib.done_when.staged_closes` now returns `(closes, why)`; the new
reader is `kitlib.done_when.staged_hold`.

**Kit-owned files — overwrite:** `hooks/pre-commit` (re-copy it to
`.githooks/pre-commit`), `scripts/check.py`, `scripts/integrate.py`,
`scripts/kitlib/done_when.py`. They are a set (§2.3): the hook names the
step `check.py` registers, and `integrate.py` and `kitlib/done_when.py` must
be at this version, since the trunk arm and the failed-read hold ship in
them.

**What to do.** Overwrite the files. Nothing changes in a repository that
never claims into `docs/work/active/<branch>/`. No migration is forced. A
lane that changed its Done-when owes an accepted done-when verdict, or an
owner ruling binding the digest, in the tree of the commit that first
carries the change onto trunk: land the blessing with it, or the commit is
refused naming the digest and the line to write.

### Reviews gain a convergence stance; a dispute may rule a finding SUCCESSOR [since 962921f22]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- `scripts/review_brief.py review` takes `--stance ordinary|convergence`.
  `ordinary`, the default, renders the brief as before. `convergence` adds
  one fixed ROUND FACTS line that marks the round, and a narrow round in
  that stance is refused (exit 2).
- `review_brief.py critique` names the registries the critic reads beside
  the spec: `docs/requirements/components.toml`, `interfaces.toml`,
  `components.derived.toml`, `docs/runtime-flows.md` and
  `docs/dependencies.md`, each marked "(absent here)" when your repository
  lacks it.
- `prompts/reviewer.template.md` ties severity to reachability: a BLOCKER or
  MAJOR states a scenario reachable in normal use, and a fail-open,
  data-loss or security path counts only when a supported workflow or the
  kit's own routes reach it (next bullet). The reviewer classifies an input outside the spec's
  declared set: a coverage-extension note when the change fails closed on
  it, a finding when it fails open. A new convergence-stance paragraph
  applies only when the round facts carry the stance line. The loop's
  rounds, whose round facts are empty, never apply it, and the verdict
  grammar is unchanged. That paragraph tells the reviewer to read no earlier
  verdict, filed plan critique or lane commit message, and to find pre-fix
  code through a history command that prints no commit message (`git log -p
  --format=%h`). It counts a new finding as BLOCKER or MAJOR only when it
  is a fail-open path, data loss or a Done-when gap that a supported
  workflow or the kit's own routes reach; any other new finding is MINOR.
  `review --stance
  convergence` renders the brief's reading-scope `git diff` with
  `docs/decisions` and `docs/plans/*/critique-*` also left out, the records
  that summarize earlier findings; ordinary and loop rounds read them as
  before.
- The dispute grammar (`scripts/kitlib/dispute.py`) gains a fourth ruling,
  `RULING: <id> SUCCESSOR <what the successor row must do>`, for a real
  finding that becomes its own row, filed on trunk when the lane lands.
  `prompts/adjudicate-dispute.template.md` offers it, never for a
  convergence-class finding (fail-open, data loss or a Done-when gap).
  `scripts/plan_coverage.py --findings` resolves an `F#` exclusion citing an
  accepted verdict that rules that finding SUCCESSOR, as it resolves a
  DISMISS. The plan cap still takes only a DISMISS.
- `prompts/spine-questions.md` §3's first bullet states an LLR's contract
  in words that survive a refactor, with no implementation carrier in its
  text. The traced `module` and `code_symbol` cells stay filled and binding.
  A new §0 bullet, composed into every tier's sitting brief, holds the
  file-naming rule once: a shipped boundary artifact may be named at the LLR
  and TC tiers only, and SN and SR rows name no file in any cell, acceptance
  and rationale included. §1(e) and §2(b) no longer offer a waiver or
  current-carrier evidence as a home for a name; an approved cell keeps its
  text until it is amended.
- `PROCESS.md` §3 gains "Record a decision where it is made", beside "When a
  guard is owed".
- `PROCESS.md` §6 "Review threat model" also dismisses a finding whose
  reproduction needs a contrived, improbable scenario: a hand act the process
  forbids (rewinding the trunk branch, skipping or disabling a hook,
  hand-editing a generated view or a ruled record), or ordinary tools run in
  an order no supported workflow or kit route produces. Reachability gates
  every severity class: a fail-open, data-loss or security path counts only
  when a supported workflow or the kit's own routes reach it, a rare or
  contrived path is MINOR at most or dismissed, and whoever rules a finding
  re-grades a mislabelled BLOCKER or MAJOR. A spec's promise over an input
  space reaches only what supported workflows and the kit's own routes
  produce: hand-edited kit-written state, hand-chosen name aliases and
  sub-second timing windows lie outside it unless the spec names them. The
  reviewer brief's severity sentence and the second plan critique's
  convergence line (`review_brief.py critique --plan`) carry the same gate,
  and `prompts/adjudicate-dispute.template.md` weighs a scenario's
  plausibility under §6, a cheap fix for a contrived one still DISMISS. What
  stays in scope is unchanged. If your own rubrics grade severity or judge
  a spec's coverage, give them the same gate and bound.

**Kit-owned files — overwrite:** `scripts/review_brief.py`,
`scripts/kitlib/dispute.py`, `scripts/plan_coverage.py`,
`prompts/reviewer.template.md`, `prompts/adjudicate-dispute.template.md`,
`prompts/spine-questions.md`, `prompts/CATALOG.md` (regenerate), and
`docs/process.md`, from the kit's `PROCESS.md` (§2's class).

**What to do.** Overwrite the files. Nothing is forced: no registry,
setting, record format or template slot changes, so an override reviewer
template still renders, and the critique brief names a registry you lack as
absent rather than refusing. Dispute verdicts written before still parse. A
reader of `kitlib.dispute.RULINGS` sees one more value, and
`plan_coverage.ruling_problem` takes an optional `resolving` keyword whose
default keeps its DISMISS-only answer.

### A lane's closure check runs `trace.py --strict` from DevStg-Impl [since cc98db557]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `spine-authoring`'s lane reference, "Close the edges
before the sitting", ran `trace.py --strict-integrity` beside
`check_trajectory.py --strict`. From DevStg-Impl it runs `trace.py --strict`,
so an orphan, status or schema finding is caught before a sitting rather
than by its reviewers. Below that rung `--strict-integrity` stands in,
because an SR still lacking its LLR or TC is the rung's own open work; the
harness's traceability step starts at DevStg-Impl for the same reason.

**Kit-owned files — overwrite:**
`skills/spine-authoring/references/in-lane.md` and every per-agent copy of
that skill (`bootstrap.py --sync` refreshes them).

**What to do.** Overwrite the file. Prose only: no script, setting or
registry changes, and nothing needs migrating. A lane past DevStg-Impl whose
`trace.py --strict` reports a finding clears it before its next sitting.

### The store and lease lock reads an access-denied create as held [since b5b9273e1]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/session_keep.py`'s `dir_lock` is the
exclusive-file lock under the retained-session store
(`out/adjudicator/.lock`) and the coordinator lease
(`out/coordinator/.lock`). It now reads a create refused as access denied
(a `PermissionError`) as the lock held, and retries it within the wait like
an existing lock. Windows refuses that way while the holder's delete of the
lock is still running, so under contention that `PermissionError` used to
escape every caller at random: a retained call's keep, a finished call's
bookkeeping and release, a keep-warm lease, and a coordinator-guard hook or
command. A persistent access fault on the lock now ends in `StoreBusy`
after the wait, its message naming the access refusal beside the lock path,
instead of in an immediate `PermissionError`; on POSIX that fault is a
store directory that refuses writes. Any other refusal is raised at once,
as before.

**Kit-owned files — overwrite:** `scripts/session_keep.py`.

**What to do.** Overwrite the file. No migration is forced: no registry,
setting or record format changes. Code of your own that catches
`PermissionError` around `dir_lock` or `store_lock` no longer sees the
lock's access refusal: it arrives as `StoreBusy`, after the wait.

### Filing a review no longer refuses a branch named for the rollup's directory [since 1a182d154]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/review_brief.py`'s `file` command (its
`file_review`) no longer refuses a branch whose name, in any letter case,
is the verdict rollup generator's own directory under `docs/reviews/`. The
other branch-name refusal stays: a branch the round reader cannot read
back as one review scope, such as `feature/x`, is still refused with exit
2 and files nothing. Only a hand-named branch reaches the change: the
kit's routes file reviews from claim-minted `wi-NNN` branches, which never
collide with a generated directory.

**Residue.** A hand-named branch that collides with a generated directory
(the rollup's, in any letter case) is outside what filing promises: it
files there, and the rollup generator may prune what it did not write.
Filing promises only that a branch is filed when the round reader reads
its round path back as that branch's scope, and refused otherwise;
hand-chosen name aliases sit outside every promise (PROCESS.md section 6).

**Kit-owned files — overwrite:** `scripts/review_brief.py`.

**What to do.** Overwrite the file. Nothing migrates: no registry, setting
or record format changes, and no adopter setting changes. File reviews
from the branches your claims mint, not from a hand-named branch.

### The blackout hook stops recognising rare shell forms [since a4691ac23]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Inside an armed blackout window, the coordinator guard's
hook still reads a main session's `Bash` or `PowerShell` line with that
shell's quoting, so a quoted mention of a model CLI stays allowed, and it
still denies the forms agents write: a model CLI as a simple command's word
(past assignments, the `timeout` and `env` prefixes and the shell's reserved
words), across the chain operators, after PowerShell's `&`, in a
substitution, and as an ordinary PowerShell capture such as
`$r = claude -p x`. It no longer gives dedicated recognition to rare shell
forms that no agent writes and no kit route produces. The set it reads, the
default for any other form, and the forms left under that default are
stated once, in `launch_reason`'s docstring in `scripts/coordinator_guard.py`.
Every kit-owned launch point still refuses model work inside the window on
its own, before any shell text is read.

**Kit-owned files — overwrite:** `scripts/coordinator_guard.py` and
`scripts/kitlib/shell_line.py`.

**What to do.** Overwrite both files. The change shows only once you arm a
blackout window (`[policies] blackout`). Nothing needs migrating: no
registry, setting or record format changes. The WI-834 entry above stays as
history.

### The session kill drops its launch-window and late-spawn guards [since 3a11f46f0]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `scripts/agent_session.py` keeps the ordinary deadline and
interruption kill: on POSIX it signals the session's process group, on
Windows it terminates the session's job, and on both it returns only once
the tree has ended, or raises `agent_session.TreeNotEnded` naming what
survived. Two guards on that kill are gone. A coordinator interruption that
lands while a session is still being launched no longer ends the session's
tree before it propagates. The Windows kill no longer closes the job to new
processes first, so it no longer refuses a process started during the kill.
`TreeNotEnded` is an `OSError` again, as it was before it derived from
`BaseException`, so an `except OSError` or `except Exception` around a
session catches a failed tree end again.

**Residue.** Two windows lie outside the guarantee, each sub-second and on
no supported workflow's ordinary path: an interruption while the session is
still being launched, before the coordinator supervises it, which can leave
a running child; and a process that joins the session job while the kill
takes its member list, which is terminated with the job but can still be
ending, for milliseconds, when the coordinator continues.

**Kit-owned files — overwrite:** `scripts/agent_session.py`.

**What to do.** Overwrite the file. No migration is forced: no registry,
setting or record format changes. If your own tooling wraps a session in
`except OSError` or `except Exception`, that handler catches a failed tree
end again: let it stop the run rather than continue. A handler that follows
the earlier advice (catch `BaseException` and re-raise) keeps working.

### The sitting ends at its verdict; its act is a later turn [since 702ce8511]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** An adjudication sitting now judges only. The
first-approval, amendment and combined briefs end at the committed verdict:
they no longer tell the session to flip a `Status`, take the
`intake.py snapshot` copy or re-attest, and the first-approval brief loses
its `{registries}` and `{approves_rows}` slots. The act is a later
adjudicator turn, composed from the verdict and its binding as committed at
the lane's HEAD by the new act brief (`prompts/adjudicate-act.template.md`,
key `ADJUDICATE-ACT`) and its assembler, `scripts/adjudicate_act.py`. That
assembler lists only the acts still owed and refuses a verdict that is not
accepted, owes no act, or judged a row in a state no act explains. The
amendment verdict gains a bless mark, `- [MEANING+BLESS] <row-id> ...`: a
MEANING row is re-attested only with it, and only on a released rung; an
unmarked MEANING row is not re-anchored. `scripts/coordinator_adjudicate.py`
gains an `act --verdict PATH --wi WI-N` command, which runs only from a clean
claimed lane and succeeds only when nothing the verdict authorizes is left
owed and nothing was written under `docs/reviews/`. Under the loop marker,
every prompt the entry point launches now ends with the loop's
`Loop-Session` instruction. `PROCESS_OPTIONS.md` "Who performs the approval
act" states the split.

**Kit-owned files — overwrite:** `prompts/adjudicate-first-approval.template.md`,
`prompts/adjudicate-amendment.template.md`,
`prompts/adjudicate-combined.template.md`,
`prompts/adjudicate-act.template.md` (new), `prompts/README.md`,
`prompts/CATALOG.md` (regenerate),
`scripts/adjudicate_brief.py`,
`scripts/adjudicate_act.py` (new), `scripts/coordinator_adjudicate.py`,
`scripts/prompts.py`, `scripts/kitlib/verdict.py`,
`scripts/kitlib/bootstrap_manifest.py` and `PROCESS_OPTIONS.md`.

**What to do.** Overwrite the files. No migration is forced: no registry,
setting or record format changes. A retained adjudicator session drains once,
on its next call, because the act brief joins the governing identity of the
retained classes that can act. A verdict you sat before upgrading whose act
is still owed carries no bless marks: re-sit it, then take its act with
`act`. An operator override of the first-approval brief under
`--prompt-map` that still names `{registries}` or `{approves_rows}` now
refuses to compose: drop those slots.

**The loop's route has no act turn yet.** Its sittings end at their verdict,
and nothing in the loop takes the act. The loop's act turn is built in
WI-809; keep the managed loop paused until it lands. WI-801, which replaces
`coordinator_adjudicate.py` with `ask`, carries the `act` command with it.

### The machine-line reader stops refusing a repeated field [since 1b4d9d7af]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The shared machine-line reader in
`scripts/kitlib/sitting.py` no longer refuses a line that names a declared
field twice. A review round's verdict line still refuses a repeated count:
`VERDICT: APPROVE findings=7 findings=0` is not the exact form
`VERDICT: <APPROVE|CHANGES-REQUESTED> findings=<digits>`, so filing refuses
it and the merge gate reads it as no verdict, as before. Only the refusal's
wording changes, from naming the field "more than once" to "not exactly"
the canonical form.

**Residue.** An adjudication verdict's machine line has no exact-form
check: a line that repeats a declared field, such as
`OUTCOME: PARTIAL successors=7 successors=0`, now reads its last copy.
Only an adjudicator writing the same field twice on one line reaches it.

**Kit-owned files — overwrite:** `scripts/kitlib/sitting.py`.

**What to do.** Overwrite the file. Nothing migrates: no registry, setting
or record format changes, and no adopter setting changes.

### The merge slot admits a retirement alone in its registry [since 2268a9a8c]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The merge slot's acted set now places each row the act
ledger names in the registry its id's tier names, whether or not the live
registry still holds the row. A retirement (an Approved row the lane deleted,
re-attested by the act) therefore authorizes its own registry's copy, so a
retirement whose registry carries no other act in the branch is no longer
refused as `snapshot WIDENED ... without an approved row`. A retirement on a
held rung is still refused by row, and one outside the amendment scope or
ruled by no accepted verdict is still refused.

**Kit-owned files — overwrite:** `scripts/acceptance_record.py`.

**What to do.** Overwrite the file. Nothing migrates: no registry, setting
or record format changes.

### `docs/stack.ini` is read through one reader [since 7c0242c9e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `docs/stack.ini` is parsed in one place,
`read_stack_ini` in `scripts/kitlib/config.py`, and every kit script that
read the file reads it through that function. Each reader keeps its key
case, its defaults and its failure rule. No setting, key or format changes.

**Read changes.** Two, and both make the readers agree:

- A byte-order mark and a stray non-UTF-8 byte now read the same way
  everywhere, as `check.py` already read them: the mark is accepted and the
  byte reads as U+FFFD. With a mark, the coordinator's `[agent-loop]` dials,
  the `sym:` reference tier's and the architecture scan's `[paths] src` and
  `[arch-map] mode`, and `run_menu.py`'s `[run]` capabilities are now read;
  they read as nothing, as the defaults, or as a malformed file before. With
  a stray byte, the `[agent-loop]` dials, `run_menu.py`'s capabilities and
  `trace.py --tests-for`'s `[paths] tests` are now read; they read as nothing
  or crashed before.
- A path that exists but cannot be read, such as a directory named
  `docs/stack.ini`, is treated as a malformed file. `check.py` and
  `run_menu.py` exit naming it "malformed", the lenient readers (the
  reference tier, the architecture scan and the trunk step's regen) fall to
  their defaults, and `trace.py --tests-for` raises. Before, most of them
  crashed.

**Kit-owned files — overwrite:** `scripts/kitlib/config.py`, `scripts/check.py`,
`scripts/agent_common.py`, `scripts/agent_policy.py`,
`scripts/check_doc_refs.py`, `scripts/integrate.py`,
`scripts/kitlib/evidence.py`, `scripts/run_menu.py`, `scripts/trace.py`,
`scripts/trajectory_arch.py` and `scripts/trunk_step.py`.

**What to do.** Overwrite the files. Nothing migrates: no registry, setting
or record format changes, and nothing in your `docs/stack.ini` changes.

### The coordinator's guard hooks are checked by name, installed with consent, and never re-enabled [since 45dfc9611]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The coordinator guard's Claude Code hooks are read by name
and never share their slot. The slot is the `hooks` entry, in the
machine-local `.claude/settings.local.json`, of each event the inert
`.claude/settings.json.example` gives a guard group; every other event and key
in that file is left alone. The reading answers one of four words: `none` (the
example registers no guard group), `absent` (no guard event holds a hook), `on`
(each guard event holds exactly the guard's own command: the guard script's
file name and its `hook` subcommand, whatever the interpreter word) or
`occupied` (anything else, a file that does not parse or cannot be read
included). Five things change for you.

1. **`hooks --enable` is gone.** `coordinator_guard.py hooks --example E`
   stays the read-only report and now prints the four words; it exits 1 at
   `occupied`, naming the file, what is in the way and the fix. The parser
   refuses `--enable`. Nothing merges the guard's groups beside other hooks
   any more.
2. **The install is consented, at both first runs.** From `absent`, at an
   interactive terminal, dev-setup's offer (`hooks --offer`, which the
   shipped dev-setup now calls) and the coordinator lease's `take` ask
   `Write the coordinator's Claude Code hooks into the machine-local
   .claude/settings.local.json? [y/N]`. A yes writes the example's guard
   groups, each bound to the interpreter that runs the install, keeps every
   other key and event, and reads the file again: only a re-read of `on`
   counts as installed. An install that fails, or whose re-read is not
   `on`, names the file, the error and the fix (move or repair that file,
   then run again): the take refuses with that text and records no holder,
   and the offer prints it on its `[missing]` line. A no writes nothing and
   is not stored, so the next first run asks again. A take that installs
   prints that the hooks guard sessions started from then on; a running
   session usually picks the edit up itself, and its `/hooks` menu shows
   whether it has.
3. **The take refuses while the hooks are absent and nobody can answer.** A
   take run without a terminal (the coordinator's own shell tool, a headless
   leg) at `absent` records no holder and writes nothing. To consent, run
   dev-setup at a terminal (the bare `run`, or its install tier,
   `--baseline` / `-Baseline`), answer yes, then take again. A take at `none`
   or `on` goes on as before.
4. **`occupied` refuses on both routes.** The take refuses and writes
   nothing; dev-setup's readiness report prints the same complaint on a
   `[missing]` line, counted with the other missing components, and its other
   steps go on. A hooks reader that fails or prints nothing is reported the
   same way, never read as `none`. If you keep hooks of your own on a guard
   event in `.claude/settings.local.json`, move them to another settings
   file (your user `~/.claude/settings.json`, say) or remove them, then run
   again; the guard's groups then install from `absent`.
5. **A matcher-only change to the guard groups still reads `on`.** The state
   is read by command name, so a newer example whose guard groups differ only
   in their matchers installs nothing new. To take the new groups, remove the
   installed guard groups from `.claude/settings.local.json` and run the
   consented install again: the next first run reads `absent`, asks, and
   writes the new ones. WI-897's instruction to re-run `hooks --enable` for a
   changed matcher is replaced by this step.

**Kit-owned files — overwrite:** `scripts/coordinator_guard.py`,
`scripts/kitlib/guard_hooks.py` and `scripts/kitlib/bootstrap_manifest.py`
(a comment only). **Merge by hand** (you may have filled them):
`scripts/dev-setup.sh` and `scripts/dev-setup.ps1`, from
`dev-setup.template.sh` and `dev-setup.template.ps1`: the four-word readiness
report, its `[missing]` line, and the offer that calls `hooks --offer` and
prints a failed install's text on its own `[missing]` line.

**What to do.** Overwrite the kit-owned files and merge the dev-setup
changes. Nothing migrates: no registry, setting or record format changes.
A machine whose installed guard groups read `on` stays `on`. A machine that
had merged the guard's commands into a group holding a hook of its own now
reads `occupied`: move that hook out as in item 4. A tool of yours that
called `hooks --enable` calls `hooks --offer` at a terminal instead.

### The merge slot admits a MEANING re-attestation only under the bless mark [since 7c59c67d1]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The merge slot now refuses an act re-attesting a row whose
accepted amendment verdict rules it plain `[MEANING]` ("I would not bless
it"), or tags it `[MEANING+BLESS]` and another way. Only a `[CLARITY]` row,
or a row marked `[MEANING+BLESS]` alone, authorizes a re-attestation, through
the backing check and through a named verdict alike, and a combined act
carrying one unauthorized row is refused whole. The refusal names the row and
says to re-sit it. The act brief's derivation reads the same rows through the
same reader, so what it lists is unchanged. A held rung still re-attests only
a CLARITY row.

**Kit-owned files — overwrite:** `scripts/kitlib/sitting.py`,
`scripts/adjudicate_act.py`, `scripts/acceptance_record.py` and
`PROCESS_OPTIONS.md`.

**What to do.** Overwrite the files. Nothing migrates, and no setting
changes. A loop lane in flight whose sitting re-attested a MEANING row in its
own turn, before your resync to the entry "The sitting ends at its verdict;
its act is a later turn", carries a verdict without bless marks: the slot
refuses its branch until those rows are re-sat.

### The merge slot reads an attended re-claim in a loop lane [since 0b009febd]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The merge slot's trailer rung judges a loop lane's commits
inside a window. The window opens, as before, at a claim made under the loop
marker or at a marked commit one of the loop's own writers made in the lane.
It now also closes at an attended re-claim: an empty commit in the lane
(exactly one parent, and that parent's tree) whose subject is
`reclaim: <branch> (attended)` and which carries no `Loop-Session` trailer at
all. The commits after a re-claim are exempt from the trailer rung until a
loop-writer commit marks the lane again. A commit under that subject that is
not empty, has two parents, names another branch or carries any trailer is no
re-claim, and the rung judges it like any other. The held-status rung still
judges a re-claimed lane whole. `kitlib/provenance.py` gains
`reclaim_subject(branch)`, the subject's one composer, and
`loop_lane_window(commits, claimed, branch, boundary)` now takes
`(sha, message, parents, tree)` records and a map of each parent outside the
range to its tree; `integrate.py` reads both in its one lane `git log`.

**Kit-owned files — overwrite:** `scripts/kitlib/provenance.py`,
`scripts/integrate.py`.

**What to do.** Overwrite the files. Nothing migrates: no lane of yours
carries a re-claim, so every window reads as before. A caller of your own of
`loop_lane_window`, if any, passes the new record shape and the boundary map.

### The merge slot reads a lane's claim through one checked reader [since cab3b2a76]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The merge slot reads whether the loop claimed a lane
through one reader, `loop_claimed` in `scripts/agent_common.py`, beside the
claim grammar's other readers. Its reading is unchanged: the newest claim
commit for the branch on trunk's first-parent line, claimed when it carries
a well-formed `Loop-Session` trailer. Its failure rule changes: a claim log
git cannot read, or a record in it that cannot be parsed, is a refusal
("nothing was merged", naming the read) from the slot's trailer rung and its
held-status rung, never a person's lane. Before, it read as unclaimed.

**Kit-owned files — overwrite:** `scripts/agent_common.py` and
`scripts/integrate.py`.

**What to do.** Overwrite the files. Nothing migrates: no registry, setting
or record format changes, and every lane whose claim log reads is read as
before. The slot refuses only where git cannot read the claim log.
### The trunk is declared by name; a spec move's relink is not a Done-when change [since 8d64910f2]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The integration branch (trunk) is now one declared name,
`trunk` under `[policies]` in `docs/process.toml`, and every reader that
needs the trunk reads that line, in any worktree. Before, the kit guessed
it: the branch the primary checkout was on, then the current branch. So a
linked worktree on the real trunk, while the primary checkout sat on another
branch, was read as off trunk, and a single checkout switched to a lane
branch was read as the trunk. `agent_common.trunk_name(root)` takes no
`worker` argument any more and raises `agent_common.TrunkUndeclared` when the
line is absent, not a string, empty, or names no local branch; the config
check refuses a non-string value like any other dial.

`agent_common.default_base(root)` no longer reads the claim record. It is the
merge base of HEAD with the declared trunk, in a single checkout as in a
linked worktree (HEAD on an unrelated history, None on an unborn HEAD). A
single checkout switched to its lane branch now reads its lane's range from
the fork point, not from the claim commit. A new
`agent_common.worker_base(root, given)` is the worker preflight's base.

A fresh scaffold writes the line from the branch it is scaffolded on (the
branch git will create, in an unborn repository); a destination that is no
git repository, or sits on a detached HEAD, keeps the template's `main` and
prints a NOTE naming the line.

A spec move's own relink is no longer a Done-when change. When a close
moves a spec, `spec_move` rewrites every inbound link, including a link
inside another claimed row's claim copy, and the `done-when-blessed` step
read the rewritten target as a reworded item, so a squash landing or a hand
close on trunk was held over a change nobody made. Now a claim copy's lone
modification whose staged bytes are exactly the inbound relink of a spec
move out of `active/` that the same commit carries is not a change; a real
edit beside the relink, an unreadable blob or bytes that are not UTF-8 still
are. The one exact reading is `spec_move.exact_relink(old, new, rel, remap)`,
which the claim recognizer, the plan gate and the staged reader all call;
`kitlib.done_when.staged_hold` takes it as a fifth, injected argument
(`relinked`). A relink that reaches a claim copy outside the same commit (an
existing lane's merge slot after another row's landing, or the mint at that
row's close) still reads as a change, and an owner ruling releases it.

`kitlib.done_when.staged_closes` is gone: it had no kit caller. Read
`staged_changes(root)` and keep the entries whose kind is `"close"`.

The shipped pre-commit hook's `done-when-blessed` comment now states the
promise (over an ordinary commit, the squash landing and a hand close, a
trunk commit is judged against its parent, on the declared trunk, in any
worktree) and the one residue list, which replaces the residue paragraph of
the WI-921 entry above: seven routes fail open and two shapes fail closed,
each named there. The second closed shape also takes in a claim's own
relink of another row's claim copy: the claim commits through plumbing, so
no hook judges it, and its later reach is held. The single-checkout shape is gone from it, closed
by the declared trunk.

`check_trajectory`'s hold-by-rename finding no longer offers deleting the
stranded claim, which the trunk floor holds; it names restoring the branch
ref at the claim commit, a partial close and its landing.

**Kit-owned files — overwrite:** `process.toml.template` (reference only:
see What to do), `hooks/pre-commit` (re-copy it to
`.githooks/pre-commit`), `scripts/agent_common.py`,
`scripts/agent_policy.py`, `scripts/bootstrap.py`, `scripts/agent_brief.py`,
`scripts/agent_loop.py`, `scripts/review_brief.py`,
`scripts/adjudicate_brief.py`, `scripts/gen_verdict_rollup.py`,
`scripts/handback.py`, `scripts/integrate.py`, `scripts/plan_gate.py`,
`scripts/check.py`, `scripts/check_readability.py`,
`scripts/check_trajectory.py`, `scripts/spec_move.py` and
`scripts/kitlib/done_when.py`. They are a set (§2.3): each reader calls
`trunk_name` or `default_base` and handles `TrunkUndeclared`, and
`integrate.py` and `plan_gate.py` call `spec_move.exact_relink`, which
`integrate.py` hands to `kitlib/done_when.py`.

**What to do — a forced migration.** Add the line to `docs/process.toml`,
under `[policies]`:

```toml
trunk = "<your integration branch>"
```

`docs/process.toml` is never replaced; this is a new setting you take. Until
the line is there, these routes refuse and name it: the worker preflight,
the review and dispute briefs, the adjudicator's brief, the reviewer's
brief, the rollup write, an adjudication row's close, the plan gate on a
claimed lane, and the `done-when-blessed` step on a commit that changes a
claim copy. A commit that changes no claim copy is never refused over the
line. Two readers degrade instead of refusing: on a claimed lane with
nothing staged, the path-triggered step selection runs every opted-in step,
and the readability report skips each measure, naming the line.
Move the line in the same commit that moves your trunk.

### Agent routes refuse a checkout whose commit hooks are not on; the hooks stop skipping [since 5245ac82c]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Two things.

- Every agent route asks one new check first, `kitlib/commit_hooks.py`'s
  `hooks_refusal(root)`, and refuses to start when the checkout's commit
  hooks are not on. The routes are the loop's launch (`agent_loop.py`), the
  session service's launch (`session_service.act`, a new `HooksOffRefused`
  that the blackout wait never waits out), the trunk bookkeeping commit
  (`bookkeeping.commit`), the claim, the refresh and the merge slot
  (`integrate.py`), and the coordinator lease's take
  (`coordinator_guard.py`). "On" means git's hooks directory is the
  `.githooks` at the top of this worktree or of the main worktree, with
  `pre-commit` and `commit-msg` there (executable on POSIX). Anything else
  is "not on", and nothing turns the check off.
- The three shipped hooks (`hooks/pre-commit`, `hooks/commit-msg`,
  `hooks/pre-push`) refuse, exit 1, when they cannot find the kit scripts
  directory, where `pre-commit` and `commit-msg` exited 0 and skipped. The
  privacy-declared and loop-marked special cases become that one refusal.
  `pre-push`'s privacy read moves into a `privacy_declared_true` function,
  unchanged in what it reads.

**Forced change.** An adopter whose agent routes run with `core.hooksPath`
unset, or pointed at a hook manager's directory or at `.git/hooks`, now gets
a refusal from every route. A checkout whose hooks cannot find the kit
scripts now refuses commits instead of skipping them.

**Kit-owned files — overwrite:** `hooks/pre-commit`, `hooks/commit-msg`,
`hooks/pre-push`, `scripts/kitlib/commit_hooks.py` (new),
`scripts/kitlib/bootstrap_manifest.py`, `scripts/agent_loop.py`,
`scripts/session_service.py`, `scripts/coordinator_adjudicate.py`,
`scripts/bookkeeping.py`, `scripts/integrate.py`,
`scripts/coordinator_guard.py`, `README.md`,
`skills/byte-budget-guard/SKILL.md` (a `scope: this-repo` skill; only if
you vendored it).

**Adopter-merged files:** `AGENTS.md` gains one line, from
`AGENTS.template.md`: commit hooks on before any work, never bypassed. The
"skip the wiring" option in `ADOPTING.md` is withdrawn for any repository
that runs the kit's agent routes.

**What to do.** Overwrite the kit-owned files and merge the guide line.
Then make the hooks on in every checkout an agent route runs in: run
`sh scripts/setup.sh` (Windows: `scripts\setup.ps1`; a repository without
them: its dev-setup), or `git config core.hooksPath .githooks`. A refusal
names the repair for its cause: a missing hook is restored
(`git checkout -- .githooks`, or re-run bootstrap), and a hook without its
mode bit is made executable (`chmod +x`, and `git update-index --chmod=+x`).
If you used a hook manager, point `core.hooksPath` at the kit's hooks and
call your own chain from them. A delegating wrapper whose kit scripts live
elsewhere sets `KIT_SCRIPTS_DIR`.
No registry, setting or record format changes.

### The coordinator guard's hook costs less per tool call [since 9f934456f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The coordinator guard's hook ran on every tool call, twice.
Two things make it cheaper.

1. **Its PreToolUse group runs for four tools only.** The guard's PreToolUse
   group in `agent-hooks/claude.settings.json` carries
   `"matcher": "Agent|SendMessage|Bash|PowerShell"`, exactly the tools a
   blackout denial can refuse. Its PostToolUse and PostToolUseFailure
   groups, and the other events, stay unmatched. For a call to any other
   tool, the context measurement that latches drain mode, and the latch
   instruction it injects, come at that call's PostToolUse (or
   PostToolUseFailure when the call fails), after the call instead of before
   it; the drain and close-down reminders count only the events the hook
   receives, so their every-twentieth cadence spans more tool calls. Nothing
   that refuses moves: the four tools still reach the hook before they run,
   and a claim's own reading still refuses a claim with no hook run.
2. **A call with nothing to do imports less.**
   `scripts/coordinator_guard.py` reads its dials and the blackout window
   from `agent_policy` and loads the agent launcher's modules
   (`agent_common`, `agent_route`) only when a shell tool inside an open
   blackout window has to be read, and the command-line parser only for a
   command other than the hook's own `hook` or `--root R hook`.
   `scripts/session_keep.py`, whose lock the hook takes, reads the same
   dials and window from `agent_policy` and finds the primary checkout
   through `kitlib/git.py`, so it no longer imports `agent_common`. One edge
   follows the store's stated contract: where git cannot be run at all, the
   store now falls back to the checkout's own `out/` instead of raising.
   Every answer the hook gives, and every command line, is unchanged.

**Kit-owned files — overwrite:** `scripts/coordinator_guard.py`,
`scripts/session_keep.py`, `agent-hooks/README.md` and
`agent-hooks/claude.settings.json` (re-copy it as
`.claude/settings.json.example`).

**What to do.** Overwrite the files. The guard state is read by command
name, so an install made before this change still reads `on` and nothing
reinstalls its groups. To take the new matcher, remove the installed guard
groups from `.claude/settings.local.json` and run the consented install
again: the next first run (dev-setup at a terminal, `coordinator_guard.py
hooks --example .claude/settings.json.example --offer`, or the coordinator
lease's take) reads `absent`, asks, and installs the new ones; restart the
Claude Code session or open `/hooks` to load them. `hooks --enable` no
longer exists. An older, unmatched group keeps working: it runs the guard on
every tool, which costs time and refuses nothing it should not. No registry,
setting or record format changes.

### Accounts and per-account homes: route config moves to account tables (WI-798) [since 9c4971543]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- **Accounts are tables, not rows.** A second account of one CLI is an
  `[account.<ID>]` table in `docs/agents.toml` (`cli`: `claude`, `codex`,
  `opencode` or `gemini`; `notes`; an optional `env`; an optional
  `token_file_variable`, the environment VARIABLE that names the account's
  long-lived token file, never a path; `verified`, `"<date> <cli version>"`
  once the login-isolation check passed) named by a qualified enable-list
  entry `ROUTE@ACCOUNT`. "A second account is a second pair row" is retired;
  a router is still a second row. An unqualified entry runs under your own
  ambient login with the route's env, exactly as before.
- **The entry is the identity.** `scripts/agent_route.py` parses the tables
  and qualifiers (the only module that does), and the entry, not the bare
  route id, is what selection, preference, cooldowns and the planner pair
  carry; `entry_route(entry)` names its row and `account_of(registry, entry)`
  its account. A malformed table (no `cli`, an unknown `cli` or key, a
  non-string value, an id outside `[A-Z0-9][A-Z0-9-]*` or equal to a Windows
  device name, an `env` naming its own CLI's home variable, a token variable
  another account also names as the platform resolves it (case-insensitively
  on Windows, so every account sharing it is dropped), a malformed
  `verified`) is a registry error and the table is dropped; a malformed qualifier (an empty side, two `@`, an
  undeclared account, an account of another CLI) is an enable-list error,
  never stripped to the unqualified entry; a route env that names its CLI's
  home variable under an account, or a name both the route and the account
  env declare, is refused. `PlannerSession` holds `entry` (its constructor's
  second argument is renamed from `model_id` to `entry`; `model_id` is a
  read-only property naming the entry's route).
- **One launch-environment rule, and per-account homes.** Every launch site
  (the loop's worker launch and liveness probe, the dual-plan hats, the
  coordinator's adjudication, retained launches, the version and sign-in
  probes, keep-warm) composes one environment
  (`scripts/session_service.py`): the ambient environment, the route's env,
  the account's env, then the account home's variables
  (`scripts/session_adapters.py` `HOME_VARIABLES`: claude
  `CLAUDE_CONFIG_DIR`, codex `CODEX_HOME`, opencode `XDG_DATA_HOME` and
  `OPENCODE_CONFIG`, gemini `GEMINI_CLI_HOME`). An account's home is
  `<user config dir>/project-trajectory/accounts/<ID>/` (`%APPDATA%` on
  Windows; `$XDG_CONFIG_HOME`, else `~/.config`, on POSIX), outside every
  checkout. The kit creates a token account's home, empty, and never a login
  account's: you provision that (with `CODEX_HOME` set to the home, run
  `codex login`; with `CLAUDE_CONFIG_DIR` set to it, run `claude auth
  login`), and a launch on a login account whose home is absent is refused
  naming the variables, their values and the sign-in command, in prose
  rather than one shell's syntax.
- **A qualified launch carries only its account's credential.** Under a
  declared account the launch and its version and sign-in probes inherit no
  ambient variable its CLI ranks above the account's home login or token
  (`session_service.COMPETING_CREDENTIALS`: claude's cloud-provider switches,
  `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_API_KEY`, `CLAUDE_CODE_OAUTH_TOKEN`,
  `ANTHROPIC_PROFILE` and `ANTHROPIC_FEDERATION_RULE_ID`; codex
  `CODEX_API_KEY` and `OPENAI_API_KEY`; gemini `GOOGLE_GENAI_USE_VERTEXAI`,
  `GOOGLE_GEMINI_BASE_URL`, `GEMINI_API_KEY`, `CLOUD_SHELL`,
  `GEMINI_CLI_USE_COMPUTE_ADC`, `GOOGLE_API_KEY` and
  `GOOGLE_APPLICATION_CREDENTIALS`); a token account re-adds only its own
  token. An account `env` or a qualified
  route `env` that declares one is refused before launch, naming it.
  opencode's credential sources are open-ended (any model-catalog
  provider's variable, each provider SDK's default key, and
  `OPENCODE_AUTH_CONTENT` in place of the home's `auth.json`), so a
  qualified opencode launch does not inherit the ambient environment at all:
  it starts from a declared base (`session_service.BASE_ENVIRONMENT`: the
  path, system and user directories, temporary directory, terminal and
  locale, and `HTTP_PROXY`, `HTTPS_PROXY`, `NO_PROXY` and their lower-case
  forms, `SSL_CERT_FILE`, `SSL_CERT_DIR` and `NODE_EXTRA_CA_CERTS`), then
  the route's and the account's declared pairs and the account home. A
  qualified opencode route or account `env` that declares
  `OPENCODE_AUTH_CONTENT` is refused before launch, as the other CLIs'
  competing sources are.
  **Action:** a qualified opencode route that relied on an ambient variable
  outside that base, a provider key included, fails until you declare it in
  the route's or the account's `env`. An
  unqualified entry inherits the ambient environment exactly as before,
  route env included.
- **The per-family home retires.** Retention no longer moves a call to
  `out/adjudicator/home/<family>/`; a retained call runs under its entry's
  account home, or the ambient login for an unqualified entry. The retired
  directory is left in place; the kit never reads, moves or deletes it, and
  you may delete it yourself.
- **The token binds to one account.** The OI-110 (b) long-lived token no
  longer belongs to the ANTHROPIC family (`session_service.TOKEN_VARIABLES` is
  gone): it authenticates exactly the account whose `token_file_variable`
  names the variable locating its file, on every launch of that account.
- **The retained record gains `account`.** Its identity is family, route,
  account and scope (IF-247). Every record written before this change lacks
  `account`, so it reads as not its own and the next retained launch mints a
  fresh session, ONCE; a record of another account is never resumed.
- **The adjudicator runs on a declared account.**
  `scripts/coordinator_adjudicate.py`'s default entry is
  `ANTHROPIC-OPUS-STRONG@ADJUDICATOR`, and it refuses a registry error, an
  undeclared account or an `agents-enabled` that cannot be read (all
  discarded before). `signin` takes `--route` (default the adjudicator's
  entry) instead of `--family`, and prints
  `signin [<ACCOUNT>] <token|login>: <status>` (or `signin [-] ambient:
  ambient`, `signin [-] retained: off`, `signin [-] unresolved: unknown`);
  dev-setup reads that line, offers `claude setup-token` only for a token
  account reading missing, for a login account names the variables and the
  sign-in command that provision it and runs nothing, and reports an unresolved entry as
  missing, with the probe's reason and step 3 below as the remedy.
- **An unreadable `docs/agents-enabled` is an error,** never routing off:
  the loop fails preflight, the dual-plan round pages, the adjudicator
  refuses. An unverified login-authenticated Claude account (an empty
  `verified`) is printed at preflight and by `signin`, never refused.

**Kit-owned files — overwrite:** `scripts/agent_route.py`,
`scripts/agent_loop.py`, `scripts/plan_runner.py`,
`scripts/coordinator_adjudicate.py`, `scripts/session_service.py`,
`scripts/session_keep.py`, `scripts/session_adapters.py`,
`scripts/dev-setup.template.ps1` and `.sh` (as your `scripts/dev-setup.*`
when you never filled their install slots; else carry the sign-in block into
yours), `agents.template.toml` (reference: your `docs/agents.toml` is yours),
`process.toml.template`, `GLOSSARY.md`, `PROCESS_OPTIONS.md`.

**What to do.**

1. Overwrite the kit-owned files.
2. **Move each second-account row to an account table.** For a row that
   differs from its sibling only in the env selecting another home (for
   example `CLAUDE_CONFIG_DIR=~/.claude-work` or `CODEX_HOME=...`), delete the
   row, add `[account.<ID>]` with that row's CLI as `cli` and any other env
   pairs as `env` (never the home variable, nor a credential variable its
   CLI ranks above the account's own), and replace its enable-list line
   with `<sibling route>@<ID>`; the `<ID>` is `[A-Z0-9][A-Z0-9-]*` and not a
   Windows device name. Move or sign in the account's credentials
   under its new home yourself; the kit never copies them.
3. **Declare the coordinator's adjudicator account, or pass `--route`.**
   The coordinator's default entry, `ANTHROPIC-OPUS-STRONG@ADJUDICATOR`, is
   refused until both its sides resolve, whatever your retention: its route
   side must be a row of your own `docs/agents.toml` (the template ships no
   `ANTHROPIC-OPUS-STRONG` row) and its account must be declared. Declare
   the account, for example `[account.ADJUDICATOR]` with `cli = "claude"`
   and, if your retained adjudicator used the long-lived token (OI-110 (b)),
   `token_file_variable = "AGENT_CLAUDE_TOKEN_FILE"` with the variable kept
   set (the template ships it commented). Add
   `<your strong Anthropic route>@ADJUDICATOR` to `docs/agents-enabled`
   (weight it `BUILD=0 REVIEW=0 CRITIQUE=0 DESIGN-CHECK=0 ADJUDICATE=0` to
   hold it out of the loop's weighted draws; a win-stay or phase pin still
   reaches it, as does a draw where it is the last legal candidate), and
   pass that entry with `--route`, unless your route's id is
   `ANTHROPIC-OPUS-STRONG`. Or pass `--route <your entry>` to run the
   adjudicator on any enabled entry.
4. **Expect one re-mint** of every retained session at its next call, and
   leave or delete `out/adjudicator/home/` as you like.
5. Code that constructs `PlannerSession(..., model_id=...)` by keyword passes
   `entry=` instead; code that read `session_keep.HOME_VARIABLES`,
   `dedicated_home`, `dedicated_home_env`, `session_service.TOKEN_VARIABLES`
   or `route_env`, or called `signin_status(root, family)` /
   `require_signin(root, family)`, moves to `session_adapters.HOME_VARIABLES`,
   `session_keep.account_home`, `session_service.launch_env` /
   `entry_env`, `signin_status(root, account)` and
   `require_signin(root, prepared)`. A login-authenticated Claude account
   stays unverified (printed) until its login-isolation check passes and its
   `verified` cell is set.

### Test cases come before the code; reviewers judge test strength and duplication [since 72c81fcdb]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Prompt and skill text only.

- **The reviewer brief asks four more questions** beside its Done-when
  mapping. For each test the diff adds or changes: does it drive the
  interface the requirement names, not handler source; would it fail on a
  plausible wrong implementation; is each Done-when item covered. Of each
  new file and function: does it repeat, exactly or in intent, something
  that already exists (`process.md` §3, "Consolidate, don't duplicate").
  The template's slots are unchanged.
- **The worker brief** tells the build session to search for an existing
  home before creating a file or function and to name the nearest one it
  considered in its log fragment.
- **`spine-authoring`'s in-lane reference** states the order: TC rows are
  authored with their LLRs before the build, so the build's first
  deliverable is the tests they name. Their trace fields name the tests
  and symbols the build will create and bind when the set is reconciled;
  row text is still amended and judged against settled code.

**Kit-owned files — overwrite:** `prompts/reviewer.template.md`,
`prompts/worker.template.md`, `prompts/CATALOG.md`,
`skills/spine-authoring/references/in-lane.md`, and
`skills/coordinator-cycle/` (a `scope: this-repo` skill; only if you
vendored it).

**What to do.** Overwrite the files. A repository that overrides the
reviewer brief with `--prompt-map` keeps its own file; add the questions to
it if you want them. No registry, setting or record format changes.

### The Bar-Green attestation names its bar; `integrate.py attest` and `[bars] review` [since be80354d9]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The `Bar-Green:` trailer has one grammar and one verifier
for every attestation: `Bar-Green: tree=<sha> work=<sha> bar=<review|landing|no-bar>
tests=<digest|none> <summary>`, exactly one line at column 0. The station
refresh writes `bar=landing` (`bar=no-bar` on the adjudication arm) through
the one producer a new verb, `integrate.py attest`, also commits through: a
build round's own `review` record of green, written after the declared review
bar and the named tests pass. Only `landing` and `no-bar` are peeled or make a
lane merge-ready. The old trailer without `bar=` is not read. The producer
names the staged tree before the bar runs and refuses, naming the paths, when
the bar leaves the index or the worktree off that tree, so a bar that rewrites
or stages files (a formatter run in fix mode) now refuses the refresh and
`attest` instead of attesting a tree it did not test. So does a bar that
leaves a new untracked file Git does not ignore (a junit or coverage report):
add its path to `.gitignore`. The line joins the
message's own trailer block, so a message's `WI:` trailer stays readable.

**What to do.**

1. A lane whose tip is an old-grammar refresh commit is no longer peeled:
   reset it to that commit's `work=` sha, then refresh again. The drain also
   re-refreshes a lane that is not merge-ready.
2. Add `[bars] review` to `docs/stack.ini` with the shipped value
   (`python scripts/check.py --jobs 0 --tier smoke`) or your own commit bar
   (a `[run]` action named through the run menu keeps one home for it).
   Without it `attest` refuses, naming the key; there is no default. `attest`
   reads this key and `[product] test` from the lane checkout it commits,
   so a lane carries the declaration its record attests.

**Kit-owned files — overwrite:** `scripts/integrate.py`,
`scripts/kitlib/verdict.py`, `scripts/kitlib/station.py`,
`scripts/kitlib/provenance.py`, `stack.ini.template`,
`prompts/worker.template.md`.

### The hooks read the policy through one parse; a malformed policy file refuses [since ddb924a96]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The three hooks and their probe read `docs/process.toml`
and the legacy `docs/privacy-check` and `docs/privacy-review` through one
call to the checker (`check_privacy.py --hook-policy`, from a new
`kit_policy` in `hooks/kit-python.sh`), after the interpreter check, instead
of with `grep`. The mixed-config refusal moves after the interpreter check,
with one text at all three hooks. All three hooks share one
scripts-directory rule: a set `KIT_SCRIPTS_DIR` is taken as given, and one
naming no directory refuses with no fallback; unset, `scripts/` then
`Scripts/`.

**Forced changes.**

- A present but unreadable or unparseable `docs/process.toml` now refuses
  every commit and push, naming the file and the parser's message, where it
  read as privacy ON. Fix the file; the fixing commit passes, because the
  hook reads the working tree.
- `commit-msg` and `pre-push` now refuse a `KIT_SCRIPTS_DIR` naming a
  missing directory, as `pre-commit` already did. Fix the delegating
  wrapper.
- A legacy `docs/privacy-check` whose first word is `true` in any case but
  lowercase (`TRUE`, `True`) now reads ON at `pre-push`, as the checker
  already read it, where the hook read it OFF and the push needed no privacy
  review. With no reviewer wired, such a push now fails closed. Wire the
  reviewer, record the `warn-unwired` opt-down, or set the word to `false`.

**Also observable.** `privacy_review` counts only under `[policies]`. A copy
in another section or inside a string no longer opts down (the stricter
direction). `privacy_review = 'warn-unwired'` written as a TOML literal
string now opts down, where it read as require: an unwired reviewer warns and
the push proceeds.

**Kit-owned files — overwrite:** `hooks/pre-commit`, `hooks/commit-msg`,
`hooks/pre-push`, `hooks/kit-python.sh` (each shipped as `.githooks/*`),
`scripts/check_privacy.py`, `PROCESS_OPTIONS.md`,
`skills/byte-budget-guard/SKILL.md` (a `scope: this-repo` skill; only if
you vendored it).

**Adopter-merged files:** none. No registry, setting or record format
changes.

### The Windows job helpers move into `kitlib/winjob.py` [since 072b5723d]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The session kill's Windows job-object prototypes, the
job's basic-accounting structure and its active-process reader move out of
`scripts/agent_session.py` into a new shared module, `scripts/kitlib/winjob.py`,
which `agent_session.py` imports. The move is behaviour-preserving: the
session launch, its containment and its kill are unchanged, and the module
loads kernel32 only when a job is used, so it imports on POSIX too. Its
`win32()` also declares the CPU-rate and priority prototypes
(`SetInformationJobObject`, `IsProcessInJob`, `GetCurrentProcess`,
`SetPriorityClass`), so a caller that caps a job's CPU takes them from the
same declaration; the additions change no existing call. The module also
gains two job readers for a caller that meters a process tree's CPU:
`create_joined_job()` (a new unnamed job the calling process joins) and
`job_cpu_seconds(job)` (the user plus kernel seconds of every process the
job has held). The active-process reader now shares one accounting query
with them, and its result is unchanged.

**What to do.** Nothing beyond the overwrite: the new file arrives with the
kit-owned `scripts/kitlib/` package. No registry, setting or record format
changes.

**Kit-owned files — overwrite:** `scripts/agent_session.py`,
`scripts/kitlib/winjob.py` (new), `scripts/kitlib/bootstrap_manifest.py`.

### The attended review brief renders only over a review-attested tip [since 928add987]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `review_brief.py review` now refuses, with exit 2 and no
brief, a reviewed commit that carries no verified `bar=review` attestation
whose tests digest is that of its `--tests`. It looks at the reviewed commit
and beneath it only through record-only commits (round files, log fragments,
empty commits: a commit whose non-record tree equals its parent's), so the
cycle's own record commits above an attested tip need no new bar. A
`landing` or `no-bar` record, another test set, an unverified record (another
tree or another parent, as after a rebase) and a work commit above the
attested one are each refused, the refusal naming the reviewed commit, the
cause and the `integrate.py attest` command to run. A rendered brief prints
the attested commit and its digest. The render reads the record and never
runs the bar. The verifier behind it (`kitlib.verdict`) now names why a
record does not verify; its existing readers keep their behaviour.

**What to do. A forced migration:** a review round over a lane tip that was
committed by hand now refuses.

1. Commit lane work through `integrate.py attest --branch <lane> --bar
   review --tests <files>` with the same test list the round names, before
   rendering. A commit that changes non-record paths above the attested one
   (a spine row, a decisions record) needs a new attestation; with nothing
   staged, `attest` makes an empty attestation commit.
2. Re-attest after a rebase: it changes every commit's parent, so no
   attestation survives it.
3. `[bars] review` in `docs/stack.ini` is already required by the entry
   above.

**Kit-owned files — overwrite:** `scripts/review_brief.py`,
`scripts/kitlib/verdict.py`, and `skills/coordinator-cycle/` (a `scope:
this-repo` skill; only if you vendored it).

### The loop draws a review only over an attested tip, and a lane red for `red_rounds_max` rounds closes partial [since 30e7c02c0]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The unattended loop draws a review round only over a
verified `review` bar attestation of the reviewed commit; a missing one runs
the review bar once, and a red bar draws no review, records a red round in
the build's session log and sends the build back with the bar's tail. A new
setting, `[build] red_rounds_max` in `docs/process.toml` (shipped `3`),
bounds the consecutive red rounds: at the cap the loop exits with a new
code, `12` (RED-CAP), before any session when a lane resumes at the cap,
and the dispatcher closes the lane partial with typed fields. A verified
review attestation resets the count. A bad value refuses at preflight,
naming the file, the line and the cause. The handback's quarantine of a
red lane now keeps the lane's `docs/iteration/` session logs as evidence
beside its review rounds, for every red handback of a loop lane, not only
the cap's: the logs are append-only, so reverting them made the merge slot
refuse the quarantined lane.

**What to do.**

1. Add `[build]` with `red_rounds_max = 3` (or your own positive integer)
   to `docs/process.toml`, after the sections you already have: add the
   setting only, never replace the file. Absent, the loop reads `3`.
2. A launcher or wrapper that reads the loop's exit codes treats `12`
   (RED-CAP) as a decided stop: the lane closed partial for a red build,
   never a crash to retry.
3. `[bars] review` in `docs/stack.ini` is already required by the entries
   above; the loop now runs it.

**Kit-owned files — overwrite:** `scripts/agent_common.py`,
`scripts/agent_loop.py`, `scripts/dispatch.py`, `scripts/handback.py`,
`scripts/kitlib/config.py`, `scripts/kitlib/verdict.py`,
`process.toml.template` (reference only: your `docs/process.toml` is yours),
`PROCESS_OPTIONS.md`, and `skills/coordinator-cycle/` and
`skills/byte-budget-guard/SKILL.md` (`scope: this-repo` skills; only if
you vendored them).

### A disposition can adopt an already-filed successor [since 8c03d504f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A disposition row that owes a successor may adopt a row
already filed with `supersedes` naming the closed row, instead of drafting a
duplicate: a fenced TOML block in its `## Dispositions` section holding
exactly `adopts = "WI-NNN"`. The adoption is the successor exit, not a third
one, and it mints nothing. `handback.close_adjudication` validates the
adoption once, in the lane's tree as the row closes (the row open, readable,
and superseding the closed row), and writes the validated ids into the closed
spec's new `adopted` front-matter cell, the record. Only the close writes the
record: a new pre-commit step, `adoption-record`, and the merge slot's
lane-commit walk refuse any other commit that adds, changes or removes one,
that rewrites the request a carried record was written from, or that moves a
requesting spec into `complete/` without one; the close's
exact inbound relinks elsewhere in the repository are admitted. The merge
sweep trusts the record: it compares the record with the request, refuses a
request with no record, a record with no request, the two differing or a
malformed record, and re-points the closed row's dependents to the full
successor set, drafts and adoptions together, on the landing sweep and every
replay alike. It never validates the adoption again and reads no git history
and no later state of the adopted row, so a shallow clone sweeps it too.

Three tightenings apply to drafts too:

- an unpaired fence in a `## Dispositions` section is refused, where a
  trailing unclosed block was silently dropped, and so is a fence line off
  column zero (an indented or list-nested block): every fence opens with
  `` ```toml `` and closes with a bare `` ``` ``, each at column zero;
- a merged spec the sweep cannot read, or whose front matter does not parse,
  refuses the sweep (exit 1, the merge stands), where it was skipped;
- a drafted title already held by a row on another lineage, or by two rows,
  refuses the mint before any write, where the draft was swallowed.

**What to do.** No forced migration: no setting changes, and the spec-folder
registry needs none, since an absent `adopted` key reads as an empty cell.
Only if you still carry the retired legacy CSV form, add the `Adopted` column
to the end of its header, after `Digests`.
Before the first sweep after upgrading, check that no merged `complete/` spec
has unparseable front matter, no pending `## Dispositions` section has an
unpaired fence, and no pending drafted title is already a row's title under
another `supersedes`; the sweep now stops on each, naming the file or rows.

**Kit-owned files — overwrite:** `scripts/intake.py`, `scripts/handback.py`,
`scripts/text_then_act.py`, `scripts/integrate.py`, `scripts/check.py`,
`scripts/adoption_record.py` (new), `scripts/kitlib/adoption.py` (new),
`scripts/kitlib/registry.py`, `scripts/kitlib/verdict.py`,
`scripts/kitlib/bootstrap_manifest.py`, `scripts/wi_convert.py`,
`scripts/plan_artifacts.py`, `hooks/pre-commit`,
`prompts/adjudicate-disposition.template.md`, `prompts/CATALOG.md`,
`registries/work-items.template.csv`, and `work/WI-000.template.md`.

### `record` spools a session log outside a claimed lane [since c06a7e101]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The session service's `record` commits a call's session
log only when the call's root is a claimed lane: a linked worktree whose
branch's committed tree holds a claim under `docs/work/active/<branch>/`,
or whose branch has closed that claim while trunk's committed tree still
holds it (a lane closed first and not yet merged). From any other root (the
primary checkout on any branch, a detached checkout, a branch neither
readable tree shows claimed, or a root whose worktree records cannot be
read; a claim read that fails adds no claim, so a lane whose own tree
shows its claim still commits when trunk's read fails or no trunk is
declared) it writes the log into the spool,
`out/sessions/spool/` under the primary checkout, and commits nothing. The
rule is derived from the root; no caller selects it. A spool that cannot be
written raises. `record` takes an optional caller-owned `report` dict,
filled with the log's path and whether it was spooled, committed, or its
commit refused (with the refusal text), so a refused telemetry commit is no
longer silent. `Call` gains `resume`, a thread id an unretained call
resumes. `call` takes two optional keyword arguments: `between`, a callable
run with the call's Outcome (None when the launch raised) after the launch
and before the log is written, and `report`, handed to `record`; a caller
passing neither behaves as before. Spooled logs are complete but machine-local until a harvest lands
them. The shipped `.gitignore` template (`gitignore.template`) gains
`out/sessions/`, the spool's directory.

**What to do.** This is a forced migration only if you relied on telemetry
commits landing on trunk: calls rooted at the primary checkout, a detached
checkout or an unclaimed branch now leave their logs in the spool. That
includes attended serial work on the primary checkout, the keep-warm pings,
an `--interactive` sitting, the recovery probe and dual-plan hats rooted
there. Workers in claimed linked worktrees, closed-but-unmerged ones
included, and the adjudicator commit as before. Add `out/sessions/` to
your `.gitignore` (unless you already ignore all of `out/`): otherwise the
first spooled log is an untracked file on the primary checkout, which the
dispatcher reads as a dirty trunk.

**Kit-owned files — overwrite:** `scripts/session_service.py`,
`scripts/agent_common.py` and `scripts/coordinator_adjudicate.py`.

### A Claude Code session's usage, sub-agents included, is recorded from its transcripts [since 5db53a6b3]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A new shipped command, `scripts/usage_ingest.py
[--session ID] [--root DIR]`, records the usage of one Claude Code session
and of every sub-agent it spawned, at any nesting depth, from the
transcripts Claude Code writes under the ambient Claude home
(`CLAUDE_CONFIG_DIR` when set, else `~/.claude`; never an account home). It
writes one session log per invocation and contribution through the session
service's `record`, so it commits in a claimed lane and spools anywhere
else. Usage is counted once per message, from each message's last record,
and only once the message is final; a message still being written is named
`open` and recorded by a later run. A repeated or resumed run records only
what earlier logs have not, read from the logs already recorded. A session
whose main transcript the service already recorded is not counted twice. A
transcript shape the reader does not know is refused, naming the file and
the field, and nothing is recorded for that transcript. The command prints
one line per invocation (`recorded`, `unchanged`, `open`, `skipped`,
`refused`, `absent`, `parent unresolved`) and exits 0, 1 on a refusal, an
absent transcript or a refused record commit, or 2 when no session is named
(`--session`, else `CLAUDE_CODE_SESSION_ID`).

- `session_adapters` gains the reader beside the claude adapter:
  `claude_session(home, session_id)`, `transcript_usage(messages)`,
  `TranscriptRefused`, `TRANSCRIPT_TYPES` (the record types it knows) and
  `CLAUDE_RESULT_COUNTS_SUBAGENTS`.
- `agent_common.write_session_log` writes seven new header columns on every
  log, empty where unused: `agent-id`, `parent-agent-id`, `spawn-depth`,
  `agent-type`, `message-count`, `message-cursor` and `contribution-key`.
- The ingested logs carry role and phase `COORDINATOR` or `SUBAGENT`,
  outcome `INGESTED`, `usage-source` `transcript` and `usage-scope`
  `contribution`, and a standard `call_` name, so no gate reads one as a
  review round, a build or a draw.

**What to do.** No forced migration: the new header columns are empty on
every other log, and nothing runs the command until you do. To record a
Claude coordinator's usage, run it from your primary checkout at your
close-out, for the current session and for the session your previous
handoff names. A Claude Code update that adds a transcript record type makes
the command refuse that transcript, naming the type, until the kit learns
it.

**Kit-owned files — overwrite:** `scripts/session_adapters.py`,
`scripts/usage_ingest.py` (new), `scripts/agent_common.py` and
`scripts/kitlib/bootstrap_manifest.py`.

### A spine row is approved only after the rows it hangs from are [since ad67e4b3f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A spine row is approved only after the rows it hangs from
are: an approved row (`Approved` or `Founded`) whose cited parent is not
approved (`Drafted`, no `Status`, or a word outside the vocabulary) is now a
finding. An SR waits for every SN it cites, an LLR for every SR, and a TC for
every SR and LLR it verifies; IF, B and DA ids, ids no row declares and the
`-000` example rows are not judged.

- A standing case is an integrity finding of `trace.py --strict-integrity`
  (and `--strict`), `parent-first: <child> (<status>) is approved under
  <parent> (<status>), ...`, so the `registry-integrity` step fails on it at
  pre-commit and at every bar.
- A new pre-commit step, `parent-first` (`check.py --parent-first`, joining
  the hook's batched `--run-steps` list), refuses a staged commit that moves
  the child's or the parent's status into such a case, against HEAD and,
  during a merge, MERGE_HEAD. An act approving parent and child together
  passes; a commit moving neither status passes over a standing case; the
  first commit is not judged. A spine registry the index lists but cannot
  read or parse is refused by name.
- The merge slot asks the same of each lane commit
  (`acceptance_record.commit_parent_first_lines` joins
  `text_then_act.LANE_COMMIT_RIDERS`), so a `--no-verify` commit lands
  nothing.
- The warn-only `trace.py` status-coherence advisory retires: its function
  `llr_status_advisories`, its report section ("Status-coherence advisories")
  and its `llr-status-advisories=` summary token are gone. Its one case, a
  `Drafted` LLR every citing TC of which is `Approved`, is now the integrity
  finding on the TC-to-LLR edge.
- `kitlib.spine` gains `claims_approval`, `parent_first_findings`,
  `parent_first_line` and `PARENT_EDGES`; `acceptance_record._claims_approval`
  and `adjudicate_act._claims_approval` are bound to the first.
- The `spine-authoring` skill names the enforcers of its parent-first rule.

**What to do.** This is a forced migration only if your registries already
hold an approved child under an unapproved parent: the first
`trace.py --strict-integrity` after overwriting fails on it, and so does every
commit's `registry-integrity` step. Run it once after overwriting, and for
each `parent-first` finding either approve the parent in its own approval act
or return the child to `Drafted`. Anything that parsed the report's
"Status-coherence advisories" section or the `llr-status-advisories=` token
stops finding it. Re-sync the dogfooded skill copies (`bootstrap.py --sync`).

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/acceptance_record.py`, `scripts/text_then_act.py`,
`scripts/check.py`, `scripts/trace.py`, `scripts/adjudicate_act.py`,
`hooks/pre-commit`, `skills/spine-authoring/SKILL.md` and
`skills/spine-authoring/references/in-lane.md`.

### Held-rung spine rows are protected by state [since 31b8ed941]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A held-rung row's approval is now judged by the state a
lane leaves, not by who made the commit. Where the dial
(`[attestation] human_approval_through`) holds a row's rung, that row's
approval lands from a lane only as a CLARITY re-attestation whose accepted
verdict is bound to the row's approved text.

- **The state rule.** A lane commit makes a held approval claim on a row of
  the eight snapshotted registries when, against every one of its parents:
  - the row's live `Status` moves into `Approved` or `Founded` (a row born
    approved included); or
  - its approval-record copy enters, moves in an approved cell or in
    `Status`, or retires the row.

  A Drafted sibling that a whole-registry copy carries, a demotion, a move
  below approval, a traced-only copy move, a released rung and an example
  `-000` row are not claims, and a registry the rung map does not name is
  held. The one exception is a copy claim whose live row is unchanged,
  approving, and equal to its copy, ruled CLARITY by an accepted amendment
  verdict in the commit's tree whose binding records the row's approved-text
  digest. Any other claim is refused, naming the row, its rung and the dial.
  A registry or copy that cannot be read or does not parse is refused by
  name. The rule lives in the new `scripts/held_status.py` (IF-196), and the
  dial is the one committed on trunk.
- **Its two walks.**
  - At the merge slot, the rule is the fourth rider of the lane-commit walk
    (`held_status.commit_held_approval_lines` in
    `text_then_act.LANE_COMMIT_RIDERS`), so every lane is judged alike: a
    loop's, a coordinator's, a person's or a re-claimed one.
  - In the pre-commit hook, the `held-status` step judges a
    `git merge --squash` landing, marked or not. It judges the squash by its
    lane commits when the index holds the tip's registries and record, and
    otherwise judges the index as one commit, with the rebase hint
    (`text_then_act.squash_walk`, extracted from text then act's own squash
    path).
- **Retired:**
  - the act-ledger CLARITY arm (`acceptance_record.held_reattest_refusal` and
    its helpers);
  - the slot's loop-lane held-status rung (`integrate._held_status_refusal`).
- **Narrowed:** the marker arm (the `held-status` step and every loop writer,
  through `agent_policy.loop_held_status_refusal`) now judges only a commit
  made under the loop marker outside a claimed lane. It covers held status
  moves across all eight snapshotted registries, the need, requirement,
  design and test tiers included, and held copy claims. A marked commit inside
  a lane passes at the commit and is judged when the lane lands. The
  claimed-branch reader it uses moved from `check.py` into `kitlib.git` as
  `claimed_work_branch` (unchanged answers), and `kitlib.git` gains
  `grep_files`.
- **The row-text identity.**
  - `acceptance_record.approved_text_digest` is the digest of a row's approved
    text: `sha256:` plus 16 hex over its nonempty approved cells, as sorted
    JSON.
  - A verdict's binding gains an optional identity cell,
    `rows = <ID>=sha256:<16 hex>;...`, written by
    `kitlib.sitting.write_binding` and read by `read_identities` and
    `accepted_identities`. Other readers of a binding ignore it.
  - The ADJUDICATE-AMENDMENT template gains a `{identity}` slot, one
    `JUDGED-TEXT: <row id> <digest>` line per row shown.
    `adjudicate_brief.bind_pending` records those lines at reservation, and
    `record_outcome` keeps them when it rewrites the outcome.
  - The act turn (`adjudicate_act`) owes a held CLARITY re-attestation only
    while the committed row still has the bound digest. Otherwise
    `coordinator_adjudicate.py act` refuses before launch, naming the row and
    both digests.
- **`intake.py snapshot --verdict`** stays optional. It is recorded in the act
  ledger for audit, and no rule requires it.
- **Behaviour-preserving moves:** the held-status readers moved whole from
  `scripts/acceptance_record.py` into `scripts/held_status.py`, which the
  bootstrap manifest ships.

**What to do.**

- Overwrite the files below. A local script that imported the held-status
  readers from `acceptance_record` now imports them from `held_status`.
- **An adopter's unmarked plain trunk approvals are untouched:** a person's
  commit made on trunk, outside a lane and without the loop marker, is not
  judged.
- **Re-sit a held CLARITY verdict sat before this upgrade.** Its binding
  carries no identity, so its act is refused, at the act turn and at the
  slot. Re-sit the row, then take the act from the new verdict.
- **A fixture or adopter flow that flips a held row in a lane is now
  refused** at the slot, and at a squash landing, whoever built the lane.
  Release that rung in the dial, or route the flip through a bound CLARITY
  re-attestation; a first approval on a held rung stays the owner's.
- **An operator override of the ADJUDICATE-AMENDMENT prompt** (`--prompt-map`)
  must add the `{identity}` slot. The strict fill refuses an override that
  lacks a slot the brief provides.

**Kit-owned files — overwrite:** `scripts/held_status.py` (new),
`scripts/acceptance_record.py`, `scripts/kitlib/git.py`,
`scripts/kitlib/sitting.py`, `scripts/kitlib/bootstrap_manifest.py`,
`scripts/adjudicate_brief.py`, `scripts/adjudicate_act.py`,
`scripts/text_then_act.py`, `scripts/check.py`, `scripts/integrate.py`,
`scripts/agent_policy.py`, `scripts/check_trajectory.py`,
`scripts/baseline_snapshot.py`, `scripts/intake.py`, `hooks/pre-commit`,
`prompts/adjudicate-amendment.template.md`, `prompts/CATALOG.md`,
`PROCESS.md`, `README.md`, `skills/spine-authoring/references/in-lane.md`.
Two `scope: this-repo` skills changed too, only if you vendored them:
`skills/coordinator-cycle/SKILL.md`,
`skills/coordinator-cycle/references/recipes.md` and
`skills/byte-budget-guard/SKILL.md`. Re-sync the dogfooded skill copies
(`bootstrap.py --sync`).

### Critiques settle scope and never grow it [since 202a7bb96]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The shipped critique brief
(`prompts/critique.template.md`) now tells the critic to judge the artifact
against its intent and never grow it: a finding that asks for a new check,
refusal or record names the supported-workflow scenario that needs it, or is
not made; work past the intent is a separate item; severity tracks
reachability (process.md §6 "Review threat model"); and `[TC-HARDEN]` lines
need no disposition on the artifact. The rubric guide
(`rubrics/README.template.md`) adds that the accumulation rule grows the
reference, not the scope, and that a scope rubric carries the same bar as an
anchor of its own.

**What to do.** Overwrite the kit-owned prompt as usual. In your own
`docs/rubrics/README.md`, copy the paragraph beginning "The reference grows;
the scope does not." from `rubrics/README.template.md` to just after the
accumulation rule.
If you keep a scope rubric (a work item's spec judged before its claim), add
a proportionality anchor in your own words: a recommendation that adds a
mechanism names the scenario that needs it, and a row that changes no
behaviour gains none. Nothing is migrated and no check changes.

### A queue-with-edge close edges a waiter filed without a `needs` line [since 3b9f2b44f]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A consolidation census's `queue-with-edge` close now edges
a queued waiter whose front matter carries no `needs` line, as a row filed by
hand commonly does: the waiter gains `needs = ["<blocker>"]` at the top of
its front matter, and the close writes the waiter in the registry's LF
format, as it writes every spec, with nothing else in it changed. Before, such a waiter refused the whole verdict, and the edge had
to be left out of the typed block and written by hand. A waiter with a
`needs` line is extended exactly as before, idempotently. A waiter whose
front-matter fence is missing or whose front matter does not parse is still
refused before any write; the refusal now says the waiter has no front matter
the edge can read, where it said it carried no readable `needs` line.

**What to do.** No adopter action beyond taking the scripts: nothing is
migrated and no setting changes. Anything that matched the old refusal text
matches the new one instead.

**Kit-owned files — overwrite:** `scripts/consolidate.py` and
`scripts/handback.py`.

### A dispute sitting's binding records its findings file, and the coverage gate reads only that file [since a7c89a5da]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- The composed dispute brief names its findings file on a `FINDINGS-FILE:`
  line, inside the existing `{request}` slot.
- The binding beside a dispute verdict records that path
  (`findings_file = <path>`), and the outcome rewrite keeps it.
- An `F#` exclusion citing a dispute verdict is judged against that one
  file. A binding without the record refuses the citation by name, and the
  gate no longer reads other findings files beside the verdict.

**What to do.**

- A dispute sat before this change has no record, so a rework plan citing
  it now refuses. Re-sit the finding through the kit's route, or exclude it
  with a reason that cites no verdict.
- Pass records already filed still pass the landing walk, since the plan
  gate's check is unchanged.
- A `--prompt-map` override of the dispute template needs no edit if it
  renders `{request}`.
- No setting or registry format changes.

**Kit-owned files — overwrite:** `scripts/plan_coverage.py`,
`scripts/kitlib/sitting.py`, `scripts/kitlib/dispute.py`,
`scripts/adjudicate_brief.py`, `scripts/review_brief.py` and
`scripts/coordinator_adjudicate.py` (docstrings only in the last two);
`prompts/adjudicate-dispute.template.md` (its dispatcher note only). One
`scope: this-repo` skill changed too, only if you vendored it:
`skills/coordinator-cycle/`.

### The per-commit rules share one lane-commit walk and one work-spec listing [since a1984f739]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- The lane-commit walk and a staged squash's HEAD..tip step move to
  `scripts/kitlib/git.py`: `staged_heads` (the HEAD / MERGE_HEAD read of the
  commit being made), `lane_commit_walk` and `squash_lines`. Text then act,
  the adoption record, the plan gate, the held-status step and the merge slot
  all walk through it. `text_then_act.lane_commit_walk` is now
  `kitlib.git.lane_commit_walk`, and its `riders` argument is required.
  `LANE_COMMIT_RIDERS` stays in `scripts/text_then_act.py`.
- The adoption record no longer walks a squash's commits by itself, so the
  import cycle that made it do so is gone.
- The listing of a tree's work specs moves to `scripts/kitlib/registry.py`
  (`WORK_SPEC_ROOTS` and `tree_spec_paths`). The ruling sync's and the
  adoption record's spec reads are views over it, each keeping its own id
  reading, duplicate handling and error.
- Every refusal text, exit code and step line is unchanged.

**What to do.** No adopter action beyond taking the scripts. Nothing is
migrated, and no setting or registry format changes. Code of your own that
imported `text_then_act.lane_commit_walk` imports it from `kitlib.git`, and
passes its riders (`text_then_act.LANE_COMMIT_RIDERS` for every rule).

**Kit-owned files — overwrite:** `scripts/kitlib/git.py`,
`scripts/kitlib/registry.py`, `scripts/text_then_act.py`,
`scripts/adoption_record.py`, `scripts/plan_gate.py`, `scripts/integrate.py`,
`scripts/check.py`, `scripts/acceptance_record.py`, `README.md`.

### The architecture-decomposition rubric and skill, and pointers to them [since deebc18f6]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- A shared rubric is seeded at `docs/rubrics/architecture-decomposition.md`:
  the bar a component scope's decomposition is judged against at
  `DevStg-Arch`, when a work item's plan answers its architectural-delta
  question, and in an audit.
- A new `scope: kit` skill, `architecture-decomposition`, is the author's
  procedure for what that rubric judges. It cites the rubric's anchors and
  restates none of them.
- `prompts/spine-questions.md` gains `## 4.` (DevStg-Arch), one line pointing
  at the rubric, composed into LLR briefs only. The line states its own
  applies-when: it judges the scope's decomposition at the first LLR sitting
  at a component scope, or one that re-cuts it; at any other LLR sitting the
  decomposition record is *not supplied* in the rubric's A4 sense, never a
  ground for a return. Sections 0 to 3 keep their numbers.
- The single-plan brief (`prompts/plan-single.template.md`) gains one line
  beside the delta question naming the skill at each agent's path. The
  question's wording is unchanged.
- The rubric README template gains one sentence linking the new rubric, and
  the scaffold layout `bootstrap.py --help` prints and the kit README's file
  table name it.

**What to do.**

- A plain add-only `bootstrap.py --dest .` re-run seeds
  `docs/rubrics/architecture-decomposition.md`, which is yours from then on.
  Add the README template's one-sentence link to your own
  `docs/rubrics/README.md`, or check_docs reports the new rubric as an
  orphan.
- `bootstrap.py --dest . --agents <yours>` materializes the skill.
  (`--sync` refreshes only skills you already carry.)
- `prompts/plan-single.template.md` and `prompts/spine-questions.md` are
  kit-owned and are overwritten. Then run
  `python scripts/gen_prompt_catalog.py` (§1.3 step 3).
- If you keep your own scope or plan rubric, you may add the two pointers
  (one beside the scope rubric's delta question, one as a plan-rubric anchor
  judging the plan's `DELTA:` line) in your own words.
- Nothing migrates. No setting, registry or check changes.

**Kit-owned files — overwrite:** `scripts/kitlib/bootstrap_manifest.py`,
`scripts/bootstrap.py` (its layout docstring only), `README.md`,
`prompts/plan-single.template.md`, `prompts/spine-questions.md`,
`prompts/CATALOG.md` (regenerate) and `skills/INDEX.csv` (regenerate). New:
`rubrics/architecture-decomposition.template.md` (seeded once) and
`skills/architecture-decomposition/`.

### A decomposition round's sitting brief carries the applicable hats' questions; the perspective record retires [since a51cfae30]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- The `hats.py record` subcommand is gone, with everything only it used.
  Coverage of a decomposition's perspectives is now the review path: a
  decomposition round's sitting brief carries each applicable hat's
  question, and the sitting's verdict names each hat's outcome on a
  `- HAT <NAME> -> ...` line. A missing outcome is a finding for the
  review; nothing checks it.
- A sitting is a decomposition round when it judges an SR awaiting its
  first approval or an amended approved need. Its hats are those
  applicable to each amended need and to the need each judged SR names;
  an amended SR's need joins a round another row makes, but makes none
  alone. Any other sitting's brief says it is none, and reads no roster.
- `adjudicate-first-approval.template.md` and `adjudicate-amendment.template.md`
  gain an optional `{hats}` slot, filled only where a template declares
  it. A combined sitting carries the questions once, after its last
  section. A roster that exists and does not parse refuses a round's
  brief, naming the roster; an absent roster yields its no-hats line.
- The outcome lines are neither row lines nor machine lines: a verdict
  parses to the same rulings with or without them.
- `PROCESS.md` §1, `prompts/spine-questions.md` (c3) and the shipped roster
  template's header state the review-record rule in place of the record.
- The amendment sitting brief now briefs a scoped row that the approved
  copy holds and the live registry lacks as a removal for the sitting to
  rule, and refuses a scope token naming a row in neither.

**What to do.**

- A script of yours that calls `hats.py record` now fails (argparse
  refuses the unknown subcommand). Delete the call.
- Existing `*.perspectives.toml` files are inert notes that nothing reads:
  keep them as records or delete them.
- A `--prompt-map` override of either sitting template without `{hats}`
  composes unchanged; add the slot to carry the hats' questions.
- Your preserved `docs/requirements/hats.toml` keeps its old header
  comment about the record. It is now stale: reword it from the template's
  "THE REVIEW RECORD" paragraph when you next touch the roster.
- No setting or registry format changes.

**Kit-owned files — overwrite:** `scripts/hats.py`,
`scripts/plan_briefs.py`, `scripts/adjudicate_brief.py`,
`scripts/amendment_brief.py` (new: the amendment brief's arm, moved out of
`scripts/adjudicate_brief.py`, which imports it),
`scripts/baseline_snapshot.py`, `scripts/kitlib/bootstrap_manifest.py`,
`prompts/adjudicate-first-approval.template.md`,
`prompts/adjudicate-amendment.template.md`, `prompts/spine-questions.md`,
`prompts/CATALOG.md`, `registries/hats.template.toml` (its header comment
only) and `PROCESS.md`. Two `scope: this-repo`
skills changed too, only if you vendored them: `skills/coordinator-cycle/`
and `skills/byte-budget-guard/SKILL.md`.

### The policy file is read through one TOML parse; its line-shape rule retires [since 827adec75]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.**

- `docs/process.toml` may now hold any valid TOML: a dotted key
  (`policies.push = "human"`), an inline table
  (`policies = { privacy_check = true }`) and a multi-line string are each
  read as the TOML parser reads them, by the git hooks, the privacy checker
  and the coordinator's configuration check alike.
- Bootstrap's in-place writes are the exception: the scaffold flags
  (`--privacy-check`, `--push-policy`, `--gate-policy`) and
  `--migrate-config` still edit the file one line at a time, so they can
  set a dial only where it is one `key = value` line directly under its
  `[table]` header (or a key they may add under that header). Each edit is
  kept only when the parse of the edited file holds exactly that change.
  Where the parse holds the dial in an inline table or a dotted key, or
  the file does not parse, they REFUSE and write nothing: a flag ends the
  run nonzero with a `bootstrap: REFUSED:` line naming the key and the
  form, and prints no value; the migration names it in a `NOTE:` and
  leaves that legacy one-word file in place. A key-like line inside a
  multi-line string is text, never the line they edit. A flag whose key
  the file does not declare at all prints a `NOTE: ... not written` line
  instead of the value.
- The configuration check no longer refuses a file for its shape: the
  dotted-key, inline-table, multi-line-string and wrong-section refusals are
  gone, with `agent_common.process_shape_findings` and `GREPPABLE_KEYS`.
  The refusals it keeps are unchanged: a file that does not parse, a dial
  of the wrong type or outside its range or vocabulary, and a dial declared
  both here and in its legacy one-word file.
- The privacy checker no longer falls back to the file's text. A
  `privacy_check` or `privacy_review` name inside a multi-line string is
  text, not a key: it declares nothing, so the legacy one-word file, or the
  default, answers. Before this change such text read the gate ON, or the
  reviewer posture `require`.
- A `privacy_check` or `privacy_review` the parse holds under any table
  other than `[policies]` (another section, a `[policies.<name>]`
  sub-table) still fails closed, now in every reader, the coordinator's
  policy read included: the gate reads ON and the reviewer posture
  `require`, whatever the misplaced value, `[policies]` or the legacy file
  says.
- The shipped template's header and its `KEYED-GREPPABLE` notes now state
  the one parse, and the kit README's `process.toml.template` cell says
  the same.

**What to do.**

- Nothing migrates, and no setting changes. Do not replace your own
  `docs/process.toml`; its values stay yours.
- Its header comments are yours too, and now stale: when you next touch
  the file, reword the header's "KEYED match ... one `key = value` per
  line" paragraph from the template's, and delete the two
  `KEYED-GREPPABLE` notes above `privacy_check` and `privacy_review`.
- If your file has a `privacy_check` or `privacy_review` name inside a
  multi-line string, that text no longer turns the gate on: move the key
  under `[policies]` if you meant it. One under another section still reads
  the gate on and the reviewer required: move it under `[policies]`.
- Code of your own that called `agent_common.process_shape_findings` or
  read `agent_common.GREPPABLE_KEYS` fails on the missing name: delete the
  call; `config_conflicts` is the configuration check.
- If you keep a table inline or in dotted keys and a bootstrap flag or
  `--migrate-config` refuses it, set that dial by hand, or move the table
  under a `[table]` header with one `key = value` line per dial, and re-run.

**Kit-owned files — overwrite:** `scripts/agent_policy.py`,
`scripts/agent_common.py`, `scripts/check_privacy.py`,
`scripts/kitlib/config.py` (the misplaced-privacy-key reading's one home),
`scripts/bootstrap.py` (its in-place writer confirms each edit through
the parse and refuses what it cannot confirm), `process.toml.template` (its
comments only, the header now naming the misplaced-privacy-key reading;
your `docs/process.toml` is not overwritten), `PROCESS_OPTIONS.md` and
`README.md`.

### One work item per lane: the spine batch retires [since cf21e8c0e]

*(Anchored at the preceding commit: the change lands in the commit after it.
Supersedes in part the batch sentences of the dispatcher-split entry `[since
81cac0e1]` and the whole premise of "Four batch-lane defects" `[since
f4ca1bd5]`, both above.)*

**What changed.** A lane carries exactly one work item, end to end.

- **Admission.** A `spine` row no longer admits with every other spine row
  as one batch: it takes the exclusive arm, so the first spine row admits
  alone into an idle station and each later one waits for its own exclusive
  turn. N spine rows now cost N re-attestation windows, not one shared
  window. Held `attestation`/`gate` rows still surface; `keep_nondependent`
  never releases that hold.
- **Claim.** `integrate.py claim --wi` takes one work-item id. An empty or
  separator-only value, or one holding a `;`, `,` or whitespace list,
  refuses (nonzero, naming the value) before the dispatch lock and before
  any move, commit, branch or worktree. Before this change an empty value
  such as `--wi ";"` reduced to an empty list that no rung refused. The
  in-process `integrate.claim` takes a `str` and refuses any list or tuple, a
  one-element one included.
- **Worker.** `agent_loop.py --wi` takes one id; an empty, list, malformed
  or repeated value fails preflight (exit 2) before a provider launches. A
  role flag given an empty value (`--wi ""`, `--train ""`, `--dual-plan ""`)
  still names its role, so it is refused there instead of starting a plain
  drive launch. The walk has no row to step past.
- **Resume.** A parked branch whose trunk claim holds two or more specs
  stops the run with a refusal naming the branch and its ids: nothing is
  relaunched, ensured, committed or moved.
- **Closes and the peel.** `handback.py`'s partial and adjudication closes
  refuse a claim of zero or of two or more specs before any report, residue
  commit or move. The mechanical-close subject names one id, and the
  verdict peel accepts only a close moving exactly one row; any other shape
  is reviewed, never peeled.
- **Readers of history.** The claim-subject writer composes one id only;
  the readers still parse a historical joined subject (`claim: WI-1;WI-2 ->
  active/<branch> (bookkeeping)`) as a claim, so old claim commits stay
  evidence. None is acted on as a batch.
- **Prompt.** The worker template loses its multi-row assignment slot and
  the operator notes about it; a one-row prompt renders as before apart
  from the opening sentence's batch clause.
- **Text.** `PROCESS_OPTIONS.md`'s "Multi-WI assignments" paragraph, which
  offered `--wi "WI-a;WI-b"`, is deleted; the kit README's `dispatch.py`
  and `lane.py` rows and the script headers state one item per lane.

**What to do.**

- **Before upgrading,** close or land by hand any parked lane whose claim
  directory holds several work items: after the upgrade it stops the run
  instead of resuming.
- **A forced change for any script or launcher of yours that passes a
  list** to `integrate.py claim --wi` or `agent_loop.py --wi`: it now fails.
  Claim and run each work item as its own lane.
- **Code of your own** that imported a retired name fails on the missing
  name: `agent_common.parse_wi_list` (now `parse_wi_id(value, source)`,
  returning the one id and refusing anything else, the claim's input check
  included),
  `agent_brief.assignment_block` and `worker_prompt`'s `assigned` argument,
  `kitlib.station.mechanical_close_order`, and
  `handback.open_claimed_specs` (now the one-spec predicate
  `claimed_spec_is_open`). `station.mechanical_close_subject` and
  `agent_common.claim_subject` take one `str` and raise `TypeError` on a
  list.
- If you planned on one owner sitting for several spine rows, plan one
  re-attestation window per spine row instead.
- No data migrates, no setting changes, and no registry schema changes.

**Kit-owned files — overwrite:** `scripts/dispatch.py`, `scripts/lane.py`,
`scripts/integrate.py`, `scripts/agent_loop.py`, `scripts/agent_common.py`,
`scripts/agent_brief.py`, `scripts/handback.py`, `scripts/kitlib/station.py`,
`scripts/kitlib/verdict.py`, `scripts/rendering/traj_panels.py`,
`prompts/worker.template.md` (kit-owned and not overridable, so no adopter
copy holds the slot; then regenerate `prompts/CATALOG.md`),
`PROCESS_OPTIONS.md` and `README.md`.

### The open-items page lists the stakeholder needs and stakeholders owing an act [since 3f4b989df]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Section 2 of `docs/open-items.html` ("Approval &
re-attestation") used to read only the SR-chain model, so a drifted or
unapproved stakeholder need or stakeholder reached the approval brief but
not the page, and the section printed its empty message. It now also reads
`baseline_snapshot.needs_owing`, the same detector the brief reads, with no
second filter.

- **Cards.** One card per row the detector reports, in its order, under the
  heading "Stakeholder needs and stakeholders owing an act". The card's pill
  is the detector's reason verbatim. A drifted row shows its moved cells
  before and after, and the rest of the row as collapsed context. A
  first-approval row (`Drafted`, or no `Status` cell) shows every cell
  whole and unclipped, because a first approval rules on all of its text.
- **Empty message.** It is printed only when no SR chain and no need or
  stakeholder owes, and it now also names the needs registry and
  `needs_owing` as checked.
- **Counts.** The header names the SR chains and the needs owing separately,
  and its drifted count includes the drifted needs.
- **Contracts.** IF-126 (the page's read of `baseline_snapshot`) now names
  `needs_owing`; IF-074 (the page) names the needs owing an act.

**What to do.**

- Regenerate the page (`python scripts/gen_open_items.py`). If any need or
  stakeholder owes an act in your repo, it gains a card, and `--check` reads
  the committed page as stale until you do.
- No data migrates, no setting changes, and no registry schema changes.

**Kit-owned files — overwrite:** `scripts/gen_open_items.py`,
`scripts/baseline_snapshot.py` (docstring only).

### Each act-ledger entry names the registries its act copied [since 37bcca3b8]

*(Anchored at the preceding commit; the change lands in the commit that follows
it.)*

**What changed.** Every new `[[act]]` entry in
`docs/archive/last_approved/acts.toml` carries `copied`: the sorted
repo-relative paths of the registries the act actually wrote (the needs file
by its `.toml` path, whichever carrier is live). A traced re-anchor that names
no row, an act mixing `--approves` on one registry with `--reattests` ids in
another, and a re-seed now each name every file they copied, which their
`approved` and `reattested` lists never said. A copied file is no evidence
that its rows were judged. `trace.py --strict-integrity`, and so the
pre-commit `registry-integrity` step, gains two refusals:

- a ledger in which an entry omits `copied` after an entry that carries it,
  or carries a `copied` that is not a non-empty, sorted list of distinct
  paths;
- an entry the commit being made adds (its `seq` absent from HEAD's ledger,
  and from MERGE_HEAD's during a merge) that lacks `copied` or names a path
  outside the snapshot's registry files.

**What to do.**

- **Overwrite** `scripts/baseline_snapshot.py` and
  `registries/last-approved-README.template.md`.
- Your existing entries are **legacy** entries: they stay exactly as they
  are, parse unchanged, and read as copy set unknown. Do not edit or backfill
  them, and never add `copied` to an entry by hand; your ledger gains
  `copied` at your next act.
- An act taken by a writer that has not been re-synced (in another clone or
  lane) and not yet committed is refused at its commit, and taking it again on
  top does not clear that: its entry stays in the ledger without `copied`.
  Abandon the unfinished act instead: restore the uncommitted ledger and
  snapshot copies to their committed state (`git checkout HEAD --
  docs/archive/last_approved/`, which resets both the index and the working
  tree for those paths), keep the live registry edits the act was authorised
  for, then take the act again with the re-synced `intake.py snapshot`.
  Committed legacy entries are never edited.
- No setting changes and no registry schema changes.


### Lanes reserve their registry ids on a shared id carrier [since 2f4ebb2a5]

*(Anchored at the preceding commit; the change lands in the commit that follows
it.)*

**What changed.** Parallel lanes no longer draw spine or off-spine registry
ids from their own copy of `docs/id-watermark`, where two lanes cut from
different trunk commits drew the same number. One shared ref,
`refs/heads/id-carrier`, holds the watermark for every space except WI, OI and
DP (those stay minted on the trunk). It exists from the first reservation.

- **The reserve verb.** `trace.py --reserve-ids WI-NNN SPACE=N[,SPACE=N...]`
  reserves N ids per space (1 to 50) for a work item the trunk's claim holds.
  Each range starts one above the larger of the carrier's mark and trunk's
  committed mark. It writes one carrier commit by compare-and-swap (a lost
  race refuses and writes nothing), then folds the carrier into the working
  `docs/id-watermark` for you to commit with the rows. Every refusal exits 1
  with one line and writes nothing.
- **The fold.** `trace.py --fold-ids` folds the carrier into the working
  watermark: each space's maximum mark, the union of the records, and the
  basis from the live ids. The carrier contributes its records and the marks
  they justify, never its other marks, so a lane cut before trunk minted a
  work item can commit the folded file. On a conflicted watermark it reads
  both sides, so a rebase or merge conflict on the file is resolved by it.
- **The record.** The watermark gains a line kind,
  `# reservation: <SPACE> <low>-<high> (<WI-NNN>)`. Every writer
  (`--bump-ids`, `--correct-mark`, the trunk mints through them) carries the
  records verbatim; a file with none renders exactly as before.
- **The hand-raise rule.** `trace.py --strict-integrity`, and so the
  pre-commit floor, admits a mark raised up to the highest record its own file
  names for that space, and refuses a committed record altered or deleted, the
  committed records read as the union over every parent.
- `--bump-ids` is no longer the lanes' spine minter; its live-id finding now
  points a lane at `--reserve-ids`.
- **The landing admits only reserved ids.** Both landing routes ask one
  check: the carrier-space ids a landing adds must each sit in a carrier
  record naming the landing's claimed work item. Both routes read "added" as
  the lane's own delta, its tip over its merge base with trunk, so an id
  trunk retired or another lane landed after the lane was cut never reads as
  one this lane adds, and a number the lane drafted that another lane landed
  first still does; a hand squash also judges what its staged tree adds over
  HEAD, since a conflict resolution can add an id the tip lacks. A landing
  that adds ids is refused before it lands when one is a retired number (a
  `docs/log.d/retired/<ID>.md` record in the landing tree or its parent names
  it, even inside the lane's own reservation), when one sits outside its own
  records (none, another work item's), when there is no carrier or no
  readable claim, or when its watermark carries a record that neither the
  carrier nor that base holds. A landing is also refused, whether it adds
  ids or not, when an id live in it is named by a retirement record it brings
  (a row live at the lane's base, retired with `retire.py` and authored again
  in the same lane); a retired id and live row already paired on trunk before
  the lane do not refuse it. A code-only landing passes with no reservation.
- **The landing lands the carrier's fold.** The merge slot treats a lane
  whose watermark lags the carrier as not merge-ready and refreshes it in the
  slot; the station refresh folds the carrier into the lane after merging
  trunk in, and settles a conflict on `docs/id-watermark` alone by the same
  fold (any other conflict still refuses). The dispatcher's refresh outside
  the slot asks the same readiness question, so a lane whose watermark lags
  the carrier is refreshed there, not inside the held slot.
- **The hand squash.** The pre-commit hook gains a `reserved-ids` step beside
  `held-status`. During a `git merge --squash` it refuses a staged watermark
  that lags the carrier, naming the remedy (`trace.py --fold-ids`, then
  `git add docs/id-watermark`, in the staged squash before the regeneration
  and the bar), and runs the landing check on the staged tree. Every other
  commit passes at once.
- **Keep or mint.** `PROCESS.md` §4 now states when a row whose meaning
  changed keeps its id (its spirit retained, keeping cheaper overall, and a
  cross-reference of every findable user of the id against the amended
  meaning) and when it mints instead; `prompts/spine-questions.md` §0 cites
  it. Text only: no check reads it.

**What to do.**

- **Overwrite** `scripts/trace.py`, `scripts/integrate.py`, `scripts/check.py`,
  `scripts/dispatch.py`, `scripts/plan_gate.py`, `scripts/retire.py`,
  `scripts/kitlib/git.py`, `scripts/bootstrap.py`,
  `scripts/kitlib/bootstrap_manifest.py`,
  `hooks/pre-commit`, `PROCESS.md`, `prompts/spine-questions.md` and
  `prompts/CATALOG.md`, and **add** `scripts/id_carrier.py` (kit-owned;
  `trace.py` imports it, so a repository without it can run no check). Two
  `scope: this-repo` skills changed too, only if you vendored them:
  `skills/coordinator-cycle/` (reserve before drafting, the fold in a rebase
  and in a hand squash) and `skills/byte-budget-guard/SKILL.md`.
- **A spine author's brief of your own** that has it count new ids up from
  the watermark or run `--bump-ids` now drafts from the ranges reserved for
  its turn instead, and stops and reports when it needs more.
- **A forced change for a repository running lanes.** Its lanes add registry
  ids only from reserved ranges: reserve before drafting, and fold in a hand
  squash before committing it. A lane open at upgrade reserves its counts and
  renumbers its drafted rows into the ranges before it lands, or its landing
  is refused.
- **A forced change for a repository without lanes, at one commit.** A
  `git merge --squash` of a branch no claim folder names (a feature branch,
  say) whose staged tree adds registry ids is now refused by the
  `reserved-ids` step, naming the claim it read: its work item cannot be read
  from a claim, so no reservation can admit the ids. Claim the branch's work
  item and reserve its ids before squashing it. Every other commit of such a
  repository is unaffected: without a carrier nothing is folded, and a commit
  that is not a squash is not judged.
- No existing file migrates: a watermark without records reads as before.
  No setting changes and no registry schema changes.

### The trunk mint skips amendments a lane already settled [since 25a7e4599]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The trunk mint (the merge slot's post-merge arm and
`intake.py sweep`, through one filter) stops filing an amendment
adjudication row for a row the merged range already settled: an act-ledger
entry the range added re-attests the row, and the row's approved and routed
traced cells at the range's end equal its copy under
`docs/archive/last_approved/` there. When a later act in the range copied
the row's registry without re-attesting the row, that copy could have
absorbed a routed traced change nobody judged (an unjudged approved-cell
change it could not, since the snapshot refuses to copy one), so the row then
also needs its routed traced cells to be the same at the range's two ends.
That guarantees equality at the ends, not that no routed cell moved in
between, and has one limit: a routed traced cell moved before the row's
re-attesting act and restored after it is re-anchored by the later act's
copy, as any traced refresh is, and the row settles. Which registries each act copied is read from the act ledger's
`copied` list, so the rule holds on a squashed landing, whose one commit
carries every act, as on an unsquashed one; an entry with no `copied`
(written before the ledger recorded it) counts as a later copy of every
registry. A row amended again after its act, or
amended with no act in the range, still mints, as does a row whose copy is
missing. An absent act ledger is no acts, so nothing is filtered. A ledger or
snapshot copy the tree lists but that cannot be read, or does not parse, now
refuses the mint by name; the merge stands. For a blob that cannot be read,
the recovery is a fetch, then `intake.py sweep --before <sha> --after <sha>`
over the same range; for a carrier fixed in a reviewed commit, it is that
sweep with `--after` at the fixing commit, since the same range re-reads the
same broken blob.

**What to do.** Nothing; no data migrates. A landing step of your own that
closed the redundant row "as already settled" can go; a row the filter
cannot prove settled (its routed traced cells moved across a range in which a
later act copied its registry) still mints, and is judged like any other.

**Kit-owned files — overwrite:** `scripts/intake.py`,
`scripts/acceptance_record.py`.

**Adopter-merged files:** none. No registry, setting or record format
changes.

### Test files name their test cases on the `Implements:` line [since dca41256c]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A test file now declares the test cases it runs on the same
`Implements:` line code uses, with the same token and opening rule: the token
opens its line, with nothing before it but whitespace, comment markers or
quotes. In a test file the rest of the line must be one or more `TC-<digits>`
ids separated by commas, with nothing else, for example
`Implements: TC-201, TC-202`.

Where it is read, under the declared `[paths] tests` root:

- **Python** (`test_*.py`, `*_test.py`): the module docstring, covering every
  test in the file, and the docstring of a test, covering that test. A test is
  a `test*` function at module scope or a `test*` method of a `Test*` class
  nested only in `Test*` classes; a def decorated `fixture` or `pytest.fixture`,
  called or not, is no test whatever its name. The two levels union, and a test
  repeating its module's id is no finding. A parametrized test's tag covers all
  its cases.
- **Any other stack:** a non-`.py` file whose extension is a back-link
  extension, where every line is read at file level.

`check_trajectory.py` prints four refusals, each naming file, line and shape: a
WARN, and an ERROR under `--strict`, so your gate refuses from `DevStg-Impl`,
the rung where `check.py` adds `--strict`.

- **Misplaced:** a declaration anywhere else under the tests root, in any other
  docstring or any comment of any `.py` file, `conftest.py` and fixture modules
  included. A string literal that is not a docstring is never a declaration, and
  a backtick-quoted token is a mention.
- **Malformed:** in a read position, a list that is not test-case ids only: an
  empty list, a trailing comma, a list wrapped onto the next line, an SN, SR or
  LLR id, or prose, `and` or a range after the ids. So is a read-position line
  where the token follows prose and a test-case id follows the token, the
  one-line docstring `"""Checks X. Implements: TC-12"""`. In a non-Python file a
  `/* Implements: TC-1 */` block comment is malformed too, because of its `*/`:
  use a line comment or give the tag its own line. In Python a comment tag is
  misplaced, so give the tag its own line in the module docstring or a test's
  docstring.
- **Unknown:** an id no live test-case row carries. A `-000` example id is not
  live; a Drafted row is, so a test may be tagged before its test case is
  approved.
- **Unreadable:** a file under the tests root that cannot be decoded as UTF-8 or
  parsed, refused by name rather than read as carrying no tags.

An untagged test file is no finding. With no tests root or no test-case registry
the check is vacuous. A tag can only add a finding, and source files are read
exactly as before.

**What to do (forced migration).** Overwrite the kit-owned files below and take
the PROCESS.md and AGENTS.md text. Then **tag your test files**: for each test
case whose `evidence` names a test file, add `Implements: TC-NNN` to that file's
module docstring; for each `file::test` node, add it to that test's docstring.
Nothing refuses an untagged test at this entry, but the review test set a later
entry ships refuses a test case with no tagged test, so tag before re-syncing
past it. Fix any misplaced or malformed tag the check now reports, including a
one-line docstring whose token follows prose. A deliberately unparseable fixture
module under your tests root is now refused as unreadable: move it out of the
root or change its suffix. No setting and no registry schema changes, and your
evidence cells stay as they are.

**Not in this entry:** the kit repository's own test-file tags (its migration
row), the derived review test set and its refusals, the strict-mark commit check
and `[bars] red_mark`, and the generated evidence column. Each is a later change.

**Kit-owned files — overwrite:** `scripts/gen_arch_map.py`,
`scripts/check_trajectory.py`, `scripts/trajectory_arch.py`.

**Adopter-merged files:** the `AGENTS.md` and PROCESS text.

### A minted adjudication row carries its authoring work item's tags [since de3838360]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The work-item row gains one cell, `AuthoringTags`, the
frontmatter key `authoring_tags`, after `Adopted`. It holds the `Workstream`
and `SafetyClass` values of the work items a minted first-approval or
amendment row was authored under, deduplicated, or nothing when no route named
one. The routing `SafetyClass` stays `adjudication` and `Workstream` stays
`process`.

The mint fills the cell by route:

- **The merge slot:** the closed row the merge names.
- **`intake.py sweep --merged ... --branch`:** the named rows, their tags
  unioned.
- **A range sweep with no `--merged`, with or without `--with-terminal`:**
  empty, since it knows no authoring item. Name a lane's rows with `--merged`
  to get its tags.

The hat composer reads a non-empty cell in place of the row's `Workstream` and
`SafetyClass`, never beside them, and an empty cell reads those two as before.
So a minted row's hat block now follows the authoring item, and a
`process`-keyed hat such as a first-run-adopter perspective can drop off a
minted sitting whose lane is not `process`-tagged. That is intended: both
adjudication routes now compose one hat set for one requirement. A row minted
from a closed adjudication row passes that row's cell on.

**What to do (no forced migration).** Overwrite the kit-owned files below. An
absent key reads as an empty cell, so the spec folder needs no edit, and rows
already minted keep today's widening: nothing backfills them. No setting
changes. Only a repo still carrying the retired legacy CSV adds `AuthoringTags`
after `Adopted`. If a roster of yours keys a hat on `process` or `adjudication`
to reach every minted sitting, read it again, since those sittings now widen by
the lane's own tags.

**Kit-owned files — overwrite:** `scripts/intake.py`, `scripts/hats.py`,
`scripts/wi_convert.py`, `scripts/plan_artifacts.py`,
`scripts/kitlib/registry.py`.

### A decomposition round's sitting brief asks a stopping-boundary line [since e73e49cf8]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A decomposition round's sitting brief now asks for one
`- STOPPING BOUNDARY` line per retained chain, beside the hat outcome lines,
including a round with no roster or no applicable hat. A combined sitting
carries it once, and now says under which section the verdict writes its
lines, a no-hats round included.

**What to do (no forced migration).** Overwrite the kit-owned files below. A
template override declaring `{hats}` gets the line, and one without the slot
composes unchanged. No setting or registry changes. A reader of your verdicts
needs no edit, since the line is no row ruling and no machine line. Verdicts
now owe the line, and a missing one is a finding for the verdict's review.

**Kit-owned files — overwrite:** `scripts/plan_briefs.py`,
`prompts/adjudicate-first-approval.template.md`,
`prompts/adjudicate-amendment.template.md`.

### Test-file tags and evidence cells are held equal [since fb2bb4e5a]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** `Implements:` tags in test files and `evidence` cells state
one fact, and `check_trajectory.py` now holds them equal. For each live test
case, a Drafted one included, the tags under the declared `[paths] tests` root
must equal the parts of its `evidence` cell under that root.

- **A part** is its file, or its file and test (`path::name`,
  `path::Class::name`) with any `[case]` suffix dropped. The cell is read as
  `trace.py` reads it, so `;` or whitespace between items changes nothing, and
  a parenthetical note is no part.
- **A file part** matches a file-level tag only: a Python module docstring, or
  any tag in another stack's file. **A test part** matches a tag on that test
  only.
- **A part outside the tests root** (a CI, inspection, review or text record) is
  outside the rule.

Each difference is one finding naming the test case and the node, a WARN, and an
ERROR under `--strict`, so your gate refuses from `DevStg-Impl`:

- **`<TC>: evidence without a tag: <node>`:** a part no tag declares.
- **`<TC>: tag without evidence: <node>`:** a tag no part names.

A file refused as unreadable keeps its one `unreadable` finding and adds none
here. With no tests root or no test-case registry the check is vacuous.

**It retires** when the evidence column is generated from the tags.

**What to do (forced migration).** Overwrite the kit-owned files below and
regenerate `docs/process.md` (§2.2). **Seed your tags by the seed rule before
re-syncing past this entry**, because a repository with evidence cells and no
tags reads one finding per part from `DevStg-Impl`. The seed rule:

- a file-only part becomes a tag in that file's module docstring;
- a `file::node` part becomes a tag in that test's docstring;
- a part naming a parametrized case seeds its test, since a test's tag covers
  all its cases;
- a test-case mention in free text is never a source.

Some parts have no tag form, so each reads a finding until its cell changes:

- a `path::node` in a non-Python file, which is read at file level, so it reads
  both findings: name the file whole;
- a part in a file type the reader does not read, or in a helper module, whose
  docstrings are refused as misplaced: name a test file instead;
- a part naming a test that no longer exists: point it at the test that
  verifies the case.

A test repeating its module's test case, no finding when the tags entry above
shipped, now needs its own evidence part: name the test beside the file, or
drop its tag.

`spine-authoring`'s in-lane reference changes with the check: a test case's
`Evidence` cell names a test only from the commit that writes that test and its
tag, and an intent row holds a parenthetical note until then. This replaces an
earlier entry's line that those cells name the tests the build will create. A
procedure or brief of your own that says so moves with it.

This is the one forced migration for test-file tags; no second one follows. No
setting and no schema changes.

**Kit-owned files — overwrite:** `scripts/check_trajectory.py`,
`scripts/trajectory_arch.py`,
`skills/spine-authoring/references/in-lane.md`. Two `scope: this-repo` skills
changed too, only if you vendored them: `skills/coordinator-cycle/` and
`skills/byte-budget-guard/SKILL.md`.

**Regenerated files:** `docs/process.md`.

**Adopter-merged files:** none.

### An owner-held step is an open item [since ee2b19b9e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A claimed work item's `needs` now counts as a citer of a
pending open item, beside a queued row's. An item only a claimed row cites
is a card on `docs/open-items.html` beside the row it holds, it is on the
status snapshot's open-items and Blocked lists, and `check_trajectory` no
longer reports it as uncited. A draft, deferred or closed citer still does
not count, and such an item stays the uncited-item error. The page, the
snapshot, the error and the open-items template's header say "queued or
claimed". The claim itself is unchanged: nothing reads an open item to keep,
drop or release one.

`process.md` §5, "Open items", now defines an open item as anything keeping a
row from building forward, not only an owner decision, and every site that
stated the narrower rule points there. A lane keeps its claim at a planned
owner-held step, one its Done-when names, only while the item is filed and
cited on trunk, so the partial close is no longer the only stop; the ban on
parking a lane by renaming its ref stands. A held-rung approval is never such a
step: the lane lands its text and the act is ruled on trunk. A routine push
files no item, and an act's item closes by the owner's ruling or a delegated
decision. The open-items template's header says that ruling a claimed citer
ticks the Done-when item naming the step.

The merge slot's intake mint now files that held act itself. An accepted
verdict in the merged range whose latest amendment ruling on a row is MEANING,
blessed or not, on a rung the approval dial holds, with the row differing from
its approved-snapshot copy and still at the text the verdict bound, yields one
queued owner row per registry and one pending open item naming the rows, their
verdicts and the act's command, in the mint's one commit, and those rows leave
the landing's amendment row. The item is the registry's because the act copies
a whole registry: its option (a) says to name any other row of that registry
still unanchored beside these. The command names no `--verdict`: the act is
the owner's, and the ledger's verdict marks a session's own CLARITY act. A row
edited after its sitting stays on the amendment row and is sat again. Every
other state writes nothing. On a non-TOML open-items registry the mint refuses
by name at a landing that owes an item and the merge stands: convert the registry with
`migrate_carrier.py`, removing the old carrier in that commit, then run
`intake.py sweep` over the range.

**What to do (no forced migration).** Overwrite the kit-owned files below and
regenerate `docs/open-items.html` and the status block. No setting, schema or
registry row changes. Your own `docs/requirements/open-items.toml` header is
yours: bring its placeholder, work-items-point and ruling paragraphs into
step with the template's, and file a pending item for each owner-held step your
rows hold today. A queued row you filed only to surface an item a claimed row also cites can now
close, once its `needs` edge is on the claimed row.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/check_trajectory.py`, `scripts/gen_open_items.py`,
`scripts/traj_status.py`, `scripts/bootstrap.py`, `scripts/intake.py`,
`scripts/acceptance_record.py`, `scripts/agent_common.py`,
`registries/open-items.template.toml`, `README.md`, `STATUS.template.md`,
`work/WI-000.template.md`, `prompts/adjudicate-disposition.template.md`,
`skills/spine-authoring/`. Three `scope: this-repo` skills changed too, only if
you vendored them: `skills/coordinator-cycle/`, `skills/session-protocol/` and
`skills/byte-budget-guard/SKILL.md`.

**Regenerated files:** `docs/process.md`, `docs/process-options.md`,
`prompts/CATALOG.md`.

### The review test set is derived from the row's SRs [since 08d6f535c]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A review bar's named tests are no longer typed by whoever asks
for the attestation. `integrate.py attest` and `review_brief.py review` lose
`--tests`, and `integrate.attest` loses its list. The row's `sr_refs` reach
every LLR naming them, both reach every test case verifying them, and the test
files whose `Implements:` lines name those cases are the set. `attest` derives
the set before any bar runs, runs `[bars] review` and then the files through
`[product] test`, records their digest in the unchanged `Bar-Green:` grammar,
and prints the set, the evidence listed beside it and any reported gaps. A
closed lane reads its closed copy.

The unattended loop's review bar now runs the set too, so **`[product] test` is
load-bearing there**: the loop used to pass no tests and never reached that
line, and a non-empty set with no `[product] test` is refused. The shipped
template declares the key. The step appends the set's paths and a `--basetemp=`
argument to that command, so the declared runner must accept both; a runner that
does not reds the review bar.

The answer is the set or one refusal, and the set never widens to the whole bar.
A row whose lane changed a path under `[paths] src` or `[paths] tests` since its
merge base with the declared trunk is refused when it names no SR, when any gap
stands (`partial`, naming each: an SR or an LLR no test case verifies, a case
whose evidence names a test no file tags, a case with no evidence or a missing
path), and when it reaches no tagged file with no gap (`empty`). A gap reaches
every LLR under the row's SRs, so a row building one LLR waits for its
siblings' failing tests. A row touching no code reports its gaps and may be
empty: an empty set runs `[bars] review` alone, and the brief says why it has no
test command. An input that cannot be read refuses as `malformed`, naming it.
The render refuses a record for another set, naming both digests, and refuses a
derivation refusal with that text whole, the reviewed commit and the attest step.
At the loop's draw a refusal takes the
existing red route: no round, rework naming it, counted by `[build]
red_rounds_max`.

**What to do (no forced migration while your `[product] test` runner accepts
appended paths and `--basetemp=`).** A runner that rejects either is forced to
migrate: every code-touching row's review bar is red, and the unattended loop
closes such a row partial at its red cap. Declare a command that accepts both
before you take this entry. Otherwise no data, key or record format migrates.
The entry "Test files name their test cases on the `Implements:` line" is the
precondition: until your test files are tagged, every code row is refused as
partial. Name the SRs on each row that touches code. An open lane re-attests
once, since a record made from a hand list digests another set; it fails closed
and nothing else is owed. Stop typing `--tests` in your own scripts and notes.

**Kit-owned files — overwrite:** `scripts/review_set.py` (new),
`scripts/integrate.py`, `scripts/agent_loop.py`, `scripts/review_brief.py`,
`scripts/gen_arch_map.py`, `scripts/spine_carrier.py`,
`scripts/kitlib/spine.py`, `scripts/kitlib/bootstrap_manifest.py`,
`stack.ini.template` (comments only). One `scope: this-repo` skill changed too,
only if you vendored it: `skills/coordinator-cycle/`.

### A parked lane whose claimed row reads blocked is not resumed [since 36476624e]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** The unattended dispatcher's parked-lane resume now leaves out
a claimed lane whose row reads `blocked` in the shared schedule, the open-item
hold the scheduler already derives. Such a lane draws no worker and keeps its
claim, and the tick goes on to claim the next ready row; it is not a stall.
Before, a lane holding a row that cites a pending open item was relaunched
first, against the worker brief's "no worker assignment" for a held row. A
parked lane whose row reads anything else resumes as before, a lane citing a
ruled item included. Once the item is ruled the row stops reading `blocked`
and the next run resumes the lane.

**What to do (no forced migration).** Overwrite the kit-owned file below. No
setting, schema, registry row or record format changes. A lane you held by
filing and citing a pending open item now stays parked on the unattended route
until the item is ruled.

**Kit-owned files — overwrite:** `scripts/dispatch.py`.

### A red mark is attested before the code, removed by it, and never landed [since f24a68ca2]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** A lane proves a new test's red-before with a strict
expected-failure mark, declared once as `[bars] red_mark` beside `[bars]
review`. The tests go in under the mark through `integrate.py attest`, whose
green review bar is then their red-before, and the code commit removes the
marks. A file's count of the mark is taken from its bytes with ASCII
whitespace removed, so a formatter-wrapped mark counts. A test file is one
the review set reads as a test file: under `[paths] tests`, with no part
led by a dot or `__pycache__`, and of a test-file type. So the declaration
and a document quoting the mark are never counted, even with `tests = .`.

- **`attest`'s mark check.** Before any bar runs, `attest` compares each test
  file's count in the staged tree with its count at the lane's last review
  record (the newest verified `review` attestation since the lane's base, else
  the base itself). A raised count needs the round's derived test set to name
  the file. A lowered count on a file still present needs that record, over
  the same test set, and the set naming the file; otherwise the refusal names
  the file and the failed condition. A file gone from the staged tree is not
  judged. A range or tree git cannot read refuses, naming the read. Every
  refusal leaves the branch and the index as they were.
- **The refresh's landing arm.** On the tree it bars, before either refresh
  bar (`landing` and `no-bar`), the refresh refuses a tests root holding the
  mark, naming each file and its count. The way out is the code commit that
  removes the marks, or a quarantine. A tree with no marks refreshes as
  before. This repository's coordinator hand squash, which runs no
  refresh, runs the same arm on its staged tree (the `coordinator-cycle`
  recipes, §3).
- **The required key.** `[bars] red_mark` has no default and no fallback key.
  An absent `docs/stack.ini`, one that does not parse, an absent section or
  key, or an empty value refuses `attest` and the refresh alike, naming
  `docs/stack.ini [bars] red_mark` and the cause; when `[bars] review` is
  undeclared too, `attest` names both. `check_test_first.py` and `[checks]
  test_first_since` are unchanged.

**What to do (forced migration, OI-120 Q2 (a)).**

1. Add `[bars] red_mark` to `docs/stack.ini`, with the Python reference
   `pytest.mark.xfail(strict=True, raises=(AssertionError,
   pytest.fail.Exception))` (no `@`, so a `pytest.param(..., marks=...)` mark
   counts too) or your stack's form, as the template's comment states it.
   Without it, `attest` and the refresh refuse, naming the key. There is no
   default. Declare it even if you never mark a test.
2. Search your test root for the declared text, ignoring whitespace (a
   formatter-wrapped mark counts). A file that already carries it must lose
   it before your next landing refresh.
3. In-flight lanes carry the key only after a rebase or refresh onto the
   trunk that has it. Until then their `attest` refuses.

**Kit-owned files — overwrite:** `scripts/integrate.py`,
`scripts/kitlib/red_mark.py` (new), `scripts/review_set.py`,
`scripts/kitlib/git.py`, `scripts/kitlib/verdict.py`,
`scripts/kitlib/spine.py`, `scripts/kitlib/bootstrap_manifest.py`,
`scripts/gen_arch_map.py`, `stack.ini.template`, `PROCESS.md`. Two
`scope: this-repo` skills changed
too, only if you vendored them: `skills/coordinator-cycle/` and
`skills/byte-budget-guard/SKILL.md`.

**Regenerated files:** `docs/process.md`.

### The commit checks and the expected-failure marker are renamed and re-homed [since 3e7a3a6ee]

*(Anchored at the preceding commit: the change lands in the commit after it.)*

**What changed.** Three declared settings have new names, and one of them a
new file. Nothing about what they do changed.

- **`[bars] review` becomes two declarations.** It held a shell line, but
  what it declared was policy: which set of checks a commit on a lane must
  pass. `docs/process.toml` now says which, by name, as `[required-checks]
  commit`, and `docs/stack.ini` says how this stack runs it, as a line of that
  name under `[check-suites]`. `integrate.py record-checks` runs the named suite
  exactly as it ran the old line, then the row's derived review tests.
- **`[bars] red_mark` is `[product] expected_failure_marker`.** It is the
  text your test framework uses to mark a test that is expected to fail, so
  it sits beside `[product] test`. `record-checks` and the refresh count it
  as before.
- **`[build] red_rounds_max` is `[build]
  stop_lane_after_consecutive_commit_check_failures`.** It was never a count
  of review rounds: it is the number of consecutive build rounds whose commit
  checks fail before the worker stops and the dispatcher closes the lane
  partial. Value, default (3) and refusals are unchanged.
- **The old names are refused, never read.** A `[bars]` section is ignored;
  when it still declares `review` or `red_mark` and the new value is absent,
  the refusal says so. A `[build] red_rounds_max` still declared is refused
  at the loop's preflight and before a lane is claimed, naming the new key:
  read as absent, it would silently restore the shipped 3.
- **The words in the prose and the messages follow.** "Commit bar" and
  "review bar" read "commit checks", "landing bar" reads "landing checks",
  "gate bar" reads "gate checks", and "red mark" reads "expected-failure
  marker". The record of a passing run is renamed by the vocabulary entry
  below, anchored at the same commit: the trailer `Bar-Green: ... bar=review`
  is `Checks-Passed: ... checks=commit`, `attest --bar review` is
  `record-checks --checks commit`, and the session log's `# bar-red:` header
  is `# checks-failed:`.

**What to do (forced migration).** `docs/stack.ini` is yours, so these are
hand edits; `record-checks` and the refresh refuse until they are made.

1. In `docs/stack.ini`, move the marker: delete `red_mark = ...` from
   `[bars]` and add `expected_failure_marker = ...` with the same value under
   `[product]`.
2. In `docs/stack.ini`, replace what is left of `[bars]` with a
   `[check-suites]` section, and give your old `review` line a name there.
   The shipped name is `smoke`:
   `smoke = python scripts/check.py --jobs 0 --tier smoke`.
3. In `docs/process.toml`, add `[required-checks]` with `commit = "smoke"`
   (or the name you chose). A name `[check-suites]` does not declare is
   refused, naming both files.
4. In `docs/process.toml`, rename `red_rounds_max` under `[build]` if you
   declared it. An absent key needs nothing.
5. In-flight lanes carry the new declarations only after a rebase or refresh
   onto the trunk that has them. Until then their `record-checks` refuses.

**Kit-owned files — overwrite:** `scripts/kitlib/expected_failure.py`,
`scripts/kitlib/config.py`, `scripts/integrate.py`, `scripts/agent_loop.py`,
`scripts/dispatch.py`, `scripts/agent_common.py`, `scripts/review_brief.py`,
`scripts/review_set.py`, `scripts/check.py`, `scripts/check_trajectory.py`,
`scripts/gen_arch_map.py`, `scripts/kitlib/spine.py`,
`scripts/kitlib/stage.py`, `scripts/kitlib/verdict.py`,
`scripts/rendering/traj_panels.py`, `hooks/pre-commit`,
`prompts/worker.template.md`, `specs/README.template.md`,
`stack.ini.template`, `process.toml.template`, `PROCESS.md`,
`PROCESS_OPTIONS.md`, `README.md`, `GLOSSARY.md` (it gains a Checks section
defining these terms). Three `scope: this-repo` skills changed
too, only if you vendored them: `skills/coordinator-cycle/`,
`skills/session-protocol/SKILL.md` and `skills/byte-budget-guard/SKILL.md`.

**Regenerated files:** `docs/process.md`, `PROJECT_STATE.html`.

### Spine rebuilds have a scoped route alongside full kit upgrades [since 3e7a3a6ee]

*(Anchored at the preceding commit: the change lands after it.)*

**What changed.** §0 separates full-kit migration from reassessing a project's
needs and rebuilding its traced design. §0.1 provides the short route, including
partial-tooling provenance, staged check integration under owner authority,
parent-first acceptance, reconciliation and an implementation handoff. It does
not change approval policy, checker behavior or the full-upgrade procedure.

**What to do.** Refresh the `downstream-resync` skill and generated skill index;
read §0 from the target kit when choosing scope. No registry conversion is
required by this documentation change. A partial spine resync keeps the previous
whole-kit stamp and records its selected tooling separately.

### First-day and conversion fixes: what thirteen adoptions and a fresh scaffold ran into [since 3e7a3a6ee]

*(Anchored at the preceding commit: the changes land after it.)*

**What changed.** Fixes to what a fresh scaffold and thirteen conversions hit.
No setting is renamed; each fix is in a script or template.

- **Contract headers are read in each language's own comments.** `//`, `//!`,
  `///`, `/* */` and `/** */` in Rust, TS/JS, Go and C#; `#` and `<# #>` in
  PowerShell; `REM` and `::` in `.cmd` files (below an optional `@echo off`). A
  UTF-8 BOM no longer hides a header. Owners that read as "declares nothing"
  may now declare their seams, so a "declared, not stated" finding can appear
  where a contract body is missing. `.gd` files count as source modules and
  test files.
- **Advisories fold while no stakeholder is Approved with a Party.** Trace's
  stakeholder-reach advisories print one count line, and the `assumption-gate`
  step (gate off) prints one count line for its reach-caused advisories and
  still lists every other finding. With the gate on, every failure is listed.
- **`check_trajectory` counts what it could not check.** One warn line gives
  the IF rows its contract-body gate passed unchecked (`[arch-map] mode =
  files`, or an external-owned row with no far side in the tree).
- **`check_docs` ignores the kit's generated reports** (`docs/test/report.md`,
  `perf-report.md`, `stub-report.md`) by default; your own `--ignore` for them
  can go.
- **`trace.py`.** `--strict-schema` without `--strict` still exits 0; its
  summary line now says the findings are reported and do not fail the run.
  `--no-placeholders` no longer reports `SN-000` from the needs template's
  header comment.
- **Setup wording.** Docs and the hooks-off refusal say `bash scripts/setup.sh`
  (`sh` fails under dash and leaves hooks off). Setup, dev-setup and bootstrap
  all point at the plain `python scripts/check.py` run with no `--stage`.
- **`trunk_step.py --regen` writes `docs/okf/`** on a repo that has registries
  but no bundle, so the regeneration and the commit check agree: commit the
  bundle, or set `[checks] okf_export = false`. The README template names the
  commands to run after editing a registry.
- **Bootstrap and installs.** Bootstrap no longer writes `pytest.ini` beside a
  `pyproject.toml` that configures pytest (an existing `pytest.ini` is
  untouched; add the smoke/full/release markers to pyproject to use
  `check.py --tier`). `setup.sh`, `setup.ps1` and the CI template run `pip
  install -e .` only when `pyproject.toml` declares `[project]` or
  `[build-system]`, else install from `requirements.txt`.
- **Quieter hook, smaller default.** The pre-commit hook no longer prints "No
  checks defined at stage all." New scaffolds' dev-setup declares only the
  `code` role.
- **The examples, and converted rows.** The README template tells a new
  project to delete the example rows (`-000`) and the example diagram when
  it accepts its first chain, since the checks refuse them from
  `DevStg-Tests` and `DevStg-Impl`. `ADOPTING.md` §4 and the spine-authoring
  skill say a converted row keeps its status only while it keeps its
  meaning; `migrate_carrier.py` still converts the carrier only.

**What to do.** Nothing is required of an adopter. The scripts and templates
above are taken wholesale. Two files are copied once at scaffold and are not
re-synced: the CI workflow and dev-setup. To take their fixes by hand, add
`fetch-depth: 0` to the checkout step of `.github/workflows/check.yml`, and add
the guarded install step (with `shell: bash`).

### Live component rows carry a derivation record [since 3e7a3a6ee]

*(Anchored at the preceding commit: the change lands after it.)*

**What changed.** A component partition records how it was chosen, in
`docs/requirements/components.toml` (SR-165). The component tier gains eight
flat cells. One row per partition holds the record: `candidates` (best first),
`objective` (`minimize|maximize <metric>`), `constraints` (`<constraint>:
<violators>` or the single entry `none`), `scores` (`<candidate>=<number>`, one
each), `selected`, `ruling` (who ruled, when, where recorded) and an optional
`override` (`<selected>: <reason>`). The partition's other rows carry only
`derivation`, the holding row's id. `check_trajectory.py`'s component pass
reports a live row whose record is absent, incomplete, malformed or
inconsistent, a WARN plain and an ERROR under `--strict`. It recomputes the
ranking from the record's own cells, and a selection the scores do not rank
first needs the `override` naming it. The `-000` row is vacuous, and a project
with no live component row hears nothing.

**What to do (forced migration).** While `[checks] components_check` is on (the
default), every live CMP row needs a record or a `derivation`, or your strict
run fails from this entry. Before re-syncing past it, write one record per
partition from the ruling that adopted it, in a reviewed commit: the record is a
fact about your own partition, not something to fill in bulk. The new cells are
approved content, so on an `Approved` row the commit also carries your approval
act (`intake.py snapshot --reattests <CMP ids>`). A partition nobody ever ruled
cannot have an honest record: set `[checks] components_check = false` in
`docs/process.toml` until one is ruled. That switch turns off the whole
component pass, the top-view bound and cross-component seam rule included, as it
always has.

**Kit-owned files — overwrite:** `scripts/trajectory_arch.py`,
`scripts/kitlib/spine.py`, `scripts/spine_carrier.py`,
`scripts/migrate_carrier.py`, together: the schema and the reader name the same
eight cells.

**Regenerated files:** `docs/process-options.md`.

**Adopter-merged files:** `docs/requirements/components.toml`, where your rows
gain the cells; `registries/components.template.toml`'s `-000` row shows each one.

### The kit's vocabulary is one word for one thing, and a migrator rewrites what a repository stores [since 3e7a3a6ee]

*(Anchored at the preceding commit: the change lands after it.)*

**What changed.** The kit's words were unified, so that one word names one
thing. `GLOSSARY.md` defines each one. The core scripts read only the current
spellings, with no reader of an earlier one, so a repository that still stores
an earlier spelling reads as if the value were absent. A new script,
`scripts/migrate_vocabulary.py`, rewrites the stored values in place. It is the
one home for the earlier spellings, and `check_vocab.py` reports each value it
still owes: a WARN, and an ERROR from `DevStg-Impl` on. Messages say passed
and failed where they said green and red, so check any script of yours that
matches the kit's output.

The scripts also stop reading the spellings older than this vocabulary: the
`G1`-`G3` and `DevBar-*` tags as a `check.py` stage value, in a `[step:*]
gates =` list and in a work item's `checks_stage`; the flag `--stage-cleared`;
the dial's 0-4 value and its key `human_ratification_through`; and the
`gate-policy` word where no dial is declared. The migrator rewrites the ones a
repository stores.

The renames, by thing:

| The thing | Was | Is |
|---|---|---|
| The role holding the reserved acts | owner, human | operator |
| A rung's holder; escalation | `owner-held`, `owner-ruled`, `human-held`, `HUMAN-HELD`; `NEEDS-HUMAN`, `PAGE-HUMAN`, `page-human`, `EXIT_NEEDS_HUMAN` (7) | `operator-held`, `operator-ruled`, `operator-held`, `OPERATOR-HELD`; `NEEDS-OPERATOR`, `PAGE-OPERATOR`, `page-operator`, `EXIT_NEEDS_OPERATOR` (still 7) |
| The act that takes a row as agreed | approve, attest, re-attest; first approval | accept, re-accept; first acceptance |
| A row's status once taken | `Approved` | `Accepted` |
| The acceptance record | `docs/archive/last_approved/`; ledger keys `approved`, `reattested` | `docs/archive/last_accepted/`; `accepted`, `reaccepted` |
| The dial and its table | `[attestation] human_approval_through` | `[authority] operator_accepts_through` |
| Push authority | `push = "human"` | `push = "operator"`: a session the operator delegated to may push, where `"human"` excluded even an attended one |
| A delegated decision's verdict | `owner = "confirmed"` / `"overruled"` | `operator = …` |
| The requirement's method field; the method resting on someone's word | `verification`; `Attest` | `verification_method`; `Vouch` |
| The operator's notes file | `OWNER_SCRATCHPAD.md` | `OPERATOR_SCRATCHPAD.md` |
| The status file's asks | `Needs <human>` | `Needs <operator>` |
| Work-item front matter | `safety_class = "attestation"`; `brief = "first-approval"`; `bar = "DevStg-…"` | `"acceptance"`; `"first-acceptance"`; `checks_stage = "DevStg-…"` |
| Brief kinds in `[adjudicator] retain_for` | `"first-approval"`, `"red-tc"` | `"first-acceptance"`, `"evidence-gap"` |
| A verdict binding's outcome (`docs/reviews/**/*.requested`) | `outcome = accepted` | `outcome = recorded` |
| The adjudicator's ruling on a first acceptance | `APPROVE`, `- [APPROVE]`, `OUTCOME: APPROVE` | `ACCEPT`, `- [ACCEPT]`, `OUTCOME: ACCEPT`. A review verdict keeps `APPROVE` |
| Acceptance flags and check steps | `intake.py snapshot --approves`, `--reattests`; `trace.py --approve`, `--mint-approval-brief`, `--approval-immutable`; steps `approval-fresh`, `approval-immutable` | `--accepts`, `--reaccepts`; `trace.py --accept`, `--mint-acceptance-brief`, `--acceptance-immutable`; `acceptance-fresh`, `acceptance-immutable` |
| The passed-checks record (a commit trailer) | `Bar-Green: … bar=<review\|landing\|no-bar>`; `integrate.py attest --bar review` | `Checks-Passed: … checks=<commit\|landing\|none>`; `integrate.py record-checks --checks commit` |
| The failed-checks record (a session log's headers) | `# bar-red:`, `# bar-summary:`; log phase `ATTEST`, labels `ATTEST GREEN`/`ATTEST RED` | `# checks-failed:`, `# checks-summary:`; `CHECKS`, `CHECKS PASSED`/`CHECKS FAILED` |
| The commit-check failure cap's exit label | `RED-CAP` | `CHECK-FAILURE-CAP` |
| A test case not accepted though its work is done | red TC; census lines `red TC …` | evidence gap; `evidence gap …` |
| The commit-check settings reader | `kitlib/red_mark.py`: `Bars` (`review`, `red_mark`), `read_bars`; `kconfig.red_rounds_max()` | `kitlib/expected_failure.py`: `CommitCheckSettings` (`commit_checks`, `marker`), `read_commit_check_settings`; `commit_check_failure_cap()` |
| Prompt slots and keys | `{{OWNER_PROMPT}}`; `{approval_act}`, `{approves_rows}`; `--prompt-map` keys `ADJUDICATE-FIRST-APPROVAL`, `ADJUDICATE-RED-TC` | `{{OPERATOR_PROMPT}}`; `{acceptance_act}`, `{accepts_rows}`; `ADJUDICATE-FIRST-ACCEPTANCE`, `ADJUDICATE-EVIDENCE-GAP` |
| A `[step:*]` section's stage in `docs/stack.ini` | `gates = <list>` | `from-stage = <stage>`: `DevStg-Needs` when the list names the requirements stage (`G1`, `DevBar-Reqs` or `DevStg-Reqs`), else `DevStg-Impl` |
| The dial's earliest key; its value before stages | `human_ratification_through`; `0`-`4` | `operator_accepts_through`; `0` `"DevStg-Below"`, `1` `"DevStg-Boundary"`, `2` `"DevStg-Arch"`, `3` `"DevStg-LLReqs"`, `4` `"DevStg-Release"` |
| The commit-check failure cap's key | `[build] red_rounds_max` | `[build] stop_lane_after_consecutive_commit_check_failures` |
| A `check.py --stage` (or `--gate`) value | `G1`, `DevBar-Reqs`; `G2`, `G3`, `DevBar-Tests`, `DevBar-Release` | `DevStg-Reqs`; `DevStg-Impl` |
| The flag for the stage | `--stage-cleared` | `--stage` (`--gate` stays) |

"Bar" is gone from live names. A run of checks is the commit checks, the
landing checks or the gate checks; a stage is a stage; a threshold is a
minimum, standard or limit. A run of checks passes or fails, never goes red or
green. "Owner" keeps its other senses: an interface row's `owner` key, a lock's
holder, a rule's single home. "Human" stays in prose that says a person is
meant.

**What to do (forced migration).** In §1.3's order, with these additions.

1. **Before the re-sync, leave no amendment awaiting its act.** The migrator
   writes each copy in the acceptance record equal to its live registry, so it
   absorbs whatever differs, not only the vocabulary. Accept or withdraw every
   pending amendment first. Rewording your accepted rows into the new
   vocabulary is the exception. Do it before the migrator runs, so that it
   absorbs that rewording and names each cell.
2. **Fold first, then migrate.** `bootstrap.py --migrate-config` folds a
   one-word `docs/push-policy` as it reads (§1.3 step 1). The migrator then
   respells the value.
3. **Run the migrator straight after taking the kit's scripts**, and before
   any kit command that writes. Until it runs, the scripts read every
   `Approved` row as never accepted, and `intake.py snapshot` would write an
   act for all of them. Run `python scripts/migrate_vocabulary.py --check`,
   then `python scripts/migrate_vocabulary.py`. Read each line it prints. An
   `absorbs` line names an accepted cell that differed from the record, and
   each one should be wording you meant. A `NOT rewritten` line (exit 1) names
   a file it could not prove safe, or both spellings present: merge by hand,
   then run it again. A second run finds nothing to do.
4. **The hook refuses the migration commit**, whatever is done. The record
   changes directory, so every ledger entry reads as new, and its copies are
   written in the same commit as the rows. The operator commits it with the
   hook bypassed (`git commit --no-verify`). Then run `scripts/check.py` and
   `python scripts/trace.py --strict` on the committed tree; both must pass.
5. **Move `[checks] test_first_since`** in `docs/process.toml` to the
   migration commit. History before it stores `Approved`, which the current
   reader does not read, so every requirement accepted before the cut reads as
   accepted at the cut, inexactly, and `check_test_first` warns that it
   cannot be read. Moving the start leaves those requirements out of scope.
   The cost: those judged since the old start are no longer judged.
6. **Delete what a copy-over leaves beside its successor**:
   `scripts/kitlib/red_mark.py`, `prompts/adjudicate-red-tc.template.md`,
   `prompts/adjudicate-first-approval.template.md`, and, if you vendored them,
   `registries/last-approved-README.template.md` and
   `OWNER_SCRATCHPAD.template.md`.
7. **Change by hand what is yours**: your prompt overrides (the slots and
   keys above), your own scripts, CI and hooks that type a renamed command,
   flag, exit label or import, and your prose. Use the table; the glossary's
   entries for **operator** and **accept** say which senses of "owner",
   "human" and "accept" stay. `check.py` refuses a retired tag as a stage
   value and the flag `--stage-cleared`; the migrator cannot reach your CI, so
   change it by the table.
8. **Lanes in flight.** No reader of the earlier trailer or headers is kept.
   A lane cut before the re-sync records its commit checks once more, and its
   failure count restarts. If its tip is a refresh commit in the earlier form,
   drop that commit before refreshing, or `docs/log.md` conflicts. Landing or
   closing lanes before the re-sync avoids all three.
9. **Observations read due.** A recorded observation's digest covers the
   row's `status`, so each observed case reads due at its next checkpoint.
   That is correct: the digest records what was judged, so do not recompute it.

What the migrator does not touch: dated records (`docs/log.md`, archived
reviews, handoffs) keep their words, except that Markdown links into the
moved record are re-based (the link target only). Commit messages are
history; an old trailer is simply not read.

**Kit-owned files — overwrite:** every script under `scripts/` and
`scripts/kitlib/`, `hooks/`, `prompts/`, `skills/`, the templates and
`PROCESS.md`, `PROCESS_OPTIONS.md`, `GLOSSARY.md`, `README.md`. The change
touches most of them, so take the kit wholesale, then apply step 6.
`scripts/migrate_vocabulary.py` is new.

**Regenerated files:** `docs/process.md`, `docs/process-options.md`,
`prompts/CATALOG.md`, `skills/INDEX.csv`, `docs/open-items.html`,
`PROJECT_STATE.html`, `docs/stage`.

**Adopter-merged files:** `docs/process.toml` and the registries (rewritten
by the migrator), `docs/archive/last_accepted/` (moved by it), your prompt
overrides and `docs/stack.ini` (by hand, if they name a renamed key;
`docs/stack.ini` is rewritten by the migrator where a `[step:*]` holds
`gates =`).

### An accepted automated test case needs a test declaring it [since b696b6c36]

*(Anchored at the preceding commit: the change lands after it.)*

**What changed.** `check_trajectory.py`'s test-file tag rule gains one
finding. A test case whose `status` is `Accepted` or `Founded` and whose
`automated` cell reads `Yes` (stripped, in any case) must be named by at least
one `Implements:` tag under the declared `[paths] tests` root. One that no tag
names reads **`<TC>: no test declares it`**, whatever its `evidence` cell
holds: a note, nothing, a file or test part, a CI or document path outside the
tests root, or a path your tree lacks. It takes the earlier tag findings'
severity: a WARN, and an ERROR under `--strict`, so `check.py` refuses with it
from `DevStg-Impl`, and with it CI, `[bars] review` and the landing checks; a
plain commit's hook stays a WARN.

Not held: a `Drafted` case; a case whose `automated` is `No`, blank, absent or
another word; a `-000` row; and a case with a part in a file refused as
`unreadable`, whose own finding stands. With no tests root or no test-case
registry the rule is vacuous. A tag declares a test and says nothing of its
result, so a tagged test that still fails is clean here.

`trace.py`'s `Automated=Yes` schema message now asks for the test whose
`Implements:` line declares the case, or `Automated=No` for a procedure,
where it offered a script path or a procedure link.

**The sequence.** Nothing new decides the severity: each checkpoint is the
existing `--strict` choice.

- A lane in its ordinary order never meets the finding. The intent row is
  `Drafted` with an `(owed by the tests commit)` note, the tests commit adds the
  tag and the part, and the case is tagged before its act accepts it.
- Below `DevStg-Impl`, a case accepted before its test warns from `check.py`
  and the hook, and the exit code is unchanged.
- The commit accepting your last `Drafted` case still commits (the hook
  warns), and `docs/stage` then reads `DevStg-Impl`.
- From `DevStg-Impl`, each accepted automated case with no tag is an ERROR, and
  the reading is repo-wide: a lane cannot go green by tagging only its own
  cases. A row's `checks_stage` key is no way round it.
- Once a tagged test lands, failing or not, the case is clean.

**What to do (forced migration).** The test-file tag entries above said no
second migration would follow; this one does. Take the kit files, run
`scripts/check_trajectory.py` on your tree, and settle each case a `no test
declares it` line names:

- **An automated case:** tag a test that runs it (`Implements: TC-###` in the
  test's docstring or its module's) and name that test in `evidence`. A tagged
  failing test clears the finding; whether it passes stays the harness's
  answer.
- **A procedure a person carries out** (an Analysis, Inspection,
  Demonstration or Manual case, or reading a CI result): set
  `automated = "No"`. `automated` is a traced cell, so the change re-accepts
  nothing. The case then reads as an observation case: `trace.py` advises
  declaring its `inputs` and `max_age`, and the release checklist lists it.

If you are at `DevStg-Impl` or later, take `process.md` §4's test-first order
up front: the first work at that rung lands a failing test, with its tag and
`evidence` part, for every accepted automated case. A phased repository meets
the ERROR when its last phase reaches `DevStg-Impl`, since `docs/stage` is the
minimum over the phases. `[checks] trajectory_check = false` still turns the
whole check off. No setting and no schema changes.

**Kit-owned files — overwrite:** `scripts/trajectory_arch.py`,
`scripts/check_trajectory.py`, `scripts/trace.py`, `PROCESS.md`.

**Regenerated files:** `docs/process.md`.

**Adopter-merged files:** `docs/test/test-cases.toml`, where a case's
`evidence` names the newly tagged test or a procedure case's `automated` cell
becomes `No`; and the test files under `[paths] tests` that gain an
`Implements:` tag.

### dev-setup reports the GitHub CLI and offers it, as an optional tool [since b696b6c36]

*(Anchored at the preceding commit: the change lands after it.)*

**What changed.** `scripts/dev-setup.template.sh` and
`scripts/dev-setup.template.ps1` report the GitHub CLI, `gh`, on one line
marked optional: `[ok]`, or `[missing]` with the platform's install command
(`winget install --id GitHub.cli` on Windows, Git Bash included; `brew install
gh` on macOS; the distribution's `gh` package or GitHub's apt repository on
Linux) and the sign-in step, `gh auth login`. A missing `gh` is left out of
the "component(s) missing" total and never changes an exit status.

- **The offer.** The install tiers (`--baseline`/`-Baseline` and
  `--full`/`-Full`) offer `gh` at an interactive terminal only, through a
  package manager already on the machine: winget on Windows; Homebrew on
  macOS; apt-get, then dnf, then Homebrew on Linux. Only an answer beginning
  `y` or `Y` runs it. With no such package manager they print the manual
  command and ask nothing, and a failed install prints a warning. Nothing is
  downloaded or piped into a shell.
- **The bare run** (`--for-run`/`-ForRun`) reports the line and offers
  nothing for it.
- **`report` / `Report`** take an optional fourth argument (`optional` in
  `.sh`, `-Optional` in `.ps1`) that leaves an item out of the missing count.

The `.cmd` and `.command` launchers are unchanged.

**What to do.** Nothing is forced. dev-setup is copied once at scaffold and
not re-synced, so a repository scaffolded earlier keeps its own copy and
reports nothing about `gh`. To take the offer, copy the template's `GitHub
CLI` block, its report line and `offer_gh` (or `$GhInstall`, `$GhHint`, its
report line and `OfferGh`), with the `report`/`Report` change, into your
dev-setup, or re-copy the template and re-apply your EDIT block. A project
that is not on GitHub can leave it out.

**Kit-owned files — overwrite:** none; dev-setup is the adopter's after
scaffold.

**Adopter-merged files:** `scripts/dev-setup.sh` and `scripts/dev-setup.ps1`,
by hand, only if you want the offer.

### A ruled open item's action is planned, done or handed on, and a report names the ones it is not [since b696b6c36]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Ruling an open item takes it off `docs/open-items.html`, so
what the ruling asked for lives on only where something names the item. The
open-items registry gains an optional cell, `follow_up`, and a report reads
it: `scripts/gen_open_items.py --ruled-cover` prints one WARN line for each
`ruled` item that has none of these:

- a work item in an open directory (draft, queued, active, deferred) or in
  `complete/` whose text names it;
- a later open item (one with a higher number) that names it and is
  `pending`, or is `ruled` and itself carried;
- a `follow_up` cell saying what carried the ruling out (a commit, a log
  entry), or `none — <why>` where the ruling asked for no change.

The report is warn-only: it exits 0 whatever it finds, and renders nothing.
It stops, as every open-items reader stops, on a registry that does not
parse, and it is vacuous without one. The template's header documents the
cell and asks a follow-up item to name the item it continues, and its `-000`
row shows the cell. A light-spine repository's `implemented` items are not
judged.

**What to do (no forced migration).** Overwrite the kit-owned files below.
Nothing runs the report unless you ask for it: to run it, add a line to your
`docs/stack.ini` `[run]` section, such as
`audit = python scripts/gen_open_items.py --ruled-cover`. Then add a
`follow_up` cell to any ruled item it names whose ruling truly needs no
further work, or cite the item from the row that carries it. A registry that
never sets the cell reads exactly as before.

**Kit-owned files — overwrite:** `scripts/gen_open_items.py`,
`scripts/pending.py`, `scripts/kitlib/spine.py`, `scripts/spine_carrier.py`,
`scripts/migrate_carrier.py`, `registries/open-items.template.toml`.

**Adopter-merged files:** `docs/requirements/open-items.toml` (optional: copy
the template's header paragraph and the `-000` row's `follow_up` line) and
`docs/stack.ini` (optional: the `[run]` line above).

### The module-to-component join has one home, in kitlib.spine [since 10bb4122e]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The join from a design row's `component` tags to the
modules its `module` cell names had two copies,
`gen_components.module_components(llrs)` and
`trajectory_arch.module_components(root)`. Both are deleted, and
`check_trajectory` no longer re-exports the second. The one home is
`kitlib.spine.module_components(llrs)`. It takes the LLR rows its caller
loaded and loads nothing. The component view, the How-SW top view and the
cross-component check all read it. Where the copies disagreed, it keeps the
checker's answer:

- a `-000` example row makes no membership;
- nor does a row whose id does not start with `LLR-`;
- a `component` token that does not start with `CMP-` is dropped.

A registry that `trace.py --strict` passes holds none of these, apart from
example rows, which `gen_components` already dropped. On such a registry
every output is unchanged.

**What to do.** Nothing is forced. Overwrite the kit-owned files below
together: `gen_components.py` and `trajectory_arch.py` call
`kitlib.spine.module_components`, which an older `kitlib/spine.py` lacks. A
local script that called `check_trajectory.module_components(root)` or
`trajectory_arch.module_components(root)` now calls
`kitlib.spine.module_components(spine_carrier.load(root /
"docs/requirements/low-level-requirements.toml", "LLR-ID"))`. One that called
`gen_components.module_components(llrs)` calls
`kitlib.spine.module_components(llrs)`.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/gen_components.py`, `scripts/trajectory_arch.py`,
`scripts/check_trajectory.py`.

**Adopter-merged files:** none.

### The seam check resolves dotted and relative imports [since 121473dec]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The cross-component seam rule in `check_trajectory` looked
each internal import up by its last path segment. `gen_arch_map` writes an
import the way the source spells it: `helper`, `pkg.mod` or `.mod`. So every
dotted or relative import missed, and no edge into a package was checked. One
resolver, `gen_arch_map.resolve_import`, now serves the rule and the
dependency diagram, and the diagram's private `_resolve_import` is gone:

- an absolute import tries its dotted prefixes longest first, so
  `from pkg.mod import name` lands on `pkg/mod`; a single segment is the old
  unique-stem match;
- a relative import resolves from the importer's package, one level up per
  extra dot. A package's `__init__.py` is its own package, which
  `gen_arch_map.package_paths` reads from the `__init__.py` files themselves;
- the resolver returns nothing for a name that matches several modules,
  matches none, or climbs past the top, and the seam rule skips that import.
  The seam rule also skips an import that resolves to the importing module
  itself.

The diagram changes in two places only: a name several modules end in draws
no arrow where it drew the first one's, and a relative import in a package's
`__init__.py` now draws its arrow.

**What to do.** If your source tree has packages, run
`check_trajectory.py --strict` after the overwrite. An edge into a package
module whose component differs from the importer's, with no interface row
naming both, is now a finding. For each one, declare the interface row, retag
the membership, or, for a module every component imports by design, add a
reasoned line to `docs/kernel-modules-allow`. Overwrite the two files
together: the new `trajectory_arch.py` with an older `gen_arch_map.py` leaves
the cross-component rule silent. A local script that called
`gen_arch_map._resolve_import(imp, importer_rel, known)` calls
`gen_arch_map.resolve_import(token, importer, modules,
gen_arch_map.package_paths(src_roots))`.

The two `kitlib` modules below change in their docstrings only: they state
this repository's interface rows IF-314 and IF-315. Your source scan root is
your own `src`, so they declare nothing to your checks.

**Kit-owned files — overwrite:** `scripts/gen_arch_map.py`,
`scripts/trajectory_arch.py`, `scripts/kitlib/secret_classes.py`,
`scripts/kitlib/observation.py`.

**Adopter-merged files:** none.

### A TOML value's cell text has one home, in kitlib.spine [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `spine_carrier.value_to_cell(value)` (the carrier's
reader) and `migrate_carrier.value_to_cell(col, value)` (the migration's
round-trip check) are deleted. The one home is
`kitlib.spine.value_to_cell(value)`. The copies disagreed on `None`: the
reader wrote `'None'`, the migration `''`. The home writes `''`. TOML has no
null, so the reader never met `None`, and every output is unchanged.

**What to do.** Nothing is forced. Overwrite the three files together: the
two scripts call `kitlib.spine.value_to_cell`, which an older
`kitlib/spine.py` lacks. A local script that called either deleted function
calls `kitlib.spine.value_to_cell(value)`.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/spine_carrier.py`, `scripts/migrate_carrier.py`.

**Adopter-merged files:** none.

### The IF-shape migration folds an owner through the one module key [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `migrate_carrier --if-shape` folds an id-typed interface
owner through its design row's one module. It keyed that module with a
private `_short_module`, which stripped only a `.py` suffix. It now uses
`kitlib.spine.norm_module`, the key the endpoint check compares an owner
through, and `_short_module` is deleted. Two inputs change: a module
`.../pkg/__init__.py` folds to `scripts/pkg`, not `scripts/pkg/__init__`, and
a non-Python module such as `hooks/x.sh` folds to `hooks/x`, not
`hooks/x.sh`. Every other owner folds as before.

**What to do.** Nothing is forced. If you already ran the IF-shape migration,
an owner it wrote in one of the two old spellings is reported by the endpoint
check as naming no module; rewrite it to the new spelling.

**Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.

**Adopter-merged files:** none.

### An id's number has one reading, in kitlib.spine [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The number read from an id (for ordering and for matching
by number) had four copies in two answers. `kitlib.registry.spec_id_number`
and `wi_convert`'s private reader took the first run of digits;
`kitlib.decisions` and `kitlib.spine` took the digits after the last dash.
All four are replaced by `kitlib.spine.id_number`, which takes the digits
after the last dash, and 0 when that tail is not all digits. Every id a kit
route mints (`WI-###`, `OI-###`, `D-###`) reads the same as before. Only a
malformed id moves: `WI-12a` now reads 0, so it sorts before the numbered
rows in `read_spec_rows` and `wi_convert --to-csv`.

**What to do.** Nothing is forced. Overwrite the four files together: the
three that read through the home need the new `kitlib/spine.py`. A local
script that called `kitlib.registry.spec_id_number(wid)` calls
`kitlib.spine.id_number(wid)`.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/kitlib/registry.py`, `scripts/kitlib/decisions.py`,
`scripts/wi_convert.py`.

**Adopter-merged files:** none.

### check_docs and check_flows read the one SN-id universe [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The README inventory in `check_docs` (which SN ids exist)
and `check_flows` (which SN ids a runtime flow may cite) each scraped every
`SN-###` token out of the whole needs file. Both now read
`kitlib.spine.sn_all_ids`, the universe `trace.py` already reads, with the
carrier taken from the file's suffix. Under the TOML needs file that reads the
`[need.*]` tables only. Under the markdown carrier nothing changes. Two inputs
change, both under TOML:

- an SN id written only in a comment or in a stakeholder's description is no
  longer a need, so a README or a runtime flow citing it now fails
  `check_docs` or `check_flows`;
- `check_flows` no longer counts `SN-000` as known. It skipped a cited `-000`
  id before the lookup, so no output changes for it.

**What to do.** Run `check_docs.py` and `check_flows.py` after the overwrite.
If one now reports an SN id as absent or unknown, that id names no need: add
the need to the registry, or cite the need that is meant.

**Kit-owned files — overwrite:** `scripts/check_docs.py`,
`scripts/check_flows.py`.

**Adopter-merged files:** none.

### Every ref-cell read splits through kitlib.spine.refs [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `kitlib.spine.refs` splits a ref cell on `;`, `,` or
whitespace, and `split_pred_edges` partitions a `Predecessors` cell over it.
The scheduler, the validator and the dashboard already read cells that way.
`consolidate`, `adjudicate_brief` and `intake` split their ref cells on `;`
only, so a hand-written `SR-1, SR-2` read as one token naming nothing. They
now call the home:

- `consolidate`'s commissioning sources read their open-item edges from
  `split_pred_edges`, so an edge separated by a comma or a space is found, and
  a token such as `OI-5x` is no longer counted as an open item;
- `consolidate`'s absorbed set (`Supersedes`), queue model, module signal and
  design-row join, `adjudicate_brief`'s cited spine and `intake`'s owning-SR
  hint read `SR-Refs` and `Supersedes` cells through `refs`;
- `agent_common._refs` is `kitlib.spine.refs`, not a copy of its body.

All of these are advisory signals: the consolidation clusters, the
adjudication brief's spine context and intake's hint. A cell joined on `;`,
as every kit writer joins one, reads as before.

**What to do.** Nothing is forced. Overwrite the four files together.

**Kit-owned files — overwrite:** `scripts/consolidate.py`,
`scripts/adjudicate_brief.py`, `scripts/intake.py`,
`scripts/agent_common.py`.

**Adopter-merged files:** none.

### A spec file has one parse, and it refuses a value that is not text [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `wi_convert.parse_spec` carried its own fence split, body
parse, status lookup and scalar rules, beside `kitlib.registry.parse_spec_row`,
which every registry reader calls. The two disagreed on three inputs. The
converter now refuses a spec under `active/` (its own precondition) and
otherwise calls `parse_spec_row`; `split_spec`, `parse_deliverable`,
`status_from_location` and the scalar checks are deleted. The stricter answer
is kept on each input:

- a value that is not text where a cell is owed (`title = 5`, a list key
  holding a number, a `supersedes` list holding a number) is refused.
  `priority` may still be an integer. The registry used to write such a value
  as its text, so `check_trajectory` now names such a spec as malformed and
  the scheduler skips it;
- a spec whose filename does not carry its id is refused by
  `wi_convert --to-csv`, as the registry already refused it;
- an `adjudicates` value with a `;` inside a token, or given as a bare string,
  is refused by `wi_convert --to-csv`, as the registry already refused it;
- an element carrying `;` in any other list key (`sr_refs = ["SR-1;SR-2"]`,
  and likewise `needs`, `adopted`, `authoring_tags`, a list-form
  `supersedes`) is refused by both. Both used to join it into the cell, so one
  element read downstream as two references. A bare-string
  `supersedes = "WI-1;WI-2"` still reads as before.

No kit route writes any of these.

**What to do.** Run `check_trajectory.py` after the overwrite. If it names a
spec as malformed because a value is not text, quote the value in the spec's
front matter (`title = "5"`). If it names a list element carrying `;`, write
one element per reference (`sr_refs = ["SR-1", "SR-2"]`).

**Kit-owned files — overwrite:** `scripts/kitlib/registry.py`,
`scripts/wi_convert.py`.

**Adopter-merged files:** none.

### An id's queued spec has one lookup, which refuses two of one id [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The claim (`integrate`), handback's edge and return writes
(`handback`) and the consolidation close (`consolidate`) each globbed
`docs/work/queued/` for an id's spec. On two queued specs carrying one id the
claim refused, while handback and the close acted on the first and left the
second standing as a live queued row of the same id. All three now call
`kitlib.registry.queued_spec(work_dir, wi_id)`, which returns the one spec,
None when none is queued, and refuses when several are. Handback and the
close now refuse that input too, writing nothing, with a reason naming the
files. When no spec is queued each still refuses as before, in its own words.

**What to do.** Nothing is forced. If a handback or a consolidation close now
refuses because two queued specs carry one id, remove or renumber the copy
that is not the row, and run it again. Overwrite the four files together:
the three scripts call `kitlib.registry.queued_spec`, which an older
`kitlib/registry.py` lacks.

**Kit-owned files — overwrite:** `scripts/kitlib/registry.py`,
`scripts/integrate.py`, `scripts/handback.py`, `scripts/consolidate.py`.

**Adopter-merged files:** none.

### Which copy of a spec governs is one key, in kitlib.registry [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Two precedences chose among copies of one work item's spec
in one tree. `agent_policy.authoritative_spec` (the merge slot's verdict-owed
check, the worker brief, `review_brief`) ranked the archive before `docs/work`
and then sorted by path. `kitlib.done_when.spec_at` (the Done-when hold) took
the copy in the last of a fixed folder list. The one home is
`kitlib.registry.governing_spec(paths)`: a copy in a terminal folder before a
claimed copy under `active/` before any other; then `docs/archive/work`
before `docs/work`; then the path. `authoritative_spec` is that function,
`spec_at` chooses with it, and `agent_policy._spec_home_rank` is deleted.
Three inputs change, none of which a kit route writes:

- a claimed copy beside a closed copy under `docs/work`: the merge slot now
  reads the closed copy, as the Done-when hold did;
- the same closed copy in the archive and in `docs/work`: the Done-when hold
  now reads the archive's, as the merge slot did;
- two terminal copies (`complete` and `partial`): both read the first by path.

`adoption_record` still refuses when several specs carry one id.

**What to do.** Nothing is forced. Overwrite the files together:
`agent_policy.py` and `kitlib/done_when.py` need the new
`kitlib/registry.py`. A local script that called
`agent_policy._spec_home_rank` sorts with `kitlib.registry.governing_spec`.

**Kit-owned files — overwrite:** `scripts/kitlib/registry.py`,
`scripts/kitlib/done_when.py`, `scripts/agent_policy.py`,
`scripts/agent_common.py`.

**Adopter-merged files:** none.

### A command template has one tokenizer, in kitlib.config [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `check.py` split every `docs/stack.ini` step command with a
private `_split_template`, beside `agent_session.split_cmd`, which reads agent
command templates and the product test command. Only the second turned off
shlex's comment character and read a JSON array. The one tokenizer is now
`kitlib.config.split_cmd` (moved out of `agent_session`, which imports it
under the same name), and `check.py` calls it. `configparser` strips no
inline comment from a `stack.ini` value, so two step commands change:

- a command with an unquoted `#` token runs whole. `check.py` used to drop the
  `#` and every token after it, so it ran a shorter command than the one
  declared and the one the loop runs;
- a command written as a JSON array runs as its elements.

**What to do.** If a `docs/stack.ini` step command carries a bare `#` meant as
a comment, move the comment to its own line: the `#` and the words after it
now reach the command. Overwrite the three files together: `check.py` and
`agent_session.py` need the new `kitlib/config.py`. A local script that
imported `agent_session.split_cmd` keeps working.

**Kit-owned files — overwrite:** `scripts/kitlib/config.py`,
`scripts/check.py`, `scripts/agent_session.py`.

**Adopter-merged files:** none.

### Declared files have one line walk, and declared-absences one reading [since 96689d3be]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Five readers walked `<key> — <reason>` files line by line:
`check_need_form` (`docs/need-form-allow`), `trace` (`docs/provenance-allow`
and `docs/declared-absences`), `trajectory_arch`
(`docs/kernel-modules-allow`) and `check_doc_refs` (`docs/declared-absences`).
The one walk is now `kitlib.config.declared_entries`, and the one reading of
`docs/declared-absences` is `kitlib.config.declared_absences`, which both of
that file's readers call. Each reader keeps only what its own key means.
Where the walks disagreed:

- a file saved with a byte-order mark: `check_doc_refs` and `trace` read the
  mark into the first path, so the first declared absence did not count. It
  counts now;
- an undecodable byte: `check_doc_refs` raised, and `trace` read no entry at
  all. The byte is replaced now, as the other readers did;
- in `docs/declared-absences`, `path - reason` (a hyphen) was honoured by
  `check_doc_refs` and not by `trace`, and `path—reason` (no spaces) by
  `trace` and not by `check_doc_refs`. Neither is honoured now: the separator
  is ` — `, an em dash with a space each side, as the file's header states.
  Such a line is reported as unparsed and declares nothing.

**What to do.** Run `check_doc_refs.py` after the overwrite. If it reports a
`docs/declared-absences` line as unparsed, rewrite its separator as ` — `.
Overwrite the five files together: the four scripts need the new
`kitlib/config.py`.

**Kit-owned files — overwrite:** `scripts/kitlib/config.py`,
`scripts/check_doc_refs.py`, `scripts/trace.py`, `scripts/check_need_form.py`,
`scripts/arch_seams.py`.

**Adopter-merged files:** none.

### The delegated decisions leave open-items.html; the operator reads them in their records [since 6a78f63a7]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `docs/open-items.html` has no "Decisions to review" section
any more. It used to draw a card for every entry under `docs/decisions/` with
no `operator` verdict, then every overruled entry with the work items citing
it. With many delegated runs, those cards crowded out the pending decisions
and the acceptance act. The operator now reads the entries in the record
files themselves, `docs/decisions/<run>.toml`. An entry with no `operator`
key is not yet seen, and a record's top-level `high_risk` list names the
entries to read first. What stays:

- each record's format findings are still reported, whatever the dial: a
  missing, non-text or blank required field, an unknown verdict value, the
  retired `reviewed` key, a blank `review` on an overrule, a malformed or
  dangling hoist, and a record that does not parse. They now sit in a notice
  that closes section 3 of `docs/open-items.html`, shown only when a record
  carries one;
- the overrule sync (the commit that sets `overruled` files or amends open
  work citing the entry) and the close refusal under a recording dial do not
  change;
- `docs/status.md`'s line reads `Delegated decisions not yet seen: N —
  docs/decisions/` and links that directory, where it linked
  `open-items.html#decisions-to-review`.

`pending.decisions_to_review` and `pending.citing_rows` are gone, and
`pending.decision_records(root)` returns `(unseen count, findings)`.
`gen_open_items.decisions_block`, `_decision_card`, `_citing_field` and
`OVERRULED_HEADING` are gone. The template's header and the process options'
"Delegated decisions record" layer say where the operator reads.

**What to do.** Nothing is forced and nothing migrates: a record keeps its
format. Overwrite the files below, then regenerate `docs/open-items.html` and
`docs/status.md`; their freshness steps refuse until you do. A script of your
own that called `pending.decisions_to_review(root)` calls
`pending.decision_records(root)`. Nothing returns the ordered list or the
citing work items any more: read the record, and find an overrule's work by
its citation, `docs/decisions/<run>.toml#D-NNN`. A link of yours to
`open-items.html#decisions-to-review` now points at no anchor. Your
`docs/decisions/run-000-example.toml` keeps the template's old header
comment until you copy the new one over it; it is the example and is never
judged.

**Kit-owned files — overwrite:** `scripts/gen_open_items.py`,
`scripts/pending.py`, `scripts/traj_status.py`, `scripts/kitlib/decisions.py`
(docstring only), `decisions.template.toml`, `PROCESS_OPTIONS.md`.

**Regenerated files:** `docs/open-items.html`, `docs/status.md`.

**Adopter-merged files:** none.

### The architecture rules move out of trajectory_arch into five modules beneath it [since af1dec169]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `trajectory_arch.py` held every architecture rule
`check_trajectory` runs, and it had passed the module-size line. Its checks
moved, unchanged, into five new modules beneath it:

- `arch_inputs.py`: the registry paths, the `interfaces_check` and
  `components_check` dials, the interface and component row loaders, the
  declared arch-map scan profile and the source inventory;
- `arch_interfaces.py`: interface connectivity, contract bodies, and seam-TC
  coverage with its allowlist;
- `arch_tags.py`: the CodeSymbol crosscheck and the test-file tag rule;
- `arch_seams.py`: the cross-component seam check and the kernel allowlist;
- `arch_components.py`: the How-SW top view, the derivation record and
  `component_findings`.

`trajectory_arch.py` imports them, re-exports every public name it held
before (its `__all__`, and `derivation_record_findings`), and keeps the spec
interface-section rule. `check_trajectory.py` does not change, and every name
it re-exports still resolves. What `trajectory_arch` no longer carries: the
private helpers of the derivation record (`_cell`, `_entries`,
`_record_findings` and their kin) and of the test-file tag rule
(`_tag_evidence_findings`, `_undeclared_case_findings`), which live only in
`arch_components` and `arch_tags`, and the module names it imported
(`ast`, `gen_arch_map`, `_kitspine`, `_kitconfig`). Each new module's
docstring declares one of this repository's interface rows, IF-316 to IF-320.
Your source scan root is your own `src`, so they declare nothing to your
checks.

**What to do.** Nothing is forced. Overwrite the kit-owned files below
together: the new `trajectory_arch.py` imports the five new modules
unguarded, so a copy without them cannot run `check_trajectory`. A local
script that imports a public rule from `trajectory_arch` or
`check_trajectory` keeps working. One that reads a private helper listed
above reads it from its new module. One that patches a module global to
change a rule's behaviour patches the module that now holds the rule: the
seam check's `_SCAN_CACHE` and its `gen_arch_map` are `arch_seams`' own.

**Kit-owned files — overwrite:** `scripts/trajectory_arch.py`,
`scripts/arch_inputs.py`, `scripts/arch_interfaces.py`, `scripts/arch_tags.py`,
`scripts/arch_seams.py`, `scripts/arch_components.py`,
`scripts/kitlib/bootstrap_manifest.py`, and `scripts/gen_arch_map.py` and
`scripts/kitlib/spine.py` (one comment each).

**Adopter-merged files:** none.

### A spec's `exclusive` list and its integer `est_tokens` and `critique_budget` read again [since 1cb2e8680]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The entry "A spec file has one parse, and it refuses a value
that is not text" made the spec parse refuse every non-text front-matter value
but `priority`. That refused two readiness keys the work-item format offers:
`exclusive`, the set of mutex keys, written as a TOML list, and `est_tokens`
(and `critique_budget`), written as numbers. A spec carrying either dropped out
of the registry. `exclusive` now reads like `supersedes` (a list joins into one
cell, a bare string as before; an element carrying `;` is still refused), and
`est_tokens` and `critique_budget` like `priority` (an integer as its digits).

**What to do.** Nothing is forced. Take this with the entry above it: a
repository that took that entry and has a spec with an `exclusive` list or an
integer `est_tokens` gets those rows back in its registry.

**Kit-owned files — overwrite:** `scripts/kitlib/registry.py`.

### The open-items page lists the assumptions and surrogates owing an acceptance [since 1cb2e8680]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Section 2 of `docs/open-items.html` showed SR chains and
stakeholder needs only, so an assumption or surrogate owing an acceptance
reached the Markdown brief (`trace.py --accept modified`) but not the page
the operator rules on. The section now closes with "Assumptions and
surrogates owing an acceptance": one card per row the brief's assumption
section renders, in its order.

- **One model.** `trace.assumption_owing_model(root, srs, tcs, ids=None)`
  returns each assumption and surrogate owing an acceptance (`Drafted`,
  Status-less, or accepted with its accepted cells moved from its recorded
  copy) as `(id, why, moved cells, chain)`. The brief's section
  (`assumption_brief_lines`) and the page both render it, so they cannot
  disagree. The brief's text does not change.
- **Cards.** A first-acceptance row shows every cell whole; a drifted row
  shows its moved cells before and after, and the rest of the row as
  collapsed context. An assumption's card closes with the requirements
  relying on it, each with its title and text; a surrogate's with the
  assumptions naming it. A need's card and an assumption's are drawn by the
  same function, `gen_open_items._owing_card`.
- **Counts and the empty message.** The header counts the assumptions and
  surrogates owing beside the SR chains and the needs, and its drifted count
  includes a drifted one. The empty message prints only when none of the
  three owes, and names the assumptions registry as checked.

**What to do.** Nothing is forced and nothing migrates. Overwrite the files
below together, then regenerate `docs/open-items.html`: if any assumption or
surrogate owes an acceptance in your repository, it gains a card, and
`--check` reads the committed page as stale until you regenerate. A
repository with no assumptions registry renders as before.

**Kit-owned files — overwrite:** `scripts/gen_open_items.py`,
`scripts/trace.py`.

**Regenerated files:** `docs/open-items.html`.

**Adopter-merged files:** none.

### The adjudicator's verdict file and the dispute verdict are declared seams [since 1cb2e8680]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Docstrings only. `coordinator_adjudicate.py` and
`kitlib/dispute.py` each state one more contract: the verdict an
adjudicator writes at the path `adjudicate` reserved, read only after a call
that succeeded within its deadline, and the dispute verdict's `RULING:`
grammar as the surface the adjudicator writes into. They are this
repository's interface rows IF-321 and IF-322, each realizing the model
runner crossing. No behaviour changes.

**What to do.** Nothing is forced. Overwrite the files below. Your source
scan root is your own `src`, so the two blocks declare nothing to your
checks.

**Kit-owned files — overwrite:** `scripts/coordinator_adjudicate.py`,
`scripts/kitlib/dispute.py` (docstrings only).

**Adopter-merged files:** none.

### The vocabulary check skips a directory that vanishes while it walks [since 979e128c5]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `check_vocab.py` walked the whole tree with `rglob`, which
raises when a directory is removed between being listed and being read. In a
lane refresh other check steps run beside it, and one removing its own cache
directory failed the vocabulary step on a tree with nothing wrong in it. The
walk now uses `os.walk`, which passes over such a directory, and leaves the
tool and VCS directories it already ignored (`.git`, `.venv`, `out` and the
rest of `SKIP_DIRS`) before descending into them. The files it judges, and its
findings, are unchanged.

**What to do.** Nothing is forced.

**Kit-owned files — overwrite:** `scripts/check_vocab.py`.

### A delegated run records only scope readings and design choices no spine row states [since 0d67302bd]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The routing table in process-options.md "Delegated
decisions record" sent every call that touched a registry, the spine or a
kit-owned file to the run's record, so most entries restated a requirement
row or told how the run was conducted. The table now covers the calls a
build or adjudication session makes under a recording dial, and leaves out:

- a choice a spine row states, whether the run wrote the row, amended it or
  found it standing: the row is its record;
- the conduct of the run: who reviewed and in which round, commit grouping
  or order, a re-stamp whose own ledger carries its reason, working around a
  tool or environment failure. The commit and the log fragment carry it. A
  review finding's outcome routes by what it changes, so one that selects a
  design no spine row states is still recorded.

What is left to record is a reading of scope and a design choice no spine
row states. Any other call stays out unless the confidence ratchet promotes
it: low confidence or a reviewer's dissent still moves a call to the record
or to an exit. `decisions.template.toml`'s header says the same.
`kitlib.decisions.session_note`, the instruction the loop appends to a build
or adjudication session's body under `record` or `escalate-first`, now names
the table's home and the two kinds of call left to record, in place of the
registry, spine or kit-file route; its signature is unchanged. `PROCESS.md`
§6, "Review threat model", no longer sends a dismissed finding to the
delegated-decisions record as well: a dismissal selects no design, so its
one recorded line stays in the response to the review verdict. The record's
format, the close refusal and the overrule sync do not change.

**What to do.** Nothing is forced and nothing migrates: every record you
have stays valid as written, including entries the new routing would leave
out, and nothing asks you to prune them. Overwrite the files below. If you
adjusted the routing table in your own `docs/process-options.md`, carry your
adjustment into the new table. A procedure of your own that sends review
triage, dismissals or reviewer substitutions to the record can send them to
the commit and the log fragment instead. Your `docs/decisions/run-000-example.toml`
keeps the template's old header comment until you copy the new one over it;
it is the example and is never judged.

**Kit-owned files — overwrite:** `scripts/kitlib/decisions.py`,
`decisions.template.toml`, `PROCESS_OPTIONS.md`, `PROCESS.md`.

**Adopter-merged files:** none.

### The dashboard's lifecycle panel shows every stage rung and the tiers holding it [since 0d67302bd]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Panel 1 of the dashboard's Process tab ("Artifact
lifecycle × the stage ladder") drew six hand-written rows against the eight
rungs: it had no `DevStg-Release` row, and it showed only SR at
`DevStg-Boundary` and only SN at `DevStg-Needs`, though the frame's
crossings, the assumption and surrogate tiers and the stakeholder tier hold
those rungs. It now draws one row per rung, in ladder order, after the Vision
row:

- **The rungs and tiers are read, not listed.** The rungs come from
  `kitlib.ladder.STAGE_ORDER`, and each rung's tiers from a new table,
  `spine_rules.RUNG_TIERS`, which a test holds to `spine_stage` by driving it.
  `DevStg-Impl` is held by the evidence record (`docs/test/evidence`) until it
  passes; no tier holds `DevStg-Release`.
- **The counts are the derivation's rows.** `traj_parse.rung_tiers` counts
  the rows `spine_rules.load_spine` returns for each tier (example `-000` rows
  not counted), and the evidence record as 0 or 1. A tier with no rows reads
  `no <tier>`.
- **The highlight is exact.** The row whose rung is the recorded stage is
  marked `now`, so one row is current at every rung. The SR row's
  `· N accepted` and the old Impl row's `N of M SR accepted` are gone; the
  dashboard's tiles still show requirement acceptance.
- `process_panel(root, wis, stage_record=None)` drops its unused `stats`
  argument.

**What to do.** Nothing is forced and nothing migrates. Overwrite the files
below together, then regenerate `PROJECT_STATE.html`: `--check` reads the
committed page as stale until you do. A repository with no `docs/stage`
renders no Process tab, as before.

**Kit-owned files — overwrite:** `scripts/spine_rules.py`,
`scripts/traj_parse.py`, `scripts/rendering/traj_panels.py`,
`scripts/gen_trajectory.py`.

**Regenerated files:** `PROJECT_STATE.html`.

**Adopter-merged files:** none.

### An LLR yields to a sustainable design: the change intake re-cuts rows [since 0d67302bd]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `process.md` §5's change intake now says once that an LLR
records the current design, not a commitment. When a sustainable design
needs a different decomposition, the LLRs are split, merged, moved or retired
(`retire.py`) under their tier's acceptance authority, never the design bent
to fit them; the parent requirement keeps its acceptance and the enduring
regression tests stay. Moving code that keeps every row's stated behavior
moves trace cells only. Keeping an unsuitable row, or bending the design to
fit it, to avoid an acceptance act is a finding. The chart gains a re-cut
branch, reached from a violated row and from a new scope whose solution the
existing LLRs do not fit. The readers point at that statement and restate
none of it: the spine-authoring skill's "keep IDs where meaning remains" now
says what to do where it does not, its in-lane reference has a lane's change
set include each LLR the design re-cuts, the spine questions' §3 routes an
unsuitable mechanism or division of the design to §5, and the worker and
reviewer briefs send an LLR that no longer suits the design, and any
workaround kept for one, to §5.

**What to do.** Nothing is forced and nothing migrates: no setting, schema
or row changes. A brief or procedure of your own that restated the old
design-replacement wording points at `process.md` §5 instead.

**Kit-owned files — overwrite:** `PROCESS.md`,
`skills/spine-authoring/SKILL.md`,
`skills/spine-authoring/references/in-lane.md`,
`prompts/spine-questions.md`, `prompts/worker.template.md`,
`prompts/reviewer.template.md`.

**Regenerated files:** `docs/process.md`, `prompts/CATALOG.md`.

**Adopter-merged files:** none.

### The undeclared-case rule's code tag names the design row stating it [since d849667f1]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The rule that an accepted or founded automated test case no
test file declares is a finding now has a design row of the kit's own, and the
`Implements:` tag of the function in `scripts/arch_tags.py` that applies it
names that row beside the requirement it already named. Only the docstring
moved: the findings, their severity and the files the check reads are
unchanged.

**What to do.** Nothing is forced.

**Kit-owned files — overwrite:** `scripts/arch_tags.py`.

### Each file declares its one component in a `Component:` header, and membership is read from it [since 1aa6c439a]

*(Anchored at the preceding commit: the change lands in the commits after it.
The first of variant F's entries; each later F row writes its own, applied in
landing order.)*

**What changed.** Component membership has one home, the file. A file names
its one component on one line of the header that holds its `Contracts:`
marker, reading exactly `Component: CMP-###` (PROCESS.md §8): in a Python
module's docstring; as a `#` line in the top comment block of a `.sh`,
`.command`, `.ps1`, `.toml`, `.ini` or `.csv` file or a file with no suffix;
as a `REM` line at the top of a `.cmd` file, below `@echo off`; inside the
opening `<!-- ... -->` comment of a `.md` file. The files that owe one are
every such file under `[paths] src` (`README.md` excluded) and every file the
interface registry names as an owner. Once a live `CMP-###` row exists (from
DevStg-Arch), `check_trajectory.py` reports each file in that scope whose
declaration is absent, doubled, malformed or names no live component row, and
a file of another type under `[paths] src` that states a `Contract IF-###:`
body: WARN at a plain run, ERROR under `--strict`, silenced by `[checks]
components_check = false`. The cross-component rule, the How-SW top view and
the derived component view read the headers, not the design rows' `Component`
cells: an import edge touching an undeclared file is reported as
unclassified, and an edge is internal only inside one component. The
multi-membership advisory is gone. The design rows' `Component` cell still
places those rows in the component view until a later variant-F entry
derives placement.

**What to do.** With no live `CMP-###` row, nothing is forced. Otherwise run
`python scripts/check_trajectory.py` after the upgrade: it names each file in
your scope with no header. Add one line to each, naming the one component it
belongs to; an empty `__init__.py` needs a one-line docstring. Where your
design rows tagged a file into several components, pick one: a file reused
across components keeps one owner (a shared kernel is listed in
`docs/kernel-modules-allow`), and a configuration file keeps one owner the
others read through a `file` interface. An edge your picks turn into a
crossing needs an interface row, as any crossing does. The scaffolded
launchers (`run.*`, `agent-resume.*`, `onboard.*`, `scripts/dev-setup.*`)
arrive carrying the kit's own `Component:` line, as the kit's `Contracts:`
markers name the kit's seams; if your `[paths] src` covers them, change the
line to your own component.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`
and `hooks/` (each now carries the kit's own `Component:` line),
`PROCESS.md`, `PROCESS_OPTIONS.md` and `skills/byte-budget-guard/SKILL.md`.

**Project-owned files — edit:** each of your own files in the scope above
gains its `Component:` line.

### Two private git helpers nothing called are deleted [since 1b22c9355]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `integrate._last_commit_time` and `traj_parse._git` are
gone. Nothing in the kit called either. `gen_trajectory.py` no longer
re-exports `_git` from `traj_parse`. No command, check or output changes.

**What to do.** Nothing is forced. If a script of your own imported either
private name, from `integrate`, `traj_parse` or `gen_trajectory`, it now fails
to import. Call `git` through `kitlib.git.git_out` instead.

**Kit-owned files — overwrite:** `scripts/integrate.py`,
`scripts/traj_parse.py`, `scripts/gen_trajectory.py`.

### An accepted risk no acceptance act names reads unanchored, not bound to a commit found in history [since ca7039691]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** When no entry in the act ledger
(`docs/archive/last_accepted/acts.toml`) names an assumption, accepted or
re-accepted, `risk_acceptance_act` in `scripts/baseline_snapshot.py` no longer
binds its accepted risk to the first commit at which the row's
`accepted_risk` took its current value. It returns no anchor, with a reason
naming the assumption and telling you to accept the risk in an acceptance
act, and it walks no history of the live registry. Such a risk now reads
unproven: where the frame declares a crossing, `trace.py` advises it, and the
release gate's `assumption-evidence` step no longer lets it cover a falsified
assumption.

**What to do.** For each assumption whose accepted risk no ledger entry
names, accept the risk in an act: a `Drafted` row's first acceptance (its
`Status` move and `intake.py snapshot` in one commit), or
`intake.py snapshot --reaccepts DA-###` for a row already accepted. Until
then it reads unproven, and a falsified one fails the release gate where the
gate is on.

**Kit-owned files — overwrite:** `scripts/baseline_snapshot.py`.

### The re-acceptance brief names the last acceptance act from the act ledger [since 7048e6a6f]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The brief's `_Acceptance provenance:` line named the newest
commit whose diff touched a `status =` line in a snapshotted registry, so a
row drafted after the last act took the line over, and a CSV-carrier
repository got no answer. It now reads the act ledger,
`docs/archive/last_accepted/acts.toml`: the newest entry's `seq` and recorded
date, and the commit that added it, found by the walk the accepted-risk
anchor already takes. With no ledger, or one with no entry, it says no act is
recorded. When the entry's commit is not in the readable history (a shallow
clone, an act not yet committed, no git), it gives the entry's date and names
no commit. `baseline_snapshot.last_act(root)`, returning `(entry, commit,
reason)`, replaces `acceptance_stamp`, which is removed. The line keeps its
prefix, so the brief's freshness check still leaves it out of the comparison.

**What to do.** Nothing is forced. `docs/ratify/CURRENT.md` takes the new
wording at its next regeneration. A script of your own that called
`acceptance_stamp` calls `last_act` instead.

**Kit-owned files — overwrite:** `scripts/baseline_snapshot.py`,
`scripts/trace.py`.

### Interface rows name components, not files: each endpoint is a component id or a declared party [since 1b15d07fb]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's second entry; apply it after the `Component:` header entry above.)*

**What changed.** An interface row's `owner`, and each entry of its
`requestors` or `consumers`, is a component id (`CMP-###`, a live row of
`components.toml`) or `external:` followed by a party the registry's header
declares on a line reading exactly `# External party: <name>`. A path, a
module, a requirement id, an unknown component and an undeclared party are
each a `trace.py --strict` finding; the module-owner advisory and the
endpoint-resolution advisory are gone. The `component` cell leaves the schema
(a row still carrying it is a strict finding): a row's place in the component
view is derived from its endpoints. The definition gate becomes uniqueness:
at most one file states each `Contract IF-###:` body, over the scan surface
— every file under `[paths] src` of a type the `Component:` grammar carries
(`README.md` excluded) plus each file a new optional key,
`docs/stack.ini` `[arch-map] headers` (whitespace-separated, repository-
relative paths), lists. Zero bodies is valid; two or more is a finding; where
a body exists its file's `Component:` header names the owner, or, for an
`external:`-owned row, a component on the row's far side. The owner-exact
reverse warn and the stray-declaration rule are gone. The cross-component
rule counts as cover only a `call` row owned by the imported file's
component naming the importer's component among its requestors (a row on
another channel, or owned the other way round, covers nothing). The
interface-form gate (`interface-allocation`) reaches a requirement through
the file stating each boundary row's body, and the connectivity warns name
components, not modules.

**What to do.** Rewrite every interface row by this mapping rule, once:

1. An `external:<party>` endpoint stays; add one `# External party: <party>`
   line to the registry header for each party your rows name.
2. A path naming a file that declares a component in its `Component:` header
   becomes that component.
3. A directory medium, or a hand-edited file with no header, becomes its
   producing component: the component of the file that writes a generated
   file, the one a hand-edited file's header declares, the one producing what
   lands in a directory.
4. A file outside every component (a test, a tool outside the shipped tree)
   is dropped from the far side, or named as the `external:` party it serves.
5. Drop repeats within a cell, keep the far side's key, and delete every
   `component` cell.

Then list in `docs/stack.ini` `[arch-map] headers` each file outside
`[paths] src` whose header states a contract (a registry, a configuration
file, a hook, a directory's `README.md`), and give each a `Component:` line:
the owner of the rows whose bodies it states, or, for a row owned by an
`external:` party, a component the row lists among its consumers or
requestors. Run `python scripts/trace.py --strict` and
`python scripts/check_trajectory.py --strict`: they name every endpoint left
in the old form, every second body and every body in the wrong component's
file. A `call` row whose owner and every endpoint are one component is no
longer needed by any rule; keep it only where its rationale argues for the
seam. A cross-component import whose only cover was a non-`call` row, or a
row owned the other way round, needs a `call` row now.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`
(the checks, their docstrings and the two `dev-setup` templates, whose
PowerShell twin now points at the POSIX one's bodies), `stack.ini.template`,
`registries/interfaces.template.toml`, `registries/README.md`,
`skills/README.md`, `INTERFACES.template.md`, `EXAMPLE.md`, `PROCESS.md` and
`PROCESS_OPTIONS.md`.

**Project-owned files — edit:** `docs/requirements/interfaces.toml` (every
row, its header's party list), `docs/stack.ini` (`[arch-map] headers`), and
each listed header file's `Component:` line.

### The test-first order reads when each row was accepted from the acceptance record [since 6915cde7d]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `scripts/check_test_first.py` no longer replays the
requirement, design and test-case registries along trunk's first-parent
history to find when a requirement, or a test case for it, was first
accepted. It reads the acceptance record: the commits that added act-ledger
entries (`docs/archive/last_accepted/acts.toml`) and the record's copies of
those three registries at each one. An act dates exactly what its copies
first hold accepted, so a test case re-pointed at a requirement is accepted
for it at the act that re-accepts it, not at the commit that changed its
text. An act made on a side branch is ordered at the trunk commit that
brought it. The record's first commit at its current path is its cut: what
it carries is dated at or before it while its ledger records an act, and
nothing earlier, in any earlier spelling of the record, is read. In a repository that ran
`migrate_vocabulary.py`, the cut is the commit that moved the record. Three
things read as an order that cannot be read, never a pass: a change to the
copies that added no ledger entry, a malformed ledger on the walk (at the
cut too, as with no ledger or an empty one there), and a row accepted at
the tip that no act accepted (no record, or an empty ledger).
`first_acceptance_commits` and `first_association_commits` are replaced by
`record_acceptances`. `baseline_snapshot._ledger_commits` takes the record's
other files to walk (`also`) and a tip (`rev`).

**What to do.** Keep `[checks] test_first_since` at or after the commit that
brought your record's cut onto trunk (for a migrated repository, the merge
that brought the vocabulary migration, as the vocabulary entry above says).
A requirement the cut carries reads accepted at or before it, so with a
start that reaches back past the cut, one whose code landed before the cut
reached trunk is reported as an order that cannot be read. Accepted rows
with no record read the same way until a first signing records them. A script of your own that called
`first_acceptance_commits` or `first_association_commits` calls
`record_acceptances` instead.

**Kit-owned files — overwrite:** `scripts/check_test_first.py`,
`scripts/baseline_snapshot.py`, `scripts/acceptance_record.py`, `README.md`.

### The module-to-component join's docstring states only what the join does [since 2474d7b4f]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The docstring of `kitlib.spine.module_components` no longer
says every caller intersects the map with its declared component ids, or that
every rule reads a key holding several components as in no single one: the
connectivity warns do neither. It says the ids are not filtered and leaves
each reader's rule to the reader. Only the docstring moved: the map, and
every check that reads it, is unchanged.

**What to do.** Nothing is forced.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`.

### Design rows lose their `module`, `code_symbol` and `component` cells; the code's tags name the files and placement is derived [since 73aa095ce]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's third entry; apply it after the interface-owner entry above.)*

**What changed.** A design row (`LLR-###`) names no file, symbol or
component. The three cells leave the schema, and every kit script that reads
a requirement registry in its TOML carrier refuses a row carrying a key its
tier does not declare, naming the row and the key: a need, system
requirement, design row or test case. The approval snapshot is read without
that rule until the act that re-takes it. The files realizing a design row
are read from the code's `Implements:` tags, one index over `[paths] src` and
`[arch-map] headers`: `trace.py --tests-for` lists through it (it exits 1
when no tagged file matches), and so do the interface-form gate's reach, the
consolidation census and the build brief. A design row is placed at the
owner component of each interface a test case verifying it names (an
`external:` owner places nothing); one placed nowhere is counted on
`trace.py`'s `placement:` line and listed in the component view's new
`[unplaced] llr_refs` (with `design_rows_unplaced` in `[derived]`), never
refused. The views, the knowledge-pack advisory and the observation
cadence's `component:` trigger read placement or, for the trigger, the
`Component:` headers. `trace.py --strict-schema` no longer requires the
cells, and the `check_doc_refs.py` symbol anchor, its advisory and its
unbound-module count are gone with them, as is `check_trajectory.py`'s
`Implements:`-against-`CodeSymbol` warning. A performance budget's `Refs`
resolve against SR and LLR ids only: a module path is now an unknown ref.
`trace.py --regen-evidence` writes each test case's `evidence` cell as the
test files' tags generate it, the parts under the declared tests root only;
the existing tag-and-evidence equality check is what holds the column
current.

**What to do.** Before anything else, run
`python scripts/migrate_carrier.py --llr-trace-cells --check`, then without
`--check`: it removes the three cells from every design row of
`docs/requirements/low-level-requirements.toml` in place and refuses unless
nothing else changed (a CSV registry converts to TOML first, with the default
arm). Then:

1. Run `python scripts/trace.py --strict`; any other key your requirement
   rows carry that the schema does not declare is named, and is yours to
   delete or move. A key nothing read used to pass silently: an older kit's
   SR `Verification` column takes its current name through
   `scripts/migrate_vocabulary.py`, best run before the carrier conversion,
   and its `Area` column follows the `Aspect` entry above.
2. Replace each module path in a `performance-budgets.csv` `Refs` cell with
   the SR or LLR ids the budget bounds.
3. Where a design row's file mattered to a reader (`--tests-for`, the build
   brief), add an `Implements: LLR-###` line to that file; a back-link stays
   encouraged, never required.
4. Read the component view: rows placed nowhere are listed. A row is placed
   by naming, in a test case verifying it, the interface it is observed at.
5. Take one acceptance act for the removal over your accepted design rows,
   recorded as "trace cells removed, requirement text unchanged": the cells
   are traced, so no accepted text moved, and
   `python scripts/intake.py snapshot --accepts
   "low-level-requirements.toml=<ref>"`, the reference naming that ruling,
   re-takes the snapshot's copy.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`,
`registries/low-level-requirements.template.toml`,
`registries/performance-budgets.template.csv`, `RUNTIME_FLOWS.template.md`,
`PROCESS.md`, `PROCESS_OPTIONS.md`, `EXAMPLE.md`, `ADOPTING.md`, `README.md`,
`KICKOFF_PROMPT.md`, `MULTI_REPO.md`, the prompts under `prompts/` and the
skills under `skills/`.

**Project-owned files — edit:** `docs/requirements/low-level-requirements.toml`
(the migration), `docs/requirements/performance-budgets.csv` (`Refs`), and
your own `docs/runtime-flows.md` where its prose named a design row's module.

### The flat How-SW graph's legend names the component node [since 3c33b3783]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** When no component holds a module, the dashboard's How-SW
panel draws the flat interface graph, and since interface rows name
components that graph draws component nodes. Its legend listed only module,
file and external actor, so a reader met a node colour the key did not
explain. Both How-SW legends are now built from one table of node-kind words
in `rendering/traj_render.py` (`SW_NODE_LABEL`, read by `sw_legend`), each
swatch looked up in `SW_NODE_FILL`, so the flat legend gains a component
entry in the colour its nodes are drawn with, and its caption names the
component node too. The containment drill's legend reads byte for byte as
before.

**What to do.** Nothing is forced: regenerate `PROJECT_STATE.html` and a
flat How-SW panel shows the fourth entry.

**Kit-owned files — overwrite:** `scripts/rendering/traj_render.py`,
`scripts/rendering/traj_views.py`.

### The act brief names the repository's own scripts directory, and the first-acceptance brief asks for ACCEPT [since 3c33b3783]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The act brief (`prompts/adjudicate-act.template.md`) named
`python scripts/intake.py` in its instructions and in the commands
`scripts/adjudicate_act.py` renders into it. It now takes a `{scripts}` slot,
filled with the directory the reviewer and worker briefs already name
(`scripts` in a scaffolded repository), and renders its commands from the
same value, so in a scaffolded repository the composed act reads as before.
The first-acceptance brief (`prompts/adjudicate-first-acceptance.template.md`)
asked for `APPROVE` when every row is accepted, a word its verdict grammar
(`OUTCOME: ACCEPT|RETURN`) refuses; it now asks for `ACCEPT`.

**What to do.** Nothing is forced for the shipped briefs. An operator
override of `ADJUDICATE-ACT` (`--prompt-map`) must now declare the
`{scripts}` slot, best where it names the snapshot script, or the act
brief's strict fill refuses it, naming the slot. An override of
`ADJUDICATE-FIRST-ACCEPTANCE` that kept the old sentence should ask for
`ACCEPT` there too.

**Kit-owned files — overwrite:** `scripts/adjudicate_act.py`,
`prompts/adjudicate-act.template.md`,
`prompts/adjudicate-first-acceptance.template.md`, `prompts/CATALOG.md`.

### An unproven accepted risk is worded by why it reads unproven: reopened, never accepted, or unread [since 3c33b3783]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `trace.py`'s accepted-risk advisory and the release gate's
`assumption-evidence` step said every unproven accepted risk "has reopened".
They now say so only for a risk an acceptance act accepted and a later change
or failing record undid. A risk no act accepted, with the whole history and
every act ledger on it read (no ledger entry names the assumption, or the
entries naming it recorded no risk), is said to have been never accepted, and
to read unproven until an act accepts it. Where the history cannot be read
whole (a shallow clone's window, a malformed ledger, no git), the line keeps
the reader's reason and claims neither. No reading changes: each of these
still reads unproven, and a falsified assumption under one still fails the
gate where it is on. `risk_acceptance_view` in `scripts/baseline_snapshot.py`
gains an `unaccepted` key when it finds no anchor, saying which of the two
cases it is.

**What to do.** Nothing, unless something of yours matches the old wording:
a script or a filter that looks for "has reopened" to find every unproven
risk now also needs "never accepted" and "reads unproven". The action for a
never-accepted risk is unchanged: accept it in an act, as the entry above on
an accepted risk no acceptance act names says.

**Kit-owned files — overwrite:** `scripts/assumption_rules.py`,
`scripts/baseline_snapshot.py`.

### The evidence regeneration names a missing registry or tests root instead of calling every cell current [since 3c33b3783]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** With no test-case registry, or no declared tests root
(`[paths] tests`), `trace.py --regen-evidence` printed "every evidence cell
is current" though it had read nothing. It now names the missing input,
`trace: nothing regenerated - no test-case registry at
docs/test/test-cases.toml; nothing written` or `... - no tests root at
<dir>; nothing written`, writes nothing and still exits 0. The command's
report line is built beside the writer (`arch_tags.evidence_regen_report`,
re-exported by `check_trajectory`, which no longer re-exports
`write_evidence`). The `Implements:` back-links on the placement, back-link
index and evidence code moved to the requirements the kit's own spine now
files them under, and the orphan pass's design-row rule gained one; those
are docstring lines.

**What to do.** Nothing is forced. A script that matched the old line on a
repository with no registry or no tests root matches the new one instead; a
script of yours that called `check_trajectory.write_evidence` calls
`arch_tags.write_evidence`, or `check_trajectory.evidence_regen_report` for
the command's own line.

**Kit-owned files — overwrite:** `scripts/trace.py`, `scripts/arch_tags.py`,
`scripts/trajectory_arch.py`, `scripts/check_trajectory.py`,
`scripts/coherence.py`, `scripts/arch_inputs.py`, `scripts/trace_text.py`,
`scripts/traj_parse.py`, `scripts/kitlib/spine.py`.

### A derived act names a first-acceptance flip whose parent stays unaccepted as waiting, instead of listing it [since 8db60ba58]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The act a committed verdict authorizes
(`scripts/adjudicate_act.py`) listed every ACCEPT row's flip, even one whose
parent the same sitting returned, and the pre-commit `parent-first` step then
refused the act taken as listed. Such a flip now WAITS: a flip whose parent
(as the parent-first rule reads parents) would still not be accepted after the
act is left out of the `--accepts` command and named in the act brief's
first-acceptance part under `Not in this act`, with each parent it waits on; a
flip under a waiting parent waits too. It stays owed: `coordinator_adjudicate.py
act` prints it after the call as `flip <row> (<registry>) waiting on <parent>
(<status>)` and exits 1, and a verdict whose every remaining act is a waiting
flip is refused before launch (exit 2), naming each. Once the parent's own act
lands, the same verdict's act lists the flip. The derivation reads the parent
rows through the hook's own reader, now public as
`acceptance_record.parent_first_tiers` (it was the private `_tree_tiers`), and
refuses, naming the file, when one of those registries cannot be read or does
not parse while a flip is owed. `owed_acts` gains a `waiting` key in its
first-acceptance part. The act template's operator notes say so; its
instruction text, its slots and its catalogue digest are unchanged.

**What to do.** Nothing is forced. An operator override of `ADJUDICATE-ACT`
needs no change: the waiting rows are rendered into the existing
`{acceptance_act}` slot. A script of yours that called
`acceptance_record._tree_tiers` calls `parent_first_tiers`. The edit to the
act template's notes moves the retained-session identity, which hashes the
template file's bytes, so a retained adjudicator holding an actable class
drains once, at its next clear point.

**Kit-owned files — overwrite:** `scripts/adjudicate_act.py`,
`scripts/acceptance_record.py`, `prompts/adjudicate-act.template.md`,
`skills/coordinator-cycle/references/recipes.md`.

### The evidence regeneration replaces the test-case registry whole instead of writing it in place [since 3db0c6823]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `trace.py --regen-evidence` wrote the regenerated cells
into `docs/test/test-cases.toml` in place, so a write cut short could leave
the registry partly written. `arch_tags.write_evidence` now hands the
rewritten text to the kit's one all-or-nothing writer,
`kitlib/observation.py`'s `write_atomic`: the text goes to a leading-dot
file beside the registry (`docs/test/.test-cases.toml`), is flushed to disk
and moved into place by one replace, which is retried a bounded number of
times while Windows holds the target. When the write fails the registry
keeps its bytes, and the temporary file is removed where it can be. The text keeps the line
ends it was read with and is written as UTF-8, as before. A registry that
opens with a byte-order mark now keeps it; the writer used to drop it on
every regeneration that changed a cell. Two readings that
already held are now stated and tested: a test file still declaring a case
the registry no longer holds adds nothing and is not named, and a case with
no evidence key that no test declares stays keyless.

**What to do.** Nothing is forced. On Windows, a regeneration whose replace
is refused while another process holds the registry retries it the bounded
number of times before it raises; a leading-dot file beside the registry
exists only during the write.

**Kit-owned files — overwrite:** `scripts/arch_tags.py`.

### An acceptance act records only the rows it names; a drifted row no longer blocks its registry [since 121ce2e00]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `intake.py snapshot` used to copy each registry it wrote
whole, and refused the act while any accepted row of that file had drifted
without the act naming it, so one unblessed amendment held every blessed one
in its registry. It now writes the record row by row (`scripts/record_rows.py`,
new). A row the act names — a `Status` moved into acceptance, a row born
accepted, an id in `--reaccepts`, or a retired row (a named id live no longer
carries) — is copied byte for byte from live. A row it does not name keeps its
recorded text while its accepted cells, or its `SN-Refs`, `Boundary-Refs`,
`SR-Refs` or `Verifies` links, differ from live (or live no longer carries it);
every other row (one claiming no acceptance, or one whose judged cells are
unchanged, its other trace cells refreshed) follows live. Rows keep live's
order with live's bytes around them, so an act that keeps nothing writes the
live file exactly as before. A kept row no longer refuses the act: the command
prints it as `LEFT OWED`, the stamp line names it, and the act ledger entry
lists it in a new field, `kept`. An act that would write nothing over drifted
accepted text is still refused, naming every row that stays owed. The mirror
checks (`staged_snapshot_findings` at the hook, `committed_snapshot_findings`
on the history) now judge a copy at the row once the ledger holds an entry
carrying `kept`: a commit's copy must equal its parent's copy with exactly the
rows its act names taken from live, each fault named by its row, and deleting
`acts.toml` while the record stands is refused. A copy written before your
first act on this kit is judged as it was written (byte-identical to live), so
**no record needs migration**. The first `--seed` still copies whole files; a
re-seed over a standing record is an act over every registry, row by row. A
registry still on the legacy CSV carrier, or a needs file on its markdown
carrier, is copied whole as before and refused while a drifted row would be
kept: convert it with `migrate_carrier.py` to get row-by-row acts.
`refresh_refusal` now answers only for an act that would write nothing.
`intake.ROUTED_TRACED_CELLS` moved to `record_rows` and stays importable under
its old name. The trunk mint now mints a routed link restored between two acts
(the record no longer re-anchors it through another row's act), and a held
MEANING ruling on a routed link alone still mints its operator row after
another act on the same registry.

**What to do.** Nothing is forced; take your next act as before. If you still
owe the vocabulary migration, run `migrate_vocabulary.py` before your first act
on this kit: its record step copies whole files and absorbs drift, which the
checks accept only while the record holds no entry carrying `kept`. A script of
yours that called `refresh_refusal` to preview an act reads the kept rows from
the act's output or its ledger entry instead. An act brief or prompt of your own
that told a session to stop on a refusal naming an unlisted row now meets
`LEFT OWED` for that row instead. The edit to the act template moves the
retained-session identity, which hashes the template file's bytes, so a
retained adjudicator holding an actable class drains once, at its next clear
point. Your record's `README.md` is prose; refresh it from
`registries/last-accepted-README.template.md` if you like.

**Kit-owned files — overwrite:** `scripts/record_rows.py` (new),
`scripts/baseline_snapshot.py`, `scripts/acceptance_record.py`,
`scripts/intake.py`, `scripts/check_trajectory.py`, `scripts/trace.py`,
`scripts/kitlib/bootstrap_manifest.py`, `prompts/adjudicate-act.template.md`,
`skills/coordinator-cycle/references/recipes.md`,
`skills/spine-authoring/references/in-lane.md`,
`registries/last-accepted-README.template.md`.
### Requirement rows name the interfaces they constrain, with the behaviour's input set, and interface reach is reported warn-first [since bba30552f]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fourth entry, first part; apply it after the design-row entry
above. A later entry makes the reach strict and retires the direct
interface-to-test-case check.)*

**What changed.** A design row (`LLR-###`) or a system requirement (`SR-###`)
may carry `constrains = ["IF-###", ...]`, the interfaces whose behaviour it
states: the interface row states the form, the requirement what must be true
of what crosses it. Beside it, and only beside it, a design row may carry
`dimensions`, the behaviour's input set in the `gen_cases.py` grammar (one
parser, now in `kitlib/spine.py`, serves both), and `out_of_domain`, one
sentence saying what the interface does outside that set. `trace.py --strict`
fails a `constrains` id naming no live interface row, a `dimensions` cell the
grammar refuses, an `out_of_domain` that is not one sentence, and either
companion on a row constraining nothing; an empty list is refused on read. A
constraining row without both companions is counted by channel on one warning
line, never failing. `constrains` is traced and routed to adjudication when it
changes on an accepted row; `dimensions` and `out_of_domain` are accepted text.
A design row is now also placed at the owner of each interface it constrains,
in every placement reader (the component view, the dashboard's design-row
detail, the build brief, the knowledge-pack advisory, the interface-form
gate's fallback reach). `trace.py` prints an `interface coverage:` count line
and names each interface whose reach (the rows constraining it or observed at
it, then every test case verifying them or naming it) holds no test case the
harness runs, and each test case naming an interface every row it verifies
already constrains; both report warn-first, and `[checks] interfaces_check =
false` silences the coverage report. The SR template's `permutations` cell is
for system-boundary dimensions only.

**What to do.**

1. Run `python scripts/trace.py --strict` and read the `interface coverage:`
   line and the interfaces it names.
2. For each, add `constrains = ["IF-###"]` to the LLR whose text states the
   behaviour across it (an SR only at the system boundary, where no LLR states
   it), or name it in a test case's `verifies`. Each `constrains` added to an
   accepted row is a routed traced change for adjudication.
3. Where the behaviour's input is a closed set and a test drives every value,
   add `dimensions` and `out_of_domain`; each re-opens the row's acceptance.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`,
`registries/low-level-requirements.template.toml`,
`registries/system-requirements.template.toml`,
`registries/interfaces.template.toml`, `PROCESS.md` and the skills under
`skills/`.

**Project-owned files — edit:** your own `docs/requirements/interfaces.toml`
header, if you keep the template's, gains the paragraph on where an
interface's behaviour is stated; your requirement registries gain the cells as
step 2 adds them.

### Every interface reaches an executable test case through a constraining row or a naming case, under `--strict`; the direct interface-test check and its allowlist retire [since 38c34ddcb]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fourth entry, second part; apply it after the first part above,
"Requirement rows name the interfaces they constrain ...".)*

**What changed.** The two interface reports the first part added warn-first
now fail `trace.py --strict`, never the commit hook's `--strict-integrity`.
Each live interface whose reach holds no test case the harness runs is one
finding naming it (`interface coverage: IF-### reaches no test case ...`),
one reached by observation cases alone is one finding saying so, and each
interface name a test case gives that every row the case verifies already
constrains is one finding (`repeat: TC-### names IF-### ...`). `[checks]
interfaces_check = false` still silences the coverage findings and the
`interface coverage:` count line; the missing-companion line stays a warning.
`check_trajectory.py` no longer checks interface-to-test-case citations
directly: its seam-TC promotion, its "IF seam(s) are cited by no TC" count
and the allowlist's hygiene and parse rules are deleted, with the names
`check_trajectory` and `trajectory_arch` re-exported for them
(`if_tc_coverage_findings`, `if_tc_allow_hygiene_findings`,
`if_tc_allow_parse_findings`, `read_if_tc_allow`, `parse_if_tc_allow`,
`_parse_if_tc_allow_full`, `if_tc_allow_growth`, `IF_TC_ALLOW`,
`IF_TC_SEED_RE`), and the kit reads no `docs/if-tc-coverage-allow`.
`PROCESS.md` §8 states the derived rule.

**What to do.**

1. Run `python scripts/trace.py --strict` and clear the coverage findings
   first: for each interface named, add `constrains = ["IF-###"]` to the LLR
   (or, at the system boundary, the SR) whose text states its behaviour, or
   name it in a test case's `verifies`, as the first part's step 2 says. An
   interface reached by observation alone needs a test case the harness runs.
2. Drop each interface name a `repeat:` finding reports from that test case's
   `verifies`, a routed traced change for adjudication. Where the case's text
   then promises something about the interface that its rows do not state,
   amend the case's text; do not widen a row to keep the name.
3. Delete `docs/if-tc-coverage-allow` if you kept one, and drop any import of
   a retired name above from your own scripts or tests.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`,
`registries/interfaces.template.toml`, `PROCESS.md`, `PROCESS_OPTIONS.md`,
`EXAMPLE.md`, `prompts/spine-questions.md` (§0 asks of each `constrains` link
whether the interface carries what the row constrains), and
`skills/spine-authoring/` and `skills/registry-hygiene/` (the relation and the
two findings, each pointing at `PROCESS.md` §8).

**Project-owned files — edit:** `docs/if-tc-coverage-allow` (delete); your
test-case registry, as step 2 drops names; your own
`docs/requirements/interfaces.toml` header, if you keep the template's, says
`trace.py --strict` fails an interface no test case reaches.

### A design row may name one parent design row, and every walk from a requirement to its design rows walks the tree [since 263b319df]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's entry for the requirement tree; apply it after the design-row
trace-cell entry above.)*

**What changed.** A design row (`LLR-###`) may carry an optional `parent`
cell naming one other design row. Such a row is a child: it carries no
`sr_refs`, and its SRs are read up its parent chain to the top-level row the
chain ends at, which alone names its SRs. `trace.py --strict` reports, as
orphan findings naming the row whatever its status: a top-level row naming no
SR (as before), a child naming SRs, a `parent` naming no live design row or
several, each row on a cycle of parent links, and each row whose chain breaks
at one of those. `--strict-schema` asks `SR-Refs` of a top-level row only. A
parent is discharged by its own integration test case, which names the parent
itself; its children's cases do not discharge it, and the no-test finding on
a parent past `Drafted` says so. The cell is accepted text in the acceptance
record's cell split, so re-pointing an accepted row's `parent` is an amendment
of that row. One walk in `scripts/kitlib/spine.py` relates an SR and its
design rows in both directions, and every reader takes it: the orphan rules,
the review test set, the derived stage's per-phase grouping, the acceptance
brief and hierarchy, the adjudication and consolidation briefs, the context
block, the report's outline, matrix and graph, the component view, the
architecture arm's reach, the test-first order and the knowledge-pack
advisory. The interface coverage report's reach now includes the cases of
the design rows below a constraining design row. The dashboard's spine view
draws a child inside its parent, one design column per tree depth. `PROCESS.md` §4 states decomposition (b): an SR
states behaviour at the system boundary, and a design row that needs breaking
down for its parts becomes a parent of child design rows, under one
`DevStg-LLReqs` rung.

**What to do.** Nothing for existing rows: every row of a registry written
before this entry is top-level, and every report and view reads it as before.
To decompose a row, write each child with `parent = "LLR-###"` and no
`sr_refs`, give the parent its own integration test case naming it in
`verifies`, and run `python scripts/trace.py --strict`.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`,
`registries/low-level-requirements.template.toml`, `PROCESS.md`,
`prompts/spine-questions.md`, `skills/spine-authoring/` and
`skills/gate-advance/`.

**Project-owned files — edit:** none.
### A moved routed link puts its row on the acceptance surfaces and in the amendment brief, and a verdict's identity covers it [since d62f3c74b]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The acceptance model (`trace.reaccept_model`) now lists the
chain of a row that claims acceptance and whose routed traced cell
(`SN-Refs`, `Boundary-Refs` or `Constrains` on a requirement; `SR-Refs` or
`Constrains` on a design row; `Verifies` on a test case) differs from its
recorded copy, even when none of its accepted cells moved; a row whose only
moved cells are other trace cells is still not listed. Each model row carries
a new `routed` set, and its `cells` run accepted, then routed, then the other
trace cells. The acceptance brief (`trace.py --accept modified`) and
`open-items.html` group a changed row's cells under three labels, from one
shared function (`trace.changed_cell_groups`): accepted (re-acceptance owed),
adjudicated link (goes to a sitting) and other trace cell (owes no act). The
amendment brief shows each moved routed link beside the accepted cells,
marked `(link)`, shows a row whose only change is a link, and names on one
closing line every scoped row it does not show; its template asks of a link
whether the row's text states what it now points at. The verdict's row
grammar is unchanged. `acceptance_record.accepted_text_digest` now digests a
row's routed cells with its accepted cells, so a verdict's binding covers the
links, and a link moved after a verdict refuses a held act, a held claim and
the held-MEANING operator row as moved text does.

**What to do.** Regenerate the acceptance brief and the operator page: they
may now list chains they did not. After the upgrade, a verdict's binding
written before it no longer matches a held row that carries any routed link,
so every consumer of that binding fails closed for the row. So before
upgrading, take every held CLARITY act still owed under a verdict you have
already bound, **and land it on trunk**: the merge slot judges each lane
commit again with the upgraded code, so an act taken on a lane but not yet
landed is refused at landing, naming both digests. Any such row left over
after the upgrade (an act not taken, or taken and refused at landing; drop
the refused act commit from its lane) is re-sat: compose the amendment brief
again, which now shows the row's links, and bind the new verdict. A held
MEANING verdict bound before the upgrade on such a row mints no operator row
after it, so that row stays owed and is re-sat the same way. A binding on a
row with no routed link reads as before. If you override
`adjudicate-amendment.template.md`, carry its new LINKS paragraph and labels
into your copy. The template edit moves the retained-session identity, which
hashes the template file's bytes, so a retained adjudicator whose classes
include the amendment brief drains once, at its next clear point. A script of
yours that reads `reaccept_model` can read `routed`; the other keys are
unchanged.

**Kit-owned files — overwrite:** `scripts/trace.py`,
`scripts/baseline_snapshot.py`, `scripts/record_rows.py`,
`scripts/acceptance_record.py`, `scripts/amendment_brief.py`,
`scripts/gen_open_items.py`, `scripts/adjudicate_act.py`,
`scripts/held_status.py`, `prompts/adjudicate-amendment.template.md`,
`prompts/CATALOG.md`.

**Project-owned files — edit:** none.

### The parent-first rule reads a child design row's parent link [since c7d6bd6f4]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The parent-first rule (`scripts/kitlib/spine.py`) judged
three kinds of parent: a requirement's needs, a design row's requirements
(`sr_refs`) and a test case's verified rows. A child design row's `parent`
(the requirement-tree entry above) is now a fourth: an accepted (`Accepted`
or `Founded`) child design row whose `parent` names a declared design row
that is not accepted is one parent-first finding, worded as the others.
Every route that reads the rule takes it with no change of its own:
`trace.py --strict-integrity` (and `--strict`) reports a standing case; the
pre-commit `parent-first` step and the merge slot's lane-commit walk refuse a
commit that moves either status into one; a derived act names such a child's
flip as waiting while its parent stays unaccepted after the act. The edge
keeps the rule's exclusions and the commit judgement's status-movement
condition: a `parent` naming an SR, an undeclared id or a `-000` row is not
judged here (the orphan rules report it), and a commit that moves neither
status is not refused. The `spine-authoring` skill's statement of the rule
names the edge.

**What to do.** Nothing for a registry whose design rows carry no `parent`.
Where one does, run `python scripts/trace.py --strict-integrity`: each child
accepted under a parent design row that is not accepted is now a finding,
cleared by accepting the parent in its own acceptance act or returning the
child to `Drafted`.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`skills/spine-authoring/SKILL.md`.

**Project-owned files — edit:** none.

### The vocabulary migrator writes no record copy once the record holds a row-by-row act, and refuses a run while that record keeps an earlier spelling [since c7d6bd6f4]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `migrate_vocabulary.py` now reads the acceptance record's
act ledger before any step. While no entry carries `kept` (a record from
before your first act on the row-by-row writer), it behaves as before: it
moves the record, respells the ledger and writes each copy equal to live.
Once an entry carries `kept`, an empty list included, the record is judged
at the row, and a copy written equal to live would carry a kept row's text
in with no act, which the hook refuses. So, if the record is in the current
vocabulary (`docs/archive/last_accepted/`, ledger keys `accepted` and
`reaccepted`, no earlier spelling in a copy), the record step writes no copy:
`--check` no longer reports a kept or drifted row as owed, and a run for your
other files leaves the record as it is, so its commit passes the hook. If the
record still stores an earlier spelling (`docs/archive/last_approved/`
present, an entry keyed `approved` or `reattested`, or a copy holding one),
the migrator refuses the whole run before writing anything, names each file
holding one and the ledger, and exits 1, `--check` included;
`check_vocab.py` reports the refusal (`spellings_owed`). It refuses the whole
run rather than only the record's files, because respelling the live
registries beside an unrespelled record would leave the two in different
vocabularies. Separately, the Markdown link walk no longer reads your
`OPERATOR_SCRATCHPAD.md` (or the file under its earlier name): it used to
read it, and could rewrite a link in it, on every run and every
`check_vocab.py` run. It also leaves a link written inside an inline code
span or a fenced code block as it is: such a link is code, and it used to be
rewritten.

**What to do.** Nothing, if you ran the migrator before your first act on
this kit, as the entry "An acceptance act records only the rows it names; a
drifted row no longer blocks its registry" asks. If it refuses: return the
record to its state before the first act whose ledger entry carries `kept`
(for a record the snapshot command seeded over an unmigrated repository,
remove that seeded `docs/archive/last_accepted/` so the earlier record
stands alone), run the migrator, then take again the acts taken since.

**Kit-owned files — overwrite:** `scripts/migrate_vocabulary.py`.

**Project-owned files — edit:** none.

### The amendment brief shows a linked row's whole accepted text and lists the rows its moved links name [since ec188f984]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** For a scoped row with a moved adjudicated link, the
amendment brief now also shows the row's other nonempty accepted cells, as
they now read, under an "unmoved" label after its moved cells. After the
shown rows, a new section lists once each id a moved link names, before or
after: a need by its statement; a boundary crossing by its direction, entity
and what it carries; a requirement or design row by its title and
requirement or detail; an interface by its channel, owner and the
`Contract IF-###:` body one file states, or its `data` cell when none does.
Each listed cell is shown on one line, clipped at 2,400 characters with the
clip stated; an id naming no live row is listed as such, and a row also
shown for judgement is listed as shown above. The section is labelled
context: not under judgement and in no `JUDGED-TEXT` identity. The identity
and every reader of a binding are unchanged.

**What to do.** If you override `adjudicate-amendment.template.md`, add the
new `{linked}` slot under its heading, and carry the identity heading and
the LINKS sentence into your copy: the strict fill refuses an override
without the slot, naming it, and the loop holds the amendment row until it
is added. Bindings written before the upgrade read as before. The template
edit moves the retained-session identity, which hashes the template file's
bytes, so a retained adjudicator whose classes include the amendment brief
drains once. Composing a brief whose links name interfaces now runs the
contract harvest once (seconds on a large tree).

**Kit-owned files — overwrite:** `scripts/amendment_brief.py`,
`scripts/adjudicate_brief.py`, `prompts/adjudicate-amendment.template.md`,
`prompts/CATALOG.md`.

**Project-owned files — edit:** none.

### The component view's header states placement through `constrains` too [since d1571e8fc]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The generated component view's header said a design row
sits at the owner component of each interface a test case verifying it
names, the placement before `constrains` existed. It now says a design row
sits at the owner component of each interface its `constrains` cell names
and of each interface a test case verifying it names, and that `[unplaced]
llr_refs` lists the rows placed by neither. The generator's own description
says the same. Only that explanatory text moved: where each row is placed,
the view's tables and the freshness check are unchanged.

**What to do.** After overwriting the generator, run
`python scripts/gen_components.py` once and commit the regenerated
`docs/requirements/components.derived.toml`: until then its `--check`
reports the committed view stale, since the header is part of the compared
bytes. Only the header's lines change.

**Kit-owned files — overwrite:** `scripts/gen_components.py`.

### A brief whose text carries a judged-text identity line its composer did not write is refused [since c31642461]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** An adjudication brief, of any kind, is refused at
composition when a line of its composed text has the shape of a judged-text
identity line (`JUDGED-TEXT: <row id> <digest>`) and is not one its own
identity section wrote: a line of a registry cell shown verbatim, of a later
section of a combined sitting (a first-acceptance row's cell, a Done-when
change's context), of the perspectives or of a template override. The
composed text must read as exactly the identity lines its composer wrote, as
one block naming each row once: a line the composer wrote that a template
override moved off the start of its line (so the reader skips it) refuses
the brief, and so do lines split apart or naming a row twice. A brief whose
identity lines end its text is refused too. The refusal names the row
id the line names and where it sits: its line, the row whose shown text
holds it, and the heading above it (in a combined sitting, the section).
Reserving a sitting from a brief file now refuses, writing no binding, a
brief whose identity lines are not one block of distinct rows, or that holds
any while requesting no amendment, so text added to a composed brief after
its composition (an appended section) cannot add or replace an identity
either: `coordinator_adjudicate.py adjudicate` exits 2 naming each such
line. Before, the binding recorded such a line as an identity: one naming a
row not shown added an identity, and one after the genuine line replaced
that row's digest. The binding's format and every reader of it are
unchanged.

**What to do.** Nothing, unless a row, spec, hat roster or template of yours
holds such a line at the start of a line, or you append text holding one to
a composed brief: the sitting is then held (the loop stops asking for an
operator with the reason; a composer prints it and writes no brief; the
coordinator's command refuses before launch). Reword that line, for example
by indenting it or quoting it inline, and compose again. If you override an
adjudication template (the amendment brief's, or any whose sections a
combined sitting composes), keep closing text after its `{identity}` slot,
since a brief whose identity block ends its text now refuses, and keep
`{identity}` alone at the start of its line, so every identity line sits at
column 0: an indented or inlined slot now refuses, where before the binding
silently recorded nothing for the rows it hid. Bindings written before the
upgrade read as before. No shipped template changes, so no retained
adjudicator drains.

**Kit-owned files — overwrite:** `scripts/adjudicate_brief.py`,
`scripts/coordinator_adjudicate.py`.

### The landing rules move out of the acceptance record into their own module [since 9e8eb6e57]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The rules the landing runs on top of the acceptance record
move, unchanged, out of `scripts/acceptance_record.py` into a new
`scripts/landing_rules.py`. These 33 names move, and `acceptance_record` no
longer defines any of them:

- the ruling sync (17): the constants `OPEN_ITEMS_REGISTRY`, `WORK_DIR`,
  `ARCHIVE_WORK_DIR` and `_PENDING`; the git aliases `_git_paths` and
  `_show`; and `_tree_specs`, `_registry_states`, `_ruled_items`,
  `_citing_rows`, `_sync_gap`, `_raw_done_when`, `ruling_sync_lines`,
  `_judged_lines`, `_sync_lines`, `staged_ruling_sync_lines` and
  `commit_ruling_sync_lines`;
- the parent-first judgement (7): `parent_first_tiers`,
  `_parent_first_names`, `_status_moved`, `_parent_statuses`,
  `parent_first_lines`, `staged_parent_first_lines` and
  `commit_parent_first_lines`;
- the trunk mint's settled-amendment filter and held-act arms (9):
  `_latest_reaccept`, `_no_later_writer`, `_row_settled`, `_routed_unmoved`,
  `_tier_sides`, `_settled_row`, `settled_amendments`, `unanchored_rows` and
  `text_as_bound`.

Every finding, refusal, its wording and its order are unchanged. `acceptance_record` keeps
the two-tree comparison, the mirror rules, the merge slot's acceptance-act
refusal, the judged-text identity (`accepted_text_digest`) and the readers
the new module calls. `integrate.py`, `intake.py` and `text_then_act.py`
import the new module unguarded, so a scaffold without it cannot merge, mint
or run the hook's text-then-act step.

**What to do.** Copy the new file in with the overwrite. There is no
compatibility shim: `acceptance_record` keeps no second name for any of the
33, so a script or test of your project that imports one of them from
`acceptance_record` (or reads it as an attribute of that module, or
monkeypatches it there) fails until it imports it from `landing_rules`
instead. No registry or setting changes.

**Kit-owned files — overwrite:** `scripts/landing_rules.py` (new),
`scripts/acceptance_record.py`, `scripts/check.py`, `scripts/integrate.py`,
`scripts/intake.py`, `scripts/text_then_act.py`, `scripts/adjudicate_act.py`,
`scripts/kitlib/bootstrap_manifest.py`, `scripts/kitlib/git.py`,
`scripts/kitlib/decisions.py`, `README.md`.

**Project-owned files — edit:** none.

### The complexity census names an absent baseline, and a warn-mode divergence prints WARN [since b8e91e7cd]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Run with no `docs/complexity-baseline` (outside
`--report` and `--restamp`), `scripts/check_complexity.py` now prints one
`OK` line naming the absent baseline, then each function over the threshold
with its cognitive score and source lines (the rows `--restamp` would
write), and exits 0 in `warn` and `enforce` mode alike: an unstamped
repository reports the bare census, as SR-183 states, and with no baseline
there is no divergence for enforce mode to fail on. Before, it compared
against an empty baseline, printed each over-threshold function as `FAIL
... cognitive None -> N`, and `--mode enforce` exited 1. **So `--mode
enforce` with no baseline now exits 0 with the bare census.** Separately, in
the default `warn` mode a divergence from a stamped baseline now prints
`WARN` where it printed `FAIL`; its exit code is unchanged (0), and `--mode
enforce` still prints `FAIL` and exits 1 on a divergence.

**What to do.** Nothing with a stamped baseline. A repository that relies on
`--mode enforce` failing when it has no baseline must stamp one (run
`scripts/check_complexity.py --restamp` with the same `--root` and
`--include` arguments its step passes, then review and commit
`docs/complexity-baseline`): until it does, the step passes and prints the
census. A script that matched `FAIL` in warn-mode output matches
`WARN` now.

**Kit-owned files — overwrite:** `scripts/check_complexity.py`.

**Project-owned files — edit:** none.

### The assumption gate's steps name each registry they read that the tree lacks [since 8c534943e]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Each step of `scripts/check_assumption_gate.py` run on a
tree lacking a registry it reads now prints one line, `<step>: absent, read
as empty: <path>, ...`, immediately before its summary line, naming each
such registry (and `docs/test/observations/` for the release step's
observation records). The line carries no label and is no finding: the
`FAIL:` and `ADVISORY:` lines, the summary line and the exit code are
unchanged, and a tree holding every registry a step reads prints exactly as
before. A file present but holding no row is not named. On a fresh
scaffold, which holds every registry but no observation records,
`assumption-evidence` now prints `assumption-evidence: absent, read as
empty: docs/test/observations/` until a first record is written.

**What to do.** Nothing, unless a script reads the step's output by line
position or treats every line but the summary as a finding: match the
`FAIL: ` and `ADVISORY: ` lines and the summary line by their prefixes.

**Kit-owned files — overwrite:** `scripts/check_assumption_gate.py`.

**Project-owned files — edit:** none.

### The traceability check labels a finding advisory on a run whose flags do not gate its class [since 8c534943e]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `scripts/trace.py` prints three finding classes on every
run: requirement form, spine stand-alone and acceptance record. Each now
carries `FINDING (<class>)` only on a run whose flags make the class fail
it: `--strict` for all three, and `--strict-integrity` for the acceptance
record. On a run whose flags do not gate the class the line reads `WARNING
(advisory): <message>`, the label the check's other advisories carry, where
it read `FINDING (<class>): <message>`. That covers a run with neither flag,
for all three classes, and **a run with `--strict-integrity` alone, for the
requirement form and spine stand-alone classes: the run the pre-commit hook
makes on every commit, and the registry-integrity step `check.py` runs from
the first rung**, so a project with such findings sees them as advisories
there now. The message is unchanged, and no exit code moves: those runs
exited 0 before and still do. A `--strict` run's output is unchanged, as are
the summary line's counters and `docs/test/report.md`.

**What to do.** Nothing, unless a script or test of yours reads
`trace.py`'s output. One that counts `FINDING (requirement form)`, `FINDING
(spine stand-alone)` or `FINDING (acceptance record)` lines on a run without
the flag that gates the class finds none now: run it with that flag, read
the summary line's `form-findings=`, `provenance-findings=` or
`acceptance-record=` counter, or match the message after `WARNING
(advisory): `. One that read any `FINDING` line as a failure was wrong on
those runs and is right now; one that counts `WARNING (advisory)` lines
counts these findings among them.

**Kit-owned files — overwrite:** `scripts/trace.py`.

**Project-owned files — edit:** none.

### The carrier migration keeps a row's own channel beside retired cells, and a converting run that finds a loss writes nothing [since 11b29c30f]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Two modes of `scripts/migrate_carrier.py`.

`--if-shape` rewrote a row of `interfaces.toml` that carries a `channel`
cell beside one or more retired
cells (`provider`, `req_refs`, `signal`, `signal_note`) as it rewrites a row
with no channel. It added a seeded `channel` beside the row's own, the
re-read of the rewrite refused the duplicate key (`TOMLDecodeError: Cannot
overwrite a value`), and the run stopped with a traceback, writing nothing.
So one such row stopped the migration of every other row, `--check`
included. Such a row now keeps its own channel and gains no seeded one. Its
retired cells go, and its owner is derived as for a row with no channel: the
stated `provider`, else the owner design row's one module, else left as
written and reported. The report names it: `IF-###: channel '<value>' kept
from the row, none seeded — ...`. A row with no channel and a row already in
the current shape are rewritten exactly as before, and the `-000` example row
is still left as written.

The default converting mode (no flag) wrote each converted `.toml` beside its
source as it went. So a run that printed `LOSSY` lines and exited 1 had
already written every registry it converted, the lossy ones included. (The
entry "The spine's four registries become ONE TOML CARRIER" says the write
path refuses a lossy conversion; until now it refused only in its exit code.)
A writing run now converts and compares every registry it converts in memory
first, the four spine registries and the off-spine ones alike. It writes none
of them when it prints any `LOSSY` line. A clean run writes every converted
registry as before, in the same order and with the same bytes. Its output and
exit code are unchanged. On a refused run the per-registry `<source> -> <file>
(N rows, B bytes)` lines still print, as they always have under `--check`,
naming the file a clean run would write.

**What to do.** If an `--if-shape` run stopped on the duplicate-key error,
overwrite the script and run it again, `python
<kit>/scripts/migrate_carrier.py --if-shape --check` and then without
`--check`. Confirm each kept channel the report names as you confirm each
seeded one.

If you kept the `.toml` files from a converting run that printed `LOSSY`
lines, each registry those lines named lost the cells they named; the others
converted clean. The rerun below rewrites every registry whose `.md` or `.csv`
source is beside its `.toml`, not only the named ones, so keep and reconcile
each of those:

1. Bring back the `.md` or `.csv` source of each registry the `LOSSY` lines
   named. It is still beside the file unless you removed it; if you did, `git
   show <commit before the conversion>:<source path> > <source path>`.
2. Fix the source rows the findings name.
3. List the registries the rerun will rewrite. The converter converts exactly
   the registries whose source file exists, and `python
   <kit>/scripts/migrate_carrier.py --root . --check` prints one `<source> ->
   <file>` line for each, whether or not it reports the round trip clean.
   Move every listed `<file>` aside: the named ones, and any clean one whose
   source is still beside it.
4. Run `python <kit>/scripts/migrate_carrier.py --root . --check` until it
   reports `round-trip clean.`, then run it without `--check`.
5. Diff each new `.toml` against the copy you moved aside (`git diff
   --no-index`). For a named registry the diff shows what the lossy write lost
   and what you have edited since; for any other, what you have edited since.
   Carry your later edits across before you remove the sources again.

Nothing to do if every converting run you kept ended `round-trip clean.`

**Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.

**Project-owned files — edit:** none.

### The spec move leaves a moved spec's own link that resolves only from its destination as written [since 11b29c30f]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `scripts/spec_move.py` still re-relativises a moved
file's own relative links against its new directory, except a link that
does not resolve from the old directory but does from the new one: that
link is now left as written. A link resolves when the path it names, its
`#fragment` set aside, exists in the tree the move runs on; a path the same
move vacates counts as existing, so a link to the moved file itself or to a
sibling it moves still ends at that file's new path. A link resolving from
the old directory, or from neither, is rebased exactly as before, so a spec
whose links were all written for where it sat moves as it did. Your closing
sessions see it at a close: a `## Deliverable` link written for
`docs/archive/work/complete/`, one directory deeper than
`docs/work/queued/`, which the close move used to push one directory deeper
still (broken from both places), now survives the move and passes the link
check. `spec_move.expected_rebase` takes an optional `resolves` predicate;
without one it rebases every link as before, which is what
`scripts/trunk_step.py`'s log compile still does. The inbound redirect is
unchanged.

**What to do.** Nothing. A closing session that wrote its Deliverable links
for the spec's queued location, or fixed them by hand after the move, may
keep doing so; links written for the final location now work too. A script
of yours that predicts a move's own rewrite with `spec_move.expected_rebase`
passes `resolves=spec_move.path_resolver(root, [src])` over the tree the
move ran on.

**Kit-owned files — overwrite:** `scripts/spec_move.py`.

**Project-owned files — edit:** none.

### The carrier conversion refuses a spine row carrying a cell past its header, and a cell the conversion re-typed [since 274dd611e]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The default converting mode of `scripts/migrate_carrier.py`,
`--check` and writing alike, refuses two losses it passed.

A row of a spine registry (`system-requirements.csv`,
`low-level-requirements.csv`, `test-cases.csv`) carrying more cells than its
header converted with no finding, and the cells past the header were gone
from the converted file, which a writing run wrote. Such a row is now a
finding worded as the off-spine registries' always was, `LOSSY - <registry>:
'<first cell>': N cell(s) past the M-column header`, and the run exits 1
writing nothing. **A spine row with a trailing comma is now refused.** A row
ending in an empty cell past its header, such as `SR-001,Adder,Accepted,`
under a three-column header, prints `LOSSY -
docs/requirements/system-requirements.csv: 'SR-001': 1 cell(s) past the
3-column header`, naming the row, as such a row in `open-items.csv` or
`agents.csv` always was. A line of nothing but commas is still skipped. The
`REFUSED - N cell(s) did not survive the round-trip` line counts the `LOSSY`
lines, so a row with two cells past its header counts once.

The round-trip comparison judged each cell by its text alone, so a cell
re-emitted in another type compared clean: an integer as a string (`phase =
"3"`), a reference array as one string (`sn_refs = "SN-001;SN-002"`) or with
two references merged into one element (`sn_refs = ["SN-001 SN-002"]`), a
string as a number (`version = 4.8`). Each cell is now judged in its column's
type first, a reference cell element by element: `LOSSY - <registry>
<id>.<key>: re-typed, expected <type> and re-read <type> <value>`. The script
emits every cell in its column's type, so this line appears only when
something altered the conversion. Every finding a run printed before it
still prints, in the same words, and a clean run's output and files are
unchanged.

**What to do.** If a converting run now reports a row past its header, open
that registry's `.csv` at the row it names. A cell past the header is a comma
inside an unquoted cell (quote the cell), a column nobody declared (add it to
the header, or move its content into a declared cell), or a trailing comma
(delete it). Run `python <kit>/scripts/migrate_carrier.py --root . --check`
until it reports `round-trip clean.`, then run it without `--check`.

If your spine registries were converted before this change, a row past its
header lost its stray cells from the converted `.toml` with no finding. To
find any: in a scratch copy of the repository, bring back each spine
registry's `.csv` (`git show <commit before the conversion>:<source path> >
<source path>`) and run `python <kit>/scripts/migrate_carrier.py --root
<scratch copy> --check`. Each `past the M-column header` line names a row;
where that row's cells past the header hold text, your `.toml` lacks it, so
carry it into that row by hand. A trailing comma lost nothing. Nothing to do
if no such line appears. A re-typed line owes nothing: the script emits every
cell in its column's type, so a conversion it made holds none.

**Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.

**Project-owned files — edit:** none.

### The carrier conversion refuses a row with an empty id cell, and no longer refuses a padded integer cell [since 5c89676de]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The default converting mode of `scripts/migrate_carrier.py`,
`--check` and writing alike, changes two verdicts.

**A row with an empty id cell is now refused.** A row of a comma-separated
registry, on the spine (`system-requirements.csv`,
`low-level-requirements.csv`, `test-cases.csv`) or off it (`open-items.csv`,
`agents.csv`, `interfaces.csv`, `components.csv`), whose id cell was empty
or blank while another of its cells held text, was dropped with no finding:
the converted `.toml` lacked the row, and a writing run wrote it so. Such a
row is now a finding naming the registry and the line of the file the row
starts on, `LOSSY - <registry>: line <n>: a row with an empty <id column>
cell`, for example `LOSSY - docs/requirements/system-requirements.csv: line
3: a row with an empty SR-ID cell`, and the run exits 1 writing nothing. A
line of nothing but commas is still skipped. A row with an empty id cell
and cells past its header prints both lines.

**A padded integer cell is no longer refused.** The script writes an
integer column's cell (`Phase`, `MaxAge`, `SampleSize`, `MinWorkItems`)
without the whitespace around it, `phase = 3` for ` 3 ` and `phase =
"later"` for ` later `, but its round-trip comparison held the untrimmed
cell and refused the conversion: `LOSSY - <registry> SR-001.phase: ' 3 ' ->
'3'`. It now trims the source cell the same way before comparing, so such
a cell converts clean. A value that does not survive is still refused, and
its line now quotes the source cell trimmed (`'3' -> '4'`, where it printed
`' 3 ' -> '4'`). A text cell's whitespace is still content, and a change to
it is still refused.

**What to do.** If a converting run now reports a row with an empty id
cell, open that registry's `.csv` at the line it names. Give the row the id
it should have, or delete the line if the registry should not hold it. Run
`python <kit>/scripts/migrate_carrier.py --root . --check` until it reports
`round-trip clean.`, then run it without `--check`.

If your registries were converted before this change, a row with an empty
id cell was dropped from the converted `.toml` with no finding. To find
any: in a scratch copy of the repository, bring back each registry's `.csv`
(`git show <commit before the conversion>:<source path> > <source path>`)
and run `python <kit>/scripts/migrate_carrier.py --root <scratch copy>
--check`. Each `a row with an empty ... cell` line names a row your `.toml`
lacks; carry its cells into the registry by hand, under the id it should
have had. Nothing to do if no such line appears. A padded integer cell owes
nothing: a conversion that went through held none, and one refused for its
padding alone now converts.

**Kit-owned files — overwrite:** `scripts/migrate_carrier.py`.

**Project-owned files — edit:** none.

### The traceability check prints an acceptance-record finding once, under its own class [since b912c3250]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** On a run carrying `--strict`, `--strict-integrity` or
both, `scripts/trace.py` printed each acceptance-record finding twice: as
`FINDING (acceptance record): <message>`, and again, with the same message,
as `FINDING (integrity): <message>`, because the record's findings count in
the integrity class. The second line is gone: the finding prints once, as
`FINDING (acceptance record): <message>`. The integrity class still counts
it, so the summary line's `integrity=` and `acceptance-record=` counters,
the exit code and what each flag gates are unchanged, and
`docs/test/report.md` still lists it under Integrity. Every other integrity
finding still prints as `FINDING (integrity)`. The integrity lines' cut
line, `... +N more integrity finding(s) in the report`, now counts only the
integrity findings the run left unprinted, so it no longer counts an
acceptance-record finding printed above it. A run with neither flag is
unchanged.

**What to do.** Nothing, unless a script or test of yours reads
`trace.py`'s output. One that matched an acceptance-record message after
`FINDING (integrity): ` finds it after `FINDING (acceptance record): `
now. One that counted `FINDING (integrity)` lines finds one fewer for each
acceptance-record finding: count the `FINDING (acceptance record)` lines
too, or read the summary line's `integrity=` counter.

**Kit-owned files — overwrite:** `scripts/trace.py`.

**Project-owned files — edit:** none.

### The blackout code's implementing tags name the blackout pause's own design row [since 5c89676de]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only `Implements:` tags. The kit's
own design row for the coordinator's context guard, LLR-300, was re-cut, and
the blackout pause moved to its own row, LLR-564. The code realizing the
pause now names LLR-564 (and SR-237) in place of LLR-300:

- the coordinator guard's reading of a main session's launch;
- its model-CLI names;
- its window check;
- the quote-aware command-line reader in `scripts/kitlib/shell_line.py`.

The hook entry point and the blackout handler carry both rows. These ids
belong to the kit's own traceability spine, so they name nothing in your
registries.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/coordinator_guard.py`,
`scripts/kitlib/shell_line.py`.

**Project-owned files — edit:** none.

### An interface's contract has one home at a time: its row's `data` cell until code states a body, then the body, with the cell generated and the hand-over checked warn-first [since a07e7ffac]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fifth entry, first part; apply it after the two interface-coverage
entries above. A later entry makes the hand-over, the stale cell and the
crossing `call` form strict.)*

**What changed.** An interface's contract lives in one place at a time. Until
a file on the declared scan surface states its `Contract IF-###:` body, the
row's `data` cell is the contract; once exactly one file states it, the whole
body is the form (two files stating it is the one-body rule's finding, and no
form is read until one is removed). A body now keeps its line breaks (each line stripped), and
the new `scripts/contract_home.py` is the one reader of where a contract
lives (`effective_contracts`): the interface reference gains a "Forms on the
row" section for each interface no file states, and the amendment brief's
linked interface reads through it. `python scripts/trace.py --regen-forms`
writes each `data` cell as its body's form, line breaks kept, into the TOML
carrier only. Every finding below is a warning, never an exit code:
a stale cell (a body whose cell is not its form, compared after line endings
become LF, each line is stripped, empty lines are dropped and the rest joined
with single spaces) is listed in `trace.py`'s report, its console printing ten
and one line counting the rest, and `check_trajectory.py` prints one line
counting them; the commit hook runs a new `contract-handover` step (`check.py
--contract-handover`) and the merge slot rides the same judgement over each
lane commit, each printing its lines as warnings and refusing nothing, naming
a stale cell, a body introduced unlike the parent's cell or while the cell changes,
and a body removed with no move to another file or retirement of the row;
and `trace.py` lists, its console cut the same way, each crossing `call` row
(its far side another component or an external party) whose form is not `request: <what is passed>; answer:
<what returns>`, or writes as code (backticked, with an underscore, an
internal capital, or followed by `(`) a name the shipped scripts define. The
160-character `data` ceiling is retired: a form cell is as long as the form.

**What to do.**

1. Run `python scripts/trace.py --regen-forms` once and commit the registry:
   every cell becomes its body's form and nothing is stale.
2. Shrink each body to its form: move each behavioural sentence (which value
   when, a refusal, a side effect) into the design row, or at the system
   boundary the requirement, whose `constrains` names the interface, or delete
   it where that row already states it; keep symbol names in the docstring
   outside the body; rerun `--regen-forms` in the same commit.
3. Rewrite each crossing `call` body as `request: ...; answer: ...`.
4. Give a `file`-channel form the artifact's class, not its path.
5. Never change a row's cell and introduce its body in one commit, and never
   delete a body without moving it or retiring the row.

**Kit-owned files — overwrite:** every file the kit ships under `scripts/`
(`contract_home.py` new), `hooks/pre-commit`,
`registries/interfaces.template.toml`, `PROCESS.md`.

**Project-owned files — edit:** your `docs/requirements/interfaces.toml` (its
cells as step 1 writes them, and its header's `data` paragraph if you keep the
template's), your bodies and your design rows as steps 2 to 5 change them.

### The kit's checks', generators' and run menu's contract bodies are their forms [since f8b91907a]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fifth entry, second part; apply it after the entry above. It
changes no behaviour.)*

**What changed.** The `Contract IF-###:` bodies in the kit's check,
generator, run-menu, session and guard scripts, in its two hooks, its
dev-setup template and three directory READMEs (`scripts/README.md`,
`registries/README.md`, `skills/README.md`) now state each interface's form
alone. The behaviour those bodies described (which value when, a refusal, a
side effect) is stated in the kit's design rows and, for each interface, in
the kit's interface reference. No exit code, output or command line changed:
each changed script's code is the same with its docstring set aside, and the
hooks and the dev-setup template differ only in comment lines. Twenty-five of
the changed scripts build their `--help` text from their docstring: the
contract paragraphs in that help text now state forms alone, no longer the
behaviour sentences, and the help prose around them is unchanged.
Thirteen statements the kit's coordinator granted as docstring exceptions stay
as plain prose beside the bodies, claimed by no design row.

**What to do.** Nothing is required. A project that copied a kit body's text
into its own registry's `data` cell regenerates that cell (the entry above,
step 1). Read the behaviour a kit script's contract paragraphs used to state
in the kit's design rows or its interface reference.

**Kit-owned files — overwrite:** the changed files under `scripts/` (their
docstrings only), `hooks/pre-commit` and `hooks/pre-push` (comments only),
`scripts/dev-setup.template.sh` (comments only), `scripts/README.md`,
`registries/README.md`, `skills/README.md`.

**Project-owned files:** none.

### The kit's spine readers', traceability check's and acceptance machinery's contract bodies are their forms [since 57a7cbd72]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fifth entry, third part; apply it after the entry above. It
changes no behaviour.)*

**What changed.** The `Contract IF-###:` bodies in the kit's spine carrier,
traceability check, trajectory check, scheduler, stage producer,
architecture-map generator, plan-coverage gate, migrations, acceptance record,
baseline snapshot, observation writer, retirement command and the assumption,
frame, authority, held-status, secret-class and absolute-term rules, and in
`scripts/README.md`, now state each interface's form alone: each crossing call
form reads `request: ...; answer: ...` and names no symbol, and each file form
names its artifact by class. The behaviour those bodies described (which value
when, a refusal, a side effect) is stated in the kit's design rows and, for
each interface, in the kit's interface reference. No exit code, output form or
command line changed: each changed script's code is the same with its
docstrings set aside. Eight of the changed scripts (the traceability check,
the trajectory check, the stage producer, the architecture-map generator, the
scheduler, the work-item converter, the observation writer and the retirement
command) build their `--help` text from their docstring: the contract
paragraphs in that help text now state forms alone, each followed by a short
plain paragraph carrying what left the body (the binding names, commentary
kept for a reader, and the statements the kit's coordinator granted as
docstring exceptions); the help prose around them is unchanged, but for the
trajectory check's usage line, which now gives its exit 2 as what it always
was, a command line the parser refuses. The granted statements stay as plain
prose beside the bodies, claimed by no design row; four statements of the
held-status rule stay as prose until the kit's next slice states them.

**What to do.** Nothing is required. A project that copied a kit body's text
into its own registry's `data` cell regenerates that cell (variant F's fifth
entry, step 1). Read the behaviour a kit script's contract paragraphs used to
state in the kit's design rows or its interface reference.

**Kit-owned files — overwrite:** the changed files under `scripts/` (their
docstrings and comments only) and `scripts/README.md`.

**Project-owned files:** none.

### The kit's coordination machinery's contract bodies are their forms [since af48c5cdd]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fifth entry, fourth part; apply it after the entry above. It
changes no behaviour.)*

**What changed.** The `Contract IF-###:` bodies in the kit's coordinator
guard, integrator, trunk step, station vocabulary, scheduler tables, landing
rules, commit-hooks check, session service, session adapters and keep,
coordinator adjudication, brief composer, sitting grammar, act derivation,
verdict, dispute and re-judge readers, review brief, review scorer, intake
commands, Done-when readers, decisions record, plan gate, adoption record,
agent loop, agent-common reads, prompt catalogue, agent policy, observation
cadence, usage ingest and bookkeeping commit now state each interface's form
alone: each crossing call form reads `request: ...; answer: ...` and names
no symbol, and each file form names its artifact by class. One interface
that had no body, the agent-common module's git call and trunk-name reader,
now has one, equal to its registry cell. The behaviour those bodies
described (which value when, a refusal, a side effect) is stated in the
kit's design rows and, for each interface, in the kit's interface reference.
No exit code, output form or command line changed: each changed script's
code is the same with its docstrings set aside. Seven of the changed scripts
(the agent loop, the intake, the integrator, the prompt catalogue, the
review brief, the scheduler and the trunk step) build their `--help` text
from their docstring: the contract paragraphs in that help text now state
forms alone, each followed by a short plain paragraph carrying what left the
body (the binding names, commentary kept for a reader, and the statements
the kit's coordinator granted as docstring exceptions); the help prose
around them is unchanged but for two corrections to what the code always
did: the integrator's now says that the claim's bookkeeping commit advances
the trunk under the dispatch lock, outside the merge slot, and the agent
loop's exit-code list now names 12 (the commit-check failure cap) and a
command line the parser refuses among the reasons for 2. The re-judge
module's docstring now says it writes a scratch directory per judged
revision and files nothing. The held-status module's paragraph holding four
statements for this change is gone: the kit's design row states three of
them, and the fourth, that an unreadable delta currently reads as no status
move, stays as plain prose beside its body, a known gap rather than an
obligation.

**What to do.** Nothing is required. A project that copied a kit body's text
into its own registry's `data` cell regenerates that cell (variant F's fifth
entry, step 1). Read the behaviour a kit script's contract paragraphs used to
state in the kit's design rows or its interface reference.

**Kit-owned files — overwrite:** the changed files under `scripts/` (their
docstrings only).

**Project-owned files:** none.

### The contract hand-over, the stale cell and the crossing `call` form fail their checks, and a design row constraining an interface is discharged only while its contract is stated in its component [since 5e31dceb7]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's fifth entry, last part; apply it after the four entries above,
and only once the first one's steps are done: this entry makes their
warnings failures.)*

**What changed.** Every finding the first part of this entry introduced as a
warning now fails its check, and the discharge rule gains an interface half.

- The commit hook's `contract-handover` step (`check.py --contract-handover`)
  prints each hand-over refusal as a `FAIL` line and exits 1, so the commit is
  refused: a stale cell, a body introduced unlike the parent's cell or while
  the cell changes, a body removed with no move to another file and no
  retirement of its row, or a change list git cannot produce. With none it
  prints `ok` and exits 0. The merge slot asks the same of each lane commit
  and refuses the lane at the first commit with a refusal.
- `trace.py --strict` reports a stale `data` cell, and a crossing `call` row
  (its far side another component or an external party) whose form is not
  `request: <what is passed>; answer: <what returns>` or writes as code a name
  the shipped scripts define, as interface findings: they count in
  `interface-findings=` and fail the run. Its report lists each under
  "Interface seams"; its console prints the first ten interface findings and
  one line counting the rest. The console cut the warnings used is gone.
- `check_trajectory.py` prints its one line counting the stale cells as a
  `WARN` on a plain run and as an `ERROR` under `--strict`, which then exits 1.
- A design row past `Drafted` whose `constrains` cell names a live interface
  is discharged only while exactly one file on the scan surface states that
  interface's `Contract IF-###:` body and that file's `Component:` header
  names the interface's owner (for an `external:` owner, a component on its
  far side). Otherwise `trace.py` reports an orphan, `LLR <id> constrains
  <IF>, whose contract no single file of the component answering for it
  states ...`, and `--strict` fails. A `Drafted` row is not reported, and
  nothing is judged in `[arch-map] mode = files`, with the `[paths] src` root
  absent, or under `[checks] interfaces_check = false`.

**What to do.**

1. Finish the first part's steps: run `python scripts/trace.py --regen-forms`
   and commit the registry, so every cell is its body's form; shrink each body
   to its form; put each crossing `call` form in the grammar, naming no
   symbol; give a `file` form its artifact's class.
2. For each accepted design row whose `constrains` names an interface, make
   sure one file of the interface's owner (for an `external:` owner, of a
   component on its far side) states its body (mint the header first,
   `PROCESS.md` section 8), move a body stated in another component's file
   into that one, or remove a second copy. A row whose interface has no code
   yet stays `Drafted` until such a file states its body.
3. Find what fails before you upgrade: `python scripts/trace.py --strict`
   (exit 1 when any fails) lists the stale cells and the call forms under
   "Interface seams" and the constrained interfaces whose contract no file of
   their component states under "Orphans" in `docs/test/report.md`;
   `python scripts/check_trajectory.py --strict` prints the stale count;
   `python scripts/check.py --contract-handover` judges what you have staged.
4. From then on, commit a body edit with its regenerated cell, change a row's
   cell and introduce its body in separate commits, and move a body or retire
   its row in the commit that deletes it.

**Kit-owned files — overwrite:** every changed file under `scripts/`,
`hooks/pre-commit` (its step comment), `PROCESS.md`, `INTERFACES.template.md`
(its `Data` row now states the form, the call grammar and the one home, and no
longer the retired 160-character ceiling), `README.md`.

**Project-owned files — edit:** your interface registry's cells (step 1), your
bodies (steps 1 and 2) and your design rows' `constrains` and statuses
(step 2); your `docs/interfaces.md`'s `Data` row if you keep the template's.

### The routing docstrings say an entry in the enable list, not its presence, turns managed routing on [since aa22cb7a0]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only docstrings. The loop has always
turned managed routing on only when `docs/agents-enabled` holds at least one
entry; an absent, empty or comment-only file leaves it off. Three docstrings
said the file's presence was the switch, and now say an entry is:

- the routing module's description of the enable list;
- its enable-list reader's;
- the loop's routing setup's (an entry, not its resolvability, is the switch).

No command's output, help text or exit code changed.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/agent_route.py`,
`scripts/agent_loop.py`.

**Project-owned files — edit:** none.

### The contract hand-over and the crossing `call` form stand down under the interfaces-check opt-out, and the name rule's finding names the declared source [since 55cdbde83]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** For a project whose `docs/process.toml` sets `[checks]
interfaces_check = false` (or, in the migration window, whose
`docs/interfaces-check` reads `off`), the last two contract checks that did
not read the opt-out now do; the stale-cell report already did.

- The commit hook's `contract-handover` step (`check.py
  --contract-handover`) judges nothing: it prints `ok    contract-handover
  no interface's contract changes home unlike its transition rule` and exits 0
  for any staged change, where it refused a stale cell, a body introduced
  unlike its cell or beside a cell change, a body removed unmoved, or a change
  list git could not produce. The merge slot's lane-commit rider returns no
  line, so it refuses no lane on the hand-over's account. The setting read is
  the one in the checkout the check runs in (the merge slot's, not a lane
  commit's own), so a lane commit that turns the checks off inside itself is
  still judged by a checkout that keeps them on.
- `trace.py`, `--strict` included, reports no crossing `call` form finding,
  neither the grammar (`request: <what is passed>; answer: <what returns>`)
  nor a defined name written as code, as it already reported no stale cell.

With the checks on, behaviour is unchanged, but the name rule's finding now
reads `IF <id> call form names '<name>', a name the declared source defines,
written as code (<shape>); ...` in place of `... a name the shipped scripts
define, ...`: the names are the ones your `[paths] src` modules define, not
the kit's. A crossing `call` row with no form (no `data` cell and no body, or
a body two files state) is reported for the grammar, as before.

**What to do.** Nothing beyond the overwrite. If a script or test of yours
matches the name rule's finding text, match the new wording. A project that
turned the interface checks off and had kept its staged contract bodies and
cells in step only to get past the hand-over may stop.

**Kit-owned files — overwrite:** `scripts/contract_home.py`,
`hooks/pre-commit` (its step comment), `PROCESS.md` (section 8).

**Project-owned files — edit:** none.

### A file consuming or requesting an interface cites it with a role tag, and each local endpoint hands over from the row to the code [since 0a573bf9b]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's sixth entry; apply it after WI-1025's five entries and WI-1102's above.)*

**What changed.** An interface row's consumers and requestors were authored
on the row alone. A file now cites each interface it consumes or requests on
a header line, and each local endpoint of a row is generated from those
citations once a file takes it.

- **The tag.** In the header that carries a file's `Component:` line (a
  module's docstring; the top `#` lines of a shell, command, PowerShell,
  TOML, INI, CSV or extensionless file; the top `REM` lines of a batch file; a Markdown
  file's opening `<!-- -->` comment), a line reading exactly
  `Consumes: IF-###[, IF-### ...]` or `Requests: IF-###[, IF-### ...]` cites
  those interfaces; repeat the line to wrap a long list. Only those two
  words are tags. `scripts/role_home.py` (new) reads them over the scan
  surface.
- **Five findings, strict.** `trace.py --strict` reports each as an
  interface finding, and `check_trajectory.py` as a `WARN` on a plain run and
  an `ERROR` under `--strict`: a line opening `consumes:` or `requests:` in
  any case that is not exactly a tag; tags in a file with no valid
  `Component:` line; a tag naming no live row (an `-000` example included); a
  tag citing an interface the file's own component owns; and a tag whose
  row's matching side (`consumers` for `Consumes`, `requestors` for
  `Requests`) does not name the file's component, so a design names an
  endpoint before a file takes it. A far-side file citing an `external:`-owned
  interface is fine.
- **Each endpoint hands over on its own.** A local endpoint (a component id
  other than the owner) is authored until a file of that component carries
  the matching tag, then generated from the tags. Other local endpoints on
  the same side stay authored until taken, and `trace.py` and
  `check_trajectory.py` print one warning per untaken endpoint (never a
  failure); an `external:` endpoint, an endpoint naming the owner's own
  component, and the owner stay authored for good. There is no command that
  rewrites a row from the tags: the row is checked against them.
- **The hand-over over (parent, commit).** The commit hook's
  `contract-handover` step (`check.py --contract-handover`) and the merge
  slot's lane-commit rider now also refuse, naming the interface, side,
  component, state and remedy: a commit whose row still names a taken
  endpoint after its last citing file lost the tag, was deleted, or changed
  its `Component:` (`role-lost-citation`: give the tag to another file of that
  component, or drop the endpoint from the row, in the same commit); a row
  edit, or a retirement, dropping an endpoint a file still cites
  (`role-stale`); and a tag the row does not name (`role-unnamed`). Adding an
  endpoint to a row and its tag in one commit passes. A commit whose
  `docs/requirements/components.toml` will not parse is a refusal naming it.
- **Cover at the file.** Once a file takes a `call` row's requestor endpoint,
  the cross-component rule counts that row as cover for an import only from a
  file carrying the `Requests:` tag itself; while no file has taken it, the
  row covers any file of the component, as before. An uncovered import from
  an untagged sibling reads `... has no declared IF-### seam at the importing
  file ...`. Nothing checks that a file carrying a `Requests:` tag imports the
  owner.
- All of it stands down under `[checks] interfaces_check = false` (or the
  legacy `docs/interfaces-check` reading `off`), in `[arch-map] mode = files`,
  with the `[paths] src` root absent, and, for the findings and warnings, with
  no interface registry; the cover then stays at the row.
- **The kit's own scripts carry tags too.** The overwritten `scripts/`
  files cite the kit's own interface ids (IF-327 and IF-328 among them), as
  they already carry the kit's own `Component:` lines and contract bodies.
  Tags are read only on your scan surface, the files under `[paths] src` and
  those `[arch-map] headers` lists. The kit's scripts sit in `scripts/`, which
  the shipped profile (`src = src`, no headers) leaves off it, so there the
  tags are inert: nothing reads them, and no finding, warning or hand-over
  judgement names them.

**What to do.**

1. Overwrite the kit-owned files below. If your `[paths] src` covers the
   kit's `scripts/` (for example `src = .`), or your `[arch-map] headers`
   lists a kit script, delete the `Consumes:` and `Requests:` lines from
   each kit file it reaches: they cite the kit's interface ids, which your
   registry does not hold, and would be dead-id findings. (Those files'
   `Component:` lines and contract bodies name the kit's components and
   interfaces too; the component-header entry above has you change a
   scaffolded launcher's `Component:` line in the same case.)
   Then run `python scripts/trace.py --strict` and `python
   scripts/check_trajectory.py --strict`: they pass as before, with one
   warning per local endpoint no file of yours has taken yet.
2. Component by component, add a `Consumes:` or `Requests:` line below the
   `Component:` line of each file that reads or calls an interface another
   component owns, naming the interfaces its row's matching side names for
   that file's component. Before tagging an import, make sure the imported
   file's component owns a `call` row naming the importer's component among
   its requestors (mint one, or add the component, first): once one file of
   a component takes a requestor endpoint, each other file of that component
   importing the owner needs the tag too.
3. From then on, when you delete the last file or tag citing an endpoint, or
   change that file's `Component:`, give the tag to another file of the
   component or remove the endpoint from the row in the same commit.

**Kit-owned files — overwrite:** `scripts/role_home.py` (new; the scaffold's
manifest ships it), `scripts/gen_arch_map.py`, `scripts/contract_home.py`,
`scripts/arch_seams.py`, `scripts/trace.py`, `scripts/check_trajectory.py`,
`scripts/plan_coverage.py` and `scripts/kitlib/guard_hooks.py` (each states a
new `call` contract), `scripts/kitlib/bootstrap_manifest.py`, every other
`scripts/` file whose header gained a tag, `hooks/pre-commit` (its step
comment), `PROCESS.md` (section 8), `INTERFACES.template.md`,
`registries/interfaces.template.toml` (its header), `README.md`.

**Project-owned files — edit:** your source and header files (step 2), and
your interface registry where a design must name an endpoint, or a `call`
row, before a file takes it.

### Requirement and architecture rows name no code: the inventory's `boundary` class, a commit check refusing an added code name, and a warn-only standing list [since 597e0dcaf]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's eighth row, its first entry; apply it after WI-1026's above.)*

**What changed.** A requirement or architecture row's text could name a code
file, a function or a shipped file at any tier. Now no row names code, a
shipped boundary file (a registry, template, configuration file or launcher)
is named only by a design row (LLR) or a test case, and a commit that adds
such a name is refused.

- **The inventory's file class.** Each `MAPPING` entry in
  `scripts/kitlib/bootstrap_manifest.py` may carry a fourth element, its file
  class. The one class is `"boundary"`, and every registry, template,
  configuration file and launcher the kit ships carries it; the scripts, the
  `kitlib` package, `scripts/setup.*`, `scripts/check.*` and the commit hooks
  are code. The inventory's reader, `mapping_entries()`, now yields
  four-element entries (source, destination, reference, class), a bare pair
  still reading with no reference. An entry with no class or an unknown one
  is not a boundary file; an unknown class is a finding with its entry kept,
  and a malformed entry (one that is not a tuple of two to four elements, or
  has an empty source or destination, or a reference that is not an id) a
  finding left out, both listed by `manifest_findings()`. `gen_arch_map.py --mapping-purpose` reports each
  as a fifth class, `malformed_entry`, which gates (exit 1), and
  `bootstrap.py`'s copy pass reads through the same reader.
- **The commit check.** A new step in the pre-commit floor,
  `row-text-no-code` (`scripts/row_text_gate.py --staged`, new), and a new
  rider on the merge slot's lane-commit walk refuse a token a commit ADDS to a
  text cell of a live row: an SN's need, why and acceptance; an SR's title,
  requirement, rationale, acceptance criteria and coincident; an LLR's title,
  detail and rationale; an IF row's data, notes, rationale and coincident; a
  CMP row's name and notes. Refused: (a) a file under `[paths] src` that is
  not a boundary file, by its repository path, a trailing part of that path
  or its basename with a suffix; (b) a name a `.py` module under `[paths] src`
  defines (a module- or class-level `def`, `async def` or `class`, or a
  module-level assignment) written as code: a backticked identifier or dotted
  identifier, or a name with an underscore, an internal capital (a lowercase
  letter and a capital after the first) or a following `(` (inside a longer
  backticked phrase, a command line or a grammar, only a name in one of those
  three shapes, and not one joined to a hyphen, a slash or an angle bracket);
  (c) outside an LLR row, a boundary
  file's destination path, a trailing part of it, or its basename where that
  holds a dot or a hyphen (so the bare word `stage` never matches
  `docs/stage`). A token a parent carries in that cell as often is inherited
  and never judged; a commit that touches a row for another reason owes no
  rewrite. Each refusal names the tree, row, cell and token, prints as a
  `FAIL` line and fails the commit; at the merge slot it refuses the lane. A
  change list, a blob, a commit or a commit-side registry git cannot read, or
  a commit-side registry that does not parse, refuses naming it. The universe
  is the judged tree's own: its files under `[paths] src`, the names they
  define, and the boundary class from its own `kitlib/bootstrap_manifest.py`
  where `[paths] src` holds one, else the running kit's.
- **Its opt-outs**, read from the checkout's `docs/process.toml`: `[checks]
  interfaces_check = false` stands down the IF tier and `components_check =
  false` the CMP tier; `[arch-map] mode = files` reads no defined name, and an
  absent `[paths] src` reads no source file and no name. The boundary class is
  judged under every setting. With the shipped profile (`src = src`) classes
  (a) and (b) read your product's sources, not the kit's `scripts/`.
- **The standing list.** `trace.py` lists, warn-only, every such token your
  rows carry today: ten lines and a count on the console, every one in the
  report's "No-code row-text advisories" section. It never changes the exit
  code, under `--strict` either.
- **The artifact-naming advisories' remedy.** `trace.py`'s SR and SN
  artifact-naming advisories now send a concrete name to an `Implements:` tag
  or a test case's `Evidence` cell, no longer to acceptance criteria, which
  the commit check reads like every other SR cell.
- **The judgement layer.** `prompts/spine-questions.md` §0 states contract
  voice for every requirement tier (every sitting brief composes it), and
  `skills/spine-authoring/SKILL.md`'s frame now points at it in place of
  "LLR = solution-specific by design".

**What to do.**

1. Overwrite the kit-owned files below; if you keep per-agent skill copies,
   run `python project-trajectory/scripts/bootstrap.py --dest . --sync`.
2. If you added entries of your own to `MAPPING`, give each registry,
   template, configuration file or launcher among them a fourth element
   `"boundary"` (with `None` as the third where it names no requirement).
   Run `python scripts/gen_arch_map.py --mapping-purpose`: it reports no
   `malformed_entry` finding.
3. Run `python scripts/trace.py`: the "No-code row-text advisories" section
   of its report is your rewrite worklist. Rewrite each row to contract voice
   on your own schedule; until then it only warns.
4. A lane cut before the upgrade is judged commit by commit at the merge
   slot, so a commit that added a code token is refused even if a later
   commit removed it: squash or rewrite such a lane before landing it.

**Kit-owned files — overwrite:** `scripts/row_text_gate.py` (new; the
scaffold's manifest ships it), `scripts/kitlib/bootstrap_manifest.py`,
`scripts/bootstrap.py`, `scripts/gen_arch_map.py`, `scripts/trace_text.py`,
`scripts/trace.py`, `scripts/check.py`, `scripts/text_then_act.py`,
`hooks/pre-commit` (the step in its floor and its comment),
`prompts/spine-questions.md`, `skills/spine-authoring/SKILL.md`,
`PROCESS.md` (section 3 no longer sends a file name to acceptance criteria;
it points at the spine questions' section 0), `README.md`.

**Project-owned files — edit:** your own `MAPPING` entries (step 2) and the
rows the standing list names (step 3).

### The retained-session store's contract names two record fields by what they hold [since f782326cf]

*(Anchored at the preceding commit: the change lands in the commits after it.
Variant F's eighth row, its second entry; apply it after the one above.)*

**What changed.** No behaviour changed, only a docstring. The retained-session
store's `Contract IF-247:` body in `scripts/session_keep.py` named two of a
full record's fields by keys that are also names the kit's own code defines,
which the no-code row-text check refuses in an interface row's text, and the
interface row's data cell is generated from that body. The body now names
them by what they hold: the runner's CLI version and the digest of its
governing inputs. The record's keys, and what is written under them, are
unchanged.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/session_keep.py`.

**Project-owned files — edit:** none.

### The admission and census modules cite the design rows that replaced a retired one [since eb5560a34]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only `Implements:` comments. The
design row the judgement-first admission partition and the evidence-gap
census shared was retired and re-cut: the partition is now stated by its own
row and the census by the row that already carried it. The admission
decision's docstring in `scripts/dispatch.py` cites the partition's new row,
and the census module's docstring and the evidence-gap census's docstring in
`scripts/census.py` cite the census's row in place of the retired one. No
command's output, help text or exit code changed.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/dispatch.py`, `scripts/census.py`.

**Project-owned files — edit:** none.

### The trajectory check keeps each loop commit's held-status judgement in an untracked file under the git directory, and scans the architecture once per run [since 1148d0316]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The trajectory check's history report (each loop commit
that moved a status its own tree's dial holds, an advisory that never moves
the exit code) used to judge every loop commit in the history on every run.
It now keeps each commit's judgement, the dial and the held lines, in one
untracked JSON file in the repository's common git directory,
`<git-common-dir>/kit-held-status-cache.json`, which every linked worktree of
the checkout shares. An answer is read back only under its exact commit,
first parent and a digest of the judging code (every kit module the
judgement's import closure holds, the `docs/kit-version` stamp and the file's
layout version), so a re-sync that changes the judging code judges afresh. A
judgement during which a git read failed is reported as before and never
kept. The file carries no authority: an absent, unreadable, corrupt or partly
written file, an entry under another digest, or a write that fails reads as a
fresh judgement, with the same advisories and exit code; it is never tracked
or shipped, and **it may be deleted at any time** (the next run rebuilds it).
Off git, nothing is kept, and nothing is read or kept either while object
replacements could apply (a ref under the replace namespace, `refs/replace/`
or `GIT_REPLACE_REF_BASE`, unless `GIT_NO_REPLACE_OBJECTS` is set; or a grafts
file): a checkout that uses `git replace` or grafts runs the check uncached,
as before. Within one run of the check, the architecture
inventory is now scanned once and shared by the rules that read it; a call
outside a run scans afresh, as before. `scripts/kitlib/git.py` gains a
failed-read log the judgement reads; no other answer of it changed.

**What to do.** Nothing beyond the overwrite. The file appears under `.git/`
on the next trajectory check; no configuration, registry or ignore entry is
needed.

**Kit-owned files — overwrite:** `scripts/check_trajectory.py`,
`scripts/held_status.py`, `scripts/arch_inputs.py`,
`scripts/trajectory_arch.py`, `scripts/kitlib/git.py`.

**Project-owned files — edit:** none.

### The iterate commit checks, the canary set and the landing run ship in the kit [since 413eac3]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The kit ships a second commit suite beside `smoke`:
`iterate` (`scripts/iterate_checks.py`). It runs the project's lints, the
tests the change names (a changed test file, the tests that import or load a
changed source module or name a changed file, and the tests the spine links
to it, a shared module narrowed to the definitions the change touches), and a
small fixed-size **canary set**, the test nodes listed in `tests/canary.txt`.
A change of records alone (reviews, logs, plans, work-item rows, generated
views) runs the lints and no test; a change the selection cannot map
(`pytest.ini`, a conftest hook, an unavailable base) runs the smoke tier and
the canary set and says why. Every run checks the canary list first and
refuses an absent or empty list, a duplicate, a list over its cap
(`docs/stack.ini` `[iterate] canary_max`, default 20) or an entry naming no
test. The selection reads Python imports, so it serves a Python tree tested
by pytest: `[iterate] selector` is `auto` (the default), `python-pytest` or
`none`, and a stack with no selector runs its lints, its declared smoke tier
and its canary set (`[iterate] canary_command`, or the list handed to
`[product] test`), refusing before anything runs when `[product] test` or
`[tiers] smoke` is undeclared. `scripts/check.py` gains `--skip-tests`, which
leaves the test step (and any step `lane = tests+coverage`) out of the plan;
with no `[iterate] lints` declared, the iterate checks run
`check.py --jobs 0 --tier smoke --skip-tests` as their lints, so no test
runs twice. The shipped `pytest.ini` registers the `canary` marker.

A landing is now a setting: `[required-checks] landing` names a check suite
(`[check-suites] landing`) that `scripts/landing_checks.py` runs once on the
staged landing tree, before the landing commit. A green run on a tree that did
not move writes an untracked landing record, `kit-landing-record.toml` under
the worktree's own git directory (`git rev-parse --git-path`), naming the work
item, the staged tree's object id, the suite, the summary line, exit status 0,
the escape log's path and the time; any earlier record is deleted before the
run, so a red, killed or tree-moving run leaves none. Every landing route
checks the record through one shared reader (`scripts/kitlib/landing.py`):
`landing_checks.py --verify` on a hand landing, and the merge slot
(`integrate.py`), whose refresh runs the landing step where the lane declares
the setting and which merges a branch only when its lane's record holds for
the tip's tree. The step prints a `Landing-Checks: <tree> <suite> <summary>`
line; the merge slot puts it on the merge commit, and a hand landing puts it on
the landing commit. It is a record, never read as a gate. A red landing test
outside the whole change's iterate selection and the canary set is appended to
the escape log, `kit-landing-escapes.toml` under the common git directory,
before the refusal; every run prints the log's running count, and
`landing_checks.py --escapes` lists it. The pre-commit hook reports (never
refuses) a merge or squash commit on the declared trunk whose landing record
does not hold, when the setting is declared.

A fresh Python scaffold now gets `tests/canary.txt` (a starter list naming one
starter test), `tests/test_canary.py`, `[iterate]` in `docs/stack.ini`,
`[check-suites] iterate` and `landing`, `[required-checks] commit = "iterate"`
and `landing = "landing"`. A non-Python scaffold (`--stack
node|go|rust|powershell`) gets neither starter, `[iterate] selector = none`,
and keeps `commit = "smoke"`.

**Forced migrations: none.** A re-sync never rewrites `docs/process.toml` or
`docs/stack.ini`: a project on `commit = "smoke"` runs exactly as before, and
nothing asks for a canary list until its commit suite is `iterate`. With no
`landing` key, the merge slot runs the full gate (`check.py --tier all
--trunk-lane`) on the refreshed tree as before, and the hook says nothing.

**What to do.** Take the kit-owned files. To switch onto the iterate checks
(recommended for a Python tree tested by pytest):

1. Add the `canary` marker to your `pytest.ini` (see the kit's `pytest.ini`).
2. Write `tests/canary.txt`: one test node id per line
   (`tests/test_x.py::test_y`), one end-to-end happy path per capability, at
   most `canary_max`. Mark each listed test `@pytest.mark.canary`.
3. Add the `[iterate]` section (see `stack.ini.template`) and
   `iterate = python scripts/iterate_checks.py` under `[check-suites]` in
   `docs/stack.ini`. On a stack with no selector, set `selector = none` and,
   if the stack runs its canaries natively, `canary_command`.
4. Run `python scripts/iterate_checks.py --print` and read the plan, then set
   `commit = "iterate"` under `[required-checks]` in `docs/process.toml`.

To declare the landing run (the unfiltered suite, once per landing): add
`landing = python scripts/check.py --jobs 0 --tier {tier} --trunk-lane {stage}`
(or your unfiltered suite) under `[check-suites]` and `landing = "landing"`
under `[required-checks]`. A `{tier}` in the line is the tier the route names:
the merge slot's `--tier`, or `all` on a hand landing. A `{stage}` is
`--stage <rung>` when the work item pins its checks to a stage
(`checks_stage`), nothing otherwise; a line with no `{stage}` refuses a pinned
work item's landing, naming the pin, so a pin is never dropped. A landing run
whose output carries the gate's SKIP lines is refused with no record, as the
full gate's route refuses them, whatever the suite's exit status. Then a hand landing runs, on the staged squash,
`python scripts/landing_checks.py --work-item WI-NNN --tip <lane>` and
`python scripts/landing_checks.py --verify`, and commits with the
`Landing-Checks:` line it printed.

**Kit-owned files — overwrite:** `scripts/iterate_checks.py` (new),
`scripts/landing_checks.py` (new), `scripts/kitlib/landing.py` (new),
`scripts/check.py`, `scripts/integrate.py`, `scripts/kitlib/git.py`,
`scripts/kitlib/bootstrap_manifest.py`, `.githooks/pre-commit`, `pytest.ini`
(the kit's copy; merge the marker into yours), `docs/process-options.md` (the
phase cadence: test selection is the inner loop, the unfiltered suite runs
once per landing), `docs/glossary.md` (iterate checks, canary set, landing
checks, landing record, escape), and the `session-protocol` skill and the
`coordinator-cycle` recipes with your agent copies, if you carry them.

**Project-owned files — edit:** `docs/stack.ini`, `docs/process.toml`,
`tests/canary.txt` (new), `pytest.ini`, only when you switch.

### The scaffolder's starter canary set cites the design row that now states it [since 8b308aecb]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only `Implements:` comments. What a
new scaffold ships for the iterate checks (a starter canary list and test for
a stack with a change selector; neither, with no selector declared and the
smoke suite kept as the commit suite, for one without) moved off the design
row that states the canary list's configuration and checks onto a design row
of its own. The two docstrings in `scripts/bootstrap.py` that carry it, on the
step that writes a non-Python stack's commit suite and selector and on the
copy pass's withholding of the canary starters, cite the new row. No
command's output, help text, exit code or scaffolded file changed.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/bootstrap.py`.

**Project-owned files — edit:** none.

### The tier rule's non-smoke token is `full`, and `pytest.ini` no longer describes the kit's own tiering [since c1c09f8e3]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** `tier_findings(tcs, tier_of)` in `scripts/kitlib/spine.py`
(the rule that reports an accepted `Smoke` test case none of whose evidence
runs in your smoke tier) now expects your `tier_of(path)` to answer `"smoke"`,
`"full"` or `None`, where it expected `"smoke"`, `"slow"` or `None`. `"full"`
is a test that runs only in the full tier: the shipped `pytest.ini`'s unmarked
test, since that file declares no `slow` marker. Its advisory for a `Full` case
now fires when none of the case's evidence is `"full"`, and reads `tier Full,
but none of its evidence is full-only (...)`; the `Smoke` error is unchanged.
There is no `"slow"` alias: a callback still answering `"slow"` makes every
accepted `Full` case an advisory (never an error). The kit's own meta-repo now
tiers its tests with the same opt-in `smoke` marks the shipped `pytest.ini`
declares, so that file's header comment no longer describes an inverse
pairing with it; its markers and options are unchanged. The meta-repo's smoke
budget step retired with that change, and it was the only caller of two job
helpers in `scripts/kitlib/winjob.py`, which are removed:
`create_joined_job()` (a new unnamed job the calling process joins) and
`job_cpu_seconds(job)` (the user plus kernel seconds of every process the job
has held). The module keeps `win32()`, the accounting structure and
`job_active_processes(job)`, which the session kill reads; its docstring no
longer describes the removed helpers or the budget step.

**What to do.** If you bind `tier_findings` to your harness (nothing the kit
ships calls it), make your `tier_of` answer `"full"` where it answered
`"slow"`. If your own code calls `kitlib.winjob.create_joined_job` or
`kitlib.winjob.job_cpu_seconds`, keep your own copy of them (take it from your
current kit before the overwrite; each is a few lines over `win32()`, which
remains). Otherwise nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/kitlib/winjob.py`, `pytest.ini` (a comment-only change: merge it into
yours, or leave yours as it is).

**Project-owned files — edit:** none.

### The landing step refuses a working tree whose bytes differ from the staged tree's, line endings included [since 3fd239e26]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Before it runs the declared landing suite, and again after
the suite exits zero, `scripts/landing_checks.py` compares each tracked
file's working bytes with the bytes git's checkout writes for its staged
entry under the repository's attributes and checkout settings
(`scripts/kitlib/landing.py`, `worktree_diff`). It used `git diff
--name-only` alone, which normalizes line endings before it compares, so a
working copy that differed from its staged blob by line endings alone (CRLF
where `.gitattributes` declares LF, LF where it declares CRLF, or mixed) read
as unchanged, and the suite ran on bytes the landing record does not name. A
file whose working bytes hash to its staged blob, and that no attribute
(`text`, `eol`, `filter`, `ident`, `working-tree-encoding`, the old `crlf`)
or setting (`core.autocrlf`, `core.eol`) can convert on checkout, is equal as
it stands; every other file is checked out by git itself into a scratch
directory (`git checkout-index --prefix`, one call) and compared byte for
byte. Every change `git diff` reports still refuses. Untracked files are
never read.

The refusal names each file, the first ten and then a count with the total:
`the worktree is not the staged tree (tracked files whose bytes differ from
the staged tree's, line endings included (...)): stage the landing tree, or
restore each file's checked-out form, first`, where it read `the worktree
holds tracked changes the index does not (...)`. A file that cannot be read,
or that git cannot check out (a required filter that fails), is named under
`tracked files git cannot read or compare (...)`, and a git step that fails
outright says so. After the run, the same comparison refuses with no landing
record, inside the `the suite moved the tree it ran on (...)` refusal. The
shared reader of the landing record (`verify_record`) also names its
verdict's fields (readability only).

**Forced migrations: none.** No configuration changes. What a landing now
refuses that it ran before: a working tree whose files are not in their
checked-out form. Under the kit's `.gitattributes` (`* text=auto eol=lf`), a
text file saved with CRLF refuses; on a checkout with `core.autocrlf = true`
and no `.gitattributes`, git checks text files out with CRLF, so a file a tool
rewrote with LF refuses too; and a sparse checkout's absent files refuse. To
clear one, restore the file's checked-out form (delete it and run `git
checkout -- <path>`, or rewrite it with the declared line endings) and run the
landing step again. Each comparison reads every tracked file once; git's
checkout runs only for the files that differ or that an attribute or setting
can convert.

**What to do.** Overwrite the two kit-owned scripts.

**Kit-owned files — overwrite:** `scripts/landing_checks.py`,
`scripts/kitlib/landing.py`.

**Project-owned files — edit:** none.

### The canary list's, the landing record's, the escape log's and the landing reader's contracts are stated in the modules that keep them [since 439e31199]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only docstrings. The module docstring
of `scripts/iterate_checks.py`, which reads and checks the canary list, now
declares the list's interface on its `Contracts:` line and states its
`Contract IF-###:` body; the module docstring of `scripts/kitlib/landing.py`
does the same for the landing record, the escape log and the landing
module's call seam the merge slot uses. Each body is its interface row's
`data` cell, word for word and line for line, and a short paragraph after
each body names the calls that keep it. The call seam's body states two
answers its calls always gave: no tree identity when git cannot write the
staged tree, and no lines when a run's output reports no skipped step. No
command's output, help text or exit code changed.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/iterate_checks.py`,
`scripts/kitlib/landing.py`.

**Project-owned files — edit:** none.

### An adjudication verdict's rows are counted the way its act reads them [since 439e31199]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** The verdict check that decides whether an adjudication's
outcome is recorded (`scripts/adjudicate_brief.py`, `verdict_refusal`) read a
part's `rows=N` counter on trust, while the act derived from the verdict reads
its row lines. A verdict whose row lines the act cannot read (`- ACCEPT SR-1`
for the brief's `- [ACCEPT] SR-1`, a lower-case tag) was recorded, and its act
authorized none. The check now counts, in each amendment or first-acceptance
part (the whole file of a single-kind verdict, each `## <kind>` section of a
combined one), the distinct row ids the act's own row reader reads
(`scripts/kitlib/sitting.py`, `rows_refusal`, over
`scripts/kitlib/verdict.py`'s `row_rulings`), and refuses the verdict when
that number is not N. A row ruled on two lines counts once. The refusal names
the part, both counts and, when no row is read, the brief's tag form:
``<verdict> (first-acceptance): its `OUTCOME:` line counts rows=2, but the
act's row reader reads 0 distinct rows in its row lines; no row line is in the
brief's tag form (...)``, with `(## <kind>)` for a combined sitting's part. The
Done-when part (its counter counts changes), the other briefs' verdicts and
the dispute verdict are judged as before.

**Forced migrations: none.** No configuration changes. What the check now
refuses that it recorded before: a verdict whose counter is above or below
the rows its row lines rule on, or is no number. The call is recorded failed
with the refusal as its reason, as any invalid verdict is; re-sit it. A
verdict already recorded is not re-read: the recorded-verdict reader and the
act read it as they did.

**What to do.** Overwrite the two kit-owned scripts.

**Kit-owned files — overwrite:** `scripts/adjudicate_brief.py`,
`scripts/kitlib/sitting.py`.

**Project-owned files — edit:** none.

### The value-domain advisories and the per-component dependency matrix, and the run menu's audit with its architecture and perspectives parts [since c0bf33e5c]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** A new kit script, `scripts/arch_checks.py`, holds two
checks that report and never gate. The value-domain check reads each
interface's effective form (its `Contract IF-###:` body where one file states
it, else its row's `data` cell) and each design row's `dimensions` cell, and
reports three classes: a label repeated, case folded, in one enumeration (a
braced list, a pipe-joined list, a middle-dot list of labels or of integer
codes, a `set{...}` dimension); a catch-all label (`unknown`, `other`,
`misc`, `else`, `default`) with no declared behaviour (no `<label>:`,
`<label> —` or `<label> (` elsewhere in the form, and no out-of-domain cell on
a constraining design row, or beside the dimensions set); and two or more
booleans standing for one domain (two `bool` dimensions on a row, two boolean
declarations on a form, or two `whether` switches in one `;` clause). A half
with no input says so in a notice. `scripts/trace.py` prints each finding and
notice as `WARNING (advisory): domain check ...`, adds `domain-advisories=<n>`
to its summary line when there is a finding, and lists both under `## Value-domain
advisories (warn-only)` in its report; its exit code is unchanged.

The per-component dependency matrix groups the source modules by their
`Component:` headers, takes each software component's internal imports as its
module matrix, and reports its propagation cost, the hubs it excludes (degree
at least three, or a fifth of the component's modules rounded up), the
clusters left, and whether it is a candidate for decomposition (two or more
clusters, or more than ten modules with a propagation cost of at least one
fifth). Component-level edges come from the imports between components and
the interface rows' endpoints, and the cycles among components are read from
them. Each endpoint it cannot place at a module is named. Nothing reads it to
pass or fail.

The dashboard (`scripts/gen_trajectory.py`) renders both checks on its How
(SW architecture) tab, after the runtime flows, in a new section,
`Architecture suggestions (advisory)`, under a banner saying they never
gate: check A's findings counted by class with its notices, and check C's
summary table, each component's module grid (a mark where a row's module
imports the column's), its hubs, clusters and unplaced endpoints, the
component-level edges, the cycles and the modules in no component. The
section is left out when there is nothing to show, so a scaffold's dashboard
renders as before. The view is a new module of the rendering package,
`scripts/rendering/traj_arch_suggest.py`.

The run menu's audit is a new kit script, `scripts/audit.py`, and the shipped
stack profile's `[run]` section, active now, declares it: `run.sh audit`
(`run.cmd audit`) runs its three parts in order, `ruled-cover`, `arch` and
`hats`, and `run.sh audit <part>` runs one; any other argument exits 2 naming
the set. Each part's mechanical half needs no model and writes every step's
command, status, exit code and output to one findings bundle under
`out/audit/<stamp>/` (`bundle.json` and `findings-bundle.md`): the ruled-cover
report (`gen_open_items.py --ruled-cover`, what `run.sh audit` ran before); the
architecture rules, checks A and C, `check_complexity.py --mode report`,
`check_readability.py`, `check_dupes_census.py`, the architecture map
(`gen_arch_map.py`, written into the bundle) and each line of a new optional
`[audit] tools` key in `docs/stack.ini`, empty by default (`{py}`, `{src}` and
`{tests}` expand; a tool that is not installed, or whose module probe
raises, a dotted module whose package is absent among them, is recorded
`not-installed` with its reason, never failed); and the perspectives
worksheet (`hats.py audit`). The `arch` and `hats` parts then each launch an independent critique session
(`scripts/audit_session.py`) from the enabled route pool, the strong tier by
default or `--route <entry>`, through the session service like every model
call. The `arch` session ranks the components by what a refactor would gain
against `docs/rubrics/architecture-decomposition.md`; the `hats` sessions put
each need's applicable perspectives to its system requirements, four needs a
session by default (`--batch-size`, `--needs all|SN-NNN[,SN-NNN]`). A session
that changes a file under `docs/requirements/`, `docs/test/` or
`docs/runtime-flows.md` is refused and nothing it found is filed; otherwise its
`## Dispositions` blocks are filed through intake
(`intake.file_audit_findings`) as queued work items, an `[open_item]` table
minting a pending open item beside its work item. The procedure the sessions
follow is a new kit skill, `skills/audit-critique/SKILL.md`: the shared rules
(the bundle as evidence, nothing written to the spine, every finding a
`## Dispositions` block), the architecture procedure, judged against the
rubric by its anchor ids, and the perspectives procedure; `skills/INDEX.csv`
lists it, and a re-sync of your agents' skills (`bootstrap.py --sync`)
materializes it where your agent reads skills. The skill is the rules' one
home: each critique brief carries its text whole, read at launch from the
kit's copy beside the scripts or, in your repository, an agent's copy
(`.claude/skills/`, `.agents/skills/` or `.gemini/skills/`
`audit-critique/SKILL.md`), then only that session's evidence; with no copy
the judgement halves refuse, exit 2, naming the copies tried, so a scaffold
made with no agent's skills runs `run.sh audit --mechanical-only` or
materializes them first.

**With no route enabled the judgement halves refuse**, exit 2, naming the file:
add a route id from `docs/agents.toml` to `docs/agents-enabled`, one per line,
to enable one, or run `run.sh audit --mechanical-only` for the bundle alone.
There is no fallback to the `[agent-loop]` settings.

**Forced migrations: none.** Nothing breaks if you change no file: your
`docs/stack.ini` keeps whatever `[run]` section it has, and the audit runs only
where a `[run]` line names it. A traceability run prints new warning lines: on a project whose design rows carry no `dimensions`
cell, one notice says the dimensions half had no input. A regenerated
dashboard gains the new section wherever there is something to suggest.

**What to do.** Overwrite the kit-owned scripts. To take the audit, add
these lines to your `docs/stack.ini`: under `[run]`, `audit = python
scripts/audit.py` and an `audit.desc` line; and a new `[audit]` section with
`tools =` (empty, or your stack's hygiene tools, one shell line each); then add
`out/audit/` to your `.gitignore`. A repository that does not want it changes
nothing.

**Kit-owned files — overwrite:** `scripts/arch_checks.py` (new),
`scripts/rendering/traj_arch_suggest.py` (new), `scripts/audit.py` (new),
`scripts/audit_session.py` (new), `scripts/trace.py`,
`scripts/gen_trajectory.py`, `scripts/intake.py`,
`scripts/kitlib/bootstrap_manifest.py`, `stack.ini.template`,
`gitignore.template`, `skills/audit-critique/SKILL.md` (new),
`skills/INDEX.csv`.

**Project-owned files — edit (optional):** `docs/stack.ini` (`[run] audit`,
`[audit] tools`), `.gitignore` (`out/audit/`).

### The audit-critique skill's spine rule names the whole protected set [since 3ffdf3f22]

*(Anchored at the preceding commit: the change lands in the commits after it.)*

**What changed.** Text only. The `audit-critique` skill's second shared rule,
"Write nothing to the spine", now names what the spine is: the requirement,
architecture, open-items and test-case registries, and the authored runtime
flows, which is every file under `docs/requirements/` (the requirement, needs,
architecture, open-items, perspective and assumption registries and every
other file there), every file under `docs/test/`, and `docs/runtime-flows.md`.
These are the files the audit already reads before and after a critique
session; before, the rule named the three locations alone, not the registries
they hold. No script changed, and the audit refuses the same sessions as
before.

**Forced migrations: none.**

**What to do.** Overwrite the skill, then re-sync your agents' copies of it
(`bootstrap.py --sync`). The next critique brief carries the new text.

**Kit-owned files — overwrite:** `skills/audit-critique/SKILL.md`.

**Project-owned files — edit:** none.

### Each build and plan brief carries its work item's component context, and the attended launcher writes it on request [since ac1eed74a]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** A new kit script, `scripts/component_context.py`, derives a
work item's component context from the rows: the components its cited
requirements, and the design rows below them in the requirement tree, reach
through the interfaces they constrain or are observed at, each with its
ancestry through `part_of`, its reached interfaces with their forms (read
through the effective-contract reader) and every row constraining them, and
its files by `Component:` header; the requirements reaching no interface a
live component owns are listed as unplaced, and the ids naming no live row
(a component an interface names as its owner included) as unknown. A work
item with
no `sr_refs` takes the `IF-NNN` tokens of its spec's `## Context` and
Done-when sections instead. The block a brief carries
(`component_context_block`) opens with what it was derived from, or with
"WI-NNNN has no component context." when nothing is reached, orders the
components by the requirements they hold, and stays within 12,000
characters: past the bound each remaining component renders one line, and
the unplaced and unknown lists run ten ids a line. A registry, the contract
bodies or the component headers that cannot be read make the block one
line naming what could not be read, and the worker assignment and
single-plan briefs still render; the dual-plan planner's round still refuses
an unreadable requirement or interface registry before composing its brief,
as it did. The worker
assignment brief carries the block after its registry joins and before its
branch diff (`prompts/worker.template.md`, slot `{component_context}`); the
single-plan brief carries it after the inputs its plan must cite
(`prompts/plan-single.template.md`, slot `{component_context}`); the dual-plan
planner's brief carries it under its inputs (`prompts/dual-plan-planner.template.md`,
slot `{{COMPONENT_CONTEXT}}`), filled only when the template declares the slot.
The critic's, arbiter's, critique's and reviewer's briefs carry none. A
registry the carrier refuses no longer stops the worker brief through its
advisory registry joins either. `scripts/review_brief.py` gains a sixth
command, `context --wi <work item> --out <file>` (with `--root <lane
worktree>`, as its others take): it writes the block the single-plan brief
carries for that work item and exits 0, or, with no spec of the work item in
the tree, refuses with exit 2 naming it and writes nothing; an attended
builder whose prompt no template renders reads it there.
`scripts/kitlib/registry.py` gains
`context_section`, the one reader of a spec's `## Context` section (the
adjudication brief's purpose line now reads it there, its clip unchanged),
and `spec_interface_tokens`.

**What to do.** Overwrite the kit-owned files together: an older
`prompts/plan-single.template.md` beside the new scripts refuses the
single-plan render (unknown slot `component_context`), and an older
`prompts/worker.template.md` silently omits the block. An operator
`--prompt-map` override of the dual-plan planner keeps composing without the
block; add `{{COMPONENT_CONTEXT}}` under its inputs to receive it. No
registry row and no migration is needed. A project with no component rows
sees "WI-NNNN has no component context.", every cited requirement and every
design row below it listed as unplaced, and each component id that an
interface those rows reach names as its owner listed as unknown (an
interface an external party owns reaches nothing and is not listed).

**Kit-owned files — overwrite:** `scripts/component_context.py` (new),
`scripts/kitlib/registry.py`, `scripts/adjudicate_brief.py`,
`scripts/contract_home.py`, `scripts/agent_brief.py`,
`scripts/review_brief.py`, `scripts/plan_runner.py`,
`scripts/kitlib/bootstrap_manifest.py`, `prompts/worker.template.md`,
`prompts/plan-single.template.md`, `prompts/dual-plan-planner.template.md`,
`prompts/CATALOG.md`.

**Project-owned files — edit:** none (an operator's planner override, as above).

### An audit critique session that returns no answer is refused like a failed session [since af7bd4c8a]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** The audit's judgement halves (the arch part's critique
session and the hats part's session per batch of needs) refuse a session
that exits 0 with an empty answer, or one of whitespace alone, as they
already refused one that exited nonzero, timed out or reported an error:
the part exits 1, standard error reads `audit: <part> judgement refused:
the session returned no answer`, the session's output is still written
beside its brief in the findings bundle, and nothing is filed. Before, such
a session read as a clean critique that found nothing: the part printed
that it filed nothing and exited 0. An answer with text and no dispositions
section is unchanged, a clean judgement that found nothing, exit 0.

**Forced migrations: none.**

**What to do.** Overwrite the script. A wrapper or scheduled job that runs
the audit and took exit 0 with nothing filed as a clean audit now sees exit
1 when the session answered nothing; the critique file beside the brief in
the bundle holds what the agent returned.

**Kit-owned files — overwrite:** `scripts/audit_session.py`.

**Project-owned files — edit:** none.

### The dual-plan round pages on an unreadable registry it reads and leaves no empty round directory [since 94db2e10b]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** The design, test-case, component, needs, open-items, frame
(`external.toml`) and assumptions registries are first read whole when the
dual-plan round allocates its `docs/plans/DP-NNN-<wi>/` directory and raises
the id watermark. When one of them cannot be read, the round now pages with
"the planning context is unusable: " and the carrier's refusal naming that
registry, before any planner brief is composed, as an unreadable requirement
or interface registry already did at the round's surface read. Before, the
refusal escaped the round and left an empty round directory behind, a round
number handed out with no record of it. The allocation now removes the
directory it just created when raising the watermark fails, so the mark does
not move. An absent or malformed `docs/id-watermark` is refused by the
allocation as before, and that refusal still stops the round.

**Forced migrations: none.**

**What to do.** Overwrite the two scripts together; no registry row changes.

**Kit-owned files — overwrite:** `scripts/plan_artifacts.py`,
`scripts/plan_runner.py`.

**Project-owned files — edit:** none.

### The component-context block opens differently for a work item citing nothing and for one whose citations reach no component [since 856368c20]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** The component-context block (the one the worker
assignment, single-plan and dual-plan planner's briefs carry and
`review_brief.py context` writes) no longer opens with "WI-NNNN has no
component context." whenever no component is reached. A work item whose
context was derived from nothing, because it cites no requirement and its
specification cites no interface, or because every identifier it cites
names no live row, opens with "WI-NNNN cites no live requirement and no
live interface, so it has no component context." One whose cited
requirements, or whose cited interfaces, reach no component opens with the
derived-from line that names them, with "they reach no component." after
its colon, for example "Component context of WI-NNNN, derived from
its requirements SR-001: they reach no component." The unplaced and unknown
lists after the opening line, the components' order and the 12,000-character
bound are unchanged.

**Forced migrations: none.**

**What to do.** Overwrite the script. A tool or test of yours that matched
"has no component context." still matches the citing-nothing line, which
ends with those words; a work item whose citations reach no component now
opens with the derived-from line instead. A project with no component rows
sees that line for a work item citing requirements, then every cited
requirement and every design row below it listed as unplaced, as before.

**Kit-owned files — overwrite:** `scripts/component_context.py`.

**Project-owned files — edit:** none.

### The traceability script's comments stop describing an interface signal type [since ce0cf371c]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** No behaviour changed, only comments and one docstring. An
interface row has carried no `signal` or `signal_note` cell since the row
became one owner, its far side and a typed statement, and the kit's own
needs no longer ask whether an interface's signal is discrete or variable.
Four comments still described that typing as a live cell — a closed
vocabulary, a reason cell, an optional cell — and now say the cells left.
Nothing carries the discrete/variable distinction: the `channel` cell types
the medium that crosses, which the interface-row shape entry's "subsumed by
`channel`" overstated. A registry still carrying either cell is refused as
before. No command's output, help text or exit code changed.

**What to do.** Nothing beyond the overwrite.

**Kit-owned files — overwrite:** `scripts/trace.py`.

**Project-owned files — edit:** none.

### The traceability check judges every interface tie-back and requirement boundary reference once the frame declares any row [since 0d404e86a]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** The frame's rules now share one vacuity condition. An
interface's tie-back (`interface_to_external`, `interface_from_external`)
and a requirement's boundary reference (`boundary_refs`) were judged only
while `external.toml` declared at least one crossing. They are now judged
whenever it declares any row: an entity, a crossing or a relationship. So a
frame declaring entities or relationships and no crossing now draws a strict
finding for each tie-back or boundary reference naming a crossing, in the
frame class (`FINDING (frame): IF IF-001 InterfaceToExternal references
unknown crossing B-99`, `FINDING (frame): SR SR-001 Boundary-Refs references
unknown crossing B-99`), and `trace.py --strict` exits 1. The coverage
advisories are reported too; with no crossing declared, only the count of
requirements naming no crossing can print. Before, both rules stood down
there, and the report's frame section said every crossing Entity,
relationship From/To and IF tie-back resolves over references it never
judged. A project declaring no frame (no `external.toml`, or one declaring
no row, as the scaffolded file with only its `-000` examples does) draws no
finding and no advisory line from the frame's resolution, its tie-backs or
the requirement join, as before; its report shows no frame section unless
another rule's finding joins the frame class (the stakeholder list, the
need sources). A frame declaring crossings is judged as before.

**What to do.** Nothing beyond the overwrite, unless your frame declares
entities or relationships and no crossing. Then run `trace.py --strict`:
each new `FINDING (frame)` line naming an interface tie-back or a
`Boundary-Refs` value is a dangling reference. Fix the reference, or
declare the crossing it names in `external.toml`.

**Kit-owned files — overwrite:** `scripts/trace.py`.

**Project-owned files — edit:** none.

### A shipped duplicate finder supersedes the dupes census [since a8c6e378c]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** A new shipped command, `scripts/check_duplicates.py`, with
its package `scripts/duplicates/`, finds duplication in your own Python tree
four ways: `identical` (normalized AST hashes match, locals renamed in order
of first use, docstrings, comments and annotations dropped), `similar`
(5-token shingles at a Jaccard of 0.85 or more), `behavior` (functions
written differently that do one job, by the rarity-weighted overlap of what
they call, pass, hold and read, at 0.6 or more) and `rule` (a concern's regex
fingerprints found outside its registered owner). A unit is a function,
method or nested function with at least 3 code lines. It reads two optional
TOML files: `docs/duplicates-rules.toml` (concerns, owner and allowed globs,
fingerprints, `exclude` globs) and `docs/duplicates-reviewed.toml`
(suppressions pinned to each member's body digest, so an edit re-opens the
finding; `fork = true` records a confirmed fork). A missing file reads as
empty; a malformed file or entry is reported, never raised. Every report
exits 0; a usage error (an unresolvable `--changed-since` ref, a named path
that does not exist) exits 2 with no report.

The kit's own census moves into the finder. `scripts/check_dupes_census.py`
is retired from the kit, and this repo now reads its `[dupes-census]` stamp
through the finder's `--census`. That census is this repo's own sensor: it
reads the kit's script tree (`project-trajectory/scripts`) and nothing else,
so in your repo it prints that no such tree is here. It is not a step for
you.

**What to do.** Nothing is required. Copy the new command and package as a
tool; run it when you want a report, and add the two declared files only if
you want rules or reviewed suppressions. You have no command to switch and
no stamp to re-stamp. If you adopted `[step:dupes-census]` with
`scripts/check_dupes_census.py`, keep both as they are: the kit no longer
ships that file, so your copy is yours and keeps measuring your `scripts/`
tree against your own stamp.

**Kit-owned files — overwrite:** `scripts/check_duplicates.py`,
`scripts/duplicates/__init__.py`, `scripts/duplicates/declared.py`,
`scripts/duplicates/join.py`, `scripts/duplicates/modes.py`,
`scripts/duplicates/python_reader.py`, `scripts/duplicates/readers.py`,
`scripts/duplicates/report.py`, `scripts/duplicates/rules.py`,
`scripts/duplicates/scope.py`, `scripts/duplicates/suppress.py`,
`scripts/duplicates/units.py`, `scripts/kitlib/bootstrap_manifest.py`.

**Project-owned files — edit:** none.

### The skills check refuses a name that is not its folder, a description over 1,024 characters and a link naming no file [since a8c6e378c]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** `gen_skills_index.py --check` now reads each source skill's
frontmatter with a stricter reader and refuses, on one `REFUSED - <skill>:
<case>` line per case and exit 1, before the description floor and the index
comparison:

- a frontmatter not opened by `---` on the first line, or never closed;
- a `name` that is blank, over 64 characters, not kebab-case (lowercase
  letters, digits and single hyphens, none leading or trailing) or not its
  folder's name;
- a `description` that is blank or over 1,024 characters (the 100-character
  floor stays);
- a `compatibility` over 500 characters;
- `name`, `description` or `compatibility` written as a flow collection, an
  anchor, an alias, a tag, an unclosed quote, a quote followed by text, an
  indented mapping or sequence, a block scalar with a line indented less than
  its content, or a plain (unquoted) value a YAML loader refuses: one holding
  a colon before a space or its line's end, or opening with `- `, `? `, `,`,
  `]`, `}`, `%`, `@` or a backtick, on the key's line or the line below it;
- a relative Markdown link naming no file from the skill's folder (its
  `#fragment` stripped; absolute paths, `scheme:` addresses and bare `#anchor`s
  are not checked, nor links in code).

`gen_skills_index.py --check-agents` also judges each per-agent copy's relative
links from that copy's own folder, once no copy has drifted, and refuses each
failing one on a `LINK - <copy>: <case>` line and exit 1. The reader now also
reads quoted values, ` #` comments, folded continuation lines and `|`/`>` block
scalars, where the old one read a value's raw text; the kit's own skills read
the same either way, so `skills/INDEX.csv` is unchanged.

**What to do.** An adopter skill breaking a limit now fails the step, wherever
the step runs the generator: a repository that keeps the kit's skills source
beside `check.py`, as the kit's own does (in a plain scaffold the generator is
not beside `check.py` and both skills steps stay vacuous, as before). To judge
your own skills, run `python <kit>/scripts/gen_skills_index.py --skills
<your skills> --check`, and `--check-agents --source <your skills>` from your
repository root, and fix each refused skill at its source: make the folder and
the `name` agree, shorten the field, write it as a plain, quoted or block
scalar (quote a value holding `: `), and point a link at a path that resolves
from every copy (each copy sits three folders below the repository root, so a
root-relative `../../../<path>` resolves from the source, where it too sits
three folders down, and from every per-agent copy alike). Then refresh the
copies with `bootstrap.py --dest . --sync`, which also brings the `antidote`
skill's fixed link into your materialized copies.

**Kit-owned files — overwrite:** your materialized `antidote` skill copies
(`.claude/skills/antidote/SKILL.md`, and the `.gemini/` and `.agents/` copies
where present; its process link now reads
`../../../project-trajectory/PROCESS.md`) and your materialized
`spine-authoring` copies (its description, which holds `: `, is now quoted),
through `bootstrap.py --sync`;
`scripts/gen_skills_index.py` only where your repository carries the kit's
scripts. The `antidote` link resolves, from the kit's source skill as from
every copy, only where the kit sits at `<root>/project-trajectory/`; with the
kit under another folder, both checks refuse it until it is pointed at the
kit's `PROCESS.md` from where the skills sit.

**Project-owned files — edit:** any skill of your own the check now refuses.

### An import-contract checker ships, reporting cycles and the layers, light modules, forbidden imports and independent groups a project declares [since a8c6e378c]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** A new script, `scripts/check_imports.py` (SR-261), reads
the Python (`ast`) and JS/TS (tokens) import graph of `--root` and reports
import cycles. Where `docs/import-contracts.toml` exists, it also checks the
contracts that file declares: `layers`, `light` modules, `forbidden` imports
and `independence` between groups, each silenced pair by pair by an `ignore`
list. The declaration's closed schema is in the script's docstring. No file
at the default path means cycles only; a `--contracts` path naming no file
is refused with exit 2. A file that does not parse, or names an unknown table, kind
or key, or holds a wrong type, is refused with exit 2. A report exits 0;
`--strict` exits 1 on any finding, or on any source file it could not read.
No scaffolded step runs it, and no file is scaffolded for it: nothing changes
in a repository that does not run it.

**What to do.** Nothing beyond the copy. To use it, write
`docs/import-contracts.toml` (a Python project whose modules import each other
by package usually wants `roots = ["."]` or `["src"]` under `[python]`), run
`python scripts/check_imports.py --root .` and read its report; to gate on it,
add your own `[step:]` running it with `--strict`.

**Kit-owned files — overwrite:** `scripts/check_imports.py` (new),
`scripts/bootstrap.py` and `scripts/kitlib/bootstrap_manifest.py` (the
inventory now ships it).

**Project-owned files — edit:** none.

### The light spine: with the work-item layer declared off, every pending open item is a decision card [since a8c6e378c]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** A repository may now carry its stakeholder needs and open
items alone, with no work item (`ADOPTING.md` §8, "The light spine"). Its
opt-in is the existing dial `[checks] trajectory_check = false` in
`docs/process.toml`. Under that dial, the open-items queue that feeds
`docs/open-items.html`, its pending count and `docs/status.md`'s generated
status block now holds **every** pending item, beside whatever queued or
claimed rows cite it, and names none as uncited. A card for an item no row
cites carries no "Holds" field, and the status block lists such an item
with no "(holds ...)" note. With the dial on, which is the shipped default,
nothing changes: the page and the status block are byte-identical, and a
pending item no queued or claimed row cites is still an error. The
warn-only ruled-cover report (`gen_open_items.py --ruled-cover`) now counts a
later `implemented` item as cover for the ruled items it names, as it counts a
pending one; a full-spine repository writes no `implemented` and sees no
change. The open-items template's header and the dial's comment in
`process.toml.template` describe the variant.

**What to do.** Nothing beyond the overwrite, unless your repository already
declares `trajectory_check = false` and keeps pending open items. Its next
`open-items` freshness check then reads `docs/open-items.html` stale once,
because the items the integrity notice named now render as cards. Run
`python scripts/gen_open_items.py` (and `python scripts/gen_trajectory.py
--status` if `docs/status.md` carries the generated block) and commit the
result. To adopt the light spine, follow `ADOPTING.md` §8.

**Kit-owned files — overwrite:** `scripts/kitlib/spine.py`,
`scripts/pending.py`, `scripts/gen_open_items.py`, `scripts/traj_status.py`,
`registries/open-items.template.toml`, `process.toml.template` (the
comment only; your dial values are yours to re-apply).

**Project-owned files — edit:** none.

### deep-module-design gains the deletion test, the Rule of Three, proving equivalence, recording forks, independent repositories and the duplicate finder's triage [since dd8359270]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** The `deep-module-design` skill states five more rules and a
triage. **The deletion test** (a new procedure step): before adding a layer,
imagine deleting it; complexity that would collapse into one place marks a
pass-through, complexity that would scatter across callers earns the layer its
keep. **The Rule of Three** (a new procedure step, which now carries the "never
fuse behind a mode flag to lower a count" clause the shared-step step held):
a third occurrence of look-alikes is the prompt to look for a shared reason to
change, and they are extracted only on that proof. **Prove equivalence before deleting
a duplicate**, **record an intentional fork and ask before merging it** (an
entry with `fork = true` and its reason in place of its digests in the duplicate
finder's `docs/duplicates-reviewed.toml`)
and **repositories stay independent** (a pinned vendored copy with a hash
manifest, or a mirrored skill with a drift check, never a relative import
across checkouts). **The triage** gives each finding of
`scripts/check_duplicates.py` one of four answers: consolidate, record as
reviewed, record as a fork, or add a rule. The skill's procedure steps are
renumbered (1 to 8, from 1 to 6), its description now also names triaging a
duplicate finding, so `skills/INDEX.csv`'s row changes, and its PROCESS.md §3
reference is now a link, `../../../project-trajectory/PROCESS.md`, resolving
from every copy where the kit sits at `project-trajectory/`.

**What to do.** Nothing beyond the overwrite. Refresh your materialized copies
with `bootstrap.py --dest . --sync` and regenerate your `skills/INDEX.csv`. If
your own text cites one of this skill's steps by number, re-point it.

**Kit-owned files — overwrite:** `skills/deep-module-design/SKILL.md`,
`skills/INDEX.csv`, and your materialized `deep-module-design` copies
(`.claude/skills/`, and the `.gemini/` and `.agents/` copies where present),
through `bootstrap.py --sync`.

**Project-owned files — edit:** none.

### The duplicate finder reads PowerShell, the brace languages and shell, and reports a function defined twice [since 79143a31e]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** `scripts/check_duplicates.py` now reads more than Python.
Every mode applies to every language, and units compare only within one
family:

- PowerShell (`.ps1`, `.psm1`), read through PowerShell's own parser.
- JS/TS as one family (`.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.tsx`, `.mts`,
  `.cts`).
- C# (`.cs`), Java (`.java`), Kotlin (`.kt`, `.kts`), Go (`.go`) and Rust
  (`.rs`).
- C/C++ (`.c`, `.h`, `.cc`, `.cpp`, `.cxx`, `.hpp`) and shell (`.sh`,
  `.bash`).

`.psd1`, `.cmd` and `.bat` files are scanned for rule fingerprints and hold
no units. Any other extension is not read. A file whose lexing fails is a
notice, and its units are skipped. JSX is read in `.js`, `.mjs`, `.cjs`,
`.jsx` and `.tsx` files (element text is text). A new mode,
`redefinition`, runs by default: a function defined twice in one block of
one PowerShell or shell file is reported with both lines, since only the
later definition runs; definitions in two branches of a conditional, or in
a child scope, are alternatives and are not reported. It is never
suppressed; a reviewed entry of that mode is reported as a problem.

**`pwsh` is optional.** When it is installed, the finder runs it once per
run over every PowerShell file. It caches each file's result under the
system temp folder, keyed on the file's modification time and size; the
cache is disposable at any time. When `pwsh` is absent or fails, each
PowerShell file is a notice, "PowerShell not read", never a silent pass. A
cached result is read without `pwsh`, and the rule scan blanks PowerShell
comments without it. If your tree holds third-party code in these languages
(`node_modules`, `vendor`), the finder now reads it unless an `exclude` glob
in `docs/duplicates-rules.toml` covers it.

**What to do.** Overwrite the files below. Install `pwsh` only if you want
PowerShell read. If a vendored tree of a newly read language sits in your
scanned paths, add an `exclude` glob for it. If you call the finder with no
`--mode` and parse its JSON, expect the `redefinition` mode among the
findings.

**Kit-owned files — overwrite:** `scripts/check_duplicates.py`,
`scripts/duplicates/__init__.py`, `scripts/duplicates/declared.py`,
`scripts/duplicates/modes.py`, `scripts/duplicates/readers.py`,
`scripts/duplicates/report.py`, `scripts/duplicates/suppress.py`,
`scripts/duplicates/units.py`, and the new `scripts/duplicates/brace_lex.py`,
`scripts/duplicates/brace_reader.py`, `scripts/duplicates/brace_units.py`,
`scripts/duplicates/ps_helper.ps1`, `scripts/duplicates/ps_reader.py`,
`scripts/duplicates/ps_scan.py`, `scripts/duplicates/scan_only.py`,
`scripts/duplicates/shell_reader.py`, `scripts/duplicates/token_units.py`,
and `scripts/kitlib/bootstrap_manifest.py`.

**Project-owned files — edit:** none.

### A repository can declare its spine's depth; the default, the full spine, changes nothing [since 956e3f678]

*(Anchored at the commit the change's branch is rebased on: the change lands in the
commits after it. Re-anchor at the landing commit when it merges.)*

**What changed.** `docs/process.toml` takes a new table, `[spine]`, with one
key, `depth`: `"full"` (the shipped value, and what an absent table or key
reads) keeps every tier as before; `"requirements"` switches the design tier
(the LLR registry) off. Under `"requirements"`: no design row is required,
a test case verifying its system requirement decomposes it, the derived
stage never sits at DevStg-LLReqs, back-link coverage counts the system
requirements a design row was owed for, and a design row left in the
registry is an integrity finding naming it (`trace.py --strict` exits 1)
until it is retired or the depth goes back to `"full"`. Any other value
reads as `"full"` and is refused by name, by `trace.py --strict` and by the
loop's configuration check. The stage fingerprint folds the depth only when
it is not `"full"`, so a full-spine repository's cached `docs/stage` does not
move. Two new refusals reach a repository at the default too, each only over
a broken file: `trace.py --strict` now also exits 1 when `docs/process.toml`
cannot be read or parsed, or declares `spine` as something other than a
table, since the depth reader's refusal is an integrity finding whether or
not the file declares `[spine]`; and the loop's configuration check now
refuses by name any of its sections (`[authority]`, `[checks]`,
`[policies]`, `[spine]`) declared as something other than a table, whose
dials would otherwise read their defaults in silence. A well-formed file
meets neither. Components, the code-level interfaces, the scaffold and the
documents under `"requirements"` are later slices of the same work item;
until they land, `"requirements"` turns off the design tier alone.

**Forced migrations: none.**

**What to do.** Overwrite the scripts. Optionally add the `[spine]` table
from the template to your `docs/process.toml`, with `depth = "full"`; a file
without it reads the same.

**Kit-owned files — overwrite:** `scripts/trace.py`, `scripts/coherence.py`,
`scripts/derive_stage.py`, `scripts/spine_rules.py`, `scripts/gen_arch_map.py`,
`scripts/agent_policy.py`, `scripts/kitlib/config.py`,
`scripts/kitlib/ladder.py`, `scripts/kitlib/spine.py`,
`scripts/kitlib/stage.py`.

**Project-owned files — edit:** `docs/process.toml` (optional: the `[spine]`
table).

### The complexity census measures PowerShell, and notes a PowerShell file it cannot read without failing [since 1a8763869]

*(Anchored at the branch's base: the change lands in the commits after it.)*

**What changed.** `scripts/check_complexity.py` reads a `.ps1` or `.psm1`
file its include globs match as PowerShell. Each top-level function (inside
no other function or class method) is a row keyed `path::name` with its
cognitive complexity and SLOC, compared under the same threshold, baseline
and modes as a Python row. A nested function is scored into its enclosing
one; a file's top-level functions are its public symbols. The scores come
from the duplicate finder's `pwsh` reader: `scripts/duplicates/ps_helper.ps1`
now computes each function's score and SLOC, and each file's line count, in
the pass that parses it, by SonarSource's rules (a `switch` once, whatever
its case count; a labelled `break` or `continue` and a direct recursive call
1 flat), and states them in its header. The census never decodes a
PowerShell file itself, so a UTF-16 or ANSI file `pwsh` reads is measured.
The finder and the census share one cache; the changed helper re-reads every
file once. The cache is now written to a file beside it and moved into
place, and a cache file another user owns is ignored.

When PowerShell cannot be read (`pwsh` absent or failing, or a file failing
to parse), every mode prints `check_complexity: NOTICE - <path>: PowerShell
not read (<why>); its rows are not measured` on stderr, and nothing fails on
it: a
gating run leaves that file's stamped rows out of the comparison and compares
the rest, and `--restamp` carries its stamped rows over unchanged. A tree with
no PowerShell file sees no change and no notice. `census()` takes an optional
third argument, a list that receives each file not read as `(path, why)`.

The command's default include adds `.ps1` and `.psm1` under the kit's own
`project-trajectory/scripts/` and `tests/`; `DEFAULT_INCLUDE` itself stays
Python, so `flag_axis.py` is unchanged. A project that passes its own
`--include` globs measures PowerShell only if one of them matches a `.ps1` or
`.psm1` file.

**Forced migrations: one dependency.** `check_complexity.py` now imports
`scripts/duplicates/` (the PowerShell reader), so the census, and the
readability report that imports it, need the duplicate finder's package
present. It ships with every scaffold since WI-1152; a tree that dropped it
must restore it.

**What to do.** Overwrite the files below. To measure your PowerShell, add
its globs to your census run's `--include` (the shipped profile declares no
complexity step), then re-stamp (`--restamp`) where `pwsh` is installed, so
the baseline gains the rows over your threshold, and review the diff. A run
where `pwsh` is missing keeps those rows rather than dropping them.

**Kit-owned files — overwrite:** `scripts/check_complexity.py`,
`scripts/duplicates/ps_helper.ps1`, `scripts/duplicates/ps_reader.py`.

**Project-owned files — edit:** your census run's `--include`
(optional: PowerShell globs) and `docs/complexity-baseline` (a re-stamp, if
you add them).

## 5. Promotion: when this pack stops being prose

This pack is deliberately **not** mechanized. Re-syncs are rare, every adopter is
inside the owner's own development sphere, and the LLM does the judgement work
under every design — so investing in what it reads beats investing in selectors
(the proportionality doctrine, SN-012). Since WI-916 this repo's commit bar
refuses a change to a shipped kit file unless the change adds a §3/§4 entry
anchored at its trunk base: the entry's presence and its anchor are held, and
whether the entry says enough stays with review.

**The promotion trigger, named so it is a decision rather than a drift:**

- the **first out-of-sphere adopter**, OR
- the **second observed drift incident** in this pack (the first, in the prose
  regime, was the `downstream-resync` skill's hand-maintained recipe copy going
  stale within weeks at zero re-sync traffic — caught by an audit, not by use).

Either event is evidence that attention has stopped being a sufficient enforcer.

**What promotion means.** Each entry lifts into a row of a shipped **migration
registry**: `since` SHA, a **detect probe** where one exists, the action, and a
pointer to the prose. Detection selects where it can; the SHA range selects the
rest. That lift is mechanical *precisely because* every entry here already carries
its `[since <sha>]` — the anchor is the column, so promotion is a transcription
rather than a re-derivation. The registry is only better than this document if its
**enforcer lands with it**; a registry no check enforces rots exactly like the
prose it replaced.

**If a detector ships early**, on its own, because some migration warrants one
anyway: record it in that migration's entry here. The kit already ships thirteen
detector-style migrations under a settled four-way taxonomy (auto-migrate,
degrade-gracefully, warn-only, hard-refuse), and none of them consults
`docs/kit-version` — each infers the repo's actual state from its artifacts, which
is why version-blind re-syncs have mostly survived. The two mechanisms compose
rather than compete.
