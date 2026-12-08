#!/usr/bin/env python3
"""The iterate checks: prove the change in hand, then check the product is alive.

One run answers two questions, and its cost follows the size of the change,
not the size of the suite:

  FOCUS   Does the change I just made work? The test files this change names:
          a changed test file; the tests that name a changed source module (an
          import, a `load_script` call, a `<name>.py` literal); the tests the
          spine links to it (the map `trace.py --tests-for` prints); and the
          tests that name a changed non-Python file.
  CANARY  Is every capability still basically alive? The fixed list
          `docs/stack.ini` `[iterate] canary_list` names (default
          tests/canary.txt), one end-to-end happy path per capability. Its size
          is capped by `[iterate] canary_max` (default 20), so it cannot grow
          with the suite.

The declared lints run beside the tests: `[iterate] lints`, one shell line per
line, or, when that is not declared, the gate harness at the smoke tier with
its test step left out (`check.py --jobs 0 --tier smoke --skip-tests`), so the
stage's lints run and no test runs twice. A failing lint fails the run.

THE CANARY LIST IS CHECKED FIRST, on every run, a change of records alone
included: an absent or empty list, a duplicate entry, a count over the cap, or
an entry naming a test file, a test or a parametrized case that does not
exist refuses the run,
naming the list and the cause, before any lint or test starts. A project whose
commit suite is not this one never runs it, so its list is never asked for.

A SENSOR, NEVER A PROOF. A pass here says the change works and nothing is
obviously broken. It makes no claim about a test this change does not name: a
dependency the selection missed stays unrun until a deeper run, and the plan
this step prints lists every changed path it could not map and every module
it narrowed. The unfiltered suite still runs once per landing
(`landing_checks.py`), where a miss is caught and recorded as an escape.

NARROWING A SHARED MODULE. A module whose tests hold more than HUB_FUNCTIONS
test functions is focused by the definitions the change touches: the
module's own test files (`test_<module>*.py`), the tests that mention a
touched definition's name, and the evidence of the test cases that verify
the requirement ids on its `Implements:` line. A change outside every
definition, or one whose definitions cannot be read, keeps the whole set.

WHAT RUNS NO TEST. A change made only of records (reviews, logs, plans,
handoffs), of the state the lints already hold (work-item rows, generated
views, the `[generated]` paths that are not Python) and of the canary list
itself runs the lints alone.

WIDENING. A change no selection can be honest about runs the declared smoke
tier and then the canary set, and says so: pytest.ini, the coverage and
requirements files, a conftest hook, a conftest change outside every
definition, or an unavailable comparison base. `--wide` asks for that.

A STACK WITH NO SELECTOR. The selection reads Python imports and script
loads, so it serves a Python source tree tested by pytest. `[iterate]
selector` says which: `python-pytest`, `none`, or `auto` (the default:
`python-pytest` unless the architecture map is in `files` mode or `[product]
test` does not run pytest). With no selector, a change of records alone still
runs the lints alone; any other change says so and runs the lints, the
declared smoke tier (`[product] test` with `[tiers] smoke`) and the canary set
(`[iterate] canary_command`, or the list's entries handed to `[product] test`).
An absent or empty `[product] test`, or an absent `[tiers] smoke`, refuses
before anything runs: a stack with no selector never passes on an empty run.

Usage:
  python scripts/iterate_checks.py [--root DIR] [--base REV] [--print] [--wide]
                                   [--no-lints]

  --base REV   the change is everything since the merge base with REV, the
               index, the working tree and untracked files included (default:
               HEAD, the uncommitted change)
  --print      print the plan as JSON and run nothing
  --wide       run the smoke tier and the canary set whatever the change
  --no-lints   skip the declared lints

Exit: 0 every step passed · 1 a step failed, or the canary list is refused ·
2 a declaration this step reads is unusable. A revision with no merge base
widens the run, as an unavailable comparison does.

Stdlib-only, cross-platform.

Component: CMP-007
Requests: IF-102

Contracts: IF-329 - the seam this module declares (process.md §8; its row of
record in docs/requirements/interfaces.toml).

Contract IF-329: the canary list: UTF-8 text, one test node identifier per line, a
    hash mark opening a comment and blank lines ignored; each identifier once,
    from one entry up to the declared inclusive cap

`read_canary` reads the list, for this step and for the landing step;
`validate_canary` refuses one that breaks this form, naming the list and the
cause, before any lint or test runs, and does not check it on a stack with no
change selector that declares its own canary command. What it refuses is
LLR-613's.
"""

import argparse
import ast
import concurrent.futures
import importlib.util
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

import spine_carrier
from kitlib import config as _kitconfig
from kitlib import git as _kitgit
from kitlib import spine as kspine

