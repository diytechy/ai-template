"""The duplicate finder's scope (WI-1152): the tree it reads, which units are
tests, and `--changed-since`.

THE TREE is the named paths when any are given (each must exist), else the
stack profile's `[paths] src` and `[paths] tests` when declared, else the
root. The walk skips `__pycache__` and every directory whose name starts with
a dot, then the rules file's `exclude` globs. Globs match the `/`-separated
root-relative path with `fnmatch`, where `*` spans `/`.

A TEST unit's path has a `tests` or `test` directory part, or its file is
`test_*`, `*_test.<ext>` or `conftest.py`.

`--changed-since REF` lists, relative to the root, every file changed since
the merge base of REF and HEAD: committed, staged and unstaged changes
against the working tree, and untracked files. The listings are read
NUL-separated, so a non-ASCII name survives, and they run in the root, so a
root inside the repository reads its own relative paths.

Implements: SR-182, SR-216, LLR-716

Component: CMP-007
"""

import fnmatch
import os
import re
from pathlib import Path, PurePosixPath

from kitlib import config as kitconfig
from kitlib import git as kitgit


class UsageError(Exception):
    """A command line the finder cannot run: exit 2, no report."""


def matches(rel, globs):
    return any(fnmatch.fnmatchcase(rel, g) for g in globs)


def is_test(rel):
    parts = PurePosixPath(rel).parts
    name = parts[-1] if parts else ""
    if any(p in ("tests", "test") for p in parts[:-1]):
        return True
    stem = name.rsplit(".", 1)[0]
    return name.startswith("test_") or stem.endswith("_test") or name == "conftest.py"


def _declared_roots(root, notices):
    try:
        profile = kitconfig.read_stack_ini(Path(root) / kitconfig.STACK_INI)
    except kitconfig.StackIniError as exc:
        notices.append(
            "docs/stack.ini not read ({}); the whole root is the tree".format(exc)
        )
        return []
    if profile is None or not profile.has_section("paths"):
        return []
    values = [profile.get("paths", k, fallback="") for k in ("src", "tests")]
    found = [Path(root) / p for v in values for p in re.split(r"[\s,]+", v) if p]
    return [p for p in found if p.exists()]


def start_paths(root, named, notices):
    """The paths the walk starts from; raises `UsageError` for a named path
    that does not exist."""
    if named:
        paths = []
        for name in named:
            path = Path(name) if os.path.isabs(name) else Path(root) / name
            if not path.exists():
                raise UsageError("no such path: {}".format(name))
            paths.append(path)
        return paths
    return _declared_roots(root, notices) or [Path(root)]


def _skipped_dir(name):
    return name == "__pycache__" or name.startswith(".")


def _walk(path):
    if path.is_file():
        yield path
        return
    for current, dirs, files in os.walk(path):
        dirs[:] = sorted(d for d in dirs if not _skipped_dir(d))
        for name in sorted(files):
            yield Path(current) / name


def tree_files(root, starts, exclude):
    """Root-relative `/`-separated paths of every file in the tree."""
    root = Path(root).resolve()
    seen = {}
    for start in starts:
        for path in _walk(Path(start).resolve()):
            try:
                rel = path.relative_to(root).as_posix()
            except ValueError:
                rel = path.as_posix()
            if not matches(rel, exclude):
                seen[rel] = None
    return list(seen)


def changed_since(root, ref):
    """The root-relative paths changed since the merge base of `ref` and
    HEAD; raises `UsageError` when git cannot answer."""
    base = kitgit.git_out(root, ["merge-base", ref, "HEAD"])
    if base is None or not base.strip():
        raise UsageError(
            "--changed-since: cannot resolve a merge base of {} and HEAD".format(ref)
        )
    changed = kitgit.git_paths(
        root, ["diff", "--name-only", "--relative", base.strip()]
    )
    untracked = kitgit.git_paths(root, ["ls-files", "--others", "--exclude-standard"])
    if changed is None or untracked is None:
        raise UsageError("--changed-since: git cannot list the changes under the root")
    return set(changed) | set(untracked)
