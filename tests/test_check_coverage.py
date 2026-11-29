"""Per-module coverage floors (WI-279; repo-review 2026-07-22 M-4).

check_coverage.py is the kit-owned, stdlib-only comparator that stops the global
--cov-fail-under floor from hiding a thin high-risk module behind well-tested
ones. It reads coverage.py's JSON report (pytest-cov --cov-report=json) and the
docs/coverage-floors census, and fails when a declared module is below its floor
or absent from the report; a missing report SKIPs (an unmeasured run, e.g. the
smoke tier), and no floors is a clean no-op.

These tests exercise the pure functions in-process and drive the CLI end-to-end
over crafted report/floors files. The proof that the step wires into the
harness bootstraps a scaffold, so it lives in test_check_coverage_driven.py,
outside the per-commit smoke tier.

Implements: TC-101
"""

import json

from conftest import SCRIPTS, load_script, run_py

check = load_script("check_coverage")

MOD = "project-trajectory/scripts/agent_session.py"
GATE = "project-trajectory/scripts/subagent_gate.py"


def _report(path, files, sep="/"):
    """Write a minimal coverage.py JSON report: {relpath: percent}. `sep`
    controls the path separator in the keys so the Windows-vs-POSIX and
    absolute-vs-relative matching can be exercised."""
    keyed = {
        k.replace("/", sep): {"summary": {"percent_covered": v}}
        for k, v in files.items()
    }
    data = {"files": keyed, "totals": {"percent_covered": 0.0}}
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def _floors(path, text):
    path.write_text(text, encoding="utf-8")
    return path


# --- pure functions -----------------------------------------------------------
def test_load_floors_parses_and_ignores_comments(tmp_path):
    f = _floors(
        tmp_path / "floors",
        "# per-module floors\n"
        "\n"
        "  project-trajectory/scripts/agent_session.py   74   # security boundary\n"
        "project-trajectory/scripts/subagent_gate.py 40\n",
    )
    floors = check.load_floors(f)
    assert [(m, p) for m, p, _ln in floors] == [(MOD, 74.0), (GATE, 40.0)]


def test_load_floors_absent_file_is_empty(tmp_path):
    assert check.load_floors(tmp_path / "nope") == []


def test_load_floors_rejects_malformed_lines(tmp_path):
    import pytest

    for bad, needle in (
        ("mod 12 extra\n", "expected"),
        ("mod notanumber\n", "not a number"),
        ("mod 140\n", "out of range"),
        ("mod -3\n", "out of range"),
        ("lonelytoken\n", "expected"),
    ):
        with pytest.raises(ValueError) as exc:
            check.load_floors(_floors(tmp_path / "f", bad))
        assert needle in str(exc.value)


def test_load_report_absent_is_none_and_parses_percent(tmp_path):
    assert check.load_report(tmp_path / "nope.json") is None
    r = _report(tmp_path / "c.json", {MOD: 74.3, GATE: 40.0})
    percents = check.load_report(r)
    assert percents[MOD] == 74.3 and percents[GATE] == 40.0


