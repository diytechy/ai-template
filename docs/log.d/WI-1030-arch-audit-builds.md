## 2026-12-08 — WI-1030: checks A and C, and the run menu's audit gains its architecture and hats parts with an independent critique

Variant F's tenth row, built on `maint/wi-1030` from its single plan
(`docs/plans/WI-1030/plan.md`, the coordinator's answers D1 to D7), with the
commit hooks on; the spec is closed to `docs/archive/work/complete/`, its
Deliverable names every change, and `docs/plans/WI-1030/record.md` holds each
commit's checks, red-first lines and breakage proofs.

**Deliverables.**
- Check A, the value-domain advisories (`scripts/arch_checks.py`): three
  closed classes over interface forms and design-row dimensions, warn-only in
  `trace.py`'s console, summary and report; five findings on this tree.
- Check C, the per-component dependency matrix: propagation cost, hubs,
  clusters and decomposition candidates (CMP-008 first), component-level edges
  and cycles, every unplaceable endpoint named; a suggestion only.
- The dashboard's How (SW architecture) tab renders both in an advisory
  section (`scripts/rendering/traj_arch_suggest.py`).
- `run.cmd audit [ruled-cover|arch|hats]` (`scripts/audit.py`): the closed
  part set, one findings bundle per run, the arch part's instruments and
  declared `[audit] tools`, the hats worksheet, and the judgement halves
  (`scripts/audit_session.py`): an independent session from the enabled route
  pool, refused with no route enabled, refused when it changes the spine, its
  findings filed through intake (`intake.file_audit_findings`).
- The `audit-critique` kit skill, indexed, with its agent copies.
- Rows, all `Drafted`: SR-253; IF-333 to IF-336; LLR-627 to LLR-634;
  TC-747 to TC-754. TC-431 (accepted) amended, text only; IF-022 amended.

**Deviations from the plan** (each in the Deliverable): check C's module
matrices hold imports alone, interface edges joining the component level; no
standalone open item, open items filed beside their work item; the RESYNC
entry from the first commit; SR-253 as every new row's parent; the cases'
tier `Full`; one `domain` field on `trace.py`'s findings within its composer
budget; `--bundle` for `--bundle-dir` and no `--no-file`.

**Byte deltas on budgeted files:** none (`PROCESS.md` and
`AGENTS.template.md` untouched).

**Tests** (each commit's iterate checks and the importers the selection left
out, with `-n 6`; the full lists are in the record): iterate `2282 passed, 3
skipped`, `936 passed`, `1350 passed, 17 skipped`, `387 passed`, `16 passed`;
importers `1913 passed, 2 skipped` with two of the change's own reds, fixed and
re-run `158 passed, 1 skipped`, then `537 passed, 1 skipped`, `2473 passed, 1
skipped`, `1045 passed, 2 skipped`.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate; python -m pytest <the importer modules the record lists> -q -n 6" rev="547a58f64..73a9379e3, each at its own commit" -->

**Review round 1** (Sol `gpt-6.1-sol` low via `codex exec` in two halves;
Neon `gemini-4-neon-low` via `agy`, APPROVE): one MAJOR (a failing module
probe aborted the audit) and three MINORs (a vacuous component's unplaced
endpoints not rendered; SR-253 giving `ruled-cover` a judgement session; the
briefs repeating the skill's rules), each adopted by the coordinator's ruling
and fixed in `4e35b35c0`: the probe's error recorded as `not-installed`, every
component's endpoints rendered, the judgement half the arch and hats parts'
only, and the skill the rules' one home, its text carried whole by each
brief. Each fix red first, each guard proved by a one-line breakage; iterate
`327 passed`, importers `255 passed, 1 skipped`; the dry run passes again at
`4e35b35c0`.
<!-- fig: cmd="python project-trajectory/scripts/run_menu.py iterate; python -m pytest <the round-1 importer modules the record lists> -q -n 6" rev=4e35b35c0 -->

**Acts owed, to one sitting:** first acceptances of SR-253, LLR-627 to
LLR-634 and TC-747 to TC-754; the amendment of TC-431 (`method`,
`expected`). A dry run with those flips and the act's record copy passed
`trace.py --strict` at `73a9379e3`.

Deferred open items: none — every call this item met is a coordinator answer
(D1 to D7) recorded in its plan.
