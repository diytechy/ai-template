"""The coordinator context guard (WI-822) through real processes: the claim
refused on the CLI and through a wrapper, the hook CLI, the two relaunch
launchers with `claude` stubbed, and the close-out's git operations passing
while drain mode is latched. Subprocess-heavy, so in conftest SLOW_MODULES;
the in-process cases are test_coordinator_guard.py.
"""

import json
import os
import shutil
import subprocess
import sys

import pytest

from conftest import ROOT, SCRIPTS, env_gate_skipif, load_script
from test_coordinator_guard import COORD, OTHER, Transcript, make_root

guard = load_script("coordinator_guard")


def _env(**extra):
    env = dict(os.environ)
    env.pop(guard.SESSION_ENV, None)
    env.update(extra)
    return env


def _git(root, *args):
    proc = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout.strip()


@pytest.fixture
def draining(tmp_path):
    """A real git repo whose coordinator lease is held and latched."""
    root = make_root(tmp_path)
    # `make_root` made the repository, hooks on; the branch is named here.
    _git(root, "symbolic-ref", "HEAD", "refs/heads/main")
    _git(root, "config", "user.email", "t@example.com")
    _git(root, "config", "user.name", "t")
    (root / "docs" / "work").mkdir(parents=True)
    (root / "docs" / "work" / "pause").write_text("since = 'x'\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "base")
    tx = Transcript(tmp_path / "coord.jsonl")
    tx.user()
    tx.reply(700)
    assert guard.take(root, COORD, str(tx.path)) is None
    guard.claim_refusal(root, env={guard.SESSION_ENV: COORD})
    assert guard._load(guard.lease_dir(root))["draining"] is True
    return root


def test_the_cli_claim_refuses_while_draining(draining):
    """Implements: TC-317"""
    proc = subprocess.run(
        [
            sys.executable,
            str(SCRIPTS / "integrate.py"),
            "--root",
            str(draining),
            "claim",
            "--wi",
            "WI-001",
            "--branch",
            "wi-001",
        ],
        capture_output=True,
        encoding="utf-8",
        env=_env(**{guard.SESSION_ENV: COORD}),
    )
    assert proc.returncode == 1 and "drain mode is latched" in proc.stderr


def test_a_wrapper_importing_integrate_is_refused(draining, tmp_path):
    """Implements: TC-317"""
    wrapper = tmp_path / "wrapper.py"
    wrapper.write_text(
        "import sys\nsys.path.insert(0, {!r})\nimport integrate\n"
        "sys.exit(integrate.claim(__import__('pathlib').Path({!r}), 'WI-001', 'wi-001'))\n".format(
            str(SCRIPTS), str(draining)
        ),
        encoding="utf-8",
    )
    proc = subprocess.run(
        [sys.executable, str(wrapper)],
        capture_output=True,
        encoding="utf-8",
        env=_env(**{guard.SESSION_ENV: COORD}),
    )
    assert proc.returncode == 1 and "drain mode is latched" in proc.stderr


def test_a_lane_worktree_shares_the_primary_checkouts_lease(tmp_path):
    """Implements: TC-317"""
    root = make_root(tmp_path)
    # `make_root` made the repository, hooks on; the branch is named here.
    _git(root, "symbolic-ref", "HEAD", "refs/heads/main")
    _git(root, "config", "user.email", "t@example.com")
    _git(root, "config", "user.name", "t")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "base")
    lane = tmp_path / "lane"
    _git(root, "worktree", "add", "-q", "-b", "wi-001", str(lane))
    assert guard.lease_dir(lane) == guard.lease_dir(root)
    assert guard.lease_dir(root) == root.resolve() / "out" / "coordinator"
    tx = Transcript(tmp_path / "coord.jsonl")
    tx.user()
    tx.reply(100)
    assert guard.take(lane, COORD, str(tx.path)) is None  # taken from the lane
    assert guard.claim_refusal(root, env={guard.SESSION_ENV: COORD}) is None
    refusal = guard.claim_refusal(root, env={guard.SESSION_ENV: OTHER})
    assert "held by session " + COORD in refusal


def _guard_cli(root, *args, session=COORD, env=None):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "coordinator_guard.py"), "--root", str(root)]
        + list(args),
        stdin=subprocess.DEVNULL,  # the null device: nobody can be asked
        capture_output=True,
        encoding="utf-8",
        env=env or _env(**{guard.SESSION_ENV: session}),
    )


