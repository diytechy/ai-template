# WI-1084 plan, revision 1: the spec move leaves a link that resolves only from the destination as written

Written in the worktree `D:/ai-template-wt-wi1084`, branch `maint/wi-1084`,
cut from `refactor_again` at `11b29c30f`. `planmode = "single"`: this commit
carries the plan alone, and nothing else changes until the coordinator's
go-ahead.

**Coordinator's rulings:** decisions 1 to 11 (section 8) confirmed as
proposed, 2026-11-28; the build proceeds from this revision.

Read in full: the spec `docs/work/queued/WI-1084-spec-move-final-links.md`,
its coverage bound included; its scope critique
`docs/reviews/2026-11-28-scope-critiques/WI-1084.md`; its specref, WI-1077's
closed spec, and WI-1077's close-out commit `36fe13391`. Code read:
`spec_move.py` whole; every caller of it under `project-trajectory/scripts/`
(`integrate._claim_locked`, `_abandoned_claim`, `_claim_delta`,
`_relinked_exactly` and `staged_done_when_refusal`; `handback.close_partial`,
`_apply_plan` and the adjudication close; `consolidate.archive_absorbed` and
`archive_scope`; `plan_gate.build_paths` and `_is_home`; `trunk_step.rebase_links`
and `compile_log`; `adoption_record._commit_close`); `kitlib/verdict.py`'s
`mechanical_close`, `_closed_wi_ids` and `_outside_relinked`;
`kitlib/done_when.py`'s `changes`, `claim_copy`, `_copy_at`, `digest`,
`_only_relinked` and `staged_hold`; `kitlib/plan_pass.py`'s `done_when_digest`
and `gate_rows`; `bookkeeping._scratch`; `check_docs.check_links`;
`gen_arch_map.read_test_tags`. Rows read: LLR-145, SR-156, TC-139, LLR-137,
TC-130, LLR-144, LLR-151. Tests read: `tests/test_spec_move.py` whole,
`tests/test_rule_sync.py::test_the_fragment_link_rebase_is_the_spec_moves`,
the link-aware cases of `tests/test_integrate.py` and `tests/test_handback.py`,
`tests/conftest.py` (`SLOW_MODULES`).

**The measurements below used a throwaway prototype**: a copy of
`spec_move.py` under `D:/rt1084/proto`, outside the repository, driven by
scratch probes there. The worktree was not edited; nothing of it survives
into this commit.

## Ids

None minted. LLR-145 and TC-139 are the rows (both `Accepted`), so their text
is amended in place (section 4). LLR-550 to LLR-552 and TC-650 to TC-652 stay
unminted, so no `--bump-ids` run is owed. No decisions record is owed: every
choice below is stated by LLR-145 as amended or by LLR-137 as it stands.

## Measured (this branch's base, `11b29c30f`)

**M1. Today's rebase, through the real move.** A spec moved from
`docs/work/queued/` to `docs/archive/work/complete/`, carrying one link of each
kind, with `docs/plans/WI-1/plan.md` present:

| Link as written (from `queued/`) | Today, after the move | Resolves from `complete/`? | Prototype, after the move |
|---|---|---|---|
| final location `../../../plans/WI-1/plan.md` | `../../../../plans/WI-1/plan.md` | no | `../../../plans/WI-1/plan.md` (as written), resolves |
| the same with `#p` | `../../../../plans/WI-1/plan.md#p` | no | as written, resolves |
| source location `../../plans/WI-1/plan.md` | `../../../plans/WI-1/plan.md` | yes | the same |
| the same with `#p` | `../../../plans/WI-1/plan.md#p` | yes | the same |
| neither `../../plans/WI-9/gone.md` | `../../../plans/WI-9/gone.md` | no | the same |
| resolves from both (`../log.md`, `docs/log.md` and `docs/archive/log.md` present, moving `docs/specs/` to `docs/archive/specs/`) | `../../log.md` | yes | the same |
| self `WI-1-x.md` | `WI-1-x.md` | yes | the same |
| self in a dated archival (`X.md` to `X.2026-01-01.md`, an older `docs/archive/specs/X.md` present) | `X.2026-01-01.md` | yes | the same |
| a sibling moved in the same call (`WI-2-b.md`, `./WI-2-b.md#x`) | `WI-2-b.md`, `WI-2-b.md#x` | yes | the same |

The prototype's rule (section 1) changes only the two final-location rows. In
each case the prototype's oracle, given the move's resolver, returned what the
rebase wrote before the inbound half ran (the self and sibling links rebased to
the vacated path, which the inbound half then redirects). With the vacated
paths not counted (the mutation T4 names), the dated-archival self link stayed
`X.md` and pointed at the older archive.

