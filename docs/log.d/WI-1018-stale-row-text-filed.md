## 2026-12-12 — WI-1018: a stale-row finding a lane records is filed at the landing; the first set of stale rows amended to the code

On `maint/wi-1018`, in a cloud session. The scope critique (one Claude Opus
critic, CHANGES-REQUESTED, six findings) was adopted whole, the findings
applied pending the operator's confirmation: the set an explicit list with
the queue-drill hand-off's §3.8 findings 1, 19 and 20; the rule's three
sources, its closed route defaulting to file, both landings and its bound;
`planmode = "single"`; the two deliverables kept together. The plan was
written by the builder session. agy and Codex are unavailable here, so the
critique and the build review were Opus only; a cross-family pass is still
owed for each.

The rule: the `coordinator-cycle` recipes §3 (three copies) gain "A
stale-row finding is filed at the landing, never left", and the gate-MINOR
bullet sends a stale-row MINOR to it. A new test in `tests/test_prompts.py`
pins it in all three copies, red first against the old recipe.

The set, text only and each read against the code: LLR-150's tree signal
(the lane's one assigned spec), LLR-123's rationale ("work items"),
LLR-153's held-act trigger lettered (f), LLR-038's untraced count (only when
one is untraced), LLR-338's first-acceptance outcome (ACCEPT), and IF-231's
notes (the two reach derivations). B4 (LLR-362) was named and skipped,
fixed by WI-1025's slice 3 (`8fe905d70`).

The build review (one Claude Opus reviewer, round 1) returned three MINORs
and three NITs, all adopted: the route into a claimed row only before its
gate and as a Done-when item; "any other branch's merge to trunk" in place
of this repository's own "maintenance branch"; source (c) bounded to row
text behind its code; the Deliverable's hashes and quotes corrected; three
more clauses pinned by the test.

Tests: the iterate checks' lints clean, its tests `1 failed, 255 passed in
102.07s` (the canary `test_check_harness::test_minimal_project_passes`,
red because ruff and pytest_cov are not installed in this venv); the recipe
readers, the skills sync and the whole-tree three: `237 passed, 1 skipped in
14.61s`. Serial runs (no pytest-xdist); the hook's format step skipped (no
ruff).

Acts owed for automated adjudication, one sitting: LLR-038, LLR-123,
LLR-150, LLR-153 and LLR-338, amendments of `Accepted` rows. Spec:
[WI-1018](../archive/work/complete/WI-1018-stale-row-text-filed.md).

Deferred open items: none — the amendment rows are owed to a sitting, not
an open item.