def test_the_cli_take_with_the_hooks_absent_and_no_terminal_refuses(tmp_path):
    """Without a terminal the take cannot ask: with the guard hooks absent it
    exits 1 naming dev-setup's consent step, and records and writes nothing.
    Its stdin is the null device, as an agent's shell tool gives it, and CI is
    unset, so only the terminal test can refuse the question.

    Implements: TC-345
    """
    root = make_root(tmp_path)
    example = root / ".claude" / "settings.json.example"
    example.parent.mkdir(parents=True)
    shutil.copyfile(SCRIPTS.parent / "agent-hooks" / "claude.settings.json", example)
    env = _env(**{guard.SESSION_ENV: COORD})
    env.pop("CI", None)
    taken = _guard_cli(root, "take", env=env)
    assert taken.returncode == 1, taken.stdout + taken.stderr
    assert "no terminal can consent" in taken.stderr, taken.stderr
    assert "dev-setup" in taken.stderr and "answer yes" in taken.stderr
    assert "Write the coordinator's" not in taken.stdout, taken.stdout
    assert guard._load(guard.lease_dir(root)) == {}
    assert not (root / ".claude" / "settings.local.json").exists()


def test_the_guard_cli_takes_requests_releases_and_clears(tmp_path):
    """Implements: TC-318"""
    root = make_root(tmp_path)
    directory = guard.lease_dir(root)
    tx = Transcript(tmp_path / "coord.jsonl")
    tx.user()
    tx.reply(700)
    handoff = tmp_path / "handoff.md"
    handoff.write_text(
        "# Handoff\n\n## Session prompt\n\n```text\nResume.\n```\n", encoding="utf-8"
    )
    taken = _guard_cli(root, "take", "--transcript", str(tx.path))
    assert taken.returncode == 0, taken.stderr
    assert guard._load(directory)["holder"] == COORD
    refused = _guard_cli(root, "take", session=OTHER)
    assert refused.returncode == 1
    assert refused.stderr.startswith("coordinator guard: ") and COORD in refused.stderr
    assert (
        _guard_cli(
            root, "request-relaunch", "--handoff", str(handoff), session=OTHER
        ).returncode
        == 1
    )
    requested = _guard_cli(root, "request-relaunch", "--handoff", str(handoff))
    assert requested.returncode == 0, requested.stderr
    request = json.loads((directory / "relaunch.json").read_text("utf-8"))
    assert request["session_id"] == COORD and request["handoff"] == str(
        handoff.resolve()
    )
    guard.claim_refusal(root, env={guard.SESSION_ENV: COORD})  # latches at 70%
    assert guard._load(directory)["draining"] is True
    cleared = _guard_cli(root, "clear", "--reason", "window misdeclared")
    assert cleared.returncode == 0 and guard._load(directory)["draining"] is False
    status = _guard_cli(root, "status")
    assert (
        status.returncode == 0 and json.loads(status.stdout)["lease"]["holder"] == COORD
    )
    assert _guard_cli(root, "release").returncode == 2  # usage: no --reason
    released = _guard_cli(root, "release", "--reason", "handing over by hand")
    assert released.returncode == 0 and guard._load(directory) == {}
    reasons = [
        json.loads(x).get("reason")
        for x in (directory / "events.jsonl").read_text("utf-8").splitlines()
    ]
    assert reasons[-2:] == ["window misdeclared", "handing over by hand"]
    assert _guard_cli(root, "clear", "--reason", "x").returncode == 1  # nothing held


def test_the_hook_cli_reads_stdin_and_prints_its_output(draining, tmp_path):
    """Implements: TC-317, TC-318"""
    payload = {
        "hook_event_name": "SessionStart",
        "session_id": COORD,
        "transcript_path": str(tmp_path / "coord.jsonl"),
        "source": "resume",
    }
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "coordinator_guard.py"), "hook"],
        input=json.dumps(payload),
        capture_output=True,
        encoding="utf-8",
        env=_env(CLAUDE_PROJECT_DIR=str(draining)),
    )
    assert proc.returncode == 0, proc.stderr
    assert len(proc.stdout.splitlines()) == 1, proc.stdout  # one line of JSON
    out = json.loads(proc.stdout)
    assert "drain mode is latched" in out["hookSpecificOutput"]["additionalContext"]
    broken = subprocess.run(
        [sys.executable, str(SCRIPTS / "coordinator_guard.py"), "hook"],
        input="{not json",
        capture_output=True,
        encoding="utf-8",
        env=_env(CLAUDE_PROJECT_DIR=str(draining)),
    )
    assert (
        broken.returncode == 0 and broken.stdout == "" and "hook error" in broken.stderr
    )


