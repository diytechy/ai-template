"""Shared fixtures/helpers for the kit's self-tests.

The kit scripts must stay stdlib-only (downstream repos run them without pip);
this suite is meta-repo dev tooling, so pytest/ruff are fair game here. The
tests exercise the scripts the way a downstream user would: bootstrap a real
scaffold in a temp dir and run the actual commands.
"""

import ast
import collections
import functools
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "project-trajectory"
SCRIPTS = KIT / "scripts"


def _put_scripts_on_path():
    """Put scripts/ first on sys.path, where a script run as a subprocess finds
    its siblings (sys.path[0]) — so the kit's `trace.py` shadows the stdlib's
    exactly as it does for the scripts that import it by that name. An entry
    further down, however spelled, would lose that race, so it is moved rather
    than kept; the list is rewritten in place because other code holds it."""
    target = os.path.normcase(os.path.abspath(SCRIPTS))
    rest = [
        p
        for p in sys.path
        if not (isinstance(p, str) and p)
        or os.path.normcase(os.path.abspath(p)) != target
    ]
    sys.path[:] = [str(SCRIPTS), *rest]


# A test module's top-level `from kitlib import ...` runs at collection, before
# any test. Were scripts/ put on the path only by the first `load_script` call,
# that import would resolve only when an earlier-collected module had loaded a
# script — so under xdist a worker handed that module alone failed to collect
# it. Conftest is imported before every test module, so doing it here makes the
# import order-independent.
_put_scripts_on_path()

# Hermeticity: a coordinator-launched session (agent-resume.* -> agent_loop.py ->
# the agent CLI running this suite as the commit checks) inherits the launcher's
# AGENT_* routing contract (AGENT_CMD, AGENT_MODEL_MAP, AGENT_TIER_MAP, ...).
# The agent_loop tests build their own scaffolds and env, but an *ambient*
# AGENT_TIER_MAP (e.g. BUILD=strong) re-routes their subprocess loops and fails
# 8 of them — so the unattended layer could never produce passing commit checks
# (WI-118, found live 2026-07-12). Scrub the whole namespace at import, before
# any test copies os.environ; tests that need these vars set them explicitly.
for _k in [k for k in os.environ if k.startswith("AGENT_")]:
    del os.environ[_k]

# The codex adapter reads a thread's rollout under the inherited CODEX_HOME, or
# under codex's default home (`~/.codex`) when none is set (WI-787), so a test
# would otherwise read the operator's real rollouts. Pin it to a home that does not
# exist; a test that needs a codex home sets its own (or unsets this one).
os.environ["CODEX_HOME"] = str(ROOT / "tests" / "_no-codex-home")


# --- WI-1113: the meta suite's tiers are the template's opt-in smoke marks -----
# A test runs in the smoke tier only when it is marked `smoke`, and an unmarked
# test runs in the full tier, as in the shipped project-trajectory/pytest.ini.
# The marking rule is stated beside the marker, in the root pytest.ini. Marks
# here are module-level (`pytestmark = pytest.mark.smoke` at the module head,
# merged into a list where the module declares one already), so a test's tier
# is its module's, and the reader below reads it from the module's source
# without collecting anything. tests/test_smoke_tier.py holds the reader to the
# marks: a smoke mark anywhere below module level, which this reading cannot
# see, is refused there.
SMOKE_MARK = "pytest.mark.smoke"


def _is_smoke_mark(node):
    """`pytest.mark.smoke`, bare or called."""
    if isinstance(node, ast.Call):
        node = node.func
    return isinstance(node, ast.Attribute) and ast.unparse(node) == SMOKE_MARK


@functools.lru_cache(maxsize=None)
def _marks_smoke_at(path, _stamp):
    """Whether the module at `path` assigns `pytestmark` at its top level to
    the smoke mark, or to a list or tuple holding it. `_stamp` keys the cache
    to the file's modification time and size, so an edited file is re-read."""
    try:
        tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeDecodeError, ValueError):
        return False
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets, value = node.targets, node.value
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets, value = [node.target], node.value
        else:
            continue
        if not any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in targets):
            continue
        marks = value.elts if isinstance(value, (ast.List, ast.Tuple)) else [value]
        if any(_is_smoke_mark(m) for m in marks):
            return True
    return False


def smoke_tier_for(module_stem, tests_dir=ROOT / "tests"):
    """The tier a test module runs in: 'smoke' when `tests_dir/<stem>.py`
    carries the module-level smoke mark, else 'full' (an unmarked module, and
    a missing or unreadable one)."""
    path = Path(tests_dir) / (module_stem + ".py")
    try:
        stat = path.stat()
    except OSError:
        return "full"
    stamp = (stat.st_mtime_ns, stat.st_size)
    return "smoke" if _marks_smoke_at(str(path), stamp) else "full"


# --- The canary set: a fixed-size answer to "is it basically alive?" ----------
# The smoke tier above is chosen by which modules the accepted Smoke cases cite,
# so it grows with them and holds none of the end-to-end runs. The canary set is
# chosen by what a test SHOWS, one happy path per capability, and it is capped
# by count, so it stays the same size while the suite grows. The iterate checks
# (project-trajectory/scripts/iterate_checks.py) run it beside the tests a
# change names, and refuse a list past its cap (docs/stack.ini [iterate]
# canary_max) or naming no test. A test is a canary only by being listed in
# tests/canary.txt; the collection hook below adds that mark and no other, so a
# canary keeps whatever tier its module's own mark gives it.
CANARY_LIST = ROOT / "tests" / "canary.txt"


def read_canary(path=CANARY_LIST):
    """The listed canary node ids, in file order (`#` opens a comment); an
    absent list is an empty set."""
    if not path.is_file():
        return ()
    lines = path.read_text(encoding="utf-8").splitlines()
    return tuple(node for node in (ln.split("#", 1)[0].strip() for ln in lines) if node)


CANARY = frozenset(read_canary())


def pytest_collection_modifyitems(config, items):
    for item in items:
        if item.nodeid in CANARY:
            item.add_marker("canary")


