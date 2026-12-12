## 2026-12-12 — WI-1152: a shipped duplicate finder (identical, similar, behaviour and rule modes, digest-pinned suppressions) supersedes the dupes census

Built on `maint/wi-1152` (cut from `claude_online` at `a8c6e378c`) with a
single plan (`docs/plans/WI-1152/plan.md`), from the modularity-port effort
doc's "WI-1152: the duplicate finder" and the 2026-12-11 scope critiques. The
spec's Deliverable holds the per-condition record and the rows owed;
`docs/plans/WI-1152/record.md` quotes every breakage run.

- **What shipped.** `project-trajectory/scripts/check_duplicates.py` and its
  package `scripts/duplicates/`, stdlib only, Python only: four modes
  (identical, similar, behaviour, rule), two optional declared files (the
  rules file and the reviewed file, both TOML under docs/, named in the
  RESYNC entry), the options the effort doc lists, every report exit 0, a
  usage error exit 2. The language seam is one reader object (`family`,
  `extensions`, `read`, `blank`) listed in
  `project-trajectory/scripts/duplicates/readers.py`; every mode works on
  unit records alone, so WI-1153 adds readers and touches no mode.
- **The census.** `[step:dupes-census]` now runs the finder's `--census`,
  with the retired script's OK, WARN, re-stamp and bare-reading lines and its
  warn-only exit. `check_dupes_census.py` and its tests are gone (declared
  absences). The stamp was re-stamped in its own commit, 2/2/32 -> 5/5/45:
  the stamp had already drifted to 4/4/41 under the retired measure, and the
  identical mode's local renaming adds one class the body hash missed
  (`check_perf`'s two breach tests).
- **Rows.** LLR-195's detail re-cut and TC-190's method amended, text only,
  both owed to a sitting; SR-182 unchanged. New Drafted rows LLR-709 to
  LLR-716 and TC-836 to TC-844. Marks raised to LLR 716 and TC 844.
- **Shipped.** Bootstrap mapping rows for the command and its eleven
  modules (parent SR-182); a RESYNC entry anchored at `a8c6e378c`.
- **Review:** Reviewed by an independent Claude Opus session only (cloud: no
  agy/Codex); a cross-family review is still owed before this merges to
  `refactor_again`.
