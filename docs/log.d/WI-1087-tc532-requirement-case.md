## 2026-11-28 — WI-1087: TC-532 drives the repeat check where a verified system requirement already constrains the named interface

Built on `maint/wi-1087` (cut from `refactor_again` at `5c89676de`) with no
plan phase (`planmode = "none"`), from the thirteenth sitting's RETURN of
TC-532. The spec's Deliverable holds the per-item record and the act owed.

- **What changed.** A new test, tagged TC-532 and beside its existing repeat
  test, builds a project where a requirement and the design row below it
  both constrain an interface. Two cases name it: one verifies the
  requirement alone, the other the requirement and the design row. Each
  name is reported naming its case, the interface and its rows, and the two
  are the strict check's only findings. TC-532's method and expected gain
  that second project, every existing clause kept, and its evidence is
  regenerated. No code changed: the repeat check already read a verified
  requirement's constrains cell, as the spec's Context said.
- **Red first.** The new test passed on unchanged code. With the repeat
  check made to read no requirement's constrains cell, it failed
  (`assert [] == ["TC-001 name...om its rows'"]`) while the existing TC-532
  test still passed, which is the gap the sitting named. The code was then
  restored.
- **Rows.** TC-532 (`Drafted`) is owed a first acceptance. No `Accepted` row
  is amended.
- **Deviations from the spec:** none.
- **Byte deltas on budgeted files:** none (no budgeted file touched).
- **Tests:** TC-532's module and the four whole-tree modules `81 passed, 1
  skipped in 18.52s`; `trace.py --strict` exit 0, its output byte-identical
  to the base's; `check_trajectory.py --strict` exit 0; `run_menu.py smoke`
  exit 0, the smoke tier `4068 passed, 3 skipped, 16 warnings in 452.85s
  (0:07:32)` (CPU 1129.3 s over 540, reported only). The unfiltered suite is
  the coordinator's, before the merge.

<!-- fig: cmd="python -m pytest -q -n 4 -p no:cacheprovider --basetemp D:/rt1087/pt/modules tests/test_constrains.py tests/test_import_layers.py tests/test_module_size_ratchet.py tests/test_complexity_ratchet.py tests/test_dogfood_sync.py; python project-trajectory/scripts/run_menu.py smoke" rev="the build tree committed as 8d43248f5 (modules) and the close-out tree (smoke), 2026-11-28" -->
- Deferred open items: none — the operator owes no decision from this row;
  TC-532 goes to the next sitting as an owed first acceptance.
- **Review round 1:** Sol and Hydrogen APPROVE, findings=0.