def load_script(name, directory=SCRIPTS):
    """Import a kit script as a module (scripts/ is intentionally not a package).
    Each call returns a fresh module instance. `directory` reaches a script
    outside the kit, such as this repository's own tooling under the root
    scripts/.

    scripts/ is put on sys.path first so a script that imports a sibling — e.g.
    gen_trajectory's sanctioned `import check_trajectory` — resolves in-process
    too. Run as a subprocess the sibling resolves via sys.path[0], but
    importlib.exec_module does not add scripts/ itself, so the next author writing
    an in-process test of a sibling-importing script would otherwise hit a bare
    ImportError (THREAD_52_REVIEW.md F5). Re-checked here because a test may
    have taken scripts/ off the path since conftest put it there."""
    _put_scripts_on_path()
    spec = importlib.util.spec_from_file_location(name, directory / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# --- WI-461/WI-465: a fixture repo must not inherit the box's core.autocrlf --
# Git for Windows writes `core.autocrlf=true` into the SYSTEM gitconfig; a
# `git init` in any tmp dir inherits it, so `git add` silently folds a
# working-tree `\r\n` to `\n` on the way into the object database. A fixture
# asserting on committed BYTES then tests LF-only content on a stock Windows
# box while passing everywhere else — `test_integrate.py::git_repo`
# hit exactly this (docs/log.md 2026-08-16a): the forged CRLF relay never
# reached the object database, so the byte-exact conviction test failed and
# its excuse-test sibling passed VACUOUSLY. POSIX boxes default autocrlf to
# false and never see it, which is exactly the shape of bug that survives
# until someone runs the suite on a stock Windows install.
#
# The kit's shipped remedy for a SCAFFOLDED repo is bootstrap's
# `.gitattributes` (`* text=auto eol=lf`, gitattributes.template) — already
# production-faithful, and why a repo built via the `scaffold` fixture (or
# any other bootstrap.py run) needs no separate pin here. But that mechanism
# is the wrong default for a BARE fixture repo: it forces every text file to
# LF, which would silently reintroduce the identical "committed bytes don't
# match what the test wrote" failure for any fixture that ever needs to
# assert a non-LF ending — just relocated from `core.autocrlf` to
# `.gitattributes`. `core.autocrlf false` avoids that: it is inert on a
# correctly configured box and, everywhere else, makes the object database
# store exactly the bytes the test wrote — platform- and git-config-
# independent, and it forecloses nothing a future test might assert.
#
# Call this once per fixture repo, right after `git init` and before the
# first `git add`.
def pin_autocrlf(root):
    """Pin `core.autocrlf` OFF, repo-local, in a freshly `git init`-ed fixture
    repo at `root`. Self-contained (resolves its own `git`) so every fixture
    builder can call it uniformly regardless of which local git-runner idiom
    (`_git`, `run_git`, a bare `subprocess.run`) it otherwise uses. See the
    module comment above for the full mechanism and why this beats writing
    `.gitattributes` into a bare test fixture."""
    git = shutil.which("git")
    subprocess.run(
        [git, "-C", str(root), "config", "core.autocrlf", "false"],
        check=True,
        capture_output=True,
    )


# --- Commit hooks on, in a fixture repo ---------------------------------------
# Every agent route refuses to start in a checkout whose commit hooks are not
# on (`kitlib.commit_hooks.hooks_refusal`), and nothing turns that check off.
# So a fixture that drives a route turns the hooks on the way a set-up
# checkout has them: `core.hooksPath` naming the repo's `.githooks`, with
# `pre-commit` and `commit-msg` there. The hooks it writes are stubs that exit
# 0, so the real floor never runs on a fixture's own commits.
STUB_HOOK = "#!/bin/sh\nexit 0\n"
STUB_HOOK_NAMES = ("pre-commit", "commit-msg")


def hooks_on(root):
    """Turn the commit hooks on in the fixture repo at `root`, leaving its
    `git status` exactly as it was.

    `core.hooksPath` is set to the ABSOLUTE `.githooks` path, so a linked
    worktree of `root` reads "on" without carrying the stubs. A stub that
    replaces a tracked hook is marked `--skip-worktree`; an untracked stub is
    listed in `.git/info/exclude`. Call it after `git init` and before the
    first commit a route makes."""
    root = Path(root)
    git = shutil.which("git")

    def run(*args):
        return subprocess.run(
            [git, "-C", str(root), *args], capture_output=True, text=True
        )

    hooks = root / ".githooks"
    hooks.mkdir(exist_ok=True)
    # A main worktree's git dir is `.git` itself, read without a spawn; a repo
    # with no index tracks nothing. Each git spawn here runs per fixture.
    git_dir = root / ".git"
    if git_dir.is_dir():
        exclude = git_dir / "info" / "exclude"
        has_index = (git_dir / "index").exists()
    else:
        exclude = Path(run("rev-parse", "--git-path", "info/exclude").stdout.strip())
        exclude = exclude if exclude.is_absolute() else root / exclude
        has_index = True
    tracked = (
        set(run("ls-files", "--", ".githooks").stdout.split()) if has_index else set()
    )
    for name in STUB_HOOK_NAMES:
        hook = hooks / name
        with hook.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(STUB_HOOK)
        hook.chmod(0o755)
        if ".githooks/" + name in tracked:
            run("update-index", "--skip-worktree", "--", ".githooks/" + name)
        else:
            exclude.parent.mkdir(parents=True, exist_ok=True)
            with exclude.open("a", encoding="utf-8", newline="\n") as fh:
                fh.write("/.githooks/{}\n".format(name))
    _set_hooks_path(git_dir, hooks, run)
    return root


def _set_hooks_path(git_dir, hooks, run):
    """Set `core.hooksPath` to `hooks`, absolute. A main worktree's config
    holding no hooks path yet gets the line appended, as a second `[core]`
    section git reads as one, with no spawn; any other runs `git config`,
    which replaces a value already set."""
    config = git_dir / "config"
    if git_dir.is_dir() and "hookspath" not in config.read_text("utf-8").lower():
        with config.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write('[core]\n\thooksPath = "{}"\n'.format(hooks.resolve().as_posix()))
        return
    proc = run("config", "core.hooksPath", str(hooks.resolve()))
    assert proc.returncode == 0, proc.stderr


# One `git init` per test process, copied into each hooked checkout: a spawn
# per fixture roughly doubled the modules that build one for every test.
_HOOKED_TEMPLATE = {}


@pytest.fixture(scope="session", autouse=True)
def _hooked_template_home(tmp_path_factory):
    """Where `hooked_checkout` builds its one template repository, under the
    session's base temp directory; nothing is built until a test asks."""
    _HOOKED_TEMPLATE["factory"] = tmp_path_factory


def _hooked_template_git_dir():
    """The `.git` of a freshly `git init`-ed repository, built once."""
    if "git_dir" not in _HOOKED_TEMPLATE:
        home = _HOOKED_TEMPLATE["factory"].mktemp("hooked-template")
        proc = subprocess.run(
            [shutil.which("git"), "init", "-q", "--template=", str(home)],
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, proc.stderr
        _HOOKED_TEMPLATE["git_dir"] = home / ".git"
    return _HOOKED_TEMPLATE["git_dir"]


def hooked_checkout(root):
    """`root` made a git repository with its commit hooks on: for a fixture
    that drives a route over a plain directory, which no route starts in.
    The repository is a copy of one `git init` made once per test process;
    a `root` that is already a repository is kept as it is."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    if not (root / ".git").exists():
        shutil.copytree(_hooked_template_git_dir(), root / ".git")
    return hooks_on(root)


# --- The interpreter-floor preflight -----------------------------------------
# The kit declares ONE Python floor (`agent_common.MIN_PYTHON`) and dev-setup
# provisions ./.venv to satisfy it. Run this suite under a BELOW-floor
# interpreter and dozens of tests fail deep inside machinery that is working
# exactly as designed (dev-setup's PATH probe finds no 3.11+ to offer, and the
# toolchain-dependent fixtures build from *this* process's base). Those
# failures read like branch defects but are purely environmental — measured
# 2026-07-25 on a CLT-Python 3.9.6 .venv: 49 failures, a byte-identical set on a
# clean tree. The guards below turn that into one loud, correct diagnosis plus
# honest skips. The floor itself is READ from the source of truth, never
# restated here, so a floor bump flows through untouched.


def declared_python_floor():
    """The kit's declared interpreter floor as a `(major, minor)` tuple, read
    from `agent_common.MIN_PYTHON` — the same constant the dispatcher preflight
    and dev-setup enforce."""
    return tuple(load_script("agent_common").MIN_PYTHON)


def floor_shortfall(exe=None):
    """A one-line "running X, floor is Y" string when `exe` (default: this
    process) is below the declared floor, else None.

    The single predicate every floor guard and the prereq test share, so they can
    never disagree about what "below floor" means. Probing is delegated to
    `agent_common.interpreter_version`, which reads `sys.version_info` for this
    process and RUNS any other path — so a stale .venv reports its own version.
    Returns None (not a shortfall) when a foreign interpreter cannot be run at
    all; that shape is the dispatcher preflight's to report, not this one's."""
    floor = declared_python_floor()
    ver = load_script("agent_common").interpreter_version(exe)
    if ver is None or ver >= floor:
        return None
    return "running Python {} but the kit's declared floor is {}+".format(
        ".".join(str(p) for p in ver), ".".join(str(p) for p in floor)
    )


def skip_below_floor(what):
    """`pytest.skip` with the shortfall and the remedy when this interpreter
    cannot satisfy the declared floor; a no-op otherwise.

    For tests whose PRECONDITION is a floor-satisfying toolchain — not tests that
    merely happen to fail without one. Skipping is the honest verdict there: the
    behaviour under test genuinely cannot be exercised, so a failure would be
    reporting the environment as a defect. `test_prereq_toolchain.py` fails hard
    in the same run, so a below-floor session can never read as a pass."""
    short = floor_shortfall()
    if short:
        pytest.skip(
            "{} — {}. Run `scripts/dev-setup --install` to provision a "
            "floor-satisfying ./.venv (see test_prereq_toolchain.py).".format(
                what, short
            )
        )


# --- WI-326: the environment gates ------------------------------------------
# Preconditions that are not the BRANCH's business but silently change what the
# suite RUNS. Measured 2026-07-26 on Windows (the account is in docs/log.md):
# the same tree, the same commit, run twice — 1540 passed / 54 skipped without
# `Git\bin` on PATH, 1587 passed / 7 skipped with it. Forty-seven tests were
# never asked, 26 of them the two hook suites guarding the commit floor, and BOTH
# printed a pass. That is SN-008's dishonest-pass shape one level up: not a
# skipped check, but a skipped check-of-the-check.
#
# Declared ONCE here because the skip guards and the gate must read the same
# fact. A gate names its probe, what its absence costs, and whether a run
# missing it may still be called a gate result. Tests skip through the helpers
# below rather than re-probing, so the number the terminal summary reports and
# the reason an individual test skipped cannot drift into two figures — which is
# exactly how 47 went uncounted: `shutil.which("sh")` was copied inline into
# four modules and no one owned the total.
#
# Deliberately NOT done, per the row: auto-prepending the directory to PATH. A
# harness that silently repairs its own environment hides the identical fact one
# layer down — the same standing rule that forbids editing a declared list (a
# coverage floor, an orphan glob, a ratchet baseline) to make a step pass instead of
# fixing what it measures.
#
# The declaration lives here rather than in docs/stack.ini (where the tier
# selectors sit) because only this suite reads it: stack.ini is what the KIT SCRIPTS
# parse, and tests/ is not shipped downstream.

EnvGate = collections.namedtuple("EnvGate", "name required probe cost remedy")

ENV_GATE_SKIP_PREFIX = "environment gate"


def unreachable_posix_shell():
    """A directory holding an `sh` that EXISTS on this machine but is not on
    PATH, or None (including whenever `sh` is already reachable).

    Git for Windows installs `sh.exe` under both `Git\\bin` and `Git\\usr\\bin`
    but puts only `Git\\cmd` on PATH, so the shell is *installed and
    unreachable* — the default Windows developer state, not an exotic one.
    Naming the directory turns an unactionable "no POSIX shell" into a one-line
    remedy the reader can paste."""
    if shutil.which("sh"):
        return None
    bases = [os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")]
    for base in [b for b in bases if b]:
        for sub in (("Git", "bin"), ("Git", "usr", "bin")):
            candidate = Path(base).joinpath(*sub)
            if (candidate / "sh.exe").is_file():
                return candidate
    return None


def _posix_shell_remedy():
    found = unreachable_posix_shell()
    if found:
        return (
            "put {} on PATH — sh.exe is already installed there; Git for "
            "Windows puts only Git\\cmd on PATH".format(found)
        )
    return "install a POSIX shell (Git for Windows ships one) and put it on PATH"


ENV_GATES = (
    EnvGate(
        name="posix-shell",
        required=True,
        probe=lambda: shutil.which("sh") is not None,
        cost=(
            "every shell-driven test SKIPS — the pre-commit (8) and pre-push (18) "
            "hook suites that guard the commit floor itself, the dev-setup "
            "install path, and the commit-msg trailer hook"
        ),
        remedy=_posix_shell_remedy,
    ),
    EnvGate(
        name="git",
        required=True,
        probe=lambda: shutil.which("git") is not None,
        cost="every test that drives a real repository SKIPS",
        remedy=lambda: "install git and put it on PATH",
    ),
)


# A test that needs to observe the SATISFIED half of this machinery cannot get
# there by running on a provisioned machine — that inherits the runner's
# environment, which is the thing under test. `KIT_ENV_GATES_SATISFIED` lets a
# child process construct that half, the same way an empty PATH constructs the
# unsatisfied one. Deliberately NOT an opt-out: it forces gates to read
# satisfied, so setting it in anger would make the suite claim MORE ran, not
# less, and `test_prereq_toolchain` still fails on the real probes.
ENV_GATES_SATISFIED_VAR = "KIT_ENV_GATES_SATISFIED"


def env_gate_shortfalls(names=None):
    """The declared gates this machine does NOT satisfy, in declaration order.

    `names` restricts the answer to the gates a caller depends on; None means
    all of them. Returns EnvGate records, so a caller can report the cost and
    the remedy without re-deriving either."""
    if os.environ.get(ENV_GATES_SATISFIED_VAR):
        return []
    return [
        g for g in ENV_GATES if (names is None or g.name in names) and not g.probe()
    ]


def env_gate_skip_reason(missing):
    """The one skip-reason string, shared by both skip forms so the terminal
    summary can count them with a single substring test."""
    remedies = list(dict.fromkeys(g.remedy() for g in missing))
    return "{} unsatisfied: {} — {}".format(
        ENV_GATE_SKIP_PREFIX, ", ".join(g.name for g in missing), "; ".join(remedies)
    )


def skip_without_env_gates(*names):
    """`pytest.skip` when any NAMED declared gate is unsatisfied; a no-op
    otherwise. The runtime form, for a guard inside a test or fixture."""
    missing = env_gate_shortfalls(names)
    if missing:
        pytest.skip(env_gate_skip_reason(missing))


def env_gate_skipif(*names):
    """The module-level `pytest.mark.skipif` form of `skip_without_env_gates`,
    carrying the identical reason string so both forms are counted alike."""
    missing = env_gate_shortfalls(names)
    return pytest.mark.skipif(
        bool(missing), reason=env_gate_skip_reason(missing) if missing else ""
    )


def env_gate_banner():
    """The stderr announcement, or None when every declared gate is satisfied.

    Predicted from the probes, so it lands BEFORE the first test rather than
    behind a scrollback of skips — the same belt-and-braces role the toolchain
    banner plays for the interpreter floor."""
    missing = env_gate_shortfalls()
    if not missing:
        return None
    lines = [
        "",
        "!! ENVIRONMENT GATE: {} of {} declared gates unsatisfied on this "
        "machine.".format(len(missing), len(ENV_GATES)),
    ]
    for gate in missing:
        lines.append(
            "     {}{}: {}".format(
                gate.name, " (REQUIRED)" if gate.required else "", gate.cost
            )
        )
        lines.append("       remedy: {}".format(gate.remedy()))
    lines.append(
        "   Those tests will SKIP, so this run is PARTIAL — a pass here is not"
    )
    lines.append(
        "   a gate result. test_prereq_toolchain.py FAILS on a required gate at"
    )
    lines.append("   slice close and in CI, where a gate result is actually claimed.")
    lines.append("")
    return "\n".join(lines)


def env_gated_skip_count(terminalreporter):
    """How many tests skipped THIS run because a declared environment gate was
    unsatisfied — the MEASURED number, as opposed to the banner's prediction.

    It reads the reason string the shared helpers emit, so a hand-rolled inline
    `shutil.which` skip elsewhere would be invisible here — which is safe only
    because `test_env_gates` bans one over the AST. The first version of that
    guard matched two literal reason strings and let a fresh probe through, so
    "invisible BY DESIGN" was, for one commit, just invisible.

    The `(path, lineno, reason)` longrepr shape is what pytest actually hands
    back for a skip, and it SURVIVES xdist: measured under `-n 2` with the gates
    closed, both skip forms round-trip the 3-tuple intact and the count read 51.
    The defensive non-tuple branch stays for plugins that wrap it, but the
    earlier claim that "xdist hands back a bare string" was wrong — it was
    reasoned about rather than measured."""
    counted = 0
    for report in terminalreporter.stats.get("skipped", []):
        longrepr = getattr(report, "longrepr", None)
        reason = (
            longrepr[2] if isinstance(longrepr, tuple) and len(longrepr) == 3 else ""
        )
        if ENV_GATE_SKIP_PREFIX in str(reason):
            counted += 1
    return counted


def pytest_sessionstart(session):
    """Announce a below-floor interpreter and any unsatisfied environment gate on
    stderr before a single test runs, on the xdist CONTROLLER only (workers set
    `workerinput`, and one banner per worker would be noise). Belt-and-braces for
    the prereq test: under `-q` a failure summary can scroll far behind ~50
    skips, and this lands first."""
    if hasattr(session.config, "workerinput"):
        return
    short = floor_shortfall()
    if short:
        print(
            "\n!! TOOLCHAIN PREREQ: {} — the toolchain-dependent tests will SKIP "
            "and test_prereq_toolchain.py will FAIL. This is the environment, "
            "not the branch. Remedy: scripts/dev-setup --install\n".format(short),
            file=sys.stderr,
        )
    banner = env_gate_banner()
    if banner:
        print(banner, file=sys.stderr)


def pytest_terminal_summary(terminalreporter):
    """Report the MEASURED environment-gated skip count once the run is over.

    The session-start banner predicts from the probes; this states what actually
    happened. It is the line whose absence let two sessions record `1579 passed,
    7 skipped` and `1540 passed, 54 skipped` as comparable passes — the count was
    always one `-rs` flag away, and nobody passes `-rs`."""
    if hasattr(terminalreporter.config, "workerinput"):
        return
    counted = env_gated_skip_count(terminalreporter)
    missing = env_gate_shortfalls()
    if not counted and not missing:
        return
    terminalreporter.write_line("")
    terminalreporter.write_line(
        "ENVIRONMENT-GATED SKIPS: {} test(s) did not RUN because {} of {} "
        "declared gates are unsatisfied ({}).".format(
            counted,
            len(missing),
            len(ENV_GATES),
            ", ".join(g.name for g in missing) or "none",
        ),
        yellow=True,
        bold=True,
    )
    for gate in missing:
        terminalreporter.write_line(
            "  remedy ({}): {}".format(gate.name, gate.remedy())
        )
    terminalreporter.write_line(
        "  A pass total measured here is NOT comparable with one measured on a "
        "fully-gated machine.",
        yellow=True,
    )


def _active_cov_datafile():
    """The measuring session's coverage datafile, or None when unmeasured.

    pytest-cov 7 removed the COV_CORE_* env contract (there is no
    COV_CORE_DATAFILE anymore), so ask the in-process coverage object pytest-cov
    drives (Coverage.current()) for its configured path. The kit pins pytest-cov
    7.x for all supported Pythons (requirements-dev.txt / WI-262), so this is the
    single measuring path — the pre-7 env-var fallback (WI-105) is gone."""
    try:
        import coverage
    except ImportError:  # plain pytest without pytest-cov: unmeasured run
        return None
    cov = coverage.Coverage.current()
    if cov is None:
        return None
    datafile = getattr(cov.config, "data_file", None)
    # Children run in temp cwds, so a rootdir-relative path must be anchored.
    return str(Path(datafile).resolve()) if datafile else None


def sub_floor_interpreter():
    """A real installed Python below the 3.11 floor, or None (most CI hosts
    have none). The older-first PATH the floor-resolution tests build is made
    of real interpreters only, never a version-spoofing fake (WI-834 round 016
    F2, WI-880)."""
    names = ["python3.8", "python3.9", "python3.10"]
    names += [r"C:\Python3{}\python.exe".format(n) for n in (8, 9, 10)]
    floor = "import sys; sys.exit(0 if sys.version_info < (3, 11) else 1)"
    for name in names:
        found = shutil.which(name) or (name if os.path.isfile(name) else None)
        if found and subprocess.run([found, "-c", floor]).returncode == 0:
            return found
    return None


_PYTHON_NAMES = ("python", "python3", "py", "python.exe", "python3.exe", "py.exe")


def older_only_path(older, *first):
    """A PATH on which `older` (a sub-floor interpreter) is the only Python:
    the `first` directories, then `older`'s own, then every directory of this
    PATH that holds no interpreter name a resolver probes (so the shell, git
    and the system tools stay reachable). What a resolver finds on it is
    either a floor-passing interpreter the test placed itself, or nothing."""
    dirs = [str(d) for d in first] + [os.path.dirname(older)]
    for entry in os.environ.get("PATH", "").split(os.pathsep):
        if entry and not any(
            os.path.exists(os.path.join(entry, n)) for n in _PYTHON_NAMES
        ):
            dirs.append(entry)
    return os.pathsep.join(dirs)


def python_stand_ins(parent):
    """A new `parent/fakebin` whose python3/python exist but exit nonzero (the
    Windows Store-alias shape the hooks' probe runs and rejects), for a PATH
    prefix on which no runnable Python is found first; sh, git and the system
    tools stay reachable behind it. Returns the directory."""
    fakebin = Path(parent) / "fakebin"
    fakebin.mkdir()
    for name in ("python3", "python"):
        cand = fakebin / name
        cand.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        cand.chmod(0o755)
    return fakebin


def augment_env(env):
    """Add subprocess-coverage wiring to `env` (a dict) when pytest-cov is
    measuring the parent (see `_active_cov_datafile`); a no-op otherwise.

    Most of the suite runs the kit scripts as subprocesses, which coverage does
    not see unless each child starts it (IMPROVEMENT_PLAN.md Thread 47 phase 6).
    Shared by run_py AND any test that builds its own subprocess env
    (test_check_privacy.lint_env, test_pre_push_hook.run_hook), so coverage is
    measured *uniformly* regardless of which helper a test uses — routing only
    run_py children left the privacy suite invisible and its module reading a
    misleadingly-low %. Points the child at `.coveragerc` +
    `tests/_cov/sitecustomize.py` (which calls `coverage.process_startup()`) and
    shares pytest-cov's datafile so the parallel data lands in one place for the
    session-end combine; `.coveragerc`'s [paths] remaps the temp-scaffold script
    copies back to the source tree. NB: `tests/_cov` is prepended to PYTHONPATH,
    so it would shadow any environment-provided `sitecustomize` during a measured
    run — harmless here (none exists; gated on an active pytest-cov)."""
    datafile = _active_cov_datafile()
    if not datafile:
        return env
    env = dict(env)
    env["COVERAGE_PROCESS_START"] = str(ROOT / ".coveragerc")
    env["COVERAGE_FILE"] = datafile
    covdir = str(ROOT / "tests" / "_cov")
    env["PYTHONPATH"] = covdir + os.pathsep + env.get("PYTHONPATH", "")
    return env


def run_py(args, cwd):
    """Run `python <args>` in cwd, capturing output.

    stdin is closed (DEVNULL) so a script that *would* prompt on a TTY (e.g.
    bootstrap's agent-selection question) runs non-interactively and takes its
    default instead of blocking — the CI-safe path the tests must exercise.
    """
    # encoding="utf-8" (not text=True): the kit scripts emit UTF-8 via
    # _utf8_console, and a bare text=True decodes captured output with the
    # console codepage on Windows, mojibaking em-dashes into the goldens (WI-192).
    return subprocess.run(
        [sys.executable] + [str(a) for a in args],
        cwd=str(cwd),
        capture_output=True,
        encoding="utf-8",
        stdin=subprocess.DEVNULL,
        env=augment_env(dict(os.environ)),
    )


def hook_check_lines(hook):
    """`(floor, by_name)`: the check.py steps a pre-commit hook runs - the
    batched floor (its one `--run-steps` line) and the steps it runs one at a
    time (`--run-step`) - read off its non-comment `"$PY" ... check.py`
    command lines (WI-921). A hook with no batched floor line, or more than
    one, is refused: the census and the hook-driven tests read exactly one."""
    floors, by_name = [], []
    for line in Path(hook).read_text(encoding="utf-8").splitlines():
        words = line.split()
        if words[:1] != ['"$PY"'] or "check.py" not in "".join(words[1:2]):
            continue
        for flag, into in (("--run-steps", floors), ("--run-step", by_name)):
            if flag in words:
                into.append(words[words.index(flag) + 1])
    assert len(floors) == 1, "expected one batched --run-steps line, read {}".format(
        floors
    )
    return floors[0].split(","), by_name


# (seed_venv — the end-to-end dispatch fixtures' floor-satisfying ./.venv
# builder — retired with the dispatcher's WI-286 harness-floor preflight at
# concurrency-restructure Phase 5; no surviving fixture drives that gate.)


# --- The agent_loop work-item registry fixture builder -----------------------
# ONE implementation for the six agent_loop suites (worker/dispatch/train/
# integrate/recovery/migration), each of which used to carry a near-verbatim
# copy of the header constant, the row maker, and the CSV writer. The three
# real variants are parameters, not copies:
#   - `sr`: each suite tags its rows with the SR it verifies (SR-060..SR-065);
#   - `columns`: the registry SHAPES the suites exercise are prefixes of one
#     canonical column list — worker's 9 (a registry predating SafetyClass) and
#     the dispatcher/integrate suites' 10. Slicing one list is what makes them
#     provably prefixes rather than hand-kept constants. (A former 11th column
#     +BlockRef retired with the blockref vocabulary at WI-553/OI-70.)
# Each suite keeps its own module-level `HEADER`/`_wi_row`/`_write_registry`
# name bound to a partial of these, so its ~250 call sites read unchanged.

WI_REGISTRY_COLUMNS = [
    "WI-ID",
    "Title",
    "Workstream",
    "SR-Refs",
    "Predecessors",
    "Status",
    "Deliverable",
    "SpecRef",
    "BuildTier",
    "SafetyClass",
]


# --- SN-028: docs/process.toml, the one policy home ---------------------------
# Every test that used to write a one-word docs/<policy> file goes through these
# two helpers, so the file's shape is stated ONCE for the whole suite. The
# writer DELEGATES to bootstrap.set_process_key rather than carrying a second
# line-rewriter: a test helper that re-implements the thing under test can only
# ever agree with itself (the F3 lesson recorded in test_spine_rules).


def process_toml(root):
    """The parsed `docs/process.toml` under `root`, or `{}` when absent."""
    path = Path(root) / "docs" / "process.toml"
    if not path.is_file():
        return {}
    return tomllib.loads(path.read_text(encoding="utf-8"))


def process_key(root, section, key):
    """One `docs/process.toml` dial's value, or None."""
    table = process_toml(root).get(section)
    return table.get(key) if isinstance(table, dict) else None


def set_process_key(root, section, key, value, *, seed=True):
    """Set one `docs/process.toml` dial under `root`, seeding the file from the
    kit template first when `seed` and it is absent (so a bare tmp repo can
    declare a policy in one call, the way the old one-word writes did). A
    freshly seeded scaffold has its blackout window DISABLED — see
    `disable_blackout` for why a test scaffold must not inherit that dial."""
    root = Path(root)
    path = root / "docs" / "process.toml"
    if seed and not path.is_file():
        path.parent.mkdir(parents=True, exist_ok=True)
        text = (KIT / "process.toml.template").read_text(encoding="utf-8")
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        disable_blackout(root)
    # `add_if_missing`: a fixture that declared its trunk first holds the
    # minimal file `declare_trunk` writes, which carries no other dial.
    return load_script("bootstrap").set_process_key(
        root, section, key, value, add_if_missing=True
    )


def declare_trunk(root, branch="main"):
    """Declare `branch` as the fixture repository's trunk (`[policies] trunk`),
    the one line every trunk reader needs (WI-925). A repository with no
    `docs/process.toml` gets the minimal file holding that line alone, so a
    fixture gains no other dial; an existing file has the line set in place
    through bootstrap's own writer. The caller commits the file with its seed."""
    path = Path(root) / "docs" / "process.toml"
    if not path.is_file():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write('[policies]\ntrunk = "{}"\n'.format(branch))
        return "set"
    return load_script("bootstrap").set_process_key(
        root, "policies", "trunk", branch, add_if_missing=True
    )


def trunk_repo(root, branch="main"):
    """Make `root` a git repository on `branch` whose one commit declares
    `branch` as its trunk (`declare_trunk`), for a test whose subject reads
    the trunk's name but builds no history of its own. Returns `root`."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)

    def git(*args):
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)

    git("init", "-q")
    git("symbolic-ref", "HEAD", "refs/heads/" + branch)
    declare_trunk(root, branch)
    git("add", "docs/process.toml")
    git(
        "-c",
        "user.email=t@example.com",
        "-c",
        "user.name=T",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-q",
        "--no-verify",
        "-m",
        "declare the trunk",
    )
    return root


def lane_checkout(repo, branch, trunk="main"):
    """`branch` checked out in a linked worktree of `repo`, beside it, with
    `trunk` left checked out in the primary: the topology a dispatched worker
    runs in. A primary sitting on `branch` is switched back to `trunk` first;
    an absent `branch` is made at the primary's HEAD. The primary's hooks
    path is absolute (`hooks_on`), so the lane reads "on" as it is. Returns
    the lane's path, the root a fixture hands the loop."""
    repo = Path(repo)
    lane = repo.with_name(repo.name + "-lane")

    def git(*args):
        return subprocess.run(
            [shutil.which("git"), "-C", str(repo), *args],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
        )

    if git("symbolic-ref", "-q", "--short", "HEAD").stdout.strip() == branch:
        proc = git("checkout", "-q", trunk)
        assert proc.returncode == 0, proc.stderr
    exists = git("rev-parse", "-q", "--verify", "refs/heads/" + branch).returncode == 0
    add = [str(lane), branch] if exists else ["-b", branch, str(lane)]
    proc = git("worktree", "add", "-q", *add)
    assert proc.returncode == 0, proc.stderr
    return lane


def fixture_git(where, *args):
    """Run git in `where` for a fixture, asserting it succeeds; its stdout,
    stripped."""
    proc = subprocess.run(
        [shutil.which("git"), "-C", str(where), *args],
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
    )
    assert proc.returncode == 0, (args, proc.stderr)
    return proc.stdout.strip()


def fixture_commit(where, message, *paths):
    """Stage `paths` (everything when none) in `where` and commit them, the
    fixture's own commit, past the stub hooks."""
    fixture_git(where, "add", "-A", "--", *(paths or (".",)))
    fixture_git(
        where,
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.com",
        "commit",
        "-q",
        "--no-verify",
        "-m",
        message,
    )


ID_CARRIER_REF = "refs/heads/id-carrier"


_RESERVATION_RECORD = re.compile(
    r"^# reservation: ([A-Z]+) (\d+)-(\d+) \((WI-\d+)\)$", re.MULTILINE
)


def reserved_watermark(marks, reservations=(), corrections=None, basis=""):
    """An id-watermark text: every space marked (`marks` over zeros), the
    `corrections` (`{space: [(old, new, ruling)]}`) as the writer renders them,
    and one canonical `# reservation: <SPACE> <low>-<high> (<WI>)` line per
    `(space, low, high, wi)` of `reservations`, in the order given, ahead of
    the marks. Written here, not by the code under test, so a fixture's file
    does not depend on the writer it is judging."""
    trace = load_script("trace")
    full = {s: 0 for s in trace.WATERMARK_SPACES}
    full.update(marks)
    lines = trace.render_watermark(full, basis, corrections).splitlines()
    first = next(i for i, ln in enumerate(lines) if re.match(r"^[A-Z]+ = \d+$", ln))
    records = ["# reservation: {} {}-{} ({})".format(*r) for r in reservations]
    return "\n".join(lines[:first] + records + lines[first:]) + "\n"


def reservation_records(text):
    """`[(space, low, high, wi), ...]`, in file order, of the canonical
    reservation lines in a watermark text: the test's own reader, independent
    of the grammar under test."""
    return [
        (m.group(1), int(m.group(2)), int(m.group(3)), m.group(4))
        for m in _RESERVATION_RECORD.finditer(text.replace("\r\n", "\n"))
    ]


def watermark_marks(text):
    """`{space: int}` of the `<SPACE> = <int>` lines of a watermark text."""
    return {
        m.group(1): int(m.group(2))
        for m in re.finditer(r"^([A-Z]+) = (\d+)\s*$", text, re.MULTILINE)
    }


def plant_id_carrier(root, text):
    """Move the id carrier ref of the repository at `root` to a new commit
    whose tree is the one file `docs/id-watermark` holding `text`, parented on
    the carrier's current tip when one exists, built by git plumbing alone (no
    worktree, no checkout): a fixture's stand-in for reservations it does not
    drive through the reserve verb. Returns the new tip."""
    root = Path(root)

    def plumb(args, stdin):
        proc = subprocess.run(
            [shutil.which("git"), "-C", str(root), *args],
            input=stdin.encode("utf-8"),
            capture_output=True,
        )
        assert proc.returncode == 0, (args, proc.stderr)
        return proc.stdout.decode("ascii").strip()

    blob = plumb(["hash-object", "-w", "--stdin"], text)
    docs = plumb(["mktree"], "100644 blob {}\tid-watermark\n".format(blob))
    tree = plumb(["mktree"], "040000 tree {}\tdocs\n".format(docs))
    parent = subprocess.run(
        [shutil.which("git"), "-C", str(root), "rev-parse", "-q", "--verify"]
        + [ID_CARRIER_REF],
        capture_output=True,
        text=True,
    ).stdout.strip()
    tip = fixture_git(
        root,
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.com",
        "commit-tree",
        tree,
        *(["-p", parent] if parent else []),
        "-m",
        "fixture: plant the id carrier",
    )
    fixture_git(root, "update-ref", ID_CARRIER_REF, tip)
    return tip


def write_lf(root, rel, text):
    """Write `text` to `root/rel` as UTF-8 with LF line ends, creating its
    parent directories: a fixture file whose bytes do not depend on the host's
    newline convention."""
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def claimed_lane(tmp, *, files=None, trunk=True, branch="wi-1", wi="WI-1"):
    """A claimed lane: a primary checkout at `tmp/primary` with its commit
    hooks on (`hooked_checkout`) and, when `trunk`, `[policies] trunk =
    "main"` declared; one commit on `main` holding the claim
    `docs/work/active/<branch>/<wi>-x.md` and any further `files`
    (`{relative path: text}`); `branch` cut there and checked out in a
    LINKED worktree beside the primary (`lane_checkout`). Returns the linked
    worktree, the root a call recording into the lane hands the service."""
    primary = hooked_checkout(Path(tmp) / "primary")
    fixture_git(primary, "symbolic-ref", "HEAD", "refs/heads/main")
    for key, value in (
        ("user.name", "Fixture"),
        ("user.email", "fixture@example.com"),
        ("core.autocrlf", "false"),
        ("commit.gpgsign", "false"),
    ):
        fixture_git(primary, "config", key, value)
    if trunk:
        declare_trunk(primary, "main")
    seeded = {
        "docs/work/active/{}/{}-x.md".format(
            branch, wi
        ): "+++\nid = '{}'\n+++\n".format(wi)
    }
    seeded.update(files or {})
    for rel, text in seeded.items():
        path = primary / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    fixture_commit(primary, "seed the claimed lane")
    return lane_checkout(primary, branch)


def relocate_as_lane(repo, trunk="main", wi="WI-9"):
    """Make the committed fixture checkout `repo`, sitting on a branch B other
    than `trunk`, a claimed lane AT THE SAME PATH: the checkout moves to a
    primary beside it (`<repo>-primary`, switched to `trunk`, hooks re-pointed
    there), trunk gains the claim `claim_on_trunk` commits (B's own tree is
    left exactly as it was), and `repo` is re-made as a linked worktree on B.
    For a fixture that drives a route recording from a lane, whose session
    log is committed only from a claimed linked worktree (WI-960). Returns
    `repo`."""
    repo = Path(repo)
    branch = fixture_git(repo, "symbolic-ref", "-q", "--short", "HEAD")
    assert branch and branch != trunk, branch
    primary = repo.with_name(repo.name + "-primary")
    os.rename(repo, primary)
    fixture_git(primary, "checkout", "-q", trunk)
    hooks_on(primary)
    fixture_git(primary, "worktree", "add", "-q", str(repo), branch)
    return claim_on_trunk(repo, wi)


def _commit_claim(where, branch, wi):
    """Commit, in the checkout `where`, a spec claiming `wi` under
    `docs/work/active/<branch>/`, rendered by the registry's own writer."""
    wc = load_script("wi_convert")
    row = {c: "" for c in wc.COLUMNS}
    row.update({"WI-ID": wi, "Title": "the lane's own claim", "Status": "queued"})
    relpath, text = wc.render_spec(row, None)
    claim = Path(where) / "docs" / "work" / "active" / branch / Path(relpath).name
    claim.parent.mkdir(parents=True, exist_ok=True)
    with claim.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    fixture_commit(where, "claim " + branch, claim.relative_to(where).as_posix())


def claim_on_trunk(lane, wi="WI-9"):
    """Make the linked worktree `lane`, on branch B, a claimed lane: one
    commit on the trunk its primary checkout sits on claims `wi` under
    `docs/work/active/<B>/`, and B's tree is left exactly as it was, so a
    fixture's registry reads as before. The lane reading admits a claim held
    on either tree (WI-960). Returns `lane`."""
    lane = Path(lane)
    branch = fixture_git(lane, "symbolic-ref", "-q", "--short", "HEAD")
    common = fixture_git(
        lane, "rev-parse", "--path-format=absolute", "--git-common-dir"
    )
    _commit_claim(Path(common).parent, branch, wi)
    return lane


def claim_on_branch(lane, wi="WI-9"):
    """Make the linked worktree `lane`, on branch B, a claimed lane by a
    commit on B itself claiming `wi` under `docs/work/active/<B>/`: for a
    fixture that later moves trunk to the lane's tip, which would drop a
    claim held on trunk alone (WI-960). Returns `lane`."""
    lane = Path(lane)
    branch = fixture_git(lane, "symbolic-ref", "-q", "--short", "HEAD")
    _commit_claim(lane, branch, wi)
    return lane


# The expected-failure marker's reference text, built by concatenation so
# `tests/` never holds it whole: this repository's own landing tree counts 0
# (WI-996).
EXPECTED_FAILURE_MARKER = (
    "pytest.mark.xfail(strict=True, raises=(Assertion"
    + "Error, pytest.fail.Exception))"
)
# The line a `docs/stack.ini` fixture that reaches `record-checks` or the refresh
# declares, the key being required with no default. It is a `[product]` key,
# so a fixture composes it straight after its `[product]` lines, before the
# next header: `"[product]\ntest = ...\n" + MARKER_DECLARATION`. A second
# `[product]` header would be a duplicate section, which does not parse. The
# name is the reader's, `CommitCheckSettings.marker`, not the retired `[bars]` section's.
MARKER_DECLARATION = "expected_failure_marker = {}\n".format(EXPECTED_FAILURE_MARKER)
# The check suite a fixture names as the one a commit must pass: `smoke`, a
# suite the shipped stack template declares. (The shipped policy template
# names `iterate`, whose canary list a fixture does not carry.)
COMMIT_SUITE = "smoke"


def declare_stack_key(root, section, key, value):
    """Add `key = value` to `[section]` of `root`'s `docs/stack.ini`, for a
    fixture that builds its declaration in steps: under the section's header
    where the file already has one, since a second header would be a
    duplicate section, else in a new section at the end. An absent file is
    created. The caller commits it."""
    path = Path(root) / "docs" / "stack.ini"
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    header = "[{}]".format(section)
    if header not in lines:
        lines.append(header)
    lines.insert(lines.index(header) + 1, "{} = {}".format(key, value))
    write_lf(root, "docs/stack.ini", "\n".join(lines) + "\n")


def require_commit_suite(root, name=COMMIT_SUITE):
    """Name `name` as the check suite a commit must pass, `[required-checks]
    commit` in `root`'s `docs/process.toml`: the policy half of the commit
    checks' declaration, whose other half is the suite's line under
    `docs/stack.ini` `[check-suites]`. The key is set in place through
    bootstrap's own writer, so every table the fixture already wrote stays as
    it was. The file must exist: a fixture that reaches `record-checks` has declared
    its trunk (`declare_trunk`), and this helper never makes a repository
    with no policy file into one with a file that is silent on every other
    dial. The caller commits the file."""
    assert (Path(root) / "docs" / "process.toml").is_file(), (
        "no docs/process.toml under {}: declare the trunk first".format(root)
    )
    return load_script("bootstrap").set_process_key(
        root, "required-checks", "commit", name, add_if_missing=True
    )


def declare_commit_checks(repo, ctl):
    """Declare the commit checks under `repo` as a stand-in checks driven from
    the control directory `ctl`: each run appends one line to
    `ctl/check_runs.txt`, and the checks fail (exit 1, printing
    `CHECKS-FAIL-MARKER`) while `ctl/checks_fail` exists, and pass (exit 0) otherwise.
    It is declared the way a real repository declares its own: the command as
    the `COMMIT_SUITE` line of `docs/stack.ini` `[check-suites]`, and that
    suite's name in `docs/process.toml` `[required-checks] commit`
    (`require_commit_suite`). `[product] expected_failure_marker` is declared
    beside it, as a real declaration must. The caller commits both files with
    the rest of its configuration. Returns the declared command."""
    control = Path(ctl).resolve().as_posix()
    code = (
        "import pathlib,sys; c=pathlib.Path('{}'); "
        "open(c/'check_runs.txt','a').write('run\\n'); "
        "r=(c/'checks_fail').exists(); r and print('CHECKS-FAIL-MARKER'); "
        "sys.exit(1 if r else 0)"
    ).format(control)
    command = '"{}" -c "{}"'.format(Path(sys.executable).as_posix(), code)
    declare_stack_key(
        repo, "product", "expected_failure_marker", EXPECTED_FAILURE_MARKER
    )
    declare_stack_key(repo, "check-suites", COMMIT_SUITE, command)
    require_commit_suite(repo)
    return command


def _row_copy(root):
    """The one work-item copy a lane's row reads from: its claim copy, or its
    closed copy once the lane has closed it."""
    work = Path(root) / "docs" / "work"
    found = sorted(work.glob("active/**/WI-*.md")) or sorted(
        work.glob("complete/WI-*.md")
    )
    assert len(found) == 1, found
    return found[0]


def _set_row_refs(root, sr_refs):
    """Rewrite the row's `sr_refs` line as `sr_refs`, any TOML value a list or
    string writes, or drop the line for None."""
    path = _row_copy(root)
    lines = path.read_text(encoding="utf-8").split("\n")
    lines = [line for line in lines if not line.startswith("sr_refs")]
    if sr_refs is not None:
        lines.insert(1, "sr_refs = {}".format(json.dumps(sr_refs)))
    write_lf(path.parent, path.name, "\n".join(lines))


def _spine_toml(table, rows):
    """`rows` (`{id: {key: value}}`) as one registry's TOML text. A value of
    None writes no key: the carrier refuses an explicit empty cell."""
    blocks = []
    for row_id, cells in rows.items():
        lines = ["[{}.{}]".format(table, row_id)]
        for key, value in cells.items():
            if value is not None:
                lines.append("{} = {}".format(key, json.dumps(value)))
        blocks.append("\n".join(lines) + "\n")
    return "\n".join(blocks)


def seed_row(root, srs=(), llrs=None, tcs=None, tags=None, sr_refs=None):
    """Write a work item's spine into the checkout `root`: the three registries,
    the test files and the row's `sr_refs`, for a fixture that derives a review
    test set. The caller commits or stages them.

    `srs` are SR ids, `llrs` is `{LLR id: [SR id]}`, `tcs` is `{TC id: (verifies
    ids, evidence cell or None)}` and `tags` is `{test path: [TC id]}`, an empty
    list writing a file no tag reads. Every registry is written, empty when it
    has no rows, and a checkout with no `docs/stack.ini` gets one declaring the
    default roots."""
    design = {k: {"sr_refs": list(v)} for k, v in (llrs or {}).items()}
    cases = {
        k: {"verifies": list(v[0]), "evidence": v[1], "status": "Accepted"}
        for k, v in (tcs or {}).items()
    }
    for rel, table, rows in (
        (SPINE_TOML_RELS[1], "requirement", {k: {"title": k} for k in srs}),
        (SPINE_TOML_RELS[2], "design", design),
        (SPINE_TOML_RELS[3], "test", cases),
    ):
        write_lf(root, rel, _spine_toml(table, rows))
    for rel, ids in (tags or {}).items():
        doc = "Implements: " + ", ".join(ids) if ids else "A file with no tag."
        write_lf(root, rel, '"""{}"""\n\n\ndef test_it():\n    pass\n'.format(doc))
    if not (Path(root) / "docs" / "stack.ini").is_file():
        write_lf(root, "docs/stack.ini", "[paths]\nsrc = src\ntests = tests\n")
    _set_row_refs(root, sr_refs)


# --- WI-428/WI-433: a test scaffold must not inherit a LIVE policy window -----
# The kit template USED to ship WI-148's `blackout = "12:00-19:00"` — the kit
# author's real weekday operating window. A scaffold seeded from it and handed
# to a session-driving fixture gave `agent_loop` a live window, which it
# correctly honors by SLEEPING: measured 2026-08-11,
# `blackout_wake("12:00-19:00", 14:22Z) == 16650` s (4 h 37 m). The tests did
# not fail, they never ran, and the runner reported a pass on the rest — so
# "full checks passing" was a function of UTC time-of-day, and a 2026-08-10 probe
# outside the window recorded the module as "not reproduced ... flaky". It is
# not flaky; it is deterministic in the clock.
#
# WI-433 (operator ruling 2026-08-11) removed the source rather than only the
# symptom: the template now ships the dial DISABLED (`"12:00-12:00"`,
# `start == end`), keeping the window SHAPE so an adopter can still read the
# format off the line they edit. This repo's OWN dial is unchanged and still
# the operator's to set.
#
# Everything below therefore stays, as defence in depth rather than as the only
# defence. Test scaffolds still opt out explicitly through the dial's own
# documented disable form (an empty value), so a session test exercises session
# behavior rather than the wall clock, and the autouse sweep still fails on a
# live window however it arrived. tests/test_blackout_isolation.py holds both
# halves — that the shipped dial is really inert, and that a POPULATED window
# really does block, so the machinery is proven live and not merely unused.
BLACKOUT_DISABLED = ""


def disable_blackout(root):
    """Disable the blackout window in a TEST scaffold's `docs/process.toml`,
    so a session-driving fixture never hands `agent_loop` a live window to
    wait out. Uses the dial's documented disable form (an empty value), set
    through bootstrap's own writer rather than a second line-rewriter."""
    return load_script("bootstrap").set_process_key(
        Path(root), "policies", "blackout", BLACKOUT_DISABLED
    )


def blackout_is_live(value):
    """True when `value` is a blackout window that would make a coordinator
    wait. Delegates to the shipped parser + the shipped `start == end` disable
    rule rather than re-deciding either here — a guard that re-implements the
    thing it guards can only ever agree with itself."""
    win = load_script("agent_common").parse_blackout(value or "")
    return win is not None and win[0] != win[1]


def live_blackout_scaffolds(root):
    """Every `docs/process.toml` under `root` that declares a LIVE blackout
    window, as a sorted list of `(path, value)`. The invariant a session-driving
    test scaffold must satisfy is that this comes back EMPTY."""
    found = []
    for path in sorted(Path(root).rglob("process.toml")):
        if path.parent.name != "docs":
            continue
        try:
            value = tomllib.loads(path.read_text(encoding="utf-8"))
            value = (value.get("policies") or {}).get("blackout")
        except (OSError, tomllib.TOMLDecodeError):
            continue
        if blackout_is_live(value):
            found.append((path, value))
    return found


# The session-driving modules: those that launch the coordinator as a real
# subprocess, and (for the pre-emptive half of the guard) those that build their
# scaffold with bootstrap.py, which copies the template's LIVE window verbatim.
# Membership is DERIVED from each module's own source, never a hand-kept list,
# so a new session-driving module joins the guard by existing. A module that
# deliberately plants a live window (the guard's own non-vacuity proof) opts out
# with a module-level `PLANTS_LIVE_BLACKOUT = True`.
LOOP_LAUNCH_IDIOM = 'SCRIPTS / "agent_loop.py"'
BOOTSTRAP_IDIOM = 'bootstrap.py", "--dest"'


def module_launches_the_loop(module):
    """True when a test module launches `agent_loop.py` as a subprocess."""
    path = getattr(module, "__file__", None)
    if not path or getattr(module, "PLANTS_LIVE_BLACKOUT", False):
        return False
    return LOOP_LAUNCH_IDIOM in Path(path).read_text(encoding="utf-8")


@pytest.fixture(autouse=True)
def _no_live_blackout_in_session_scaffolds(request):
    """WI-428 guard. After any test in a module that LAUNCHES the coordinator,
    fail if a scaffold it built declares a live blackout window — the state in
    which the suite stops running and starts sleeping. Scoped to session-driving
    modules on purpose: a bootstrap/profile test asserting the shipped default
    is checking the right thing and must not be caught here."""
    # Resolved at SETUP: a fixture value is gone by the time teardown runs.
    watch = (
        request.getfixturevalue("tmp_path")
        if "tmp_path" in request.fixturenames
        and module_launches_the_loop(request.module)
        else None
    )
    yield
    if watch is None:
        return
    live = live_blackout_scaffolds(watch)
    assert not live, (
        "WI-428: a session-driving test scaffold inherited a LIVE blackout "
        "window — the loop under test will SLEEP rather than run, and the "
        "suite will report a pass on the tests that did run. Seed through "
        "conftest.set_process_key or call conftest.disable_blackout(root). "
        + "; ".join("{} -> {!r}".format(p, v) for p, v in live)
    )


# WI-636: the loop marker. The loop sets it in its OWN process environment
# (`kitlib.provenance.mark_loop_process`), so an in-process test of the
# dispatcher leaves it set for every later test in the same worker, and a loop
# session running this suite as its commit checks hands it to every test at once.
# Either way a person's commit would read as the loop's and every claim, merge
# and telemetry commit under test would gain a trailer nobody asked for.
LOOP_SESSION_ENV = "KIT_LOOP_SESSION"


@pytest.fixture(autouse=True)
def _no_loop_marker_leaks():
    """No test sees the loop marker unless it sets one, and none leaves one
    behind: popped before the test and again after it, whoever set it."""
    inherited = os.environ.pop(LOOP_SESSION_ENV, None)
    yield
    os.environ.pop(LOOP_SESSION_ENV, None)
    if inherited is not None:
        os.environ[LOOP_SESSION_ENV] = inherited


@pytest.fixture(autouse=True)
def _no_operator_token_file(monkeypatch):
    """WI-846: no test reads the operator's real long-lived token. The variable
    naming its file, and the variable the Claude CLI reads a token from, are
    removed from every test's environment; a test that needs a token writes a
    canary file of its own."""
    monkeypatch.delenv("AGENT_CLAUDE_TOKEN_FILE", raising=False)
    monkeypatch.delenv("CLAUDE_CODE_OAUTH_TOKEN", raising=False)


@pytest.fixture(autouse=True)
def _no_operator_account_homes(monkeypatch, tmp_path_factory, request):
    """WI-798: account homes live under the user configuration directory
    (`%APPDATA%` on Windows, `$XDG_CONFIG_HOME` on POSIX), shared by every
    repository on the box. No test reads, or creates a home in, the operator's
    real one: each test gets a temporary one of its own, named under the
    basetemp and created only if something writes there."""
    tag = hashlib.sha256(request.node.nodeid.encode("utf-8")).hexdigest()[:16]
    base = tmp_path_factory.getbasetemp() / "user-config" / tag
    monkeypatch.setenv("APPDATA" if os.name == "nt" else "XDG_CONFIG_HOME", str(base))


@pytest.fixture
def retained_runners(tmp_path_factory, monkeypatch):
    """WI-846: a retained launch is refused unless its runner resolves on the
    launch `PATH`. This puts do-nothing `claude`, `codex` and `opencode`
    runners first on the ambient `PATH`, so a test with an injected launch
    prepares without a real CLI installed (each `--version` prints nothing).
    Returns the directory."""
    directory = tmp_path_factory.mktemp("runners")
    for name in ("claude", "codex", "opencode"):
        if os.name == "nt":
            (directory / (name + ".cmd")).write_text(
                "@echo off\r\nexit /b 0\r\n", encoding="ascii"
            )
        else:
            shim = directory / name
            shim.write_text("#!/bin/sh\nexit 0\n", encoding="ascii")
            shim.chmod(0o755)
    monkeypatch.setenv("PATH", str(directory) + os.pathsep + os.environ["PATH"])
    return directory


def wi_registry_header(columns=10):
    """The first `columns` work-item registry columns, as a fresh list."""
    return list(WI_REGISTRY_COLUMNS[:columns])


def wi_row(wid, preds="", safety="ordinary", status="queued", sr="SR-061", columns=10):
    """One work-item row, `columns` wide, as a fresh mutable list (callers
    patch cells in place — e.g. integrate's `_wi_row_srrefs`)."""
    return [
        wid,
        "Work " + wid,
        "ws",
        sr,
        preds,
        status,
        "shipped" if status == "done" else "",
        "docs/specs/thing.md",
        "medium",
        safety,
        "",
    ][:columns]


def write_wi_registry(repo, rows, header=None):
    """Write the fixture WI registry in its one home, `docs/work/` spec files
    (Phase 5 — the CSV home retired). The signature is unchanged: `rows` are
    header-ordered cell lists exactly as the CSV era wrote them, mapped here
    through the format's single writer (wi_convert), so the ~250 call sites
    across the session-engine suites read as before. Re-writing an id
    replaces its spec (fixtures re-seed freely); the file for a previous
    status is removed first so status = directory stays single-homed."""
    wc = load_script("wi_convert")
    cols = wi_registry_header() if header is None else header
    work = Path(repo) / "docs" / "work"
    work.mkdir(parents=True, exist_ok=True)
    for n, cells in enumerate(rows, 1):
        row = {c: "" for c in wc.COLUMNS}
        row.update({col: (cell or "") for col, cell in zip(cols, cells)})
        row["Status"] = row.get("Status") or "queued"
        if row["Status"] == "done" and not row.get("Deliverable"):
            row["Deliverable"] = "shipped"
        wid = row["WI-ID"]
        for old in work.glob("*/{}-*.md".format(wid)):
            old.unlink()
        for old in work.glob("active/*/{}-*.md".format(wid)):
            old.unlink()
        wc.write_spec_file(work, row, order=n)


@pytest.fixture
def scaffold(tmp_path):
    """A fresh repo bootstrapped from the kit (the documented quick-start)."""
    proc = run_py([SCRIPTS / "bootstrap.py", "--dest", tmp_path], cwd=tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return tmp_path


# --- A minimal but complete downstream project -------------------------------
# One pure function, one traced SN->SR->LLR->TC chain, one marked smoke test.
# Used by the harness tests; written ruff-format-clean on purpose.

DEMO_SRC = '''"""Demo pure core for the kit self-test. Pure — no I/O."""


def add(a, b):
    """Add two numbers. Implements: SR-001, LLR-001"""
    return a + b
'''

DEMO_TEST_CONFTEST = '''"""Make src/ importable for the tests (no install step needed)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
'''

DEMO_TEST = '''"""Verifies SR-001/LLR-001 (TC-001)."""

import pytest
from demo import add


@pytest.mark.smoke
def test_add_sr001():
    """Implements: TC-001"""
    assert add(1, 2) == 3
'''

STAKEHOLDER_NEEDS = """# Stakeholder Needs (SN-###)

| SN-ID | Need (plain language) | Why it matters | Priority | Acceptance intent |
|---|---|---|---|---|
| SN-001 | Add two numbers. | Demo. | M | add(1,2) gives 3. |
"""

SRS = """SR-ID,Title,SN-Refs,Requirement,Rationale,AcceptanceCriteria,Permutations,Priority,VerificationMethod,Status
SR-001,Addition,SN-001,"The system shall add two numbers.","Realizes SN-001.","add(1,2) == 3",,M,Test,Accepted
"""

LLRS = """LLR-ID,SR-Refs,Title,Module,CodeSymbol,Detail,TestRefs,Status
LLR-001,SR-001,Pure adder,src/demo,add,"Pure function: two numbers -> sum.",(see TC),Accepted
"""

TCS = """TC-ID,Verifies,Level,Method,Tier,Parameters,Expected,Automated,Evidence,Status
TC-001,SR-001;LLR-001,Unit,call add and assert the sum,Smoke,"a=1; b=2","Satisfies SR-001 AcceptanceCriteria",Yes,tests/test_demo.py::test_add_sr001,Accepted
"""


def record_ids(root):
    """Record hand-authored ids in the id watermark — "allocate, then record".

    A fixture that writes registry rows is doing what an author does, and the
    spine and off-spine tiers have no minter, so the ids arrive by hand. The
    always-on integrity pass then reports every live id standing above the
    scaffold's all-zero marks: correct, and the documented rhythm is to record
    them (ADOPTING.md "the id watermark"). Call this after writing rows and
    before asserting on a `--strict` run, or the assertion is really testing
    whether the watermark was bumped."""
    proc = run_py(["scripts/trace.py", "--bump-ids"], cwd=root)
    assert proc.returncode == 0, proc.stdout + proc.stderr


SPINE_TOML_RELS = (
    "docs/requirements/stakeholder-needs.toml",
    "docs/requirements/system-requirements.toml",
    "docs/requirements/low-level-requirements.toml",
    "docs/test/test-cases.toml",
)


def use_legacy_spine_carrier(root):
    """Drop a scaffold's TOML spine so the fixture can write the LEGACY one.

    Since the carrier cutover `bootstrap` scaffolds the spine as
    TOML, while most fixtures here write the markdown/CSV carrier — and
    `spine_carrier.resolve` REFUSES both homes at once rather than picking by
    precedence. That refusal is the rule working, so the fixture removes the
    home it is not using instead of the code learning to tolerate two.

    Keeping these fixtures on the legacy carrier is deliberate: it is the arm
    every un-migrated adopting repo still runs, and a suite that converted
    wholesale would stop exercising it. The TOML arm is covered by this repo's
    OWN registries (the whole meta-suite reads them) and end to end by
    `test_bootstrap`'s fresh-scaffold checks."""
    for rel in SPINE_TOML_RELS:
        path = root / rel
        if path.is_file():
            path.unlink()
    # ...and the scaffolded PROSE follows the carrier, or the repo is internally
    # inconsistent: README.md and docs/status.md link the registry by name, and
    # a link to the file this function just deleted is a real broken link that
    # fails check_docs — a fixture artefact masquerading as a finding.
    for rel in ("README.md", "docs/status.md"):
        doc = root / rel
        if not doc.is_file():
            continue
        text = doc.read_text(encoding="utf-8")
        for toml_rel in SPINE_TOML_RELS:
            name = toml_rel.rsplit("/", 1)[1]
            legacy = name[: -len(".toml")] + (
                ".md" if name.startswith("stakeholder-needs") else ".csv"
            )
            text = text.replace(name, legacy)
        doc.write_text(text, encoding="utf-8")


def make_minimal_project(root):
    """Fill a scaffold with the demo project + a fully traced registry chain,
    then refresh the generated arch map so the harness starts from truth."""
    (root / "src" / "demo.py").write_text(DEMO_SRC, encoding="utf-8")
    (root / "tests" / "conftest.py").write_text(DEMO_TEST_CONFTEST, encoding="utf-8")
    (root / "tests" / "test_demo.py").write_text(DEMO_TEST, encoding="utf-8")
    use_legacy_spine_carrier(root)
    req = root / "docs" / "requirements"
    (req / "stakeholder-needs.md").write_text(STAKEHOLDER_NEEDS, encoding="utf-8")
    (req / "system-requirements.csv").write_text(SRS, encoding="utf-8")
    (req / "low-level-requirements.csv").write_text(LLRS, encoding="utf-8")
    (root / "docs" / "test" / "test-cases.csv").write_text(TCS, encoding="utf-8")
    # A DevStg-Tests-complete project replaces the template's placeholder Runtime-flows
    # citations (SR-000/LLR-000) with its real ids, so the harness's
    # check_flows --no-placeholders step is satisfied.
    flows = root / "docs" / "runtime-flows.md"
    flows.write_text(
        flows.read_text(encoding="utf-8")
        .replace("SR-000", "SR-001")
        .replace("LLR-000", "LLR-001"),
        encoding="utf-8",
    )
    # A DevStg-Reqs-complete project's README cites its real need (the opt-out
    # need-coverage gate: every Must/Should SN is cited), replacing the -000 stub.
    readme = root / "README.md"
    readme.write_text(
        readme.read_text(encoding="utf-8").replace(
            "- **_(capability)_** — _(one line: what a user can do)_ (SN-000)",
            "- **Addition** — add two numbers (SN-001)",
        ),
        encoding="utf-8",
    )
    record_ids(root)
    # (No gen_arch_map run: the scaffold ships no docs/architecture.md since
    # WI-455 — the module inventory derives live from src/ where needed.)
    # "Start from truth" for the OKF bundle: with real registry rows the
    # on-by-default export exists and is fresh (its hook/DevStg-Impl --check passes).
    proc = run_py(["scripts/gen_okf.py"], cwd=root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    # The derived STAGE: this is a full DevStg-Impl chain, so docs/stage is
    # regenerated from the artifact states — the scaffold shipped a placeholder,
    # and accepting artifacts up to a settled spine is what advances the derived
    # rung. Keeps the `derived-stage` freshness step passing.
    #
    # It ran `derive_gate.py` until WI-498 slice 5 retired `docs/gate` along with
    # that module's whole CLI (what survives is `spine_rules.py`, a pure library
    # with no `main()`). The successor is the one that still writes a file.
    proc = run_py(["scripts/derive_stage.py"], cwd=root)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return root