<!-- fig: cmd="python -I D:/rt1084/probe2.py D:/ai-template-wt-wi1084 <project-trajectory/scripts | D:/rt1084/proto> D:/rt1084/p2-<today|proto> (scratch probe and prototype, outside the repository)" rev="11b29c30f, 2026-11-28" -->

**M2. The smoke tier** collects 4053 tests against `max-tests = 4060`.

<!-- fig: cmd="python -m pytest -m smoke --collect-only -q -p no:cacheprovider" rev="11b29c30f, 2026-11-28" -->

**M3. The two refinements the bound leaves open do not occur.** No relative
link in `docs/work/`, `docs/archive/work/` or `docs/log.d/` is percent-encoded,
and none in the work specs climbs five or more directories (so none can leave
the repository from a spec's depth).

<!-- fig: cmd="grep -rhoE '\]\([^)[:space:]]*%[0-9A-Fa-f]{2}[^)[:space:]]*\)' docs/work docs/archive/work docs/log.d | wc -l; grep -rhoE '\]\((\.\./){5,}[^)[:space:]]*\)' docs/work docs/archive/work | wc -l" rev="11b29c30f, 2026-11-28" -->

**M4. The test modules importing `spec_move` or a script that imports it**
(`integrate`, `handback`, `consolidate`, `plan_gate`, `trunk_step`,
`adoption_record`, and `tests/integrate_fixtures.py`, which imports
`integrate`): 48.

<!-- fig: cmd="grep -lE 'load_script\(\s*.(spec_move|integrate|handback|consolidate|plan_gate|trunk_step|adoption_record).|^\s*(import|from) (spec_move|integrate|handback|consolidate|plan_gate|trunk_step|adoption_record|integrate_fixtures)\b' tests/test_*.py | wc -l" rev="11b29c30f, 2026-11-28" -->

## 1. The rule in code (Done-when 1)

**Where.** In the per-link decision of the rebase half,
`_rebased_link_target(target, old_dir, new_dir, resolves=None)`. It gains one
optional input, `resolves`, a predicate over a repository-relative posix path.
After the existing exclusions (`_resolvable_link` with the root-relative
excuse) and after `resolved = normpath(join(old_dir, base))`, one test is
added: when `resolves` is given, `resolves(resolved)` is false and
`resolves(normpath(join(new_dir, base)))` is true, the decision is None (leave
the link as written). Otherwise it re-relativises exactly as today. The
source is asked first, so a link resolving from both directories is rebased
as today. Without `resolves`, the decision is today's, byte for byte.

**What "resolves" checks.** The spec's bound: the path the link names exists
on the filesystem the move runs on. `_resolvable_link` already splits the
`#fragment` off, so only `base` is looked up, never the fragment. The lookup
is `(Path(root) / rel).exists()`, a file or a directory (the link check also
accepts a link to an existing directory). It is literal: no percent-decoding
and no confinement to the root, the bound's own words; neither shape occurs
(M3), and both refinements are listed as decisions. A lookup that raises
(`OSError`, or `ValueError` on an embedded NUL) reads as not resolving, so an
odd link is rebased as today and never aborts the move, the discipline
`_rewrite_md_links` already keeps.

**The predicate.** A new public `path_resolver(root, vacated=())` returns it:
true for a path in `vacated`, else the lookup above. `_rebase_moved_spec_links`
builds it once per call, over its `root`, with every source of its `moves` as
`vacated`, and passes it to each decision.

**When it is asked.** At the moment the rebase runs today: after
`_place_moved_file` has put the file (or its rewritten text) at the
destination, before the inbound half. So both questions are asked of the tree
after the move, with each path the same call vacated counted as existing.

- **The old-directory question** is therefore asked of a superset of the tree
  before the move: everything the pre-move tree held is there, the vacated
  sources by the predicate and the rest unchanged, and the only extras are the
  destinations and the directories the placement created. A link that
  resolved from the old directory before the move still does, so it is
  rebased as today. An extra can only turn "leave" into "rebase", and
  rebasing a link that resolves to a destination or to a new directory keeps
  its target, so the superset cannot turn a right link wrong.
- **The new-directory question** asks the tree the link will live in. A link
  left as written names, from the new directory, a path that exists after the
  move or a path the move vacated; the inbound half runs next over every
  markdown file, the moved one included, and redirects the latter to its
  destination. So a link the rebase leaves always resolves once the ritual
  ends.
- **The moved file itself, and a sibling moved in the same call.** Such a link
  resolves, from the old directory, to a vacated path, which counts as
  existing: it is rebased as today (to the vacated path, from the new
  directory) and the inbound half redirects it to the destination, today's
  result exactly. Asking the after-move tree alone would get the old-directory
  answer wrong (the source is gone) and would then look the same text up from
  the new directory, where a different file may sit: the dated archival with
  an older undated archive of the same stem (M1's mutation row). The vacated
  rule is what keeps that case right; T4 pins it.

Asking the old-directory question before the placement instead was rejected:
a move with `new_text` (the handback and consolidation callers) carries text
the source never held, and one predicate asked after the placement treats
both shapes alike.

**The inbound half is unchanged.** `_redirected_link_target`,
`_relink_inbound_links`, `planned_writes`, `expected_relink` and
`exact_relink` are untouched (section 2 shows no caller needs them to change).
The order inside `move_spec` (place, rebase, redirect, stage) is unchanged.

## 2. The oracle and its callers (Done-when 2)

**The oracle** becomes `expected_rebase(text, old_dir, new_dir, resolves=None)`,
passing `resolves` through to the per-link decision. It stays text-in,
text-out: it asks nothing of disk unless the caller hands it a predicate that
does. Given the move's own predicate (`path_resolver(root, [src])` over the
tree the move ran on), it returns what the rebase writes; given none, it is
today's rule. An injected predicate is chosen over taking the root because the
move's predicate is not the bare filesystem (the vacated paths count), because
a reader of a git tree could hand in its own existence test without a second
rule, and because the no-predicate form keeps the log compile byte-for-byte.

**Every caller, what it does with the answer, and when it runs:**

| Caller | What it does with the answer | When, on which tree | Change |
|---|---|---|---|
| `_rebase_moved_spec_links` (calls `_rebased_link_target`) | writes the moved file's rebased text | at the move, the same tree | builds the predicate (section 1) and passes it |
| `expected_rebase` (calls `_rebased_link_target`) | returns the predicted text | wherever its caller runs | passes its `resolves` through |
| `trunk_step.rebase_links`, from `compile_log` (calls `expected_rebase`) | appends each `docs/log.d/` fragment to `docs/log.md` with its links rebased from `docs/log.d` to `docs` | later, on trunk at the station's compile | none: it passes no predicate and keeps today's rule (decision 4) |
| `tests/test_spec_move.py::test_move_rebases_the_moved_specs_own_links` (calls `_rebased_link_target`) | asserts a root-relative target is excused | in-process | none |
| `tests/test_rule_sync.py::test_the_fragment_link_rebase_is_the_spec_moves` (calls `expected_rebase`) | asserts the fragment rebase equals the oracle with no predicate | in-process | none |

**Byte comparisons over a moved file's own text: there are none.** No reader
re-derives the rebase of a moved file and compares bytes. The readers that
recognise a move's writes do it by path for the moved file and by the inbound
reading for every other file:

| Reader | What it compares | When, on which tree | Effect of the new rule |
|---|---|---|---|
| `integrate._abandoned_claim` (`_claim_delta`, `_relinked_exactly`) | the claim commit's moved spec by its `A`/`D` paths only; each other modified markdown file against `exact_relink` | later, at a re-claim over a crashed claim's commit | none: the moved spec's bytes are never compared |
| `plan_gate.build_paths` | a close's move is a record home by path; other modified markdown against `exact_relink` | later, at each lane commit and the landing | none |
| `kitlib.verdict.mechanical_close` (`_closed_wi_ids`, `_outside_relinked`), and through it `adoption_record._commit_close` | the close's `A`/`D` pair by name; a modified path outside `docs/work/` against the injected `exact_relink` | later, at the peel and at the adoption-record commit rule | none |
| `kitlib.done_when` (`changes`, `digest`, `staged_hold`, `lane_hold`) and `kitlib.plan_pass.done_when_digest` | the claim copy's Done-when items against the governing copy's, as normalized text; a lone claim-copy modification against `exact_relink` | later, at a hand close, the hook, the plan gate and the merge slot | a link in a Done-when item that resolves from the old directory is rebased and reads as before; one the move used to push too deep now stays as written and reads unchanged, so the readers see fewer changes, never more. They predict no rewrite, so nothing in them changes |
| `integrate._claim_locked`, `handback.close_partial` and its siblings, `consolidate.archive_absorbed` | perform moves through `move_spec` | at the move: the claim in its scratch worktree (a full detached checkout of HEAD, `bookkeeping._scratch`), the others in the lane or station tree | they get the rule with no change; in the claim's scratch an untracked or ignored target does not exist, so a link to one resolves from neither directory and is rebased as today |

So no reader needs to accept a second form, and the inbound half and
`exact_relink` need no change.

## 3. The tests (Done-when 1 and 2), red first

All four go in `tests/test_spec_move.py` (module tag `Implements: TC-139`), in
the smoke tier: the module is not in `SLOW_MODULES` and stays out of it (T1
runs the link check as a subprocess, as several of its existing tests already
run a script). The smoke tier goes from 4053 to 4057 of `max-tests = 4060` on this base
(M2); other branches add tests too, so the count is re-measured at the end and
the tier re-stamped only if smoke fails on membership alone (builder rule 16).

| # | Test | Shows | Red first? |
|---|---|---|---|
| T1 | a link written for the destination is left as written | WI-1077's shape: `queued/` to `docs/archive/work/complete/` through the real move; `../../../plans/WI-1/plan.md` and the same with `#p` stay as written; the log's inbound link to the spec is redirected as before; the real link check over the tree reports `0 broken` | red: today both are rebased one too deep and the link check reports them broken |
| T2 | a link resolving from the source, from both directories, or from neither is rebased as today | source (bare and with `#p`), both (`docs/log.md` and `docs/archive/log.md` present), neither (`../../plans/WI-9/gone.md`) each rebased one deeper, the fragment carried | green on head; bites a rule that asks the new directory first (the "both" link then stays as written and points at `docs/archive/log.md`) |
| T3 | the rebase oracle agrees with the move over the same tree | T1's and T2's spec moved; `expected_rebase(source text, old, new, resolves=path_resolver(root, [src]))` equals the moved file's bytes; with no predicate the oracle is today's rule (the two final-location links one deeper, every other link as T2) | red: the oracle takes no predicate today; then bites an oracle that drops it |
| T4 | a link to a path the move vacates counts as resolving from the source | the dated archival (`docs/specs/X.md` to `docs/archive/specs/X.2026-01-01.md`) with an older `docs/archive/specs/X.md` present: the self link `X.md` ends at `X.2026-01-01.md`; two siblings moved in one `_rebase_moved_spec_links` call, then the inbound half: `WI-2-b.md` and `./WI-2-b.md#x` end at the sibling's destination; the oracle, given the call's predicate, equals the rebase's text | green on head; bites a predicate that does not count the vacated paths (M1's mutation: the self link stays `X.md`) |