SCRIPTS = Path(__file__).resolve().parent
SECTION = "iterate"
SELECTORS = ("auto", "python-pytest", "none")
CANARY_LIST_DEFAULT = "tests/canary.txt"
CANARY_MAX_DEFAULT = 20
# The test command a profile that declares none runs (the gate harness's own).
DEFAULT_TEST = "{py} -m pytest -q"
# A change here reaches every test, so no selection is honest: widen.
HARNESS = frozenset(
    {
        "pytest.ini",
        "pyproject.toml",
        "setup.cfg",
        "tox.ini",
        ".coveragerc",
        "requirements-dev.txt",
        "requirements-dev-lock-3.11.txt",
        "requirements-dev-lock-3.x.txt",
    }
)
# Records of work already done. No test reads one, and the lints hold their
# links and references.
RECORD_PREFIXES = (
    "docs/reviews/",
    "docs/archive/",
    "docs/iteration/",
    "docs/plans/",
    "docs/log.d/",
    "docs/decisions/",
    "docs/handbacks/",
    "docs/handoff-",
    "docs/log.md",
)
# State the declared lints and the commit hook's freshness steps already hold:
# the work-item rows and the generated views.
LINT_HELD_PREFIXES = (
    "docs/work/",
    "docs/status.md",
    "docs/stage",
    "docs/okf/",
    "docs/ratify/",
    "docs/open-items.html",
    "PROJECT_STATE.html",
)
NO_TEST_PREFIXES = RECORD_PREFIXES + LINT_HELD_PREFIXES
# A file name too common to search for; its directory names it instead.
GENERIC_NAMES = frozenset({"README.md", "SKILL.md", "__init__.py", "INDEX.csv"})
# A non-Python file named by more test files than this is shared furniture
# (every scaffold test writes a stack.ini): keep only the tests that read the
# repository's own copy, and past the limit again, leave it to the deeper runs.
BROAD_MENTION = 12
# The names a test spells the repository's own tree with.
LIVE_ROOT_NAMES = ("ROOT", "KIT", "SCRIPTS", "REPO")
# A module whose candidate tests hold more test functions than this is narrowed
# by what changed. Counted in functions, not files, because that is the cost.
HUB_FUNCTIONS = 150
# A test file carrying more script file names than this is an inventory (a
# scaffold file list, a ratchet table): the names it lists are not tests of
# those scripts, so only its imports and loads name a module.
INVENTORY_NAMES = 12
# Definition names every module has; mentioning one says nothing.
COMMON_SYMBOLS = frozenset({"main", "run", "ROOT", "__all__"})
# Below this many selected test functions a pool of workers costs more to
# start than it saves.
SERIAL_BELOW = 12
TESTS_PER_WORKER = 8


# --- The declarations this step reads ------------------------------------------
class Layout(NamedTuple):
    """Where the project keeps what the selection reads: the source roots
    (each ending in `/`), the tests root, the canary list, and the
    `[generated]` paths that hold no test (a `/`-terminated entry is a prefix)."""

    sources: tuple = ("src/",)
    tests: str = "tests"
    canary_list: str = CANARY_LIST_DEFAULT
    generated: tuple = ()

    @property
    def conftests(self):
        return frozenset({"conftest.py", self.tests + "/conftest.py"})


class Config(NamedTuple):
    """Everything this step reads from `docs/stack.ini`, checked: the layout;
    the canary cap; whether the stack has a change selector, and why not; the
    declared lint lines (empty: the gate harness's lints); the stack-native
    canary command; the declared test command (empty when absent) and the
    smoke tier's selector (None when absent)."""

    layout: Layout
    canary_max: int
    selectable: bool
    why_not: str
    lints: tuple
    canary_command: str
    test_command: str
    smoke: object


class ConfigError(Exception):
    """A declaration this step reads is unusable; the message names the file,
    the section, the key and the cause."""


def _where(key):
    return "{} [{}] {}".format(_kitconfig.STACK_INI, SECTION, key)


def _get(profile, section, key, default=None):
    if profile is None or not profile.has_option(section, key):
        return default
    return profile.get(section, key)


def _canary_max(profile):
    raw = _get(profile, SECTION, "canary_max")
    if raw is None or not raw.strip():
        return CANARY_MAX_DEFAULT
    try:
        cap = int(raw.strip())
    except ValueError:
        cap = 0
    if cap < 1:
        raise ConfigError(
            "{} - {!r} is not a positive whole number (the canary set's "
            "inclusive cap)".format(_where("canary_max"), raw.strip())
        )
    return cap


def _invokes_pytest(command):
    try:
        words = _kitconfig.split_cmd(command)
    except ValueError:
        return False
    return any(Path(w).stem == "pytest" or w == "pytest" for w in words)


def _selectable(profile, test_command):
    """`(selectable, why not)` from `[iterate] selector`."""
    raw = (_get(profile, SECTION, "selector", "auto") or "auto").strip() or "auto"
    if raw not in SELECTORS:
        raise ConfigError(
            "{} - {!r} is not one of {}".format(
                _where("selector"), raw, ", ".join(SELECTORS)
            )
        )
    if raw == "none":
        return False, "{} = none".format(_where("selector"))
    pytest = _invokes_pytest(test_command)
    if raw == "python-pytest":
        if not pytest:
            raise ConfigError(
                "{} - python-pytest, but {} [product] test does not run pytest".format(
                    _where("selector"), _kitconfig.STACK_INI
                )
            )
        return True, ""
    if (_get(profile, "arch-map", "mode", "") or "").strip() == "files":
        return False, "the architecture map is in files mode"
    if not pytest:
        return False, "[product] test does not run pytest"
    return True, ""


def _generated(profile):
    if profile is None or not profile.has_section("generated"):
        return ()
    return tuple(key for key in profile.options("generated") if not key.endswith(".py"))


def _lines(value):
    return tuple(line.strip() for line in (value or "").splitlines() if line.strip())