def test_load_report_rejects_non_finite_and_out_of_range(tmp_path):
    # A corrupt report must be a LOUD failure, never a silent pass. Python's
    # json parser accepts the non-standard NaN/Infinity literals, and a NaN would
    # otherwise pass the float check and grade as OK (`NaN < floor` is False) —
    # the exact false-pass the honest gate exists to prevent (REVIEW-A).
    import pytest

    for bad in (float("nan"), float("inf"), float("-inf"), 150.0, -5.0):
        r = _report(tmp_path / "c.json", {MOD: bad})
        with pytest.raises(ValueError):
            check.load_report(r)
    # a non-numeric percent is likewise corrupt (and loud), not silently dropped
    r = _report(tmp_path / "s.json", {})
    r.write_text(
        json.dumps({"files": {MOD: {"summary": {"percent_covered": "??"}}}}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        check.load_report(r)
    # a finite in-range percent still parses cleanly
    ok = _report(tmp_path / "ok.json", {MOD: 74.3})
    assert check.load_report(ok)[MOD] == 74.3


def test_module_percent_matches_exact_suffix_and_backslash(tmp_path):
    # exact relative key, an absolute POSIX key (suffix match), and a
    # Windows-separator key all resolve to the same repo-relative module.
    for sep, prefix in (("/", ""), ("/", "/abs/root/"), ("\\", "C:\\abs\\root\\")):
        keys = {prefix.replace("/", sep) + MOD.replace("/", sep): 74.0}
        # load_report normalizes separators; emulate by building the map directly.
        percents = {k.replace("\\", "/"): v for k, v in keys.items()}
        assert check.module_percent(percents, MOD) == 74.0
    # a partial-name near-miss must NOT match on the '/' boundary
    percents = {"project-trajectory/scripts/my_agent_session.py": 99.0}
    assert check.module_percent(percents, MOD) is None


def test_report_keys_with_backslashes_or_a_leading_dot_match_the_census(tmp_path):
    """Implements: TC-101"""
    # coverage.py writes a file key in the platform's own form: backslash
    # separators on Windows, a leading `./` (or `.\`) when the source was named
    # relatively. The census declares forward-slash module paths, and each such
    # key still matches its module once the report is read.
    config = "project-trajectory/scripts/kitlib/config.py"
    keyed = {
        MOD.replace("/", "\\"): 80.0,
        "./" + GATE: 45.0,
        ".\\" + config.replace("/", "\\"): 60.0,
    }
    report = tmp_path / "c.json"
    files = {k: {"summary": {"percent_covered": v}} for k, v in keyed.items()}
    report.write_text(json.dumps({"files": files}), encoding="utf-8")
    census = "{} 74\n{} 40\n{} 50\n".format(MOD, GATE, config)
    floors = check.load_floors(_floors(tmp_path / "f", census))
    assert check.evaluate(floors, check.load_report(report)) == [
        (MOD, 74.0, 80.0, "OK"),
        (GATE, 40.0, 45.0, "OK"),
        (config, 50.0, 60.0, "OK"),
    ]


def test_evaluate_ok_fail_and_missing():
    floors = [(MOD, 74.0, 1), (GATE, 40.0, 2), ("gone.py", 50.0, 3)]
    percents = {MOD: 74.0, GATE: 39.9}  # gate just below, MOD exactly at floor
    results = {
        m: (measured, status)
        for m, _f, measured, status in check.evaluate(floors, percents)
    }
    assert results[MOD] == (74.0, "OK")  # exactly at floor is OK
    assert results[GATE][1] == "FAIL"
    assert results["gone.py"] == (None, "MISSING")


# --- CLI end-to-end -----------------------------------------------------------
def _run(tmp_path, report=None, floors=None):
    args = [SCRIPTS / "check_coverage.py"]
    if report is not None:
        args += ["--report", str(report)]
    if floors is not None:
        args += ["--floors", str(floors)]
    return run_py(args, cwd=tmp_path)


def test_cli_passes_when_all_floors_hold(tmp_path):
    report = _report(tmp_path / "c.json", {MOD: 80.0, GATE: 45.0})
    floors = _floors(tmp_path / "f", MOD + " 74\n" + GATE + " 40\n")
    proc = _run(tmp_path, report, floors)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "all 2 module floor(s) hold" in proc.stdout


def test_cli_names_each_module_it_judges(tmp_path):
    # Each judged module gets its own line, a held floor as well as a failed
    # one (WI-1025: the comparator body's clause, moved to LLR-098).
    report = _report(tmp_path / "c.json", {MOD: 80.0, GATE: 30.0})
    floors = _floors(tmp_path / "f", MOD + " 74\n" + GATE + " 40\n")
    proc = _run(tmp_path, report, floors)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    lines = proc.stdout.splitlines()
    assert any(ln.lstrip().startswith("OK") and ln.endswith(MOD) for ln in lines), lines
    assert any(ln.lstrip().startswith("FAIL") and ln.endswith(GATE) for ln in lines), (
        lines
    )


def test_cli_fails_on_a_breach(tmp_path):
    report = _report(tmp_path / "c.json", {MOD: 73.9, GATE: 45.0})
    floors = _floors(tmp_path / "f", MOD + " 74\n" + GATE + " 40\n")
    proc = _run(tmp_path, report, floors)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "1/2 module floor(s) breached" in proc.stdout
    assert "agent_session.py" in proc.stdout


def test_cli_fails_when_declared_module_absent_from_report(tmp_path):
    # A declared floor whose module vanished from measurement must FAIL loudly,
    # never quietly pass — the whole point is to keep watching that module.
    report = _report(tmp_path / "c.json", {GATE: 45.0})
    floors = _floors(tmp_path / "f", MOD + " 74\n" + GATE + " 40\n")
    proc = _run(tmp_path, report, floors)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "absent from" in proc.stdout


def test_cli_skips_when_report_absent(tmp_path):
    # No coverage.json (e.g. the smoke tier, where the global floor is also
    # skipped): SKIP, not a false failure — the check_perf.py posture.
    floors = _floors(tmp_path / "f", MOD + " 74\n")
    proc = _run(tmp_path, report=tmp_path / "missing.json", floors=floors)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "SKIP" in proc.stdout


def test_cli_noop_when_no_floors_declared(tmp_path):
    proc = _run(tmp_path, report=tmp_path / "missing.json", floors=tmp_path / "missing")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "no per-module coverage floors declared" in proc.stdout


def test_cli_fails_loudly_on_malformed_floors(tmp_path):
    floors = _floors(tmp_path / "f", MOD + " notanumber\n")
    proc = _run(tmp_path, report=tmp_path / "missing.json", floors=floors)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "not a number" in proc.stdout


def test_cli_fails_loudly_on_corrupt_report_percent(tmp_path):
    # A damaged report (a NaN percent, which Python's json accepts) must FAIL
    # loudly, not grade as a silent pass — the honest floor is defeated when its
    # input is corrupt (REVIEW-A). json.dumps emits the bare `NaN` literal.
    report = _report(tmp_path / "c.json", {MOD: float("nan")})
    floors = _floors(tmp_path / "f", MOD + " 72\n")
    proc = _run(tmp_path, report, floors)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "percent_covered" in proc.stdout


def _run_tier(tmp_path, report, floors, tier, skip):
    return run_py(
        [
            SCRIPTS / "check_coverage.py",
            "--report",
            str(report),
            "--floors",
            str(floors),
            "--tier",
            tier,
            "--skip-tiers",
            skip,
        ],
        cwd=tmp_path,
    )


def test_cli_skips_when_tier_does_not_measure_coverage(tmp_path):
    # The smoke-after-full case (REVIEW-A): a stale report that WOULD breach must
    # not be graded at a tier that measures no coverage. --skip-tiers names it, so
    # the comparator SKIPs WITHOUT reading the report — but at a covered tier the
    # same report is read and the breach fails.
    report = _report(tmp_path / "c.json", {MOD: 10.0})  # far below the floor
    floors = _floors(tmp_path / "f", MOD + " 72\n")
    skipped = _run_tier(tmp_path, report, floors, tier="smoke", skip="smoke")
    assert skipped.returncode == 0, skipped.stdout + skipped.stderr
    assert "SKIP" in skipped.stdout
    assert "breached" not in skipped.stdout  # never read/graded
    graded = _run_tier(tmp_path, report, floors, tier="full", skip="smoke")
    assert graded.returncode == 1, graded.stdout + graded.stderr
    assert "breached" in graded.stdout
