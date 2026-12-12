# Queue drill hand-off (2026-11-21, variant F building)

For the coordinator session that works the queue next, and for the operator.
Read this file first; it is the resume point. The longer history is
`docs/plans/2026-11-11-test-tiers/HANDOFF.md` §12.6, and nothing there needs
reading before starting.

**Where the drill stands.** Waves A and B are merged, and WI-1036 and
WI-1037 beside F-1. Variant F is filed (WI-1021 to WI-1030), critiqued, and
its cut approved (§3.4). F-1 to F-7 (WI-1021 to WI-1027) are merged and
closed, with the rows beside them (through WI-1110); F-8 (WI-1028) is
closed, all five slices merged and sat. The interface checks (coverage, repeat, the
hand-over, the stale cell, the crossing `call` form, the role tags, the
discharge rule) fail `--strict` on trunk, and the no-code check refuses a
code token a commit adds to requirement or architecture text. **Since
WI-1111 a commit passes the iterate checks and a landing runs the unfiltered
suite once through the landing step** (§7). Thirty-one adjudication sittings
have run (the thirty-first, WI-1118, fifteenth session). No accepted spine
row drifts; seventeen are `Drafted` (SR-252's chain, owed WI-1119 and a
sitting); IF-312 and CMP-006 to CMP-009 drift off-spine, which no sitting
is shown.
Thirteenth session: F-5 closed (slice 5), WI-1100, WI-1102 and F-6
(WI-1026) built and merged, F-8 (WI-1028) slices 1 and 2 merged and slice 3
built; the twenty-first to twenty-fourth sittings run and closed; the
operator signed SN-026 and ruled F-6's roles (§3.6, tags only); plans now
come from the Antigravity CLI (§6). Fourteenth session: F-8 slices 3
to 5 reviewed, merged and sat (WI-1108 to WI-1110), F-8 closed;
WI-1104 planned. Fifteenth session: WI-1039 and WI-1104 built, reviewed
and merged, WI-1104's rows sat (WI-1115) and accepted; the test-tiers
review's B1 to B3 filed at the operator's direction (WI-1111 to WI-1113),
with WI-1114 from WI-1104's review; WI-1112 (the trajectory check about
26 s per commit, from 64 to 96 s), WI-1114 and WI-1111 (the iterate checks
and the landing run, shipped in the kit) built, reviewed, merged and sat
(WI-1116 to WI-1118). Sixteenth session (closed 2026-12-08): eight rows
landed (WI-1119, WI-1122, WI-1113, WI-1120, WI-1124, WI-1125, WI-1127 and
F-10); the thirty-second to thirty-sixth sittings; SR-252's chain accepted
whole; F-10's SR-253 chain returned in part to WI-1130. Planning moves to
an Opus planner (agy usage near its limit).
**Start at §0.**

## 0. Resume here (2026-12-11, the twentieth session's close)

**The twenty-second session (2026-12-11, in progress; rewrite this block
at its close).** Resumed at `a8c6e378c`, run from the repository root.
- **The forty-seventh sitting, WI-1158:** filed `9b95c87b0` after a clean
  dry run on a clone at `a8c6e378c`, bound, and run on an independent
  Opus session. The first launch died on a network error before any
  verdict. The second ran on the same bundle (about 8 minutes, two reads
  of the bundle, no other tool call). Verdict `105b31891`, recorded
  `a0a0d8e6c`.
  - **SR-159 and LLR-187:** MEANING+BLESS, re-accepted `7b94d78b0`.
  - **TC-182:** MEANING, not blessed. Its Method never states what the
    requirement join's finding names, and it drives the no-entity guard
    only over a frame declaring both crossings and relationships.

  Closed `080641cb8`, with **WI-1159** filed. It is TC-182's text plus two
  fixture frames, with no code: both requirement-join tests already
  assert the line naming the requirement and the crossing, and the code's
  guard fires on either arm (`if bifs or rels`).
- **WI-1149 amended** for the operator's ruling (`d6f568763`,
  `36334e769`): two gaps (the hidden unmoved cells, the missing chain),
  two deliverables and a whole-rows Done-when item, with the Context
  corrected. It names both render paths: `_judged_cells` for a
  requirement, design row or case, and `_unchained_amended_rows` for a
  need, assumption or surrogate.
- **Critiqued:** WI-1159 (`f74cee659`; Sol and Hydrogen high both
  APPROVE) and WI-1149 round 2 (`cf468ca8e`; Sol APPROVE, Hydrogen high
  two MINORs on S3 and S4, both adopted). Bundles and verdicts are in
  `D:/rt1158/crit1149b/` and `D:/rt1158/crit1159/` (code excerpts from
  `D:/rt1158/mkcode2.py`).
- **WI-1159 landed.** Built in two commits, reviewed round 1 (Sol and
  Hydrogen high APPROVE, no findings; record `c7b0564ad`), merged
  `e6a110b36` (`9652 passed, 31 skipped` in 42 minutes, no new escape),
  regen `8ffea746b`; worktree removed, branch kept.
- **The forty-eighth sitting, WI-1160:** filed `be12cc311` (dry run clean
  on a clone at `8ffea746b`), a 36K bundle (TC-182 whole, then SR-162 and
  LLR-187 whole; scratch `D:/rt1159/sit/mkctx48.py`), one read of the
  bundle, about 1.5 minutes. TC-182 MEANING+BLESS, verdict `329953801`,
  recorded `5d8089f21`, re-accepted `79692b535`, closed `27542f654`.
  SR-162's chain and SR-159 are accepted whole again.
- **WI-1149 planned** by an Opus planner, about 34 minutes; plan revision 1
  committed on its branch `f87d40a08` and approved with D1 to D19 as
  recommended (plan §13). D3: trace cells such as a case's `Evidence` stay
  unshown, reading the operator's "shown whole" as the row's whole judged
  text; D3's alternative would reverse an accepted clause of LLR-167. New
  rows LLR-641 and TC-761. Built in `D:/ai-template-wt-wi1149` (brief
  `D:/rt1149/brief-1149.md`): four commits, close-out `54db94f3d`.
- **WI-1149 reviewed.** Round 1 over `cf468ca8e..54db94f3d` (Sol, Hydrogen
  high): three MINORs, all adopted (the hand-over key an amendment-only
  `compose` could carry; TC-761's Expected on the second compact run; the
  template's CONTEXT paragraph missing a need no requirement names). The
  session applied the fixes and passed iterate (`1150 passed`), the strict
  lints and complexity, then hit its usage limit before committing; the
  operator committed them as `7a00a1c77` on `maint/wi-1149`. A cloud session
  (2026-12-12) re-ran the checks at `7a00a1c77` (iterate `1150 passed`; the
  39 modules' ten failures are the container's, the same at `54db94f3d`),
  ran round 2 narrow over `54db94f3d..7a00a1c77` on an independent Opus
  session (APPROVE; one NIT on TC-761's "at 60,001" clause, left for the
  sitting) and recorded both rounds on branch `claude/wi-1149-wrapup-plc3nx`
  (`maint/wi-1149` plus the review record and this hand-off; build record
  section 10). **A cross-family pass over `54db94f3d..7a00a1c77` is still
  owed** (Sol and Hydrogen are not reachable from the cloud).
- **Drifting now:** SN-037 alone (the operator's signature).
- **Found, not yet rows** (from WI-1149's plan, D11 and D13): an amended
  case or design row that no requirement chain holds is never briefed for
  judgement (none on trunk today; asked the operator whether to file it);
  and IF-075's contract text does not name the whole-chain read the
  composer already makes under it (optional row).

Next: run the owed cross-family pass over WI-1149's fixes (Sol code,
Hydrogen high prose, `54db94f3d..7a00a1c77`), land WI-1149 from the cloud
branch (it carries `maint/wi-1149` whole, so merge that branch onto trunk; a
`HANDOFF.md` conflict takes this branch's side), then its own combined sitting (amendments LLR-167 and
TC-161, first acceptances LLR-641 and TC-761), with no stopgap appendix.
At its landing, retire §9's appended-chain gotcha and the stopgap notes
above.

**The twentieth session (2026-12-10 to 2026-12-11).** Resumed at the
nineteenth's close (`f0d851df8`), run from the repository root. It ended
during WI-1151's third landing run, which died with it (§9: exit
1073807364, the run terminated, no test verdict). **The twenty-first
session (2026-12-11)** resumed from its export: it re-ran the landing on
the same staged tree, committed the merge and closed to this hand-off at
the operator's word ("finish the landing and then close down to the
handoff"). Routes unchanged from the seventeenth's resume (operator,
2026-12-08, §0a): prose reviews and a scope critique's second critic on
`agy --model gemini-4-hydrogen-high` (`--mode plan`); sittings on an
independent Opus sub-agent handed only the bundle; planning on an Opus
planner sub-agent; code reviews on Sol.
- **Ruled:** SN-037's choice (a) (operator, 2026-12-10, given in the
  coordinator's session: "agreed with the recommendation to just retire
  the signal typing"). The signal-typing clause leaves SN-037 as well as
  SR-162, no carrier is restored, and the rest of SN-037 stands, its
  endpoint clause included. `f8980c281`.
- **WI-1149 filed** (`ce0cf371c`, at the operator's word: they took the
  chain gap to be filed already) and **critiqued** (`e390533e7`). Sol
  raised two MAJORs and Hydrogen high five findings, on S3 and S5, all
  adopted. The spec now settles the chain's membership tier by tier, a
  chain shown once across the combined brief, and per-chain compaction
  past a measured threshold. Measured whole requirement chains: median 10K
  characters, 95th percentile 60K, largest SR-157 at 179K. P4, `single`.
- **WI-1105 landed.** Planned by an Opus planner (`5f6de1146`; the
  coordinator's answers D1 to D10, D3 (b): SR-159's carve-out corrected).
  Built in four commits, reviewed round 1 (Sol and Hydrogen high APPROVE,
  no findings), and merged `269cc6a51` (`9648 passed, 31 skipped`), regen
  `286817208`.
- **The forty-sixth sitting, WI-1150,** ran on an independent Opus
  session. Its bundle was 125K: the brief plus 69K of appended context
  (SR-159's chain, its needs, SN-037's seven other system requirements;
  scratch `sit/mkctx1150.py`). Results:
  - **SR-162:** blessed and re-accepted `04f9b116f`.
  - **SN-037:** MEANING+BLESS, **held for the operator's signature**.
  - **SR-159, LLR-187 and TC-182:** not blessed. LLR-187 keys vacuity
    three ways against SR-162's one condition, and the code has a real
    false pass behind it. SR-159's carve-out disowns LLR-041's rules.

  Closed `4709efb28`, with WI-1151 filed.
- **WI-1151 landed** `f6e4d4682` (`9650 passed, 31 skipped`), regen `57384f3a5`. The
  code comes to SR-162's one vacuity condition: once the frame declares
  any row (an entity, a crossing or a relationship), every tie-back and
  requirement boundary reference is judged. That was the coordinator's
  call over amending SR-162; SR-159's carve-out keeps LLR-041's rules;
  `planmode = "none"`. Critiqued `0d404e86a` (both APPROVE) and built in
  three commits. Before the review the coordinator corrected LLR-187's
  new sentence (`c8f53d868`): the frame class also gathers SR-189's and
  SR-190's findings, so "no frame section" over-claimed. Review round 1
  found three prose MINORs: the RESYNC entry's same over-claim (Sol and
  Hydrogen high) and a reversed clause in the log fragment (Hydrogen
  high). They were fixed in `03e9d4e80` and `beab40cf1`; round 2 both
  APPROVE; the review is recorded in `8d7cd31aa`. It took four landing
  runs:
  - The first refused on a red already on trunk:
    `docs/specs/modularity-port.md` (another session's `b30aa4420`,
    below) was an orphan, since `docs/orphans-allow` covered only
    `docs/specs/WI-*.md`.
  - The coordinator's first trunk fix (`fde97eb22`, a link from
    `docs/specs/README.md`) broke dogfood sync, because that README must
    match `project-trajectory/specs/README.template.md`, and the second
    landing refused on it. The real fix, `d1b630f11`, restored the README
    and widened the allow-list to `docs/specs/*.md`.
  - The third died with the twentieth session.
  - The fourth passed, in 65 minutes against §7's measured 26 to 35.

  The escape log (`landing_checks.py --escapes`) records both refusals;
  both causes are fixed.
- **Another session's rows on trunk:** WI-1152 to WI-1157 (`b30aa4420`,
  2026-12-11) port a downstream repo's modularity tooling, with spec of
  record `docs/specs/modularity-port.md`. That session critiqued them (Sol
  low and Hydrogen high, all six APPROVE after one round of dispositions)
  and held its dispositions patch back while this drill held trunk. At the
  operator's word the coordinator applied it after the close, unchanged,
  as `3afe3d409`, with the other session's message. It adds the `pwsh`
  row to `docs/dependencies.md` and the record
  `docs/reviews/2026-12-11-scope-critiques/modularity-port.md`. Before
  committing, `check_trajectory --strict` and `trace.py --strict` were
  clean, and the ledger, dogfood-sync and docs test modules passed (110
  passed, 1 skipped). The six rows are critiqued and claimable. The drill
  does not claim them unless the operator says so.

