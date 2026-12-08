"""The landing checks: the declared landing suite runs once on the staged
landing tree, a green run on a tree that did not move writes the one record
every landing route verifies through one shared reader, and a red landing test
outside the landing-time selection and the canary set is recorded as an escape
(project-trajectory/scripts/landing_checks.py, kitlib/landing.py)."""

import os
import subprocess
import sys
import time
import tomllib

import pytest
from conftest import SCRIPTS, fixture_commit, fixture_git, load_script, pin_autocrlf
from kitlib import landing as kl

pytestmark = pytest.mark.smoke

STEP = load_script("landing_checks")
INTEGRATE = load_script("integrate")

# A trunk `main` with a lane `lane` whose one change is src/a.py. The landing
# suite is a stub run by the landing step; `LANDING_MODE` picks what it does.
SUITE = """import os
import pathlib
import subprocess
import sys
import time

mode = os.environ.get("LANDING_MODE", "green")
pathlib.Path(os.environ.get("LANDING_RAN", "suite-ran")).write_text(mode)
if mode == "green":
    print("3 passed in 0.10s")
    sys.exit(0)
if mode == "skip":
    print("  SKIP  lint             ruff is not installed")
    print("RESULT: PASS")
    sys.exit(0)
if mode == "args":
    print("suite args: {}".format(sys.argv[1:]))
    sys.exit(0)
if mode == "tier":
    print("ran at tier " + sys.argv[1])
    sys.exit(0)
if mode.startswith("red:"):
    for node in mode[4:].split(","):
        print("FAILED {} - AssertionError: no".format(node))
    print("1 failed, 2 passed in 0.10s")
    sys.exit(1)
if mode == "silent-red":
    print("something broke")
    sys.exit(2)
if mode == "stage":
    pathlib.Path("notes.txt").write_text("moved\\n")
    subprocess.run(["git", "add", "notes.txt"], check=True)
    sys.exit(0)
if mode == "dirty":
    pathlib.Path("notes.txt").write_text("moved\\n")
    sys.exit(0)
if mode == "dirty-eol":
    pathlib.Path("lines.txt").write_bytes(b"a\\r\\nb\\r\\n")
    sys.exit(0)
if mode == "dirty-eol-crlf":
    pathlib.Path("script.ps1").write_bytes(b"one\\ntwo\\n")
    sys.exit(0)
if mode == "block":
    os.remove("notes.txt")
    os.mkdir("notes.txt")
    sys.exit(0)
if mode == "block-git":
    pathlib.Path("blocked").write_text("x")
    sys.exit(0)
if mode == "move-sub":
    who = ["-c", "user.name=S", "-c", "user.email=s@example.com"]
    move = ["commit", "-q", "--no-verify", "--allow-empty", "-m", "moved"]
    subprocess.run(["git", "-C", "sub", *who, *move], check=True)
    sys.exit(0)
if mode == "untracked":
    pathlib.Path("made.txt").write_bytes(b"made\\r\\nhere\\r\\n")
    print("1 passed in 0.10s")
    sys.exit(0)
if mode == "wait":
    pathlib.Path(os.environ["LANDING_STARTED"]).write_text("x")
    release = pathlib.Path(os.environ["LANDING_RELEASE"])
    for _ in range(600):
        if release.exists():
            break
        time.sleep(0.1)
    sys.exit(0)
sys.exit(9)
"""
PROFILE = """[paths]
src = src
tests = tests

[product]
test = {py} -m pytest -q

[iterate]
selector = python-pytest

[check-suites]
landing = python suite.py
"""
POLICY = """[policies]
trunk = "main"

[required-checks]
commit = "smoke"
landing = "landing"
"""
# Names src/a.py by its file name, so the selection maps it without the test
# having to import it (a collection here needs no import path).
A_TEST = 'SOURCE = "src/a.py"\n\n\ndef test_a():\n    pass\n'
# How a refusal names the tracked files the suite would not run on as staged.
DIFFERS = (
    "tracked files whose bytes differ from the staged tree's, line endings included"
)
UNREADABLE = "tracked files git cannot read or compare"


def _write(repo, rel, text):
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(text, bytes):
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8", newline="\n")


def _repo(tmp_path, profile=PROFILE, policy=POLICY, extra=None):
    """The trunk and the lane, the lane's change squashed onto trunk and staged:
    a hand landing in progress. `core.autocrlf` is pinned off in the repository
    itself, so the box's own setting never converts a line ending here."""
    repo = tmp_path / "repo"
    files = {
        "suite.py": SUITE,
        "notes.txt": "seed\n",
        "src/a.py": "VALUE = 1\n",
        "tests/test_a.py": A_TEST,
        "tests/test_b.py": "def test_b():\n    pass\n",
        "tests/test_c.py": "def test_c():\n    pass\n",
        "tests/canary.txt": "tests/test_c.py::test_c\n",
        "docs/stack.ini": profile,
        "docs/process.toml": policy,
        ".gitignore": "suite-ran\n__pycache__/\n",
    }
    files.update(extra or {})
    for rel, text in files.items():
        _write(repo, rel, text)
    fixture_git(repo, "init", "-q", "-b", "main")
    pin_autocrlf(repo)
    fixture_commit(repo, "seed")
    fixture_git(repo, "checkout", "-q", "-b", "lane")
    _write(repo, "src/a.py", "VALUE = 2\n")
    fixture_commit(repo, "lane: the change")
    fixture_git(repo, "checkout", "-q", "main")
    fixture_git(repo, "merge", "--squash", "-q", "lane")
    return repo


def _land(repo, *extra, work_item="WI-1"):
    return STEP.main(
        ["--root", str(repo), "--work-item", work_item, "--tip", "lane", *extra]
    )


def _record(repo):
    return kl.record_path(repo)


