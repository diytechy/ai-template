+++
id = "WI-1100"
title = "SN-026 says a consent surface holding at least one entry turns managed selection on, and LLR-044 stops contradicting itself"
workstream = "requirements"
specref = ""
sr_refs = ["SR-154"]
needs = ["WI-1099"]
buildtier = "quick"
safety_class = "ordinary"
priority = 2
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1100`, cut from `refactor_again`
at `aa22cb7a0`, with the commit hooks on and no plan phase
(`planmode = "none"`). No code or test changed. No id was minted, no status
moved, no snapshot was taken, and there is no decisions record: the two
cells state the choice the operator ruled (option (a), 2026-11-30). The
coordinator's rulings after the build (below) amend SR-154's rationale and
correct three docstrings and a test module's docstring, with a RESYNC entry.

- `21ad5ece7`: SN-026's acceptance and LLR-044's detail, and the
  regenerated views, in one commit.
- The commit after it: the close-out.

**Done-when 1: SN-026's acceptance.** The cell's first sentence ended "and
a separate consent surface, whose presence turns managed selection on." It
now ends "and a separate consent surface, which turns managed selection on
when it is present and holds at least one entry (absent, or holding none,
managed selection stays off)." The cell's second sentence and every other
cell of SN-026 (need, why, priority, tags, stakeholder, status) are
byte-identical. The wording stays in the need's voice: it names no code,
file or registry cell, and it does not restate SR-154's criteria (no
resolved row, no phase or tier). SN-026 stays `Accepted` and drifts; the
operator brief (`docs/ratify/CURRENT.md`) now lists it as drifted, before
and after.

**Done-when 2: LLR-044's sentence.** "The pair rows are the agent
registry's; the consent surface whose presence turns managed selection on
is the enable list." now reads "The pair rows are the agent registry's; the
consent surface that turns managed selection on when it holds at least one
entry is the enable list." The next sentence (an absent enable list holds
no entry, nor does an empty one or one holding only blank and comment
lines, so managed selection is off) now follows from it instead of
contradicting it. No other clause of the cell changed. The three row rules:

- Rule 1: the sentence names no code, file, flag or test; "the enable
  list" and "entry" are the row's own vocabulary.
- Rule 2: the condition is driven by tests TC-046 names: "holds at least
  one entry" by `test_an_empty_or_comment_only_enable_list_leaves_managed_selection_off`
  in `tests/test_agent_route.py` (empty, blank-only and comment-only lists
  off; one entry line on), and the absent case by
  `test_absent_registry_and_enable_list_are_empty` in the same module and
  `test_absent_enable_list_keeps_legacy_behavior` in
  `tests/test_agent_loop_review.py`.
- Hat-Refs: the commit hook's Hat-Refs reminder on LLR-044 was read and
  Hat-Refs left deliberately (the row carries none): the sentence now says
  what the row's next sentence already said, so no lens moved.

**Red first.** The text has no behaviour of its own, and the test driving
the condition already existed, so the red shows that this test drives
"holds at least one entry" and not "is present". In the routing setup
(`resolve_routing_setup` in `project-trajectory/scripts/agent_loop.py`),
`managed=bool(raw_enabled or annot_errors)` became
`managed=bool((docs / "agents-enabled").exists() or annot_errors)`, the
presence trigger. The test then failed at `tests\test_agent_route.py:98`,
`AssertionError: ''` / `assert not True`, where
`True = RoutingSetup(registry={}, managed=True, enabled=[], weight_map={}, reg_errors=[], enable_errors=[]).managed`:
an empty enable list turned managed selection on (`1 failed in 0.71s`).
The code was restored with
`git checkout -- project-trajectory/scripts/agent_loop.py`, and the test
gave `1 passed in 0.39s`.

**Done-when 3: rule 3 both ways.**

| Check | Finding |
|---|---|
| SR-154 against the amended SN-026 | Its acceptance criteria ("the declared consent surface's presence, holding at least one entry, is what turns managed selection on — absent, or holding no entry, managed selection is off and no row is resolved; present with an entry, exactly one row resolves per in-process phase and tier") are the need's condition in the requirement's terms. Its requirement cell ("only while the declared consent surface that turns managed selection on is present") makes presence necessary, not sufficient, so it agrees too. SR-154 no longer narrows its need. |
| SR-154's rationale (described by the builder; amended by the coordinator's ruling below) | The rationale still says "the `docs/agents-enabled` surface whose presence turns managed selection on", and it names two files (`docs/agents.toml`, `docs/agents-enabled`). It states no obligation and no criterion, and the twentieth sitting's MEANING on SR-154 read only its acceptance criteria, but a sitting reading the whole row will find the presence wording there. SR-154 is owed at its current text, so this row leaves it; the coordinator may scope it. |
| LLR-044 against SR-154 and the amended SN-026 | The reworded sentence and the next one (absent, empty and comment-only lists hold no entry, so managed selection is off) are SR-154's "absent, or holding no entry" and the need's "absent, or holding none". The row no longer contradicts itself. Its unreadable-list clause (refused as an error rather than read as absent) names a state neither parent names; it contradicts neither, since an unreadable list is neither absent nor known to hold none, and it leaves no run on the single-model path. The rest of the cell (column parsing, resolution, environment merge, entry keys, the preflight errors, the notes) is unchanged from what the twentieth sitting read; its stated reasons for not blessing LLR-044 were only the empty and comment-only rule, now the parents' own condition, and the self-contradiction, now gone. |
| TC-046 against SR-154, LLR-044 and the amended SN-026 | Its method ("an absent enable list, an empty one and one holding only blank and comment lines leave managed selection off, while one entry line turns it on") and expected cell ("managed selection is on only for an enable list holding an entry") match all three. The reworded LLR-044 sentence is driven by tests it names (the red above). It neither exceeds nor contradicts. |
| SN-026 against its other SRs (SR-040, SR-155, SR-175, SR-222, SR-223, SR-243, SR-244) | None states what turns managed selection on. SR-175 speaks of "the consent the enabling surface grants" and "what enabling consents to": enabling is what the surface still does once it holds an entry, so it agrees. SR-040's fallback to the single declared command is the unmanaged path, which the amended need now reaches in one more case (a surface holding none); it agrees. SR-155 (the planner pair), SR-222, SR-243 and SR-244 (usage records) and SR-223 (guardrails payloads) do not touch the consent surface. Each still serves the need. |

Two observations outside the spine, left unchanged (no code change was in
scope, and none is needed for the behaviour): the docstrings of
`load_enabled` in `project-trajectory/scripts/agent_route.py` ("its
presence is what turns managed routing on") and of `resolve_routing_setup`
in `project-trajectory/scripts/agent_loop.py` ("The enable-list's PRESENCE
turns managed routing ... on"; "Presence, not resolvability, is the
switch"), and the module docstring of `tests/test_agent_loop_review.py`,
still say presence. The code beside them keys on an entry line.

**The coordinator's rulings (2026-12-01), on the two observations above.**
Both are fixed here, since the next sitting reads SR-154 whole and the
docstrings say what the amended need now denies:

- SR-154's `rationale`: "the `docs/agents-enabled` surface whose presence
  turns managed selection on" now reads "the `docs/agents-enabled` surface
  that turns managed selection on when it is present and holds at least one
  entry", its own acceptance criteria's condition and the amended need's. Its
  two file names stay: scrubbing code and file names from requirement text is
  F-8's (WI-1028). SR-154 stays `Accepted`, drifting, and goes to the sitting
  with its criteria as the twentieth sitting left them.
- The docstrings say an entry, not presence, turns managed routing on: the
  routing module's enable-list description and `load_enabled` in
  `project-trajectory/scripts/agent_route.py`, `resolve_routing_setup` in
  `project-trajectory/scripts/agent_loop.py` ("An entry, not its
  resolvability, is the switch"), and the module docstring of
  `tests/test_agent_loop_review.py`. No line was added or removed, and no
  contract body is touched. Two shipped scripts changed, so the kit's RESYNC
  pack gains an entry anchored at `aa22cb7a0` ("The routing docstrings say an
  entry in the enable list, not its presence, turns managed routing on"):
  docstrings only, nothing to do beyond the overwrite, no output, help text
  or exit code changed. `scripts/check_resync.py`: "check_resync: OK, 2
  shipped path(s) changed; entry anchored at aa22cb7a0...".
- Tests on the rulings: `tests/test_agent_route.py`,
  `tests/test_agent_loop_review.py`, `tests/test_agent_loop_env.py`,
  `tests/test_dogfood_sync.py`, `tests/test_module_size_ratchet.py`,
  `tests/test_resync_pack.py`, `tests/test_check_resync.py`,
  `tests/test_import_layers.py`: `203 passed, 1 skipped in 319.93s
  (0:05:19)`; `trace.py --strict`, `check_trajectory.py --strict` and
  `check_docs.py` clean.

**Done-when 4: the checks and the tests.**

<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict; python project-trajectory/scripts/check_trajectory.py --root . --strict" rev="the build tree committed as 21ad5ece7 and the close-out tree (trace, both byte-identical to aa22cb7a0), the close-out tree (check_trajectory), 2026-12-01" -->
- `trace.py --root . --strict`: exit 0. Its summary line reads
  `Traceability: SN=31 SR=141 LLR=382 TC=459 orphans=0 integrity=0 ...
  ac-advisories=1 paraphrase-advisories=1`. Its whole output is
  byte-identical to the base's (the same command at `aa22cb7a0`), so the
  two cells add no advisory.
- `check_trajectory.py --root . --strict`, on the close-out tree: exit 0,
  "check_trajectory: clean (1097 work item(s), 973 done (89%), 37
  cancelled, graph acyclic)." None of its 207 WARN lines names WI-1100,
  SN-026 or LLR-044.

<!-- fig: cmd="python -m pytest -q -n 6 -p no:cacheprovider --basetemp D:/rt1100/pt/modules tests/test_dogfood_sync.py tests/test_check_need_form.py tests/test_trace_briefs.py tests/test_trace_hats.py tests/test_rule_sync.py tests/test_migrate_carrier.py tests/test_agent_route.py tests/test_agent_loop_env.py tests/test_agent_loop_review.py tests/test_accounts.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py" rev="the two cells over aa22cb7a0, the tree committed as 21ad5ece7, 2026-12-01" -->
- The modules that read this repository's need and design registries
  (`tests/test_dogfood_sync.py`; `tests/test_check_need_form.py`, whose
  live-registry case judges the need's form; `tests/test_trace_briefs.py`
  and `tests/test_trace_hats.py`, which load the live registries;
  `tests/test_rule_sync.py` and `tests/test_migrate_carrier.py`, which read
  the live need registry); the modules holding TC-046's tests
  (`tests/test_agent_route.py`, `tests/test_agent_loop_env.py`,
  `tests/test_agent_loop_review.py`, `tests/test_accounts.py`); and the
  three whole-tree modules (`tests/test_import_layers.py`,
  `tests/test_module_size_ratchet.py`, `tests/test_complexity_ratchet.py`):
  `466 passed, 1 skipped in 369.94s (0:06:09)`. The skip is an empty
  parameter set in `tests/test_dogfood_sync.py` (line 192), not this
  change's. No code module changed, so no importer is owed.
- The commit hook on `21ad5ece7` passed. Three of its WARN lines name the
  two rows: each row's amendment riding as drift, and LLR-044's Hat-Refs
  reminder, read above.
- `scripts/check_resync.py` at the build: "check_resync: OK, no shipped
  path changed (base aa22cb7a0...)"; after the coordinator's rulings, OK
  with the entry (above).
- No smoke run on the branch: only docstrings changed; the coordinator runs
  smoke on trunk after the merge.

**Review.** By the coordinator's reviewers on the branch at `5d84d9978`
(the close-out with the coordinator's rulings): OpenAI Sol at low effort over
the whole diff, and Gemini Neon at low effort over the prose and requirement
text with the four rows whole and the twentieth sitting's lines. Both `APPROVE
findings=0` in one round.

**Acts owed to automated adjudication.** All four for the next sitting,
together (the operator's choice: the sitting judges the need's amendment
with its chain).

| Row | Cells | Act |
|---|---|---|
| SN-026 (`Accepted`) | `acceptance` | re-acceptance (MEANING: managed selection turns on only while the consent surface is present and holds at least one entry) |
| LLR-044 (`Accepted`) | `detail` | re-acceptance: the reworded consent-surface sentence, with the rest of the cell still owed from the twentieth sitting |
| SR-154 (`Accepted`) | `acceptance_criteria`, `rationale` | `acceptance_criteria` still owed from the twentieth sitting, unchanged here; `rationale` amended by the coordinator's ruling (the consent condition) |
| TC-046 (`Accepted`) | `method`, `expected` | still owed from the twentieth sitting, unchanged here |

## Context

Filed on trunk on 2026-11-30 by the queue drill's coordinator, from the
twentieth sitting (WI-1099, the specref). The sitting blessed 53 of WI-1025
slice 4's 56 amendments and left SR-154, LLR-044 and TC-046 MEANING,
unblessed: each now says that an enable list present but holding no entry
leaves managed selection off (the code's behaviour, driven by a test),
while their need SN-026's acceptance says the consent surface's "presence
turns managed selection on". Its dispositions offer (a) amending SN-026 and
bringing it with the three rows to a sitting, cleaning up LLR-044's own
"whose presence turns managed selection on" sentence, or (b) restoring the
three rows to the presence trigger.

**The operator's ruling (2026-11-30, given in the coordinator's session):
option (a).** SN-026 is amended, and it goes to the next sitting together
with SR-154, LLR-044 and TC-046 (the operator's choice: the sitting judges
the need's amendment, not an operator act on trunk). The coordinator's
reasons, which the operator took: the code already treats an empty list as
no consent; the ruled configuration design says an empty or absent pool
means no managed loop (WI-1033's settled point); and the template ships the
pool empty, so "presence alone turns it on" would make every fresh adopter's
empty file a consent it never gave.

## Scope answers

- **S1.** One deliverable: two cells, text only.
- **S2.** No new authority: requirement text.
- **S3.** The condition is SR-154's as already amended ("present and
  holding at least one entry"); SN-026 states it in the need's own voice
  without restating SR-154.
- **S4.** `planmode = "none"`: two cells, the choice ruled above.
- **S5.** No state, boundary or code change.
- **S6.** Needs WI-1099 (closed): the sitting whose verdict this answers.

Critiqued 2026-11-30 (Sol and Neon low, both APPROVE with no finding;
`docs/reviews/2026-11-30-scope-critiques/WI-1100.md`).

## Done-when

- [x] SN-026's `acceptance` says the consent surface turns managed selection
      on when it is present and holds at least one entry (absent, or
      holding none, it stays off), in place of "whose presence turns
      managed selection on"; every other clause of the cell and every other
      cell of SN-026 unchanged. Text only: SN-026 stays `Accepted` and
      drifts.
- [x] LLR-044's sentence "the consent surface whose presence turns managed
      selection on is the enable list" is reworded so the row no longer
      contradicts its own next sentence (an absent, empty or comment-only
      enable list holds no entry, so managed selection is off); no other
      clause of LLR-044 changes. Text only.
- [x] SR-154, LLR-044 and TC-046 are checked against the amended SN-026
      (rule 3 both ways) and the result listed in the Deliverable; a row
      that still disagrees is described there, not changed in this row.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; no
      shipped file changes, so no RESYNC entry. The Deliverable lists the
      acts owed: SN-026 and LLR-044 (and SR-154 and TC-046, still owed from
      the twentieth sitting), for the next sitting together.