_IMPORT_PROBE = """
import json, sys
sys.path.insert(0, sys.argv[1])
import coordinator_guard
code = coordinator_guard.main(["--root", sys.argv[2], "hook"])
heavy = [m for m in ("agent_common", "agent_route", "argparse") if m in sys.modules]
print(json.dumps({"exit": code, "heavy": heavy}))
"""


@pytest.mark.parametrize("case", ["off", "not-holder"])
def test_the_no_op_hook_imports_no_route_or_cli_module(case, tmp_path):
    """A hook call with nothing to do (the shipped default, or a guard-on call
    from a session that does not hold the lease) loads neither the agent
    launcher's modules nor the command-line parser: the hook runs on every
    tool call, so what it imports is paid on every call.

    Implements: TC-317
    """
    root = make_root(tmp_path, pct=0 if case == "off" else 50)
    tx = Transcript(tmp_path / "coord.jsonl")
    tx.user()
    tx.reply(100)
    if case == "not-holder":
        assert guard.take(root, OTHER, str(tmp_path / "other.jsonl")) is None
    payload = {
        "hook_event_name": "PostToolUse",
        "session_id": COORD,
        "transcript_path": str(tx.path),
        "tool_name": "Read",
        "tool_input": {"file_path": "x"},
    }
    proc = subprocess.run(
        [sys.executable, "-c", _IMPORT_PROBE, str(SCRIPTS), str(root)],
        input=json.dumps(payload),
        capture_output=True,
        encoding="utf-8",
        env=_env(),
    )
    assert proc.returncode == 0 and proc.stderr == "", proc.stderr
    lines = proc.stdout.splitlines()
    assert len(lines) == 1, proc.stdout  # the hook itself printed nothing
    assert json.loads(lines[0]) == {"exit": 0, "heavy": []}


def test_close_out_git_operations_pass_while_draining(draining, tmp_path):
    """A verification worktree and its removal, a landing (squash), an
    archive ref, and the scoped-unpause restore all run while latched.

    Implements: TC-317
    """
    root = draining
    verify = tmp_path / "verify"
    _git(root, "worktree", "add", "--detach", str(verify), "HEAD")
    _git(root, "worktree", "remove", str(verify))
    _git(root, "rm", "-q", "docs/work/pause")
    _git(root, "commit", "-q", "-m", "unpause (scoped)")
    _git(root, "checkout", "-q", "-b", "wi-001")
    (root / "docs" / "x.md").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "lane work")
    _git(root, "checkout", "-q", "main")
    _git(root, "merge", "--squash", "-q", "wi-001")
    _git(root, "commit", "-q", "-m", "land wi-001")
    _git(root, "branch", "archive/lanes/wi-001", "wi-001")
    _git(root, "branch", "-D", "wi-001")
    _git(root, "checkout", "HEAD~2", "--", "docs/work/pause")
    _git(root, "commit", "-q", "-m", "restore the pause")
    assert (root / "docs" / "work" / "pause").is_file()
    assert guard._load(guard.lease_dir(root))["draining"] is True


def _launcher(tmp_path, name):
    shutil.copy(ROOT / "scripts" / name, tmp_path / name)
    return tmp_path / name