def _plant_green(repo, tree=None):
    tree = tree or kl.staged_tree(repo)
    kl.write_record(
        repo,
        {
            "work_item": "WI-0",
            "tree": tree,
            "suite": "landing",
            "summary": "1 passed",
            "exit_status": 0,
            "escape_log": "x",
            "recorded_at": "2026-12-06T00:00:00Z",
        },
    )


# --- The setting --------------------------------------------------------------
def test_a_declared_landing_suite_reads_its_name_and_line(tmp_path):
    """Implements: TC-730"""
    repo = _repo(tmp_path)
    assert kl.read_landing_suite(repo) == ("declared", "landing", "python suite.py", "")


@pytest.mark.parametrize(
    "policy, cause",
    [
        ("[required-checks\n", "the file does not parse ("),
        ('required-checks = "x"\n', "the table is not a table"),
        ('[required-checks]\nlanding = ""\n', "the value is not a suite's name"),
        ('[required-checks]\nlanding = "   "\n', "the value is not a suite's name"),
        ("[required-checks]\nlanding = 3\n", "the value is not a suite's name"),
    ],
    ids=["unparseable", "not-a-table", "empty", "blank", "not-text"],
)
def test_an_unusable_landing_value_refuses_before_running_anything(
    tmp_path, capsys, policy, cause
):
    """Implements: TC-730"""
    repo = _repo(tmp_path, policy=policy + '\n[policies]\ntrunk = "main"\n')
    assert kl.read_landing_suite(repo).status == "invalid"
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "docs/process.toml [required-checks] landing - " + cause in err
    assert not (repo / "suite-ran").exists()


@pytest.mark.parametrize(
    "suites, cause",
    [
        (None, "the file is absent"),
        ("[check-suites\n", "the file does not parse ("),
        ("", "the section is absent"),
        ("[check-suites]\nother = python suite.py\n", "the key is absent"),
        ("[check-suites]\nlanding =   \n", "the value is empty"),
    ],
    ids=["no-file", "unparseable", "no-section", "undeclared-suite", "empty-suite"],
)
def test_an_undeclared_or_empty_landing_suite_refuses_before_running(
    tmp_path, capsys, suites, cause
):
    """Implements: TC-730"""
    profile = PROFILE.split("[check-suites]")[0] + (suites or "")
    repo = _repo(tmp_path, profile=profile)
    if suites is None:
        (repo / "docs" / "stack.ini").unlink()
    assert kl.read_landing_suite(repo).status == "invalid"
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "docs/stack.ini [check-suites] landing - " + cause in err
    assert not (repo / "suite-ran").exists()