**State at the close.** Trunk `refactor_again` is clean at this hand-off's
commit; **no drill worktree is open** (WI-1151's is removed); no builder,
planner or sitting is running (check `ListAgents` and each `D:`
worktree's `git status` all the same, §9). The remote is at `ac1eed74a`;
trunk is 173 commits ahead. **Four accepted rows drift and are
owed:** SN-037 (the operator's signature) and SR-159, LLR-187 and TC-182
(the forty-seventh sitting). None is `Drafted`; `trace.py --strict` is
clean.

**Next, in order:**
1. **The forty-seventh sitting, WI-1158** (prepared, not filed): SR-159,
   LLR-187 and TC-182. Appended as accepted context: SR-159's chain, the
   needs it cites, SR-162 whole, and SR-157 and LLR-003 (the rows
   SR-159's carve-out names). The spec
   (`WI-1158-adjudicate-47th-sitting.md`), the preface source
   (`preface-1158-src.md`) and the appendix script (`mkctx1158.py`) are
   in `D:/rt1158/sit/`, beside the sitting tools (`prepare_sit.py`,
   `record_sit.py`, `flip.py`, `mkchain.py`) and the forty-sixth's files
   to copy the pattern from. First check that WI-1158 is still free: the
   watermark read `WI = 1157` at the close, and the other session mints
   ids too. Then dry-run the three re-accepts on a throwaway clone with
   `trace.py --strict`, file, render the appendix at the filing commit,
   bind, and run it on an independent Opus sub-agent. Record, act and
   close as the forty-sixth was. **The appendix opens with the three rows
   under judgement, each whole** (operator, 2026-12-11, given in the
   coordinator's session: "That's fine yes", to the coordinator's offer).
   It is a stopgap until WI-1149 lands with the unmoved cells folded in,
   so the adjudicator can read the cells the amendment section hides.
   `mkctx1158.py` renders that section first, under its own heading (no
   verdict line of its own), and the preface says so. A test render at
   `b8028a4c5` came to 75,724 characters for the whole appendix.
2. **SN-037's signature (the operator's).** On it:
   `intake.py snapshot --reaccepts SN-037` citing the forty-sixth sitting's
   verdict (`docs/reviews/wi-1150-adjudicate-46th-sitting/001-ADJUDICATE-0268e06.md`),
   as SN-026's was (`55fd66247`), gated on `trace.py --strict`.
3. **WI-1149** (critiqued, P4, `single`), with the hidden unmoved cells
   folded in (operator, 2026-12-11, below). Amend the spec first: every
   amended row is shown whole (needs included), not only a row with a
   moved link; and correct its Context, which says the amendment section
   already shows each amended row's unmoved accepted cells, when it does
   so only for a row with a moved link. Then critique it again (Sol and
   Hydrogen high), then the Opus planner and builder.
4. **The ready frontier** (`docs/status.md`): WI-1031 (P4, the process
   settings schema), WI-998 (P5, TC-211 re-inspected), WI-1018 (P3, stale
   row text filed as work), WI-827 (the operator's signature), WI-1012 and
   WI-1016 (P2, the light-spine variants). Read each spec against today's
   code, critique it (Sol and Hydrogen high), then build.

**For the operator:**
- **SN-037's signature** (item 2). The forty-sixth sitting blessed its
  amended text and recommends it to you.
- **A push** (remote `ac1eed74a`; trunk 173 commits ahead).
- **WI-1151's route** (landed; you may still overrule it): the code came
  to SR-162's single vacuity condition, rather than SR-162 being amended
  to state the code's exemption.
- **The appended-chain practice:** the coordinator reads WI-1149's filing
  as keeping it until WI-1149 lands. Say if you mean otherwise.

**Ruled at the close: the hidden unmoved cells fold into WI-1149**
(operator, 2026-12-11, given in the coordinator's session: "I'm okay
folding it in"; item 3). The gap, found in the twentieth session: the
amendment section shows an amended row's unmoved accepted cells only when
the row has a moved link (WI-1070, `amendment_brief._judged_cells`), yet a
blessing re-anchors the whole row. The forty-sixth sitting could not check
SN-037's `need` and `why`, or TC-182's `expected` and `evidence`, and left
both to the operator and to WI-1151. The coordinator checked all four on
2026-12-11: none names signal typing. The operator asked whether it was
already filed. The coordinator's search found no row: WI-1070's Done-when
wrote out "every accepted cell, not only the moved ones" for a row with a
moved link only; OI-100's gaps are about routing and CLARITY; and
WI-1149's Context wrongly states the general case as already shipped.

**Found, not yet rows** (beside §0a's lists):
- **TC-171 tags a TC-071-shaped test.** `test_build_surface_reads_only_the_two_registries`
  in `tests/test_plan_briefs.py` (a module tagged TC-071) carries its own
  `Implements: TC-171` tag (WI-1147's builder); harmless, noted.

Scratch. The sitting tools, the forty-seventh sitting's prep, the
forty-sixth's files and the review tools (`build_review.py`,
`mkbundle.py`, `row.py`, `rows_live.py`, `join_resync_any.py`) are copied
to `D:/rt1158/`, which outlasts a cleared scratchpad. The twentieth
session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/s/014787260482/scratchpad`,
which may be cleared) also holds `crit1149/` and `crit1151/` (critique
bundles), `rev1105/`, `rev1151/` and `rev1151r2/` (review bundles and
verdicts), `checks-1105.md`, `checks-1151.md` and the first three
landing logs. The fourth landing's log is in the twenty-first session's
scratchpad (`C:/Users/Peter/AppData/Local/Temp/claude/s/005355549007/scratchpad`).
Builder scratch and the dry clones are under `D:/rt1105`, `D:/rt1150` and
`D:/rt1151` (the operator may delete them).

## 0a. The nineteenth session's close (2026-12-10), kept for the record

**The nineteenth session (2026-12-10).** Resumed at the eighteenth's close
(`8e78eef03`); closed at the operator's word ("please close out to the
handoff when a good opportunity arises"). Routes unchanged from the
seventeenth's resume (operator, 2026-12-08, §0a): prose reviews and a
scope critique's second critic on `agy --model gemini-4-hydrogen-high`
(`--mode plan`); sittings on a fresh Claude Opus sub-agent handed only the
bundle (its verdict taken from the sub-agent's transcript, §0a); planning
on an Opus planner sub-agent; code reviews on Sol. Every agy run this
session answered.
- **Landed** (each through the landing step, §7, `9646 passed, 31
  skipped` each time): WI-1143 `96271043c` (TC-758's ordering fixture and
  unplaced list; TC-071's template and planner-brief conditions); WI-1145
  `bb829e76b` (TC-071's content condition as one closed set); WI-1147
  `76c2d641a` (TC-071's example rows and an applying hat). Each critiqued
  and reviewed by Sol and Hydrogen high; every review round 1 APPROVE.
- **Sittings,** each on an independent Opus sub-agent, dry-run first: the
  forty-third (WI-1144: **TC-758 accepted** `0b1313494`, **SR-254's chain
  whole**; TC-071 not blessed), the forty-fourth (WI-1146: TC-071 not
  blessed, two Method gaps) and the forty-fifth (WI-1148: **TC-071
  MEANING+BLESS, re-accepted** `a5415c1e0`, act seq 252). TC-071's
  amendment, owed since WI-1139, took five sittings in all.
- **New coordinator practice (overrule here):** the combined brief's
  amendment section shows an amended row's moved cells and none of its
  chain, though it tells the adjudicator to read the chain upward. From the
  forty-fourth sitting the coordinator appends the amended row's SR chain
  after the brief as accepted context, rendered by the kit's own chain
  renderer (scratch `sit/mkchain.py`, calling `trace.spine_chain` and
  `adjudicate_brief._render_acceptance_rows` with an empty scope), and the
  preface says so. `sit/prepare_sit.py` appends `appendix-NNNN.md` when one
  exists. The forty-third sitting, without the chain, returned TC-071 partly
  for that reason; the forty-fourth and forty-fifth, with it, did not.

**State at the close.** Trunk `refactor_again` is clean at this hand-off's
commit; **no drill worktree is open**; no builder, planner or sitting is
running (check `ListAgents` and each `D:` worktree's `git status` all the
same, §9). The remote is at `ac1eed74a`; trunk is about 140 commits ahead.
**No spine row is `Drafted` and none drifts** (the re-acceptance model
reads empty; `trace.py --strict` clean).

**Next, in order:**
1. **WI-1105** waits for the operator's SN-037 choice (§0a's earlier
   sessions: (a) retire the signal-typing clause from SN-037 too, the
   sitting judging it with SR-162 and the operator signing, or (b) keep it
   and have WI-1105 restore a carrier).
2. **The amendment brief's missing chain** (found this session, below):
   file it as a kit row if the operator agrees (the coordinator's
   recommendation: the amendment section shows each amended row's chain,
   as the first-acceptance section does, shipped in the kit; until then
   the appended chain stands in).
3. **The ready frontier** (`docs/status.md`): WI-1031 (P4, the process
   settings schema), WI-998 (P5, TC-211 re-inspected), WI-1018 (P3, stale
   row text filed as work), WI-827 (the operator's signature), WI-1012 and
   WI-1016 (P2, the light-spine variants). Read each spec against today's
   code, critique it (Sol and Hydrogen high), then build.

**For the operator:** a push (remote `ac1eed74a`); SN-037's choice
(WI-1105); whether to file the amendment brief's chain gap as a kit row;
and whether the appended-chain practice stands.

**Found, not yet rows** (beside the eighteenth session's lists below):
- **The amendment brief shows no chain.** The combined brief's amendment
  section renders an amended row's moved cells only, while its "read the
  chain" instructions ask for the parents; TC-071 was judged three times
  without them (the forty-third sitting's third reason).
- **TC-171 tags a TC-071-shaped test.** `test_build_surface_reads_only_the_two_registries`
  in `tests/test_plan_briefs.py` (a module tagged TC-071) carries its own
  `Implements: TC-171` tag (WI-1147's builder); harmless, noted.

Scratch, the nineteenth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/s/948749261957/scratchpad`,
which may be cleared): the earlier sessions' tools copied in
(`build_review.py`, `mkbundle.py`, `row.py`, `join_resync_any.py`);
`crit1143/`, `crit1145/`, `crit1147/` (bundles, each with its `mkcode.py`
excerpt list and `brief-NNNN.md` builder brief); `rev1143/`, `rev1145/`,
`rev1147/`; `checks-1143.md` to `checks-1147.md`; under `sit/` the
forty-third to forty-fifth sittings' specs, prefaces, appendices,
bundles, verdicts, Deliverables and close scripts, with `prepare_sit.py`
(appendix-aware), `record_sit.py`, `flip.py`, `mkchain.py` and
`dryrun1144.py`. Builder scratch and the dry clones under `D:/rt1143`,
`D:/rt1145`, `D:/rt1147` (the operator may delete them).

**The eighteenth session's close** (kept for the record):

**The seventeenth and eighteenth sessions (2026-12-08 to 2026-12-09).** The
operator pushed through `ac1eed74a`. **Routes ruled at the seventeenth's
resume (operator, 2026-12-08):** "agy is signed in, but prose should run on
hydrogen high, and adjudication should run on an independent opus session."
So prose reviews and a scope critique's second critic run on `agy --model
gemini-4-hydrogen-high` (§6's bundle recipe, `--mode plan`); sittings run on
a fresh Claude Opus sub-agent that wrote none of the rows, handed only the
bundle; planning is an Opus planner sub-agent; code reviews stay Sol. The
adjudicator's verdict arrives HTML-escaped in the task notification
(`-&gt;`): take it from the sub-agent's transcript
(`~/.claude/projects/c--Projects/<session>/subagents/agent-<id>.jsonl`, the
last assistant text), and count its tool calls there (it should touch the
bundle alone: the fortieth's also searched it once, the forty-first's and
forty-second's only read it). The seventeenth session
ended mid-close-out of WI-1140 with WI-1139's builder holding staged,
uncommitted work; the eighteenth resumed from an export of it, finished the
close-out (`c7fe56a5e`) and handed the staged work to a fresh builder.
- **Landed** (each through the landing step, §7): WI-1130 `90fa18661`; F-9
  (WI-1029: the component-context block, SR-254) `344d4a316`; WI-1132
  `7dade3c7d`; WI-1134 `96fb515d5`; WI-1137 `067c967c3`; WI-1136
  `48dca4dea`; WI-1141 `c0ff644ae` (`9643 passed, 31 skipped`); WI-1139
  `ab31c1958` (`9644 passed, 31 skipped`).
- **Sittings,** each on an independent Opus sub-agent, dry-run first: the
  thirty-seventh to forty-second (WI-1131, WI-1133, WI-1135, WI-1138,
  WI-1140, WI-1142). **SR-253's chain is accepted whole** (`83b81f1d1`).
  SR-254's is accepted but for TC-758 (returned by the forty-second), and
  TC-071's amendment is owed (MEANING, not blessed, at the fortieth and the
  forty-second).

**State at the close.** Trunk `refactor_again` is clean at this hand-off's
commit; **no drill worktree is open**; no builder, planner or sitting is
running (check `ListAgents` and each `D:` worktree's `git status` all the
same: a builder can outlive its session, or die with staged work, §9). The
remote is at `ac1eed74a`; trunk is about 103 commits ahead. One spine row
is `Drafted` (TC-758) and one accepted row drifts (TC-071).

**Next, in order:**
1. **WI-1143** (`planmode = "none"`, priority 6, filed `70c601560`, not
   critiqued): TC-758's ordering fixture forced apart key by key and an
   unplaced list past ten (SR-254); TC-071's hat-vocabulary condition given
   its closed successor in LLR-071's own text (three briefs, each strictly
   filling its own template) and its planner-brief condition closed (SR-155).
   Two deliverables kept in one row by decision (its S1). Critique (Sol and
   Hydrogen high), a Claude builder in a D: worktree, review, land, then
   **one sitting** (TC-758 a first acceptance, TC-071 an amendment),
   dry-run first; it closes SR-254's chain and leaves no spine row `Drafted`
   or drifting.
2. **WI-1105** waits for the operator's SN-037 choice.
3. Then the ready frontier by priority (`docs/status.md`).

**For the operator:** a push (remote `ac1eed74a`); SN-037's choice
(WI-1105).

**Found, not yet rows** (beside the sixteenth session's list below):
- The planner-brief template loader's refusal of an unknown hat is stated by
  no row and, since WI-1139, has no test of its own (it guards a caller's
  programming error).
- A work item citing only requirement ids that name no live row, whose
  specification cites a live interface, opens with the cites-nothing line:
  LLR-638 states that case, and LLR-637 reads the specification only when no
  requirement is cited. A dangling requirement id is only a warning on the
  work-item registry.
- The commit hook's duplicates census warns (`4 / 4 / 41` against a
  baseline of `2 / 2 / 32`) from `4f4c45e5c` on; not re-stamped (WI-1141's
  builder).

Scratch, the eighteenth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/s/448697016596/scratchpad`, which
may be cleared): `crit1141/`; `rev1139/` and `rev1141/` with their narrow
rounds; `checks-1139.md` and `checks-1141.md` (the row-specific review
checks); `join_resync_any.py` (the keep-both RESYNC join, finding the
closing line by paragraph, §9); under `sit/` the forty-second sitting's
spec, preface, brief, verdict, Deliverable and close script, with
`prepare_sit.py`, `record_sit.py`, `flip.py` and `dryrun1142.py`. The
seventeenth's tools (`build_review.py`, `mkbundle.py`, the thirty-seventh
to forty-first sittings) are in
`C:/Users/Peter/AppData/Local/Temp/claude/s/420471875229/scratchpad`.
Builder scratch under `D:/rt1130` to `D:/rt1142` (the operator may delete
them).

**The sixteenth session's close** (kept for the record):

**State at the close.** Trunk `refactor_again` is clean at this hand-off's
commit; **no drill worktree is open**; no builder, planner or sitting is
running (check `ListAgents` first all the same). The remote is still at
`c1c09f8e3` (the operator pushed the fifteenth session's close); trunk is
about 150 commits ahead.

**Model routes changed at the close (operator, 2026-12-08):** "antigravity
usage is about at its limit, so planning will likely need to switch back to
opus, and prose I will likely switch to another google account." So:
- **Planning** (`planmode = "single"`): a Claude (Opus) planner sub-agent,
  the route before 2026-12-01, under the same hard limits as the agy
  planner brief (§6: write only `docs/plans/WI-NNNN/plan.md` and the
  scratch folder, no git state change, LF endings), then the coordinator's
  answers and a Claude builder as now.
- **Prose reviews (Neon low) and sittings (Neon high)** may move to
  another Google account: **ask the operator at resume which agy account or
  route is live before launching agy.** If agy refuses for usage mid-task,
  a prose reviewer is skipped (Sol reviews alone, noted in the record) and a
  sitting stays owed.

**Done this session** (each landing through the landing step, §7):
- **Landed:** WI-1119 (`4963b2056`), WI-1122 (`1cfd32615`), WI-1113
  (test-tiers B3: opt-in smoke marks, the smoke budget retired,
  `306fb1c7f`), WI-1120 (the landing step refuses a working tree whose
  bytes differ from the staged tree, `0bc7a0934`), WI-1124 (IF-329 to
  IF-332's contract homes, `1b2260274`), WI-1125 (the verdict check counts
  the rows its act reads, `11840dbfc`), WI-1127 (the landing refusal's
  ten-name bound, `99b392c88`), **F-10 (WI-1030)** (checks A and C, the
  three-part `run.cmd audit` with independent critique sessions filing
  through intake, SR-253 minted, `fa0a55421`).
- **Sittings:** the thirty-second to thirty-sixth (WI-1121, WI-1123,
  WI-1126, WI-1128, WI-1129). **SR-252's chain is accepted whole** (WI-1111's
  rows, after the thirty-first to thirty-fifth sittings). The thirty-sixth
  judged F-10's rows: TC-431 re-accepted; LLR-627, LLR-629, LLR-630,
  LLR-632, TC-747, TC-748, TC-750 and TC-752 accepted, waiting on SR-253;
  nine returned to **WI-1130**.
- WI-1032's and WI-1030's stale smoke-budget lines corrected; §9 gains
  nine lessons (below the earlier ones).

**Next, in order:**
1. **WI-1130** (`planmode = "none"`, priority 8, filed `215e7d1b7`, not
   critiqued): SR-253 and its returned rows (one protected set, the
   architecture registries included, for SR-253, LLR-633, LLR-634 and the
   shipped skill; LLR-628's leave-out condition; LLR-631's excerpt bound;
   SECURITY and INTEGRITY-RECOVERABILITY hats; TC-749, TC-751, TC-753 and
   TC-754's missing cases; the spine guard widened if it misses the
   architecture registries). Critique (Sol; Neon low if agy is live), a
   Claude builder in a D: worktree, review, land, then **one sitting**,
   dry-run first (§9): SR-253 and the returned rows as first acceptances;
   its act then takes the eight flips WI-1129's verdict accepted, where
   their text is unchanged.
2. **F-9 (WI-1029)** (`planmode = "single"`, critiqued 2026-11-21, its
   needs met): an Opus planner (above), then a Claude builder. Read its spec
   against today's code first.
3. **WI-1105** waits for the operator's SN-037 choice.

**For the operator:** a push (remote `c1c09f8e3`); SN-037's choice
(WI-1105); which agy account is live for prose reviews and sittings.

**Found, not yet rows:**
- LLR-611 does not say whether an explicit wide request or a records-only
  change wins on a stack with a change selector (the code lets the wide
  request win), and on a stack with no selector a wide request over a
  records-only change prints a widening line while running the lints alone.
- The merge slot skips its pre-merge record check when no worktree holds
  the branch (WI-1119's builder).
- "A change the selection cannot map" survives in CLAUDE.md, the glossary,
  the RESYNC pack and the session-protocol skill.
- TC-205's method still names slow modules.
- A verdict naming a row the sitting did not adjudicate, or omitting an
  adjudicated row, is not refused (WI-1125's out-of-scope states); the
  adjudication briefs do not yet tell the adjudicator its row count is
  checked.
- The landing record's escape-log location is written empty when git cannot
  name the shared directory (the reader then refuses the record: it fails
  closed) (WI-1124's builder).
- A first-acceptance act still derives a flip from a verdict whose row's
  text changed since (§9); the coordinator excludes such rows by hand.

Scratch, this session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/s/282765924271/scratchpad`,
which may be cleared): a copy of the fifteenth's tools; `crit1119/` to
`crit1127/` (`crit1119/extra_rows.py` appends rows a spec implies to a
critique bundle); `rev1113/` (with `mksumm.py`, summaries for deleted files
and long removed runs), the other review folders and their narrow rounds;
under `sit/` the thirty-second to thirty-sixth sittings' specs, prefaces
(`preface-1123b-src.md` single-kind and `preface-1126-src.md` combined, both
naming the bracketed row form), briefs, verdicts, deliverables and close
scripts (each asserting its own Deliverable), `prepare_sit2.py` (a second
attempt at a fresh verdict path). Builder and planner scratch under
`D:/rt1113`, `D:/rt1119`, `D:/rt1120`, `D:/rt1122`, `D:/rt1124`,
`D:/rt1125`, `D:/rt1127`, `D:/rt1030` (the operator may delete them).

**The fifteenth session's close** (kept for the record):

**State at the close.** Trunk `refactor_again` is clean at this hand-off's
commit; **no drill worktree is open**; the remote is still at `4c8de47d2`
(trunk is 460-odd commits ahead; pushing is the operator's). No builder,
planner or sitting is running. This repository now runs on what WI-1111
shipped: `docs/process.toml` `[required-checks] commit = "iterate"` and
`landing = "landing"`; builders run `run_menu.py iterate` (or the shipped
`iterate_checks.py`) before a commit (§5), and every merge to trunk runs
`landing_checks.py` on the staged tree, then `--verify`, and carries the
`Landing-Checks:` line it prints (§7). The trajectory check keeps its
per-commit answers at `.git/kit-held-status-cache.json` (untracked,
deletable: the next run rebuilds it in about 90 s).

**Next, in order:**

1. **WI-1119 (`priority = 9`, `planmode = "none"`): answer the thirty-first
   sitting's returns** (filed `d8c2d1617`; its specref is the verdict,
   `docs/reviews/wi-1118-adjudicate-31st-sitting/001-ADJUDICATE-c8e48e2.md`).
   SR-252's refusal bounded to the landing routes and its canary refusal
   qualified; LLR-611's two thresholds stated; LLR-613's scaffolding split
   onto its own row (LLR 619 to 620, TC 735 to 737); LLR-616's trigger and
   one mechanism phrase; TC-727 to TC-734's redundant interface links
   removed and the missing cases added. It also names, as a decision, the
   landing step's working-tree gap (below). Not critiqued yet: critique it
   (Sol and Neon low, §4), then a Claude builder in a D: worktree, review,
   land through the landing step, and **one sitting** accepting SR-252, its
   returned rows and the scaffold row, after which the act takes the five
   waiting flips (LLR-612, LLR-614, LLR-615, LLR-617, LLR-618: accepted by
   WI-1118, held parent-first).
2. **WI-1113 (test-tiers B3, `priority = 8`, needs WI-1111, now met):** this
   repository's tiers onto the template's opt-in smoke marks;
   `SLOW_MODULES`, `[smoke-budget]` and the budget step retired. Critiqued
   (`5cdf4c153`); plan it (agy Neon high, §6). It can run beside WI-1119
   (different files) but lands after it.
3. **WI-1105** waits for the operator's SN-037 choice (§0 below, the
   thirteenth session's step 2); then F-10 (WI-1030) and F-9 (WI-1029).

**For the operator at the close:**
- A push (remote `4c8de47d2`).
- The landing step's `{stage}` placeholder expands to `--stage <rung>` (the
  kit's gate harness flag); a project whose own landing suite takes a
  pinned stage another way must accept `--stage`, and a suite with no
  `{stage}` refuses a pinned landing (fail closed). Raised 2026-12-06, no
  ruling asked for; overrule here if wanted.

**Found this session, not yet rows** (with WI-1119 or a later row):
- **The landing step's working-tree gap.** It binds its record to the
  staged tree but runs the suite on the working tree; LLR-615 refuses
  unstaged tracked changes, but a working copy differing from its staged
  blob only by line endings passes that check. WI-1111's first landing was
  refused that way (`docs/work/queued/WI-1113-repo-tiers-opt-in.md`, CRLF
  from a coordinator edit); the escape log's first entry records it and is
  not a selector miss.
- The readability step's report: eight new boolean-literal call sites in
  `kitlib/landing.py`.
- The iterate selection maps `kitlib/git.py` `changed_paths` to no test, and
  missed `test_frame_context` in WI-1111's three measured runs (the landing
  run is what catches such a miss).
- From WI-1104's record: SR-049's pending-amendment count the stage record
  no longer carries; the evidence-gap routing code with no live design row;
  one test asserting nothing.

**Earlier in the fifteenth session** (kept for the record; the list below
was the resume list during the session):

**Next, in order** (the fifteenth session's close; the operator's order of
2026-12-06: B2, then B1, then B3, ahead of the rest of the queue):

1. **WI-1112 DONE (2026-12-06).** Ruled by the operator (the cache, option
   (i): "WI-1112: Can try your recommendation", `1148d0316`); planned by agy
   Neon high (28 minutes; D1 to D6 answered `c60df3760`, with D3(a) a test
   guarding the digest list against the import closure and D3(b) a
   judgement that met a failed read never kept); built by a Claude builder
   (`9132fca29`..`1e870107f`; the digest is the judgement's whole import
   closure, 19 files; `kitlib/git.py` gained a scoped failed-read log);
   review round 1 Neon low APPROVE, Sol one MINOR (replacement refs: the
   cache now stands aside while object replacements could apply,
   `3e6b8ef9f`), round 2 both APPROVE. **Merged** `c6c0e0fb1` (regen
   `7d25c0cad`; smoke `4147 passed, 3 skipped`). The strict check went from
   90 to 96 s to about 25 s warm, byte-identical output; **the hook's
   `trajectory` step reads about 26 s on trunk.** The twenty-ninth sitting
   WI-1116: LLR-249 and TC-243 MEANING+BLESS, re-accepted `61cd3314f` (seq
   230), closed `32accd49b`. The cache is
   `.git/kit-held-status-cache.json` (untracked, deletable).
   *(Its filing notes, for the record:)* **WI-1112 (test-tiers B2, `priority = 10`): the trajectory check's
   history walk cached and the architecture inventory scanned once.** Filed
   `413f32a58`, critiqued (Sol one finding, Neon low two:
   `docs/reviews/2026-12-06-scope-critiques/WI-1112.md`, its dispositions
   held for the ruling below).
   **Held for the operator's choice (both critics' B4 finding, asked
   2026-12-06, not yet answered):** (i) keep each commit's held-status
   answer in an untracked cache under the git directory, keyed by commit id
   and the judging code's digest (the coordinator's recommendation: output
   byte-identical, every finding kept), or (ii) move the held-status
   advisory to the run menu's audit (changes LLR-249, a sitting, and
   replaces the byte-identical Done-when). When ruled: delete the unchosen
   branch from S3, S5 and Done-when, write the critique record, commit;
   then open `D:/ai-template-wt-wi1112`, an agy Neon high planner (§6), a
   Claude builder. The hook's `trajectory` step read 64 to 91 s per commit
   on 2026-12-06.
2. **WI-1111 DONE (2026-12-07).** Planned by agy Neon high (23 minutes;
   D1 to D9 answered `b341b028e`: SR-252 minted, not SR-006 widened; the
   `Landing-Checks:` trailer; the hook only reports); built by a Claude
   builder (four ordered commits); review round 1 (Sol in two halves, Neon
   low) found the declared landing route dropping the stage pin and the
   SKIP-line refusal (two MAJORs, all three reviewers) and three MINORs, all
   fixed; round 2 one MINOR (command whitespace), fixed; round 3 both
   APPROVE. **Landed** `67bd7be36` through the new landing step (its first
   run refused on a CRLF working copy, its second `9541 passed, 31 skipped`
   in 33 minutes; regen `d9118878e`). The thirty-first sitting WI-1118:
   LLR-006 and TC-006 re-accepted (seq 232); LLR-612, 614, 615, 617, 618
   accepted, waiting on SR-252; SR-252, LLR-611, 613, 616 and TC-727 to 734
   returned to WI-1119; closed `d8c2d1617`.
   *(Its filing notes:)* **WI-1111 (test-tiers B1, `priority = 9`, needs WI-1112, now met): the kit ships
   the iterate commit checks, the canary set and a landing that runs the
   unfiltered suite once; this repository runs on them.** Re-scoped
   2026-12-06 to ship in the kit (the operator: "all tooling here is
   typically intended to be taken from the template that's provided");
   critiqued twice, all findings adopted (`fa636102b`,
   `docs/reviews/2026-12-06-scope-critiques/WI-1111.md`). The first planner
   run was stopped when the scope changed (nothing written); plan it afresh
   from a new worktree once WI-1112 is under way. Its landing run (26 to 35
   minutes) will apply to every landing after it, the drill's included.
3. **WI-1113 (test-tiers B3, `priority = 8`, needs WI-1111): this
   repository's tiers onto the template's opt-in smoke marks;
   `SLOW_MODULES`, `[smoke-budget]` and the budget step retired.** Filed and
   critiqued (`5cdf4c153`; LLR-260 and TC-255 named as amended).
4. **WI-1114 DONE (2026-12-06):** critiqued (both APPROVE, `90024b24c`),
   built by a Claude builder (text only: SR-139 states each level holds the
   rungs at or below it, the top level the terminal rung; the unreadable-
   stage clause qualified to the code; TC-151's dial clause covers every
   dial), review Neon low APPROVE and Sol one MINOR (a breakage account,
   corrected); merged `3446971b7` (regen `2a96eb00b`; smoke `4147 passed`);
   the thirtieth sitting WI-1117 both MEANING+BLESS, re-accepted
   `a4a8891ac` (seq 231), closed `84b275ec4`.
   *(Its filing notes:)* **WI-1114 (`priority = 3`): SR-139's acceptance criteria to the code**
   (the top dial holds the terminal rung, the deliberate fix five tests
   pin), from WI-1104's review. Filed `b57ea75dc`, updated `7c76edc93`; not
   critiqued; `planmode = "none"`. Then WI-1105 (SN-037's choice), F-10,
   F-9, as below.

**Noted for later rows, from WI-1104** (its record §10.2 to §10.4): SR-049
asks for a pending-amendment count the stage record no longer carries; the
evidence-gap routing code has no live design row since LLR-159 retired (its
six tests sit under TC-155's module tag; with D5's later row);
`test_the_clean_close_sample_is_DETERMINISTIC` asserts nothing.

**Earlier in the fifteenth session** (kept for the record):

- **WI-1104 merged** `f59906d4e` (regen `d5d033557`; smoke `4147 passed, 3
  skipped`): built by a Claude builder (73 one-line breakages, 70 red),
  the coordinator's rulings applied (LLR-186 states the order the
  stage fall-through reads its holds in; TC-151 makes no claim on the top
  dial, WI-1114 filed); review round 1 Sol three MINORs and Neon low three,
  round 2 Sol one and Neon low two (a stale account), all fixed. **The
  twenty-eighth sitting, WI-1115** (filed `4600911af`, 149K, Neon high
  about 4 minutes): all 7 amendments MEANING+BLESS (4 removals), LLR-603
  and TC-719 ACCEPT; act `e5e8680e5` (seq 228) and `7931ea567`; closed
  `722bfaa86`. No spine row drifts or is `Drafted`.

0. **WI-1039 done (2026-12-06).** Planned by agy Neon high (38 minutes,
   its own measurements: quiet readings 986.0 cold / 667.7 / 653.8 CPU s,
   growth not load; whole-module moves alone could not reach 432 s, since
   the heaviest modules hold their family's only in-process pin beside
   their git cases); the coordinator's answers D1 to D6 at the plan's end
   (D1: verbatim splits into `*_git`/`*_driven` siblings; D4: reserve shelf
   only at or over 432 s). Built by a Claude builder (about 40 minutes):
   four modules whole and seven verbatim splits, 253 cases out of the
   tier, each family's pin named in `SLOW_MODULES`; post-move quiet
   readings 393.7 / 412.7 / 400.5 s; `max-tests` 4405 -> 4315 over 4148.
   Sol (re-ran the verbatim and collection proofs) and Neon low APPROVE in
   one round. **Merged** `5d7a48dfb` (regen `6baa0230c`; smoke `4145
   passed, 3 skipped`, CPU 428.8 s). Worktree removed.
1. *(done, kept for the record)* **WI-1039, the smoke tier back under its CPU budget** (`single`;
   critiqued in the second session, Sol alone, its two findings applied,
   `docs/reviews/2026-11-21-scope-critiques/WI-1039.md`). It MEASURES CPU,
   so it runs alone: no builder, planner, reviewer or test run beside its
   planner or its build (the operator's reason for running it now: the
   tier read 650 to 830 CPU s against 540 all session, and membership
   stands at 4401 of `max-tests = 4405`, so the next lane adding smoke
   tests re-stamps). Its Done-when re-stamps `max-tests` from the new
   collection and never raises `cpu-seconds`. Route: open
   `D:/ai-template-wt-wi1039` from trunk (§4 step 2, the venv junction),
   an agy Neon high planner (§6's recipe; a brief like
   `D:/rt1104/plan-brief.md`, scratch under `D:/rt1039/`, and the quiet-box
   rule stated as a hard limit: its three budget readings and per-module
   runs need the box to itself), check its git footprint, commit the plan,
   answer its decisions, then a Claude builder (§5's rules; it moves
   modules to `SLOW_MODULES` only with a named in-process pin per family).
   Review (Sol for the code; Neon low if prose changes), merge, smoke.
2. **WI-1104 build** (building since 2026-12-06: a Claude builder from
   `D:/rt1104/brief-1104.md`, trunk merged in at `34d85dcd7`). Worktree
   `D:/ai-template-wt-wi1104`, `maint/wi-1104` at `0dc6bd032` (the plan
   `docs/plans/WI-1104/plan.md` by agy Neon high, 17 minutes; the
   coordinator's answers at its end: D1 TC-050 re-pointed to LLR-186; D2
   LLR-157 retires into LLR-186; D3 Option 1A, LLR-603 and TC-719 minted
   `Drafted` for the admission partition, LLR-159 and TC-154 retiring into
   them; D4 the three `Implements:` lines moved off LLR-159 with a
   comment-only RESYNC entry, IF-124's notes typo fixed; D5 LLR-188 out).
   Ids: LLR-603 and TC-719 only. Merge trunk in first if WI-1039 lands
   before it (its smoke membership will have moved). Then review, merge,
   one combined sitting (4 retirements, 3 amendments, 2 first acceptances,
   about 173K). The builder brief follows the fourteenth session's
   `brief-1028-s5.md` (row rules, builder rules, the five review lessons).
3. **WI-1111, next after WI-1104 (the operator, 2026-12-06: "put it on
   priority so it's the next work item so that future development /
   iteration is more fluid"; `priority = 9`).** The test-tiers review's B1,
   ruled 2026-11-11 (D6, D7) and never filed until now: a commit passes the
   iterate checks (`scripts/check_iterate.py`: the lints, the tests the
   change names, the 16-node canary set), and a landing runs the unfiltered
   suite once, fail closed, with a landing record and an escape record.
   Filed `7889d5d6d`; critiqued (Sol two findings, Neon low three: a
   `## Trust` section, the input space closed, the architectural delta
   stated; all adopted, `docs/reviews/2026-12-06-scope-critiques/WI-1111.md`).
   `planmode = "single"`: open `D:/ai-template-wt-wi1111`, an agy Neon high
   planner (§6), then a Claude builder. Its landing run (26 to 35 minutes)
   applies to every landing after it, the drill's merges included; B2 (the
   trajectory check's history walk, two to five minutes per commit) and B3
   (retire the smoke tier's bookkeeping) are not yet rows.
4. **WI-1105** waits for the operator's SN-037 choice (the thirteenth
   session's step 2 below: (a) retire the signal-typing clause from SN-037
   too, the sitting judging it with SR-162 and the operator signing, or (b)
   keep it and have WI-1105 restore a carrier). Then F-10 (WI-1030) and F-9
   (WI-1029), each `single`, planned by agy; the unfiltered suite when F
   closes.

**Where it stands at the close.** **F-8 (WI-1028) is closed**: slices 3
to 5 reviewed, merged and sat; every row it amended is accepted (the
twenty-fifth to twenty-seventh sittings, WI-1108 to WI-1110); the standing
no-code list holds only the four re-cut rows (LLR-050, LLR-157, LLR-159 for
WI-1104; LLR-187 for WI-1105). WI-1018 is narrowed on trunk (`14f6d4b48`)
to B2's stale meaning, B3, B4 and B6's label. The F-8 worktree is removed;
`D:/ai-template-wt-wi1104` is the one drill worktree open. Trunk is clean;
the remote is still at `4c8de47d2` (not pushed). Noted for a later row
(WI-1104's D5): the evidence-gap rung's fate, LLR-188's census finding
nothing in a conformant repository (`docs/plans/WI-1028/slice-5.md`
section 11).
- **Smoke membership is at 4148 of `max-tests = 4315`** after WI-1039
  (2026-12-06); the tier reads about 394 to 429 CPU s against 540.
- **Slice 5** (46 design rows and the close): ten held rows ruled to the
  code (slice-5.md section 13; SR-144's acceptance narrowed with LLR-161;
  LLR-164's unbuilt trunk-only catalogue rule cut by ruling and named, the
  LLR-124 precedent, for a later code row). Review round 1 (the record
  alone 400K, so Sol's docs half took the registry diffs with a pointer to
  the record, its code half and Neon low the record's frame; Neon's 687K
  bundle answered in time): four MINORs fixed `50b0bc2eb`, one dismissed;
  round 2 both APPROVE. **Merged** `7f8c97065` (regen `de486f7ea`; smoke
  `4398 passed, 3 skipped`). The twenty-seventh sitting WI-1110 (92 rows,
  289K, 6 minutes) all blessed, `dad58cb8a` (seq 227), closed `21be081b9`.
  Left by slice 5 for later rows: LLR-096's validation clause driven only on
  the success path; SR-175's "by-name exclusions" read as the templates;
  LLR-188's near-vacuous census (a WI-1104 candidate, its decision).
- **Slice 4** (37 design rows and the twenty-fifth sitting's five
  returns): the builder held seven rows whose clauses the code does not
  do; the coordinator ruled each to the code (record section 13: LLR-051,
  LLR-086, LLR-099, LLR-110, LLR-119, LLR-216 with SR-189's acceptance
  narrowed, LLR-220; and LLR-214 and LLR-227's agreed stakeholders).
  Review round 1: five MINORs (four cases' `parameters` still naming code,
  TC-088's stray width test, TC-102's three-type boundary, TC-104's role
  test, TC-218's scope), fixed `6a72bd1f4`; round 2 both APPROVE.
  **Merged** `4e8b703ff` (regen `52f973a06`; smoke `4335 passed, 3
  skipped`). Found, not fixed (slice-4.md section 11): a How-SW module set
  of 4 to 10 that no component contains stays flat, which SR-054 does not
  excuse (a later code row).
- **The twenty-sixth sitting, WI-1109** (filed `a8a6e0a2e`, 73 tokens,
  178,887 characters, Neon high 6 minutes): all 73 blessed (23 CLARITY, 50
  MEANING+BLESS), re-accepted `586dd6039` (seq 226). Closed `ba9257961`.
  No spine row drifts or is `Drafted`.
- **Slice 3 reviewed:** round 1 over `76037cb76..3b889b793`, Sol (code
  half with the record appended; registries half with the 22 cited SRs)
  and Neon low (516K bundle, 1200 s timeout; it answered): one finding
  each, all confirmed and fixed `8de7ef942` (TC-166 states the override and
  opt-out clauses; the census's cache exclusion driven over a planted kit
  tree by a new TC-204 test, both guards proved by breakage; the record's
  TC-190 evidence line). Round 2 narrow, both APPROVE (`5a5019c86`).
  **Merged** `6e12b291d` (regen `7c4dc8a14`; smoke `4317 passed, 3
  skipped`, CPU 698 s against 540).
- **The twenty-fifth sitting, WI-1108** (filed `e5cb161ee`, 65 tokens,
  196,285 characters, Neon high 9 minutes): 26 CLARITY and 34
  MEANING+BLESS, re-accepted `f9aed7f12` (seq 225); LLR-185, LLR-197,
  LLR-206, TC-180 and TC-193 MEANING, not blessed (mechanism still
  narrated), left owed for slice 4. Verdict `6adc3aac1`, recorded
  `aae451111`, closed `494d57a95`.

Scratch, the fourteenth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/s/148711852672/scratchpad`,
which may be cleared): a copy of the thirteenth's tools, plus
`touched_srs.py <repo> <base> <tip>` (the SRs the changed design rows
cite), `rev1028s3/` and `rev1028s3r2/` (slice 3's review), and under
`sit/` the twenty-fifth sitting's spec, preface, verdict
(`neon-1108.md`), deliverable, close script and act.

**The thirteenth session's list, as it stood at its close** (step 1 is
done above):
1. **F-8 (WI-1028) slice 3: built and ruled, ready for review.** Nine
   commits on `maint/wi-1028` in `D:/ai-template-wt-wi1028` (base
   `76037cb76`, tip `3b889b793`, tree clean; record
   `docs/plans/WI-1028/slice-3.md`, the rulings in its section 12): 34
   design rows rewritten to name no code (LLR-187 left as accepted and
   moved to WI-1105, `4c74b161a`), 31 cases amended, 64 tests added and 26
   existing ones tagged, each proved by a one-line breakage; no kit source
   changed; smoke `4316 passed, 3 skipped`; standing no-code list 464 to
   326 tokens. The coordinator's rulings, applied in `679c25078`: the rung
   corrected to DevStg-Impl in LLR-169, LLR-204 (five finding classes) and
   LLR-147, with TC-141; LLR-197's false "imports only csv and re" cut and
   its stale clauses corrected (TC-193 rewritten); LLR-135 to letters and
   underscores; LLR-185's dials removed (the operator's 2026-08-21
   ruling); LLR-194's vocabulary entry; LLR-172's and LLR-206's narrower
   wording; LLR-201's title. Each corrected row is a MEANING change for the
   sitting. The builder's one departure, accepted by the coordinator:
   TC-189 also had two sentences its own tests contradict corrected, since
   it goes to the sitting whole. Noted, not fixed (section 12.9): LLR-194's
   "no checker names scope" bounded only for the schema; LLR-204's five
   classes argued in the row, driven under LLR-276; the shipped
   process-settings template's comment and one test docstring still say
   "from DevStg-Tests on". **Next:** review (Sol in two halves, Neon low;
   the checks are `checks-1028s3.md` in the thirteenth session's
   scratchpad), merge, smoke, its sitting (65 rows, the builder measured
   about 203K characters). Slices 4 (37 LLRs) and 5 (47 LLRs and the
   close: the Deliverable, WI-1018's narrowing, the Done-when 4 list)
   follow, each merged and adjudicated before the next; their briefs
   follow `brief-1028-s3.md`.
2. **WI-1104** (re-cut LLR-050, LLR-157 and LLR-159 with their cases) and
   **WI-1105** (SR-162's retired `signal` clause): filed `8fbd5bc7a` at
   slice 1's merge (F-8's D6), critiqued `8fb05a4cf` (both now need
   WI-1028: WI-1104's folds reach rows F-8's later slices rewrite; F-8's
   slice 2 edits SR-162). Each `single`, planned by agy when F-8 closes.
   **For the operator, before WI-1105 is claimed:** SN-037's acceptance
   still requires each interface to say whether its signal is discrete or
   variable, which variant F's registry no longer carries. (a) Retire that
   clause from SN-037 too (the sitting judges it with SR-162, then you
   sign, as for SN-026), or (b) keep signal typing as a need and have
   WI-1105 restore a carrier for it. Recorded in WI-1105's Context.
3. Then F-10 (WI-1030) and F-9 (WI-1029), each `single`, planned by agy
   when their turn comes; the unfiltered suite when F closes. **WI-1039**
   (the smoke tier's CPU budget, `single`) on a quiet box: it measures
   CPU, so not beside a build or a planner (the tier read 690 to 895 CPU s
   against 540 this session). Then the queue per §2 and §3.8.

Trunk `refactor_again` is clean at this hand-off's commit; the remote is
still at `4c8de47d2` (§0's "For the operator"). Drill worktrees open on D::
`D:/ai-template-wt-wi1028` (F-8, slice 3 building). **First run `git log --oneline -5` and `git
status --short` in each**, and treat uncommitted work as unreviewed. The
sessions run from `C:\Projects`, not the repository root, at the operator's
wish; end every command that `cd`s into the repository with `cd
/c/Projects`. A sub-agent (builder) can outlive a `/clear`: check
`ListAgents` before re-launching one.

Done in the thirteenth session (details in §10):
- **F-5 slice 5 ruled** (`beff8c63f`, slice 5's record section 11): the
  discharge clause's interfaces-check exemption accepted with SR-248
  citing SN-012; the hand-over's four fail-open git reads not obligations
  (below); the warn-first branches deleted rather than switched; the second
  declaration-site scan accepted. **Reviewed:** round 1 Neon low APPROVE,
  Sol three MINORs (the definition gate's own stating map; the far-side
  owner missing from the RESYNC step and the template; PROCESS.md's absent
  scan root), fixed `5bc1135ab`; round 2 both APPROVE. **Merged**
  `064910428` (regen `5e47fa1ab`; smoke `4235 passed, 3 skipped`). WI-1025
  closed.
- **WI-1100 built** (Claude builder, `21ad5ece7`, `f945aff77`); the
  coordinator's rulings `5d84d9978`: SR-154's rationale states the consent
  condition, and the routing docstrings say an entry, not presence, turns
  managed routing on (with a RESYNC entry). Sol and Neon low APPROVE.
  **Merged** `74f4148c6` (the RESYNC conflict joined keep-both; regen
  `ec377ef66`; smoke `4235 passed, 3 skipped`).
- **The twenty-first sitting, WI-1101** (filed `c7c00a66e`, 15 tokens,
  251,023 characters, Neon high about 8 minutes): SR-154, LLR-044, TC-046,
  SR-248, LLR-408 and TC-485 MEANING+BLESS, re-accepted `a4aa0bb82`;
  LLR-581, LLR-582 and TC-691 accepted `877c778bf`; TC-692, LLR-583,
  TC-693, LLR-584 and TC-694 returned (the opt-out unstated or
  unverified, a form-less crossing `call` row, an added row's refusal);
  SN-026 MEANING, the need tier held for the operator. Verdict
  `a193110b2`, recorded `2c9d58de0`, closed `7c6c133a1` with WI-1102 filed.
- **SN-026 signed by the operator** (2026-12-01, given in the
  coordinator's session) and re-accepted `55fd66247`, the act ledger citing
  the twenty-first sitting's verdict. A MEANING verdict on a need stops at
  the verdict (the brief's dial), so a need's amendment always ends in the
  operator's signature.
- **F-6's roles ruled by the operator** (§3.6, its third question): tags
  for every channel, as filed (`55cdbde83`).
- **WI-1102 critiqued** (Neon low APPROVE; Sol's S1 and S4 MAJORs adopted:
  three deliverables named and ordered, `planmode = "single"`); planned by
  agy Neon high (12 minutes; D1 to D5 confirmed, `cef674657`); built by a
  Claude builder in five commits (red first, eight breakage proofs; the
  plan's five row texts kept word for word); Sol and Neon low APPROVE in
  one round; **merged** `e125d366e` (regen `0a573bf9b`; smoke `4238
  passed, 3 skipped`). Its five rows wait for the next sitting.
- **F-6 (WI-1026)** planned by agy Neon high (21 minutes, 75 KB; D1 to D8
  answered `86d9a072f`: IF-327 and IF-328 for two cross-component imports
  cover at the file exposes, the row's side derived and checked with no
  writer, one branch and one sitting); built by a Claude builder (about 3
  hours 45 minutes: its importer set was 120 test modules; it followed the
  code where the plan was wrong and said so; 68 files tagged, docstrings
  only, confirmed by syntax-tree comparison). The coordinator accepted its
  reading of Done-when 4 (a reader in a component the row does not name is
  not tagged) with the list recorded: **67 readers over 38 interfaces sit
  in components their rows do not name** (`docs/plans/WI-1026/readers-unnamed.md`),
  for a later row. Review round 1: Sol code half a MAJOR (a git blob's
  byte-order mark hid tags, and in WI-1025's contract reader bodies) and a
  MINOR (a new fail-open component-registry read), Sol docs half a MAJOR
  (the RESYNC entry silent on the kit scripts' tags in an adopter's tree:
  inert off the scan surface, now said) and the same MINOR, Neon low a
  MINOR and two NITs; all fixed `3ad3510cc`, `61b46aeaf`; round 2 both
  APPROVE. **Merged** `1a7a763d4` (regen `2180575fc`; smoke `4257 passed,
  3 skipped`).
- **The twenty-second sitting, WI-1103** (filed `b06b5a22f`, 17 tokens,
  244,443 characters, Neon high about 5 minutes): LLR-322 and LLR-069
  CLARITY, LLR-067 and TC-067 MEANING+BLESS, re-accepted `5f493131b`; all
  13 first acceptances (WI-1102's five, F-6's eight) accepted `8f1d29c85`.
  Verdict `ab05cb165`, recorded `28a9c86a1`, closed `597e0dcaf`. No spine
  row drifts or is `Drafted`.
- **F-8 (WI-1028) slice 1** built (Claude builder, about 2 hours 30
  minutes; the coordinator's rulings `03a8fed81`: the inventory module on
  the shared-kernel allow list by the kitlib precedent, LLR-203 citing
  SR-157 for its boundary class, PROCESS.md section 3's filename sentence
  pointed at the layer-3 home, a RESYNC sentence for lanes cut before the
  upgrade). Review round 1: Sol code half a MAJOR (source roots `.` and
  `./scripts` matched no path, so the check admitted tokens there) and a
  MINOR (an unreadable blob not named), Sol docs half three MINORs (a
  non-id reference passing, the recipe's exception allowing a removal, the
  skill restating section 0); Neon low APPROVE; all fixed `bd64d153a`,
  `61dd001ce`; round 2 both APPROVE. **Merged** `4ca90aadb` (regen
  `2a68fc71b`; smoke `4285 passed, 3 skipped`). The no-code check now
  refuses added tokens; the standing list holds 558 tokens over 169 rows
  for slices 2 to 5. Found by its builder: WI-1025's contract scan
  (`contract_home._on_surface`) compares a raw `./`-spelled source root the
  same faulty way (not fixed; for a later row).
- **The twenty-third sitting, WI-1106** (filed `8fbd5bc7a` with WI-1104 and
  WI-1105, 8 tokens, 243,577 characters, Neon high 9 minutes): LLR-133,
  LLR-203, LLR-276 MEANING+BLESS, re-accepted `a0efa7016`; TC-718
  accepted `658a8842b`; LLR-601, LLR-602, TC-716, TC-717 returned to slice
  2 (the coordinator's ruling: the row's own `Drafted` rows, no new row).
  Closed `f782326cf`.
- **F-8 slice 2** built (Claude builder, about 1 hour 25 minutes): the
  four returned rows reworded to the matcher's behaviour; 8 SRs, 4 CMP rows
  and 39 IF rows rewritten (IF-247's body and cell, a RESYNC entry). The
  coordinator's rulings `82f1042bd`: LLR-601 cites SR-163 beside SR-157
  for its inventory refusal; **the CMP rows' re-anchor act not taken** (no
  sitting is shown an off-spine row, so re-anchoring them would bless text
  nobody judged). Review: Sol (two halves) and Neon low APPROVE in one
  round. **Merged** `6670d43ff` (regen `595a9ba58`; smoke `4285 passed, 3
  skipped`). Standing no-code list 464 tokens, all LLRs.
- **The twenty-fourth sitting, WI-1107** (filed `7016245df`, 12 tokens,
  267,850 characters, Neon high 5 minutes): all 8 SRs CLARITY, re-accepted
  `4be739704`; LLR-601, LLR-602, TC-716, TC-717 accepted `fc2f9fc0f`.
  Closed `76037cb76`. No spine row drifts or is `Drafted`.
- **Off-spine drift is accumulating (for the operator):** IF-312 and
  CMP-006 (since F-5) and now CMP-007 to CMP-009 (F-8 slice 2's notes)
  differ from their recorded copies, and no sitting is ever shown an
  off-spine row, so nothing in the drill can accept them. §3.8's R2 group
  is the place for a route (a sitting brief that shows off-spine rows, or
  an operator act).
- **F-8 slice 3** built from `76037cb76` (about 2 hours 30 minutes) and
  its eight held rows ruled and applied (`679c25078`, after the close-out
  commit; §0 step 1).
- **Close-out (2026-12-02):** trunk `refactor_again` clean at this
  hand-off's commit, 0 spine rows drifting or `Drafted`, off-spine drift
  owed (IF-312, CMP-006 to CMP-009). Not pushed: the remote is still at
  `4c8de47d2`. TC-204's method is partly stale
  (it reads inventory entries as three elements; slice 1 added a fourth),
  left by F-8's D7: with section 3.8's R6 group.
- **F-8 (WI-1028) planned** by agy Neon high (24 minutes, 90 KB; D1 to D12
  answered `af7fb5f76`: the `boundary` class, a fail-closed commit check on
  added tokens, 174 rows to rewrite in five slices).

Not filed from the thirteenth session (with §3.8's R1 and R2, for a later
fail-closed row; slice 5's ruling 2): the contract hand-over reads four git
answers fail-open. A failed batch blob read, or a failed surface listing,
reads as an empty side; an unreadable stack profile reads as the defaults;
a staged judgement whose `HEAD` git cannot resolve reads as a first commit
and judges nothing. Where both sides read empty the commit passes
unjudged. LLR-583 states none of them. Also from slice 5's record section
10: LLR-001 names three gating classes cut at ten lines where the printer
cuts every class; the interface class's console cut mixes form findings
with endpoint, coverage and bridge findings; the byte-budget skill says it
has "about 10%" free (6%).

Scratch tools, the thirteenth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/9919beaa12ed540b/02d1365e-99c1-4582-9094-ce904700a58a/scratchpad`,
which may be cleared): a copy of the twelfth's tools; `rows_live.py` now
reads the needs registry too; `checks-1025s5.md`, `checks-1100.md`, the
review folders `rev1025s5/` (`findings-r1.md`), `rev1025s5r2/`, `rev1100/`,
`crit12/` (WI-1102's critique), `agyprobe/` (the agy permission probes,
§6), and under `sit/` the twenty-first sitting's spec, preface, brief,
verdict (`neon-1101.md`), deliverable, close script and act.

Done in the twelfth session (details in §10): the operator's
consistency check of the queue (§2, §3.8); prose reviews moved to Neon low;
F-5's slices 3 and 4 ruled, reviewed and merged; the eighteenth to
twentieth sittings (WI-1096, WI-1098, WI-1099) run and closed; WI-1097
built and merged; WI-1100 filed and critiqued on the operator's SN-026
ruling; slice 5 built.

Done in the eleventh session: F-5's slice 2 reviewed in three rounds and
merged, the seventeenth sitting (WI-1095, all 72 rows) run and closed,
slice 3 launched. Details in §10.

Done in the tenth session: WI-1089, WI-1083 and WI-1088 merged; WI-1090
(LLR-270's rewrite, split out of WI-1088) filed and critiqued; the
fourteenth sitting (WI-1091) run and closed; WI-1092 built, merged and
its fifteenth sitting (WI-1093) run and closed; WI-1090 built, merged and
its sixteenth sitting (WI-1094) run and closed. No spine row differs from
its recorded copy, and none is `Drafted`. Details in §10.

1. **WI-1092 merged** `88dae1f54` (Sol and Hydrogen APPROVE; TC-339's
   `verifies` dropped IF-274 and IF-275 by the coordinator's ruling); the
   fifteenth sitting WI-1093 blessed TC-339 and accepted LLR-564 and
   TC-665 (acts `4840bfeb6`, `7937ec726`, closed `e6119cff3`); smoke on
   trunk `4082 passed, 3 skipped`.
2. **WI-1090 merged** `3b215054b` (round 1 Hydrogen APPROVE, Sol two
   test-determinism MINORs; round 2 one more on N39; round 3 APPROVE); the
   coverage line reads all 239 interfaces through a constraining design
   row. The sixteenth sitting WI-1094 blessed LLR-270 and TC-266, TC-267,
   TC-268, TC-329, TC-351 (act `d9b9558fa`, closed `f2601e7c1`).
3. **F-5** (WI-1025, `D:/ai-template-wt-wi1025`, `maint/wi-1025`): plan
   `b66bdcb76` answered by the coordinator (D1 to D17 confirmed; D1 may
   mint IF 327 to 330 only if the connectivity check reports a crossing;
   D2 `trace.py --regen-forms` on `--regen-evidence`'s precedent; D4 option
   (a), LLR-080 unchanged; D7 docstring exceptions only by the
   coordinator's per-clause ruling). Five slices, each merged and
   adjudicated before the next: (1) reader, hand-over check, `call`-form
   rule, warn-first, the 160-character advisory retired; (2) CMP-007,
   CMP-009 and the `external:` rows; (3) CMP-006, two sittings; (4)
   CMP-008, two sittings; (5) strict, LLR-408's discharge clause with
   SR-248 amended, the close. Estimated about 140 amended rows and 85 new
   tests. Ranges: LLR 581 to 595, TC 691 to 710 (D16: LLR-581 to 584 and
   TC-691 to 694 for the mechanism; more only by agreement).
   **Slice 1 merged** `daab741e2` (regen `f8b91907a`; smoke `4147 passed`):
   the reader (`contract_home.py`, normalization in `kitlib/spine.py`), the
   cell writer in `arch_tags` (not `spine_carrier`: LLR-166 and TC-160 pin
   that the carrier writes nothing), `trace.py --regen-forms`, the
   hand-over step and merge rider (both warn during warn-first), the
   `call`-form advisory; the console cuts each new class to ten lines and a
   count (533 call-form, 238 stale at the merge), `check_trajectory` prints
   one count line. Reviews: Sol (two halves) five MINORs, one dismissed
   (duplicate bodies return no form, by design), round 2 APPROVE. New
   `Drafted` LLR-581 to 584 and TC-691 to 694 held until slice 5; no act
   owed. **Slice 2 merged** `9a2f2ded7` (regen `913b7a228`; smoke `4179
   passed`): 75 bodies are their forms, SR-006, 36 design rows and 35
   test cases amended, 94 new tests; record `slice-2.md` (its section 19
   holds the coordinator's rulings: a RESYNC entry, since the check counts
   shipped paths; all 13 D7 proposals granted; undriven clauses driven or
   cut; no close-out until slice 5). Reviews: round 1 Hydrogen APPROVE,
   Sol five MINORs; round 2 Sol one; round 3 both APPROVE. The seventeenth
   sitting WI-1095 (one sitting: 72 tokens composed to 192K, not the
   410K the plan's measure gave) blessed all 72 (act `627e0c287`, closed
   `919147e33`). **Slice 3 building** (fresh builder, brief
   `brief-1025-s3.md`, branch fast-forwarded to `57a7cbd72`): CMP-006,
   about 96 bodies (54 crossing `call` forms), IF-075, IF-312's cell, and
   six CMP-008 bodies brought forward by LLR-058, LLR-288 and LLR-367;
   record `slice-3.md`. The coordinator dry-composes its sitting.
4. **Then:** WI-1039 on a quiet box; the remaining variant F rows after
   F-5 (WI-1026, WI-1028 to WI-1030; check §2 and their specs). The
   twelfth session's consistency check (§3.8) found no queued row
   obsolete; §2 now carries what is stale in each spec, WI-1034 is folded
   into WI-1032 and WI-1033, and the 33 findings still holding have homes
   (queued rows, or the six groups R1 to R6 kept in §3.8 by the operator's
   ruling).
5. **Reviewers** (§6): Sol answers (every tenth-session review and
   critique ran on it). When Sol's usage is exhausted, code reviews and
   the code critic run on GPT-6 Luna (`opencode-go/gpt-6-luna --variant
   low --agent plan`, one self-contained brief by file reference, one
   opencode run at a time; scratch `mkluna.py`), the record naming it as a
   stand-in for Sol (operator, 2026-11-28). A scope critique can pipe its
   bundle to Sol as the prompt (`codex exec ... - < bundle-NNNN.md`).
   **Prose reviews now go to Gemini Neon at low effort, not Hydrogen**
   (operator, 2026-11-29: "use neon low instead of hydrogen for reviews
   going forward"): the same bundle by file reference through `agy`,
   `--model gemini-4-neon-low`. Sittings stay on Neon high.
6. **For the operator:**
   - A push: the remote is at `4c8de47d2` (the ninth session, after
     WI-1081's merge); trunk is ahead of it by the rest of the ninth
     session's commits, the tenth's and the eleventh's.
   - Scratch folders to delete by hand: `D:/rt*` (`D:/rt1024`, `D:/rt1072`,
     `D:/rt1075`, `D:/rt1077`, `D:/rt1078`, `D:/rt1081` to `D:/rt1089`,
     `D:/rtm` among them) and `D:/review-tmp/2026-11-23-wi1060`,
     `D:/review-tmp/2026-11-24-wi1070`.
   - The operator's later call WI-1024 left: whether `dimensions` and
     `out_of_domain` become required. No design row carries either; the
     counts by channel are in WI-1024's Deliverable (138 constraining rows,
     all without).

Not filed from the eleventh session, for WI-1018's list or a later row
(F-5 slice 2's "Found, not fixed", `docs/plans/WI-1025/slice-2.md`
section 17):
- LLR-038 says the untraced count is printed on every run; the reference
  check prints it only when there is one.
- `trace.py --regen-forms` rewrites every stale cell, the `Accepted`
  IF-312's included; slices 2 and 3 write their own cells through the
  writer. A scoped form (interfaces or a component named) would serve
  slice 4.
- No gate runs the stub detector; a project adds its own step (LLR-016's
  "at the declared gate" was cut).
- Nothing enforces that a work branch never commits the status block
  (LLR-124's clause was cut).
- The POSIX dev-setup form reads git's hooks-path setting without first
  finding git (LLR-320 narrowed to the PowerShell form).
- A misplaced privacy gate key beside a legacy gate record makes every
  hook answer "mixed", never "off".
- The smoke tier's report-only CPU figure has climbed to 840 to 895 s
  against its 540 s budget (WI-1039).

Not filed from the tenth session, for WI-1018's list or a later row
(WI-1088's "Found, not fixed"; its item 5 is on WI-1090's spec):
- The first-acceptance brief marks a chain row as the question by
  `Drafted` alone, so a row with no Status, which the acceptance model
  counts as owing, is never marked.
- The re-acceptance brief says "an act copying the needs registry is
  refused" until a drifted need is ruled; the act in fact leaves it owed
  on the TOML needs registry.
- A failed record write leaves its temporary file (no cleanup).
- Stale code text in the keep operation's scripts: IF-248's contract says
  the keep-warm lease retires a session with no last use (it retires only
  due sessions, which have one); the keep-warmer's docstring says the
  ping's log is committed (it is spooled from the primary checkout); "the
  run's end" is an exit handler, so a raise there does not change the exit
  status.
- LLR-271's eight undriven or partly driven clauses (WI-1088's D8 left
  LLR-271 unlinked).
- SR-146 now has 9 direct design rows against an advisory bound of 7.
- From WI-1090: TC-322 names test functions in its text, and its
  "configuration" clause is asserted by no test it names; the module-level
  tag on the keep operation's test module makes TC-266, TC-268 and TC-303
  name all 123 of its tests; IF-248's contract body is stale (for F-5's
  migration) and IF-247 could be linked to LLR-270 in a later row; TC-341
  drives its "tick inside the window" through the keep-warm lease, not the
  dispatcher's tick.

Not filed from the twelfth session (for §3.8's R2, the acceptance briefs
and acts): an amended `Founded` row, and a row the delta removes, reach
none of the acceptance walk's three readers, so no sitting sees them
(F-5 slice 3's LLR-158 ruling and its builder's finding; LLR-158 is now
narrowed to the states the readers take). And the held-status move
reading fails open: a delta git cannot read reads as no status move,
refused in the marked arm only by the claim half's listing line, which no
code ties to it (slice 4's ruling withdrew the clause from LLR-246; the
move half should fail closed, a code change). Also from slice 4's record
(`slice-4.md` section 20): stale rows outside the slice (LLR-144's "any
open folder= handback", LLR-145's "every inbound link ... is redirected",
LLR-182's "imports nothing", TC-340's interpreter clause no row states:
WI-1018's kind); case text beside its row (TC-330, TC-333: R6's kind); the
handback writers read the dial at the trunk checkout's HEAD where LLR-246
says the commit's parent, and the module's move refusal has no caller;
one keep test cannot fail on a carried-over flag, and the never-push
census reads only literal git words (R3's kind); the agent loop's exit
codes were corrected in its docstring in the slice.

Scratch tools, the twelfth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/9919beaa12ed540b/bc4213ea-3230-4e85-b10d-2ef8fe50f234/scratchpad`,
which may be cleared): a copy of the eleventh's tools, `build_review.py`
now addressing Neon low, and new: `queue-check-sweep.md` (§3.8's table),
`checks-1025s3.md`, the review folders `rev1025s3/` (code and docs
halves, `record-summary.md`, `findings-r1.md`) and `rev1025s3r2/`,
`brief-1025-s4-top.md` and `brief-1025-s4.md` (slice 4's brief),
`crit10/` (WI-1097's critique), and under `sit/` the eighteenth sitting's
`WI-1096-adjudicate-18th-sitting.md`, `preface-1096-src.md` (with a note
to the adjudicator), `deliverable-1096.md`, `close_1096.py`,
`act-1096.txt`, `act-reaccepts-1096.txt` and `spec-dry-18s3.md`. Later:
`brief-1097.md`, `checks-1097.md` and `rev1097/` (WI-1097), `rev1025s4/`
and `rev1025s4r2/` (slice 4's review; `record-summary.md`,
`findings-r1.md`), `checks-1025s4.md`, `brief-1025-s5-top.md` and
`brief-1025-s5.md` (slice 5's brief, launched), `brief-1100-top.md` and
`brief-1100.md` (WI-1100's, not launched; fill `{BASE}`), `crit11/`
(WI-1100's critique), and under `sit/` the nineteenth and twentieth
sittings' specs, prefaces (`preface-1099-src.md` carries the SN-026 note),
deliverables, close scripts and acts (`*-1098*`, `*-1099*`).

Scratch tools, the eleventh session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/9919beaa12ed540b/4894603d-4866-47d0-85a0-5289cb4f44e3/scratchpad`,
which may be cleared): a copy of the tenth's tools (below, without the
commit logs), and new: `ast_same.py <repo> <base> <tip> [path]` (each
changed Python file's syntax tree with docstrings removed, base against
tip: confirms a slice changed no code), `brief-1025-s3-top.md` and
`brief-1025-s3.md` (slice 3's brief), `checks-1025s2*.md` and the review
folders `rev1025s2/` (two halves; `record-summary.md` stands in for the
304K record), `rev1025s2r2/`, `rev1025s2r3/` (each with its
`findings-r*.md`), and under `sit/` the seventeenth sitting's
`WI-1095-adjudicate-17th-sitting.md`, `preface-1095-src.md`,
`deliverable-1095.md`, `close_1095.py`, `act-1095.txt` and the commit
messages `msg-*1095.txt`. The filename stem `WI-1095-adjudicate-seventeenth-sitting`
is 38 characters, over the bound, hence `17th`.

Scratch tools, the tenth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/9919beaa12ed540b/658c04ff-b152-4805-95c2-acd04df84586/scratchpad`,
which may be cleared): copies of the ninth's review tools
(`build_review.py`, `rows_accepted.py`, `rows_live.py`, `mkbundle.py`,
`mkluna.py`, `check3way.py`, `resolve.py`, `showhunks.py`, `join_*.py`,
`brief-tail.md`, `sit/`), and new: `join_resync_1083.py` and
`join_resync_1088.py` (keep-both RESYNC joins restoring the shared closing
line), the briefs `brief-1083-p3.md`, `brief-1088-p2.md`,
`brief-1025.md`, `brief-1090.md`, `brief-1092.md`, the review checks
`checks-1083.md`, `checks-1088.md`, `checks-1089.md`, the review folders
`rev1083/`, `rev1088/`, `rev1088r2/`, `rev1089/`, `crit9/` (the WI-1090
and WI-1092 critiques; `write_crit9.py` writes a Sol-and-Hydrogen
record), and under `sit/` the fourteenth sitting's `WI-1091-*.md` spec,
`preface-1091-src.md`, `deliverable-1091.md`, `close_1091.py` and the
commit messages `msg-*1091.txt`.

Scratch tools: the ninth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/9919beaa12ed540b/9b510dab-b02d-46f7-973c-76aa7275ec55/scratchpad`,
which may be cleared; it holds copies of the eighth's tools too). New in
the ninth: `rows_live.py <repo> <rev> <heading> <bundle>[,...] ID...`
(append live rows to a review bundle), `mkluna.py` (a Sol brief made
self-contained for Luna), `join_resync_1084.py`/`join_resync_1085.py` (a
RESYNC keep-both join restoring the shared closing line), `brief-tail.md`
(the briefs' shared row rules, close-out and builder rules), the briefs
`brief-1081.md` to `brief-1089.md` and `brief-1024-s5.md`, and
`crit8/write_crit8.py` (a critique record naming Luna for Sol).

Not filed from the ninth session, for WI-1018's list or a later row: F-4's
slice 4 §6 item 10 (nine interface contracts' stale wording: IF-001,
IF-009, IF-031, IF-034, IF-059, IF-089, IF-145, IF-146, IF-150), and TC-301's
and TC-080's tests asserting behaviour their text no longer states (WI-1024's
"Found, not fixed").

The sitting recipe (the eighth session's; the ninth's thirteenth sitting
ran it unchanged):

1. **The tenth sitting** (WI-1076, §10; every row blessed, none left
   owed); the eleventh and twelfth (WI-1079, WI-1080) ran the same way,
   two sittings because slice 4's 68 tokens composed to 435K. What the
   tenth ran: file every spine row owed on trunk.
   That is F-4's slice 3 (`docs/plans/WI-1024/slice-3.md` §5: C1, 23 rows,
   LLR-014 among them answering the ninth sitting; C2, 25 rows) and
   WI-1072's LLR-359 and TC-398 (amendments). All are amendments; no new
   `Drafted` row is owed but LLR-421, LLR-422, TC-531 and TC-532, held for
   slice 5. Dry compose the 50 tokens (`sit/mkspec.py`, then
   `sit/prepare_sit.py` with an existing WI id, see §9) and split into C1
   and C2 only if over about 400K characters; the ninth sitting's 60 rows
   came to 344K. Then as WI-1074 ran (§3.7): file with `--bump-ids`, bind,
   Neon high, write, record, act (test the first snapshot read-only, run
   `trace.py --strict` after any flips), close. WI-1072's composition check
   now refuses any brief carrying an identity line its composer did not
   write; a real dry compose passed it (`0de9125ad`).

Not filed, noted for WI-1018's list or a later row:
- IF-231's notes still describe the reach as through the owner's design
  rows only.
- LLR-338's accepted Detail still says "APPROVE".
- The commit hook does not run `check_docs`.
- No standing report shows verdicts with waiting flips.
- A first-acceptance act does not check that the row's text is the text
  its verdict judged (§9).
- LLR-369 (the vocabulary migrator's design row) states one obligation per
  migrator step, a decomposition WI-1065 left out of scope; the eighth
  sitting blessed it as is, so re-cut it only if a later sitting returns it.
- A merge of trunk into a branch is refused by the staged mirror check
  when trunk took an act and the branch amends rows (§9).
- The commit hook let through a closed row with its `specref` still set
  (WI-1066, `86fde801e`) and two titles over 120 characters; only
  `check_trajectory --strict` reports them, so run it before each filing
  or closing commit.
- A first-acceptance act can arm a requirement-form finding the `Drafted`
  status exempted (LLR-484's "such as", `855b4388f`), and the commit hook
  does not run `trace.py --strict`, so trunk's smoke went red unseen. Run
  `trace.py --strict` after the flips, before the act's commit (§9).
- LLR-300 stays one row of several obligations (WI-1071's D8); re-cut it
  only if a sitting returns it.
- `acceptance_record.verdict_rulings` has no caller and keeps an edge into
  the verdict library that falsifies a sentence of CMP-006's accepted
  notes; `landing_rules.ARCHIVE_WORK_DIR` is unused (WI-1045's D10).
- TC-369's text lists its tests by name and does not mention slice 3's new
  fallback test (its evidence does); the lane's base is an abbreviated
  commit id in the no-merge-base fallback but a full one otherwise
  (slice 3's §6 item 16).
- `tests/test_migrate_vocabulary_record.py` has an unused import (ruff
  F401), outside the smoke lint.
- The traceability check's judging step reads the interface registry from
  disk although its contract says it does no I/O (`slice-4.md` §6).
- TC-153, TC-160, TC-229 and TC-246 keep inherited code names in their
  methods; their evidence cells changed in slice 4, which owes no act, so
  the next amendment touching each scrubs them (`slice-4.md` §6 item 18).
  Thirteen accepted test cases state fewer clauses than their rows (left,
  as slice 3 left its own; the coordinator's call in slice 4's review).
- The `assumption-evidence` step of a fresh scaffold names
  `docs/test/observations/` until a first record is written (WI-1078, by
  design; the RESYNC entry says so).

Scratch tools, in the eighth session's scratchpad
(`C:/Users/Peter/AppData/Local/Temp/claude/9919beaa12ed540b/dbc97c95-1d6f-44fe-8924-7b4c8d5bb4ac/scratchpad`,
which may be cleared; it holds copies of the sixth and seventh sessions'
tools too, and the seventh's are still at
`C:/Users/Peter/AppData/Local/Temp/claude/c7f79f946836b9a2/86f372ab-4248-478b-a670-bae5688ff619/scratchpad`).
New in the eighth: `mkhalf4.py` (a slice's sitting-half review material,
picking headings by level), `join_append.py <file> <branch>` (a registry
conflict where both sides appended whole rows), `join_resync_1077.py` (a
RESYNC keep-both join restoring the shared closing line the conflict
folds), `crit4/write_crit4.py`, `brief-1075.md`, `brief-1077.md`,
`brief-1078.md`, `brief-1024-s4.md`, and under `sit/` `mkspecs-1079.py`,
`close_1079.py`, `close_1080.py`, `preface-1076-src.md` (amendment only)
and `preface-1079-src.md` (combined with first acceptances).
- `resolve.py <file> ours|theirs|both ...` resolves conflict hunks in
  order; `showhunks.py <file> [width]` prints them with long lines cut;
  `check3way.py <base> <ours> <theirs> <registry>...` checks a merged TOML
  registry cell by cell against both sides (run it on every registry merge).
- `build_review.py` builds the review briefs (`--part code|docs`,
  `--replace path=summary`, `--round N --findings`, `--checks`,
  `--keep-plan <path>`); `rows_accepted.py <repo> <rev> <bundle> ID...`
  appends each amended row's last accepted text to a Hydrogen bundle, and
  `rows_ifs.py` the interfaces the named design rows constrain. `checks-NNNN.md`
  are the per-row extra checks; `rev/findings-*.md` the round findings.
- `mkbundle.py` and `crit3/write_crit.py` build the critique bundles and
  records (`crit2/pre.txt` is Sol's launcher preamble).
- `common-rules.md` holds the row rules, the close-out and §5's builder
  rules; `brief-1070.md`, `brief-1071.md`, `brief-1045.md`,
  `brief-1073.md` and `brief-1024-s2.md`, `brief-1024-s3.md` are this
  session's build briefs.
- Under `sit/`: `scope.py` (drifted and Drafted rows; it lists accepted-cell
  drift only, so add link-only rows from the slice records), `mkspec.py
  <out> amendment:ID,... first-acceptance:ID,...`, `prepare_sit.py <spec>
  [--bind]` (a dry compose needs an existing WI id in the spec),
  `preface-1074-src.md`, `record_sit.py <spec> <verdict> write|record|act
  [ids]`, `flip.py`, `close_1074.py`, `deliverable-1074.md`.

Each is small enough to rebuild from §4, §6 and §3.7 if lost.

**The job:** take each drillable work item through scope critique, build,
review and merge into `refactor_again`, running items in parallel worktrees
where they do not collide. Reviews: code by OpenAI Sol at low effort; prose
and documentation by Sol at low effort **and** Gemini Neon at low effort
through the Antigravity CLI (`agy`) (operator, 2026-11-29; it replaced
Gemini Hydrogen, which had replaced Gemini Argon through opencode-go);
adjudication sittings by Gemini Neon at high effort through `agy`
(operator, 2026-11-21; §6).

## 1. State at hand-off

- Trunk `refactor_again` at this hand-off's latest commit (§10's last
  line), tree clean. It is ahead of the remote; pushing is the operator's
  (`push = "operator"`).
- Merged: wave A, WI-1013 (`efafa872f`), WI-1014 (`2ea2fd150`) and WI-1017
  (`fd3ece15d`); wave B, WI-1019 (`da78f85ee`); beside F-1, WI-1036
  (`a0ca15d3f`) and WI-1037 (`b62079378`); F-1, WI-1021 (`147fed185`, regen
  `ed671a026`); beside F-2, WI-1044 (`e17c677f9`), WI-1043 (`7371f0cf6`),
  WI-1041 (`8b50e28c1`), WI-1046 (`e29eb9d30`) and WI-1040 (`2a57861ec`);
  F-2, WI-1022 (`b2b0d9476`, regen `24656b1de`); after F-2, WI-1042
  (`abb00a88d`) and WI-1048 (`0f670626a`, regen `22a9a9369`); F-3, WI-1023
  (`4335c1a4d`, regen `d31ddce0c`); after F-3, WI-1050 (`9ce559b84`,
  regen `867d6361e`); WI-1038
  cancelled, superseded by WI-1048. On trunk, not merged branches: OI-79
  closed (`6eff30f85`); WI-1049, the second sitting (filed `d5cb62675`,
  verdict `7598caf5e`, revert `0333b64f0`, acts `4e3e28a2f` and
  `55e40f407`); WI-1047 cancelled, superseded by WI-1049; WI-1055, the
  third sitting (filed `982063eef`, verdict `0c5440672`, revert
  `7b342d8b9`, acts `b86518820` and `fe8db46b2`); WI-1050 to WI-1054 and
  WI-1056 filed. Open drill worktree: F-3's (§0). Suites:
  after wave A on `361270a84`, `8264 passed, 31 skipped`; after wave B on
  `224ff2c68`, `8264 passed, 31 skipped`; smoke after WI-1048 on
  `73aa095ce`, `3717 passed, 3 skipped`; after F-3 on `dc907c4c6`,
  `8282 passed, 31 skipped` (32:10). The next unfiltered suite runs when F
  closes (§3.4), or sooner when a smoke red points wider.
- Third session (2026-11-22 to 23): WI-1056 (`db6f47649`), WI-1051
  (`fb782bbc5`), WI-1052 (`4e2ad727a`), WI-1053 (`4cb091e79`) and WI-1054
  (`b486b1ea1`) merged. The smoke membership was re-stamped 3740 -> 3890
  (`ff5b15e4a`). WI-1057, the fourth sitting: filed `ca5a7d9dc`, verdict
  `c8d0a4453`, acts `e9f6362cc` and `072f93670`, closed `a6d447b76`. Smoke
  on trunk after WI-1056: `3749 passed, 3 skipped`. No drill worktree is
  open.
- Acts owed: none on the spine since the sixth sitting's act
  (`43f711b6d`). `docs/ratify/CURRENT.md` reads that no spine row differs
  from its recorded copy and none awaits a first acceptance. IF-312 and
  CMP-006 still drift in their off-spine registries, and IF-296 and IF-308
  are `Drafted` interface rows (no sitting has been shown an off-spine
  row).
- The operator pushed trunk through `80d64a5f3` (2026-11-23); later pushes
  stay the operator's. OI-79 is closed
  (operator, 2026-11-22): its remote-ref delete is done (`git ls-remote
  origin`: no `wi508-architectural-remap-HELD-for-owner-verdict` branch; the
  tag `wi508-record-2026-08-30` at `fa3c99c4` is there), and its row's
  `follow_up` cell records it.

## 2. The queue

Rewritten 2026-11-29 (twelfth session) from the consistency check of
§3.8, which read every queued spec against what F-1 to F-5 built. No row is
deprecated; the notes say what is stale in each spec.

| Item | What | State | Notes (2026-11-29) |
|---|---|---|---|
| WI-1025 (F-5) | One home per contract: slices 3 to 5 | Closed 2026-12-01 (thirteenth session); its five returned rows are WI-1102's | Slice 4 takes §3.8's findings 2, 10(a) and 15; slice 3's ruling refuses IF-089's "does no I/O" (finding 32: false, `analyze` reads retired cells from the root) |
| WI-1119 | SR-252 and its returned rows answer the thirty-first sitting | Filed 2026-12-07, not critiqued; **next** (`priority = 9`) | Then one sitting accepts SR-252's chain and takes the five waiting flips |
| WI-1112 | The trajectory check's history walk cached, the inventory scanned once (test-tiers B2) | Merged 2026-12-06 (`c6c0e0fb1`), sat (WI-1116) | About 26 s per commit, from 64 to 96 s |
| WI-1111 | The kit ships the iterate checks, the canary set and the landing run; this repo runs on them (test-tiers B1) | Landed 2026-12-07 (`67bd7be36`), sat (WI-1118, partly returned to WI-1119) | The operator's D6 and D7 of 2026-11-11 |
| WI-1113 | This repo's tiers onto the template's opt-in smoke marks (test-tiers B3) | Filed and critiqued 2026-12-06; WI-1111 met; after WI-1119 (`priority = 8`) | Retires `SLOW_MODULES`, `[smoke-budget]`, the budget step |
| WI-1114 | SR-139's acceptance criteria to the code: the top dial holds the terminal rung | Merged 2026-12-06 (`3446971b7`), sat (WI-1117) | From WI-1104's review |
| WI-1039 | The smoke tier back under its CPU budget | Merged 2026-12-06 (`5d7a48dfb`) | Its figures are stale (the tier now reads 840 to 895 CPU s against 540, 4,179 tests); it measures before it moves, so it stands. Lands before WI-1032, which moves `[smoke-budget]` |
| WI-1026 (F-6) | `Consumes:` and `Requests:` tags; side-by-side hand-over | Critiqued 2026-11-21; F-5 closed; next F row | §3.6's third question ruled 2026-12-01: tags only, as filed. Its data: 103 `call` rows today (F-2 kept 79 crossing rows and 25 internal ones), against 136 rows on other channels |
| WI-1028 (F-8) | No code in requirement text; rows rewritten in place | Critiqued; needs F-3, F-5 | Its measure is stale: a rough pattern now finds code-like tokens in 130 of 382 LLRs (222 of 347 at filing). It excludes test cases, so drifted case text has no home (§3.8, R6) |
| WI-1029 (F-9) | The briefs' derived component context | Critiqued; needs F-4, F-5, F-7 | Consistent: every template, reader and walk it names exists |
| WI-1030 (F-10) | Checks A and C; the audit's `arch` and `hats` parts | Critiqued; needs F-1, F-4, F-5 | Check A's `dimensions` half has no input: no LLR carries `dimensions` or `out_of_domain` (0 of 382), and the operator's later call on them (§0 step 6) is open. At its launch, check A judges forms and reads `dimensions` where present |
| WI-1016 | A switch for the implementation layer | Not critiqued | Context stale against F: it describes the LLR module-to-component join, the CodeSymbol check and WI-1015, all gone. `needs` lists only WI-1021 and WI-1023, but §3.3 N7 puts it after F, and with the layer off F-5's hand-over and F-6's tags must switch off too. No `planmode`. Refresh at its critique |
| WI-1018 | Stale row text filed as work; the first set amended | Not critiqued; needs F-8 | All five remaining cases still stale (B2 LLR-150, B3 LLR-123, B4 LLR-362, B6 LLR-153, B9 LLR-172 and TC-166). F-8 scrubs their code names, not their stale meaning. Takes §3.8's findings 1, 19 and 20 |
| WI-1031 to WI-1033, WI-1035 | The configuration fold and the `[review]` section | Not critiqued (§3.3 N2) | Not touched by F. WI-1031 takes §3.8's finding 6. WI-1034 is folded into WI-1032 and WI-1033, and WI-1033 declares the drill's own reviewer routes (operator, 2026-11-29, §3.8) |
| WI-1012 | The light-spine variant | Waits on HomeHub's adoption | Same axis as WI-1016 |

Done in wave A: WI-1013, WI-1014 and WI-1017; in wave B: WI-1019; beside
F-1: WI-1036 and WI-1037; beside F-2: WI-1044, WI-1043, WI-1041, WI-1046
and WI-1040; after F-2: WI-1042 and WI-1048, and the second sitting
WI-1049; F-3 (WI-1023); after F-3: WI-1050 and the third sitting WI-1055; then WI-1056, WI-1051
to WI-1054 and the fourth sitting WI-1057; in the fourth session WI-1058,
WI-1059, WI-1062 and the sittings WI-1061 and WI-1063 (§10). In the sixth and seventh: WI-1064 to WI-1071 and the sittings WI-1066, WI-1068 and WI-1074. Cancelled: WI-1038, superseded by WI-1048's TC-475; WI-1047,
superseded by WI-1049.
Closed by §3.3:
WI-1015 restructured into F's rows (N1), WI-1020 cancelled (N5).

Not drillable: WI-827 (the operator's signature on SN-029's amendment),
WI-998 (waits for a decomposition round to supply its sample), WI-1012 (waits
on HomeHub's adoption), and the five Blocked rows the open items hold
(`docs/status.md` "Blocked"): WI-684 (OI-98), WI-795 (OI-105, and WI-820,
deferred), WI-908 (OI-122), WI-910 (OI-124) and WI-964 (OI-123). None is touched by F. Two facts from the check:
WI-827's "byte-exact" replacement cells predate the vocabulary move (they say
"human" and "owner" where the live SN-029 says "operator"), so they no longer
match the row, though both sentences they delete are still live; the
attended session that drafts the text (OI-121) re-drafts them on today's
text. TC-036's `inputs` still omit `RESYNC_PACK.md` (WI-684's folded
finding).

**Why the waves.** WI-1015 and WI-1016 both rework `trace.py`, the
architecture checks and the interface registry, so they run one after the
other. WI-1019 (registry text) and WI-1020 (one recipe) share no file with
WI-1015 beyond the registries, where distinct rows merge, so they may run
beside it once critiqued. WI-1018 amends LLR text WI-1015 may clear, so it
waits. Wave A's merges showed the shared files: `RESYNC_PACK.md` (keep every
entry) and `byte-budget-guard`'s stamps (§9).

## 3. Stop and ask the operator

### 3.1 The questions this stop holds (answer in place)

Write each answer after its **Answer:** line. A question left blank takes
its recommendation only where it says so.

**Q1. Variant F, before WI-1015 builds.** The review-churn plan's pointer
rules (`docs/plans/2026-10-11-review-churn/pointer-rules.md`; page
https://claude.ai/artifact/VYzwf3J1WYcFJpvZCjRdt5) are ruled in full and not
built: LLRs lose `module`, `code_symbol` and their component cell, an
interface's owner becomes a component id, code files declare `Component:`,
consumers and requestors hand over to role-typed citations in code, and an
interface's test coverage comes through the LLR or SR that `constrains` it
(OI-43's direct IF→TC check stays until that link is populated). Its build
is the plan's phase 3, a multi-lane program (item 5's schema removal, item
11's migration, item 12's checks) with no rows filed.

WI-1015's critique (`docs/reviews/2026-11-21-scope-critiques/WI-1015.md`,
Sol, six MAJORs) asks for this choice first (its S5/S6 finding). Each
Done-when item against F:

| WI-1015 item | Under F |
|---|---|
| 1. A cross-component import is covered only by a `call` row owned by the imported module naming the importer as a requestor | The rule survives; its cells move (owner a component id, the requestor a citation in code), so F's migration rebinds the check |
| 2. Overlap: 32 modules in several components silence the rule on 63 edges | Dissolves: a `Component:` header gives each file one component |
| 3. Each declared requestor imports the owner | Retired as stated: requestors become role-typed citations in code, and F's hand-over checks a citation against the row, not that the citing file imports the owner. Holding imports to citations under F would be new work there |
| 4. Each `name(args)` in a `data` cell matches the owner's code | Retired as stated: F's call form is "typed, no symbol names", and F's hand-over compares the row's form with the code's `Contract IF-NNN:` body exactly, which replaces it |
| 5. Each LLR CodeSymbol resolves in its Module | Retired with the cells |
| 6. Each interface row is verified by a TC or names its covering parent in `verified_by` (125 uncovered) | Survives as a goal; F's `constrains` link replaces `verified_by` as the carrier |

- (a) File the phase-3 rows and build F first, then WI-1015 and WI-1016 on
  it. WI-1015's loopholes stay open until then.
- (b) Build WI-1015 narrowed to what survives F, items 1, 2 and 6, and drop
  items 3, 4 and 5; WI-1016 builds on today's shape. Item 4 is dropped by
  default, since F retires symbol-named forms; say "(b) with item 4" to
  keep a check on today's nine stale signatures until F lands.

*Recommendation: (b), without item 4.* The cover loophole is open today,
F's build has no rows yet, and items 1, 2 and 6 state rules F keeps, so only
their cell bindings move in F's migration.

**Answer:** Option (a), focus on transition to F first.

**Q2. If (b): how the overlap closes (item 2).**
- Re-tag: each of the 32 modules gets one component, by editing LLR
  `component` cells. Most are `Accepted`, so they drift and owe your
  re-accept; the choices carry into F's `Component:` headers later.
- Overlap as a crossing: the check treats a multi-component module's edges
  as crossings. No accepted row changes, but up to 63 edges each need a
  `call` row or a showing that they sit inside one component.

*Recommendation: re-tag.* F has already ruled one component per file, and
re-tagging answers the question F's migration will ask.

**Answer:** Not applicable, option (Q1(a) was selected)

**Q3. WI-1015's other findings.** The coordinator's proposed dispositions,
applied on resume unless overruled here:
- S1 (landable deliverables bundled): under (b), WI-1015 keeps the
  cross-component rule (items 1 and 2, and 4 if Q1 keeps it), cover first; item 6
  splits into its own row, filed on trunk, since it is independent, touches
  125 rows, and its carrier is the cell F replaces. Under (a), the rows
  follow F's.
- S2 (`## Trust` owed): rejected. The checks are trace findings over the
  registries and the code, warn-first then failing `--strict` like their
  siblings; no file gains authority over a hold, an act or a gate, and no
  sibling check carries a Trust section.
- S3 (no closed grammar for signatures and CodeSymbol cells): under (b)
  without item 4 it falls away with items 4 and 5. With item 4 kept, it is
  adopted: the plan names the accepted signature forms, and anything else is
  a finding (deny by default), bounded to rows a supported route writes.
  Under (a), F's typed forms carry their own grammar.
- S4: `planmode = "single"`.

**Answer:** What are the questions here?

**Q4. WI-1013's reconciliation: confirm or overrule.** Review found that
PROCESS.md §6 and the `coordinator-cycle` skill still sent the conduct of a
run to the decisions record: dismissals, dispute rulings, failed
commit-check rounds, a same-family reviewer substitution. The coordinator
ruled it in scope, since no code reads those entries and no cited ruling
names the record as their carrier. Dismissals, re-grades, dispute rulings
and the convergence map now go in the commit message answering the review
(not the log fragment, which the convergence reviewer reads, so it would see
earlier verdicts); reviewer substitutions, failed commit-check rounds and a
lane keeping an older order go in the commits and the log fragment. A ruling
that selects a design no spine row states still goes in the record. To match, SR-233's acceptance criteria, LLR-311 and TC-332
lost the clause "and in the delegated-decisions record too, when the run
keeps one" (text only; all stay `Accepted` and drift). Overruling means
reverting those lines and the three amendments.

*Recommendation: confirm.*

**Answer:** Confirm

**Q5. The acts owed (none taken).** The drift and drafts wave A left,
`docs/ratify/CURRENT.md` (text committed before any act):
- SR-168: LLR-393, LLR-394, TC-455 and TC-456 `Drafted` (WI-1014), and
  IF-325 `Drafted`, off-spine;
- SR-225: LLR-283 and TC-293 amended (WI-1013);
- SR-233: SR-233, LLR-311 and TC-332 amended (WI-1013, Q4).

The dial (`operator_accepts_through`) releases all three chains to
automated adjudication, so the brief lists none under your own acts. SR-233
is an accepted SR whose acceptance criteria changed to follow your
2026-11-20 rule. Do you want to take SR-233's chain yourself, or leave all
three to an adjudication sitting?

**Answer:** Leave all three to adjudication, for reference I have spot checked SR-233 and the spirit of the requirement is acceptable.

**Q6. WI-1020: keep or cancel?** The coordinator's recipe "Brief Terra to
amend an accepted row by addition" only ever appends text to an accepted
row, which guards against losing an obligation but makes rows grow. WI-1020
would have that recipe name PROCESS.md §5's re-cut (retire the row and mint
its replacements, under acceptance) as the alternative when the row no
longer fits the design, keeping addition for a row that still fits. One case
stands behind it, out of WI-1017's sample of 92 decisions entries and 136
review verdicts: a review finding (wi-977, 008 F6) that LLR-149 repeats a
sentence after add-only amendments.

*Recommendation: keep it at P4.* It changes one recipe's text, and §5 now
states the re-cut it would point at.

**Answer:** This probably needs more discussion.  The targetting LLM to run prose through and spine authoring would just be configurable, I wouldn't expect a skill to be touched.

**Q7. Argon.** Gemini Argon timed out at 900 seconds on every run of this
sitting that got as far as reviewing: the scope critiques of WI-1013 and
WI-1014, and the WI-1013 branch review. It had stalled twice the same way on
this hand-off's own review. The coordinator then stopped trying it, so every
wave-A critique and review was Sol alone. Keep trying it once per
item (a timeout costs 15 minutes, in the background), or drop it from the
drill until opencode-go works?

**Answer:** Instead of passing via std-in (my interpretation), can we save it to a file and just ask opencode-go argon to reference that file as a prompt?  Would that help?

### 3.2 Standing stop rules

- **Variant F, before WI-1015 builds:** §3.1 Q1.
- **Any acceptance.** New rows are `Drafted`; an amended `Accepted` row keeps
  its status and shows as drift. Never flip a status to `Accepted`, never run
  `intake.py snapshot`. At the end, list what owes an act (`docs/open-items.html`
  §2) for the operator. An amendment's text is committed before its act
  (the `text-then-act` hook check).
- **A finding that would reverse an operator ruling.** Rulings are in each
  spec's Context ("operator, 2026-11-2x"), HANDOFF §12.2 of the test-tiers
  plan, and the review-churn plan.
- **Anything irreversible or outward:** a push, deleting a ref, a release.

### 3.3 The second round, raised by Q1(a) (answered 2026-11-21)

The coordinator's clarifications: Q3 lapses under (a) (WI-1015 is re-cut
onto F, and F's rows get their own critiques). Q6's row changes the method
of one recipe line, not the model; the model is already a roster setting
(`codex_call.py AUTHOR` reads `OPENAI-TERRA`, `--route` picks another), but
the coordinator-cycle skill names "Terra" where it means the author role.
Q7: the prompts went in as one command-line argument, not stdin; a prompt
file read by reference was never tried, and works (§6).

- **N1. WI-1015 under (a).** Items 3 to 5 retire with F's cells, item 2
  dissolves with the `Component:` headers, item 6 is F's every-IF-reached
  rule and item 1 belongs with F's `call`-row work. *Answer:* fold items 1
  and 6 into those F rows; WI-1015 is restructured into them.
- **N2. F only, or all of phase 3?** *Answer (operator):* "There is no reason
  the resync needs to be in a single entry. You can focus on building F only,
  but do the other items still have work items in the queue so they aren't
  lost?" They had none: item 10 steps 3 to 6, item 4's `[review]` section
  and item 2's history-reader audit are filed as WI-1031 to WI-1036, not
  drilled. The authority vocabulary's renames are not filed: the 2026-11
  vocabulary work already renamed those settings (`operator_accepts_through`,
  `push = "operator"`), superseding the plan's spelling. F ships its own
  RESYNC entry.
- **N3. One component per file.** 34 files have LLRs tagged in more than one
  component today. *Answer (operator):* "I would still expect a file is
  generally ascribed to a single component except for cases like reuse /
  configuration." The nuance: the overlap comes from tagging each LLR, not
  the file; most files have a clear majority (`trace.py` 25 to 1), and under
  F a minority LLR is placed through the interface it constrains. Reuse
  keeps one owner: a shared-kernel file (`docs/kernel-modules-allow`) is
  owned by CMP-006 and imported across components without a seam.
  Configuration keeps one owner: other components read it through a `file`
  interface. The real calls are the near-even splits (`check.py`,
  `acceptance_record.py`, and five files at 1 to 1); a file doing two
  components' work is evidence about the partition (OI-14), filed, not split
  inline. F-1 proposes the table, review checks it, and the operator rules
  before F-1 merges.
- **N4. The acts F creates.** *Answer:* as recommended: the batch act
  ("trace cells removed, requirement text unchanged") is the operator's
  ruling, recorded once; every other act goes to adjudication, and the drill
  lists what is owed. A sitting after F-8's text migration.
- **N5. WI-1020.** *Answer:* cancel it; F-8 states its own amendment rule
  (it rewrites accepted text in place to remove code names, which the
  add-only recipe forbids); file a row for the skill to name the author role,
  not a model (WI-1037).
- **N6. One stop after filing.** *Answer:* yes. F's rows are filed and
  critiqued on trunk, then the drill stops for the operator to see the cut.
- **N7. WI-1018 after F-8, WI-1016 after F.** Left blank; the recommendation
  stands.

### 3.4 The F stop (N6): the cut, for the operator (answer in place)

Each row's spec is in `docs/work/queued/`, and its critique with the
coordinator's dispositions is in `docs/reviews/2026-11-21-scope-critiques/`.

| Row | What | Needs |
|---|---|---|
| WI-1021 (F-1) | `Component:` headers; membership read from them; the one-component table held for the operator's ruling before merge (N3) | — |
| WI-1022 (F-2) | Interface owner and sides become component ids or `external:` parties; one body per interface; the cover rule on components (WI-1015 item 1); `call` rows classified, internal ones retired | 1021 |
| WI-1023 (F-3) | LLR `module`, `code_symbol` and `component` removed; undeclared keys refused; the `Implements:` index; derived placement; SR-180's chain retired with successors; the migrator; the batch act held for the operator (N4) | 1021, 1022 |
| WI-1024 (F-4) | `constrains`, `dimensions` and `out_of_domain` cells; every interface reaches an executable test (WI-1015 item 6); OI-43's check retired | 1023 |
| WI-1027 (F-7) | The parent-LLR link and one tree walk for every SR-to-LLR reader | 1023 |
| WI-1025 (F-5) | One home per contract: the effective-contract reader, the hand-over check, bodies cut to their form | 1024 |
| WI-1026 (F-6) | `Consumes:` and `Requests:` tags in code; sides hand over side by side | 1025 |
| WI-1028 (F-8) | No code in requirement text: the commit check, the `boundary` class, rows rewritten in place (WI-1018's cases) | 1023, 1025 |
| WI-1030 (F-10) | Item 12's builds: checks A and C, `run.cmd audit`'s `arch` and `hats` parts | 1021, 1024, 1025 |
| WI-1029 (F-9) | The build brief's derived component context | 1024, 1025, 1027 |

**S1. Approve the cut and its order?** *Recommendation:* approve. F lands
one row at a time; F-1 starts alone, since every other row needs it.

**Answer:** Approve

**S2. WI-1023 mints one SR.** The plan retires SR-180's chain and states its
discharge rule again under new ids, so F-3 needs one SR beside its LLRs and
TCs, against §8's "no SR expected". *Recommendation:* allow one SR in
WI-1023's range.

**Answer:** Yes that's fine

**S3. Work beside F-1.** Only WI-1021 can build at first. WI-1036 (audit
the scripts that read git history; research, no code) and WI-1037 (the
skill names roles, not models; text) share no file with F-1. *Recommendation:*
critique both and build them beside F-1.

**Answer:** Yes that's fine

**S4. WI-1035's two questions, for when it comes up (not blocking).** This
repo has `review_rounds = 1` while the coordinator runs two reviewers; the
draft keeps 1 as `full_reviewers` and leaves a change to you. And WI-802, a
draft row, also proposes a `[review]` section for a different purpose; the
spec says whichever lands second renames.

**Answer:** I don't have a strong opinion on either of the questions implied here, is there any historical evidence pushing one way or the other?

*The coordinator's finding (2026-11-21), applied to WI-1035:* the history
settles both. (a) The operator ruled `full_reviewers = 2` (review-churn
plan, item 4, confirmed in revision 35), and this drill already runs two
reviewers; `review_rounds = 1` predates that ruling and only the managed
loop reads it. This repo takes 2; an adopter keeps its own value. (b) WI-802
configures its session family under `[sessions.review]`, a different table
from `[review]`, so no rename is owed.

**The suite during F (operator, 2026-11-21).** The operator asked why the
suite runs so long at each landing; it runs once per batch (the 2026-11-19
option 3), measured 26 to 35 minutes, while the per-commit bar is the smoke
tier. Agreed for F: each landing runs the smoke tier on the merged trunk;
the unfiltered suite runs after WI-1023 (F-3, the widest change) and when F
closes, or sooner when a smoke red points wider. The smoke tier has grown
past its CPU budget (WI-1019's run: 1,014.6 CPU seconds against 540; 351 s
wall against about 55 s when stamped), so a re-tier row is filed: WI-1039.

### 3.5 F-1's one-component table, for the operator's ruling (§3.3 N3)

WI-1021 is built on `maint/wi-1021` (`fa057410d`) and waits for this ruling
before its review and merge. The table, with each file's LLR tags and the
reason for each pick: `docs/plans/WI-1021/component-table.md` on that
branch (`git show maint/wi-1021:docs/plans/WI-1021/component-table.md`).

**R1. The eight near-even files** (the leading component holds under two
thirds of the tags): `acceptance_record` CMP-006, `check` CMP-007,
`gen_open_items` CMP-009, `census` CMP-008, `check_doc_refs` CMP-007,
`held_status` CMP-006, `id_carrier` CMP-006, `kitlib/authority` CMP-006.
Each pick follows the file's stated job; the picks create three new
crossings, each now covered by an interface row. *Recommendation:* accept.

**Answer:** Accept, as recommended (operator, 2026-11-21, given in the
coordinator's session; recorded by the coordinator).

**R2. Two files doing two components' work.** `acceptance_record.py` holds
the spine's two-tree comparison (CMP-006) and five coordinator landing rules
on top of it (CMP-008). `check_doc_refs.py` holds a prose lint (CMP-007) and
the symbol-binding oracle that discharges a design row (CMP-006), which
WI-1023 retires. *Recommendation:* file a row to move `acceptance_record`'s
landing rules into a CMP-008 module behind an interface; no row for
`check_doc_refs` until WI-1023 lands, since the oracle's spine role goes
with it.

**Answer:** As recommended (operator, 2026-11-21). Filed as WI-1045;
`check_doc_refs` is looked at again when WI-1023 lands.

**R3. Three picks against the tag majority.** `hooks/pre-commit` CMP-007
(CMP-007's row names it and its interface carries CMP-007; its CMP-008 tags
are lane rules it runs as steps); `kitlib/config` and `kitlib/git` CMP-006
(the shared-kernel rule). *Recommendation:* accept.

**Answer:** Accept, as recommended (operator, 2026-11-21).

**R4. 22 in-scope files no LLR names.** Launchers and setup scripts CMP-009
(`check.{ps1,sh}` CMP-007); registries CMP-006; configuration files to the
component that mainly reads them (`process.toml`, `agents.toml`,
`agents-enabled`, `status.md` CMP-008; `stack.ini`, `coverage-floors`,
`declared-absences`, `pre-push` CMP-007; `runtime-flows.md` CMP-009).
*Recommendation:* accept.

**Answer:** Accept, as recommended (operator, 2026-11-21). The ruling is
recorded in WI-1021's Context on its branch.

### 3.6 Raised by a review of this hand-off (answer in place)

The operator brought a Gemini review of this hand-off and the F rows
(2026-11-21). The coordinator checked each point against the code; the
stale sections it found are fixed in place (§10). Three are the operator's
to decide. None blocks F-1 or F-2.

**G1. An adjudication sitting before F-3's batch act.** N4 schedules one
sitting, after F-8's text migration. But an acceptance act is refused while
any row of a registry it copies has accepted text drifted from its recorded
copy, unless the act itself blesses that row (`baseline_snapshot`, SR-207).
F-3's batch act copies the design and test-case registries, which already
carry drift (LLR-283, LLR-311, TC-293 and TC-332 from wave A, §3.1 Q5), and
F-1 and F-2 add more (F-1: LLR-373, LLR-067, LLR-199 and four TCs). Naming
those rows in the act's `--reaccepts` would bless text no sitting has read,
so the batch act cannot run until a sitting clears the drift.
*Recommendation:* one automated adjudication sitting after F-2 merges and
before F-3's batch act, beside the one after F-8. It also clears
`docs/ratify/CURRENT.md` and lets WI-1038 start.

**Answer:** Yes, run through antigravity cli (agy) model neon high.

**G2. F-4 (WI-1024): how strict are `dimensions` and `out_of_domain`?** The
review-churn plan's revision 20 made an LLR's `dimensions` cell the one
home of a behaviour's input set. Requiring both cells on every LLR that
`constrains` an interface came later, from Sol's scope critique of WI-1024,
which the coordinator adopted. The `gen_cases` grammar has ranges, sets and
booleans only; the plan counted 68 of 243 interface `data` cells as
alphabet-shaped, and most `file`, `stdout`, `bytes` and `git` interfaces
carry a schema or a document. About 197 interfaces need a constraining LLR.
- (a) As filed: both cells required; a missing one fails `--strict`.
- (b) Warn-first: a missing cell is reported but does not fail `--strict`;
  strictness is decided once population shows how many interfaces the
  grammar fits.

*Recommendation: (b).* It keeps the revision 20 ruling and defers only the
critique's addition until there is evidence.

**Answer:** b, this was already noted before though to go with route b and not follow the original filing, was this lost somewhere along the way?

*Coordinator (2026-11-21):* the operator had agreed to warn-first in the
coordinator's session, and the coordinator filed it here as a question
instead of recording it as a ruling; no earlier file held it. Applied:
WI-1024's Context records the ruling, and its Done-when makes a missing
companion cell a warning, with the Deliverable counting the cells by
interface channel for the later strictness call.

**G3. F-6 (WI-1026): role tags, or imports?** Revision 35 ruled that an
interface's consumers and requestors are generated from code once code
exists; revision 36, that each side hands over on its own. WI-1026 reads
them from `Consumes:` and `Requests:` header tags. No record weighs
inferring them from imports instead, and with WI-1015's item 3 retired
(§3.1 Q1) nothing checks that a `Requests:` tag matches an import. Of the
222 live interfaces with a local consumer or requestor, 133 are `call` rows,
which imports show; the other 89 are file reads, exit codes, CLI calls,
stdout and the environment, which imports do not show. An import also names
a file, not which of its interfaces, since a contract body sits in the
owner's module docstring.
- (a) As filed: tags for every channel.
- (b) Hybrid: cross-component `call` requestors read from imports and
  `Component:` headers; tags only for the other channels.
- (c) Tags as filed, plus a check that a `Requests:` tag's file imports the
  owner.

*Recommendation:* decide before WI-1026 is claimed, once F-2 shows how many
`call` rows survive as crossings. WI-1026 is late in F's order and nothing
before it depends on it.

**Answer:** Agreed, will wait.

**Answer (2026-12-01, given in the coordinator's session): (a), tags only,
as filed.** The operator asked first whether an import check is valid, and
whether an interface published for an external user would fail it. The
coordinator's answer, which the operator took: an import check can judge
only `call` rows between two local components (imports show none of the
136 rows on other channels), it misfires where a function is handed in as
an argument, and it would have to skip `external:`-owned rows (nothing local
to import); an interface an external party consumes has no file and no tag
here, so no check reaches it. Tags-only was filed because §3.1 Q1(a)
retired WI-1015's item 3, not because of external users. F-6's "cover at
the file" already refuses a cross-component import whose file lacks the
`Requests` tag; option (c) would only add the reverse (a leftover tag), which
the "losing a citation" rule largely covers. Recorded in WI-1026's Context.

### 3.7 The adjudication sitting (§3.6's first question): how it runs

The operator ruled the sitting: after F-2 merges, before F-3's batch act,
on Gemini Neon through `agy` at high effort. The kit has no supported way
to launch that model there. `coordinator_adjudicate.py` needs a claimed lane
and an adjudicator route enabled in `docs/agents.toml` and
`docs/agents-enabled`, and neither file has an `agy` or Gemini entry. Adding
one is a consent change, which is the operator's. So the coordinator runs
the kit's own pieces by hand on trunk, and only the launch differs:

1. File an adjudication row (`safety_class = "adjudication"`,
   `brief = "combined"`, `adjudicates` naming each drifted row as
   `amendment:` and each Drafted SR, LLR or TC as `first-acceptance:`),
   with `trace.py --bump-ids`, as WI-681 did.
2. Compose the brief with `scripts/coordinator/compose_lane.py` (it calls
   `adjudicate_brief.compose`), and bind the request with
   `adjudicate_brief.bind_pending(..., exclusive=True)`, as the entry point
   does.
3. Run Neon on one self-contained bundle, by file reference from the
   scratchpad, in plan mode: one session, never fanned out (PROCESS.md
   §6). Its reply is the verdict file, kept as returned; `verdict_refusal`
   must pass, and the binding records the outcome.
4. Take the act `adjudicate_act.compose_act` derives from the verdict: the
   re-acceptances in one commit (`intake.py snapshot --reaccepts`), then the
   first acceptances' flips with `--accepts` in the next. Only CLARITY and
   `MEANING+BLESS` amendments and ACCEPT rows are taken; MEANING and RETURN
   rows stay owed, and their follow-up is filed.

What it cannot accept: the first-acceptance brief covers SR, LLR and TC rows
only, so Drafted interface rows (IF-325, IF-326, and any F-2 adds) stay
Drafted. Drafted rows do not block F-3's batch act; drifted ones do. The
commits record the launch by hand and the hand-written binding.

To overrule: say so here before the sitting. The alternative is to register
an `agy` route and run the sitting from a claimed lane.

### 3.8 The queue's consistency check (2026-11-29, twelfth session)

The operator asked for a consistency and consolidation check on the
remaining queue, in case the redesign had made rows obsolete. The
coordinator read every queued spec against trunk `89d0228ab` (§2 holds the
per-row result), and a read-only sub-agent checked the 38 findings this
hand-off carried as "not filed" (§0's lists and WI-1018's cases) against
the code, the coordinator spot-checking three. **No queued row is obsolete,
and no finding is obsolete either:** 33 still hold, two of IF-001's nine
stale contracts are fixed (IF-031, IF-034), the other seven are fixed on
slice 3's branch, and one is unclear (the staged mirror check, §9; it needs
a merge to show).

The findings, numbered as the sweep numbered them (its full table is in
the twelfth session's scratchpad, `queue-check-sweep.md`), go to homes as
follows.

**Into rows already queued** (no new row; each row's builder is told):
- WI-1025, slice 4: 2 (a scoped `--regen-forms`), 10(a) (IF-248's "or with
  no last use"), 15 (IF-247 could constrain LLR-270). Slice 3's ruling: 32
  (IF-089's "does no I/O" is false).
- WI-1018 (stale row text): 1 (LLR-038's "printed on every run"), 19
  (IF-231's notes), 20 (LLR-338's "APPROVE").
- WI-1031 (the validated `process.toml`): 6 (a misplaced privacy key
  beside a legacy gate record answers "mixed").

**New rows the coordinator proposes** (R1 to R6; each takes a scope
critique before it builds):
- **R1, the commit hook's gaps:** 21, 26, 27. The hook runs neither
  `check_docs`, `check_trajectory --strict` nor `trace.py --strict`; three
  reds reached trunk unseen this way (§9). The row decides, per check,
  whether the hook runs it or the floor states why not.
- **R2, the acceptance briefs and acts:** 7 (a row with no Status is never
  marked as the question), 8 (the needs brief's stale "refused"), 22 (no
  report of waiting flips), 23 (a first-acceptance act does not check the
  text its verdict judged).
- **R3, the keep operation's code text and tests (CMP-008):** 9 (a failed
  record write leaves its temporary file), 10(b) and 10(c) (the
  keep-warmer's docstrings), 14 (one module tag makes three cases name 151
  tests), 16 (TC-341's tick), 13's test half.
- **R4, small hygiene:** 29 (`verdict_rulings` and `ARCHIVE_WORK_DIR`
  unused), 31 (an unused import), 30's code half (a short commit id in one
  fallback, a full one otherwise).
- **R5, clauses cut with nothing enforcing them:** 3 (no gate runs the stub
  detector), 4 (nothing stops a branch committing the status block), 5
  (the POSIX dev-setup calls git before finding it, a real defect). Each
  is enforced or stated as the project's own step.
- **R6, test-case text drifted from its tests:** 13's text (TC-322), 18
  (TC-080, TC-301), 30's text (TC-369), 33 (code names in TC-153, TC-160,
  TC-229, TC-246), TC-166 (WI-1018's B9; F-8 excludes test cases), and 11
  (LLR-271's eight undriven clauses: driven or cut, as F-5's slices did).

**Left unfiled, as already ruled or advisory:** 12 (SR-146's nine design
rows against an advisory seven; slice 3 adds none, since IF-075 goes to
LLR-565), 24 (LLR-369) and 28 (LLR-300), re-cut only if a sitting returns
them; 25 stays a §9 gotcha until a merge shows it.

**Consolidations proposed among the queued rows:**
- **Fold WI-1034 into WI-1032 and WI-1033.** Each lane amends the rows and
  live documents naming the file it deletes. As filed, once WI-1032 deletes
  `stack.ini`, every accepted row naming it is false until WI-1034 lands,
  and F-8 (which refuses a boundary file's name in an SR or IF row) takes
  the SR and IF half of WI-1034 anyway.
- **WI-1033 declares the drill's own reviewer routes.** The coordinator's
  routing (Sol for code; Neon low for prose; Neon high for sittings; Luna
  when Sol's usage is out) is declared nowhere the kit reads, which is why
  every sitting launches by hand (§3.7). WI-1033 makes the coordinator's
  role defaults come from the routes; declaring `agy` and opencode-go
  routes there would make that routing configuration, as the operator
  expected of the author model (§3.1 Q6). Registering a route is a consent
  change, so it is the operator's.
- **WI-1016 and WI-1018 are refreshed at their critiques** (§2's notes),
  with WI-1016's `needs` moved after F (§3.3 N7).

**Answer (R1 to R6 and the two consolidations):** given by the operator
in the coordinator's session on 2026-11-29, recorded by the coordinator:
- **R1 to R6: keep them in the hand-off.** No new rows for now; the six
  groups above stay here for a later pass, and the findings routed into
  queued rows (above) reach each row's builder through its brief or its
  critique.
- **WI-1034: fold it.** Done on trunk: WI-1034 is restructured into WI-1032
  and WI-1033 (`docs/archive/work/restructured/`), each of which now
  `supersedes` it, takes the `spine` safety class and amends the rows and
  live documents naming the file it deletes.
- **WI-1033's routes: yes.** WI-1033 now declares this repository's `agy`
  Neon low and Neon high routes and the opencode-go Luna route, maps each
  coordinator role to one, and delivers their briefs by file reference.

## 4. One work item, start to finish

Run the commands from the repository root with
`.venv/Scripts/python.exe` (the system Python is 3.8; the kit needs 3.11).
`<scratch>` is the session's scratchpad.

1. **Scope critique, on trunk, before any build.** Render the brief:
   `review_brief.py critique --wi WI-NNNN --rubric docs/rubrics/scope-critique.md --scratch <scratch> --out <scratch>/crit-NNNN.txt`.
   A scope critique judges prose, so both reviewers read it (§6). Save both
   verdicts, as returned, in `docs/reviews/2026-11-2X-scope-critiques/WI-NNNN.md`
   (the pattern of `docs/reviews/2026-11-19-scope-critiques/`). Apply the
   findings to the spec on trunk: settle open choices, add `planmode`, split
   where the critique shows independent deliverables (a split mints its new
   WI id on trunk; `trace.py --bump-ids`). Commit with hooks. Once a wave's
   critiques are all in, update §2's waves and §8's id ranges for any split
   rows on trunk before launching a builder.
2. **Build, in a worktree.**
   `git worktree add D:/ai-template-wt-wiNNNN -b maint/wi-NNNN refactor_again`.
   Worktrees go on D:, never under `C:\Projects` (VS Code's file watcher
   storms on bulk writes there), and never while a suite runs. The hook
   looks for `.venv/Scripts/python.exe` in the worktree and otherwise falls
   to the system 3.8 and refuses, so link trunk's venv in (it is ignored):
   `New-Item -ItemType Junction -Path D:\ai-template-wt-wiNNNN\.venv -Target C:\Projects\ai-template\.venv`.
   The builder is
   a fresh sub-agent given §5's rules, the spec path, its id ranges (§8) and
   the worktree path. With `planmode = "single"` it writes
   `docs/plans/WI-NNNN/plan.md` first.
3. **Close out on the branch, before the review,** so the review reads the
   closing prose too. The spec gets its `## Deliverable`, moves with
   `spec_move.py --root . docs/work/queued/WI-NNNN-<slug>.md docs/archive/work/complete/WI-NNNN-<slug>.md`,
   and the log fragment `docs/log.d/WI-NNNN-<slug>.md` opens with `## `.
4. **Review the branch** (the coordinator, never the builder).
   `review_brief.py review` refuses a maintenance branch, since it wants a
   lane claim under `docs/work/active/<branch>/`, so wave A built the brief
   by hand: a preamble (the reviewer's identity, read-only, answer from the
   diff, about 15 tool calls; for Sol the repository path and `git show
   <tip>:<path>`), the checks the kit's reviewer brief asks for (Done-when
   coverage, correctness confirmed by reading, failure classes and
   red-before tests, requirement rows against K1 to K3, one home per rule,
   the closing prose true to the diff, severity by reachability, one line
   per finding and the `VERDICT:` line), `docs/rubrics/kit-change-review.md`,
   the spec at the tip, and `git diff <merge-base> <tip>` with the generated
   files of §7.2 excluded. A narrow round prepends the round's findings and
   the coordinator's rulings to the same brief over the fix range. Code changes (scripts, tests) go to Sol. Prose and documentation changes
   (docs, skills, prompts, templates, registry text, RESYNC entries) go to Sol
   and Neon low. A branch with both: Sol reads the whole diff, Neon low the
   prose part. Fix findings on the branch, then record the reviewers, findings and
   fixes in the Deliverable and the log fragment. That record needs no
   further review; any other change made after the review gets a narrow
   re-review (`--scope narrow --findings <round file>`) before the merge.
5. **Merge** (§7), one branch at a time, never while the suite runs.
6. **After each wave:** each landing has already run the unfiltered suite
   once, on its staged merge, through the landing step (§7), so the wave
   owes fixes for anything red, a
   progress line in §10, and the merged worktrees removed. Unlink the venv
   junction first, `cmd /c rmdir D:\ai-template-wt-wiNNNN\.venv` (that
   removes the link only), or the recursive delete can follow it into
   trunk's venv; then `git worktree remove D:/ai-template-wt-wiNNNN` and
   `git branch -d maint/wi-NNNN`.

## 5. Builder rules (paste into each builder's brief)

1. Work only in your worktree, on `maint/wi-NNNN`. Never touch trunk or
   another worktree. Never push. Commit with hooks on; never `--no-verify`.
2. Read your spec and its `specref`, `CLAUDE.md` and the `session-protocol`
   skill. Build test-first: a failing test, then the code.
3. Mint ids only from the ranges in your brief, then run `trace.py --bump-ids`
   on your branch so no live id sits above its mark. Never use `--reserve-ids`.
   Need an id outside your ranges: stop and ask.
4. New spine rows are `Drafted`. Amending an `Accepted` row changes its text
   only. Never flip a status to `Accepted`, never run `intake.py snapshot`.
5. Before each commit, run the iterate checks,
   `.venv/Scripts/python.exe project-trajectory/scripts/run_menu.py iterate`
   (the strict lints, the tests your change names and the sixteen-node canary
   set; a change of records alone runs the lints alone), plus every test
   module that imports a module you changed (grep the importers;
   `trace.py --tests-for <module>` lists the spine-linked ones) and the
   whole-tree tests your change can reach (`test_import_layers`,
   `test_module_size_ratchet`, `test_dogfood_sync`). Do not run the
   unfiltered suite: the landing runs it. Quote the real summary lines.
6. Before a commit that changes what a generated view reads, run
   `trunk_step.py --root . --regen` so the hook's freshness steps pass.
7. A work-item title stays under 120 characters; a spec filename stem under 38.
8. Write scripts and multi-line files with the Write tool; Bash heredocs
   mangle tabs and CRLF.
9. If `$PYTEST_DEBUG_TEMPROOT` is set in your shell, run pytest under
   `env -u PYTEST_DEBUG_TEMPROOT`.
10. Never read `OPERATOR_SCRATCHPAD.md`.
11. Record a design call in `docs/decisions/maint-wi-NNNN.toml`
    (`project-trajectory/decisions.template.toml`) only when no spine row
    states what you chose and it is not about conducting the run: a reading
    of scope, or a design choice no LLR or interface states (the operator's
    rule behind WI-1013). Most branches need few or none.
12. Stop and report, rather than guess, when a call is the operator's, when
    the spec leaves something unsettled, or when a red is outside your scope.
13. End with: your commits, the tests you ran and their summaries, and
    anything left.

## 6. Reviewers

- **From 2026-12-08 (operator): prose on Hydrogen high, sittings on an
  independent Opus session.** Where this section says Neon low for prose,
  run `--model gemini-4-hydrogen-high` with the same bundle and command;
  where it says Neon high for a sitting, launch a fresh Claude Opus session
  that wrote none of the rows, handed only the composed adjudication brief.
- **Sol (code, and prose alongside Neon low):** from `<scratch>`, not the repo:
  `codex exec -c model_reasoning_effort=low --model gpt-6.1-sol --skip-git-repo-check -o <scratch>/sol-NNNN.md - < <scratch>/rev-NNNN.txt`.
  Several Sol runs may go at once.
- **Neon low (prose), through the Antigravity CLI (operator, 2026-11-29:
  "use neon low instead of hydrogen for reviews going forward").** Write
  one self-contained bundle into `<scratch>`: a first line saying it
  cannot read the repository and must make no tool call but reading this
  file, then the brief, the spec, its specref and the registry rows it
  names, or the diff. Run from `<scratch>`:
  `timeout 900 agy -p "Read the file bundle-NNNN.md in the current directory and carry out the review it contains. It is self-contained: make no tool call other than reading that one file. Give your verdict as your final message." --model gemini-4-neon-low --mode plan --print-timeout 880s > neonl-NNNN.md`.
  `--mode plan` keeps it from editing. Run one at a time until two at once
  are shown to work. **If it times out, skip it** (the operator's rule for
  Argon, 2026-11-21); note in the review record that Sol reviewed alone,
  and do not retry it in a loop.
- **Hydrogen (retired from the drill, 2026-11-29).** It ran the prose
  route from 2026-11-21 to the eleventh session (`gemini-4-hydrogen-low`,
  the same recipe); its reviews often returned only the `VERDICT:` line.
- **Argon (retired from the drill, 2026-11-21).** It ran through
  `opencode run -m opencode-go/gemini-4-argon --variant low` by the same file
  reference; it stalled at opencode's start-up on several runs, and the
  operator moved prose to Hydrogen.
- **Neon (adjudication sittings, operator, 2026-11-21, §3.6 G1):** the
  Antigravity CLI at high effort, `--model gemini-4-neon-high`.
- **The planner, from 2026-12-08: a Claude (Opus) planner sub-agent**
  (operator: "antigravity usage is about at its limit, so planning will
  likely need to switch back to opus"), given the same brief and hard
  limits as the agy planner below, its plan written with LF endings; the
  coordinator answers its decisions as before. Prose reviews and sittings
  stay on agy only while an account has usage: ask the operator at resume
  which one is live.
- **The agy planner (operator, 2026-12-01: "using antigravity (agy) cli as
  the planner"; model Neon high, the operator's choice), until 2026-12-08.** A row with
  `planmode = "single"` gets its plan from agy, not a Claude builder: the
  coordinator opens the row's D: worktree, writes a planner brief to
  `D:/rtNNNN/plan-brief.md` (hard limits first: write only
  `docs/plans/WI-NNNN/plan.md` and `D:/rtNNNN/`; no git state change, no
  commit, no push, no trunk), and runs from the worktree
  `timeout 3000 agy -p "Read the file D:/rtNNNN/plan-brief.md and carry out the planning work it describes, exactly within its hard limits. ..." --model gemini-4-neon-high --dangerously-skip-permissions --print-timeout 2950s > D:/rtNNNN/planner-out.md`.
  The coordinator then checks `git status` in the worktree and on trunk and
  the remote ref, reads the plan, commits it, answers its decisions, and a
  Claude builder builds. **Why skip-permissions:** headless agy soft-denies
  every shell command not allowed by an exact-string rule
  (`command(git --version)` matches, `command(git)` does not), and without
  a shell it has only read, write and edit tools, no search; `--sandbox`
  did not stop a write outside the working directory on this machine
  (probes in the thirteenth session's `agyprobe/`). The brief's limits and
  the coordinator's check after the run are the containment.
- Tell each reviewer to answer from the brief and diff, and to cap its tool
  calls; a reviewer handed the whole repository reads for half an hour.

## 7. Merging and the suite

1. On trunk with a clean tree: `git merge --no-ff --no-commit maint/wi-NNNN`.
2. Conflicts: in a registry, rows with distinct new ids are all kept; an
   existing row both sides edited is reconciled cell by cell, keeping its
   status, and two edits that disagree in meaning go to the operator.
   `docs/id-watermark` takes, in each id space, the higher of the two marks
   (taking either side whole can lower a mark the other raised), then
   `trace.py --bump-ids`. A generated
   file (`PROJECT_STATE.html`, `docs/open-items.html`, `docs/status.md`'s
   generated block, `docs/stage`, `docs/ratify/CURRENT.md`,
   `docs/interface-reference.md`, `docs/cli-reference.md`,
   `docs/requirements/components.derived.toml`) takes trunk's.
3. Whether or not anything conflicted, run `trunk_step.py --root . --regen`
   and `git add -A`, check the staged merge for the expected-failure marker
   (`recipes.md` §3), then run the landing step on it,
   `.venv/Scripts/python.exe project-trajectory/scripts/landing_checks.py
   --work-item WI-NNNN --tip maint/wi-NNNN` (the unfiltered suite once on the
   staged tree, measured 26 to 35 minutes; run it in the background), then
   `landing_checks.py --verify`, and commit with hooks:
   `Merge maint/wi-NNNN: <what it delivers> (WI-NNNN)`, with the
   `Landing-Checks:` line the step printed as the message's last paragraph.
   A red landing refuses: `git merge --abort`, fix on the branch, merge again;
   any escape it recorded is listed by `landing_checks.py --escapes`.
4. Then regenerate once more, since the views stamp the merge commit, and
   commit `regen: the generated views over the WI-NNNN merge` if anything
   moved. The same holds after any act commit.
5. A commit runs the hook's 29 steps and takes 2 to 3 minutes. One past 10
   minutes is stalled: look for a process waiting on input.
6. The landing step's run is the unfiltered suite (`[check-suites]
   landing`, `python -m pytest -q -n auto`; run the step under
   `env -u PYTEST_DEBUG_TEMPROOT`). Until it finishes, make no other trunk
   commit, merge or regeneration and create no worktree; builders already in
   their D: worktrees keep working. Record the merge it ran on and its
   `Landing-Checks:` line in §10. Fix or triage every failure before the next
   merge.

## 8. Ids

Marks on trunk (`docs/id-watermark`): SR 247, LLR 395, TC 456, IF 325,
DA 28, SUR 4, CMP 9, WI 1045. Wave A minted LLR-393, LLR-394, TC-455, TC-456
and IF-325 (WI-1014); the rest of its ranges went unused and are free.
`maint/wi-1021` minted LLR-396, LLR-397, TC-457 to TC-461 and IF-326; its
marks rise to those on its merge (§7.2).

WI ids filed on trunk: WI-1021 to WI-1030 (F-1 to F-10), WI-1031 to
WI-1037 (the rest of phase 3, and the author-role row), WI-1038 (WI-1019's
follow-up), WI-1039 (the smoke tier), WI-1040 to WI-1044 (WI-1036's and
WI-1037's findings), WI-1045 (F-1's table, §3.5 R2) and WI-1046 (WI-1044's
finding: SR-243's model names). F-3 (WI-1023) mints
a successor SR for SR-180's discharge rule, so its launch range includes
one SR.

| Branch | LLR | TC | IF |
|---|---|---|---|
| WI-1019 | 395 | 457–458 | none |
| WI-1021 (F-1) | 396–400 | 457–464 | 326–328 |
| WI-1036, WI-1037 | none | none | none |
| WI-1022 (F-2) | 398–405 (used 398) | 462–475 (used 462–467) | 327–340 (none) |
| WI-1042 | 399–402 (none) | 468–473 (used 468–471) | none |
| WI-1048 | none | 474–479 (used 474–475) | none |
| WI-1023 (F-3) | 403–412, and SR-248 (used 403–407, SR-248) | 480–495 (used 480–484) | 327–330 (none) |

Marks on trunk at `22a9a9369`: SR 247, LLR 398, TC 475, IF 326, WI 1048.
WI-1049 to WI-1054 filed on trunk 2026-11-22. Marks on trunk at
`dc907c4c6`, after F-3's merge: SR 248, LLR 407, TC 484, IF 326, WI 1054.
WI-1050 mints no ids; the leftovers get their ranges at launch.
Third session ranges: WI-1056 SR 249 to 252, LLR 408 to 412, TC 485 to 495
(used SR-249 to SR-251, LLR-408, TC-485); WI-1051 to WI-1054 LLR 413 to
420 (none used) and TC 496 to 511 (used TC-500, TC-501, TC-504, TC-508).
Marks on trunk at `a6d447b76`: SR 251, LLR 408, TC 508, IF 326, WI 1059;
WI-1060 filed after. Fourth session: WI-1061 to WI-1063 filed on trunk;
WI-1058, WI-1059 and WI-1062 minted no ids. WI-1060's ranges are LLR 412
to 416 and TC 519 to 526 (its plan mints none). Marks on trunk after
WI-1063: SR 251, LLR 408, TC 508, IF 326, WI 1063. At the end of the
fourth session trunk's marks are SR 251, LLR 408, TC 508, IF 326, WI 1065;
the open branches have minted F-4 LLR 417 to 424 (421 and 422 held for
slice 5) and TC 527 to 534, and F-7 LLR 480 to 483 and TC 560 to 568. Each
merge takes the higher mark per space.
Fifth session: both merged; trunk's marks are SR 251, LLR 483, TC 568,
IF 326, WI 1069 (WI-1066 to WI-1069 filed). Ranges at launch: WI-1069 LLR
484 to 489 and TC 571 to 580; WI-1067 TC 569 to 570 (none expected). Next
free: LLR 490, TC 581.
Sixth session: WI-1069 used LLR-484 and TC-571; trunk's marks are SR 251,
LLR 484, TC 571, IF 326, WI 1071 (WI-1070 and WI-1071 filed). Ranges for
the next launches: WI-1070 LLR 485 to 489 and TC 572 to 580; WI-1071 LLR
490 to 492 and TC 581 to 585 (it expects none; a re-cut needs them);
F-4's slice 2 from LLR 493 and TC 586.
Seventh session: WI-1070 and WI-1071 minted none; F-4's slice 2 used
LLR-493 to LLR-495 and TC-586 to TC-588; WI-1072 to WI-1074 filed. Trunk's
marks: SR 251, LLR 495, TC 588, IF 326, WI 1074. Ranges at launch: F-4's
slice 3 LLR 496 to 510 and TC 589 to 605; WI-1045 IF 327 to 336, LLR 511
to 515 and TC 606 to 612; WI-1073 none. Next free: LLR 516, TC 613, IF 337.
End of the seventh session: slice 3, WI-1045, WI-1072 and WI-1073 minted
no ids; WI-1075 filed. Trunk's marks: SR 251, LLR 495, TC 588, IF 326, WI
1075. Next free: LLR 496, TC 589, IF 327.
Eighth session: WI-1075 used LLR-516 and TC-613 (range LLR 516 to 518, TC
613 to 616); slice 4 used LLR-526, LLR-531, LLR-534, TC-624, TC-629 and
TC-633 (range LLR 519 to 535, TC 617 to 635); WI-1077 minted none (LLR 536
to 538, TC 636 to 638); WI-1078 used TC-639 (LLR 539 to 541, TC 639 to
641). WI-1076 to WI-1081 filed. Trunk's marks at the end: SR 251, LLR 534,
TC 639, IF 326, WI 1081. Next ranges: WI-1081 TC from 640; slice 5 LLR
from 542, TC from 642.

WI-1019 used LLR-395 only; its TC range went unused and passes to WI-1021,
which used LLR-396 and LLR-397, TC-457 to TC-461 and IF-326; the rest of its
ranges are free once it merges.
The other F rows' ranges are set as each launches; WI-1023's includes one
SR (§3.4 S2). No other SR, DA or SUR is expected; a builder that needs one
stops and asks.

## 9. Gotchas

- `docs/status.md`'s hand-written prose must name no retired stage tag and no
  work-item id a later claim needs (`integrate._status_prose_refusal`); point
  at files instead.
- An accepted row's amendment lands in a commit before its act, never in the
  same one (`text-then-act`).
- After an act commit or a merge commit, regenerate before the next commit.
- `check_trajectory` warns, harmlessly, that a CMP-008 knowledge pack is never
  cited by a new spec; it warns hard on a title over 120 characters.
- A sub-agent's list of tests can miss whole-tree tests; check them yourself
  before merging.
- Claims through the kit's lanes refuse without a coordinator lease; this
  drill uses maintenance branches merged by hand, as the last three batches did.
- Two branches that each re-stamp a watched document's size in
  `byte-budget-guard` (three byte-equal copies: `project-trajectory/skills/`,
  `.claude/skills/`, `.agents/skills/`) conflict at the merge. Stamp the
  merged file's real size, note each branch's delta, and re-measure the
  skill's own row, which counts its own bytes (wave A: PROCESS.md 101,623).
- The generated views stamp the commit they were made at, so after any
  commit they read one commit behind. That is the steady state: regenerate
  and commit after a merge or an act, not after every commit.
- A builder's close-out commit can draw the hook warning that its change
  set "touches neither test-cases nor tests/"; it reads only that commit.
- **D3 (operator, 2026-11-11; test-tiers HANDOFF §5):** no core reader for
  an earlier spelling; formats in git history are cut cleanly. The record
  before the 2026-11-16 vocabulary move (`2bee2b551`: `last_approved/`, the
  `approved`/`reattested` keys, `status = "Approved"`) is never read; an
  acceptance it carries reads as at or before the move's trunk commit
  (LLR-257). Check D3 before adopting any finding that reads history
  across that move: WI-1042's critique did, and its builder had to stop.
- **A keep-both join of a registry conflict can drop lines.** When two
  sides append rows that end alike (`status = "Drafted"`, `phase = 6`), git
  folds those lines into the shared tail after the conflict, so joining
  ours, then theirs, then the tail leaves the first block's last row short.
  Run `trace.py --strict` before committing such a merge, and diff each
  side's rows against the merged file.
- This hand-off's question labels (G1 to G3) spell retired stage tags. Cite
  them in a spec or any other live file as "§3.6, its second question", never
  as `G2`: `check_vocab --strict` refuses the tag, the commit hook runs it
  warn-only, and the smoke tier's `test_stage_ladder` fails on it
  (`1b15d07fb` did this; fixed in the commit after `1b22c9355`).
- **Closing a hand-run adjudication row** (WI-1049): in `complete/`, a
  `## Dispositions` section must carry ` ```toml ` draft or adoption blocks
  (the hook's `adoption-record` step; only `handback.close_adjudication`
  writes it, on a lane). A sitting run on trunk whose follow-up is already
  filed records its verdict and rulings under another heading; a draft
  block there would mint a duplicate at the next sweep.
- **A derived act can list a flip the hook refuses** (WI-1057). When a
  sitting accepts a child and returns its parent, `compose_act` still
  lists the child's flip, and the hook's parent-first step refuses the
  commit. Take the act without the child (less than listed, nothing more);
  its flip stays owed under that verdict until the parent is accepted.
  WI-1059 fixes the derivation.
- **The smoke tier has no membership budget** since WI-1113: a test runs
  in the smoke tier only when its module carries the `smoke` mark (the
  rule is stated beside the marker in `pytest.ini`), an unmarked test
  runs in the full tier, and there is no ceiling to re-stamp.
- **A builder's worktree can show reds that trunk does not.** WI-1056's
  builder met 45 failures in five intake and snapshot modules, on its
  branch and with its changes stashed alike. The same modules passed on
  trunk before and after its merge (`235 passed`; `308 passed, 1
  skipped`). Re-run a builder's "fails on the base too" on trunk before
  believing it.
- **A single-kind sitting's preface differs from a combined one's**
  (WI-1061). A combined verdict opens each part with its `## <kind>`
  heading and ends with a `SITTING:` line. A single-kind verdict carries
  neither: row lines, the hat and stopping-boundary lines, one `OUTCOME:`
  line. `verdict_refusal` refuses the wrong shape. The preface must ask
  for the brief's own format. A first-acceptance row's `adjudicates`
  takes bare ids (`"SR-251"`); the `first-acceptance:` and `amendment:`
  prefixes belong to combined rows. Amendment tokens for IF-312 and
  CMP-006 alone leave the amendment section empty, since the brief shows
  no off-spine row, so the compose refuses.
- **A later RETURN voids an earlier ACCEPT of the same text** (WI-1061).
  A first-acceptance act does not check that the row's text is still the
  text the verdict judged (Flow 6: the coordinator confirms that by hand).
  So an old verdict's ACCEPT can still derive a flip after a later sitting
  returned the row, or after its text changed. Take a flip only from the
  latest verdict that judged the row's current text.
- **Merging trunk into a branch can be refused by the staged mirror
  check** (seen at WI-1060, and with the old code as with the new). When
  trunk took an act and the branch amends rows, trunk's copies enter the
  index unequal to a live file carrying the branch's amendments. Merge
  trunk-first instead: cut a temporary branch from trunk, merge the work
  branch into it, run the suite there, and fast-forward trunk to the tested
  commit (WI-1060's route: `0794b602e`, `39f7b87a4`).
- **An act commit carries the regenerated views:** the hook's
  `acceptance-fresh` and `open-items` steps refuse a snapshot commit whose
  `docs/ratify/CURRENT.md` and `docs/open-items.html` predate the copy. Run
  `trunk_step.py --root . --regen` after `intake.py snapshot` and stage
  both in the act's commit.

- **Never write into trunk's tree while a background commit runs there.**
  A `git add -A` in a running command sweeps in whatever is written before
  it runs: at WI-1068's act a new spec was staged into the act's commit;
  the coordinator stopped the commit (no lock left), unstaged the spec,
  moved it out, regenerated and recommitted. Stage named paths, or wait.
- **A first-acceptance act can turn trunk's `trace.py --strict` red.** The
  requirement-form findings (vague words, "such as") exempt a `Drafted`
  row, and the commit hook does not run `trace.py --strict`, so the
  eighth sitting's flip of LLR-484 left trunk's smoke red until the
  seventh session amended it (`855b4388f`). Run `trace.py --strict` after
  the flips and before the act's commit; a form finding then is an
  amendment owed to the next sitting.
- **A sitting's dry compose needs an existing work-item id.**
  `compose_lane.py` refuses a spec whose id names no row; dry-compose under
  a closed sitting's id before filing the new one.
- **A backgrounded `codex` inside a subshell is not waited for.** Run two
  Sol critiques as two background commands, not `( ... &)` and `wait` in
  one; the second's output file reads empty while it still runs.

- **Write registry and spec files with LF line endings.** On this box
  `core.autocrlf = true`, and Python's `write_text` on Windows writes
  CRLF unless given a newline argument of a bare line feed. Git stores the
  file as LF (so the
  staged tree is right), but tests and the spec parser read the working
  copy: WI-1113's spec written CRLF by a coordinator edit made WI-1111's
  first landing run fail in `test_wi_convert.py`. Check with
  `git ls-files --eol <path>` (`w/lf` is right); fix by rewriting the
  bytes with every carriage-return and line-feed pair made a bare line
  feed.
- **A sitting's close script made from an earlier one must change every
  number in it**, not only the `WI-NNNN` id: the fifteenth session's close
  scripts for WI-1115 to WI-1118 were made by substituting `WI-1103`, which
  left `deliverable-1103.md` in place, so each closed spec carried WI-1103's
  Deliverable until `9003f6c46` replaced them. After a close, grep the
  closed spec for its own id in the Deliverable.
- **The agy planner writes its plan with CRLF line endings.** WI-1113's
  plan arrived CRLF; committed as is, its working copy would differ from
  its staged blob by line endings alone, which the landing step cannot yet
  see (WI-1120). Rewrite the bytes with LF before committing a plan, and
  check `git ls-files --eol` (`w/lf`).

- **Write nothing into trunk's tree while a landing runs** (the sixteenth
  session). The landing step's post-run check refuses unstaged tracked
  edits, so even a spec edit made in trunk's tree during the run sinks a
  35-minute landing. Write critique records and spec edits into the
  scratchpad, and copy them in after the landing commit.
- **`git ls-files --eol` puts a space inside its attribute column**
  (`attr/text=auto eol=lf`), so an awk test on `$3` for `eol=lf` never
  matches. List CRLF working copies with
  `git ls-files --eol | grep "eol=lf" | grep "w/crlf\|w/mixed"`. Since
  WI-1120 the landing step itself refuses them; it found sixteen old ones in
  trunk's tree at its own first landing (fixed by rewriting the bytes LF,
  checking each against its index blob with `git hash-object --no-filters`,
  and re-adding the paths: `git checkout-index -f` left them as they were).
- **A flip arms the findings `Drafted` exempts, the form findings and the
  contract hand-over's orphan findings alike.** The thirty-third sitting's
  SR-252 flip armed two form findings (eight `shall`s, a passive `shall`),
  fixed by a coordinator text amendment (`0e0cc9c2f`, the `855b4388f`
  precedent); the thirty-second sitting's seventeen waiting flips armed
  eight more (a "such as"; six design rows constraining interfaces with no
  contract home) and were not committed (WI-1124). Before filing a sitting,
  flip its owed rows in a scratch copy and run `trace.py --strict`; fix
  what it reports first. Never commit an act without gating on
  `trace.py --strict` (one act here was committed red and fixed after).
- **The adjudicator can drop the row tags' brackets.** The thirty-third
  sitting's first session wrote `- ACCEPT SR-252`; the act reads only
  `- [ACCEPT] SR-252`, so its act authorized nothing while the verdict check
  passed it (WI-1125). The single-kind preface now carries a line naming the
  bracketed form (`preface-1123b-src.md`); a second session at a fresh
  verdict path (`002-ADJUDICATE-<head>.md`; `reserve_verdict` takes any
  fresh path) re-sits it, and the first verdict stays as recorded.
- **A flip needs the latest verdict that judged the row's own text** (this
  section's earlier entry), not its parent's. WI-1121 judged accepted rows
  again because their parent had changed; WI-1123 did not, and the act
  derived their flips from the earlier verdict (WI-1123's Context).

- **Run the hook's own steps on a staged merge before its landing.** A
  merge commit runs the commit hook's 27 steps, and a landing record binds
  the exact staged tree, so a hook refusal after a 30-minute landing costs a
  second landing. Run `check.py --run-steps <the hook's list>` (the list in
  `project-trajectory/hooks/pre-commit`) on the staged merge first.
- **During a merge the contract hand-over judges the index against both
  parents.** A branch that changes an interface row's cell while trunk
  introduces that interface's contract body (or the reverse) is refused at
  the merge ("introduced-with-cell-change"). Take the cell change to the
  side that lacks it in its own commit first (WI-1124: to trunk,
  `cc81b9b20`; WI-1125: to the branch, `7dbb9a173`), then merge.

- **A new interface facing outside the system joins a pinned list.**
  `tests/test_frame_context.py` pins the frame's interfaces with no
  boundary tie-back; F-10's IF-336 was missing from it, which only the
  landing run caught (the iterate selection missed this test before, at
  WI-1111). A builder adding an `external:` requestor or an interface
  with no boundary tie-back runs that test.

- **File a row with its `planmode` set.** Every row the ninth session filed
  without one (WI-1082 to WI-1085) drew the same critique finding from both
  critics; a row whose Done-when promises behaviour over an input space
  takes `planmode = "single"` at filing.

- **A builder can die with its work staged.** The seventeenth session ended
  while WI-1139's builder held its first commit staged, its checks passed
  and logged in its scratch, nothing committed. Before re-launching, read
  the worktree's `git diff --cached`, compare the staged files' times with
  the checks' logs, and hand the next builder the staged work to review and
  commit rather than rebuild it.
- **File every row with its `specref`.** `check_trajectory.py --strict`
  refuses an open row whose `specref` is empty, and every branch's iterate
  run went red while WI-1136's was. A sitting's row may cite the work it
  judges; a follow-up row cites the verdict.
- **`check_resync` is a branch-time check.** On trunk after a merge its
  base is the head and the merged entries are anchored older, so it
  refuses there; judge it on the branch, and ignore it at the merge.
- **The keep-both RESYNC join finds the closing line by paragraph.** An
  entry's `**Kit-owned files — overwrite:**` line wraps when it names two
  scripts, so a join that looked for it on the hunk's last line refused
  (WI-1139 onto WI-1136's entry); the eighteenth session's
  `join_resync_any.py` checks the last paragraph.
- **An act's copy beside an unblessed amendment.** A first-acceptance act
  copying a registry that also holds an amended, unblessed row leaves that
  row at its recorded text (the snapshot prints `LEFT OWED`); check the
  anchor's row is unchanged before committing (WI-1142: TC-071 beside
  TC-751).
- **VS Code's git can hold `.git/index.lock` for a moment.** A commit or
  `git add` refused on the lock: retry once it is gone, never delete it.

- **An amended test case is read literally, sentence by sentence.** TC-071
  took five sittings: each found a sentence a correct implementation could
  fail as written ("only allowlisted cells" beside content the planner's
  brief must carry), a condition no Method step made observable (example
  rows never planted; a roster whose hat need not apply), or a dropped
  clause with no stated successor. State the content as one closed set in
  the parent LLR's own words, give every Expected condition a Method step
  that makes it observable, and account for a dropped clause in the
  Deliverable (a row narrates no change).
- **An amendment sitting needs the chain beside the brief.** The combined
  brief's amendment section shows moved cells only; append the amended
  row's SR chain (§0, scratch `sit/mkchain.py`).
- **`python -I` ignores `PYTHONIOENCODING`.** A script run with `-I` that
  prints registry text to a file writes the console's code page (an em
  dash as byte 0x97); run it with `-X utf8`.
- **A merge chained with `;` runs on past a conflict.** At WI-1147's merge
  the regeneration and `git add -A` ran after "Automatic merge failed",
  staging the regenerated views over the conflict. It was harmless (only
  the generated views overlapped, which §7.2 regenerates anyway), but read
  the merge's own output first, and scan the staged blobs for conflict
  markers before the landing.

- **Before a fix on trunk, run the dogfood sync test and the failing
  test's whole module.** The twentieth session fixed trunk's orphan by
  linking the doc from `docs/specs/README.md` (`fde97eb22`) and ran only
  the orphan test. That README must match its kit template, so
  `tests/test_dogfood_sync.py` refused the next landing, and about 30
  minutes were lost. The fix that held (`d1b630f11`) widened the repo's
  own `docs/orphans-allow`, which no template mirrors.
- **A shared effort spec under `docs/specs/` is no orphan.** The specs
  README sanctions one effort doc for several WIs, reached by name
  through their SpecRef; `docs/orphans-allow` covers `docs/specs/*.md`
  since `d1b630f11`.
- **A landing run dies with its session.** It runs as the session's
  background child. A log whose dots turn to F's mid-run and that ends
  `exited 1073807364` (0x40010004) was terminated, not red, and records
  no escape. To resume, check that `.git/MERGE_HEAD` is the branch tip
  and that `git write-tree` prints the tree the log's first line names,
  then run the landing again on the staged merge; no abort is needed. The
  twenty-first session did this for WI-1151.

## 10. Progress log

Append one line per step taken: the item, what happened, the commit.

- 2026-11-21: hand-off written; queue as in §2. Reviewed by Sol (low): five
  findings, all applied (regenerate on every merge, close out before the
  review, reconcile shared rows cell by cell, waves and ids for split rows,
  trunk frozen while the suite runs). Argon timed out twice and was skipped.
- 2026-11-21: baseline suite on `380764dd3`: `8255 passed, 31 skipped` in
  34:56; nothing to fix before wave A.
- 2026-11-21: scope critiques of WI-1013, 1014, 1015 and 1017, round 1, by
  Sol (low) alone (Argon timed out on the first two; its runs on the rest
  were stopped): all CHANGES-REQUESTED. Wave A's dispositions adopted
  (`planmode = "single"` on all three; WI-1013's delta settles LLR-283, not
  SR-225; WI-1014 kept whole, map first; WI-1017's guidance lands whatever
  its sample finds). WI-1015's six wait on §3.1. `0d67302bd`. No confirming
  round, as in the last batches.
- 2026-11-21: WI-1013 built (`maint/wi-1013`). Review round 1 (Sol): a
  MAJOR (PROCESS.md §6 and the coordinator-cycle skill still routed conduct
  to the record; fixed in the row, §3.1 Q4) and a MINOR (TC-293's wording);
  round 2 narrow: APPROVE. Merged `efafa872f`, regen `8e25a9982`.
- 2026-11-21: WI-1014 built (`maint/wi-1014`). Review round 1 (Sol): two
  MINORs (the README's `coincident` alternative, TC-455 restating LLR-393),
  plus the README's interface-backing claim the builder noticed; round 2
  narrow: APPROVE. Merged `2ea2fd150` (RESYNC kept both entries), regen
  `c0fb22838`.
- 2026-11-21: WI-1017 built (`maint/wi-1017`); its sample found no
  behaviour bent to a row's text, but rows not re-cut when the design
  changed shape. Review round 1 (Sol): a MAJOR (the causes outside the
  guidance were named, not filed) and a MINOR (readers restating §5); round
  2 narrow: APPROVE. Merged `fd3ece15d` (byte-budget-guard's PROCESS.md
  stamp set to the merged size). WI-1018 to WI-1020 filed, views
  regenerated: `361270a84`.
- 2026-11-21: suite after wave A on `361270a84`: `8264 passed, 31 skipped` in 26:12, no failure. Wave A's
  worktrees and branches removed. Stopped at §3.1 for the operator. This
  hand-off reviewed by Sol (low) alone: five findings, all applied (F
  retires items 3 and 4 rather than moving them, item 4's default stated,
  Q6 made self-contained, Q4's destinations exact, §1's clean-tree claim
  qualified).
- 2026-11-21: the operator answered §3.1 (Q1 (a): F first) and the second
  round it raised (§3.3). Argon by file reference tested: a trivial prompt in
  11 s, a 26 KB file in 18 s, WI-1019's scope critique in 37 s
  (CHANGES-REQUESTED, two findings). §2, §6 and §8 updated to match.
  `9b8ad0e04`.
- 2026-11-21: WI-1019's critique by Sol and Argon recorded and applied (the
  critics split; the coordinator took Argon's new row over amending
  LLR-366), `d849667f1`. Its builder stopped at the parent-first rule (an
  accepted TC may not verify a drafted LLR); ruled: land LLR-395 and its code
  tag, file the re-point as WI-1038.
- 2026-11-21: filed WI-1021 to WI-1038 (F-1 to F-10 drafted by one session,
  the rest by another, both into the scratchpad first); WI-1015
  restructured into WI-1022 and WI-1024; WI-1020 cancelled; WI-1016 now
  needs WI-1021 and WI-1023, WI-1018 needs WI-1028. `41a2daeeb` (the first
  try was refused: a restructured row's Deliverable is one fixed line, and
  its successors name it in `supersedes`).
- 2026-11-21: F's scope critiques, round 1. Sol: two APPROVE, 14 findings
  over eight rows. Argon by file reference: ten CHANGES-REQUESTED, 35
  findings, every run 41 to 113 seconds. 49 distinct findings: 47 adopted,
  2 in part, none rejected, no split. `a57782d59`.
- 2026-11-21: WI-1019 built (`maint/wi-1019`): LLR-395 and its code tag, a
  RESYNC entry for the tagged shipped file; smoke `3698 passed, 3 skipped`.
  Review round 1: Sol and Argon both APPROVE, no findings (an Argon run
  started from the repository root by a coordinator slip was stopped before
  it wrote anything, and rerun from the scratchpad). Merged `da78f85ee`,
  regen `d19ab3efe`; worktree and branch removed. Stopped at §3.4 for the
  operator; the suite after wave B runs during the stop.
- 2026-11-21: the operator answered §3.4 (S1 approve, S2 one SR for
  WI-1023, S3 WI-1036 and WI-1037 beside F-1; S4 settled from the history)
  and agreed the suite schedule for F; WI-1039 filed for the smoke tier's
  budget breach. Suite after wave B on `224ff2c68`: `8264 passed, 31
  skipped` in 32:59, no failure. WI-1036 and WI-1037 critiqued (Sol
  approved both; Argon approved WI-1037 and raised two findings on WI-1036,
  both applied).
- 2026-11-21: F-1 (WI-1021), WI-1036 and WI-1037 building in D: worktrees.
  WI-1039 critiqued by Sol alone (two findings, applied; Argon timed out),
  `d1c56e986`. WI-1036 built (69 history calls in 25 files, 4 recompute a
  past decision); review: Sol APPROVE, Argon timed out inside opencode's
  start-up (its log stops at `init`, before any model call); merged
  `a0ca15d3f`. Its findings filed as WI-1040 to WI-1043; the coordinator
  ruled the two `check_test_first` calls one row and the two re-run checks
  class (b).
- 2026-11-21: WI-1037 built; review round 1: Argon APPROVE, Sol one MINOR
  (seven observations had lost their model labels), fixed; round 2 narrow:
  Sol APPROVE, Argon timed out in start-up again. Merged `b62079378`; its
  leftovers filed as WI-1044. All three Argon timeouts froze at opencode's
  `init`, each launched in the same second as a Sol run; Argon now starts
  after Sol, staggered.
- 2026-11-21: smoke on the merged trunk `78ea4e843`: `3699 passed, 3
  skipped` in 87 s, CPU 547.7 s against 540 with one builder beside it (the
  1,014.6 s of WI-1019's run was mostly load). WI-1021 (F-1) built on
  `maint/wi-1021` (`fa057410d`): 167 files declare a component, membership
  read from the headers, the multi-membership advisory retired, IF-326 and
  three requestor additions cover the new crossings; smoke `3713 passed, 3
  skipped`. Stopped at §3.5 for the operator's ruling on its table.
- 2026-11-21: the operator ruled §3.5 (R1 to R4 as recommended); WI-1045
  filed for R2. The operator brought a Gemini review of this hand-off; the
  coordinator checked it and brought the opening, §1, §2 (WI-1044's broken
  row, WI-1039's critique), §7.2's watermark rule and §8 current, updated
  `docs/status.md`'s resume point, and raised G1 to G3 (§3.6; G1 confirmed
  in `baseline_snapshot`). On `maint/wi-1021` (`2e22775b6`): the ruling in
  the spec's Context, and the declaration's batch and PowerShell carriers
  narrowed to Done-when 1's (`::` and `<# #>` were read too), red first,
  `667 passed, 1 skipped` over every importer of `gen_arch_map`.
- 2026-11-21: WI-1021 (F-1) reviewed. Round 1: Argon APPROVE; Sol three
  MINORs, two adopted (an undeclared Python module took a same-stem shell
  file's component on its import edges; LLR-067's `code_symbol` lacked
  `_classifiable_edges`), one dismissed (a parenthesized module docstring:
  no file uses one, and the reader fails closed); fixes `d0b624208`,
  `2207 passed, 2 skipped` over the importers. Round 2 narrow: Sol APPROVE.
  Merged `147fed185` (the watermark took the higher mark per space; the
  generated files trunk's, regenerated), regen `ed671a026`. Smoke on
  `ed671a026`: `3714 passed, 3 skipped` in 172 s, CPU 738.0 s against 540
  (over, report-only; WI-1039's). Worktree and branch removed.
- 2026-11-21: the operator answered §3.6: G1 yes, the sitting before
  F-3's batch act run through the Antigravity CLI (`agy`) on Neon at high
  effort; G2 (b), applied to WI-1024 (Context and Done-when); G3, decided
  before WI-1026 is claimed.
- 2026-11-21: resumed. F-2 (WI-1022) building on `maint/wi-1022` in
  `D:/ai-template-wt-wi1022` from `1b15d07fb` (ranges LLR 398–405, TC
  462–475, IF 327–340). The operator moved prose review from Argon to Gemini
  Hydrogen through `agy`, and confirmed Neon through `agy` for adjudication
  (§6, the opening). WI-1039 waits for a quiet box: its readings need no
  other test run beside them. Scope critiques of WI-1040 to WI-1045, round
  1: Sol and Hydrogen (low) both APPROVE WI-1044; Hydrogen APPROVE WI-1043;
  the rest CHANGES-REQUESTED, 19 findings in all (Hydrogen 15 to 25 s per
  run). All adopted: `planmode` set on five rows, coverage bounds on WI-1040
  and WI-1041, WI-1042's pre-ledger, pairing and completeness rules settled
  with a Trust section and `needs` WI-1022, WI-1045 ordered after F-3 with
  its cover held to F-2's rule. `1b22c9355`. WI-1043 and WI-1044 building
  beside F-2.
- 2026-11-21: WI-1043's builder stopped: `traj_parse._git` is called by one
  test and re-exported by `gen_trajectory`. Ruled: test-only use is not a
  caller, and the grep covers code, not records; recorded on the branch as
  its D-001. WI-1044's builder stopped at a smoke red outside its scope:
  `1b15d07fb` wrote the retired tag `G2` into WI-1024's spec. Fixed on
  trunk (§9); WI-1044's SR-243 finding filed as WI-1046. `dd8f79e6c`.
- 2026-11-21: WI-1044 built (`maint/wi-1044`); review round 1: Sol and
  Hydrogen both APPROVE, no findings. Merged `e17c677f9`, regen
  `ca7039691`; smoke on `ca7039691`: `3714 passed, 3 skipped` in 114 s, CPU
  648.1 s against 540 (report-only). TC-385's drift owed to adjudication.
- 2026-11-21: WI-1043 built (`maint/wi-1043`; D-001, test-only use is not a
  caller). Review round 1: Hydrogen APPROVE; Sol one MINOR, confirmed and
  adopted (the remaining `_asof` checks returned before `_run_captured`, so
  the retained off-git coverage was not there); fixed `b47cae466`. Round 2
  narrow: Sol APPROVE. Merged `7371f0cf6`, regen `b3363670a`; smoke on
  `b3363670a`: `3714 passed, 3 skipped` in 121 s, CPU 647.1 s. Hydrogen's
  branch reviews ran in under a minute each. WI-1040 and WI-1041 building
  beside F-2.
- 2026-11-21: WI-1046 critiqued (Sol and Hydrogen both APPROVE, spec
  unchanged), `660805e62`. WI-1041 built (`maint/wi-1041`): a risk no act
  names reads unanchored, `_risk_first_written` deleted, LLR-239 amended.
  Review round 1, with SR-202's "a recorded accepted risk is read as
  covered" put to both by name: Sol and Hydrogen APPROVE (Hydrogen: within
  SR-202, "recorded" read as recorded by an act; no assumption here records
  a risk, so nothing reads differently in this repository). Merged
  `8b50e28c1` (RESYNC kept WI-1043's entry and this one), regen
  `7048e6a6f`; smoke `3714 passed, 3 skipped` in 210 s, CPU 704.7 s.
  WI-1046 built: SR-243's two cells name the roles in TC-385's words; review
  round 1: Sol and Hydrogen APPROVE. Merged `e29eb9d30`, regen `2b15d64e5`;
  smoke `3714 passed, 3 skipped` in 162 s, CPU 662.0 s. Acts owed to
  adjudication since this resume: TC-385, LLR-239, SR-243. Noted, not filed:
  the advisory and the release gate say "has reopened" for every unproven
  risk, which reads oddly for one no act ever accepted (WI-1041's builder).
  WI-1040 built; its branch is merging trunk to resolve WI-1041's conflict
  in `baseline_snapshot.py` before its review. Its builder found that the
  ledger walk it now shares with the accepted-risk reader follows the
  ledger's current path only; WI-1042, which must read across the
  2026-11-16 move anyway, takes that fix. `80cf46475`.
- 2026-11-22: WI-1040's branch merged trunk (`8539c3124`): its shared
  `_ledger_commits` walk keeps WI-1041's no-fallback end. Review round 1
  over `7048e6a6f..d6ccdb587`: Hydrogen APPROVE; Sol one MINOR, confirmed
  by execution and adopted (an undecodable ledger raised through
  `last_act`, against the branch's D-001); fixed `5dc1c9174` inside
  `last_act` only. Round 2 narrow: Sol APPROVE. Merged `2a57861ec`, regen
  `aab4808c3`; smoke `3714 passed, 3 skipped` in 130 s, CPU 652.6 s. On this
  repository the heading moved from naming a build commit that accepted
  nothing to the ledger's seq 185. WI-1042's spec amended: the cross-move
  reading lands in `_ledger_commits`, with a Done-when for all three
  readers. Left for the operator: `D:/rt1040`, a builder's scratch folder
  (logs and pytest temp, every link inside it), which the harness would not
  let the coordinator delete. Every branch beside F-2 has landed; F-2 is in
  its builder's full-suite run. `daa6bbe57`.
- 2026-11-22: F-2 (WI-1022) built and closed out on `maint/wi-1022`
  (`0b9921e98` plan, `d8ac920b8` build, `b2c4c2725` close): 240 interface
  rows with component or declared-party endpoints, 30 `call` rows retired,
  the one-body rule and the stricter cover (115 crossing edges, all
  covered). The builder's full suite ran under heavy load: 77 failures, all
  rerun green or fixed, or trunk's vocabulary red. Review round 1 split
  Sol in two (code; registries and documents; the brief was 500 KB whole)
  and gave the interface registry as a per-row summary in place of its
  204 KB diff. Hydrogen APPROVE (the five recorded deviations judged
  justified); Sol four MINORs, all adopted (two contract bodies that escape
  the uniqueness scan, LLR-244's missing symbol, the RESYNC entry's
  external-owner wording); fixes in progress. §3.7 records how the
  adjudication sitting runs. `b8dff9239`.
- 2026-11-22: F-2 round 1's fixes `edcd89c3f`; round 2 narrow: Hydrogen
  APPROVE, Sol two MINORs the fix introduced (an unparseable listed header
  raised through `interface_findings`; LLR-398's missing symbol), adopted,
  fixed `7a94e148f`; round 3 narrow: Sol and Hydrogen APPROVE. Merged
  `b2b0d9476`: the watermark took LLR 398 and TC 467 from the branch and WI
  1046 from trunk; `RESYNC_PACK.md` kept every entry; `trace.py`'s size
  baseline re-stamped to the merged 3780 (F-2 -55, WI-1040 -9). Before the
  commit, `check_resync` refused F-2's entry as anchored at the branch base
  rather than trunk's tip, which is how it reads any uncommitted merge (the
  hook does not run it); after the commit it reads OK. trace `--strict`:
  interface-findings 0. Regen `24656b1de`; smoke `3717 passed, 3 skipped` in
  106 s, CPU 648.3 s. Worktree and branch removed; no drill worktree open.
  `6915cde7d`.
- 2026-11-22: WI-1042 launched; its builder stopped before building, rightly:
  the spec's cross-move reading (added by the coordinator from the critique
  and WI-1040's finding) is a reader of an earlier spelling, which the
  operator's D3 forbids (§9). Ruled option 2: the vocabulary move is the
  record's cut, every acceptance it carries reads at or before its trunk
  commit (LLR-257's existing rule), and `_ledger_commits` keeps the current
  path, so WI-1040's finding was D3 working, not a defect. Spec amended on
  the branch.
- 2026-11-22: the adjudication sitting (§3.7). WI-1047 filed `3cd25133c`;
  brief composed by `adjudicate_brief.compose` (359K characters), verdict
  path reserved and request bound by the entry point's own functions;
  Gemini Neon (high) through `agy`, plan mode, one session, 494 s. Verdict
  `42df09628` (`verdict_refusal` None), recorded `902d218e9`: 19
  MEANING+BLESS and 1 CLARITY; LLR-080 and LLR-373 MEANING, not blessed (TC-081
  stale against LLR-080; LLR-373 contradicts LLR-199 and TC-435); 13 ACCEPT;
  6 RETURN (code names in LLR-393, LLR-394, TC-455, TC-456; TC-463 leaves
  five LLR-398 clauses unverified; LLR-395 has no TC, the parent-first
  circle with WI-1038). The derived act's first snapshot refused (SR-207),
  and nothing was taken. WI-1048 filed `3002931c7` to answer the verdict,
  critiqued (Sol three findings, Hydrogen APPROVE, all adopted)
  `2474d7b4f`. F-3 (WI-1023) and WI-1048 launched; WI-1042 rebuilding
  under the D3 ruling. Kit leftovers noted for filing: the act template
  names `scripts/intake.py` (the adopter's path); the first-acceptance
  template says "`APPROVE`" where its grammar reads ACCEPT.
- 2026-11-22: WI-1042 merged `abb00a88d` (review: Hydrogen APPROVE, Sol two
  MINORs fixed, round 2 both APPROVE; the watermark took TC 471), regen
  `b78624a23`; smoke `3717 passed, 3 skipped`. WI-1048 built: LLR-373's title,
  Detail and rationale and TC-081 follow the code, LLR-393, LLR-394, TC-455
  and TC-456 name no carrier, and TC-474 and TC-475 cover LLR-398 and
  LLR-395. Its review was briefed to judge each row as the next sitting
  will: Hydrogen APPROVE, Sol one MINOR (a docstring), fixed `9ae7df40c`;
  round 2 both APPROVE. Merged `0f670626a`: `test-cases.toml` kept both
  sides' new rows. The conflict had factored TC-471's last two lines (status,
  phase) into the shared tail, so a keep-both join dropped them; trace
  `--strict` caught it (integrity 2) and they were restored to trunk's
  bytes. Check every keep-both registry join this way (§9). WI-1038
  cancelled in the same merge. Regen `22a9a9369`. F-3's builder stopped on
  the API usage limit with its build uncommitted; resumed, told to merge
  trunk before its close-out. §0 written as the resume point.
  `73aa095ce`; smoke on it `3717 passed, 3 skipped` in 107 s, CPU 638.2 s.
- 2026-11-22: resumed. The operator confirmed OI-79 complete; its row gains a
  `follow_up` cell citing the delete and the tag (`gen_open_items
  --ruled-cover`: 0 findings, as before, now without leaning on WI-1006's
  text). F-3's builder had finished: build `19749ec70`, trunk merged
  `8e7d43c6f`, close-out `bcbc00bd6`, tree clean.
  `6eff30f85`.
- 2026-11-22: the second adjudication sitting. WI-1049 filed `d5cb62675`
  (57 tokens over 14 chains; WI-1047 cancelled, superseded); brief 398K
  characters, composed, reserved and bound as WI-1047's; Neon (high)
  through `agy`, plan mode, one session, 488 s. Verdict `7598caf5e`
  (`verdict_refusal` None), recorded `468c91fd9`: 23 MEANING+BLESS, LLR-244
  and LLR-257 MEANING not blessed (each amendment added code names), 22
  ACCEPT, TC-457, TC-468 and TC-475 RETURN. The derived act's first
  snapshot, tested read-only through `refresh_refusal`, refused over the
  two. The operator ruled: revert the two and act now. Their `detail` went
  back to the accepted text and WI-1050 was filed to re-land them,
  `0333b64f0`; re-acceptance `4e3e28a2f`, first acceptance `55e40f407`
  (each act commit needs the regenerated views, or the hook's freshness
  steps refuse it). `compose_act`: no act owed. `CURRENT.md` waits on three
  chains, from fourteen; trace drafts 25 to 3.
- 2026-11-22: F-3 (WI-1023) review round 1 over `73aa095ce..bcbc00bd6`, the
  design registry given as a TOML-verified diff without the three cells.
  Sol (low) in two halves, code 94 s and docs 54 s: the migrator turns CRLF
  into LF against LLR-407's "every other byte" (raised MAJOR by both halves,
  regraded MINOR: adopters carry the kit's `eol=lf` `.gitattributes`);
  multi-line literal strings (`'''`) are not handled (fails closed);
  SR-248 and LLR-403 omit the `Drafted` exemption of the no-test rule;
  LLR-263's rationale still names the Module cell. Hydrogen (low, 45 s)
  APPROVE. The coordinator added two from the second sitting's rule:
  LLR-244's and LLR-263's rewrites add parameter names to call
  signatures. All six adopted; a builder is answering them on the branch.
  WI-1051 to WI-1054 filed for this drill's kit leftovers. WI-1049 closed.
  `e93ae3fbe`.
- 2026-11-22: WI-1050 to WI-1054 critiqued (Sol and Hydrogen, all ten
  CHANGES-REQUESTED, every finding adopted): WI-1050 needs WI-1023 and
  settles TC-475 (narrowed; TC-428 and TC-429 point at LLR-395); WI-1052
  words three reading states; WI-1053's fork settled from
  `stack.ini.template` (the check reports itself dormant in files mode);
  `planmode = "none"` on all five. `a8e55cb1e`. F-3's round 1 answered by
  a builder (`4c105adf0`; red first for the CRLF and literal-string cases;
  567 passed over 18 modules); round 2 narrow, Sol and Hydrogen APPROVE;
  record `08ea43f55`. Merged `4335c1a4d`: statuses trunk's, LLR-244 the
  branch's text, LLR-257 trunk's reverted text, the three cells off every
  row (355 design rows and 422 test cases verified with tomllib against
  the expectation); the watermark LLR 407, SR 248, TC 484 from the branch,
  WI 1054 from trunk. Regen `d31ddce0c` (WI-1018 now names SR-221's stale
  wording). Smoke first stopped at `check_docs` on a link in F-3's spec one
  parent too deep, which the hook does not check; fixed `dc907c4c6`; smoke
  `3723 passed, 3 skipped` in 108 s, CPU 638.1 s. Unfiltered suite on
  `dc907c4c6`: `8282 passed, 31 skipped` in 32:10, no failure. Worktree and
  branch removed. The operator ruled F-3's batch act ("trace cells removed,
  requirement text unchanged"), to ride the third sitting's act.
- 2026-11-22: WI-1050 built (`maint/wi-1050`; LLR-257 re-amended with no
  code name at all, TC-457's unreadable-file test shown red against three
  deliberate breakages, TC-475 narrowed, TC-428 and TC-429 pointed at
  LLR-395). Review round 1: Hydrogen APPROVE; Sol one MAJOR dismissed (a
  generated evidence cell names its test by definition) and one NIT fixed.
  Merged `9ce559b84`, regen `867d6361e`; smoke `3724 passed, 3 skipped`.
- 2026-11-22: the third adjudication sitting. WI-1055 filed `982063eef`
  (38 tokens over 15 chains, the cell-only rows left to the batch ruling;
  brief 275K characters); Neon 444 s. Verdict `0c5440672`, recorded
  `8e08b3029`: 14 MEANING+BLESS, 1 CLARITY, 5 MEANING not blessed (LLR-244,
  SR-212, TC-239, LLR-263, TC-258), 5 ACCEPT, 9 RETURN (SR-248's chain).
  The act's first snapshot refused over the five; the operator ruled
  revert and act, as at WI-1049. Revert and WI-1056 filed `7b342d8b9`;
  re-acceptance `b86518820` (the copy drops the retired cells: the batch
  ruling), first acceptance `fe8db46b2`; `compose_act`: no act owed.
  `CURRENT.md` waits on four chains. WI-1055 closed.
- 2026-11-22 (third session): WI-1056 critiqued (Sol CHANGES-REQUESTED
  findings=3, Hydrogen CHANGES-REQUESTED findings=2; every finding
  adopted). The Done-when now says the tests are the row's and nothing is
  deferred. The Context says why the chains stay one row.
  `planmode = "single"` (Sol's choice over Hydrogen's `none`): the plan
  settles SR-248's split and LLR-406's SR. Record in
  `docs/reviews/2026-11-22-scope-critiques/WI-1056.md`.
- 2026-11-22 (third session): WI-1056's plan (`9548c30c1` on its branch)
  approved with two corrections. SR-221's and LLR-263's titles say "file",
  since a re-acceptance is per row. LLR-405 cites LLR-204's grammar rather
  than restating it. SR-248 splits into SR-248 (discharge), SR-249
  (placement) and SR-250 (the back-link reading); LLR-406 moves under a
  new SR-251 (generation); LLR-403's discharge clause goes to a new LLR-408
  (TC-485). Ranges: SR 249 to 252, LLR 408 to 412, TC 485 to 495. The
  leftovers launched beside it from `3c33b3783`, so their amendments ride
  the fourth sitting (ranges LLR 413 to 420, TC 496 to 511). WI-1053
  needed no code: TC-504 pins the existing dormant report and LLR-398
  states it. Review: Hydrogen APPROVE, Sol one MINOR dismissed (generated
  evidence). Merged `4cb091e79`, regen `af357a570`, smoke `3724 passed,
  3 skipped`. WI-1054 (TC-508 under SR-052 and LLR-113; flat legend names
  the component node) was reviewed in two rounds: round 1 Hydrogen APPROVE,
  Sol one MINOR adopted (TC-508's Expected narrowed to one invariant);
  round 2 Hydrogen APPROVE, Sol one MINOR fixed in the record. Merged
  `b486b1ea1` (watermark TC 508; TC-504 and TC-508 both kept), regen
  `b247dc55b`, smoke `3724 passed, 3 skipped`. TC-508 sits in phase 3, so
  `check_trajectory` warns that the closed phase 3 took new content until
  the fourth sitting accepts it. New scratch folders for the operator:
  `D:/rt1053`, `D:/rt1054`. IF-231's notes (Drafted) still describe the
  reach as through the owner's design rows only: a candidate for WI-1018.
- 2026-11-22/23 (third session): WI-1051 to WI-1054 built beside WI-1056
  and merged. WI-1051 `fb782bbc5`: both reviewers APPROVE. WI-1052
  `4e2ad727a`: Sol's code-name finding adopted, IF-217's data cell
  dismissed. Smoke after it failed the membership budget (3741 over 3740),
  re-stamped 3890 `ff5b15e4a`. WI-1056 built from its approved plan;
  review round 1 Sol one MAJOR on TC-481's refusal assertions, adopted;
  round 2 APPROVE. Merged `db6f47649` (watermark SR 251 and LLR 408 by
  `--bump-ids`), regen `b819f6dcb`. Smoke `3749 passed, 3 skipped`; the
  five modules the builder saw fail plus its own: `308 passed, 1 skipped`.
  The fourth sitting, WI-1057 (filed `ca5a7d9dc`; Neon about 8 minutes):
  all 9 amendments MEANING+BLESS, 16 ACCEPT, 2 RETURN (SR-251, TC-483).
  Verdict `c8d0a4453`, recorded `d41e8069f`. Re-acceptance `e9f6362cc`
  needed no ruling. First acceptance `072f93670` flipped 15 rows. The
  parent-first step refused LLR-406's flip under the returned SR-251, so it
  is held. Closed `a6d447b76` with WI-1058 (the returns) and WI-1059 (the
  derivation gap) filed. Every drill worktree removed, `wi1048` included.
  The operator gave a standing revert ruling (§0 step 2) and asked which
  long-term fix is right (§0 step 4).
- 2026-11-23 (third session, end): the operator pushed through `80d64a5f3`
  and ruled the row-scoped copy filed: WI-1060. `docs/status.md`'s resume
  note now points at §0.
- 2026-11-23 (fourth session): WI-1058, WI-1059 and WI-1060 critiqued.
  WI-1058: Sol CHANGES-REQUESTED findings=2, Hydrogen findings=1; both
  adopted (`planmode = "none"`, one row). WI-1059: Sol findings=4,
  Hydrogen findings=1; all adopted (`single`, a Trust section, the
  outcomes settled: a hold chains, an all-held verdict refuses, a held
  flip stays owed and marked, SR-231 unchanged, LLR-338 amended). WI-1060:
  Sol findings=2, adopted (the MAJOR in part: one traced-cell contract
  across Done-when 1 to 3, its rule the plan's); Hydrogen APPROVE.
- 2026-11-23 (fourth session): WI-1059's plan approved (`50d4d3fbe` on its
  branch; "waits" for "held", the hook's tier reader made public, a
  fixpoint over the parent-first findings, SR-231 and LLR-306
  unamended). WI-1058 built (no plan); review round 1 Sol and Hydrogen
  APPROVE (bare lines; Sol's log shows it read the code and tests).
  Merged `1204486b6`, regen `6925769b1`; smoke `3751 passed, 3 skipped`
  (109 s). The fifth sitting, WI-1061 (filed `c3ab6a8ee`, corrected to a
  first-acceptance sitting `0385b759e`; Neon 321 s): SR-251, LLR-406 and
  TC-483 all RETURN (live scope, the keyless condition, an all-or-nothing
  write). Verdict `bba8aeac3` with two launcher-caused wrapper lines
  removed (§9), recorded `4e3e9bf4b`; no act owed. Closed with WI-1062
  filed. Not filed: a standing report of verdicts with waiting flips
  (WI-1059's plan, noticed, not in scope).
- 2026-11-23 (fourth session, later): WI-1059 built from its approved
  plan. The builder's dodge of OI-30 D3's lexical guard (a constant the
  guard cannot see) was replaced by a named exemption in the guard, with a
  test that the exemption is narrow (`da3b7b2e3`). Review: Hydrogen
  APPROVE; Sol two MINORs on IF-296's and IF-308's `data` naming functions,
  dismissed (interface rows are off-spine; WI-1052's precedent). Merged
  `e44ee30b6`, regen `121ce2e00`; smoke `3760 passed, 3 skipped`. WI-1062
  critiqued (both APPROVE), built; the coordinator had it keep a leading
  byte-order mark (`977c7d49f`). Review round 1: Hydrogen APPROVE, Sol one
  MINOR (the failed move's temporary-file promise was unbounded), fixed in
  `cccf4026e`; round 2 both APPROVE. Merged `3dc548e1a`, regen
  `4279a7c33`; smoke `3764 passed, 3 skipped`. The sixth sitting, WI-1063
  (filed `6a585b473`; Neon 237 s, combined): LLR-338 and TC-368
  MEANING+BLESS; SR-251, LLR-406 and TC-483 ACCEPT. Verdict `e10a261cb`,
  recorded `f16f4e361`, re-acceptance `76192dab6`, first acceptance
  `43f711b6d` (three flips in one commit). No spine row owes an act.
  WI-1060's plan approved with D4 changed (an act that writes nothing
  stays refused); WI-1060 building.
- 2026-11-23 (fourth session, later still): F-4's plan approved for slice
  1 (of five), F-7's plan approved with D13 recorded and D15 evidenced;
  both building beside WI-1060. WI-1060's builder resumed after a server
  error (HTTP 500) with its red tests committed. WI-1064 filed from F-7's
  plan.
- 2026-11-23 (fourth session, end): WI-1060 reviewed. Round 1: Hydrogen
  APPROVE; Sol (code and docs halves) two MINORs adopted (a row's acting
  reviewer read at the row; the README's deletion rule) and four
  dismissed, the migrator's record step filed as WI-1065 for the
  operator's choice. Round 2: both APPROVE. Merged trunk-first on a
  temporary branch (`0794b602e`, regen `39f7b87a4`). The unfiltered suite
  there gave `8357 passed, 31 skipped` (41:58), no failure, and trunk was
  fast-forwarded to it; suite line recorded `52efaf6c4`. F-4's slice 1 was
  reviewed: round 1 had six Sol MINORs, fixed `690824531` (LLR-424 and
  TC-534 new); round 2 had both APPROVE, recorded `286ad02b4`. F-7 was
  reviewed: round 1 had Hydrogen APPROVE and Sol six findings, one MAJOR
  (LLR-480's two obligations, split to a new LLR-483 with TC-568), fixed
  `c319d6b9f`.
- 2026-11-23 (between sessions, operator): ruled WI-1065 as refined (c)
  and recorded it in the spec and §0 step 6 — keep SR-179 unchanged; in a
  record whose act ledger carries `kept`, skip copying live over record
  copies when the record is already in the current vocabulary, and refuse
  before writing any record file (including in the registry step) when
  the record still holds earlier vocabulary. Owes its scope critique
  before build.
- 2026-11-23 (fifth session): F-4's slice 1 (WI-1024) merged `6ed2cfc28`
  (D16: `Constrains` moved into `record_rows.ROUTED_TRACED_CELLS`; the
  watermark LLR 424 and TC 534; RESYNC both entries; a three-way
  cell-by-cell registry check, no cell changed by both sides; 571 passed,
  1 skipped over the modules both sides touched), regen `263b319df`; smoke
  `3796 passed, 3 skipped`. F-7 (WI-1027): trunk merged into the branch
  (`60d44150a`: LLR-244 joined, both sides' new rows kept, WI-1064's
  specref re-pointed, F-7's RESYNC entry re-anchored at `263b319df`, since
  `check_resync` reads the change's base as the merge-base with trunk); a
  builder moved blast radius onto the tree walk for a constraining design
  row too (`interface_reach`, `coherence._route`; LLR-421 and TC-531
  amended; this repository's reach byte-identical). Review rounds 2 to 5
  (narrow): round 2 Hydrogen APPROVE, Sol two MINORs adopted; round 3 (the
  merge's resolution by `git show --remerge-diff`, and the move) Hydrogen
  APPROVE, Sol one MINOR adopted in part (the tree built once per call of
  each walk, not once per coverage call; prose corrected); round 4
  Hydrogen APPROVE, Sol one MINOR (a linearity claim the fix added)
  adopted; round 5 Sol APPROVE. Merged `0303183a3` (clean), regen
  `97d4444bd` (its message corrects the merge's: the amendments owed were
  LLR-367, LLR-244 and LLR-257); smoke `3874 passed, 3 skipped`. Worktree
  and branch removed.
- 2026-11-23 (fifth session): the seventh sitting, WI-1066 (filed
  `123cd20f5`; 31 tokens, brief 339K characters, so sitting A stays
  separate; Neon 431 s): 17 amendments MEANING+BLESS, SR-207 MEANING not
  blessed; 12 ACCEPT, TC-560 RETURN. Verdict `581275692`, recorded
  `064859662`. Re-acceptance `dbe7da595` printed LEFT OWED for SR-207 and
  sitting A's 26 rows and completed: the first ledger entry carrying
  `kept`, no revert. First acceptance `8f45c0d5c` (LLR-480 to 483, TC-561
  to 568). Closed with WI-1067 filed to answer SR-207 and TC-560.
- 2026-11-23 (fifth session, later): WI-1069 filed and critiqued with
  WI-1064, WI-1065 and WI-1067 (Sol and Hydrogen, every finding adopted,
  `d62f3c74b`; records in `docs/reviews/2026-11-23-scope-critiques/`).
  WI-1067 built (SR-207 fronted and its retirement rule stated; LLR-245
  names the constrains link, the coordinator's ruling; TC-560 drives two
  more faults; new tests shown to catch mutations, since the behaviour
  existed), round 1 Sol and Hydrogen APPROVE, merged `844b851ce`, regen
  `f78cb0a57`; smoke `3882 passed, 3 skipped`. WI-1069's plan approved;
  WI-1064's plan approved (D3: SR-246, LLR-358, TC-397 left unamended;
  D7: a re-parent is caught by the standing finding in the hook), built,
  round 1 Sol and Hydrogen APPROVE. WI-1065's plan approved (D3 whole-run
  refusal; D7 the link step never opens the scratchpad), built, round 1
  Hydrogen APPROVE and Sol three MINORs ruled (§0 step 2). The hand-off
  written at the session's end with two builders still running (§0).
- 2026-11-23/24 (sixth session): WI-1064 merged `42519b754` (review
  recorded at the merge: Sol and Hydrogen APPROVE; the builder's
  `test_snapshot_readers` red not reproduced on trunk), regen `fb07bcaba`;
  smoke `3886 passed, 3 skipped`. WI-1069 review round 1: Hydrogen APPROVE;
  Sol, split in code and documents halves (the whole brief was 164K), one
  MAJOR in both (the RESYNC guidance: an act taken on a lane but not landed
  is refused at landing, since the merge slot re-judges each lane commit;
  now "take and land", with the recovery) and one MINOR (LLR-484's lone
  accepted group stays unlabelled; TC-571 names it; the `Drafted` collapse
  left to OI-71's case), both adopted, fixed `a8d4baad9`; round 2 both
  APPROVE. The builder's smoke re-stamp 3890 -> 4060 and new in-process
  module confirmed. Merged trunk-first on a temporary branch (`d4bc87a41`,
  regen `db107c829`); the unfiltered suite there gave `8514 passed, 31
  skipped` (36:10), no failure; trunk fast-forwarded. WI-1065 round 2:
  Hydrogen APPROVE, Sol one MINOR (a backslash-escaped backtick opened a
  code span), adopted, red first, fixed `54579f85e` (TC-427's method names
  the cases); round 3 both APPROVE. Merged `e489f8a03` (status.md's
  generated queue line took trunk's), regen `6fc3042b8`; smoke `3927
  passed, 3 skipped`. Worktrees wi1064, wi1065 and wi1069 removed, with
  `D:/review-tmp/2026-11-23-wi1065` and `-wi1069`.
- 2026-11-24 (sixth session): WI-1068 (sitting A) re-scoped `fbd50be29`:
  the 38 slice-1 tokens plus the 16 rows WI-1064, WI-1065, WI-1067 and
  WI-1069 owe (39 amendments, 15 first acceptances, 32 SRs); the brief
  387,509 characters, under the split bound, so one sitting; it shows the
  three link-only rows and all 21 constrains links.
- 2026-11-24 (sixth session): the eighth sitting, WI-1068 (Neon 589 s,
  combined): 15 amendments blessed (SR-211 CLARITY; SR-178, SR-207, SR-245,
  SR-247, SR-249, LLR-245, LLR-357, LLR-359, LLR-369, LLR-403, TC-195,
  TC-396, TC-427, TC-480 MEANING+BLESS), 24 MEANING not blessed (the 21
  link rows, since the brief shows neither the linked interface nor a
  link-only row's text, confirmed from the brief; LLR-167, TC-161; TC-398;
  four link rows also dropped clauses); 11 ACCEPT, 4 RETURN (TC-530,
  TC-571, LLR-423, TC-533). Verdict `51c6db6eb`, recorded `87746787d`,
  re-acceptance `86cb4f806` (LEFT OWED the 24, no revert), first
  acceptance `d4554561b`. Closed `d35dc2a52` with WI-1070 and WI-1071
  filed; both critiqued (Sol and Hydrogen, every finding adopted; the
  session-variable home settled on LLR-423), with this hand-off.
- 2026-11-24 (seventh session): WI-1070's and WI-1071's plans approved (D1
  to D12, D1 to D13 confirmed; TC-398's wording routed to WI-1071). Their
  findings filed as WI-1072 (a judged cell's identity-shaped line enters
  the binding) and WI-1073 (the component view header's placement
  sentence), `369f87dc4`. Trunk's `trace.py --strict` was red on LLR-484's
  "such as" since the eighth sitting's flip (§9); amended `855b4388f`.
  F-4's slice 2 built (36 of CMP-007's 38 interfaces reached; IF-049 and
  IF-144 carried to slice 3; IF-002, IF-003 and IF-016 added to slice 1's
  rows on the coordinator's answer).
- 2026-11-24 (seventh session): WI-1071 review round 1: Hydrogen APPROVE;
  Sol four MINORs (LLR-039's guide-edit clause bounded to a derived change,
  LLR-047's "dev-setup", LLR-300's one-obligation claim corrected in the
  Deliverable, TC-571's test asserting values), fixed `8c448c988`; round 2
  both APPROVE. Merged `b3570fbce`, regen `6d6605835`; smoke `3933 passed,
  3 skipped`. Slice 2 review round 1: Hydrogen APPROVE; Sol four MINORs,
  three adopted (LLR-019 "admitted", LLR-014's print rule, TC-586's
  locations) and LLR-495's parent dismissed; round 2 both APPROVE. Merged
  `88e589103` (watermark LLR 495, TC 588 from the branch, WI 1073 from
  trunk; three-way cell check clean), regen `d7e3a57df`; smoke `3936
  passed, 3 skipped`. WI-1070 review round 1: Sol and Hydrogen APPROVE (the
  deferred-import window's re-stamp 44 -> 46 confirmed). Merged
  `35adac5c0`, regen `7c9c5c940`; smoke `3956 passed, 3 skipped`.
- 2026-11-24 (seventh session): the ninth sitting, WI-1074 (filed
  `ee3f5288e`; 60 tokens, brief 344,194 characters; Neon 587 s, combined):
  49 amendments blessed (26 CLARITY, 23 MEANING+BLESS), every row with a
  moved link among them; LLR-014 MEANING (its unmeasured-budget line
  against IF-004), answered in F-4's slice 3; 10 ACCEPT. Verdict
  `efcdbed4f`, recorded `e8c7896c1`, re-acceptance `ed5ea710a` (LEFT OWED
  LLR-014), first acceptance `8fb0840df`, closed `9e8eb6e57`; smoke `3956
  passed, 3 skipped`. WI-1072 and WI-1073 critiqued (Sol and Hydrogen,
  every finding adopted: `planmode`, WI-1072's Trust section),
  `d1571e8fc`. F-4's slice 3, WI-1045 (plan first) and WI-1073 building.
- 2026-11-24 (seventh session, later): WI-1073 built (the component view
  header's placement sentence), review Sol and Hydrogen APPROVE, merged
  `bd3f004a9`, regen `1e8b2a28f`; smoke `3956 passed, 3 skipped`. WI-1072's
  plan approved (refuse at compose; D6's condition failed, so reservation
  refuses non-composed identity lines too), built; round 1 Hydrogen
  APPROVE, Sol two MINORs (the exact-match rule, the RESYNC guidance),
  adopted; round 2 both APPROVE. Merged `33407fb30` (RESYNC kept both
  entries), regen `0de9125ad`; smoke `3993 passed, 3 skipped`; a real
  amendment brief composes under the new check. WI-1045's plan approved
  (D1 to D12; the identity function stays in `acceptance_record`), built
  (33 definitions moved byte for byte into `landing_rules.py`, 989 -> 689
  SLOC); round 1 Hydrogen APPROVE, Sol one MINOR (the RESYNC names),
  adopted; round 2 both APPROVE. Merged `3bd545635` (163 passed over the
  modules it and WI-1072 share), regen `10d9ccc13`; smoke `3994 passed, 3
  skipped`. F-4's slice 3 built (71 of 76 CMP-008 interfaces, LLR-014
  answered, 48 tests); round 1 in five sessions (Sol code, C1, C2;
  Hydrogen C1, C2): Hydrogen APPROVE, Sol seven MINORs adopted; round 2
  both APPROVE. Merged `eb96d6298` (no slice-3 file imports a moved name),
  regen `3a187cd39`; smoke `4014 passed, 3 skipped`. WI-1075 filed
  `e12781779` from slice 3's IF-144 proposal and critiqued (Sol four
  findings, Hydrogen one, all adopted), with this hand-off.
- 2026-11-28 (eighth session, from the projects root): the tenth sitting,
  WI-1076 (filed `fa26be469`; 50 amendment tokens, slice 3's C1 and C2
  held as one, brief 297,839 characters; Neon 455 s, combined, amendment
  only): all 50 blessed, 24 CLARITY and 26 MEANING+BLESS, LLR-014 among
  them on slice 3's answer. Verdict `0f39e787a`, recorded `322890622`,
  re-acceptance `7422266b4` (act seq 200, none kept; the first snapshot
  tested read-only, `trace.py --strict` clean after it), closed with this
  line. No spine row now differs from its recorded copy; LLR-421, LLR-422,
  TC-531 and TC-532 stay `Drafted` for slice 5.
- 2026-11-28 (eighth session): WI-1075 and F-4's slice 4 launched in
  parallel from `b8e91e7cd` (IF-144 is CMP-007's, so slice 4 does not
  touch it; ranges WI-1075 LLR 516 to 518, TC 613 to 616; slice 4 LLR 519
  to 535, TC 617 to 635). WI-1075's plan approved (D1 to D13; D5 and D6
  left out to be filed; D7 option A, SR-183's unstamped repo; D10 changed:
  the census pins IF-144's checker count), built (18 checkers, 35
  subprocess cases in a slow module, 4 in the smoke tier; the complexity
  census names an absent baseline and labels a warn-mode divergence WARN;
  LLR-516, TC-613; IF-144 rewritten). Review: round 1 Hydrogen APPROVE,
  Sol one MINOR (the traceability check's DevStg-Impl arguments); round 2
  Sol one MINOR (the reference check's warn-first form; a re-sweep from the
  documents added 13 runs); round 3 Sol APPROVE. Merged `1f5439f1a`, regen
  `994631de8`; smoke `4020 passed, 3 skipped`, the census modules `88
  passed`. WI-1077 and WI-1078 filed `674e6cc49` (D5, D6). Worktree
  removed. Trunk's marks: SR 251, LLR 516, TC 613, IF 326, WI 1078.
- 2026-11-28 (eighth session, after the 14:10 rate-limit reset): WI-1077
  and WI-1078 critiqued (`8c534943e`: Sol's MAJOR on WI-1078 adopted, the
  naming added without changing what the gate fails; `planmode = "single"`
  for both), planned (WI-1078's D5 narrowed: IF-230 keeps its command
  form), built, reviewed and merged. WI-1078: round 1 Hydrogen APPROVE,
  Sol one MINOR (TC-639's `verifies` repeated IF-230; dropped), round 2
  Sol APPROVE; merged `a1438a0ed`, regen `12b3beec3`; smoke `4023 passed,
  3 skipped`. WI-1077: round 1 Sol and Hydrogen APPROVE; merged
  `81bdf052e` (RESYNC keep-both with the shared closing line restored),
  regen `10235afe1`; smoke `4025 passed, 3 skipped`. F-4's slice 4 built
  (96 of CMP-006's 97 interfaces; IF-075 left on TC-161, option (b);
  IF-308 linked to LLR-358; 59 accepted rows, 49 amended, 10 by the link
  alone; new LLR-526/TC-624, LLR-531/TC-629, LLR-534/TC-633); round 1 in
  five sessions (Hydrogen APPROVE both halves; Sol ten MINORs, nine
  adopted, one dismissed: four test cases changed in evidence only), round
  2 Hydrogen APPROVE and Sol one MINOR (LLR-393's Founded test), round 3
  Sol APPROVE. Merged `4fa830b8a` (registries joined, both sides appended
  whole rows; three-way check clean; watermark bumped to LLR 534; its
  message's "60 rows, 50 amended" should read 59 and 49), regen
  `b05eae61e`; smoke `4050 passed, 3 skipped`, slow modules `315 passed`.
  Interface coverage: 233 through a constraining design row, 6 through a
  naming case, none unreached.
- 2026-11-28 (eighth session): the eleventh and twelfth sittings, filed
  `0f90de0ce` (68 tokens composed to 435K, so slice 4's halves ran apart).
  WI-1079 (D1 and the census rows, 238,119 characters, Neon 453 s): 30
  amendments blessed (6 CLARITY, 24 MEANING+BLESS); ACCEPT LLR-516, TC-613,
  LLR-526, TC-624; RETURN TC-639 (it verifies LLR-242 alone while its tests
  drive four steps and LLR-516's protocol). Verdict `40d6caeba`, recorded
  `5e45f658f`, re-acceptance `dadba937d` (act seq 201; D2's 29 kept),
  first acceptance `4dbfcf1f8` (seq 202), closed `8c88df4d1` with WI-1081
  filed for TC-639. WI-1080 (D2, 224,415 characters, Neon 414 s): 29
  amendments blessed (11 CLARITY, 18 MEANING+BLESS); ACCEPT LLR-531,
  TC-629, LLR-534, TC-633. Verdict `4528280be`, recorded `5f46b6cfc`,
  re-acceptance `0200eb4fb` (seq 203, none kept), first acceptance
  `674816165` (seq 204), closed with this hand-off. No spine row differs
  from its recorded copy. Trunk's marks: SR 251, LLR 534, TC 639, IF 326,
  WI 1081.

- 2026-11-28 (ninth session, from the projects root): WI-1081 critiqued
  (`38c34ddcb`: Hydrogen APPROVE, Sol's `planmode` MINOR adopted as
  "single"), planned (D4's alternative taken: LLR-242's first sentence
  "reports no finding" with no frame), built; round 1 Hydrogen APPROVE, Sol
  one MINOR (the three unverified step descriptions, cut), round 2 both
  APPROVE. Merged `66091a5c3`, regen `4c8de47d2`; smoke `4050 passed, 3
  skipped`. TC-639 now verifies LLR-242, LLR-516 and IF-230. Filed WI-1082
  to WI-1084 (`8fb4d999e`), critiqued (`11b29c30f`; all three `planmode =
  "single"`, coverage bounds, WI-1082 kept one row with its order). WI-1082
  planned (D7's alternative: TC-159 narrowed to the driven corruption
  classes, a MEANING change), built; round 1 Hydrogen APPROVE, Sol one
  MAJOR (the lossy-write recovery now keeps and reconciles every registry
  the rerun rewrites), round 2 both APPROVE. Merged `1fa492683` (registries
  three-way clean), regen `c28a745c3`; smoke `4053 passed, 3 skipped`
  (membership 4,056 of 4,060). Filed WI-1085 from WI-1082's F1 and F2
  (`0d2fe90c6`), critiqued (`274dd611e`). Building: F-4's slice 5, WI-1084,
  WI-1085 (plan). WI-1083 waits for slice 5 (both change the traceability
  check's script).
- 2026-11-28 (ninth session, later): Sol's codex usage ran out at 20:57
  (reset 23:23). The operator ruled code reviews onto GPT-6 Luna through
  opencode-go (`opencode-go/gpt-6-luna --variant low --agent plan`, by file
  reference, a self-contained brief; scratch `mkluna.py`) as a same-family
  stand-in; `opencode/gpt-6.1-sol` needs pay-as-you-go credits and
  `openai/gpt-6.1-sol` failed its token refresh. WI-1084: Hydrogen and Luna
  APPROVE, merged `1f438f4f4` (RESYNC keep-both), regen `3737e82c3`; smoke
  `4057 passed`. F-4's slice 5 (WI-1024 closed): round 1 Hydrogen APPROVE,
  Luna four findings (LLR-042 now names SR-159's connectivity-undeclared
  class, re-graded MINOR; TC-301 narrowed; plan section 12's documents
  carried: the spine questions, two skills, the root README), round 2 both
  APPROVE; merged `60745b1d8` with `max-tests` 4060 -> 4225 (4062
  collected), regen `f068ae210`; smoke `4059 passed`. The coverage and
  repeat checks are strict on trunk. WI-1085: Hydrogen APPROVE, Luna one
  MINOR dismissed (padded integer, pre-existing N1); merged `75fa1f31f`
  (`max-tests` reconciled 4225 -> 4235, 4070 collected), regen `5c346c85a`;
  smoke `4067 passed`. The thirteenth sitting, WI-1086 (filed `79a77f393`,
  16 tokens, 220,378 characters, Neon 380 s): all 11 amendments blessed
  (MEANING+BLESS), ACCEPT LLR-421, LLR-422, TC-531, TC-639, RETURN TC-532
  (its only system requirement constrains nothing). Verdict `b160ab7ca`,
  recorded `c573155e1`, re-acceptance `1642abda7` (seq 205), first
  acceptance `78ad79bf5` (seq 206), closed `c6b482448` with WI-1087 filed;
  smoke `4067 passed`. No spine row drifts; TC-532 is the one `Drafted`
  spine row. Filed WI-1088 (the six naming-case interfaces) and WI-1089
  (the converter's empty-id row and padded integer) `b912c3250`; WI-1087 to
  WI-1089 critiqued by Luna and Hydrogen `5c89676de`. Building: WI-1083,
  WI-1088, WI-1089 (plans), WI-1087 (direct).
- 2026-11-28 (ninth session, end): WI-1087 built (no code change; the new
  test failed against a breakage that reads no requirement's constrains
  cell), Sol (back after its reset) and Hydrogen APPROVE, merged
  `6569e83b9`, regen `37040d7ed`. WI-1089 planned (`137ea2e7f`), rulings
  sent, both build commits in; WI-1083's plan approved (`b3d09366b`);
  WI-1088 in its plan phase. Hand-off written with the three builders in
  flight.
- 2026-11-29 (tenth session, from the projects root): smoke on trunk
  after WI-1087's merge, `4068 passed, 3 skipped` (`8942638a1`). WI-1089
  reviewed (Sol and Hydrogen APPROVE, findings=0, `4c6f59e27`), merged
  `78ed9450f` (generated files from trunk; the low-level and test-case
  registries three-way clean), regen `60d9b395f`; smoke `4075 passed, 3
  skipped`. WI-1088's plan answered: D1's alternative, cluster 1 filed as
  WI-1090 (`9df66ac37`, critiqued `a82ca9c7a`, both APPROVE); plan revision
  2 `334f22e92`; mid-build, TC-665 minted for LLR-564 (an accepted case may
  not verify a `Drafted` row) and TC-317 gains SR-237. WI-1083's builder
  re-launched for rule 5's test set and the close-out; F-5's plan phase
  launched at `a82ca9c7a`.
- 2026-11-29 (tenth session, later): WI-1083 closed out by its
  ninth-session builder (`86d539f89`; a second, tenth-session run of its 70
  importer modules gave `2541 passed, 2 skipped`), Sol and Hydrogen
  APPROVE, merged `8b13b0096` (RESYNC keep-both), regen `a07e7ffac`; smoke
  `4075 passed`. F-5's plan `b66bdcb76` answered (five slices; slice 1
  building). WI-1088 built (TC-665 minted, TC-317 gains SR-237, LLR-564
  keeps "enabled or not" with a test); round 1 Hydrogen APPROVE, Sol one
  MINOR (the blackout code's implementing tags still named LLR-300, fixed
  `e6f866e0a` with a RESYNC entry), round 2 both APPROVE; merged
  `16eb6c961` (watermark took the branch's then `--bump-ids`), regen
  `6d8e24171`; smoke `4081 passed`. The fourteenth sitting, WI-1091 (filed
  `e7b262c22`, 9 tokens, 291,275 characters, Neon 401 s): all 4
  amendments blessed (LLR-165, TC-159, LLR-300 MEANING+BLESS; TC-317's
  link CLARITY), ACCEPT LLR-565, TC-664, TC-532, RETURN LLR-564 and TC-665.
  Verdict `664f5f7a4`, recorded `1a33506ab`, re-acceptance `f0f09299b`
  (seq 207), first acceptance `a467a0b10` (seq 208), closed `b1296a572`
  with WI-1092 filed; smoke `4081 passed`. WI-1092 critiqued `87131a323`
  (both APPROVE). Building: WI-1092, WI-1090 (plan), F-5 slice 1.
- 2026-11-29 (tenth session, later still): WI-1090's plan `efbb4037a`
  approved; building. WI-1092 built (TC-339's `verifies` drops IF-274 and
  IF-275 by ruling, `f3a741313`), Sol and Hydrogen APPROVE, merged
  `88dae1f54`, regen `55f333a24`; smoke `4082 passed`. The fifteenth
  sitting, WI-1093 (filed `266487c40`, 3 tokens, 74,918 characters, Neon
  296 s): TC-339 MEANING+BLESS, ACCEPT LLR-564 and TC-665. Verdict
  `299ab8983`, recorded `b0762c1d8`, re-acceptance `4840bfeb6` (seq 209),
  first acceptance `7937ec726` (seq 210), closed `e6119cff3`, regen
  `eee537b89`; smoke `4082 passed`. No spine row drifts or is `Drafted`.
- 2026-11-29 (tenth session, WI-1090): built from plan `efbb4037a`
  (LLR-270 whole, 81 clauses kept, 7 narrowed; five test cases' texts
  amended; 40 new tests, each red first); round 1 Hydrogen APPROVE, Sol two
  test-determinism MINORs (N24's bounded hash search, N39's timer; fixed
  `a97941c15`); round 2 Sol one MINOR (N39's red not deterministic; fixed
  `753417174`, 20 red of 20 under the breakage); round 3 Sol APPROVE.
  Merged `3b215054b`, regen `fe6c01d2a`; smoke `4130 passed`. Coverage:
  all 239 interfaces through a constraining design row. The sixteenth
  sitting, WI-1094 (filed `8334293d9`, 6 tokens, 71,883 characters, Neon
  262 s): all 6 MEANING+BLESS. Verdict `54e09d0e5`, recorded `2ef8630fa`,
  re-acceptance `d9b9558fa` (seq 211), closed `f2601e7c1`, regen
  `5b742b56e`. No spine row drifts or is `Drafted`.
- 2026-11-29 (tenth session, F-5 slice 1): built (`4bf383e55`), the
  coordinator's four rulings applied (`05e3bf2a1`: the writer stays in
  `arch_tags`; the console cuts the two new classes; PascalCase as the spec
  defines; re-stamps confirmed); round 1 Hydrogen APPROVE, Sol (code and
  document halves) five MINORs: duplicate bodies dismissed, the merge rider
  now warns during warn-first, any row change selects an interface (fixed
  `f7f6df8ce`); round 2 both APPROVE. Merged `daab741e2` (registries and
  RESYNC joined keep-both, three-way clean; watermark from the branch then
  `--bump-ids`), regen `f8b91907a`; smoke `4147 passed`. Slice 2 launched.
- 2026-11-29 (eleventh session, from the projects root, after a
  `/clear`): the tenth session's slice 2 builder was still running as this
  session's sub-agent and finished slice 2 (`c1efa2fb8..6aace6fbb`). The
  coordinator ruled its open items (a RESYNC entry, since the check counts
  shipped paths; all 13 D7 proposals granted; section 16's undriven
  clauses driven or cut, and six brought back ruled; SR-006 amended to
  LLR-006; no close-out until slice 5) and confirmed that the 34 changed
  scripts keep their syntax trees once docstrings are removed. Round 1:
  Hydrogen APPROVE, Sol five MINORs (IF-036's comparison rule into
  LLR-022; a socket-and-timeout test made deterministic; the skip line's
  reason driven; IF-088's kind; IF-254's STALE line into LLR-281), fixed
  `87a796315..7a4ea7c0a`; round 2: Hydrogen APPROVE, Sol one MINOR (the
  RESYNC entry's help-text claim), fixed with the rulings on section 19.4
  `53b174ddb..91f55d828`; round 3 both APPROVE (`080fc6aae`). Merged
  `9a2f2ded7` (clean), regen `913b7a228`; smoke `4179 passed, 3 skipped`.
  The seventeenth sitting, WI-1095 (filed `b90db706e`, 72 tokens, one
  sitting at 191,847 characters, Neon 308 s): all 72 MEANING+BLESS.
  Verdict `564a5d94f`, recorded `3f57842bc`, re-acceptance `627e0c287`
  (seq 212), closed `919147e33`, regen `57a7cbd72`; smoke `4179 passed`.
  No spine row drifts; LLR-581 to 584 and TC-691 to 694 stay `Drafted`.
  Slice 3 launched at `57a7cbd72`.
- 2026-11-29 to 30 (twelfth session, from the projects root, after a
  `/clear`): the operator moved prose reviews to Neon low and asked for a
  consistency and consolidation check of the queue: no row obsolete, §2
  rewritten, §3.8 recorded with the operator's rulings (R1 to R6 kept
  here; WI-1034 folded into WI-1032 and WI-1033; WI-1033 declares the
  drill's reviewer routes), `609f4c268`. The eleventh session's slice 3
  builder was still running and finished slice 3; the coordinator's
  rulings (23 D7 granted and checked true, IF-089's refused as false, the
  brought-back clauses settled) `688e9a495`; round 1 Sol (two halves) and
  Neon low one shared MINOR (LLR-001), fixed `e0b43bf7c`, record-only
  `63827749b`; round 2 both APPROVE. Merged `56264177d` (generated views
  from trunk), regen `f1c3a01e6`; smoke `4206 passed, 3 skipped`. The
  eighteenth sitting, WI-1096 (filed `368b77aa7`, 44 tokens, 152,829
  characters, Neon 324 s): 38 MEANING+BLESS, 2 CLARITY, 4 MEANING
  (LLR-238, TC-233, LLR-239, TC-234). Verdict `67773adb0`, recorded
  `9fd8dcddb`, re-acceptance `5f8e32a6f` (seq 213), closed `af48c5cdd`
  with WI-1097 filed. Slice 4 launched at `af48c5cdd`. WI-1097 critiqued
  `09d0a5d4d`, built `7d36adcbf..3508cceb8`, both APPROVE, merged
  `301bc972e`, regen `fb708831b`; smoke `4206 passed`. The nineteenth
  sitting, WI-1098 (filed `ec28eb72f`, 6 tokens, 39,021 characters, Neon
  146 s): all six MEANING+BLESS. Verdict `782531a9a`, recorded
  `a05b48fd8`, re-acceptance `fba35b5aa` (seq 214), closed `a5b2eace2`.
  No spine row drifts.
- 2026-11-30 (twelfth session, later): F-5 slice 4 built (eleven commits
  `2ec87cb3f..b7ffc5711`); the coordinator's rulings (19 D7 granted; SR-154,
  SR-243, SR-231 amended in the slice; LLR-246's unread-delta fail-open
  withdrawn from the row; IF-092's restore E on LLR-151) `8bcf6dbcf`;
  round 1 Sol code half and Neon low APPROVE, Sol document half two MINORs,
  fixed `ea5d27f10`; round 2 both APPROVE. Merged `55cbc473b` (generated
  views from trunk; both sides' SR edits kept), regen `8f54ac197`; smoke
  `4229 passed, 3 skipped`. The twentieth sitting, WI-1099 (filed
  `04f4a5588`, 56 tokens, 277,323 characters, Neon 335 s): 53
  MEANING+BLESS, 3 MEANING (SR-154, LLR-044, TC-046 against SN-026).
  Verdict `e9e4701c9`, recorded `3cda60523`, re-acceptance `b0945e972`
  (seq 215), closed `5e31dceb7`. Slice 5 launched at `5e31dceb7`; SN-026's
  choice put to the operator (§0).
- 2026-11-30 (twelfth session, close-out): the operator ruled SN-026
  option (a) (amend the need, sit it with SR-154, LLR-044 and TC-046);
  WI-1100 filed `3de52fae0` and critiqued (Sol and Neon low, both APPROVE),
  its builder brief ready, not launched. Slice 5's builder still running at
  close-out. The session closed at the operator's word (context full);
  resume at §0's "Next, in order".
- 2026-12-01 (thirteenth session): slice 5 ruled `beff8c63f` (the
  opt-out exemption with SR-248 citing SN-012; the hand-over's fail-opens
  not obligations), reviewed (round 1 Sol three MINORs fixed `5bc1135ab`,
  round 2 both APPROVE), merged `064910428`, regen `5e47fa1ab`, smoke
  `4235 passed, 3 skipped`; WI-1025 closed. WI-1100 built (Claude builder)
  with the coordinator's rulings `5d84d9978`, both APPROVE, merged
  `74f4148c6`, regen `ec377ef66`, smoke `4235 passed, 3 skipped`. The
  twenty-first sitting, WI-1101 (filed `c7c00a66e`, 15 tokens, 251,023
  characters, Neon high about 8 minutes): 6 MEANING+BLESS re-accepted
  `a4aa0bb82`, 3 accepted `877c778bf`, 5 returned (WI-1102), SN-026
  MEANING for the operator; verdict `a193110b2`, recorded `2c9d58de0`,
  closed `7c6c133a1`. The operator signed SN-026 (re-accepted `55fd66247`)
  and ruled F-6's roles (tags only). WI-1102 critiqued `55cdbde83`; its
  plan by agy Neon high (§6's new planner route).
- 2026-12-02 (thirteenth session, later): F-6 (WI-1026) built, reviewed in
  two rounds, merged `1a7a763d4` (regen `2180575fc`, smoke `4257 passed, 3
  skipped`). The twenty-second sitting WI-1103: 4 re-accepted, 13
  accepted; closed `597e0dcaf`. F-8 slice 1 building from `a54937c7f`.
- 2026-12-02 (thirteenth session, later): F-8 slice 1 merged `4ca90aadb`
  (smoke `4285 passed`); WI-1104 and WI-1105 filed; the twenty-third
  sitting WI-1106 (3 re-accepted, 1 accepted, 4 returned to slice 2),
  closed `f782326cf`; slice 2 building.
- 2026-12-02 (thirteenth session, later): F-8 slice 2 merged `6670d43ff`
  (smoke `4285 passed`); the twenty-fourth sitting WI-1107 all blessed and
  accepted, closed `76037cb76`; slice 3 building.
- 2026-12-02 (thirteenth session, close-out): F-8 slice 3 built (27 rows,
  50 tests), the coordinator's rulings on its eight held rows sent and
  being applied when the session closed at the operator's word (context
  full); LLR-187 moved to WI-1105 (`4c74b161a`). Resume at §0.
- 2026-12-05 (fourteenth session): F-8 slice 3 reviewed (round 1 three
  findings fixed `8de7ef942`, round 2 both APPROVE), merged `6e12b291d`
  (regen `7c4dc8a14`, smoke `4317 passed, 3 skipped`); the twenty-fifth
  sitting WI-1108: 60 re-accepted `f9aed7f12`, 5 MEANING owed to slice 4,
  closed `494d57a95`; slice 4 building from `494d57a95`.
- 2026-12-05 (fourteenth session, later): F-8 slice 4 ruled (seven held
  rows to the code), reviewed (round 1 five MINORs fixed `6a72bd1f4`,
  round 2 both APPROVE), merged `4e8b703ff` (regen `52f973a06`, smoke
  `4335 passed, 3 skipped`); the twenty-sixth sitting WI-1109 all 73
  blessed `586dd6039`, closed `ba9257961`; slice 5 building from
  `ba9257961`.
- 2026-12-05 (fourteenth session, later): F-8 slice 5 ruled (ten held
  rows to the code), closed out, reviewed (round 1 four MINORs fixed
  `50b0bc2eb`, one dismissed; round 2 both APPROVE), merged `7f8c97065`
  (regen `de486f7ea`, smoke `4398 passed, 3 skipped`); WI-1110 filed with
  WI-1018 narrowed (`14f6d4b48`), all 92 blessed `dad58cb8a`, closed
  `21be081b9`. **F-8 closed.** Worktree removed; WI-1104 planned by agy
  (`0dc6bd032`, D1 to D5 answered). Closed out at the operator's word:
  WI-1039 next, on a quiet box.
- 2026-12-06 (fifteenth session): WI-1039 planned by agy Neon high with
  its own quiet measurements (`b4bd7f3ac`, D1 to D6 answered), built
  (`4c34ad969`, `c20613a9d`: four whole moves, seven verbatim splits, 253
  cases to the full tier, `max-tests` 4315), Sol and Neon low APPROVE in
  one round (`f06744e69`), merged `5d7a48dfb` (regen `6baa0230c`, smoke
  `4145 passed, 3 skipped`, CPU 428.8 s within 540). Worktree removed.
  Next: WI-1104's build (merge trunk into its branch first).
- 2026-12-06 (fifteenth session, later): at the operator's direction the
  test-tiers review's B1, B2 and B3 filed and critiqued (WI-1111 re-scoped
  to ship in the kit; WI-1112 first, held for the operator's cache-or-audit
  choice; WI-1113 after WI-1111). WI-1104 built, ruled, reviewed in two
  rounds and merged `f59906d4e` (smoke `4147 passed, 3 skipped`); WI-1114
  filed from its review; the twenty-eighth sitting WI-1115 all blessed and
  accepted (`e5e8680e5`, seq 228; `7931ea567`), closed `722bfaa86`. No
  drill worktree open. Next: WI-1112 once the operator rules.
- 2026-12-06 (fifteenth session, later still): WI-1112 ruled (the cache),
  planned, built, reviewed in two rounds and merged `c6c0e0fb1`; the
  trajectory check about 25 s warm (from 90 to 96 s), the hook step about
  26 s; the twenty-ninth sitting WI-1116 re-accepted LLR-249 and TC-243
  (`61cd3314f`, seq 230), closed `32accd49b`. Next: WI-1111's planner.
- 2026-12-06 (fifteenth session, evening): WI-1111 planned (D1 to D9
  answered `b341b028e`) and building; WI-1114 critiqued, built, reviewed,
  merged `3446971b7`, sat (WI-1117, seq 231) and closed `84b275ec4`. No
  spine row drifts or is `Drafted`.
- 2026-12-07 (fifteenth session, close-out at the operator's word: "after
  the sitting please close out the hand-off"): WI-1111 reviewed in three
  rounds and landed `67bd7be36` through the new landing step (first run
  refused on a CRLF working copy, second `9541 passed, 31 skipped`); the
  thirty-first sitting WI-1118 re-accepted LLR-006 and TC-006 (seq 232),
  accepted five design rows waiting on SR-252, returned twelve to WI-1119
  (filed); closed `d8c2d1617`. WI-1115 to WI-1118's Deliverables corrected
  (`9003f6c46`). No drill worktree open. Resume at §0: WI-1119, then
  WI-1113.
- 2026-12-07 (sixteenth session, from the projects root): WI-1119 critiqued
  (its open choices settled from the code), built, reviewed in two rounds
  and landed `4963b2056`; WI-1120 filed, critiqued, planned by agy, built,
  reviewed in one round and landed `0bc7a0934` (its first run refused
  sixteen old CRLF documents on trunk, fixed); WI-1113 planned by agy,
  built, reviewed in two rounds and landed `306fb1c7f`; the thirty-second
  sitting WI-1121 (17 accepted, SR-252 and TC-727 returned) and WI-1122
  (both critics APPROVE, two review rounds, landed `1cfd32615`); the
  thirty-third sitting WI-1123 in two sessions (the first's row lines
  unreadable to the act) accepted SR-252 and TC-727, SR-252 flipped
  `dd4f2e1b6` and restated under one `shall` `0e0cc9c2f`; the seventeen
  waiting flips held by eight strict-trace findings (WI-1124); WI-1124 and
  WI-1125 filed and critiqued `70eda9bbe`. Resume at §0.
- 2026-12-07 (sixteenth session, later): WI-1124 (contract homes) and
  WI-1125 (the verdict check counts the act's rows) reviewed and landed
  (`1b2260274`, `11840dbfc`), each merge first taking IF-332's cell change
  to the side that lacked it; the thirty-fourth sitting WI-1126 (dry-run
  first) re-accepted nineteen amendments and accepted LLR-611, after which
  the earlier sittings' waiting flips were taken; LLR-615 and TC-731
  returned to WI-1127. Closed `f836038bc`. Resume at §0.
- 2026-12-07 (sixteenth session, late): WI-1127 critiqued (both APPROVE),
  built, reviewed (both APPROVE) and landed `99b392c88`; the thirty-fifth
  sitting WI-1128 accepted LLR-615 and TC-731 (`4ffc4da31`): SR-252's
  chain accepted whole; no spine row `Drafted` or drifting. Next: F-10.
- 2026-12-08 (sixteenth session, close-out at the operator's word: "wrap up
  after the sitting"): F-10 (WI-1030) planned by agy, built, reviewed in
  three rounds, its first landing refused on a pinned interface list (fixed
  `d0f75d7f4`), landed `fa0a55421`; the thirty-sixth sitting WI-1129
  re-accepted TC-431, accepted eight of F-10's rows waiting on SR-253 and
  returned nine to WI-1130 (filed); closed `215e7d1b7`. Planning moves to an
  Opus planner. Resume at §0.
- 2026-12-08/09 (seventeenth session): WI-1130 critiqued, built and
  landed `90fa18661`; the thirty-seventh sitting WI-1131 (the first on an
  Opus sub-agent) returned SR-253's four to WI-1132, landed `7dade3c7d`;
  F-9 (WI-1029) planned by an Opus planner, built and landed `344d4a316`;
  the thirty-eighth sitting WI-1133 accepted SR-254 and six and returned
  five to WI-1134 (landed `96fb515d5`), with WI-1136 filed from its build
  (landed `48dca4dea`); the thirty-ninth WI-1135 accepted SR-253, its chain
  flipped but for LLR-631 and TC-751, LLR-631 returned to WI-1137 (landed
  `067c967c3`); the fortieth WI-1138 and the forty-first WI-1140 (acts
  `0cf4e02a3`, `6d583f104`) left TC-071, LLR-638 and TC-751 to WI-1139 and
  WI-1141. The session ended mid-close-out of WI-1140.
- 2026-12-09 (eighteenth session, resumed from the seventeenth's export):
  WI-1140 closed `c7fe56a5e` with WI-1141 filed; WI-1141 critiqued (both
  APPROVE), built, reviewed in two rounds and landed `c0ff644ae`; WI-1139
  finished by a fresh builder from its predecessor's staged work, reviewed
  in two rounds and landed `ab31c1958`; the forty-second sitting WI-1142
  (filed `ed46440db`, dry-run first) accepted LLR-638 and TC-751
  (`83b81f1d1`: SR-253's chain whole), returned TC-758 and left TC-071's
  amendment unblessed, both to WI-1143 (filed, closed `70c601560`). Resume
  at §0.
- 2026-12-10 (nineteenth session, from the projects root): WI-1143
  critiqued (both APPROVE, `2e352fa3e`), built, reviewed in one round
  (both APPROVE) and landed `96271043c`; the forty-third sitting WI-1144
  (filed `988f18160`, dry-run first) accepted TC-758 (`0b1313494`:
  SR-254's chain whole) and left TC-071's amendment unblessed a third
  time; closed `19b0c4b5b`, WI-1145 filed. Resume at §0.
- 2026-12-10 (nineteenth session, later): WI-1145 critiqued, built,
  reviewed (both APPROVE) and landed `bb829e76b`; the forty-fourth
  sitting WI-1146 (SR-155's chain appended to the brief) left TC-071
  unblessed a fourth time for two Method gaps, the rest ruled matching
  LLR-071; closed `360eefd25`, WI-1147 filed and critiqued (`ecddb8e09`),
  building. Resume at §0.
- 2026-12-10 (nineteenth session, close-out at the operator's word:
  "please close out to the handoff when a good opportunity arises"):
  WI-1147 reviewed (both APPROVE) and landed `76c2d641a`; the
  forty-fifth sitting WI-1148 (SR-155's chain appended) blessed TC-071,
  re-accepted `a5415c1e0`; closed `423622b2f`. No spine row `Drafted` or
  drifting; no drill worktree open. Resume at §0.
- 2026-12-10 (twentieth session, from the repository root): SN-037 ruled
  (a) (`f8980c281`); WI-1149 filed `ce0cf371c` and critiqued
  `e390533e7`; WI-1105 planned by an Opus planner, built, reviewed (both
  APPROVE) and landed `269cc6a51` (`9648 passed, 31 skipped`), regen
  `286817208`; the forty-sixth sitting WI-1150 (filed `0268e0610`)
  re-accepted SR-162 (`04f9b116f`), blessed SN-037 for the operator's
  signature and left SR-159, LLR-187 and TC-182 unblessed; closed
  `4709efb28`, WI-1151 filed, critiqued `0d404e86a` and building.
  Checkpoint `bd511048c`.
- 2026-12-11 (the twentieth session, later, and the twenty-first, resumed
  from its export; close-out at the operator's word): WI-1151 built,
  reviewed in two rounds and landed `f6e4d4682` on the fourth landing run
  (`9650 passed, 31 skipped; landing tree f22e90bdd`), regen `57384f3a5`. Before it, trunk fixes
  `fde97eb22` and `d1b630f11` for another session's orphaned effort doc,
  and a third run killed with the twentieth session. No drill worktree
  open. Resume at §0.
