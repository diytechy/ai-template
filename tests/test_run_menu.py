"""run_menu.py — the run capability menu the run.* launchers delegate to (WI-067).

Exercises the script the way the launchers do: a real docs/stack.ini [run]
section in a temp cwd, driven no-arg (menu), by-name (direct), and --list (agent
surface). Commands are launched through the shell (shell=True in run_menu), so
these also cover Windows/POSIX quoting.
"""

import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import types
from pathlib import Path

import pytest

from conftest import (
    SCRIPTS,
    augment_env,
    load_script,
    older_only_path,
    skip_without_env_gates,
    sub_floor_interpreter,
)

# A capability that records its argv (to prove shell tokenization + passthrough).
ECHO_ARGS = (
    "import sys, pathlib\n"
    "pathlib.Path('args.txt').write_text(chr(10).join(sys.argv[1:]), encoding='utf-8')\n"
)

PY = '"{}"'.format(sys.executable)  # quoted: the interpreter path may hold spaces


def _run(args, cwd, stdin=None, timeout=60):
    """Invoke run_menu.py in `cwd`. `stdin=None` closes stdin (DEVNULL) so a
    would-be prompt can't hang; a string feeds the interactive menu a pick."""
    kw = {"stdin": subprocess.DEVNULL} if stdin is None else {"input": stdin}
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "run_menu.py")] + args,
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",  # run_menu emits UTF-8; decode it as such, not the locale
        timeout=timeout,
        env=augment_env(dict(os.environ)),
        **kw,
    )


def _write_stack(cwd, run_body):
    """Write a docs/stack.ini carrying `run_body` under a [run] section (empty
    body = a present-but-empty section)."""
    ini = cwd / "docs" / "stack.ini"
    ini.parent.mkdir(parents=True, exist_ok=True)
    ini.write_text("[run]\n" + run_body, encoding="utf-8")


@pytest.fixture
def repo(tmp_path):
    """A cwd with the argv-recording helper; a [run] section with two
    capabilities (one with a .desc, one without)."""
    (tmp_path / "echo_args.py").write_text(ECHO_ARGS, encoding="utf-8")
    _write_stack(
        tmp_path,
        "serve = {py} echo_args.py served\n"
        "serve.desc = start the app\n"
        "build = {py} echo_args.py built\n".format(py=PY),
    )
    return tmp_path


def test_list_is_stable_name_tab_desc(repo):
    """Implements: TC-047"""
    # --list is the agent surface: one `name<TAB>desc` line per capability in
    # declaration order; a capability with no .desc renders a trailing tab.
    proc = _run(["--list"], repo)
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout == "serve\tstart the app\nbuild\t\n"


def test_direct_launch_runs_command_and_passes_args(repo):
    """Implements: TC-047"""
    # `run_menu.py <name>` runs that capability; trailing args pass through
    # (the old `exec $RUN_CMD "$@"` contract).
    proc = _run(["serve", "extra"], repo)
    assert proc.returncode == 0, proc.stderr
    args = (repo / "args.txt").read_text(encoding="utf-8").splitlines()
    assert args == ["served", "extra"]


def test_direct_launch_passes_exit_code(repo):
    """Implements: TC-047"""
    # Exit-code passthrough: a nonzero from the launched command is the script's
    # exit code.
    _write_stack(repo, 'fail = {py} -c "import sys; sys.exit(7)"\n'.format(py=PY))
    proc = _run(["fail"], repo)
    assert proc.returncode == 7


def test_unknown_name_exits_2(repo):
    """Implements: TC-047"""
    proc = _run(["nope"], repo)
    assert proc.returncode == 2
    assert "no capability named" in proc.stderr


def test_menu_launches_from_piped_stdin(repo):
    """Implements: TC-047"""
    # No args = the numbered menu; feeding "1" selects the first capability and
    # runs it non-interactively.
    proc = _run([], repo, stdin="1\n")
    assert proc.returncode == 0, proc.stderr
    assert "1) serve" in proc.stdout
    assert "start the app" in proc.stdout  # the .desc renders in the menu
    assert "2) build" in proc.stdout
    assert (repo / "args.txt").read_text(encoding="utf-8").splitlines() == ["served"]