def read_config(root):
    """The checked `Config` for the project at `root`, or `ConfigError`.

    Absent declarations read the defaults: sources `[paths] src` (default
    `src`) plus `[iterate] extra_src`, tests `[paths] tests` (default
    `tests`), the list `tests/canary.txt`, the cap 20, selector `auto`, and the
    test command `{py} -m pytest -q`.

    Implements: SR-252, LLR-612, LLR-613
    """
    root = Path(root)
    try:
        profile = _kitconfig.read_stack_ini(
            root / _kitconfig.STACK_INI, fold_keys=False
        )
    except _kitconfig.StackIniError as exc:
        raise ConfigError(
            "{} - the file does not parse ({})".format(_kitconfig.STACK_INI, exc)
        )
    src = (_get(profile, "paths", "src", "src") or "src").strip().strip("/")
    extra = (_get(profile, SECTION, "extra_src", "") or "").split()
    sources = tuple(
        dict.fromkeys(p.strip("/") + "/" for p in [src, *extra] if p.strip("/"))
    )
    tests = (_get(profile, "paths", "tests", "tests") or "tests").strip().strip("/")
    listing = (_get(profile, SECTION, "canary_list", "") or "").strip()
    test_command = (_get(profile, "product", "test", "") or "").strip()
    selectable, why_not = _selectable(profile, test_command or DEFAULT_TEST)
    smoke = _get(profile, "tiers", "smoke")
    layout = Layout(
        sources, tests or "tests", listing or CANARY_LIST_DEFAULT, _generated(profile)
    )
    return Config(
        layout,
        _canary_max(profile),
        selectable,
        why_not,
        _lines(_get(profile, SECTION, "lints", "")),
        (_get(profile, SECTION, "canary_command", "") or "").strip(),
        test_command,
        None if smoke is None else smoke.strip(),
    )


# --- The canary list -------------------------------------------------------------
def read_canary(root, layout=Layout()):
    """The canary node ids, in file order: one per line, `#` opens a comment.
    An absent list reads as no entry."""
    listing = Path(root) / layout.canary_list
    if not listing.is_file():
        return []
    out = []
    for line in listing.read_text(encoding="utf-8").splitlines():
        node = line.split("#", 1)[0].strip()
        if node:
            out.append(node)
    return out


def _defines(text, names):
    """Whether the Python source `text` defines the test the node's `names`
    spell (`test` or `Class`, `test`), a parametrized suffix set aside."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return False
    scope = tree.body
    for name in names:
        name = name.split("[", 1)[0]
        found = next(
            (
                n
                for n in scope
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
                and n.name == name
            ),
            None,
        )
        if found is None:
            return False
        scope = getattr(found, "body", [])
    return True


def _dangling(root, node, selectable):
    """Why the canary entry `node` names no test, or None."""
    path, sep, rest = node.partition("::")
    target = Path(root) / path
    if not target.is_file():
        return "names {}, a test file that does not exist".format(node)
    if not selectable:
        return None
    if not sep or not rest:
        return "names {}, which is not a test node (<file>::<test>)".format(node)
    try:
        text = target.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return "names {}, whose file cannot be read".format(node)
    if not _defines(text, rest.split("::")):
        return "names {}, a test its file does not define".format(node)
    return None


def validate_canary(root, config):
    """The refusals of the canary list, `[]` when it is usable: one line per
    cause, each naming the list. With no selector and a declared canary
    command, the command is the canary set and the list is not read.

    Implements: SR-252, LLR-613
    """
    if not config.selectable and config.canary_command:
        return []
    layout = config.layout
    where = "the canary list {}".format(layout.canary_list)
    if not (Path(root) / layout.canary_list).is_file():
        return [
            "{} is absent: the iterate checks never run without their canary "
            "set (write one node per line, at most {})".format(where, config.canary_max)
        ]
    nodes = read_canary(root, layout)
    if not nodes:
        return ["{} holds no entry".format(where)]
    out = []
    seen = set()
    for node in nodes:
        if node in seen:
            out.append("{} lists {} twice".format(where, node))
        seen.add(node)
    if len(nodes) > config.canary_max:
        out.append(
            "{} holds {} entries, over its cap of {} ({}): a new entry past the "
            "cap replaces one".format(
                where, len(nodes), config.canary_max, _where("canary_max")
            )
        )
    cases = []
    for node in dict.fromkeys(nodes):
        why = _dangling(root, node, config.selectable)
        if why:
            out.append("{} {}".format(where, why))
        elif config.selectable and "[" in node:
            cases.append(node)
    return out + _uncollected(root, where, cases)


def _collected(root, paths):
    """The node ids pytest collects from the test files `paths`, rooted at
    `root`, or None when they cannot be collected."""
    proc = subprocess.run(
        [
            *pytest_base(),
            "-p",
            "no:xdist",
            "--collect-only",
            "--rootdir",
            str(root),
            *sorted(paths),
        ],
        cwd=root,
        env=_env(),
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode not in (0, 5):
        return None
    return {line.strip() for line in proc.stdout.splitlines() if "::" in line}


def _uncollected(root, where, cases):
    """The refusals of the parametrized entries `cases`: each must be a node
    id its test file collects, parameters included."""
    if not cases:
        return []
    found = _collected(root, {case.partition("::")[0] for case in cases})
    if found is None:
        return [
            "{} names parametrized cases ({}) whose test files do not collect".format(
                where, ", ".join(cases)
            )
        ]
    return [
        "{} names {}, a test case its file does not collect".format(where, case)
        for case in cases
        if case not in found
    ]


# --- What a change names -------------------------------------------------------
class Module(NamedTuple):
    """A changed source module: its dotted import name and its file stem."""

    dotted: str
    leaf: str


def source_module(path, layout=Layout()):
    """The `Module` a changed path is, or None when it is not a source file
    under a declared source root."""
    if not path.endswith(".py"):
        return None
    for prefix in layout.sources:
        if path.startswith(prefix):
            parts = path[len(prefix) : -len(".py")].split("/")
            if parts[-1] == "__init__":
                parts = parts[:-1]
            if not parts:
                return None
            return Module(".".join(parts), parts[-1])
    return None


class TestFile(NamedTuple):
    """What one file under the tests root names, read off its source without
    running it: the dotted names it imports, the stems it hands `load_script`,
    the `<stem>.py` literals it carries, the sibling helpers it imports, its
    text and test-function count, and whether it is an inventory of script
    names."""

    imports: frozenset
    loaded: frozenset
    files: frozenset
    helpers: frozenset
    text: str
    functions: int
    inventory: bool = False


_PY_LITERAL = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\.py\b")
_TEST_DEF = re.compile(r"^\s*(?:async\s+)?def test_", re.M)


def _load_name(node):
    """The stem a `load_script("<stem>", ...)` call hands it, or None."""
    name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
    first = node.args[0] if node.args else None
    if (
        name == "load_script"
        and isinstance(first, ast.Constant)
        and isinstance(first.value, str)
    ):
        return first.value
    return None


def _names_in(tree):
    """`(imports, loaded, files)`: the dotted names a parsed file imports, the
    stems it loads and the `<stem>.py` literals it carries."""
    imports, loaded, files = set(), set(), set()
    for node in ast.walk(tree) if tree is not None else ():
        if isinstance(node, ast.Import):
            imports.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            imports.add(node.module)
            imports.update(node.module + "." + alias.name for alias in node.names)
        elif isinstance(node, ast.Call) and _load_name(node):
            loaded.add(_load_name(node))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            files.update(_PY_LITERAL.findall(node.value))
    return imports, loaded, files


def read_test_file(text, sibling_stems=(), source_stems=()):
    """The `TestFile` for one file's source text. A file that does not parse
    names nothing: it will fail its own collection, which is a failure already."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        tree = None
    imports, loaded, files = _names_in(tree)
    helpers = {
        dotted.split(".")[0]
        for dotted in imports
        if dotted.split(".")[0] in sibling_stems and dotted.split(".")[0] != "conftest"
    }
    return TestFile(
        frozenset(imports),
        frozenset(loaded),
        frozenset(files),
        frozenset(helpers),
        text,
        len(_TEST_DEF.findall(text)),
        len(files.intersection(source_stems)) > INVENTORY_NAMES,
    )


