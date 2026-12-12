#!/usr/bin/env python3
"""check_duplicates.py — the duplicate finder (WI-1152, WI-1153): identical,
similar, behaviour, rule and redefinition modes over Python, PowerShell, the
brace languages and shell, digest-pinned suppressions, and the standing
duplication census it supersedes `check_dupes_census.py` with.

WARN-FIRST, BY RULING. Every report exits 0, whatever it finds: D-7 tore
down a duplication GATE whose findings were 93% accepted idioms, and OI-58
re-armed the MEASUREMENT, not the gate. No mode here gains a gate without
the operator's ruling. `--strict` is accepted for the step convention's
uniform command shape and changes nothing.

    check_duplicates.py [--root DIR] [PATH ...] [--mode M ...]
        [--changed-since REF] [--skip-tests] [--format text|json|md]
        [--code-map] [--emit-suppressions] [--census] [--strict]

THE MODES (all five by default; `--mode` picks, repeatable):

  * identical — normalized AST hashes match (locals renamed in order of first
    use; docstrings, comments and annotations dropped);
  * similar — the multiset Jaccard of 5-token shingles is 0.85 or more;
  * behavior — functions written differently that do one job: the
    rarity-weighted Jaccard of what they call, pass, hold and read is 0.6 or
    more;
  * rule — a concern's fingerprints found outside its registered owner;
  * redefinition — a function defined twice in one PowerShell or shell file,
    every definition's line named: only the later one runs. Never suppressed.

THE LANGUAGES (`duplicates/readers.py` holds the extension table): units
compare only within one family; an extension outside the table is not read.
PowerShell is read through `pwsh`, once per run, cached under the system temp
folder; `pwsh` absent or failing, each PowerShell file is a notice,
"PowerShell not read", never a silent pass. `.psd1`, `.cmd` and `.bat` are
scanned for rule fingerprints and hold no units. A file a reader cannot lex
is a notice and its units are skipped.

A unit is a function, method or nested function with at least 3 code lines,
named `<path>::<Qual.name>`. A looser mode never repeats a stricter mode's
pair; a nested pair and a wrapper pair (`f()` resolving to the callee's
own file or the module it is imported from, `self.f()` / `cls.f()` to the
caller's own class) are skipped.

THE DECLARED FILES, both optional TOML under the root (a missing one reads
as empty; a malformed file or entry is reported, never raised):

  * `docs/duplicates-rules.toml` — `exclude` globs and `[[rule]]` tables
    (`id`, `concern`, `owner`, `allowed` = [{glob, reason}], `scope`,
    `fingerprints`, `reason`);
  * `docs/duplicates-reviewed.toml` — `[[entry]]` tables (`id`, `mode`,
    `members`, `reason`, and `digests` = {member = digest} or `fork = true`).
    An entry suppresses its finding; an edit to a member's body re-opens it;
    a fork never re-opens; a grown group names the entry; a second entry
    naming an earlier one's members is a problem. `--emit-suppressions`
    prints a ready entry for each open finding, a re-opened one's under its
    own id and reason, to file in its place.

SCOPE AND OUTPUT. The tree is the named paths, else the stack profile's
`[paths] src` and `tests`, else the root. `--changed-since REF` keeps the
findings touching a file changed since the merge base with REF (committed,
staged, unstaged and untracked). Stale reviewed entries are listed only on a
full-tree run. `--skip-tests` drops findings whose members are all tests.
`--code-map` prints the rules file's ownership table with each concern's
open overlaps, then the problems, notices and absent inputs.

THE CENSUS (`--census`): the identical mode over the Python files of
`project-trajectory/scripts` (no other reader runs there), its classes
counted as groups, redundant copies and redundant lines and compared against `docs/stack.ini` `[dupes-census]`: above is a WARN, below
asks for a downward re-stamp, unstamped prints the bare reading. The stamp
is hand-kept and re-stamped only in a reviewed commit with its reason.

    [step:dupes-census]
    command = {py} project-trajectory/scripts/check_duplicates.py --root . --census

EXIT CODES. 0 for every report. 2, with no report, for a usage error: an
unresolvable `--changed-since` ref, a named path that does not exist, or a
command line the parser refuses.

Stdlib only.

Implements: SR-182, SR-216, LLR-195, LLR-709, LLR-713, LLR-714, LLR-715, LLR-716, LLR-677, LLR-678, LLR-679

Component: CMP-007
"""

