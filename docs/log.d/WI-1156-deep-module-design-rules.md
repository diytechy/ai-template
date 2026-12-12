## 2026-12-12 — WI-1156: deep-module-design gains five rules and the duplicate finder's triage

Built on `maint/wi-1156` (cut from `claude_online` at `dd8359270`, which holds
WI-1152's shipped finder) from the coordinator's brief; `planmode = "none"`,
prose only, the build in `0822aadef`. One builder. The spec's Deliverable holds
the per-item record.

- **The skill.** `deep-module-design` gains the deletion test (step 2) and the
  Rule of Three (step 6, now holding the mode-flag clause step 5 carried), then
  the triage of a `check_duplicates.py` finding (consolidate, record as
  reviewed, record as a fork, add a rule), proving equivalence before deleting
  a duplicate, recording an intentional fork in `docs/duplicates-reviewed.toml`
  and asking before merging it, and repositories staying independent. The
  0→A→B rule is linked, not restated: the link is root-relative so it resolves
  from the source and every copy. The description names triaging a finding.
- **Views.** `skills/INDEX.csv` regenerated; the `.claude/` and `.agents/`
  copies refreshed by `bootstrap.py --sync`. `--check` and `--check-agents`
  pass; a drifted copy (`STALE`) and a source-relative link (`LINK ... names
  no file from this copy`, exit 1) each turned the check red, then restored.
- **RESYNC.** One entry, anchored at `dd8359270`, names the five rules, the
  triage, the renumbered steps and the changed index row.
- **Checks.** Skills, materialization and dogfood-sync tests `201 passed, 1
  skipped`; RESYNC pack tests `12 passed`; `trace.py --strict` and
  `check_trajectory.py --strict` clean; `run_menu.py iterate` ok but for its
  `check_resync.py` lint, which measures from this box's stale local
  `refactor_again` (`956e3f678`) and so reads the four entries already landed
  on `claude_online` as unanchored. With `refactor_again` at `dd8359270` in a
  scratch clone it passes.

Deferred open items: none — the work item raised no open decision.