**One existing test is extended, not added** (decision 7):
`test_inside_a_git_repo_the_move_is_a_staged_git_mv` gains an inbound-linking
file and asserts it is staged with the move (`git diff --cached --name-only`
lists it and `git diff --name-only` does not), so LLR-145's "every rewritten
file is staged with the move" is driven by a test TC-139 names. Green on head.

**Clause to test**, LLR-145's added text: left as written (T1); source,
neither, and both rebased (T2); the fragment set aside (T1, T2); the vacated
paths count (T4); the prediction given the move's answers equals the write
(T3, T4), and given none makes no exception (T3, and the unchanged
`test_the_fragment_link_rebase_is_the_spec_moves`). The kept clauses' tests
are listed in section 4.

**Unchanged and run**: every other case in `tests/test_spec_move.py` and
`tests/test_rule_sync.py`; every test module importing a module that imports
`spec_move` (section 6, P4).

## 4. The rows (Done-when 3)

Both rows are checked against the three row rules: no code name (inherited
ones scrubbed), one obligation per row with every clause driven by a test
TC-139 names, and no child exceeding its parent.

### LLR-145 (`Accepted`; `detail` and `rationale` amended, every other cell unchanged)

**`detail`, in full:**

> The spec move moves a registry or spec file and keeps every markdown link in
> the repository true, as one indivisible operation. The moved file's own
> relative targets are re-relativised against its new directory, except a
> target that does not resolve from the old directory but does from the new
> one, which is left as written; a target resolving from the old directory, or
> from neither, is re-relativised. A target resolves from a directory when the
> path it names, its fragment set aside, exists on the filesystem the move runs
> on, a path the same move vacates counting as existing. Every inbound link
> whose target resolves to the vacated path is redirected. In both halves the
> link text is untouched, a fragment is carried, and external,
> protocol-relative and bare-anchor targets are left alone; a root-relative
> target is excused in the re-relativising half only. Line endings are
> preserved, and every rewritten file is staged with the move, so the
> operation lands as one changeset. The claim and the partial close perform
> their moves through it, and its command line performs the worker's terminal
> close move and the dated archival of a spec of record. Each half has a pure
> prediction of what a file's text becomes, applying the operation's own
> decision: the re-relativising prediction, given the move's existence
> answers, equals what the move writes, and given none makes no exception and
> re-relativises every such target; a crashed claim's recovery compares a
> modified markdown file's bytes against the redirect's prediction, byte for
> byte, to excuse the claim's own redirect writes without widening its
> conviction to any markdown edit.