def read_tests(root, layout=Layout()):
    """`{repo-relative path: TestFile}` for every Python file directly under
    the tests root: the test files and the helper modules they share."""
    root = Path(root)
    paths = sorted((root / layout.tests).glob("*.py"))
    stems = frozenset(p.stem for p in paths)
    sources = frozenset(
        p.stem for prefix in layout.sources for p in (root / prefix).rglob("*.py")
    )
    return {
        layout.tests + "/" + p.name: read_test_file(
            p.read_text(encoding="utf-8"), stems, sources
        )
        for p in paths
    }


def names_module(entry, module):
    """Whether a test file names `module`: imports it, loads it, or carries
    its file name (an inventory's list of file names does not count)."""
    if module.leaf in entry.loaded:
        return True
    if module.leaf in entry.files and not entry.inventory:
        return True
    return any(
        dotted == module.dotted or dotted.startswith(module.dotted + ".")
        for dotted in entry.imports
    )


def _is_test(path, tests="tests"):
    return path.startswith(tests + "/test_") and path.endswith(".py")


def tests_naming(index, module, tests="tests"):
    """The test files that name `module`, directly or through a helper module
    they import (conftest is everyone's helper, so it carries nothing)."""
    direct = {path for path, entry in index.items() if names_module(entry, module)}
    carriers = {Path(p).stem for p in direct if not _is_test(p, tests)}
    carriers.discard("conftest")
    return sorted(
        path
        for path, entry in index.items()
        if _is_test(path, tests) and (path in direct or carriers & entry.helpers)
    )


def _mention(token):
    return re.compile(r"(?<![\w.-])" + re.escape(token) + r"(?![\w-])")


def _symbol(name):
    """A definition's name as a test spells it, `module.name` included."""
    return re.compile(r"(?<!\w)" + re.escape(name) + r"(?!\w)")


def tests_mentioning(index, path, tests="tests"):
    """`(test files, note)`: the tests that name the non-Python file `path`.

    A name carried by more than BROAD_MENTION files is narrowed to the lines
    that also spell the repository's own tree; still too many, and the answer
    is no tests with a note saying why."""
    name = Path(path).name
    token = Path(path).parent.name if name in GENERIC_NAMES else name
    if not token:
        return [], None
    pattern = _mention(token)
    hits = sorted(
        p for p, e in index.items() if _is_test(p, tests) and pattern.search(e.text)
    )
    if len(hits) <= BROAD_MENTION:
        return hits, None
    live = sorted(
        p
        for p in hits
        if any(
            pattern.search(line) and any(n in line for n in LIVE_ROOT_NAMES)
            for line in index[p].text.splitlines()
        )
    )
    if live and len(live) <= BROAD_MENTION:
        return live, None
    return [], "named by {} test files: too broad to focus".format(len(hits))


# --- What a change touches inside one Python file ------------------------------
class Touched(NamedTuple):
    """The definitions a change touches in one file: their names, the
    requirement ids on their `Implements:` lines, and whether a changed line
    sits outside every definition (so the whole module is in play)."""

    symbols: frozenset
    tags: frozenset
    whole: bool


_HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", re.M)
_IMPLEMENTS = re.compile(r"Implements:\s*([^\n]+)")
_ID = re.compile(r"\b[A-Z]{2,5}-\d+\b")


def hunk_ranges(diff_text):
    """The new-side `(first, last)` line ranges a unified diff changes. A hunk
    that only removes lines touches the line it closes up on."""
    ranges = []
    for start, count in _HUNK.findall(diff_text):
        first, size = int(start), int(count) if count else 1
        ranges.append((max(first, 1), max(first, 1) + max(size, 1) - 1))
    return ranges


def _implements(node):
    doc = ast.get_docstring(node, clean=False) or ""
    return {tag for line in _IMPLEMENTS.findall(doc) for tag in _ID.findall(line)}


def _start(node):
    return min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])


def _assigned(node):
    targets = node.targets if isinstance(node, ast.Assign) else [node.target]
    return {t.id for t in targets if isinstance(t, ast.Name)}


_DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
_ASSIGNS = (ast.Assign, ast.AnnAssign, ast.AugAssign)


def _docstring_span(body):
    first = body[0] if body else None
    if isinstance(first, ast.Expr) and isinstance(
        getattr(first, "value", None), ast.Constant
    ):
        return [(first.lineno, first.end_lineno)]
    return []


def _owner(body, number):
    return next(
        (n for n in body if _start(n) <= number <= (n.end_lineno or n.lineno)),
        None,
    )


def _touch_definition(owner, number, symbols, tags):
    symbols.add(owner.name)
    tags |= _implements(owner)
    for inner in getattr(owner, "body", []):
        if isinstance(inner, _DEFS) and _start(inner) <= number <= (
            inner.end_lineno or inner.lineno
        ):
            symbols.add(inner.name)
            tags |= _implements(inner)


def _touch_line(body, quiet, line, number, found):
    """Fold the changed line `number` (its stripped text `line`) into
    `found`, the `[symbols, tags, whole]` of a change in progress."""
    if not line or line.startswith("#"):
        return
    if any(a <= number <= b for a, b in quiet):
        return
    owner = _owner(body, number)
    if isinstance(owner, (ast.Import, ast.ImportFrom)):
        return
    if isinstance(owner, _ASSIGNS):
        found[0] |= _assigned(owner)
    elif isinstance(owner, _DEFS):
        _touch_definition(owner, number, found[0], found[1])
    else:
        found[2] = True


