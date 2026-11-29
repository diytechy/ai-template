## 2026-11-29 — WI-1092: LLR-564 states the window check's exit outside a window, and TC-665 drives the denial reasons and a subagent's call

Built on `maint/wi-1092` (cut from `refactor_again` at `87131a323`).
`planmode` is `none`: the build follows the four choices settled at filing,
in answer to the fourteenth sitting's RETURN of LLR-564 and TC-665 (WI-1091).
The spec's Deliverable holds the per-item record, the clause table, the
red-first lines and the acts owed.

- **LLR-564** (`Drafted`):
  - The window check exits nonzero inside an armed window and zero outside
    it.
  - A denial's reason names the window's end in UTC. The code reads the
    window and prints its end in UTC throughout, and the denial tests now
    assert it.
  - Nothing else changed.
- **TC-665** (`Drafted`):
  - It asserts each denial's reason, a subagent's call of every form never
    denied with the guard off or on, the hooks acting with the guard on,
    and the window check's exit on both sides of a window.
  - Its claim-refusal clause leaves it (TC-317 and TC-339 state it), and so
    does its drain-replacement clause (TC-316 states it). Their three tests
    lose its tag.
  - It gains TC-339's matcher test.
- **TC-339** (`Accepted`): narrowed to the claim refusal on both routes with
  the guard off, and after the window. Its other 13 tests are TC-665's.
  - By the coordinator's ruling, its `verifies` drops IF-274 and IF-275,
    which its narrowed tests no longer drive.
  - It keeps IF-271, the claim refusal's answer, which its two tests drive.
- **Tests:** each new assertion was red first against a one-line breakage.
  The denial test's old `"19:00 UTC"` also matched the declared window, and
  the case meant for the unclosed substitution stopped at its double quote.
  Both gaps are closed. The cadence is written out as twenty, and there is
  one new test, the guard-on test.
- **Acts owed** (automated adjudication):
  - first acceptance of LLR-564 and TC-665;
  - re-acceptance of TC-339's text amendment (`method`, `expected`;
    evidence regenerated);
  - TC-339's `verifies` link (IF-274 and IF-275 dropped).
  No status moved, no snapshot was taken and no id was minted.
- **Coverage after the ruling:** unchanged at 237 through a constraining
  design row and 2 through a naming test case. IF-274 and IF-275 are reached
  through LLR-300's constrains cell.
- **Tests run:** the nine modules gave `336 passed, 1 skipped, 16 warnings
  in 68.82s (0:01:08)`; smoke gave exit 0, `4082 passed, 3 skipped, 16
  warnings in 144.08s (0:02:24)` (CPU 714.2 s over 540, reported only).
  - After the ruling, 19 modules gave `649 passed, 1 skipped, 16 warnings in
    248.49s (0:04:08)`. They were the routed-link and link-rule modules, the
    live-tree `verifies` readers, TC-339's module, and the layers, ratchets
    and dogfood sync.
  - Smoke gave exit 0, `4082 passed, 3 skipped, 16 warnings in 140.33s
    (0:02:20)`.

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1092/bt-links <the nineteen modules in the Deliverable>; python project-trajectory/scripts/run_menu.py smoke" rev="the ruling's tree (b40de40d2 plus TC-339's verifies), 2026-11-29" -->

  <!-- fig: cmd="python -m pytest -q -p no:cacheprovider -n 6 --basetemp D:/rt1092/bt-mods <the nine modules in the Deliverable>; python project-trajectory/scripts/run_menu.py smoke" rev="the close-out tree, 2026-11-29" -->
- Deviations from spec: none. The four extra unreadable cases, the written-out
  cadence and the guard-on test drive clauses the rows already stated (rule 2).
- Deferred open items: none. The operator owes no decision from this row.
  The one open call, TC-339's `verifies`, was the coordinator's, and the
  coordinator has ruled on it.
- **Byte deltas on budgeted files:** none.
- **Review round 1:** Sol and Hydrogen APPROVE, findings=0.
