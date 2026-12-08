+++
id = "WI-1130"
title = "SR-253 and its returned rows answer the thirty-sixth sitting: the protected set aligned, bounds stated, coverage added"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1129"]
specref = ""
buildtier = "medium"
safety_class = "spine"
priority = 8
planmode = "none"
+++

## Deliverable

Built on the maintenance branch `maint/wi-1130`, cut at `3ffdf3f22`, from
this spec alone (`planmode = "none"`: its Context settles the guard and the
excerpt bound), with the commit hooks on. No id was minted, no status moved,
no snapshot was taken, and there is no decisions record. The
[build record](../../../plans/WI-1130/record.md) holds every changed cell's
before and after text, the choices the build made, the clause-to-test table
of each case touched, the breakage runs, the check of the eight accepted rows,
the dry run and the tests run.

- `2b2dc5bf4`: the rows, the shipped skill and its two agent copies, the new and
  strengthened tests, each case's evidence regenerated, the RESYNC entry and
  the regenerated views.
- The commit after it: the build record and this close-out.

**Done-when 1: SR-253, LLR-628, LLR-631, LLR-633 and LLR-634.** One
protected set throughout: "the requirement, architecture, open-items and
test-case registries, and the authored runtime flows". SR-253's
`requirement` (one `shall`, active voice) ends "which writes nothing to the
requirement, architecture, open-items and test-case registries, and the
authored runtime flows"; its `acceptance_criteria` refuse "a session that
changed any of" the same set, and the pool clause now matches the
requirement: "a judgement half with a session to launch refuses, launching
none, when the pool holds no eligible route: an absent or empty pool and one
holding comments alone refuse, as does one holding no route at or above the
strong tier when the run names none" (scoped so that LLR-632's hats run with
no roster or no live need, exit 0 with nothing launched, still agrees).
`hat_refs` gains `SECURITY`, and the `rationale` says why: "It records the
security perspective because those two guards hold an authority none of its
needs asks for: the operator's consent over which model runs, and a critic
unable to edit what it judges." The fan-out account is unchanged (eight
design rows). LLR-628: "the section is left out only when there is no
value-domain finding or notice, no component of two or more modules, no
unplaced endpoint and no module in no component", read from the renderer's
condition. LLR-631: the bundle's reading is carried "whole when it is at most
20,000 characters long and otherwise its first 20,000 characters followed by
a cut marker"; nothing overrides the constant, so it is stated as the bound.
LLR-633 reads "the requirement, architecture, open-items and test-case
registries, the authored runtime flows and every other file kept beside those
registries, each that version control tracks or would track", gains
`hat_refs = ["INTEGRITY-RECOVERABILITY"]` and the rationale clause "so a
malformed answer leaves no work item, open item or raised watermark behind,
which is why the row records the integrity perspective". LLR-634's shared
rule: "nothing written to the requirement, architecture, open-items and
test-case registries, and the authored runtime flows, the rule naming every
location the audit reads before and after a session". Every amended row was
checked under the three row rules (record section 7).

**Done-when 2: the cases, and the skill.** The shipped skill's rule 2
(`project-trajectory/skills/audit-critique/SKILL.md`, and byte for byte
`.claude/skills/` and `.agents/skills/`) names the set in plain terms and
every path the guard reads, with the registries each folder holds; no byte
budget or index entry records its size, and the RESYNC entry "The
audit-critique skill's spine rule names the whole protected set [since
3ffdf3f22]" tells adopters to take the new text. TC-749 gains the
ruled-cover part run with no enabled route pool and its judgement halves on
(exit 0, its one step, no route selected, no session). TC-751 gains the
architecture map's path in the brief; the pending open item the arch run
mints, the second work item waiting on it; the arch part with no readable
skill copy exiting 2 naming the skill, launching no session and writing no
brief (already driven by a test tagged TC-751, now stated and asserted
harder); and the excerpt at the real bound, a 20,000-character reading
carried whole and a 20,001-character one cut to its first 20,000 with the
marker, replacing the test that lowered the bound by monkeypatch. TC-753
gains the arch part on a session changing the component registry, then the
interface registry: exit 1 naming the file, no work item, no open item, the
head unmoved. TC-754 asserts the skill's plain-terms set and every path the
guard reads, both on rule 2's own line, and the sentence "A step whose exit
code is not 0 is evidence, not a crash". Each TC's `verifies` is unchanged
(none lists an interface), and each `evidence` was regenerated from the tags.
Every new or strengthened test passed on the code first, then failed under a
one-line breakage, the file restored and `git status` unchanged after each
(record section 5):

