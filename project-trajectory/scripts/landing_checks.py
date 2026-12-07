#!/usr/bin/env python3
"""The landing checks: the unfiltered suite, once, on the exact tree that lands.

A landing runs the check suite `docs/process.toml` `[required-checks] landing`
names (its shell line under `docs/stack.ini` `[check-suites]`) on the staged
landing tree, before the landing commit: after a hand landing's `git merge
--squash` and regeneration, or inside the merge slot's refresh. The commit
checks before it ran a selection (`iterate_checks.py`); this run is where a
dependency the selection missed is caught.

THE RUN. The setting is read first, and an absent or unusable one refuses
before anything runs, naming the file and the key. A worktree that is not the
staged tree refuses too, naming each file: the suite must run on the bytes the
record will name. A tracked file whose working bytes differ from the bytes
git's checkout writes for its staged entry, line endings included, or that
cannot be read or compared, is refused, as is every change git's own
comparison reports (`kitlib/landing.py`, `worktree_diff`); an untracked file
is not looked at. The staged tree's object id is read, any earlier landing record
is deleted, and the suite runs once, its output streamed; a `{tier}` in its
line is the tier `--tier` names, `all` unless the merge slot names its own,
and a `{stage}` stands for `--stage <pin>` when the work item pins its checks
to a stage (`--stage`), nothing otherwise; a pin the line has no `{stage}`
for refuses the run, so a pin is never dropped. A run whose output reports a
skipped step (the gate's SKIP lines) is refused as the full gate refuses it.
A green run on a
tree that did not move writes the landing record (`kitlib/landing.py`), checks
it back through the shared reader, and prints `LANDING PASS` with the
`Landing-Checks:` line the landing commit carries. A red, interrupted or
unfinished run writes no record; a run that moved the staged tree, or after
which the same comparison finds a tracked file differing (line endings alone
included) or that cannot be read or compared, refuses and writes none.

THE ESCAPE. On a red run the step computes one selection itself, on the
landing tree, with that tree's own iterate selector, over the work's whole
change (its merge base with `--base` to `--tip`, or from `--base` to the
working tree), and reads the canary set. Every failing test outside both is an
escape, and the escapes are appended to the escape log, with the failing
tests, the changed paths and the selection, before the refusal is reported.
What it cannot see: no record of what each earlier commit ran is kept, so a
test an earlier commit's narrower selection skipped but the whole change
selects is not an escape; and a runner that names no failing test (no pytest
`FAILED <node>` line) records nothing. An escape is a fact for tuning the
selector or the canary list, never a reason to widen the commit checks. Every
run prints the escape log's running count.

Usage:
  python scripts/landing_checks.py --work-item WI-NNN [--base REV] [--tip REV]
                                   [--tier TIER] [--stage STAGE]
  python scripts/landing_checks.py --verify [--tree SHA]
  python scripts/landing_checks.py --verify-hook
  python scripts/landing_checks.py --escapes
  (each takes --root DIR, default: the working directory)

  --verify       check the landing record against the staged tree (or --tree)
                 through the shared reader, as a hand landing does right before
                 its commit; prints the Landing-Checks: line when it holds
  --verify-hook  the pre-commit hook's report: on the declared trunk, during a
                 merge or squash, with the setting declared, a warning when the
                 record does not hold; always exits 0
  --escapes      print the escape log's count and entries

Exit: 0 passed, verified or reported · 1 refused, red, or not verified ·
2 a command line the parser refuses.

Stdlib-only, cross-platform.

Component: CMP-007
"""

import argparse
import os
import re
import subprocess
import sys
import threading
from pathlib import Path

import iterate_checks
from kitlib import config as kconfig
from kitlib import git as kgit
from kitlib import landing as klanding

_FAILED = re.compile(r"^(?:FAILED|ERROR) (\S.*?)(?: - .*)?$")
# The place a suite's line takes the work item's pinned stage.
STAGE = "{stage}"
# The files a refusal names before it counts the rest.
NAMED = 10


