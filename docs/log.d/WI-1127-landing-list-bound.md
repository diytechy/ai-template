## 2026-12-07 — WI-1127: LLR-615 and TC-731 state the landing refusal's ten-name bound, tested at ten and eleven

Built on `maint/wi-1127` (cut at `74ca39f8d`, fast-forwarded to `9f8c863c1`)
from the spec alone (`planmode = "none"`), answering the thirty-fourth
sitting's two return lines (WI-1126's verdict). The spec's Deliverable holds
each changed cell's before and after text, the breakage lines and the acts
owed.

- **What changed.** LLR-615's truncation clause, "a long list of files is cut
  to its first names and a count with the total", now states the bound the
  landing step keeps: each list of files a refusal names, those that differ
  and those that cannot be read or compared, is named in full with no count
  at ten files or fewer, and past ten by its first ten, then the count of the
  rest and the total. TC-731's method and expected state the same bound and
  drive it at both sides for both lists: ten files named in full, eleven and
  twelve by the first ten and "1 more, 11 in all", "2 more, 12 in all". The
  twelve-file test became the boundary pair; TC-731's evidence is regenerated
  from the tags. No kit script changed.
- **Rows.** First acceptances owed to one sitting: LLR-615 and TC-731, both
  `Drafted`, LLR-615 first; with them SR-252's chain is whole. No `Accepted`
  row was amended.
- **Tests and breakages.** The two boundary tests passed on the code first,
  and each went red under a one-line breakage of the bound (`>` to `>=` for
  the ten-file test, `NAMED = 10` to `11` for the past-ten test), the file
  restored and `git status` clean after each.
- **Deviations from spec:** none. Within it, the bound is stated and driven
  for the list of files that cannot be read or compared as well as the
  differing files, since the old clause covered every list and the step
  bounds both.
- **Byte deltas on budgeted files:** none.
- **Tests:** `run_menu.py iterate` before the rows' commit: `169 passed, 1
  skipped in 55.60s`, `iterate: passed`; the commit set (TC-731's module,
  the five whole-tree modules, the row-text and trace-rule modules) `262
  passed, 2 skipped in 152.38s (0:02:32)`; `trace.py --strict` and
  `check_trajectory.py --strict` exit 0.
<!-- fig: derived="the spec's Deliverable (docs/archive/work/complete/WI-1127-landing-list-bound.md) carries each figure's command and revision" -->
- Deferred open items: none — the build left no decision for the operator;
  the two rows go to the coordinator's next sitting.