import argparse
import sys
from pathlib import Path

from duplicates import declared, modes, python_reader, report, rules, scope, suppress
from duplicates.readers import reader_for
from duplicates.units import NotRead, ReadError, name_members
from kitlib import config as _kitconfig
from kitlib.config import utf8_console as _utf8_console

STACK_INI = _kitconfig.STACK_INI
SECTION = "dupes-census"
CENSUS_TREE = "project-trajectory/scripts"
ALL_MODES = ("identical", "similar", "behavior", "rule", "redefinition")


def _parser():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--root", default=".", help="repo root (default: cwd)")
    ap.add_argument(
        "paths", nargs="*", help="files or folders to read (default: the declared tree)"
    )
    ap.add_argument(
        "--mode",
        action="append",
        choices=ALL_MODES,
        help="a mode to run (repeatable; default: all)",
    )
    ap.add_argument(
        "--changed-since",
        metavar="REF",
        help="keep findings touching a file changed since the merge base with REF",
    )
    ap.add_argument(
        "--skip-tests",
        action="store_true",
        help="drop findings whose members are all tests",
    )
    ap.add_argument("--format", choices=sorted(report.RENDER), default="text")
    ap.add_argument(
        "--code-map", action="store_true", help="print the rules file's ownership table"
    )
    ap.add_argument(
        "--emit-suppressions",
        action="store_true",
        help="print a ready reviewed entry for each open finding",
    )
    ap.add_argument(
        "--census",
        action="store_true",
        help="the census over project-trajectory/scripts against [dupes-census]",
    )
    ap.add_argument(
        "--strict",
        action="store_true",
        help="accepted for the [step:] convention; never changes the exit code",
    )
    return ap


# --- reading the tree ---------------------------------------------------------


def _read_text(root, rel):
    data = (Path(root) / rel).read_bytes()
    return data.decode("utf-8-sig")


def _units_of(reader, rel, text, notices):
    """The file's units, or None (with a notice) when they cannot be read."""
    try:
        return reader.read(rel, text)
    except NotRead as exc:
        notices.append("{}: {}".format(rel, exc))
    except ReadError as exc:
        notices.append("{}: not read ({})".format(rel, exc))
    return None


def _blanked(reader, rel, text, read_ok, notices):
    """The file blanked for the rule scan, or None; a blanking failure is a
    notice only when the units were read (else the read's notice says it)."""
    try:
        return reader.blank(text)
    except ReadError as exc:
        if read_ok:
            notices.append("{}: not scanned ({})".format(rel, exc))
    return None


def _claimed(files):
    """`{reader: [rel, ...]}` of the files some reader claims, in order."""
    claimed = {}
    for rel in files:
        reader = reader_for(rel)
        if reader is not None:
            claimed.setdefault(reader, []).append(rel)
    return claimed


def _read_file(root, reader, rel, notices, blanked):
    """The units of one file, `blanked[rel]` set when `blanked` is a dict;
    an unreadable file is a notice and no units."""
    try:
        text = _read_text(root, rel)
    except (OSError, UnicodeDecodeError) as exc:
        notices.append("{}: not read ({})".format(rel, exc.__class__.__name__))
        return []
    file_units = _units_of(reader, rel, text, notices)
    if blanked is not None:
        done = _blanked(reader, rel, text, file_units is not None, notices)
        if done is not None:
            blanked[rel] = done
    for unit in file_units or []:
        unit.test = reader.is_test(rel)
    return file_units or []


def read_units(root, files, notices, blank=False):
    """`(units, {rel: blanked text})` of every file a reader claims; the
    blanked text (comments and docstrings out) only when `blank` asks, and
    whether or not the file's units could be read. Each reader's `prepare`
    runs once, before its files are read."""
    units, blanked = [], {}
    for reader, rels in _claimed(files).items():
        reader.prepare(root, rels)
        for rel in rels:
            units += _read_file(root, reader, rel, notices, blanked if blank else None)
    return name_members(units), blanked