def touched(text, ranges):
    """The `Touched` for a file's new `text` and its changed line `ranges`,
    or None when the text does not parse. Blank lines, comments, imports and
    the module docstring touch nothing: a module that stops importing fails
    its own test files, which a narrowed selection always keeps."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return None
    lines = text.splitlines()
    body = list(tree.body)
    quiet = _docstring_span(body)  # spans that touch nothing
    found = [set(), set(), False]
    for first, last in ranges:
        for number in range(first, min(last, len(lines)) + 1):
            _touch_line(body, quiet, lines[number - 1].strip(), number, found)
    return Touched(frozenset(found[0]), frozenset(found[1]), found[2])


def touched_in_worktree(root, base, path, tip=None):
    """The `Touched` for `path` between `base` and the working tree (or `tip`
    when given), or None when it cannot be told: a file new since the base,
    an unreadable diff."""
    span = [base] if tip is None else [base, tip]
    diff = _kitgit.git_out(root, ["diff", "-U0", "--no-renames", *span, "--", path])
    if diff is None:
        return None
    if tip is None:
        try:
            text = (Path(root) / path).read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            return None
    else:
        text = _kitgit.git_out(root, ["show", "{}:{}".format(tip, path)])
        if text is None:
            return None
    ranges = hunk_ranges(diff)
    return touched(text, ranges) if ranges else None


# --- The spine's links ----------------------------------------------------------
_SPINE = {}


def _spine_rows(root):
    """`(llrs, tcs)` from the repository's registries, read once per run;
    `None` when they are absent or unreadable."""
    key = str(root)
    if key not in _SPINE:
        try:
            docs = Path(root) / "docs"
            _SPINE[key] = (
                spine_carrier.load(
                    docs / "requirements" / "low-level-requirements.toml",
                    "LLR-ID",
                    keep_examples=False,
                ),
                spine_carrier.load(docs / "test" / "test-cases.toml", "TC-ID"),
            )
        except Exception:  # noqa: BLE001 - an unreadable spine selects nothing
            _SPINE[key] = None
    return _SPINE[key]


def spine_tests(root, path, tests="tests"):
    """The test files the spine links to the changed source `path`: its design
    rows' test cases' evidence, the map `trace.py --tests-for` prints. `[]`
    when the registries are absent or unreadable: the spine adds to a
    selection, it never gates one."""
    rows = _spine_rows(root)
    if rows is None:
        return []
    try:
        llrs, tcs = rows
        found = set()
        for module in kspine.resolve_modules(llrs, path):
            found.update(kspine.module_tests(llrs, tcs, module, tests))
        return sorted(
            p for p in found if _is_test(p, tests) and (Path(root) / p).is_file()
        )
    except Exception:  # noqa: BLE001
        return []


def design_tags(tags):
    """The ids to follow from a definition's `Implements:` line: its design
    rows when it names any, because a system requirement is verified by test
    cases across many definitions and would select them all."""
    design = frozenset(tag for tag in tags if tag.startswith("LLR-"))
    return design or frozenset(tags)


def tag_tests(root, tags, tests="tests"):
    """The test files in the evidence of every test case that verifies one of
    the requirement ids `tags`."""
    rows = _spine_rows(root)
    if rows is None or not tags:
        return []
    try:
        found = set()
        for case in rows[1]:
            if tags.intersection(kspine.refs(case.get("Verifies"))):
                for path, _node in kspine.evidence_items(case.get("Evidence")):
                    if _is_test(path, tests) and (Path(root) / path).is_file():
                        found.add(path)
        return sorted(found)
    except Exception:  # noqa: BLE001
        return []


class Selection(NamedTuple):
    """What a change selects: each focused test file with the reasons it is
    in; the changed paths nothing maps to; the modules it narrowed; the reason
    the run widens to the smoke tier (None when it does not); and whether the
    change can alter behaviour at all, which is what the canary set runs for."""

    files: dict
    unmapped: list
    notes: list
    widen: object
    behaviour: bool


def _own_tests(named, leaf):
    return [
        t
        for t in named
        if Path(t).stem == "test_" + leaf
        or Path(t).stem.startswith("test_" + leaf + "_")
    ]


def narrow(index, path, leaf, candidates, change, tagged):
    """`(kept, note)`: the candidates a change to a shared module keeps - its
    own test files, the tests mentioning a touched definition, and the tagged
    evidence - or `(candidates, None)` when the change cannot narrow it."""
    names = sorted(change.symbols - COMMON_SYMBOLS) if change else []
    if change is None or change.whole or not names:
        return candidates, None
    patterns = [_symbol(name) for name in names]
    kept = set(_own_tests(candidates, leaf)) | set(tagged)
    kept |= {
        t
        for t in candidates
        if t in index and any(p.search(index[t].text) for p in patterns)
    }
    note = "{}: {} test files name it; kept {} for the changed definition(s) {}".format(
        path, len(candidates), len(kept), ", ".join(names[:6])
    )
    return sorted(kept), note


def records_only(path, layout=Layout()):
    """Whether a changed `path` holds no behaviour a test could read: a
    record, lint-held state, a declared generated view, or the canary list."""
    if path == layout.canary_list or path.startswith(NO_TEST_PREFIXES):
        return True
    return any(
        path.startswith(g) if g.endswith("/") else path == g for g in layout.generated
    )


class _Picker:
    """One selection in progress: the focus files with their reasons, the
    unmapped paths, the narrowing notes and the widening reason."""

    def __init__(self, root, index, layout, spine, change_of, tagged):
        self.root, self.index, self.layout = root, index, layout
        self.spine, self.change_of, self.tagged = spine, change_of, tagged
        self.files, self.unmapped, self.notes, self.widen = {}, [], [], None

    def add(self, test, reason):
        self.files.setdefault(test, [])
        if reason not in self.files[test]:
            self.files[test].append(reason)

    def conftest(self, path, change):
        names = sorted(change.symbols) if change and not change.whole else []
        if not names or any(n.startswith("pytest_") for n in names):
            self.widen = self.widen or "{} changed outside a named helper".format(path)
            return
        patterns = [_symbol(n) for n in names]
        for test, entry in self.index.items():
            if _is_test(test, self.layout.tests) and any(
                p.search(entry.text) for p in patterns
            ):
                self.add(test, "mentions {} ({})".format(names[0], path))

    def module(self, path, module, change):
        tests = self.layout.tests
        named = tests_naming(self.index, module, tests)
        linked = self.spine(self.root, path)
        candidates = sorted(set(named) | set(linked))
        weight = sum(self.index[t].functions for t in candidates if t in self.index)
        if weight > HUB_FUNCTIONS:
            by_tag = self.tagged(self.root, design_tags(change.tags)) if change else []
            candidates, note = narrow(
                self.index, path, module.leaf, candidates, change, by_tag
            )
            if note:
                self.notes.append(note)
        for test in candidates:
            self.add(test, ("names " if test in named else "spine links ") + path)
        if not candidates:
            self.unmapped.append(path + " (no test names it)")

    def other(self, path):
        hits, note = tests_mentioning(self.index, path, self.layout.tests)
        for test in hits:
            self.add(test, "names " + path)
        if note:
            self.unmapped.append("{} ({})".format(path, note))
        elif not hits:
            self.unmapped.append(path + " (no test names it)")

    def path(self, path):
        layout = self.layout
        if path in HARNESS:
            self.widen = self.widen or "{} is shared by every test".format(path)
            return
        if _is_test(path, layout.tests):
            if (Path(self.root) / path).is_file():
                self.add(path, "changed")
            return
        change = (
            self.change_of(path) if self.change_of and path.endswith(".py") else None
        )
        if path in layout.conftests:
            self.conftest(path, change)
            return
        module = source_module(path, layout)
        if (
            module is None
            and path.startswith(layout.tests + "/")
            and path.endswith(".py")
        ):
            module = Module(Path(path).stem, Path(path).stem)  # a shared helper
        if module is not None:
            self.module(path, module, change)
        else:
            self.other(path)


def select(
    root,
    paths,
    index,
    *,
    layout=Layout(),
    spine=None,
    change_of=None,
    tagged=None,
):
    """The `Selection` for the changed `paths` (None: the comparison was
    unavailable, which widens rather than passing as an empty change).

    `change_of(path)` answers the `Touched` for a changed Python file, or None
    when it cannot; absent, nothing is narrowed. `spine(root, path)` and
    `tagged(root, tags)` default to the registries' links.

    Implements: SR-252, LLR-611
    """
    if paths is None:
        return Selection({}, [], [], "the comparison base is unavailable", True)
    tests = layout.tests
    spine = spine or (lambda r, p: spine_tests(r, p, tests))
    tagged = tagged or (lambda r, t: tag_tests(r, t, tests))
    picker = _Picker(root, index, layout, spine, change_of, tagged)
    behaviour = False
    for path in paths:
        if records_only(path, layout):
            continue
        behaviour = True
        picker.path(path)
    return Selection(
        dict(sorted(picker.files.items())),
        picker.unmapped,
        picker.notes,
        picker.widen,
        behaviour,
    )


# --- The runs -------------------------------------------------------------------
def workers_for(functions, heavy=0):
    """The xdist worker count for a run of `functions` test functions, `heavy`
    of them end-to-end canary nodes: none for a handful, then one per
    TESTS_PER_WORKER, and at least one per two heavy nodes, up to half the
    machine."""
    if functions < SERIAL_BELOW:
        return 0
    half = max(1, (os.cpu_count() or 2) // 2)
    wanted = max(-(-functions // TESTS_PER_WORKER), -(-heavy // 2))
    return max(2, min(half, wanted))


def pytest_base():
    return [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]


def _xdist():
    return importlib.util.find_spec("xdist") is not None


def _parallel(workers):
    """The worker arguments: `-n <workers>` where the parallel plugin is
    installed and the run is worth a pool, else the plugin kept out."""
    if workers and _xdist():
        return ["-n", str(workers)]
    return ["-p", "no:xdist"]


def _quote(word):
    """One word as the platform's shell reads it."""
    return subprocess.list2cmdline([word]) if os.name == "nt" else shlex.quote(word)