<!-- fig: cmd="python -I D:/rt1130/breakage.py ." rev="2b2dc5bf4, 2026-12-08" -->
- TC-749: `_ruled_cover`'s `return 0` -> `return _judge(ctx, "ruled-cover", [])`
  (ruled-cover judges): `assert 2 == 0`, `1 failed in 1.04s`;
- TC-751 (a): `_arch`'s `raise Refused("arch judgement: {}".format(why))` ->
  `return 0` (no skill does not refuse): `assert 0 == 2`, `1 failed in 4.08s`;
- TC-751 (b): `md, bundle / "arch-map.md"` -> `md, bundle` (the brief names
  the bundle's directory, not the map): `1 failed in 6.61s`;
- TC-751 (c): `brief = draft.get("open_item")` -> `brief = None` (the
  open-item brief dropped): `assert 'OI-1' in ''`, `1 failed in 6.70s`;
- TC-751 (d): `if len(text) <= EXCERPT_CHARS:` -> `<`, `1 failed in
  0.75s`; `EXCERPT_CHARS = 20000` -> `20001`, `1 failed in 0.66s`; -> `19999`,
  `1 failed in 0.64s`;
- TC-753: `SPINE_PATHS` without `"docs/requirements"` (the guard drops the
  requirement registries' folder): `AssertionError:
  docs/requirements/components.toml`, `assert 0 == 1`, `1 failed in 7.60s`;
- TC-754: the skill's rule without "architecture, ", `1 failed in 0.74s`;
  "is evidence, not a crash" -> "is a crash", `1 failed in 0.63s`; and
  `SPINE_PATHS` gaining `"docs/stack.ini"` (a path the skill does not name),
  `AssertionError: docs/stack.ini`, `1 failed in 0.63s`.

**Done-when 3: the dry run.** In a throwaway clone of the branch at `2b2dc5bf4`
under `D:/rt1130/`, SR-253, LLR-627 to LLR-634 and TC-747 to TC-754 flipped to
`Accepted`: flips alone, `trace.py --root . --strict` exit 1 with seventeen
`FINDING (acceptance record)` lines and no other finding; with the act's
record copy (`baseline_snapshot.copy_live`, `left owed: none`), exit 0, no
`FINDING` line and no warning naming a flipped row, `Traceability: SN=31
SR=143 LLR=403 TC=483 orphans=0 integrity=0 ... interface-findings=0
ac-advisories=1 paraphrase-advisories=2 domain-advisories=5`;
`check_trajectory.py --root . --strict` `clean (1127 work item(s), 1006 done
(89%), 37 cancelled, graph acyclic).` No form finding, so no row text
changed after it (record section 8).
<!-- fig: cmd="python -I D:/rt1130/dryrun.py <clone> flip|copy; python project-trajectory/scripts/trace.py --root <clone> --strict" rev=2b2dc5bf4 -->

**Done-when 4: the rows for one sitting, and the checks.**
`trace.py --root . --strict` and `check_trajectory.py --root . --strict`
exit 0 (at `2b2dc5bf4`: `Traceability: SN=31 SR=143 LLR=403
TC=483 orphans=0 integrity=0 ...`; `check_trajectory: clean (1127 work
item(s), 1006 done (89%), 37 cancelled, graph acyclic).`; at the close-out,
`check_trajectory: clean (1127 work item(s), 1007 done (89%), 37
cancelled, graph acyclic).`).

| Row | Cells written | Act |
|---|---|---|
| SR-253 (`Drafted`, returned) | `hat_refs`, `requirement`, `rationale`, `acceptance_criteria` | first acceptance |
| LLR-628 (`Drafted`, returned) | `detail` | first acceptance |
| LLR-631 (`Drafted`, returned) | `detail` | first acceptance |
| LLR-633 (`Drafted`, returned) | `hat_refs`, `detail`, `rationale` | first acceptance |
| LLR-634 (`Drafted`, returned) | `detail` | first acceptance |
| TC-749, TC-751, TC-753 (`Drafted`, returned) | `method`, `expected`, `evidence` | first acceptance |
| TC-754 (`Drafted`, returned) | `method`, `expected` | first acceptance |

LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748, TC-750 and TC-752 were
accepted by WI-1129 and wait on SR-253 (parent-first); each was read against
the new SR-253 (record section 6), none exceeds or contradicts it, and none
was changed, so none is named for judging again. All of the above go to one
sitting, SR-253 first. No `Accepted` row was amended, so no re-acceptance is
owed.

**No behaviour changed.** No kit script changed:
`.venv/Scripts/python.exe -I D:/rt1130/ast_same.py . 3ffdf3f22 HEAD
project-trajectory/scripts` printed `same 0 differs 0`.
<!-- fig: cmd="python -I D:/rt1130/ast_same.py . 3ffdf3f22 HEAD project-trajectory/scripts" rev=2b2dc5bf4 -->

**The tests run.** The new and strengthened tests on the code first: `6 passed,
24 deselected in 11.42s`. The commit set, 12 modules (`tests/test_audit.py`
with every test tagged TC-749, TC-751, TC-753 and TC-754, TC-748's
`tests/test_arch_checks.py`, the whole-tree and skill modules): `201 passed, 1
skipped in 37.33s`. `run_menu.py iterate`: the five lints `ok`, `255 passed in
73.73s (0:01:13)`, `iterate: passed in 74.3s wall.`; after the hook's one
`ruff format` refusal (one tuple split, formatting only), again `255 passed in
103.99s (0:01:43)`, then the hook `RESULT: PASS`. The registries iterate left
unmapped were covered by every module naming a changed registry, the skill or
its index, 88 modules: `3436 passed, 2 skipped, 7 warnings in 4031.20s
(1:07:11)`. The close-out: records only, `run_menu.py iterate`: the five lints `ok`, `iterate:
passed in 25.6s wall.`
<!-- fig: derived="each figure's command and revision are in the build record's section 9 (docs/plans/WI-1130/record.md)" -->

**Deviations from the spec:** none. Within it: SR-253's pool clause is
scoped to "a judgement half with a session to launch" (record section 3).

**Found, not fixed** (record section 10): an unresolved import alone also
keeps the suggestion section, which LLR-628 does not state as its own clause
(a necessary condition, so not contradicted; stating it needs a TC-748
fixture on an accepted row); and three code texts (the critique refusal's
message, `audit.py`'s docstring and the kit README's audit row) still name
"the requirement and architecture registries" alone.

**Review** (the coordinator, 2026-12-08; HANDOFF §4.4). Round 1 over
`3ffdf3f22..e83fd76d6`: OpenAI Sol (`gpt-6.1-sol`, low) read the whole
diff, Gemini Hydrogen (`gemini-4-hydrogen-high`, the operator's prose route
from 2026-12-08) the prose part with the specref and the code it turns on.
Sol one MINOR: LLR-633's route refusal "when no enabled route is at the
strong tier or above" omitted that a run naming an enabled entry takes it
at any tier (the route selection reads the named entry before the tier, and
TC-753 drives a named medium route accepted); fixed, the clause now reads
"or, when the run names none, when no enabled route is at the strong tier
or above", as SR-253's criteria say. Hydrogen one NIT: the build record's
section 3 cited section 9 for two items section 10 holds; fixed
(`0e036d0ad`). Round 2, narrow, over `e83fd76d6..0e036d0ad`: Sol APPROVE,
Hydrogen APPROVE (it checked the new clause against SR-253's criteria,
TC-753 and the route selection).

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-sixth sitting (WI-1129), which judged F-10's rows (WI-1030).
It blessed TC-431 (re-accepted) and accepted LLR-627, LLR-629, LLR-630,
LLR-632, TC-747, TC-748, TC-750 and TC-752, which stay `Drafted` waiting on
their parent SR-253 (parent-first). It returned the rest; this row carries
every return line (the specref is the verdict; its Dispositions draft lists
the same nine points).

- **SR-253:** (1) its protected set ("the requirement and architecture
  registries") disagrees with its children, which guard the requirement,
  open-items and test-case registries and the authored runtime flows and
  drop the architecture registries: state one protected set (requirement,
  architecture, open-items and test-case registries, and the authored
  runtime flows) in the requirement and its criteria; (2) its criteria say
  "when the pool is empty" where its requirement says "when the pool holds
  no eligible route": align them; (3) add `SECURITY` to `hat_refs` (the
  route-consent and spine-immutability guards).
- **LLR-628:** its leave-out condition omits "and no module in no
  component", which its own rendered contents and TC-748 include.
- **LLR-631:** "past the excerpt bound" states no value: state the default
  and its unit (read from the code at critique: 20,000 characters).
- **LLR-633:** name the protected set directly (as SR-253 now does) rather
  than by directory, and add `INTEGRITY-RECOVERABILITY` to `hat_refs` for
  the all-or-nothing filing.
- **LLR-634:** the skill's immutability rule names the same protected set;
  update the shipped skill and its agent copies to match.
- **TC-749:** a normal-mode ruled-cover run (no enabled route pool, not the
  mechanical-only flag) exits 0 and launches no session.
- **TC-751:** run the arch part with no skill copy (exit 2 before any
  session); assert the brief names the architecture map's path and that the
  open-item brief mints a pending open item; drive the excerpt at
  LLR-631's stated default bound.
- **TC-753:** a session that changes an architecture registry is refused,
  naming the file, and files nothing.
- **TC-754:** the skill names the full protected set and states that a
  step's nonzero exit code is read as evidence.

**The guard behind the protected set (settled from the code at
critique).** The post-session spine check already reads every file version
control tracks or would track in the requirement registries' folder, which
holds the architecture and open-items registries beside the requirement
registries (and the needs, perspective and assumption registries), in the
test-case registry's folder, and the authored runtime flows: no code change
is owed. TC-753's new case drives it (a session that changes an
architecture registry is refused) and fails on the one-line breakage that
drops the requirement registries' folder from the guard. LLR-633 names the
protected set directly and may add that the other files kept beside those
registries are read too, so that it stays true to the code.

## Scope answers

- **S1.** One deliverable: every returned row answered so the next sitting
  can accept SR-253 and all its children, parent first. The eight accepted
  rows are not touched unless an answer here changes what they say; one
  that needs a word changed is named for the sitting.
- **S2.** No authority moves: the spine guard already covers the protected
  set (above).
- **S3.** The rows above, the shipped skill and its copies, and the tests
  the cases name; no code.
- **S4.** `planmode = "none"`, kept at critique against Sol's S4 finding
  (WI-1119's route): the row adds no code path, since the guard already
  covers the protected set, and its open values are settled here from the
  code (the excerpt bound, the guard), so its diff is row text, the
  skill's text and tests that drive existing behaviour, each specified by
  its return line. A plan would have nothing to construct.
- **S5.** No new component, interface or row.
- **S6.** Needs WI-1129 (the verdict).

## Done-when

- [x] SR-253, LLR-628, LLR-631, LLR-633 and LLR-634 rewritten to their
      return lines, one protected set throughout, the hats added, under the
      three row rules (SR-253 keeps one `shall`).
- [x] TC-749, TC-751, TC-753 and TC-754 state and drive the missing cases,
      each new test failing on a one-line breakage, quoted; the shipped
      skill and its copies name the protected set.
- [x] A dry run before the close-out (HANDOFF §9): every `Drafted` row of
      SR-253's chain flipped with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted.
- [x] The Deliverable lists the rows owed to one sitting (SR-253 and the
      returned rows as first acceptances; the eight accepted rows waiting,
      any whose text changed named); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
