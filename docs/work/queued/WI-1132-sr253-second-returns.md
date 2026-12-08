+++
id = "WI-1132"
title = "SR-253 and its rows answer the thirty-seventh sitting: the guard stated as a refusal, the import domain closed"
workstream = "requirements"
sr_refs = ["SR-253"]
needs = ["WI-1131"]
specref = "docs/reviews/wi-1131-adjudicate-37th-sitting/001-ADJUDICATE-bc34728.md"
buildtier = "medium"
safety_class = "spine"
priority = 8
planmode = "none"
+++

## Context

Filed on trunk on 2026-12-08 by the queue drill's coordinator at the close
of the thirty-seventh sitting (WI-1131, an independent Claude Opus session),
which judged the nine rows WI-1130 answered. It accepted LLR-633, LLR-634,
TC-749, TC-751 and TC-754, which wait on SR-253 with the eight rows WI-1129
accepted (LLR-627, LLR-629, LLR-630, LLR-632, TC-747, TC-748, TC-750,
TC-752). It returned four; this row carries every return line (the specref
is the verdict; its Dispositions drafts list the same points).

- **SR-253:** (1) state the guard as the refusal it delivers, not as a
  session that "writes nothing": a critique session that changed any of the
  requirement, architecture, open-items and test-case registries, or the
  authored runtime flows, is refused and nothing it answered is filed. The
  antecedent must be unambiguous: intake's filing of the audit's findings
  writes the work queue and the open-items registry by design, so no clause
  may say the audit writes nothing there. (2) The architecture part runs
  one independent session, the perspectives part one per batch of needs.
  (3) The rationale's "writes nothing" and "a critic unable to edit what it
  judges" become the refusal (the MAINTAINER hat's finding).
- **LLR-631:** (1) the filing clause defers to the shared guard: a clean
  session's dispositions are filed as the shared guard states, with no
  unconditional filing of its own; (2) its rationale's "unable to edit what
  it judges" becomes the refusal; (3) state that the refusal with no readable
  skill copy names every copy tried (the code does: the refusal lists the
  kit's copy and each agent copy it tried; TC-751 already expects it).
- **LLR-628:** (1) close the import domain, settled from the code at
  filing: the matrix reads only the imports the architecture map reads as
  in-tree, a relative import or an absolute import whose first name is a
  scanned module or package; one of those that resolves to no single module
  (none, more than one, or a relative climb past the top) is named with its
  importer as unresolved; any other import (the standard library's, a third
  party's) is neither an edge nor named. (2) The rendering: a TC-748
  expectation checks each rendered element LLR-628 lists: the summary row
  per component, each component's grid, hubs, clusters and unplaced
  endpoints, the component-level edges, the cycles and the modules in no
  component (check which the existing tests already drive and add what is
  missing); keep the row's rendering clause, trimming only a clause no test
  can drive, and say so.
- **TC-748** (accepted by WI-1129, waiting): gains the out-of-tree import
  case (an import naming no scanned module is not named) and the rendering
  expectations above. Its text changes, so it goes to the next sitting again
  as a first acceptance, named there.
- **TC-753:** for every refusal LLR-633 lists (the absent, empty or
  comment-only file, the unreadable file, the malformed line, the unknown
  route, the named entry the pool lacks, and a pool holding no route at or
  above the strong tier when the run names none), its Method drives a part
  run and its Expected states exit 2, the cause named and no session
  launched; the tests assert all three for each (add what is missing; the
  critique added the medium-only pool and the part runs).

Noted by the sitting and not returned (not this row's unless an answer
reaches them): the module grid's size at the largest components
(UX-ENGINEER); the skill read lexically by TC-754 (TEST-ENGINEER).

## Scope answers

- **S1.** One deliverable: every returned row answered so the next sitting
  can accept SR-253 and all its children, parent first. The twelve accepted
  rows other than TC-748 are not touched unless an answer here changes what
  they say; one that needs a word changed is named for the sitting.
- **S2.** No authority moves: the guard, the route and the filing are as
  they are; the rows describe them.
- **S3.** The rows above and the tests TC-748 and TC-753 name; no code.
- **S4.** `planmode = "none"`: the row adds no code path; its two open values
  are settled here from the code (the import domain, the refusal naming the
  copies), so its diff is row text and tests that drive existing behaviour,
  each specified by its return line (WI-1130's route at critique).
- **S5.** No new component, interface or row.
- **S6.** Needs WI-1131 (the verdict).

## Done-when

- [ ] SR-253, LLR-628 and LLR-631 rewritten to their return lines under the
      three row rules (SR-253 keeps one `shall`, active voice; no cell says a
      session cannot write or writes nothing).
- [ ] TC-748 and TC-753 state and drive the missing cases, each new test or
      assertion failing on a one-line breakage, quoted.
- [ ] A dry run before the close-out (HANDOFF §9): every `Drafted` row of
      SR-253's chain flipped with the act's copy in a throwaway clone,
      `trace.py --strict` clean, quoted.
- [ ] The Deliverable lists the rows owed to one sitting (SR-253, LLR-628,
      LLR-631, TC-748 and TC-753 as first acceptances; the twelve accepted rows
      waiting, any whose text changed named); `trace.py --strict` and
      `check_trajectory.py --strict` pass.
