+++
id = "WI-1024"
title = "An LLR or SR names the interface it constrains, and every interface reaches an executable test through a requirement"
workstream = "process"
sr_refs = ["SR-157", "SR-159", "SR-211"]
specref = ""
needs = ["WI-1023"]
buildtier = "strong"
safety_class = "ordinary"
priority = 2
planmode = "single"
supersedes = "WI-1015"
+++

## Deliverable

Built in five slices on the maintenance branch `maint/wi-1024`, each merged to
trunk in turn and judged by the automated adjudication sittings the plan
batched (D10, D11): slice 1 at `bba30552f` (merged `6ed2cfc28`), slice 2 at
`ec188f984` (`88e589103`), slice 3 at `d7e3a57df` (`eb96d6298`), slice 4 at
`b8e91e7cd` (`4fa830b8a`) and slice 5 at `38c34ddcb`, from the confirmed
[plan](../../../plans/WI-1024/plan.md) (D1 to D21). Each slice's record holds its
changes, tests, clause accounting and acts:
[slice 1](../../../plans/WI-1024/slice-1.md) (the mechanism, CMP-009 and the four
`external:` rows), [slice 2](../../../plans/WI-1024/slice-2.md) (CMP-007),
[slice 3](../../../plans/WI-1024/slice-3.md) (CMP-008),
[slice 4](../../../plans/WI-1024/slice-4.md) (CMP-006) and
[slice 5](../../../plans/WI-1024/slice-5.md) (the strictness and OI-43's
retirement). This section points at them rather than repeating them.

**Per Done-when item.**

1. **The cells** (met, slice 1 §1): `constrains` on SR and LLR rows,
   `dimensions` and `out_of_domain` on LLR rows, declared in the schema, the
   carrier and the templates; a dead, non-interface or example id, a
   `dimensions` cell the permutation grammar refuses, an `out_of_domain` that
   is not one sentence and a companion cell on a row constraining nothing are
   each a `trace.py --strict` finding, and an empty list is refused on read.
   The missing-companion line stays a warning (operator, 2026-11-21).
2. **The derived check** (met, slices 1 and 5): `kitlib.spine.interface_reach`
   and `coherence.interface_coverage`; each interface whose reach holds no case
   the harness runs is a finding naming it, one reached by observation cases
   alone is a finding saying so, and a count line gives the routes.
3. **The repeat check, per pair** (met, slices 1 and 5): a name redundant for
   every LLR and SR the case verifies is a finding under `trace.py --strict`,
   never the commit hook's `--strict-integrity`; the mixed case is not.
