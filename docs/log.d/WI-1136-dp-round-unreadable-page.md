## 2026-12-08 — WI-1136: the dual-plan round pages on an unreadable design, test-case or component registry and leaves no empty round directory

Deferred open items: none.

Built on `maint/wi-1136` (cut at `94db2e10b`) from the spec alone
(`planmode = "none"`), test-first. The spec's Deliverable holds the per-item
record and the rows owed; the build record,
[docs/plans/WI-1136/record.md](../plans/WI-1136/record.md), holds the
red-first failures, the breakage runs, the rows' before and after text and
the tests run.

- **What changed.** The design, test-case and component registries are first
  read whole when the dual-plan round allocates its round directory and
  raises the id watermark. The allocation now removes the directory it just
  created when that raise fails, then re-raises, so the mark does not move;
  the round catches the carrier's refusal there as it does at its surface
  read and pages "the planning context is unusable: " with the refusal
  naming the registry, before any planner brief. Before, the refusal escaped
  the round and left an empty round directory. The allocation's refusal on
  an absent or malformed watermark is kept and still escapes the round (it is
  not the carrier's refusal). The round's budget read moved to a helper so
  its C901 score stays at its baseline; its cognitive row re-stamped down,
  90 to 89.
- **Rows.** LLR-076's detail states the unreadable-registry page and TC-076's
  method and expected its three cases (text only; both stay `Accepted`);
  TC-076's evidence regenerated from the tags. Owed to an amendment sitting:
  LLR-076 and TC-076.
- **Tests and breakages.** One test, three cases, each red first (the
  carrier's refusal escaping the round, an empty round directory left) and
  each proved by two one-line breakages (the allocation's removal, the
  round's catch), each red, the file restored.
- **RESYNC.** One entry: the two scripts to overwrite, no forced migration.
- **Deviations from spec:** the budget read's move to a helper (behaviour
  unchanged), to hold the C901 ratchet.
- **Byte deltas on budgeted files:** none.
- **Tests:** the new cases `3 passed in 0.38s`; `run_menu.py iterate`
  `493 passed in 254.55s (0:04:14)` before the first commit; the 62 modules
  importing the round's scripts, holding TC-076's tests, naming the unmapped
  test-case registry and the whole-tree modules `1 failed, 2626 passed, 1
  skipped, 7 warnings in 6054.82s (1:40:54)` (the C901 ratchet, answered by
  the helper), then the round's importers, TC-076's modules and the
  whole-tree modules `314 passed, 1 skipped in 36.77s`; before the close-out
  commit, `iterate: passed in 22.2s wall.` (records only), `trace.py --strict`
  and `check_trajectory.py --strict` exit 0, and the modules importing either
  script, TC-076's modules and the whole-tree modules `468 passed, 1 skipped
  in 45.25s`.
- **Left for the coordinator:** whether the round should also page the
  allocation's refusal on an absent or malformed watermark (today it escapes,
  as before; the spec's S3 bound puts a hand-edited watermark outside).
