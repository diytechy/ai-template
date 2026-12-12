---
name: deep-module-design
description: Use when a function or module grows past a complexity or size budget, when adding a module, a layer, a parameter or a flag, when splitting code, or when triaging a duplicate finding — design deep modules (a small interface over a lot of behaviour) and decompose outward, instead of shallow wrappers, pass-through layers or mode flags.
stacks: [any]
domains: [any]
phases: [dev]
tags: [design, complexity, modularity, refactoring, interfaces]
scope: kit
---
**When to use.** A complexity or module-size ratchet fires, a function reaches for another flag, a split is on the table, or the duplicate finder reports a finding. *Why:* the cost of a module is its interface, and its value is the behaviour behind it. A split that only moves lines makes more interfaces for the same behaviour, and the reader pays for each one.

**Procedure.**
1. **Name the one decision the module hides.** If its interface says as much as its body (a pass-through, a getter per field, a wrapper renaming a call), merge it back; if it hides two unrelated decisions, split along the decision, not the line count.
2. **Run the deletion test before adding a layer.** Imagine deleting it. If its complexity would collapse into one place, it is a pass-through: delete it. If the complexity would scatter across its callers, it earns its keep.
3. **Decompose outward.** Lift a branch into a sibling function or a new module with a name a caller can read, never a nested `def`. Express a ladder of cases as a data table. Define an error out of existence where the caller cannot act on it, so the branch disappears.
4. **Replace flag pairs with a state.** Two booleans that are never both true are one enum; a function taking two or more flags is usually two functions or one mode. A call site passing a bare `True` is the symptom to look for.
5. **Pull the shared step out once.** Where two paths run A→B→C and A→B→D, extract A→B ([`PROCESS.md` §3](../../../project-trajectory/PROCESS.md), the 0→A→B rule) unless it is a line or two.
6. **Wait for the third look-alike (the Rule of Three).** Two look-alikes that change for different reasons are not one behaviour. A third occurrence is the prompt to look for a shared reason to change; extract only on that proof, and never fuse look-alikes behind a mode flag to lower a count.
7. **Move structure in its own commit.** A behaviour-preserving move lands before the behaviour change it enables, so each diff is reviewable as one kind of change.
8. **Done when:** the measure is back within its budget by a smaller interface, not by a stamped exception, and the move commit's tests pass unchanged.

**Triage a duplicate finding.** Each finding of `scripts/check_duplicates.py` gets one of four answers:
- **Consolidate** one behaviour with one reason to change (step 5), proving equivalence first.
- **Record as reviewed** look-alikes that change for different reasons: `--emit-suppressions` prints the entry for `docs/duplicates-reviewed.toml`, pinned to each member's body digest so an edit re-opens it.
- **Record as a fork** a copy kept on purpose (below).
- **Add a rule** for a concern with one owner that keeps being written elsewhere: a `[[rule]]` in `docs/duplicates-rules.toml` names its owner and fingerprints, so the next copy is found.

**Prove equivalence before deleting a duplicate.** Run the old and the new on identical real inputs or edge-case tests, then remove the copy, then rerun the tests and the finder.

**Record an intentional fork, and ask before merging it.** A copy kept on purpose (for example, a script that runs where the shared module is absent) is an entry in `docs/duplicates-reviewed.toml` with `fork = true` and its reason in place of its digests. It is merged only with the operator's agreement.

**Repositories stay independent.** Shared code crosses repositories as a pinned vendored copy with a hash manifest, or as a mirrored skill with a drift check, never as a relative import across checkouts.

**Knowledge:** Ousterhout, *A Philosophy of Software Design*, on deep modules and defining errors out of existence; the kit's complexity sensor (`scripts/check_complexity.py`) and the readability report's measures (`scripts/check_readability.py`).
