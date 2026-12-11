+++
id = "WI-1152"
title = "A shipped duplicate finder (identical, similar, behaviour and rule modes, digest-pinned suppressions) supersedes the dupes census"
workstream = "process"
sr_refs = ["SR-182", "SR-216"]
needs = []
specref = "docs/specs/modularity-port.md#wi-1152-the-duplicate-finder"
buildtier = "medium"
safety_class = "ordinary"
priority = 2
planmode = "single"
+++

## Context

Filed on trunk on 2026-12-11 at the operator's word, given in a session working
in a downstream repo. The kit measures one kind of duplication: identical
function bodies in its own scripts, as a count (SR-182). The modularity-port
effort doc's gap table names five more:

- near-identical functions;
- functions written differently that do one job;
- concerns found outside their registered owner;
- suppressions that re-open when a body changes;
- findings scoped to a change.

All are built and reviewed downstream. This row ships them for Python, in one
script, and retires `check_dupes_census.py` so the measure keeps one home. The
specref states every behaviour. It stays warn-first: D-7 and OI-58 rule that
duplication is measured and never gated, and no mode here gains a gate.

## Scope answers

- **S1.** One deliverable: the finder for Python, with its rules and reviewed
  files, replacing the census. The code, tests and census switch land
  unattended. LLR-195's re-cut is an accepted row amended, so it shows as
  drift; the Deliverable lists it as owed to a sitting, which follows the
  close. Other languages are WI-1153.
- **S2.** No authority moves.
  - Every report exits 0, whatever it finds.
  - A usage error exits 2 and writes no report: an unresolvable
    `--changed-since` ref, or a named path that does not exist.
  - `[step:dupes-census]` keeps its warn-first contract, and the re-stamp is the
    reviewed hand commit SR-182 already prescribes.
- **S3.** The input space is enumerated:
  - the Python functions, methods and nested functions under the declared tree,
    after the `exclude` globs. A file that fails to parse or decode is
    reported as a notice and skipped.
  - one rules file and one reviewed file, both TOML. Their names and homes
    follow the kit's carrier conventions, and the builder states them. Each
    is optional. A missing file reads as empty.
  - A file that fails to parse, or has the wrong root shape, is reported as a
    problem and read as empty.
  - Each entry is validated on its own: a malformed entry is reported and
    skipped.
- **S4.** `planmode = "single"`: it promises behaviour over an input space (every
  function under the tree) and touches the census step.
- **S5.** One new script, two new declared files (rules, reviewed) with the
  fields the effort doc lists, and a changed census command.
  - **The census:** its output still compares the duplicated-function-body
    count against the `[dupes-census]` stamp, warn-only. Above, below and
    unstamped are reported exactly as today. The count now comes from the
    identical mode's normalization, so the stamp is re-stamped once.
  - **The rows:** SR-182's words still hold, so it does not change. LLR-195,
    which names the present body measure, is re-cut.
- **S6.** No `needs`. No third-party package: stdlib only.
- **S7.** The modes, files and options are those the effort doc lists; nothing
  else.

Critiqued 2026-12-11 by Sol (low) and Hydrogen (high), both CHANGES-REQUESTED.
Every finding was adopted, in S1, S2, S3, S5 and the Done-when. In the
confirming round, Hydrogen approved. Sol found that TOML has no null, so a fork
is now `fork = true`, adopted in the effort doc and the Done-when. The record is
`docs/reviews/2026-12-11-scope-critiques/modularity-port.md`.

## Done-when

- [ ] Each mode finds what the effort doc states and skips what it states:
      - renamed locals and a mapping pattern's `**rest` still match;
      - a 6-way behaviour clone gives 15 pairs;
      - `json.load` does not make a local `load` a wrapper;
      - nested and wrapper pairs are skipped.

      Each is proved by a test, and each test by a one-line breakage, quoted.
- [ ] Suppressions behave as stated:
      - a member's body edit re-opens the finding;
      - a fork entry (`fork = true`, no digests) never re-opens, and an entry
        with both a fork mark and digests, or neither, is reported malformed;
      - a grown group names its entry;
      - stale entries are reported only on full-tree runs;
      - malformed entries and malformed files are reported, not raised;
      - `--skip-tests` keeps a test entry live.
- [ ] `--changed-since` handles a non-ASCII path and a root inside the repo. An
      unresolvable ref exits 2 with no report.
- [ ] The rule mode ignores fingerprints in comments and docstrings. A full-tree
      run reports an owner glob matching no file. `--code-map` renders owners
      and open overlaps.
- [ ] `[step:dupes-census]` runs the finder, and reports above, below and
      unstamped against `[dupes-census]` as before, warn-only.
      `check_dupes_census.py` and its tests are gone. The stamp is re-stamped
      in its own commit, with the reason.
- [ ] LLR-195 is re-cut and TCs for the behaviours above are drafted, with
      evidence regenerated. SR-182 is unchanged. The Deliverable lists LLR-195
      as owed to a sitting. The RESYNC entry is written, and
      `trace.py --strict` and `check_trajectory.py --strict` are clean.
