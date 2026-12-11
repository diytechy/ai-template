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
  files, replacing the census. Other languages are WI-1153.
- **S2.** No authority moves. The finder exits 0 in every mode. `[step:dupes-census]`
  keeps its warn-first contract, and the re-stamp is the reviewed hand commit
  SR-182 already prescribes.
- **S3.** The input space is enumerated:
  - the Python functions, methods and nested functions under the declared tree,
    after the `exclude` globs;
  - one rules file and one reviewed file, each optional and each validated
    entry by entry. A malformed entry is reported and skipped. A missing file
    reads as empty.

  `--changed-since` takes a ref that git resolves; an unresolvable ref exits
  with a message naming it. A file that fails to parse is reported as a notice
  and skipped.
- **S4.** `planmode = "single"`: it promises behaviour over an input space (every
  function under the tree) and touches the census step.
- **S5.** One new script, two new declared files (rules, reviewed) with
  documented shapes, and a changed census command. The census output now
  counts the identical mode's groups. Its stamp is re-stamped once. SR-182's
  text names the present measure, so its amendment goes to a sitting, and
  LLR-195 is re-cut.
- **S6.** No `needs`. No third-party package: stdlib only.
- **S7.** The modes, files and options are those the effort doc lists; nothing
  else.

## Done-when

- [ ] Each mode finds what the effort doc states and skips what it states:
      renamed locals; a mapping pattern's `**rest`; a 6-way behaviour clone (15
      pairs); `json.load` not making a local `load` a wrapper; nested and wrapper
      pairs skipped. Each is proved by a test, and each test by a one-line
      breakage, quoted.
- [ ] Suppressions behave as stated: a member's body edit re-opens; a `null`
      fork never re-opens; a grown group names its entry; stale entries only on
      full-tree runs; malformed entries reported, not raised; `--skip-tests`
      keeps a test entry live.
- [ ] `--changed-since` handles a non-ASCII path and a root inside the repo.
- [ ] The rule mode ignores fingerprints in comments and docstrings. A full-tree
      run reports an owner glob matching no file. `--code-map` renders owners
      and open overlaps.
- [ ] `[step:dupes-census]` runs the finder. `check_dupes_census.py` and its
      tests are gone. The stamp is re-stamped in its own commit, with the reason.
- [ ] The rows stating this are drafted or amended (SR-182 amended, LLR-195
      re-cut, TCs for the behaviours above), evidence regenerated, the RESYNC
      entry written, and `trace.py --strict` and `check_trajectory.py --strict`
      clean.