def test_menu_does_not_hang_on_closed_stdin(repo):
    """Implements: TC-047"""
    # An unattended invocation (stdin closed) must exit, not block on the prompt.
    proc = _run([], repo)  # stdin=DEVNULL
    assert proc.returncode == 1
    assert "input closed" in proc.stderr


def test_menu_quit_is_clean(repo):
    """Implements: TC-047"""
    proc = _run([], repo, stdin="q\n")
    assert proc.returncode == 0
    assert not (repo / "args.txt").exists()  # nothing launched


def test_absent_run_section_prints_guidance_and_exits_1(tmp_path):
    """Implements: TC-047"""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "stack.ini").write_text(
        "[paths]\nsrc = src\n", encoding="utf-8"
    )
    proc = _run([], tmp_path)
    assert proc.returncode == 1
    assert "no run capabilities declared" in proc.stderr


def test_absent_stack_ini_prints_guidance_and_exits_1(tmp_path):
    """Implements: TC-047"""
    proc = _run(["serve"], tmp_path)  # no docs/stack.ini at all
    assert proc.returncode == 1
    assert "no run capabilities declared" in proc.stderr


def test_list_on_empty_run_is_empty_and_exit_0(tmp_path):
    # The agent surface degrades to zero lines (not guidance prose on stdout).
    """Implements: TC-047"""
    _write_stack(tmp_path, "")
    proc = _run(["--list"], tmp_path)
    assert proc.returncode == 0
    assert proc.stdout == ""


def test_the_run_section_reads_values_literally_and_keeps_a_names_case(tmp_path):
    """Implements: TC-047"""
    # No interpolation: a percent sign in a value is literal, even one that
    # spells an interpolation reference. A name keeps its case, and the launch
    # matches that exact spelling.
    (tmp_path / "echo_args.py").write_text(ECHO_ARGS, encoding="utf-8")
    _write_stack(
        tmp_path,
        "Serve = {py} echo_args.py served\nServe.desc = 100% of %(home)s\n".format(
            py=PY
        ),
    )
    listed = _run(["--list"], tmp_path)
    assert listed.returncode == 0, listed.stderr
    assert listed.stdout == "Serve\t100% of %(home)s\n"
    launched = _run(["Serve"], tmp_path)
    assert launched.returncode == 0, launched.stderr
    args = (tmp_path / "args.txt").read_text(encoding="utf-8").splitlines()
    assert args == ["served"]
    assert _run(["serve"], tmp_path).returncode == 2


def test_an_orphan_description_and_an_empty_command_are_dropped(tmp_path):
    """Implements: TC-047"""
    # A description row naming no command, and a command with an empty value,
    # are neither listed nor launchable.
    (tmp_path / "echo_args.py").write_text(ECHO_ARGS, encoding="utf-8")
    _write_stack(
        tmp_path,
        "serve = {py} echo_args.py served\n"
        "ghost.desc = a description with no command\n"
        "blank =\n".format(py=PY),
    )
    listed = _run(["--list"], tmp_path)
    assert listed.returncode == 0, listed.stderr
    assert listed.stdout == "serve\t\n"
    for name in ("ghost", "blank"):
        assert _run([name], tmp_path).returncode == 2, name


def test_shell_quoting_sanity(tmp_path):
    # A declared command with a quoted, space-bearing argument must reach the
    # program as one argv element on both cmd.exe and POSIX sh (shell=True).
    (tmp_path / "echo_args.py").write_text(ECHO_ARGS, encoding="utf-8")
    _write_stack(tmp_path, 'cap = {py} echo_args.py "a b" c\n'.format(py=PY))
    proc = _run(["cap"], tmp_path)
    assert proc.returncode == 0, proc.stderr
    assert (tmp_path / "args.txt").read_text(encoding="utf-8").splitlines() == [
        "a b",
        "c",
    ]