**`rationale`, one sentence appended** (decision 8):

> A closing session writes its record before the move, naturally for the
> spec's final location one directory deeper, and re-relativising such a link
> from the old directory would push it deeper still; so a link only the
> destination resolves is left as written, while one resolving from neither
> is still re-relativised and left for the link check to report.

**Every clause the row states today, and where it went:**

| # | Today | Amended | Driven by (TC-139's tests) |
|---|---|---|---|
| 1 | "move_spec moves a registry/spec file" | "The spec move moves a registry or spec file" (function name scrubbed) | `test_move_rebases_the_moved_specs_own_links` and every move test |
| 2 | "keeps every markdown link in the repo true as ONE indivisible operation" | kept | `test_both_halves_of_the_ritual_still_run`, `test_the_archived_spec_passes_check_docs` |
| 3 | "the moved file's own relative targets are re-relativised against its new directory" | kept, with the exception, its definition and the source-or-neither sentence added | `test_move_rebases_the_moved_specs_own_links`, T1, T2, T4 |
| 4 | "every inbound link whose target resolves to the vacated path is redirected" | kept | `test_move_relinks_inbound_links_from_every_depth` |
| 5 | "(link text untouched" | kept, stated for both halves | `test_move_relinks_inbound_links_from_every_depth`, `test_move_rebases_the_moved_specs_own_links` |
| 6 | "#fragments carried" | kept ("a fragment is carried") | the same two, T1, T2 |
| 7 | "external/protocol-relative/bare-anchor targets left alone" | kept | the same two |
| 8 | "root-relative targets excused only in the rebase half" | kept ("in the re-relativising half only") | `test_move_rebases_the_moved_specs_own_links` |
| 9 | "line endings preserved via newline=''" | "Line endings are preserved" (keyword argument scrubbed) | `test_relink_preserves_crlf_and_skips_unrelated_files`, `test_the_rebase_preserves_crlf` |
| 10 | "every rewritten file is staged with the move so the ritual lands as one changeset" | kept ("the operation") | `test_inside_a_git_repo_the_move_is_a_staged_git_mv` (extended, decision 7), `test_the_move_stages_the_working_tree_content_not_the_stale_index_blob` |
| 11 | "integrate.claim and handback.close_partial call it for the claim and close moves" | "The claim and the partial close perform their moves through it" (names scrubbed) | `tests/test_integrate.py::test_claim_runs_the_link_aware_move_ritual`, `tests/test_handback.py::test_the_return_move_runs_the_link_aware_ritual`, each tagged TC-139 (decision 6) |
| 12 | "the CLI performs the worker's terminal close move" | "its command line performs the worker's terminal close move" | `test_the_cli_moves_src_to_an_explicit_dest` |
| 13 | "and the dated docs/archive/specs/ archival" | "and the dated archival of a spec of record" (path scrubbed) | `test_the_cli_archive_mode_computes_the_dated_destination` |
| 14 | "expected_relink is the pure oracle" | "Each half has a pure prediction ... the redirect's prediction" (name scrubbed; the rebase's prediction joins it) | `test_expected_relink_is_the_pure_oracle_of_the_inbound_half`, `test_exact_relink_is_the_rituals_bytes_and_nothing_else` |
| 15 | "integrate._abandoned_claim compares byte-for-byte to excuse a crashed claim's own relink writes" | "a crashed claim's recovery compares a modified markdown file's bytes against the redirect's prediction, byte for byte, to excuse the claim's own redirect writes" (names scrubbed) | `tests/test_integrate.py::test_a_crashed_claim_that_relinked_docs_is_still_re_cut`, tagged TC-139 (decision 6) |
| 16 | "without widening its conviction to any .md edit" | "without widening its conviction to any markdown edit" | `tests/test_integrate.py::test_an_md_edit_that_is_not_the_relink_still_convicts`, tagged TC-139 (decision 6) |
| new | (none) | the exception (resolves only from the new directory: left as written) | T1, T3 |
| new | (none) | "resolves": the named path, fragment set aside, exists on the filesystem the move runs on; a vacated path counts | T1, T2, T4 |
| new | (none) | a target resolving from the old directory, or from neither, is re-relativised | T2 |
| new | (none) | the re-relativising prediction: equal to the write given the move's answers, no exception given none | T3, T4, `tests/test_rule_sync.py::test_the_fragment_link_rebase_is_the_spec_moves` |

`title` ("Link-aware spec-move ritual (move + relink indivisible)"),
`sr_refs`, `test_refs`, `status` and `phase` are unchanged; the title names no
code. The rationale's existing text names none.

**Inside SR-156.** SR-156 states the lane lifecycle (claim, isolated run,
close, landing through one serial seam) and recovery of claim state from
version-control history at any crash boundary. LLR-145 states the operation
the claim and the close move a spec with, and the recovery's recognition of
the claim's own writes; the amendment narrows what the operation rewrites in
the moved file and adds no lifecycle step, no state and no landing path, so
it neither exceeds nor contradicts SR-156. SR-156 is not amended.

### TC-139 (`Accepted`; `method` amended, `evidence` regenerated, every other cell unchanged)

**`method`, in full:**

> Run the spec move's tests: an archival move redirects inbound links from
> every depth (text untouched, fragments carried, external URLs and bare
> anchors left alone), re-relativises the moved spec's own links one directory
> deeper with a root-relative target left alone there while the redirect still
> considers one, preserves CRLF line endings
> on both sides, and, inside a repository, is staged as a rename together with
> every file it rewrote; the documentation link check passes over the archived
> fixture while the same move without the re-relativising fails it, so the
> guard reproduces the defect it fixes. A moved spec's own link written for
> its final location, resolving only from the destination, is left as
> written, fragment and all, and the link check then finds nothing broken,
> while a link resolving from the source, from both directories or from
> neither is re-relativised as before, its fragment carried; a link to the
> moved file itself, or to a sibling moved in the same call, ends at that
> file's destination, even where its old path read from the new directory
> names another existing file; and the re-relativising prediction, given the
> move's own existence answers, equals what the move writes in each case,
> while given none it re-relativises every such link. A move that rewrites
> the file's text on the way still runs the whole operation; a missing source
> and an existing destination refuse; the command line archives to the dated
> destination, moves to an explicit one and refuses a missing source with a
> nonzero exit; the redirect's prediction and its exact byte reading accept
> the operation's own redirect and nothing else. The claim runs the operation
> inside its one claim commit, and a crashed claim whose commit carries the
> redirect writes is still re-cut while a markdown edit that is not the
> redirect convicts; the partial close runs it in reverse, one directory
> shallower.

**Every clause the cell states today, and where it went:** "Run the spec_move
suite" becomes "Run the spec move's tests" (module scrubbed); "redirects
inbound links from every depth (text untouched, fragments carried, external
URLs and bare anchors left alone)" kept; "rebases the moved spec's own links
one directory deeper" kept as "re-relativises", with the root-relative case
LLR-145 states joined to it; "preserves CRLF on both sides" kept; "stages a
git mv when the tree is a repo" becomes "inside a repository, is staged as a
rename together with every file it rewrote" (command scrubbed; decision 7's extension
named); "the REAL check_docs passes over the archived fixture while the
MUTATION TWIN - the same move without the rebase - fails it, so the guard
reproduces the defect it fixes" kept, the checker's name scrubbed to "the
documentation link check"; "a move with rewritten text (the handback shape)
still runs the whole ritual" kept, the module scrubbed; "a missing source and
an existing destination refuse" kept; "the CLI archives to the dated
destination and refuses nonzero" kept as "the command line ...", with the
explicit-destination move LLR-145's clause 12 needs; "integrate.claim runs the
ritual inside the one claim commit and a crashed relinked claim still re-cuts
while a non-relink .md edit convicts (tests/test_integrate.py)" kept, the
function and the test file scrubbed (the tests are named by the evidence
cell, decision 6); "the handback return runs it in reverse (tests/test_handback.py)"
kept as "the partial close runs it in reverse, one directory shallower", the
module and file scrubbed (the test drives the partial close). Added: the new
case (T1, T2, T4), the prediction's agreement (T3), and the redirect's
prediction and exact reading (LLR-145's clauses 14 to 16, driven by the
module's existing tests).

**`evidence`**: regenerated by `trace.py --root . --regen-evidence`, never
hand-written. The four new tests ride the module tag already named
(`tests/test_spec_move.py`); with decision 6 the cell gains the four call-site test
ids. `verifies` (SR-156, LLR-145), `level`, `tier`, `expected` and
`automated` are unchanged.

**Inside its rows.** Every behaviour the method names is one LLR-145 states
(section 4's table), and LLR-145 sits inside SR-156 (above), so TC-139
exceeds neither.

## 5. The RESYNC entry (Done-when 3)

Added to `project-trajectory/RESYNC_PACK.md`, after the last entry:

> ### The spec move leaves a moved spec's own link that resolves only from its destination as written [since 11b29c30f]
>
> *(Anchored at the preceding commit: the change lands in the commits after it.)*
>
> **What changed.** `scripts/spec_move.py` still re-relativises a moved
> file's own relative links against its new directory, except a link that
> does not resolve from the old directory but does from the new one: that
> link is now left as written. A link resolves when the path it names, its
> `#fragment` set aside, exists in the tree the move runs on; a path the same
> move vacates counts as existing, so a link to the moved file itself or to a
> sibling it moves still ends at that file's new path. A link resolving from
> the old directory, or from neither, is rebased exactly as before, so a spec
> whose links were all written for where it sat moves as it did. Your closing
> sessions see it at a close: a `## Deliverable` link written for
> `docs/archive/work/complete/`, one directory deeper than
> `docs/work/queued/`, which the close move used to push one directory deeper
> still (broken from both places), now survives the move and passes the link
> check. `spec_move.expected_rebase` takes an optional `resolves` predicate;
> without one it rebases every link as before, which is what
> `scripts/trunk_step.py`'s log compile still does. The inbound redirect is
> unchanged.
>
> **What to do.** Nothing. A closing session that wrote its Deliverable links
> for the spec's queued location, or fixed them by hand after the move, may
> keep doing so; links written for the final location now work too. A script
> of yours that predicts a move's own rewrite with `spec_move.expected_rebase`
> passes `resolves=spec_move.path_resolver(root, [src])` over the tree the
> move ran on.
>
> **Kit-owned files — overwrite:** `scripts/spec_move.py`.
>
> **Project-owned files — edit:** none.

## 6. Architectural delta and the build

The delta, by the `architecture-decomposition` skill's questions:

DELTA: within

- **States (A2).** None added; the move keeps no state.
- **Value domains (A3, A6).** The rebase's per-link outcome keeps its two
  values (rewrite, leave); "leave" gains one case. The oracle gains an
  optional predicate input. `spec_move` declares no interface row (no
  `Contract IF-` line, none in `docs/requirements/interfaces.toml`), so no
  interface cell changes.
- **Output on input (A4).** The moved file's rewritten text gains an input:
  the existence, on the move's tree, of each link's two resolutions, and the
  set of paths the call vacated. The oracle's output depends on the predicate
  its caller passes.

| Output | Inputs today | Input added |
|---|---|---|
| the moved file's own text after the move | its text, the old and new directories | existence of each link's old and new resolution on the move's tree; the vacated paths |
| `expected_rebase` | text, old and new directories | the optional predicate |
| inbound rewrites, `exact_relink`, the log compile | unchanged | none |

- **Boundaries and descent (A6, A8).** No import is added (`pathlib` is
  already imported), `spec_move` stays in CMP-008, and no new row is minted;
  LLR-145 carries the change (section 4). No refactor is needed.

| Plan-WI | Title | Covers | Interfaces | Predecessors |
|---|---|---|---|---|
| P1 | Tests first: T1 to T4 written and run on this head; T1 and T3 shown failing, T2 and T4 recorded green for their mutation proofs; decision 7's extension written, green | D1; D2; SR-156; TC-139 | no interface: tests only | |
| P2 | The code: `path_resolver`, the predicate in `_rebased_link_target`, `_rebase_moved_spec_links` and `expected_rebase`; their docstrings and the module docstring's discipline paragraph; T1 to T4 green; the three mutation proofs (new-first for T2, the dropped predicate for T3, vacated not counted for T4), each shown failing and reverted | D1; D2; SR-156; TC-139 | no interface: `spec_move` declares none | P1 |
| P3 | Rows and text: LLR-145 `detail` and `rationale`, TC-139 `method`; the TC-139 tags on the four call-site tests (decision 6); `trace.py --regen-evidence`; every touched registry parsed with `tomllib`; the RESYNC entry; `trunk_step.py --regen` and what it changes staged | D3; SR-156; TC-139 | no interface: rows and documentation only | P2 |
| P4 | Checks: `tests/test_spec_move.py`, `tests/test_rule_sync.py`; every module importing `spec_move` or a script that imports it (`integrate`, `handback`, `consolidate`, `plan_gate`, `trunk_step`, `adoption_record`), re-measured by grep at the build (48 modules on this base, M4, `test_integrate`, `test_handback`, `test_trunk_step` and other slow modules among them); `tests/test_import_layers.py`, `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`, `tests/test_dogfood_sync.py`; `trace.py --strict`, `check_trajectory.py --strict`; then `run_menu.py smoke` once, with `-n 6` at most and `--basetemp` under `D:/rt1084` | D4; SR-156; TC-139 | no interface: checks only | P3 |
| P5 | Close: the `## Deliverable` (each Done-when item, the red-first lines, the real summary lines, the acts owed, whether the fixed move left the Deliverable's own links right), the move to `docs/archive/work/complete/` with the fixed `spec_move.py`, `specref` cleared, `check_docs.py --root .`, the log fragment | D3; D4 | no interface: records only | P4 |

Excludes: TC-130 — it verifies the log compile under LLR-137, which this item leaves on today's rule (decision 4); its test in `tests/test_rule_sync.py` is TC-139's too and runs unchanged.
Excludes: TC-132; TC-145 — they verify the integrator's claim, its refusals, its bookkeeping commit and the landing (LLR-140, LLR-151, LLR-207, IF-186); the claim still moves its spec through the spec move, which this item changes only for a link written for the destination, and their modules run unchanged in P4; decision 6 adds TC-139 to four of their tests without changing what TC-132 or TC-145 states.
Excludes: TC-205; TC-257; TC-259 — they verify the verdict record's identity, its laundering guard and the review scope (LLR-140, LLR-207, LLR-262), which read a move's writes by path; section 2 shows no reader re-derives a moved file's bytes; their modules importing the integrator run unchanged in P4.
Excludes: TC-325; TC-326; TC-327; TC-328 — they verify the Done-when blessing (LLR-262, LLR-307 to LLR-310), whose readers compare a claim copy with its governing copy as text and never predict a rewrite (section 2); the new rule can only remove a change they would have read; their module runs unchanged in P4.
Excludes: TC-131; TC-144; TC-317; TC-369; TC-370; TC-417; TC-421; TC-422; TC-423; TC-424; TC-425; TC-426; TC-444; TC-445 — they verify the pause home, the dispatch loop, the claim's guard boundary, the trunk-name reader, the commit-hook floor, the record-checks route, the expected-failure mark and the spec lookups under SR-156; none reads a moved file's own links, and their modules that import the integrator or the handback run unchanged in P4.

**Why some clauses span several rows.**

- D1 and D2: P1 writes the tests red first and P2 makes them pass; the split is the test-first order, not a duplicated scope.
- D3: P3 amends the rows and writes the RESYNC entry; P5's Deliverable lists the acts owed that D3 asks for.
- D4: P4 runs the checks; P5 runs the link check over the moved spec, the last write that can break a link.

## 7. Acts owed (preview; the Deliverable gives the final list)

- **Amendments to `Accepted` rows (text only):** LLR-145 `detail` and
  `rationale`; TC-139 `method`, and its `evidence` as regenerated.
- **Routed traced changes:** none (`sr_refs` and `verifies` unchanged).
- **First acceptances:** none (no row is minted or rewritten from `Drafted`).

## 8. Decisions for the coordinator

1. **The rule's place and moment.** The test sits in the rebase's
   per-link decision, through an optional existence predicate the move builds
   over its own root with every path the call vacated counted as existing,
   and is asked after the placement, where the rebase runs today: the
   old-directory question over a superset of the pre-move tree, the new one
   over the tree the link will live in (section 1).
2. **"Resolves" is literal.** The named path exists (file or directory),
   the fragment set aside; no percent-decoding (the link check decodes) and
   no confinement to the root, as the bound words it; a lookup that raises
   reads as not resolving. Neither refinement's shape occurs (M3); each would
   cost one clause and one test.
3. **The oracle takes an injected predicate**, `resolves=None`, not the
   root; without it, today's rule exactly.
4. **The log compile keeps today's rule** (`trunk_step.py` untouched,
   LLR-137 and TC-130 unamended). A fragment is checked by the link check
   where it is written, in `docs/log.d/`, so its links are right from there
   before it compiles and the defect cannot arise the way it does for a spec
   moved after its Deliverable is written; adopting the rule there would
   amend a second `Accepted` row under another SR.
5. **No later reader changes.** None compares a moved file's own bytes
   against the rebase (section 2); the inbound half and `exact_relink` stay
   as they are.
6. **Tag four existing call-site tests with TC-139**
   (`tests/test_integrate.py::test_claim_runs_the_link_aware_move_ritual`,
   `::test_a_crashed_claim_that_relinked_docs_is_still_re_cut`,
   `::test_an_md_edit_that_is_not_the_relink_still_convicts`,
   `tests/test_handback.py::test_the_return_move_runs_the_link_aware_ritual`),
   so LLR-145's kept clauses on the claim, the partial close and the crashed
   claim's recovery are driven by tests TC-139 names (row rule 2); the
   evidence cell regenerates with them. The alternative, cutting those
   clauses, is rejected: the code still enforces them.
7. **Extend the existing in-repository staging test** with an
   inbound-linking file, so "every rewritten file is staged with the move" is
   driven; no test is added for it.
8. **LLR-145's rationale gains one sentence** stating why the exception
   exists. Without it, only `detail` is amended.
9. **No new row**: LLR-145 and TC-139 carry the change; no id is minted,
   no `--bump-ids`, no decisions record.
10. **The kit README's `spec_move.py` row and `trunk_step.py`'s
    docstring are left as they are**: the README row states the general rule
    and the exception's homes are the module's docstring and LLR-145. The
    RESYNC entry's only kit-owned file is `scripts/spec_move.py`.
11. **The smoke tier** gains four tests (4053 to 4057 of 4060 on this
    base); it is re-stamped on this branch only if smoke fails on membership
    alone, with about 4% headroom and the reason.