def pytest_command(selection, canary, index):
    """`(argv, functions)`: the one focused pytest run, or `(None, 0)` when the
    change runs no test or widens. It names the selected files and the canary
    nodes outside them."""
    if selection.widen or not selection.behaviour:
        return None, 0
    extra = [node for node in canary if node.split("::", 1)[0] not in selection.files]
    functions = sum(index[p].functions for p in selection.files if p in index)
    functions += len(extra)
    if not functions:
        return None, 0
    workers = workers_for(functions, heavy=len(extra))
    return [*pytest_base(), *_parallel(workers), *selection.files, *extra], functions


def _shell_test(config, tail):
    """`[product] test` as a shell line, its placeholders expanded, `tail`
    appended."""
    line = (
        config.test_command.replace("{py}", _quote(sys.executable))
        .replace("{src}", config.layout.sources[0].rstrip("/"))
        .replace("{tests}", config.layout.tests)
    )
    return (line + " " + tail).strip()


def wide_runs(config, canary):
    """The smoke tier then the canary set, as `[(label, command)]`: argv lists
    on a stack with a selector, shell lines on one without.

    Implements: SR-252, LLR-611, LLR-612
    """
    if config.selectable:
        smoke = _kitconfig.split_cmd(config.smoke or "")
        every = ["-n", "auto"] if _xdist() else []
        return [
            ("smoke tier", [*pytest_base(), *every, *smoke]),
            (
                "canary set",
                [
                    *pytest_base(),
                    *_parallel(workers_for(len(canary), heavy=len(canary))),
                    *canary,
                ],
            ),
        ]
    nodes = " ".join(_quote(n) for n in canary)
    return [
        ("smoke tier", _shell_test(config, config.smoke or "")),
        ("canary set", config.canary_command or _shell_test(config, nodes)),
    ]


def fallback_refusal(config):
    """Why a stack with no selector cannot run its smoke tier, or None.

    Implements: SR-252, LLR-612
    """
    if not config.test_command:
        return "{} [product] test is absent or empty".format(_kitconfig.STACK_INI)
    if config.smoke is None:
        return "{} [tiers] smoke is absent".format(_kitconfig.STACK_INI)
    return None


def declared_lints(root, config):
    """The lint steps this run carries: `[iterate] lints`, each a shell line,
    else the gate harness beside this script at the smoke tier with its test
    step left out, as one argument list.

    Implements: SR-252, LLR-611
    """
    if config.lints:
        return list(config.lints)
    check = str(SCRIPTS / "check.py")
    return [[sys.executable, check, "--jobs", "0", "--tier", "smoke", "--skip-tests"]]


def plan(root, base, config, wide=False, *, tip=None):
    """The whole plan as one JSON-ready mapping: the change since `base` (to
    `tip` when given, else to the working tree), what it selects, and the
    steps that run.

    Implements: SR-252, LLR-611, LLR-612
    """
    layout = config.layout
    paths = None if base is None else _kitgit.changed_paths(root, base, tip)
    index = read_tests(root, layout) if config.selectable else {}
    selection = select(
        root,
        paths,
        index,
        layout=layout,
        change_of=lambda p: touched_in_worktree(root, base, p, tip),
    )
    if wide:
        selection = selection._replace(widen=selection.widen or "--wide was asked for")
    canary = read_canary(root, layout)
    runs, functions, fallback = [], 0, None
    if not config.selectable:
        if selection.behaviour:
            fallback = "no change selector for this stack ({})".format(config.why_not)
            runs = wide_runs(config, canary)
            functions = None
    elif selection.widen:
        runs, functions = wide_runs(config, canary), None
    else:
        command, functions = pytest_command(selection, canary, index)
        runs = [("tests", command)] if command else []
    return {
        "base": base,
        "changed": paths,
        "focus": selection.files,
        "canary": canary if runs else [],
        "unmapped": selection.unmapped,
        "narrowed": selection.notes,
        "widen": None if fallback else selection.widen,
        "fallback": fallback,
        "test-functions": functions,
        "runs": runs,
        "lints": declared_lints(root, config),
    }