@env_gate_skipif("posix-shell")
def test_the_posix_launcher_runs_claude_in_the_root_with_the_prompt(tmp_path):
    """Implements: TC-318"""
    bindir = tmp_path / "bin"
    bindir.mkdir()
    record = tmp_path / "record.txt"
    stub = bindir / "claude"
    stub.write_text(
        '#!/bin/sh\n{{ pwd; printf "%s\\n" "$PT_COORDINATOR_TAKE"; printf "%s" "$1"; }} > "{}"\n'.format(
            record.as_posix()
        ),
        encoding="utf-8",
        newline="\n",
    )
    stub.chmod(0o755)
    work = tmp_path / "work"
    work.mkdir()
    prompt = tmp_path / "prompt.txt"
    prompt.write_text('Read docs/status.md.\nThen "go".', encoding="utf-8")
    launcher = _launcher(tmp_path, "coordinator-relaunch.sh")
    env = _env(PATH=bindir.as_posix() + os.pathsep + os.environ.get("PATH", ""))
    proc = subprocess.run(
        [
            "sh",
            launcher.as_posix(),
            "--inner",
            work.as_posix(),
            prompt.as_posix(),
            "tok123",
        ],
        capture_output=True,
        encoding="utf-8",
        env=env,
    )
    assert proc.returncode == 0, proc.stderr
    cwd, token, text = record.read_text(encoding="utf-8").split("\n", 2)
    assert cwd.rstrip("/").endswith("work") and token == "tok123"
    assert text == 'Read docs/status.md.\nThen "go".'


