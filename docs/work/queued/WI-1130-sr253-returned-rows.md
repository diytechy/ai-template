+++
id = "WI-1130"
title = "SR-253 and its returned rows answer the thirty-sixth sitting: the protected set aligned, bounds stated, coverage added"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1129"]
specref = "docs/reviews/wi-1129-adjudicate-36th-sitting/001-ADJUDICATE-e26609b.md"
buildtier = "medium"
safety_class = "spine"
priority = 8
planmode = "none"
+++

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

- [ ] SR-253, LLR-628, LLR-631, LLR-633 and LLR-634 rewritten to their
      return lines, one protected set throughout, the hats added, under the
      three row rules (SR-253 keeps one `shall`).
- [ ] TC-749, TC-751, TC-753 and TC-754 state and drive the missing cases,
      each new test failing on a one-line breakage, quoted; the shipped
      skill and its copies name the protected set.
- [ ] A dry run before the close-out (HANDOFF §9): every `Drafted` row of
      SR-253's chain flipped with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted.
- [ ] The Deliverable lists the rows owed to one sitting (SR-253 and the
      returned rows as first acceptances; the eight accepted rows waiting,
      any whose text changed named); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