def _stage_command(command, pin):
    """`(command, refusal)`: the suite's line with its stage placeholder
    standing for the pinned stage's arguments, `--stage <pin>`, or for nothing
    when no stage is pinned. Only the placeholder changes: every other byte of
    the line stays as declared (a removed placeholder may leave a doubled
    space, which a shell reads the same). A pin the line has no placeholder
    for is refused, never dropped.

    Implements: SR-252, LLR-615
    """
    if pin and STAGE not in command:
        return command, (
            "the work item pins its landing checks to stage {} but the landing "
            "suite's line ({}) has no {} placeholder to take it: add one, or "
            "remove the pin".format(pin, command, STAGE)
        )
    return command.replace(STAGE, "--stage " + pin if pin else ""), None


def failing_tests(output):
    """The failing test node ids a pytest run names (`FAILED <node>` or
    `ERROR <node>` summary lines), in order, once each."""
    found = []
    for line in output.splitlines():
        match = _FAILED.match(line.strip())
        if match and "::" in match.group(1) and match.group(1) not in found:
            found.append(match.group(1))
    return found


def _bare(node):
    return node.split("[", 1)[0]


def _smoke_nodes(root, config):
    """The node ids the smoke tier collects, or None when they cannot be read."""
    argv = [
        *iterate_checks.pytest_base(),
        "-p",
        "no:xdist",
        "--collect-only",
        *kconfig.split_cmd(config.smoke or ""),
    ]
    proc = subprocess.run(
        argv, cwd=root, capture_output=True, encoding="utf-8", errors="replace"
    )
    if proc.returncode not in (0, 5):
        return None
    return {_bare(ln.strip()) for ln in proc.stdout.splitlines() if "::" in ln}


def landing_selection(root, base, tip):
    """`(plan, problem)`: the landing tree's own iterate plan over the whole
    change, or the reason it cannot be computed."""
    try:
        config = iterate_checks.read_config(root)
    except iterate_checks.ConfigError as exc:
        return None, None, "the selection could not be computed: {}".format(exc)
    plan = iterate_checks.plan(root, base, config, tip=tip)
    return plan, config, None


def classify(root, failing, plan, config, problem):
    """`(escapes, selection_files, widen)` for the `failing` tests, judged
    against the tests the landing-time selection would have run: the focus
    files and the canary set, or, when it widens, the smoke tier's tests and
    the canary set (a widened run never runs the focus files).

    Implements: SR-252, LLR-617
    """
    if plan is None:
        return list(failing), [], problem or ""
    canary = {_bare(n) for n in iterate_checks.read_canary(root, config.layout)}
    widen = plan["widen"] or plan["fallback"] or ""
    files = set() if widen else set(plan["focus"])
    smoke = set()
    if widen and config.selectable:
        smoke = _smoke_nodes(root, config) or set()
    escapes = []
    for node in failing:
        path = node.split("::", 1)[0]
        if path in files or _bare(node) in canary or _bare(node) in smoke:
            continue
        escapes.append(node)
    return escapes, sorted(files), widen


def _env():
    env = dict(os.environ)
    env["PATH"] = os.path.dirname(sys.executable) + os.pathsep + env.get("PATH", "")
    return env