@pytest.mark.skipif(os.name != "nt", reason="the .cmd launcher is Windows-only")
def test_the_windows_launcher_runs_the_guards_claude_step_in_the_root(tmp_path):
    """Implements: TC-318"""
    work = tmp_path / "root with spaces"
    scripts = work / "project-trajectory" / "scripts"
    scripts.mkdir(parents=True)
    (work / "scripts").mkdir()
    shutil.copy(ROOT / "scripts" / "coordinator-relaunch.cmd", work / "scripts")
    record = tmp_path / "record.json"
    (scripts / "coordinator_guard.py").write_text(
        "import json, os, sys\njson.dump({{'cwd': os.getcwd(), 'argv': sys.argv[1:], "
        "'token': os.environ.get('PT_COORDINATOR_TAKE')}}, open({!r}, 'w'))\n".format(
            str(record)
        ),
        encoding="utf-8",
    )
    prompt = work / "out" / "prompt.txt"
    env = _env(PATH=os.path.dirname(sys.executable) + os.pathsep + os.environ["PATH"])
    # The exact command line the guard launches, from a root with spaces.
    _, line, _ = guard.launch_command(work, prompt, "tok123", "nt")
    proc = subprocess.run(
        line,
        capture_output=True,
        encoding="utf-8",
        env=env,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    seen = json.loads(record.read_text(encoding="utf-8"))
    assert os.path.samefile(seen["cwd"], work)
    assert seen["argv"] == ["exec-claude", "--prompt-file", str(prompt)]
    assert seen["token"] == "tok123"


def _sh_stub(path, body):
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8", newline="\n")
    path.chmod(0o755)


@env_gate_skipif("posix-shell")
def test_the_posix_launcher_checks_the_window_on_its_first_floor_interpreter(
    tmp_path,
):
    """The POSIX launcher runs its interpreter candidates in order and takes
    the first that reports Python 3.11 or later as its executable path (a
    candidate printing nothing reads as below the floor); it runs the guard's
    blackout window check on that interpreter, and a refusing check starts
    nothing, while a passing one opens a new terminal running the launcher's
    own inner step. With no candidate reporting, it exits nonzero naming the
    guidance and runs nothing.

    Implements: TC-318
    """
    sh = shutil.which("sh")
    work = tmp_path / "work"
    work.mkdir()
    prompt, record = tmp_path / "prompt.txt", tmp_path / "record.txt"
    launcher = _launcher(tmp_path, "coordinator-relaunch.sh")
    argv = [sh, launcher.as_posix(), work.as_posix(), prompt.as_posix(), "tok"]
    guard_args = [
        work.as_posix() + "/project-trajectory/scripts/coordinator_guard.py",
        "--root",
        work.as_posix(),
        "window-check",
    ]
    for window_code in (1, 0):
        bindir = tmp_path / "bin{}".format(window_code)
        bindir.mkdir()
        _sh_stub(bindir / "python3", "exit 0\n")  # below the floor: prints nothing
        _sh_stub(
            bindir / "python",
            'if [ "$1" = "-c" ]; then printf "%s\\n" "$0"; exit 0; fi\n'
            'printf "python %s\\n" "$*" >> "{}"\nexit {}\n'.format(
                record.as_posix(), window_code
            ),
        )
        _sh_stub(
            bindir / "x-terminal-emulator",
            'printf "terminal %s\\n" "$*" >> "{}"\n'.format(record.as_posix()),
        )
        record.write_text("", encoding="utf-8")
        proc = subprocess.run(
            argv,
            capture_output=True,
            encoding="utf-8",
            env=_env(PATH=bindir.as_posix()),
        )
        lines = record.read_text(encoding="utf-8").splitlines()
        assert lines[0].split() == ["python"] + guard_args, lines
        if window_code:  # the window check refused: no terminal, a nonzero exit
            assert proc.returncode != 0 and lines == lines[:1], proc.stderr
        else:
            assert proc.returncode == 0, proc.stderr
            (terminal,) = lines[1:]
            assert (
                terminal.startswith("terminal -e sh -c sh ") and " --inner " in terminal
            )
    none = tmp_path / "none"
    none.mkdir()
    _sh_stub(none / "python3", "exit 0\n")
    record.write_text("", encoding="utf-8")
    proc = subprocess.run(
        argv, capture_output=True, encoding="utf-8", env=_env(PATH=none.as_posix())
    )
    assert proc.returncode != 0
    assert "no Python 3.11+ interpreter found" in proc.stderr, proc.stderr
    assert record.read_text(encoding="utf-8") == ""


_RECORDING_GUARD = (
    "import json, os, sys\n"
    "with open({record!r}, 'a') as out:\n"
    "    out.write(json.dumps({{'argv': sys.argv[1:], 'exe': sys.executable,\n"
    "        'floor': sys.version_info >= (3, 11),\n"
    "        'token': os.environ.get('PT_COORDINATOR_TAKE')}}) + '\\n')\n"
    "sys.exit({code} if sys.argv[-1] == 'window-check' else 0)\n"
)


@pytest.mark.skipif(os.name != "nt", reason="the .cmd launcher is Windows-only")
def test_the_windows_launcher_checks_the_window_on_its_interpreter_before_starting(
    tmp_path,
):
    """The Windows launcher runs the guard's blackout window check on the
    interpreter it resolved, before setting the successor token; a passing
    check is followed by the guard's prompt-file step on the same interpreter
    with the token set, and a refusing one exits nonzero and starts nothing.
    With no candidate resolving, it exits nonzero naming the guidance and runs
    nothing.

    Implements: TC-318
    """
    work = tmp_path / "root"
    scripts = work / "project-trajectory" / "scripts"
    scripts.mkdir(parents=True)
    (work / "scripts").mkdir()
    shutil.copy(ROOT / "scripts" / "coordinator-relaunch.cmd", work / "scripts")
    record = tmp_path / "record.jsonl"
    prompt = work / "out" / "prompt.txt"
    env = _env(PATH=os.path.dirname(sys.executable) + os.pathsep + os.environ["PATH"])
    env.pop("PT_COORDINATOR_TAKE", None)
    _, line, _ = guard.launch_command(work, prompt, "tok9", "nt")
    for code in (0, 1):
        (scripts / "coordinator_guard.py").write_text(
            _RECORDING_GUARD.format(record=str(record), code=code), encoding="utf-8"
        )
        record.write_text("", encoding="utf-8")
        proc = subprocess.run(line, capture_output=True, encoding="utf-8", env=env)
        calls = [json.loads(x) for x in record.read_text("utf-8").splitlines()]
        assert calls[0]["argv"] == ["--root", str(work), "window-check"], calls
        assert calls[0]["floor"] and calls[0]["token"] is None
        if code:
            assert proc.returncode != 0 and len(calls) == 1, proc.stdout
        else:
            assert proc.returncode == 0, proc.stdout + proc.stderr
            assert calls[1]["argv"] == ["exec-claude", "--prompt-file", str(prompt)]
            assert calls[1]["exe"] == calls[0]["exe"] and calls[1]["token"] == "tok9"
    empty = tmp_path / "empty"
    empty.mkdir()
    record.write_text("", encoding="utf-8")
    proc = subprocess.run(
        line, capture_output=True, encoding="utf-8", env=dict(env, PATH=str(empty))
    )
    assert proc.returncode != 0
    assert "no Python 3.11+ interpreter found" in proc.stdout, proc.stdout
    assert record.read_text(encoding="utf-8") == ""