def test_an_absent_landing_key_refuses_the_step_and_keeps_the_merge_slot_gate(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-730"""
    policy = '[policies]\ntrunk = "main"\n\n[required-checks]\ncommit = "smoke"\n'
    repo = _repo(tmp_path, policy=policy)
    assert kl.read_landing_suite(repo).status == "absent"
    # So does a policy file with no required-checks table, or none at all.
    other = tmp_path / "other"
    (other / "docs").mkdir(parents=True)
    assert kl.read_landing_suite(other).status == "absent"
    (other / "docs" / "process.toml").write_text('[policies]\ntrunk = "main"\n')
    assert kl.read_landing_suite(other).status == "absent"
    assert _land(repo) == 1
    assert "docs/process.toml [required-checks] landing - the key is absent" in (
        capsys.readouterr().err
    )
    assert not (repo / "suite-ran").exists()
    # The merge slot keeps the full gate for a policy file that predates the key.
    ran = []
    monkeypatch.setattr(
        INTEGRATE, "_run", lambda argv, cwd, **kw: (ran.append(argv), (0, ""))[1]
    )
    ok, _out, _summary = INTEGRATE._run_landing_checks(repo, repo, "all")
    assert ok and ran and ran[0][1].endswith("check.py")
    assert ran[0][2:] == ["--jobs", "0", "--tier", "all", "--trunk-lane"]


# --- The run and the record ---------------------------------------------------
def test_a_green_run_writes_the_record_bound_to_the_staged_tree(tmp_path, capsys):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    tree = kl.staged_tree(repo)
    assert _land(repo) == 0
    out = capsys.readouterr().out
    record = tomllib.loads(_record(repo).read_text(encoding="utf-8"))
    assert record == {
        "work_item": "WI-1",
        "tree": tree,
        "suite": "landing",
        "summary": "3 passed in 0.10s",
        "exit_status": 0,
        "escape_log": str(kl.escape_log_path(repo)),
        "recorded_at": record["recorded_at"],
    }
    assert "LANDING PASS" in out
    assert out.index("3 passed in 0.10s") < out.index("LANDING PASS")  # streamed
    # The record is untracked: git status is as it was.
    assert "kit-landing-record" not in fixture_git(repo, "status", "--porcelain")
    # The trailer line the step prints is the one its record gives.
    line = next(ln for ln in out.splitlines() if ln.startswith("Landing-Checks:"))
    assert line == "Landing-Checks: {} landing 3 passed in 0.10s".format(tree)
    assert line == kl.trailer_line(kl.verify_record(repo, tree).record)
    assert "landing: escape log" in out and "0 escape(s) recorded" in out


def test_the_suite_line_s_tier_is_the_full_tier_unless_the_route_names_one(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    profile = PROFILE.replace(
        "landing = python suite.py", "landing = python suite.py {tier}"
    )
    repo = _repo(tmp_path, profile=profile)
    monkeypatch.setenv("LANDING_MODE", "tier")
    assert _land(repo) == 0
    assert "ran at tier all" in capsys.readouterr().out
    assert _land(repo, "--tier", "smoke") == 0
    assert "ran at tier smoke" in capsys.readouterr().out


@pytest.mark.parametrize("mode", ["red:tests/test_a.py::test_a", "silent-red"])
def test_a_red_run_writes_no_record_and_clears_an_earlier_green_one(
    tmp_path, capsys, monkeypatch, mode
):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    _plant_green(repo)
    assert kl.verify_record(repo, kl.staged_tree(repo)).ok
    monkeypatch.setenv("LANDING_MODE", mode)
    assert _land(repo) == 1
    assert not _record(repo).exists()
    out = capsys.readouterr()
    assert "no landing record" in out.err
    if mode == "silent-red":
        # The runner named no failing test, so nothing is classified.
        assert "something broke" in out.out
        assert "the runner named no failing test" in out.out
        assert not kl.escape_log_path(repo).exists()


def test_an_interrupted_run_leaves_no_record(tmp_path):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    _plant_green(repo)
    started, release = tmp_path / "started", tmp_path / "release"
    env = dict(os.environ, LANDING_MODE="wait")
    env.update(LANDING_STARTED=str(started), LANDING_RELEASE=str(release))
    proc = subprocess.Popen(
        [sys.executable, str(SCRIPTS / "landing_checks.py"), "--work-item", "WI-1"],
        cwd=repo,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(600):
            if started.exists():
                break
            time.sleep(0.05)
        assert started.exists()
        proc.kill()
        proc.wait()
        assert not _record(repo).exists()
    finally:
        release.write_text("x")


def test_a_green_run_that_reports_a_skipped_step_refuses_and_writes_no_record(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    _plant_green(repo)
    monkeypatch.setenv("LANDING_MODE", "skip")
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "the suite reported SKIP - a skip is a refusal here" in err
    assert "SKIP  lint" in err
    assert not _record(repo).exists()


def test_the_full_gate_route_refuses_the_same_skip_lines(tmp_path, monkeypatch):
    """Implements: TC-731"""
    # One reading of a skipped step serves both routes: the merge slot's full
    # gate (a policy file with no landing key) refuses the line the landing
    # step refuses.
    policy = '[policies]\ntrunk = "main"\n\n[required-checks]\ncommit = "smoke"\n'
    repo = _repo(tmp_path, policy=policy)
    report = "  PASS  trace\n  SKIP  lint             ruff is not installed\n"
    monkeypatch.setattr(INTEGRATE, "_run", lambda argv, cwd, **kw: (0, report))
    ok, _out, summary = INTEGRATE._run_landing_checks(repo, repo, "all")
    assert not ok and "a skip is a refusal here" in summary
    assert kl.skip_lines(report) == ["  SKIP  lint             ruff is not installed"]


def test_a_pinned_stage_reaches_the_suite_and_a_suite_that_cannot_take_it_refuses(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    line = "landing = python suite.py {tier} {stage}"
    repo = _repo(tmp_path, profile=PROFILE.replace("landing = python suite.py", line))
    monkeypatch.setenv("LANDING_MODE", "args")
    # No pin: the placeholder stands for nothing, as before the pin existed.
    assert _land(repo) == 0
    assert "suite args: ['all']" in capsys.readouterr().out
    # A pin above whatever the stage derives reaches the suite as its stage.
    assert _land(repo, "--stage", "DevStg-Impl") == 0
    assert "suite args: ['all', '--stage', 'DevStg-Impl']" in capsys.readouterr().out
    # A line with no place for the pin refuses rather than drop it.
    other = _repo(tmp_path / "other")
    _plant_green(other)
    assert _land(other, "--stage", "DevStg-Impl") == 1
    err = capsys.readouterr().err
    assert "pins its landing checks to stage DevStg-Impl" in err
    assert "has no {stage} placeholder to take it" in err
    assert not (other / "suite-ran").exists() and not _record(other).exists()


def test_the_stage_placeholder_is_the_only_part_of_the_line_that_changes(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    line = 'landing = python suite.py "tests/test  landing.py" {stage}'
    repo = _repo(tmp_path, profile=PROFILE.replace("landing = python suite.py", line))
    monkeypatch.setenv("LANDING_MODE", "args")
    assert _land(repo) == 0
    out = capsys.readouterr().out
    assert "suite args: ['tests/test  landing.py']" in out
    assert 'python suite.py "tests/test  landing.py" \n' in out  # the line as run
    assert _land(repo, "--stage", "DevStg-Impl") == 0
    out = capsys.readouterr().out
    assert "suite args: ['tests/test  landing.py', '--stage', 'DevStg-Impl']" in out
    assert 'python suite.py "tests/test  landing.py" --stage DevStg-Impl\n' in out


@pytest.mark.parametrize("mode", ["stage", "dirty"])
def test_a_suite_that_moves_the_tree_refuses_and_writes_no_record(
    tmp_path, capsys, monkeypatch, mode
):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    monkeypatch.setenv("LANDING_MODE", mode)
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "the suite moved the tree it ran on" in err
    if mode == "dirty":
        assert DIFFERS + " (notes.txt)" in err
    assert not _record(repo).exists()


def test_tracked_changes_the_index_does_not_hold_refuse_before_the_run(
    tmp_path, capsys
):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    _write(repo, "notes.txt", "unstaged\n")
    (repo / "tests" / "test_b.py").unlink()  # a deleted file differs as well
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert DIFFERS + " (notes.txt, tests/test_b.py)" in err
    assert UNREADABLE not in err
    assert not (repo / "suite-ran").exists()


def test_a_record_write_cut_short_leaves_no_record(tmp_path, monkeypatch):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    write = kl.kobservation.write_atomic

    def refused(path, text):
        def replace(src, dst):
            raise PermissionError("held")

        return write(path, text, replace=replace, attempts=1)

    monkeypatch.setattr(kl.kobservation, "write_atomic", refused)
    with pytest.raises(PermissionError):
        _land(repo)
    assert not _record(repo).exists()
    assert not list(_record(repo).parent.glob("." + kl.RECORD_NAME))


# --- The bytes the suite runs on (WI-1120) ------------------------------------
# A line-ending fixture declares each file's line endings in its attributes,
# under a `core.autocrlf` set in the repository itself, and then deletes every
# tracked file and lets git's own checkout write it again: its working tree is
# exactly what git checks out, whatever the box's configuration.
EOL_ATTRS = "* text=auto eol=lf\n*.ps1 text eol=crlf\n*.bin binary\n"
BINARY = b"raw\r\nbytes\r\n"  # never converted: checked out as staged
LEGACY = b"old\r\nstyle\r\n"  # a CRLF blob from before the attributes


def _checked_out(repo):
    """Delete every tracked file and have git's checkout write it again."""
    for rel in fixture_git(repo, "ls-files").splitlines():
        (repo / rel).unlink()
    fixture_git(repo, "checkout", "--", ".")


def _eol_repo(tmp_path, autocrlf):
    """A hand landing in progress (as `_repo`) under declared line endings: a
    text file staged LF, a script staged LF that checks out CRLF, a binary
    file kept as written, and a legacy blob staged with CRLF."""
    extra = {
        ".gitattributes": EOL_ATTRS,
        "lines.txt": "a\nb\n",
        "script.ps1": "one\ntwo\n",
        "data.bin": BINARY,
    }
    repo = _repo(tmp_path, extra=extra)
    fixture_git(repo, "config", "core.autocrlf", autocrlf)
    _write(repo, "legacy.txt", LEGACY)
    blob = fixture_git(repo, "hash-object", "-w", "--no-filters", "legacy.txt")
    fixture_git(
        repo, "update-index", "--add", "--cacheinfo", "100644", blob, "legacy.txt"
    )
    _checked_out(repo)
    return repo


def _git_sees_nothing(repo):
    """git's own comparison of the working tree with the index reads clean."""
    return fixture_git(repo, "diff", "--name-only") == ""


@pytest.mark.parametrize("autocrlf", ["true", "false"])
def test_a_clean_checkout_under_declared_line_endings_runs_and_records(
    tmp_path, capsys, autocrlf
):
    """Implements: TC-731"""
    repo = _eol_repo(tmp_path, autocrlf)
    # git's checkout wrote each declared form: CRLF for the script, the binary
    # file and the legacy blob as staged.
    assert (repo / "lines.txt").read_bytes() == b"a\nb\n"
    assert (repo / "script.ps1").read_bytes() == b"one\r\ntwo\r\n"
    assert (repo / "data.bin").read_bytes() == BINARY
    assert (repo / "legacy.txt").read_bytes() == LEGACY
    assert _land(repo) == 0
    assert "LANDING PASS" in capsys.readouterr().out
    assert kl.verify_record(repo, kl.staged_tree(repo)).ok


@pytest.mark.parametrize("autocrlf", ["true", "false"])
@pytest.mark.parametrize(
    "rel, planted",
    [
        ("lines.txt", b"a\r\nb\r\n"),
        ("script.ps1", b"one\ntwo\n"),
        ("lines.txt", b"a\nb\r\n"),
        ("script.ps1", b"one\r\ntwo\n"),
    ],
    ids=["crlf-where-lf", "lf-where-crlf", "mixed-where-lf", "mixed-where-crlf"],
)
def test_a_line_ending_only_difference_refuses_before_the_run(
    tmp_path, capsys, autocrlf, rel, planted
):
    """Implements: TC-731"""
    repo = _eol_repo(tmp_path, autocrlf)
    _write(repo, rel, planted)
    assert _git_sees_nothing(repo)  # the difference git's comparison normalizes
    assert _land(repo) == 1
    assert "{} ({})".format(DIFFERS, rel) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists() and not _record(repo).exists()


@pytest.mark.parametrize(
    "mode, rel",
    [("dirty-eol", "lines.txt"), ("dirty-eol-crlf", "script.ps1")],
    ids=["crlf-where-lf", "lf-where-crlf"],
)
def test_a_suite_leaving_a_line_ending_only_edit_refuses_and_writes_no_record(
    tmp_path, capsys, monkeypatch, mode, rel
):
    """Implements: TC-731"""
    repo = _eol_repo(tmp_path, "true")
    _plant_green(repo)
    monkeypatch.setenv("LANDING_MODE", mode)
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "the suite moved the tree it ran on" in err
    assert "{} ({})".format(DIFFERS, rel) in err
    assert _git_sees_nothing(repo)
    assert not _record(repo).exists()


@pytest.mark.parametrize("kind", ["binary", "unconverted"])
def test_a_file_git_never_converts_is_compared_byte_for_byte(tmp_path, capsys, kind):
    """Implements: TC-731"""
    # A file the attributes mark binary, and one in a repository that declares
    # no line-ending conversion at all: each passes clean holding CRLF, and
    # each refuses once only its line endings change.
    if kind == "binary":
        repo, rel = _eol_repo(tmp_path, "true"), "data.bin"
    else:
        repo, rel = _repo(tmp_path, extra={"crlf.txt": BINARY}), "crlf.txt"
    assert (repo / rel).read_bytes() == BINARY
    assert _land(repo) == 0
    (repo / "suite-ran").unlink()
    _write(repo, rel, BINARY.replace(b"\r\n", b"\n"))
    assert _land(repo) == 1
    assert "{} ({})".format(DIFFERS, rel) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists()


def test_a_legacy_crlf_blob_is_held_to_what_git_checks_out(tmp_path, capsys):
    """Implements: TC-731"""
    # git keeps a blob staged with CRLF as CRLF under `text=auto eol=lf` (the
    # clean run above passes it); the same file rewritten LF differs from it.
    repo = _eol_repo(tmp_path, "true")
    _write(repo, "legacy.txt", LEGACY.replace(b"\r\n", b"\n"))
    assert _land(repo) == 1
    assert "{} (legacy.txt)".format(DIFFERS) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists()


def _many(tmp_path, monkeypatch, kind, count):
    """A staged landing with `count` tracked files that each differ from the
    staged tree (`kind` "differing") or cannot be read ("unreadable"): the
    repository, the clause a refusal names them under, and their paths in the
    order a refusal names them."""
    paths = ["many/f{:02}.txt".format(n) for n in range(count)]
    repo = _repo(tmp_path, extra={p: "x\n" for p in paths})
    if kind == "differing":
        for path in paths:
            _write(repo, path, "y\n")
        return repo, DIFFERS, paths
    _unreadable(monkeypatch, *(os.path.basename(p) for p in paths))
    return repo, UNREADABLE, paths


# The bound on the files a refusal names in full is ten: at ten every file is
# named and no count follows; past ten the first ten are named, then the count
# of the rest and the total.
@pytest.mark.parametrize("kind", ["differing", "unreadable"])
def test_ten_files_of_a_kind_are_named_in_full_with_no_count(
    tmp_path, capsys, monkeypatch, kind
):
    """Implements: TC-731"""
    repo, clause, paths = _many(tmp_path, monkeypatch, kind, 10)
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "{} ({})".format(clause, ", ".join(paths)) in err
    assert " more, " not in err and " in all" not in err
    assert not (repo / "suite-ran").exists()


@pytest.mark.parametrize("kind", ["differing", "unreadable"])
@pytest.mark.parametrize(
    "count, rest", [(11, "and 1 more, 11 in all"), (12, "and 2 more, 12 in all")]
)
def test_past_ten_files_of_a_kind_the_first_ten_are_named_then_the_rest_and_total(
    tmp_path, capsys, monkeypatch, kind, count, rest
):
    """Implements: TC-731"""
    repo, clause, paths = _many(tmp_path, monkeypatch, kind, count)
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "{} ({}, {})".format(clause, ", ".join(paths[:10]), rest) in err
    assert not (repo / "suite-ran").exists()


def _unreadable(monkeypatch, *names, when=None):
    """Make the comparison's read of each tracked file in `names` fail as a
    denied read does, from the moment `when()` holds (at once when None)."""
    real = kl._blob_id

    def blocked(path, size):
        if os.path.basename(path) in names and (when is None or when()):
            raise PermissionError(13, "Permission denied", str(path))
        return real(path, size)

    monkeypatch.setattr(kl, "_blob_id", blocked)


def test_a_tracked_file_that_cannot_be_read_refuses_before_the_run(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    repo = _repo(tmp_path)
    _unreadable(monkeypatch, "notes.txt")
    assert _land(repo) == 1
    assert "{} (notes.txt)".format(UNREADABLE) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists()


@pytest.mark.skipif(
    os.name == "nt", reason="a mode bit cannot deny a read on Windows: nothing to bite"
)
def test_a_tracked_file_the_box_denies_reading_refuses_before_the_run(tmp_path, capsys):
    """Implements: TC-731"""
    if os.geteuid() == 0:
        pytest.skip("root reads a file whatever its mode bits: nothing to bite")
    repo = _repo(tmp_path)
    notes = repo / "notes.txt"
    notes.chmod(0)
    try:
        assert _land(repo) == 1
    finally:
        notes.chmod(0o644)
    assert "{} (notes.txt)".format(UNREADABLE) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists()


@pytest.mark.parametrize("how", ["denied", "directory"])
def test_a_suite_leaving_a_tracked_file_unreadable_refuses_and_writes_no_record(
    tmp_path, capsys, monkeypatch, how
):
    """Implements: TC-731"""
    # Denied: the read fails once the suite has run. Directory: the suite puts
    # a directory where the tracked file was.
    repo = _repo(tmp_path)
    _plant_green(repo)
    if how == "denied":
        _unreadable(monkeypatch, "notes.txt", when=(repo / "suite-ran").exists)
    else:
        monkeypatch.setenv("LANDING_MODE", "block")
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "the suite moved the tree it ran on" in err
    assert "{} (notes.txt)".format(UNREADABLE) in err
    assert not _record(repo).exists()


def _flaky_repo(tmp_path):
    """A repository whose `flaky.txt` checks out through a required filter that
    fails while an untracked `blocked` file exists: git cannot write its
    checked-out form, so it cannot be compared. `z.ps1`, checked out CRLF,
    is compared after it and stays comparable."""
    attrs = "flaky.txt filter=flaky\n*.ps1 text eol=crlf\n"
    extra = {".gitattributes": attrs, "flaky.txt": "x\n", "z.ps1": "one\ntwo\n"}
    repo = _repo(tmp_path, extra=extra)
    fixture_git(repo, "config", "filter.flaky.clean", "cat")
    fixture_git(repo, "config", "filter.flaky.smudge", "test ! -f blocked && cat")
    fixture_git(repo, "config", "filter.flaky.required", "true")
    _checked_out(repo)
    return repo


def test_a_tracked_file_git_cannot_compare_refuses_before_the_run(tmp_path, capsys):
    """Implements: TC-731"""
    repo = _flaky_repo(tmp_path)
    (repo / "blocked").write_text("x")
    assert _git_sees_nothing(repo)
    assert _land(repo) == 1
    assert "{} (flaky.txt)".format(UNREADABLE) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists()


def test_a_suite_leaving_a_file_git_cannot_compare_refuses_and_writes_no_record(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    repo = _flaky_repo(tmp_path)
    _plant_green(repo)
    monkeypatch.setenv("LANDING_MODE", "block-git")
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "the suite moved the tree it ran on" in err
    assert "{} (flaky.txt)".format(UNREADABLE) in err
    assert not _record(repo).exists()


def test_a_change_only_git_s_own_comparison_reports_refuses_before_and_after_the_run(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    # A submodule has no bytes of its own to compare: clean, it passes; once
    # a suite moves its checkout, or it was moved before the run, git's own
    # comparison reports it and the run refuses.
    repo = _repo(tmp_path)
    sub = repo / "sub"
    _write(sub, "one.txt", "one\n")
    fixture_git(sub, "init", "-q")
    fixture_commit(sub, "one")
    head = fixture_git(sub, "rev-parse", "HEAD")
    fixture_git(repo, "update-index", "--add", "--cacheinfo", "160000", head, "sub")
    assert _land(repo) == 0
    capsys.readouterr()
    monkeypatch.setenv("LANDING_MODE", "move-sub")
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "the suite moved the tree it ran on" in err
    assert "{} (sub)".format(DIFFERS) in err
    assert not _record(repo).exists()
    (repo / "suite-ran").unlink()
    monkeypatch.setenv("LANDING_MODE", "green")
    assert _land(repo) == 1
    assert "{} (sub)".format(DIFFERS) in capsys.readouterr().err
    assert not (repo / "suite-ran").exists()


@pytest.mark.parametrize("when", ["before", "after"])
@pytest.mark.parametrize("step", ["ls-files", "diff", "check-attr"])
def test_a_comparison_git_cannot_make_refuses_before_and_after_the_run(
    tmp_path, capsys, monkeypatch, step, when
):
    """Implements: TC-731"""
    # git fails at one step of the comparison (listing the index, its own
    # comparison of the worktree with the index, or reading the attributes),
    # before the run, or only once the suite has run.
    repo = _repo(tmp_path)
    _plant_green(repo)
    ran = (repo / "suite-ran").exists

    def failing(real):
        def run(root, args, *rest):
            if args[0] == step and (when == "before" or ran()):
                return None
            return real(root, args, *rest)

        return run

    monkeypatch.setattr(kl.kgit, "git_bytes", failing(kl.kgit.git_bytes))
    monkeypatch.setattr(kl.kgit, "git_paths", failing(kl.kgit.git_paths))
    assert _land(repo) == 1
    err = capsys.readouterr().err
    assert "git cannot compare the worktree with the staged tree (" in err
    if when == "before":
        assert not (repo / "suite-ran").exists()
    else:
        assert "the suite moved the tree it ran on" in err
        assert not _record(repo).exists()


def test_an_untracked_file_is_not_refused_before_or_after_the_run(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-731"""
    # One untracked file holds CRLF where the attributes declare LF before the
    # run, and the suite writes another: neither is in the staged tree.
    repo = _eol_repo(tmp_path, "true")
    _write(repo, "stray.txt", b"left\r\nbehind\r\n")
    monkeypatch.setenv("LANDING_MODE", "untracked")
    assert _land(repo) == 0
    assert (repo / "made.txt").is_file()
    assert "LANDING PASS" in capsys.readouterr().out
    assert kl.verify_record(repo, kl.staged_tree(repo)).ok


# Each branch of the comparison's decision on whether git's checkout can write
# other bytes than a staged blob's own, held against git's own checkout of a
# staged entry under the attribute or setting in question (WI-1120, D1): where
# the decision says no conversion, git writes each blob (LF, CRLF and mixed)
# byte for byte; where it says one may happen, git converts the case's blob.
BLOBS = (b"a\nb\n", b"a\r\nb\r\n", b"a\nb\r\n")
LF = b"a\nb\n"


@pytest.mark.parametrize(
    "attrs, settings, blob, converts",
    [
        ("filter=up", {}, LF, True),
        ("ident", {}, b"$Id$\n", True),
        ("working-tree-encoding=UTF-16", {}, LF, True),
        ("crlf", {"core.eol": "crlf"}, LF, True),
        ("binary eol=crlf", {"core.autocrlf": "true"}, None, False),
        ("-text eol=crlf", {"core.autocrlf": "true"}, None, False),
        ("text=auto eol=lf", {"core.autocrlf": "true"}, None, False),
        ("text eol=lf", {"core.autocrlf": "true"}, None, False),
        ("eol=lf", {"core.autocrlf": "true"}, None, False),
        ("eol=crlf", {}, LF, True),
        ("text eol=crlf", {}, LF, True),
        ("text=odd", {"core.autocrlf": "true"}, LF, True),
        ("", {"core.autocrlf": "input"}, None, False),
        ("text", {"core.autocrlf": "input", "core.eol": "crlf"}, None, False),
        ("", {"core.autocrlf": "true"}, LF, True),
        ("text=auto", {"core.autocrlf": "true"}, LF, True),
        ("", {"core.eol": "crlf"}, None, False),
        ("text", {"core.eol": "crlf"}, LF, True),
        ("text=auto", {"core.eol": "lf"}, None, False),
        ("text", {"core.eol": "native"}, LF, os.name == "nt"),
        ("text", {"core.eol": "crlf", "unread": "core.eol"}, LF, True),
    ],
    ids=[
        "filter",
        "ident",
        "re-encoding",
        "legacy-crlf",
        "binary",
        "not-text",
        "auto-eol-lf",
        "text-eol-lf",
        "eol-lf",
        "eol-crlf",
        "text-eol-crlf",
        "unnamed-text-value",
        "input-alone",
        "input-text",
        "autocrlf-alone",
        "autocrlf-auto",
        "no-conversion",
        "text-core-eol-crlf",
        "auto-core-eol-lf",
        "text-core-eol-native",
        "core-eol-unread",
    ],
)
def test_the_conversion_decision_agrees_with_git_s_own_checkout(
    tmp_path, monkeypatch, attrs, settings, blob, converts
):
    """Implements: TC-731"""
    repo = tmp_path / "repo"
    repo.mkdir()
    fixture_git(repo, "init", "-q")
    config = {"core.autocrlf": "false", "core.eol": "lf", **settings}
    config["filter.up.smudge"] = "sed -e s/a/A/"
    unread = config.pop("unread", None)
    for key, value in config.items():
        fixture_git(repo, "config", key, value)
    (repo / ".gitattributes").write_bytes("f.txt {}\n".format(attrs).encode())
    if unread:  # git cannot answer for the setting: the decision says "might"
        real = kl.kgit.git_out

        def git_out(root, args, stdin=None):
            return None if unread in args else real(root, args, stdin)

        monkeypatch.setattr(kl.kgit, "git_out", git_out)
    autocrlf, core_eol = kl.checkout_settings(repo)
    found, why = kl.path_attributes(repo, ["f.txt"])
    assert why is None
    decided = kl.might_convert(found["f.txt"], autocrlf, core_eol)
    assert decided is converts
    for n, staged in enumerate(BLOBS if blob is None else (blob,)):
        (repo / "f.txt").write_bytes(staged)
        oid = fixture_git(repo, "hash-object", "-w", "--no-filters", "f.txt")
        fixture_git(
            repo, "update-index", "--add", "--cacheinfo", "100644", oid, "f.txt"
        )
        out = tmp_path / "out{}".format(n)
        fixture_git(
            repo, "checkout-index", "--prefix={}/".format(out.as_posix()), "f.txt"
        )
        written = (out / "f.txt").read_bytes()
        # No conversion decided: git wrote the blob's own bytes. One decided:
        # git wrote other bytes for the case's blob.
        assert (written != staged) is decided, (attrs, settings, staged, written)


# --- The shared reader --------------------------------------------------------
def test_the_shared_reader_refuses_an_absent_record_in_every_route(tmp_path, capsys):
    """Implements: TC-732"""
    repo = _repo(tmp_path)
    tree = kl.staged_tree(repo)
    verdict = kl.verify_record(repo, tree)
    assert not verdict.ok and "no landing record at" in verdict.refusal
    assert STEP.main(["--root", str(repo), "--verify"]) == 1
    assert "no landing record at" in capsys.readouterr().err


@pytest.mark.parametrize(
    "text, cause",
    [
        (b"\xff\xfe not utf-8", "is unreadable"),
        (b'work_item = "WI-1"\ntree = "', "is malformed ("),
        (b'work_item = "WI-1"\n', "is malformed: tree is absent or not a str"),
        (b"exit_status = 1\n", "is not green (exit status 1)"),
    ],
    ids=["unreadable", "truncated", "missing-field", "non-zero"],
)
def test_the_shared_reader_refuses_a_corrupt_or_red_record(tmp_path, text, cause):
    """Implements: TC-732"""
    repo = _repo(tmp_path)
    tree = kl.staged_tree(repo)
    if text.startswith(b"exit_status"):
        _plant_green(repo)
        body = (
            _record(repo)
            .read_text(encoding="utf-8")
            .replace("exit_status = 0", "exit_status = 1")
        )
        _record(repo).write_text(body, encoding="utf-8")
    else:
        _record(repo).write_bytes(text)
    verdict = kl.verify_record(repo, tree)
    assert not verdict.ok and cause in verdict.refusal
    assert str(_record(repo)) in verdict.refusal


def test_the_shared_reader_refuses_a_field_of_the_wrong_type(tmp_path):
    """Implements: TC-732"""
    # Each of the record's seven fields in turn holds a value of the wrong
    # type, the rest green; a truth value is not an exit status. Each answer is
    # a refusal naming the record and the field, never an exception.
    repo = _repo(tmp_path)
    tree = kl.staged_tree(repo)
    green = {
        "work_item": "WI-0",
        "tree": tree,
        "suite": "landing",
        "summary": "1 passed",
        "exit_status": 0,
        "escape_log": "x",
        "recorded_at": "2026-12-06T00:00:00Z",
    }
    _record(repo).write_text(kl.render(green), encoding="utf-8")
    assert kl.verify_record(repo, tree).ok
    texts = ("work_item", "tree", "suite", "summary", "escape_log", "recorded_at")
    wrong = [(field, 7, "str") for field in texts]
    wrong += [("exit_status", "0", "int"), ("exit_status", False, "int")]
    for field, value, kind in wrong:
        _record(repo).write_text(kl.render({**green, field: value}), encoding="utf-8")
        verdict = kl.verify_record(repo, tree)
        assert not verdict.ok, (field, value)
        assert (
            "is malformed: {} is absent or not a {}".format(field, kind)
            in verdict.refusal
        ), (field, value, verdict.refusal)
        assert str(_record(repo)) in verdict.refusal


def test_a_record_for_another_tree_is_refused_after_the_tree_moves(tmp_path, capsys):
    """Implements: TC-732"""
    repo = _repo(tmp_path)
    tree = kl.staged_tree(repo)
    assert _land(repo) == 0
    capsys.readouterr()
    assert STEP.main(["--root", str(repo), "--verify"]) == 0
    assert "Landing-Checks: {} landing".format(tree) in capsys.readouterr().out
    _write(repo, "notes.txt", "a late edit\n")
    fixture_git(repo, "add", "notes.txt")
    assert STEP.main(["--root", str(repo), "--verify"]) == 1
    assert "the tree moved after the landing run" in capsys.readouterr().err
    # A named tree is checked instead of the staged one.
    assert STEP.main(["--root", str(repo), "--verify", "--tree", tree]) == 0


# --- The escape ---------------------------------------------------------------
def test_a_red_test_outside_the_selection_is_an_escape_that_survives_the_reset(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-733"""
    repo = _repo(tmp_path)
    monkeypatch.setenv("LANDING_MODE", "red:tests/test_b.py::test_b")
    assert _land(repo) == 1
    out = capsys.readouterr().out
    assert "ESCAPE - 1 failing test(s) outside" in out
    assert "1 escape(s) recorded" in out
    fixture_git(repo, "reset", "-q", "--hard", "HEAD")
    entries, problem = kl.read_escapes(repo)
    assert problem is None and len(entries) == 1
    entry = entries[0]
    assert entry["work_item"] == "WI-1" and entry["suite"] == "landing"
    assert entry["failing_tests"] == entry["escapes"] == ["tests/test_b.py::test_b"]
    assert entry["changed_paths"] == ["src/a.py"]
    assert entry["selection_files"] == ["tests/test_a.py"]
    assert entry["selection_widen"] == ""
    assert entry["canary_nodes"] == ["tests/test_c.py::test_c"]
    # A later green landing's record points at the same log, and counts it.
    fixture_git(repo, "merge", "--squash", "-q", "lane")
    monkeypatch.setenv("LANDING_MODE", "green")
    assert _land(repo) == 0
    record = tomllib.loads(_record(repo).read_text(encoding="utf-8"))
    assert record["escape_log"] == str(kl.escape_log_path(repo))
    assert "1 escape(s) recorded" in capsys.readouterr().out
    assert STEP.main(["--root", str(repo), "--escapes"]) == 0
    assert "tests/test_b.py::test_b" in capsys.readouterr().out


@pytest.mark.parametrize(
    "failing",
    ["tests/test_a.py::test_a", "tests/test_c.py::test_c"],
    ids=["in-selection", "in-canary"],
)
def test_a_red_test_inside_the_selection_or_the_canary_set_is_no_escape(
    tmp_path, capsys, monkeypatch, failing
):
    """Implements: TC-733"""
    repo = _repo(tmp_path)
    monkeypatch.setenv("LANDING_MODE", "red:" + failing)
    assert _land(repo) == 1
    assert "no escape" in capsys.readouterr().out
    assert kl.read_escapes(repo) == ([], None)
    assert not kl.escape_log_path(repo).exists()


def test_over_a_widened_change_only_the_tests_the_widened_run_ran_are_inside(
    tmp_path, capsys, monkeypatch
):
    """Implements: TC-733"""
    # The lane changes src/a.py (whose test, unmarked, the focused run would
    # name) and pytest.ini (which widens the run to the smoke tier and the
    # canary set). tests/test_d.py is a smoke test the lane does not touch.
    smoke = "import pytest\n\n\n@pytest.mark.smoke\ndef test_d():\n    pass\n"
    tiers = PROFILE.replace("[iterate]", "[tiers]\nsmoke = -m smoke\n\n[iterate]")
    repo = _repo(tmp_path, profile=tiers, extra={"tests/test_d.py": smoke})
    fixture_git(repo, "reset", "-q", "--hard", "HEAD")
    fixture_git(repo, "checkout", "-q", "lane")
    _write(repo, "pytest.ini", "[pytest]\nmarkers =\n    smoke: fast\n")
    fixture_commit(repo, "lane: the harness")
    fixture_git(repo, "checkout", "-q", "main")
    fixture_git(repo, "merge", "--squash", "-q", "lane")
    # The smoke tier ran the unchanged smoke test: inside, no escape.
    monkeypatch.setenv("LANDING_MODE", "red:tests/test_d.py::test_d")
    assert _land(repo) == 1
    assert "no escape" in capsys.readouterr().out
    assert kl.read_escapes(repo) == ([], None)
    # The widened run never ran the focused, unmarked test: an escape.
    monkeypatch.setenv("LANDING_MODE", "red:tests/test_a.py::test_a")
    assert _land(repo) == 1
    (entry,), _problem = kl.read_escapes(repo)
    assert entry["escapes"] == ["tests/test_a.py::test_a"]
    assert entry["selection_files"] == []
    assert entry["selection_widen"] == "pytest.ini is shared by every test"


# --- The commit hook's report -------------------------------------------------
def _hook(repo, capsys):
    assert STEP.main(["--root", str(repo), "--verify-hook"]) == 0
    return capsys.readouterr().err


def test_the_shipped_hook_runs_the_report_and_keeps_its_exit():
    """Implements: TC-734"""
    hook = (SCRIPTS.parent / "hooks" / "pre-commit").read_text(encoding="utf-8")
    line = '"$PY" "$SCRIPTS_DIR/landing_checks.py" --verify-hook --root "$REPO_ROOT" || true'
    assert line in hook


def test_the_hook_reports_a_landing_commit_without_a_valid_record(tmp_path, capsys):
    """Implements: TC-734"""
    repo = _repo(tmp_path)
    assert "WARN: this landing commit has no valid landing record" in _hook(
        repo, capsys
    )
    _plant_green(repo, tree="0" * 40)
    assert "the tree moved after the landing run" in _hook(repo, capsys)
    _plant_green(repo)
    assert _hook(repo, capsys) == ""


def test_the_hook_reports_a_merge_on_the_declared_trunk_without_a_valid_record(
    tmp_path, capsys
):
    """Implements: TC-734"""
    # The squash undone, the lane is merged on the declared trunk and the merge
    # stops before its commit: a merge, not a squash, in progress.
    repo = _repo(tmp_path)
    fixture_git(repo, "reset", "-q", "--hard", "HEAD")
    assert _hook(repo, capsys) == ""  # no landing commit in progress
    fixture_git(repo, "merge", "--no-ff", "--no-commit", "-q", "lane")
    assert "WARN: this landing commit has no valid landing record" in _hook(
        repo, capsys
    )
    _plant_green(repo, tree="0" * 40)
    assert "the tree moved after the landing run" in _hook(repo, capsys)
    _plant_green(repo)
    assert _hook(repo, capsys) == ""


def test_the_hook_is_silent_off_a_landing_commit_or_without_the_setting(
    tmp_path, capsys
):
    """Implements: TC-734"""
    repo = _repo(tmp_path)
    fixture_commit(repo, "landed")  # the squash is committed: no marker
    assert _hook(repo, capsys) == ""
    fixture_git(repo, "checkout", "-q", "lane")  # not the trunk
    fixture_git(repo, "merge", "--no-ff", "--no-commit", "-q", "main")
    assert _hook(repo, capsys) == ""
    absent = '[policies]\ntrunk = "main"\n'
    other = _repo(tmp_path / "other", policy=absent)
    assert _hook(other, capsys) == ""