4. **Every live interface reached** (not wholly met; deviation by the
   coordinator's ruling, below): 233 of the 239 live interfaces reach a run
   test case through a constraining design row; six are reached through a
   naming test case alone; none is unreached and none is reached by
   observation alone; no SR carries `constrains`. The four `external:` rows
   (IF-032, IF-036, IF-041, IF-277) are reached through constraining LLRs
   (slice 1 §3). No interface was retired. No LLR carries `dimensions` or
   `out_of_domain` (D21: no test drives an out-of-domain behaviour for any
   constraining row; slice 1 §3 names four rows whose input the grammar
   fits); the counts are below. New rows were `Drafted`; amended accepted rows
   kept their status and showed as drift. Every act owed was listed per slice
   (each record's §5) and is listed for slice 5 below.
5. **Strict; OI-43 retired** (met, slice 5): the coverage and repeat findings
   fail `trace.py --strict`; `check_trajectory`'s direct seam-to-TC check, its
   total line, its allowlist rules and `docs/if-tc-coverage-allow` are
   deleted; OI-43's `decision` cell carries a dated clause pointing here.
6. **The readers** (met, slice 1 §1): placement, blast radius, the component
   view, the dashboard's design-row detail, the build brief, the
   knowledge-pack advisory and the interface-form gate's fallback read
   `constrains`; interface coverage counts LLR and SR `constrains` alike.
7. **RESYNC** (met): slice 1's entry ("Requirement rows name the interfaces
   they constrain ... [since bba30552f]") and slice 5's ("Every interface
   reaches an executable test case ... [since 38c34ddcb]"), after WI-1023's.
8. **Checks and tests** (met): `trace.py --strict` and `check_trajectory.py
   --strict` clean at each slice's tip; red first for each finding class and
   the missing-cell warning (slice 1 §2), for the mixed case (slice 1 §2), and
   for the strict findings and OI-43's retirement (slice 5 §2); every importer
   of a changed module ran green (each record's §2).

**The documents (plan §12), done.** `PROCESS.md` §4 states the LLR's
`dimensions` and `out_of_domain` (slice 1) and §8 the derived coverage rule
and the repeat rule (slice 5); `PROCESS_OPTIONS.md`'s seam-TC paragraph
became the derived rule; the registry machinery reference and the
enforcement audit carry the cells, the reach and the two findings; the
interface registry header (live and template), `EXAMPLE.md` and the
byte-budget skill's stamps follow. In slice 5's review round 1 the rest of
§12 was carried: the spine questions' §0 asks of each `constrains` link
whether the interface carries what the row constrains (and §3's placement
sentence names the cell), the spine-authoring and registry-hygiene skills
state the relation and the two findings (each in its three byte-equal
copies), and the root README's interfaces row no longer says the
requirement is reached through the owner or that every interface is backed
by a contract test a TC cites. Each states the rule once and points at
`PROCESS.md` §8.

**The interface coverage at the close** (slice 5's tip):

    interface coverage: 239 interface(s): 233 through a constraining design row, 0 through a constraining requirement, 6 through a naming test case, 0 by observation alone, 0 unreached
<!-- fig: cmd="python project-trajectory/scripts/trace.py --root . --strict" rev="a10902a64" -->

No repeated name is reported.

**The companion cells, by interface channel** (for the operator's later
strictness call; answer 5 of slice 5's brief). 138 design rows constrain an
interface; none carries `dimensions` or `out_of_domain`, and no SR carries
`constrains`. Per channel, the live interfaces, the (row, interface) pairs
and the distinct design rows, each with both companion cells and without:

| Channel | Interfaces | Pairs with / without | Design rows with / without |
|---|---:|---:|---:|
| bytes | 4 | 0 / 6 | 0 / 6 |
| call | 103 | 0 / 110 | 0 / 72 |
| cli | 23 | 0 / 22 | 0 / 21 |
| env | 2 | 0 / 3 | 0 / 3 |
| exit-code | 39 | 0 / 40 | 0 / 37 |
| file | 53 | 0 / 56 | 0 / 44 |
| git | 2 | 0 / 2 | 0 / 2 |
| stdout | 13 | 0 / 12 | 0 / 12 |
<!-- fig: cmd="tomllib over docs/requirements/low-level-requirements.toml and docs/requirements/interfaces.toml: each live LLR's live constrains ids, counted by the interface's channel, a row counted once per channel" rev="a10902a64" -->

A row constraining interfaces of two channels counts in each, so the row
column sums past 138; 251 pairs cover the 233 interfaces a design row
constrains. The warning line `trace.py` prints counts the same pairs.

**The six interfaces reached through a naming test case alone** (a deviation
from Done-when 4 by the coordinator's ruling: slice 4's review, option (b),
and slice 3's for IF-271 to IF-275). The derived check counts a naming case as
reach, so each passes the strict check; none has a constraining row. Each
waits for the row named here, at its next amendment:

| Interface | Channel | Reached through | Row whose next amendment takes it |
|---|---|---|---|
| IF-075 | call | TC-161 | LLR-484 or LLR-167 (slice 4 §6 item 2; the re-accept model has no row as worded) |
| IF-271 | call | TC-317, TC-339 | LLR-300 (slice 3 §6 item 3) |
| IF-274 | cli | TC-316, TC-317, TC-339 | LLR-300, with IF-274's unstated parse-failure answer (slice 3 §6 item 3) |
| IF-275 | stdout | TC-316, TC-317, TC-339 | LLR-300 (slice 3 §6 item 3) |
| IF-272 | call | TC-317 | LLR-270 (slice 3 §6 item 4) |
| IF-273 | call | TC-267, TC-317 | LLR-270 (slice 3 §6 item 4) |

**The acts each sitting took for slices 1 to 4.**

- **Sitting A, the eighth** (WI-1068, slice 1's 39 rows with four landed
  branches' rows): re-accepted SR-211 (CLARITY) and SR-249, LLR-403, TC-195
  and TC-480 among its MEANING+BLESS rows; accepted LLR-417 to LLR-420,
  LLR-424 and TC-527 to TC-529 and TC-534. It kept the 21 link rows owed (its
  brief showed neither a link's interface nor a link-only row's text:
  WI-1070) and four rows whose rewrite dropped clauses (LLR-039, LLR-047,
  LLR-199, LLR-281: WI-1071), and returned TC-530 and LLR-423 with TC-533
  (WI-1071).
- **Sitting B, the ninth** (WI-1074, slice 2 with sitting A's owed rows and
  WI-1070's and WI-1071's): re-accepted 49, every row with a moved
  `constrains` link among them, and accepted LLR-423, LLR-493 to LLR-495,
  TC-530, TC-533 and TC-586 to TC-588. It kept LLR-014 owed (its budget line
  and two unstated interface behaviours), answered in slice 3 (§8).
- **Sittings C1 and C2, the tenth** (WI-1076, slice 3): re-accepted all 50,
  LLR-014 and TC-014 on slice 3's answer; none owed, none returned.
- **Sitting D1, the eleventh** (WI-1079, slice 4's first half): re-accepted
  30, LLR-186's routed SR-049 and LLR-388's routed SR-157 blessed with them,
  and accepted LLR-526 with TC-624 (and WI-1075's LLR-516 with TC-613). Its
  one return, TC-639, is WI-1078's row, not this item's (WI-1081).
- **Sitting D2, the twelfth** (WI-1080, slice 4's second half): re-accepted
  29 and accepted LLR-531 with TC-629 and LLR-534 with TC-633; none owed,
  none returned.

LLR-421, LLR-422, TC-531 and TC-532 were held out of every sitting (D11).

**Acts owed for slice 5** (to the sitting after it; slice 5 §5):

- Amended accepted rows: LLR-042 (`detail`); TC-080 (`method`, `expected`;
  its `evidence` regenerated, traced and not routed); TC-253 (`method`,
  `expected`, and the routed `verifies` change dropping IF-176); TC-301
  (`method`, and the routed `verifies` change dropping IF-054, IF-073, IF-264
  and IF-265).
- First acceptance of the `Drafted` rows LLR-421, LLR-422, TC-531 and TC-532,
  their warn-first sentences now strict.

Eight rows. No id was minted in slice 5. Review round 1 amended LLR-042's
`detail`, TC-080's `method` and `expected` and TC-301's `method` again; the
cells owed are the same.

**Slice 5's review round 1** (over `38c34ddcb..71a5ca311`): Gemini Hydrogen
(prose) `APPROVE findings=0`; OpenAI GPT-6 Luna (code, standing in for Sol,
whose usage was exhausted; operator, 2026-11-28) `CHANGES-REQUESTED
findings=4`. The coordinator adopted all four and widened the last two; the
fix is `d40bccd97` (slice 5 §7).

1. LLR-042 against SR-159 (re-graded MINOR). LLR-042 now names the SR-159
   class it decomposes in SR-159's own term, connectivity undeclared, and
   says the trajectory check prints each of its findings as a warning in its
   strict mode as in its plain one, none changing the exit status (the code:
   they ride the check's warning loop, never its error list). SR-159's
   "undeclared endpoints ... warn plain and fail --strict" is LLR-041's class:
   an interface row's endpoint naming no live component or declared party is
   a strict finding of the traceability check.
2. TC-301 no longer states the dangling-edge report, the historical
   work-item reference or the example item, which LLR-288 does not state.
3. and 4. The plan's §12 documents no slice had carried are carried (above).

**Slice 5's review round 2** (narrow, over `71a5ca311..0c94a8db4`, round
1's findings and the coordinator's rulings prepended): OpenAI GPT-6 Luna
(code, standing in for Sol) `VERDICT: APPROVE findings=0`; Gemini Hydrogen
(prose) `VERDICT: APPROVE findings=0`.

**Found, not fixed.**

- The six interfaces above have no constraining row (the coordinator files
  the follow-up).
- No design row carries `dimensions` or `out_of_domain`; whether the cells
  become required is the operator's later call, on the counts above.
- TC-301's tests still assert the dangling-edge report, the historical
  work-item reference and the example item, which no row TC-301 verifies
  states; round 1 removed them from its text, and no row was widened.
- TC-080's `evidence` holds three re-export tests its text does not describe,
  as before this item; neither LLR-042 nor TC-080 states the re-export.
- Slice 4 §6 items 10, 11 and 19 (stale interface rows, two design smells, a
  carrier-migration defect) and item 18 (TC-153, TC-160, TC-229 and TC-246
  keep inherited code names) stay for the coordinator to file.

## Context

Variant F's fourth row (F-4), filed on trunk on 2026-11-21 (queue-drill
HANDOFF §3.3). Ruled in the review-churn plan: F point 3 and decision 2
(revisions 18 and 20: an interface states its form; the LLR or SR that
constrains it states the behaviour and its full dimensional scope), the
SR's optional `constrains` cell (revision 20), F-call 3's per-(TC, LLR)
pair rule with its repeat check in `trace.py --strict` (revisions 18 and
35), and F-call 8 (an LLR need not name an interface).

**WI-1015's item 6 lands here** (restructured into F, HANDOFF §3.3 N1).
WI-1015 counted 125 of 268 interface rows with no test case. Under F the
direct IF → TC citation is no longer owed: every interface must reach at
least one executable TC through an LLR or SR whose `constrains` names it,
or a TC whose `verifies` names it. OI-43's direct check (WI-488, tagged
LLR-042) and its 147-row allowlist (`docs/if-tc-coverage-allow`) stay until
that relation is populated, then retire; the allowlist measures a different
relation, so it is not the migration list (revision 20).

Today no LLR or SR carries `constrains`; 141 of 401 TCs name an interface in
`verifies`; the SR `permutations` cell is empty on all 138 SRs. The four
`external:`-owned rows need an LLR or SR constraining our reading of the far
side (decision 1).

**The dimensions cell.** An LLR that constrains an interface states that
behaviour's closed input set in a `dimensions` cell, in the `gen_cases`
grammar of the SR `permutations` cell, with its out-of-domain rule beside
it (revision 20). The SR cell stays for system-boundary dimensions only. A
schema change adopters inherit.

**The companion cells are warn-first (operator, 2026-11-21, queue-drill
HANDOFF §3.6, its second question).** Round 1 of this row's scope critique (Sol) made
`dimensions` and `out_of_domain` required on every LLR that carries
`constrains`; the operator overruled that part. The `gen_cases` grammar has
ranges, sets and booleans only, and most `file`, `stdout`, `bytes` and
`git` interfaces carry a schema or a document, so a missing companion cell
is reported, never failing `--strict`. A cell that is present must still
parse. Whether the cells become required is decided later, on the counts
this row's population records.

**Placement and blast radius.** An LLR is placed at the owner component of
each interface it constrains, or of the interface its verifying TC names
(WI-1023 built the second half). An SR is not placed. Blast radius from a
changed interface: the LLRs and SRs that constrain it or are observed at
it, then the TCs verifying those. The build brief's component context is
WI-1029's.

**Population is this row's.** Each live interface gets its constraining
LLR or SR, proposed by the lane from today's evidence (the LLRs naming the
owner's file, the TCs naming the interface) and judged row by row. A
missing behaviour becomes a new `Drafted` LLR. WI-1025 then moves
contract-body prose into these LLRs.

## Scope answers

- **S1.** Deliverables, in order on one branch: (1) the cells, the derived
  coverage check (warn-first) and placement; (2) population; (3) the check
  made strict and OI-43's direct check retired. Kept together: (3) cannot
  land before (2), and (1) alone adds a check that reports every interface.
- **S2.** No new authority: a trace finding over registries.
- **S3.** The cells' grammar is closed (Done-when 1); anything else is a
  finding.
- **S4.** `single`: schema, checks and a population over every interface.
- **S5.** Adds a requirement → interface relation and the behaviour's input
  space. Re-cut LLRs (text only, drifting): LLR-042 (OI-43's direct
  coverage slice), LLR-199 (placement in the component view), and the
  placement LLR WI-1023 writes; every LLR given `constrains` and
  `dimensions` is a traced-cell amendment, listed in the Deliverable.
- **S6.** `needs` WI-1023: the requirement tiers declare their keys there,
  and LLR placement is derived there. WI-1022 (transitive) retired the
  internal `call` rows first, so no retiring row is given a requirement. No
  new package, tool or service.

## Done-when

- [x] **The cells.** LLR and SR rows accept an optional `constrains` cell:
      a list of one or more live `IF-NNN` ids, written like `sr_refs`. An
      LLR carrying `constrains` may carry `dimensions` (one string in the
      `gen_cases` grammar, which refuses what it does not parse) and
      `out_of_domain` (one sentence: what the interface does with an input
      outside the dimensions, either refused at the boundary or a declared
      state its form names); both are absent on an LLR without
      `constrains`. A dead id, an empty list, an unparsable companion cell,
      or a companion cell on an LLR without `constrains` is a finding. A
      missing companion cell on an LLR with `constrains` is a warning that
      never fails `--strict` (operator, 2026-11-21). Registry headers and templates
      state the three cells.
- [x] A derived check reports each interface that reaches no executable TC
      through an LLR's or SR's `constrains` or a TC's `verifies`; one
      reached only through Inspection, Analysis or Attest evidence is
      reported as such.
- [x] **The repeat check, per pair.** For a TC naming an interface in
      `verifies`, the name is redundant for a verified LLR or SR when that
      row's `constrains` includes the interface. The check is a finding in
      `trace.py --strict` (not the commit hook) only when the name is
      redundant for every LLR and SR the TC verifies.
- [ ] Every live interface is reached: each has a constraining LLR or SR
      (the four `external:` rows included), or the Deliverable names it as
      retired with its reason. Each LLR given `constrains` carries
      `dimensions` and `out_of_domain` where the grammar fits its input; the
      Deliverable counts, by interface channel, the LLRs that carry them and
      those left without, the evidence the operator's later strictness call
      reads. New LLRs are `Drafted`; amended
      accepted rows keep their status and show as drift, which does not
      fail `--strict`. The Deliverable lists every act owed for automated
      adjudication; the lane holds for none.
- [x] The coverage check fails `--strict`; OI-43's direct check and
      `docs/if-tc-coverage-allow` retire, with OI-43's record pointing
      here.
- [x] LLR placement, blast radius (from LLR and SR `constrains`), the
      component views (`gen_components`) and the dashboard's architecture
      view read `constrains`; interface coverage counts LLR and SR
      `constrains` alike.
- [x] A RESYNC entry (variant F, after WI-1023's) gives adopters the three
      cells and the coverage rule.
- [x] `trace.py --strict` and `check_trajectory --strict` are clean; tests
      are red-before for each finding class, for the missing-cell warning
      that leaves `--strict` passing, and for the per-pair rule's mixed case (one verified LLR constrains the named interface, another
      does not); every importer of a changed module runs green.