def resolve_base(root, rev):
    """The merge base of HEAD and `rev`, or None when there is none."""
    out = _kitgit.git_out(root, ["merge-base", "HEAD", rev])
    return out.strip() if out else None


def _env():
    env = dict(os.environ)
    env["PATH"] = os.path.dirname(sys.executable) + os.pathsep + env.get("PATH", "")
    return env


def _run(command, root):
    """`(exit code, seconds, combined output)` for one step: an argv list, or
    a shell line run with this interpreter's directory first on PATH."""
    start = time.perf_counter()
    proc = subprocess.run(
        command,
        cwd=root,
        shell=isinstance(command, str),
        env=_env(),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    return proc.returncode, time.perf_counter() - start, proc.stdout


def _run_in_order(steps, root):
    """Run `steps` one after another, stopping at the first failure:
    `[(label, code, seconds, output)]`."""
    out = []
    for label, command in steps:
        code, seconds, output = _run(command, root)
        out.append((label, code, seconds, output))
        if code:
            break
    return out


def describe(result, layout=Layout()):
    """The plan as the lines a person reads before the run."""
    changed = result["changed"]
    lines = [
        "iterate: {} changed path(s) against {}".format(
            "unknown" if changed is None else len(changed),
            result["base"][:10] if result["base"] else "an unavailable base",
        )
    ]
    if result["fallback"]:
        lines.append(
            "iterate: {}; running the declared smoke tier and canary set".format(
                result["fallback"]
            )
        )
    elif result["widen"]:
        lines.append("iterate: WIDE - {}".format(result["widen"]))
    elif not result["runs"]:
        lines.append("iterate: no test - the change is records or lint-held state")
    for test, reasons in result["focus"].items():
        lines.append("  focus    {}  ({})".format(test, "; ".join(reasons[:2])))
    if result["canary"]:
        lines.append(
            "  canary   {} node(s) from {}".format(
                len(result["canary"]), layout.canary_list
            )
        )
    for note in result["narrowed"]:
        lines.append("  NARROWED {}".format(note))
    for path in result["unmapped"]:
        lines.append(
            "  UNMAPPED {} - the deeper runs cover it, this one does not".format(path)
        )
    return lines


def _report(label, code, seconds, output):
    tail = output.strip().splitlines()[-1] if output.strip() else ""
    print(
        "iterate: {} {:6.1f}s  {}  | {}".format(
            "ok  " if code == 0 else "FAIL", seconds, label, tail[:160]
        ),
        flush=True,
    )
    if code:
        print(output, flush=True)


def execute(root, lints, runs):
    """Run each lint line beside the test runs (those one after another), and
    answer the first nonzero exit code, or 0."""
    worst = 0
    jobs = [
        ("lint", [(line if isinstance(line, str) else " ".join(line), line)])
        for line in lints
    ]
    if runs:
        jobs.append(("tests", runs))
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, len(jobs))) as pool:
        futures = [pool.submit(_run_in_order, steps, root) for _kind, steps in jobs]
        for future in concurrent.futures.as_completed(futures):
            for label, code, seconds, output in future.result():
                _report(label, code, seconds, output)
                worst = worst or code
    return worst


def _parse(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", default=".", help="the project root (default: .)")
    parser.add_argument(
        "--base",
        default="HEAD",
        help="the change is everything since the merge base with this revision "
        "(default: HEAD)",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        dest="show",
        help="print the plan as JSON and run nothing",
    )
    parser.add_argument(
        "--wide",
        action="store_true",
        help="run the smoke tier and the canary set whatever the change",
    )
    parser.add_argument(
        "--no-lints", action="store_true", help="skip the declared lints"
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = _parse(argv)
    _kitconfig.utf8_console()
    root = Path(args.root).resolve()
    try:
        config = read_config(root)
    except ConfigError as exc:
        print("iterate: REFUSED - {}".format(exc), file=sys.stderr)
        return 2
    problems = validate_canary(root, config)
    if problems:
        for line in problems:
            print("iterate: REFUSED - {}".format(line), file=sys.stderr)
        return 1
    base = resolve_base(root, args.base)
    if base is None:  # the plan widens, saying why
        print("iterate: no merge base with {!r}".format(args.base), file=sys.stderr)
    result = plan(root, base, config, wide=args.wide)
    if result["fallback"]:
        refusal = fallback_refusal(config)
        if refusal:
            print("iterate: REFUSED - {}".format(refusal), file=sys.stderr)
            return 2
    if args.show:
        print(json.dumps(result, indent=2))
        return 0
    print("\n".join(describe(result, config.layout)), flush=True)
    lints = [] if args.no_lints else result["lints"]
    if not lints and not result["runs"]:
        print("iterate: nothing to run")
        return 0
    start = time.perf_counter()
    worst = execute(root, lints, result["runs"])
    print(
        "iterate: {} in {:.1f}s wall. This is the change's own evidence, not a "
        "landing claim.".format(
            "passed" if worst == 0 else "FAILED", time.perf_counter() - start
        )
    )
    return worst


if __name__ == "__main__":
    sys.exit(main())