# --- the report ---------------------------------------------------------------


class Run:
    """One report run's inputs, read once."""

    def __init__(self, root, args):
        self.root = Path(root).resolve()
        self.modes = tuple(args.mode or ALL_MODES)
        self.full_tree = not args.paths and not args.changed_since
        self.notices = []
        self.changed = (
            scope.changed_since(self.root, args.changed_since)
            if args.changed_since
            else None
        )
        starts = scope.start_paths(self.root, args.paths, self.notices)
        self.rules = declared.load_rules(self.root)
        self.reviewed = declared.load_reviewed(self.root)
        self.files = scope.tree_files(self.root, starts, self.rules.exclude)
        wants_rules = "rule" in self.modes or args.code_map
        self.units, self.blanked = read_units(
            self.root, self.files, self.notices, blank=wants_rules
        )
        self.digests = {u.member: u.digest for u in self.units}

    def rule_findings(self):
        found = rules.scan(self.rules.items, self.blanked)
        if self.full_tree:
            found += rules.unmatched_owners(self.rules.items, self.files)
        return found

    def findings(self, skip_tests):
        found = modes.find(self.units, self.modes)
        if "rule" in self.modes:
            found += self.rule_findings()
        found, matched = suppress.apply(found, self.reviewed.items, self.digests)
        stale = []
        if self.full_tree:
            stale = suppress.stale(self.reviewed.items, matched, self.modes)
        if skip_tests:
            found = [f for f in found if not f.test]
        if self.changed is not None:
            found = [f for f in found if set(f.paths) & self.changed]
        return found, stale

    def result(self, findings, stale):
        return {
            "findings": findings,
            "problems": self.rules.problems + self.reviewed.problems,
            "stale": stale,
            "notices": self.notices,
            "absent": [d.absent for d in (self.rules, self.reviewed) if d.absent],
        }


def _report(root, args):
    run = Run(root, args)
    if args.code_map:
        rows = rules.code_map(run.rules.items, run.rule_findings(), run.files)
        extra = run.result([], [])
        del extra["findings"]
        return report.render_map(rows, extra, args.format)
    findings, stale = run.findings(args.skip_tests)
    if args.emit_suppressions:
        return suppress.emit(
            report.ordered(findings), run.digests, run.reviewed.raw_ids
        )
    return report.render(run.result(findings, stale), args.format)


# --- the census ---------------------------------------------------------------


def _load_baseline(root):
    """`(groups, copies, lines)` from `docs/stack.ini` `[dupes-census]`, or
    `None` when no baseline is stamped yet (a fresh/scaffolded repo). A
    profile that exists but cannot be read or parsed raises."""
    cp = _kitconfig.read_stack_ini(Path(root) / STACK_INI)
    if cp is None or not cp.has_section(SECTION):
        return None
    return (
        cp.getint(SECTION, "groups"),
        cp.getint(SECTION, "copies"),
        cp.getint(SECTION, "lines"),
    )


def census_classes(root):
    """The identical classes over the census tree's Python files (LLR-195
    counts Python; no other reader runs here), as lists of units."""
    tree = Path(root) / CENSUS_TREE
    files = scope.tree_files(root, [tree], [])
    files = [f for f in files if reader_for(f) is python_reader.READER]
    units, _ = read_units(root, files, [])
    return modes.identical_classes(units)


def census(root):
    if not (Path(root) / CENSUS_TREE).is_dir():
        print("{}: OK - no {}/ here.".format(report.NAME, CENSUS_TREE))
        return 0
    reading = report.census_reading(census_classes(root))
    out, err = report.census_lines(reading, _load_baseline(root))
    for line in out:
        print(line)
    for line in err:
        print(line, file=sys.stderr)
    return 0


def main(argv=None):
    _utf8_console()
    args = _parser().parse_args(argv)
    root = Path(args.root).resolve()
    if args.census:
        return census(root)
    try:
        text = _report(root, args)
    except scope.UsageError as exc:
        print("{}: {}".format(report.NAME, exc), file=sys.stderr)
        return 2
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