def run_suite(root, command):
    """Run the landing suite's shell line in `root`, streaming its output and
    keeping a copy: `(exit code, output)`. An interrupt stops the suite and
    answers 130."""
    proc = subprocess.Popen(
        command,
        cwd=root,
        shell=True,
        env=_env(),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    kept = []

    def pump():
        for line in proc.stdout:
            kept.append(line)
            sys.stdout.write(line)
            sys.stdout.flush()

    reader = threading.Thread(target=pump, daemon=True)
    reader.start()
    try:
        code = proc.wait()
    except KeyboardInterrupt:
        proc.kill()
        proc.wait()
        reader.join(timeout=5)
        return 130, "".join(kept)
    reader.join()
    return code, "".join(kept)


def _names(paths):
    """`paths` for a refusal: the first NAMED, then the count of the rest and
    the total; a byte git's path holds that is not UTF-8 shown escaped."""
    shown = [
        p.encode("utf-8", "surrogateescape").decode("utf-8", "backslashreplace")
        for p in paths[:NAMED]
    ]
    if len(paths) > NAMED:
        shown.append("and {} more, {} in all".format(len(paths) - NAMED, len(paths)))
    return ", ".join(shown)


def _drift(diff):
    """What a `TreeDiff` shows, one clause per kind, or "" when it is ok."""
    parts = []
    if diff.differing:
        parts.append(
            "tracked files whose bytes differ from the staged tree's, line "
            "endings included ({})".format(_names(diff.differing))
        )
    if diff.unreadable:
        parts.append(
            "tracked files git cannot read or compare ({})".format(
                _names(diff.unreadable)
            )
        )
    if diff.error:
        parts.append(
            "git cannot compare the worktree with the staged tree ({})".format(
                diff.error
            )
        )
    return "; ".join(parts)


def _summary(output):
    lines = [ln.strip() for ln in output.splitlines() if ln.strip()]
    return lines[-1].strip("= ") if lines else "no output"


def _escape_count(root):
    entries, problem = klanding.read_escapes(root)
    path = klanding.escape_log_path(root)
    if problem:
        return "landing: escape log: {}".format(problem)
    return "landing: escape log {}: {} escape(s) recorded".format(path, len(entries))


def _base_of(root, base, tip):
    """The merge base the whole change is read from."""
    if tip is None:
        return base
    out = kgit.git_out(root, ["merge-base", base, tip])
    return out.strip() if out else None


def record_escapes(root, args, suite, code, output):
    """Classify a red run's failing tests and append any escape; the lines to
    print.

    Implements: SR-252, LLR-617
    """
    failing = failing_tests(output)
    if not failing:
        return [
            "landing: the runner named no failing test (exit {}): no escape can "
            "be classified".format(code)
        ]
    base = _base_of(root, args.base, args.tip)
    plan, config, problem = (
        landing_selection(root, base, args.tip)
        if base
        else (None, None, "no merge base of {} and {}".format(args.base, args.tip))
    )
    escapes, files, widen = classify(root, failing, plan, config, problem)
    if not escapes:
        return [
            "landing: {} failing test(s), each inside the landing-time selection "
            "or the canary set: no escape".format(len(failing))
        ]
    entry = {
        "work_item": args.work_item,
        "suite": suite.suite,
        "recorded_at": klanding.now_utc(),
        "failing_tests": failing,
        "escapes": escapes,
        "changed_paths": (plan or {}).get("changed") or [],
        "selection_files": files,
        "selection_widen": widen,
        "canary_nodes": (plan or {}).get("canary")
        or (iterate_checks.read_canary(root, config.layout) if config else []),
    }
    path = klanding.append_escape(root, entry)
    return [
        "landing: ESCAPE - {} failing test(s) outside the landing-time selection "
        "and the canary set, recorded in {}: {}".format(
            len(escapes), path, ", ".join(escapes)
        )
    ]


def _refuse(message):
    print("landing: REFUSED - {}".format(message), file=sys.stderr)
    return 1


def _preflight(root):
    """`(suite, staged tree, refusal)` before a landing run: the setting
    declared, the working tree the staged tree's bytes, the staged tree named
    and any earlier record deleted."""
    suite = klanding.read_landing_suite(root)
    if suite.status != "declared":
        why = klanding.absent_refusal() if suite.status == "absent" else suite.refusal
        return suite, None, why
    drift = klanding.worktree_diff(root)
    if not drift.ok:
        return (
            suite,
            None,
            (
                "the worktree is not the staged tree ({}): stage the landing tree, "
                "or restore each file's checked-out form, first".format(_drift(drift))
            ),
        )
    before = klanding.staged_tree(root)
    if before is None:
        return suite, None, "git cannot write the staged tree"
    return suite, before, klanding.clear_record(root)


def _red(root, args, suite, code, output):
    """A red or interrupted run: escapes recorded, the count printed; the
    exit code."""
    lines = (
        ["landing: interrupted: no landing record is written"]
        if code == 130
        else record_escapes(root, args, suite, code, output)
    )
    for line in lines:
        print(line)
    print(_escape_count(root))
    return _refuse(
        "the landing suite {} exited {}: no landing record".format(suite.suite, code)
    )


def _green(root, args, suite, before, output):
    """A green run: refused if it reported a skipped step or the tree moved,
    else the record written and read back; the exit code."""
    skipped = klanding.skip_refusal(output)
    if skipped:
        print(_escape_count(root))
        return _refuse("{}\nno landing record".format(skipped))
    after, drift = klanding.staged_tree(root), klanding.worktree_diff(root)
    if after != before or not drift.ok:
        print(_escape_count(root))
        return _refuse(
            "the suite moved the tree it ran on (staged {} -> {}; {}): no landing "
            "record".format(before, after, _drift(drift) or "worktree changes none")
        )
    record = {
        "work_item": args.work_item,
        "tree": before,
        "suite": suite.suite,
        "summary": _summary(output),
        "exit_status": 0,
        "escape_log": str(klanding.escape_log_path(root) or ""),
        "recorded_at": klanding.now_utc(),
    }
    path = klanding.write_record(root, record)
    verdict = klanding.verify_record(root, before)
    if not verdict.ok:
        return _refuse(verdict.refusal)
    print("landing: LANDING PASS - record {}".format(path))
    print(klanding.trailer_line(verdict.record))
    print(_escape_count(root))
    return 0


def run(root, args):
    """The landing run; the exit code.

    Implements: SR-252, LLR-615
    """
    suite, before, refusal = _preflight(root)
    if refusal:
        return _refuse(refusal)
    command = suite.command.replace("{tier}", args.tier)
    command, why = _stage_command(command, args.stage)
    if why:
        return _refuse(why)
    print(
        "landing: {} on staged tree {}: {}".format(suite.suite, before, command),
        flush=True,
    )
    code, output = run_suite(root, command)
    if code != 0:
        return _red(root, args, suite, code, output)
    return _green(root, args, suite, before, output)


def verify(root, tree):
    """The verification mode: the record checked against the staged tree,
    or `tree`, through the shared reader; prints the trailer line when it
    holds.

    Implements: SR-252, LLR-616
    """
    tree = tree or klanding.staged_tree(root)
    if tree is None:
        return _refuse("git cannot write the staged tree")
    verdict = klanding.verify_record(root, tree)
    if not verdict.ok:
        return _refuse(verdict.refusal)
    print("landing: the landing record holds for tree {}".format(tree))
    print(klanding.trailer_line(verdict.record))
    return 0


def verify_hook(root):
    """The commit hook's report: a warning on stderr when a landing commit's
    record does not hold; always 0.

    Implements: SR-252, LLR-618
    """
    why = klanding.landing_commit_refusal(root)
    if why:
        print(
            "WARN: this landing commit has no valid landing record ({}). Run "
            "landing_checks.py --work-item <WI> on the staged tree before "
            "committing; the hook reports and never refuses.".format(why),
            file=sys.stderr,
        )
    return 0


def escapes(root):
    """The listing mode: the escape log's count and each entry.

    Implements: SR-252, LLR-617
    """
    entries, problem = klanding.read_escapes(root)
    if problem:
        return _refuse(problem)
    print(_escape_count(root))
    for entry in entries:
        print(
            "  {} {} {}: {}".format(
                entry.get("recorded_at", "?"),
                entry.get("work_item", "?"),
                entry.get("suite", "?"),
                ", ".join(entry.get("escapes", [])),
            )
        )
    return 0


def _parse(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".", help="the project root (default: .)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verify", action="store_true")
    mode.add_argument("--verify-hook", action="store_true")
    mode.add_argument("--escapes", action="store_true")
    parser.add_argument("--work-item", default=None)
    parser.add_argument("--base", default="HEAD")
    parser.add_argument("--tip", default=None)
    parser.add_argument("--tree", default=None)
    parser.add_argument(
        "--tier",
        default="all",
        help="the tier a `{tier}` in the suite's line stands for (default: all)",
    )
    parser.add_argument(
        "--stage",
        default=None,
        help="the work item's pinned stage: a `{stage}` in the suite's line "
        "stands for `--stage STAGE` (nothing when unpinned); a line with no "
        "`{stage}` refuses a pin",
    )
    args = parser.parse_args(argv)
    if not (args.verify or args.verify_hook or args.escapes) and not (
        args.work_item and args.work_item.strip()
    ):
        parser.error("a landing run needs --work-item")
    return args


def main(argv=None):
    args = _parse(argv)
    kconfig.utf8_console()
    root = Path(args.root).resolve()
    if args.verify_hook:
        return verify_hook(root)
    if args.verify:
        return verify(root, args.tree)
    if args.escapes:
        return escapes(root)
    return run(root, args)


if __name__ == "__main__":
    sys.exit(main())