# WI-227: trailing args are DATA values, quoted per-platform so the shell
# delivers each whole (module docstring "Trailing arguments"). These run through
# the real platform shell (shell=True), so CI covers both cmd.exe and POSIX sh.
# Pre-fix (a bare `" ".join(extra)`) none of these reach the program intact — a
# space splits the value and a metacharacter executes or errors. The `"`-plus-
# separator rows are the review-18 regression: MSVCRT quoting alone left a `"` to
# end cmd.exe's quoted region early and re-expose the following `&`/`|`; the
# caret-escaping pass (_win_quote phase 2) keeps them literal on cmd.exe, and
# shlex.quote already did on POSIX.
@pytest.mark.parametrize(
    "arg",
    [
        "a b",  # a space must not split into two argv tokens
        "a&b",  # cmd.exe / sh command separator, kept literal
        "a|b",  # a pipe, kept literal
        "x && y",  # separators with surrounding spaces, one token
        'a"b',  # a literal double quote survives to the program
        'a"&b',  # a quote AND a separator together (cmd.exe quote-state gap)
        'a"|b',  # same, with a pipe
        'a"&b|c',  # a quote combined with BOTH separators in one value
        'a b"&c',  # quote+separator preceded by a space (both traps at once)
    ],
)
def test_trailing_data_arg_reaches_program_as_one_literal_token(repo, arg):
    """Implements: TC-047"""
    proc = _run(["serve", arg], repo)
    assert proc.returncode == 0, proc.stderr
    args = (repo / "args.txt").read_text(encoding="utf-8").splitlines()
    assert args == ["served", arg]


@pytest.mark.skipif(
    os.name == "nt",
    reason="POSIX shlex.quote neutralizes shell expansion totally; cmd.exe %VAR% "
    "expansion is a documented Windows-only limit (run_menu module docstring)",
)
def test_trailing_arg_shell_expansion_is_neutralized_on_posix(repo):
    # The data-vs-fragment proof: a value that looks like shell expansion is
    # passed literally, never evaluated. Pre-fix each of these would expand or
    # run a subshell instead of reaching the program.
    proc = _run(["serve", "$HOME", "`id`", "$(echo hi)"], repo)
    assert proc.returncode == 0, proc.stderr
    args = (repo / "args.txt").read_text(encoding="utf-8").splitlines()
    assert args == ["served", "$HOME", "`id`", "$(echo hi)"]


def test_a_capabilitys_python_is_the_menus_own_interpreter(tmp_path):
    """WI-880: a declared line's `python` runs on the interpreter the menu
    runs on, the one its launcher floor-resolved, not whichever is first on
    PATH. Real interpreters only: a real Python below the 3.11 floor is the
    only one on PATH, and the line still reports the menu's own.

    Implements: TC-047
    """
    older = sub_floor_interpreter()
    if older is None:
        pytest.skip("no Python below 3.11 is installed on this host")
    _write_stack(
        tmp_path,
        "who = python -c \"import sys; print('CHILD-UNDER', sys.executable)\"\n",
    )
    env = augment_env(dict(os.environ, PATH=older_only_path(older)))
    env.pop("VIRTUAL_ENV", None)
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "run_menu.py"), "who"],
        cwd=str(tmp_path),
        capture_output=True,
        text=True,
        encoding="utf-8",
        stdin=subprocess.DEVNULL,
        env=env,
        timeout=60,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    (line,) = [x for x in proc.stdout.splitlines() if x.startswith("CHILD-UNDER ")]
    ran_on = line[len("CHILD-UNDER ") :]
    assert os.path.samefile(ran_on, sys.executable), (ran_on, sys.executable)


def test_a_capabilitys_python_is_exact_where_its_directory_holds_another(tmp_path):
    """WI-880 round 2, POSIX: the menu runs on an interpreter whose own
    directory's `python` is another program (a system install's /usr/bin
    beside a different `python`), and a line's `python` is still the menu's
    own. Built here as a directory holding the menu's interpreter under
    another name next to a `python` that must never run.

    Implements: TC-047
    """
    if os.name == "nt":
        pytest.skip("POSIX: on Windows the interpreter's directory is exact")
    bindir = tmp_path / "bin"
    bindir.mkdir()
    kitpy = bindir / "kitpy"
    kitpy.symlink_to(sys.executable)
    wrong = bindir / "python"
    wrong.write_text("#!/bin/sh\necho WRONG-PYTHON\nexit 3\n", encoding="utf-8")
    wrong.chmod(0o755)
    _write_stack(
        tmp_path,
        "who = python -c \"import sys; print('CHILD-UNDER', sys.executable)\"\n",
    )
    proc = subprocess.run(
        [str(kitpy), str(SCRIPTS / "run_menu.py"), "who"],
        cwd=str(tmp_path),
        capture_output=True,
        text=True,
        encoding="utf-8",
        stdin=subprocess.DEVNULL,
        env=augment_env(dict(os.environ)),
        timeout=60,
    )
    assert "WRONG-PYTHON" not in proc.stdout, proc.stdout + proc.stderr
    assert proc.returncode == 0, proc.stdout + proc.stderr
    (line,) = [x for x in proc.stdout.splitlines() if x.startswith("CHILD-UNDER ")]
    assert line[len("CHILD-UNDER ") :] == str(kitpy), line


@pytest.mark.parametrize("name", ["python", "python3"])
def test_the_posix_shim_runs_exactly_the_interpreter_it_names(tmp_path, name):
    """WI-880 round 2, the POSIX construction's invariant, driven through sh on
    any platform: the shim the menu puts first on a line's PATH runs exactly
    the interpreter it names, by that path, so a virtual environment stays
    itself (a symlink in another directory would lose the environment's
    configuration, which is why the menu writes a shim instead).

    Implements: TC-047
    """
    skip_without_env_gates("posix-shell")
    venv = tmp_path / "venv"
    subprocess.run(
        [sys.executable, "-m", "venv", "--without-pip", str(venv)],
        check=True,
        capture_output=True,
    )
    exe = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    shims = tmp_path / "shims"
    shims.mkdir()
    run_menu = load_script("run_menu")
    run_menu.write_interpreter_shims(shims, str(exe))
    probe = "import sys; print(sys.executable); print(sys.prefix)"
    proc = subprocess.run(
        [shutil.which("sh"), str(shims / name), "-c", probe],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    executable, prefix = proc.stdout.splitlines()
    assert os.path.samefile(executable, exe), (executable, exe)
    assert os.path.samefile(prefix, venv), (prefix, venv)


# --- a launch's search path under a simulated platform (LLR-047) --------------


def _shim_seen(path, modes):
    """One file of a launch's first PATH directory, as the line would find it:
    (is a link, the mode the menu gave it, its text when it is no link)."""
    link = path.is_symlink()
    return link, modes.get(str(path), 0), None if link else path.read_text("utf-8")


def _menu_seen_as(monkeypatch, tmp_path, os_name):
    """run_menu with its platform test reading `os_name` and its shell launch
    recorded instead of run, so either platform's branch runs here without the
    other OS. Temporary directories go under `tmp_path/tmp`. Returns the module
    and the list each launch appends to: the PATH entries handed to the child
    and, read while the child would be running, the files of the first entry
    when that entry is a temporary directory (name -> `_shim_seen`)."""
    run_menu = load_script("run_menu")
    seen_os = types.SimpleNamespace(**vars(os))
    seen_os.name = os_name
    monkeypatch.setattr(run_menu, "os", seen_os)
    scratch_root = tmp_path / "tmp"
    scratch_root.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(scratch_root))
    modes = {}
    real_chmod = Path.chmod

    def chmod(path, mode, **kw):
        modes[str(path)] = mode
        return real_chmod(path, mode, **kw)

    monkeypatch.setattr(Path, "chmod", chmod)
    children = []

    def run(line, shell, env):
        path = env["PATH"].split(os.pathsep)
        first = Path(path[0])
        files = {}
        if first.parent == scratch_root:
            files = {p.name: _shim_seen(p, modes) for p in first.iterdir()}
        children.append({"line": line, "path": path, "files": files})
        return types.SimpleNamespace(returncode=0)

    monkeypatch.setattr(run_menu, "subprocess", types.SimpleNamespace(run=run))
    return run_menu, children


def test_on_windows_a_launch_puts_the_interpreters_own_directory_first(
    monkeypatch, tmp_path
):
    """Implements: TC-047"""
    # Simulated Windows: the directory first on the line's PATH is the one
    # holding the interpreter the menu runs on, ahead of the inherited PATH.
    run_menu, children = _menu_seen_as(monkeypatch, tmp_path, "nt")
    rest = str(tmp_path / "rest")
    monkeypatch.setenv("PATH", rest)
    assert run_menu.launch("python -V", []) == 0
    (child,) = children
    assert child["path"] == [os.path.dirname(sys.executable), rest], child["path"]


def test_on_posix_each_launch_puts_a_fresh_directory_of_exact_shims_first(
    monkeypatch, tmp_path
):
    """Implements: TC-047"""
    # Simulated POSIX (no shell is run): each launch puts first on its line's
    # PATH a new temporary directory, gone once the line has run, holding
    # executable `python` and `python3` files, not links, each exec'ing the
    # menu interpreter by its exact path.
    run_menu, children = _menu_seen_as(monkeypatch, tmp_path, "posix")
    rest = str(tmp_path / "rest")
    monkeypatch.setenv("PATH", rest)
    assert [run_menu.launch("python3 -V", []) for _ in range(2)] == [0, 0]
    firsts = [child["path"][0] for child in children]
    assert len(set(firsts)) == 2, firsts
    for child in children:
        first = Path(child["path"][0])
        assert child["path"][1:] == [rest], child["path"]
        assert first.parent == tmp_path / "tmp" and not first.exists(), first
        assert sorted(child["files"]) == ["python", "python3"], child["files"]
        for link, mode, text in child["files"].values():
            assert not link and mode & 0o111, (link, oct(mode))
            head, line = text.splitlines()
            assert head == "#!/bin/sh", head
            assert shlex.split(line) == ["exec", sys.executable, "$@"], line


# --- WI-1025: the run menu's bodies, moved to LLR-047 -------------------------


def test_the_menu_asks_again_after_a_pick_naming_no_capability(repo):
    """Implements: TC-047"""
    proc = _run([], repo, stdin="9\nnope\n1\n")
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.count("not a valid choice") == 2, proc.stdout
    assert (repo / "args.txt").read_text(encoding="utf-8").splitlines() == ["served"]


def test_the_menu_quits_on_quit_and_on_an_empty_pick(repo):
    """Implements: TC-047"""
    for pick in ("quit\n", "\n"):
        proc = _run([], repo, stdin=pick)
        assert proc.returncode == 0, (pick, proc.stdout + proc.stderr)
        assert not (repo / "args.txt").exists(), pick


def test_an_unknown_name_is_reported_with_the_declared_names(repo):
    """Implements: TC-047"""
    proc = _run(["nope"], repo)
    assert proc.returncode == 2
    assert "Declared: serve, build" in proc.stderr, proc.stderr
    assert proc.stdout == ""


def test_a_named_stack_profile_is_the_one_read(repo, tmp_path):
    """Implements: TC-047"""
    other = tmp_path / "other.ini"
    other.write_text(
        "[run]\nship = {py} echo_args.py shipped\n".format(py=PY), encoding="utf-8"
    )
    proc = _run(["--file", str(other), "--list"], repo)
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout == "ship\t\n", proc.stdout


def test_a_stack_profile_that_will_not_parse_exits_1(tmp_path):
    """Implements: TC-047"""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "stack.ini").write_text(
        "this is not a section header\n", encoding="utf-8"
    )
    proc = _run(["--list"], tmp_path)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "malformed" in proc.stderr


def test_an_empty_run_section_prints_guidance_for_the_menu_and_a_named_launch(tmp_path):
    """Implements: TC-047"""
    _write_stack(tmp_path, "")
    for argv in ([], ["serve"]):
        proc = _run(argv, tmp_path)
        assert proc.returncode == 1, (argv, proc.stdout + proc.stderr)
        assert "no run capabilities declared" in proc.stderr, argv
